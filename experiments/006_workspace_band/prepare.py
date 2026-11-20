"""Fix the passages and token samples for experiment 006 before any measurement.

Usage (from the repo root; needs pyarrow and transformers, no torch):
    python experiments/006_workspace_band/prepare.py [--tokenizer NAME=SOURCE ...]

Downloads the WikiText-103 (raw) validation split at the pinned revision, draws the
passages by the rule in config.yaml and writes ``passages.json``. Draws each model's
token sample by the rule in config.yaml and writes ``token_samples.json``. A model's
tokenizer is loaded from its Hugging Face repo, or from SOURCE when given (a local folder
or another repo with the same tokenizer); run.py redraws the sample from the model's own
tokenizer and stops on any difference. Also checks that every passage has enough tokens
under every tokenizer.
"""

from __future__ import annotations

import argparse
import json
import pathlib

import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent


def ordinary_token_ids(tok) -> np.ndarray:
    # Same rule as ejs.band.ordinary_token_ids (copied: this script runs without torch).
    excluded = set(int(i) for i in tok.added_tokens_decoder)
    excluded |= set(int(i) for i in tok.all_special_ids)
    return np.array([i for i in range(len(tok)) if i not in excluded], dtype=np.int64)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tokenizer", action="append", default=[],
                    help="NAME=SOURCE, NAME a key under models in config.yaml")
    args = ap.parse_args()
    sources = dict(s.split("=", 1) for s in args.tokenizer)

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    tcfg, seed = cfg["text"], cfg["seed"]

    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    from transformers import AutoTokenizer

    path = hf_hub_download(
        tcfg["dataset"], f"{tcfg['config']}/{tcfg['split']}-00000-of-00001.parquet",
        repo_type="dataset", revision=tcfg["revision"])
    rows = pq.read_table(path).column("text").to_pylist()
    cands = [i for i, r in enumerate(rows)
             if not r.strip().startswith("=") and len(r.strip()) >= tcfg["min_chars"]]
    rng = np.random.default_rng(seed)
    picked = sorted(int(i) for i in rng.choice(cands, size=tcfg["n_passages"], replace=False))
    passages = [{"row": i, "text": rows[i].strip()} for i in picked]
    (HERE / "passages.json").write_text(json.dumps({
        "dataset": tcfg["dataset"], "config": tcfg["config"], "split": tcfg["split"],
        "revision": tcfg["revision"], "n_rows": len(rows), "n_candidates": len(cands),
        "passages": passages}, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(rows)} rows, {len(cands)} candidates, {len(passages)} passages")
    print("passage rows:", picked)

    samples = {}
    for name, mcfg in cfg["models"].items():
        src = sources.get(name, mcfg["model"])
        tok = AutoTokenizer.from_pretrained(src)
        lengths = [len(tok(p["text"], add_special_tokens=False)["input_ids"])
                   for p in passages]
        ordinary = ordinary_token_ids(tok)
        ids = np.random.default_rng(seed + 1).permutation(ordinary)[: cfg["tokens"]["n_m2"]]
        samples[name] = {
            "model": mcfg["model"],
            "tokenizer_source": "own" if src == mcfg["model"] else "same tokenizer, other repo",
            "len_tokenizer": len(tok), "n_ordinary": int(len(ordinary)),
            "ids": [int(i) for i in ids],
        }
        print(f"{name}: len(tokenizer) {len(tok)}, ordinary {len(ordinary)}, "
              f"passage tokens min {min(lengths)} median {int(np.median(lengths))}")
        if min(lengths) < tcfg["n_tokens"]:
            raise SystemExit(f"{name}: a passage has fewer than {tcfg['n_tokens']} tokens")
    (HERE / "token_samples.json").write_text(json.dumps(samples) + "\n")
    print("wrote passages.json and token_samples.json")


if __name__ == "__main__":
    main()
