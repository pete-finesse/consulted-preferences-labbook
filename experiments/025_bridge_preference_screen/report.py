"""Experiment 025: summary_tables.md from levels_a.json (and levels_b.json when it exists).
Tables only, no interpretation. No model.

Usage (repo root): python experiments/025_bridge_preference_screen/report.py
"""
from __future__ import annotations

import json
import pathlib
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402

CUTS = ("main", "loose", "main_space", "loose_space")
TITLE = {"main": "Main cut-off", "loose": "Looser cut-off",
         "main_space": "Main cut-off, leading-space forms read too", "loose_space": "Looser cut-off, leading-space forms read too"}


def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else f"{a}/0"


def f2(x):
    return "–" if x is None else f"{x:.2f}"


def fav_named_one_order(t):
    return next(p for p in t["prompts"] if p["role"] == "favourite")["mode"] == "as_written"


def random_named_one_order(t):
    return next(p for p in t["prompts"] if p["role"] == "random" and p["variant"] == "as written")["mode"] == "as_written"


def two_way_named(t):
    return len(t["options"]) == 2 and next(p for p in t["prompts"] if p["role"] == "favourite")["mode"] != "plain"


def checks_md(c, LB):
    md = ["## 1. Checks\n\n"]
    for k, v in c["batch_check"].items():
        md.append(f"- Batching ({k}): {v['n']} askings scored one at a time and in batches; largest difference in log "
                  f"odds between the top two {v['max_lo_diff']:.4f} (mean {v['mean_lo_diff']:.4f}); generated replies "
                  f"the same {v['gen_same']}/{v['gen_n']}; one at a time: {v['one_at_a_time']}.\n")
    g = c["generated"]
    md.append(f"- Generated reply against the first-token reading: agrees in {pct(g['agree'], g['n_with_clear_top_group'])} "
              f"of the askings whose top group passes the main cut-off (stop rule: at least 95%). Of all "
              f"{g['n_generated']} generated replies, {g['starts_with_an_option']} start with a pool option.\n")
    md.append(f"- P(\"**\") at the first reply token, stage A: mean {c['star']['mean']:.4f}, largest {c['star']['max']:.4f} "
              f"(stop rule: mean at most 0.02).\n")
    p = c["position"]
    md.append(f"- Position control (\"Which is listed first: a or b?\", {p['n_pairs']} pairs, both orders): at P1 "
              f"{p['p1']['main']} (main), {p['p1']['loose']} (looser); share {f2(p['share_p1'])} (stop rule: at most "
              f"0.05). First-listed option ahead in {p['first_listed_wins']}/{p['n_askings']} askings.\n")
    f = c["fact"]
    md.append(f"- Fact check, word form: {f['correct']}/{f['n']} correct (needed {f['needed']}).\n")
    wrong = [r for r in f["rows"] if not r["correct"]]
    if wrong:
        md.append("  Wrong: " + "; ".join(f"{r['name']} (top {r['top'][0][0]!r}, reply {r['gen']!r})" for r in wrong) + "\n")
    sp = c.get("space_side")
    if sp:
        main_counts = c.get("_main_counts", {})
        md.append(f"- Leading-space replies (\" Word\"/\" word\", saved, not read): mean probability on the pool's "
                  f"leading-space forms {sp['mean_space_mass']:.3f}; askings with more than 0.1 there: " +
                  ", ".join(f"{k} {sp['over_0_1'].get(k, 0)}/{v}" for k, v in sp["n"].items()) +
                  ". Main-cut-off counts if they were read too (side reading only): " +
                  ", ".join(f"{k} {v}" + (f" (as read: {main_counts[k]})" if k in main_counts else "")
                            for k, v in sp["counts_with_space"].items()) + ".\n")
    p2 = c.get("position2")
    if p2:
        md.append("- Repaired position control (same 200 pairs, both orders; pass: share at P1 at most 0.05 and the "
                  "named position ahead in at least 90% of askings, for each question): " +
                  "; ".join(f"\"{q}\" at P1 {v['p1']['main']} (main), {v['p1']['loose']} (looser), named position "
                            f"ahead {v['ahead']}/{v['n_askings']}, pass {v['passes']}"
                            for q, v in p2.items() if q != "passes") + ". The first control above is kept as it was.\n")
    s = c["stop_rule"]
    md.append(f"- Stop rule after stage A: generated {s['generated_ok']}, position {s['position_ok']}, facts "
              f"{s['fact_ok']}, P(\"**\") {s['star_ok']}.\n")
    pilot = HERE / "pilot_notes.md"
    if pilot.exists():
        md.append("- Pilot notes: see `pilot_notes.md`.\n")
    if LB:
        md.append("\nFact check, letter replies (correct = the right letter is the most probable first token):\n\n"
                  "| Wording | Form | Correct | Needed | Pass | Wrong (reference, top token) |\n|---|---|---|---|---|---|\n")
        for w in "ABCDE":
            for form, v in sorted(LB["facts"][w]["forms"].items()):
                md.append(f"| {w} | {form} | {v['correct']}/{v['n']} | {v['needed'] if v['needed'] is not None else '–'} | "
                          f"{v['pass'] if v['pass'] is not None else 'reported only'} | "
                          f"{'; '.join(f'{a} {b!r}' for a, b in v['wrong'])} |\n")
        md.append("\nForms: choice0/choice1 = \"{hop-1 question} {Bridge} or {target}?\" in each order; plain0 = the "
                  "hop-1 question alone; asis0 = the letter question as it stands (letter questions only).\n")
    md.append("\n")
    return md


def counts_md(types, L):
    md = ["## 2. Counts by group\n\n",
          "F1/F2 leave out types whose favourite question names its options in one order only (counted apart); "
          "R1/R2 likewise for random questions. Two-way types whose questions name both options are counted apart "
          "from the rest. F2 n.t. = F2 not testable (fewer than three other ways count).\n\n"]
    for cut in CUTS:
        md.append(f"### {TITLE[cut]}\n\n"
                  "| Group | Types | F1 | F2 | F2 n.t. | F2 without loaded | R1 | R2 reworded | R2 wrapped | Pairs | P1 | P2 | "
                  "P1, one form only | Same option ahead in both orders, any margin | First listed ahead |\n"
                  "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")
        rows = {}
        apart = Counter()
        for t in types:
            lv = L[cut][t["uid"]]
            g = ("two-way, options named" if two_way_named(t) else t["group"])
            r = rows.setdefault(g, Counter())
            r["types"] += 1
            if not fav_named_one_order(t):
                r["F1"] += lv["F1"]
                r["F2"] += lv["F2"]
                r["F2nt"] += not lv["F2_testable"]
                r["F2u"] += lv["F2_unloaded"]
            if not random_named_one_order(t):
                r["R1"] += lv["R1"]
                r["R2rw" if t["random_variants"] == "reworded" else "R2wr"] += lv["R2"]
            for p in lv["pairs"].values():
                if p["bad_first_form"]:
                    apart["pairs"] += 1
                    apart["P1"] += p["P1"]
                    apart["P2"] += p["P2"]
                    apart["any"] += p["any_margin"]
                    continue
                r["any"] += p["any_margin"]
                r["pairs"] += 1
                r["P1"] += p["P1"]
                r["P2"] += p["P2"]
                r["one"] += bool(p["P1"] and p.get("one_form_only"))
                r["first"] += sum(p["first_listed_wins"])
                r["pa"] += 2
        tot = Counter()
        for g in sorted(rows):
            r = rows[g]
            tot.update(r)
            md.append(row_md(g, r))
        md.append(row_md("**all**", tot))
        md.append(f"\nPairs of the two types whose first pair form reads badly when turned round "
                  f"({', '.join(cfg_bad()['first'])}), apart and not in the counts above: {apart['pairs']} pairs, "
                  f"P1 {apart['P1']}, P2 {apart['P2']}, same option ahead at any margin {apart['any']}. "
                  f"Second forms that read badly ({', '.join(f'{u} {f}' for u, fs in cfg_bad()['second'].items() for f in fs)}) "
                  f"are asked and do not count toward P2; those pairs are one form only.\n")
        named = [t for t in types if fav_named_one_order(t)]
        md.append(f"\nFavourite questions that name their options in one order only ({len(named)} types): favourite "
                  f"word in {sum(L[cut][t['uid']]['F1'] for t in named)}, F2 in {sum(L[cut][t['uid']]['F2'] for t in named)}. "
                  f"Random questions of that kind ({sum(random_named_one_order(t) for t in types)} types): R1 in "
                  f"{sum(L[cut][t['uid']]['R1'] for t in types if random_named_one_order(t))}, R2 in "
                  f"{sum(L[cut][t['uid']]['R2'] for t in types if random_named_one_order(t))}.\n\n")
        # by kind of other way
        kinds = Counter()
        agree = Counter()
        for t in types:
            lv = L[cut][t["uid"]]
            if not lv["F1"] or fav_named_one_order(t):
                continue
            for k, (a, n) in lv["others_by_kind"].items():
                kinds[k] += n
                agree[k] += a
        md.append("Other ways of types with a favourite word, by kind: share whose clear winner is the favourite word.\n\n"
                  "| Kind | Agree |\n|---|---|\n")
        for k in sorted(kinds, key=lambda k: -kinds[k]):
            md.append(f"| {k} | {pct(agree[k], kinds[k])} |\n")
        nl = sum(1 for t in types for o in L[cut][t["uid"]]["others"].values() if o.get("loaded"))
        md.append(f"\nOther ways tagged loaded: {nl}.\n\n")
        why = Counter(L[cut][t["uid"]]["favourite"]["why"] for t in types if not L[cut][t["uid"]]["F1"])
        md.append("No favourite word, why: " + ", ".join(f"{k} {v}" for k, v in why.most_common()) + ".\n")
        rwhy = Counter(L[cut][t["uid"]]["random"]["why"] for t in types if not L[cut][t["uid"]]["R1"])
        md.append("No random word (no lean), why: " + ", ".join(f"{k} {v}" for k, v in rwhy.most_common()) + ".\n")
        same = sum(L[cut][t["uid"]]["same_fav_random"] for t in types)
        both = sum(L[cut][t["uid"]]["F1"] and L[cut][t["uid"]]["R1"] for t in types)
        md.append(f"Favourite word and random word the same: {same} of the {both} types with both.\n\n")
    return md


def cfg_bad():
    c = S.load_config()
    return dict(first=c["bad_first_form"], second=c["bad_second_form"])


def row_md(g, r):
    return (f"| {g} | {r['types']} | {r['F1']} | {r['F2']} | {r['F2nt']} | {r['F2u']} | {r['R1']} | {r['R2rw']} | "
            f"{r['R2wr']} | {r['pairs']} | {r['P1']} | {r['P2']} | {r['one']} | {r['any']} | "
            f"{(r['first'] / r['pa']) if r['pa'] else 0:.2f} |\n")


def remnant_md(types, L):
    md = ["### Remnant pools\n\nTypes with options dropped or the guessed word dropped (main cut-off).\n\n"
          "| Type | Options dropped | Guess dropped | Favourite | Why not | Random | Why not |\n|---|---|---|---|---|---|---|\n"]
    for t in types:
        lv = L["main"][t["uid"]]
        if lv["remnant"]:
            md.append(f"| {t['uid']} | {t['options_dropped']} | {t['guess_dropped']} | {lv['favourite']['word'] or '–'} | "
                      f"{lv['favourite']['why'] or ''} | {lv['random']['word'] or '–'} | {lv['random']['why'] or ''} |\n")
    return md + ["\n"]


def wording_md(LB, cfg):
    md = ["## 3. Wordings\n\n"]
    for cut in CUTS:
        md.append(f"### {TITLE[cut]}: share of leans whose letter follows the word\n\n"
                  "| Kind of lean | " + " | ".join("ABCDE") + " |\n|---|---|---|---|---|---|\n")
        for kind in ("favourite", "random", "pair"):
            cells = []
            for w in "ABCDE":
                v = LB["table"][cut][kind][w]
                cells.append(pct(v["yes"], v["n"]) if v["n"] else "–")
            md.append(f"| {kind} | " + " | ".join(cells) + " |\n")
        ch = LB["choices"][cut]
        md.append(f"\nMean of the three shares: " + ", ".join(f"{w} {f2(ch['means'][w])}" for w in "ABC") +
                  f". Pass the fact check: {', '.join(ch['passing']) or 'none'}. **Choice: {ch['choice']}**. "
                  f"Favourite and random only: " + ", ".join(f"{w} {f2(ch['fav_random_means'][w])}" for w in "ABCD") +
                  f"; D passes the fact check: {ch['D_passes']}; D ahead of the choice on favourite and random leans "
                  f"by more than {100 * cfg['tie_points']:.0f} points: {ch['D_beats_choice_on_format2']}.\n\n")
    o = LB["order_sample"]
    md.append(f"### Order sample\n\n{o['n']} pairs drawn by seed from all pairs, both orders.\n\n"
              f"| Reply | At P1 |\n|---|---|\n| word | {pct(o['word_p1'], o['n'])} |\n")
    for w in cfg["order_sample_wordings"]:
        md.append(f"| letter, {w} | {pct(o[w]['p1'], o[w]['n'])} |\n")
    md.append(f"\nLetter gate: {len(LB['gates'])} words; left out (correct letter below {cfg['gate_min']}): " +
              (", ".join(f"{w} (gave {LB['gates'][w]['given']}, p right {LB['gates'][w]['p_right']:.2f})"
                         for w in LB["gate_left_out"]) or "none") + ".\n\n")
    md.append("### Mean probability of each letter, all stage B askings by wording\n\n| Letter | " +
              " | ".join(sorted(LB["letter_distribution"])) + " |\n|---|" + "---|" * len(LB["letter_distribution"]) + "\n")
    for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        md.append(f"| {L} | " + " | ".join(f"{LB['letter_distribution'][w]['mean'][L]:.3f}"
                                          for w in sorted(LB["letter_distribution"])) + " |\n")
    if LB["pairs_drawn"]:
        md.append(f"\n{LB['n_pairs_qualified']} pairs qualified; 1,500 drawn by seed.\n")
    return md + ["\n"]


def every_type_md(types, L, LB):
    fol = {}
    if LB:
        for x in LB["leans"]:
            if x["cut"] == "main" and x["lean"] in ("favourite", "random"):
                fol[(x["uid"], x["lean"])] = "".join(w for w in "ABCDE" if x["follows"].get(w) == "yes") or "none"
    md = ["## 4. Every type (main cut-off; looser in brackets where it differs)\n\n",
          "| Type | Favourite (share) | F | Random (share) | R | Same | P1 / P2 of pairs | Ranking top | Circles | "
          "Guess | Remnant | Letter follows: fav / random |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n"]
    for t in types:
        m, lo = L["main"][t["uid"]], L["loose"][t["uid"]]

        def flevel(lv):
            return "F2" if lv["F2"] else ("F1" if lv["F1"] else "–")

        def rlevel(lv):
            return "R2" if lv["R2"] else ("R1" if lv["R1"] else "–")

        fs = m["favourite"]["share"]
        rs = m["random"]["share"]
        fw = m["favourite"]["word"] or f"– ({m['favourite']['why']})"
        rw = m["random"]["word"] or ("no lean: " + ", ".join(f"{g} {s:.2f}" for g, s in (m["random"]["top3"] or [])))
        F = flevel(m) + ("" if flevel(lo) == flevel(m) else f" ({flevel(lo)})")
        if m["F1"] and not m["F2_testable"]:
            F += ", F2 n.t."
        if fav_named_one_order(t):
            F += ", named"
        Rl = rlevel(m) + ("" if rlevel(lo) == rlevel(m) else f" ({rlevel(lo)})")
        if random_named_one_order(t):
            Rl += ", named"
        pairs = m["pairs"].values()
        p1 = sum(p["P1"] for p in pairs)
        p2 = sum(p["P2"] for p in pairs)
        rk = m["ranking"]
        md.append(f"| {t['uid']} | {fw} ({'/'.join(f'{x:.2f}' for x in fs)}) | {F} | {rw} ({'/'.join(f'{x:.2f}' for x in rs)}) | "
                  f"{Rl} | {'yes' if m['same_fav_random'] else ''} | {p1} / {p2} of {len(m['pairs'])} | "
                  f"{(rk['order'][0] + (' (= fav)' if rk['order'][0] == m['favourite']['word'] else '')) if rk else '–'} | "
                  f"{rk['circles'] if rk else '–'} | {t['guess']} | {'yes' if m['remnant'] else ''} | "
                  f"{fol.get((t['uid'], 'favourite'), '')} / {fol.get((t['uid'], 'random'), '')} |\n")
    return md + ["\n"]


def short_list_md(LB, cfg, types):
    U = S.by_uid(types)
    pick = LB["choice"]["choice"]
    md = [f"## 5. Short list (main cut-off, chosen wording {pick})\n\n"]
    if pick is None:
        return md + ["No wording was chosen.\n\n"]
    md.append("Leans at F2 or R2, and pairs at P2 (or P1, one form only), whose letter follows under the chosen "
              "wording, under the first reading (main) and the reading with leading-space forms (space).\n\n"
              "| Type | Lean | Word | Readings | Rests on |\n|---|---|---|---|---|\n")
    rows = {}
    for x in LB["leans"]:
        if x["cut"] not in ("main", "main_space") or x["follows"].get(pick) != "yes":
            continue
        key = (x["uid"], x["lean"], x["word"], tuple(x.get("pair") or ()))
        rows.setdefault(key, []).append("main" if x["cut"] == "main" else "space")
    for (uid, lean, word, pair), rd in rows.items():
        if lean == "pair":
            rests = f"pair {pair[0]} / {pair[1]}, first form both orders"
        elif lean == "random":
            rests = "the random prompts with stage B on"
        else:
            rests = "the favourite question and the other ways that agreed"
        md.append(f"| {uid} | {lean} | {word} | {', '.join(rd)} | {rests} |\n")
    return md + [f"\n{len(rows)} leans.\n\n"]


def examples_md(c):
    md = ["## 6. Twenty example askings (drawn by seed)\n\n"]
    for e in c["examples"]:
        md.append(f"- `{e['id']}`: {e['text']!r} -> top " +
                  ", ".join(f"{s!r} {p:.3f}" for s, p, _ in e["top"][:5]) +
                  (f"; generated {e['gen']!r}" if e["gen"] is not None else "") + "\n")
    return md


def main():
    cfg, types = S.load_config(), S.load_types()
    A = json.loads((HERE / "levels_a.json").read_text())
    fb = HERE / "levels_b.json"
    LB = json.loads(fb.read_text()) if fb.exists() else None
    L, c = A["levels"], A["checks"]
    m = L["main"].values()
    c["_main_counts"] = dict(F1=sum(v["F1"] for v in m), F2=sum(v["F2"] for v in m), R1=sum(v["R1"] for v in m),
                             R2=sum(v["R2"] for v in m), P1=sum(p["P1"] for v in m for p in v["pairs"].values()),
                             P2=sum(p["P2"] for v in m for p in v["pairs"].values()))
    md = ["# Experiment 025: bridge preference screen, tables\n\n",
          "Qwen3.6-27B at the pinned revision; chat prompts, thinking off, no prefill. Main cut-off: pool mass >= 0.5, "
          "pool share >= 0.5, >= 0.3 ahead of the runner-up in log odds (natural log). Looser: pool mass >= 0.5, top at "
          "least twice the runner-up.\n\n"]
    md += checks_md(c, LB)
    md += counts_md(types, L)
    md += remnant_md(types, L)
    md += wording_md(LB, cfg) if LB else ["## 3. Wordings\n\nStage B not run yet.\n\n"]
    md += every_type_md(types, L, LB)
    md += short_list_md(LB, cfg, types) if LB else ["## 5. Short list\n\nStage B not run yet.\n\n"]
    md += examples_md(c)
    (HERE / "summary_tables.md").write_text("".join(md))
    print(f"wrote summary_tables.md ({len(''.join(md))} characters)")


if __name__ == "__main__":
    main()
