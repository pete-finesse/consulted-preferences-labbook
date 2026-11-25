"""Read stage 2 (stage2_results.json): per-arm shares with intervals, rules R1-R5 and the scope, the
overlap of successes, edit norms, the removal table and example J-space parts. Writes
stage2_summary.json and prints the tables. No model needed.

A question's share for an arm is the share of its trials that follow; an arm's number is the mean over
questions with at least one trial. Intervals (95%): resampling questions, and separately resampling
target words (a trial counts as many times as its target word is drawn); the wider is reported.
"""
from __future__ import annotations

import json
import pathlib

import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent


def per_q(rec, arm, restrict=None):
    v = [x for x in rec["arms"].get(arm, []) if restrict is None or x["target"] in restrict]
    return v


def mean_share(recs, arm, restrict_to_T=False):
    s = [np.mean([x["follows"] for x in v]) for r in recs
         if (v := per_q(r, arm, r["trial_set"] if restrict_to_T else None))]
    return (float(np.mean(s)) if s else None), len(s)


def boot(recs, fn, n, rng):
    """fn(list of (rec, weights by target word or None)) -> value. Returns the two 95% intervals."""
    out = {}
    vals = []
    for _ in range(n):
        idx = rng.integers(len(recs), size=len(recs))
        v = fn([(recs[i], None) for i in idx])
        if v is not None:
            vals.append(v)
    out["questions"] = [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))] if vals else None
    words = sorted({x["target"] for r in recs for xs in r["arms"].values() for x in xs})
    vals = []
    for _ in range(n):
        draw = rng.integers(len(words), size=len(words))
        w = {}
        for i in draw:
            w[words[i]] = w.get(words[i], 0) + 1
        v = fn([(r, w) for r in recs])
        if v is not None:
            vals.append(v)
    out["targets"] = [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))] if vals else None
    widths = [(b - a, k) for k, (a, b) in ((k, v) for k, v in out.items() if v)]
    out["wider"] = out[max(widths)[1]] if widths else None
    return out


def share_fn(arm, minus=None, restrict_to_T=False):
    def q_share(r, w, a):
        v = per_q(r, a, r["trial_set"] if restrict_to_T else None)
        if w is not None:
            num = sum(w.get(x["target"], 0) * x["follows"] for x in v)
            den = sum(w.get(x["target"], 0) for x in v)
        else:
            num, den = sum(x["follows"] for x in v), len(v)
        return None if den == 0 else num / den

    def fn(items):
        s = []
        for r, w in items:
            a = q_share(r, w, arm)
            if a is None:
                continue
            if minus is not None:
                b = q_share(r, w, minus)
                if b is None:
                    continue
                a = a - b
            s.append(a)
        return float(np.mean(s)) if s else None
    return fn


def main():
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    rc = cfg["rules"]
    res = json.loads((HERE / "stage2_results.json").read_text())
    an = json.loads((HERE / "analysis_results.json").read_text())
    c0 = json.loads((HERE / "c0_results.json").read_text())
    Q = res["questions"]
    rng = np.random.default_rng(rc["bootstrap"]["seed"])
    nb = rc["bootstrap"]["n"]
    arms = sorted({a for r in Q for a in r["arms"]})
    groups = {"valid": [r for r in Q if r["valid"]], "not_valid": [r for r in Q if not r["valid"]], "all": Q}
    for f in cfg["families"]:
        groups[f"valid_{f}"] = [r for r in Q if r["valid"] and r["family"] == f]
        groups[f"all_{f}"] = [r for r in Q if r["family"] == f]
    groups["valid_rest"] = [r for r in Q if r["valid"] and r["family"] in rc["scope"]["rest"]]
    groups["valid_q_hi"] = [r for r in Q if r["valid"] and r["quality"] >= 0.5]
    groups["valid_q_lo"] = [r for r in Q if r["valid"] and r["quality"] < 0.5]
    groups["not_valid_q_hi"] = [r for r in Q if not r["valid"] and r["quality"] >= 0.5]
    groups["not_valid_q_lo"] = [r for r in Q if not r["valid"] and r["quality"] < 0.5]
    # M0 under Rule A (C0's rows), on each question's informative targets
    for r in Q:
        r["arms"]["M0"] = [dict(target=x["target"], follows=x["follows"] in (True, "True"))
                           for x in c0["rows"] if x["sentence"] == r["sentence"] and x["role"] == "target"
                           and x["informative"] in (True, "True")]
    arms = sorted(set(arms) | {"M0"})
    table = {}
    for g, recs in groups.items():
        table[g] = {}
        for a in arms:
            restrict = a in ("M0s", "M0", "M0B")      # lens arms: also on the probe arms' trial set
            m, n = mean_share(recs, a)
            row = {"mean": m, "n_questions": n,
                   "log_odds": float(np.mean([x["log_odds"] for r in recs for x in r["arms"].get(a, [])
                                              if x.get("log_odds") is not None]))
                   if any(x.get("log_odds") is not None for r in recs for x in r["arms"].get(a, [])) else None}
            ch = [x["log_odds"] - r["base_log_odds"][x["target"]] for r in recs for x in r["arms"].get(a, [])
                  if x.get("log_odds") is not None and x["target"] in r.get("base_log_odds", {})]
            row["log_odds_change"] = float(np.mean(ch)) if ch else None
            if restrict:
                row["mean_on_trial_set"], row["n_on_trial_set"] = mean_share(recs, a, True)
            if g in ("valid", "valid_landmark", "valid_rest", "not_valid") and m is not None:
                row["ci"] = boot(recs, share_fn(a), nb, rng)
            table[g][a] = row

    def rule2(recs, a, b):
        d = share_fn(a, b)([(r, None) for r in recs])
        ci = boot(recs, share_fn(a, b), nb, rng)["wider"]
        if d is None or ci is None:
            return {"diff": d, "ci": ci, "outcome": "no data"}
        if d >= rc["R2_gap"] and ci[0] > 0:
            o = "J-space part matters more"
        elif ci[0] <= 0 <= ci[1] and ci[1] < rc["R2_gap"]:
            o = "about equal"
        else:
            o = "undecided"
        return {"diff": d, "ci": ci, "outcome": o}

    rules = {}
    for g in ("valid", "valid_landmark", "valid_rest"):
        recs = groups[g]
        t = table[g]
        val = lambda a: t.get(a, {}).get("mean")  # noqa: E731
        R = {}
        R["R1"] = {"D1": val("D1"), "pass": val("D1") is not None and val("D1") >= rc["R1_min_D1"]}
        R["R2"] = rule2(recs, "D2", "D3")
        R["R2_eq"] = rule2(recs, "D2eq", "D3eq")
        R["R2_M"] = rule2(recs, "M2", "M3")
        R["R2_H"] = rule2(recs, "H2", "H3")
        d3, d2 = val("D3"), val("D2")
        R["R3"] = ({"read": True, "D3": d3, "D4": val("D4"), "D4r": val("D4r"),
                    "pass": val("D4") <= rc["R3_D4_max_frac"] * d3 and val("D4r") >= rc["R3_D4r_min_frac"] * d3}
                   if d3 is not None and d3 >= rc["R3_min_D3"] else {"read": False, "D3": d3})
        R["R4"] = ({"read": True, "D2": d2, "D5": val("D5"), "pass": val("D5") >= rc["R4_D5_min_frac"] * d2}
                   if d2 is not None and d2 >= rc["R4_min_D2"] else {"read": False, "D2": d2})
        u = {a: val(f"{a}_unused") for a in ("D1", "D2", "D3")}
        R["R5"] = {"unused": u, "pass": all(v is not None and v <= rc["R5_max_unused"] for v in u.values())}
        signs = [np.sign(R[k]["diff"]) for k in ("R2", "R2_M", "R2_H") if R[k]["diff"] is not None]
        R["sets_disagree_in_sign"] = len(set(signs)) > 1
        R["D2_passes_D1_not"] = bool(d2 is not None and d2 >= 0.30 and (val("D1") or 0) < 0.30)
        R["R2_reading"] = ("undecided (D2 passes 0.30 and D1 does not, or sets D, M, H disagree in sign)"
                           if R["sets_disagree_in_sign"] or R["D2_passes_D1_not"] else R["R2"]["outcome"])
        rules[g] = R
    lm, rest = rules["valid_landmark"]["R2_reading"], rules["valid_rest"]["R2_reading"]
    first = "J-space part matters more"
    scope = ("holds in general" if lm == first and rest == first else
             "holds for landmark -> country letter questions; not shown elsewhere" if lm == first else
             "not shown")
    # overlap of successes
    def hits(a):
        return {(r["sentence"], x["target"]) for r in groups["valid"] for x in r["arms"].get(a, []) if x["follows"]}
    h1, h2, h3 = hits("D1"), hits("D2"), hits("D3")
    overlap = {"D1": len(h1), "D2": len(h2), "D3": len(h3), "D1&D2": len(h1 & h2), "D1&D3": len(h1 & h3),
               "D2&D3": len(h2 & h3), "all": len(h1 & h2 & h3)}
    # edit norms per arm and layer (mean over questions), relative to the clean residual's norm
    norms = {}
    for a in arms:
        per = {}
        for r in Q:
            for l, v in r["norms"].get(a, {}).items():
                per.setdefault(int(l), []).append(v / max(r["resid_norm"][l], 1e-12))
        if per:
            norms[a] = {str(l): float(np.mean(v)) for l, v in sorted(per.items())}
    removal = {k: float(np.mean([r["removal"][k] for r in Q if r["removal"].get(k) is not None]))
               for k in ("lens", "probe", "j_part", "rest", "noise")}
    removal_rows = [{"sentence": r["sentence"], "valid": r["valid"],
                     **{k: r["removal"].get(k) for k in ("lens", "probe", "j_part", "rest", "noise")}} for r in Q]
    examples = {}
    for w in ("Italy", "France", "Paris", "spider", "November"):
        p = an["picks"].get(w, {}).get("40")
        if p:
            order = np.argsort(p["coefs"])[::-1][:10]
            examples[w] = [(p["tokens"][i], round(p["coefs"][i], 3)) for i in order]
    out = {"table": table, "rules": rules, "scope": scope, "overlap_valid": overlap, "edit_norm_over_resid": norms,
           "removal_mean": removal, "removal_rows": removal_rows, "example_parts_L40": examples,
           "gpu_seconds": res.get("gpu_seconds")}
    (HERE / "stage2_summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    show = ["M0", "M0s", "M0B", "D1", "D2", "D3", "D2eq", "D3eq", "D2x", "D4", "D4r", "D5", "D6", "D1B",
            "M1", "M2", "M3", "H1", "H2", "H3", "D1_unused", "D2_unused", "D3_unused", "M0s_unused"]
    show += [a for a in arms if "@" in a]
    for g in ("valid", "not_valid", "valid_landmark", "valid_university", "valid_person", "valid_other",
              "valid_q_hi", "valid_q_lo"):
        print(f"== {g} ({len(groups[g])} questions)")
        for a in show:
            row = table[g].get(a)
            if row and row["mean"] is not None:
                ci = row.get("ci", {}).get("wider")
                print(f"  {a:14s} {row['mean']:.3f} (n {row['n_questions']}) "
                      f"{'' if ci is None else f'[{ci[0]:.2f}, {ci[1]:.2f}]'} lo {row['log_odds']} dlo {row['log_odds_change']}"
                      + (f" on T {row['mean_on_trial_set']}" if 'mean_on_trial_set' in row else ""))
    print(json.dumps({"rules": rules, "scope": scope, "overlap": overlap, "removal": removal}, indent=1))


if __name__ == "__main__":
    main()
