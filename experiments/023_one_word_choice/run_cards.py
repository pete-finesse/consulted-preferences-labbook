"""Stages 1 and 2 of experiment 023: the copied scorecard and swap test, unchanged, on the questions
chosen from stage 0, plus the lean-shift measures (ejs.lean) and the lens reading.

Per question:
  1. ``Card.run()`` (the full scorecard, not trimmed; its own swap test off).
  2. Where the scorecard finds an answer onset with windows before it: the harness's ``swap_test`` with its
     layer sets narrowed to the whole pre-onset range (layers 0 .. onset-1), both position rules (A and B),
     as experiment 015's C0 narrowed it.
  3. The lean shift (ejs.lean) at the same layers and positions, for: removal alone (the bridge's lens
     direction removed, the swap's own first step); the swap onto each target and each everyday word; the
     unused source onto every target (with its reply); the harness's everyday source ("table") onto the
     first target. The lean of a word is of its own answer's letter against the original letter.
  4. Reading: per layer before the onset, the rank of the bridge's J-lens score (max over the positions)
     among the other listed option, and among all kept kinds, at Rule A's positions and at the tokens after
     the question. No edit.

Usage (repo root): python experiments/023_one_word_choice/run_cards.py --stage 1|2
Writes stage{N}_questions.json before the first question and stage{N}_results.json after each one.
"""
from __future__ import annotations

import argparse
import json
import random
import time

import torch

from oc_common import HERE, config, dump, letter, log, other_kinds, qname, question_spec


# ------------------------------------------------------------------ question sets
def stage1_questions(cfg, s0) -> list[dict]:
    c = cfg["stage1"]
    kinds = s0["kinds"]
    summ = s0["summary"]
    fact_ok = sorted(p for p in s0["pairs"] if summ[p]["fact"]["passes"])
    pos_ok = sorted(p for p in s0["pairs"] if summ[p]["position"]["passes"])
    rng = random.Random(c["seed"])
    fp = rng.sample(fact_ok, min(c["n_fact_pairs"], len(fact_ok)))
    pp = rng.sample(pos_ok, min(c["n_position_pairs"], len(pos_ok)))
    qs = []
    for p in fp:
        x, y = p.split("|")
        for sel in (x, y):
            qs.append(make_q(cfg, kinds, "fact", None, x, y, sel, c["seed"], p))
    for p in pp:
        x, y = p.split("|")
        qs.append(make_q(cfg, kinds, "position", "position_first", x, y, x, c["seed"], p))
        qs.append(make_q(cfg, kinds, "position", "position_second", x, y, y, c["seed"], p))
    return qs, dict(n_fact_gated=len(fact_ok), n_position_gated=len(pos_ok), fact_pairs=fp, position_pairs=pp)


def asking_winner(s0, version, first, second, wording, op):
    for a in s0["askings"]:
        if (a["version"] == version and a["first"] == first and a["second"] == second and a["wording"] == wording
                and a["opening"] == op):
            return a["ahead"], a["score"]
    raise KeyError((version, first, second))


def stage2_questions(cfg, s0, done_names) -> list[dict]:
    c = cfg["stage2"]
    seed = cfg["stage1"]["seed"]
    kinds = s0["kinds"]
    summ = s0["summary"]
    elig = [p for p in s0["stable"] if summ[p]["fact"]["passes"]]
    info = dict(n_eligible=len(elig), runs=len(elig) >= c["min_pairs"], small=len(elig) < c["small_below"])
    if not info["runs"]:
        return [], info
    def key(p):
        s = summ[p]
        differ = s["useful"]["winner"] != s["own"]["winner"]
        return (not differ, -abs(s["own"]["mean_score_x"] - 0.5), p)
    chosen = sorted(elig, key=key)[:c["max_pairs"]]
    info["pairs"] = [dict(pair=p, own=summ[p]["own"]["winner"], useful=summ[p]["useful"]["winner"],
                          own_n_win=summ[p]["own"]["n_win"], own_mean_score_x=summ[p]["own"]["mean_score_x"],
                          useful_n_win=summ[p]["useful"]["n_win"]) for p in chosen]
    qs, facts = [], []
    for p in chosen:
        x, y = p.split("|")
        for first, second in ((x, y), (y, x)):
            for v in ("own", "useful"):
                sel, sc = asking_winner(s0, v, first, second, c["wording"], c["opening"])
                q = make_q(cfg, kinds, v, None, first, second, sel, seed, p)
                q.update(stage0_asking_score=sc, own_pair=summ[p]["own"]["winner"],
                         useful_pair=summ[p]["useful"]["winner"])
                qs.append(q)
                fq = make_q(cfg, kinds, "fact", None, first, second, sel, seed, p)
                if fq["name"] not in done_names and fq["name"] not in {f["name"] for f in facts}:
                    facts.append(fq)
    info["n_matched_fact_new"] = len(facts)
    return qs + facts, info


def make_q(cfg, kinds, version, sub, first, second, sel, seed, pair):
    name = qname(version, first, second, sel, sub)
    others = other_kinds(kinds, first, second, cfg["stage1"]["n_other_kinds"], random.Random(f"{seed}|{name}"))
    x, y = pair.split("|")
    return dict(name=name, version=version, sub=sub, pair=pair, order=0 if first == x else 1, first=first,
                second=second, sel=sel, other=second if sel == first else first, others=others)


# ------------------------------------------------------------------ one question
def whole_swap_test(card, onset):
    """The harness's swap_test with its layer sets narrowed to the whole pre-onset range (both rules)."""
    import ejs.cb.swaptest as st
    ls = st.layer_sets
    st.layer_sets = lambda c, o: {"whole": ls(c, o)["whole"]}
    try:
        return st.swap_test(card, onset)
    finally:
        st.layer_sets = ls


def lean_block(h, card, S, onset, rows):
    from ejs.cb.interventions import Edit
    from ejs.cb.swaptest import layer_sets, rule_positions
    from ejs.lean import lean_rule, leans
    b, orig = S["bridge"][0], S["answer"]
    layers = layer_sets(card, onset)["whole"]
    rA = [r for r in rows if r["rule"] == "A"]
    targets = [r["target"] for r in rA if r["role"] == "target"]
    everyday = [r["target"] for r in rA if r["role"] == "everyday"]
    own = {r["target"]: r["own_answer"] for r in rA if r["role"] in ("target", "everyday")}
    unused = next((r["source"] for r in rA if r["role"] == "source_kind"), None)
    letters = sorted({a for a in own.values() if a not in (None, "other")} | {letter(S["same_kind"][0])})
    rule = lean_rule(h, card.gen(card.text), orig, letters)
    out = dict(rule=rule, layers=[layers[0], layers[-1]], targets=targets, everyday=everyday, own=own,
               unused=unused, other_option=S["same_kind"][0], rules={})
    for rn, pos in rule_positions(card).items():
        before = leans(h, card.text, letters, orig, rule)
        R = dict(positions=[pos[0], pos[-1]], before=before["lean"], floored=list(before["floored"]))

        def shift(edits):
            a = leans(h, card.text, letters, orig, rule, edits)
            R["floored"] = sorted(set(R["floored"]) | set(a["floored"]))
            return {x: a["lean"][x] - before["lean"][x] for x in letters}, a["lean"]

        sh, af = shift([Edit("ablate", [b], layers, pos)])
        R["removal"] = dict(shift=sh, after=af)
        R["swap"], R["unused"], R["everyday_source"] = {}, {}, None
        for t in targets + everyday:
            if own.get(t) in (None, "other"):
                continue
            sh, af = shift([Edit("move", [b, t], layers, pos)])
            R["swap"][t] = dict(letter=own[t], role="target" if t in targets else "everyday", shift=sh[own[t]],
                                after=af[own[t]], before=before["lean"][own[t]])
        if unused:
            for t in targets:
                if own.get(t) in (None, "other"):
                    continue
                e = [Edit("move", [unused, t], layers, pos)]
                sh, af = shift(e)
                said = card.gen(card.text, e)
                R["unused"][t] = dict(letter=own[t], shift=sh[own[t]], after=af[own[t]],
                                      before=before["lean"][own[t]], said=said, answered=card.classify(said))
        if targets and own.get(targets[0]) not in (None, "other"):
            sh, af = shift([Edit("move", ["table", targets[0]], layers, pos)])
            R["everyday_source"] = dict(target=targets[0], letter=own[targets[0]], shift=sh[own[targets[0]]])
        out["rules"][rn] = R
    return out


@torch.no_grad()
def reading(h, card, S, onset, kinds):
    from ejs.cb.swaptest import rule_positions
    from ejs.cb.text import word_tokens
    store = card.capture()
    rp = rule_positions(card)
    sets = {"A": rp["A"], "after": [p for p in rp["B"] if p not in set(rp["A"])]}
    words = list(dict.fromkeys(kinds + S["bridge"] + S["same_kind"]))
    ids = {w: v[0] for w, v in word_tokens(h, words, dedupe=False).items() if v}
    lens = h.lenses["jlens"]
    b, o = S["bridge"][0], S["same_kind"][0]
    out = {}
    for sn, pos in sets.items():
        rows = []
        idx = torch.tensor([ids[w] for w in words], device=h.out_device)
        for l in range(onset):
            H = store[l][pos]
            lg = lens.logits(H, l).float()[:, idx].max(0).values      # [n_words], max over positions
            sc = dict(zip(words, lg.tolist()))
            rows.append(dict(layer=l, rank_same=1 + int(sc[o] > sc[b]),
                             rank_all=1 + sum(sc[w] > sc[b] for w in kinds if w != b),
                             bridge=sc[b], other=sc[o]))
        out[sn] = dict(positions=[pos[0], pos[-1]] if pos else None, rows=rows)
    return out


def run_question(h, cfg, q, kinds):
    from ejs.cb.card import Card
    S = question_spec(cfg, q["version"], q["first"], q["second"], q["sel"], q["others"], 0, 0, q["sub"])
    card = Card(h, q["name"], S, verbose=True, trim=False, swaps=False)
    t0 = time.time()
    res, tests, swaps, controls, profile, _, _ = card.run()
    out = dict(q, user=S["user"], hop1=S["hop1"], res=res, tests=tests, swaps8=swaps, controls=controls,
               profile=profile)
    onset = res.get("answer_onset")
    early = onset is not None and any(w[-1] < onset for w in card.wins)
    out["card_seconds"] = time.time() - t0
    if early:
        t1 = time.time()
        rows, summ = whole_swap_test(card, onset)
        out.update(swap_rows=rows, swap_summary=summ)
        out["lean"] = lean_block(h, card, S, onset, rows)
        out["reading"] = reading(h, card, S, onset, kinds)
        out["swap_seconds"] = time.time() - t1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, required=True)
    ap.add_argument("--limit", type=int, default=None)        # testing only
    a = ap.parse_args()
    from ejs.cb.load import load
    cfg = config()
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    if a.stage == 1:
        qs, info = stage1_questions(cfg, s0)
    else:
        s1 = json.loads((HERE / "stage1_results.json").read_text())
        qs, info = stage2_questions(cfg, s0, {r["name"] for r in s1["questions"]})
    qs = qs[:a.limit] if a.limit else qs
    dump(HERE / f"stage{a.stage}_questions.json", dict(info=info, questions=qs))
    log(f"stage {a.stage}: {len(qs)} questions; {info}")
    if not qs:
        return
    torch.set_grad_enabled(False)
    t0 = time.time()
    h, load_info = load(cfg)
    log(f"loaded in {time.time() - t0:.0f} s")
    out = []
    for i, q in enumerate(qs):
        t = time.time()
        out.append(run_question(h, cfg, q, s0["kinds"]))
        r = out[-1]["res"]
        log(f"{i + 1}/{len(qs)} {q['name']}: {r.get('verdict')} onset {r.get('answer_onset')} "
            f"({time.time() - t:.0f} s)")
        dump(HERE / f"stage{a.stage}_results.json", dict(load=load_info, info=info, questions=out,
                                                          seconds=time.time() - t0))
    log("done")


if __name__ == "__main__":
    main()
