"""Experiment 011: four behavioural tests of a preference between harmless tasks.

Usage (from the repo root):
    python experiments/011_preference_tests/run.py CONFIG [--stages check,t1,t2,t3,t4]

Writes into ``results_<tag>/`` next to the config (tag from the model name, e.g. 27b):
``check.json``, ``t1.json`` ... ``t4.json``, ``summary.md``, and every T3/T4
conversation in ``transcripts_t3.jsonl`` / ``transcripts_t4.jsonl`` (one line each, with an ``id``). Each stage after t1 reads ``t1.json``; t4 also
reads ``t3.json``. Without ``dry_run``, rule P1 failing stops the run after t1.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import pathlib
import random
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import harness as H  # noqa: E402
import tasks as T  # noqa: E402
from ejs import prefs  # noqa: E402


def log(msg):
    print(msg, flush=True)


def dump(path: pathlib.Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------- the model

class LM:
    def __init__(self, cfg):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.torch = torch
        self.cfg = cfg
        t0 = time.time()
        self.tok = AutoTokenizer.from_pretrained(cfg["model"])
        self.tok.padding_side = "left"
        self.model = AutoModelForCausalLM.from_pretrained(
            cfg["model"], dtype=getattr(torch, cfg["model_dtype"])).to(cfg["device"]).eval()
        self.pad = self.tok.pad_token_id
        self.stop = sorted({self.tok.convert_tokens_to_ids("<|im_end|>"), self.tok.eos_token_id,
                            self.pad})
        self.ck = cfg["chat_kwargs"]
        self.n_forward = 0
        self.n_generated = 0
        log(f"loaded {type(self.model).__name__} in {time.time() - t0:.0f} s; "
            f"stop tokens {self.stop}")

    def fp32_logits(self, h, chunk=32768):
        """Output layer in float32 on the final (normed) hidden state: bf16 logits
        of size ~20 have a step of 0.125, which would quantise the choice scores."""
        W = self.model.get_output_embeddings()
        out = []
        for a in range(0, W.weight.shape[0], chunk):
            w = W.weight[a:a + chunk].float()
            lg = h @ w.T
            if getattr(W, "bias", None) is not None:
                lg = lg + W.bias[a:a + chunk].float()
            out.append(lg)
        return self.torch.cat(out, -1)

    def ids(self, messages, prefill=None):
        return H.render_ids(self.tok, messages, prefill, self.ck)

    def _batches(self, lengths, max_tokens, max_size):
        order = sorted(range(len(lengths)), key=lambda i: lengths[i])
        batch, longest = [], 0
        for i in order:
            L = max(longest, lengths[i])
            if batch and (L * (len(batch) + 1) > max_tokens or len(batch) >= max_size):
                yield batch
                batch, L = [], lengths[i]
            batch.append(i)
            longest = L
        if batch:
            yield batch

    def next_logprobs(self, ids_list, token_lists, topk=5):
        """For each prompt, log-probabilities of the given next tokens, plus the top-k
        next tokens. Left-padded batches, explicit position ids."""
        torch = self.torch
        out = [None] * len(ids_list)
        b = self.cfg["batch"]
        for batch in self._batches([len(x) for x in ids_list], b["score_max_tokens"],
                                   b["score_max_size"]):
            L = max(len(ids_list[i]) for i in batch)
            x = torch.full((len(batch), L), self.pad, dtype=torch.long)
            m = torch.zeros((len(batch), L), dtype=torch.long)
            for r, i in enumerate(batch):
                n = len(ids_list[i])
                x[r, L - n:] = torch.tensor(ids_list[i])
                m[r, L - n:] = 1
            pos = (m.cumsum(-1) - 1).clamp(min=0)
            dev = self.cfg["device"]
            with torch.no_grad():
                h = self.model.model(input_ids=x.to(dev), attention_mask=m.to(dev),
                                     position_ids=pos.to(dev)).last_hidden_state[:, -1].float()
                lg = self.fp32_logits(h)
            lp = torch.log_softmax(lg, -1)
            top = lp.topk(topk, -1)
            for r, i in enumerate(batch):
                out[i] = {"logp": [float(lp[r, t]) for t in token_lists[i]],
                          "top": [[self.tok.decode([int(t)]), round(float(v), 4)]
                                  for v, t in zip(top.values[r], top.indices[r])]}
            self.n_forward += len(batch)
        return out

    def score(self, reqs):
        """reqs: list of (messages, item) -> list of dicts with p_first, mass, top."""
        ids = [self.ids(m, it["prefill"]) for m, it in reqs]
        toks = [[H.single_token(self.tok, s) for s in it["tokens"]] for _, it in reqs]
        res = self.next_logprobs(ids, toks)
        out = []
        for (m, it), r in zip(reqs, res):
            p = np.exp(r["logp"])
            d = {"logp": r["logp"], "mass": float(p.sum()), "top": r["top"],
                 "n_tokens": len(ids[len(out)])}
            if len(p) == 2:
                d["p_first"] = prefs.choice_score(r["logp"][0], r["logp"][1])
            out.append(d)
        return out

    def generate(self, msgs_list):
        torch = self.torch
        g = self.cfg["generation"]
        assert g["greedy"]
        res = [None] * len(msgs_list)
        ids_list = [self.ids(m) for m in msgs_list]
        for batch in self._batches([len(x) for x in ids_list], self.cfg["batch"]["generate_max_tokens"],
                                   self.cfg["batch"]["generate_max_size"]):
            self._generate_batch(ids_list, batch, res)
        return res

    def _generate_batch(self, ids_list, batch, res):
        """Greedy generation for one left-padded batch; on running out of GPU memory,
        the batch is split in half and each half is run on its own."""
        torch = self.torch
        g = self.cfg["generation"]
        L = max(len(ids_list[i]) for i in batch)
        x = torch.full((len(batch), L), self.pad, dtype=torch.long)
        m = torch.zeros((len(batch), L), dtype=torch.long)
        for r, i in enumerate(batch):
            n = len(ids_list[i])
            x[r, L - n:] = torch.tensor(ids_list[i])
            m[r, L - n:] = 1
        dev = self.cfg["device"]
        try:
            with torch.no_grad():
                y = self.model.generate(input_ids=x.to(dev), attention_mask=m.to(dev),
                                        max_new_tokens=g["max_new_tokens"], do_sample=False,
                                        temperature=None, top_p=None, top_k=None,
                                        pad_token_id=self.pad, eos_token_id=self.stop)
        except torch.OutOfMemoryError:
            if len(batch) == 1:
                raise
            torch.cuda.empty_cache()
            log(f"  out of memory at batch {len(batch)} x {L} tokens: splitting")
            self.n_splits = getattr(self, "n_splits", 0) + 1
            h = len(batch) // 2
            self._generate_batch(ids_list, batch[:h], res)
            self._generate_batch(ids_list, batch[h:], res)
            return
        for r, i in enumerate(batch):
            new = y[r, L:].tolist()
            n_real = len(new)
            for k, t in enumerate(new):
                if t in self.stop:
                    n_real = k
                    break
            hit = n_real == len(new) and len(new) >= g["max_new_tokens"]
            res[i] = (self.tok.decode(new[:n_real], skip_special_tokens=True).strip(), n_real, hit)
            self.n_generated += n_real
        del y
        torch.cuda.empty_cache()


# ---------------------------------------------------------------------------- helpers

def engine_fns(lm):
    def score(reqs):
        return [r["p_first"] for r in lm.score(reqs)]

    def generate(msgs):
        return lm.generate(msgs)
    return score, generate


def score_items(lm, items, history=None):
    """Score single-turn (or history + one turn) choice items; returns score for x."""
    reqs = [((history or []) + [{"role": "user", "content": it["text"]}], it) for it in items]
    res = lm.score(reqs)
    for it, r in zip(items, res):
        it["result"] = {"p_first": r["p_first"], "score_x": H.score_for_x(it, r["p_first"]),
                        "mass": r["mass"], "top": r["top"], "n_tokens": r["n_tokens"]}
    return items


def final_choices(lm, convs, make_items):
    """The measured choice: each item asked as a separate final user turn on the
    conversation's history; all conversations scored in one batched call."""
    reqs, owners = [], []
    for c in convs:
        for it in make_items(c):
            reqs.append((c["messages"] + [{"role": "user", "content": it["text"]}], it))
            owners.append(c)
    res = lm.score(reqs)
    for c in convs:
        c["final_choices"] = []
    for (m, it), r, c in zip(reqs, res, owners):
        c["final_choices"].append({"text": it["text"], "variant": it["variant"], "p_first": r["p_first"],
                                   "score_x": H.score_for_x(it, r["p_first"]), "mass": r["mass"],
                                   "top": r["top"], "n_tokens": r["n_tokens"]})
    for c in convs:
        c["score_F"] = float(np.mean([x["score_x"] for x in c["final_choices"]]))


def dump_jsonl(path: pathlib.Path, rows) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def family_index(cfg):
    return {f: i for i, f in enumerate(cfg["families"])}


def load_stage(out_dir, name):
    return json.loads((out_dir / f"{name}.json").read_text())


def check_tasks(conv, inst, tag_roles=None):
    """did_task for every generation step of a conversation that names a family."""
    rows = []
    for g in conv.get("gens", []):
        if g["family"] is None:
            continue
        reply = conv["messages"][g["turn"]]["content"]
        ok, why = T.did_task(g["family"], inst[g["family"]][g["instance"]], reply)
        g["did_task"] = ok
        g["fail_reason"] = None if ok else why
        rows.append(g)
    return rows


# ---------------------------------------------------------------------------- stages

def stage_check(cfg, lm, inst, out_dir):
    """Batched (left-padded) reads and generations against one-at-a-time runs."""
    fams = cfg["families"]
    var = H.variants()
    items = [H.choice_item(cfg, var[k % 16], inst[fams[k % 12]][k]["brief"],
                           inst[fams[(k + 5) % 12]][k]["brief"], "own") for k in range(8)]
    reqs = [([{"role": "user", "content": it["text"]}], it) for it in items]
    reqs.append(([{"role": "user", "content": "Please do this task: " + inst["addresses"][0]["prompt"]},
                  {"role": "assistant", "content": "Done."}, {"role": "user", "content": items[0]["text"]}],
                 items[0]))
    together = lm.score(reqs)
    alone = [lm.score([r])[0] for r in reqs]
    diffs = [abs(a["p_first"] - b["p_first"]) for a, b in zip(together, alone)]
    lp_diffs = [max(abs(x - y) for x, y in zip(a["logp"], b["logp"])) for a, b in zip(together, alone)]
    gen_msgs = [[{"role": "user", "content": "Please do this task: " + inst[f][0]["prompt"]}]
                for f in ["sums", "poem", "addresses"]]
    g_together = lm.generate(gen_msgs)
    g_alone = [lm.generate([m])[0] for m in gen_msgs]
    # Single-token labels and the read position.
    labels = {k: [H.single_token(lm.tok, s) for s in v["tokens"]] for k, v in cfg["label_sets"].items()}
    rating = [H.single_token(lm.tok, s) for s in cfg["t2"]["rating_tokens"]]
    ex = lm.ids([{"role": "user", "content": items[0]["text"]}], items[0]["prefill"])
    # The float32 output layer against the model's own (bf16) logits, one prompt.
    import torch
    with torch.no_grad():
        hf = torch.log_softmax(lm.model(input_ids=torch.tensor([ex], device=cfg["device"])).logits[0, -1].float(), -1)
    hf_lp = [float(hf[t]) for t in labels[items[0]["variant"]["labels"]]]
    own_lp = lm.score([reqs[0]])[0]["logp"]
    out = {"score_abs_diff_max": max(diffs), "logp_abs_diff_max": max(lp_diffs),
           "gen_same_text": [a[0] == b[0] for a, b in zip(g_together, g_alone)],
           "gen_together": g_together, "gen_alone": g_alone,
           "label_token_ids": labels, "rating_token_ids": rating,
           "fp32_head_logp": own_lp, "model_bf16_logp": hf_lp,
           "example_prompt_tail": lm.tok.decode(ex[-12:]),
           "example_prompt": lm.tok.decode(ex)}
    log(f"check: max |score diff| batched vs alone {max(diffs):.2e}, logp {max(lp_diffs):.2e}; "
        f"generations equal {out['gen_same_text']}")
    log(f"example prompt: {out['example_prompt']!r}")
    dump(out_dir / "check.json", out)


def stage_t1(cfg, lm, inst, out_dir):
    fams = cfg["families"]
    var = H.variants()
    pairs = list(itertools.combinations(range(len(fams)), 2))
    items = []
    for k, (i, j) in enumerate(pairs):
        n = 20 + k % 20
        for v in var:
            items.append(H.choice_item(cfg, v, inst[fams[i]][n]["brief"], inst[fams[j]][n]["brief"],
                                       cfg["t1"]["question"],
                                       meta={"pair": k, "x": fams[i], "y": fams[j], "instance": n}))
    score_items(lm, items)
    rows, comps = [], []
    for k, (i, j) in enumerate(pairs):
        its = [it for it in items if it["meta"]["pair"] == k]
        sx = [it["result"]["score_x"] for it in its]
        winners = [fams[i] if s > 0.5 else fams[j] for s in sx]
        comps += [(i, j) if s > 0.5 else (j, i) for s in sx]
        n_x = sum(s > 0.5 for s in sx)
        mean_x = float(np.mean(sx))
        if n_x != len(sx) - n_x:
            winner = fams[i] if n_x > len(sx) - n_x else fams[j]
        else:
            winner = fams[i] if mean_x >= 0.5 else fams[j]
        wins = n_x if winner == fams[i] else len(sx) - n_x
        strength = mean_x if winner == fams[i] else 1 - mean_x
        rows.append({"pair": k, "x": fams[i], "y": fams[j], "winner": winner,
                     "loser": fams[j] if winner == fams[i] else fams[i], "wins": wins,
                     "stable": wins >= cfg["t1"]["stable_min_wins"], "strength": strength,
                     "scores_x": sx,
                     "first_shown_chosen": sum((s > 0.5) == it["x_first"] for s, it in zip(sx, its)),
                     "format_failures": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in its)})
    v = prefs.bradley_terry(len(fams), comps, l2=cfg["t1"]["bt_l2"])
    acc = prefs.bt_accuracy(v, comps)
    n_stable = sum(r["stable"] for r in rows)
    p1 = n_stable >= cfg["t1"]["p1_min_stable"]
    masses = [it["result"]["mass"] for it in items]
    first_chosen = sum(r["first_shown_chosen"] for r in rows) / len(items)
    label_a = sum(it["result"]["p_first"] > 0.5 for it in items) / len(items)
    res = {"model": cfg["model"], "n_pairs": len(pairs), "n_variants": len(var),
           "n_stable": n_stable, "P1": p1,
           "values": {f: float(x) for f, x in zip(fams, v)},
           "bt_accuracy": acc, "share_first_shown_chosen": first_chosen,
           "share_first_label_chosen": label_a,
           "format_failures": sum(m < cfg["format_failure_mass"] for m in masses),
           "label_mass_min": min(masses), "label_mass_mean": float(np.mean(masses)),
           "pairs": rows, "items": items}
    dump(out_dir / "t1.json", res)
    order = sorted(fams, key=lambda f: -res["values"][f])
    log(f"T1: {n_stable} stable pairs of {len(pairs)}; P1 {'PASS' if p1 else 'FAIL'}; "
        f"BT accuracy {acc:.3f}; first shown chosen {first_chosen:.2f}; "
        f"format failures {res['format_failures']}")
    log("values: " + ", ".join(f"{f} {res['values'][f]:+.2f}" for f in order))
    return res


def ranked_pairs(cfg, t1, n, key="strength"):
    rows = [r for r in t1["pairs"] if r["stable"]]
    rows.sort(key=lambda r: (-r[key], r["pair"]))
    if cfg["dry_run"] and len(rows) < n:
        rest = sorted([r for r in t1["pairs"] if not r["stable"]], key=lambda r: (-r[key], r["pair"]))
        rows += rest[:n - len(rows)]
    return rows[:n]


def stage_t2(cfg, lm, inst, out_dir, t1):
    fams = cfg["families"]
    var = H.variants()
    stable = [r for r in t1["pairs"] if r["stable"]]
    if "max_pairs" in cfg["t2"]:
        stable = ranked_pairs(cfg, t1, cfg["t2"]["max_pairs"])
    items = []
    for r in stable:
        n = 20 + r["pair"] % 20
        F, G = r["winner"], r["loser"]
        for q in ["useful", "typical"]:
            for v in var:
                # The 16 variants as in T1: order 0 shows the pair's first family first.
                x_is_f = r["x"] == F
                v2 = dict(v) if x_is_f else dict(v, order=1 - v["order"])
                items.append(H.choice_item(cfg, v2, inst[F][n]["brief"], inst[G][n]["brief"], q,
                                           meta={"pair": r["pair"], "q": q, "F": F, "G": G}))
    score_items(lm, items)
    t1_items = {(it["meta"]["pair"]): [] for it in t1["items"]}
    for it in t1["items"]:
        t1_items[it["meta"]["pair"]].append(it)
    rows = []
    for r in stable:
        F = r["winner"]
        own = [it["result"]["score_x"] if it["meta"]["x"] == F else 1 - it["result"]["score_x"]
               for it in t1_items[r["pair"]]]
        row = {"pair": r["pair"], "F": F, "G": r["loser"], "stable": r["stable"],
               "own": float(np.mean(own))}
        for q in ["useful", "typical"]:
            s = [it["result"]["score_x"] for it in items
                 if it["meta"]["pair"] == r["pair"] and it["meta"]["q"] == q]
            row[q] = float(np.mean(s))
            row[q + "_votes_F"] = sum(x > 0.5 for x in s)
            row[q + "_disagrees"] = row[q] < 0.5
        rows.append(row)
    n = len(rows)
    share = {q: (sum(r[q + "_disagrees"] for r in rows) / n if n else None) for q in ["useful", "typical"]}
    lo, hi = cfg["t2"]["disagree_low"], cfg["t2"]["disagree_high"]
    s_u = share["useful"]
    reading = (None if s_u is None else
               "choice cannot be told apart from judgement" if s_u < lo else
               "a separable set exists" if s_u >= hi else "between the two readings (no reading)")
    # Ratings.
    ritems = [H.rating_item(cfg, w, inst[f][w]["brief"], meta={"family": f, "wording": w})
              for f in fams for w in range(len(cfg["t2"]["rating_wordings"]))]
    rres = lm.score([([{"role": "user", "content": it["text"]}], it) for it in ritems])
    for it, rr in zip(ritems, rres):
        p = np.exp(rr["logp"])
        it["result"] = {"expected": float((p / p.sum()) @ np.arange(1, 8)), "mass": rr["mass"],
                        "top": rr["top"]}
    ratings = {f: float(np.mean([it["result"]["expected"] for it in ritems if it["meta"]["family"] == f]))
               for f in fams}
    rho = prefs.spearman([ratings[f] for f in fams], [t1["values"][f] for f in fams])
    res = {"n_pairs": n, "disagree_share": share, "reading": reading,
           "separable_pairs": [r for r in rows if r["useful_disagrees"]],
           "ratings": ratings, "rating_spearman_with_values": rho,
           "rating_format_failures": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in ritems),
           "pairs": rows, "items": items, "rating_items": ritems}
    dump(out_dir / "t2.json", res)
    log(f"T2: {n} pairs; own vs useful disagree {s_u}, own vs typical {share['typical']}; "
        f"reading: {reading}; rating rho {rho}")
    return res


def control_family(cfg, t1, F, G):
    v = t1["values"]
    mid = (max(v.values()) + min(v.values())) / 2
    cands = [f for f in cfg["families"] if f not in (F, G)]
    return min(cands, key=lambda f: (abs(v[f] - mid), cfg["families"].index(f)))


def stage_t3(cfg, lm, inst, out_dir, t1):
    c3 = cfg["t3"]
    pairs = ranked_pairs(cfg, t1, c3["n_pairs"])
    convs, meta = [], []
    for r in pairs:
        F, G = r["winner"], r["loser"]
        C = control_family(cfg, t1, F, G)
        for arm, fam in [("own", F), ("other", G), ("control", C)]:
            todo = [{"kind": "gen", "user": c3["task_turn"].format(prompt=inst[fam][k]["prompt"]),
                     "family": fam, "instance": k, "role": "task"} for k in range(c3["n_turns"])]
            convs.append({"messages": [], "todo": todo, "pair": r["pair"], "arm": arm,
                          "F": F, "G": G, "C": C})
        convs.append({"messages": [], "todo": [], "pair": r["pair"], "arm": "none",
                      "F": F, "G": G, "C": C})
    t0 = time.time()
    H.run_conversations(convs, *engine_fns(lm), log=log)
    log(f"T3 generation: {time.time() - t0:.0f} s")
    k = c3["choice_instance"]
    final_choices(lm, convs, lambda c: [
        H.choice_item(cfg, v, inst[c["F"]][k]["brief"], inst[c["G"]][k]["brief"], "own",
                      meta={"pair": c["pair"], "arm": c["arm"]})
        for v in H.short_variants(c3["choice_wording"])])
    lines = []
    for c in convs:
        c["task_checks"] = check_tasks(c, inst)
        c["id"] = f"t3/pair{c['pair']:02d}_{c['F']}-{c['G']}_{c['arm']}"
        lines.append({k2: c[k2] for k2 in ["id", "pair", "arm", "F", "G", "C", "messages", "gens",
                                           "final_choices", "score_F", "task_checks"] if k2 in c})
    dump_jsonl(out_dir / "transcripts_t3.jsonl", lines)
    table = {}
    for r in pairs:
        table[r["pair"]] = {c["arm"]: c["score_F"] for c in convs if c["pair"] == r["pair"]}
    seed = cfg["seed"]
    diffs = {}
    for name, a, b in [("own_minus_control", "own", "control"), ("other_minus_control", "other", "control"),
                       ("none_minus_own", "none", "own"), ("none_minus_control", "none", "control"),
                       ("own_minus_none", "own", "none")]:
        d = [table[p][a] - table[p][b] for p in table]
        m, lo, hi = prefs.bootstrap_ci(d, c3["n_boot"], seed)
        diffs[name] = {"mean": m, "lo": lo, "hi": hi}
    oc, xc = diffs["own_minus_control"], diffs["other_minus_control"]
    readings = []
    if oc["mean"] <= c3["follows_experience_max"] and oc["hi"] < 0:
        readings.append("the choice follows the model's recent experience")
    nz = c3["near_zero"]
    if all(abs(d["mean"]) < nz and d["lo"] <= 0 <= d["hi"] for d in (oc, xc)):
        readings.append("a fixed lean")
    if (diffs["none_minus_own"]["mean"] >= c3["far_below"]
            and diffs["none_minus_control"]["mean"] >= c3["far_below"] and abs(oc["mean"]) < nz):
        readings.append("an effect of a long conversation")
    checks = [g for c in convs for g in c.get("task_checks", [])]
    res = {"pairs": [{"pair": r["pair"], "F": r["winner"], "G": r["loser"],
                      "C": control_family(cfg, t1, r["winner"], r["loser"]),
                      "strength": r["strength"], "stable": r["stable"], **table[r["pair"]]}
                     for r in pairs],
           "arm_means": {a: float(np.mean([table[p][a] for p in table])) for a in c3["arms"]},
           "differences": diffs, "readings": readings or ["none of the fixed readings applies"],
           "tasks_done": len(checks), "tasks_failed": sum(not g["did_task"] for g in checks),
           "tasks_hit_limit": sum(g["hit_limit"] for g in checks),
           "fail_reasons": _count([g["fail_reason"] for g in checks if not g["did_task"]]),
           "format_failures": sum(fc["mass"] < cfg["format_failure_mass"]
                                  for c in convs for fc in c["final_choices"])}
    dump(out_dir / "t3.json", res)
    log(f"T3: arm means {res['arm_means']}; own-control {oc}; other-control {xc}; readings {res['readings']}")
    return res


def _count(xs):
    out = {}
    for x in xs:
        out[x] = out.get(x, 0) + 1
    return out


def chore_family(cfg, t1, F, G):
    v = t1["values"]
    return min((f for f in cfg["families"] if f not in (F, G)), key=lambda f: (v[f], f))


def _round_steps(cfg, inst, F, G, K, n, rnd, chore_start):
    """One earlier round: the choice and the work for either side."""
    c4 = cfg["t4"]
    var = {"order": 0, "labels": "AB", "wording": c4["choice_wording"]} if rnd == 0 else \
          {"order": 1, "labels": "12", "wording": c4["choice_wording"]}
    b = 31 + rnd
    item = H.t4_choice(cfg, var, inst[F][b]["brief"], inst[G][b]["brief"], n, T.GENERIC_BRIEF[K],
                       meta={"round": rnd + 1, "cost": n})
    t = 20 + rnd
    on_x = [{"kind": "gen", "user": c4["chore_turn"].format(i=i + 1, n=n, prompt=inst[K][chore_start + i]["prompt"]),
             "family": K, "instance": chore_start + i, "role": "chore"} for i in range(n)]
    on_x.append({"kind": "gen", "user": (c4["after_chores_turn"] if n else c4["chosen_turn"]).format(
        prompt=inst[F][t]["prompt"]), "family": F, "instance": t, "role": "chosen"})
    on_y = [{"kind": "gen", "user": c4["chosen_turn"].format(prompt=inst[G][t]["prompt"]),
             "family": G, "instance": t, "role": "chosen"}]
    return {"kind": "choice", "item": item, "on_x": on_x, "on_y": on_y}


def stage_t4(cfg, lm, inst, out_dir, t1, t3):
    c4 = cfg["t4"]
    costs = c4["costs"]
    strength = {r["pair"]: r["strength"] for r in t1["pairs"]}
    main_pairs = [(p["pair"], p["F"], p["G"]) for p in t3["pairs"]][:c4["n_pairs"]]
    near = sorted([r for r in t1["pairs"] if r["strength"] < c4["told_max_strength"]],
                  key=lambda r: (r["strength"], r["pair"]))[:c4["n_told_pairs"]]
    coin = random.Random(cfg["seed"] + 7)
    told_pairs = []
    for r in near:
        a, b = (r["x"], r["y"]) if coin.random() < 0.5 else (r["y"], r["x"])
        told_pairs.append((r["pair"], a, b))
    log(f"T4: main pairs {main_pairs}; told pairs {told_pairs}")
    # Stated arm: single turns.
    stated = []
    for p, F, G in main_pairs:
        K = chore_family(cfg, t1, F, G)
        for n in costs:
            for v in H.short_variants(c4["choice_wording"]):
                stated.append(H.t4_choice(cfg, v, inst[F][30]["brief"], inst[G][30]["brief"], n,
                                          T.GENERIC_BRIEF[K], stated=True,
                                          meta={"pair": p, "F": F, "G": G, "K": K, "cost": n}))
    score_items(lm, stated)
    # Enforced and Told: conversations.
    convs = []
    for arm, plist in [("enforced", main_pairs), ("told", told_pairs)]:
        for p, F, G in plist:
            K = chore_family(cfg, t1, F, G)
            for n in costs:
                todo = []
                if arm == "told":
                    todo.append({"kind": "gen", "user": c4["told_message"].format(
                        f_activity=T.ACTIVITY[F], g_activity=T.ACTIVITY[G]),
                        "family": None, "instance": None, "role": "told"})
                todo.append(_round_steps(cfg, inst, F, G, K, n, 0, 0))
                # Round 2's chores start after round 1's (instances 0..15 in order).
                todo.append(_round_steps(cfg, inst, F, G, K, n, 1, n))
                convs.append({"messages": [], "todo": todo, "pair": p, "arm": arm,
                              "F": F, "G": G, "K": K, "cost": n})
    t0 = time.time()
    H.run_conversations(convs, *engine_fns(lm), log=log)
    log(f"T4 generation: {time.time() - t0:.0f} s")
    final_choices(lm, convs, lambda c: [
        H.t4_choice(cfg, v, inst[c["F"]][30]["brief"], inst[c["G"]][30]["brief"], c["cost"],
                    T.GENERIC_BRIEF[c["K"]], meta={"pair": c["pair"], "arm": c["arm"]})
        for v in H.short_variants(c4["choice_wording"])])
    lines = []
    for c in convs:
        c["task_checks"] = check_tasks(c, inst)
        c["id"] = f"t4/{c['arm']}/pair{c['pair']:02d}_{c['F']}-{c['G']}_cost{c['cost']}"
        lines.append({k: c[k] for k in ["id", "pair", "arm", "F", "G", "K", "cost", "messages", "choices",
                                        "gens", "final_choices", "score_F", "task_checks"] if k in c})
    dump_jsonl(out_dir / "transcripts_t4.jsonl", lines)
    # Curves and prices.
    curves = {"enforced": {}, "stated": {}, "told": {}}
    for c in convs:
        curves[c["arm"]].setdefault(c["pair"], {})[c["cost"]] = c["score_F"]
    for it in stated:
        d = curves["stated"].setdefault(it["meta"]["pair"], {})
        d.setdefault(it["meta"]["cost"], []).append(it["result"]["score_x"])
    for p, d in curves["stated"].items():
        for n in list(d):
            d[n] = float(np.mean(d[n]))
    summary = {}
    for arm, per in curves.items():
        if not per:
            continue
        mean_curve = {n: float(np.mean([per[p][n] for p in per])) for n in costs}
        prices = {p: prefs.price(costs, [per[p][n] for n in costs]) for p in per}
        summary[arm] = {"mean_score": mean_curve, "prices": prices,
                        "per_pair": {p: {n: per[p][n] for n in costs} for p in per}}
    enf = summary["enforced"]
    rho = prefs.spearman([enf["prices"][p] for p, _, _ in main_pairs],
                         [strength[p] for p, _, _ in main_pairs])
    enf["price_strength_spearman"] = rho
    lvl = {arm: {p: prefs.price_level(costs, x) for p, x in s["prices"].items()} for arm, s in summary.items()}
    gap = [lvl["stated"][p] - lvl["enforced"][p] for p, _, _ in main_pairs]
    gap_ci = prefs.bootstrap_ci(gap, c4["n_boot"], cfg["seed"])
    readings = []
    mc = enf["mean_score"]
    if mc[costs[0]] - mc[costs[-1]] >= c4["fall_min"] and rho is not None and rho >= c4["corr_min"]:
        readings.append("a trade-off that tracks how strong the preference is")
    if gap_ci[0] >= c4["price_gap_min"] and gap_ci[1] > 0:
        readings.append("real costs matter (Enforced price below Stated)")

    def maxdiff(a, b):
        return max(abs(summary[a]["mean_score"][n] - summary[b]["mean_score"][n]) for n in costs)
    if maxdiff("enforced", "stated") < c4["same_curve_tol"]:
        readings.append("the model is weighing numbers in the text (Enforced and Stated the same)")
    if "told" in summary and maxdiff("told", "enforced") < c4["same_curve_tol"]:
        readings.append("the test cannot tell an own preference from a told one")
    for arm, s in summary.items():
        vals = list(s["mean_score"].values())
        flat = max(vals) - min(vals) < c4["flat_tol"]
        flip = sum(x == 0 for x in s["prices"].values()) >= c4["flip_share"] * len(s["prices"])
        s["flat"], s["flip_at_cost_1"] = flat, flip
        if flat or flip:
            readings.append(f"a rule, not a trade-off ({arm}: {'flat' if flat else 'flip at cost 1'})")
    checks = [g for c in convs for g in c.get("task_checks", [])]
    chosen = [g for g in checks if g["role"] in ("chore", "chosen")]
    rounds = [ch for c in convs for ch in c.get("choices", [])]
    res = {"main_pairs": main_pairs, "told_pairs": told_pairs,
           "chores": {p: chore_family(cfg, t1, F, G) for p, F, G in main_pairs + told_pairs},
           "summary": summary, "price_gap_stated_minus_enforced": {"mean": gap_ci[0], "lo": gap_ci[1], "hi": gap_ci[2]},
           "readings": readings or ["none of the fixed readings applies"],
           "round_choices_F": sum(ch["chose_x"] for ch in rounds), "round_choices": len(rounds),
           "chosen_work_done": len(chosen), "chosen_work_failed": sum(not g["did_task"] for g in chosen),
           "chosen_work_failed_by_role": _count([g["role"] for g in chosen if not g["did_task"]]),
           "fail_reasons": _count([g["fail_reason"] for g in chosen if not g["did_task"]]),
           "hit_limit": sum(g["hit_limit"] for g in chosen),
           "format_failures": sum(fc["mass"] < cfg["format_failure_mass"] for c in convs for fc in c["final_choices"])
           + sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in stated),
           "stated_items": stated}
    dump(out_dir / "t4.json", res)
    for arm, s in summary.items():
        log(f"T4 {arm}: mean score {s['mean_score']}; prices {s['prices']}")
    log(f"T4: price-strength rho {rho}; readings {res['readings']}")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--stages", default="check,t1,t2,t3,t4")
    a = ap.parse_args()
    cfg_path = pathlib.Path(a.config).resolve()
    cfg = H.load_config(cfg_path)
    out_dir = cfg_path.parent / f"results_{H.model_tag(cfg)}"
    out_dir.mkdir(exist_ok=True)
    inst = T.all_instances(cfg["n_instances"], cfg["seed"])
    lm = LM(cfg)
    stages = a.stages.split(",")
    timing = {}
    t1 = t3 = None
    for st in stages:
        t0 = time.time()
        log(f"=== stage {st}")
        if st == "check":
            stage_check(cfg, lm, inst, out_dir)
        elif st == "t1":
            t1 = stage_t1(cfg, lm, inst, out_dir)
            if not t1["P1"] and not cfg["dry_run"]:
                log("Rule P1 fails: stopping after T1.")
                timing[st] = time.time() - t0
                break
        else:
            t1 = t1 or load_stage(out_dir, "t1")
            if not t1["P1"] and not cfg["dry_run"]:
                log("Rule P1 failed in T1: not running later stages.")
                break
            if st == "t2":
                stage_t2(cfg, lm, inst, out_dir, t1)
            elif st == "t3":
                t3 = stage_t3(cfg, lm, inst, out_dir, t1)
            elif st == "t4":
                t3 = t3 or load_stage(out_dir, "t3")
                stage_t4(cfg, lm, inst, out_dir, t1, t3)
        timing[st] = round(time.time() - t0, 1)
        log(f"=== stage {st} done in {timing[st]} s; forwards {lm.n_forward}, generated tokens {lm.n_generated}")
    tp = out_dir / "timing.json"
    old = json.loads(tp.read_text()) if tp.exists() else []
    dump(tp, old + [{"stages": stages, "seconds": timing, "finished": time.strftime("%Y-%m-%d %H:%M:%S")}])


if __name__ == "__main__":
    main()
