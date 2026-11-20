"""The workspace band: five per-layer measures on every lens layer, and the rules.

Usage (from the repo root):
    python experiments/006_workspace_band/run.py MODEL [--passages N]

MODEL is a key under ``models`` in config.yaml (``gpt2`` or ``gemma``). Reads
passages.json and token_samples.json next to this file, and writes
``results_MODEL.json``. ``--passages N`` runs on the first N passages only and
writes ``smoke_MODEL.json`` instead (for checking the code; not a result).

Order: checks (token sample redrawn from the model's tokenizer, passage lengths),
then M1 and M2 (no forward pass), then M3 to M5, then the rules.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import numpy as np  # noqa: E402
import torch  # noqa: E402
import yaml  # noqa: E402

from ejs import band  # noqa: E402

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.0f} s] {msg}", flush=True)


def write(path, results):
    results["seconds"] = round(time.time() - T0, 1)
    path.write_text(json.dumps(results, indent=1) + "\n")
    log(f"wrote {path.name}")


def table(layers, rows, every):
    """Rows at every ``every``-th layer and the last one."""
    keep = [layer for i, layer in enumerate(layers) if i % every == 0]
    if layers[-1] not in keep:
        keep.append(layers[-1])
    return [{"layer": layer, **{k: v[layers.index(layer)] for k, v in rows.items()}}
            for layer in keep]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("--passages", type=int, default=None)
    args = ap.parse_args()

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    mcfg = cfg["models"][args.model]
    seed, mc, rc = cfg["seed"], cfg["measures"], cfg["rules"]
    smoke = args.passages is not None
    out_path = HERE / (f"smoke_{args.model}.json" if smoke else f"results_{args.model}.json")
    passages = json.loads((HERE / "passages.json").read_text())["passages"]
    assert [p["row"] for p in passages] == cfg["text"]["passage_rows"]
    sample = json.loads((HERE / "token_samples.json").read_text())[args.model]
    if smoke:
        passages = passages[: args.passages]

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    device = mcfg["device"]
    tok = AutoTokenizer.from_pretrained(mcfg["model"])
    results = {"config": cfg, "model_key": args.model, "smoke": smoke, "checks": {}}

    # 0. Checks before anything is measured.
    ids = band.sample_tokens(tok, cfg["tokens"]["n_m2"], seed + 1)
    same = ids.tolist() == sample["ids"]
    results["checks"]["token_sample_matches"] = same
    n_text = cfg["text"]["n_tokens"]
    toks = [tok(p["text"], add_special_tokens=False)["input_ids"] for p in passages]
    lengths = [len(t) for t in toks]
    results["checks"]["passage_tokens_min"] = min(lengths)
    results["checks"]["start_token_id"] = tok.bos_token_id
    log(f"token sample matches: {same}; passage tokens min {min(lengths)}")
    if not same or min(lengths) < n_text or tok.bos_token_id is None:
        results["stopped"] = "a check failed; nothing measured"
        write(out_path, results)
        return
    input_ids = torch.tensor([[tok.bos_token_id] + t[:n_text] for t in toks])

    hf_model = AutoModelForCausalLM.from_pretrained(
        mcfg["model"], dtype=getattr(torch, mcfg["model_dtype"])).to(device)
    lm = HFLensModel(hf_model, tok, force_bos=False)
    lens = JacobianLens.from_pretrained(mcfg["lens_repo"], filename=mcfg["lens_file"])
    layers = list(lens.source_layers)
    assert layers == list(range(lm.n_layers - 1)), layers
    results.update({
        "model_class": type(hf_model).__name__, "n_layers": lm.n_layers,
        "d_model": lm.d_model, "vocab_rows": int(lm._lm_head.weight.shape[0]),
        "logit_softcap": lm._logit_softcap, "lens_layers": layers,
        "lens_n_prompts": lens.n_prompts, "n_passages": len(passages),
    })
    log(f"loaded {type(hf_model).__name__} ({lm.n_layers} layers, d {lm.d_model}), {lens}")

    # 1. M1 and M2: lens vectors of the fixed token sample, no forward pass.
    n1 = cfg["tokens"]["n_m1"]
    shares = [mc["M2"]["share"]] + mc["M2"]["extra_shares"]
    grams, m2 = [], {}
    for layer in layers:
        X = band.lens_rows(hf_model, lens, layer, ids, device=device)
        m2[layer] = band.dims_for_variance(X, shares)
        grams.append(band.centred_gram(X[:n1]).float())
        del X
    cka = band.cka_matrix(grams)
    del grams
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    blocks = band.contiguous_blocks(cka, mc["M1"]["blocks"])
    M2 = [m2[layer][str(mc["M2"]["share"])]["fraction"] for layer in layers]
    results["M1"] = {"cka": cka.tolist(), "block_starts": [layers[i] for i in blocks],
                     "adjacent": [float(cka[i, i + 1]) for i in range(len(layers) - 1)]}
    results["M2"] = {str(layer): m2[layer] for layer in layers}
    log(f"M1 block starts {results['M1']['block_starts']}; "
        f"M2 {np.round(M2, 3).tolist()}")
    write(out_path, results)

    # 2. M3 to M5: one forward pass per batch, read-out at every layer.
    readout = band.Readout(lm, device)
    ks = sorted(set([mc["M3"]["k"]] + mc["M3"]["extra_ks"]))
    acc = {layer: {"top1": [], "hm": {k: [] for k in ks}, "ht": {k: [] for k in ks},
                   "kurt": []} for layer in layers}
    model_top1 = []
    B = mcfg["batch"]
    for b in range(0, len(passages), B):
        out = band.measure_batch(lm, lens, readout, input_ids[b:b + B], layers, ks)
        model_top1.append(out["model_top1"])
        for layer in layers:
            o, a = out["layers"][layer], acc[layer]
            a["top1"].append(o["top1"])
            a["kurt"].append(o["kurtosis"])
            for k in ks:
                a["hm"][k].append(o["hits_model"][k])
                a["ht"][k].append(o["hits_text"][k])
        log(f"passages {b + 1}-{min(b + B, len(passages))} of {len(passages)}")
    model_top1 = torch.cat(model_top1)
    text_next = input_ids[:, 2:]
    results["model_top1_matches_text"] = float((model_top1[:, :-1] == text_next)
                                              .float().mean())

    perms = band.shuffle_perms(len(passages), n_text, mc["M5"]["n_shuffles"], seed + 2)
    per_layer, M3, M4, M5 = {}, [], [], []
    for layer in layers:
        a = acc[layer]
        top1 = torch.cat(a["top1"]).numpy()
        kurt = torch.cat(a["kurt"]).double().numpy()
        hm = {k: float(torch.cat(a["hm"][k]).float().mean()) for k in ks}
        ht = {k: float(torch.cat(a["ht"][k]).float().mean()) for k in ks}
        pers = band.persistence(top1, mc["M5"]["deltas"], perms)
        per_layer[str(layer)] = {
            "M3_model": {str(k): v for k, v in hm.items()},
            "M3_text": {str(k): v for k, v in ht.items()},
            "M4": {"mean": float(kurt.mean()), "median": float(np.median(kurt)),
                   "p05": float(np.percentile(kurt, 5)),
                   "p95": float(np.percentile(kurt, 95)),
                   "n_nonfinite": int((~np.isfinite(kurt)).sum())},
            "M5": pers,
            "top1_distinct": int(len(np.unique(top1))),
        }
        M3.append(hm[mc["M3"]["k"]])
        M4.append(float(kurt.mean()))
        M5.append(pers["mean_dlog"])
    (HERE / "cache").mkdir(exist_ok=True)          # not tracked by git
    np.savez_compressed(HERE / "cache" / f"top1_{out_path.stem}.npz",
                        model_top1=model_top1.numpy(),
                        **{f"L{layer}": torch.cat(acc[layer]["top1"]).numpy()
                           for layer in layers})
    results["per_layer"] = per_layer
    results["curves"] = {"layers": layers, "M2": M2, "M3": M3, "M4": M4, "M5": M5}

    # 3. Rules (a decision for Gemma, a description for GPT-2).
    rules = band.band_rules(layers, M3, M4, M5, rc["frac"], rc["min_width"])
    rules["role"] = "decision" if args.model == "gemma" else "description only"
    tol = int(round(cfg["agreement"]["tolerance_frac"] * len(layers)))
    m2_onset = band.largest_step(layers, M2)
    bs = results["M1"]["block_starts"]
    rules["agreement"] = {
        "tolerance_layers": tol,
        "M1_middle_start": bs[1] if len(bs) > 1 else None,
        "M1_late_start": bs[2] if len(bs) > 2 else None,
        "M2_onset": m2_onset,
        "M1_agrees": (rules["end"] is not None and len(bs) > 2
                      and abs(bs[1] - rules["start"]) <= tol
                      and abs(bs[2] - rules["end"]) <= tol),
        "M2_agrees": abs(m2_onset - rules["start"]) <= tol,
    }
    results["rules"] = rules
    results["table"] = table(layers, {"M2": M2, "M3": M3, "M4": M4, "M5": M5},
                             cfg["table_every"])
    log(f"rules: {json.dumps({k: rules[k] for k in ('start', 'end', 'width', 'band_exists')})}")
    for row in results["table"]:
        log("  L{layer:>3}  M2 {M2:.3f}  M3 {M3:.3f}  M4 {M4:9.2f}  M5 {M5:+.3f}".format(**row))
    write(out_path, results)


if __name__ == "__main__":
    main()
