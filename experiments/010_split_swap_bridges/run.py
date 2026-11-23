"""Experiment 010: split a lens-free bridge direction (the probe) into its J-space part and
the rest, and swap bridge for partner along each part, before the answer's onset layer.

Usage (from the repo root):
    python experiments/010_split_swap_bridges/run.py experiments/010_split_swap_bridges/config_qwen4b.yaml

Writes ``results<suffix>.json`` next to the config (``config_qwen4b.yaml`` ->
``results_qwen4b.json``). The run stops after a failed stop rule (the read-out check, the
dictionary check, R0 or R1) and writes what it has.
"""

from __future__ import annotations

import json
import os
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import numpy as np  # noqa: E402
import torch  # noqa: E402
import yaml  # noqa: E402

from ejs.activations import last_position_residuals, prompt_ids  # noqa: E402
from ejs.bridge_swap import (LayerEdit, answer_probs, editing, form_rows, greedy, match,  # noqa: E402
                             onset_windows, orthonormal_basis, record, removing, sustained,
                             unique_part, unit_rows)
from ejs.dictionary import lens_vectors  # noqa: E402
from ejs.lens_files import load_lens  # noqa: E402
from ejs.readout import readout_correlations  # noqa: E402
from ejs.split import split  # noqa: E402
from ejs.swap import token_vectors  # noqa: E402

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.0f} s] {msg}", flush=True)


def wilson(k: int, n: int, z: float = 1.96):
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [float(c - h), float(c + h)]


def paired_bootstrap(a, b, n_boot: int, seed: int):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) == 0:
        return None
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(a), size=(n_boot, len(a)))
    d = (a[idx] - b[idx]).mean(axis=1)
    return {"diff": float(a.mean() - b.mean()),
            "ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]}


def with_article(w: str) -> str:
    return ("an " if w[0].lower() in "aeiou" else "a ") + w


def main():
    cfg_path = pathlib.Path(sys.argv[1]).resolve()
    cfg = yaml.safe_load(cfg_path.read_text())
    items = yaml.safe_load((cfg_path.parent / cfg["items"]).read_text())
    out_path = cfg_path.parent / (cfg_path.stem.replace("config", "results", 1) + ".json")
    dev = cfg["device"]
    seed = cfg["seed"]
    formats = cfg["answer_formats"]
    band, last = cfg["band_start"], cfg["last_layer"]
    results = {"config": cfg, "items_file": cfg["items"], "stopped": None}

    def save():
        results["seconds"] = round(time.time() - T0, 1)
        out_path.write_text(json.dumps(results, indent=1) + "\n")

    from jlens.hf import HFLensModel
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(cfg["model"])
    model = AutoModelForCausalLM.from_pretrained(
        cfg["model"], dtype=getattr(torch, cfg["model_dtype"])).to(dev).eval()
    lm = HFLensModel(model, tok, force_bos=False)
    lens, lens_info = load_lens(cfg["lens_repo"], cfg["lens_file"], cfg.get("lens_revision"))
    blocks = lm.layers
    L = lm.n_layers
    assert last == L - 1, (last, L)
    missing = sorted(set(range(L)) - set(lens.source_layers))
    # The lens maps each layer's residual into the basis of the last block's output, so it
    # has no matrix for the last block itself: there it is the identity (the lens vector is
    # the plain read-out g * W_U[t]). Added so the onset's last window and the split and
    # clamp at layer L - 1 are defined.
    identity_added = []
    if missing == [L - 1]:
        lens.jacobians[L - 1] = torch.eye(lm.d_model)
        lens.source_layers = sorted(lens.jacobians)
        identity_added = [L - 1]
    results["lens_identity_layers"] = identity_added
    results.update(model_class=type(model).__name__, n_layers=L, d_model=lm.d_model,
                   lens_layers=sorted(lens.source_layers),
                   lens_info={k: v for k, v in lens_info.items() if k != "provenance"})
    log(f"loaded {type(model).__name__} ({L} layers, d {lm.d_model}), lens layers "
        f"{min(lens.source_layers)}-{max(lens.source_layers)}; missing {missing}")
    pad_id = tok.pad_token_id if tok.pad_token_id is not None else 0

    # ---- 0. read-out check and dictionary choice -------------------------------------------
    sc = cfg["split"]
    readout = {}
    for l in sc["check_layers"]:
        c = readout_correlations(lm, lens, l, n=sc["readout_n"], seed=seed, device=dev)
        readout[str(l)] = {"min": min(c), "max": max(c)}
        log(f"read-out check L{l}: min {min(c):.6f}")
    results["readout_check"] = readout
    results["readout_pass"] = all(v["min"] >= sc["readout_min"] for v in readout.values())
    if not results["readout_pass"]:
        results["stopped"] = "read-out check failed"
        save()
        return

    pl = sc["planted"]
    planted = {}
    for centre in (False, True):
        key = "centred" if centre else "uncentred"
        planted[key] = {}
        for l in sc["check_layers"]:
            D = lens_vectors(lm, lens, l, centre=centre, device=dev).double()
            rng = np.random.default_rng(seed)
            shares, rec = [], []
            for _ in range(pl["n_draws"]):
                ids = rng.choice(D.shape[0], size=pl["n_atoms"], replace=False)
                w = rng.uniform(pl["w_low"], pl["w_high"], size=pl["n_atoms"])
                x = torch.as_tensor(w, device=dev) @ D[torch.as_tensor(ids, device=dev)]
                s = split(x, D, pl["k"], True)
                shares.append(s.share_recon)
                rec.append(len(set(ids.tolist()) & set(s.token_ids.tolist())))
            r = {"median_share_recon": float(np.median(shares)),
                 "median_recovered": float(np.median(rec))}
            r["pass"] = (r["median_share_recon"] >= pl["min_median_share"]
                         and r["median_recovered"] >= pl["min_median_recovered"])
            planted[key][str(l)] = r
            log(f"planted check {key} L{l}: {r}")
            del D
            torch.cuda.empty_cache()
    results["planted_check"] = planted
    ok = {k: all(v["pass"] for v in planted[k].values()) for k in planted}
    centre = False if ok["uncentred"] else True if ok["centred"] else None
    results["dictionary"] = None if centre is None else ("centred" if centre else "uncentred")
    if centre is None:
        results["stopped"] = "planted-answer check failed for both dictionaries"
        save()
        return
    log(f"dictionary: {results['dictionary']}")

    # ---- 1. prompts ------------------------------------------------------------------------
    def ids_of(text):
        return prompt_ids(tok, text, cfg["chat_template"], cfg["prefill"], cfg["chat_kwargs"])

    def question_start(text, ids):
        rendered = tok.apply_chat_template([{"role": "user", "content": text}],
                                           add_generation_prompt=True, tokenize=False,
                                           **cfg["chat_kwargs"]) + cfg["prefill"]
        enc = tok(rendered, add_special_tokens=False, return_offsets_mapping=True)
        assert list(enc["input_ids"]) == ids
        at = rendered.find(text)
        return next(i for i, (a, b) in enumerate(enc["offset_mapping"]) if b > at)

    def one_token(word):
        t = tok(" " + word, add_special_tokens=False)["input_ids"]
        return t[0] if len(t) == 1 else None

    def forms(key):
        return items["answer_forms"].get(key, [key])

    cats = []
    for cname, C in items["categories"].items():
        fl = list(C["followups"])
        bl = [dict(name=b, **B) for b, B in C["bridges"].items()]
        cats.append(dict(name=cname, followups=fl, templates=C["followups"], bridges=bl,
                         partners=items["partners"][cname]))

    prompts = []          # every prompt: (ci, bi, f, j) and ids
    pindex = {}
    for ci, C in enumerate(cats):
        for bi, B in enumerate(C["bridges"]):
            for f in C["followups"]:
                for j, clue in enumerate(B["clues"]):
                    text = C["templates"][f]["two_hop"].format(clue=clue)
                    pindex[(ci, bi, f, j)] = len(prompts)
                    prompts.append(dict(ci=ci, bi=bi, f=f, j=j, text=text, ids=ids_of(text)))
    results["n_prompts"] = len(prompts)
    log(f"{len(prompts)} prompts; first: {tok.decode(prompts[0]['ids'])!r}")

    # candidate rows per (category, follow-up)
    cand = {}
    for ci, C in enumerate(cats):
        for f in C["followups"]:
            keys = list(dict.fromkeys(B["answers"][f] for B in C["bridges"]))
            cand[(ci, f)] = (keys, form_rows(tok, {k: forms(k) for k in keys}, formats))

    # ---- 2. gates G1 and G2 ------------------------------------------------------------------
    hop1_ok, hop2_ok, tests = {}, {}, {}
    for ci, C in enumerate(cats):
        for bi, B in enumerate(C["bridges"]):
            said = greedy(model, ids_of(B["hop1"]), cfg["gates"]["max_new_tokens"], tok)
            hop1_ok[(ci, bi)] = (match(said, B["forms"]), said)
            for f in C["followups"]:
                q = C["templates"][f]["hop2"].format(bridge=B["token"],
                                                    a_bridge=with_article(B["token"]))
                said2 = greedy(model, ids_of(q), cfg["gates"]["max_new_tokens"], tok)
                hop2_ok[(ci, bi, f)] = (match(said2, forms(B["answers"][f])), said2)
                p = prompts[pindex[(ci, bi, f, 0)]]
                said0 = greedy(model, p["ids"], cfg["gates"]["max_new_tokens"], tok)
                ok0 = match(said0, forms(B["answers"][f]))
                tests[(ci, bi, f)] = dict(
                    category=C["name"], bridge=B["name"], followup=f, answer=B["answers"][f],
                    text=p["text"], two_hop_said=said0, two_hop_ok=ok0,
                    hop1_said=said, hop1_ok=hop1_ok[(ci, bi)][0],
                    hop2_said=said2, hop2_ok=hop2_ok[(ci, bi, f)][0])
    for k, t in tests.items():
        t["G1"] = t["two_hop_ok"] and t["hop1_ok"] and t["hop2_ok"]
    log(f"G1: {sum(t['G1'] for t in tests.values())} of {len(tests)} test prompts pass")

    # ---- 3. gate G3: the answer onset (copied definition) -----------------------------------
    wins = onset_windows(L, cfg["onset"]["width"], cfg["onset"]["step"])
    for (ci, bi, f), t in tests.items():
        t["onset"] = None
        if not t["G1"]:
            continue
        C, B = cats[ci], cats[ci]["bridges"][bi]
        p = prompts[pindex[(ci, bi, f, 0)]]
        ids, n = p["ids"], len(p["ids"])
        qs = question_start(p["text"], ids)
        key = B["answers"][f]
        rows = form_rows(tok, {key: forms(key)}, formats)
        base = answer_probs(model, ids, rows, pad_id)[key]
        a_ids = [tok(" " + forms(key)[0], add_special_tokens=False)["input_ids"][0]]
        a_ids += [tok(fm, add_special_tokens=False)["input_ids"][0] for fm in forms(key)]
        a_ids = list(dict.fromkeys(a_ids))
        b_ids = list(dict.fromkeys(tok(" " + fm, add_special_tokens=False)["input_ids"][0]
                                   for fm in B["forms"]))
        av = token_vectors(lm, lens, range(L), a_ids, device=dev)
        bv = token_vectors(lm, lens, range(L), b_ids, device=dev)
        drops = []
        for w in wins:
            bases = {l: orthonormal_basis(unique_part(av[l], bv[l])) for l in w}
            with removing(blocks, bases, (qs, n)):
                pa = answer_probs(model, ids, rows, pad_id)[key]
            drops.append(max(0.0, 1 - pa / base) if base > 0 else 0.0)
        i = sustained(drops, cfg["onset"]["threshold"])
        t.update(P_base=base, onset_drops=[round(d, 4) for d in drops], question_start=qs,
                 onset_window=None if i is None else i,
                 onset=None if i is None else wins[i][0])
        t["G3"] = i is not None and i > 0 and wins[i][0] > band
        t["G3_reason"] = ("no onset" if i is None else "answer from the start" if i == 0 else
                          f"onset {wins[i][0]} not after band start {band}"
                          if wins[i][0] <= band else "pass")
    log("onsets: " + ", ".join(f"{t['bridge']}/{t['followup']}={t['onset']}"
                               for t in tests.values() if t["G1"]))

    # trials and the gate funnel
    trials, funnel = [], {"trials_drawn": 0, "G1_test_prompt": 0, "G1_partner_hop2": 0,
                          "G2": 0, "G3": 0}
    for (ci, bi, f), t in tests.items():
        C, B = cats[ci], cats[ci]["bridges"][bi]
        for pi in C["partners"][bi]:
            P = C["bridges"][pi]
            funnel["trials_drawn"] += 1
            tr = dict(ci=ci, bi=bi, pi=pi, f=f, category=C["name"], bridge=B["name"],
                      partner=P["name"], followup=f, answer=B["answers"][f],
                      partner_answer=P["answers"][f])
            if not t["G1"]:
                funnel["G1_test_prompt"] += 1
                continue
            if not hop2_ok[(ci, pi, f)][0]:
                funnel["G1_partner_hop2"] += 1
                continue
            toks = [one_token(B["token"]), one_token(P["token"]),
                    one_token(forms(B["answers"][f])[0]), one_token(forms(P["answers"][f])[0])]
            if None in toks or B["answers"][f] == P["answers"][f]:
                funnel["G2"] += 1
                continue
            if not t["G3"]:
                funnel["G3"] += 1
                continue
            tr.update(bridge_tok=toks[0], partner_tok=toks[1], answer_tok=toks[2],
                      partner_answer_tok=toks[3], onset=t["onset"],
                      layers=list(range(band, t["onset"])))
            trials.append(tr)
    funnel["trials_left"] = len(trials)
    tp = list(tests.values())
    results["gates"] = {
        "test_prompts": len(tp),
        "test_prompts_failing_G1": sum(not t["G1"] for t in tp),
        "test_prompts_failing_G1_by_part": {
            "two_hop": sum(not t["two_hop_ok"] for t in tp),
            "hop1": sum(not t["hop1_ok"] for t in tp),
            "hop2": sum(not t["hop2_ok"] for t in tp)},
        "test_prompts_failing_G3_after_G1": sum(t["G1"] and not t["G3"] for t in tp),
        "G3_reasons": {r: sum(t.get("G3_reason") == r for t in tp if t["G1"])
                       for r in sorted({t.get("G3_reason") for t in tp if t["G1"]})},
        "trial_funnel": funnel}
    results["tests"] = [{k: v for k, v in t.items()} for t in tp]
    log(f"gates: {results['gates']}")
    save()

    # ---- 4. probes ---------------------------------------------------------------------------
    layers = list(range(band, L))
    R = last_position_residuals(lm, [p["ids"] for p in prompts], layers)   # {l: [N, d]} CPU
    log("residuals recorded")
    probe = {}                                     # (ci, f, bi, l) -> [d] float64
    for ci, C in enumerate(cats):
        for f in C["followups"]:
            others = [g for g in C["followups"] if g != f]
            for l in layers:
                m = []
                for bi in range(len(C["bridges"])):
                    idx = [pindex[(ci, bi, g, j)] for g in others for j in range(1, 6)]
                    m.append(R[l][idx].double().mean(0))
                M = torch.stack(m)
                M = M - M.mean(0, keepdim=True)
                for bi in range(len(C["bridges"])):
                    probe[(ci, f, bi, l)] = M[bi]
    del R

    # ---- 5. splits, chance, dictionary rows ------------------------------------------------
    sp = {}                                        # (ci, f, bi, l) -> split
    rows = {}                                      # l -> {token id: unit row float32 CPU}
    chance = []
    rng = np.random.default_rng(seed + 7)
    keys_all = sorted({k[:3] for k in probe})
    need_tok = set()
    for C in cats:
        for B in C["bridges"]:
            if one_token(B["token"]) is not None:
                need_tok.add(one_token(B["token"]))
            for f in C["followups"]:
                t1 = one_token(forms(B["answers"][f])[0])
                if t1 is not None:
                    need_tok.add(t1)
    per_layer_chance = sc["n_chance"] // len(layers)
    for l in layers:
        D = lens_vectors(lm, lens, l, centre=centre, device=dev).double()
        toks_l = set(need_tok)
        for (ci, f, bi) in keys_all:
            s = split(probe[(ci, f, bi, l)], D, sc["k"], sc["nonneg"])
            sp[(ci, f, bi, l)] = s
            toks_l |= set(int(t) for t in s.token_ids)
        for _ in range(per_layer_chance):
            ci, f, bi = keys_all[rng.integers(len(keys_all))]
            x = probe[(ci, f, bi, l)].numpy()[rng.permutation(lm.d_model)]
            s = split(x, D, sc["k"], sc["nonneg"])
            chance.append({"layer": l, "share_recon": s.share_recon, "share_span": s.share_span})
        tl = sorted(toks_l)
        Dl = D[torch.tensor(tl, device=dev)].float().cpu()
        rows[l] = {t: Dl[i] for i, t in enumerate(tl)}
        del D
        torch.cuda.empty_cache()
        log(f"L{l}: split {len(keys_all)} probes, median share_recon "
            f"{np.median([sp[(*k, l)].share_recon for k in keys_all]):.3f}")

    real = [{"category": cats[ci]["name"], "followup_excluded": f,
             "bridge": cats[ci]["bridges"][bi]["name"], "layer": l,
             "share_recon": s.share_recon, "share_span": s.share_span,
             "n_atoms": len(s.token_ids), "probe_norm": float(np.linalg.norm(s.j_part + s.remainder))}
            for (ci, f, bi, l), s in sp.items()]
    cr = np.array([c["share_recon"] for c in chance])
    cs = np.array([c["share_span"] for c in chance])
    used = {(tr["ci"], tr["f"], b, l) for tr in trials for b in (tr["bi"], tr["pi"])
            for l in tr["layers"]}
    ur = np.array([sp[k].share_recon for k in used]) if used else np.array([])
    us = np.array([sp[k].share_span for k in used]) if used else np.array([])
    results["jspace_share"] = {
        "probes_all": {"n": len(real),
                       "median_share_recon": float(np.median([r["share_recon"] for r in real])),
                       "median_share_span": float(np.median([r["share_span"] for r in real]))},
        "probes_in_swaps": {"n": int(len(ur)),
                            "median_share_recon": float(np.median(ur)) if len(ur) else None,
                            "median_share_span": float(np.median(us)) if len(us) else None},
        "chance_shuffled": {"n": int(len(cr)), "mean_share_recon": float(cr.mean()),
                            "p95_share_recon": float(np.percentile(cr, 95)),
                            "mean_share_span": float(cs.mean()),
                            "p95_share_span": float(np.percentile(cs, 95))},
        "by_layer": {str(l): {
            "probe_median_share_recon": float(np.median([r["share_recon"] for r in real if r["layer"] == l])),
            "chance_mean_share_recon": float(np.mean([c["share_recon"] for c in chance if c["layer"] == l]))}
            for l in layers},
        "per_probe": real, "chance": chance}
    ex = []
    el = cfg["example_layer"]
    for ci, bi in [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1)]:
        f = cats[ci]["followups"][0]
        s = sp[(ci, f, bi, el)]
        order = np.argsort(-s.coefs)
        ex.append({"category": cats[ci]["name"], "bridge": cats[ci]["bridges"][bi]["name"],
                   "followup_excluded": f, "layer": el, "share_recon": s.share_recon,
                   "tokens": [[tok.decode([int(s.token_ids[i])]), float(s.coefs[i])] for i in order]})
    results["examples"] = ex
    log("J-space share: " + json.dumps({k: v for k, v in results["jspace_share"].items()
                                        if k in ("probes_all", "probes_in_swaps", "chance_shuffled")}))
    save()

    # ---- 6. swaps ----------------------------------------------------------------------------
    eps = cfg["rescale_eps"]

    def g(x):
        return torch.as_tensor(x, dtype=torch.float32, device=dev)

    def arm_edits(i, tr, arm, clean):
        ci, f, bi, pi = tr["ci"], tr["f"], tr["bi"], tr["pi"]
        E = {}
        for l in tr["layers"]:
            ref = unit_rows(torch.stack([g(probe[(ci, f, bi, l)]), g(probe[(ci, f, pi, l)])]))
            sb, sq = sp[(ci, f, bi, l)], sp[(ci, f, pi, l)]
            if arm in ("A1", "A1u"):
                V = unit_rows(torch.stack([rows[l][tr["bridge_tok"]], rows[l][tr["partner_tok"]]]).to(dev))
            elif arm == "A2":
                V = ref
            elif arm in ("A3", "A6"):
                V = unit_rows(torch.stack([g(sb.j_part), g(sq.j_part)]))
            elif arm in ("A4", "A5"):
                V = unit_rows(torch.stack([g(sb.remainder), g(sq.remainder)]))
            elif arm == "A7":
                gen = torch.Generator(device=dev).manual_seed(seed + 1000 * i + l)
                V = unit_rows(torch.randn(2, lm.d_model, generator=gen, device=dev))
            off = None
            if arm == "A6":
                off = orthonormal_basis(torch.stack(
                    [rows[l][tr["answer_tok"]], rows[l][tr["partner_answer_tok"]]]).to(dev))
            E[l] = LayerEdit(V=V, ref=None if arm in ("A1u", "A2") else ref, off=off, eps=eps)
        if arm == "A5":
            for l in range(band, L):
                s = sp[(ci, f, bi, l)]
                T = sorted(set(int(t) for t in s.token_ids) | {tr["bridge_tok"]})
                Q = orthonormal_basis(torch.stack([rows[l][t] for t in T]).to(dev))
                e = E.get(l, LayerEdit(eps=eps))
                e.clamp_Q, e.clean = Q, clean[l]
                E[l] = e
        return E

    results["trials"] = trials
    for st in cfg["stages"]:
        t_st = time.time()
        for i, tr in enumerate(trials):
            ids = prompts[pindex[(tr["ci"], tr["bi"], tr["f"], 0)]]["ids"]
            n = len(ids)
            keys, crow = cand[(tr["ci"], tr["f"])]
            x = torch.tensor([ids], device=dev)
            clean = record(blocks, range(band, L), lambda: model(input_ids=x))
            if "baseline" not in tr:
                P0 = answer_probs(model, ids, crow, pad_id)
                top0 = max(keys, key=lambda k: P0.get(k, 0.0))
                tr["baseline"] = {"P": P0, "top": top0, "top_is_answer": top0 == tr["answer"]}
            tr.setdefault("arms", {})
            for arm in st:
                E = arm_edits(i, tr, arm, clean)
                with torch.no_grad(), editing(blocks, E, n):
                    P = answer_probs(model, ids, crow, pad_id)
                top = max(keys, key=lambda k: P.get(k, 0.0))
                tr["arms"][arm] = {"P_answer": P.get(tr["answer"], 0.0),
                                   "P_partner": P.get(tr["partner_answer"], 0.0),
                                   "top": top, "success": top == tr["partner_answer"]}
            del clean
        log(f"stage {st}: {len(trials)} trials in {time.time() - t_st:.0f} s; " + ", ".join(
            f"{a} {np.mean([t['arms'][a]['success'] for t in trials]) if trials else float('nan'):.3f}"
            for a in st))
        summarise(results, trials, cats, cfg)
        save()
        rr = results["rules"]
        if not cfg.get("stop_rules", True):
            continue
        if "A7" in st and not rr["R0"]["pass"]:
            results["stopped"] = "R0 failed"
            break
        if "A2" in st and not rr["R1"]["pass"]:
            results["stopped"] = "R1 failed"
            break
    save()
    log(f"done; stopped: {results['stopped']}; rules: "
        + json.dumps({k: v.get("pass") for k, v in results["rules"].items()}))


def summarise(results, trials, cats, cfg):
    arms = sorted({a for t in trials for a in t.get("arms", {})})
    succ = {a: [int(t["arms"][a]["success"]) for t in trials if a in t["arms"]] for a in arms}
    rate = {a: (float(np.mean(v)) if v else None) for a, v in succ.items()}
    summ = {a: {"n": len(v), "k": int(sum(v)), "rate": rate[a], "wilson95": wilson(sum(v), len(v))}
            for a, v in succ.items()}
    by_cat = {}
    for C in cats:
        sub = [t for t in trials if t["category"] == C["name"]]
        by_cat[C["name"]] = {a: {"n": len(sub), "rate": (float(np.mean([t["arms"][a]["success"] for t in sub]))
                                                          if sub else None)}
                             for a in arms if all(a in t["arms"] for t in sub)}
    nb, sd = cfg["stats"]["bootstrap"], cfg["seed"]
    pairs = [("A3", "A4"), ("A5", "A4"), ("A6", "A3"), ("A3", "A2"), ("A2", "A7"), ("A1", "A7"),
             ("A1", "A1u")]
    diffs = {f"{a}-{b}": paired_bootstrap(succ[a], succ[b], nb, sd)
             for a, b in pairs if a in succ and b in succ}
    ru = cfg["rules"]
    rules = {}
    if "A1" in rate and "A7" in rate:
        rules["R0"] = {"A1": rate["A1"], "A7": rate["A7"],
                       "pass": bool(trials) and rate["A1"] >= ru["R0"]["A1_min"] and rate["A7"] <= ru["R0"]["A7_max"]}
    if "A2" in rate:
        rules["R1"] = {"A2": rate["A2"], "pass": rate["A2"] >= ru["R1"]["A2_min"]}
    if "A3" in rate and "A4" in rate:
        d = diffs["A3-A4"]
        rules["R2"] = {"A3_minus_A4": d["diff"], "ci95": d["ci95"],
                       "pass": d["diff"] >= ru["R2"]["A3_minus_A4_min"] and d["ci95"][0] > 0}
    if "A5" in rate and "A4" in rate:
        rules["R3"] = {"A5": rate["A5"], "A4": rate["A4"],
                       "pass": rate["A5"] <= ru["R3"]["A5_max_frac_of_A4"] * rate["A4"]}
    if "A6" in rate and "A3" in rate:
        rules["R4"] = {"A6": rate["A6"], "A3": rate["A3"],
                       "pass": rate["A6"] >= ru["R4"]["A6_min_frac_of_A3"] * rate["A3"]}
    if cfg.get("exploratory"):
        # exploratory run: the values the rules would take, without a verdict
        rules = {k: {**{kk: vv for kk, vv in v.items() if kk != "pass"},
                     "label": cfg["exploratory"]} for k, v in rules.items()}
    sb = cfg.get("subset_by_arm")
    if sb and sb in succ:
        results["subsets"] = {}
        for name, want in ((f"{sb}_succeeded", True), (f"{sb}_failed", False)):
            sub = [t for t in trials if sb in t["arms"] and t["arms"][sb]["success"] == want]
            results["subsets"][name] = {
                a: {"n": len(sub), "k": int(sum(t["arms"][a]["success"] for t in sub)),
                    "rate": float(np.mean([t["arms"][a]["success"] for t in sub])) if sub else None,
                    "wilson95": wilson(int(sum(t["arms"][a]["success"] for t in sub)), len(sub))}
                for a in arms if all(a in t["arms"] for t in sub)}
    results["summary"] = summ
    results["by_category"] = by_cat
    results["paired_differences"] = diffs
    results["rules"] = rules
    results["baseline_top_is_answer"] = int(sum(t.get("baseline", {}).get("top_is_answer", False)
                                                for t in trials))


if __name__ == "__main__":
    main()
