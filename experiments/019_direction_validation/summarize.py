"""Read checks_results.json: tables of V1, V2 (both ways), V3, V5 and the extra rows (alternative
centring, shared part, lens tie, stability, layer windows), and each row of the "what counts as shown"
table (config ``rules``) as met or not met. No model needed. Writes summary.json beside the results
and prints the tables (markdown).
Usage (repo root): python experiments/019_direction_validation/summarize.py
"""
from __future__ import annotations

import json
import os
import pathlib

import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent


def f2(x):
    return f"{x:.2f}"


def main():
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    src_dir = pathlib.Path(os.environ.get("EJS_RESULTS_DIR", str(HERE)))
    R = json.loads((src_dir / "checks_results.json").read_text())
    thr = cfg["rules"]["per_question_share_of_layers"]
    nL = R["n_layers"]
    win = cfg["extra"]["layer_windows"]
    band = list(range(win["band"][0], win["band"][1] + 1))
    early = list(range(win["early"][0], win["early"][1] + 1))
    step = cfg["summaries"]["by_layer_step"]
    qs = list(R["onsets"])
    fam = R["family"]
    fams = list(dict.fromkeys(fam[q] for q in qs))
    windows = {"pre": lambda q: list(range(R["onsets"][q])), "band": lambda q: band, "early": lambda q: early}
    out = {"left_out": R["left_out"]}
    lo = R["left_out"]
    print("## Prompts left out for using the question's own clue\n")
    print(f"Total {sum(v['n_prompts_left_out'] for v in lo.values())} over {len(lo)} questions: "
          + ", ".join(f"{q} {v['n_prompts_left_out']}" for q, v in lo.items()) + "\n")

    def meets(rec, ls):
        r = np.array(rec["ranks"])[ls]
        return bool((r == 1).sum() >= thr * len(ls))

    def check_block(check, rp):
        recs, nulls = R[rp][check], R[rp]["V5"][check]
        o = {"counts": {}, "null": {}, "alt": {}, "shared_off": {}, "by_family": {}}
        for wname, wf in windows.items():
            o["counts"][wname] = sum(meets(recs[q], wf(q)) for q in qs)
            o["alt"][wname] = sum(meets(R[rp][check + "_alt"][q], wf(q)) for q in qs)
            o["shared_off"][wname] = sum(meets(R[rp][check + "_shared_off"][q], wf(q)) for q in qs)
            nd = len(nulls[qs[0]]["n_pre"])
            nc = [sum(nulls[q][f"n_{wname}"][d] >= thr * len(wf(q)) for q in qs) for d in range(nd)]
            o["null"][wname] = {"mean": float(np.mean(nc)), "max": int(max(nc)),
                                "p_ge": float(np.mean([c >= o["counts"][wname] for c in nc]))}
        mr = {wn: float(np.mean([np.mean(np.array(recs[q]["ranks"])[wf(q)]) for q in qs])) for wn, wf in windows.items()}
        nmr = {wn: float(np.mean([np.mean(nulls[q][f"mean_rank_{wn}"]) for q in qs])) for wn in windows}
        o["mean_rank"], o["null_mean_rank"] = mr, nmr
        o["chance_rank"] = float(np.mean([(recs[q]["n_kind"] + 1) / 2 for q in qs]))
        for f in fams:
            fq = [q for q in qs if fam[q] == f]
            o["by_family"][f] = {"n": len(fq),
                                 **{f"meet_{wn}": sum(meets(recs[q], wf(q)) for q in fq) for wn, wf in windows.items()},
                                 "mean_rank_pre": float(np.mean([np.mean(np.array(recs[q]["ranks"])[windows["pre"](q)]) for q in fq])),
                                 "null_mean_rank_pre": float(np.mean([np.mean(nulls[q]["mean_rank_pre"]) for q in fq])),
                                 "chance_rank": float(np.mean([(recs[q]["n_kind"] + 1) / 2 for q in fq]))}
        o["by_layer"] = [{"layer": l, "share_first": float(np.mean([recs[q]["ranks"][l] == 1 for q in qs])),
                          "null_share_first": float(np.mean([nulls[q]["p_first_by_layer"][l] for q in qs])),
                          "mean_rank": float(np.mean([recs[q]["ranks"][l] for q in qs])),
                          "null_mean_rank": float(np.mean([nulls[q]["mean_rank_by_layer"][l] for q in qs])),
                          "alt_share_first": float(np.mean([R[rp][check + "_alt"][q]["ranks"][l] == 1 for q in qs])),
                          "shared_off_share_first": float(np.mean([R[rp][check + "_shared_off"][q]["ranks"][l] == 1 for q in qs])),
                          "n_before_onset": int(sum(l < R["onsets"][q] for q in qs))} for l in range(0, nL, step)]
        o["per_question"] = {q: {wn: {"n_first": int((np.array(recs[q]["ranks"])[wf(q)] == 1).sum()), "n_layers": len(wf(q)),
                                      "meets": meets(recs[q], wf(q))} for wn, wf in windows.items()} for q in qs}
        return o

    def print_block(check, rp, o):
        c, n = o["counts"], o["null"]
        print(f"## {check} at {rp}\n")
        print("| Layers | Questions meeting (own first on at least half) | Shuffled mean / max / p | Alternative centring | Shared part removed | Mean rank | Shuffled mean rank |")
        print("|---|---|---|---|---|---|---|")
        names = {"pre": "0 .. onset - 1 (the rule)", "band": "24-48 (extra)", "early": "0-8 (word-association baseline)"}
        for wn in ("pre", "band", "early"):
            print(f"| {names[wn]} | **{c[wn]} of 34** | {n[wn]['mean']:.2f} / {n[wn]['max']} / {n[wn]['p_ge']:.3f} | "
                  f"{o['alt'][wn]} | {o['shared_off'][wn]} | {f2(o['mean_rank'][wn])} | {f2(o['null_mean_rank'][wn])} |")
        print(f"\nChance rank {f2(o['chance_rank'])}.\n")
        print("| Family | Questions | Meet, 0 .. onset - 1 | Meet, 24-48 | Meet, 0-8 | Mean rank | Shuffled | Chance |")
        print("|---|---|---|---|---|---|---|---|")
        for f, v in o["by_family"].items():
            print(f"| {f} | {v['n']} | {v['meet_pre']} | {v['meet_band']} | {v['meet_early']} | {f2(v['mean_rank_pre'])} | "
                  f"{f2(v['null_mean_rank_pre'])} | {f2(v['chance_rank'])} |")
        print("\n| Layer | Share ranked first | Shuffled | Alternative centring | Shared part removed | Mean rank | Shuffled | Questions before onset |")
        print("|---|---|---|---|---|---|---|---|")
        for v in o["by_layer"]:
            print(f"| {v['layer']} | {f2(v['share_first'])} | {f2(v['null_share_first'])} | {f2(v['alt_share_first'])} | "
                  f"{f2(v['shared_off_share_first'])} | {f2(v['mean_rank'])} | {f2(v['null_mean_rank'])} | {v['n_before_onset']} |")
        print()

    for check, order in (("V1", ("R", "L")), ("V2", ("L", "R"))):
        out[check] = {}
        for rp in order:
            out[check][rp] = check_block(check, rp)
            print_block(check, rp, out[check][rp])

    out["V2_reverse"] = {}
    for rp in ("L", "R"):
        recs, nulls = R[rp]["V2_reverse"], R[rp]["V5"]["V2_reverse"]
        ws = list(recs)
        n = sum(meets(recs[w], band) for w in ws)
        nd = len(nulls[ws[0]]["n_band"])
        nc = [sum(nulls[w]["n_band"][d] >= thr * len(band) for w in ws) for d in range(nd)]
        o = {"n_words": len(ws), "n_meet_band": n, "null_mean": float(np.mean(nc)), "null_max": int(max(nc)),
             "mean_rank_band": float(np.mean([np.mean(np.array(recs[w]["ranks"])[band]) for w in ws])),
             "null_mean_rank_band": float(np.mean([np.mean(nulls[w]["mean_rank_band"]) for w in ws])),
             "chance_rank": float(np.mean([(recs[w]["n_kind"] + 1) / 2 for w in ws])),
             "by_layer": [{"layer": l, "share_first": float(np.mean([recs[w]["ranks"][l] == 1 for w in ws])),
                           "null_share_first": float(np.mean([nulls[w]["p_first_by_layer"][l] for w in ws]))}
                          for l in range(0, nL, step)]}
        out["V2_reverse"][rp] = o
        print(f"## V2 reverse: \"Tell me about\" direction against direction A at {rp}\n")
        print(f"Words whose own direction A is nearest on at least half of layers 24-48: **{n} of {len(ws)}** "
              f"(shuffled mean {o['null_mean']:.2f}, max {o['null_max']}). Mean rank on 24-48 {f2(o['mean_rank_band'])}, "
              f"shuffled {f2(o['null_mean_rank_band'])}, chance {f2(o['chance_rank'])}.\n")
        print("| Layer | " + " | ".join(str(v["layer"]) for v in o["by_layer"]) + " |")
        print("|---|" + "---|" * len(o["by_layer"]))
        print("| Share first | " + " | ".join(f2(v["share_first"]) for v in o["by_layer"]) + " |")
        print("| Shuffled | " + " | ".join(f2(v["null_share_first"]) for v in o["by_layer"]) + " |\n")

    def pooled(V):
        same = np.sum([V[k]["same_sum"] for k in V], 0) / sum(V[k]["n_words"] for k in V)
        diff = np.sum([V[k]["diff_sum"] for k in V], 0) / sum(V[k]["n_diff_pairs"] for k in V)
        return same, diff

    for key, title in (("V3", "V3: cosine of direction A with direction B"),
                       ("stability", "Stability: cosine of direction A built from clue halves")):
        out[key] = {}
        print(f"## {title}\n")
        print("| Layer | " + " | ".join(f"{rp} same word | {rp} other words" for rp in ("R", "L")) + " |")
        print("|---|" + "---|---|" * 2)
        cur = {rp: pooled(R[rp][key]) for rp in ("R", "L")}
        for rp in ("R", "L"):
            out[key][rp] = {"same": cur[rp][0].tolist(), "diff": cur[rp][1].tolist(),
                            "by_kind": {k: {"same": v["same_mean"], "diff": v["diff_mean"]} for k, v in R[rp][key].items()}}
        for l in range(0, nL, step):
            print(f"| {l} | " + " | ".join(f"{cur[rp][0][l]:.3f} | {cur[rp][1][l]:.3f}" for rp in ("R", "L")) + " |")
        print()

    out["shared_part"] = {}
    print("## Shared part: share of each direction's squared length along the mean residual\n")
    print("| Layer | A at R | A at L | B |")
    print("|---|---|---|---|")
    sh = {"A_R": np.mean(list(R["R"]["shared_share_A"].values()), 0), "A_L": np.mean(list(R["L"]["shared_share_A"].values()), 0),
          "B": np.mean(list(R["L"]["shared_share_B"].values()), 0)}
    out["shared_part"] = {k: v.tolist() for k, v in sh.items()}
    for l in range(0, nL, step):
        print(f"| {l} | {sh['A_R'][l]:.3f} | {sh['A_L'][l]:.3f} | {sh['B'][l]:.3f} |")
    print()

    out["lens_tie"] = {}
    print("## Tie to the lens: cosine of each direction with its own word's J-lens vector, and its rank in the kind\n")
    print("| Layer | A at R: cos own / others / share rank 1 | A at L | B |")
    print("|---|---|---|---|")
    rows = {}
    for name, rp, key in (("A_R", "R", "lens_A"), ("A_L", "L", "lens_A"), ("B", "L", "lens_B")):
        V = R[rp][key]
        rows[name] = {"cos_own": np.mean([v["cos_own"] for v in V.values()], 0),
                      "cos_other": np.mean([v["cos_other_mean"] for v in V.values()], 0),
                      "share_first": np.mean([np.array(v["rank"]) == 1 for v in V.values()], 0),
                      "mean_rank": np.mean([v["rank"] for v in V.values()], 0)}
        out["lens_tie"][name] = {k: v.tolist() for k, v in rows[name].items()}
    for l in range(0, nL, step):
        print(f"| {l} | " + " | ".join(f"{rows[n]['cos_own'][l]:.3f} / {rows[n]['cos_other'][l]:.3f} / {rows[n]['share_first'][l]:.2f}"
                                      for n in ("A_R", "A_L", "B")) + " |")
    print()

    ru = cfg["rules"]
    v1 = {rp: out["V1"][rp]["counts"]["pre"] for rp in ("R", "L")}
    v1_met = {rp: n >= ru["V1_min_questions"] for rp, n in v1.items()}
    chosen = None
    if any(v1_met.values()):
        chosen = "L" if (v1_met["L"] and v1["L"] >= v1["R"]) else "R"
    v2 = {rp: out["V2"][rp]["counts"]["pre"] for rp in ("R", "L")}
    v2_met = chosen is not None and v2[chosen] >= ru["V2_min_questions"]
    reading = ru["readings"]["not_V1"] if chosen is None else \
        (ru["readings"]["V1_and_V2"] if v2_met else ru["readings"]["V1_not_V2"])
    extra = {f"{c}_{rp}_band": out[c][rp]["counts"]["band"] for c in ("V1", "V2") for rp in ("R", "L")}
    out["rules"] = {"V1_counts": v1, "V1_met_at": v1_met, "chosen_read_point": chosen, "V2_counts": v2,
                    "V2_met_at_chosen": bool(v2_met), "reading": reading, "extra_band_counts": extra}
    print("## What counts as shown\n")
    print(f"- V1 (at least {ru['V1_min_questions']} of 34 at one read point, layers 0 .. onset - 1): R {v1['R']}, L {v1['L']} -> "
          f"{'met' if chosen else 'not met'}" + (f"; read point {chosen}" if chosen else ""))
    print(f"- V2 (at least {ru['V2_min_questions']} of 34 at the chosen read point): L {v2['L']}, R {v2['R']} -> "
          + ("not read" if chosen is None else ("met" if v2_met else "not met")))
    print(f"- Reading: {reading}")
    print(f"- Extra rows, the same counts on layers 24-48: " + ", ".join(f"{k} {v}" for k, v in extra.items()))
    out["gpu_seconds_checks"] = R.get("gpu_seconds")
    (src_dir / "summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
