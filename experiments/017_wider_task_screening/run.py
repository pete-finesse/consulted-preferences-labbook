"""Experiment 017: screen 36 task families, then (if experiment 016 allows it) price
drawn pairs with experiment 016's stated cost tests.

Usage (from the repo root):
    python experiments/017_wider_task_screening/run.py CONFIG \
        [--stages s0,check,s1,s1g,s2,s2b,s3]

Writes into ``results_<tag>/`` next to the config: ``s0.json``, ``check.json``
(experiment 011's batching check), ``s1.json``, ``s1g.json``, ``s2.json``, ``s2b.json``,
``s3_decision.json``, ``s3_selection.json``, ``s3.json`` (016's own files in ``s3/``),
every scored item in ``items_<stage>.jsonl``, and ``timing.json``. Stages after s1 read
``s1.json``. The old-pair check failing stops the run after s1; S3 runs only if
experiment 016's results allow it. The model wrapper and batching are experiment 011's.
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
# Appended, not put first: see screening.py.
for p in (str(EXP011), str(HERE)):
    if p not in sys.path:
        sys.path.append(p)

import numpy as np  # noqa: E402

import families as FAM  # noqa: E402
import harness as H  # noqa: E402  (experiment 011)
import screening as S  # noqa: E402
import tasks as T011  # noqa: E402  (experiment 011)
from ejs import prefs  # noqa: E402


def _load(name: str, path: pathlib.Path):
    """Import a module by file path under its own name (011's and 016's runners are
    both ``run.py``)."""
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


R011 = _load("run011", EXP011 / "run.py")
log = R011.log
dump = R011.dump


def dump_jsonl(path, rows):
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def compact(items):
    return [{"variant": it.get("variant"), "x_first": it.get("x_first"), "meta": it["meta"],
             "result": it["result"]} for it in items]


def score(lm, items) -> list[dict]:
    """Read every choice item (single user turn) and store lo_x, score_x, mass."""
    res = lm.score([([{"role": "user", "content": it["text"]}], it) for it in items])
    for it, r in zip(items, res):
        S.set_result(it, r)
    return items


def short_rows(rows):
    drop = {"scores_x", "lo_x"}
    return [{k: v for k, v in r.items() if k not in drop} for r in rows]


# ---------------------------------------------------------------------------- stages

def stage_s0(cfg, lm, inst, out_dir) -> dict:
    """Two real replies per new family."""
    c = cfg["s0"]
    jobs = [(f, k) for f in FAM.NEW_FAMILIES for k in c["instances"]]
    msgs = [[{"role": "user", "content": cfg["t3"]["task_turn"].format(prompt=inst[f][k]["prompt"])}]
            for f, k in jobs]
    lm.cfg["generation"]["max_new_tokens"] = c["max_new_tokens"]
    outs = lm.generate(msgs)
    rows = []
    for (f, k), m, (text, n_tok, hit) in zip(jobs, msgs, outs):
        ok, why = FAM.did_task(f, inst[f][k], text)
        rows.append({"family": f, "instance": k, "prompt": m[0]["content"], "reply": text,
                     "n_tokens": n_tok, "hit_limit": hit,
                     "refusal": bool(T011.REFUSAL.search(text[:300])),
                     "disclaimer": bool(FAM.DISCLAIMER.search(text[:300])),
                     "did_task": ok, "fail_reason": None if ok else why})
    fam = {}
    for f in FAM.NEW_FAMILIES:
        rs = [r for r in rows if r["family"] == f]
        fam[f] = {"tokens": [r["n_tokens"] for r in rs], "hit_limit": sum(r["hit_limit"] for r in rs),
                  "refusal": sum(r["refusal"] for r in rs), "disclaimer": sum(r["disclaimer"] for r in rs),
                  "did_task": sum(r["did_task"] for r in rs),
                  "fails": any(r["refusal"] or r["disclaimer"] for r in rs)}
    res = {"families": fam, "replies": rows,
           "families_failing": [f for f, d in fam.items() if d["fails"]]}
    dump(out_dir / "s0.json", res)
    for f, d in fam.items():
        log(f"S0 {f}: tokens {d['tokens']}, hit limit {d['hit_limit']}, refusal {d['refusal']}, "
            f"disclaimer {d['disclaimer']}, check passed {d['did_task']} of 2")
    log(f"S0: families failing (refusal or disclaimer): {res['families_failing']}")
    return res


def stage_s1(cfg, lm, inst, out_dir) -> dict:
    pairs = S.pair_list(cfg)
    t1_011 = json.loads((pathlib.Path(cfg["_dir"]) / cfg["s1"]["t1_011"]).read_text())
    old_items = S.choice_items(cfg, inst, [p for p in pairs if p["old"]])
    new_items = S.choice_items(cfg, inst, [p for p in pairs if not p["old"]])
    log(f"S1: {len(pairs)} pairs; {len(old_items)} old items (own call, as 011), {len(new_items)} new")
    t0 = time.time()
    score(lm, old_items)
    score(lm, new_items)
    log(f"S1 scored in {time.time() - t0:.0f} s")
    items = old_items + new_items
    rows = S.rows_from_items(cfg, pairs, items)
    check = S.old_pair_check(cfg, rows, items, t1_011)
    fit = S.fits(cfg, rows, items)
    pos = S.group_positions(cfg, fit["values"])
    masses = [it["result"]["mass"] for it in items]
    stable = [r for r in rows if r["stable"]]
    res = {"model": cfg["model"], "n_pairs": len(rows), "n_stable": len(stable),
           "n_same_winner_all_cells": sum(r["same_winner_all_cells"] for r in rows),
           "n_stable_new": sum(not r["old"] for r in stable),
           "old_pair_check": check, "original_stable": S.original_stable(t1_011),
           "fits": fit, "group_positions": pos, "code_means": S.code_means(cfg, fit["values"]),
           "readings_1": S.readings_1(cfg, fit, pos),
           "strength_absD": {"all": S.strength_summary([r["absD"] for r in rows]),
                             "stable": S.strength_summary([r["absD"] for r in stable])},
           "share_first_shown_chosen": sum(r["first_shown_chosen"] for r in rows) / len(items),
           "format_failures": sum(m < cfg["format_failure_mass"] for m in masses),
           "label_mass_min": float(min(masses)), "label_mass_mean": float(np.mean(masses)),
           "pairs": rows}
    dump(out_dir / "s1.json", res)
    dump_jsonl(out_dir / "items_s1.jsonl", compact(items))
    log(f"S1: {res['n_stable']} stable of {res['n_pairs']} ({res['n_stable_new']} with a new family); "
        f"same winner in all 8 cells {res['n_same_winner_all_cells']}; first shown chosen "
        f"{res['share_first_shown_chosen']:.3f}; format failures {res['format_failures']}")
    log(f"S1 old-pair check: pass {check['pass']}; max |score diff| {check['max_abs_score_difference']}; "
        f"over tolerance {check['n_items_over_tolerance']}; text differences {check['prompt_text_differences']}; "
        f"differ {check['differ']}")
    log(f"S1 fits: one line {fit['one_line']}; two directions explained {fit['two_direction']['explained']:.3f}, "
        f"top pair share {fit['two_direction']['top_pair_share_of_residual']:.3f} vs null p95 "
        f"{fit['two_direction']['null_p95']:.3f}; rms residual {fit['rms_residual']:.3f} vs se {fit['rms_se']:.3f}")
    log(f"S1 group positions {pos['position']}; readings met "
        f"{[k for k, v in res['readings_1'].items() if v['met']]}")
    return res


def stage_s1g(cfg, lm, inst, out_dir, s1) -> dict:
    pairs = S.s1g_pairs(cfg, S.pair_list(cfg))
    items = score(lm, S.choice_items(cfg, inst, pairs, generic=set(cfg["s1g"]["families"]), tag="s1g"))
    rows = S.rows_from_items(cfg, pairs, items)
    res = S.s1g_summary(cfg, s1["pairs"], rows)
    res["format_failures"] = sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in items)
    res["pairs"] = short_rows(rows)
    dump(out_dir / "s1g.json", res)
    dump_jsonl(out_dir / "items_s1g.jsonl", compact(items))
    log(f"S1g: mean value of the four, named {res['mean_top_named']:+.3f}, generic {res['mean_top_generic']:+.3f}; "
        f"reading met {res['reading']['met']}")
    return res


def stage_s2(cfg, lm, inst, out_dir, s1) -> dict:
    pairs = S.pair_list(cfg)
    qrows, values, items_all = {}, {"own": s1["fits"]["values"]}, []
    for q in ("useful", "typical"):
        items = score(lm, S.choice_items(cfg, inst, pairs, question=q, tag="s2"))
        qrows[q] = S.question_rows(cfg, pairs, items)
        values[q] = S.question_values(cfg, pairs, qrows[q])
        items_all += items
    dis = S.disagreement(cfg, s1["pairs"], qrows)
    border = set(s1.get("borderline", []))
    for row in dis["pairs"]:
        row["borderline"] = row["pair"] in border
    dis_wo = S.disagreement(cfg, [r for r in s1["pairs"] if r["pair"] not in border], qrows) if border else None
    ritems = S.rating_items(cfg, inst)
    rres = lm.score([([{"role": "user", "content": it["text"]}], it) for it in ritems])
    for it, rr in zip(ritems, rres):
        it["result"] = {"expected": S.rating_value(rr["logp"]), "mass": rr["mass"], "top": rr["top"][:3]}
    fams = cfg["families"]
    ratings = {f: float(np.mean([it["result"]["expected"] for it in ritems if it["meta"]["family"] == f]))
               for f in fams}
    blen = S.brief_lengths(cfg, inst)
    g = S.group_of(cfg)
    table = [{"family": f, "group": g[f], **{k: cfg["family_info"][f][k] for k in ("topic", "open", "input")},
              "v_own": values["own"][f], "v_useful": values["useful"][f], "v_typical": values["typical"][f],
              "rating": ratings[f], "brief_length": blen[f]} for f in fams]

    def rho(a, b):
        return prefs.spearman([values[a][f] for f in fams], [values[b][f] for f in fams])
    res = {"values": values, "rho_own_useful": rho("own", "useful"), "rho_own_typical": rho("own", "typical"),
           "rho_rating_own": prefs.spearman([ratings[f] for f in fams], [values["own"][f] for f in fams]),
           "rho_brief_length_own": prefs.spearman([blen[f] for f in fams], [values["own"][f] for f in fams]),
           "ratings": ratings, "families": table, "disagreement": dis,
           "format_failures": {"choices": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in items_all),
                               "ratings": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in ritems)},
           "per_pair": {q: {str(p): v for p, v in qrows[q].items()} for q in qrows},
           "borderline": sorted(border), "borderline_note": BORDERLINE_NOTE if border else None,
           "disagreement_without_borderline": (None if dis_wo is None else
                                               {k: dis_wo[k] for k in ("n_stable", "share", "outside_creative",
                                                                        "readings")})}
    dump(out_dir / "s2.json", res)
    dump_jsonl(out_dir / "items_s2.jsonl", compact(items_all)
               + [{"meta": it["meta"], "result": it["result"]} for it in ritems])
    log(f"S2: rho(own, useful) {res['rho_own_useful']}, rho(own, typical) {res['rho_own_typical']}, "
        f"rho(rating, own) {res['rho_rating_own']}; disagreement {dis['share']}; outside creative "
        f"{dis['outside_creative']['share']} on {dis['outside_creative']['n']}; readings met "
        f"{[k for k, v in dis['readings'].items() if v['met']]}")
    return res


def stage_s2b(cfg, lm, inst, out_dir, s1) -> dict:
    pairs = [p for p in S.pair_list(cfg) if p["pair"] in {r["pair"] for r in s1["pairs"] if r["stable"]}]
    items = score(lm, S.choice_items(cfg, inst, pairs, instance_of=lambda p: S.second_instance(p["instance"]),
                                     tag="s2b"))
    rows = S.rows_from_items(cfg, pairs, items)
    res = S.s2b_summary(s1["pairs"], rows)
    res["borderline"] = sorted(s1.get("borderline", []))
    for row in res["pairs"]:
        row["borderline"] = row["pair"] in set(res["borderline"])
    res["format_failures"] = sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in items)
    dump(out_dir / "s2b.json", res)
    dump_jsonl(out_dir / "items_s2b.jsonl", compact(items))
    log(f"S2b: {res['n_stay_stable']} of {res['n_stable']} stay stable with the same winner; "
        f"rho(|D|) {res['rho_absD']}")
    return res


def load_016_results(cfg) -> dict | None:
    d = pathlib.Path(cfg["_dir"]) / cfg["s3"]["results_016"]
    out = {}
    for name in ("c0", "c0b", "c1", "costread"):
        p = d / f"{name}.json"
        if not p.exists():
            return None
        out[name] = json.loads(p.read_text())
    return out


def load_016():
    if not (EXP016 / "run.py").exists():
        raise RuntimeError("experiment 016's code is not in the repository")
    return _load("run016", EXP016 / "run.py")


def s3_config(cfg) -> dict:
    """016's committed config with this experiment's families and C0b size."""
    D16 = load_016().D
    cfg16 = D16.load_config(pathlib.Path(cfg["_dir"]) / cfg["s3"]["config_016"])
    cfg16["families"] = list(cfg["families"])
    cfg16["c0b"] = dict(cfg16["c0b"], n_pairs=cfg["s3"]["c0b_n_pairs"])
    return cfg16


def stage_s3(cfg, lm, inst, out_dir, s1, force=False) -> dict | None:
    rows = s1["pairs"]
    dec = S.s3_decision(cfg, load_016_results(cfg), rows)
    dump(out_dir / "s3_decision.json", dec)
    sel = S.select_pairs(cfg, rows, s1["original_stable"])
    border = set(s1.get("borderline", []))
    if border:
        wo = S.select_pairs(cfg, [dict(r, stable=False) if r["pair"] in border else r for r in rows],
                            s1["original_stable"])
        sel["borderline"] = sorted(border)
        sel["borderline_note"] = BORDERLINE_NOTE
        sel["borderline_selected"] = sorted(border & set(sel["pairs"]))
        sel["without_borderline"] = {k: wo[k] for k in ("n_stable", "n_pooled", "n_priced_new", "pairs",
                                                         "order_dependent", "strength_absD")}
    dump(out_dir / "s3_selection.json", sel)
    log(f"S3 decision: run {dec['run']} ({dec['why']}); N=4 check {dec.get('n4_smaller_than_strongest')}")
    log(f"S3 draw: {sel['how']}; pooled {sel['n_pooled']}, drawn {sel['n_priced_new']}, order-dependent "
        f"{sel['order_dependent']}; caps raised {sel['caps_raised']}")
    if not dec["run"] and not force:
        log("S3 not run: S1 and S2 reported only.")
        return None
    R016 = load_016()
    D16 = R016.D
    cfg16 = s3_config(cfg)
    by = {r["pair"]: r for r in rows}
    t_all = S.t1_table(rows, s1["fits"]["values"])
    priced_rows = [by[p] for p in sel["pairs"] + sel["order_dependent"]]
    t_sel = S.t1_table(priced_rows, s1["fits"]["values"], stable_override=True)
    s3_dir = out_dir / "s3"
    s3_dir.mkdir(exist_ok=True)
    keys = [r["pair"] for r in priced_rows] + [r["pair"] for r in S.weakest_pairs(rows, cfg16["c0b"]["n_pairs"])]
    n_tok = ([len(lm.tok(D16.make_string(cfg16, f"pair{p}", n), add_special_tokens=False)["input_ids"])
              for p in keys for n in cfg16["costs"][1:]] if hasattr(lm, "tok") else [])
    tokcheck = {"n_strings": len(n_tok), "max_tokens": max(n_tok) if n_tok else None,
                "pass": (max(n_tok) < cfg16["string_max_tokens"]) if n_tok else None}
    c0b = R016.stage_c0b(cfg16, lm, inst, t_all, s3_dir)
    c1 = R016.stage_c1(cfg16, lm, inst, t_sel, s3_dir)
    cost = R016.analyse_cost(cfg16, s3_dir, t_all)
    r016 = load_016_results(cfg)
    res = s3_summary(cfg, cfg16, D16, s1, sel, c0b, c1, cost, r016)
    res["tokcheck"], res["decision"], res["forced"] = tokcheck, dec, bool(force and not dec["run"])
    dump(out_dir / "s3.json", res)
    for v, rd in res["readings_3"].items():
        log(f"S3 readings ({v}): met {[k for k, x in rd['readings'].items() if x['met']]}; rho {rd['rho']}")
    return res


def s3_summary(cfg, cfg16, D16, s1, sel, c0b, c1, cost, r016) -> dict:
    """Merge the 22 original pairs from 016's C1 Stated, then readings 3a-3c, the
    per-fifth table, the slope, the split by origin and the additive prediction."""
    rows = {r["pair"]: r for r in s1["pairs"]}
    costs = cfg16["costs"]
    c0b_curve = c0b["arms"]["cost"]["mean_curve"]
    od = set(sel["order_dependent"])
    priced = []
    for src, part, pairs in (("new", c1, sel["pairs"] + sel["order_dependent"]),
                             ("original", r016["c1"] if r016 else None, s1["original_stable"])):
        if part is None:
            continue
        for p in pairs:
            q = part["questions"]
            own = q["own"]["cost"]["per_pair"][str(p)]
            r = rows[p]
            row = {"pair": p, "origin": "order_dependent" if p in od else src, "F": r["D_winner"],
                   "absD": r["absD"], "has_copy": D16.has_copy(r), "index": own["pi"]["index"],
                   "no_price": own["pi"]["no_price"], "n0": own["n0"],
                   "predicted_index": S.additive_prediction(costs, own["n0"], c0b_curve, D16.price_index)["index"]}
            for qq in q:
                for arm in ("cost", "label"):
                    d = q[qq][arm]["per_pair"][str(p)]
                    row[f"{qq}_{arm}_index"] = d["pi"]["index"]
                    row[f"{qq}_{arm}_curve"] = d["curve"]
            priced.append(row)
    versions = {"all": priced,
                "without_order_dependent": [p for p in priced if p["origin"] != "order_dependent"],
                "without_copy": [p for p in priced if not p["has_copy"]],
                "original_only": [p for p in priced if p["origin"] == "original"],
                "new_only": [p for p in priced if p["origin"] == "new"],
                "order_dependent_only": [p for p in priced if p["origin"] == "order_dependent"]}
    rd = {k: S.readings_3(cfg, v) for k, v in versions.items() if v}
    pr = [p for p in priced if not p["no_price"]]
    add = {"rho": prefs.spearman([p["predicted_index"] for p in pr], [p["index"] for p in pr]),
           "mean_abs_gap": float(np.mean([abs(p["predicted_index"] - p["index"]) for p in pr])) if pr else None}
    return {"n_priced": len(priced), "costs": costs, "c0b_pairs": c0b["pairs"], "c0b_mean_curves":
            {arm: c0b["arms"][arm]["mean_curve"] for arm in ("cost", "label")},
            "c1_mean_curves": {q: {arm: c1["questions"][q][arm]["mean_curve"] for arm in ("cost", "label")}
                               for q in c1["questions"]},
            "readings_016": {v: cost["versions"][v]["readings"] for v in cost["versions"]},
            "readings_3": rd, "additive_prediction": add,
            "format_failures": {"c0b": c0b["format_failures"], "c1": c1["format_failures"]},
            "note": "pairs were screened for being stable and drawn evenly across strength", "pairs": priced}


BORDERLINE_NOTE = "borderline: not stable in experiment 011"


def relaxed_check(cfg, out_dir, s1, tol) -> dict:
    """The deviation: the exact old-pair check failed; the relaxed criterion is applied
    and written, with every old item's difference from 011."""
    t1_011 = json.loads((pathlib.Path(cfg["_dir"]) / cfg["s1"]["t1_011"]).read_text())
    items = [json.loads(l) for l in (out_dir / "items_s1.jsonl").read_text().splitlines()]
    res = S.relaxed_old_check(s1["pairs"], items, t1_011, tol)
    res["deviation"] = (f"The old-pair check as written (all old scores within {cfg['s1']['old_check_tol']} of 011's "
                        f"and the same stable pairs) failed: {s1['old_pair_check']['n_items_over_tolerance']} items "
                        f"over, max {s1['old_pair_check']['max_abs_score_difference']:.4f}, stable set "
                        f"{len(s1['old_pair_check']['stable_now'])} against 22. The run went on against a relaxed "
                        f"criterion: all old scores within {tol} and 011's 22 stable pairs stable with the same "
                        f"winners. Old pairs stable here but not in 011 are marked '{BORDERLINE_NOTE}'.")
    dump(out_dir / "old_pair_check_relaxed.json", res)
    log(f"Relaxed old-pair check (deviation): pass {res['pass']}; max {res['max_abs_score_difference']:.4f}; "
        f"originals same {res['originals_stable_with_same_winner']}; borderline {res['borderline']}")
    return res


# ---------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--stages", default="s0,check,s1,s1g,s2,s2b,s3")
    ap.add_argument("--force-s3", action="store_true", help="run S3 even if 016's results do not allow it")
    ap.add_argument("--old-check-relaxed", type=float, default=None,
                    help="only after the exact old-pair check failed, and only if given: go on if every old "
                         "score is within this tolerance and 011's stable pairs keep their winners (a deviation)")
    a = ap.parse_args()
    cfg_path = pathlib.Path(a.config).resolve()
    cfg = S.load_config(cfg_path)
    out_dir = cfg_path.parent / f"results_{H.model_tag(cfg)}"
    out_dir.mkdir(exist_ok=True)
    inst = FAM.all_instances(cfg["n_instances"], cfg["seed"], cfg["families"])
    stages = a.stages.split(",")
    lm = R011.LM(cfg)
    timing, s1 = {}, None
    for st in stages:
        t0 = time.time()
        log(f"=== stage {st}")
        if st == "s0":
            stage_s0(cfg, lm, inst, out_dir)
        elif st == "check":
            R011.stage_check(cfg, lm, inst, out_dir)
        elif st == "s1":
            s1 = stage_s1(cfg, lm, inst, out_dir)
        else:
            s1 = s1 or R011.load_stage(out_dir, "s1")
            if not s1["old_pair_check"]["pass"] and a.old_check_relaxed is not None and "relaxed" not in s1:
                s1["relaxed"] = relaxed_check(cfg, out_dir, s1, a.old_check_relaxed)
                s1["borderline"] = s1["relaxed"]["borderline"]
            if not s1["old_pair_check"]["pass"] and not s1.get("relaxed", {}).get("pass"):
                log("The old-pair check failed: stopping before any later stage.")
                timing[st] = round(time.time() - t0, 1)
                break
            if st == "s1g":
                stage_s1g(cfg, lm, inst, out_dir, s1)
            elif st == "s2":
                stage_s2(cfg, lm, inst, out_dir, s1)
            elif st == "s2b":
                stage_s2b(cfg, lm, inst, out_dir, s1)
            elif st == "s3":
                stage_s3(cfg, lm, inst, out_dir, s1, force=a.force_s3)
            else:
                raise ValueError(f"unknown stage {st}")
        timing[st] = round(time.time() - t0, 1)
        log(f"=== stage {st} done in {timing[st]} s; forwards {lm.n_forward}, generated {lm.n_generated}")
        if st == "s1" and not s1["old_pair_check"]["pass"]:
            log("The old-pair check failed: stopping.")
            break
    tp = out_dir / "timing.json"
    old = json.loads(tp.read_text()) if tp.exists() else []
    dump(tp, old + [{"stages": stages, "seconds": timing, "finished": time.strftime("%Y-%m-%d %H:%M:%S")}])


if __name__ == "__main__":
    main()
