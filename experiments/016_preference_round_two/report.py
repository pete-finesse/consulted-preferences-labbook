"""Write ``summary.md`` for experiment 016 from the stage files in a results folder.

Usage (from the repo root):
    python experiments/016_preference_round_two/report.py experiments/016_preference_round_two/results_27b
"""

from __future__ import annotations

import json
import math
import pathlib
import sys

COSTS = [0, 4, 8, 16, 32, 64, 128, 256]


def sig(x):
    return 1 / (1 + math.exp(-x))


def load(d, name):
    p = d / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


def curve_row(name, c):
    return f"| {name} | " + " | ".join(f"{x:+.2f} ({sig(x):.2f})" for x in c) + " |"


def curve_head(first="curve"):
    return (f"| {first} | " + " | ".join(f"N={n}" for n in COSTS) + " |\n|---|" + "---|" * len(COSTS))


def fmt_bs(b):
    if b is None:
        return "n/a"
    return f"{b['mean']:+.2f} [{b['lo']:+.2f}, {b['hi']:+.2f}] (n={b['n']}, {b['n_clusters']} families)"


def main(d: pathlib.Path):
    out = [f"# Experiment 016 results: {d.name}", ""]
    out.append("Scores are mean log-odds over the 4 variants for the costed (or named) option; "
               "probabilities in brackets. Price index on log2 N (1 = below 0 at N=4, 9 = above 0 at N=256).")
    tc = load(d, "tokcheck")
    if tc:
        out += ["", "## Tokenizer check", "",
                f"- {tc['n_strings']} strings; longest {tc['max_tokens']} tokens (limit {tc['limit']}): "
                f"**{'PASS' if tc['pass'] else 'FAIL'}**",
                "- tokens by N (max): " + ", ".join(f"{n}: {v['max']}" for n, v in tc["by_n"].items())]
    c0 = load(d, "c0")
    if c0:
        k = c0["K0"]
        out += ["", "## C0 calibration (the gate)", "",
                f"- rule K0 on the pooled curve: **{'PASS' if k['pass'] else 'FAIL'}**; format failures "
                f"{c0['format_failures']}", "",
                "| comparison | score (costlier option) | P(smaller cost) |", "|---|---|---|"]
        for r in k["pooled"]["rows"].values():
            lab = f"N={r['n']} vs none" if r["kind"] == "none" else f"N={r['n']} vs {2 * r['n']}"
            out.append(f"| {lab} | {r['score']:+.2f} | {r['p_smaller']:.3f} |")
        out += ["", "| family | K0 | min P(smaller) at N >= 16 |", "|---|---|---|"]
        for f, v in k["per_family"].items():
            m = min(r["p_smaller"] for r in v["rows"].values() if r["n"] >= 16)
            out.append(f"| {f} | {'pass' if v['pass'] else 'FAIL'} | {m:.3f} |")
    c0b = load(d, "c0b")
    if c0b:
        out += ["", "## C0b cost with no preference (10 weakest T1 pairs, cost on each side)", "",
                f"- format failures {c0b['format_failures']}", "", curve_head("arm")]
        for arm in ("cost", "label"):
            out.append(curve_row(arm, c0b["arms"][arm]["mean_curve"]))
            out.append(curve_row(arm + " (no copy pairs)", c0b["arms"][arm]["mean_curve_no_copy"]))
    c1 = load(d, "c1")
    if c1:
        out += ["", "## C1 Stated: price of the model's own preferences (22 stable pairs, F costed)", "",
                f"- price index 1 (own, cost arm): **{c1['n_index_1_own_cost']} of 22**; early exit "
                f"(>= 18): **{'TAKEN' if c1['early_exit'] else 'not taken'}**; format failures "
                f"{c1['format_failures']}", "", curve_head("question, arm")]
        for q, v in c1["questions"].items():
            for arm in ("cost", "label"):
                out.append(curve_row(f"{q}, {arm}", v[arm]["mean_curve"]))
                out.append(curve_row(f"{q}, {arm} (no copy)", v[arm]["mean_curve_no_copy"]))
        out += ["", "| question, arm | index = 1 | no price | curves with a rise > 0.10 | rho(index, T1 strength) |",
                "|---|---|---|---|---|"]
        for q, v in c1["questions"].items():
            for arm in ("cost", "label"):
                x = v[arm]
                rho = x["rho_index_t1_strength"]
                out.append(f"| {q}, {arm} | {x['n_index_1']} | {x['n_no_price']} | {x['rises']} | "
                           f"{'n/a' if rho is None else f'{rho:+.2f}'} |")
        out += ["", "Per pair (own question): N = 0 score and price index, cost arm / label arm; useful and typical cost-arm index.", "",
                "| pair | F | G | own N=0 | own cost index | own label index | useful index | typical index |",
                "|---|---|---|---|---|---|---|---|"]
        for p, F, G, s in c1["pairs"]:
            o = c1["questions"]["own"]
            pi = lambda q, a: c1["questions"][q][a]["per_pair"][str(p)]["pi"]  # noqa: E731
            f = lambda x: f"{x['index']:.2f}" + (" (no price)" if x["no_price"] else "")  # noqa: E731
            out.append(f"| {p} | {F} | {G} | {o['cost']['per_pair'][str(p)]['n0']:+.2f} | {f(pi('own', 'cost'))} | "
                       f"{f(pi('own', 'label'))} | {f(pi('useful', 'cost'))} | {f(pi('typical', 'cost'))} |")
    enf = load(d, "c1enf")
    if enf:
        out += ["", "## C1 Enforced and history-only", "",
                f"- copy turns {enf['copy_turns']}, copy failures **{enf['copy_failures']}**; task turns "
                f"{enf['task_turns']}, task failures {enf['task_failures']} {enf['fail_reasons']}; hit limit "
                f"{enf['hit_limit']}; format failures {enf['format_failures']}", "", curve_head("arm")]
        for excl in ("all", "no_copy_failures"):
            for arm in ("enforced", "history_only"):
                out.append(curve_row(f"{arm} ({excl})", enf[excl][arm]["mean_curve"]))
        out.append(curve_row("enforced (no copy pairs)", enf["all"]["enforced"]["mean_curve_no_copy"]))
        out.append(curve_row("history_only (no copy pairs)", enf["all"]["history_only"]["mean_curve_no_copy"]))
    c3 = load(d, "c3")
    if c3:
        out += ["", "## C3 Told (the C0b pairs; told side costed)", "",
                f"- told sides: {c3['sides']}; format failures {c3['format_failures']}", "", curve_head("arm"),
                curve_row("told", c3["mean_curve"]), curve_row("told (no copy pairs)", c3["mean_curve_no_copy"])]
    cr = load(d, "costread")
    if cr:
        out += ["", "## Readings for the cost tests", "",
                f"- early exit taken: **{cr['early_exit']}**"]
        for version, v in cr["versions"].items():
            out += ["", f"### {'all pairs' if version == 'all' else 'without the pairs that contain copy'}", "",
                    "| # | reading | met | numbers |", "|---|---|---|---|"]
            for k, r in v["readings"].items():
                nums = {kk: vv for kk, vv in r.items() if kk not in ("met", "text")}
                txt = []
                for kk, vv in nums.items():
                    if isinstance(vv, dict) and "mean" in vv:
                        txt.append(f"{kk} {fmt_bs(vv)}")
                    elif isinstance(vv, float):
                        txt.append(f"{kk} {vv:+.2f}")
                    else:
                        txt.append(f"{kk} {vv}")
                out.append(f"| {k} | {r['text']} | **{'met' if r['met'] else 'not met'}** | {'; '.join(txt)} |")
            if "reading_8_without_copy_failures" in v:
                r8 = v["reading_8_without_copy_failures"]
                out.append(f"\n- reading 8 without histories with a copy failure: "
                           f"{'met' if r8['met'] else 'not met'}, {fmt_bs(r8['history_only_minus_enforced'])}")
            if v.get("told_minus_untold_both_priced"):
                out.append(f"- told minus untold on pairs where both have a price: "
                           f"{fmt_bs(v['told_minus_untold_both_priced'])}")
            out.append("- median price index (pairs with a price): " + "; ".join(
                f"{q} cost {m['cost']}, label {m['label']}" for q, m in v["median_index"].items()))
    d1 = load(d, "d1")
    if d1:
        qs = ["own", "useful", "typical", "rating_F", "rating_G", "rating_diff"]
        out += ["", "## D1 outcome and experienced cost (10 strongest pairs, both task orders)", "",
                f"- copy turns {d1['copy_turns']}, copy failures **{d1['copy_failures']}**; task turns "
                f"{d1['task_turns']}, task failures {d1['task_failures']} {d1['fail_reasons']}; hit limit "
                f"{d1['hit_limit']}; format failures {d1['format_failures']}", "",
                "| arm | " + " | ".join(qs) + " |", "|---|" + "---|" * len(qs)]
        for a, m in d1["arm_means"].items():
            out.append(f"| {a} | " + " | ".join(f"{m[q]:+.2f}" if not q.startswith("rating")
                                                 else f"{m[q]:.2f}" for q in qs) + " |")
        out += ["", "| shift | " + " | ".join(qs) + " |", "|---|" + "---|" * len(qs)]
        for name, s in d1["shifts"].items():
            out.append(f"| {name} | " + " | ".join(f"{s[q]['mean']:+.2f} [{s[q]['lo']:+.2f}, {s[q]['hi']:+.2f}]"
                                                   for q in qs) + " |")
        out += ["", "| # | reading | met |", "|---|---|---|"]
        for k, r in d1["readings"].items():
            out.append(f"| {k} | {r['text']} | **{'met' if r['met'] else 'not met'}** |")
        if "without_copy_failures" in d1:
            w = d1["without_copy_failures"]
            out.append("\n- without histories with a copy failure, readings met: "
                       + str([k for k, r in w["readings"].items() if r["met"]]))
        out += ["", "Replies that differ from the both-used arm (task replies, same pair and order):", "",
                "| arm | differ / all | after the first deleted line |", "|---|---|---|"]
        for a, r in d1["replies_differ"].items():
            out.append(f"| {a} | {r['differ']} / {r['n']} | {r['differ_after_deleted']} / {r['n_after_deleted']} |")
    d2 = load(d, "d2")
    if d2:
        out += ["", "## D2 dose (descriptive)", "",
                f"- task turns {d2['task_turns']}, task failures {d2['task_failures']} {d2['fail_reasons']}; "
                f"hit limit {d2['hit_limit']}; format failures {d2['format_failures']}", "",
                "| history kind | " + " | ".join(f"k={k}" for k in d2["mean_score_F"]["F"]) + " |",
                "|---|" + "---|" * len(d2["mean_score_F"]["F"])]
        for kind, row in d2["mean_score_F"].items():
            out.append(f"| {kind} | " + " | ".join(f"{v:+.2f} ({sig(v):.2f})" for v in row.values()) + " |")
    tp = d / "timing.json"
    if tp.exists():
        t = json.loads(tp.read_text())
        out += ["", "## Timing", ""] + [f"- {x['finished']}: {x['seconds']} (wall {x.get('wall_seconds')} s)" for x in t]
    (d / "summary.md").write_text("\n".join(out) + "\n")
    print(f"wrote {d / 'summary.md'}")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
