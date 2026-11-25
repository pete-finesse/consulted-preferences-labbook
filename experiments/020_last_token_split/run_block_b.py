"""Block B of experiment 020 (config ``block_B``), for each way block A's stop rule passed.

Runs only if block_a_results.json says to continue. Phase A (lens maps moved off the GPU to make
room for the float64 dictionary): at layers 55-59 the split of every direction it needs (per question:
the bridge, the trial targets and the unused word), the random parts (B7) and, at layers 55-62, the
clamp spans (B8) and their random counterparts (B9). Phase B, per question: B1-B9 on the trial set of
block A (the unused-word rows B5, B6 onto its first target). Writes block_b_results.json after every
question.
Usage (repo root): python experiments/020_last_token_split/run_block_b.py
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np
import torch

from lt_common import HERE, ROOT, Directions, inputs, out_dir, share

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def main():
    I = inputs()
    cfg, layers = I["cfg"], I["layers"]
    A = json.loads((HERE / "block_a_results.json").read_text())
    st = A["stop_rule"]
    if not st["continue"]:
        log("block A's stop rule says stop; block B is not run")
        return
    ways = st["ways_for_block_B"]
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.cb.card import Card, spec_lookup
    from ejs.cb.load import load
    from ejs.probe_edits import (clamp_fn, clean_run, exchange_fn, generate, held_fn, orthonormal,
                                 random_part, rescaled)
    from ejs.probes import dictionary, maps_to, split_batch

    torch.set_grad_enabled(False)
    h, info = load(I["c15"])
    log(f"loaded; {info}; ways {ways}")
    Dr = Directions(os.path.join(out_dir(), "residuals019.pt"), I["clues"], I["c19"]["direction_A"]["left_out"], layers)
    specs = spec_lookup()
    clamp_layers = cfg["clamp_layers"]
    k = cfg["split"]["k"]
    seed = cfg["block_B"]["seed"]
    recs = A["questions"]
    tok = {}

    def tid(w):
        if w not in tok:
            tok[w] = h.encode(" " + w)[0]
        return tok[w]

    need = []                                   # (qi, word) whose direction is split
    for qi, r in enumerate(recs):
        if not r["trial_set"]:
            continue
        ws = [r["bridge"]] + r["trial_set"] + ([r["unused"]] if r["unused_direction"] else [])
        need += [(qi, w) for w in dict.fromkeys(ws)]
    pairs = [(qi, r["bridge"], t) for qi, r in enumerate(recs) for t in r["trial_set"]]
    pairs_u = [(qi, r["unused"], r["trial_set"][0]) for qi, r in enumerate(recs)
               if r["trial_set"] and r["unused_direction"]]

    # ------------------------------------------------------------ phase A
    maps_to(h, "cpu")
    torch.cuda.empty_cache()
    ids, coefs, jp, rand, Qc, Qr = {}, {}, {}, {}, {}, {}
    for l in clamp_layers:
        V = dictionary(h, l, centre=True)
        if l in layers:
            X = torch.stack([Dr.get(recs[qi]["sentence"], w)[l] for qi, w in need])
            for (qi, w), s in zip(need, split_batch(X, V, k)):
                ids[(qi, w, l)], coefs[(qi, w, l)] = [int(i) for i in s.token_ids], [float(c) for c in s.coefs]
                jp[(qi, w, l)] = torch.from_numpy(np.asarray(s.j_part)).float()
            for qi, s_, t_ in pairs + pairs_u:
                for w in (s_, t_):
                    g = torch.Generator().manual_seed(int(np.random.SeedSequence(
                        [seed, qi, l, tid(s_), tid(t_), tid(w)]).generate_state(1)[0]))
                    excl = set(ids[(qi, w, l)]) | {tid(s_), tid(t_)}
                    part, _ = random_part(V, coefs[(qi, w, l)], excl, g)
                    rand[(qi, s_, t_, w, l)] = part.float().cpu()
        L = min(l, layers[-1])
        for qi, s_, t_ in pairs:
            tset = sorted(set(ids[(qi, s_, L)]) | set(ids[(qi, t_, L)]) | {tid(s_), tid(t_)})
            Qc[(qi, t_, l)] = orthonormal(V[torch.as_tensor(tset, device=V.device)]).float().cpu()
            rng = np.random.default_rng([seed, qi, l, tid(t_), 99])
            rset = []
            while len(rset) < len(tset):
                i = int(rng.integers(V.shape[0]))
                if i not in tset and i not in rset:
                    rset.append(i)
            Qr[(qi, t_, l)] = orthonormal(V[torch.as_tensor(rset, device=V.device)]).float().cpu()
        del V
        torch.cuda.empty_cache()
        log(f"phase A layer {l}")
    maps_to(h, h.out_device)

    # ------------------------------------------------------------ phase B
    res = {"load": info, "ways": ways, "questions": []}
    for qi, r in enumerate(recs):
        q = r["sentence"]
        out = dict(sentence=q, rows={}, norms={}, split={})
        T = r["trial_set"]
        if not T:
            res["questions"].append(out)
            continue
        S = specs[q]
        card = Card(h, q, S, verbose=False)
        text = card.text
        last = len(h.encode(text)) - 1
        assert last == len(h.encode(text)) - 1
        b, right = r["bridge"], r["right"]
        h0 = clean_run(h, text, clamp_layers, [last])
        first_tok = {kk: h.encode(fs[0])[0] for kk, fs in S["answers"].items()}

        def lo(lg, a):
            return float(lg[first_tok[a]] - lg[first_tok[right]]) if a in first_tok else None

        def run(arm, fns, t):
            a = r["own"][t]
            stats = {}
            reply, lg = generate(h, text, None, groups=[(fns, [last], h0)], return_logits=True, stats=stats)
            got = card.classify(reply)
            out["rows"].setdefault(arm, []).append(dict(target=t, own_answer=a, reply=reply, answered=got,
                                                        follows=got == a, log_odds=lo(lg, a)))
            n = out["norms"].setdefault(arm, {})
            for l, (s, c) in stats.items():
                n.setdefault(str(l), []).append(s / c / float(h0[l].norm()))

        def parts(s_, t_, l):
            ps, pt = Dr.get(q, s_)[l], Dr.get(q, t_)[l]
            js, jt = jp[(qi, s_, l)], jp[(qi, t_, l)]
            return dict(p_s=ps, p_t=pt, j_s=js, j_t=jt, r_s=ps - js, r_t=pt - jt,
                        x_s=rand[(qi, s_, t_, s_, l)], x_t=rand[(qi, s_, t_, t_, l)])

        def with_clamp(fns, Q):
            return {l: fns.get(l, []) + [clamp_fn(Q[l])] for l in clamp_layers}

        for way in ways:
            if way.startswith("N"):
                lam = float(way.split("@")[1])

                def mk(D):
                    return {l: [held_fn(lam * D[l])] for l in layers}
            else:
                mk = None
            for t in T:
                P = {l: parts(b, t, l) for l in layers}
                if way.startswith("N"):
                    d = {l: P[l]["p_t"] - P[l]["p_s"] for l in layers}
                    dJ = {l: P[l]["j_t"] - P[l]["j_s"] for l in layers}
                    dR = {l: P[l]["r_t"] - P[l]["r_s"] for l in layers}
                    rows = {"B1": mk(dJ), "B2": mk(dR),
                            "B3": mk({l: rescaled(dJ[l], d[l]) for l in layers}),
                            "B4": mk({l: rescaled(dR[l], d[l]) for l in layers}),
                            "B7": mk({l: P[l]["x_t"] - P[l]["x_s"] for l in layers})}
                else:
                    rows = {"B1": {l: [exchange_fn(P[l]["j_s"], P[l]["j_t"])] for l in layers},
                            "B2": {l: [exchange_fn(P[l]["r_s"], P[l]["r_t"])] for l in layers},
                            "B7": {l: [exchange_fn(P[l]["x_s"], P[l]["x_t"])] for l in layers}}
                rows["B8"] = with_clamp(rows["B2"], {l: Qc[(qi, t, l)] for l in clamp_layers})
                rows["B9"] = with_clamp(rows["B2"], {l: Qr[(qi, t, l)] for l in clamp_layers})
                for arm, fns in rows.items():
                    run(f"{way}:{arm}", fns, t)
                out["split"][t] = {str(l): {"n_tokens_s": len(ids[(qi, b, l)]), "n_tokens_t": len(ids[(qi, t, l)]),
                                            "j_share_s": float(P[l]["j_s"].norm() ** 2 / P[l]["p_s"].norm() ** 2),
                                            "j_share_t": float(P[l]["j_t"].norm() ** 2 / P[l]["p_t"].norm() ** 2),
                                            "tokens_s": [h.tok.decode([i]) for i in ids[(qi, b, l)][:8]]}
                                   for l in layers}
            if r["unused_direction"]:
                u, t = r["unused"], T[0]
                P = {l: parts(u, t, l) for l in layers}
                if way.startswith("N"):
                    run(f"{way}:B5", mk({l: P[l]["j_t"] - P[l]["j_s"] for l in layers}), t)
                    run(f"{way}:B6", mk({l: P[l]["r_t"] - P[l]["r_s"] for l in layers}), t)
                else:
                    run(f"{way}:B5", {l: [exchange_fn(P[l]["j_s"], P[l]["j_t"])] for l in layers}, t)
                    run(f"{way}:B6", {l: [exchange_fn(P[l]["r_s"], P[l]["r_t"])] for l in layers}, t)
        out["norms"] = {arm: {l: float(np.mean(v)) for l, v in d.items()} for arm, d in out["norms"].items()}
        res["questions"].append(out)
        res["gpu_seconds"] = time.time() - T0
        (HERE / "block_b_results.json").write_text(json.dumps(res, ensure_ascii=False))
        log(f"{qi + 1}/{len(recs)} {q}: " + json.dumps({kk: round(share(v), 2) for kk, v in out["rows"].items()}))
    log("done")


if __name__ == "__main__":
    main()
