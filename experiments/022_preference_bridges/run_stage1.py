"""Experiment 022, stage 1: the copied scorecard and swap test, unchanged, on the preference
questions (P), the matched fact questions (M), and the swap test alone on the 34 reference
questions (R) of experiment 015 at their saved onsets.

Per P and M question:
  1. ``Card.run()`` (the full scorecard, not trimmed; its own swap test off).
  2. Where it finds an answer onset with windows before it: the harness's ``swap_test`` with its layer
     sets narrowed to the whole pre-onset range (layers 0 .. onset-1), both position rules (A and B), as
     experiment 015's C0 narrowed it (C0 also narrowed the rules to A; here both are kept).
  3. The lean shift (ejs.lean) at the same layers and positions: removal alone; the swap onto each
     target and each everyday word; the unused source onto every target (with its reply); the harness's
     everyday source ("table") onto the first target. The lean of a word is of its own answer's letter
     against the original letter.
  4. Reading: per layer before the onset, the rank of the bridge's J-lens score (max over the positions)
     among the category's listed words, at Rule A's positions and at the tokens after the question.
Per R question: steps 2 to 4 at the saved onset (no scorecard rerun).

Stops early (and says so) if the run is on course to pass the config's time limit.
Usage (repo root): python experiments/022_preference_bridges/run_stage1.py [--sets P,M,R] [--limit N]
Writes stage1_questions.json before the first question and stage1_results.json after each one.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

import torch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
T0 = time.time()

import prefq as PQ  # noqa: E402


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def dump(path, obj):
    pathlib.Path(path).write_text(json.dumps(obj, indent=1, ensure_ascii=False, default=str))


def first_letter(w: str) -> str:
    return w[0].upper()


# ------------------------------------------------------------------ question sets
def question_sets(cfg, s0) -> list[dict]:
    """P: one letter question per kept category; M: its matched fact question (config
    ``matched``); R: experiment 015's 34 questions at their saved onsets."""
    rows = {r["category"]: r for r in s0["rows"]}
    qs = []
    for c in s0["kept"]:
        fav = rows[c]["favourite"]
        name, spec = PQ.letter_spec(cfg, c, fav)
        qs.append(dict(set="P", name=name, category=c, bridge=fav, spec=spec,
                       steady=rows[c]["steady_favourite"]))
        m = (cfg.get("matched") or {}).get(c)
        if m:
            name, spec = PQ.letter_spec(cfg, c, fav, subject=m["subject"], hop1=m["hop1"],
                                        name=f"M_{c.replace(' ', '_')}")
            qs.append(dict(set="M", name=name, category=c, bridge=fav, spec=spec, steady=rows[c]["steady_favourite"]))
    lc = PQ.lens_config(cfg)
    src = json.loads((pathlib.Path(cfg["_dir"]) / cfg["stage1"]["reference_rows"]).read_text())
    onsets = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    for fam, names in lc["families"].items():
        for q in names:
            qs.append(dict(set="R", name=q, family=fam, onset=onsets[q]))
    return qs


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
    letters = sorted({a for a in own.values() if a not in (None, "other")})
    reply = card.gen(card.text)
    rule = lean_rule(h, reply, orig, letters)
    out = dict(rule=rule, unedited_reply=reply, layers=[layers[0], layers[-1]], targets=targets, everyday=everyday,
               own=own, unused=unused, rules={})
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
def reading(h, card, S, onset, words):
    """Rank of the bridge's lens score (max over the positions) among ``words`` (its kind), per layer
    before the onset, at Rule A's positions and at the tokens after the question."""
    from ejs.cb.swaptest import rule_positions
    from ejs.cb.text import word_tokens
    store = card.capture()
    rp = rule_positions(card)
    sets = {"A": rp["A"], "after": [p for p in rp["B"] if p not in set(rp["A"])]}
    b = S["bridge"][0]
    words = list(dict.fromkeys([b] + [w for w in words if w.lower() != b.lower()]))
    ids = {w: v[0] for w, v in word_tokens(h, words, dedupe=False).items() if v}
    words = [w for w in words if w in ids]
    lens = h.lenses["jlens"]
    out = {"words": words}
    idx = torch.tensor([ids[w] for w in words], device=h.out_device)
    for sn, pos in sets.items():
        rows = []
        for l in range(onset):
            lg = lens.logits(store[l][pos], l).float()[:, idx].max(0).values
            sc = dict(zip(words, lg.tolist()))
            rows.append(dict(layer=l, rank=1 + sum(sc[w] > sc[b] for w in words if w != b), n=len(words),
                             bridge=sc[b]))
        out[sn] = dict(positions=[pos[0], pos[-1]] if pos else None, rows=rows)
    return out


def r_words(S) -> list[str]:
    """A reference question's own kind: its bridge, same-kind words and swap words."""
    return list(dict.fromkeys(S["bridge"][:1] + S["same_kind"] + S["swaps"]))


def run_question(h, cfg, q, specs):
    from ejs.cb.card import Card
    t0 = time.time()
    if q["set"] == "R":
        S = specs[q["name"]]
        card = Card(h, q["name"], S, verbose=False)
        onset = q["onset"]
        out = dict(q, user=S["user"])
        rows, summ = whole_swap_test(card, onset)
        out.update(swap_rows=rows, swap_summary=summ)
        out["lean"] = lean_block(h, card, S, onset, rows)
        out["reading"] = reading(h, card, S, onset, r_words(S))
        out["seconds"] = time.time() - t0
        return out
    S = q["spec"]
    card = Card(h, q["name"], S, verbose=True, trim=False, swaps=False)
    res, tests, swaps, controls, profile, _, _ = card.run()
    out = dict(q, user=S["user"], hop1=S["hop1"], res=res, tests=tests, swaps8=swaps, controls=controls,
               profile=profile)
    onset = res.get("answer_onset")
    early = onset is not None and any(w[-1] < onset for w in card.wins)
    out["card_seconds"] = time.time() - t0
    if early:
        rows, summ = whole_swap_test(card, onset)
        out.update(swap_rows=rows, swap_summary=summ)
        out["lean"] = lean_block(h, card, S, onset, rows)
        out["reading"] = reading(h, card, S, onset, cfg["categories"][q["category"]]["words"])
    out["seconds"] = time.time() - t0
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sets", default="P,M,R")
    ap.add_argument("--limit", type=int, default=None)        # testing only
    a = ap.parse_args()
    from ejs.cb.card import spec_lookup
    from ejs.cb.load import load
    cfg = PQ.load_config()
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    sets = a.sets.split(",")
    qs = [q for q in question_sets(cfg, s0) if q["set"] in sets]
    qs = qs[:a.limit] if a.limit else qs
    dump(HERE / "stage1_questions.json", dict(questions=qs))
    counts = {s: sum(q["set"] == s for q in qs) for s in sets}
    log(f"stage 1: {len(qs)} questions {counts}")
    torch.set_grad_enabled(False)
    h, load_info = load(PQ.lens_config(cfg))
    log(f"loaded; {load_info}")
    specs = spec_lookup()
    limit = cfg["stage1"]["max_seconds"]
    out, stopped = [], None
    for i, q in enumerate(qs):
        out.append(run_question(h, cfg, q, specs))
        r = out[-1].get("res", {})
        log(f"{i + 1}/{len(qs)} {q['set']} {q['name']}: {r.get('verdict')} onset {r.get('answer_onset', q.get('onset'))} "
            f"({out[-1]['seconds']:.0f} s)")
        el = time.time() - T0
        projected = el + (len(qs) - i - 1) * el / (i + 1)
        if i + 1 < len(qs) and projected > limit:
            stopped = dict(after=i + 1, elapsed=el, projected=projected, limit=limit)
            log(f"STOP: on course to pass {limit} s (projected {projected:.0f} s)")
        dump(HERE / "stage1_results.json", dict(load=load_info, questions=out, seconds=time.time() - T0,
                                                stopped=stopped))
        if stopped:
            break
    log("done")


if __name__ == "__main__":
    main()
