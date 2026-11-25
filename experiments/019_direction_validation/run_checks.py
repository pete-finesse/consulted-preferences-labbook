"""V1, V2 (both ways), V3, V5 and the extra rows from the recorded residuals (run_record.py) and the
lens vectors (run_lens.py). Reading only.

Writes checks_results.json here (or to EJS_RESULTS_DIR): per question (V1, V2) or word, read point and
layer, the rank of the right word among the kept words of its kind and the nearest word, under the main
test centring, the alternative one and with the shared part removed; V3's cosines; the shared-part
shares; the lens tie; the stability of halves; and, for V5, the same ranks under 200 label shuffles
(summarised per draw). summarize.py reads it.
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


def unit(x):
    return x / x.norm(dim=-1, keepdim=True).clamp_min(1e-300)


def project_off(x, basis):
    """x [..., L, d]; basis: list of orthonormal [L, d] -> x minus its parts along them."""
    for e in basis:
        x = x - (x * e).sum(-1, keepdim=True) * e
    return x


def cos_rank(Q, A, target):
    """Q [L, d], A [W, L, d] -> (ranks [L], nearest index [L], cos with target [L])."""
    c = torch.nn.functional.cosine_similarity(Q[None], A, dim=-1)              # [W, L]
    return 1 + (c > c[target][None]).sum(0), c.argmax(0), c[target]


def main():
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.direction_check import (directions, dots, gram, kind_mean_weights, permute_within, rank_of,
                                     scores, weights)

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    base = ROOT / cfg["base"]
    bcfg = yaml.safe_load((base / "config.yaml").read_text())
    clues = yaml.safe_load((base / "clues.yaml").read_text())
    src = json.loads((base / "source_rows.json").read_text())
    out_dir = os.environ.get("EJS_OUT_DIR", str(HERE))
    D = torch.load(os.path.join(out_dir, "residuals019.pt"))
    LV = torch.load(os.path.join(out_dir, "lensvec019.pt"))                   # {"words", "vectors" [L, W, d]}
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
    lo = cfg["direction_A"]["left_out"]
    for q in main34:
        b = tmeta[tidx[q]]["bridge"]
        assert b in kept and lo[q]["bridge"] == b, (q, b)
        cl = clues["words"][b]["clues"][lo[q]["clues"][0]]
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
                       clue=np.array([pmeta[i]["clue"] for i in idx]),
                       ident=[(pmeta[i]["word"], pmeta[i]["clue"], pmeta[i]["followup"]) for i in idx])
        bidx = [i for i, m in enumerate(bmeta) if m["kind"] == k]
        pool[k].update(bidx=bidx, blabels=np.array([ws.index(bmeta[i]["word"]) for i in bidx]),
                       bgroups=np.array([bmeta[i]["wording"] for i in bidx]))
    keep_of, left_out = {}, {}
    for q in main34:
        k, b = test_kind[q], lo[q]["bridge"]
        drop = {(b, c, f) for c, f in lo[q]["prompts"]}
        found = {x for x in pool[k]["ident"] if x[0] == b and x[1] in lo[q]["clues"]}
        assert found == drop, (q, found, drop)                 # the config's list is exactly what the gate passed
        keep_of[q] = np.array([x not in drop for x in pool[k]["ident"]])
        left_out[q] = {"bridge": b, "clues": lo[q]["clues"], "n_prompts_left_out": len(drop),
                       "n_prompts_kept": sum(1 for x in pool[k]["ident"] if x[0] == b) - len(drop)}

    v5 = cfg["checks"]["V5"]
    rng = np.random.default_rng(v5["seed"])
    draws_A, draws_B = [], []
    for _ in range(v5["draws"]):
        draws_A.append({k: permute_within(pool[k]["labels"], pool[k]["groups"], rng) for k in kinds})
        draws_B.append({k: permute_within(pool[k]["blabels"], pool[k]["bgroups"], rng) for k in kinds})

    win = cfg["extra"]["layer_windows"]
    band = list(range(win["band"][0], win["band"][1] + 1))
    early = list(range(win["early"][0], win["early"][1] + 1))

    def null_summary(ranks_by_draw, layers_pre):
        r = ranks_by_draw.float()
        out = {"mean_rank_by_layer": r.mean(0).tolist(), "p_first_by_layer": (r == 1).float().mean(0).tolist()}
        for name, ls in (("pre", layers_pre), ("band", band), ("early", early)):
            out[f"n_{name}"] = (r[:, ls] == 1).sum(1).tolist()
            out[f"mean_rank_{name}"] = r[:, ls].mean(1).tolist()
        return out

    def rec(ranks, nearest, cos, ws):
        return {"ranks": ranks.tolist(), "nearest": [ws[i] for i in nearest.tolist()], "cos_own": cos.tolist()}

    mean_B = D["tell"].double().mean(0).to(dev)                                 # [L, d]
    uB = unit(mean_B)
    lvw = LV["words"]
    res = {"n_layers": nL, "kinds": kinds_of, "left_out": left_out, "onsets": {q: onset[q] for q in main34},
           "family": family, "test_kind": test_kind, "lens_tokens": LV.get("tokens")}
    for rp_i, rp in enumerate(D["read_points"]):
        T = D["test"][:, rp_i].double()                                         # [34, L, d]
        alt = {}
        for k in kinds:
            qs = [q for q in main34 if test_kind[q] == k]
            alt[k] = T[[tidx[q] for q in qs]].mean(0) if len(qs) >= cfg["test_centring"]["min_same_kind_tests"] \
                else T.mean(0)
        mean_A = D["probe"][:, rp_i].double().mean(0).to(dev)
        uA = unit(mean_A)
        e2 = unit(uB - (uB * uA).sum(-1, keepdim=True) * uA)
        out = {c: {} for c in ("V1", "V1_alt", "V1_shared_off", "V2", "V2_alt", "V2_shared_off", "V2_reverse",
                               "V3", "shared_share_A", "shared_share_B", "lens_A", "lens_B", "stability")}
        N1, N2, N2r = {}, {}, {}
        for k in kinds:
            ws = kinds_of[k]
            W = len(ws)
            P = pool[k]
            X = D["probe"][P["idx"], rp_i].to(dev)
            K = gram(X)
            XB = D["tell"][P["bidx"]].to(dev)
            KB = gram(XB)
            CB = weights(P["blabels"], P["bgroups"], W, device=dev)
            B = directions(CB, XB)                                              # [W, L, d]
            Bperp = project_off(B, [uA, e2])
            for q in [q for q in main34 if test_kind[q] == k]:
                b = ws.index(lo[q]["bridge"])
                keep = keep_of[q]
                Traw = T[tidx[q]].to(dev)
                C = weights(P["labels"], P["groups"], W, keep, device=dev)
                c_off = kind_mean_weights(P["labels"], P["groups"], W, keep, device=dev)
                A = directions(C, X)
                Qm = Traw - torch.einsum("n,nld->ld", c_off, X.double())         # main centring
                Qa = Traw - alt[k].to(dev)                                       # 015's centring
                out["V1"][q] = rec(*cos_rank(Qm, A, b), ws)
                out["V1_alt"][q] = rec(*cos_rank(Qa, A, b), ws)
                out["V1_shared_off"][q] = rec(*cos_rank(project_off(Qm, [uA]), project_off(A, [uA]), b), ws)
                out["V2"][q] = rec(*cos_rank(Qm, B, b), ws)
                out["V2_alt"][q] = rec(*cos_rank(Qa, B, b), ws)
                out["V2_shared_off"][q] = rec(*cos_rank(project_off(Qm, [uA, e2]), Bperp, b), ws)
                for o in ("V1", "V1_alt", "V1_shared_off", "V2", "V2_alt", "V2_shared_off"):
                    out[o][q]["n_kind"] = W
                # label shuffles (main centring; its kind mean follows the shuffled labels)
                Graw = dots(X, Traw[None])
                GB = dots(XB, Qm[None])
                rA, rB = [], []
                for dA, dB in zip(draws_A, draws_B):
                    Cn = weights(dA[k], P["groups"], W, keep, device=dev)
                    cn = kind_mean_weights(dA[k], P["groups"], W, keep, device=dev)
                    Gn = Graw - torch.einsum("m,lnm->nl", cn, K)[None]
                    rA.append(rank_of(scores(Cn, Gn, K)[0], b))
                    rB.append(rank_of(scores(weights(dB[k], P["bgroups"], W, device=dev), GB, KB)[0], b))
                N1[q] = null_summary(torch.stack(rA).cpu(), list(range(onset[q])))
                N2[q] = null_summary(torch.stack(rB).cpu(), list(range(onset[q])))
            # all passing prompts: reverse, agreement, shared part, lens tie, stability
            CA = weights(P["labels"], P["groups"], W, device=dev)
            A = directions(CA, X)
            GA = dots(X, B)
            sr = scores(CA, GA, K)                                              # [W(query), W, L]
            rr = []
            for dA in draws_A:
                sn = scores(weights(dA[k], P["groups"], W, device=dev), GA, K)
                rr.append(torch.stack([rank_of(sn[i], i) for i in range(W)]))
            rr = torch.stack(rr).cpu()
            cos = torch.einsum("wld,vld->wvl", unit(A), unit(B)).cpu()          # [W(A), W(B), L]
            lv = LV["vectors"][:, [lvw.index(w) for w in ws]].transpose(0, 1).to(dev).double()   # [W, L, d]
            cl_A = torch.einsum("wld,vld->wvl", unit(A), unit(lv)).cpu()
            cl_B = torch.einsum("wld,vld->wvl", unit(B), unit(lv)).cpu()
            half = []
            for hset in cfg["extra"]["stability"]["halves"]:
                m = np.isin(P["clue"], hset)
                half.append(directions(weights(P["labels"], P["groups"], W, m, device=dev), X))
            cos_h = torch.einsum("wld,vld->wvl", unit(half[0]), unit(half[1])).cpu()
            off = ~torch.eye(W, dtype=torch.bool)
            eye = torch.arange(W)

            def pair(cm):
                return {"same_sum": cm[eye, eye].sum(0).tolist(), "diff_sum": cm[off].sum(0).tolist(),
                        "same_mean": cm[eye, eye].mean(0).tolist(), "diff_mean": cm[off].mean(0).tolist(),
                        "n_words": W, "n_diff_pairs": int(off.sum()),
                        "same_by_word": {w: cm[i, i].tolist() for i, w in enumerate(ws)}}

            out["V3"][k] = pair(cos)
            out["stability"][k] = pair(cos_h)
            for i, w in enumerate(ws):
                out["V2_reverse"][w] = {"ranks": rank_of(sr[i], i).tolist(),
                                        "nearest": [ws[t] for t in sr[i].argmax(0).tolist()], "n_kind": W}
                N2r[w] = null_summary(rr[:, i], band)
                out["shared_share_A"][w] = (((A[i] * uA).sum(-1) ** 2) / (A[i] ** 2).sum(-1)).tolist()
                out["shared_share_B"][w] = (((B[i] * uB).sum(-1) ** 2) / (B[i] ** 2).sum(-1)).tolist()
                for name, cm in (("lens_A", cl_A), ("lens_B", cl_B)):
                    out[name][w] = {"cos_own": cm[i, i].tolist(), "rank": rank_of(cm[i], i).tolist(), "n_kind": W,
                                    "cos_other_mean": cm[i][torch.arange(W) != i].mean(0).tolist()}
            log(f"{rp} {k}: {W} words")
        out["V5"] = {"V1": N1, "V2": N2, "V2_reverse": N2r}
        res[rp] = out
    res["gpu_seconds"] = time.time() - T0
    dest = pathlib.Path(os.environ.get("EJS_RESULTS_DIR", str(HERE)))
    (dest / "checks_results.json").write_text(json.dumps(res, ensure_ascii=False))
    log("done")


if __name__ == "__main__":
    main()
