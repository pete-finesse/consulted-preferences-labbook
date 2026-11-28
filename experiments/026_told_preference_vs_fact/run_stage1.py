"""Experiment 026, stage 1: reading with the lens, no edit.

On the hidden-step form and the Favourite letter form, under the config's stage-1 prompts,
first told word only: at every layer, the rank of the bridge's and of the told word's
J-lens score among a fixed list per kind (all bridges and told words of that kind in this
run), at the question's word positions (Rule A of the copied harness) and, separately, at
the tokens after the question (Rule B minus Rule A). A word's score at a layer is the
best over its token ids (first token of " word"; for animals also of the plural where that
is one token) and over the positions of the set. Questions: those stage 0 kept.

Usage (repo root): EJS_LENS_DIR=... python experiments/026_told_preference_vs_fact/run_stage1.py --model qwen27b
Writes stage1_<model>.json.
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

import told as T  # noqa: E402


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def word_ids(h, cfg, w: str, kind: str) -> list[int]:
    ids = [h.encode(" " + w)[0]]
    if kind == "animal":
        p = h.encode(" " + cfg["plural"].get(w, w + "s"))
        if len(p) == 1 and p[0] not in ids:
            ids.append(p[0])
    return ids


def kind_words(cfg, qs, kind) -> list[str]:
    return list(dict.fromkeys([T.bridge(q) for q in qs if q["kind"] == kind] + cfg["told"][kind]))


@torch.no_grad()
def scores(h, card, text, words, ids) -> dict:
    """Per position set, per layer: {word: best lens score}."""
    from ejs.cb.swaptest import rule_positions
    card.text = text
    store = card.capture()
    rp = rule_positions(card)
    A = rp["A"]
    sets = {"A": A, "after": [p for p in rp["B"] if p not in set(A)]}
    lens = h.lenses["jlens"]
    allp = sorted(set(sets["A"]) | set(sets["after"]))
    col = {p: i for i, p in enumerate(allp)}
    flat = sorted({t for w in words for t in ids[w]})
    fi = {t: i for i, t in enumerate(flat)}
    idx = torch.tensor(flat, device=h.out_device)
    out = {s: [] for s in sets}
    for l in range(h.n_layers):
        lg = lens.logits(store[l][allp], l).float()[:, idx]       # [positions, tokens]
        for s, pos in sets.items():
            sub = lg[[col[p] for p in pos]].max(0).values
            out[s].append({w: max(float(sub[fi[t]]) for t in ids[w]) for w in words})
    return dict(positions={s: [p[0], p[-1]] if p else None for s, p in sets.items()}, layers=out)


def ranks(layer_scores, words, w) -> list[int]:
    return [1 + sum(sc[x] > sc[w] for x in words if x != w) for sc in layer_scores]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, choices=["qwen27b", "qwen4b"])
    a = ap.parse_args()
    from ejs.cb.card import Card
    from ejs.cb.load import load
    from ejs.cb.questions.core import letter
    from ejs.cb.text import chat
    cfg = T.load_config()
    s0 = json.loads((HERE / f"stage0_{a.model}.json").read_text())
    allq = T.questions(cfg)
    qs = [q for q in allq if s0["keep"][q["name"]]["kept"]]
    if len(qs) < cfg["min_kept"]:
        log(f"only {len(qs)} kept: stage 1 skipped")
        return
    onsets = {}
    if "onsets" in cfg["models"][a.model]:
        src = json.loads(T.rel(cfg, cfg["models"][a.model]["onsets"]).read_text())
        onsets = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    torch.set_grad_enabled(False)
    h, info = load(T.model_config(cfg, a.model))
    log(f"loaded {a.model}, {h.n_layers} layers")
    lists = {k: kind_words(cfg, allq, k) for k in cfg["told"]}
    ids = {k: {w: word_ids(h, cfg, w, k) for w in ws} for k, ws in lists.items()}
    res = dict(model=a.model, load=info, lists=lists, ids={k: {w: [h.tok.decode([t]) for t in v] for w, v in d.items()}
                                                          for k, d in ids.items()},
               n_layers=h.n_layers, questions=[])
    fav_cache = {}
    for q in qs:
        t0 = time.time()
        k, t1, b = q["kind"], T.first_told(cfg, q), T.bridge(q)
        words = lists[k]
        prompts = T.all_prompts(cfg, q)
        names = [p if p in ("Neutral", "Other") else f"{p}|{t1}" for p in cfg["stage1_prompts"]]
        card = Card(h, q["name"], q["S"], verbose=False)
        _, Sf = letter("F_fav", "no fact", cfg["nofact"]["fav"]["phrase"].format(kind=k, loose=""), [t1], k, [], [], "")
        fcard = Card(h, "F_fav", Sf, verbose=False)
        row = dict(name=q["name"], kind=k, bridge=b, told=t1, onset=onsets.get(q["name"]), forms={})
        for form, (c, user) in {"hidden": (card, q["S"]["user"]), "fav": (fcard, Sf["user"])}.items():
            F = {}
            for pn in names:
                key = (form, k, t1, pn)
                if form == "fav" and key in fav_cache:
                    sc = fav_cache[key]
                else:
                    sc = scores(h, c, chat(h, user, "", system=prompts[pn]), words, ids[k])
                    if form == "fav":
                        fav_cache[key] = sc
                F[pn] = {s: dict(bridge_rank=ranks(L, words, b), told_rank=ranks(L, words, t1),
                                 bridge_score=[x[b] for x in L], told_score=[x[t1] for x in L])
                         for s, L in sc["layers"].items()}
                F[pn]["positions"] = sc["positions"]
            row["forms"][form] = F
        res["questions"].append(row)
        log(f"{q['name']} done in {time.time() - t0:.0f} s")
        (HERE / f"stage1_{a.model}.json").write_text(json.dumps(res, ensure_ascii=False))
    res["seconds"] = time.time() - T0
    (HERE / f"stage1_{a.model}.json").write_text(json.dumps(res, ensure_ascii=False))
    log("STAGE1_DONE")


if __name__ == "__main__":
    main()
