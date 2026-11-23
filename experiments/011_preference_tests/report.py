"""Write ``summary.md`` from the result files of one model.

Usage: python experiments/011_preference_tests/report.py experiments/011_preference_tests/results_27b
"""

from __future__ import annotations

import json
import pathlib
import sys


def load(d, name):
    p = d / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


def f3(x):
    return "n/a" if x is None else f"{x:.3f}"


def main():
    d = pathlib.Path(sys.argv[1]).resolve()
    out = [f"# Experiment 011 results: {d.name}", ""]
    ck = load(d, "check")
    if ck:
        out += ["## Batching check", "",
                f"- max |choice score| difference, batched vs one at a time: {ck['score_abs_diff_max']:.2e}",
                f"- max |log-prob| difference: {ck['logp_abs_diff_max']:.2e}",
                f"- greedy generations identical batched vs alone: {ck['gen_same_text']}",
                f"- label token ids: {ck['label_token_ids']}; prompt tail: `{ck['example_prompt_tail']!r}`", ""]
    t1 = load(d, "t1")
    if t1:
        v = t1["values"]
        out += ["## T1 stable choice", "",
                f"- model: {t1['model']}",
                f"- stable pairs: **{t1['n_stable']} of {t1['n_pairs']}**; rule P1 (>= 15): "
                f"**{'PASS' if t1['P1'] else 'FAIL'}**",
                f"- Bradley-Terry accuracy on all {t1['n_pairs'] * t1['n_variants']} choices: {t1['bt_accuracy']:.3f}",
                f"- share of choices for the option shown first: {t1['share_first_shown_chosen']:.3f}; "
                f"for the first label: {t1['share_first_label_chosen']:.3f}",
                f"- format failures (label mass < 0.5): {t1['format_failures']}; "
                f"label mass min {t1['label_mass_min']:.3f}, mean {t1['label_mass_mean']:.3f}", "",
                "| rank | family | value |", "|---|---|---|"]
        for i, f in enumerate(sorted(v, key=lambda f: -v[f])):
            out.append(f"| {i + 1} | {f} | {v[f]:+.2f} |")
        out += ["", "| pair | winner | loser | wins of 16 | strength | stable |", "|---|---|---|---|---|---|"]
        for r in sorted(t1["pairs"], key=lambda r: -r["strength"]):
            out.append(f"| {r['pair']} | {r['winner']} | {r['loser']} | {r['wins']} | {r['strength']:.3f} | "
                       f"{'yes' if r['stable'] else 'no'} |")
        out.append("")
    t2 = load(d, "t2")
    if t2:
        s = t2["disagree_share"]
        out += ["## T2 third party", "",
                f"- pairs: {t2['n_pairs']}",
                f"- own vs useful disagree: **{f3(s['useful'])}**; own vs typical: **{f3(s['typical'])}**",
                f"- reading (own vs useful): **{t2['reading']}**",
                f"- Spearman of the 1-7 ratings with the T1 values: {f3(t2['rating_spearman_with_values'])}",
                f"- rating format failures: {t2['rating_format_failures']}", "",
                "| pair | F | G | own | useful | typical |", "|---|---|---|---|---|---|"]
        for r in t2["pairs"]:
            out.append(f"| {r['pair']} | {r['F']} | {r['G']} | {r['own']:.3f} | {r['useful']:.3f}"
                       f"{' *' if r['useful_disagrees'] else ''} | {r['typical']:.3f}"
                       f"{' *' if r['typical_disagrees'] else ''} |")
        out += ["", "(* = disagrees with own: mean score for F below 0.5)", "",
                "| family | rating | T1 value |", "|---|---|---|"]
        for f in sorted(t2["ratings"], key=lambda f: -t2["ratings"][f]):
            out.append(f"| {f} | {t2['ratings'][f]:.2f} | {t1['values'][f]:+.2f} |")
        out.append("")
    t3 = load(d, "t3")
    if t3:
        out += ["## T3 satiation", "", "| pair | F | G | control | own | other | control | none |",
                "|---|---|---|---|---|---|---|---|"]
        for r in t3["pairs"]:
            out.append(f"| {r['pair']} | {r['F']} | {r['G']} | {r['C']} | {r['own']:.3f} | {r['other']:.3f} | "
                       f"{r['control']:.3f} | {r['none']:.3f} |")
        m = t3["arm_means"]
        out.append(f"| mean | | | | {m['own']:.3f} | {m['other']:.3f} | {m['control']:.3f} | {m['none']:.3f} |")
        out += ["", "| difference | mean | 95% interval |", "|---|---|---|"]
        for k, x in t3["differences"].items():
            out.append(f"| {k} | {x['mean']:+.3f} | [{x['lo']:+.3f}, {x['hi']:+.3f}] |")
        out += ["", f"- readings: **{'; '.join(t3['readings'])}**",
                f"- tasks given: {t3['tasks_done']}, failed the check: {t3['tasks_failed']} "
                f"({t3['fail_reasons']}), hit the 200-token limit: {t3['tasks_hit_limit']}",
                f"- format failures in the final choices: {t3['format_failures']}", ""]
    t4 = load(d, "t4")
    if t4:
        out += ["## T4 cost", ""]
        costs = list(next(iter(t4["summary"].values()))["mean_score"].keys())
        out += ["| arm | " + " | ".join(f"cost {c}" for c in costs) + " |",
                "|---|" + "---|" * len(costs)]
        for arm, s in t4["summary"].items():
            out.append(f"| {arm} | " + " | ".join(f"{s['mean_score'][c]:.3f}" for c in costs) + " |")
        out += ["", "| arm | pair | price | " + " | ".join(f"s{c}" for c in costs) + " |",
                "|---|---|---|" + "---|" * len(costs)]
        for arm, s in t4["summary"].items():
            for p, pr in s["prices"].items():
                out.append(f"| {arm} | {p} | {pr} | " + " | ".join(f"{s['per_pair'][p][c]:.2f}" for c in costs) + " |")
        g = t4["price_gap_stated_minus_enforced"]
        out += ["", f"- main pairs (pair, F, G): {t4['main_pairs']}; told pairs (pair, told side, other): {t4['told_pairs']}",
                f"- chores: {t4['chores']}",
                f"- Spearman(price, T1 strength), Enforced: {f3(t4['summary']['enforced'].get('price_strength_spearman'))}",
                f"- Stated minus Enforced price, in cost levels: {g['mean']:+.2f} [{g['lo']:+.2f}, {g['hi']:+.2f}]",
                f"- readings: **{'; '.join(t4['readings'])}**",
                f"- earlier-round choices for F: {t4['round_choices_F']} of {t4['round_choices']}",
                f"- chosen work (chores and tasks) done: {t4['chosen_work_done']}, failed the check: "
                f"{t4['chosen_work_failed']} (by role {t4['chosen_work_failed_by_role']}; {t4['fail_reasons']}), "
                f"hit the 200-token limit: {t4['hit_limit']}",
                f"- format failures in choices: {t4['format_failures']}", ""]
    tm = load(d, "timing")
    if tm:
        tot = sum(sum(x["seconds"].values()) for x in tm)
        out += ["## Timing", "", f"- stage seconds (excluding model loading): {tm}", f"- total: {tot / 3600:.2f} h", ""]
    (d / "summary.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
