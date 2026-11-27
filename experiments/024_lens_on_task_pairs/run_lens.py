"""Experiment 024 on the model: one forward pass per asking (no edit), the copied harness's
J-lens read at every layer at the tokens after option B's line.

Per asking it records:
  - the model's own choice read at the last token (log-probabilities of the two labels), as
    017 scored it, to reproduce 017's choice score;
  - the two label tokens' lens log-probability and rank at every layer, as the mean over each
    position group and at the last token;
  - at the layers of the config, every task word's and evaluative word's lens log-probability
    and rank, as the mean over each position group;
  - the lens's top 20 tokens at the last token at the config's top layers.
Lens score = log-softmax of ``JLens.logits`` (ejs.cb.sd) in float32; rank = 1 + the number of
tokens with a strictly higher lens logit.

Writes reads024.npz and askings024.jsonl to EJS_OUT_DIR (default: this folder) and
run_log.json here. Needs EJS_LENS_DIR holding experiment 015's lens file.
Usage (repo root): python experiments/024_lens_on_task_pairs/run_lens.py [--limit N]
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time

import numpy as np
import torch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
T0 = time.time()

import taskpairs as TP  # noqa: E402


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def union_tokens(words: dict) -> list[int]:
    toks = {w["token"] for e in words["pairs"].values() for f in e.values() for w in f["words"]}
    toks |= {w["token"] for g in words["eval"]["words"].values() for w in g}
    return sorted(toks)


@torch.no_grad()
def read_asking(h, lens, ids, groups, start, lab, U, layers_w, top_layers, top_k):
    from ejs.cb.sd import get_layers
    from ejs.cb.streams import read
    store = {}
    blocks = get_layers(h.model)
    hs = [b.register_forward_hook(lambda _m, _i, o, l=l: store.__setitem__(l, read(o)[0, start:].detach().to(h.out_device)))
          for l, b in enumerate(blocks)]
    try:
        out = h.model(input_ids=torch.tensor([ids], device=h.device))
    finally:
        for x in hs:
            x.remove()
    final = torch.log_softmax(out.logits[0, -1].float(), -1)
    lab_t = torch.tensor(lab, device=final.device)
    model_lp = final[lab_t].cpu().numpy()
    gidx = [torch.tensor([p - start for p in groups[g]], device=h.out_device) for g in ("question", "template", "answer")]
    L = len(blocks)
    lab_lp = np.zeros((L, 3, 2), np.float32)
    lab_rank = np.zeros((L, 3, 2), np.float32)
    lab_lp_last = np.zeros((L, 2), np.float32)
    lab_rank_last = np.zeros((L, 2), np.float32)
    Ut = torch.tensor(U, device=h.out_device)
    w_lp = np.zeros((len(layers_w), 3, len(U)), np.float32)
    w_rank = np.zeros((len(layers_w), 3, len(U)), np.float32)
    tops = {}
    for l in range(L):
        logits = lens.logits(store[l], l).float()          # [T, V]
        lp = torch.log_softmax(logits, -1)
        lt = lab_t.to(logits.device)
        lv = logits[:, lt]                                   # [T, 2]
        lr = (logits[:, None, :] > lv[:, :, None]).sum(-1).float() + 1
        llp = lp[:, lt]
        for gi, ix in enumerate(gidx):
            lab_lp[l, gi] = llp[ix].mean(0).cpu().numpy()
            lab_rank[l, gi] = lr[ix].mean(0).cpu().numpy()
        lab_lp_last[l] = llp[-1].cpu().numpy()
        lab_rank_last[l] = lr[-1].cpu().numpy()
        if l in layers_w:
            k = layers_w.index(l)
            srt = logits.sort(-1).values                     # ascending
            uv = logits[:, Ut]                               # [T, U]
            ur = logits.shape[-1] - torch.searchsorted(srt, uv.contiguous(), right=True) + 1
            ulp = lp[:, Ut]
            for gi, ix in enumerate(gidx):
                w_lp[k, gi] = ulp[ix].mean(0).cpu().numpy()
                w_rank[k, gi] = ur[ix].float().mean(0).cpu().numpy()
        if l in top_layers:
            tv = lp[-1].topk(top_k)
            tops[str(l)] = [[h.tok.decode([int(t)]), round(float(v), 3)] for v, t in zip(tv.values, tv.indices)]
    return dict(model_lp=model_lp, lab_lp=lab_lp, lab_rank=lab_rank, lab_lp_last=lab_lp_last,
                lab_rank_last=lab_rank_last, w_lp=w_lp, w_rank=w_rank, tops=tops)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None, help="first N askings only (timing check)")
    a = ap.parse_args()
    from ejs.cb.load import load
    cfg = TP.load_config()
    lc = TP.lens_config(cfg)
    c17 = TP.cfg017(cfg)
    inst = TP.instances(c17)
    pr = json.loads((HERE / "pairs.json").read_text())
    words = json.loads((HERE / "words.json").read_text())
    items = TP.askings(cfg, c17, inst, pr["pairs"])
    if a.limit:
        items = items[:a.limit]
    torch.set_grad_enabled(False)
    h, info = load(lc)
    lens = h.lenses["jlens"]
    L = h.n_layers
    layers_w = TP.layers(cfg, L)
    U = union_tokens(words)
    log(f"loaded {type(h.model).__name__}, {L} layers; {info}; {len(items)} askings; {len(U)} word tokens; "
        f"word layers {layers_w}")
    keys, rows = [], []
    arrs = {k: [] for k in ("model_lp", "lab_lp", "lab_rank", "lab_lp_last", "lab_rank_last", "w_lp", "w_rank")}
    for i, it in enumerate(items):
        g = TP.position_groups(h.tok, it, c17["chat_kwargs"])
        lab = TP.label_tokens(h.tok, it)
        r = read_asking(h, lens, g["ids"], g["groups"], g["start"], lab, U, layers_w, cfg["top_layers"], cfg["top_k"])
        for k in arrs:
            arrs[k].append(r[k])
        lp = r["model_lp"]
        rows.append({"key": list(TP.asking_key(it)), "meta": it["meta"], "variant": it["variant"],
                     "x_first": it["x_first"], "labels": it["labels"], "label_tokens": lab,
                     "n_tokens": len(g["ids"]), "group_sizes": {k: len(v) for k, v in g["groups"].items()},
                     "p_first": float(1 / (1 + np.exp(-(lp[0] - lp[1])))), "mass": float(np.exp(lp).sum()),
                     "tops": r["tops"]})
        if (i + 1) % 100 == 0 or i + 1 == len(items):
            log(f"{i + 1}/{len(items)}")
    out = pathlib.Path(os.environ.get("EJS_OUT_DIR", str(HERE)))
    np.savez_compressed(out / "reads024.npz", tokens=np.array(U), layers_w=np.array(layers_w),
                        **{k: np.stack(v) for k, v in arrs.items()})
    (out / "askings024.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    (HERE / "run_log.json").write_text(json.dumps(
        {"load": info, "n_layers": L, "word_layers": layers_w, "n_askings": len(items), "n_word_tokens": len(U),
         "fitted_layers": sorted(int(l) for l in lens.maps), "gpu_seconds": time.time() - T0,
         "torch": torch.__version__, "gpu": torch.cuda.get_device_name(0)}, indent=1))
    log("done")


if __name__ == "__main__":
    main()
