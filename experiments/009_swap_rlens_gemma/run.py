"""The "think of a {category}" swap (experiment 005) with several lenses on the same
trials: the standard lens, and a published R-lens with its matched J-lens.

Usage (from the repo root):
    python experiments/009_swap_rlens_gemma/run.py [config.yaml]

Order: read-out check of each new lens (stop if any layer fails), trials rebuilt and
compared with experiment 005's (stop on any difference), the swaps, the rules.
Writes ``results.json`` next to the config.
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
from ejs.lens_files import load_lens  # noqa: E402
from ejs.readout import readout_correlations  # noqa: E402
from ejs.swap import swapping, token_vectors  # noqa: E402

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def rank_of(logits: torch.Tensor, t: int) -> int:
    """1-based rank of token ``t`` (ties counted in its favour)."""
    return int((logits > logits[t]).sum()) + 1


def layer_sets(cfg) -> dict[str, list[int]]:
    a, b = cfg["main_layers"]
    sets = {}
    for n in cfg.get("main_every", []):
        sets[f"main_every{n}"] = list(range(a, b + 1, n))
    sets["main"] = list(range(a, b + 1))
    sw = cfg["sweep"]
    for s in range(sw["first"], sw["last_start"] + 1, sw["step"]):
        sets[f"{s}-{s + sw['width'] - 1}"] = list(range(s, s + sw["width"]))
    return sets


def summarise(trials, set_name, arm, top_k):
    ranks = [t["after"][set_name][arm]["rank"] for t in trials]
    before = [t["rank_before"] for t in trials]
    n = len(trials)
    return {"n": n,
            "top5_rate": sum(r <= top_k for r in ranks) / n,
            "top1_rate": sum(r == 1 for r in ranks) / n,
            "median_rank_before": statistics.median(before),
            "median_rank_after": statistics.median(ranks)}


def write(path, results):
    results["seconds"] = round(time.time() - T0, 1)
    path.write_text(json.dumps(results, indent=2) + "\n")
    log(f"wrote {path.name}")


def main():
    cfg_path = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1
                else HERE / "config.yaml").resolve()
    cfg = yaml.safe_load(cfg_path.read_text())
    out_path = cfg_path.parent / "results.json"
    dev = cfg["device"]

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(cfg["model"])
    hf_model = AutoModelForCausalLM.from_pretrained(
        cfg["model"], dtype=getattr(torch, cfg["model_dtype"])).eval()   # on the CPU first
    lm = HFLensModel(hf_model, tok, force_bos=False)

    lenses, lens_info = {}, {}
    for name, lc in cfg["lenses"].items():
        if lc["loader"] == "jlens":
            lens = JacobianLens.from_pretrained(lc["repo"], filename=lc["file"])
            info = {"repo": lc["repo"], "filename": lc["file"], "n_prompts": lens.n_prompts,
                    "target_layer": lm.n_layers - 1, "anchor_dropped": False,
                    "note": "target layer not stored in the file; the last block, by jlens's convention"}
        else:
            lens, info = load_lens(lc["repo"], lc["file"], lc.get("revision"))
        info["source_layers"] = [lens.source_layers[0], lens.source_layers[-1],
                                 len(lens.source_layers)]
        lenses[name], lens_info[name] = lens, info
        log(f"{name}: {lens}; target layer {info['target_layer']}; "
            f"anchor dropped {info['anchor_dropped']}")
    sets = layer_sets(cfg)
    all_layers = sorted({l for ls in sets.values() for l in ls})
    for name, lens in lenses.items():
        missing = sorted(set(all_layers) - set(lens.source_layers))
        if missing:
            raise ValueError(f"{name}: layers {missing} have no fitted lens")
    results = {"config": cfg, "model_class": type(hf_model).__name__,
               "n_layers": lm.n_layers, "lenses": lens_info, "layer_sets": sets,
               "readout_check": {}}

    # 1. Read-out check of each new lens, before anything else (model weights on the CPU,
    #    dictionary on the GPU).
    rc, ok = cfg["readout"], True
    for name in rc["lenses"]:
        entry = {}
        for layer in rc["layers"]:
            c = readout_correlations(lm, lenses[name], layer, n=rc["n"], seed=cfg["seed"],
                                     device=dev)
            entry[str(layer)] = {"min": min(c), "max": max(c)}
            ok &= min(c) >= rc["min_corr"]
            if dev == "cuda":
                torch.cuda.empty_cache()
        entry["min_over_layers"] = min(v["min"] for v in entry.values())
        entry["pass"] = entry["min_over_layers"] >= rc["min_corr"]
        results["readout_check"][name] = entry
        log(f"read-out check {name}: min correlation over layers "
            f"{entry['min_over_layers']:.6f}, pass {entry['pass']}")
    if not ok:
        results["stopped"] = "read-out check failed; no swap run"
        write(out_path, results)
        return

    hf_model.to(dev)

    @torch.no_grad()
    def next_logits(ids, vectors=None):
        x = torch.tensor([ids], device=dev)
        if vectors is None:
            return hf_model(input_ids=x).logits[0, -1].float()
        with swapping(lm.layers, vectors, 0):
            return hf_model(input_ids=x).logits[0, -1].float()

    def single(word):
        t = tok(" " + word, add_special_tokens=False)["input_ids"]
        return t[0] if len(t) == 1 else None

    # 2. Baselines and which trials run (experiment 005's rule), then the comparison.
    categories, trials = [], []
    for cat, words in cfg["categories"].items():
        ids = prompt_ids(tok, cfg["template"].format(category=cat), cfg["chat_template"],
                         cfg["prefill"])
        logits = next_logits(ids)
        ans_id = int(logits.argmax())
        ans = tok.decode([ans_id])
        entry = {"category": cat, "answer": ans, "answer_id": ans_id,
                 "top5": [tok.decode([int(i)]) for i in logits.topk(5).indices]}
        if ans.strip().lower() not in [w.lower() for w in words]:
            entry.update(counted=False, reason="answer is not a candidate")
            categories.append(entry)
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
            entry.update(counted=False, reason=f"only {len(swaps)} eligible swap candidates")
            categories.append(entry)
            continue
        entry.update(counted=True, swaps=[w for w, _, _ in swaps])
        categories.append(entry)
        for w, t, r in swaps:
            trials.append({"category": cat, "answer": ans, "answer_id": ans_id,
                           "candidate": w, "candidate_id": t, "rank_before": r,
                           "ids": ids, "after": {}})
    key = lambda t: (t["category"], t["candidate"], t["rank_before"])  # noqa: E731
    if cfg["same_trials_as"] is None:          # code checks on another model only
        same = None
    else:
        ref = json.loads((REPO / cfg["same_trials_as"]).read_text())["trials"]
        same = [key(t) for t in trials] == [key(t) for t in ref]
    results["categories"] = categories
    results["trials_match_reference"] = same
    log(f"{len(trials)} trials; same as experiment 005: {same}")
    if same is False or not trials:
        results["stopped"] = "trials differ from experiment 005; no swap run"
        write(out_path, results)
        return

    # 3. Lens vectors of every token used, per lens; then the lenses are freed.
    used = sorted({t["answer_id"] for t in trials} | {t["candidate_id"] for t in trials})
    row = {t: i for i, t in enumerate(used)}
    vec = {name: token_vectors(lm, lens, all_layers, used, device=dev,
                               unit=cfg["vectors"]["unit"])
           for name, lens in lenses.items()}
    if cfg["vectors"]["centre"]:
        raise NotImplementedError("centred swap vectors are not implemented")
    del lenses

    def random_pair(trial_index, layer, like):
        g = torch.Generator(device=dev).manual_seed(cfg["seed"] + 1000 * trial_index + layer)
        R = torch.randn(2, like.shape[1], generator=g, device=dev)
        return R / R.norm(dim=1, keepdim=True) * like.norm(dim=1, keepdim=True)

    # 4. The swaps.
    lens_arms = [a for a in cfg["arms"] if a != "random"]
    for i, tr in enumerate(trials):
        pair = [row[tr["answer_id"]], row[tr["candidate_id"]]]
        t1 = time.time()
        for sname, layers in sets.items():
            tr["after"][sname] = {}
            for arm in cfg["arms"]:
                if arm == "random":
                    V = {l: random_pair(i, l, vec["standard"][l][pair]) for l in layers}
                else:
                    V = {l: vec[arm][l][pair] for l in layers}
                logits = next_logits(tr["ids"], V)
                tr["after"][sname][arm] = {"rank": rank_of(logits, tr["candidate_id"]),
                                           "top1": tok.decode([int(logits.argmax())])}
        m = tr["after"]["main_every4"]
        log(f"[{i + 1}/{len(trials)}] {tr['category']}: {tr['answer']!r} -> {tr['candidate']} "
            f"rank {tr['rank_before']} -> every4: "
            + ", ".join(f"{a} {v['rank']}" for a, v in m.items())
            + f" | {time.time() - t1:.0f} s")

    # 5. Summary and rules, per lens, on the rule set.
    pr = cfg["pass_rules"]
    k = pr["top_k"]
    summary = {s: {arm: summarise(trials, s, arm, k) for arm in cfg["arms"]} for s in sets}
    rs = summary[pr["set"]]
    s2 = rs["random"]["top5_rate"] <= pr["s2_random_max_rate"]
    rules = {}
    for arm in lens_arms:
        s1 = rs[arm]["top5_rate"] >= pr["s1_lens_min_rate"]
        rules[arm] = {"S1": s1, "S2": s2, "passed": s1 and s2}
    for t in trials:
        t.pop("ids")
    results.update({"n_trials": len(trials), "summary": summary, "rules": rules,
                    "trials": trials})
    write(out_path, results)
    for s, arms in summary.items():
        log(f"{s:>12}: " + " | ".join(
            f"{a} {v['top5_rate']:.2f}/{v['top1_rate']:.2f} med {v['median_rank_after']}"
            for a, v in arms.items()))
    log(f"rules: {rules}")


if __name__ == "__main__":
    main()
