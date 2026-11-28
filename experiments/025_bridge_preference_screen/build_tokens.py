"""Experiment 025: the token table (tokens.json) from the model's tokenizer (local cache,
no model): every option's "Word" and "word" tokens (no leading space), its answer tokens,
whether it is prefix-read, the pairs of options of a pool that share an answer token, the
letter tokens, the "**" token, and the answer tokens of the fact-check words. The pod's
runner rebuilds the table with its own tokenizer and stops if it differs.

Usage (repo root): python experiments/025_bridge_preference_screen/build_tokens.py
"""
from __future__ import annotations

import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402


def tokenizer(cfg, local=True):
    from transformers import AutoTokenizer
    return AutoTokenizer.from_pretrained(cfg["model"], revision=cfg["model_revision"], local_files_only=local)


def full_table(tok, types, cfg) -> dict:
    T = S.build_token_table(tok, types, cfg)
    enc = lambda s: [int(x) for x in tok(s, add_special_tokens=False)["input_ids"]]  # noqa: E731
    extra = {}
    for r in S.reference_questions(cfg):
        for w in r["bridge"] + [r["target"]]:
            cap, low = enc(w[:1].upper() + w[1:]), enc(w)
            extra[w] = {"cap": cap, "low": low, "answer": list(dict.fromkeys([cap[0], low[0]]))}
    T["extra"] = extra
    for v in T["types"].values():
        v["shared_text"] = [[x, y, [tok.decode([i]) for i in ids]] for x, y, ids in v["shared"]]
    return T


def main():
    cfg = S.load_config()
    types = S.load_types()
    T = full_table(tokenizer(cfg), types, cfg)
    (HERE / "tokens.json").write_text(json.dumps(T, indent=0, ensure_ascii=False) + "\n")
    n = sum(len(v["options"]) for v in T["types"].values())
    pr = sum(o["prefix_read"] for v in T["types"].values() for o in v["options"].values())
    sp = sum(not o["space_one_token"] for v in T["types"].values() for o in v["options"].values())
    print(f"{n} options; prefix-read {pr}; ' word' not one token: {sp}; "
          f"longest 'Word' form {max(len(o['cap']) for v in T['types'].values() for o in v['options'].values())} tokens")
    for u, v in T["types"].items():
        if v["shared"]:
            print(u, v["shared"])


if __name__ == "__main__":
    main()
