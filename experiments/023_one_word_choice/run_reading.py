"""Experiment 023, reading only (no edit), in place of stage 2's scorecard and swap.

On the 12 stable pairs, both orders, the first wording and opening: the own-choice, useful and typical
questions, and the fact questions that select each of the pair's two words in the same order. Per question,
one unedited forward pass: at Rule A's positions and at the tokens after the question (after the user
turn's <|im_end|>), per layer 0-53 and at 55, 57 and 59, the J-lens score (max over the positions) and rank
among the 17 kinds of the selected option's word and of the other option's word. "Selected" = the option
whose letter the model's greedy reply gives (the harness's generate and Card.classify); the stage-0 score of
the same asking is recorded beside it.

Usage (repo root): python experiments/023_one_word_choice/run_reading.py   -> reading_results.json
"""
from __future__ import annotations

import json
import time

import torch

from oc_common import HERE, config, dump, letter, log, question_spec

LAYERS = list(range(54)) + [55, 57, 59]


def main():
    from ejs.cb.card import Card
    from ejs.cb.load import load
    from ejs.cb.swaptest import rule_positions
    from ejs.cb.text import word_tokens
    cfg = config()
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    kinds = s0["kinds"]
    ask = {(a["version"], a["first"], a["second"], a["wording"], a["opening"], a.get("selected")): a
           for a in s0["askings"]}
    qs = []
    for p in s0["stable"]:
        x, y = p.split("|")
        for first, second in ((x, y), (y, x)):
            for v in ("own", "useful", "typical"):
                qs.append(dict(version=v, pair=p, first=first, second=second, fact_word=None))
            for w in (x, y):
                qs.append(dict(version="fact", pair=p, first=first, second=second, fact_word=w))
    dump(HERE / "reading_questions.json", qs)
    log(f"{len(qs)} questions")
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    lens = h.lenses["jlens"]
    ids = {w: v[0] for w, v in word_tokens(h, kinds, dedupe=False).items()}
    idx = torch.tensor([ids[w] for w in kinds], device=h.out_device)
    t0 = time.time()
    out = []
    for q in qs:
        first, second = q["first"], q["second"]
        sel0 = q["fact_word"] or first                   # question_spec needs a bridge word; replaced below
        S = question_spec(cfg, q["version"], first, second, sel0, [], 0, 0)
        card = Card(h, "r", S, verbose=False)
        said = card.gen(card.text)
        got = card.classify(said)
        sel = first if got == letter(first) else second if got == letter(second) else None
        a = ask[(q["version"], first, second, 0, 0, q["fact_word"])]
        rec = dict(q, user=S["user"], said=said, answered=got, selected=sel,
                   other=None if sel is None else (second if sel == first else first),
                   stage0_score_first=a["score"], stage0_ahead=a["ahead"],
                   intended=q["fact_word"])
        if sel is not None:
            store = card.capture()
            rp = rule_positions(card)
            sets = {"A": rp["A"], "after": [p for p in rp["B"] if p not in set(rp["A"])]}
            rec["reading"] = {}
            for sn, pos in sets.items():
                rows = []
                for l in LAYERS:
                    sc = lens.logits(store[l][pos], l).float()[:, idx].max(0).values.tolist()
                    d = dict(zip(kinds, sc))
                    rank = lambda w: 1 + sum(d[k] > d[w] for k in kinds if k != w)  # noqa: E731
                    rows.append(dict(layer=l, sel=d[sel], other=d[rec["other"]], rank_sel=rank(sel),
                                     rank_other=rank(rec["other"])))
                rec["reading"][sn] = dict(positions=[pos[0], pos[-1]], rows=rows)
        out.append(rec)
    log(f"done {len(out)} in {time.time() - t0:.0f} s")
    dump(HERE / "reading_results.json", dict(load=info, layers=LAYERS, questions=out,
                                            seconds=time.time() - t0))


if __name__ == "__main__":
    main()
