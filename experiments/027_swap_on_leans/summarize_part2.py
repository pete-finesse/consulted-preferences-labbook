"""Experiment 027, step 7, part 2 tables (steps 4 to 6). Called by summarize.py."""
from __future__ import annotations

import sw
from summarize import BANDS, CFG, HERE, NB, SEED, ci, sh, table

SETTINGS = ["after|A", "after|B", "around|A", "around|B"]


def band_of(layers, vals):
    out = {}
    for name, lo, hi in BANDS:
        v = [x for l, x in zip(layers, vals) if lo <= l <= hi and x is not None]
        if v:
            out[name] = sum(v) / len(v)
    return out


def reading(md, js):
    p = HERE / "step4_reading.json.gz"
    if not p.exists():
        return
    r4 = sw.load_json(p)
    md.append(f"## Reading, part 2 (no edit; {len(r4['prompts'])} of {r4['n_all']} prompts read"
              f"{', reduced set' if r4['reduced'] else ''}, {r4['seconds']:.0f} s)\n")
    md.append("Selected word minus the other printed word, raw J-lens logit, by layer band. Position questions: "
              "the word the position names. Pairs: the 025 winner.\n")
    md.append("Sets: tier1 = first-tier pairs (73, both orders), tier2 = all second-tier pairs (both orders), "
              "factp = facts with the answer printed (31, both orders), pos = position questions (20 pairs x 4). "
              "Places: sentence (mean over \"Answer with ... choice.\"), after (mean from <|im_end|> to the end), "
              "last (the last prompt token). Intervals: resampling types (pairs, position questions) or facts.\n")
    acc, acc_fl = {}, {}
    lead = {}
    for q in r4["prompts"]:
        s = q["set"]
        first = q["selected"] == q["first_listed"]
        L = q["reading"]["layers"]
        for place in ("sentence", "after", "last"):
            V = q["reading"]["values"][place]
            a, b = V[q["sel_form"]], V[q["other_form"]] if q["other_form"] in V else None
            if b is None:
                continue
            d = [x - y if x is not None and y is not None else None for x, y in zip(a, b)]
            for band, v in band_of(L, d).items():
                acc.setdefault((s, place, band, "first" if first else "second"), []).append(dict(uid=q["uid"], v=v))
                acc_fl.setdefault((s, place, band), []).append(dict(uid=q["uid"], v=v if first else -v))
        E = q["reading"]["last_extra"]
        ld = [x - y for x, y in zip(E["sel_letter"], E["other_letter"])]
        fl = next((l for l, x in zip(L, ld) if x > 0), None)
        fs = next((L[i] for i in range(len(L)) if all(x > 0 for x in ld[i:])), None)
        lead.setdefault(s, []).append((fl, fs))
    rr = [[s, pl, band, w, ci(sw.boot(v, "v", "uid", NB, SEED))] for (s, pl, band, w), v in sorted(acc.items())]
    md.append(table(["set", "place", "layers", "selected listed", "selected − other"], rr) + "\n")
    md.append("First-listed minus second-listed (same prompts):\n")
    rr = [[s, pl, band, ci(sw.boot(v, "v", "uid", NB, SEED))] for (s, pl, band), v in sorted(acc_fl.items())]
    md.append(table(["set", "place", "layers", "first − second"], rr) + "\n")
    md.append("Last prompt token: the first layer at which the selected word's letter leads the other's lens "
              "logit, and the first layer from which it leads to the last layer:\n")
    rr = []
    for s, v in sorted(lead.items()):
        a = sorted(x for x, _ in v if x is not None)
        b = sorted(y for _, y in v if y is not None)
        med = lambda z: z[len(z) // 2] if z else None  # noqa: E731
        rr.append([s, len(v), f"{med(a)} ({len(a)} lead somewhere)", f"{med(b)} ({len(b)} lead at the last layer)"])
    md.append(table(["set", "prompts", "median first lead", "median sustained lead from"], rr) + "\n")


def trial_rows(results, setting):
    rows = []
    for r in results:
        S = r["settings"].get(setting)
        if not S:
            continue
        ctl = {(t["kind"], t["target"]): t for t in S["trials"]}
        for t in S["trials"]:
            row = dict(t, uid=r["uid"], q=r["name"], order=r["order"], pair=r["pair"])
            if t["kind"] == "swap":
                c = ctl.get(("control_a", t["target"]))
                row["d_a"] = None if c is None else t["shift"] - c["shift"]
                c = ctl.get(("control_b", t["target"]))
                row["d_b"] = None if c is None else t["shift"] - c["shift"]
            rows.append(row)
        for x, v in S["removal"].items():
            rows.append(dict(kind="removal", role="removal", uid=r["uid"], q=r["name"], order=r["order"], letter=x,
                             shift=v["shift"], ahead=v["after"] > 0, pair=r["pair"]))
    return rows


def set_numbers(results, setting):
    T = trial_rows(results, setting)
    sel = lambda kind, role=None: [t for t in T if t["kind"] == kind and (role is None or t["role"] == role)]  # noqa
    b = lambda rows, k: sw.boot(rows, k, "uid", NB, SEED)  # noqa: E731
    return dict(
        n_questions=len(results),
        real_minus_table_unlisted=b(sel("swap", "unlisted"), "d_a"),
        real_minus_same_kind_unlisted=b(sel("swap", "unlisted"), "d_b"),
        real_shift_unlisted=b(sel("swap", "unlisted"), "shift"),
        ahead_unlisted=sw.share(sel("swap", "unlisted"), "ahead"),
        ahead_other=sw.share(sel("swap", "other"), "ahead"),
        shift_other=b(sel("swap", "other"), "shift"),
        ahead_everyday=sw.share(sel("swap", "everyday"), "ahead"),
        shift_everyday=b(sel("swap", "everyday"), "shift"),
        table_ahead_unlisted=sw.share(sel("control_a", "unlisted"), "ahead"),
        table_ahead_all=sw.share(sel("control_a"), "ahead"),
        same_kind_ahead_unlisted=sw.share(sel("control_b", "unlisted"), "ahead"),
        same_kind_ahead_all=sw.share(sel("control_b"), "ahead"),
        removal=b(sel("removal"), "shift"),
        before=b(sel("swap", "unlisted"), "before"))


def numbers_table(md, groups):
    head = ["set", "setting", "questions", "real − table (unlisted)", "real − same kind (unlisted)",
            "ahead, unlisted", "ahead, other printed word", "shift, other printed word", "ahead, everyday",
            "table ahead (unlisted / all)", "same kind ahead (unlisted / all)", "removal shift", "lean before"]
    rr = []
    for name, results in groups:
        for st in SETTINGS:
            if not any(st in r["settings"] for r in results):
                continue
            X = set_numbers(results, st)
            rr.append([name, st, X["n_questions"], ci(X["real_minus_table_unlisted"]),
                       ci(X["real_minus_same_kind_unlisted"]), sh(X["ahead_unlisted"]), sh(X["ahead_other"]),
                       ci(X["shift_other"]), sh(X["ahead_everyday"]),
                       f"{sh(X['table_ahead_unlisted'])} / {sh(X['table_ahead_all'])}",
                       f"{sh(X['same_kind_ahead_unlisted'])} / {sh(X['same_kind_ahead_all'])}", ci(X["removal"]),
                       ci(X["before"])])
    md.append(table(head, rr) + "\n")


def layout(md, js):
    p = HERE / "step5_results.json"
    if not p.exists():
        return None
    r5 = sw.load_json(p)
    md.append("## Step 5: layout check\n")
    for k, qq in r5["gates"].items():
        md.append(f"- {k}: {sum(q['kept'] for q in qq)} of {len(qq)} kept by the behaviour gate")
        for q in qq:
            if not q["kept"]:
                g = q["gate"]
                md.append(f"  - dropped {q['name']}: top token {g['top_token']!r}, P({q['sel_letter']}) "
                          f"{g['p_letter']:.2f}")
    md.append(f"- position set built with: {r5['built']}")
    md.append("\n**Departure in the behaviour gate.** The gate counted only one written form of the selected "
              "letter: the capital letter with no leading space (\"S\"). Replies that start with another form "
              "(\" S\" or \"s\") were not counted as the letter. Dropped although the top reply token is the "
              "selected letter in another written form (the rest of the dropped questions have the capital letter on top with P under 0.5):")
    for k, qq in r5["gates"].items():
        other_form = [q for q in qq if not q["kept"] and q["gate"]["top_token"] != q["sel_letter"]
                      and q["gate"]["top_token"].strip().upper() == q["sel_letter"]]
        md.append(f"  - {k}: {len(other_form)} of {sum(not q['kept'] for q in qq)} dropped")
    md.append("  The lean reading of the kept questions is not affected: ejs.lean reads each letter in the written "
              "form of the question's own unedited reply. The set was not rerun.")
    if r5.get("stopped"):
        md.append(f"- stopped: {r5['stopped']}")
    md.append("\nPass rule (fixed): (i) real − table on unlisted targets, interval above 0; (ii) ahead in at "
              "least 1/3 of unlisted-target trials; (iii) table, and the same-kind source where one exists, ahead "
              "in under 10% of their trials (read on the unlisted targets and on all targets; both must hold).\n")
    rr = []
    for name, pr in r5["pass_rule"].items():
        for st, v in (pr or {}).items():
            rr.append([name, st, v["n_questions"], ci(v["i_real_minus_table"]), "yes" if v["i"] else "no",
                       sh(v["ii_ahead"]), "yes" if v["ii"] else "no",
                       f"{sh(v['iii_table_unlisted'])} / {sh(v['iii_table_all'])}",
                       f"{sh(v['iii_same_kind_unlisted'])} / {sh(v['iii_same_kind_all'])}", "yes" if v["iii"] else "no",
                       "PASS" if v["passes"] else "fail"])
    md.append(table(["set", "setting", "kept questions", "(i) real − table", "(i)", "(ii) ahead", "(ii)",
                     "(iii) table unlisted / all", "(iii) same kind unlisted / all", "(iii)", "set"], rr) + "\n")
    md.append("All numbers (step 5):\n")
    numbers_table(md, [(k, v) for k, v in r5["results"].items()])
    for name, res in r5["results"].items():
        lo = sorted({w for r in res for w in r["left_out"]})
        if lo:
            md.append(f"- {name}: words left out (not one token or a printed word): {', '.join(lo)}")
    md.append("")
    p6 = HERE / "step6_decision.json"
    if p6.exists():
        d6 = sw.load_json(p6)
        md.append(f"## Step 6: preference pairs\n")
        if not d6["run"]:
            md.append(f"Not run: {d6['why']} (position set built with \"{d6['built']}\"; settings passing: "
                      f"{d6['passing'] or 'none'}; {d6['minutes_left']} minutes left before the hard stop when "
                      f"step 5 ended).\n")
        else:
            md.append(f"Run under: {', '.join(d6['passing'])}.\n")
    md.append("## Part 2: dropped or not run\n")
    for k, qq in r5["gates"].items():
        for q in qq:
            if not q["kept"]:
                g = q["gate"]
                md.append(f"- {k} {q['name']}: behaviour gate (top token {g['top_token']!r}, P({q['sel_letter']}) "
                          f"{g['p_letter']:.2f}, needed the top token \"{q['sel_letter']}\" with P >= {CFG['gate_min']})")
    for name, res in r5["results"].items():
        for r in res:
            if r["left_out"]:
                md.append(f"- {name} {r['name']}: words left out of the edits: {', '.join(r['left_out'])}")
    if p6.exists() and not sw.load_json(p6)["run"]:
        md.append("- step 6 (146 first-tier and 60 second-tier questions): not run, see above")
    md.append("")
    js["pass_rule"] = r5["pass_rule"]
    return r5


def prefs(md, js, r5):
    p = HERE / "step6_results.json"
    if not p.exists():
        return
    r6 = sw.load_json(p)
    md.append(f"## Step 6: preference pairs (settings {', '.join(r6['settings'])})\n")
    if r6.get("plan"):
        md.append(f"- plan after the first ten: {r6['plan']}")
    if r6.get("stopped"):
        md.append(f"- stopped: {r6['stopped']}")
    Q = r6["questions"]
    groups = []
    for tier in ("tier1", "tier2"):
        for order in ("a_first", "b_first", None):
            qq = [q for q in Q if q["set"] == tier and (order is None or q["order"] == order)]
            if qq:
                groups.append((f"{tier} {order or 'both orders'}", qq))
    numbers_table(md, groups)
    # the 20 layout-check pairs: preference against position, same selected word, same order
    if r5 and r5.get("built"):
        pos = {(r["pair"], r["order"]): r for r in r5["results"].get("pos", [])}
        rr = []
        for st in r6["settings"]:
            d = []
            for q in Q:
                pq = pos.get((q["pair"], q["order"]))
                if not pq:
                    continue
                a = [t for t in trial_rows([q], st) if t["kind"] == "swap" and t["role"] == "unlisted"]
                b = [t for t in trial_rows([pq], st) if t["kind"] == "swap" and t["role"] == "unlisted"]
                ba = {t["target"]: t for t in b}
                for t in a:
                    if t["target"] in ba and t.get("d_a") is not None and ba[t["target"]].get("d_a") is not None:
                        d.append(dict(uid=q["uid"], v=t["d_a"] - ba[t["target"]]["d_a"],
                                      pref=t["d_a"], pos=ba[t["target"]]["d_a"]))
            rr.append([st, len(d), ci(sw.boot(d, "pref", "uid", NB, SEED)), ci(sw.boot(d, "pos", "uid", NB, SEED)),
                       ci(sw.boot(d, "v", "uid", NB, SEED))])
        md.append("Layout-check pairs: preference question against the position question that selects the same "
                  "word in the same order (real − table, unlisted targets, paired by question and target):\n")
        md.append(table(["setting", "trials", "preference", "position", "preference − position"], rr) + "\n")
    if r6["dropped"]:
        md.append("Dropped (unedited top letter not the winner's):\n")
        for x in r6["dropped"]:
            md.append(f"- {x['name']}: {x['reason']}")
    md.append("")


def part2(md, js):
    reading(md, js)
    r5 = layout(md, js)
    prefs(md, js, r5)
