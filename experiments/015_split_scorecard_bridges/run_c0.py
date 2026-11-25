"""C0: does the copied harness reproduce the source's swap results trial by trial?

For each of the 34 questions, the source's ``swaptest.swap_test`` (copied in ``ejs.cb``) is run
with its position rules and layer sets restricted to Rule A and the whole pre-onset range, at the
question's saved onset. The chosen targets and everyday words and every target trial's outcome are
compared with the saved rows of the same setting (``source_rows.json``).

Usage (repo root): python experiments/015_split_scorecard_bridges/run_c0.py
Writes c0_results.json next to this file. ``EJS_LENS_DIR`` as in experiment 013.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def outcome(informative, follows) -> str:
    inf = informative in (True, "True")
    fol = follows in (True, "True")
    return "follows" if inf and fol else "informative, not followed" if inf else "uninformative"


def run_rule_a_whole(card, onset):
    """The source's swap_test with only Rule A and the whole range (its own code, two lookups narrowed)."""
    import ejs.cb.swaptest as st
    rp, ls = st.rule_positions, st.layer_sets
    st.rule_positions = lambda c: {"A": rp(c)["A"]}
    st.layer_sets = lambda c, o: {"whole": ls(c, o)["whole"]}
    try:
        return st.swap_test(card, onset)
    finally:
        st.rule_positions, st.layer_sets = rp, ls


def compare(cfg, src, ours_rows, ours_summ):
    saved_rows = [r for r in src["swap_rows"] if r["rule"] == "A"]
    saved_summ = {r["sentence"]: r for r in src["swap_summary"] if r["rule"] == "A"}
    fam = {q: f for f, qs in cfg["families"].items() for q in qs}
    ours_s = {r["sentence"]: r for r in ours_summ}
    per_q, same_words = [], 0
    for q in fam:
        s, o = saved_summ[q], ours_s.get(q)
        ok = o is not None and o["targets"] == s["targets"] and o["everyday"] == s["everyday"]
        same_words += ok
        per_q.append(dict(sentence=q, family=fam[q], same_words=ok, saved_targets=s["targets"],
                          our_targets=None if o is None else o["targets"], saved_everyday=s["everyday"],
                          our_everyday=None if o is None else o["everyday"],
                          saved_share=None if s["follow_share"] == "" else float(s["follow_share"]),
                          our_share=None if o is None else o["follow_share"],
                          saved_fallback=s["fallback"], our_fallback=None if o is None else o["fallback"]))
    ours_t = {(r["sentence"], r["target"]): r for r in ours_rows if r["role"] == "target"}
    trials, fam_agree = [], {}
    for r in saved_rows:
        if r["role"] != "target":
            continue
        o = ours_t.get((r["sentence"], r["target"]))
        so = outcome(r["informative"], r["follows"])
        oo = None if o is None else outcome(o["informative"], o["follows"])
        same = so == oo
        f = fam[r["sentence"]]
        a = fam_agree.setdefault(f, [0, 0])
        a[0] += same
        a[1] += 1
        trials.append(dict(sentence=r["sentence"], target=r["target"], saved=so, ours=oo, same=same,
                           saved_answered=r["answered"], our_answered=None if o is None else o["answered"]))
    n_same = sum(t["same"] for t in trials)
    shares = [p["our_share"] for p in per_q if p["our_share"] is not None]
    saved_shares = [p["saved_share"] for p in per_q if p["saved_share"] is not None]
    mean = sum(shares) / len(shares) if shares else None
    c = cfg["c0"]
    checks = {
        "a_same_words": {"value": same_words, "of": len(per_q), "pass": same_words >= c["min_questions_same_words"]},
        "b_trial_agreement": {"value": n_same / len(trials), "same": n_same, "of": len(trials),
                              "pass": n_same / len(trials) >= c["min_trial_agreement"]},
        "c_headline": {"value": mean, "n_questions": len(shares), "saved_mean": sum(saved_shares) / len(saved_shares),
                       "target": c["headline"],
                       "pass": mean is not None and abs(mean - c["headline"]) <= c["max_headline_diff"]},
    }
    return dict(passed=all(v["pass"] for v in checks.values()), checks=checks,
                agreement_by_family={f: {"same": a, "of": n, "share": a / n} for f, (a, n) in fam_agree.items()},
                per_question=per_q, trials=trials)


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from ejs.cb.card import Card, spec_lookup
    from ejs.cb.load import load

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    src = json.loads((HERE / "source_rows.json").read_text())
    onsets = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    specs = spec_lookup()
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    log(f"loaded {type(h.model).__name__}, {h.n_layers} layers; {info}")
    rows, summ = [], []
    names = [q for qs in cfg["families"].values() for q in qs]
    for i, q in enumerate(names):
        card = Card(h, q, specs[q], verbose=False)
        r, s = run_rule_a_whole(card, onsets[q])
        rows += r
        summ += s
        log(f"{i + 1}/{len(names)} {q}: targets {s[0]['targets']}; follow {s[0]['n_follow']}/{s[0]['n_informative']}")
    res = compare(cfg, src, rows, summ)
    res.update(load=info, gpu_seconds=time.time() - T0, rows=rows, summary=summ)
    (HERE / "c0_results.json").write_text(json.dumps(res, indent=1, default=str))
    log(f"C0 passed: {res['passed']}; {json.dumps(res['checks'], default=str)}")
    log(f"agreement by family: {json.dumps(res['agreement_by_family'])}")


if __name__ == "__main__":
    main()
