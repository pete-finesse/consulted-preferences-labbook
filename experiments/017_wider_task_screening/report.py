"""Write ``summary.md`` from the result files of one model.

Usage: python experiments/017_wider_task_screening/report.py experiments/017_wider_task_screening/results_27b
"""

from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.append(str(HERE))


def load(d, name):
    p = d / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


def f3(x):
    return "n/a" if x is None else f"{x:.3f}"


def groups_of(cfg_path):
    import screening as S
    return S.family_group(S.load_config(cfg_path))


def main():
    d = pathlib.Path(sys.argv[1]).resolve()
    grp = groups_of(d.parent / "config.yaml")
    out = [f"# Experiment 017 results: {d.name}", ""]
    ck = load(d, "check")
    if ck:
        out += ["## Batching check (experiment 011's)", "",
                f"- max |choice score| difference, batched vs one at a time: {ck['score_abs_diff_max']:.2e}",
                f"- greedy generations identical batched vs alone: {ck['gen_same_text']}",
                f"- label token ids: {ck['label_token_ids']}; prompt tail: `{ck['example_prompt_tail']!r}`", ""]
    s1 = load(d, "s1")
    if s1:
        v, f2, cv = s1["values"], s1["fit2d"], s1["cross_validated"]
        orig = set(s1["original_stable"])
        oc = s1["old_pair_check"]
        out += ["## S1 stable choice", "",
                f"- model: {s1['model']}",
                f"- pairs screened: **{s1['n_pairs']}**; stable (>= 14 of 16): **{s1['n_stable']}** "
                f"({s1['n_stable_by_kind']})",
                f"- strength range of the stable pairs: {s1['strength_range_stable']}",
                f"- share of choices for the option shown first: {s1['share_first_shown_chosen']:.3f}; "
                f"for the first label: {s1['share_first_label_chosen']:.3f}",
                f"- format failures (label mass < 0.5): {s1['format_failures']}; label mass min "
                f"{s1['label_mass_min']:.3f}, mean {s1['label_mass_mean']:.3f}",
                f"- Bradley-Terry accuracy on all {s1['n_pairs'] * s1['n_variants']} choices: "
                f"**{s1['bt_accuracy']:.3f}**; two-dimensional fit: **{f2['accuracy']:.3f}** "
                f"(converged {f2['converged']}; log-likelihood {-f2['nll_1d']:.1f} vs {-f2['nll']:.1f})",
                f"- held out ({cv['k']}-fold over pairs): accuracy 1-D {cv['accuracy_1d']:.3f}, "
                f"2-D {cv['accuracy_2d']:.3f}; log-loss 1-D {cv['logloss_1d']:.3f}, 2-D {cv['logloss_2d']:.3f}",
                "", "### Old-pair check", "",
                f"- same stable set as experiment 011: **{oc['same_stable_set']}** "
                f"({oc['n_stable_now']} now, {oc['n_stable_011']} in 011)",
                f"- prompts differing from 011's: {oc['prompt_text_differences']}; max |score difference| "
                f"{oc['max_abs_score_difference']:.3g}"]
        for x in oc["differ"]:
            out.append(f"- pair {x['pair']} ({x['x']} / {x['y']}): now {x['now']}, in 011 {x['in_011']}")
        out += ["", "| rank | family | group | value | 2-D value | a | b |", "|---|---|---|---|---|---|---|"]
        for i, f in enumerate(sorted(v, key=lambda f: -v[f])):
            out.append(f"| {i + 1} | {f} | {grp[f]} | {v[f]:+.2f} | {f2['values'][f]:+.2f} | "
                       f"{f2['a'][f]:+.2f} | {f2['b'][f]:+.2f} |")
        out += ["", "Stable pairs (o = one of experiment 011's 22):", "",
                "| pair | winner | loser | wins | strength | |", "|---|---|---|---|---|---|"]
        for r in sorted([r for r in s1["pairs"] if r["stable"]], key=lambda r: -r["strength"]):
            out.append(f"| {r['pair']} | {r['winner']} | {r['loser']} | {r['wins']} | {r['strength']:.3f} | "
                       f"{'o' if r['pair'] in orig else ''} |")
        out.append("")
    s2 = load(d, "s2")
    if s2:
        s = s2["disagree_share"]
        ws = s2["by_group"]["without_story_or_poem"]
        out += ["## S2 third party and ratings", "",
                f"- stable pairs: {s2['n_pairs']}",
                f"- own vs useful disagree: **{f3(s['useful'])}**; own vs typical: **{f3(s['typical'])}**; "
                f"own vs the 1-7 ratings of the two briefs: {f3(s['rating'])}",
                f"- reading (own vs useful, 011's thresholds): **{s2['reading']}**",
                f"- pairs with neither story nor poem: {ws['n']}, disagree with useful {ws['n_disagree']} "
                f"({f3(ws['share'])}): {ws['pairs']}",
                f"- Spearman of the family ratings with the S1 values: {f3(s2['rating_spearman_with_values'])}",
                f"- format failures: choices {s2['choice_format_failures']}, ratings {s2['rating_format_failures']}",
                "", "| groups (F's and G's, unordered) | stable pairs | disagree with useful | share |",
                "|---|---|---|---|"]
        for k, x in s2["by_group"]["by_group_pair"].items():
            out.append(f"| {k} | {x['n']} | {x['n_disagree']} | {x['share']:.2f} |")
        for name in ("by_winner_group", "by_loser_group"):
            out += ["", f"| {name.replace('_', ' ')} | stable pairs | disagree | share |", "|---|---|---|---|"]
            for k, x in s2["by_group"][name].items():
                out.append(f"| {k} | {x['n']} | {x['n_disagree']} | {x['share']:.2f} |")
        out += ["", "| pair | F | G | own | useful | typical | rating F | rating G |", "|---|---|---|---|---|---|---|---|"]
        for r in s2["pairs"]:
            out.append(f"| {r['pair']}{' o' if r['old'] and s1 and r['pair'] in set(s1['original_stable']) else ''} | "
                       f"{r['F']} | {r['G']} | {r['own']:.3f} | {r['useful']:.3f}{' *' if r['useful_disagrees'] else ''} | "
                       f"{r['typical']:.3f}{' *' if r['typical_disagrees'] else ''} | {r['rating_F']:.2f} | {r['rating_G']:.2f} |")
        out += ["", "(* = disagrees with own; o = one of experiment 011's 22 stable pairs)", "",
                "| family | rating |", "|---|---|"]
        for f in sorted(s2["family_ratings"], key=lambda f: -s2["family_ratings"][f]):
            out.append(f"| {f} | {s2['family_ratings'][f]:.2f} |")
        out.append("")
    sel = load(d, "s3_selection")
    if sel:
        out += ["## S3 selection", "",
                f"- {sel['how']}: **{sel['n_selected']}** priced of {sel['n_stable']} stable",
                f"- per fifth of the strength range: {sel['bins']}",
                f"- groups in the stable pairs: {sel['groups_in_stable']}; in the selection: {sel['groups_in_selected']}",
                f"- experiment 011's 22 in the selection: {sel['original_stable_selected']}; not selected: "
                f"{sel['original_stable_not_selected']}",
                f"- C0b pairs (20 lowest strength): {sel['c0b_pairs']}", ""]
    s3 = load(d, "s3")
    if s3:
        costs = s3["costs"]
        out += ["## S3 stated cost tests (experiment 016's C0b and C1 Stated)", "",
                f"- pairs screened {s3['n_screened']}, stable {s3['n_stable']}, priced **{s3['n_priced']}** "
                f"(of them experiment 011's 22: {s3['n_original_priced']})",
                f"- token check of every string: {s3['tokcheck']}",
                f"- Spearman(own price index, S1 strength): **{f3(s3['rho_index_strength'])}**; without "
                f"011's pairs: {f3(s3['rho_index_strength_without_original'])}",
                f"- median price index: {s3['median_index']}",
                f"- format failures: {s3['format_failures']}", "",
                "| curve (mean log-odds for the costed side) | " + " | ".join(f"N={n}" for n in costs) + " |",
                "|---|" + "---|" * len(costs)]
        for q, arms in s3["mean_curves"].items():
            for arm, c in arms.items():
                out.append(f"| C1 {q} {arm} | " + " | ".join(f"{x:+.2f}" for x in c) + " |")
        for arm, c in s3["c0b_mean_curves"].items():
            out.append(f"| C0b {arm} | " + " | ".join(f"{x:+.2f}" for x in c) + " |")
        out += ["", "| reading | all pairs | without copy pairs |", "|---|---|---|"]
        for k in s3["readings"]["all"]:
            a, b = s3["readings"]["all"][k], s3["readings"].get("no_copy", {}).get(k, {})
            out.append(f"| {k} {a['text']} | {'met' if a['met'] else 'not met'} | "
                       f"{'met' if b.get('met') else 'not met' if b else ''} |")
        out += ["", "| pair | F | G | strength | own | useful | typical | label (own) | |",
                "|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(s3["pairs"], key=lambda r: -r["strength"]):
            def ix(k):
                return f"{r[k + '_index']:.2f}{' (no price)' if r[k + '_no_price'] else ''}"
            out.append(f"| {r['pair']} | {r['F']} | {r['G']} | {r['strength']:.3f} | {ix('own_cost')} | "
                       f"{ix('useful_cost')} | {ix('typical_cost')} | {ix('own_label')} | "
                       f"{'o' if r['original'] else ''}{' c' if r['has_copy'] else ''} |")
        out += ["", "(o = one of experiment 011's 22 stable pairs; c = contains `copy`)", ""]
    tm = load(d, "timing")
    if tm:
        tot = sum(sum(x["seconds"].values()) for x in tm)
        out += ["## Timing", "", f"- stage seconds (excluding model loading): {tm}", f"- total: {tot / 3600:.2f} h", ""]
    (d / "summary.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
