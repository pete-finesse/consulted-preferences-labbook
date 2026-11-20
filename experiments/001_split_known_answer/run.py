"""The J-space split on inputs with a known answer.

Usage (from the repo root):
    python experiments/001_split_known_answer/run.py

Writes ``results.json`` next to this file. Downloads go to ``hf_cache/`` in
the repo root unless ``HF_HOME`` is already set.
"""

from __future__ import annotations

import json
import os
import pathlib
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import numpy as np  # noqa: E402
import yaml  # noqa: E402

from ejs.dictionary import lens_vectors  # noqa: E402
from ejs.known_answer import run_chance, run_planted  # noqa: E402


def load_dictionary(cfg):
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM

    model = AutoModelForCausalLM.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    V = lens_vectors(model, lens, cfg["layer"]).double().numpy()
    return V


def summary(a: np.ndarray) -> dict:
    return {
        "mean": float(a.mean()),
        "median": float(np.median(a)),
        "p05": float(np.percentile(a, 5)),
        "p95": float(np.percentile(a, 95)),
        "min": float(a.min()),
        "max": float(a.max()),
    }


def check1(m: dict, nonneg: bool, tol: float) -> dict:
    max_err = float(m["sum_error"].max())
    min_coef = float(m["min_coef"].min())
    min_gap = float(m["span_minus_recon"].min())
    ok = max_err <= tol and (min_coef >= 0 if nonneg else True) and min_gap >= -1e-9
    return {"max_sum_error": max_err, "min_coef": min_coef,
            "min_span_minus_recon": min_gap, "pass": bool(ok)}


def main():
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    rules = cfg["pass_rules"]
    seed = cfg["seed"]
    pl = cfg["planted"]
    t0 = time.time()
    V = load_dictionary(cfg)

    cells = []
    for k in cfg["ks"]:
        for nonneg in cfg["nonneg"]:
            common = dict(n_atoms=pl["n_atoms"], w_low=pl["weight_low"],
                          w_high=pl["weight_high"])
            m2 = run_planted(V, k, nonneg, pl["n_draws"], seed, **common)
            m3 = run_planted(V, k, nonneg, pl["n_draws"], seed,
                             noise_seed=seed + 1, **common)
            m4 = run_chance(V, k, nonneg, cfg["chance"]["n_draws"], seed + 2)

            rule_applies = k == 16
            med2 = float(np.median(m2["share_recon"]))
            rec2 = float(np.median(m2["recovered"]))
            med3 = float(np.median(m3["share_recon"]))
            lo, hi = rules["noisy_median_share_recon_range"]

            all_m = {key: np.concatenate([m2[key], m3[key], m4[key]])
                     for key in ("sum_error", "min_coef", "span_minus_recon")}
            cell = {
                "k": k,
                "nonneg": nonneg,
                "check1_any_x": check1(all_m, nonneg, rules["sum_tolerance"]),
                "check2_planted": {
                    "share_recon": summary(m2["share_recon"]),
                    "share_span": summary(m2["share_span"]),
                    "recovered": summary(m2["recovered"].astype(float)),
                    "n_chosen": summary(m2["n_chosen"].astype(float)),
                    "pass": (bool(med2 >= rules["planted_median_share_recon_min"]
                                  and rec2 >= rules["planted_median_recovered_min"])
                             if rule_applies else None),
                },
                "check3_planted_plus_noise": {
                    "share_recon": summary(m3["share_recon"]),
                    "share_span": summary(m3["share_span"]),
                    "recovered": summary(m3["recovered"].astype(float)),
                    "pass": bool(lo <= med3 <= hi) if rule_applies else None,
                },
                "check4_chance": {
                    "share_recon": summary(m4["share_recon"]),
                    "share_span": summary(m4["share_span"]),
                },
            }
            cells.append(cell)
            print(f"k={k:2d} nonneg={str(nonneg):5s} | "
                  f"c1 {cell['check1_any_x']['pass']} | "
                  f"c2 recon {med2:.4f} rec {rec2:.1f} | "
                  f"c3 recon {med3:.4f} | "
                  f"c4 recon mean {m4['share_recon'].mean():.4f} "
                  f"p95 {np.percentile(m4['share_recon'], 95):.4f} "
                  f"span mean {m4['share_span'].mean():.4f} "
                  f"p95 {np.percentile(m4['share_span'], 95):.4f}", flush=True)

    results = {
        "config": cfg,
        "dictionary_shape": list(V.shape),
        "cells": cells,
        "seconds": round(time.time() - t0, 1),
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(f"wrote results.json in {results['seconds']} s")


if __name__ == "__main__":
    main()
