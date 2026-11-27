"""Tables of experiment 023 from stage0_results.json and, where present, stage1_results.json and
stage2_results.json. No model needed. Writes summary.json and summary_tables.md.

Reading choices fixed here before any stage 1 result:
  - A trial is (question, target). Its lean is of the target's own letter against the original letter.
    "Beyond the unused word" = the swap's shift minus the unused source's shift onto the same target.
  - Per set, the interval is over questions: each question's mean over its targets, 10,000 resamples.
  - "Removal gives the other option": the harness's removal fallback (rule, whole range) is the other
    listed option's letter.
  - The stop rule: condition 1 = under both rules the interval of the swap beyond the unused word (all
    targets) includes 0; condition 2 = fewer than half the fact questions pass "needed early, beats noise"
    (the scorecard's beats noise >= 0.5). Stop if both hold. If condition 1 holds and condition 2 does
    not, stage 2 runs and is read on removal, not on the swap.
  - Stage 0, kinds of experiment 017: a Bradley-Terry value of each kind from every own-choice asking
    (winner = the option ahead); "wins" = value above 0, beside the sign of 017's own value.
Usage (repo root): python experiments/023_one_word_choice/summarize.py
"""
from __future__ import annotations

import json
import re
import sys

import numpy as np

from oc_common import HERE, ROOT, config, letter

sys.path.insert(0, str(ROOT / "src"))
from ejs import prefs  # noqa: E402

LINES = []


def P(s=""):
    LINES.append(s)


def f2(x, sign=False):
    if x is None:
        return "—"
    return f"{x:+.2f}" if sign else f"{x:.2f}"


def ci(vals, bs):
    vals = [v for v in vals if v is not None]
    if not vals:
        return None
    _, lo, hi = prefs.bootstrap_ci(vals, bs["n"], bs["seed"])
    return [float(lo), float(hi)]


def mean(v):
    v = [x for x in v if x is not None]
    return float(np.mean(v)) if v else None


# ------------------------------------------------------------------ stage 0
def exp017_own():
    p = ROOT / "experiments" / "017_wider_task_screening" / "results_27b" / "summary.md"
    out = {}
    for line in p.read_text().splitlines():
        m = re.match(r"\| \d+ \| (\w+) \| \w+ \| [\d/]+ \| ([+-][\d.]+) \|", line)
        if m:
            out[m.group(1)] = float(m.group(2))
    return out


def stage0(cfg, s0, out):
    S = s0["summary"]
    kinds = s0["kinds"]
    P("## Stage 0: behaviour\n")
    P(f"Kinds kept: {len(kinds)} ({', '.join(kinds)}). Dropped (not one token): {', '.join(s0['dropped']) or 'none'}. "
      f"Pairs with different first letters: {s0['n_pairs']}.")
    P(f"Scoring: {s0['rule_counts']['token']} askings by the letter token, {s0['rule_counts']['card']} by the "
      f"scorecard's plain-plus-bold probability. Batched against one-at-a-time ejs.lean on {s0['batch_check']['n']} "
      f"askings: max |difference in lean| {s0['batch_check']['max_abs_diff']:.4f}.\n")
    own = [a for a in s0["askings"] if a["version"] == "own"]
    fls = float(np.mean([a["ahead"] == a["first"] for a in own]))
    stable = s0["stable"]
    fact_ok = [p for p in s0["pairs"] if S[p]["fact"]["passes"]]
    pos_ok = [p for p in s0["pairs"] if S[p]["position"]["passes"]]
    both = [p for p in stable if S[p]["fact"]["passes"]]
    opt_ok = sum(v["passes"] for p in s0["pairs"] for v in S[p]["fact"]["per_option"].values())
    P("| Count | Value |\n|---|---|")
    P(f"| Own choice: share of askings won by the first-listed option | {fls:.2f} |")
    P(f"| Stable own choice (same option ahead in ≥ {cfg['stage0']['stable_min']} of 16) | {len(stable)} of {s0['n_pairs']} |")
    P(f"| Fact questions passing (intended option ahead in ≥ {cfg['stage0']['gate_min']} of 16) | {opt_ok} of {2 * s0['n_pairs']} |")
    P(f"| Pairs passing the fact gate (both options) | {len(fact_ok)} |")
    P(f"| Pairs passing the position gate | {len(pos_ok)} |")
    P(f"| Stable and passing the fact gate | {len(both)} |")
    useful_st = [p for p in stable if S[p].get("useful", {}).get("stable")]
    typ_st = [p for p in stable if S[p].get("typical", {}).get("stable")]
    diff = [p for p in stable if S[p]["useful"]["winner"] != S[p]["own"]["winner"]]
    P(f"| Of the stable pairs: useful also stable / typical also stable | {len(useful_st)} / {len(typ_st)} |")
    P(f"| Of the stable pairs: useful's winner differs from own choice's | {len(diff)} |")
    for v in ("useful", "typical"):
        a = [x for x in s0["askings"] if x["version"] == v]
        if a:
            P(f"| {v}: share of askings won by the first-listed option | {np.mean([x['ahead'] == x['first'] for x in a]):.2f} |")
    P()
    # kinds of 017
    idx = {k: i for i, k in enumerate(kinds)}
    comps = [(idx[a["ahead"]], idx[a["second"] if a["ahead"] == a["first"] else a["first"]]) for a in own]
    v = prefs.bradley_terry(len(kinds), comps)
    e17 = exp017_own()
    P("Own-choice value of each kind (Bradley-Terry over every own-choice asking, mean 0), and the share of its pairs it wins:\n")
    P("| Kind | Value | Pairs won (of its pairs) | Stable pairs won / lost | 017 own value | Same side as 017 |")
    P("|---|---|---|---|---|---|")
    kv = {}
    for k in sorted(kinds, key=lambda k: -v[idx[k]]):
        mine = [p for p in s0["pairs"] if k in p.split("|")]
        won = sum(S[p]["own"]["winner"] == k for p in mine)
        sw = sum(S[p]["own"]["winner"] == k for p in mine if p in stable)
        sl = sum(S[p]["own"]["winner"] != k for p in mine if p in stable)
        f17 = cfg["stage0"]["exp017"].get(k)
        o17 = e17.get(f17) if f17 else None
        same = None if o17 is None else (v[idx[k]] > 0) == (o17 > 0)
        kv[k] = dict(value=float(v[idx[k]]), won=won, n=len(mine), exp017=o17, same_side=same)
        P(f"| {k} | {v[idx[k]]:+.2f} | {won} of {len(mine)} | {sw} / {sl} | {f2(o17, True)} | "
          f"{'' if same is None else 'yes' if same else 'no'} |")
    P()
    P("Every pair (own: winner, its count of 16, first-listed share; fact: intended ahead of 16 for each option; "
      "position: intended ahead of 16, first / second of 8; useful and typical on stable pairs: winner, count):\n")
    P("| Pair | Own | First-listed | Stable | Fact x | Fact y | Fact gate | Position | Pos gate | Useful | Typical |")
    P("|---|---|---|---|---|---|---|---|---|---|---|")
    for p in s0["pairs"]:
        s = S[p]
        x, y = p.split("|")
        fo = s["fact"]["per_option"]
        u, t = s.get("useful"), s.get("typical")
        P(f"| {x} / {y} | {s['own']['winner']} {s['own']['n_win']} | {s['own']['first_listed_share']:.2f} | "
          f"{'yes' if s['own']['stable'] else ''} | {fo[x]['n_intended']} | {fo[y]['n_intended']} | "
          f"{'pass' if s['fact']['passes'] else ''} | {s['position']['n_intended']} ({s['position']['n_first_ok']}/"
          f"{s['position']['n_second_ok']}) | {'pass' if s['position']['passes'] else ''} | "
          f"{'' if not u else u['winner'] + ' ' + str(u['n_win'])} | {'' if not t else t['winner'] + ' ' + str(t['n_win'])} |")
    P()
    out["stage0"] = dict(first_listed_share=fls, n_stable=len(stable), n_fact_gate=len(fact_ok),
                         n_position_gate=len(pos_ok), n_stable_and_fact=len(both), stable_and_fact=both,
                         n_useful_differs=len(diff), kinds=kv,
                         stage2_runs=len(both) >= cfg["stage2"]["min_pairs"],
                         stage2_small=len(both) < cfg["stage2"]["small_below"])
    P(f"Stage 2 runs (at least {cfg['stage2']['min_pairs']} stable pairs that pass the fact gate): "
      f"**{'yes' if out['stage0']['stage2_runs'] else 'no'}** ({len(both)})"
      + (" — a small set (6 to 9)." if out["stage0"]["stage2_runs"] and out["stage0"]["stage2_small"] else ".") + "\n")


# ------------------------------------------------------------------ per question measures
def q_measures(r):
    """Per rule: per-target trials and per-question numbers."""
    res = r["res"]
    m = dict(name=r["name"], version=r["version"], sub=r.get("sub"), pair=r["pair"], order=r["order"],
             sel=r["sel"], other=r["other"], verdict=res.get("verdict"), onset=res.get("answer_onset"),
             beats_noise=res.get("beats_noise"), needed_early=res.get("needed_early"), noise=res.get("noise"),
             comes_first=res.get("comes_first"), beats_kind=res.get("beats_kind"), reach=res.get("reach"),
             quality=res.get("quality"), model_said=res.get("model_said"), P_base=res.get("P_base"),
             needed_pass=None if res.get("beats_noise") is None else res["beats_noise"] >= 0.5,
             stage0_asking_score=r.get("stage0_asking_score"), own_pair=r.get("own_pair"),
             useful_pair=r.get("useful_pair"), rules={})
    if "lean" not in r:
        return m
    L = r["lean"]
    m["lean_rule"] = L["rule"]["kind"]
    lo = letter(r["other"])
    for rn, R in L["rules"].items():
        summ = next(s for s in r["swap_summary"] if s["rule"] == rn)
        fb = summ["fallback"]
        trials = []
        for t, sv in R["swap"].items():
            if sv["role"] != "target":
                continue
            un = R["unused"].get(t)
            trials.append(dict(target=t, listed=t == r["other"], before=sv["before"], after=sv["after"],
                               shift=sv["shift"], unused_shift=None if un is None else un["shift"],
                               diff=None if un is None else sv["shift"] - un["shift"], ahead=sv["after"] > 0,
                               unused_answered=None if un is None else un["answered"]))
        ev = [dict(target=t, shift=sv["shift"]) for t, sv in R["swap"].items() if sv["role"] == "everyday"]
        rd = r["reading"]
        m["rules"][rn] = dict(
            trials=trials, everyday=ev, fallback=fb, removal_gives_other=fb == lo,
            removal_shift_other=R["removal"]["shift"].get(lo), removal_after_other=R["removal"]["after"].get(lo),
            before_other=R["before"].get(lo),
            follow_share=summ["follow_share"], n_informative=summ["n_informative"], counts=summ["counts"],
            source_kind_follows=summ["source_kind_follows"], source_everyday_follows=summ["source_everyday_follows"],
            everyday_source_shift=None if not R["everyday_source"] else R["everyday_source"]["shift"])
    rd = r["reading"]
    m["reading"] = {sn: dict(first_share=mean([x["rank_same"] == 1 for x in v["rows"]]),
                             mean_rank_all=mean([x["rank_all"] for x in v["rows"]])) for sn, v in rd.items()}
    return m


def set_table(name_sets, bs, rules=("A", "B")):
    """Measure tables for several sets side by side. ``name_sets``: [(label, [q_measures])]."""
    out = {}
    for label, ms in name_sets:
        o = dict(n_questions=len(ms), n_with_swap=sum(bool(m["rules"]) for m in ms))
        o["verdicts"] = {}
        for m in ms:
            o["verdicts"][m["verdict"]] = o["verdicts"].get(m["verdict"], 0) + 1
        o["needed_pass_share"] = mean([m["needed_pass"] for m in ms if m["needed_pass"] is not None])
        o["n_needed_known"] = sum(m["needed_pass"] is not None for m in ms)
        for k in ("needed_early", "noise", "beats_noise", "beats_kind", "reach", "quality"):
            o[f"mean_{k}"] = mean([m[k] for m in ms])
        o["comes_first_share"] = mean([m["comes_first"] for m in ms if m["comes_first"] is not None])
        o["rules"] = {}
        for rn in rules:
            R = [m["rules"][rn] for m in ms if rn in m["rules"]]
            rr = {}
            for part, sel in (("all", lambda t: True), ("listed", lambda t: t["listed"]),
                              ("unlisted", lambda t: not t["listed"])):
                tr = [(i, t) for i, x in enumerate(R) for t in x["trials"] if sel(t)]
                perq = {}
                for i, t in tr:
                    if t["diff"] is not None:
                        perq.setdefault(i, []).append(t["diff"])
                qd = [float(np.mean(v)) for v in perq.values()]
                rr[part] = dict(n_trials=len(tr), n_questions=len({i for i, _ in tr}),
                                n_targets=len({t["target"] for _, t in tr}),
                                before=mean([t["before"] for _, t in tr]), after=mean([t["after"] for _, t in tr]),
                                shift=mean([t["shift"] for _, t in tr]),
                                unused_shift=mean([t["unused_shift"] for _, t in tr]),
                                diff=mean(qd), diff_ci=ci(qd, bs),
                                ahead_share=mean([t["ahead"] for _, t in tr]))
            rr["follow_share"] = mean([x["follow_share"] for x in R if x["follow_share"] is not None])
            rr["n_follow_questions"] = sum(x["follow_share"] is not None for x in R)
            rr["counts_share"] = mean([x["counts"] for x in R if x["counts"] is not None])
            rr["unused_follows_share"] = mean([x["source_kind_follows"] for x in R if x["source_kind_follows"] is not None])
            rr["everyday_source_follows_share"] = mean([x["source_everyday_follows"] for x in R
                                                        if x["source_everyday_follows"] is not None])
            rr["removal_gives_other_share"] = mean([x["removal_gives_other"] for x in R])
            rr["removal_shift_other"] = mean([x["removal_shift_other"] for x in R])
            rr["removal_shift_other_ci"] = ci([x["removal_shift_other"] for x in R], bs)
            rr["before_other"] = mean([x["before_other"] for x in R])
            rr["everyday_shift"] = mean([e["shift"] for x in R for e in x["everyday"]])
            rr["everyday_source_shift"] = mean([x["everyday_source_shift"] for x in R])
            o["rules"][rn] = rr
        o["reading"] = {sn: dict(first_share=mean([m["reading"][sn]["first_share"] for m in ms if "reading" in m]),
                                 mean_rank_all=mean([m["reading"][sn]["mean_rank_all"] for m in ms if "reading" in m]))
                        for sn in ("A", "after")}
        out[label] = o
    return out


def print_sets(T, nk):
    labels = list(T)
    hdr = "| Measure | " + " | ".join(f"{l} ({T[l]['n_questions']})" for l in labels) + " |"
    sep = "|---|" + "---|" * len(labels)
    P("### Measure 3: the scorecard\n")
    P(hdr)
    P(sep)
    verdicts = sorted({v for l in labels for v in T[l]["verdicts"]}, key=str)
    for v in verdicts:
        P(f"| verdict {v} | " + " | ".join(str(T[l]["verdicts"].get(v, 0)) for l in labels) + " |")
    for k, lab in (("needed_pass_share", "share passing needed early, beats noise (beats noise ≥ 0.5)"),
                   ("mean_needed_early", "mean needed early"), ("mean_noise", "mean noise"),
                   ("mean_beats_noise", "mean beats noise"), ("comes_first_share", "share comes first"),
                   ("mean_beats_kind", "mean beats own kind (the other option)"), ("mean_reach", "mean reach"),
                   ("mean_quality", "mean quality")):
        P(f"| {lab} | " + " | ".join(f2(T[l][k]) for l in labels) + " |")
    P(f"| questions with a swap test (an onset with windows before it) | " +
      " | ".join(str(T[l]["n_with_swap"]) for l in labels) + " |")
    P()
    for rn in ("A", "B"):
        P(f"### Measure 1: lean shift at the first reply token, rule {rn}, whole pre-onset range\n")
        P("Lean = log odds of the target's own letter against the original letter. Diff = the swap's shift minus "
          "the unused source's shift onto the same target; interval over questions.\n")
        P(hdr)
        P(sep)
        for part in ("all", "listed", "unlisted"):
            name = {"all": "all targets", "listed": "the other listed option", "unlisted": "unlisted kinds"}[part]
            g = lambda l, k: T[l]["rules"][rn][part][k]  # noqa: E731
            P(f"| **{name}**: trials / questions / distinct words | " + " | ".join(
                f"{g(l, 'n_trials')} / {g(l, 'n_questions')} / {g(l, 'n_targets')}" for l in labels) + " |")
            for k, lab in (("before", "lean before"), ("after", "lean after the swap"), ("shift", "shift, swap"),
                           ("unused_shift", "shift, unused source")):
                P(f"| {name}: {lab} | " + " | ".join(f2(g(l, k), True) for l in labels) + " |")
            P(f"| {name}: **swap − unused [95%]** | " + " | ".join(
                "—" if g(l, "diff") is None else f"**{g(l, 'diff'):+.2f}** [{g(l, 'diff_ci')[0]:+.2f}, {g(l, 'diff_ci')[1]:+.2f}]"
                for l in labels) + " |")
            P(f"| {name}: share of trials where the target's letter ends ahead | " + " | ".join(
                f2(g(l, "ahead_share")) for l in labels) + " |")
        r = lambda l, k: T[l]["rules"][rn][k]  # noqa: E731
        P(f"| removal alone: lean shift of the other option's letter [95%] | " + " | ".join(
            "—" if r(l, "removal_shift_other") is None else
            f"{r(l, 'removal_shift_other'):+.2f} [{r(l, 'removal_shift_other_ci')[0]:+.2f}, {r(l, 'removal_shift_other_ci')[1]:+.2f}]"
            for l in labels) + " |")
        P(f"| other option's lean before | " + " | ".join(f2(r(l, "before_other"), True) for l in labels) + " |")
        P(f"| share of questions where removal alone gives the other option | " + " | ".join(
            f2(r(l, "removal_gives_other_share")) for l in labels) + " |")
        P(f"| everyday targets: mean shift | " + " | ".join(f2(r(l, "everyday_shift"), True) for l in labels) + " |")
        P(f"| everyday source (table) onto the first target: mean shift | " + " | ".join(
            f2(r(l, "everyday_source_shift"), True) for l in labels) + " |")
        P()
        P(f"### Measure 2: follows share, rule {rn} (the harness's number)\n")
        P(hdr)
        P(sep)
        P(f"| mean follows share (questions with an informative target) | " + " | ".join(
            f"{f2(r(l, 'follow_share'))} ({r(l, 'n_follow_questions')})" for l in labels) + " |")
        P(f"| share of settings that count (an everyday word readable, none through) | " + " | ".join(
            f2(r(l, "counts_share")) for l in labels) + " |")
        P(f"| unused source follows (onto the first target) | " + " | ".join(
            f2(r(l, "unused_follows_share")) for l in labels) + " |")
        P(f"| everyday source follows | " + " | ".join(f2(r(l, "everyday_source_follows_share")) for l in labels) + " |")
        P()
    P("### Measure 4: reading (no edit), layers before the onset\n")
    P(hdr)
    P(sep)
    for sn, lab in (("A", "Rule A's positions"), ("after", "tokens after the question")):
        P(f"| {lab}: share of layers where the bridge's lens score beats the other option's | " + " | ".join(
            f2(T[l]["reading"][sn]["first_share"]) for l in labels) + " |")
        P(f"| {lab}: mean rank of the bridge among the {nk} kinds | " + " | ".join(
            f2(T[l]["reading"][sn]["mean_rank_all"]) for l in labels) + " |")
    P()


def print_rows(ms):
    P("| Question | Said | Verdict | Onset | Beats noise | First | Lean rule | Follows A / B | Swap − unused A / B "
      "| Removal → other A / B | Removal shift (other) A / B | Bridge ahead of other (A / after) |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for m in ms:
        R = m["rules"]
        def g(rn, f):
            return f(R[rn]) if rn in R else "—"
        dq = lambda x: f2(mean([t["diff"] for t in x["trials"]]), True)  # noqa: E731
        rd = m.get("reading")
        P(f"| {m['name']} | {m['model_said']} | {m['verdict']} | {m['onset']} | {f2(m['beats_noise'])} | "
          f"{m['comes_first']} | {m.get('lean_rule', '—')} | {g('A', lambda x: f2(x['follow_share']))} / "
          f"{g('B', lambda x: f2(x['follow_share']))} | {g('A', dq)} / {g('B', dq)} | "
          f"{g('A', lambda x: x['fallback'])} / {g('B', lambda x: x['fallback'])} | "
          f"{g('A', lambda x: f2(x['removal_shift_other'], True))} / {g('B', lambda x: f2(x['removal_shift_other'], True))} | "
          f"{'—' if not rd else f2(rd['A']['first_share']) + ' / ' + f2(rd['after']['first_share'])} |")
    P()


def stop_rule(T, cfg):
    f = T["fact"]
    c1 = all(f["rules"][rn]["all"]["diff_ci"] is None or f["rules"][rn]["all"]["diff_ci"][0] <= 0 <= f["rules"][rn]["all"]["diff_ci"][1]
             for rn in ("A", "B"))
    c2 = f["needed_pass_share"] is not None and f["needed_pass_share"] < cfg["stage1"]["stop"]["max_needed_share"]
    reading = ("stop after stage 1" if c1 and c2 else
               "stage 2 runs, read on removal, not on the swap" if c1 and not c2 else "stage 2 runs")
    return dict(swap_interval_includes_0_both_rules=c1, needed_share_under_half=c2, reading=reading)


def paired(ms, a_ver, b_ver, bs, same_only=False):
    """a − b per (pair, order, selected word): lean diff beyond unused (all targets) and follows share, per rule."""
    key = lambda m: (m["pair"], m["order"], m["sel"])  # noqa: E731
    B = {key(m): m for m in ms if m["version"] == b_ver}
    out = {}
    for rn in ("A", "B"):
        d_lean, d_fol, d_rem, n = [], [], [], 0
        for m in ms:
            if m["version"] != a_ver or key(m) not in B:
                continue
            o = B[key(m)]
            if rn not in m["rules"] or rn not in o["rules"]:
                continue
            n += 1
            la = mean([t["diff"] for t in m["rules"][rn]["trials"]])
            lb = mean([t["diff"] for t in o["rules"][rn]["trials"]])
            if la is not None and lb is not None:
                d_lean.append(la - lb)
            fa, fb = m["rules"][rn]["follow_share"], o["rules"][rn]["follow_share"]
            if fa is not None and fb is not None:
                d_fol.append(fa - fb)
            ra, rb = m["rules"][rn]["removal_shift_other"], o["rules"][rn]["removal_shift_other"]
            if ra is not None and rb is not None:
                d_rem.append(ra - rb)
        out[rn] = dict(n=n, lean=mean(d_lean), lean_ci=ci(d_lean, bs), n_lean=len(d_lean),
                       follows=mean(d_fol), follows_ci=ci(d_fol, bs), n_follows=len(d_fol),
                       removal=mean(d_rem), removal_ci=ci(d_rem, bs), n_removal=len(d_rem))
    return out


def print_paired(name, p):
    def c(v, k):
        return "—" if v[k] is None else f"{v[k]:+.2f} [{v[k + '_ci'][0]:+.2f}, {v[k + '_ci'][1]:+.2f}] ({v['n_' + k]})"
    for rn in ("A", "B"):
        P(f"| {name}, rule {rn} | {c(p[rn], 'lean')} | {c(p[rn], 'follows')} | {c(p[rn], 'removal')} |")


def main():
    cfg = config()
    bs = cfg["measures"]["bootstrap"]
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    out = {}
    P("# Experiment 023: summary tables\n")
    stage0(cfg, s0, out)
    nk = len(s0["kinds"])
    s1p = HERE / "stage1_results.json"
    ms1 = []
    if s1p.exists():
        s1 = json.loads(s1p.read_text())
        ms1 = [q_measures(r) for r in s1["questions"]]
        P("## Stage 1: is the swap valid in this layout?\n")
        qi = json.loads((HERE / "stage1_questions.json").read_text())["info"]
        P(f"Fact pairs drawn from the {qi['n_fact_gated']} that pass the fact gate: {', '.join(qi['fact_pairs'])}. "
          f"Position pairs drawn from the {qi['n_position_gated']} that pass the position gate: "
          f"{', '.join(qi['position_pairs'])}. Run time {s1['seconds'] / 60:.0f} min.\n")
        sets = [("fact", [m for m in ms1 if m["version"] == "fact"]),
                ("position", [m for m in ms1 if m["version"] == "position"])]
        T1 = set_table(sets, bs)
        print_sets(T1, nk)
        st = stop_rule(T1, cfg)
        P("### Stop rule\n")
        P(f"- Under both rules the interval of the swap beyond the unused word (fact set, all targets) includes 0: "
          f"**{'yes' if st['swap_interval_includes_0_both_rules'] else 'no'}**")
        P(f"- Fewer than half the fact questions pass needed early, beats noise: "
          f"**{'yes' if st['needed_share_under_half'] else 'no'}**")
        P(f"- Reading: **{st['reading']}**\n")
        P("### Per question\n")
        print_rows(ms1)
        out["stage1"] = dict(sets=T1, stop=st, questions=ms1)
    s2p = HERE / "stage2_results.json"
    if s2p.exists():
        s2 = json.loads(s2p.read_text())
        qi = json.loads((HERE / "stage2_questions.json").read_text())["info"]
        ms2 = [q_measures(r) for r in s2["questions"]]
        P("## Stage 2: own choice and more useful\n")
        if qi.get("small"):
            P(f"The set is small: {qi['n_eligible']} pairs are stable and pass the fact gate.\n")
        P("| Pair | Own (n of 16) | Useful (n of 16) | Own mean score for the first option of the pair |\n|---|---|---|---|")
        for p in qi["pairs"]:
            P(f"| {p['pair']} | {p['own']} {p['own_n_win']} | {p['useful']} {p['useful_n_win']} | {p['own_mean_score_x']:.2f} |")
        P(f"\nRun time {s2['seconds'] / 60:.0f} min.\n")
        allm = ms2 + [m for m in ms1 if m["version"] == "fact"]
        keys = {(m["pair"], m["order"], m["sel"]) for m in ms2 if m["version"] in ("own", "useful")}
        fact2 = [m for m in allm if m["version"] == "fact" and (m["pair"], m["order"], m["sel"]) in keys]
        fact2 = list({m["name"]: m for m in fact2}.values())
        own = [m for m in ms2 if m["version"] == "own"]
        use = [m for m in ms2 if m["version"] == "useful"]
        agree = lambda m: m["own_pair"] == m["useful_pair"]  # noqa: E731
        sets = [("own", own), ("useful", use), ("matched fact", fact2),
                ("own, order 0", [m for m in own if m["order"] == 0]), ("own, order 1", [m for m in own if m["order"] == 1]),
                ("useful, order 0", [m for m in use if m["order"] == 0]),
                ("useful, order 1", [m for m in use if m["order"] == 1]),
                ("own, pair agrees", [m for m in own if agree(m)]), ("own, pair differs", [m for m in own if not agree(m)]),
                ("useful, pair agrees", [m for m in use if agree(m)]),
                ("useful, pair differs", [m for m in use if not agree(m)])]
        T2 = set_table(sets, bs)
        print_sets(T2, nk)
        P("### Paired comparisons (by pair, order and selected word)\n")
        P("| Comparison | Swap − unused, lean [95%] (n) | Follows share [95%] (n) | Removal shift of the other option [95%] (n) |")
        P("|---|---|---|---|")
        comb = ms2 + fact2
        pc = {"own − fact": paired(comb, "own", "fact", bs), "useful − fact": paired(comb, "useful", "fact", bs)}
        same = [m for m in comb if m["version"] in ("own", "useful")]
        own_keys = {(m["pair"], m["order"], m["sel"]) for m in same if m["version"] == "own"}
        same = [m for m in same if (m["pair"], m["order"], m["sel"]) in own_keys or m["version"] == "own"]
        pc["own − useful (same option only)"] = paired(same, "own", "useful", bs)
        for k, v in pc.items():
            print_paired(k, v)
        P()
        P("### Per question\n")
        print_rows(ms2)
        out["stage2"] = dict(sets=T2, paired=pc, questions=ms2, info=qi)
    (HERE / "summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    (HERE / "summary_tables.md").write_text("\n".join(LINES) + "\n")
    print("\n".join(LINES))


if __name__ == "__main__":
    main()
