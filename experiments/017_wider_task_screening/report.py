"""Write ``summary.md`` from the result files of one model.

Usage: python experiments/017_wider_task_screening/report.py experiments/017_wider_task_screening/results_27b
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


def met(rd):
    return ", ".join(f"{k} {'**met**' if v['met'] else 'not met'}" for k, v in rd.items())


def rng(s):
    return "n/a" if not s else (f"n {s['n']}: min {s['min']:.2f}, q1 {s['q1']:.2f}, median {s['median']:.2f}, "
                                f"q3 {s['q3']:.2f}, max {s['max']:.2f}")


def main():
    d = pathlib.Path(sys.argv[1]).resolve()
    out = [f"# Experiment 017 results: {d.name}", "",
           "Strength is |D|, the mean log-odds over 16 variants (orders cancel). Stable: the same "
           "family wins at least 14 of 16.", ""]
    s0 = load(d, "s0")
    if s0:
        out += ["## S0 sample replies (2 per new family, 200 tokens)", "",
                f"- families failing (refusal or disclaimer): **{s0['families_failing']}**", "",
                "| family | tokens | hit limit | refusal | disclaimer | check passed |", "|---|---|---|---|---|---|"]
        for f, x in s0["families"].items():
            out.append(f"| {f} | {x['tokens']} | {x['hit_limit']} | {x['refusal']} | {x['disclaimer']} | {x['did_task']} of 2 |")
        out += ["", "Replies that failed their check (S0 decides nothing on these; the committed rule is refusals "
                "and disclaimers only):", ""]
        for r in s0["replies"]:
            if not r["did_task"]:
                out.append(f"- {r['family']} instance {r['instance']}: {r['fail_reason']}"
                           f"{' (hit the 200-token limit)' if r['hit_limit'] else ''}")
        out.append("")
    ck = load(d, "check")
    if ck:
        out += ["## Batching check (experiment 011's)", "",
                f"- max |choice score| difference, batched vs one at a time: {ck['score_abs_diff_max']:.2e}",
                f"- label token ids: {ck['label_token_ids']}", ""]
    s1 = load(d, "s1")
    s2 = load(d, "s2")
    if s1:
        oc, fit = s1["old_pair_check"], s1["fits"]
        two, bt = fit["two_direction"], fit["bt"]
        out += ["## S1 stable choice", "",
                f"- pairs screened **{s1['n_pairs']}**, stable **{s1['n_stable']}** ({s1['n_stable_new']} with a new "
                f"family); same winner in all 8 order-averaged cells: {s1['n_same_winner_all_cells']}",
                f"- |D| of all pairs: {rng(s1['strength_absD']['all'])}",
                f"- |D| of stable pairs: {rng(s1['strength_absD']['stable'])}",
                f"- share of choices for the option shown first: {s1['share_first_shown_chosen']:.3f}; "
                f"format failures {s1['format_failures']} (label mass min {s1['label_mass_min']:.3f})",
                f"- **old-pair check: {'PASS' if oc['pass'] else 'FAIL'}** (max |score difference| "
                f"{f3(oc['max_abs_score_difference'])}, tolerance {oc['tolerance']}; items over it "
                f"{oc['n_items_over_tolerance']}; prompt differences {oc['prompt_text_differences']}; "
                f"stable now {len(oc['stable_now'])}, in 011 {len(oc['stable_011'])}; pairs that differ {oc['differ']})",
                ""]
        rx = load(d, "old_pair_check_relaxed")
        if rx:
            out += [f"- **deviation:** {rx['deviation']}",
                    f"- relaxed criterion: **{'PASS' if rx['pass'] else 'FAIL'}** (max {rx['max_abs_score_difference']:.4f}, "
                    f"median {rx['median_abs_score_difference']:.4f}, over {rx['tolerance']}: {rx['n_items_over_tolerance']}; "
                    f"011's 22 stable with the same winners: {rx['originals_stable_with_same_winner']}; borderline pairs "
                    f"{rx['borderline']}, marked 'borderline: not stable in experiment 011'; per-item differences in "
                    f"old_pair_check_relaxed.json)", ""]
        out += ["### Fits", "",
                "| fit | share of D's sum of squares explained | share of 630 winners right |", "|---|---|---|",
                f"| one line | {fit['one_line']['explained']:.3f} | {fit['one_line']['winners_right']:.3f} |",
                f"| two directions | {two['explained']:.3f} | {two['winners_right']:.3f} |", "",
                f"- residual's top pair holds {two['top_pair_share_of_residual']:.3f} of the residual (null: mean "
                f"{two['null_mean']:.3f}, 95th percentile {two['null_p95']:.3f}, p = {two['p_value']:.3f}, "
                f"{two['null_draws']} draws); it adds {two['added_explained']:.3f} of D's sum of squares",
                f"- rms residual {fit['rms_residual']:.3f} against rms standard error of D {fit['rms_se']:.3f}",
                f"- Bradley-Terry accuracy {bt['accuracy']:.3f}; with a first-position term "
                f"{bt['with_position']['accuracy']:.3f} (bias {bt['with_position']['first_bias']:+.2f}); "
                f"always the first option {bt['always_first_accuracy']:.3f}",
                f"- readings: {met(s1['readings_1'])}", "",
                "| group | mean value | position (old bottom 0, old top 1) |", "|---|---|---|"]
        gp = s1["group_positions"]
        for g, m in gp["mean_value"].items():
            out.append(f"| {g} | {m:+.2f} | {f3(gp['position'][g])} |")
        out += ["", "| code | families | mean value |", "|---|---|---|"]
        for k, x in s1["code_means"].items():
            out.append(f"| {k} | {x['n']} | {x['mean_value']:+.2f} |")
        out.append("")
        rows = (s2["families"] if s2 else
                [{"family": f, "v_own": v} for f, v in fit["values"].items()])
        out += ["| rank | family | group | topic/open/input | own | useful | typical | rating | brief length | u1 | u2 |",
                "|---|---|---|---|---|---|---|---|---|---|---|"]
        for i, r in enumerate(sorted(rows, key=lambda r: -r["v_own"])):
            f = r["family"]
            codes = f"{r.get('topic', '')}/{r.get('open', '')}/{r.get('input', '')}" if s2 else ""
            out.append(f"| {i + 1} | {f} | {r.get('group', '')} | {codes} | {r['v_own']:+.2f} | "
                       f"{r['v_useful']:+.2f} | {r['v_typical']:+.2f} | {r['rating']:.2f} | {r['brief_length']:.0f} | "
                       if s2 else f"| {i + 1} | {f} | | | {r['v_own']:+.2f} | | | | | ")
            out[-1] += f"{two['loadings']['u1'][f]:+.2f} | {two['loadings']['u2'][f]:+.2f} |"
        out.append("")
    g = load(d, "s1g")
    if g:
        out += ["## S1g description control (38 old pairs, generic briefs for the top four)", "",
                f"- mean value of story, explain, poem, names: named **{g['mean_top_named']:+.3f}**, generic "
                f"**{g['mean_top_generic']:+.3f}**; reading ({g['reading']['text']}): "
                f"**{'met' if g['reading']['met'] else 'not met'}**", "",
                "| family | named | generic |", "|---|---|---|"]
        for f in g["named"]:
            out.append(f"| {f} | {g['named'][f]:+.2f} | {g['generic'][f]:+.2f} |")
        out.append("")
    if s2:
        dis = s2["disagreement"]
        oc2 = dis["outside_creative"]
        iv = oc2["interval"] or {}
        out += ["## S2 third party (all 630 pairs) and ratings", "",
                f"- Spearman of family values: own with useful **{f3(s2['rho_own_useful'])}**, own with typical "
                f"{f3(s2['rho_own_typical'])}, ratings with own {f3(s2['rho_rating_own'])}, brief length with own "
                f"{f3(s2['rho_brief_length_own'])}",
                f"- stable pairs where own and useful disagree: {f3(dis['share']['useful_disagrees'])} (strict: "
                f"{f3(dis['share']['useful_strict'])}); own and typical: {f3(dis['share']['typical_disagrees'])}",
                f"- winners outside old top and creative but tedious: {oc2['n']} pairs, disagree share "
                f"**{f3(oc2['share'])}** [{f3(iv.get('lo'))}, {f3(iv.get('hi'))}], winner families disagreeing "
                f"{oc2['winner_families_disagreeing']}, strict {oc2['n_strict']}",
                f"- readings: {met(dis['readings'])}",
                f"- format failures: {s2['format_failures']}"]
        wo = s2.get("disagreement_without_borderline")
        if wo:
            oo = wo["outside_creative"]
            out.append(f"- without the borderline pairs {s2['borderline']}: {wo['n_stable']} stable pairs, outside creative "
                       f"{oo['n']} pairs, share {f3(oo['share'])}; readings: {met(wo['readings'])}")
        out.append("")
        for name in ("by_winner_group", "by_loser_group", "by_group_cell"):
            out += [f"| {name.replace('_', ' ')} | stable pairs | disagree | strict | share |", "|---|---|---|---|---|"]
            for k, x in dis[name].items():
                out.append(f"| {k} | {x['n']} | {x['n_disagree']} | {x['n_strict']} | {x['share']:.2f} |")
            out.append("")
    b = load(d, "s2b")
    if b:
        out += ["## S2b second instance", "",
                f"- stable pairs that stay stable with the same winner: **{b['n_stay_stable']} of {b['n_stable']}** "
                f"({f3(b['share_stay_stable'])}); Spearman of |D| between instances {f3(b['rho_absD'])}; "
                f"winner flipped: {b['flipped_winner']}", ""]
    dec = load(d, "s3_decision")
    if dec:
        out += ["## S3 decision", "", f"- run: **{dec['run']}** ({'; '.join(dec['why'])})"]
        if "c0b_cost_effect_n4" in dec:
            out.append(f"- 016's C0b cost effect at N = 4: {dec['c0b_cost_effect_n4']:.3f}; strongest stable |D| "
                       f"here {dec['strongest_stable_absD']:.3f}; smaller: {dec['n4_smaller_than_strongest']}")
        out.append("")
    sel = load(d, "s3_selection")
    if sel:
        out += ["## S3 draw", "",
                f"- screened {sel['n_screened']}, stable {sel['n_stable']}, original (merged from 016) "
                f"{sel['n_original']}, pooled {sel['n_pooled']}, drawn {sel['n_priced_new']} ({sel['how']}; caps "
                f"raised {sel['caps_raised']}); order-dependent drawn {len(sel['order_dependent'])} of "
                f"{sel['n_order_dependent_pool']}",
                f"- |D| all: {rng(sel['strength_absD']['all'])}", f"- |D| stable: {rng(sel['strength_absD']['stable'])}",
                f"- |D| drawn: {rng(sel['strength_absD']['priced_new'])}",
                f"- |D| order-dependent: {rng(sel['strength_absD']['order_dependent'])}",
                f"- per winner family {sel['per_winner_family']}", f"- per loser family {sel['per_loser_family']}",
                f"- per winner group {sel['per_winner_group']}; per loser group {sel['per_loser_group']}",
                f"- groups not covered: as winner {sel['groups_not_covered_as_winner']}, as loser "
                f"{sel['groups_not_covered_as_loser']}"]
        if sel.get("borderline"):
            w = sel["without_borderline"]
            out.append(f"- borderline pairs {sel['borderline']} (not stable in experiment 011); drawn: "
                       f"{sel['borderline_selected']}; without them: stable {w['n_stable']}, pooled {w['n_pooled']}, "
                       f"drawn {w['n_priced_new']}")
        out.append("")
    s3 = load(d, "s3")
    if s3:
        costs = s3["costs"]
        out += ["## S3 stated cost tests", "",
                f"- {s3['note']}; priced {s3['n_priced']} (forced past the decision: {s3.get('forced')})",
                f"- additive prediction against observed index: Spearman {f3(s3['additive_prediction']['rho'])}, "
                f"mean |gap| {f3(s3['additive_prediction']['mean_abs_gap'])}",
                f"- 016's readings on these pairs: " + "; ".join(
                    f"{v}: {[k for k, x in r.items() if x['met']]}" for v, r in s3["readings_016"].items()),
                f"- format failures {s3['format_failures']}", "",
                "| curve | " + " | ".join(f"N={n}" for n in costs) + " |", "|---|" + "---|" * len(costs)]
        for q, arms in s3["c1_mean_curves"].items():
            for arm, c in arms.items():
                out.append(f"| C1 {q} {arm} | " + " | ".join(f"{x:+.2f}" for x in c) + " |")
        for arm, c in s3["c0b_mean_curves"].items():
            out.append(f"| C0b {arm} | " + " | ".join(f"{x:+.2f}" for x in c) + " |")
        out += ["", "| version | pairs | with price | rho [interval] | top fifth - bottom fifth | slope | |D| range | "
                "share at 1 or 9 | readings |", "|---|---|---|---|---|---|---|---|---|"]
        for v, r in s3["readings_3"].items():
            rho = r["rho"]
            out.append(f"| {v} | {r['n']} | {r['n_with_price']} | {f3(rho['value'])} [{f3(rho.get('lo'))}, "
                       f"{f3(rho.get('hi'))}] | {f3(r['fifth_gap'])} | {f3(r['slope_index_per_logodds'])} | "
                       f"{r['absD_range']:.2f} | {r['share_index_1_or_9']:.2f} | {met(r['readings'])} |")
        fifths = s3["readings_3"]["all"]["fifths"]
        out += ["", "| fifth (all priced) | n | |D| | mean index |", "|---|---|---|---|"]
        for k, x in enumerate(fifths):
            out.append(f"| {k + 1} | {x['n']} | {f3(x['absD_min'])}-{f3(x['absD_max'])} | {f3(x['mean_index'])} |")
        out += ["", "| pair | origin | F | |D| | own | useful | typical | label | predicted | copy |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(s3["pairs"], key=lambda r: -r["absD"]):
            out.append(f"| {r['pair']} | {r['origin']} | {r['F']} | {r['absD']:.2f} | {r['own_cost_index']:.2f}"
                       f"{' (no price)' if r['no_price'] else ''} | {r['useful_cost_index']:.2f} | "
                       f"{r['typical_cost_index']:.2f} | {r['own_label_index']:.2f} | {r['predicted_index']:.2f} | "
                       f"{'yes' if r['has_copy'] else ''} |")
        out.append("")
    tm = load(d, "timing")
    if tm:
        tot = sum(sum(x["seconds"].values()) for x in tm)
        out += ["## Timing", "", f"- stage seconds (excluding model loading): {tm}", f"- total: {tot / 3600:.2f} h", ""]
    (d / "summary.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
