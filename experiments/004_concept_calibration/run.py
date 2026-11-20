"""Can the split tell a real, word-aligned concept direction from noise?

Usage (from the repo root):
    python experiments/004_concept_calibration/run.py [config.yaml]

Stages: (1) pick the concepts and tokenise the prompts; (2) run the model and
cache the last-position residuals in ``cache/`` next to the config (reused if
present); (3) build the centred lens and plain dictionaries at each layer and
split the concept directions and both nulls. Writes ``results.json`` next to
the config.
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

from ejs.activations import last_position_residuals, prompt_ids  # noqa: E402
from ejs.concepts import (concept_directions, null_activation_shaped,  # noqa: E402
                          null_shuffled, own_word_hit, single_token_concepts)
from ejs.dictionary import lens_vectors, shared_direction  # noqa: E402
from ejs.split import split  # noqa: E402


def summary(a) -> dict:
    a = np.asarray(a, dtype=float)
    return {"mean": float(a.mean()), "median": float(np.median(a)),
            "p05": float(np.percentile(a, 5)), "p95": float(np.percentile(a, 95)),
            "min": float(a.min()), "max": float(a.max())}


def log(msg):
    print(msg, flush=True)


def main():
    cfg_path = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1
                else HERE / "config.yaml").resolve()
    out_dir = cfg_path.parent
    cfg = yaml.safe_load(cfg_path.read_text())
    layers = cfg["layers"]
    t0 = time.time()

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    # 1. Concepts and prompts.
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    concepts = single_token_concepts(tok, cfg["candidates"], cfg["n_concepts"])
    templates = cfg["templates"]
    texts = [[t.format(c=c) for t in templates] for c in concepts]
    ids = [[prompt_ids(tok, s, cfg["chat_template"]) for s in row] for row in texts]
    log(f"{len(concepts)} concepts kept of {len(cfg['candidates'])}; "
        f"first prompt has {len(ids[0][0])} tokens: {tok.decode(ids[0][0])!r}")

    # 2. Activations, cached.
    cache = out_dir / "cache" / "activations.npz"
    hf_model = AutoModelForCausalLM.from_pretrained(
        cfg["model"], dtype=getattr(torch, cfg["model_dtype"])).to(cfg["model_device"])
    lm = HFLensModel(hf_model, tok, force_bos=False)
    if cache.exists():
        stored = np.load(cache, allow_pickle=False)
        acts = {layer: stored[f"L{layer}"] for layer in layers}
        log(f"loaded cached activations from {cache.name}")
    else:
        t1 = time.time()
        hf_model.to(cfg["forward_device"])
        flat_ids = [i for row in ids for i in row]
        res = last_position_residuals(lm, flat_ids, layers)
        hf_model.to(cfg["model_device"])
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        n_c, n_t = len(concepts), len(templates)
        acts = {layer: res[layer].numpy().reshape(n_c, n_t, -1) for layer in layers}
        cache.parent.mkdir(exist_ok=True)
        np.savez(cache, **{f"L{layer}": a for layer, a in acts.items()})
        log(f"activations for {len(flat_ids)} prompts in {time.time() - t1:.0f} s")

    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    decode_cache: dict[int, str] = {}

    def decode(t: int) -> str:
        if t not in decode_cache:
            decode_cache[t] = tok.decode([t])
        return decode_cache[t]

    results = {
        "config": cfg,
        "concepts": concepts,
        "dropped_candidates": [c for c in cfg["candidates"][: cfg["candidates"].index(concepts[-1]) + 1]
                               if c not in concepts],
        "prompt_lengths": summary([len(i) for row in ids for i in row]),
        "example_prompt": tok.decode(ids[0][0]),
        "layers": {},
    }
    rules = cfg["pass_rules"]
    seed = cfg["seed"]

    # 3. Directions and splits.
    for layer in layers:
        A = acts[layer].astype(np.float64)
        dirs = {
            "concept": concept_directions(A),
            "null_a": null_shuffled(A, cfg["null_a"]["n"], np.random.default_rng(seed))[0],
            "null_b": null_activation_shaped(A, cfg["null_b"]["n"],
                                             np.random.default_rng(seed + 1)),
        }
        layer_out = {"activation_norm": summary(np.linalg.norm(A, axis=-1).ravel()),
                     "concept_direction_norm": summary(np.linalg.norm(dirs["concept"], axis=1)),
                     "dictionaries": {}}
        for dname in cfg["dictionaries"]:
            V = lens_vectors(lm, lens if dname == "lens" else None, layer,
                             centre=cfg["centre"], device=cfg["device"]).double()
            d_out = {"shared_direction": shared_direction(V, 4000, seed), "settings": []}
            for k in cfg["ks"]:
                for nonneg in cfg["nonneg"]:
                    t1 = time.time()
                    cell = {"k": k, "nonneg": nonneg}
                    for kind, X in dirs.items():
                        recon, span, words = [], [], []
                        for x in X:
                            s = split(x, V, k, nonneg)
                            recon.append(s.share_recon)
                            span.append(s.share_span)
                            words.append([decode(int(t)) for t in s.token_ids])
                        entry = {"share_recon": summary(recon), "share_span": summary(span)}
                        if kind == "concept":
                            hits = [own_word_hit(w, c) for w, c in zip(words, concepts)]
                            entry["own_word_hit_rate"] = float(np.mean(hits))
                            entry["own_word_hits"] = hits
                            entry["chosen_tokens"] = {c: w for c, w in zip(concepts, words)}
                            entry["share_recon_all"] = recon
                        else:
                            any_hit = [any(own_word_hit(w, c) for c in concepts) for w in words]
                            entry["any_concept_word_rate"] = float(np.mean(any_hit))
                        cell[kind] = entry
                    d_out["settings"].append(cell)
                    c = cell["concept"]
                    log(f"L{layer} {dname:5s} k={k:2d} nonneg={str(nonneg):5s} | concept recon "
                        f"median {c['share_recon']['median']:.4f} | null A p95 "
                        f"{cell['null_a']['share_recon']['p95']:.4f} | null B p95 "
                        f"{cell['null_b']['share_recon']['p95']:.4f} | own word "
                        f"{c['own_word_hit_rate']:.2f} | {time.time() - t1:.0f} s")
            layer_out["dictionaries"][dname] = d_out
            del V
            if torch.cuda.is_available():
                torch.cuda.empty_cache()

        # Pass rules for this layer.
        cell = next(c for c in layer_out["dictionaries"][rules["dictionary"]]["settings"]
                    if c["k"] == rules["k"] and c["nonneg"] == rules["nonneg"])
        share = rules["share"]
        q = rules["r1_null_percentile"]
        med = cell["concept"][share]["median"]
        thr_a = cell["null_a"][share]["p95"] if q == 95 else None
        thr_b = cell["null_b"][share]["p95"] if q == 95 else None
        r1 = bool(med > thr_a and med > thr_b)
        r2 = bool(cell["concept"]["own_word_hit_rate"] >= rules["r2_min_own_word_rate"])
        layer_out["rules"] = {"concept_median": med, "null_a_p95": thr_a, "null_b_p95": thr_b,
                              "R1": r1, "own_word_hit_rate": cell["concept"]["own_word_hit_rate"],
                              "R2": r2, "both": r1 and r2}
        log(f"L{layer} rules: {layer_out['rules']}")
        results["layers"][str(layer)] = layer_out
        results["seconds"] = round(time.time() - t0, 1)
        (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n")

    results["passed"] = any(results["layers"][str(L)]["rules"]["both"] for L in layers)
    results["seconds"] = round(time.time() - t0, 1)
    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    log(f"passed: {results['passed']}; wrote results.json in {results['seconds']} s")


if __name__ == "__main__":
    main()
