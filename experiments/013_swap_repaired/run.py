"""The "think of a {category}" swap of experiments 005 and 007, rerun with the
clean exchange and the move beside the old exchange (``ejs.swap_clean``).

Trials are chosen exactly as in experiments 005 and 007 (same categories,
candidates, prompt, positions, rank measure and random-control seeds). Arms:

- ``old``:    the old exchange with the two words' lens vectors (as 005, 007)
- ``clean``:  the clean exchange with the same vectors
- ``move``:   the move from the answer's lens vector to the candidate's
- ``random``: the clean exchange with 2 random directions of the same norm,
              drawn per trial and layer exactly as the random arm of 005, 007

First check, before anything else runs: the trials must be those of the
reference results file, and the old exchange on the check set must give the
reference's top-5 count. If not, the runner writes what it has and stops.

Usage (from the repo root):
    python experiments/013_swap_repaired/run.py CONFIG

Writes ``results<suffix>.json`` next to ``config<suffix>.yaml``. If the
environment variable ``EJS_LENS_DIR`` is set, the lens file is read from
``$EJS_LENS_DIR/<lens_file>`` (and its sha256 checked against the config);
otherwise it is fetched from ``lens_repo`` at ``lens_revision``.
"""

from __future__ import annotations

import hashlib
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
from ejs.swap import token_vectors  # noqa: E402
from ejs.swap_clean import (clean_coords, clean_edits, editing, move_edits,  # noqa: E402
                            old_edits, recording, wilson)

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def rank_of(logits: torch.Tensor, t: int) -> int:
    """1-based rank of token ``t`` (ties counted in its favour), as 005 and 007."""
    return int((logits > logits[t]).sum()) + 1


def layer_sets(cfg) -> tuple[dict[str, list[int]], dict[str, list[str]], list[str]]:
    """Layer sets, the arms of each, and which sets are sweep windows."""
    sets, arms, windows = {}, {}, []
    for a, b in cfg["bands"]:
        sets[f"{a}-{b}"] = list(range(a, b + 1))
        arms[f"{a}-{b}"] = cfg["band_arms"]
    sw = cfg["sweep"]
    spans = [(s, s + sw["width"] - 1) for s in range(sw["first"], sw["last_start"] + 1, sw["step"])]
    spans += [tuple(w) for w in cfg.get("extra_windows", [])]
    for lo, hi in spans:
        name = f"{lo}-{hi}"
        if name in sets:
            raise ValueError(f"window {name} is also a band")
        sets[name] = list(range(lo, hi + 1))
        arms[name] = cfg["window_arms"]
        windows.append(name)
    return sets, arms, windows


def summarise(trials, set_name, arm, top_k):
    ranks = [t["after"][set_name][arm]["rank"] for t in trials]
    n = len(trials)
    k5 = sum(r <= top_k for r in ranks)
    k1 = sum(r == 1 for r in ranks)
    return {
        "n": n, "top5": k5, "top1": k1,
        "top5_rate": k5 / n if n else None, "top5_ci": wilson(k5, n),
        "top1_rate": k1 / n if n else None, "top1_ci": wilson(k1, n),
        "median_rank_before": statistics.median(t["rank_before"] for t in trials) if n else None,
        "median_rank_after": statistics.median(ranks) if n else None,
    }


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


def readings(cfg, summary, windows):
    r = cfg["readings"]
    rate = lambda s, a: summary[s][a]["top5_rate"]  # noqa: E731
    out = {}
    p = r["P"]
    pairs = []
    for a, b in p["pairs"]:
        d = rate(a, p["arm"]) - rate(b, p["arm"])
        pairs.append({"sets": [a, b], "rates": [rate(a, p["arm"]), rate(b, p["arm"])],
                      "difference": d, "met": abs(d) >= p["min_diff"] - 1e-12})
    out["P"] = {"pairs": pairs, "met": all(x["met"] for x in pairs),
                "requirement": f"|difference| >= {p['min_diff']} in every pair ({p['arm']})"}
    for key, kind in (("S1", "min"), ("S2", "max"), ("M1", "min")):
        q = r[key]
        v = rate(q["set"], q["arm"])
        met = v >= q["min_rate"] if kind == "min" else v <= q["max_rate"]
        out[key] = {"set": q["set"], "arm": q["arm"], "value": v, "met": bool(met),
                    "requirement": (f">= {q['min_rate']}" if kind == "min" else f"<= {q['max_rate']}")}
    q = r["M2"]
    early = {w: rate(w, q["arm"]) for w in windows if int(w.split("-")[1]) <= q["windows_ending_at_most"]}
    best = max(early, key=early.get)
    out["M2"] = {"arm": q["arm"], "windows": early, "best_window": best, "value": early[best],
                 "met": early[best] >= q["min_rate"],
                 "requirement": f"some window ending at or before {q['windows_ending_at_most']} >= {q['min_rate']}"}
    return out


def main():
    cfg_path = pathlib.Path(sys.argv[1]).resolve()
    cfg = yaml.safe_load(cfg_path.read_text())
    out_path = cfg_path.parent / (cfg_path.stem.replace("config", "results", 1) + ".json")
    dev = cfg["device"]

    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    lens_dir = os.environ.get("EJS_LENS_DIR")
    lens_info = {"repo": cfg["lens_repo"], "file": cfg["lens_file"], "revision": cfg.get("lens_revision")}
    if lens_dir:
        path = os.path.join(lens_dir, cfg["lens_file"])
        digest = sha256(path)
        lens_info["sha256"] = digest
        if cfg.get("lens_sha256") and digest != cfg["lens_sha256"]:
            raise ValueError(f"lens sha256 {digest} is not the config's {cfg['lens_sha256']}")
        lens = JacobianLens.from_pretrained(lens_dir, filename=cfg["lens_file"])
    else:
        lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"],
                                            revision=cfg.get("lens_revision"))
    # EJS_MODEL_DIR: a local folder holding the model's files (downloaded at the
    # config's model_revision), used instead of the Hub cache.
    model_dir = os.environ.get("EJS_MODEL_DIR")
    model_src = model_dir or cfg["model"]
    model_info = {"name": cfg["model"], "revision": cfg.get("model_revision"),
                  "source": "local folder (EJS_MODEL_DIR)" if model_dir else "hub cache"}
    tok = AutoTokenizer.from_pretrained(model_src)
    hf_model = AutoModelForCausalLM.from_pretrained(
        model_src, dtype=getattr(torch, cfg["model_dtype"])).to(dev).eval()
    lm = HFLensModel(hf_model, tok, force_bos=False)
    sets, set_arms, windows = layer_sets(cfg)
    all_layers = sorted({l for ls in sets.values() for l in ls})
    missing = sorted(set(all_layers) - set(lens.source_layers))
    if missing:
        raise ValueError(f"layers {missing} have no fitted lens")
    log(f"loaded {type(hf_model).__name__} ({lm.n_layers} layers, d {lm.d_model}), {lens}; "
        f"lens {lens_info}; {len(sets)} layer sets")
    readout = {}
    for layer in cfg.get("readout_check_layers", []):
        c = readout_correlations(lm, lens, layer, n=5, seed=cfg["seed"], device=dev)
        readout[str(layer)] = {"min": min(c), "max": max(c)}
        log(f"read-out check L{layer}: min correlation {min(c):.5f} (no rule)")
    start = {"all": 0, "all_but_first": 1}[cfg["positions"]]

    @torch.no_grad()
    def next_logits(ids, edits=None):
        x = torch.tensor([ids], device=dev)
        if edits is None:
            return hf_model(input_ids=x).logits[0, -1].float()
        with editing(lm.layers, edits, start):
            return hf_model(input_ids=x).logits[0, -1].float()

    def single(word):
        t = tok(" " + word, add_special_tokens=False)["input_ids"]
        return t[0] if len(t) == 1 else None

    # 1. Baselines (one unedited pass per prompt, recording every block output
    #    the edits touch) and which trials run: as experiments 005 and 007.
    categories, trials, clean_h = [], [], {}
    for cat, words in cfg["categories"].items():
        ids = prompt_ids(tok, cfg["template"].format(category=cat),
                         cfg["chat_template"], cfg["prefill"], cfg.get("chat_kwargs"))
        with torch.no_grad(), recording(lm.layers, all_layers) as h0:
            logits = hf_model(input_ids=torch.tensor([ids], device=dev)).logits[0, -1].float()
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
        clean_h[cat] = dict(h0)
        for w, t, r in swaps:
            trials.append({"category": cat, "answer": ans, "answer_id": ans_id,
                           "candidate": w, "candidate_id": t, "rank_before": r,
                           "ids": ids, "after": {}})
        log(f"{cat}: answer {ans!r}; swaps {[(w, r) for w, _, r in swaps]}; skipped {notes}")
    log(f"{sum(c['counted'] for c in categories)} categories counted, {len(trials)} trials")

    # 2. Lens vectors of every token used, and the random pairs of 005 and 007.
    used = sorted({t["answer_id"] for t in trials} | {t["candidate_id"] for t in trials})
    row = {t: i for i, t in enumerate(used)}
    if cfg["vectors"]["centre"]:
        raise NotImplementedError("centred swap vectors are not implemented")
    lensvec = token_vectors(lm, lens, all_layers, used, device=dev, unit=cfg["vectors"]["unit"])

    def random_pair(trial_index, layer, like):
        g = torch.Generator(device=dev).manual_seed(cfg["seed"] + 1000 * trial_index + layer)
        R = torch.randn(2, like.shape[1], generator=g, device=dev)
        return R / R.norm(dim=1, keepdim=True) * like.norm(dim=1, keepdim=True)

    def edits_for(i, tr, arm, layers):
        pair = [row[tr["answer_id"]], row[tr["candidate_id"]]]
        if arm == "random":
            V = {l: random_pair(i, l, lensvec[l][pair]) for l in layers}
        else:
            V = {l: lensvec[l][pair] for l in layers}
        if arm == "old":
            return old_edits(V)
        if arm == "move":
            return move_edits(V)
        h0 = clean_h[tr["category"]]
        return clean_edits(V, clean_coords(V, h0, start))

    def run_arm(i, tr, sname, arm):
        logits = next_logits(tr["ids"], edits_for(i, tr, arm, sets[sname]))
        top = int(logits.argmax())
        tr["after"].setdefault(sname, {})[arm] = {"rank": rank_of(logits, tr["candidate_id"]),
                                                   "top1": tok.decode([top])}

    def write(extra):
        trials_out = [{k: v for k, v in t.items() if k != "ids"} for t in trials]
        results = {"config": cfg, "model": model_info, "model_class": type(hf_model).__name__,
                   "n_layers": lm.n_layers, "lens": lens_info, "readout_check": readout,
                   "layer_sets": sets, "set_arms": set_arms, "start_position": start,
                   "first_token": tok.decode([trials[0]["ids"][0]]) if trials else None,
                   "categories": categories, "n_trials": len(trials), **extra,
                   "trials": trials_out, "seconds": round(time.time() - T0, 1)}
        out_path.write_text(json.dumps(results, indent=2) + "\n")

    # 3. First check: same trials as the reference, and the old exchange on the
    #    check set reproduces the reference's top-5 count.
    ck = cfg["check"]
    ref = json.loads((REPO / ck["reference"]).read_text())
    key = lambda t: (t["category"], t["answer"], t["candidate"], t["rank_before"])  # noqa: E731
    same_trials = [key(t) for t in trials] == [key(t) for t in ref["trials"]]
    k = cfg["readings"]["top_k"]
    for i, tr in enumerate(trials):
        run_arm(i, tr, ck["set"], ck["arm"])
    got = [tr["after"][ck["set"]][ck["arm"]]["rank"] for tr in trials]
    want = [t["after"][ck["reference_set"]][ck["reference_arm"]]["rank"] for t in ref["trials"]]
    check = {"reference": ck["reference"], "same_trials": same_trials,
             "n_trials": len(trials), "reference_n_trials": len(ref["trials"]),
             "top5": sum(r <= k for r in got), "reference_top5": sum(r <= k for r in want),
             "ranks_identical": got == want,
             "n_ranks_identical": sum(a == b for a, b in zip(got, want))}
    check["passed"] = bool(same_trials and check["top5"] == check["reference_top5"])
    log(f"first check: {check}")
    if not check["passed"]:
        write({"check": check})
        log("first check failed; stopping")
        sys.exit(1)

    # 4. Every other set and arm.
    for i, tr in enumerate(trials):
        t1 = time.time()
        for sname in sets:
            for arm in set_arms[sname]:
                if sname == ck["set"] and arm == ck["arm"]:
                    continue
                run_arm(i, tr, sname, arm)
        m = tr["after"][ck["set"]]
        log(f"[{i + 1}/{len(trials)}] {tr['category']}: {tr['answer']!r} -> {tr['candidate']} "
            f"rank {tr['rank_before']} -> {ck['set']}: "
            + ", ".join(f"{a} {v['rank']} ({v['top1']!r})" for a, v in m.items())
            + f" | {time.time() - t1:.0f} s")

    # 5. Summary and readings (reported as values; nothing stops on them).
    summary = {s: {arm: summarise(trials, s, arm, k) for arm in set_arms[s]} for s in sets}
    read = readings(cfg, summary, windows)
    write({"check": check, "summary": summary, "readings": read, "windows": windows})
    for s, arms in summary.items():
        log(f"{s:>6}: " + " | ".join(f"{a} top5 {v['top5_rate']:.2f} top1 {v['top1_rate']:.2f}"
                                     for a, v in arms.items()))
    log(f"readings: " + "; ".join(f"{key} {'met' if v['met'] else 'not met'}" for key, v in read.items()))
    log(f"wrote {out_path.name}")


if __name__ == "__main__":
    main()
