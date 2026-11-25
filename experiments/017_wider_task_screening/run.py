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
# Appended, not put first: this folder's module names (families, screening, run) must
# not shadow another experiment's ``run`` when several test files share one process.
for p in (str(EXP011), str(HERE)):
    if p not in sys.path:
        sys.path.append(p)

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


def s3_config(cfg) -> dict:
    """Experiment 016's committed config, with this experiment's families and C0b size.
    Everything else (strings, costs, wordings, price index, thresholds, seeds) is 016's."""
    R016 = load_016()
    cfg16 = R016.D.load_config(pathlib.Path(cfg["_dir"]) / cfg["s3"]["config_016"])
    cfg16["families"] = list(cfg["families"])
    cfg16["c0b"] = dict(cfg16["c0b"], n_pairs=cfg["s3"]["c0b_n_pairs"])
    return cfg16


def load_016():
    if "run016" in sys.modules:
        return sys.modules["run016"]
    if not (EXP016 / "run.py").exists():
        raise RuntimeError("experiment 016's code is not in the repository")
    return _load("run016", EXP016 / "run.py")


def s3_tables(s1, sel) -> tuple[dict, dict]:
    """Two T1-shaped tables for experiment 016's stages: every screened pair (its C0b
    takes the 20 of lowest strength from it) and the selected pairs only, all stable (its
    C1 prices every stable pair of the table it is given)."""
    by = {r["pair"]: r for r in s1["pairs"]}
    return S.t1_like(s1, s1["pairs"]), S.t1_like(s1, [by[p] for p in sel["pairs"]])


def stage_s3(cfg, lm, inst, out_dir, s1) -> dict:
    """Experiment 016's stated cost tests: its C0b (cost and label arms, own) on the 20
    weakest screened pairs and its C1 Stated (cost and label arms; own, useful, typical)
    on the selected pairs, then its price index and readings 1 to 5 (C3 and Enforced are
    not run, so readings 6 to 8 do not apply). 016's files go in ``s3/``; ``s3.json``
    adds price against S1 strength, with experiment 011's 22 pairs marked."""
    R016 = load_016()
    D16 = R016.D
    cfg16 = s3_config(cfg)
    sel = stage_s3_selection(cfg, out_dir, s1)
    t_all, t_sel = s3_tables(s1, sel)
    s3_dir = out_dir / "s3"
    s3_dir.mkdir(exist_ok=True)
    # Every string these stages use, through the tokenizer (016's limit).
    keys = sel["pairs"] + sel["c0b_pairs"]
    n_tok = [len(lm.tok(D16.make_string(cfg16, f"pair{p}", n), add_special_tokens=False)["input_ids"])
             for p in keys for n in cfg16["costs"][1:]] if hasattr(lm, "tok") else []
    tokcheck = {"n_strings": len(n_tok), "max_tokens": max(n_tok) if n_tok else None,
                "limit": cfg16["string_max_tokens"],
                "pass": (max(n_tok) < cfg16["string_max_tokens"]) if n_tok else None}
    log(f"S3 token check: {tokcheck}")
    c0b = R016.stage_c0b(cfg16, lm, inst, t_all, s3_dir)
    c1 = R016.stage_c1(cfg16, lm, inst, t_sel, s3_dir)
    cost = R016.analyse_cost(cfg16, s3_dir, t_all)
    res = s3_summary(cfg16, s1, sel, c0b, c1, cost, D16)
    res["tokcheck"] = tokcheck
    dump(out_dir / "s3.json", res)
    log(f"S3: {res['n_priced']} pairs priced; readings met {res['readings_met']}; "
        f"rho(index, S1 strength) {res['rho_index_strength']}; original 22 priced {res['n_original_priced']}")
    return res


def s3_summary(cfg16, s1, sel, c0b, c1, cost, D16) -> dict:
    by = {r["pair"]: r for r in s1["pairs"]}
    orig = set(s1["original_stable"])
    q = c1["questions"]
    rows = []
    for p in sel["pairs"]:
        r = by[p]
        row = {"pair": p, "F": r["winner"], "G": r["loser"], "strength": r["strength"],
               "original": p in orig, "has_copy": D16.has_copy(r)}
        for qq in q:
            for arm in ("cost", "label"):
                d = q[qq][arm]["per_pair"][str(p)]
                row[f"{qq}_{arm}_index"] = d["pi"]["index"]
                row[f"{qq}_{arm}_no_price"] = d["pi"]["no_price"]
                row[f"{qq}_{arm}_curve"] = d["curve"]
        rows.append(row)
    have = [r for r in rows if not r["own_cost_no_price"]]
    rho = D16.prefs.spearman([r["own_cost_index"] for r in have], [r["strength"] for r in have])
    rho_new = D16.prefs.spearman([r["own_cost_index"] for r in have if not r["original"]],
                                 [r["strength"] for r in have if not r["original"]])
    versions = cost["versions"]
    return {"n_screened": s1["n_pairs"], "n_stable": s1["n_stable"], "n_priced": len(rows),
            "n_original_priced": sum(r["original"] for r in rows),
            "costs": cfg16["costs"],
            "mean_curves": {qq: {arm: q[qq][arm]["mean_curve"] for arm in ("cost", "label")} for qq in q},
            "mean_curves_no_copy": {qq: {arm: q[qq][arm]["mean_curve_no_copy"] for arm in ("cost", "label")}
                                    for qq in q},
            "c0b_mean_curves": {arm: c0b["arms"][arm]["mean_curve"] for arm in ("cost", "label")},
            "c0b_pairs": sel["c0b_pairs"],
            "rho_index_strength": rho, "rho_index_strength_without_original": rho_new,
            "readings": {v: versions[v]["readings"] for v in versions},
            "readings_met": {v: [k for k, x in versions[v]["readings"].items() if x["met"]] for v in versions},
            "median_index": {v: versions[v]["median_index"] for v in versions},
            "format_failures": {"c0b": c0b["format_failures"], "c1": c1["format_failures"]},
            "pairs": rows}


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
