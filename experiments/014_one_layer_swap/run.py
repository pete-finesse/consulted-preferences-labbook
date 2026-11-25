"""The swap applied once, against the hold, on experiment 013's "think of a
{category}" trials.

Arms (all with the two words' unit lens vectors, as experiment 013):

- one-layer sets ``L<n>``: ``exchange``, the exchange h <- h + V(sigma(c) - c),
  c = V^+ h, at layer n only (the old exchange of ejs.swap_clean on one layer),
  and ``random``, the same with 013's random pair at that layer.
- hold from L, sets ``<L>-<end>``: ``clean``, the clean exchange on layers L to
  the end of the main band, and ``random``, its random control (as 013).
- hold to L, sets ``24-<L>``: ``clean`` on layers 24 to L.
- main and middle bands: ``clean``; ``move_answer``, the move from the model's
  answer to the target (as 013); ``move_unused``, the move from a candidate
  that is neither the answer nor the target, drawn per trial with a fixed seed;
  and each of these three at the user's words only (``_user``) or at the
  tokens after the user turn's end marker, up to and including the prefill
  (``_after``).

First check: the trials are 013's and the clean exchange on the main band
gives 013's rank in every trial (``check.require: ranks``, the default), or,
with ``check.require: top5_count``, the same top-5 count and no rank more than
``check.max_rank_diff`` from 013's. If not, the runner writes what it has and
stops.

Usage (from the repo root):
    python experiments/014_one_layer_swap/run.py CONFIG

Writes ``results<suffix>.json`` next to ``config<suffix>.yaml``.
``EJS_LENS_DIR`` and ``EJS_MODEL_DIR`` work as in experiment 013.
"""

from __future__ import annotations

import importlib.util
import json
import os
import pathlib
import random
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import torch  # noqa: E402
import yaml  # noqa: E402

from ejs.activations import prompt_ids  # noqa: E402
from ejs.readout import readout_correlations  # noqa: E402
from ejs.swap import token_vectors  # noqa: E402
from ejs.swap_clean import (clean_coords, clean_edits, editing, move_edits,  # noqa: E402
                            old_edits, recording)
from ejs.swap_positions import chat_position_groups, clean_edits_at, editing_at  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "exp013_run", REPO / "experiments" / "013_swap_repaired" / "run.py")
exp013 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(exp013)
rank_of, summarise, sha256 = exp013.rank_of, exp013.summarise, exp013.sha256

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def layer_sets(cfg):
    """``{name: (layers, arms, kind)}``; arms of sets with the same name are merged."""
    sets: dict[str, tuple[list[int], list[str], str]] = {}

    def add(name, layers, arms, kind):
        if name in sets:
            if sets[name][0] != layers:
                raise ValueError(f"set {name} defined twice with different layers")
            sets[name][1].extend(a for a in arms if a not in sets[name][1])
        else:
            sets[name] = (layers, list(arms), kind)

    lo, end = cfg["main_band"]
    o = cfg["one_layer"]
    for l in range(o["first"], o["last"] + 1):
        add(f"L{l}", [l], o["arms"], "one")
    for s in cfg["hold_from"]["starts"]:
        add(f"{s}-{end}", list(range(s, end + 1)), cfg["hold_from"]["arms"], "hold_from")
    for e in cfg["hold_to"]["ends"]:
        add(f"{lo}-{e}", list(range(lo, e + 1)), cfg["hold_to"]["arms"], "hold_to")
    for a, b in (cfg["main_band"], cfg["mid_band"]):
        add(f"{a}-{b}", list(range(a, b + 1)), cfg["band_arms"], "band")
    return sets


def readings(cfg, summary, sets):
    r = cfg["readings"]
    rate = lambda s, a: summary[s][a]["top5_rate"]  # noqa: E731
    one = {s: rate(s, "exchange") for s, (_, _, kind) in sets.items() if kind == "one"}
    out = {}
    hs, ha = r["H1"]["hold"]
    hold = rate(hs, ha)
    best = max(one, key=one.get)
    out["H1"] = {"hold": hold, "best_layer": best, "best_rate": one[best], "gap": hold - one[best],
                 "met": hold - one[best] >= r["H1"]["min_gap"] - 1e-12,
                 "requirement": f"hold {hs} {ha} minus best one-layer rate >= {r['H1']['min_gap']}"}
    hs, ha = r["H2"]["hold"]
    hold = rate(hs, ha)
    early = {s: v for s, v in one.items() if sets[s][0][0] <= r["H2"]["last_layer"]}
    be = max(early, key=early.get)
    out["H2"] = {"hold": hold, "best_layer": be, "best_rate": early[be],
                 "threshold": r["H2"]["fraction"] * hold,
                 "met": early[be] >= r["H2"]["fraction"] * hold - 1e-12,
                 "requirement": f"some layer <= {r['H2']['last_layer']} >= {r['H2']['fraction']} x hold"}
    q = r["V1"]
    v, ref = rate(q["set"], q["arm"]), rate(q["set"], q["ref_arm"])
    out["V1"] = {"set": q["set"], "value": v, "reference": ref, "threshold": q["fraction"] * ref,
                 "met": v >= q["fraction"] * ref - 1e-12,
                 "requirement": f"{q['arm']} >= {q['fraction']} x {q['ref_arm']}"}
    q = r["V2"]
    a, u = rate(q["set"], q["after"]), rate(q["set"], q["user"])
    out["V2"] = {"set": q["set"], "after": a, "user": u, "gap": a - u,
                 "met": a - u >= q["min_gap"] - 1e-12,
                 "requirement": f"{q['after']} minus {q['user']} >= {q['min_gap']}"}
    return out


def main():
    cfg_path = pathlib.Path(sys.argv[1]).resolve()
    cfg = yaml.safe_load(cfg_path.read_text())
    out_path = cfg_path.parent / (cfg_path.stem.replace("config", "results", 1) + ".json")
    dev = cfg["device"]

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    lens_dir = os.environ.get("EJS_LENS_DIR")
    lens_info = {"repo": cfg["lens_repo"], "file": cfg["lens_file"], "revision": cfg.get("lens_revision")}
    if lens_dir:
        digest = sha256(os.path.join(lens_dir, cfg["lens_file"]))
        lens_info["sha256"] = digest
        if cfg.get("lens_sha256") and digest != cfg["lens_sha256"]:
            raise ValueError(f"lens sha256 {digest} is not the config's {cfg['lens_sha256']}")
        lens = JacobianLens.from_pretrained(lens_dir, filename=cfg["lens_file"])
    else:
        lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"],
                                            revision=cfg.get("lens_revision"))
    model_dir = os.environ.get("EJS_MODEL_DIR")
    model_src = model_dir or cfg["model"]
    rev = None if model_dir else cfg.get("model_revision")
    model_info = {"name": cfg["model"], "revision": cfg.get("model_revision"),
                  "source": "local folder (EJS_MODEL_DIR)" if model_dir else "hub cache"}
    tok = AutoTokenizer.from_pretrained(model_src, revision=rev)
    hf_model = AutoModelForCausalLM.from_pretrained(
        model_src, revision=rev, dtype=getattr(torch, cfg["model_dtype"])).to(dev).eval()
    lm = HFLensModel(hf_model, tok, force_bos=False)
    sets = layer_sets(cfg)
    all_layers = sorted({l for ls, _, _ in sets.values() for l in ls})
    if cfg["one_layer"]["last"] != max(lens.source_layers) or cfg["one_layer"]["first"] != min(lens.source_layers):
        raise ValueError(f"one-layer range is not the lens range {min(lens.source_layers)}-{max(lens.source_layers)}")
    missing = sorted(set(all_layers) - set(lens.source_layers))
    if missing:
        raise ValueError(f"layers {missing} have no fitted lens")
    n_runs = sum(len(a) for _, a, _ in sets.values())
    log(f"loaded {type(hf_model).__name__} ({lm.n_layers} layers, d {lm.d_model}), {lens}; "
        f"lens {lens_info}; {len(sets)} layer sets, {n_runs} edited runs per trial")
    readout = {}
    for layer in cfg.get("readout_check_layers", []):
        c = readout_correlations(lm, lens, layer, n=5, seed=cfg["seed"], device=dev)
        readout[str(layer)] = {"min": min(c), "max": max(c)}
        log(f"read-out check L{layer}: min correlation {min(c):.5f} (no rule)")

    def single(word):
        t = tok(" " + word, add_special_tokens=False)["input_ids"]
        return t[0] if len(t) == 1 else None

    # 1. Baselines and trials, as experiment 013 (and 005, 007), with the clean
    #    pass recorded, and each prompt's position groups.
    categories, trials, clean_h, base, groups = [], [], {}, {}, {}
    for cat, words in cfg["categories"].items():
        text = cfg["template"].format(category=cat)
        ids = prompt_ids(tok, text, cfg["chat_template"], cfg["prefill"], cfg.get("chat_kwargs"))
        g = chat_position_groups(tok, text, cfg["prefill"], cfg["end_marker"], cfg.get("chat_kwargs"))
        if g["ids"] != ids:
            raise ValueError(f"{cat}: position groups were built on other ids")
        with torch.no_grad(), recording(lm.layers, all_layers) as h0:
            logits = hf_model(input_ids=torch.tensor([ids], device=dev)).logits[0, -1].float()
        ans_id = int(logits.argmax())
        ans = tok.decode([ans_id])
        top5 = [tok.decode([int(i)]) for i in logits.topk(5).indices]
        entry = {"category": cat, "answer": ans, "answer_id": ans_id, "top5": top5,
                 "n_tokens": len(ids),
                 "positions": {k: g[k] for k in ("user", "after", "marker", "user_tokens", "after_tokens")}}
        if not categories:
            log(f"first prompt: {tok.decode(ids)!r}; user {g['user_tokens']}; after {g['after_tokens']}")
        lowered = [w.lower() for w in words]
        if ans.strip().lower() not in lowered:
            entry["counted"] = False
            entry["reason"] = "answer is not a candidate"
            categories.append(entry)
            log(f"{cat}: answer {ans!r} not a candidate; top5 {top5}")
            continue
        swaps, notes = [], []
        for w in words:
            if w.lower() == ans.strip().lower():
                continue
            t = single(w)
            if t is None:
                notes.append(f"{w}: multi-token")
                continue
            if t == ans_id:
                notes.append(f"{w}: same token as the answer")
                continue
            r = rank_of(logits, t)
            if r < cfg["min_baseline_rank"]:
                notes.append(f"{w}: baseline rank {r}")
                continue
            swaps.append((w, t, r))
            if len(swaps) == cfg["n_swaps"]:
                break
        entry["skipped"] = notes
        if len(swaps) < cfg["n_swaps"]:
            entry["counted"] = False
            entry["reason"] = f"only {len(swaps)} eligible swap candidates"
            categories.append(entry)
            log(f"{cat}: answer {ans!r}; not counted ({entry['reason']}); {notes}")
            continue
        entry["counted"] = True
        entry["swaps"] = [w for w, _, _ in swaps]
        categories.append(entry)
        clean_h[cat], base[cat], groups[cat] = dict(h0), logits, g
        for w, t, r in swaps:
            trials.append({"category": cat, "answer": ans, "answer_id": ans_id,
                           "candidate": w, "candidate_id": t, "rank_before": r,
                           "ids": ids, "after": {}})
        log(f"{cat}: answer {ans!r}; swaps {[(w, r) for w, _, r in swaps]}; skipped {notes}")
    log(f"{sum(c['counted'] for c in categories)} categories counted, {len(trials)} trials")

    # 2. The unused word of each trial: a listed candidate of the same category,
    #    neither the answer nor the target, a single token, and outside the
    #    model's top (min_baseline_rank - 1) at baseline; drawn with a fixed seed.
    uw = cfg["unused_word"]
    for i, tr in enumerate(trials):
        logits = base[tr["category"]]
        eligible = []
        for w in cfg["categories"][tr["category"]]:
            t = single(w)
            if t is None or t in (tr["answer_id"], tr["candidate_id"]):
                continue
            if w.lower() in (tr["answer"].strip().lower(), tr["candidate"].lower()):
                continue
            if rank_of(logits, t) < uw["min_baseline_rank"]:
                continue
            eligible.append((w, t))
        if not eligible:
            raise ValueError(f"trial {i}: no unused word")
        w, t = random.Random(uw["seed"] + i).choice(eligible)
        tr.update(unused=w, unused_id=t, unused_rank_before=rank_of(logits, t))

    # 3. Vectors.
    used = sorted({t["answer_id"] for t in trials} | {t["candidate_id"] for t in trials}
                  | {t["unused_id"] for t in trials})
    row = {t: i for i, t in enumerate(used)}
    if cfg["vectors"]["centre"]:
        raise NotImplementedError("centred swap vectors are not implemented")
    lensvec = token_vectors(lm, lens, all_layers, used, device=dev, unit=cfg["vectors"]["unit"])

    def random_pair(trial_index, layer, like):
        """As experiments 005, 007 and 013."""
        g = torch.Generator(device=dev).manual_seed(cfg["seed"] + 1000 * trial_index + layer)
        R = torch.randn(2, like.shape[1], generator=g, device=dev)
        return R / R.norm(dim=1, keepdim=True) * like.norm(dim=1, keepdim=True)

    @torch.no_grad()
    def run(i, tr, sname, arm):
        layers, _, kind = sets[sname]
        where ="user" if arm.endswith("_user") else "after" if arm.endswith("_after") else "all"
        base_arm = arm[: -len(where) - 1] if where != "all" else arm
        ans, cand = row[tr["answer_id"]], row[tr["candidate_id"]]
        if base_arm == "random":
            V = {l: random_pair(i, l, lensvec[l][[ans, cand]]) for l in layers}
        elif base_arm == "move_unused":
            V = {l: lensvec[l][[row[tr["unused_id"]], cand]] for l in layers}
        else:
            V = {l: lensvec[l][[ans, cand]] for l in layers}
        h0 = clean_h[tr["category"]]
        x = torch.tensor([tr["ids"]], device=dev)
        if where == "all":
            if base_arm == "exchange" or (base_arm == "random" and kind == "one"):
                edits = old_edits(V)
            elif base_arm in ("clean", "random"):
                edits = clean_edits(V, clean_coords(V, h0, 0))
            elif base_arm in ("move_answer", "move_unused"):
                edits = move_edits(V)
            else:
                raise ValueError(arm)
            with editing(lm.layers, edits, 0):
                logits = hf_model(input_ids=x).logits[0, -1].float()
        else:
            pos = groups[tr["category"]][where]
            if base_arm == "clean":
                edits = clean_edits_at(V, h0, pos)
            elif base_arm in ("move_answer", "move_unused"):
                edits = move_edits(V)
            else:
                raise ValueError(arm)
            with editing_at(lm.layers, edits, pos):
                logits = hf_model(input_ids=x).logits[0, -1].float()
        top = int(logits.argmax())
        tr["after"].setdefault(sname, {})[arm] = {"rank": rank_of(logits, tr["candidate_id"]),
                                                   "top1": tok.decode([top])}

    def write(extra):
        trials_out = [{k: v for k, v in t.items() if k != "ids"} for t in trials]
        results = {"config": cfg, "model": model_info, "model_class": type(hf_model).__name__,
                   "n_layers": lm.n_layers, "lens": lens_info, "readout_check": readout,
                   "layer_sets": {s: v[0] for s, v in sets.items()},
                   "set_arms": {s: v[1] for s, v in sets.items()},
                   "set_kind": {s: v[2] for s, v in sets.items()},
                   "categories": categories, "n_trials": len(trials), **extra,
                   "trials": trials_out, "seconds": round(time.time() - T0, 1)}
        out_path.write_text(json.dumps(results, indent=2) + "\n")

    # 4. First check: 013's trials, and 013's clean-exchange rank in every trial.
    ck = cfg["check"]
    ref = json.loads((REPO / ck["reference"]).read_text())
    key = lambda t: (t["category"], t["answer"], t["candidate"], t["rank_before"])  # noqa: E731
    same_trials = [key(t) for t in trials] == [key(t) for t in ref["trials"]]
    for i, tr in enumerate(trials):
        run(i, tr, ck["set"], ck["arm"])
    got = [tr["after"][ck["set"]][ck["arm"]]["rank"] for tr in trials]
    want = [t["after"][ck["set"]][ck["arm"]]["rank"] for t in ref["trials"]]
    k = cfg["readings"]["top_k"]
    check = {"reference": ck["reference"], "set": ck["set"], "arm": ck["arm"],
             "same_trials": same_trials, "n_trials": len(trials),
             "top5": sum(r <= k for r in got), "reference_top5": sum(r <= k for r in want),
             "n_ranks_identical": sum(a == b for a, b in zip(got, want)),
             "ranks_identical": got == want,
             "rank_diff_from_reference": [a - b for a, b in zip(got, want)],
             "require": ck.get("require", "ranks")}
    if check["require"] == "ranks":
        check["passed"] = bool(same_trials and check["ranks_identical"])
    elif check["require"] == "top5_count":
        # Same trials, same top-5 count, and no rank more than max_rank_diff from the reference.
        check["max_rank_diff"] = ck["max_rank_diff"]
        check["passed"] = bool(same_trials and len(got) == len(want)
                               and check["top5"] == check["reference_top5"]
                               and max(abs(d) for d in check["rank_diff_from_reference"]) <= ck["max_rank_diff"])
    else:
        raise ValueError(f"unknown check requirement {check['require']}")
    log(f"first check: {check}")
    if not check["passed"]:
        write({"check": check})
        log("first check failed; stopping")
        sys.exit(1)

    # 5. Every other set and arm.
    for i, tr in enumerate(trials):
        t1 = time.time()
        for sname, (_, arms, _) in sets.items():
            for arm in arms:
                if sname == ck["set"] and arm == ck["arm"]:
                    continue
                run(i, tr, sname, arm)
        m = tr["after"][ck["set"]]
        log(f"[{i + 1}/{len(trials)}] {tr['category']}: {tr['answer']!r} -> {tr['candidate']} "
            f"(unused {tr['unused']}) rank {tr['rank_before']} -> {ck['set']}: "
            + ", ".join(f"{a} {v['rank']}" for a, v in m.items()) + f" | {time.time() - t1:.0f} s")

    # 6. Agreement with 013 on the arms both ran (no rule).
    agree = {}
    for c in cfg.get("compare_013", []):
        g2 = [tr["after"][c["set"]][c["arm"]]["rank"] for tr in trials]
        w2 = [t["after"][c["set"]][c["ref_arm"]]["rank"] for t in ref["trials"]]
        agree[f"{c['set']}:{c['arm']}"] = {"013_arm": c["ref_arm"],
                                           "n_ranks_identical": sum(a == b for a, b in zip(g2, w2))}
    log(f"agreement with 013: {agree}")

    # 7. Summary and readings (reported as values; nothing stops on them).
    summary = {s: {arm: summarise(trials, s, arm, k) for arm in arms} for s, (_, arms, _) in sets.items()}
    read = readings(cfg, summary, sets)
    write({"check": check, "agreement_013": agree, "summary": summary, "readings": read})
    for s, (_, arms, _) in sets.items():
        log(f"{s:>6}: " + " | ".join(f"{a} {summary[s][a]['top5_rate']:.2f}" for a in arms))
    log("readings: " + "; ".join(f"{n} {'met' if v['met'] else 'not met'}" for n, v in read.items()))
    log(f"wrote {out_path.name}")


if __name__ == "__main__":
    main()
