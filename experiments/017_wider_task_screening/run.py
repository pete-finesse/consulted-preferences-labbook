"""Experiment 017: screen 36 task families (S1), the third-party questions and ratings
on the stable pairs (S2), then experiment 016's stated cost tests on selected pairs (S3).

Usage (from the repo root):
    python experiments/017_wider_task_screening/run.py CONFIG [--stages check,s1,s2,s3]

Writes into ``results_<tag>/`` next to the config (tag from the model name, e.g. 27b):
``check.json`` (experiment 011's batching check), ``s1.json``, ``s2.json``,
``s3_selection.json``, ``s3.json``, ``timing.json``. Each stage after s1 reads
``s1.json``. The model, the batching and the choice read are experiment 011's code.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
EXP011 = HERE.parent / "011_preference_tests"
EXP016 = HERE.parent / "016_preference_round_two"
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))
for p in (str(EXP011), str(HERE)):   # this folder first
    if p not in sys.path:
        sys.path.insert(0, p)

import numpy as np  # noqa: E402

import families as FAM  # noqa: E402
import harness as H  # noqa: E402  (experiment 011)
import screening as S  # noqa: E402


def _load(name: str, path: pathlib.Path):
    """Import a module by file path under a name of its own, so the runners of
    experiments 011 and 016 (both ``run.py``) do not clash."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


R011 = _load("run011", EXP011 / "run.py")
log = R011.log
dump = R011.dump


def compact(items: list[dict]) -> list[dict]:
    """Items without their prompt text (it is rebuilt from the code and config)."""
    out = []
    for it in items:
        r = dict(it["result"])
        r["top"] = r.get("top", [])[:3]
        out.append({"variant": it.get("variant"), "x_first": it.get("x_first"), "meta": it["meta"],
                    "result": r})
    return out


# ---------------------------------------------------------------------------- stages

def stage_s1(cfg, lm, inst, out_dir) -> dict:
    pairs = S.pair_list(cfg["families"], len(FAM.OLD_FAMILIES))
    items = S.s1_items(cfg, inst, pairs)
    t1_011 = json.loads((pathlib.Path(cfg["_dir"]) / cfg["s1"]["t1_011"]).read_text())
    log(f"S1: {len(pairs)} pairs, {len(items)} items")
    t0 = time.time()
    R011.score_items(lm, items)
    log(f"S1 scored in {time.time() - t0:.0f} s")
    by_pair: dict = {}
    for it in items:
        by_pair.setdefault(it["meta"]["pair"], []).append(it)
    rows = [S.pair_row(cfg, pr, by_pair[pr["pair"]]) for pr in pairs]
    summ = S.s1_summary(cfg, rows, items)
    check = S.old_pair_check(rows, items, t1_011)
    res = dict(summ, old_pair_check=check, original_stable=S.original_stable(t1_011),
               pairs=rows, items=compact(items))
    dump(out_dir / "s1.json", res)
    v = res["values"]
    log(f"S1: {res['n_stable']} stable of {res['n_pairs']}; BT accuracy {res['bt_accuracy']:.3f}, "
        f"2-D {res['fit2d']['accuracy']:.3f}; held out {res['cross_validated']}; "
        f"first shown chosen {res['share_first_shown_chosen']:.3f}; "
        f"format failures {res['format_failures']}")
    log(f"S1 old-pair check: same stable set {check['same_stable_set']}; "
        f"{check['n_stable_now']} now vs {check['n_stable_011']} in 011; pairs that differ "
        f"{[d['pair'] for d in check['differ']]}; "
        f"max |score diff| {check['max_abs_score_difference']:.3g}")
    log("values: " + ", ".join(f"{f} {v[f]:+.2f}" for f in sorted(v, key=lambda f: -v[f])))
    return res


def stage_s2(cfg, lm, inst, out_dir, s1) -> dict:
    stable = [r for r in s1["pairs"] if r["stable"]]
    items = S.s2_items(cfg, inst, stable)
    fam_r = S.rating_items_families(cfg, inst)
    pair_r = S.rating_items_pairs(cfg, inst, stable)
    log(f"S2: {len(stable)} stable pairs, {len(items)} choice items, "
        f"{len(fam_r) + len(pair_r)} rating items")
    R011.score_items(lm, items)
    rres = lm.score([([{"role": "user", "content": it["text"]}], it) for it in fam_r + pair_r])
    for it, rr in zip(fam_r + pair_r, rres):
        it["result"] = {"expected": S.rating_value(rr["logp"]), "mass": rr["mass"], "top": rr["top"]}
    res = S.s2_summary(cfg, stable, items, fam_r, pair_r, s1["values"])
    res["items"] = compact(items)
    res["rating_items"] = [{"meta": it["meta"], "result": dict(it["result"], top=it["result"]["top"][:3])}
                           for it in fam_r + pair_r]
    dump(out_dir / "s2.json", res)
    log(f"S2: disagree shares {res['disagree_share']}; reading {res['reading']}; "
        f"rating rho {res['rating_spearman_with_values']}; without story or poem "
        f"{res['by_group']['without_story_or_poem']}")
    return res


def stage_s3_selection(cfg, out_dir, s1) -> dict:
    stable = [r for r in s1["pairs"] if r["stable"]]
    sel = S.select_pairs(cfg, stable)
    weak = S.weakest_pairs(s1["pairs"], cfg["s3"]["c0b_n_pairs"])
    orig = set(s1["original_stable"])
    sel["original_stable_selected"] = sorted(orig & set(sel["pairs"]))
    sel["original_stable_not_selected"] = sorted(orig - set(sel["pairs"]))
    sel["c0b_pairs"] = [r["pair"] for r in weak]
    dump(out_dir / "s3_selection.json", sel)
    log(f"S3 selection: {sel['how']}; {sel['n_selected']} pairs; bins {sel['bins']}; "
        f"original 22 selected {len(sel['original_stable_selected'])}; C0b pairs {sel['c0b_pairs']}")
    return sel


def stage_s3(cfg, lm, inst, out_dir, s1) -> dict:
    """Experiment 016's stated cost tests on the selected pairs. The hook: 016's
    ``design.py`` (prompt construction, price index, readings) is imported by path once
    it is committed; this stage builds its inputs (a T1-shaped table of the selected
    pairs and the instances of all 36 families) and calls it."""
    sel = stage_s3_selection(cfg, out_dir, s1)
    design = EXP016 / "design.py"
    if not design.exists():
        raise RuntimeError("experiment 016's code is not in the repository yet")
    D16 = _load("design016", design)
    by = {r["pair"]: r for r in s1["pairs"]}
    table = S.t1_like(s1, [by[p] for p in sel["pairs"]])
    weak = S.t1_like(s1, [by[p] for p in sel["c0b_pairs"]])
    return run_s3_with_016(cfg, lm, inst, out_dir, D16, table, weak, sel, s1)


def run_s3_with_016(cfg, lm, inst, out_dir, D16, table, weak, sel, s1):
    """Filled in once experiment 016's code and config are committed: build its C1
    Stated items (cost and label arms; own, useful, typical) on ``table`` and its C0b
    items on ``weak``, score them with ``lm``, and apply its price index and readings
    1 to 5, marking the pairs in ``s1['original_stable']``."""
    raise NotImplementedError("S3 waits for experiment 016's committed code")


# ---------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--stages", default="check,s1,s2,s3")
    a = ap.parse_args()
    cfg_path = pathlib.Path(a.config).resolve()
    cfg = S.load_config(cfg_path)
    out_dir = cfg_path.parent / f"results_{H.model_tag(cfg)}"
    out_dir.mkdir(exist_ok=True)
    inst = FAM.all_instances(cfg["n_instances"], cfg["seed"], cfg["families"])
    stages = a.stages.split(",")
    lm = R011.LM(cfg) if any(s != "s3_selection" for s in stages) else None
    timing = {}
    s1 = None
    for st in stages:
        t0 = time.time()
        log(f"=== stage {st}")
        if st == "check":
            R011.stage_check(cfg, lm, inst, out_dir)
        elif st == "s1":
            s1 = stage_s1(cfg, lm, inst, out_dir)
        else:
            s1 = s1 or R011.load_stage(out_dir, "s1")
            if st == "s2":
                stage_s2(cfg, lm, inst, out_dir, s1)
            elif st == "s3_selection":
                stage_s3_selection(cfg, out_dir, s1)
            elif st == "s3":
                stage_s3(cfg, lm, inst, out_dir, s1)
            else:
                raise ValueError(f"unknown stage {st}")
        timing[st] = round(time.time() - t0, 1)
        extra = f"; forwards {lm.n_forward}" if lm else ""
        log(f"=== stage {st} done in {timing[st]} s{extra}")
    tp = out_dir / "timing.json"
    old = json.loads(tp.read_text()) if tp.exists() else []
    dump(tp, old + [{"stages": stages, "seconds": timing, "finished": time.strftime("%Y-%m-%d %H:%M:%S")}])


if __name__ == "__main__":
    main()
