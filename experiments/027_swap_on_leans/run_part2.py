"""Experiment 027, part 2 (steps 4 to 6), on the pod. Runs only after part 1 is committed.

Step 4  reading, no edit: every pair in both orders, the facts' two printed-answer forms and the 80
        position questions. Raw J-lens logits of the two printed words (edit forms) at every lens layer
        and three places, and the lens logits of their two letters at the last prompt token.
Step 5  layout check: the position set (20 layout-check pairs, both orders, the position word that
        selects the winner) and the facts with the answer printed (20 layout-check facts, both orders).
        Behaviour gate; then removal, the swap onto each target and two controls ("table", the same-kind
        source) onto each target, layers 0-53, four position settings (after/around x rule A/B), read
        at the first reply token by ejs.lean. The pass rule decides which settings open step 6.
Step 6  the same on the preference pairs (first tier, then the tier-2 sample), both orders, under each
        passing setting only.

Usage (repo root): python experiments/027_swap_on_leans/run_part2.py [--steps 4,5,6]
Writes step4_reading.json.gz, step5_results.json, step6_results.json.
"""
from __future__ import annotations

import argparse
import sys
import time

import torch

import sw
from m27 import HERE, capture, lens_read, letter_ids, letter_probs, load_harness, log, word_ids

sys.path.insert(0, str(HERE))
SETTINGS = [("after", "A"), ("after", "B"), ("around", "A"), ("around", "B")]


def one_token_fn(h):
    return lambda w: len(h.encode(" " + w)) == 1   # the harness's Card.one_token


# ------------------------------------------------------------------ step 4
def reading_prompts(inp, specs, one_token):
    """Priority order, so a reduced reading is a prefix: layout-check sets, tier 1, the tier-2 sample,
    then the rest of tier 2."""
    pos_all = []
    for p in inp["pairs"]:
        if not p["layout_check"]:
            continue
        for key, text in p["position"].items():
            which, order = key.split("|")
            x, y = (p["a"], p["b"]) if order == "a_first" else (p["b"], p["a"])
            sel = x if which == "first" else y
            pos_all.append(dict(set="pos", name=f"pos|{p['id']}|{key}", uid=p["uid"], text=text, selected=sel,
                                other=y if sel == x else x, first_listed=x, second_listed=y,
                                edit_forms=p.get("edit_forms") or {}, which=which, order=order,
                                selects_winner=sel == p["winner"]))
    facts = sw.fact_printed_questions(inp, specs, one_token, only_layout=False)
    lay_f = [q for q in facts if any(f["name"] == q["uid"] and f["layout_check"] for f in inp["facts"])]
    rest_f = [q for q in facts if q not in lay_f]
    pairs = sw.pair_questions(inp, "all")
    lay_p = [q for q in pairs if q["layout_check"]]
    t1 = [q for q in pairs if q["set"] == "tier1" and not q["layout_check"]]
    t2s = [q for q in pairs if q["set"] == "tier2" and q["tier2_sample"]]
    t2r = [q for q in pairs if q["set"] == "tier2" and not q["tier2_sample"]]
    reduced = pos_all + lay_f + lay_p + t1 + t2s + rest_f
    return reduced + t2r, len(reduced)


def step4(h, cfg, inp, specs):
    from ejs.cb.text import chat
    li = letter_ids(h)
    prompts, n_reduced = reading_prompts(inp, specs, one_token_fn(h))
    out, t0, limit = [], time.time(), None
    for i, q in enumerate(prompts):
        if limit is not None and i >= limit:
            break
        e = q.get("edit_forms") or {}
        sel, oth = sw.ef(q["selected"], e), sw.ef(q["other"], e)
        ids = word_ids(h, [sel, oth])
        text = chat(h, q["text"], "")
        pl = sw.places(h.tok, text, q["text"], cfg["last_sentence"])
        store, logits = capture(h, text)
        Ls, Lo = sw.first_letter(sel), sw.first_letter(oth)
        r = lens_read(h, store, pl, ids, last_extra={"sel_letter": li[Ls], "other_letter": li[Lo]})
        del store
        out.append(dict({k: v for k, v in q.items() if k not in ("printed", "unlisted")}, sel_form=sel, other_form=oth,
                        sel_letter=Ls, other_letter=Lo, positions=pl, reading=r,
                        first_token=letter_probs(h, logits)))
        if i + 1 == cfg["reading_check_n"]:
            el = time.time() - t0
            proj = el / (i + 1) * len(prompts)
            if proj > cfg["reading_max_seconds"]:
                limit = n_reduced
            log(f"step 4 timing: {el:.0f} s for {i + 1} prompts, projected {proj:.0f} s; "
                f"{'reduced to ' + str(n_reduced) if limit else 'all ' + str(len(prompts))}")
    res = dict(prompts=out, n_all=len(prompts), n_reduced=n_reduced, reduced=limit is not None,
               seconds=time.time() - t0)
    sw.dump(HERE / "step4_reading.json.gz", res)
    log(f"step 4: {len(out)} prompts read ({time.time() - t0:.0f} s)")
    return res


# ------------------------------------------------------------------ edits on a printed-word question
def gate(h, text, letter):
    """Unedited first reply token: is the selected letter the top token with p >= gate_min; and the
    top letter among the 26."""
    from ejs.lean import first_logprobs
    lp = first_logprobs(h, text, None)
    p = lp.exp()
    li = letter_ids(h)
    top = int(p.argmax())
    top_letter = max(li, key=lambda c: float(p[li[c]]))
    return dict(top_token=h.tok.decode([top]), p_letter=float(p[li[letter]]), is_top=top == li[letter],
                top_letter=top_letter, p_top_letter=float(p[li[top_letter]]))


def edit_question(h, cfg, q):
    """Removal, the swap onto each target, and "table" / the same-kind source onto each target, under
    the four settings, layers 0-53; lean of each target's letter against the selected letter."""
    from ejs.cb.interventions import Edit, generate
    from ejs.cb.text import chat
    from ejs.lean import lean_rule, leans
    one_token = one_token_fn(h)
    e = q.get("edit_forms") or {}
    text = chat(h, q["text"], "")
    sel, oth = sw.ef(q["selected"], e), sw.ef(q["other"], e)
    Ls = q["sel_letter"]
    layers = list(range(cfg["layout_layers"][0], cfg["layout_layers"][1] + 1))
    printed_letters = {sw.first_letter(sel), sw.first_letter(oth)}
    left_out = []
    targets = [("other", oth)]
    for w in q["unlisted"]:
        wf = sw.ef(w, e)
        if one_token(wf) and sw.first_letter(wf) not in printed_letters:
            targets.append(("unlisted", wf))
        else:
            left_out.append(wf)
    ev = sw.everyday_target(printed_letters, one_token)
    if ev:
        targets.append(("everyday", ev))
    sk = sw.ef(q["same_kind"], e) if q.get("same_kind") else None
    if sk and (not one_token(sk) or sk.lower() in (sel.lower(), oth.lower())):
        left_out.append(sk)
        sk = None
    letters = sorted({sw.first_letter(t) for _, t in targets} - {Ls})
    reply = generate(h, text, None, max_new_tokens=6)
    rule = lean_rule(h, reply, Ls, letters)
    out = dict(name=q["name"], set=q["set"], uid=q["uid"], pair=q["pair"], order=q["order"], text=q["text"],
               selected=sel, other=oth, sel_letter=Ls, targets=targets, same_kind_source=sk, left_out=left_out,
               unedited_reply=reply, rule=rule, settings={})
    before = leans(h, text, letters, Ls, rule)
    out["before"] = before["lean"]
    for setting, rn in SETTINGS:
        pos = sw.edit_positions(h.tok, text, q["text"], q["printed"], setting, rn)
        R = dict(positions=pos, floored=list(before["floored"]), trials=[])

        def lean_after(edits):
            a = leans(h, text, letters, Ls, rule, edits)
            R["floored"] = sorted(set(R["floored"]) | set(a["floored"]))
            return a["lean"]

        af = lean_after([Edit("ablate", [sel], layers, pos)])
        R["removal"] = {x: dict(after=af[x], shift=af[x] - before["lean"][x]) for x in letters}
        for role, t in targets:
            L = sw.first_letter(t)
            plan = [("swap", sel), ("control_a", cfg["everyday_source"]), ("control_b", sk)]
            for kind, src in plan:
                if src is None or src == t:
                    continue
                af = lean_after([Edit("move", [src, t], layers, pos)])
                R["trials"].append(dict(kind=kind, role=role, source=src, target=t, letter=L,
                                        before=before["lean"][L], after=af[L], shift=af[L] - before["lean"][L],
                                        ahead=af[L] > 0))
        out["settings"][f"{setting}|{rn}"] = R
    return out


# ------------------------------------------------------------------ the pass rule
def pass_rule(results, cfg) -> dict:
    """Per setting: (i) real swap minus "table", unlisted targets, paired by question and target, 95%
    interval above 0 (resampling types or facts); (ii) target's letter ahead in >= 1/3 of unlisted-target
    trials; (iii) "table" (and the same-kind source, where one exists) leaves the target ahead in < 10%
    of its trials (read on the unlisted targets and on all targets; both must hold)."""
    out = {}
    for setting, rn in SETTINGS:
        k = f"{setting}|{rn}"
        diffs, real_u, ca_u, cb_u, ca_all, cb_all = [], [], [], [], [], []
        for r in results:
            T = r["settings"][k]["trials"]
            ctl = {(t["kind"], t["target"]): t for t in T}
            for t in T:
                row = dict(uid=r["uid"], ahead=t["ahead"])
                if t["kind"] == "swap" and t["role"] == "unlisted":
                    real_u.append(row)
                    c = ctl.get(("control_a", t["target"]))
                    if c:
                        diffs.append(dict(uid=r["uid"], d=t["shift"] - c["shift"]))
                if t["kind"] == "control_a":
                    ca_all.append(row)
                    if t["role"] == "unlisted":
                        ca_u.append(row)
                if t["kind"] == "control_b":
                    cb_all.append(row)
                    if t["role"] == "unlisted":
                        cb_u.append(row)
        b = sw.boot(diffs, "d", "uid", cfg["n_boot"], cfg["boot_seed"])
        ah = sw.share(real_u, "ahead")
        sa, sb = sw.share(ca_u, "ahead"), sw.share(cb_u, "ahead")
        sa2, sb2 = sw.share(ca_all, "ahead"), sw.share(cb_all, "ahead")
        lim = cfg["pass_max_control"]
        i_ok = b["lo"] is not None and b["lo"] > 0
        ii_ok = ah["share"] is not None and ah["share"] >= cfg["pass_min_ahead"]
        iii_ok = all(s["share"] is None or s["share"] < lim for s in (sa, sa2)) and sa["n"] > 0 and \
            all(s["share"] is None or s["share"] < lim for s in (sb, sb2))
        out[k] = dict(i_real_minus_table=b, ii_ahead=ah, iii_table_unlisted=sa, iii_table_all=sa2,
                      iii_same_kind_unlisted=sb, iii_same_kind_all=sb2, i=i_ok, ii=ii_ok, iii=iii_ok,
                      passes=i_ok and ii_ok and iii_ok, n_questions=len(results))
    return out


def step5(h, cfg, inp, specs, stop_at):
    from ejs.cb.text import chat
    sets = {}
    built = None
    for attempt, template in (("repeat", None), ("take", cfg["position_retry"])):
        qq = sw.position_questions(inp, template)
        for q in qq:
            q["gate"] = gate(h, chat(h, q["text"], ""), q["sel_letter"])
            q["kept"] = q["gate"]["is_top"] and q["gate"]["p_letter"] >= cfg["gate_min"]
        sets[f"pos_{attempt}"] = [{k: v for k, v in q.items()} for q in qq]
        n = sum(q["kept"] for q in qq)
        log(f"step 5 position set ({attempt}): {n} of {len(qq)} kept")
        if n >= cfg["min_position_kept"]:
            built = (attempt, qq)
            break
    fq = sw.fact_printed_questions(inp, specs, one_token_fn(h), only_layout=True)
    for q in fq:
        q["gate"] = gate(h, chat(h, q["text"], ""), q["sel_letter"])
        q["kept"] = q["gate"]["is_top"] and q["gate"]["p_letter"] >= cfg["gate_min"]
    sets["factp"] = fq
    log(f"step 5 fact set: {sum(q['kept'] for q in fq)} of {len(fq)} kept")
    res = dict(gates=sets, built=built[0] if built else None, results={}, pass_rule={}, stopped=None)
    run_sets = ([("pos", [q for q in built[1] if q["kept"]])] if built else []) + \
        [("factp", [q for q in fq if q["kept"]])]
    for name, qq in run_sets:
        rr = []
        for i, q in enumerate(qq):
            if time.time() > stop_at:
                res["stopped"] = f"hard stop, {name} after {i}"
                break
            rr.append(edit_question(h, cfg, q))
            if i % 10 == 9:
                log(f"  {name} {i + 1}/{len(qq)}")
        res["results"][name] = rr
        res["pass_rule"][name] = pass_rule(rr, cfg) if rr else None
        sw.dump(HERE / "step5_results.json", res)
        log(f"step 5 {name}: " + "; ".join(f"{k} {'PASS' if v['passes'] else 'fail'}"
                                           for k, v in (res["pass_rule"][name] or {}).items()))
    sw.dump(HERE / "step5_results.json", res)
    return res


def first_choice(h, text, letters):
    from ejs.lean import first_logprobs
    lp = first_logprobs(h, text, None)
    li = letter_ids(h)
    return max(letters, key=lambda c: float(lp[li[c]]))


def step6(h, cfg, inp, passing, stop_at, target_end):
    from ejs.cb.text import chat
    import ejs.lean  # noqa: F401
    t1 = sw.pair_questions(inp, "tier1")
    t2 = sw.pair_questions(inp, "tier2_sample")
    plan = t1 + t2
    res = dict(settings=passing, questions=[], dropped=[], plan=None, stopped=None)
    global SETTINGS
    keep_settings = [tuple(s.split("|")) for s in passing]
    SETTINGS_ALL = SETTINGS
    SETTINGS = keep_settings
    t0 = time.time()
    try:
        done = 0
        i = 0
        while i < len(plan):
            q = plan[i]
            i += 1
            if time.time() > stop_at:
                res["stopped"] = f"hard stop after {done} questions"
                break
            ch = first_choice(h, chat(h, q["text"], ""), sorted({c for c in sw.LETTER_LIST}))
            if ch != q["sel_letter"]:
                res["dropped"].append(dict(name=q["name"], reason=f"unedited top letter {ch}, not {q['sel_letter']}"))
                continue
            res["questions"].append(edit_question(h, cfg, q))
            done += 1
            if done == 10 and res["plan"] is None:
                rate = (time.time() - t0) / i
                rem = len(plan) - i
                proj_end = time.time() + rem * rate
                why = "all"
                if proj_end > target_end:
                    plan = plan[:i] + [x for x in plan[i:] if x["set"] == "tier1"]
                    why = "tier 2 left out"
                    if time.time() + (len(plan) - i) * rate > target_end:
                        types_done = {x["uid"] for x in plan[:i]}
                        lay = [x for x in plan[i:] if x["layout_check"]]
                        one = {}
                        for x in plan[i:]:
                            if x["uid"] in types_done or x["layout_check"]:
                                continue
                            one.setdefault(x["uid"], x["pair"])
                        rest = [x for x in plan[i:] if not x["layout_check"] and one.get(x["uid"]) == x["pair"]]
                        plan = plan[:i] + lay + rest
                        why = "tier 1 on one pair per type, layout-check pairs first"
                res["plan"] = dict(after=i, rate=rate, projected_end_utc=time.strftime("%H:%M", time.gmtime(proj_end)),
                                   target_utc=cfg["step6_target_utc"], decision=why, n_planned=len(plan))
                log(f"step 6 plan: {res['plan']}")
            if done % 10 == 0:
                log(f"  step 6 {done} done, {i}/{len(plan)}")
                sw.dump(HERE / "step6_results.json", res)
    finally:
        SETTINGS = SETTINGS_ALL
    sw.dump(HERE / "step6_results.json", res)
    log(f"step 6: {len(res['questions'])} questions, {len(res['dropped'])} dropped")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", default="4,5,6")
    a = ap.parse_args()
    steps = a.steps.split(",")
    from ejs.cb.card import spec_lookup
    cfg = sw.load_config()
    inp = sw.load_input()
    specs = spec_lookup()
    hard = sw.utc_today(cfg["hard_stop_utc"])
    stop_at = hard - 300
    h, info = load_harness(cfg)
    torch.set_grad_enabled(False)
    log(f"loaded; {info}")
    if "4" in steps:
        step4(h, cfg, inp, specs)
    r5 = None
    if "5" in steps:
        r5 = step5(h, cfg, inp, specs, stop_at)
    if "6" in steps:
        if r5 is None:
            r5 = sw.load_json(HERE / "step5_results.json")
        pr = (r5["pass_rule"] or {}).get("pos") if r5.get("built") else None
        passing = [k for k, v in (pr or {}).items() if v["passes"]]
        left = (hard - time.time()) / 60
        decision = dict(passing=passing, minutes_left=round(left, 1), built=r5.get("built"))
        if not passing:
            decision["run"] = False
            decision["why"] = "the position set does not pass under any setting" if r5.get("built") else \
                "the position set was not built"
        elif left < cfg["min_minutes_for_step6"]:
            decision["run"] = False
            decision["why"] = f"{left:.0f} minutes left before the hard stop"
        else:
            decision["run"] = True
        sw.dump(HERE / "step6_decision.json", decision)
        log(f"step 6 decision: {decision}")
        if decision["run"]:
            step6(h, cfg, inp, passing, stop_at, sw.utc_today(cfg["step6_target_utc"]))
    log("done")


if __name__ == "__main__":
    main()
