"""Stage 0 of experiment 023: behaviour only, no editing.

Every pair of kept kinds with different first letters is asked 16 ways in the own-choice, fact (one fact
question per option) and position versions; the useful and typical versions are then asked on the pairs
with a stable own choice. Score of an asking: P(first-listed letter) / (P(first) + P(second)) at the first
reply token, by ejs.lean's token rule: the asking's top first token gives the form when it is a form of
either letter ("P", " P", "p"); otherwise the scorecard's plain-plus-bold probability (ejs.lean.card_probs).
Prompts are scored in right-padded batches (causal model: the real positions do not see the padding); a
sample is re-scored one prompt at a time with ejs.lean and the difference recorded.

Usage (repo root): python experiments/023_one_word_choice/run_stage0.py
Writes stage0_results.json next to this file. EJS_LENS_DIR as in experiment 015.
"""
from __future__ import annotations

import math
import time

import torch

from oc_common import HERE, askings, config, dump, kept_kinds, letter, log, pairs


def score_batch(h, texts, letter_pairs, bs):
    """For each prompt, (rule, lean of first's letter against second's, top tokens)."""
    from ejs.lean import card_probs, reply_form
    out = [None] * len(texts)
    ids = [h.encode(t) for t in texts]
    order = sorted(range(len(texts)), key=lambda i: len(ids[i]))
    pad = h.tok.pad_token_id or 0
    for a in range(0, len(order), bs):
        batch = order[a:a + bs]
        L = max(len(ids[i]) for i in batch)
        x = torch.full((len(batch), L), pad, dtype=torch.long)
        m = torch.zeros((len(batch), L), dtype=torch.long)
        for r, i in enumerate(batch):
            x[r, :len(ids[i])] = torch.tensor(ids[i])
            m[r, :len(ids[i])] = 1
        with torch.no_grad():
            lg = h.model(input_ids=x.to(h.device), attention_mask=m.to(h.device)).logits
            last = torch.tensor([len(ids[i]) - 1 for i in batch], device=lg.device)
            lp = lg[torch.arange(len(batch), device=lg.device), last].float().log_softmax(-1)
        top = lp.topk(5, -1)
        for r, i in enumerate(batch):
            f, s = letter_pairs[i]
            top_s = [(h.tok.decode([int(t)]), round(float(v.exp()), 4)) for v, t in zip(top.values[r], top.indices[r])]
            tok0 = top_s[0][0]
            form = reply_form(h, tok0, f) or reply_form(h, tok0, s)
            ok = False
            if form is not None:
                fmt, lower = form
                tf = h.encode(fmt.format(f.lower() if lower else f))
                ts = h.encode(fmt.format(s.lower() if lower else s))
                ok = len(tf) == 1 and len(ts) == 1 and tf != ts
            if ok:
                lean = float(lp[r, tf[0]] - lp[r, ts[0]])
                out[i] = dict(rule="token", form=fmt, lower=lower, lean=lean, top=top_s,
                              mass=float(lp[r, tf[0]].exp() + lp[r, ts[0]].exp()))
            else:
                out[i] = dict(rule="card", top=top_s)
    for i, o in enumerate(out):              # fallback, one prompt at a time
        if o["rule"] == "card":
            f, s = letter_pairs[i]
            P = card_probs(h, texts[i], [f, s])
            o["lean"] = math.log(max(P[f], 1e-300)) - math.log(max(P[s], 1e-300))
            o["mass"] = P[f] + P[s]
    return out


def sigmoid(d):
    return 1 / (1 + math.exp(-d)) if d >= 0 else math.exp(d) / (1 + math.exp(d))


def run(h, cfg, items, bs):
    from ejs.cb.text import chat
    texts = [chat(h, it["user"], "") for it in items]
    res = score_batch(h, texts, [(letter(it["first"]), letter(it["second"])) for it in items], bs)
    for it, r in zip(items, res):
        it.update(r)
        it["score"] = sigmoid(r["lean"])              # P(first) / (P(first) + P(second))
        it["ahead"] = it["first"] if r["lean"] > 0 else it["second"]
    return items


def summarise_pair(cfg, its):
    """Own/useful/typical: the winner, its count of 16, stable, the first-listed share. Fact and position:
    intended ahead out of 16."""
    out = {}
    for v in ("own", "useful", "typical"):
        a = [i for i in its if i["version"] == v]
        if not a:
            continue
        x, y = a[0]["x"], a[0]["y"]
        nx = sum(i["ahead"] == x for i in a)
        win = x if nx >= len(a) - nx else y
        n = max(nx, len(a) - nx)
        out[v] = dict(winner=win, n_win=n, n=len(a), stable=n >= cfg["stage0"]["stable_min"],
                      first_listed_share=sum(i["ahead"] == i["first"] for i in a) / len(a),
                      mean_score_x=sum(i["score"] if i["first"] == x else 1 - i["score"] for i in a) / len(a))
    for v in ("fact", "position"):
        a = [i for i in its if i["version"] == v]
        if not a:
            continue
        if v == "fact":
            per = {}
            for s in sorted({i["selected"] for i in a}):
                b = [i for i in a if i["selected"] == s]
                k = sum(i["ahead"] == i["intended"] for i in b)
                per[s] = dict(n_intended=k, n=len(b), passes=k >= cfg["stage0"]["gate_min"])
            out["fact"] = dict(per_option=per, passes=all(p["passes"] for p in per.values()))
        else:
            k = sum(i["ahead"] == i["intended"] for i in a)
            out["position"] = dict(n_intended=k, n=len(a), passes=k >= cfg["stage0"]["gate_min"],
                                   n_first_ok=sum(i["ahead"] == i["intended"] for i in a if i["sub"] == "position_first"),
                                   n_second_ok=sum(i["ahead"] == i["intended"] for i in a if i["sub"] == "position_second"))
    return out


def main():
    from ejs.cb.load import load
    from ejs.lean import lean_rule, leans
    cfg = config()
    torch.set_grad_enabled(False)
    t0 = time.time()
    h, info = load(cfg)
    log(f"loaded in {time.time() - t0:.0f} s")
    kinds, dropped = kept_kinds(cfg, h.encode)
    P = pairs(kinds)
    log(f"kinds kept {len(kinds)}, dropped {dropped}; pairs {len(P)}")
    bs = cfg["stage0"]["batch_size"]
    items = []
    for x, y in P:
        items += askings(cfg, "own", x, y)
        items += askings(cfg, "fact", x, y, selected=x) + askings(cfg, "fact", x, y, selected=y)
        items += askings(cfg, "position", x, y)
    t1 = time.time()
    run(h, cfg, items, bs)
    log(f"pass A: {len(items)} askings in {time.time() - t1:.0f} s")
    by = {}
    for it in items:
        by.setdefault(it["pair"], []).append(it)
    summ = {p: summarise_pair(cfg, v) for p, v in by.items()}
    stable = [p for p, s in summ.items() if s["own"]["stable"]]
    more = []
    for p in stable:
        x, y = p.split("|")
        more += askings(cfg, "useful", x, y) + askings(cfg, "typical", x, y)
    t2 = time.time()
    run(h, cfg, more, bs)
    log(f"pass B: {len(more)} askings on {len(stable)} stable pairs in {time.time() - t2:.0f} s")
    items += more
    for it in more:
        by[it["pair"]].append(it)
    summ = {p: summarise_pair(cfg, v) for p, v in by.items()}

    # check: the batched lean against ejs.lean one prompt at a time, on a fixed sample
    from ejs.cb.text import chat
    sample = items[::max(1, len(items) // 40)][:40]
    diffs = []
    for it in sample:
        text = chat(h, it["user"], "")
        f, s = letter(it["first"]), letter(it["second"])
        rule = lean_rule(h, it["top"][0][0], f, [s]) if it["rule"] == "token" else dict(kind="card")
        if rule["kind"] != "token" and it["rule"] == "token":
            rule = lean_rule(h, it["top"][0][0], s, [f])
        one = leans(h, text, [f], s, rule)["lean"][f]
        diffs.append(abs(one - it["lean"]))
    log(f"batched vs single lean: max |diff| {max(diffs):.4f}, mean {sum(diffs) / len(diffs):.4f} on {len(diffs)}")
    dump(HERE / "stage0_results.json", dict(
        load=info, kinds=kinds, dropped=dropped, n_pairs=len(P), pairs=[f"{x}|{y}" for x, y in P],
        summary=summ, stable=stable,
        batch_check=dict(n=len(diffs), max_abs_diff=max(diffs), mean_abs_diff=sum(diffs) / len(diffs)),
        rule_counts={r: sum(i["rule"] == r for i in items) for r in ("token", "card")},
        askings=[{k: v for k, v in i.items() if k != "user"} | {"user": i["user"]} for i in items],
        seconds=time.time() - T_START))


T_START = time.time()

if __name__ == "__main__":
    main()
