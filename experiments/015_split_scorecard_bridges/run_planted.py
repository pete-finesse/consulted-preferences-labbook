"""Planted check of the split on Qwen3.6-27B's dictionary (as experiment 002), at the config's layers.

Uncentred dictionary first; if it fails at any layer, the centred one too. Writes planted_results.json.
Usage (repo root): python experiments/015_split_scorecard_bridges/run_planted.py
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np
import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def med(a):
    return float(np.median(a))


def run_layer(V, pc, seed, k):
    from ejs.probes import split_batch
    n, d = V.shape
    rng = np.random.default_rng(seed)
    noise_rng = np.random.default_rng(seed + 1)
    chance_rng = np.random.default_rng(seed + 2)
    X, Xn, planted_ids = [], [], []
    for _ in range(pc["n_draws"]):
        ids = rng.choice(n, size=pc["n_atoms"], replace=False)
        w = rng.uniform(pc["weight_low"], pc["weight_high"], size=pc["n_atoms"])
        x = w @ V[torch.as_tensor(ids, device=V.device)].cpu().numpy()
        noise = noise_rng.standard_normal(d)
        noise *= np.linalg.norm(x) / np.linalg.norm(noise)
        X.append(x)
        Xn.append(x + noise)
        planted_ids.append(set(ids.tolist()))
    C = [chance_rng.standard_normal(d) for _ in range(pc["n_chance"])]
    out = {}
    for name, rows in (("planted", X), ("noisy", Xn), ("chance", C)):
        sp = split_batch(np.stack(rows), V, k)
        share = np.array([s.share_recon for s in sp])
        err = max(float(np.abs(s.j_part + s.remainder - x).max()) for s, x in zip(sp, rows))
        mc = min((float(s.coefs.min()) for s in sp if len(s.coefs)), default=0.0)
        r = {"median_share_recon": med(share), "p05": float(np.percentile(share, 5)),
             "p95": float(np.percentile(share, 95)), "max_sum_error": err, "min_coef": mc}
        if name != "chance":
            rec = np.array([len(p & set(s.token_ids.tolist())) for p, s in zip(planted_ids, sp)])
            r["median_recovered"] = med(rec)
        out[name] = r
    return out


def verdict(res, rules):
    p, nz = res["planted"], res["noisy"]
    lo, hi = rules["noisy_median_share_recon_range"]
    return bool(p["median_share_recon"] >= rules["planted_median_share_recon_min"]
                and p["median_recovered"] >= rules["planted_median_recovered_min"]
                and lo <= nz["median_share_recon"] <= hi
                and nz["median_recovered"] >= rules["noisy_median_recovered_min"]
                and max(p["max_sum_error"], nz["max_sum_error"]) <= rules["sum_tolerance"]
                and min(p["min_coef"], nz["min_coef"]) >= 0)


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from ejs.cb.load import load
    from ejs.probes import dictionary, maps_to

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    pc = cfg["planted"]
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    maps_to(h, "cpu")                 # no edits here; room on the GPU for the float64 dictionary
    torch.cuda.empty_cache()
    log(f"loaded; {info}")
    results = {"load": info, "uncentred": {}, "centred": {}}
    for centre in (False, True):
        key = "centred" if centre else "uncentred"
        for layer in pc["layers"]:
            V = dictionary(h, layer, centre=centre)
            cell = {}
            for k in pc["ks"]:
                cell[f"k{k}"] = run_layer(V, pc, pc["seed"], k)
            cell["pass"] = verdict(cell["k16"], pc["rules"])
            results[key][str(layer)] = cell
            log(f"{key} L{layer}: pass {cell['pass']}; k16 {json.dumps(cell['k16'])}")
            del V
            torch.cuda.empty_cache()
        if not centre and all(c["pass"] for c in results["uncentred"].values()):
            break
    unc = all(c["pass"] for c in results["uncentred"].values())
    results["dictionary_used"] = "uncentred" if unc else "centred"
    results["centred_passes"] = (None if not results["centred"] else
                                 all(c["pass"] for c in results["centred"].values()))
    results["gpu_seconds"] = time.time() - T0
    (HERE / "planted_results.json").write_text(json.dumps(results, indent=1))
    log(f"dictionary used: {results['dictionary_used']}")


if __name__ == "__main__":
    main()
