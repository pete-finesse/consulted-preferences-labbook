"""The "think of a {category}" swap of experiment 007 with another lens. A
read-out check must pass at the listed layers before any swap runs; the pass
rules are read on the layer set named in the config.

Usage (from the repo root):
    python experiments/008_swap_jpp_qwen/run.py CONFIG

Writes ``results<suffix>.json`` next to the config, where the config is named
``config<suffix>.yaml`` (e.g. ``config_qwen.yaml`` -> ``results_qwen.json``).
"""

from __future__ import annotations

import json
import os
import pathlib
import statistics
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import torch  # noqa: E402
import yaml  # noqa: E402

from ejs.activations import prompt_ids  # noqa: E402
from ejs.readout import readout_correlations  # noqa: E402
from ejs.swap import swapping, token_vectors  # noqa: E402


def log(msg):
    print(msg, flush=True)


def rank_of(logits: torch.Tensor, t: int) -> int:
    """1-based rank of token ``t`` (ties counted in its favour)."""
    return int((logits > logits[t]).sum()) + 1


def layer_sets(cfg) -> dict[str, list[int]]:
    a, b = cfg["main_layers"]
    sets = {"main": list(range(a, b + 1))}
    for n in cfg.get("main_every", []):
        sets[f"main_every{n}"] = list(range(a, b + 1, n))
    sw = cfg.get("sweep")
    if sw:
        for s in range(sw["first"], sw["last_start"] + 1, sw["step"]):
            sets[f"{s}-{s + sw['width'] - 1}"] = list(range(s, s + sw["width"]))
    for lo, hi in cfg.get("extra_windows", []):
        sets[f"{lo}-{hi}"] = list(range(lo, hi + 1))
    if cfg.get("only_sets"):
        sets = {k: v for k, v in sets.items() if k in cfg["only_sets"]}
    return sets


def arms_for(cfg, set_name):
    return cfg.get("set_arms", {}).get(set_name, cfg["arms"])


def start_for(cfg, set_name) -> int:
    """First position the swap is applied at: ``all`` -> 0, ``all_but_first``
    -> 1 (skips the first token of the prompt)."""
    pos = cfg.get("set_positions", {}).get(set_name, cfg["positions"])
    return {"all": 0, "all_but_first": 1}[pos]


def lens_description(cfg) -> dict:
    """What the lens file says about itself: prompts, source layers, the layer
    it maps to (if recorded), and whether its last map is the identity."""
    from huggingface_hub import hf_hub_download

    path = hf_hub_download(cfg["lens_repo"], cfg["lens_file"])
    d = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
    layers = sorted(d["J"])
    last = d["J"][layers[-1]].float()
    prov = d.get("provenance") or {}
    src_cfg = prov.get("source_config") or {}
    return {
        "file": f"{cfg['lens_repo']}/{cfg['lens_file']}",
        "n_prompts": d.get("n_prompts"),
        "source_layers": [layers[0], layers[-1]],
        "target_layer": prov.get("target_layer"),
        "provenance_keys": sorted(prov),
        "method": prov.get("method") or prov.get("config_json"),
        "dataset": prov.get("dataset_id"),
        "skip_first": prov.get("skip_first", src_cfg.get("skip_first_n_positions")),
        "last_map_minus_identity_max": float((last - torch.eye(last.shape[0])).abs().max()),
    }


def summarise(trials, set_name, arm, top_k):
    ranks = [t["after"][set_name][arm]["rank"] for t in trials]
    before = [t["rank_before"] for t in trials]
    n = len(trials)
    return {
        "n": n,
        "top5_rate": sum(r <= top_k for r in ranks) / n if n else None,
        "top1_rate": sum(r == 1 for r in ranks) / n if n else None,
        "median_rank_before": statistics.median(before) if n else None,
        "median_rank_after": statistics.median(ranks) if n else None,
    }


def main():
    cfg_path = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1
                else HERE / "config.yaml").resolve()
    cfg = yaml.safe_load(cfg_path.read_text())
    out_path = cfg_path.parent / (cfg_path.stem.replace("config", "results", 1) + ".json")
    dev = cfg["device"]
    t0 = time.time()

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(cfg["model"])
    hf_model = AutoModelForCausalLM.from_pretrained(
        cfg["model"], dtype=getattr(torch, cfg["model_dtype"])).to(dev).eval()
    lm = HFLensModel(hf_model, tok, force_bos=False)
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    sets = layer_sets(cfg)
    all_layers = sorted({l for ls in sets.values() for l in ls})
    missing = sorted(set(all_layers) - set(lens.source_layers))
    if missing:
        raise ValueError(f"layers {missing} have no fitted lens")
    log(f"loaded {type(hf_model).__name__} ({lm.n_layers} layers, d {lm.d_model}, "
        f"norm {type(lm._final_norm).__name__}), {lens}; {len(sets)} layer sets "
        f"in {time.time() - t0:.0f} s")
    lens_info = lens_description(cfg)
    log(f"lens: {lens_info}")
    rc = cfg["readout_check"]
    readout = {}
    for layer in rc["layers"]:
        c = readout_correlations(lm, lens, layer, n=rc["n"], seed=cfg["seed"], device=dev)
        readout[str(layer)] = {"min": min(c), "max": max(c), "pass": min(c) >= rc["min_corr"]}
        log(f"read-out check L{layer}: min correlation {min(c):.6f}")
    readout_pass = all(v["pass"] for v in readout.values())
    if not readout_pass:
        out_path.write_text(json.dumps({"config": cfg, "lens": lens_info, "readout_check": readout,
                                        "readout_pass": False,
                                        "stopped": "read-out check failed; no swap run"},
                                       indent=2) + "\n")
        log("read-out check failed; stopping")
        return

    @torch.no_grad()
    def next_logits(ids, vectors=None, start=0):
        x = torch.tensor([ids], device=dev)
        if vectors is None:
            return hf_model(input_ids=x).logits[0, -1].float()
        with swapping(lm.layers, vectors, start):
            return hf_model(input_ids=x).logits[0, -1].float()

    def single(word):
        t = tok(" " + word, add_special_tokens=False)["input_ids"]
        return t[0] if len(t) == 1 else None

    # 1. Baselines and which trials run.
    categories, trials = [], []
    for cat, words in cfg["categories"].items():
        ids = prompt_ids(tok, cfg["template"].format(category=cat),
                         cfg["chat_template"], cfg["prefill"], cfg.get("chat_kwargs"))
        logits = next_logits(ids)
        ans_id = int(logits.argmax())
        ans = tok.decode([ans_id])
        top5 = [tok.decode([int(i)]) for i in logits.topk(5).indices]
        entry = {"category": cat, "answer": ans, "answer_id": ans_id, "top5": top5,
                 "n_tokens": len(ids)}
        if not categories:
            log(f"first prompt: {tok.decode(ids)!r}")
        lowered = [w.lower() for w in words]
        if ans.strip().lower() not in lowered:
            entry["counted"] = False
            entry["reason"] = "answer is not a candidate"
            categories.append(entry)
            log(f"{cat}: answer {ans!r} not a candidate; top5 {top5}")
            continue
        swaps, notes = [], []
        for w in words:
            if w.lower() == ans.strip().lower():
                continue
            t = single(w)
            if t is None:
                notes.append(f"{w}: multi-token")
                continue
            if t == ans_id:
                notes.append(f"{w}: same token as the answer")
                continue
            r = rank_of(logits, t)
            if r < cfg["min_baseline_rank"]:
                notes.append(f"{w}: baseline rank {r}")
                continue
            swaps.append((w, t, r))
            if len(swaps) == cfg["n_swaps"]:
                break
        entry["skipped"] = notes
        if len(swaps) < cfg["n_swaps"]:
            entry["counted"] = False
            entry["reason"] = f"only {len(swaps)} eligible swap candidates"
            categories.append(entry)
            log(f"{cat}: answer {ans!r}; not counted ({entry['reason']}); {notes}")
            continue
        entry["counted"] = True
        entry["swaps"] = [w for w, _, _ in swaps]
        categories.append(entry)
        for w, t, r in swaps:
            trials.append({"category": cat, "answer": ans, "answer_id": ans_id,
                           "candidate": w, "candidate_id": t, "rank_before": r,
                           "ids": ids, "after": {}})
        log(f"{cat}: answer {ans!r}; swaps {[(w, r) for w, _, r in swaps]}; skipped {notes}")
    log(f"{sum(c['counted'] for c in categories)} categories counted, {len(trials)} trials")

    # 2. Lens and plain vectors of every token used.
    used = sorted({t["answer_id"] for t in trials} | {t["candidate_id"] for t in trials})
    row = {t: i for i, t in enumerate(used)}
    vec = {"lens": token_vectors(lm, lens, all_layers, used, device=dev, unit=cfg["vectors"]["unit"]),
           "plain": token_vectors(lm, None, all_layers, used, device=dev, unit=cfg["vectors"]["unit"])}
    if cfg["vectors"]["centre"]:
        raise NotImplementedError("centred swap vectors are not implemented")

    def random_pair(trial_index, layer, like):
        g = torch.Generator(device=dev).manual_seed(cfg["seed"] + 1000 * trial_index + layer)
        R = torch.randn(2, like.shape[1], generator=g, device=dev)
        return R / R.norm(dim=1, keepdim=True) * like.norm(dim=1, keepdim=True)

    # 3. The swaps.
    for i, tr in enumerate(trials):
        pair = [row[tr["answer_id"]], row[tr["candidate_id"]]]
        t1 = time.time()
        for sname, layers in sets.items():
            tr["after"][sname] = {}
            for arm in arms_for(cfg, sname):
                if arm == "random":
                    V = {l: random_pair(i, l, vec["lens"][l][pair]) for l in layers}
                else:
                    V = {l: vec[arm][l][pair] for l in layers}
                logits = next_logits(tr["ids"], V, start_for(cfg, sname))
                top = int(logits.argmax())
                tr["after"][sname][arm] = {"rank": rank_of(logits, tr["candidate_id"]),
                                           "top1": tok.decode([top])}
        first = next(iter(sets))
        m = tr["after"][first]
        log(f"[{i + 1}/{len(trials)}] {tr['category']}: {tr['answer']!r} -> {tr['candidate']} "
            f"rank {tr['rank_before']} -> {first}: "
            + ", ".join(f"{a} {v['rank']} ({v['top1']!r})" for a, v in m.items())
            + f" | {time.time() - t1:.0f} s")

    # 4. Summary and rules.
    k = cfg["pass_rules"]["top_k"]
    summary = {s: {arm: summarise(trials, s, arm, k) for arm in arms_for(cfg, s)} for s in sets}
    rules = None
    rule_set = cfg["pass_rules"]["rule_set"]
    if rule_set in summary:
        main_s = summary[rule_set]
        rules = {
            "S1": bool(trials) and main_s["lens"]["top5_rate"] >= cfg["pass_rules"]["s1_lens_min_rate"],
            "S2": bool(trials) and main_s["random"]["top5_rate"] <= cfg["pass_rules"]["s2_random_max_rate"],
        }
        rules["passed"] = rules["S1"] and rules["S2"]
        rules["rule_set"] = rule_set
    first_token = tok.decode([trials[0]["ids"][0]]) if trials else None
    for t in trials:
        t.pop("ids")
    results = {"config": cfg, "model_class": type(hf_model).__name__,
               "final_norm_class": type(lm._final_norm).__name__,
               "n_layers": lm.n_layers, "lens": lens_info, "readout_check": readout,
               "readout_pass": readout_pass,
               "layer_sets": sets,
               "set_start_position": {s: start_for(cfg, s) for s in sets},
               "first_token": first_token,
               "categories": categories,
               "n_trials": len(trials), "summary": summary, "rules": rules,
               "trials": trials, "seconds": round(time.time() - t0, 1)}
    out_path.write_text(json.dumps(results, indent=2) + "\n")
    for s, arms in summary.items():
        log(f"{s:>6}: " + " | ".join(
            f"{a} top5 {v['top5_rate']:.2f} top1 {v['top1_rate']:.2f} med {v['median_rank_after']}"
            for a, v in arms.items() if v["n"]))
    log(f"rules: {rules}; wrote {out_path.name} in {results['seconds']} s")


if __name__ == "__main__":
    main()
