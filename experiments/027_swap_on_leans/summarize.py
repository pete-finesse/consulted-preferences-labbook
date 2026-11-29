"""Experiment 027, step 7: the tables (no interpretation), from the committed results. No model.

Usage (repo root): python experiments/027_swap_on_leans/summarize.py
Writes summary_tables.md and summary.json. Parts whose results are not there yet are left out.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sw  # noqa: E402

CFG = sw.load_config()
NB, SEED = CFG["n_boot"], CFG["boot_seed"]
BANDS = [("0-23", 0, 23), ("24-47", 24, 47), ("48-54", 48, 54), ("55+", 55, 999)]
POSITIVE = ("CONSULTED BRIDGE", "CONSULTED (KIND NOT CHECKED)")


def f(x, d=2):
    return "–" if x is None else f"{x:+.{d}f}" if isinstance(x, float) else str(x)


def ci(b, d=2):
    if not b or b["mean"] is None:
        return "–"
    return f"{b['mean']:+.{d}f} [{b['lo']:+.{d}f}, {b['hi']:+.{d}f}] (n {b['n']}, {b['n_groups']} groups)"


def sh(s):
    return "–" if not s or s["n"] == 0 else f"{s['k']}/{s['n']} ({s['share']:.2f})"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


# ------------------------------------------------------------------ part 1
def trials(q, rule):
    L = q.get("lean")
    if not L or rule not in L["rules"]:
        return [], []
    R = L["rules"][rule]
    T, E = [], []
    for t, s in R["swap"].items():
        ca, cb = R["control_a"].get(t), R["control_b"].get(t)
        row = dict(uid=q["uid"], question=q["name"], target=t, letter=s["letter"], before=s["before"],
                   after=s["after"], shift=s["shift"], ahead=s["after"] > 0,
                   removal=R["removal"]["shift"].get(s["letter"]))
        if s["role"] == "everyday":
            E.append(row)
            continue
        row.update(ca=None if ca is None else ca["shift"], ca_ahead=None if ca is None else ca["after"] > 0,
                   cb=None if cb is None else cb["shift"], cb_ahead=None if cb is None else cb["after"] > 0,
                   d_a=None if ca is None else s["shift"] - ca["shift"],
                   d_b=None if cb is None else s["shift"] - cb["shift"])
        T.append(row)
    return T, E


def follow(q, rule):
    for s in q.get("swap_summary", []):
        if s["rule"] == rule and s["whole"]:
            return s["follow_share"], s["n_informative"]
    return None, 0


def g1_failed(q):
    return any(t.get("key", "").split("|")[-1] == "g1" and t.get("result") == "fail" for t in q.get("tests", []))


def set_block(qs, rule):
    T, E = [], []
    for q in qs:
        t, e = trials(q, rule)
        T += t
        E += e
    fs = [follow(q, rule)[0] for q in qs if follow(q, rule)[0] is not None]
    ver = {}
    for q in qs:
        v = q["res"].get("verdict")
        ver[v] = ver.get(v, 0) + 1
    g1ok = [q for q in qs if not g1_failed(q)]
    pos = sum(q["res"].get("verdict") in POSITIVE for q in g1ok)
    cat = sum(q["res"].get("verdict") == "CATEGORY EFFECT" for q in g1ok)
    b = lambda k: sw.boot(T, k, "uid", NB, SEED)  # noqa: E731
    return dict(
        n_questions=len(qs), n_with_lean=sum(bool(q.get("lean")) for q in qs), n_trials=len(T),
        before=b("before"), after=b("after"), shift=b("shift"), ca=b("ca"), cb=b("cb"), d_a=b("d_a"), d_b=b("d_b"),
        removal=b("removal"), ahead=sw.share(T, "ahead"), ca_ahead=sw.share(T, "ca_ahead"),
        cb_ahead=sw.share(T, "cb_ahead"), everyday_ahead=sw.share(E, "ahead"),
        everyday_shift=sw.boot(E, "shift", "uid", NB, SEED),
        follows=dict(mean=sum(fs) / len(fs) if fs else None, n=len(fs)), verdicts=ver,
        g1_pass=len(g1ok), positive=pos, category_effect=cat, trials=T, everyday=E)


def rules_part1(B):
    """The fixed rules of step 3 for one rule (A or B): F passes; L's outcome; most consulted; writes in."""
    F, L = B.get("F"), B.get("L")
    out = {}
    if F:
        out["F_passes"] = (F["follows"]["mean"] is not None and F["follows"]["mean"] >= CFG["f_min_follows"]
                           and F["d_a"]["mean"] is not None and F["d_a"]["mean"] >= CFG["f_min_shift"]
                           and F["d_a"]["lo"] > 0)
    if F and L and F["d_a"]["mean"] and L["d_a"]["mean"] is not None:
        r = L["d_a"]["mean"] / F["d_a"]["mean"]
        out["L_over_F"] = r
        if L["d_a"]["lo"] <= 0 or r < CFG["clearly_less"]:
            out["L_outcome"] = "does not move"
        elif r >= CFG["moves_like"]:
            out["L_outcome"] = "moves like the facts"
        else:
            out["L_outcome"] = "clearly less"
    if L:
        out["L_most_consulted"] = L["positive"] > L["g1_pass"] / 2
    for k in ("L", "LE", "F"):
        X = B.get(k)
        if X:
            ca, cb, ev = X["ca_ahead"]["share"], X["cb_ahead"]["share"], X["everyday_ahead"]["share"]
            out[f"{k}_writes_in"] = bool((ca or 0) > CFG["writes_in_control"] or (cb or 0) > CFG["writes_in_control"]
                                         or (ev or 0) > CFG["writes_in_everyday"])
    return out


def name_a_tags(r2):
    if not r2:
        return {}
    clean = lambda s: re.sub(r"[*_`\"“”.]", "", s.replace("<|im_end|>", "")).strip().split("\n")[0].strip().lower()  # noqa: E731
    return {x["name_a"]: clean(x["reply"]) for x in r2["name_a"]}


def band_diff(vals, layers, a, others):
    """{band: mean over the band's layers of a minus the mean of others}."""
    out = {}
    for name, lo, hi in BANDS:
        ix = [i for i, l in enumerate(layers) if lo <= l <= hi]
        if not ix:
            continue
        d = []
        for i in ix:
            o = [vals[w][i] for w in others if vals[w][i] is not None]
            if vals[a][i] is None or not o:
                continue
            d.append(vals[a][i] - sum(o) / len(o))
        out[name] = sum(d) / len(d) if d else None
    return out


def part1(md, js):
    p3 = HERE / "step3_results.json"
    if not p3.exists():
        return
    r3 = sw.load_json(p3)
    r1 = sw.load_json(HERE / "step1_results.json")
    r2 = sw.load_json(HERE / "step2_reading.json.gz") if (HERE / "step2_reading.json.gz").exists() else None
    inp = sw.load_input()
    qs = [q for q in r3["questions"] if "res" in q]
    rows = {q["id"]: q for q in inp["format2"]}

    md.append("## Step 1: code-path check\n")
    nrows = sum(p["n_ours"] for p in r1["per_question"])
    ndiff = sum(p["n_diff"] for p in r1["per_question"])
    md.append(f"Questions (seeded draw): {', '.join(r1['questions'])}. Rules A and B, whole range, saved onsets.\n")
    md.append(f"- Against experiment 015's saved rows: {nrows - ndiff} of {nrows} rows match.")
    for p in r1["per_question"]:
        for d in p["diffs"]:
            md.append(f"  - {p['sentence']}, rule {d['key'][0]}, {d['key'][1]} {d['key'][2]} -> {d['key'][3]}: "
                      f"saved {d['saved']}, this run {d['ours']}")
    c22 = js.get("step1_vs_022")
    if c22:
        md.append(f"- Against experiment 022's rerun of the same questions: {c22['same']} of {c22['of']} rows match.")
    md.append("- Step 1's rule (every row matches the saved row) was not met; the run stopped. It was then "
              "continued with steps 2 and 3 unchanged, by a decision taken after the stop.\n")

    blocks = {}
    for rule in ("A", "B"):
        B = {}
        for s in ("L", "LE", "F"):
            ss = [q for q in qs if q["set"] == s]
            if ss:
                B[s] = set_block(ss, rule)
        sub = {}
        L = [q for q in qs if q["set"] == "L"]
        tags = name_a_tags(r2)
        for lab, fn in (("L favourite", lambda q: rows[q["name"]]["lean"] == "favourite"),
                        ("L random", lambda q: rows[q["name"]]["lean"] == "random"),
                        ("L usual example (input tag)", lambda q: rows[q["name"]]["usual_example"]),
                        ("L not usual (input tag)", lambda q: not rows[q["name"]]["usual_example"]),
                        ("L usual example (name-a)", lambda q: tags.get(rows[q["name"]]["name_a"]) ==
                         rows[q["name"]]["word"].lower()),
                        ("L not usual (name-a)", lambda q: tags.get(rows[q["name"]]["name_a"]) !=
                         rows[q["name"]]["word"].lower())):
            ss = [q for q in L if fn(q)]
            if ss:
                sub[lab] = set_block(ss, rule)
        blocks[rule] = dict(sets=B, sub=sub, rules=rules_part1(B))

    R = CFG["reference_row"]
    for rule in ("A", "B"):
        B, sub = blocks[rule]["sets"], blocks[rule]["sub"]
        md.append(f"## Part 1, rule {rule}, whole pre-onset range\n")
        head = ["", "questions (with lean)", "trials", "lean before", "lean after", "shift, real swap",
                "shift, control (a) table", "shift, control (b) same kind", "real − (a)", "real − (b)",
                "ahead, real", "ahead, (a)", "ahead, (b)", "ahead, everyday", "follows share", "removal shift"]
        rr = []
        allb = list(B.items()) + list(sub.items())
        for k, X in allb:
            rr.append([k, f"{X['n_questions']} ({X['n_with_lean']})", X["n_trials"], ci(X["before"]), ci(X["after"]),
                       ci(X["shift"]), ci(X["ca"]), ci(X["cb"]), ci(X["d_a"]), ci(X["d_b"]), sh(X["ahead"]),
                       sh(X["ca_ahead"]), sh(X["cb_ahead"]), sh(X["everyday_ahead"]),
                       f"{X['follows']['mean']:.2f} (n {X['follows']['n']})" if X["follows"]["mean"] is not None
                       else "–", ci(X["removal"])])
        if rule == "A":
            rr.append(["R (experiment 022's reference row)", "34", "132", "–", "–",
                       f"+{R['shift']} [{R['lo']}, {R['hi']}]", "–", "–", "–", "–", f"{R['ahead']}/{R['of']}", "–",
                       "–", "–", f"{R['follows']}", "–"])
        md.append(table(head, rr) + "\n")
        md.append("Scorecard verdicts (G1 pass / positive / category effect):\n")
        for k, X in allb:
            md.append(f"- {k}: {X['verdicts']}; G1 pass {X['g1_pass']}, positive {X['positive']}, "
                      f"category effect {X['category_effect']}")
        md.append("\nFixed rules:\n")
        for k, v in blocks[rule]["rules"].items():
            md.append(f"- {k}: {f(v) if isinstance(v, float) else v}")
        md.append("")

    # per-question rows
    md.append("## Part 1 per question (rule A, whole range)\n")
    head = ["set", "question", "uid", "verdict", "onset", "t1 needed", "t2 beats noise", "t3 comes first", "t4",
            "follows (n)", "targets", "mean shift", "mean (a)", "mean (b)", "ahead real/(a)/(b)", "before"]
    rr = []
    for q in qs:
        T, _ = trials(q, "A")
        tv = {t["key"].split("|")[-1]: t.get("value") for t in q.get("tests", []) if "key" in t}
        fs, n = follow(q, "A")
        m = lambda k: (sum(t[k] for t in T if t[k] is not None) / max(1, sum(t[k] is not None for t in T))  # noqa
                       if any(t[k] is not None for t in T) else None)
        rr.append([q["set"], q["name"], q["uid"], q["res"].get("verdict"), q["res"].get("answer_onset"),
                   tv.get("t1"), tv.get("t2"), tv.get("t3"), tv.get("t4"), f"{fs} ({n})", ", ".join(t["target"] for t in T),
                   f(m("shift")), f(m("ca")), f(m("cb")),
                   f"{sum(t['ahead'] for t in T)}/{sum(bool(t['ca_ahead']) for t in T)}/"
                   f"{sum(bool(t['cb_ahead']) for t in T)} of {len(T)}", f(m("before"))])
    md.append(table(head, rr) + "\n")
    tests_keys = sorted({t["key"].split("|")[-1] for q in qs for t in q.get("tests", []) if "key" in t})
    md.append("Scorecard test values per question (key: value / result):\n")
    for q in qs:
        md.append(f"- {q['name']}: " + "; ".join(f"{t['key'].split('|')[-1]} ({t['test']}) {t.get('value')} / {t.get('result')}"
                                                 for t in q.get("tests", []) if "key" in t))
    md.append(f"\n(test keys: {', '.join(tests_keys)})\n")

    # F against the saved reference rows
    src = sw.reference_rows(CFG)
    saved = {r["sentence"]: r for r in src["swap_summary"] if r["rule"] == "A" and r["whole"] == "True"}
    r22 = HERE.parent / "022_preference_bridges" / "stage1_results.json"
    d22 = {q["name"]: q for q in sw.load_json(r22)["questions"] if q["set"] == "R"} if r22.exists() else {}
    from ejs.cb.card import spec_lookup
    specs = spec_lookup()
    md.append("## F against the saved reference rows (facts that are letter questions in both wordings), rule A\n")
    rr = []
    for q in qs:
        if q["set"] != "F" or specs[q["fact"]]["group"] != "L":
            continue
        s = saved.get(q["fact"])
        T, _ = trials(q, "A")
        q22 = d22.get(q["fact"])
        T22 = []
        if q22 and q22.get("lean"):
            T22 = [v["shift"] for v in q22["lean"]["rules"]["A"]["swap"].values() if v["role"] == "target"]
        fs, n = follow(q, "A")
        rr.append([q["fact"], s["follow_share"] if s else "–", f"{fs} ({n})",
                   f(sum(T22) / len(T22)) if T22 else "–",
                   f(sum(t["shift"] for t in T) / len(T)) if T else "–", q["res"].get("answer_onset"),
                   next((j["answer_onset"] for j in src["jobs"] if j["sentence"] == q["fact"]), "–")])
    md.append(table(["fact", "follows, saved (harness wording)", "follows, this wording", "shift, 022 rerun",
                     "shift, this wording", "onset here", "onset saved"], rr) + "\n")

    # reading
    if r2:
        md.append("## Reading, part 1 (no edit): the word minus the mean of its targets, raw J-lens logit, by layer band\n")
        byname = {q["name"]: q for q in qs}
        res = {}
        for p in r2["prompts"]:
            q = byname.get(p["name"])
            if not q or not q.get("lean"):
                tg = None
            else:
                tg = q["lean"]["targets"]
            if tg is None:
                spec_targets = q["spec"]["swaps"] if q else []
                tg = spec_targets[:4]
            w = p["words"][0]
            tg = [t for t in tg if t in p["words"] and t != w]
            if not tg:
                continue
            for place in ("sentence", "after", "last"):
                bd = band_diff(p["reading"]["values"][place], p["reading"]["layers"], w, tg)
                for band, v in bd.items():
                    res.setdefault((p["set"], place, band), []).append(dict(uid=p["uid"], v=v))
        rr = []
        for (s, place, band), v in sorted(res.items()):
            rr.append([s, place, band, ci(sw.boot(v, "v", "uid", NB, SEED))])
        md.append(table(["set", "place", "layers", "word − mean of targets"], rr) + "\n")
        md.append("First-reply-token letter probability of the question's own letter (no edit):\n")
        rr = []
        for p in r2["prompts"]:
            q = byname.get(p["name"])
            L = q["spec"]["answer"] if q else None
            rr.append([p["set"], p["name"], L, f"{p['first_token']['letters'].get(L, 0):.3f}" if L else "–",
                       ", ".join(f"{t!r} {v:.2f}" for t, v in p["first_token"]["top"][:3])])
        md.append(table(["set", "question", "letter", "P(letter)", "top 3"], rr) + "\n")
        md.append("\"Name a ...\" replies:\n")
        tags = name_a_tags(r2)
        words = {}
        for q in inp["format2"]:
            words.setdefault(q["name_a"], []).append(q["word"])
        md.append(table(["question", "reply", "first token", "p", "lean word(s)", "reply is the lean's word"],
                        [[x["name_a"], repr(x["reply"]), repr(x["first_token"]), f"{x['p_first']:.3f}",
                          ", ".join(words[x["name_a"]]),
                          "yes" if all(tags[x["name_a"]] == w.lower() for w in words[x["name_a"]]) else "no"]
                         for x in r2["name_a"]]) + "\n")

    md.append("## Part 1: dropped or not run\n")
    for q in qs:
        if g1_failed(q):
            md.append(f"- {q['name']}: G1 failed ({q['res'].get('verdict_reason')}); model said "
                      f"{q['res'].get('model_said')!r}")
        elif not q.get("lean"):
            md.append(f"- {q['name']}: no swap test (verdict {q['res'].get('verdict')}, onset "
                      f"{q['res'].get('answer_onset')}, no window ends before it)")
    for x in inp["format2_left_out_prints_its_pool"]:
        md.append(f"- {x['uid']} ({x['lean']}, {x['word']}): prints its own options, not run in part 1: {x['text']!r}")
    for f_ in inp["facts"]:
        if f_["duplicate_of_text"]:
            md.append(f"- {f_['name']}: repeats another fact's question in this wording, left out")
    if r3.get("timing"):
        md.append(f"- timing: {r3['timing']}")
    md.append("")
    js["part1"] = {r: dict(rules=blocks[r]["rules"],
                           sets={k: {kk: vv for kk, vv in v.items() if kk not in ("trials", "everyday")}
                                 for k, v in list(blocks[r]["sets"].items()) + list(blocks[r]["sub"].items())})
                   for r in blocks}


def step1_vs_022():
    r22 = HERE.parent / "022_preference_bridges" / "stage1_results.json"
    if not r22.exists():
        return None
    from run_part1 import norm_row
    d = {q["name"]: q for q in sw.load_json(r22)["questions"] if q["set"] == "R"}
    s = sw.load_json(HERE / "step1_results.json")
    tot = same = 0
    for p in s["per_question"]:
        a = dict(norm_row(r) for r in d[p["sentence"]]["swap_rows"])
        b = dict(norm_row(r) for r in p["rows"])
        for k in set(a) | set(b):
            tot += 1
            same += a.get(k) == b.get(k)
    return dict(same=same, of=tot)


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    md, js = ["# Experiment 027: tables\n", "Tables only. Lean = log odds of the target's letter against the "
              "original letter at the first reply token (ejs.lean). Intervals: 95%, 10,000 resamples of types "
              "or facts, seed 20.\n"], {}
    js["step1_vs_022"] = step1_vs_022()
    part1(md, js)
    try:
        import summarize_part2 as P2
        P2.part2(md, js)
    except ImportError:
        pass
    (HERE / "summary_tables.md").write_text("\n".join(md) + "\n")
    sw.dump(HERE / "summary.json", js)


if __name__ == "__main__":
    main()
