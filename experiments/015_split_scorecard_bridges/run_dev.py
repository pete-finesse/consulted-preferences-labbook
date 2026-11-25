"""Development step: the whole-probe arms of sets D, M and H, with their unused-source controls, on the
six development questions (not among the 34). Nothing is tuned on them.

Per question (the source's Card; its onset from the saved card; layers 0 .. onset - 1; edits at the
site only):
- G1 as the source's card: the model answers the question and both hops right. A question that fails
  is dropped and reported (no replacement: the other close variants are of other families).
- Words: the source's ``pick_words`` (targets, unused source).
- Lens arm at the site (M0s): the source's move of the bridge's lens direction onto the target; its
  removal answer (the bridge's lens direction removed at the same layers and positions) defines which
  targets are informative (the source's rule). The trial set: informative targets whose probe and the
  bridge's probe were kept by the gate. A dropped target is not replaced.
- D1: the held difference with x = p_t - p_s. M1: the move with the unit probes. H1: the held exchange
  with the unit probes. Unused-source control of each: the unused source in place of the bridge, onto
  the first target of the trial set.
- Stop rule (config ``dev``): D1 below the whole-probe arm of M or H by 0.20 or more.

Writes dev_results.json. Usage (repo root): python experiments/015_split_scorecard_bridges/run_dev.py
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


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from ejs.cb.card import Card, spec_lookup
    from ejs.cb.interventions import Edit
    from ejs.cb.load import load
    from ejs.cb.swaptest import pick_words
    from ejs.cb.text import chat
    from ejs.probe_edits import clean_run, exchange_fn, generate, held_fn, move_fn
    from ejs.probes import clue_site

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    clues = yaml.safe_load((HERE / "clues.yaml").read_text())
    src = json.loads((HERE / "source_rows.json").read_text())
    out_dir = os.environ.get("EJS_OUT_DIR", str(HERE))
    PR = torch.load(os.path.join(out_dir, "probes.pt"))
    widx = {w: i for i, w in enumerate(PR["words"])}
    assert PR["layers"][0] == 0
    probe = PR["probe"]                                   # [W, L, d], layer l at index l
    onsets = {d["sentence"]: int(d["answer_onset"]) for d in src["dev"]}
    specs = spec_lookup()
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    log(f"loaded; {info}")

    arms = {"D1": lambda s, t, l: held_fn(probe[widx[t], l] - probe[widx[s], l]),
            "M1": lambda s, t, l: move_fn(probe[widx[s], l], probe[widx[t], l]),
            "H1": lambda s, t, l: exchange_fn(probe[widx[s], l], probe[widx[t], l])}
    out = []
    for q in cfg["dev_questions"]:
        S = specs[q]
        card = Card(h, q, S, verbose=False)
        text = card.text
        said = card.gen(text)
        h1 = card.gen(chat(h, S["hop1"], ""))
        h2 = card.gen(chat(h, S["hop2"], ""))
        g1 = dict(said=said, hop1=h1, hop2=h2,
                  ok=bool(card.classify(said) == S["answer"] and card.match(h1, S["hop1_forms"])
                          and card.classify(h2) == S["answer"]))
        rec = dict(sentence=q, onset=onsets[q], g1=g1)
        if not g1["ok"]:
            rec["dropped"] = "fails G1"
            out.append(rec)
            log(f"{q}: fails G1 {g1}")
            continue
        b = S["bridge"][0]
        words = pick_words(card)
        own = words["belief"]
        unused = dict(words["sources"]).get("source_kind")
        layers = list(range(onsets[q]))
        pos = clue_site(h.tok, text, S["user"], clues["test_clue_spans"][q])["site"]
        h0 = clean_run(h, text, layers, pos)
        fb = card.classify(card.gen(text, [Edit("ablate", [b], layers, pos)]))
        trials = []
        for t in words["targets"]:
            a = own.get(t) or card.classify(card.gen(chat(h, S["check"].format(t), "")))
            inf = a not in ("other", fb, S["answer"])
            trials.append(dict(target=t, own_answer=a, informative=inf, probes=b in widx and t in widx))
        tset = [x["target"] for x in trials if x["informative"] and x["probes"]]
        rec.update(bridge=b, targets=words["targets"], unused=unused, lens_fallback=fb, trials=trials,
                   trial_set=tset, site=pos)
        res = {}
        for t in [x["target"] for x in trials if x["informative"]]:
            got = card.classify(card.gen(text, [Edit("move", [b, t], layers, pos)]))
            res.setdefault("M0s", []).append(dict(target=t, answered=got, follows=got == own[t]))
        for name, mk in arms.items():
            for t in tset:
                edits = {l: [mk(b, t, l)] for l in layers}
                got = card.classify(generate(h, text, edits, pos, h0))
                res.setdefault(name, []).append(dict(target=t, answered=got, follows=got == own[t]))
            if tset and unused in widx:
                t = tset[0]
                edits = {l: [mk(unused, t, l)] for l in layers}
                got = card.classify(generate(h, text, edits, pos, h0))
                res.setdefault(name + "_unused", []).append(dict(source=unused, target=t, answered=got,
                                                                 follows=got == own[t]))
        if tset and unused is not None:
            got = card.classify(card.gen(text, [Edit("move", [unused, tset[0]], layers, pos)]))
            res.setdefault("M0s_unused", []).append(dict(source=unused, target=tset[0], answered=got,
                                                         follows=got == own[tset[0]]))
        # sign of the source coefficient in the clean run, per layer (sets M and H)
        sign = {}
        for l in layers:
            ps = probe[widx[b], l].to(h0[l].device) if b in widx else None
            if ps is None or not tset:
                continue
            pt = probe[widx[tset[0]], l].to(h0[l].device)
            m = (h0[l] @ (ps / ps.norm()) > 0).float().mean().item()
            V = torch.stack([ps / ps.norm(), pt / pt.norm()])
            c0 = h0[l] @ torch.linalg.pinv(V.T).T
            sign[str(l)] = {"M": m, "H": (c0[:, 0] > 0).float().mean().item()}
        rec["results"] = res
        rec["source_coef_positive"] = sign
        rec["shares"] = {k: (sum(x["follows"] for x in v) / len(v) if v else None) for k, v in res.items()}
        out.append(rec)
        log(f"{q}: bridge {b}, trial set {tset}, fallback {fb}; shares {rec['shares']}")
    def mean_share(arm):
        v = [r["shares"][arm] for r in out if "shares" in r and r["shares"].get(arm) is not None]
        return (float(np.mean(v)) if v else None), len(v)
    summary = {arm: dict(zip(("mean", "n_questions"), mean_share(arm)))
               for arm in ("M0s", "D1", "M1", "H1", "M0s_unused", "D1_unused", "M1_unused", "H1_unused")}
    d1 = summary["D1"]["mean"]
    others = [summary[a]["mean"] for a in ("M1", "H1") if summary[a]["mean"] is not None]
    stop = d1 is not None and others and max(others) - d1 >= cfg["dev"]["max_gap"]
    result = {"load": info, "questions": out, "summary": summary, "stop": bool(stop),
              "gpu_seconds": time.time() - T0}
    (HERE / "dev_results.json").write_text(json.dumps(result, indent=1, ensure_ascii=False))
    log(f"summary {json.dumps(summary)}; stop {bool(stop)}")


if __name__ == "__main__":
    main()
