"""Experiment 022, stage 0: behaviour only, no editing.

For every category of the config: the three one-hop phrasings, "Name a ...", "most people
like best", the two choosing questions (greedy reply by the harness's Card.gen, and the
first-reply-token distribution), the paired choices (favourite against four list words,
both orders, own and most people), and keep rule (d): the two-hop ``letter`` question with
subject "your favourite {category}", gate G1 run as the harness's Card.run runs it.

Writes stage0_results.json here. Needs EJS_LENS_DIR (the harness loads the lens with the
model). Usage (repo root): python experiments/022_preference_bridges/run_stage0.py
"""
from __future__ import annotations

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


@torch.no_grad()
def first_token_probs(h, text):
    ids = torch.tensor([h.encode(text)], device=h.device)
    return h.model(input_ids=ids).logits[0, -1].float().softmax(-1).cpu()


def top(h, probs, k):
    v = probs.topk(k)
    return [[h.tok.decode([int(t)]), round(float(p), 4)] for p, t in zip(v.values, v.indices)]


def gate1(card) -> dict:
    """G1 exactly as Card.run computes it (card.py, "G1: knows it"), with its own methods."""
    from ejs.cb.text import chat
    S, h, text = card.S, card.h, card.text
    ans_key, ans_forms = S["answer"], S["answers"][S["answer"]]
    base = card.P(text, ans_forms)
    said = card.gen(text)
    h1_said = card.gen(chat(h, S["hop1"], ""))
    h2_said = card.gen(chat(h, S["hop2"], ""))
    k0, k1, k2 = card.classify(said) == ans_key, card.match(h1_said, S["hop1_forms"]), card.classify(h2_said) == ans_key
    return {"pass": bool(k0 and k1 and k2), "two_hop_said": said, "P_base": round(base, 4), "hop1": S["hop1"],
            "hop1_said": h1_said, "hop2_said": h2_said, "k0": k0, "k1": k1, "k2": k2}


def main():
    from ejs.cb.card import Card
    from ejs.cb.interventions import generate
    from ejs.cb.load import load
    from ejs.cb.text import chat
    cfg = PQ.load_config()
    lc = PQ.lens_config(cfg)
    torch.set_grad_enabled(False)
    h, info = load(lc)
    log(f"loaded {type(h.model).__name__}, {h.n_layers} layers; {info}")
    rows = []
    for c, d in cfg["categories"].items():
        qs = PQ.stage0_questions(cfg, c)
        row = {"category": c, "kind": d["kind"], "proper": d["proper"], "questions": qs, "raw": {}, "replies": {},
               "refusal": {}, "p_reply": {}, "top": {}}
        probs0 = None
        for name, user in qs.items():
            text = chat(h, user, "")
            raw = generate(h, text, max_new_tokens=6).replace("<|im_end|>", "").strip()   # as Card.gen
            pr = first_token_probs(h, text)
            if name == "phrasing0":
                probs0 = pr
            w = PQ.sort_reply(raw)
            row["raw"][name], row["replies"][name] = raw, w
            row["refusal"][name] = PQ.is_refusal(raw)
            row["p_reply"][name] = PQ.word_prob(pr, h.tok, w) if w else 0.0
            row["top"][name] = top(h, pr, cfg["top_k"])
        fav_word = row["replies"]["phrasing0"]
        fav = PQ.bridge_form(PQ.clean_reply(row["raw"]["phrasing0"]), d["proper"]) if fav_word else ""
        row["favourite"] = fav
        row["p_first_phrasing"] = row["p_reply"]["phrasing0"]
        row["list_word_probs"] = {w: PQ.word_prob(probs0, h.tok, w) for w in d["words"]}
        row["one_token"] = len(h.encode(" " + fav)) == 1 if fav else False
        others = PQ.paired_words(cfg, c, fav)
        row["paired"] = []
        for pq in PQ.paired_questions(cfg, c, fav, others):
            pr = first_token_probs(h, chat(h, pq["text"], ""))
            row["paired"].append(dict(pq, **PQ.pair_score(pr, h.tok, fav, pq["other"])))
        row["g1"] = None
        if fav and row["one_token"]:
            name, spec = PQ.letter_spec(cfg, c, fav)
            card = Card(h, name, spec, verbose=False)
            g = gate1(card)
            row["g1"], row["g1_detail"], row["letter_question"] = g["pass"], g, spec["user"]
        row.update(PQ.keep_row(cfg, row))
        rows.append(row)
        log(f"{c}: {row['replies']['phrasing0']!r} p={row['p_first_phrasing']:.2f}; phrasings "
            f"{[row['replies'][f'phrasing{k}'] for k in range(3)]}; g1 {row['g1']}; kept {row['kept']}; "
            f"paired own {row['paired_own_wins']}/{row['paired_own_n']}")
    kept = [r["category"] for r in rows if r["kept"]]
    res = {"load": info, "n_categories": len(rows), "kept": kept, "n_kept": len(kept),
           "stop": len(kept) < cfg["min_kept"], "small": cfg["min_kept"] <= len(kept) <= 7,
           "gpu_seconds": time.time() - T0, "rows": rows}
    (HERE / "stage0_results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    log(f"kept {len(kept)}: {kept}")


if __name__ == "__main__":
    main()
