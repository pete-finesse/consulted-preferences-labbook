"""Stage 2: sets D, M and H, the lens arms, Rule B, the removal table (config ``stage2``).

Phase A (no edits; lens maps moved off the GPU to make room for the float64 dictionary): at every
layer 0-62, the split ids and weights of every kept probe (layers 0-55; its J-space part is checked
against probes.pt), the D2x refits, and the dictionary's mean row (to centre single rows later).
Phase B, per question: the source's Card and pick_words; clean runs; the lens arm at the site (M0s)
and its removal answer, which fix the trial set; every arm on every trial; the unused-source controls;
Rule B; the removal table; the sign of the source coefficient (sets M and H). The rules are read
afterwards (summarize_stage2.py). Writes stage2_results.json after every question.
Usage (repo root): python experiments/015_split_scorecard_bridges/run_stage2.py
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
N_LENS = 63                 # lens layers 0-62
LAST_SPLIT = 55


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from ejs.cb.card import NULL_POOL, Card, spec_lookup
    from ejs.cb.interventions import Edit, applied, directions
    from ejs.cb.load import load
    from ejs.cb.swaptest import pick_words, rule_positions
    from ejs.cb.text import chat, resolve_positions
    from ejs.probe_edits import (clamp_fn, clean_run, editing, exchange_fn, generate, held_fn,
                                 held_off_fn, move_fn, orthonormal, removal_fn, rescaled)
    from ejs.probes import clue_site, dictionary, dictionary_mean, dictionary_rows, maps_to, split_batch

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    st2 = cfg["stage2"]
    clues = yaml.safe_load((HERE / "clues.yaml").read_text())
    src = json.loads((HERE / "source_rows.json").read_text())
    c0 = json.loads((HERE / "c0_results.json").read_text())
    an = json.loads((HERE / "analysis_results.json").read_text())
    out_dir = os.environ.get("EJS_OUT_DIR", str(HERE))
    PR = torch.load(os.path.join(out_dir, "probes.pt"))
    words = PR["words"]
    widx = {w: i for i, w in enumerate(words)}
    P, J, R = PR["probe"], PR["j"], PR["r"]                       # [W, 56, d], layer l at index l
    onset = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    family = {q: f for f, qs in cfg["families"].items() for q in qs}
    quality = {j["sentence"]: float(j["quality"]) for j in src["jobs"]}
    valid = {r["sentence"]: r["valid"] for r in an["c1"][cfg["probes"]["site"]]["rows"]}
    questions = [q for qs in cfg["families"].values() for q in qs]
    specs = spec_lookup()
    c0_targets = {s["sentence"]: [t.strip() for t in s["targets"].split(",") if t.strip()] for s in c0["summary"]}
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    log(f"loaded; {info}")
    tok = {w: h.encode(" " + w)[0] for w in words}

    # ---------------------------------------------------------------- phase A
    maps_to(h, "cpu")
    torch.cuda.empty_cache()
    pairs = sorted({(specs[q]["bridge"][0], t) for q in questions for t in c0_targets[q]
                    if specs[q]["bridge"][0] in widx and t in widx})
    max_l = max(onset.values()) - 1
    ids, coefs, jx, means = {w: {} for w in words}, {w: {} for w in words}, {}, {}
    jcheck = 0.0
    for l in range(N_LENS):
        means[l] = dictionary_mean(h, l).cpu()
        if l > LAST_SPLIT:
            continue
        V = dictionary(h, l, centre=True)
        sp = split_batch(torch.stack([P[widx[w], l] for w in words]), V, cfg["split"]["k"])
        for w, s in zip(words, sp):
            ids[w][l], coefs[w][l] = s.token_ids.tolist(), s.coefs.tolist()
            jcheck = max(jcheck, float((torch.from_numpy(s.j_part).float() - J[widx[w], l]).abs().max()
                                       / max(float(J[widx[w], l].abs().max()), 1e-12)))
        if l <= max_l:
            rows, excl, keys = [], [], []
            for s_, t_ in pairs:
                for w in (s_, t_):
                    rows.append(P[widx[w], l])
                    excl.append([tok[s_], tok[t_]])
                    keys.append((w, s_, t_))
            for key, s in zip(keys, split_batch(torch.stack(rows), V, cfg["split"]["k"], exclude=excl)):
                jx.setdefault(key, {})[l] = torch.from_numpy(s.j_part).float()
        del V
        torch.cuda.empty_cache()
    maps_to(h, h.out_device)
    log(f"phase A done: {len(pairs)} pairs; max relative difference of J-space parts from probes.pt {jcheck:.2e}")

    # ---------------------------------------------------------------- phase B
    vocab = h.lenses["jlens"].unembed.weight.shape[0]

    def rand_ids(n, exclude, key):
        rng = np.random.default_rng([st2["seed"], *key])
        out = []
        while len(out) < n:
            i = int(rng.integers(vocab))
            if i not in exclude and i not in out:
                out.append(i)
        return out

    def answer_Q(S, keys, l):
        ws = []
        for k in keys:
            fs = S["answers"][k]
            base = S["answer_dirs"] if k == S["answer"] else [fs[0]]
            ws += [w for w in list(dict.fromkeys(base + ["@" + f for f in fs])) if w not in ws]
        D = torch.cat(directions(h, Edit("ablate", ws, [l]), l))
        return orthonormal(D).float()

    results = {"load": info, "phase_a": {"pairs": len(pairs), "j_check": jcheck}, "questions": []}
    for qi, q in enumerate(questions):
        S = specs[q]
        card = Card(h, q, S, verbose=False)
        text = card.text
        b, right = S["bridge"][0], S["answer"]
        layers = list(range(onset[q]))
        wd = pick_words(card)
        own = wd["belief"]
        unused = dict(wd["sources"]).get("source_kind")
        site = clue_site(h.tok, text, S["user"], clues["test_clue_spans"][q])["site"]
        n_tok = len(h.encode(text))
        allpos = list(range(n_tok))
        posB = rule_positions(card)["B"]
        h0s = clean_run(h, text, layers, site)
        h0a = clean_run(h, text, range(N_LENS), allpos)
        h0B = clean_run(h, text, layers, posB)
        first_tok = {k: h.encode(fs[0])[0] for k, fs in S["answers"].items()}
        with torch.no_grad():
            base_logits = h.model(input_ids=torch.tensor([h.encode(text)], device=h.device)).logits[0, -1].float().cpu()

        def lo(logits, a):
            return float(logits[first_tok[a]] - logits[first_tok[right]])

        def lens(edits, a):
            out = card.classify(card.gen(text, edits))
            with applied(h, text, edits), torch.no_grad():
                lg = h.model(input_ids=torch.tensor([h.encode(text)], device=h.device)).logits[0, -1].float().cpu()
            return out, lo(lg, a)

        fb_s = card.classify(card.gen(text, [Edit("ablate", [b], layers, site)]))
        fb_B = card.classify(card.gen(text, [Edit("ablate", [b], layers, posB)]))
        trials = []
        for t in wd["targets"]:
            a = own.get(t) or card.classify(card.gen(chat(h, S["check"].format(t), "")))
            trials.append(dict(target=t, own_answer=a, informative=a not in ("other", fb_s, right),
                               informative_B=a not in ("other", fb_B, right), probes=b in widx and t in widx))
        T = [x["target"] for x in trials if x["informative"] and x["probes"]]
        rec = dict(sentence=q, family=family[q], quality=quality[q], valid=valid[q], onset=onset[q], bridge=b,
                   right=right, targets=wd["targets"], unused=unused, unused_probe=unused in widx,
                   fallback_site=fb_s, fallback_B=fb_B, trials=trials, trial_set=T, site=site,
                   base_log_odds={x["target"]: lo(base_logits, x["own_answer"]) for x in trials
                                  if x["own_answer"] in first_tok},
                   arms={}, norms={})
        norms = {}

        def record(arm, t, a, got, lod):
            rec["arms"].setdefault(arm, []).append(dict(target=t, own_answer=a, answered=got, follows=got == a,
                                                        log_odds=lod))

        def run_probe_arm(arm, groups, t, a):
            got, lg = generate(h, text, None, groups=groups, return_logits=True, stats=norms.setdefault(arm, {}))
            record(arm, t, a, card.classify(got), lo(lg, a))

        def vec(w, l):
            i = widx[w]
            return P[i, l], J[i, l], R[i, l]

        def d_arms(s, t, key):
            """{arm: {l: x}} of set D's held-difference arms for source s and target t (no clamp)."""
            out = {k: {} for k in ("D1", "D2", "D3", "D2eq", "D3eq", "D2x", "D6")}
            for l in layers:
                ps, js, rs = vec(s, l)
                pt, jt, rt = vec(t, l)
                d, dJ, dR = pt - ps, jt - js, rt - rs
                out["D1"][l], out["D2"][l], out["D3"][l] = d, dJ, dR
                out["D2eq"][l], out["D3eq"][l] = rescaled(dJ, d), rescaled(dR, d)
                if (t, s, t) in jx:
                    out["D2x"][l] = jx[(t, s, t)][l] - jx[(s, s, t)][l]
                parts = []
                for w in (s, t):
                    excl = set(ids[w][l]) | {tok[s], tok[t]}
                    r_ids = rand_ids(len(ids[w][l]), excl, (qi, widx[s], widx[t], l, widx[w]))
                    rows = dictionary_rows(h, l, r_ids, means[l]) if r_ids else None
                    parts.append(torch.zeros_like(d) if rows is None else
                                 (torch.tensor(coefs[w][l], dtype=torch.float64, device=rows.device) @ rows).float().cpu())
                out["D6"][l] = parts[1] - parts[0]
            return out

        def site_group(xs, scale=1.0):
            return [({l: [held_fn(scale * x)] for l, x in xs.items()}, site, h0s)]

        for t in T:
            a = own[t]
            X = d_arms(b, t, (qi, t))
            for arm in ("D1", "D2", "D3", "D2eq", "D3eq", "D2x", "D6"):
                if X[arm]:
                    run_probe_arm(arm, site_group(X[arm]), t, a)
            for k in st2["doses"]:
                for arm in st2["dose_arms"]:
                    run_probe_arm(f"{arm}@{k}", site_group(X[arm], k), t, a)
            # D4 / D4r: D3 plus the clamp at all positions and all lens layers
            cl, clr = {}, {}
            for l in range(N_LENS):
                L = min(l, LAST_SPLIT)
                tset = sorted(set(ids[b][L]) | set(ids[t][L]) | {tok[b], tok[t]})
                cl[l] = [clamp_fn(orthonormal(dictionary_rows(h, l, tset, means[l])).float())]
                rset = rand_ids(len(tset), set(tset), (qi, widx[b], widx[t], l, 99))
                clr[l] = [clamp_fn(orthonormal(dictionary_rows(h, l, rset, means[l])).float())]
            run_probe_arm("D4", site_group(X["D3"]) + [(cl, allpos, h0a)], t, a)
            run_probe_arm("D4r", site_group(X["D3"]) + [(clr, allpos, h0a)], t, a)
            # D5: D2 with the displacement projected off both answers' directions
            Qa = {l: answer_Q(S, [right, a] if a in S["answers"] else [right], l) for l in layers}
            run_probe_arm("D5", [({l: [held_off_fn(X["D2"][l], Qa[l])] for l in layers}, site, h0s)], t, a)
            # sets M and H
            for arm, part in list(st2["set_m"].items()) + list(st2["set_h"].items()):
                k = "pjr".index(part)
                mk = move_fn if arm.startswith("M") else exchange_fn
                fns = {l: [mk(vec(b, l)[k], vec(t, l)[k])] for l in layers}
                run_probe_arm(arm, [(fns, site, h0s)], t, a)
            # Rule B: whole probe at Rule B positions
            run_probe_arm("D1B", [({l: [held_fn(X["D1"][l])] for l in layers}, posB, h0B)], t, a)
        # lens arms
        for x in trials:
            if x["informative"]:
                got, lod = lens([Edit("move", [b, x["target"]], layers, site)], x["own_answer"])
                record("M0s", x["target"], x["own_answer"], got, lod)
            if x["informative_B"] or x["target"] in T:
                got, lod = lens([Edit("move", [b, x["target"]], layers, posB)], x["own_answer"])
                record("M0B", x["target"], x["own_answer"], got, lod)
        # unused-source controls, onto the first trial target
        if T and unused is not None:
            t, a = T[0], own[T[0]]
            got, lod = lens([Edit("move", [unused, t], layers, site)], a)
            record("M0s_unused", t, a, got, lod)
            if unused in widx:
                X = d_arms(unused, t, (qi, "u"))
                for k in [1] + st2["doses"]:
                    for arm in st2["unused_arms"]:
                        run_probe_arm(f"{arm}_unused" + ("" if k == 1 else f"@{k}"), site_group(X[arm], k), t, a)
        # sign of the source coefficient in the clean run, per layer (sets M and H)
        sign = {}
        for l in layers:
            row = {}
            for k, part in enumerate("pjr"):
                for who in ([b] if b in widx else []) + ([unused] if unused in widx and T else []):
                    v = vec(who, l)[k].to(h0s[l].device)
                    if float(v.norm()) == 0:
                        continue
                    vh = v / v.norm()
                    tag = "bridge" if who == b else "unused"
                    row[f"M_{part}_{tag}"] = float((h0s[l] @ vh > 0).float().mean())
                    hs = []
                    for t in (T if who == b else T[:1]):
                        w2 = vec(t, l)[k].to(vh.device)
                        if float(w2.norm()) == 0:
                            continue
                        V2 = torch.stack([vh, w2 / w2.norm()])
                        c = h0s[l] @ torch.linalg.pinv(V2.T).T
                        hs.append(float((c[:, 0] > 0).float().mean()))
                    if hs:
                        row[f"H_{part}_{tag}"] = float(np.mean(hs))
            sign[str(l)] = row
        rec["source_coef_positive"] = sign
        # removal table: the scorecard's need test
        ans_forms = S["answers"][right]
        base = card.P(text, ans_forms)
        early = [w for w in card.wins if w[-1] < onset[q]]
        allq = resolve_positions(h, text, card.ALL)

        def drop_with(fn_of_layer):
            best = 0.0
            for w in early:
                with editing(h, {l: [fn_of_layer(l)] for l in w}, allq, None):
                    best = max(best, card.drop(base, card.P(text, ans_forms)))
            return best
        rem = {"P_base": base, "early_windows": [[w[0], w[-1]] for w in early]}
        rem["lens"] = max(card.drop(base, card.P(text, ans_forms, card.rm(S["bridge"], w))) for w in early)
        if b in widx:
            for k, part in enumerate(("probe", "j_part", "rest")):
                ok = all(float(vec(b, l)[k].norm()) > 0 for w in early for l in w)
                rem[part] = drop_with(lambda l, k=k: removal_fn(vec(b, l)[k])) if ok else None
        store = card.capture()
        allp = resolve_positions(h, text, card.ALL)
        mid = [l for l in range(card.sc(8), card.sc(21)) if l < card.L] or list(range(card.L))
        sb = card.strength(store, b, mid, allp)
        stn = {w: card.strength(store, w, mid, allp) for w in NULL_POOL if card.one_token(w)}
        nulls = sorted(stn, key=lambda w: abs(stn[w] - sb))[:st2["removal"]["noise_words"]]
        nd = {w: max(card.drop(base, card.P(text, ans_forms, card.rm([w], win))) for win in early) for w in nulls}
        rem["noise"] = max(nd.values())
        rem["noise_words"] = nd
        del store
        rec["removal"] = rem
        rec["norms"] = {arm: {str(l): v[0] / v[1] for l, v in sorted(d.items())} for arm, d in norms.items()}
        rec["resid_norm"] = {str(l): float(h0s[l].norm(dim=-1).mean()) for l in layers}
        results["questions"].append(rec)
        results["gpu_seconds"] = time.time() - T0
        (HERE / "stage2_results.json").write_text(json.dumps(results, ensure_ascii=False))
        sh = {k: round(sum(x["follows"] for x in v) / len(v), 2) for k, v in rec["arms"].items() if v}
        log(f"{qi + 1}/{len(questions)} {q}: T {T}, fb {fb_s}; " + json.dumps(sh))
    log("done")


if __name__ == "__main__":
    main()
