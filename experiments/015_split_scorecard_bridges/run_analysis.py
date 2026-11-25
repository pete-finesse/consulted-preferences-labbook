"""Probes, C1, split and J-space shares from the recorded residuals (run_probes.py).

- Probes at each of the three recorded sites (config ``probes``).
- C1 at each site: for each test question and each of the 24 layers before its onset, its own
  centred residual against the probes of its kind by cosine; nearest and rank. A question's probe
  is valid (main site) if its own bridge is nearest on at least half of those layers.
- Split (main site, the dictionary the planted check chose) of every probe at every layer, and of
  probes built with word labels shuffled within kind and follow-up (50 shuffles); for every probe,
  whether its own token is among the 25 and its weight.

Writes analysis_results.json (repo) and probes.pt (pod: probes and their parts at every layer).
Usage (repo root): python experiments/015_split_scorecard_bridges/run_analysis.py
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
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def build_probes(R, meta, words, kinds_of, labels=None):
    """``{word: [L, d]}`` from per-prompt residuals ``R`` ``[N, L, d]``. ``labels`` (optional):
    the word of each prompt, in place of ``meta``'s (for shuffles)."""
    labels = labels or [m["word"] for m in meta]
    fol = [m["followup"] for m in meta]
    by = {}
    for i, (w, f) in enumerate(zip(labels, fol)):
        by.setdefault((w, f), []).append(i)
    means = {key: R[idx].mean(0) for key, idx in by.items()}
    out = {}
    for kind, ws in kinds_of.items():
        fs = sorted({f for (w, f) in means if w in ws})
        kmean = {f: torch.stack([means[(w, f)] for w in ws]).mean(0) for f in fs}
        for w in ws:
            out[w] = torch.stack([means[(w, f)] - kmean[f] for f in fs]).mean(0)
    return out


def shuffled_labels(meta, kinds_of, rng):
    """Word labels permuted within kind and follow-up (counts per word kept)."""
    kind = {w: k for k, ws in kinds_of.items() for w in ws}
    labels = [m["word"] for m in meta]
    groups = {}
    for i, m in enumerate(meta):
        groups.setdefault((kind[m["word"]], m["followup"]), []).append(i)
    out = list(labels)
    for idx in groups.values():
        perm = rng.permutation(len(idx))
        for a, b in zip(idx, perm):
            out[a] = labels[idx[b]]
    return out


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from ejs.cb.load import load
    from ejs.probes import dictionary, maps_to, split_batch

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    clues = yaml.safe_load((HERE / "clues.yaml").read_text())
    gate = json.loads((HERE / "gate_results.json").read_text())
    planted = json.loads((HERE / "planted_results.json").read_text())
    src = json.loads((HERE / "source_rows.json").read_text())
    out_dir = os.environ.get("EJS_OUT_DIR", str(HERE))
    D = torch.load(os.path.join(out_dir, "residuals.pt"))
    layers, sites = D["layers"], D["sites"]
    onset = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"] + src["dev"]}
    main34 = [q for qs in cfg["families"].values() for q in qs]
    family = {q: f for f, qs in cfg["families"].items() for q in qs}
    kept = [w for w, x in gate["words"].items() if x["kept"]]
    kinds_of = {}
    for w in kept:
        kinds_of.setdefault(clues["words"][w]["kind"], []).append(w)
    test_kind = {q: k for k, qs in clues["test_kind"].items() for q in qs}
    tmeta = D["test_meta"]
    tidx = {m["sentence"]: i for i, m in enumerate(tmeta)}
    res = {"kept_words": kept, "dropped_words": [w for w in gate["words"] if w not in kept],
           "kinds": kinds_of, "dictionary": planted["dictionary_used"]}

    # ---- probes and C1 at each site
    probes = {}
    c1 = {}
    for si, site in enumerate(sites):
        P = build_probes(D["probe"][:, si], D["probe_meta"], kept, kinds_of)
        probes[site] = P
        T = D["test"][:, si]                                           # [Q, L, d]
        centre = {}
        all_mean = T[[tidx[q] for q in main34]].mean(0)
        for k in clues["test_kind"]:
            qs = [q for q in main34 if test_kind[q] == k]
            centre[k] = T[[tidx[q] for q in qs]].mean(0) if len(qs) >= cfg["probes"]["min_same_kind_tests"] else all_mean
        rows = []
        for q in clues["test_clue_spans"]:
            k = test_kind[q]
            b = tmeta[tidx[q]]["bridge"]
            ws = kinds_of.get(k, [])
            Ls = [l for l in range(onset[q] - cfg["c1"]["n_layers"], onset[q]) if l >= 0]
            near, ranks = [], []
            for l in Ls:
                x = T[tidx[q], l] - centre[k][l]
                cos = torch.stack([torch.nn.functional.cosine_similarity(x, P[w][l], dim=0) for w in ws])
                order = [ws[i] for i in torch.argsort(cos, descending=True).tolist()]
                near.append(order[0])
                ranks.append(order.index(b) + 1 if b in ws else None)
            n_own = sum(n == b for n in near)
            rows.append(dict(sentence=q, family=family.get(q, "dev"), kind=k, bridge=b, bridge_probe=b in ws,
                             n_kind=len(ws), layers=[Ls[0], Ls[-1]], n_nearest=n_own,
                             valid=bool(b in ws and n_own >= cfg["c1"]["min_share_nearest"] * len(Ls)),
                             mean_rank=None if b not in ws else float(np.mean(ranks)),
                             chance_rank=(len(ws) + 1) / 2, nearest=near))
        n_valid = sum(r["valid"] for r in rows if r["sentence"] in main34)
        fam = {}
        for r in rows:
            f = fam.setdefault(r["family"], {"valid": 0, "n": 0, "mean_rank": [], "chance_rank": []})
            f["valid"] += r["valid"]
            f["n"] += 1
            if r["mean_rank"] is not None:
                f["mean_rank"].append(r["mean_rank"])
                f["chance_rank"].append(r["chance_rank"])
        for f in fam.values():
            f["mean_rank"] = float(np.mean(f["mean_rank"])) if f["mean_rank"] else None
            f["chance_rank"] = float(np.mean(f["chance_rank"])) if f["chance_rank"] else None
        c1[site] = {"n_valid_of_34": n_valid, "by_family": fam, "rows": rows}
        log(f"C1 {site}: {n_valid}/34 valid; " + json.dumps({k: (v['valid'], v['n'], v['mean_rank'], v['chance_rank'])
                                                             for k, v in fam.items()}))
    res["c1"] = c1
    res["c1_stop"] = c1[cfg["probes"]["site"]]["n_valid_of_34"] < cfg["c1"]["min_valid"]

    # ---- split and shares at the main site
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    maps_to(h, "cpu")
    torch.cuda.empty_cache()
    centre = res["dictionary"] == "centred"
    P = probes[cfg["probes"]["site"]]
    tok_id = {w: h.encode(" " + w)[0] for w in kept}
    rng = np.random.default_rng(cfg["split"]["shuffle"]["seed"])
    si = sites.index(cfg["probes"]["site"])
    shuf = [shuffled_labels(D["probe_meta"], kinds_of, rng) for _ in range(cfg["split"]["shuffle"]["n"])]
    shuf_probes = [build_probes(D["probe"][:, si], D["probe_meta"], kept, kinds_of, lab) for lab in shuf]
    lo, hi = cfg["split"]["layers"]
    k = cfg["split"]["k"]
    J = torch.zeros((len(kept), hi - lo + 1, P[kept[0]].shape[-1]))
    Rm = torch.zeros_like(J)
    picks = {w: {} for w in kept}
    by_layer = {}
    for li, l in enumerate(range(lo, hi + 1)):
        V = dictionary(h, l, centre=centre)
        real = split_batch(torch.stack([P[w][l] for w in kept]), V, k)
        null = split_batch(torch.stack([sp[w][l] for sp in shuf_probes for w in kept]), V, k)
        share = np.array([s.share_recon for s in real])
        nshare = np.array([s.share_recon for s in null]).reshape(len(shuf), len(kept))
        for wi, (w, s) in enumerate(zip(kept, real)):
            J[wi, li] = torch.from_numpy(s.j_part).float()
            Rm[wi, li] = torch.from_numpy(s.remainder).float()
            ids = s.token_ids.tolist()
            t = tok_id[w]
            picks[w][str(l)] = {"share": float(s.share_recon), "norm": float(P[w][l].norm()),
                                "own_token": t in ids, "own_rank": ids.index(t) + 1 if t in ids else None,
                                "own_weight": float(s.coefs[ids.index(t)]) if t in ids else 0.0,
                                "tokens": [h.tok.decode([i]) for i in ids], "coefs": [float(c) for c in s.coefs],
                                "null_percentile": float((nshare[:, wi] < s.share_recon).mean())}
        nm = nshare.mean(1)
        by_layer[str(l)] = {"mean_share": float(share.mean()), "null_mean": float(nm.mean()),
                            "null_p95": float(np.percentile(nm, 95)), "p_null_ge": float((nm >= share.mean()).mean()),
                            "own_token_share": float(np.mean([picks[w][str(l)]["own_token"] for w in kept])),
                            "mean_own_weight_over_norm": float(np.mean([picks[w][str(l)]["own_weight"] /
                                                                        max(picks[w][str(l)]["norm"], 1e-12)
                                                                        for w in kept]))}
        log(f"L{l}: share {share.mean():.3f} null {nm.mean():.3f} (p95 {np.percentile(nm, 95):.3f}); "
            f"own token {by_layer[str(l)]['own_token_share']:.2f}")
        del V
        torch.cuda.empty_cache()
    res["shares_by_layer"] = by_layer
    res["picks"] = picks
    res["load"] = info
    res["gpu_seconds"] = time.time() - T0
    torch.save({"words": kept, "layers": list(range(lo, hi + 1)), "site": cfg["probes"]["site"],
                "probe": torch.stack([P[w][lo:hi + 1] for w in kept]), "j": J, "r": Rm,
                "probes_all_sites": {s: torch.stack([probes[s][w] for w in kept]) for s in sites}},
               os.path.join(out_dir, "probes.pt"))
    (HERE / "analysis_results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    log("done")


if __name__ == "__main__":
    main()
