"""Geometry of a J-lens dictionary: read-out check, shared direction and
chance shares, for the uncentred and the centred dictionary at each layer.

Usage (from the repo root):
    python experiments/003_gemma_dictionary_geometry/run.py [config.yaml]

Model, lens, layers and devices come from the config (default: the
``config.yaml`` next to this file). Writes ``results.json`` next to the
config. The read-out check runs first at every layer; if it fails anywhere,
only the read-out is written and nothing else is measured.
"""

from __future__ import annotations

import json
import os
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import numpy as np  # noqa: E402
import torch  # noqa: E402
import yaml  # noqa: E402

from ejs.dictionary import lens_vectors, shared_direction  # noqa: E402
from ejs.known_answer import run_chance  # noqa: E402
from ejs.readout import readout_correlations  # noqa: E402


def summary(a: np.ndarray) -> dict:
    return {"mean": float(a.mean()), "median": float(np.median(a)),
            "p95": float(np.percentile(a, 95)), "min": float(a.min()),
            "max": float(a.max())}


def write(path, results):
    path.write_text(json.dumps(results, indent=2) + "\n")
    print(f"wrote {path.name}", flush=True)


def main():
    cfg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "config.yaml"
    cfg_path = cfg_path.resolve()
    out_path = cfg_path.parent / "results.json"
    cfg = yaml.safe_load(cfg_path.read_text())
    seed, device = cfg["seed"], cfg["device"]
    t0 = time.time()

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM

    hf_model = AutoModelForCausalLM.from_pretrained(
        cfg["model"], dtype=getattr(torch, cfg["model_dtype"])).to(cfg["model_device"])
    lm = HFLensModel(hf_model, None)
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    print(f"loaded {type(hf_model).__name__} ({lm.n_layers} layers, d {lm.d_model}), "
          f"{lens} in {time.time() - t0:.0f} s", flush=True)

    results = {
        "config": cfg,
        "model_class": type(hf_model).__name__,
        "final_norm_class": type(lm._final_norm).__name__,
        "final_norm_has_bias": getattr(lm._final_norm, "bias", None) is not None,
        "logit_softcap": lm._logit_softcap,
        "vocab_size": int(lm._lm_head.weight.shape[0]),
        "d_model": lm.d_model,
        "readout": {},
        "layers": {},
    }

    # 1. Read-out check at every layer, before anything else.
    ok = True
    for layer in cfg["layers"]:
        entry = {}
        for gain in ("applied", "weight"):
            c = readout_correlations(lm, lens, layer, n=cfg["readout"]["n"], seed=seed,
                                     device=device, gain=gain)
            entry[gain] = {"correlations": c, "min": min(c), "max": max(c)}
        entry["pass"] = bool(entry["applied"]["min"] >= cfg["readout"]["min_corr"])
        ok &= entry["pass"]
        results["readout"][str(layer)] = entry
        print(f"L{layer} read-out: gain=applied min {entry['applied']['min']:.5f} | "
              f"gain=weight min {entry['weight']['min']:.5f} | pass {entry['pass']}",
              flush=True)
    if not ok:
        results["stopped"] = "read-out check failed; nothing else measured"
        results["seconds"] = round(time.time() - t0, 1)
        write(out_path, results)
        return

    # 2. Shared direction and chance shares, per layer and dictionary.
    for layer in cfg["layers"]:
        per_layer = {}
        for centre in (False, True):
            name = "centred" if centre else "uncentred"
            V = lens_vectors(lm, lens, layer, centre=centre, device=device).double()
            entry = {"shared_direction": shared_direction(
                V, cfg["shared_direction"]["n_pairs"], seed), "chance": []}
            print(f"L{layer} {name}: shared_direction {entry['shared_direction']}",
                  flush=True)
            for k in cfg["ks"]:
                for nonneg in cfg["nonneg"]:
                    t1 = time.time()
                    m = run_chance(V, k, nonneg, cfg["chance"]["n_draws"], seed + 2)
                    entry["chance"].append({
                        "k": k, "nonneg": nonneg,
                        "share_recon": summary(m["share_recon"]),
                        "share_span": summary(m["share_span"]),
                        "n_chosen": summary(m["n_chosen"].astype(float)),
                        "max_sum_error": float(m["sum_error"].max()),
                        "min_coef": float(m["min_coef"].min()),
                        "min_span_minus_recon": float(m["span_minus_recon"].min()),
                    })
                    print(f"  k={k:2d} nonneg={str(nonneg):5s} recon mean "
                          f"{m['share_recon'].mean():.4f} p95 "
                          f"{np.percentile(m['share_recon'], 95):.4f} | span mean "
                          f"{m['share_span'].mean():.4f} p95 "
                          f"{np.percentile(m['share_span'], 95):.4f} | n_chosen mean "
                          f"{m['n_chosen'].mean():.1f} | {time.time() - t1:.0f} s",
                          flush=True)
            per_layer[name] = entry
            del V
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        results["layers"][str(layer)] = per_layer
        results["seconds"] = round(time.time() - t0, 1)
        write(out_path, results)   # partial results survive an interruption

    results["seconds"] = round(time.time() - t0, 1)
    write(out_path, results)


if __name__ == "__main__":
    main()
