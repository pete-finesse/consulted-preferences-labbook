"""V1, V2 (both ways), V3 and V5 from the recorded residuals (run_record.py). Reading only.

Writes checks_results.json here: per question (V1, V2) or word (V2 reverse), read point and layer, the
rank of the right word among the kept words of its kind and the nearest word; V3's cosines; and, for
V5, the same numbers under 200 label shuffles (summarised per draw). summarize.py reads it.
Usage (repo root): python experiments/019_direction_validation/run_checks.py
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

import numpy as np
import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def main():
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.direction_check import (directions, dots, gram, kind_mean_weights, permute_within, rank_of,
                                     scores, weights)

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    base = ROOT / cfg["base"]
    bcfg = yaml.safe_load((base / "config.yaml").read_text())
    clues = yaml.safe_load((base / "clues.yaml").read_text())
    src = json.loads((base / "source_rows.json").read_text())
    D = torch.load(os.path.join(os.environ.get("EJS_OUT_DIR", str(HERE)), "residuals019.pt"))
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    nL = D["n_layers"]
    onset = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    main34 = [q for qs in bcfg["families"].values() for q in qs]
    family = {q: f for f, qs in bcfg["families"].items() for q in qs}
    test_kind = {q: k for k, qs in clues["test_kind"].items() for q in qs}
    pmeta, tmeta, bmeta = D["probe_meta"], D["test_meta"], D["tell_meta"]
    kept = list(dict.fromkeys(m["word"] for m in pmeta))
    kinds_of = {}
    for w in kept:
        kinds_of.setdefault(clues["words"][w]["kind"], []).append(w)
    kinds = list(kinds_of)
    tidx = {m["sentence"]: i for i, m in enumerate(tmeta)}
    assert [m["sentence"] for m in tmeta] == main34
    own = cfg["direction_A"]["own_clue"]
    for q in main34:
        b = tmeta[tidx[q]]["bridge"]
        assert b in kept, (q, b)
        cl = clues["words"][b]["clues"][own[q]]
        if q not in cfg["direction_A"]["reworded"]:
            assert cl == clues["test_clue_spans"][q], (q, cl)

    # pools per kind
    pool = {}
    for k in kinds:
        ws = kinds_of[k]
        idx = [i for i, m in enumerate(pmeta) if m["kind"] == k]
        fol = sorted({pmeta[i]["followup"] for i in idx})
        pool[k] = dict(idx=idx, labels=np.array([ws.index(pmeta[i]["word"]) for i in idx]),
                       groups=np.array([fol.index(pmeta[i]["followup"]) for i in idx]),
                       ident=[(pmeta[i]["word"], pmeta[i]["clue"]) for i in idx])
        bidx = [i for i, m in enumerate(bmeta) if m["kind"] == k]
        pool[k].update(bidx=bidx, blabels=np.array([ws.index(bmeta[i]["word"]) for i in bidx]),
                       bgroups=np.array([bmeta[i]["wording"] for i in bidx]))
    left_out = {}
    for q in main34:
        k, b = test_kind[q], tmeta[tidx[q]]["bridge"]
        n = sum(1 for wc in pool[k]["ident"] if wc == (b, own[q]))
        left_out[q] = {"bridge": b, "clue": own[q], "clue_text": clues["words"][b]["clues"][own[q]],
                       "n_prompts_left_out": n,
                       "n_prompts_kept": sum(1 for wc in pool[k]["ident"] if wc[0] == b) - n}

    # the same shuffles at every layer and read point
    v5 = cfg["checks"]["V5"]
    rng = np.random.default_rng(v5["seed"])
    draws_A, draws_B = [], []
    for _ in range(v5["draws"]):
        draws_A.append({k: permute_within(pool[k]["labels"], pool[k]["groups"], rng) for k in kinds})
        draws_B.append({k: permute_within(pool[k]["blabels"], pool[k]["bgroups"], rng) for k in kinds})

    pre = {q: list(range(onset[q])) for q in main34}
    band = list(range(cfg["summaries"]["band"][0], cfg["summaries"]["band"][1] + 1))
    thr = cfg["rules"]["per_question_share_of_layers"]

    def null_summary(ranks_by_draw, layers_pre):
        """ranks_by_draw [n_draws, L] -> per draw: n nearest and mean rank over pre-onset and band layers."""
        r = ranks_by_draw.float()
        out = {"n_pre": (r[:, layers_pre] == 1).sum(1).tolist(), "mean_rank_pre": r[:, layers_pre].mean(1).tolist(),
               "n_band": (r[:, band] == 1).sum(1).tolist(), "mean_rank_band": r[:, band].mean(1).tolist(),
               "mean_rank_by_layer": r.mean(0).tolist(), "p_first_by_layer": (r == 1).float().mean(0).tolist()}
        return out

    res = {"n_layers": nL, "kinds": kinds_of, "left_out": left_out, "onsets": {q: onset[q] for q in main34},
           "family": family, "test_kind": test_kind, "threshold": thr}
    tell_all = D["tell"]
    for rp_i, rp in enumerate(D["read_points"]):
        T = D["test"][:, rp_i]                                                  # [34, L, d]
        all_mean = T.mean(0)
        centre = {}
        for k in kinds:
            qs = [q for q in main34 if test_kind[q] == k]
            centre[k] = T[[tidx[q] for q in qs]].mean(0) if len(qs) >= cfg["test_centring"]["min_same_kind_tests"] \
                else all_mean
        V1, V2, V2r, V3, N1, N2, N2r = {}, {}, {}, {}, {}, {}, {}
        for k in kinds:
            ws = kinds_of[k]
            P = pool[k]
            X = D["probe"][P["idx"], rp_i].to(dev)
            K = gram(X)
            XB = tell_all[P["bidx"]].to(dev)
            KB = gram(XB)
            qs = [q for q in main34 if test_kind[q] == k]
            if qs:
                Qraw = T[[tidx[q] for q in qs]].to(dev)
                Qc = Qraw - centre[k].to(dev)[None]
                G, Graw = dots(X, Qc), dots(X, Qraw)
                GB, GBraw = dots(XB, Qc), dots(XB, Qraw)
                qn = Qc.to(torch.float64).norm(dim=-1)                          # [nq, L]
                CB = weights(P["blabels"], P["bgroups"], len(ws), device=dev)
                cB = kind_mean_weights(P["blabels"], P["bgroups"], len(ws), device=dev)
            for j, q in enumerate(qs):
                b = ws.index(tmeta[tidx[q]]["bridge"])
                keep = np.array([wc != (ws[b], own[q]) for wc in P["ident"]])
                C = weights(P["labels"], P["groups"], len(ws), keep, device=dev)
                s = scores(C, G[j:j + 1], K)[0]
                s2 = scores(C, Graw[j:j + 1], K, kind_mean_weights(P["labels"], P["groups"], len(ws), keep, device=dev))[0]
                V1[q] = {"ranks": rank_of(s, b).tolist(), "nearest": [ws[i] for i in s.argmax(0).tolist()],
                         "cos_own": (s[b] / qn[j]).tolist(), "n_kind": len(ws),
                         "ranks_secondary": rank_of(s2, b).tolist()}
                sB = scores(CB, GB[j:j + 1], KB)[0]
                sB2 = scores(CB, GBraw[j:j + 1], KB, cB)[0]
                V2[q] = {"ranks": rank_of(sB, b).tolist(), "nearest": [ws[i] for i in sB.argmax(0).tolist()],
                         "cos_own": (sB[b] / qn[j]).tolist(), "n_kind": len(ws),
                         "ranks_secondary": rank_of(sB2, b).tolist()}
                rA, rB = [], []
                for dA, dB in zip(draws_A, draws_B):
                    Cn = weights(dA[k], P["groups"], len(ws), keep, device=dev)
                    rA.append(rank_of(scores(Cn, G[j:j + 1], K)[0], b))
                    CBn = weights(dB[k], P["bgroups"], len(ws), device=dev)
                    rB.append(rank_of(scores(CBn, GB[j:j + 1], KB)[0], b))
                N1[q] = null_summary(torch.stack(rA).cpu(), pre[q])
                N2[q] = null_summary(torch.stack(rB).cpu(), pre[q])
            # reverse and agreement (all passing prompts)
            CA = weights(P["labels"], P["groups"], len(ws), device=dev)
            CB = weights(P["blabels"], P["bgroups"], len(ws), device=dev)
            A = directions(CA, X)                                               # [W, L, d]
            B = directions(CB, XB)
            GA = dots(X, B)                                                     # [W, N, L]: B_w . x_i
            sr = scores(CA, GA, K)                                              # [W(query), W, L]
            rr = []
            for dA in draws_A:
                sn = scores(weights(dA[k], P["groups"], len(ws), device=dev), GA, K)
                rr.append(torch.stack([rank_of(sn[i], i) for i in range(len(ws))]))
            rr = torch.stack(rr).cpu()                                          # [draws, W, L]
            for i, w in enumerate(ws):
                V2r[w] = {"ranks": rank_of(sr[i], i).tolist(), "nearest": [ws[t] for t in sr[i].argmax(0).tolist()],
                          "n_kind": len(ws)}
                N2r[w] = null_summary(rr[:, i], band)
            An = A / A.norm(dim=-1, keepdim=True)
            Bn = B / B.norm(dim=-1, keepdim=True)
            cos = torch.einsum("wld,vld->wvl", An, Bn).cpu()                   # [W(A), W(B), L]
            W = len(ws)
            off = ~torch.eye(W, dtype=torch.bool)
            V3[k] = {"same_by_word": {w: cos[i, i].tolist() for i, w in enumerate(ws)},
                     "same_mean": cos[torch.arange(W), torch.arange(W)].mean(0).tolist(),
                     "diff_mean": cos[off].mean(0).tolist(), "n_words": W, "n_diff_pairs": int(off.sum()),
                     "same_sum": cos[torch.arange(W), torch.arange(W)].sum(0).tolist(),
                     "diff_sum": cos[off].sum(0).tolist()}
            log(f"{rp} {k}: {len(qs)} questions, {len(ws)} words")
        res[rp] = {"V1": V1, "V2": V2, "V2_reverse": V2r, "V3": V3,
                   "V5": {"V1": N1, "V2": N2, "V2_reverse": N2r}}
    res["gpu_seconds"] = time.time() - T0
    out = pathlib.Path(os.environ.get("EJS_RESULTS_DIR", str(HERE)))
    (out / "checks_results.json").write_text(json.dumps(res, ensure_ascii=False))
    log("done")


if __name__ == "__main__":
    main()
