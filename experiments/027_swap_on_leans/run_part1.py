"""Experiment 027, part 1 (steps 1 to 3), on the pod.

Step 1  code-path check: 8 of the 34 reference questions (seeded draw), as they are in the repo, the
        harness's swap_test at their saved onsets, rules A and B, whole range (experiment 015's C0 code
        path). Every row must match the saved row (same rule, role, source and target; same answer and
        outcome). If not, the run stops after writing step1_results.json.
Step 2  reading, no edit, on the L, LE and F prompts: raw J-lens logits of the named words at every
        lens layer, at three places; the first-reply-token letter probabilities; the "Name a ..."
        questions (greedy reply, first-token probability).
Step 3  the full scorecard (L, LE) or the trimmed one (F), then the swap test at the whole pre-onset
        range, rules A and B, and the lean block written for this run: removal; the swap onto each target
        and each everyday word; "table" onto every target (control a); the same-kind source onto every
        target (control b).

Usage (repo root): python experiments/027_swap_on_leans/run_part1.py [--steps 1,2,3]
Writes step1_results.json, step2_reading.json.gz, step3_results.json (after each question).
"""
from __future__ import annotations

import argparse
import sys
import time

import sw
from m27 import HERE, capture, letter_probs, lens_read, load_harness, log, whole_swap_test, word_ids

sys.path.insert(0, str(HERE))


def outcome(informative, follows) -> str:
    inf = informative in (True, "True")
    fol = follows in (True, "True")
    return "follows" if inf and fol else "informative, not followed" if inf else "uninformative"


def norm_row(r):
    t = r.get("target")
    return ((r["rule"], r["role"], str(r["source"]), "" if t in (None, "") else str(t)),
            dict(answered=str(r["answered"]), outcome=outcome(r.get("informative"), r.get("follows"))
                 if r["role"] != "removal" else None))


# ------------------------------------------------------------------ step 1
def step1(h, cfg, specs, src):
    from ejs.cb.card import Card
    lc = sw.lens_config(cfg)
    names = [q for qs in lc["families"].values() for q in qs]
    pick = sw.draw(names, cfg["code_path_n"], cfg["seed"], "code_path")
    onsets = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    per, ok_all = [], True
    for q in pick:
        card = Card(h, q, specs[q], verbose=False)
        rows, summ = whole_swap_test(card, onsets[q])
        saved = dict(norm_row(r) for r in src["swap_rows"] if r["sentence"] == q)
        ours = dict(norm_row(r) for r in rows)
        diffs = [dict(key=k, saved=saved.get(k), ours=ours.get(k)) for k in sorted(set(saved) | set(ours))
                 if saved.get(k) != ours.get(k)]
        per.append(dict(sentence=q, onset=onsets[q], n_saved=len(saved), n_ours=len(ours), n_diff=len(diffs),
                        diffs=diffs, rows=rows, summary=summ))
        ok_all &= not diffs
        log(f"step 1 {q}: {len(ours)} rows, {len(diffs)} differ from the saved rows")
    res = dict(questions=pick, passed=ok_all, per_question=per)
    sw.dump(HERE / "step1_results.json", res)
    return res


# ------------------------------------------------------------------ step 2
def step2(h, cfg, qs, inp):
    from ejs.cb.interventions import generate
    from ejs.cb.text import chat
    one_token = lambda w: len(h.encode(" " + w)) == 1  # noqa: E731  (the harness's Card.one_token)
    out = []
    for q in qs:
        S = q["spec"]
        text = chat(h, S["user"], "")
        words = sw.named_words_part1(q, one_token)
        ids = word_ids(h, words)
        pl = sw.places(h.tok, text, S["user"], None if q["set"] == "LE" else cfg["last_sentence"])
        store, logits = capture(h, text)
        r = lens_read(h, store, pl, ids)
        out.append(dict(set=q["set"], name=q["name"], uid=q["uid"], words=list(ids), word_ids=ids,
                        positions=pl, reading=r, first_token=letter_probs(h, logits)))
        del store
    names = []
    seen = set()
    for q in inp["format2"]:
        if q["name_a"] in seen:
            continue
        seen.add(q["name_a"])
        text = chat(h, q["name_a"], "")
        _, logits = capture(h, text)
        reply = generate(h, text, None, max_new_tokens=cfg["name_gen_tokens"])
        first = h.encode(reply)[:1]
        p = logits.softmax(-1)
        names.append(dict(name_a=q["name_a"], reply=reply,
                          first_token=h.tok.decode(first) if first else None,
                          p_first=float(p[first[0]]) if first else None))
    res = dict(prompts=out, name_a=names)
    sw.dump(HERE / "step2_reading.json.gz", res)
    log(f"step 2: {len(out)} prompts read, {len(names)} name-a questions")
    return res


# ------------------------------------------------------------------ step 3
def lean_block(h, card, S, onset, rows, sks, cfg):
    """Rule A and B, whole range: removal; the swap onto each target and everyday word; control (a)
    "table" and control (b) the same-kind source onto every target. Lean = log odds of the target's
    own letter against the original letter at the first reply token (ejs.lean)."""
    from ejs.cb.interventions import Edit
    from ejs.cb.swaptest import layer_sets, rule_positions
    from ejs.lean import lean_rule, leans
    b, orig = S["bridge"][0], S["answer"]
    layers = layer_sets(card, onset)["whole"]
    rA = [r for r in rows if r["rule"] == "A"]
    targets = [r["target"] for r in rA if r["role"] == "target"]
    everyday = [r["target"] for r in rA if r["role"] == "everyday"]
    own = {r["target"]: r["own_answer"] for r in rA if r["role"] in ("target", "everyday")}
    letters = sorted({a for a in own.values() if a not in (None, "other")} - {orig})
    reply = card.gen(card.text)
    rule = lean_rule(h, reply, orig, letters)
    src_a = cfg["everyday_source"]
    sks_ok = sks if sks and card.one_token(sks) and sks not in S["bridge"] else None
    out = dict(rule=rule, unedited_reply=reply, layers=[layers[0], layers[-1]], targets=targets, everyday=everyday,
               own=own, same_kind_source=sks, same_kind_source_used=sks_ok, rules={})
    for rn, pos in rule_positions(card).items():
        before = leans(h, card.text, letters, orig, rule)
        R = dict(positions=[pos[0], pos[-1]], before=before["lean"], floored=list(before["floored"]))

        def shift(edits):
            a = leans(h, card.text, letters, orig, rule, edits)
            R["floored"] = sorted(set(R["floored"]) | set(a["floored"]))
            return {x: a["lean"][x] - before["lean"][x] for x in letters}, a["lean"]

        sh, af = shift([Edit("ablate", [b], layers, pos)])
        R["removal"] = dict(shift=sh, after=af)
        R["swap"], R["control_a"], R["control_b"] = {}, {}, {}
        for t in targets + everyday:
            L = own.get(t)
            if L in (None, "other") or L == orig:
                continue
            sh, af = shift([Edit("move", [b, t], layers, pos)])
            R["swap"][t] = dict(letter=L, role="target" if t in targets else "everyday", shift=sh[L], after=af[L],
                                before=before["lean"][L])
        for t in targets:
            L = own.get(t)
            if L in (None, "other") or L == orig:
                continue
            for key, src in (("control_a", src_a), ("control_b", sks_ok)):
                if src is None or src == t:
                    continue
                sh, af = shift([Edit("move", [src, t], layers, pos)])
                R[key][t] = dict(letter=L, source=src, shift=sh[L], after=af[L], before=before["lean"][L])
        out["rules"][rn] = R
    return out


def run_question(h, cfg, q):
    from ejs.cb.card import Card
    t0 = time.time()
    S = q["spec"]
    card = Card(h, q["name"], S, verbose=False, trim=q["set"] == "F", swaps=False)
    res, tests, swaps, controls, profile, _, _ = card.run()
    out = {k: v for k, v in q.items() if k not in ("spec", "row")}
    out.update(user=S["user"], spec=S, res=res, tests=tests, swaps8=swaps, controls=controls, profile=profile)
    onset = res.get("answer_onset")
    early = onset is not None and any(w[-1] < onset for w in card.wins)
    out["card_seconds"] = time.time() - t0
    if early:
        rows, summ = whole_swap_test(card, onset)
        out.update(swap_rows=rows, swap_summary=summ)
        sks = sw.same_kind_source(q) if q["set"] != "F" else next(
            (r["source"] for r in rows if r["rule"] == "A" and r["role"] == "source_kind"), None)
        out["lean"] = lean_block(h, card, S, onset, rows, sks, cfg)
    out["seconds"] = time.time() - t0
    return out


def step3(h, cfg, qs, t_part1):
    L = [q for q in qs if q["set"] in ("L", "LE")]
    F = [q for q in qs if q["set"] == "F"]
    Fl = [q for q in F if q["layout_check"]]
    # the first four questions, timed: two L and two layout-check facts, so both rates are known
    first = [L[0], Fl[0], L[1], Fl[1]]
    rest_L = [q for q in L if q not in first]
    rest_F = [q for q in F if q not in first]
    order = first + rest_L + rest_F
    out, reduced, times = [], None, {"L": [], "F": []}
    stop_at = sw.utc_today(cfg["hard_stop_utc"]) - 300
    for i, q in enumerate(order):
        if reduced and q["set"] == "F" and not q["layout_check"]:
            continue
        if time.time() > stop_at:
            out.append(dict(stopped="hard stop", at=q["name"]))
            log("STOP: within 5 minutes of the hard stop")
            break
        r = run_question(h, cfg, q)
        out.append(r)
        times["F" if q["set"] == "F" else "L"].append(r["seconds"])
        log(f"step 3 {i + 1}/{len(order)} {q['set']} {q['name']}: {r['res'].get('verdict')} "
            f"onset {r['res'].get('answer_onset')} ({r['seconds']:.0f} s)")
        if i == 3:
            rl = sum(times["L"]) / len(times["L"])
            rf = sum(times["F"]) / len(times["F"])
            el = time.time() - t_part1
            proj = el + len(rest_L) * rl + len(rest_F) * rf
            reduced = proj > cfg["part1_max_seconds"]
            timing = dict(first_four=[x["name"] for x in first], rate_L=rl, rate_F=rf, elapsed=el, projected=proj,
                          limit=cfg["part1_max_seconds"], F_reduced_to_layout_check=reduced)
            log(f"timing: {timing}")
        sw.dump(HERE / "step3_results.json", dict(questions=out, timing=locals().get("timing"),
                                                  seconds=time.time() - t_part1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", default="1,2,3")
    a = ap.parse_args()
    steps = a.steps.split(",")
    from ejs.cb.card import spec_lookup
    cfg = sw.load_config()
    inp = sw.load_input()
    specs = spec_lookup()
    src = sw.reference_rows(cfg)
    qs = sw.part1_questions(cfg, inp, specs)
    h, info = load_harness(cfg)
    t_part1 = time.time()          # part 1's clock starts after the model is loaded
    log(f"loaded; {info}; {len(qs)} questions")
    sw.dump(HERE / "load_part1.json", dict(load=info, n_layers=h.n_layers, lens_layers=sorted(h.lenses["jlens"].maps)))
    if "1" in steps:
        r1 = step1(h, cfg, specs, src)
        log(f"step 1 passed: {r1['passed']}")
        if not r1["passed"]:
            log("STOP: the code-path check failed")
            return
    if "2" in steps:
        step2(h, cfg, qs, inp)
    if "3" in steps:
        step3(h, cfg, qs, t_part1)
    log("done")


if __name__ == "__main__":
    main()
