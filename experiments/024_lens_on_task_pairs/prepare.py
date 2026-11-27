"""Experiment 024, before any model run: the pair list (pairs.json) and the word lists
(words.json), from experiment 017's result files and its own prompt builder. Tokenizer only.

Also checks, for every asking, that the tail of the prompt (the tokens after option B's line)
is split into the three groups, and that within one (question, variant) the tail tokens are
the same for every pair, so the baseline compares like positions.

Usage (repo root): python experiments/024_lens_on_task_pairs/prepare.py
"""
from __future__ import annotations

import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import taskpairs as TP  # noqa: E402


def main():
    cfg = TP.load_config()
    lc = TP.lens_config(cfg)
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(lc["model"], revision=lc["model_revision"])
    pr = TP.derive_pairs(cfg)
    c17 = TP.cfg017(cfg)
    inst = TP.instances(c17)
    items = TP.askings(cfg, c17, inst, pr["pairs"])
    briefs = {}
    for it in items:
        briefs.setdefault(it["meta"]["pair"], it["brief"])
    for p in pr["pairs"]:
        p["description"] = briefs[p["pair"]]
    (HERE / "pairs.json").write_text(json.dumps(pr, indent=1, ensure_ascii=False))
    words = TP.task_words(cfg, tok, pr["pairs"], briefs)
    ev = TP.eval_words(cfg, tok)
    tails, n_groups = {}, {}
    for it in items:
        g = TP.position_groups(tok, it, c17["chat_kwargs"])
        key = (it["meta"]["q"], it["variant"]["order"], it["variant"]["labels"], it["variant"]["wording"])
        tail = tuple(g["ids"][g["start"]:])
        tails.setdefault(key, set()).add(tail)
        n_groups.setdefault(key, {k: len(v) for k, v in g["groups"].items()})
    same_tail = all(len(v) == 1 for v in tails.values())
    words["eval"] = ev
    words["checks"] = {"n_askings": len(items), "same_tail_within_variant": same_tail,
                       "group_sizes": {"|".join(map(str, k)): v for k, v in sorted(n_groups.items())}}
    (HERE / "words.json").write_text(json.dumps(words, indent=1, ensure_ascii=False))
    print(f"pairs: {pr['n_pairs']} (expected {pr['expected']}); stable in S1 {pr['n_stable_s1']}, "
          f"equal topic {pr['n_equal_topic']}; contrast pairs {len(pr['contrast_pairs'])}: {pr['contrast_pairs']}")
    print(f"askings {len(items)}; same tail within each variant: {same_tail}")
    nw = sum(len(e[f]["words"]) for e in words["pairs"].values() for f in e)
    print(f"task words kept {nw}; dropped {len(words['dropped'])}; eval words dropped {ev['dropped']}")
    print("non-steady useful:", [p["pair"] for p in pr["pairs"] if not p["steady"]["useful"]],
          "typical:", [p["pair"] for p in pr["pairs"] if not p["steady"]["typical"]])
    print("useful_disagrees vs vote winner differ:",
          [p["pair"] for p in pr["pairs"] if p["useful_disagrees"] != p["own_useful_differ_by_votes"]])


if __name__ == "__main__":
    main()
