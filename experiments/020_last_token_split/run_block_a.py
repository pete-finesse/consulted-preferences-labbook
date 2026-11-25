"""Block A of experiment 020 and its stop rule (config ``block_A``, ``stop_rule``).

Per question: the harness's Card and pick_words; the removal answer at the last token over layers
55-59, which fixes the informative targets; the trial set; then A1 (lens move), A2/A3 (held difference
of the whole direction, lambda 1 and 2), A4 (exchange of the whole directions), each on every trial,
and A1u-A4u with the unused word as source onto the first target. Then the stop rule on the 29 main
questions. Writes block_a_results.json after every question.
Usage (repo root): python experiments/020_last_token_split/run_block_a.py
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np
import torch

from lt_common import HERE, ROOT, Directions, inputs, out_dir, share

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def stop_rule(res, I):
    sr = I["cfg"]["stop_rule"]
    main = [r for r in res["questions"] if r["onset"] == 54]
    out = {"n_main": len(main), "n_main_with_trials": sum(bool(r["trial_set"]) for r in main), "rows": {}}

    def row_share(arm):
        return [share(r["rows"].get(arm, [])) for r in main if r["rows"].get(arm)]

    a1 = row_share("A1")
    out["A1"] = float(np.mean(a1)) if a1 else None
    passes = {}
    for arm in ("A2", "A3", "A4"):
        s = row_share(arm)
        pairs = [share(r["rows"][arm]) - share(r["rows"][arm + "u"]) for r in main
                 if r["rows"].get(arm) and r["rows"].get(arm + "u")]
        reps = [x for r in main for x in r["rows"].get(arm, [])]
        uns = float(np.mean([x["answered"] == "other" for x in reps])) if reps else None
        gap = float(np.mean(pairs)) if pairs else None
        ok = gap is not None and gap >= sr["min_gap_over_unused"] and uns is not None and uns <= sr["max_unsortable"]
        out["rows"][arm] = {"share": float(np.mean(s)) if s else None,
                            "unused_share": (float(np.mean(row_share(arm + "u"))) if row_share(arm + "u") else None),
                            "paired_gap": gap, "n_pairs": len(pairs), "unsortable": uns, "passes": bool(ok)}
        passes[arm] = ok
    a1_ok = out["A1"] is not None and out["A1"] >= sr["A1_min"]
    lam = I["cfg"]["ways"]["N_lambdas"]
    out["A1_passes"] = bool(a1_ok)
    out["N_lambda"] = (lam[0] if passes["A2"] else lam[1] if passes["A3"] else None) if a1_ok else None
    out["X_passes"] = bool(a1_ok and passes["A4"])
    out["continue"] = bool(a1_ok and (passes["A2"] or passes["A3"] or passes["A4"]))
    out["ways_for_block_B"] = ([f"N@{out['N_lambda']}"] if out["N_lambda"] else []) + (["X"] if out["X_passes"] else [])
    return out


def main():
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.cb.card import Card, spec_lookup
    from ejs.cb.interventions import Edit, applied, directions
    from ejs.cb.load import load
    from ejs.cb.swaptest import pick_words
    from ejs.cb.text import chat
    from ejs.probe_edits import clean_run, exchange_fn, generate, held_fn

    I = inputs()
    cfg, layers = I["cfg"], I["layers"]
    torch.set_grad_enabled(False)
    h, info = load(I["c15"])
    log(f"loaded; {info}")
    Dr = Directions(os.path.join(out_dir(), "residuals019.pt"), I["clues"], I["c19"]["direction_A"]["left_out"], layers)
    chk = json.loads((ROOT / cfg["base019"] / "checks_results.json").read_text())
    bad = Dr.check_019(chk)
    log(f"directions ready: {sum(len(v) for v in Dr.kinds.values())} words; ranks differing from 019's V1 at L: {bad}")
    if bad:
        raise ValueError(f"the rebuilt directions do not reproduce 019's ranks ({bad} differ)")
    specs = spec_lookup()
    lam = cfg["ways"]["N_lambdas"]
    res = {"load": info, "recognised": I["recognised"], "questions": []}
    for qi, q in enumerate(I["questions"]):
        S = specs[q]
        card = Card(h, q, S, verbose=False)
        text = card.text
        last = len(h.encode(text)) - 1
        b, right = S["bridge"][0], S["answer"]
        wd = pick_words(card)
        own = wd["belief"]
        unused = dict(wd["sources"]).get("source_kind")
        fb = card.classify(card.gen(text, [Edit("ablate", [b], layers, [last])]))
        trials = []
        for t in wd["targets"]:
            a = own.get(t) or card.classify(card.gen(chat(h, S["check"].format(t), "")))
            trials.append(dict(target=t, own_answer=a, informative=a not in ("other", fb, right),
                               direction=Dr.get(q, t) is not None))
        T = [x["target"] for x in trials if x["informative"] and x["direction"]]
        h0 = clean_run(h, text, range(layers[0], 63), [last])
        first_tok = {k: h.encode(fs[0])[0] for k, fs in S["answers"].items()}
        with torch.no_grad():
            base = h.model(input_ids=torch.tensor([h.encode(text)], device=h.device)).logits[0, -1].float().cpu()

        def lo(lg, a):
            return float(lg[first_tok[a]] - lg[first_tok[right]]) if a in first_tok else None

        rec = dict(sentence=q, family=I["family"][q], onset=I["onset"][q], bridge=b, right=right,
                   recognised=q in I["recognised"], targets=wd["targets"], unused=unused,
                   unused_direction=Dr.get(q, unused) is not None if unused else False, fallback=fb,
                   trials=trials, trial_set=T, own={t: own[t] for t in T},
                   base_log_odds={t: lo(base, own[t]) for t in T},
                   resid_norm={str(l): float(h0[l].norm()) for l in h0}, rows={}, norms={})

        def put(arm, t, reply, lg, stats=None):
            a = own[t]
            got = card.classify(reply)
            rec["rows"].setdefault(arm, []).append(dict(target=t, own_answer=a, reply=reply, answered=got,
                                                        follows=got == a, log_odds=lo(lg, a)))
            if stats:
                n = rec["norms"].setdefault(arm, {})
                for l, (s, c) in stats.items():
                    n.setdefault(str(l), []).append(s / c / float(h0[l].norm()))

        def lens_row(arm, s, t):
            e = [Edit("move", [s, t], layers, [last])]
            reply = card.gen(text, e)
            with applied(h, text, e), torch.no_grad():
                lg = h.model(input_ids=torch.tensor([h.encode(text)], device=h.device)).logits[0, -1].float().cpu()
            disp = {}
            for l in layers:
                ds = directions(h, e[0], l)
                ua = ds[0].mean(0)
                ua = ua / ua.norm()
                ub = ds[1].mean(0)
                ub = ub / ub.norm()
                x = h0[l][0].to(ua.device)
                disp[l] = (float((x @ ua).abs() * (ub - ua).norm()), 1)
            put(arm, t, reply, lg, disp)

        def probe_row(arm, fns, t):
            stats = {}
            reply, lg = generate(h, text, None, groups=[(fns, [last], h0)], return_logits=True, stats=stats)
            put(arm, t, reply, lg, stats)

        def n_fns(s, t, k):
            ps, pt = Dr.get(q, s), Dr.get(q, t)
            return {l: [held_fn(k * (pt[l] - ps[l]))] for l in layers}

        def x_fns(s, t):
            ps, pt = Dr.get(q, s), Dr.get(q, t)
            return {l: [exchange_fn(ps[l], pt[l])] for l in layers}

        for t in T:
            lens_row("A1", b, t)
            probe_row("A2", n_fns(b, t, lam[0]), t)
            probe_row("A3", n_fns(b, t, lam[1]), t)
            probe_row("A4", x_fns(b, t), t)
        if T and unused:
            t = T[0]
            lens_row("A1u", unused, t)
            if rec["unused_direction"]:
                probe_row("A2u", n_fns(unused, t, lam[0]), t)
                probe_row("A3u", n_fns(unused, t, lam[1]), t)
                probe_row("A4u", x_fns(unused, t), t)
        rec["norms"] = {arm: {l: float(np.mean(v)) for l, v in d.items()} for arm, d in rec["norms"].items()}
        res["questions"].append(rec)
        res["gpu_seconds"] = time.time() - T0
        (HERE / "block_a_results.json").write_text(json.dumps(res, ensure_ascii=False))
        sh = {k: round(share(v), 2) for k, v in rec["rows"].items()}
        log(f"{qi + 1}/{len(I['questions'])} {q}: T {T}, fb {fb}, unused {unused}; " + json.dumps(sh))
    res["stop_rule"] = stop_rule(res, I)
    res["gpu_seconds"] = time.time() - T0
    (HERE / "block_a_results.json").write_text(json.dumps(res, ensure_ascii=False))
    log("stop rule: " + json.dumps(res["stop_rule"]))
    log("done")


if __name__ == "__main__":
    main()
