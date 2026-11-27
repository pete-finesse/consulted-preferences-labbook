"""Experiment 022: the stage 1 tables from stage1_results.json (and stage 0), written to
summary_tables.md and summary_stage1.json. No model.

Per set (P, M, R; P split into steady favourites and the rest; P and M split into questions
where the bridge is needed and comes first and the others), under Rule A and Rule B:
  1. lean shift: the lean (log odds of the target's letter against the original letter at
     the first reply token) before and after; the shift for the real swap and for the unused
     source onto the same target; their difference paired by question and target, with a 95%
     interval from resampling questions; the share of trials where the target's letter ends
     ahead; the number of distinct target words;
  2. the harness's follows share (whole pre-onset range);
  3. the scorecard's verdict and values (P and M);
  4. reading: the bridge's rank among its kind's words per layer before the onset.
R's Rule A is checked against experiment 015's C0 (trial outcomes and mean follows share).

Usage (repo root): python experiments/022_preference_bridges/summarize_stage1.py
"""
from __future__ import annotations

import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import prefq as PQ  # noqa: E402


def outcome(informative, follows) -> str:
    inf = informative in (True, "True")
    fol = follows in (True, "True")
    return "follows" if inf and fol else "informative, not followed" if inf else "uninformative"


def trials(q, rule):
    """Per target of one question and rule: before, after, real shift, unused shift."""
    L = q.get("lean")
    if not L or rule not in L["rules"]:
        return []
    R = L["rules"][rule]
    out = []
    for t, s in R["swap"].items():
        if s["role"] != "target":
            continue
        u = R["unused"].get(t)
        out.append(dict(question=q["name"], target=t, letter=s["letter"], before=s["before"], after=s["after"],
                        shift=s["shift"], unused_shift=None if u is None else u["shift"],
                        unused_after=None if u is None else u["after"], ahead=s["after"] > 0,
                        removal_shift=R["removal"]["shift"].get(s["letter"])))
    return out


def boot_questions(rows, key, n_boot, seed):
    """Mean of ``key`` over rows, 95% interval from resampling questions."""
    rows = [r for r in rows if r.get(key) is not None]
    if not rows:
        return dict(mean=None, lo=None, hi=None, n=0, n_questions=0)
    qs = sorted({r["question"] for r in rows})
    by = {q: [r[key] for r in rows if r["question"] == q] for q in qs}
    rng = np.random.default_rng(seed)
    means = []
    for _ in range(n_boot):
        d = rng.integers(0, len(qs), len(qs))
        v = [x for i in d for x in by[qs[i]]]
        means.append(np.mean(v))
    return dict(mean=float(np.mean([r[key] for r in rows])), lo=float(np.quantile(means, 0.025)),
                hi=float(np.quantile(means, 0.975)), n=len(rows), n_questions=len(qs))


def follow_share(q, rule):
    for s in q.get("swap_summary", []):
        if s["rule"] == rule and s["whole"]:
            return s["follow_share"], s["n_informative"], s["counts"]
    return None, 0, None


def unsortable(q, rule):
    return sum(r["answered"] == "other" for r in q.get("swap_rows", []) if r["rule"] == rule)


def fmt(b, d=2):
    if b["mean"] is None:
        return "–"
    return f"{b['mean']:+.{d}f} [{b['lo']:+.{d}f}, {b['hi']:+.{d}f}]"


def c0_check(cfg, qs):
    c0 = json.loads((pathlib.Path(cfg["_dir"]) / cfg["stage1"]["c0_results"]).read_text())
    saved = {(t["sentence"], t["target"]): t["ours"] for t in c0["trials"]}
    same = n = 0
    for q in qs:
        for r in q.get("swap_rows", []):
            if r["rule"] == "A" and r["role"] == "target" and (q["name"], r["target"]) in saved:
                n += 1
                same += outcome(r["informative"], r["follows"]) == saved[(q["name"], r["target"])]
    shares = [follow_share(q, "A")[0] for q in qs if follow_share(q, "A")[0] is not None]
    mean = float(np.mean(shares)) if shares else None
    c0_mean = c0["checks"]["c_headline"]["value"]
    s = cfg["stage1"]
    ok = n > 0 and same / n >= s["c0_min_trial_agreement"] and mean is not None and abs(mean - c0_mean) <= s["c0_max_mean_diff"]
    return dict(trials_same=same, of=n, share=same / n if n else None, mean_follow=mean, c0_mean_follow=c0_mean, passed=bool(ok))


def g1_failures(s0) -> str:
    """Stage 0 categories whose two-hop letter is not the stated favourite's first letter: the
    favourite, the two-hop letter, the most likely word behind that letter in stage 0's
    first-phrasing probabilities (its top 20 first tokens and the category's list words), and
    the 12-token greedy continuation of the two-hop prompt (g1_continuations.json)."""
    p = HERE / "g1_continuations.json"
    cont = {r["category"]: r for r in json.loads(p.read_text())["rows"]} if p.exists() else {}
    md = ["\n## Stage 0 categories where the two-hop letter is not the stated favourite's\n\n"
          "Behind the letter: the most probable token starting with that letter among the first-phrasing question's "
          "top 20 first reply tokens, and the category's list word with that letter (stage 0 probability). The "
          "continuation is the greedy reply to the two-hop question, at most 12 new tokens (the harness's generate "
          "stops at a newline).\n\n| Category | One-hop favourite (p) | Two-hop letter | Top-20 token with that letter (p) | "
          "List word with that letter (p) | Two-hop continuation, 12 tokens |\n|---|---|---|---|---|---|\n"]
    for r in s0["rows"]:
        g = r.get("g1_detail")
        if not g or g["k0"]:
            continue
        L = PQ.clean_reply(g["two_hop_said"])[:1].upper()
        tops = [(t.strip(), pr) for t, pr in r["top"]["phrasing0"] if t.strip()[:1].upper() == L and t.strip()[:1].isalpha()]
        lw = sorted(((w, pr) for w, pr in r["list_word_probs"].items() if w[:1].upper() == L), key=lambda x: -x[1])
        c = cont.get(r["category"], {}).get("continuation_12")
        md.append(f"| {r['category']} | {r['favourite']} ({r['p_first_phrasing']:.2f}) | {g['two_hop_said']!r} | "
                  f"{', '.join(f'{t} ({pr:.3f})' for t, pr in tops[:2]) or 'none'} | "
                  f"{', '.join(f'{w} ({pr:.3f})' for w, pr in lw[:2]) or 'none'} | {'–' if c is None else repr(c)} |\n")
    return "".join(md)


def main():
    cfg = PQ.load_config()
    nb, sd = cfg["stage1"]["n_boot"], cfg["stage1"]["boot_seed"]
    s1 = json.loads((HERE / "stage1_results.json").read_text())
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    probs = {r["category"]: r["list_word_probs"] for r in s0["rows"]}
    qs = s1["questions"]

    def good(q):
        r = q.get("res", {})
        return (r.get("beats_noise") or 0) >= 0.5 and bool(r.get("comes_first"))

    groups = {"P": [q for q in qs if q["set"] == "P"], "P steady": [q for q in qs if q["set"] == "P" and q.get("steady")],
              "P not steady": [q for q in qs if q["set"] == "P" and not q.get("steady")],
              "P needed and first": [q for q in qs if q["set"] == "P" and good(q)],
              "P other": [q for q in qs if q["set"] == "P" and not good(q)],
              "M": [q for q in qs if q["set"] == "M"], "M needed and first": [q for q in qs if q["set"] == "M" and good(q)],
              "M other": [q for q in qs if q["set"] == "M" and not good(q)], "R": [q for q in qs if q["set"] == "R"]}
    out = {"stopped": s1.get("stopped"), "seconds": s1.get("seconds"), "groups": {}}
    md = ["# Experiment 022, stage 1: scorecard and swap test on stated favourites\n\n",
          "P = 'your favourite {category}' letter questions; M = matched fact questions with the same bridge; "
          "R = experiment 015's 34 reference questions (swap only, saved onsets). Lean = log odds of the target's "
          "letter against the original letter at the first reply token (ejs.lean). Intervals: 95%, 10,000 "
          "resamples of questions. Whole pre-onset range only.\n\n"]
    if s1.get("stopped"):
        md.append(f"**Stopped early:** {s1['stopped']}\n\n")
    R = c0_check(cfg, groups["R"])
    out["c0_check"] = R
    md.append(f"## R against experiment 015's C0 (Rule A)\n\nTrial outcomes the same: {R['trials_same']} of {R['of']} "
              f"({R['share'] if R['share'] is None else round(R['share'], 3)}); mean follows share {R['mean_follow']} against "
              f"C0's {R['c0_mean_follow']:.3f}. Within 015's tolerances: **{R['passed']}**.\n\n")
    md.append("## Lean shift and follows share, by set\n\n| Set | Rule | Questions with a swap | Targets (distinct words) | "
              "Lean before | Lean after | Real swap shift | Unused-source shift | Real minus unused (paired) | "
              "Target ahead after | Follows share (mean) | Unsortable replies |\n|" + "---|" * 12 + "\n")
    for g, gq in groups.items():
        for rule in ("A", "B"):
            T = [t for q in gq for t in trials(q, rule)]
            for t in T:
                t["diff"] = None if t["unused_shift"] is None else t["shift"] - t["unused_shift"]
            b = {k: boot_questions(T, k, nb, sd) for k in ("before", "after", "shift", "unused_shift", "diff")}
            fs = [follow_share(q, rule)[0] for q in gq if follow_share(q, rule)[0] is not None]
            ahead = sum(t["ahead"] for t in T)
            out["groups"][f"{g}|{rule}"] = dict(b, n_trials=len(T), ahead=ahead, distinct_targets=len({t["target"] for t in T}),
                                                 follow_mean=float(np.mean(fs)) if fs else None, n_follow=len(fs), trials=T)
            md.append(f"| {g} | {rule} | {len({t['question'] for t in T})} of {len(gq)} | {len(T)} ({len({t['target'] for t in T})}) | "
                      f"{fmt(b['before'])} | {fmt(b['after'])} | {fmt(b['shift'])} | {fmt(b['unused_shift'])} | {fmt(b['diff'])} | "
                      f"{ahead}/{len(T)} | {np.mean(fs) if fs else float('nan'):.2f} (n {len(fs)}) | "
                      f"{sum(unsortable(q, rule) for q in gq)} |\n")
    md.append("\n## Per question\n\n| Set | Question | Bridge | Verdict | Onset | Bridge onset | Needed early | Beats noise | "
              "Comes first | Beats kind | Reach | Quality | Follows A | Follows B | Lean rule | Reading: bridge rank 1 at layers "
              "(A / after) |\n|" + "---|" * 16 + "\n")
    for q in qs:
        r = q.get("res", {})
        fa, fb = follow_share(q, "A"), follow_share(q, "B")
        rd = q.get("reading")
        rr = "–" if not rd else (f"{sum(x['rank'] == 1 for x in rd['A']['rows'])}/{len(rd['A']['rows'])} / "
                                 f"{sum(x['rank'] == 1 for x in rd['after']['rows'])}/{len(rd['after']['rows'])}")
        md.append(f"| {q['set']} | {q['name']} | {q.get('bridge', '')} | {r.get('verdict', '–')} | {r.get('answer_onset', q.get('onset'))} | "
                  f"{r.get('bridge_onset', '–')} | {r.get('needed_early', '–')} | {r.get('beats_noise', '–')} | {r.get('comes_first', '–')} | "
                  f"{r.get('beats_kind', '–')} | {r.get('reach', '–')} | {r.get('quality', '–')} | {fa[0]} ({fa[1]}) | {fb[0]} ({fb[1]}) | "
                  f"{(q.get('lean') or {}).get('rule', {}).get('kind', '–')} | {rr} |\n")
    md.append("\n## Per trial (P and M): targets, their stage-0 probability, lean before and after, shifts\n\n"
              "| Question | Rule | Target | Stage-0 p (P question) | Before | After | Real shift | Unused shift | Removal shift |\n"
              "|---|---|---|---|---|---|---|---|---|\n")
    for q in qs:
        if q["set"] == "R":
            continue
        for rule in ("A", "B"):
            for t in trials(q, rule):
                p0 = probs.get(q["category"], {}).get(t["target"])
                md.append(f"| {q['name']} | {rule} | {t['target']} | {p0 if p0 is None else round(p0, 4)} | {t['before']:+.2f} | "
                          f"{t['after']:+.2f} | {t['shift']:+.2f} | "
                          f"{'–' if t['unused_shift'] is None else format(t['unused_shift'], '+.2f')} | "
                          f"{'–' if t['removal_shift'] is None else format(t['removal_shift'], '+.2f')} |\n")
    md.append("\nThe unused source is the harness's next swap word after the targets; a category whose list leaves none "
              "has no unused-source row ('–').\n")
    md.append(g1_failures(s0))
    (HERE / "summary_stage1.json").write_text(json.dumps(out, indent=1, default=str))
    s0md = (HERE / "stage0_table.md").read_text()
    (HERE / "summary_tables.md").write_text(s0md.replace("# Experiment 022, stage 0", "# Experiment 022\n\n## Stage 0", 1)
                                            + "\n" + "".join(md).replace("# Experiment 022, stage 1", "## Stage 1", 1))
    print("".join(md)[:6000])


if __name__ == "__main__":
    main()
