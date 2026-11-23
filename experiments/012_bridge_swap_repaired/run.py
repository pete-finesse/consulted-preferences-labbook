"""Experiment 012: experiment 010's 122 bridge trials, with the clean exchange.

Usage (from the repo root):
    python experiments/012_bridge_swap_repaired/run.py experiments/012_bridge_swap_repaired/config_qwen4b.yaml

Writes ``results<suffix>.json`` next to the config. Trials and the dictionary choice come
from experiment 010's results; probes, splits and chance are recomputed exactly as there
and checked against 010's per-probe shares. Every arm runs; rules are reported as values.
"""

from __future__ import annotations

import importlib.util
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
from ejs.bridge_swap import answer_probs, form_rows, orthonormal_basis, record, unit_rows  # noqa: E402
from ejs.bridge_swap_clean import NormStats, SwapEdit, coords, swapping_clean  # noqa: E402
from ejs.dictionary import lens_vectors  # noqa: E402
from ejs.lens_files import load_lens  # noqa: E402
from ejs.split import split  # noqa: E402
from ejs.swap import token_vectors  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "exp010_run", REPO / "experiments" / "010_split_swap_bridges" / "run.py")
exp010 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(exp010)
wilson, paired_bootstrap = exp010.wilson, exp010.paired_bootstrap

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.0f} s] {msg}", flush=True)


def main():
    cfg_path = pathlib.Path(sys.argv[1]).resolve()
    cfg = yaml.safe_load(cfg_path.read_text())
    base = yaml.safe_load((cfg_path.parent / cfg["base_config"]).read_text())
    items = yaml.safe_load((cfg_path.parent / cfg["items"]).read_text())
    src = json.loads((cfg_path.parent / cfg["source_results"]).read_text())
    out_path = cfg_path.parent / (cfg_path.stem.replace("config", "results", 1) + ".json")
    dev, seed = base["device"], base["seed"]
    formats, band = base["answer_formats"], base["band_start"]
    sc = base["split"]
    assert src["dictionary"] == "centred"
    centre = True
    results = {"config": cfg, "base_config": base, "dictionary": "centred"}

    def save():
        results["seconds"] = round(time.time() - T0, 1)
        out_path.write_text(json.dumps(results, indent=1) + "\n")

    from jlens.hf import HFLensModel
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(base["model"])
    model = AutoModelForCausalLM.from_pretrained(
        base["model"], dtype=getattr(torch, base["model_dtype"])).to(dev).eval()
    lm = HFLensModel(model, tok, force_bos=False)
    lens, _ = load_lens(base["lens_repo"], base["lens_file"], base.get("lens_revision"))
    blocks, L, d = lm.layers, lm.n_layers, lm.d_model
    if sorted(set(range(L)) - set(lens.source_layers)) == [L - 1]:   # as 010
        lens.jacobians[L - 1] = torch.eye(d)
        lens.source_layers = sorted(lens.jacobians)
    assert lens.source_layers == list(range(L))
    pad_id = tok.pad_token_id if tok.pad_token_id is not None else 0
    log(f"loaded {type(model).__name__}, {L} layers")

    # ---- prompts, as 010 ---------------------------------------------------------------------
    def ids_of(text):
        return prompt_ids(tok, text, base["chat_template"], base["prefill"], base["chat_kwargs"])

    def one_token(word):
        t = tok(" " + word, add_special_tokens=False)["input_ids"]
        return t[0] if len(t) == 1 else None

    def forms(key):
        return items["answer_forms"].get(key, [key])

    cats = []
    for cname, C in items["categories"].items():
        cats.append(dict(name=cname, followups=list(C["followups"]), templates=C["followups"],
                         bridges=[dict(name=b, **B) for b, B in C["bridges"].items()]))
    prompts, pindex = [], {}
    for ci, C in enumerate(cats):
        for bi, B in enumerate(C["bridges"]):
            for f in C["followups"]:
                for j, clue in enumerate(B["clues"]):
                    text = C["templates"][f]["two_hop"].format(clue=clue)
                    pindex[(ci, bi, f, j)] = len(prompts)
                    prompts.append(ids_of(text))
    cand = {}
    for ci, C in enumerate(cats):
        for f in C["followups"]:
            keys = list(dict.fromkeys(B["answers"][f] for B in C["bridges"]))
            cand[(ci, f)] = (keys, form_rows(tok, {k: forms(k) for k in keys}, formats))

    keep = ["ci", "bi", "pi", "f", "category", "bridge", "partner", "followup", "answer",
            "partner_answer", "bridge_tok", "partner_tok", "answer_tok", "partner_answer_tok",
            "onset", "layers"]
    trials = [{k: t[k] for k in keep} for t in src["trials"]]
    for t in trials:
        t["n_pre_layers"] = len(t["layers"])
    results["n_trials"] = len(trials)
    log(f"{len(trials)} trials from experiment 010")

    # ---- probes, splits, chance: as 010 ------------------------------------------------------
    layers = list(range(band, L))
    R = last_position_residuals(lm, prompts, layers)
    probe = {}
    for ci, C in enumerate(cats):
        for f in C["followups"]:
            others = [g for g in C["followups"] if g != f]
            for l in layers:
                M = torch.stack([R[l][[pindex[(ci, bi, g, j)] for g in others for j in range(1, 6)]]
                                 .double().mean(0) for bi in range(len(C["bridges"]))])
                M = M - M.mean(0, keepdim=True)
                for bi in range(len(C["bridges"])):
                    probe[(ci, f, bi, l)] = M[bi]
    del R
    log("probes built")

    sp, rows, chance, b8 = {}, {}, [], {}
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
            # B8: the same weights on lens vectors of randomly drawn tokens
            fi = cats[ci]["followups"].index(f)
            r8 = np.random.default_rng([cfg["b8_seed"], ci, fi, bi, l])
            rt = r8.choice(D.shape[0], size=len(s.coefs), replace=False)
            b8[(ci, f, bi, l)] = (torch.as_tensor(s.coefs, device=dev)
                                  @ D[torch.as_tensor(rt, device=dev)]).float().cpu()
        for _ in range(per_layer_chance):
            ci, f, bi = keys_all[rng.integers(len(keys_all))]
            x = probe[(ci, f, bi, l)].numpy()[rng.permutation(d)]
            s = split(x, D, sc["k"], sc["nonneg"])
            chance.append({"layer": l, "share_recon": s.share_recon})
        tl = sorted(toks_l)
        Dl = D[torch.tensor(tl, device=dev)].float().cpu()
        rows[l] = {t: Dl[i] for i, t in enumerate(tl)}
        del D
        torch.cuda.empty_cache()
        log(f"L{l}: split {len(keys_all)} probes")

    # check against 010's per-probe shares
    old = {(p["category"], p["followup_excluded"], p["bridge"], p["layer"]): p["share_recon"]
           for p in src["jspace_share"]["per_probe"]}
    diffs = [abs(old[(cats[ci]["name"], f, cats[ci]["bridges"][bi]["name"], l)] - s.share_recon)
             for (ci, f, bi, l), s in sp.items()]
    results["check_vs_010"] = {"max_abs_share_diff": float(max(diffs)), "n": len(diffs)}
    log(f"per-probe shares vs 010: max abs diff {max(diffs):.2e}")

    # J-space share against chance matched by layer
    used = {}
    for tr in trials:
        for b in (tr["bi"], tr["pi"]):
            for l in tr["layers"]:
                used[(tr["ci"], tr["f"], b, l)] = sp[(tr["ci"], tr["f"], b, l)].share_recon
    by_layer = {}
    for l in layers:
        ch = [c["share_recon"] for c in chance if c["layer"] == l]
        u = [v for k, v in used.items() if k[3] == l]
        a = [sp[(*k, l)].share_recon for k in keys_all]
        by_layer[str(l)] = {"chance_mean": float(np.mean(ch)), "chance_max": float(np.max(ch)),
                            "n_chance": len(ch), "all_probes_median": float(np.median(a)),
                            "used_probes_median": float(np.median(u)) if u else None,
                            "n_used": len(u)}
    excess = [v - by_layer[str(k[3])]["chance_mean"] for k, v in used.items()]
    above = [v > by_layer[str(k[3])]["chance_max"] for k, v in used.items()]
    results["jspace_share"] = {
        "used_probes": {"n": len(used), "median_share": float(np.median(list(used.values()))),
                        "median_minus_layer_chance_mean": float(np.median(excess)),
                        "frac_above_layer_chance_max": float(np.mean(above))},
        "by_layer": by_layer, "chance": chance}
    save()

    # ---- arms ------------------------------------------------------------------------------
    def g(x):
        return torch.as_tensor(x, dtype=torch.float32, device=dev)

    unc = token_vectors(lm, lens, layers, sorted(need_tok), device=dev)   # uncentred unit rows
    unc_row = {l: {t: unc[l][i] for i, t in enumerate(sorted(need_tok))} for l in layers}
    lo, hi = cfg["layer_sets"]["band"]

    def pair(ci, f, bi, pi, l, kind):
        if kind == "probe":
            a, b = probe[(ci, f, bi, l)], probe[(ci, f, pi, l)]
        elif kind == "j":
            a, b = sp[(ci, f, bi, l)].j_part, sp[(ci, f, pi, l)].j_part
        elif kind == "rest":
            a, b = sp[(ci, f, bi, l)].remainder, sp[(ci, f, pi, l)].remainder
        elif kind == "b8":
            a, b = b8[(ci, f, bi, l)], b8[(ci, f, pi, l)]
        return unit_rows(torch.stack([g(a), g(b)]))

    def edits_for(i, tr, arm, S, clean):
        ci, f, bi, pi = tr["ci"], tr["f"], tr["bi"], tr["pi"]
        E = {}
        for l in S:
            c = clean[l]
            if arm.startswith("B1"):
                V = unit_rows(torch.stack([unc_row[l][tr["bridge_tok"]], unc_row[l][tr["partner_tok"]]]))
                mode = {"B1": "clean", "B1_move": "move", "B1_old": "old"}[arm]
                E[l] = SwapEdit(mode=mode, V=V, c0=coords(c, V) if mode == "clean" else None)
                continue
            if arm == "B9":
                continue
            kind = {"B2": "probe", "B3": "j", "B6": "j", "B3_rescaled": "j", "B4": "rest",
                    "B5": "rest", "B4_rescaled": "rest", "B8": "b8"}.get(arm)
            if arm == "B7":
                gen = torch.Generator(device=dev).manual_seed(seed + 1000 * i + l)
                V = unit_rows(torch.randn(2, d, generator=gen, device=dev))
            else:
                V = pair(ci, f, bi, pi, l, kind)
            e = SwapEdit(mode="clean", V=V, c0=coords(c, V))
            if arm == "B6":
                e.off = orthonormal_basis(torch.stack(
                    [rows[l][tr["answer_tok"]], rows[l][tr["partner_answer_tok"]]]).to(dev))
            if arm.endswith("_rescaled"):
                Vr = pair(ci, f, bi, pi, l, "probe")
                e.ref_V, e.ref_c0 = Vr, coords(c, Vr)
            E[l] = e
        if arm in ("B5", "B9"):
            for l in range(band, L):
                s = sp[(ci, f, bi, l)]
                T = sorted(set(int(t) for t in s.token_ids) | {tr["bridge_tok"]})
                Q = orthonormal_basis(torch.stack([rows[l][t] for t in T]).to(dev))
                e = E.get(l, SwapEdit(mode=None))
                e.clamp_Q, e.clean = Q, clean[l]
                E[l] = e
        return E

    stats = {s: {a: NormStats() for a in cfg["arms"]} for s in cfg["layer_sets"]}
    t_sw = time.time()
    for i, tr in enumerate(trials):
        ids = prompts[pindex[(tr["ci"], tr["bi"], tr["f"], 0)]]
        n = len(ids)
        keys, crow = cand[(tr["ci"], tr["f"])]
        x = torch.tensor([ids], device=dev)
        clean = record(blocks, range(band, L), lambda: model(input_ids=x))
        clean = {l: v[:n] for l, v in clean.items()}
        P0 = answer_probs(model, ids, crow, pad_id)
        tr["baseline_top"] = max(keys, key=lambda k: P0.get(k, 0.0))
        tr["sets"] = {}
        for sname in cfg["layer_sets"]:
            S = tr["layers"] if sname == "pre" else list(range(lo, hi + 1))
            tr["sets"][sname] = {}
            for arm in cfg["arms"]:
                E = edits_for(i, tr, arm, S, clean)
                with torch.no_grad(), swapping_clean(blocks, E, n, stats[sname][arm]):
                    P = answer_probs(model, ids, crow, pad_id)
                top = max(keys, key=lambda k: P.get(k, 0.0))
                tr["sets"][sname][arm] = {"P_answer": P.get(tr["answer"], 0.0),
                                          "P_partner": P.get(tr["partner_answer"], 0.0),
                                          "top": top, "success": top == tr["partner_answer"]}
        if (i + 1) % 20 == 0:
            log(f"{i + 1}/{len(trials)} trials, {time.time() - t_sw:.0f} s")
    results["edit_norms"] = {s: {a: st.means() for a, st in v.items()} for s, v in stats.items()}
    results["trials"] = trials
    summarise(results, trials, cats, cfg, base)
    save()
    log("pre: " + ", ".join(f"{a} {v['rate']:.3f}" for a, v in results["summary"]["pre"].items()))
    log("band: " + ", ".join(f"{a} {v['rate']:.3f}" for a, v in results["summary"]["band"].items()))
    log("rules: " + json.dumps({k: v["met"] for k, v in results["rules"].items()}))


def summarise(results, trials, cats, cfg, base):
    arms = cfg["arms"]

    def table(sub, sname):
        out = {}
        for a in arms:
            v = [int(t["sets"][sname][a]["success"]) for t in sub]
            out[a] = {"n": len(v), "k": int(sum(v)), "rate": float(np.mean(v)) if v else None,
                      "wilson95": wilson(int(sum(v)), len(v))}
        return out

    summ, breakdown, diffs = {}, {}, {}
    nb, sd = base["stats"]["bootstrap"], base["seed"]
    for sname in cfg["layer_sets"]:
        summ[sname] = table(trials, sname)
        breakdown[sname] = {
            "by_n_pre_layers": {str(k): table([t for t in trials if t["n_pre_layers"] == k], sname)
                                for k in sorted({t["n_pre_layers"] for t in trials})},
            "by_followup": {f: table([t for t in trials if t["followup"] == f], sname)
                            for f in sorted({t["followup"] for t in trials})},
            "by_category": {c["name"]: table([t for t in trials if t["category"] == c["name"]], sname)
                            for c in cats}}
        diffs[sname] = {}
        for a, b in cfg["paired"]:
            sa = [int(t["sets"][sname][a]["success"]) for t in trials]
            sb = [int(t["sets"][sname][b]["success"]) for t in trials]
            diffs[sname][f"{a}-{b}"] = paired_bootstrap(sa, sb, nb, sd)
    r, ru, dp = {a: summ["pre"][a]["rate"] for a in arms}, cfg["rules"], diffs["pre"]
    rules = {
        "R0": {"B1": r["B1"], "B7": r["B7"],
               "met": r["B1"] >= ru["R0"]["B1_min"] and r["B7"] <= ru["R0"]["B7_max"]},
        "R1": {"B2": r["B2"], "met": r["B2"] >= ru["R1"]["B2_min"]},
        "R2": {"B3_minus_B4": dp["B3-B4"]["diff"], "ci95": dp["B3-B4"]["ci95"],
               "met": dp["B3-B4"]["diff"] >= ru["R2"]["B3_minus_B4_min"] and dp["B3-B4"]["ci95"][0] > 0},
        "R3": {"B5": r["B5"], "B4": r["B4"], "met": r["B5"] <= ru["R3"]["B5_max_frac_of_B4"] * r["B4"]},
        "R4": {"B6": r["B6"], "B3": r["B3"], "met": r["B6"] >= ru["R4"]["B6_min_frac_of_B3"] * r["B3"]},
        "R5": {"B8": r["B8"], "B3": r["B3"], "met": r["B8"] <= ru["R5"]["B8_max_frac_of_B3"] * r["B3"]},
    }
    results.update(summary=summ, breakdowns=breakdown, paired_differences=diffs, rules=rules,
                   baseline_top_is_answer=int(sum(t["baseline_top"] == t["answer"] for t in trials)))


if __name__ == "__main__":
    main()
