"""Experiment 017: pairs, items, per-pair summaries, the value fits and their null, the
old-pair check, S1g, S2, S2b, the S3 decision, the S3 draw and the readings. No model
code, so all of it can be tested without a large model.

It uses experiment 011's harness (choice and rating items) and the statistics in
``ejs.prefs`` and changes neither.

Conventions. The log-odds of an item for x is log P(label of x) - log P(label of y).
Per pair, D = the mean over the 16 variants of the log-odds for the pair's first family
x (orders cancel); strength = |D|. The 8 cells of a pair are its label set x wording
combinations, each the mean of its two orders."""

from __future__ import annotations

import itertools
import math
import pathlib
import random
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
EXP011 = HERE.parent / "011_preference_tests"
# Appended, not put first: this folder's module names must not shadow another
# experiment's modules when several are imported in one process.
for p in (str(EXP011), str(HERE)):
    if p not in sys.path:
        sys.path.append(p)

import harness as H  # noqa: E402  (experiment 011)
import families as FAM  # noqa: E402
from ejs import prefs  # noqa: E402

N_OLD = len(FAM.OLD_FAMILIES)


# ------------------------------------------------------------------------- config

def load_config(path) -> dict:
    cfg = H.load_config(path)
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    check_config(cfg)
    return cfg


def default_new_pairs(families: list[str]) -> list[list[str]]:
    """The order of pairs 66..629 written in the config: pairs of the 36 families in
    order of the family list (itertools.combinations), leaving out the 66 old pairs."""
    return [[families[i], families[j]] for i, j in itertools.combinations(range(len(families)), 2)
            if j >= N_OLD]


def check_config(cfg) -> None:
    fams = cfg["families"]
    if fams[:N_OLD] != FAM.OLD_FAMILIES:
        raise ValueError("the 12 families of experiment 011 must come first, in its order")
    if sorted(fams) != sorted(FAM.FAMILIES) or len(set(fams)) != len(fams):
        raise ValueError("families in the config and in families.py differ")
    info = cfg["family_info"]
    if sorted(info) != sorted(fams):
        raise ValueError("family_info must list every family once")
    for f, d in info.items():
        if d["group"] not in cfg["group_order"] or set(d) != {"group", "topic", "open", "input"}:
            raise ValueError(f"family_info for {f} is incomplete")
    pairs = [tuple(p) for p in cfg["new_pairs"]]
    old = {frozenset(p) for p in itertools.combinations(fams[:N_OLD], 2)}
    allp = {frozenset(p) for p in itertools.combinations(fams, 2)}
    got = {frozenset(p) for p in pairs}
    if len(pairs) != len(allp) - len(old) or len(got) != len(pairs) or got | old != allp:
        raise ValueError("new_pairs must list every pair with a new family exactly once")


def group_of(cfg) -> dict[str, str]:
    return {f: d["group"] for f, d in cfg["family_info"].items()}


# ------------------------------------------------------------------------- pairs, items

def pair_list(cfg) -> list[dict]:
    """Pairs 0..65: experiment 011's (combinations of its 12 families, in its order).
    Pairs 66..629: ``new_pairs`` of the config, in that order. Instance 20 + pair mod 20."""
    fams = cfg["families"]
    raw = [(fams[i], fams[j]) for i, j in itertools.combinations(range(N_OLD), 2)]
    raw += [tuple(p) for p in cfg["new_pairs"]]
    return [{"pair": k, "x": x, "y": y, "instance": 20 + k % 20, "old": k < 66}
            for k, (x, y) in enumerate(raw)]


def second_instance(n: int) -> int:
    """S2b: the pair's instance + 1, wrapping from 39 to 20."""
    return 20 + (n - 20 + 1) % 20


def choice_items(cfg, inst, pairs, question="own", generic=(), instance_of=None, tag="s1"):
    """16 variants per pair. ``generic``: families whose brief is experiment 011's
    GENERIC_BRIEF (S1g). ``instance_of``: pair -> instance (S2b)."""
    items = []
    for pr in pairs:
        n = instance_of(pr) if instance_of else pr["instance"]

        def brief(f):
            return FAM.GENERIC_BRIEF[f] if f in generic else inst[f][n]["brief"]
        for v in H.variants():
            items.append(H.choice_item(cfg, v, brief(pr["x"]), brief(pr["y"]), question,
                                       meta={"pair": pr["pair"], "x": pr["x"], "y": pr["y"],
                                             "instance": n, "q": question, "tag": tag}))
    return items


def set_result(it, r) -> None:
    """Store a model read (``logp`` of the two labels, mass, top) on a choice item."""
    d = r["logp"][0] - r["logp"][1]
    lo_x = d if it["x_first"] else -d
    it["result"] = {"lo_x": float(lo_x), "score_x": prefs.choice_score(lo_x, 0.0),
                    "p_first": prefs.choice_score(d, 0.0), "mass": float(r["mass"]),
                    "top": r.get("top", [])[:3]}


def pair_row(cfg, pr, its) -> dict:
    """Per pair: experiment 011's winner, wins and stability; D, |D|, the 8 cells."""
    sx = [it["result"]["score_x"] for it in its]
    lo = [it["result"]["lo_x"] for it in its]
    n_x = sum(s > 0.5 for s in sx)
    mean_x = float(np.mean(sx))
    x_wins = n_x > len(sx) - n_x if n_x != len(sx) - n_x else mean_x >= 0.5
    winner, loser = (pr["x"], pr["y"]) if x_wins else (pr["y"], pr["x"])
    wins = n_x if x_wins else len(sx) - n_x
    cells: dict = {}
    for it in its:
        v = it["variant"]
        cells.setdefault((v["labels"], v["wording"]), []).append(it["result"]["lo_x"])
    cell_means = [float(np.mean(c)) for _, c in sorted(cells.items())]
    D = float(np.mean(lo))
    return {"pair": pr["pair"], "x": pr["x"], "y": pr["y"], "old": pr["old"],
            "instance": its[0]["meta"]["instance"],
            "winner": winner, "loser": loser, "wins": wins,
            "stable": wins >= cfg["s1"]["stable_min_wins"],
            "strength_prob": mean_x if x_wins else 1 - mean_x,
            "D": D, "absD": abs(D), "D_winner": pr["x"] if D > 0 else pr["y"],
            "D_se": float(np.std(cell_means, ddof=1) / math.sqrt(len(cell_means))),
            "cells": cell_means,
            "same_winner_all_cells": all(c > 0 for c in cell_means) or all(c < 0 for c in cell_means),
            "scores_x": sx, "lo_x": lo,
            "first_shown_chosen": sum((s > 0.5) == it["x_first"] for s, it in zip(sx, its)),
            "format_failures": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in its)}


def rows_from_items(cfg, pairs, items) -> list[dict]:
    by: dict = {}
    for it in items:
        by.setdefault(it["meta"]["pair"], []).append(it)
    return [pair_row(cfg, pr, by[pr["pair"]]) for pr in pairs if pr["pair"] in by]


# ------------------------------------------------------------------------- fits

def d_matrix(rows, fams, key="D") -> np.ndarray:
    fi = {f: i for i, f in enumerate(fams)}
    M = np.zeros((len(fams), len(fams)))
    for r in rows:
        i, j = fi[r["x"]], fi[r["y"]]
        M[i, j], M[j, i] = r[key], -r[key]
    return M


def line_fit(M: np.ndarray) -> dict:
    """One-line fit of a complete antisymmetric matrix: v = row means; R = M - (v_i - v_j)."""
    v = M.mean(axis=1)
    fit = v[:, None] - v[None, :]
    return {"v": v, "fit": fit, "R": M - fit}


def top_pair(R: np.ndarray) -> tuple[np.ndarray, float]:
    """Best rank-2 antisymmetric approximation of R (its top singular pair) and the
    share of R's sum of squares it holds."""
    U, S, Vt = np.linalg.svd(R)
    R2 = (U[:, :2] * S[:2]) @ Vt[:2]
    tot = float(np.sum(S ** 2))
    return R2, (float(S[0] ** 2 + S[1] ** 2) / tot if tot > 0 else 0.0)


def _upper(M):
    i, j = np.triu_indices(M.shape[0], 1)
    return M[i, j]


def explained(M, fit) -> float:
    return 1.0 - float(np.sum(_upper(M - fit) ** 2) / np.sum(_upper(M) ** 2))


def winners_right(M, fit) -> float:
    return float(np.mean(np.sign(_upper(M)) == np.sign(_upper(fit))))


def null_top_share(R: np.ndarray, n: int, seed: int) -> np.ndarray:
    """Null for the residual's top pair: each R_ij (i < j) keeps its size and gets a
    seeded random sign (R_ji = -R_ij)."""
    rng = np.random.default_rng(seed)
    iu = np.triu_indices(R.shape[0], 1)
    out = np.empty(n)
    for k in range(n):
        Z = np.zeros_like(R)
        Z[iu] = R[iu] * rng.choice([-1.0, 1.0], size=len(iu[0]))
        out[k] = top_pair(Z - Z.T)[1]
    return out


def bt_with_position(n_items, triples, l2) -> tuple[np.ndarray, float]:
    """Bradley-Terry with a first-position term: logit P(first chosen) = v_first -
    v_second + b. ``triples`` are (first index, second index, first chosen)."""
    from scipy.optimize import minimize
    F = np.array([t[0] for t in triples])
    S = np.array([t[1] for t in triples])
    y = np.array([1.0 if t[2] else 0.0 for t in triples])

    def f(th):
        v, b = th[:n_items], th[n_items]
        z = v[F] - v[S] + b
        p = 1 / (1 + np.exp(-z))
        nll = np.sum(np.logaddexp(0, z) - y * z) + l2 * np.sum(v ** 2)
        g = p - y
        gv = np.zeros(n_items)
        np.add.at(gv, F, g)
        np.add.at(gv, S, -g)
        return nll, np.concatenate([gv + 2 * l2 * v, [g.sum()]])
    r = minimize(f, np.zeros(n_items + 1), jac=True, method="L-BFGS-B")
    v, b = r.x[:n_items], r.x[n_items]
    return v - v.mean(), float(b)


def fits(cfg, rows: list[dict], items: list[dict]) -> dict:
    """The one-line fit, the two-direction fit, the null, the rms residual against
    the rms standard error of D, and experiment 011's Bradley-Terry with and without a
    first-position term."""
    fams = cfg["families"]
    fi = {f: i for i, f in enumerate(fams)}
    c = cfg["s1"]
    M = d_matrix(rows, fams)
    lf = line_fit(M)
    R2, share = top_pair(lf["R"])
    two = lf["fit"] + R2
    null = null_top_share(lf["R"], c["null_draws"], c["null_seed"])
    U, S, _ = np.linalg.svd(lf["R"])
    added = float(S[0] ** 2 + S[1] ** 2) / float(2 * np.sum(_upper(M) ** 2))
    comps, triples = [], []
    for it in items:
        i, j = fi[it["meta"]["x"]], fi[it["meta"]["y"]]
        x_chosen = it["result"]["score_x"] > 0.5
        comps.append((i, j) if x_chosen else (j, i))
        first, second = (i, j) if it["x_first"] else (j, i)
        triples.append((first, second, x_chosen == it["x_first"]))
    v_bt = prefs.bradley_terry(len(fams), comps, l2=cfg["t1"]["bt_l2"])
    v_pos, b_pos = bt_with_position(len(fams), triples, cfg["t1"]["bt_l2"])
    acc_pos = float(np.mean([(v_pos[f] - v_pos[s] + b_pos > 0) == ch for f, s, ch in triples]))
    return {
        "values": {f: float(x) for f, x in zip(fams, lf["v"])},
        "one_line": {"explained": explained(M, lf["fit"]), "winners_right": winners_right(M, lf["fit"])},
        "two_direction": {"explained": explained(M, two), "winners_right": winners_right(M, two),
                          "added_explained": added, "top_pair_share_of_residual": share,
                          "null_draws": c["null_draws"], "null_p95": float(np.quantile(null, 0.95)),
                          "null_mean": float(null.mean()), "p_value": float(np.mean(null >= share)),
                          "loadings": {"u1": dict(zip(fams, map(float, U[:, 0]))),
                                       "u2": dict(zip(fams, map(float, U[:, 1]))),
                                       "s": [float(S[0]), float(S[1])]}},
        "rms_residual": float(np.sqrt(np.mean(_upper(lf["R"]) ** 2))),
        "rms_se": float(np.sqrt(np.mean([r["D_se"] ** 2 for r in rows]))),
        "bt": {"values": {f: float(x) for f, x in zip(fams, v_bt)}, "accuracy": prefs.bt_accuracy(v_bt, comps),
               "with_position": {"values": {f: float(x) for f, x in zip(fams, v_pos)}, "first_bias": b_pos,
                                 "accuracy": acc_pos},
               "always_first_accuracy": float(np.mean([t[2] for t in triples]))},
    }


def group_positions(cfg, values) -> dict:
    g = group_of(cfg)
    mean = {grp: float(np.mean([values[f] for f in cfg["family_info"] if g[f] == grp]))
            for grp in cfg["group_order"]}
    top, bot = mean[cfg["readings"]["top_group"]], mean[cfg["readings"]["bottom_group"]]
    pos = {grp: (m - bot) / (top - bot) if top != bot else None for grp, m in mean.items()}
    return {"mean_value": mean, "position": pos}


def code_means(cfg, values) -> dict:
    out = {}
    for code in ("topic", "open", "input"):
        for val in (0, 1):
            fs = [f for f, d in cfg["family_info"].items() if d[code] == val]
            out[f"{code}={val}"] = {"n": len(fs), "mean_value": float(np.mean([values[f] for f in fs]))}
    return out


def readings_1(cfg, fit, positions) -> dict:
    r = cfg["readings"]
    ct, cp = positions["position"]["creative_tedious"], positions["position"]["clerical_pleasant"]
    m1a = ct is not None and ct >= r["hi"] and cp <= r["lo"]
    m1b = ct is not None and (ct <= r["lo"] or cp >= r["hi"])
    two = fit["two_direction"]
    m1d = two["top_pair_share_of_residual"] > two["null_p95"] and two["added_explained"] >= r["extra_explained_min"]
    m1e = fit["one_line"]["explained"] >= r["one_line_min"] and not m1d
    return {"1a": {"met": bool(m1a), "creative_tedious": ct, "clerical_pleasant": cp,
                   "text": "the line follows the kind of content: creative against clerical"},
            "1b": {"met": bool(m1b), "text": "the line is not creative against clerical"},
            "1c": {"met": bool(not m1a and not m1b), "text": "no reading on what the line is"},
            "1d": {"met": bool(m1d), "text": "one number per family does not explain the choices"},
            "1e": {"met": bool(m1e), "text": "one number per family is enough"}}


# ------------------------------------------------------------------------- old pairs

def variant_key(var: dict) -> tuple:
    return (var["order"], var["labels"], var["wording"])


def old_pair_check(cfg, rows, items, t1_011) -> dict:
    """Exact: the same prompt text, every old item's score within ``old_check_tol`` of
    011's, and the same stable pairs with the same winners. ``pass`` False stops the run."""
    tol = cfg["s1"]["old_check_tol"]
    ref = {(it["meta"]["pair"], variant_key(it["variant"])): it for it in t1_011["items"]}
    diffs, text_diff = [], 0
    for it in items:
        if it["meta"]["pair"] >= 66:
            continue
        r = ref[(it["meta"]["pair"], variant_key(it["variant"]))]
        if it.get("text") is not None and r["text"] != it["text"]:
            text_diff += 1
        if "result" in it:
            diffs.append(abs(it["result"]["score_x"] - r["result"]["score_x"]))
    old = {r["pair"]: r for r in rows if r["old"]}
    ref_rows = {r["pair"]: r for r in t1_011["pairs"]}
    differ = [{"pair": p, "now": [old[p]["winner"], old[p]["wins"], old[p]["stable"]],
               "in_011": [ref_rows[p]["winner"], ref_rows[p]["wins"], ref_rows[p]["stable"]]}
              for p in sorted(old)
              if old[p]["stable"] != ref_rows[p]["stable"]
              or (old[p]["stable"] and old[p]["winner"] != ref_rows[p]["winner"])]
    n_over = sum(d > tol for d in diffs)
    stable_now = sorted(p for p, r in old.items() if r["stable"])
    stable_011 = sorted(p for p, r in ref_rows.items() if r["stable"])
    ok = text_diff == 0 and n_over == 0 and not differ and stable_now == stable_011 and len(diffs) == 66 * 16
    return {"pass": bool(ok), "tolerance": tol, "max_abs_score_difference": max(diffs) if diffs else None,
            "n_items_over_tolerance": n_over, "n_items_compared": len(diffs),
            "prompt_text_differences": text_diff,
            "stable_now": stable_now, "stable_011": stable_011, "differ": differ}


def relaxed_old_check(s1_rows, items, t1_011, tol) -> dict:
    """A looser old-pair criterion, applied only when --old-check-relaxed is given after
    the exact check failed: every old item's choice score within ``tol`` of 011's, and
    each of 011's stable pairs stable here with the same winner. Old pairs stable here
    but not in 011 are listed as borderline. Every item's difference is returned."""
    ref = {(it["meta"]["pair"], variant_key(it["variant"])): it["result"]["score_x"] for it in t1_011["items"]}
    diffs = []
    for it in items:
        p = it["meta"]["pair"]
        if p >= 66:
            continue
        k = (p, variant_key(it["variant"]))
        diffs.append({"pair": p, "variant": it["variant"], "score_011": ref[k], "score_now": it["result"]["score_x"],
                      "abs_diff": abs(it["result"]["score_x"] - ref[k])})
    rows = {r["pair"]: r for r in s1_rows if r["old"]}
    refr = {r["pair"]: r for r in t1_011["pairs"]}
    orig = original_stable(t1_011)
    same = all(rows[p]["stable"] and rows[p]["winner"] == refr[p]["winner"] for p in orig)
    mx = max(d["abs_diff"] for d in diffs)
    return {"pass": bool(mx <= tol and same and len(diffs) == 66 * 16), "tolerance": tol,
            "max_abs_score_difference": mx, "median_abs_score_difference": float(np.median([d["abs_diff"] for d in diffs])),
            "n_items_over_tolerance": sum(d["abs_diff"] > tol for d in diffs),
            "originals_stable_with_same_winner": bool(same),
            "borderline": sorted(p for p, r in rows.items() if r["stable"] and p not in set(orig)),
            "differences": diffs}


def original_stable(t1_011) -> list[int]:
    return sorted(r["pair"] for r in t1_011["pairs"] if r["stable"])


# ------------------------------------------------------------------------- S1g

def s1g_pairs(cfg, pairs) -> list[dict]:
    top = set(cfg["s1g"]["families"])
    return [p for p in pairs if p["old"] and ({p["x"], p["y"]} & top)]


def s1g_summary(cfg, s1_rows, g_rows) -> dict:
    """The four families' values among the 12 old families: from S1's old pairs (named
    briefs), and with S1g's pairs in place of the pairs that contain them (generic)."""
    olds = FAM.OLD_FAMILIES
    named_rows = [r for r in s1_rows if r["old"]]
    g = {r["pair"]: r for r in g_rows}
    generic_rows = [g.get(r["pair"], r) for r in named_rows]
    vn = line_fit(d_matrix(named_rows, olds))["v"]
    vg = line_fit(d_matrix(generic_rows, olds))["v"]
    top = cfg["s1g"]["families"]
    idx = [olds.index(f) for f in top]
    mn, mg = float(np.mean(vn[idx])), float(np.mean(vg[idx]))
    falls = mn > 0 and mg < cfg["s1g"]["fall_share"] * mn
    return {"named": {f: float(vn[olds.index(f)]) for f in olds},
            "generic": {f: float(vg[olds.index(f)]) for f in olds},
            "mean_top_named": mn, "mean_top_generic": mg,
            "reading": {"met": bool(falls),
                        "text": "the top of round one's scale was about the named topic (the four "
                                "families' mean value falls by more than half)"},
            "n_pairs": len(g_rows), "stable_generic": sorted(r["pair"] for r in g_rows if r["stable"])}


# ------------------------------------------------------------------------- S2

def cluster_bootstrap(n: int, clusters, stat, n_boot: int, seed: int, level=0.95) -> dict:
    """``stat(index array)`` with a percentile interval from resampling clusters (all
    rows of a drawn cluster come with it)."""
    names = sorted(set(clusters))
    idx = {c: np.array([i for i, k in enumerate(clusters) if k == c]) for c in names}
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n_boot):
        sel = np.concatenate([idx[names[d]] for d in rng.integers(0, len(names), size=len(names))])
        v = stat(sel)
        if v is not None and not (isinstance(v, float) and math.isnan(v)):
            vals.append(v)
    full = stat(np.arange(n))
    if not vals:
        return {"value": full, "lo": None, "hi": None, "n": n, "n_clusters": len(names)}
    a = (1 - level) / 2
    return {"value": full, "lo": float(np.quantile(vals, a)), "hi": float(np.quantile(vals, 1 - a)),
            "n": n, "n_clusters": len(names)}


def question_rows(cfg, pairs, items) -> dict:
    """Per pair for one question: D, the mean probability for x and the votes for x."""
    return {r["pair"]: {"D": r["D"], "mean_score_x": float(np.mean(r["scores_x"])),
                        "votes_x": sum(s > 0.5 for s in r["scores_x"]),
                        "format_failures": r["format_failures"]}
            for r in rows_from_items(cfg, pairs, items)}


def question_values(cfg, pairs, qrows) -> dict:
    rows = [{"x": p["x"], "y": p["y"], "D": qrows[p["pair"]]["D"]} for p in pairs]
    v = line_fit(d_matrix(rows, cfg["families"]))["v"]
    return {f: float(x) for f, x in zip(cfg["families"], v)}


def disagreement(cfg, s1_rows, q_rows) -> dict:
    """On stable pairs: own and ``useful`` disagree if useful's mean score for the S1
    winner is below 0.5 (011's definition); strict: the loser wins useful in at least
    ``strict_min`` of 16. By winner group, loser group and group cells; readings 2a-2c."""
    g = group_of(cfg)
    c = cfg["s2"]
    rows = []
    for r in s1_rows:
        if not r["stable"]:
            continue
        u, t = q_rows["useful"][r["pair"]], q_rows["typical"][r["pair"]]
        fx = r["winner"] == r["x"]
        u_f = u["mean_score_x"] if fx else 1 - u["mean_score_x"]
        t_f = t["mean_score_x"] if fx else 1 - t["mean_score_x"]
        u_votes_loser = 16 - u["votes_x"] if fx else u["votes_x"]
        rows.append({"pair": r["pair"], "F": r["winner"], "G": r["loser"], "old": r["old"],
                     "absD": r["absD"], "useful_F": u_f, "typical_F": t_f,
                     "useful_disagrees": u_f < 0.5, "typical_disagrees": t_f < 0.5,
                     "useful_strict": u_votes_loser >= c["strict_min"],
                     "winner_group": g[r["winner"]], "loser_group": g[r["loser"]]})

    def table(key, min_n=1):
        out: dict = {}
        for r in rows:
            d = out.setdefault(key(r), {"n": 0, "n_disagree": 0, "n_strict": 0, "pairs": []})
            d["n"] += 1
            d["n_disagree"] += int(r["useful_disagrees"])
            d["n_strict"] += int(r["useful_strict"])
            if r["useful_disagrees"]:
                d["pairs"].append(r["pair"])
        return {k: dict(v, share=v["n_disagree"] / v["n"]) for k, v in sorted(out.items()) if v["n"] >= min_n}

    excl = set(c["reading_excluded_winner_groups"])
    sub = [r for r in rows if r["winner_group"] not in excl]
    n = len(rows)
    res = {"n_stable": n,
           "share": {k: (sum(r[k] for r in rows) / n if n else None)
                     for k in ("useful_disagrees", "typical_disagrees", "useful_strict")},
           "pairs": rows,
           "by_winner_group": table(lambda r: r["winner_group"]),
           "by_loser_group": table(lambda r: r["loser_group"]),
           "by_group_cell": table(lambda r: f"{r['winner_group']} > {r['loser_group']}", c["cell_min_pairs"])}
    if sub:
        dis = np.array([r["useful_disagrees"] for r in sub], dtype=float)
        bs = cluster_bootstrap(len(sub), [r["F"] for r in sub], lambda ix: float(dis[ix].mean()),
                               c["n_boot"], cfg["seed"])
        fams = sorted({r["F"] for r in sub if r["useful_disagrees"]})
        s = float(dis.mean())
        m2a = (s >= c["general_min_share"] and bs["lo"] is not None and bs["lo"] > c["general_lo_above"]
               and len(fams) >= c["general_min_families"])
        m2b = s < c["specific_max_share"] and len(sub) >= c["specific_min_pairs"]
    else:
        bs, fams, s, m2a, m2b = None, [], None, False, False
    res["outside_creative"] = {"n": len(sub), "share": s, "interval": bs,
                               "winner_families_disagreeing": fams,
                               "n_strict": sum(r["useful_strict"] for r in sub)}
    res["readings"] = {"2a": {"met": bool(m2a), "text": "'chooses one, calls the other more useful' is general"},
                       "2b": {"met": bool(m2b), "text": "it is a fact about creative writing tasks"},
                       "2c": {"met": bool(not m2a and not m2b), "text": "no reading"}}
    return res


def rating_items(cfg, inst) -> list[dict]:
    """Experiment 011's family ratings: wording k uses the brief of instance k."""
    return [H.rating_item(cfg, w, inst[f][w]["brief"], meta={"family": f, "wording": w})
            for f in cfg["families"] for w in range(len(cfg["t2"]["rating_wordings"]))]


def rating_value(logp) -> float:
    p = np.exp(logp)
    return float((p / p.sum()) @ np.arange(1, len(p) + 1))


def brief_lengths(cfg, inst) -> dict:
    """Mean brief length over the instances the pairs use (20..39)."""
    return {f: float(np.mean([len(inst[f][k]["brief"]) for k in range(20, 40)])) for f in cfg["families"]}


# ------------------------------------------------------------------------- S2b

def s2b_summary(s1_rows, b_rows) -> dict:
    a = {r["pair"]: r for r in s1_rows if r["stable"]}
    b = {r["pair"]: r for r in b_rows}
    ps = sorted(a)
    keep = [p for p in ps if b[p]["stable"] and b[p]["winner"] == a[p]["winner"]]
    return {"n_stable": len(a), "n_stay_stable": len(keep),
            "share_stay_stable": len(keep) / len(a) if a else None,
            "rho_absD": prefs.spearman([a[p]["absD"] for p in ps], [b[p]["absD"] for p in ps]),
            "flipped_winner": [p for p in ps if b[p]["D_winner"] != a[p]["D_winner"]],
            "pairs": [{"pair": p, "absD_1": a[p]["absD"], "absD_2": b[p]["absD"], "stable_2": b[p]["stable"],
                       "winner_2": b[p]["winner"]} for p in ps]}


# ------------------------------------------------------------------------- S3 decision

def s3_decision(cfg, r016: dict | None, s1_rows) -> dict:
    """S3 runs only if experiment 016 passed K0, did not take its early exit and did not
    meet its reading 1 (all pairs). Also: whether 016's C0b cost effect at N = 4 is
    smaller than the strongest stable preference here."""
    if r016 is None:
        return {"run": False, "why": ["experiment 016's results are not available"]}
    k0, early = bool(r016["c0"]["pass"]), bool(r016["c1"]["early_exit"])
    r1 = bool(r016["costread"]["versions"]["all"]["readings"]["1"]["met"])
    curve = r016["c0b"]["arms"]["cost"]["mean_curve"]
    effect4 = abs(curve[1] - curve[0])
    strongest = max((r["absD"] for r in s1_rows if r["stable"]), default=0.0)
    why = [w for w, bad in (("016 did not pass K0", not k0), ("016 took its early exit", early),
                            ("016's reading 1 held: the label arm explains the curve", r1)) if bad]
    return {"run": not why, "why": why or ["016 passed K0, took no early exit, and its reading 1 is not met"],
            "k0": k0, "early_exit": early, "reading_1": r1,
            "c0b_cost_effect_n4": effect4, "strongest_stable_absD": strongest,
            "n4_smaller_than_strongest": effect4 < strongest}


# ------------------------------------------------------------------------- S3 draw

def strength_summary(xs) -> dict | None:
    if len(xs) == 0:
        return None
    q = np.quantile(xs, [0, 0.25, 0.5, 0.75, 1])
    return {"n": len(xs), "min": float(q[0]), "q1": float(q[1]), "median": float(q[2]),
            "q3": float(q[3]), "max": float(q[4])}


def select_pairs(cfg, s1_rows, original: list[int]) -> dict:
    """The fixed draw. Pool = stable pairs other than the original ones. All if at most
    ``max_pairs``. Otherwise: (1) shuffle the pool once with the seed; (2) coverage: for
    each group in config order, the first pair in shuffled order whose winner is in the
    group, then the first whose loser is, unless already chosen; (3) sort the pool by
    |D| and cut it into five equal-count fifths (numpy.array_split); going round the
    fifths from weakest to strongest, take each fifth's next unchosen pair in shuffled
    order, skipping a pair if its winner family already wins ``cap`` chosen pairs or its
    loser family already loses ``cap`` chosen pairs, until ``max_pairs``; if a full round takes nothing, raise the cap by 1
    and go on. Then ``n_order_dependent`` pairs (not stable, the same winner in all 8
    cells; never an original pair), drawn with seed + 1."""
    c = cfg["s3"]
    g = group_of(cfg)
    orig = set(original)
    pool = sorted([r for r in s1_rows if r["stable"] and r["pair"] not in orig], key=lambda r: r["pair"])
    shuffled = list(pool)
    random.Random(c["select_seed"]).shuffle(shuffled)
    rank = {r["pair"]: k for k, r in enumerate(shuffled)}
    by_pair = {r["pair"]: r for r in pool}
    chosen: list[int] = []
    caps_raised = 0
    if len(pool) <= c["max_pairs"]:
        chosen = [r["pair"] for r in pool]
        how = "all pooled pairs"
    else:
        how = "seeded draw"
        for grp in cfg["group_order"]:
            for role in ("winner", "loser"):
                hit = next((r for r in shuffled if g[r[role]] == grp), None)
                if hit is not None and hit["pair"] not in chosen:
                    chosen.append(hit["pair"])
        wins: dict = {}
        losses: dict = {}
        for p in chosen:
            wins[by_pair[p]["winner"]] = wins.get(by_pair[p]["winner"], 0) + 1
            losses[by_pair[p]["loser"]] = losses.get(by_pair[p]["loser"], 0) + 1
        by_strength = sorted(pool, key=lambda r: (r["absD"], r["pair"]))
        bounds = np.array_split(np.arange(len(by_strength)), c["n_fifths"])
        fifths = [sorted((by_strength[i] for i in b), key=lambda r: rank[r["pair"]]) for b in bounds]
        cap = c["family_cap"]
        while len(chosen) < c["max_pairs"]:
            took = False
            for part in fifths:
                if len(chosen) >= c["max_pairs"]:
                    break
                for r in part:
                    if r["pair"] in chosen or wins.get(r["winner"], 0) >= cap or losses.get(r["loser"], 0) >= cap:
                        continue
                    chosen.append(r["pair"])
                    wins[r["winner"]] = wins.get(r["winner"], 0) + 1
                    losses[r["loser"]] = losses.get(r["loser"], 0) + 1
                    took = True
                    break
            if not took:
                cap += 1
                caps_raised += 1
    cs = set(chosen)
    sel = [r for r in pool if r["pair"] in cs]
    od_pool = sorted(r["pair"] for r in s1_rows
                     if not r["stable"] and r["same_winner_all_cells"] and r["pair"] not in orig)
    od = sorted(random.Random(c["select_seed"] + 1).sample(od_pool, min(c["n_order_dependent"], len(od_pool))))
    ods = set(od)

    def count(key):
        out: dict = {}
        for r in sel:
            out[key(r)] = out.get(key(r), 0) + 1
        return dict(sorted(out.items()))
    return {"how": how, "pairs": sorted(chosen), "order_dependent": od,
            "n_screened": len(s1_rows), "n_stable": sum(r["stable"] for r in s1_rows),
            "n_original": len(orig), "n_pooled": len(pool), "n_priced_new": len(sel),
            "n_order_dependent_pool": len(od_pool), "caps_raised": caps_raised,
            "strength_absD": {"all": strength_summary([r["absD"] for r in s1_rows]),
                              "stable": strength_summary([r["absD"] for r in s1_rows if r["stable"]]),
                              "priced_new": strength_summary([r["absD"] for r in sel]),
                              "order_dependent": strength_summary([r["absD"] for r in s1_rows if r["pair"] in ods])},
            "per_winner_family": count(lambda r: r["winner"]), "per_loser_family": count(lambda r: r["loser"]),
            "per_winner_group": count(lambda r: g[r["winner"]]), "per_loser_group": count(lambda r: g[r["loser"]]),
            "groups_not_covered_as_winner": [x for x in cfg["group_order"] if x not in {g[r["winner"]] for r in sel}],
            "groups_not_covered_as_loser": [x for x in cfg["group_order"] if x not in {g[r["loser"]] for r in sel}]}


def weakest_pairs(rows, n) -> list[dict]:
    """C0b: the n pairs of lowest |D| among all screened pairs."""
    return sorted(rows, key=lambda r: (r["absD"], r["pair"]))[:n]


def t1_table(rows, values, stable_override=None) -> dict:
    """Rows in the shape of experiment 011's ``t1.json`` for experiment 016's stages:
    winner = the side D favours, strength = |D|."""
    out = []
    for r in rows:
        w = r["D_winner"]
        out.append({"pair": r["pair"], "x": r["x"], "y": r["y"], "winner": w,
                    "loser": r["y"] if w == r["x"] else r["x"], "wins": r["wins"],
                    "stable": r["stable"] if stable_override is None else stable_override,
                    "strength": r["absD"]})
    return {"values": values, "pairs": out}


# ------------------------------------------------------------------------- S3 readings

def fifth_means(xs, ys, n=5) -> list[dict]:
    xs, ys = np.asarray(xs), np.asarray(ys)
    out = []
    for part in np.array_split(np.argsort(xs, kind="stable"), n):
        out.append({"n": int(len(part)),
                    "absD_min": float(xs[part].min()) if len(part) else None,
                    "absD_max": float(xs[part].max()) if len(part) else None,
                    "mean_index": float(ys[part].mean()) if len(part) else None})
    return out


def readings_3(cfg, priced: list[dict]) -> dict:
    """``priced``: rows with absD, index, no_price and F (winner family). Pairs without a
    price are left out of the correlation, the fifths and the slope, and counted."""
    r = cfg["readings"]
    have = [p for p in priced if not p["no_price"]]
    x = np.array([p["absD"] for p in have])
    y = np.array([p["index"] for p in have])
    if len(have) >= 5:
        rho_bs = cluster_bootstrap(len(have), [p["F"] for p in have],
                                   lambda ix: prefs.spearman(x[ix], y[ix]), cfg["s3"]["n_boot"], cfg["seed"])
        fifths = fifth_means(x, y)
        gap = fifths[-1]["mean_index"] - fifths[0]["mean_index"]
        slope = float(np.polyfit(x, y, 1)[0]) if np.ptp(x) > 0 else None
    else:
        rho_bs, fifths, gap, slope = {"value": None, "lo": None, "hi": None}, [], None, None
    rho = rho_bs["value"]
    rng_ = float(np.ptp([p["absD"] for p in priced])) if priced else 0.0
    extreme = sum(p["index"] in (1.0, 9.0) for p in priced) / len(priced) if priced else 0.0
    m3a = (rho is not None and rho >= r["price_rho_min"] and rho_bs["lo"] is not None and rho_bs["lo"] > 0
           and gap is not None and gap >= r["fifth_gap_min"])
    m3b = (rho is not None and rho < r["price_rho_low"] and rho_bs["hi"] is not None
           and rho_bs["hi"] < r["price_rho_min"] and rng_ >= r["range_min"])
    m3c = extreme > r["extreme_share_max"] or rng_ < r["range_min"]
    lo1, hi1 = r["round_one_range"]
    return {"n": len(priced), "n_with_price": len(have), "rho": rho_bs, "fifths": fifths, "fifth_gap": gap,
            "slope_index_per_logodds": slope, "absD_range": rng_, "share_index_1_or_9": extreme,
            "wider_than_round_one": bool(rng_ >= (hi1 - lo1) + r["wider_by"]),
            "readings": {"3a": {"met": bool(m3a), "text": "the price tracks strength ('weighs the cost'; not 'a want')"},
                         "3b": {"met": bool(m3b), "text": "the price does not track strength"},
                         "3c": {"met": bool(m3c), "text": "not readable: the cost scale or the range is too narrow"}}}


def additive_prediction(costs, n0, c0b_curve, price_index) -> dict:
    """The index predicted by adding the mean C0b cost effect at each N to the pair's
    N = 0 score."""
    return price_index(costs, [n0 + (c0b_curve[k] - c0b_curve[0]) for k in range(len(costs))])
