"""The J-lens vector of every kept word at every layer, as the copied harness builds it (JLens.direction:
J_l^T times the unembedding row times the final norm's gain; identity where no J_l is fitted), for the
first token of " {word}". No forward pass. Writes lensvec019.pt to EJS_OUT_DIR (pod only) and
lens_log.json here. Needs EJS_LENS_DIR holding 015's lens file.
Usage (repo root): python experiments/019_direction_validation/run_lens.py
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
T0 = time.time()


def main():
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.cb.load import load
    from ejs.cb.text import word_tokens

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    base = ROOT / cfg["base"]
    bcfg = yaml.safe_load((base / "config.yaml").read_text())
    gate = json.loads((base / "gate_results.json").read_text())
    torch.set_grad_enabled(False)
    h, info = load(bcfg)
    words = [w for w, v in gate["words"].items() if v["kept"]]
    toks = word_tokens(h, words, dedupe=False)
    ids = {w: toks[w][0] for w in words}
    lens = h.lenses["jlens"]
    L = h.n_layers
    V = torch.stack([torch.stack([lens.direction(ids[w], l).float().cpu() for w in words]) for l in range(L)])
    torch.save({"words": words, "tokens": {w: h.tok.decode([ids[w]]) for w in words}, "vectors": V},
               os.path.join(os.environ.get("EJS_OUT_DIR", str(HERE)), "lensvec019.pt"))
    (HERE / "lens_log.json").write_text(json.dumps(
        {"load": info, "n_layers": L, "fitted_layers": sorted(int(l) for l in lens.maps),
         "tokens": {w: [ids[w], h.tok.decode([ids[w]])] for w in words}, "gpu_seconds": time.time() - T0},
        indent=1, ensure_ascii=False))
    print(f"done in {time.time() - T0:.0f} s; fitted layers {min(lens.maps)}-{max(lens.maps)}", flush=True)


if __name__ == "__main__":
    main()
