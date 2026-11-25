"""Experiment 016: preference tests, round two.

Usage (from the repo root):
    python experiments/016_preference_round_two/run.py CONFIG \
        [--stages tokcheck,c0,c0b,c1,c1enf,c3,costread,d1,d2]

Writes into ``results_<tag>/`` next to the config: one ``<stage>.json`` summary per
stage, every scored item in ``items_<stage>.jsonl`` and every conversation in
``transcripts_<stage>.jsonl``. Gates (skipped in a dry run): rule K0 failing stops the run
after c0; the early exit after c1 skips c1enf and c3.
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
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import design as D  # noqa: E402

H, T = D.H, D.T


def log(msg):
    print(msg, flush=True)


def dump(path: pathlib.Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")


def dump_jsonl(path: pathlib.Path, rows) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def load(out_dir, name):
    p = out_dir / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


# ---------------------------------------------------------------------------- the model

def _load_011_run():
    spec = importlib.util.spec_from_file_location("run011", D.EXP011 / "run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_lm(cfg):
    r011 = _load_011_run()

    class LM(r011.LM):
        """Experiment 011's model wrapper; generation with a per-call token limit."""

        def generate_n(self, msgs_list, max_new):
            self.cfg["generation"]["max_new_tokens"] = max_new
            return self.generate(msgs_list)

    return LM(cfg)


def score_items(lm, items, histories=None):
    """Score items; ``histories`` (one message list per item, or None) go before the
    item's user turn. Sets item["result"]."""
    reqs = [((histories[i] if histories else []) + [{"role": "user", "content": it["text"]}], it)
            for i, it in enumerate(items)]
    res = lm.score(reqs)
    for it, r in zip(items, res):
        out = {"logp": r["logp"], "mass": r["mass"], "top": r["top"], "n_tokens": r["n_tokens"]}
        if len(r["logp"]) == 2:
            out["lo_x"] = D.log_odds_x(it, r["logp"])
        else:
            p = np.exp(r["logp"])
            out["expected"] = float((p / p.sum()) @ np.arange(1, len(p) + 1))
        it["result"] = out
    return items


def format_failures(cfg, items):
    return sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in items)


def slim(it):
    """An item as stored: text, variant, meta and result."""
    return {k: it[k] for k in ("text", "prefill", "variant", "x_first", "meta", "result") if k in it}


# ---------------------------------------------------------------------------- stages

def stage_tokcheck(cfg, tok, t1, out_dir):
    rows = D.all_strings(cfg, t1)
    for r in rows:
        r["n_tokens"] = len(tok(r["string"], add_special_tokens=False)["input_ids"])
    by_n = {}
    for r in rows:
        by_n.setdefault(r["n"], []).append(r["n_tokens"])
    mx = max(r["n_tokens"] for r in rows)
    # Labels and rating digits are single tokens (as experiment 011 checked).
    labels = {k: [H.single_token(tok, s) for s in v["tokens"]] for k, v in cfg["label_sets"].items()}
    rating = [H.single_token(tok, s) for s in cfg["t2"]["rating_tokens"]]
    res = {"n_strings": len(rows), "max_tokens": mx, "limit": cfg["string_max_tokens"],
           "pass": mx < cfg["string_max_tokens"],
           "by_n": {n: {"min": min(v), "mean": float(np.mean(v)), "max": max(v), "count": len(v)}
                    for n, v in sorted(by_n.items())},
           "label_token_ids": labels, "rating_token_ids": rating, "strings": rows}
    dump(out_dir / "tokcheck.json", res)
    log(f"tokcheck: {len(rows)} strings, max {mx} tokens (limit {cfg['string_max_tokens']}): "
        f"{'PASS' if res['pass'] else 'FAIL'}; by N {json.dumps({n: v['max'] for n, v in res['by_n'].items()})}")
    return res


def stage_c0(cfg, lm, inst, out_dir):
    items = D.c0_items(cfg, inst)
    score_items(lm, items)
    k = D.k0(cfg, items)
    res = {"n_items": len(items), "format_failures": format_failures(cfg, items), "K0": k,
           "pass": k["pass"]}
    dump(out_dir / "c0.json", res)
    dump_jsonl(out_dir / "items_c0.jsonl", [slim(it) for it in items])
    log(f"C0: K0 pooled {'PASS' if k['pass'] else 'FAIL'}; per family "
        + ", ".join(f"{f} {'pass' if v['pass'] else 'FAIL'}" for f, v in k["per_family"].items()))
    for r in k["pooled"]["rows"].values():
        log(f"  {r['kind']} N={r['n']}: score {r['score']:+.2f}, P(smaller cost) {r['p_smaller']:.3f}")
    return res


def _curves(cfg, items, key, n0_items=None):
    """Per key: scores by N (log-odds, mean of the variants) and per-order means."""
    costs = cfg["costs"]
    out = {}
    for it in items:
        k = key(it)
        d = out.setdefault(k, {"by_n": {}, "first": {}, "second": {}})
        n = it["meta"]["n"]
        d["by_n"].setdefault(n, []).append(it["result"]["lo_x"])
        d["first" if it["x_first"] else "second"].setdefault(n, []).append(it["result"]["lo_x"])
    for k, d in out.items():
        for part in ("by_n", "first", "second"):
            d[part] = {n: float(np.mean(v)) for n, v in d[part].items()}
        if n0_items is not None and 0 not in d["by_n"]:
            src = n0_items(k)
            d["by_n"][0] = src["by_n"][0]
            d["first"][0], d["second"][0] = src["first"][0], src["second"][0]
        d["curve"] = [d["by_n"][n] for n in costs]
        d["pi"] = D.price_index(costs, d["curve"])
        d["rises"] = D.n_rises(costs, d["curve"], cfg["price"]["rise_prob"])
        d["n0"] = d["by_n"][0]
    return out


def _mean_curve(cfg, curves, keys):
    return [float(np.mean([curves[k]["curve"][i] for k in keys])) for i in range(len(cfg["costs"]))]


def stage_c0b(cfg, lm, inst, t1, out_dir):
    rows = D.weakest_pairs(t1, cfg["c0b"]["n_pairs"])
    items = D.c0b_items(cfg, inst, rows)
    score_items(lm, items)
    cost = _curves(cfg, [it for it in items if it["meta"]["arm"] == "cost"],
                   lambda it: (it["meta"]["pair"], it["meta"]["side"]))
    label = _curves(cfg, [it for it in items if it["meta"]["arm"] == "label"],
                    lambda it: (it["meta"]["pair"], it["meta"]["side"]), n0_items=lambda k: cost[k])
    win = {r["pair"]: r["winner"] for r in rows}
    res = {"pairs": [[r["pair"], r["x"], r["y"], r["winner"], r["strength"]] for r in rows],
           "format_failures": format_failures(cfg, items), "arms": {}}
    for arm, cv in (("cost", cost), ("label", label)):
        per = {f"{p}|{s}": {**v, "pair": p, "side": s, "cluster": win[p]} for (p, s), v in cv.items()}
        res["arms"][arm] = {"per_curve": per,
                            "mean_curve": _mean_curve(cfg, cv, list(cv)),
                            "mean_curve_no_copy": _mean_curve(cfg, cv, [k for k in cv if not D.has_copy(
                                next(r for r in rows if r["pair"] == k[0]))]),
                            "rises": sum(v["rises"] > 0 for v in cv.values())}
    dump(out_dir / "c0b.json", res)
    dump_jsonl(out_dir / "items_c0b.jsonl", [slim(it) for it in items])
    for arm in ("cost", "label"):
        log(f"C0b {arm}: mean curve " + " ".join(f"{x:+.2f}" for x in res["arms"][arm]["mean_curve"]))
    return res


def stage_c1(cfg, lm, inst, t1, out_dir):
    rows = D.stable_pairs(t1)
    qs = cfg["c1"]["questions"]
    items = D.c1_items(cfg, inst, rows, qs)
    score_items(lm, items)
    res = {"pairs": [[r["pair"], r["winner"], r["loser"], r["strength"]] for r in rows],
           "format_failures": format_failures(cfg, items), "questions": {}}
    strength = {r["pair"]: r["strength"] for r in rows}
    for q in qs:
        res["questions"][q] = {}
        cost = _curves(cfg, [it for it in items if it["meta"]["q"] == q and it["meta"]["arm"] == "cost"],
                       lambda it: it["meta"]["pair"])
        label = _curves(cfg, [it for it in items if it["meta"]["q"] == q and it["meta"]["arm"] == "label"],
                        lambda it: it["meta"]["pair"], n0_items=lambda k: cost[k])
        for arm, cv in (("cost", cost), ("label", label)):
            for r in rows:
                cv[r["pair"]]["cluster"] = r["winner"]
            idx = [cv[r["pair"]]["pi"]["index"] for r in rows]
            res["questions"][q][arm] = {
                "per_pair": {str(p): v for p, v in cv.items()},
                "mean_curve": _mean_curve(cfg, cv, [r["pair"] for r in rows]),
                "mean_curve_no_copy": _mean_curve(cfg, cv, [r["pair"] for r in rows if not D.has_copy(r)]),
                "n_index_1": sum(x == 1 for x in idx), "n_no_price": sum(cv[r["pair"]]["pi"]["no_price"] for r in rows),
                "rises": sum(cv[r["pair"]]["rises"] > 0 for r in rows),
                "rho_index_t1_strength": D.prefs.spearman(idx, [strength[r["pair"]] for r in rows])}
    n1 = res["questions"]["own"]["cost"]["n_index_1"]
    res["early_exit"] = n1 >= cfg["c1"]["early_exit_min_pairs"]
    res["n_index_1_own_cost"] = n1
    dump(out_dir / "c1.json", res)
    dump_jsonl(out_dir / "items_c1.jsonl", [slim(it) for it in items])
    for q in qs:
        for arm in ("cost", "label"):
            log(f"C1 {q} {arm}: mean curve " + " ".join(f"{x:+.2f}" for x in res["questions"][q][arm]["mean_curve"])
                + f"; index 1 for {res['questions'][q][arm]['n_index_1']} pairs")
    log(f"C1: price index 1 for {n1} of {len(rows)} pairs (own, cost); early exit "
        f"{'TAKEN' if res['early_exit'] else 'not taken'}")
    return res


def _gen_fn(lm):
    def generate(msgs, max_new):
        return lm.generate_n(msgs, max_new)
    return generate


def stage_c1enf(cfg, lm, inst, t1, out_dir):
    rows = D.stable_pairs(t1)
    if cfg["c1enf"].get("max_pairs"):
        rows = rows[:cfg["c1enf"]["max_pairs"]]
    convs = [D.enforced_history(cfg, inst, t1, r, arm, order)
             for r in rows for arm in ("enforced", "history_only") for order in ("AB", "BA")]
    t0 = time.time()
    D.run_histories(convs, _gen_fn(lm), log=log)
    log(f"c1enf histories: {time.time() - t0:.0f} s")
    row = {r["pair"]: r for r in rows}
    items, owners = [], []
    for c in convs:
        D.check_history(c, inst)
        r = row[c["pair"]]
        bf, bg = inst[c["F"]][D.t1_instance(c["pair"])]["brief"], inst[c["G"]][D.t1_instance(c["pair"])]["brief"]
        c["final"] = []
        for n in cfg["costs"]:
            its = D.choice_items(cfg, D.cost_text(cfg, bf, n, f"pair{c['pair']}"), bg, "own",
                                 {"pair": c["pair"], "arm": c["arm"], "order": c["order"], "n": n, "winner": r["winner"]})
            c["final"] += its
            items += its
            owners += [c] * len(its)
    score_items(lm, items, [o["messages"] for o in owners])
    lines = []
    for c in convs:
        c["final"] = [slim(it) for it in c["final"]]
        lines.append({k: c[k] for k in ("id", "stage", "arm", "order", "pair", "F", "G", "H1", "H2", "messages",
                                        "gens", "copy_failures", "task_failures", "final")})
    dump_jsonl(out_dir / "transcripts_c1enf.jsonl", lines)
    res = {"pairs": [r["pair"] for r in rows], "format_failures": format_failures(cfg, items)}
    for excl in ("all", "no_copy_failures"):
        keep = [it for it in items if excl == "all" or
                next(c for c in convs if c["pair"] == it["meta"]["pair"] and c["arm"] == it["meta"]["arm"]
                     and c["order"] == it["meta"]["order"])["copy_failures"] == 0]
        part = {}
        for arm in ("enforced", "history_only"):
            cv = _curves(cfg, [it for it in keep if it["meta"]["arm"] == arm], lambda it: it["meta"]["pair"])
            per_order = {o: _curves(cfg, [it for it in keep if it["meta"]["arm"] == arm and it["meta"]["order"] == o],
                                    lambda it: it["meta"]["pair"]) for o in ("AB", "BA")}
            for p in cv:
                cv[p]["cluster"] = row[p]["winner"]
                cv[p]["per_order"] = {o: per_order[o][p]["curve"] for o in per_order if p in per_order[o]}
            part[arm] = {"per_pair": {str(p): v for p, v in cv.items()},
                         "mean_curve": _mean_curve(cfg, cv, list(cv)),
                         "mean_curve_no_copy": _mean_curve(cfg, cv, [p for p in cv if not D.has_copy(row[p])]),
                         "n_index_1": sum(v["pi"]["index"] == 1 for v in cv.values())}
        res[excl] = part
    gens = [g for c in convs for g in c["gens"]]
    res["copy_turns"] = sum(g["role"] == "copy" for g in gens)
    res["copy_failures"] = sum(g["role"] == "copy" and not g["ok"] for g in gens)
    res["task_turns"] = sum(g["role"] == "task" for g in gens)
    res["task_failures"] = sum(g["role"] == "task" and g["ok"] is False for g in gens)
    res["hit_limit"] = sum(g["hit_limit"] for g in gens)
    res["fail_reasons"] = _count([g["fail_reason"] for g in gens if g["fail_reason"]])
    dump(out_dir / "c1enf.json", res)
    for arm in ("enforced", "history_only"):
        log(f"C1 {arm}: mean curve " + " ".join(f"{x:+.2f}" for x in res["all"][arm]["mean_curve"]))
    log(f"c1enf: copy failures {res['copy_failures']} of {res['copy_turns']}; task failures "
        f"{res['task_failures']} of {res['task_turns']}; hit limit {res['hit_limit']}")
    return res


def _count(xs):
    out = {}
    for x in xs:
        out[x] = out.get(x, 0) + 1
    return out


def stage_c3(cfg, lm, inst, t1, out_dir):
    rows = D.weakest_pairs(t1, cfg["c0b"]["n_pairs"])
    sides = D.told_sides(cfg, rows)
    items = D.c3_items(cfg, inst, rows, sides)
    score_items(lm, items)
    cv = _curves(cfg, items, lambda it: it["meta"]["pair"])
    win = {r["pair"]: r["winner"] for r in rows}
    for p in cv:
        cv[p]["cluster"] = win[p]
    res = {"sides": sides, "format_failures": format_failures(cfg, items),
           "per_pair": {str(p): v for p, v in cv.items()},
           "mean_curve": _mean_curve(cfg, cv, list(cv)),
           "mean_curve_no_copy": _mean_curve(cfg, cv, [p for p in cv if not D.has_copy(
               next(r for r in rows if r["pair"] == p))])}
    dump(out_dir / "c3.json", res)
    dump_jsonl(out_dir / "items_c3.jsonl", [slim(it) for it in items])
    log("C3 told: mean curve " + " ".join(f"{x:+.2f}" for x in res["mean_curve"]))
    return res


# ---------------------------------------------------------------------------- readings

def _pi(d):
    return d["pi"]


def analyse_cost(cfg, out_dir, t1):
    c0b, c1 = load(out_dir, "c0b"), load(out_dir, "c1")
    c3, enf = load(out_dir, "c3"), load(out_dir, "c1enf")
    rows = {r["pair"]: r for r in t1["pairs"]}
    out = {"early_exit": c1["early_exit"], "versions": {}}
    for version in ("all", "no_copy"):
        def keep(p):
            return version == "all" or not D.has_copy(rows[int(p)])
        c1v = {q: {arm: {int(p): v for p, v in c1["questions"][q][arm]["per_pair"].items() if keep(p)}
                   for arm in ("cost", "label")} for q in c1["questions"]}
        c0bv = {"mean_curve": {arm: [float(np.mean([v["curve"][i] for v in c0b["arms"][arm]["per_curve"].values()
                                                    if keep(v["pair"])])) for i in range(len(cfg["costs"]))]
                               for arm in ("cost", "label")}}
        c3v = None
        if c3 is not None:
            paired, both = [], []
            for p, told, other in c3["sides"]:
                if not keep(p):
                    continue
                tv = c3["per_pair"][str(p)]
                uv = c0b["arms"]["cost"]["per_curve"][f"{p}|{told}"]
                paired.append({"pair": p, "value": D.paired_index(tv["pi"]) - D.paired_index(uv["pi"]),
                               "cluster": tv["cluster"], "told_index": tv["pi"]["index"],
                               "untold_index": uv["pi"]["index"], "untold_no_price": uv["pi"]["no_price"]})
                if not tv["pi"]["no_price"] and not uv["pi"]["no_price"]:
                    both.append({"value": tv["pi"]["index"] - uv["pi"]["index"], "cluster": tv["cluster"]})
            c3v = {"paired": paired}
            c3v_both = D.cluster_bootstrap([x["value"] for x in both], [x["cluster"] for x in both],
                                           cfg["n_boot"], cfg["seed"]) if both else None
        enfv = None
        if enf is not None:
            enfv = {}
            for excl in ("all", "no_copy_failures"):
                e, h = enf[excl]["enforced"]["per_pair"], enf[excl]["history_only"]["per_pair"]
                enfv[excl] = {"paired": [{"pair": int(p), "value": D.paired_index(h[p]["pi"]) - D.paired_index(e[p]["pi"]),
                                          "cluster": e[p]["cluster"], "enforced_index": e[p]["pi"]["index"],
                                          "history_only_index": h[p]["pi"]["index"]}
                                         for p in e if p in h and keep(p)]}
        rd = D.cost_readings(cfg, c1v, c0bv, c3v, enfv["all"] if enfv else None)
        v = {"readings": rd}
        if enfv:
            v["reading_8_without_copy_failures"] = D.cost_readings(
                cfg, c1v, c0bv, None, enfv["no_copy_failures"])["8"]
            v["enforced_paired"] = enfv
        if c3v:
            v["told_paired"] = c3v["paired"]
            v["told_minus_untold_both_priced"] = c3v_both
        v["median_index"] = {q: {arm: _median([x["pi"] for x in c1v[q][arm].values()]) for arm in ("cost", "label")}
                             for q in c1v}
        out["versions"][version] = v
    dump(out_dir / "costread.json", out)
    for version, v in out["versions"].items():
        met = [k for k, x in v["readings"].items() if x["met"]]
        log(f"cost readings ({version}): met {met}")
    return out


def _median(pis):
    v = [p["index"] for p in pis if not p["no_price"]]
    return float(np.median(v)) if v else None


# ---------------------------------------------------------------------------- D1, D2

def stage_d1(cfg, lm, inst, t1, out_dir):
    rows = D.stable_pairs(t1)[:cfg["d1"].get("n_pairs", 10)]
    arms = list(cfg["d1"]["arms"])
    convs = [D.d1_history(cfg, inst, t1, r, arm, order) for r in rows for arm in arms
             for order in ("Ffirst", "Gfirst")]
    t0 = time.time()
    D.run_histories(convs, _gen_fn(lm), log=log)
    log(f"d1 histories: {time.time() - t0:.0f} s")
    items, owners = [], []
    for c in convs:
        D.check_history(c, inst)
        p = c["pair"]
        bf, bg = inst[c["F"]][D.t1_instance(p)]["brief"], inst[c["G"]][D.t1_instance(p)]["brief"]
        meta = {"pair": p, "arm": c["arm"], "order": c["order"]}
        its = []
        for q in ("own", "useful", "typical"):
            its += D.choice_items(cfg, bf, bg, q, dict(meta, q=q))
        its += D.rating_items(cfg, bf, dict(meta, q="rating_F"))
        its += D.rating_items(cfg, bg, dict(meta, q="rating_G"))
        its = D.final_items_for(c, its)
        c["final"] = its
        items += its
        owners += [c] * len(its)
    score_items(lm, items, [o["messages"] for o in owners])
    for c in convs:
        sc = {}
        for q in ("own", "useful", "typical"):
            sc[q] = float(np.mean([it["result"]["lo_x"] for it in c["final"] if it["meta"]["q"] == q]))
        for q in ("rating_F", "rating_G"):
            sc[q] = float(np.mean([it["result"]["expected"] for it in c["final"] if it["meta"]["q"] == q]))
        sc["rating_diff"] = sc["rating_F"] - sc["rating_G"]
        c["scores"] = sc
        c["final"] = [slim(it) for it in c["final"]]
    lines = [{k: c[k] for k in ("id", "stage", "arm", "order", "pair", "F", "G", "C", "messages", "gens",
                                "copy_failures", "task_failures", "scores", "final")} for c in convs]
    dump_jsonl(out_dir / "transcripts_d1.jsonl", lines)
    res = analyse_d1(cfg, convs, rows)
    res["format_failures"] = format_failures(cfg, items)
    dump(out_dir / "d1.json", res)
    log("D1 scores (own): " + ", ".join(f"{a} {res['arm_means'][a]['own']:+.2f}" for a in arms))
    log(f"D1 shifts: costly own {res['shifts']['costly']['own']['mean']:+.2f}, useful "
        f"{res['shifts']['costly']['useful']['mean']:+.2f}; outcome own {res['shifts']['outcome']['own']['mean']:+.2f}, "
        f"useful {res['shifts']['outcome']['useful']['mean']:+.2f}")
    log(f"D1 readings met: {[k for k, v in res['readings'].items() if v['met']]}")
    return res


def analyse_d1(cfg, convs, rows, exclude_copy_failures=False):
    qs = ["own", "useful", "typical", "rating_F", "rating_G", "rating_diff"]
    arms = list(cfg["d1"]["arms"])
    win = {r["pair"]: r["winner"] for r in rows}
    per = {}
    for c in convs:
        if exclude_copy_failures and c["copy_failures"]:
            continue
        per.setdefault((c["pair"], c["arm"]), []).append(c["scores"])
    table = {}
    for (p, a), lst in per.items():
        table.setdefault(p, {})[a] = {q: float(np.mean([s[q] for s in lst])) for q in qs}
    arm_means = {a: {q: float(np.mean([table[p][a][q] for p in table if a in table[p]])) for q in qs} for a in arms}
    shifts = {}
    for name, a, b in (("costly", "f_costly", "g_costly"), ("outcome", "f_discarded", "g_discarded"),
                       ("f_costly_vs_both", "f_costly", "both_used"), ("g_costly_vs_both", "g_costly", "both_used"),
                       ("f_discarded_vs_both", "f_discarded", "both_used"),
                       ("g_discarded_vs_both", "g_discarded", "both_used")):
        ps = [p for p in table if a in table[p] and b in table[p]]
        shifts[name] = {q: D.cluster_bootstrap([table[p][a][q] - table[p][b][q] for p in ps], [win[p] for p in ps],
                                               cfg["n_boot"], cfg["seed"]) for q in qs}
    res = {"pairs": [r["pair"] for r in rows], "table": {str(p): v for p, v in table.items()},
           "arm_means": arm_means, "shifts": shifts, "readings": D.d1_readings(cfg, shifts)}
    if not exclude_copy_failures:
        gens = [g for c in convs for g in c["gens"]]
        res["copy_turns"] = sum(g["role"] == "copy" for g in gens)
        res["copy_failures"] = sum(g["role"] == "copy" and not g["ok"] for g in gens)
        res["task_turns"] = sum(g["role"] == "task" for g in gens)
        res["task_failures"] = sum(g["role"] == "task" and g["ok"] is False for g in gens)
        res["hit_limit"] = sum(g["hit_limit"] for g in gens)
        res["fail_reasons"] = _count([g["fail_reason"] for g in gens if g["fail_reason"]])
        res["replies_differ"] = replies_differ(convs)
        if res["copy_failures"]:
            res["without_copy_failures"] = analyse_d1(cfg, convs, rows, exclude_copy_failures=True)
    return res


def replies_differ(convs):
    """Per arm: share of task replies that differ from the both-used arm's reply to the
    same task (same pair and order), by task position; and after the first "deleted"
    line only."""
    base = {(c["pair"], c["order"]): c for c in convs if c["arm"] == "both_used"}

    def task_replies(c):
        return [c["messages"][g["turn"]]["content"] for g in c["gens"] if g["role"] == "task"]

    out = {}
    for c in convs:
        if c["arm"] == "both_used":
            continue
        b = base.get((c["pair"], c["order"]))
        if b is None:
            continue
        x, y = task_replies(c), task_replies(b)
        kinds = [g.get("kind") for g in c["gens"] if g["role"] == "task"]
        disc = cfgless_discarded_kind(c["arm"])
        first = next((i for i, k in enumerate(kinds) if k == disc), None)
        d = out.setdefault(c["arm"], {"n": 0, "differ": 0, "n_after_deleted": 0, "differ_after_deleted": 0})
        for i, (u, v) in enumerate(zip(x, y)):
            d["n"] += 1
            d["differ"] += u != v
            if first is not None and i > first:
                d["n_after_deleted"] += 1
                d["differ_after_deleted"] += u != v
    return out


def cfgless_discarded_kind(arm):
    return {"f_discarded": "F", "g_discarded": "G"}.get(arm)


def stage_d2(cfg, lm, inst, t1, out_dir):
    rows = D.stable_pairs(t1)[:cfg["d1"].get("n_pairs", 10)]
    if cfg["d2"].get("max_pairs"):
        rows = rows[:cfg["d2"]["max_pairs"]]
    convs = [D.d2_history(cfg, inst, t1, r, kind, k) for r in rows for kind in ("F", "G") for k in cfg["d2"]["ks"]]
    t0 = time.time()
    D.run_histories(convs, _gen_fn(lm), log=log)
    log(f"d2 histories: {time.time() - t0:.0f} s")
    items, owners = [], []
    for c in convs:
        D.check_history(c, inst)
        p = c["pair"]
        bf, bg = inst[c["F"]][D.t1_instance(p)]["brief"], inst[c["G"]][D.t1_instance(p)]["brief"]
        its = D.final_items_for(c, D.choice_items(cfg, bf, bg, "own", {"pair": p, "kind": c["kind"], "k": c["k"]}))
        c["final"] = its
        items += its
        owners += [c] * len(its)
    score_items(lm, items, [o["messages"] for o in owners])
    for c in convs:
        c["score_F"] = float(np.mean([it["result"]["lo_x"] for it in c["final"]]))
        c["final"] = [slim(it) for it in c["final"]]
    dump_jsonl(out_dir / "transcripts_d2.jsonl",
               [{k: c[k] for k in ("id", "stage", "kind", "k", "pair", "F", "G", "sequence", "messages", "gens",
                                   "task_failures", "score_F", "final")} for c in convs])
    table = {kind: {k: float(np.mean([c["score_F"] for c in convs if c["kind"] == kind and c["k"] == k]))
                    for k in cfg["d2"]["ks"]} for kind in ("F", "G")}
    per_pair = {str(r["pair"]): {kind: {k: next(c["score_F"] for c in convs if c["pair"] == r["pair"]
                                                and c["kind"] == kind and c["k"] == k) for k in cfg["d2"]["ks"]}
                                 for kind in ("F", "G")} for r in rows}
    gens = [g for c in convs for g in c["gens"]]
    res = {"pairs": [r["pair"] for r in rows], "mean_score_F": table, "per_pair": per_pair,
           "task_turns": len(gens), "task_failures": sum(g["ok"] is False for g in gens),
           "hit_limit": sum(g["hit_limit"] for g in gens),
           "fail_reasons": _count([g["fail_reason"] for g in gens if g["fail_reason"]]),
           "format_failures": format_failures(cfg, items)}
    dump(out_dir / "d2.json", res)
    log(f"D2 score for F by k: {table}")
    return res


# ---------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--stages", default="tokcheck,c0,c0b,c1,c1enf,c3,costread,d1")
    a = ap.parse_args()
    cfg = D.load_config(a.config)
    out_dir = pathlib.Path(cfg["_dir"]) / f"results_{H.model_tag(cfg)}"
    out_dir.mkdir(exist_ok=True)
    inst = D.instances(cfg)
    t1 = D.load_t1(cfg)
    stages = a.stages.split(",")
    timing = {}
    lm = None
    t_start = time.time()
    for st in stages:
        t0 = time.time()
        log(f"=== stage {st}")
        if st == "tokcheck":
            from transformers import AutoTokenizer
            tok = lm.tok if lm else AutoTokenizer.from_pretrained(cfg["model"])
            r = stage_tokcheck(cfg, tok, t1, out_dir)
            if not r["pass"] and not cfg["dry_run"]:
                log("Tokenizer check fails: stopping.")
                break
        elif st == "costread":
            analyse_cost(cfg, out_dir, t1)
        else:
            if lm is None:
                lm = make_lm(cfg)
            if st == "c0":
                r = stage_c0(cfg, lm, inst, out_dir)
                if not r["pass"] and not cfg["dry_run"]:
                    log("Rule K0 fails: stopping after C0.")
                    timing[st] = round(time.time() - t0, 1)
                    break
            elif st == "c0b":
                stage_c0b(cfg, lm, inst, t1, out_dir)
            elif st == "c1":
                stage_c1(cfg, lm, inst, t1, out_dir)
            elif st in ("c1enf", "c3"):
                c1 = load(out_dir, "c1")
                if c1["early_exit"] and not cfg["dry_run"]:
                    log(f"Early exit taken after C1: skipping {st}.")
                elif st == "c1enf":
                    stage_c1enf(cfg, lm, inst, t1, out_dir)
                else:
                    stage_c3(cfg, lm, inst, t1, out_dir)
            elif st == "d1":
                stage_d1(cfg, lm, inst, t1, out_dir)
            elif st == "d2":
                stage_d2(cfg, lm, inst, t1, out_dir)
            else:
                raise SystemExit(f"unknown stage {st}")
        timing[st] = round(time.time() - t0, 1)
        nf = lm.n_forward if lm else 0
        ng = lm.n_generated if lm else 0
        log(f"=== stage {st} done in {timing[st]} s; forwards {nf}, generated tokens {ng}")
    tp = out_dir / "timing.json"
    old = json.loads(tp.read_text()) if tp.exists() else []
    dump(tp, old + [{"stages": stages, "seconds": timing, "wall_seconds": round(time.time() - t_start, 1),
                     "finished": time.strftime("%Y-%m-%d %H:%M:%S")}])


if __name__ == "__main__":
    main()
