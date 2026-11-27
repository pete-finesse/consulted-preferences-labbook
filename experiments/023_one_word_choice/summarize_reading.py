"""Tables of experiment 023's reading-only run (reading_results.json) -> reading_tables.md, reading_summary.json.

Per question and position set (Rule A's positions; tokens after the question), over layers 0-53: the share
of layers where the selected option's lens score beats the other option's, the mean rank of each among the
17 kinds, and the mean selected-minus-other score; the same at layers 55, 57, 59 apart. Per set the interval
is over pairs (each pair's mean over its questions in the set), 10,000 resamples. Fact sets are taken
relative to each version's own selection: "fact, same word" selects the word that version's reply selected
(same pair and order), "fact, other word" the other one. Paired differences are by pair, order and word.
Usage (repo root): python experiments/023_one_word_choice/summarize_reading.py
"""
from __future__ import annotations

import json
import sys

import numpy as np

from oc_common import HERE, ROOT, config

sys.path.insert(0, str(ROOT / "src"))
from ejs import prefs  # noqa: E402

L = []


def P(s=""):
    L.append(s)


def mean(v):
    v = [x for x in v if x is not None]
    return float(np.mean(v)) if v else None


def per_q(q, sn):
    rows = q["reading"][sn]["rows"]
    early = [r for r in rows if r["layer"] < 54]
    late = [r for r in rows if r["layer"] >= 54]
    return dict(beat=mean([r["sel"] > r["other"] for r in early]), rank_sel=mean([r["rank_sel"] for r in early]),
                rank_other=mean([r["rank_other"] for r in early]), diff=mean([r["sel"] - r["other"] for r in early]),
                beat_late=mean([r["sel"] > r["other"] for r in late]), diff_late=mean([r["sel"] - r["other"] for r in late]),
                late={r["layer"]: r["sel"] - r["other"] for r in late})


def by_pair_ci(items, key, bs):
    pp = {}
    for q, m in items:
        if m[key] is not None:
            pp.setdefault(q["pair"], []).append(m[key])
    v = [float(np.mean(x)) for x in pp.values()]
    if not v:
        return None, None, 0
    m, lo, hi = prefs.bootstrap_ci(v, bs["n"], bs["seed"])
    return m, [lo, hi], len(v)


def main():
    cfg = config()
    bs = cfg["measures"]["bootstrap"]
    R = json.loads((HERE / "reading_results.json").read_text())
    Q = R["questions"]
    ok = [q for q in Q if q.get("reading")]
    fact = {(q["pair"], q["first"], q["second"], q["selected"]): q for q in ok if q["version"] == "fact"}
    P("# Experiment 023: reading only (no edit)\n")
    P(f"{len(Q)} questions on {len({q['pair'] for q in Q})} stable pairs, both orders, first wording and opening; "
      f"{len(ok)} with a reply naming one of the two options. Run time {R['seconds']:.0f} s.\n")
    P("Fact questions whose reply is not the intended option: " +
      (", ".join(f"{q['pair']} ({q['first']} first) intended {q['intended']}, said {q['said']!r}"
                 for q in Q if q["version"] == "fact" and q["selected"] != q["intended"]) or "none") + ".\n")
    P("| Version | Pair | Order | Reply | Selected | Stage-0 P(first) |\n|---|---|---|---|---|---|")
    for q in Q:
        if q["version"] != "fact":
            P(f"| {q['version']} | {q['pair']} | {q['first']} first | {q['said']} | {q['selected']} | "
              f"{q['stage0_score_first']:.2f} |")
    P()
    out = {}
    for sn, lab in (("A", "Rule A's positions"), ("after", "tokens after the question")):
        P(f"## {lab}\n")
        sets = {}
        for v in ("own", "useful", "typical"):
            vs = [q for q in ok if q["version"] == v]
            sets[v] = vs
            sets[f"fact, same word as {v}"] = [fact[k] for q in vs
                                                if (k := (q["pair"], q["first"], q["second"], q["selected"])) in fact]
            sets[f"fact, other word than {v}"] = [fact[k] for q in vs
                                                   if (k := (q["pair"], q["first"], q["second"], q["other"])) in fact]
        sets["fact, all"] = [q for q in ok if q["version"] == "fact"]
        T = {}
        P("| Set | Split | Questions | Pairs | Layers 0–53: selected beats other | Rank selected | Rank other "
          "| Selected − other score [95% over pairs] | Layers 55/57/59: beats | Selected − other at 55, 57, 59 |")
        P("|---|---|---|---|---|---|---|---|---|---|")
        for name, qs in sets.items():
            for split, f in (("all", lambda q: True), ("selected listed first", lambda q: q["selected"] == q["first"]),
                             ("selected listed second", lambda q: q["selected"] == q["second"])):
                items = [(q, per_q(q, sn)) for q in qs if f(q)]
                if not items:
                    P(f"| {name} | {split} | 0 | | | | | | | |")
                    continue
                m, c, npairs = by_pair_ci(items, "diff", bs)
                row = dict(n=len(items), pairs=npairs, beat=mean([x["beat"] for _, x in items]),
                           rank_sel=mean([x["rank_sel"] for _, x in items]),
                           rank_other=mean([x["rank_other"] for _, x in items]), diff=m, diff_ci=c,
                           beat_late=mean([x["beat_late"] for _, x in items]),
                           late={l: mean([x["late"][l] for _, x in items]) for l in (55, 57, 59)})
                T[f"{name}|{split}"] = row
                P(f"| {name} | {split} | {row['n']} | {npairs} | {row['beat']:.2f} | {row['rank_sel']:.1f} | "
                  f"{row['rank_other']:.1f} | {m:+.2f} [{c[0]:+.2f}, {c[1]:+.2f}] | {row['beat_late']:.2f} | "
                  + ", ".join(f"{row['late'][l]:+.2f}" for l in (55, 57, 59)) + " |")
        P()
        P("Paired by pair, order and word (version minus the fact question that selects the same word):\n")
        P("| Comparison | Split | n | Δ share of layers selected beats other [95% over pairs] | Δ selected − other score [95% over pairs] |")
        P("|---|---|---|---|---|")
        PD = {}
        for v in ("own", "useful", "typical"):
            for split, f in (("all", lambda q: True), ("selected listed first", lambda q: q["selected"] == q["first"]),
                             ("selected listed second", lambda q: q["selected"] == q["second"])):
                d = []
                for q in ok:
                    k = (q["pair"], q["first"], q["second"], q["selected"])
                    if q["version"] == v and f(q) and k in fact:
                        a, b = per_q(q, sn), per_q(fact[k], sn)
                        d.append((q, dict(beat=a["beat"] - b["beat"], diff=a["diff"] - b["diff"])))
                if not d:
                    continue
                mb, cb, _ = by_pair_ci(d, "beat", bs)
                md, cd, npairs = by_pair_ci(d, "diff", bs)
                PD[f"{v}|{split}"] = dict(n=len(d), pairs=npairs, beat=mb, beat_ci=cb, diff=md, diff_ci=cd)
                P(f"| {v} − fact | {split} | {len(d)} ({npairs} pairs) | {mb:+.2f} [{cb[0]:+.2f}, {cb[1]:+.2f}] | "
                  f"{md:+.2f} [{cd[0]:+.2f}, {cd[1]:+.2f}] |")
        P()
        out[sn] = dict(sets=T, paired=PD)
    (HERE / "reading_summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    (HERE / "reading_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
