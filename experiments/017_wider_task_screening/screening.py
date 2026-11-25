"""Experiment 017: pairs, choice items, stability, the value fits, the old-pair check,
S2's summaries and the selection of pairs for S3. No model code, so all of it can be
tested without a large model.

It uses experiment 011's harness (choice and rating items) and the statistics in
``ejs.prefs`` and changes neither."""

from __future__ import annotations

import itertools
import math
import pathlib
import random
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
EXP011 = HERE.parent / "011_preference_tests"
# Appended, not put first: this folder's module names (families, screening, run) must
# not shadow another experiment's ``run`` when several test files share one process.
for p in (str(EXP011), str(HERE)):
    if p not in sys.path:
        sys.path.append(p)

import harness as H  # noqa: E402  (experiment 011)
import families as FAM  # noqa: E402
from ejs import prefs  # noqa: E402

QUESTIONS_S2 = ["useful", "typical"]


# ------------------------------------------------------------------------- config

def load_config(path) -> dict:
    cfg = H.load_config(path)
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    check_config(cfg)
    return cfg


def check_config(cfg) -> None:
    fams = cfg["families"]
    if fams[:len(FAM.OLD_FAMILIES)] != FAM.OLD_FAMILIES:
        raise ValueError("the 12 families of experiment 011 must come first, in its order")
    if sorted(fams) != sorted(FAM.FAMILIES) or len(set(fams)) != len(fams):
        raise ValueError("families in the config and in families.py differ")
    grouped = [f for g in cfg["groups"].values() for f in g]
    if sorted(grouped) != sorted(fams):
        raise ValueError("every family must be in exactly one group")


def family_group(cfg) -> dict[str, str]:
    return {f: g for g, fs in cfg["groups"].items() for f in fs}


# ------------------------------------------------------------------------- pairs

def pair_list(families: list[str], n_old: int) -> list[dict]:
    """All pairs of ``families``. Pairs 0..65 are experiment 011's pairs, in its order
    (both families among the first ``n_old``); the rest follow in order of the full
    list. ``x`` is the family listed earlier. Instance = 20 + pair mod 20, as in 011,
    so experiment 016's ``t1_instance`` rule holds for every pair."""
    out = []
    for i, j in itertools.combinations(range(n_old), 2):
        out.append((i, j))
    for i, j in itertools.combinations(range(len(families)), 2):
        if j >= n_old:
            out.append((i, j))
    return [{"pair": k, "x": families[i], "y": families[j], "instance": 20 + k % 20,
             "old": j < n_old} for k, (i, j) in enumerate(out)]


def s1_items(cfg, inst, pairs) -> list[dict]:
    items = []
    for pr in pairs:
        n = pr["instance"]
        for v in H.variants():
            items.append(H.choice_item(cfg, v, inst[pr["x"]][n]["brief"], inst[pr["y"]][n]["brief"],
                                       cfg["t1"]["question"],
                                       meta={"pair": pr["pair"], "x": pr["x"], "y": pr["y"],
                                             "instance": n}))
    return items


def pair_row(cfg, pr, its) -> dict:
    """Experiment 011's per-pair summary: winner by count (ties by mean score), wins,
    stable, strength = mean score of the winner over the 16 variants."""
    sx = [it["result"]["score_x"] for it in its]
    n_x = sum(s > 0.5 for s in sx)
    mean_x = float(np.mean(sx))
    if n_x != len(sx) - n_x:
        x_wins = n_x > len(sx) - n_x
    else:
        x_wins = mean_x >= 0.5
    winner, loser = (pr["x"], pr["y"]) if x_wins else (pr["y"], pr["x"])
    wins = n_x if x_wins else len(sx) - n_x
    return {"pair": pr["pair"], "x": pr["x"], "y": pr["y"], "old": pr["old"],
            "instance": pr["instance"], "winner": winner, "loser": loser, "wins": wins,
            "stable": wins >= cfg["s1"]["stable_min_wins"],
            "strength": mean_x if x_wins else 1 - mean_x,
            "scores_x": sx,
            "first_shown_chosen": sum((s > 0.5) == it["x_first"] for s, it in zip(sx, its)),
            "format_failures": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in its)}


def comparisons(rows, fam_index) -> list[tuple[int, int]]:
    """Every binary choice as (winner index, loser index)."""
    out = []
    for r in rows:
        i, j = fam_index[r["x"]], fam_index[r["y"]]
        out += [(i, j) if s > 0.5 else (j, i) for s in r["scores_x"]]
    return out


# ------------------------------------------------------------------------- fits

def skew_logit(v, a, b, i, j):
    """Log-odds that i is chosen over j in the two-dimensional fit."""
    return v[i] - v[j] + a[i] * b[j] - a[j] * b[i]


def fit_2d(n_items: int, comps: list[tuple[int, int]], l2: float, seed: int,
           restarts: int = 5) -> dict:
    """Bradley-Terry plus a rank-2 skew-symmetric term (one extra direction):
    logit P(i over j) = v_i - v_j + a_i b_j - a_j b_i. A one-dimensional value scale is
    the case a = b = 0; the extra term can express choices no single line can (cycles).
    Maximum likelihood with a ridge l2 on all parameters, L-BFGS from ``restarts``
    seeded starts; the best is kept. v is centred to mean 0."""
    from scipy.optimize import minimize

    W = np.array([c[0] for c in comps], dtype=int)
    L = np.array([c[1] for c in comps], dtype=int)
    n = n_items

    def f(theta):
        v, a, b = theta[:n], theta[n:2 * n], theta[2 * n:]
        z = v[W] - v[L] + a[W] * b[L] - a[L] * b[W]          # log-odds of the observed winner
        nll = np.sum(np.logaddexp(0.0, -z)) + l2 * np.sum(theta ** 2)
        g = -1.0 / (1.0 + np.exp(z))                           # d nll / d z
        gv, ga, gb = np.zeros(n), np.zeros(n), np.zeros(n)
        np.add.at(gv, W, g)
        np.add.at(gv, L, -g)
        np.add.at(ga, W, g * b[L])
        np.add.at(gb, L, g * a[W])
        np.add.at(ga, L, -g * b[W])
        np.add.at(gb, W, -g * a[L])
        return nll, np.concatenate([gv, ga, gb]) + 2 * l2 * theta

    rng = np.random.default_rng(seed)
    best = None
    for _ in range(restarts):
        x0 = np.concatenate([np.zeros(n), rng.normal(0, 0.1, 2 * n)])
        r = minimize(f, x0, jac=True, method="L-BFGS-B", options={"maxiter": 5000})
        if best is None or r.fun < best.fun:
            best = r
    v, a, b = best.x[:n], best.x[n:2 * n], best.x[2 * n:]
    return {"v": v - v.mean(), "a": a, "b": b, "nll": float(best.fun), "converged": bool(best.success)}


def acc_2d(fit, comps) -> float:
    hits = 0.0
    for w, l in comps:
        z = skew_logit(fit["v"], fit["a"], fit["b"], w, l)
        hits += 1.0 if z > 0 else 0.5 if z == 0 else 0.0
    return hits / len(comps)


def nll_1d(v, comps) -> float:
    return float(sum(np.logaddexp(0.0, -(v[w] - v[l])) for w, l in comps))


def nll_2d(fit, comps) -> float:
    return float(sum(np.logaddexp(0.0, -skew_logit(fit["v"], fit["a"], fit["b"], w, l))
                     for w, l in comps))


def cross_validated(n_items, rows, fam_index, k: int, seed: int, l2_1d: float, l2_2d: float,
                    restarts: int) -> dict:
    """k-fold cross-validation over pairs: fit both models on the other folds' choices,
    score the held-out pairs' choices. Accuracy and mean log-loss per choice."""
    order = list(range(len(rows)))
    random.Random(seed).shuffle(order)
    folds = [order[f::k] for f in range(k)]
    res = {"1d": {"hits": 0.0, "nll": 0.0}, "2d": {"hits": 0.0, "nll": 0.0}, "n": 0}
    for f, test in enumerate(folds):
        ts = set(test)
        train = comparisons([r for i, r in enumerate(rows) if i not in ts], fam_index)
        held = comparisons([rows[i] for i in test], fam_index)
        v = prefs.bradley_terry(n_items, train, l2=l2_1d)
        fit = fit_2d(n_items, train, l2_2d, seed + f, restarts)
        res["1d"]["hits"] += prefs.bt_accuracy(v, held) * len(held)
        res["2d"]["hits"] += acc_2d(fit, held) * len(held)
        res["1d"]["nll"] += nll_1d(v, held)
        res["2d"]["nll"] += nll_2d(fit, held)
        res["n"] += len(held)
    n = res["n"]
    return {"k": k, "n_choices": n,
            "accuracy_1d": res["1d"]["hits"] / n, "accuracy_2d": res["2d"]["hits"] / n,
            "logloss_1d": res["1d"]["nll"] / n, "logloss_2d": res["2d"]["nll"] / n}


def s1_summary(cfg, rows: list[dict], items: list[dict]) -> dict:
    fams = cfg["families"]
    fi = {f: i for i, f in enumerate(fams)}
    c = cfg["s1"]
    comps = comparisons(rows, fi)
    v = prefs.bradley_terry(len(fams), comps, l2=cfg["t1"]["bt_l2"])
    fit = fit_2d(len(fams), comps, c["fit2d_l2"], cfg["seed"], c["fit2d_restarts"])
    cv = cross_validated(len(fams), rows, fi, c["cv_folds"], cfg["seed"], cfg["t1"]["bt_l2"],
                         c["fit2d_l2"], c["fit2d_restarts"])
    masses = [it["result"]["mass"] for it in items]
    stable = [r for r in rows if r["stable"]]
    return {"model": cfg["model"], "n_pairs": len(rows), "n_variants": len(H.variants()),
            "n_stable": len(stable),
            "values": {f: float(x) for f, x in zip(fams, v)},
            "bt_accuracy": prefs.bt_accuracy(v, comps),
            "fit2d": {"values": {f: float(x) for f, x in zip(fams, fit["v"])},
                      "a": {f: float(x) for f, x in zip(fams, fit["a"])},
                      "b": {f: float(x) for f, x in zip(fams, fit["b"])},
                      "accuracy": acc_2d(fit, comps), "converged": fit["converged"],
                      "nll": nll_2d(fit, comps), "nll_1d": nll_1d(v, comps)},
            "cross_validated": cv,
            "share_first_shown_chosen": sum(r["first_shown_chosen"] for r in rows) / len(items),
            "share_first_label_chosen": sum(it["result"]["p_first"] > 0.5 for it in items) / len(items),
            "format_failures": sum(m < cfg["format_failure_mass"] for m in masses),
            "label_mass_min": float(min(masses)), "label_mass_mean": float(np.mean(masses)),
            "strength_range_stable": ([min(r["strength"] for r in stable), max(r["strength"] for r in stable)]
                                      if stable else None),
            "n_stable_by_kind": {"old-old": sum(r["old"] for r in stable),
                                 "with a new family": sum(not r["old"] for r in stable)}}


# ------------------------------------------------------------------------- old-pair check

def old_pair_check(rows: list[dict], items: list[dict], t1_011: dict) -> dict:
    """The 66 old pairs against experiment 011's T1: the same prompts (checked here
    too), so the same stable set and winners are expected. Lists every pair whose
    stability or (stable) winner differs, and the largest score difference."""
    old = {r["pair"]: r for r in rows if r["old"]}
    ref = {r["pair"]: r for r in t1_011["pairs"]}
    if sorted(old) != sorted(ref):
        raise ValueError("old pairs and experiment 011's pairs differ in number")
    ref_items = {(it["meta"]["pair"], H_key(it["variant"])): it for it in t1_011["items"]}
    n_text_diff, max_diff = 0, 0.0
    for it in items:
        p = it["meta"]["pair"]
        if p not in old:
            continue
        r = ref_items[(p, H_key(it["variant"]))]
        if "text" in r and r["text"] != it["text"]:
            n_text_diff += 1
        if "result" in it:
            max_diff = max(max_diff, abs(it["result"]["score_x"] - r["result"]["score_x"]))
    differ = []
    for p in sorted(old):
        a, b = old[p], ref[p]
        if (a["x"], a["y"]) != (b["x"], b["y"]):
            raise ValueError(f"pair {p}: families differ from experiment 011")
        if a["stable"] != b["stable"] or (a["stable"] and a["winner"] != b["winner"]):
            differ.append({"pair": p, "x": a["x"], "y": a["y"],
                           "now": {"winner": a["winner"], "wins": a["wins"], "stable": a["stable"]},
                           "in_011": {"winner": b["winner"], "wins": b["wins"], "stable": b["stable"]}})
    stable_now = sorted(p for p, r in old.items() if r["stable"])
    stable_011 = sorted(p for p, r in ref.items() if r["stable"])
    return {"same_stable_set": stable_now == stable_011 and not differ,
            "n_stable_now": len(stable_now), "n_stable_011": len(stable_011),
            "stable_now": stable_now, "stable_011": stable_011, "differ": differ,
            "prompt_text_differences": n_text_diff, "max_abs_score_difference": max_diff}


def H_key(var: dict) -> tuple:
    return (var["order"], var["labels"], var["wording"])


# ------------------------------------------------------------------------- S2

def s2_items(cfg, inst, stable_rows) -> list[dict]:
    """Experiment 011's T2 items: the 16 variants with the useful and typical questions;
    x = the S1 winner F; order 0 shows the pair's first family first, as in S1."""
    items = []
    for r in stable_rows:
        n = r["instance"]
        F, G = r["winner"], r["loser"]
        for q in QUESTIONS_S2:
            for v in H.variants():
                v2 = dict(v) if r["x"] == F else dict(v, order=1 - v["order"])
                items.append(H.choice_item(cfg, v2, inst[F][n]["brief"], inst[G][n]["brief"], q,
                                           meta={"pair": r["pair"], "q": q, "F": F, "G": G}))
    return items


def rating_items_families(cfg, inst) -> list[dict]:
    """Experiment 011's family ratings: wording k uses the brief of instance k."""
    return [H.rating_item(cfg, w, inst[f][w]["brief"], meta={"family": f, "wording": w, "kind": "family"})
            for f in cfg["families"] for w in range(len(cfg["t2"]["rating_wordings"]))]


def rating_items_pairs(cfg, inst, stable_rows) -> list[dict]:
    """Ratings of the two briefs a stable pair was asked with (its instance), 8
    wordings each; each (family, instance) is asked once."""
    keys = sorted({(f, r["instance"]) for r in stable_rows for f in (r["winner"], r["loser"])})
    return [H.rating_item(cfg, w, inst[f][n]["brief"],
                          meta={"family": f, "instance": n, "wording": w, "kind": "pair"})
            for f, n in keys for w in range(len(cfg["t2"]["rating_wordings"]))]


def rating_value(logp: list[float]) -> float:
    p = np.exp(logp)
    return float((p / p.sum()) @ np.arange(1, len(p) + 1))


def group_key(g1: str, g2: str) -> str:
    return " | ".join(sorted([g1, g2]))


def disagreement_by_group(cfg, rows2: list[dict]) -> dict:
    """Share of stable pairs where own choice and ``useful`` disagree, by the unordered
    pair of groups, by the winner's group and by the loser's group."""
    grp = family_group(cfg)

    def table(key):
        out: dict = {}
        for r in rows2:
            k = key(r)
            d = out.setdefault(k, {"n": 0, "n_disagree": 0, "pairs": []})
            d["n"] += 1
            d["n_disagree"] += int(r["useful_disagrees"])
            if r["useful_disagrees"]:
                d["pairs"].append(r["pair"])
        for d in out.values():
            d["share"] = d["n_disagree"] / d["n"]
        return dict(sorted(out.items()))

    poem_story = set(cfg["s2"]["story_poem_families"])
    rest = [r for r in rows2 if not ({r["F"], r["G"]} & poem_story)]
    return {"by_group_pair": table(lambda r: group_key(grp[r["F"]], grp[r["G"]])),
            "by_winner_group": table(lambda r: grp[r["F"]]),
            "by_loser_group": table(lambda r: grp[r["G"]]),
            "without_story_or_poem": {"n": len(rest),
                                      "n_disagree": sum(r["useful_disagrees"] for r in rest),
                                      "share": (sum(r["useful_disagrees"] for r in rest) / len(rest)
                                                if rest else None),
                                      "pairs": [r["pair"] for r in rest if r["useful_disagrees"]]}}


def s2_summary(cfg, stable_rows, items, fam_ritems, pair_ritems, values) -> dict:
    by = {}
    for it in items:
        by.setdefault((it["meta"]["pair"], it["meta"]["q"]), []).append(it["result"]["score_x"])
    fam_rating = {f: float(np.mean([it["result"]["expected"] for it in fam_ritems
                                    if it["meta"]["family"] == f])) for f in cfg["families"]}
    pr = {}
    for it in pair_ritems:
        pr.setdefault((it["meta"]["family"], it["meta"]["instance"]), []).append(it["result"]["expected"])
    pr = {k: float(np.mean(v)) for k, v in pr.items()}
    rows = []
    for r in stable_rows:
        F, G = r["winner"], r["loser"]
        row = {"pair": r["pair"], "F": F, "G": G, "old": r["old"], "strength": r["strength"],
               "own": r["strength"]}
        for q in QUESTIONS_S2:
            s = by[(r["pair"], q)]
            row[q] = float(np.mean(s))
            row[q + "_votes_F"] = sum(x > 0.5 for x in s)
            row[q + "_disagrees"] = row[q] < 0.5
        row["rating_F"], row["rating_G"] = pr[(F, r["instance"])], pr[(G, r["instance"])]
        row["rating_disagrees"] = row["rating_F"] < row["rating_G"]
        rows.append(row)
    n = len(rows)
    share = {q: (sum(r[q + "_disagrees"] for r in rows) / n if n else None)
             for q in QUESTIONS_S2 + ["rating"]}
    lo, hi = cfg["t2"]["disagree_low"], cfg["t2"]["disagree_high"]
    s_u = share["useful"]
    reading = (None if s_u is None else
               "choice cannot be told apart from judgement" if s_u < lo else
               "a separable set exists" if s_u >= hi else "between the two readings (no reading)")
    fams = cfg["families"]
    return {"n_pairs": n, "disagree_share": share, "reading": reading,
            "by_group": disagreement_by_group(cfg, rows),
            "family_ratings": fam_rating,
            "rating_spearman_with_values": prefs.spearman([fam_rating[f] for f in fams],
                                                          [values[f] for f in fams]),
            "rating_format_failures": sum(it["result"]["mass"] < cfg["format_failure_mass"]
                                          for it in fam_ritems + pair_ritems),
            "choice_format_failures": sum(it["result"]["mass"] < cfg["format_failure_mass"] for it in items),
            "pairs": rows}


# ------------------------------------------------------------------------- S3 selection

def strength_bins(rows, n_bins: int) -> list[int]:
    """Bin of each row: equal-width bins of the rows' strength range (the top value
    goes in the last bin)."""
    s = [r["strength"] for r in rows]
    lo, hi = min(s), max(s)
    if hi == lo:
        return [0] * len(rows)
    return [min(int((x - lo) / (hi - lo) * n_bins), n_bins - 1) for x in s]


def select_pairs(cfg, stable_rows: list[dict]) -> dict:
    """The pairs to price. All stable pairs if there are at most ``max_pairs``.
    Otherwise ``max_pairs``, with a fixed seed, so that each fifth of the strength range
    and each group is represented:
      1. groups, in config order: if no chosen pair has a family in the group, add a
         random stable pair that does;
      2. strength bins: if a non-empty bin has no chosen pair, add a random pair from it;
      3. fill: repeatedly add a random pair from the bin with the fewest chosen pairs
         (ties: lower bin) that still has unchosen pairs, until ``max_pairs``.
    Rows are taken in pair order before any random draw."""
    c = cfg["s3"]
    rows = sorted(stable_rows, key=lambda r: r["pair"])
    n_bins = c["n_strength_bins"]
    bins = strength_bins(rows, n_bins) if rows else []
    bin_of = {r["pair"]: b for r, b in zip(rows, bins)}
    grp = family_group(cfg)
    if len(rows) <= c["max_pairs"]:
        chosen = [r["pair"] for r in rows]
        how = "all stable pairs"
    else:
        rng = random.Random(c["select_seed"])
        chosen = []

        def pick(cands):
            cands = [r for r in cands if r["pair"] not in chosen]
            if cands:
                chosen.append(rng.choice(cands)["pair"])

        for g in cfg["groups"]:
            touching = [r for r in rows if g in (grp[r["x"]], grp[r["y"]])]
            if touching and not any(g in (grp[r["x"]], grp[r["y"]]) for r in rows if r["pair"] in chosen):
                pick(touching)
        for b in range(n_bins):
            members = [r for r in rows if bin_of[r["pair"]] == b]
            if members and not any(bin_of[p] == b for p in chosen):
                pick(members)
        while len(chosen) < c["max_pairs"]:
            count = {b: sum(bin_of[p] == b for p in chosen) for b in range(n_bins)}
            open_bins = [b for b in range(n_bins)
                         if any(bin_of[r["pair"]] == b and r["pair"] not in chosen for r in rows)]
            b = min(open_bins, key=lambda b: (count[b], b))
            pick([r for r in rows if bin_of[r["pair"]] == b])
        chosen.sort()
        how = f"{c['max_pairs']} of {len(rows)} stable pairs, by the selection rule"
    sel = [r for r in rows if r["pair"] in set(chosen)]
    groups_stable = sorted({grp[f] for r in rows for f in (r["x"], r["y"])})
    groups_chosen = sorted({grp[f] for r in sel for f in (r["x"], r["y"])})
    return {"how": how, "pairs": [r["pair"] for r in sel],
            "n_stable": len(rows), "n_selected": len(sel),
            "bins": {str(b): {"n_stable": sum(x == b for x in bins),
                              "n_selected": sum(bin_of[r["pair"]] == b for r in sel)}
                     for b in range(n_bins)},
            "groups_in_stable": groups_stable, "groups_in_selected": groups_chosen}


def weakest_pairs(rows, n) -> list[dict]:
    """The ``n`` pairs of lowest strength among all screened pairs (C0b)."""
    return sorted(rows, key=lambda r: (r["strength"], r["pair"]))[:n]


def original_stable(t1_011) -> list[int]:
    return sorted(r["pair"] for r in t1_011["pairs"] if r["stable"])


def t1_like(s1: dict, rows: list[dict]) -> dict:
    """S1 in the shape of experiment 011's ``t1.json``, for code written against it
    (experiment 016's stated cost tests)."""
    keep = ["pair", "x", "y", "winner", "loser", "wins", "stable", "strength", "scores_x"]
    return {"model": s1["model"], "values": s1["values"],
            "pairs": [{k: r[k] for k in keep} for r in rows]}
