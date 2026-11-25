"""Read checks_results.json: the tables of V1, V2 (both ways), V3 and V5, and each row of the
"what counts as shown" table (config ``rules``) as met or not met. No model needed.
Writes summary.json here and prints the tables (markdown).
Usage (repo root): python experiments/019_direction_validation/summarize.py
"""
from __future__ import annotations

import json
import os
import pathlib

import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def per_question(rec, null, layers, thr):
    r = np.array(rec["ranks"])[layers]
    n = int((r == 1).sum())
    return {"n_first": n, "n_layers": len(layers), "meets": bool(n >= thr * len(layers)),
            "mean_rank": float(r.mean()), "chance_rank": (rec["n_kind"] + 1) / 2}


def main():
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    src_dir = pathlib.Path(os.environ.get("EJS_RESULTS_DIR", str(HERE)))
    R = json.loads((src_dir / "checks_results.json").read_text())
    thr = cfg["rules"]["per_question_share_of_layers"]
    nL = R["n_layers"]
    band = list(range(cfg["summaries"]["band"][0], cfg["summaries"]["band"][1] + 1))
    step = cfg["summaries"]["by_layer_step"]
    qs = list(R["onsets"])
    fam = R["family"]
    fams = list(dict.fromkeys(fam[q] for q in qs))
    out = {"left_out": R["left_out"]}
    print("## Prompts left out for using the question's own clue\n")
    lo = R["left_out"]
    print(f"Total {sum(v['n_prompts_left_out'] for v in lo.values())} over {len(lo)} questions; per question: "
          + ", ".join(f"{q} {v['n_prompts_left_out']} (kept {v['n_prompts_kept']})" for q, v in lo.items()) + "\n")

    for check in ("V1", "V2"):
        out[check] = {}
        for rp in ("R", "L"):
            recs, nulls = R[rp][check], R[rp]["V5"][check]
            rows = {}
            for q in qs:
                pre = list(range(R["onsets"][q]))
                a = per_question(recs[q], nulls[q], pre, thr)
                b = per_question(recs[q], nulls[q], band, thr)
                sec = np.array(recs[q]["ranks_secondary"])
                a["null_mean_rank"] = float(np.mean(nulls[q]["mean_rank_pre"]))
                a["meets_secondary"] = bool((sec[pre] == 1).sum() >= thr * len(pre))
                b["null_mean_rank"] = float(np.mean(nulls[q]["mean_rank_band"]))
                rows[q] = {"pre_onset": a, "band": b}
            n_meet = sum(rows[q]["pre_onset"]["meets"] for q in qs)
            n_draws = len(nulls[qs[0]]["n_pre"])
            null_counts = [sum(nulls[q]["n_pre"][d] >= thr * R["onsets"][q] for q in qs) for d in range(n_draws)]
            null_band = [sum(nulls[q]["n_band"][d] >= thr * len(band) for q in qs) for d in range(n_draws)]
            by_fam = {}
            for f in fams:
                fq = [q for q in qs if fam[q] == f]
                by_fam[f] = {"n": len(fq), "meets": sum(rows[q]["pre_onset"]["meets"] for q in fq),
                             "meets_band": sum(rows[q]["band"]["meets"] for q in fq),
                             "mean_rank": float(np.mean([rows[q]["pre_onset"]["mean_rank"] for q in fq])),
                             "chance_rank": float(np.mean([rows[q]["pre_onset"]["chance_rank"] for q in fq])),
                             "null_mean_rank": float(np.mean([rows[q]["pre_onset"]["null_mean_rank"] for q in fq])),
                             "mean_rank_band": float(np.mean([rows[q]["band"]["mean_rank"] for q in fq]))}
            layers = list(range(0, nL, step))
            by_layer = []
            for l in layers:
                rk = np.array([recs[q]["ranks"][l] for q in qs])
                by_layer.append({"layer": l, "share_first": float((rk == 1).mean()), "mean_rank": float(rk.mean()),
                                 "null_share_first": float(np.mean([nulls[q]["p_first_by_layer"][l] for q in qs])),
                                 "null_mean_rank": float(np.mean([nulls[q]["mean_rank_by_layer"][l] for q in qs])),
                                 "n_before_onset": int(sum(l < R["onsets"][q] for q in qs))})
            chance = float(np.mean([rows[q]["pre_onset"]["chance_rank"] for q in qs]))
            out[check][rp] = {
                "rows": rows, "n_meet": n_meet, "n_meet_secondary": sum(rows[q]["pre_onset"]["meets_secondary"] for q in qs),
                "n_meet_band": sum(rows[q]["band"]["meets"] for q in qs),
                "null_n_meet_mean": float(np.mean(null_counts)), "null_n_meet_max": int(max(null_counts)),
                "p_null_ge": float(np.mean([c >= n_meet for c in null_counts])),
                "null_n_meet_band_mean": float(np.mean(null_band)),
                "mean_rank": float(np.mean([rows[q]["pre_onset"]["mean_rank"] for q in qs])),
                "null_mean_rank": float(np.mean([rows[q]["pre_onset"]["null_mean_rank"] for q in qs])),
                "chance_rank": chance, "by_family": by_fam, "by_layer": by_layer}
            o = out[check][rp]
            print(f"## {check} at {rp}\n")
            print(f"Questions meeting the rule (own bridge first on at least half of layers 0 .. onset - 1): "
                  f"**{n_meet} of 34** (secondary centring {o['n_meet_secondary']}); label-shuffled: mean "
                  f"{o['null_n_meet_mean']:.2f}, max {o['null_n_meet_max']}, p {o['p_null_ge']:.3f}. On layers 24-48: "
                  f"{o['n_meet_band']} (shuffled mean {o['null_n_meet_band_mean']:.2f}). Mean rank {o['mean_rank']:.2f}, "
                  f"shuffled {o['null_mean_rank']:.2f}, chance {chance:.2f}.\n")
            print("| Family | Questions | Meet the rule | Meet, layers 24-48 | Mean rank | Shuffled | Chance | Mean rank 24-48 |")
            print("|---|---|---|---|---|---|---|---|")
            for f, v in by_fam.items():
                print(f"| {f} | {v['n']} | {v['meets']} | {v['meets_band']} | {v['mean_rank']:.2f} | "
                      f"{v['null_mean_rank']:.2f} | {v['chance_rank']:.2f} | {v['mean_rank_band']:.2f} |")
            print("\n| Layer | Share ranked first | Shuffled | Mean rank | Shuffled | Questions before onset |")
            print("|---|---|---|---|---|---|")
            for v in by_layer:
                print(f"| {v['layer']} | {v['share_first']:.2f} | {v['null_share_first']:.2f} | {v['mean_rank']:.2f} | "
                      f"{v['null_mean_rank']:.2f} | {v['n_before_onset']} |")
            print()

    out["V2_reverse"] = {}
    for rp in ("R", "L"):
        recs, nulls = R[rp]["V2_reverse"], R[rp]["V5"]["V2_reverse"]
        ws = list(recs)
        meets = {w: bool((np.array(recs[w]["ranks"])[band] == 1).sum() >= thr * len(band)) for w in ws}
        n_draws = len(nulls[ws[0]]["n_band"])
        null_counts = [sum(nulls[w]["n_band"][d] >= thr * len(band) for w in ws) for d in range(n_draws)]
        mr = float(np.mean([np.mean(np.array(recs[w]["ranks"])[band]) for w in ws]))
        nmr = float(np.mean([np.mean(nulls[w]["mean_rank_band"]) for w in ws]))
        ch = float(np.mean([(recs[w]["n_kind"] + 1) / 2 for w in ws]))
        by_layer = [{"layer": l, "share_first": float(np.mean([recs[w]["ranks"][l] == 1 for w in ws])),
                     "null_share_first": float(np.mean([nulls[w]["p_first_by_layer"][l] for w in ws])),
                     "mean_rank": float(np.mean([recs[w]["ranks"][l] for w in ws]))} for l in range(0, nL, step)]
        out["V2_reverse"][rp] = {"n_words": len(ws), "n_meet_band": sum(meets.values()), "meets": meets,
                                 "null_n_meet_mean": float(np.mean(null_counts)), "null_n_meet_max": int(max(null_counts)),
                                 "mean_rank_band": mr, "null_mean_rank_band": nmr, "chance_rank": ch, "by_layer": by_layer}
        o = out["V2_reverse"][rp]
        print(f"## V2 reverse: \"Tell me about\" residual against direction A at {rp}\n")
        print(f"Words whose own direction A is nearest on at least half of layers 24-48: **{o['n_meet_band']} of "
              f"{len(ws)}** (shuffled mean {o['null_n_meet_mean']:.2f}, max {o['null_n_meet_max']}). Mean rank on 24-48 "
              f"{mr:.2f}, shuffled {nmr:.2f}, chance {ch:.2f}.\n")
        print("| Layer | Share ranked first | Shuffled | Mean rank |")
        print("|---|---|---|---|")
        for v in by_layer:
            print(f"| {v['layer']} | {v['share_first']:.2f} | {v['null_share_first']:.2f} | {v['mean_rank']:.2f} |")
        print()

    out["V3"] = {}
    for rp in ("R", "L"):
        V = R[rp]["V3"]
        same = np.sum([V[k]["same_sum"] for k in V], 0) / sum(V[k]["n_words"] for k in V)
        diff = np.sum([V[k]["diff_sum"] for k in V], 0) / sum(V[k]["n_diff_pairs"] for k in V)
        out["V3"][rp] = {"same": same.tolist(), "diff": diff.tolist(),
                         "by_kind": {k: {"same": V[k]["same_mean"], "diff": V[k]["diff_mean"]} for k in V}}
        print(f"## V3: cosine of direction A (at {rp}) with direction B\n")
        print("| Layer | Same word | Different words, same kind | " + " | ".join(f"{k} same / diff" for k in V) + " |")
        print("|---|---|---|" + "---|" * len(V))
        for l in range(0, nL, step):
            print(f"| {l} | {same[l]:.3f} | {diff[l]:.3f} | "
                  + " | ".join(f"{V[k]['same_mean'][l]:.2f} / {V[k]['diff_mean'][l]:.2f}" for k in V) + " |")
        print()

    ru = cfg["rules"]
    v1 = {rp: out["V1"][rp]["n_meet"] for rp in ("R", "L")}
    v1_met = {rp: n >= ru["V1_min_questions"] for rp, n in v1.items()}
    chosen = None
    if any(v1_met.values()):
        chosen = "L" if (v1_met["L"] and v1["L"] >= v1["R"]) else "R"
    v2 = {rp: out["V2"][rp]["n_meet"] for rp in ("R", "L")}
    v2_met = chosen is not None and v2[chosen] >= ru["V2_min_questions"]
    reading = ru["readings"]["not_V1"] if chosen is None else \
        (ru["readings"]["V1_and_V2"] if v2_met else ru["readings"]["V1_not_V2"])
    out["rules"] = {"V1_counts": v1, "V1_met_at": v1_met, "chosen_read_point": chosen, "V2_counts": v2,
                    "V2_met_at_chosen": bool(v2_met), "reading": reading}
    print("## What counts as shown\n")
    print(f"- V1 (at least {ru['V1_min_questions']} of 34 at one read point): R {v1['R']}, L {v1['L']} -> "
          f"{'met' if chosen else 'not met'}" + (f"; read point {chosen}" if chosen else ""))
    print(f"- V2 (at least {ru['V2_min_questions']} of 34 at the chosen read point): R {v2['R']}, L {v2['L']} -> "
          + ("not read" if chosen is None else ("met" if v2_met else "not met")))
    print(f"- Reading: {reading}")
    out["gpu_seconds_checks"] = R.get("gpu_seconds")
    (HERE / "summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
