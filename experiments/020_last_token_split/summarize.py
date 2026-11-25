"""Tables of experiment 020 from block_a_results.json and block_b_results.json (if block B ran), and
which rows of the config's outcome table apply. No model needed. Writes summary.json and prints
markdown.

Reading choices made here (written before any block B result, and before block A's results were
seen): "beats its unused-word row" means a paired gap of at least the stop rule's 0.15; "B8 removes
it" means B8 no longer beats the unused-word rest row (B6) by 0.15 while B9 still does; for X, whose
exchange works on unit vectors, the matched difference is the plain one.
Usage (repo root): python experiments/020_last_token_split/summarize.py
"""
from __future__ import annotations

import json
import os
import pathlib

import numpy as np

from lt_common import HERE, boot_ci, inputs, share

BEAT = 0.15


def main():
    I = inputs()
    cfg = I["cfg"]
    bs = cfg["scoring"]["bootstrap"]
    oc = cfg["outcomes"]
    src = pathlib.Path(os.environ.get("EJS_RESULTS_DIR", str(HERE)))
    A = json.loads((src / "block_a_results.json").read_text())
    Bp = src / "block_b_results.json"
    B = json.loads(Bp.read_text()) if Bp.exists() else None
    recs = {r["sentence"]: r for r in A["questions"]}
    rows_of = {q: dict(r["rows"]) for q, r in recs.items()}
    if B:
        for r in B["questions"]:
            rows_of[r["sentence"]].update(r["rows"])
            recs[r["sentence"]].setdefault("norms", {}).update(r["norms"])
    qs = I["questions"]
    main = [q for q in qs if recs[q]["onset"] == 54]
    cols = {"main (29)": main, f"recognised ({len(I['recognised'])})": I["recognised"]}
    for f in ("landmark", "university", "person", "other"):
        fq = [q for q in main if recs[q]["family"] == f]
        cols[f"{f} ({len(fq)})"] = fq
    early = [q for q in qs if recs[q]["onset"] != 54]
    cols[f"early onset ({len(early)})"] = early
    arms = ["A1", "A2", "A3", "A4", "A1u", "A2u", "A3u", "A4u"]
    if B:
        for w in B["ways"]:
            arms += [f"{w}:{a}" for a in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9")
                     if any(f"{w}:{a}" in rows_of[q] for q in qs)]

    def qshares(arm, ql):
        return {q: share(rows_of[q][arm]) for q in ql if rows_of[q].get(arm)}

    table = {}
    for arm in arms:
        table[arm] = {}
        for c, ql in cols.items():
            s = qshares(arm, ql)
            reps = [x for q in ql for x in rows_of[q].get(arm, [])]
            dlo = [x["log_odds"] - recs[q]["base_log_odds"][x["target"]] for q in ql for x in rows_of[q].get(arm, [])
                   if x.get("log_odds") is not None and recs[q]["base_log_odds"].get(x["target"]) is not None]
            norms = {}
            for q in ql:
                for l, v in recs[q].get("norms", {}).get(arm, {}).items():
                    norms.setdefault(int(l), []).append(v)
            table[arm][c] = {"share": float(np.mean(list(s.values()))) if s else None, "n_questions": len(s),
                             "ci": boot_ci(list(s.values()), bs["n"], bs["seed"]) if s else None,
                             "n_trials": len(reps),
                             "unsortable": float(np.mean([x["answered"] == "other" for x in reps])) if reps else None,
                             "log_odds_change": float(np.mean(dlo)) if dlo else None,
                             "edit_over_resid": {str(l): float(np.mean(v)) for l, v in sorted(norms.items())}}

    def paired(a, b, ql):
        d = [share(rows_of[q][a]) - share(rows_of[q][b]) for q in ql if rows_of[q].get(a) and rows_of[q].get(b)]
        return {"diff": float(np.mean(d)) if d else None, "n": len(d),
                "ci": boot_ci(d, bs["n"], bs["seed"]) if d else None}

    out = {"stop_rule": A["stop_rule"], "columns": {c: v for c, v in cols.items()}, "table": table,
           "n_main_with_trials": sum(bool(recs[q]["trial_set"]) for q in main), "paired": {}}
    print(f"Main questions with an informative trial: {out['n_main_with_trials']} of {len(main)}"
          f" (readable if at least {oc['readable_min_questions']}).\n")
    print("## Stop rule\n")
    print("```\n" + json.dumps(A["stop_rule"], indent=1) + "\n```\n")
    cnames = list(cols)
    print("## Rows (share following [95% interval], questions)\n")
    print("| Row | " + " | ".join(cnames) + " | unsortable (main) | Δlog-odds (main) | edit/|h| at 55, 57, 59 (main) |")
    print("|---|" + "---|" * len(cnames) + "---|---|---|")
    for arm in arms:
        cells = []
        for c in cnames:
            v = table[arm][c]
            cells.append("—" if v["share"] is None else
                         f"{v['share']:.2f} [{v['ci'][0]:.2f}, {v['ci'][1]:.2f}] ({v['n_questions']})")
        m = table[arm]["main (29)"]
        en = m["edit_over_resid"]
        uns = "—" if m["unsortable"] is None else f"{m['unsortable']:.2f}"
        dlo = "—" if m["log_odds_change"] is None else f"{m['log_odds_change']:+.1f}"
        ens = ", ".join(f"{en[str(l)]:.2f}" if str(l) in en else "—" for l in (55, 57, 59))
        print(f"| {arm} | " + " | ".join(cells) + f" | {uns} | {dlo} | {ens} |")
    print()
    readings = []
    st = A["stop_rule"]
    if not st["A1_passes"]:
        readings.append("A1 under 0.30: your swap does not act at this token in these layers. Nothing else is read")
    elif not st["continue"]:
        readings.append("A1 fine, no lens-free row beats its unused-word row by 0.15: the direction is recognised "
                        "here but not used. No split")
    for arm in arms:
        m = table[arm]["main (29)"]
        if m["unsortable"] is not None and m["unsortable"] > oc["max_unsortable"]:
            readings.append(f"{arm}: over {oc['max_unsortable']:.0%} unsortable replies; broken, not zero")
        if (arm.startswith("X") or arm in ("A4", "A4u")) and m["edit_over_resid"]:
            mx = max(m["edit_over_resid"].values())
            if mx > oc["max_X_edit_over_resid"]:
                readings.append(f"{arm}: edit up to {mx:.2f} of the residual's length; broken, not zero")
    way_reading = {}
    if B:
        for w in B["ways"]:
            ms = cols["main (29)"]
            p = {"J_minus_rest": paired(f"{w}:B1", f"{w}:B2", ms)}
            if w.startswith("N"):
                p["J_minus_rest_matched"] = paired(f"{w}:B3", f"{w}:B4", ms)
            p["J_minus_unused"] = paired(f"{w}:B1", f"{w}:B5", ms)
            p["rest_minus_unused"] = paired(f"{w}:B2", f"{w}:B6", ms)
            p["clamped_rest_minus_unused"] = paired(f"{w}:B8", f"{w}:B6", ms)
            p["random_clamped_rest_minus_unused"] = paired(f"{w}:B9", f"{w}:B6", ms)
            rc = I["recognised"]
            p["J_minus_rest_recognised"] = paired(f"{w}:B1", f"{w}:B2", rc)
            if w.startswith("N"):
                p["J_minus_rest_matched_recognised"] = paired(f"{w}:B3", f"{w}:B4", rc)
            out["paired"][w] = p
            print(f"## Paired differences, {w}, main questions\n")
            for name, v in p.items():
                if v["diff"] is not None:
                    print(f"- {name}: {v['diff']:+.2f} [{v['ci'][0]:+.2f}, {v['ci'][1]:+.2f}] ({v['n']} questions)")
            print()
            sh = lambda a: table[f"{w}:{a}"]["main (29)"]["share"] if f"{w}:{a}" in table else None  # noqa: E731
            mt = p.get("J_minus_rest_matched", p["J_minus_rest"])
            R = []
            ok = lambda v: v["diff"] is not None and v["diff"] >= oc["gap"] and v["ci"][0] > 0  # noqa: E731
            ctl = [sh(a) for a in ("B5", "B6", "B7") if sh(a) is not None]
            if ok(p["J_minus_rest"]) and ok(mt) and all(c <= oc["controls_near_zero"] for c in ctl):
                R.append("The swap is carried by the J-space part")
            rb = p["rest_minus_unused"]["diff"]
            if rb is not None and rb >= BEAT:
                c8, c9 = p["clamped_rest_minus_unused"]["diff"], p["random_clamped_rest_minus_unused"]["diff"]
                if c8 is not None and c8 < BEAT and c9 is not None and c9 >= BEAT:
                    R.append("The rest acts through the J-space")
                elif c8 is not None and c8 >= BEAT:
                    R.append("The bridge also acts outside the J-space here")
            jb = p["J_minus_unused"]["diff"]
            jr = p["J_minus_rest"]["diff"]
            if jr is not None and abs(jr) < oc["gap"] and jb is not None and jb >= BEAT and rb is not None and rb >= BEAT:
                R.append("Not privileged")
            if (jb is not None and jb < BEAT) and (rb is not None and rb < BEAT):
                R.append("Unused-word rows close to the bridge rows: the edit writes the target in. No reading")
            way_reading[w] = R or ["none of the outcome rows applies"]
            readings += [f"{w}: {x}" for x in way_reading[w]]
        if len(B["ways"]) == 2 and len(set(map(tuple, way_reading.values()))) > 1:
            readings.append("N and X disagree: report both. No claim")
    out["readings"] = readings
    print("## Outcome\n")
    for x in readings:
        print(f"- {x}")
    (src / "summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
