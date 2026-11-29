"""Experiment 027: the model-side pieces shared by both runners (capture, lens reading, letter
probabilities, the narrowed swap test). Everything edits and reads through the copied harness."""
from __future__ import annotations

import os
import sys
import time

import torch

from sw import HERE, LETTER_LIST, ROOT

sys.path.insert(0, str(ROOT / "src"))
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.0f} s] {msg}", flush=True)


def load_harness(cfg):
    import sw
    from ejs.cb.load import load
    torch.set_grad_enabled(False)
    h, info = load(sw.lens_config(cfg))
    return h, info


@torch.no_grad()
def capture(h, text: str):
    """Residual after every layer (the harness's Card.capture, for any prompt) and the logits at the
    last position."""
    from ejs.cb.sd import get_layers
    from ejs.cb.streams import read
    store = {}
    hs = [b.register_forward_hook(lambda _m, _i, o, l=l: store.__setitem__(l, read(o)[0].detach().to(h.out_device)))
          for l, b in enumerate(get_layers(h.model))]
    try:
        out = h.model(input_ids=torch.tensor([h.encode(text)], device=h.device))
    finally:
        for x in hs:
            x.remove()
    return store, out.logits[0, -1].float()


def word_ids(h, words):
    """First token of " <word>" (the harness's word_tokens, no dedupe); words with none are left out."""
    from ejs.cb.text import word_tokens
    return {w: v[0] for w, v in word_tokens(h, list(words), dedupe=False).items() if v}


def letter_ids(h) -> dict[str, int]:
    return {c: h.encode(c)[0] for c in LETTER_LIST}


@torch.no_grad()
def lens_read(h, store, places: dict, ids: dict, last_extra: dict | None = None) -> dict:
    """{place: {word: [raw J-lens logit per layer]}} for every layer the lens covers, the mean over the
    place's positions. ``last_extra`` ({name: token id}): read at the last position only."""
    lens = h.lenses["jlens"]
    layers = sorted(lens.maps)
    words = list(ids)
    idx = torch.tensor([ids[w] for w in words], device=h.out_device)
    allpos = sorted({p for ps in places.values() for p in ps})
    where = {p: i for i, p in enumerate(allpos)}
    out = {pl: {w: [] for w in words} for pl in places}
    extra = {k: [] for k in (last_extra or {})}
    eidx = torch.tensor(list((last_extra or {}).values()), device=h.out_device) if last_extra else None
    last = max(allpos)
    for l in layers:
        lg = lens.logits(store[l][allpos], l).float()
        sel = lg[:, idx]
        for pl, ps in places.items():
            m = sel[[where[p] for p in ps]].mean(0).tolist() if ps else [None] * len(words)
            for w, v in zip(words, m):
                out[pl][w].append(v)
        if last_extra:
            for k, v in zip(extra, lg[where[last], eidx].tolist()):
                extra[k].append(v)
    res = dict(layers=layers, values=out)
    if last_extra:
        res["last_extra"] = extra
    return res


def letter_probs(h, logits) -> dict:
    p = logits.softmax(-1)
    li = letter_ids(h)
    top = torch.topk(p, 5)
    return dict(letters={c: float(p[t]) for c, t in li.items()},
                top=[[h.tok.decode([int(t)]), float(v)] for v, t in zip(top.values, top.indices)])


def whole_swap_test(card, onset, rules=("A", "B")):
    """The harness's swap_test with its layer sets narrowed to the whole pre-onset range (and its rules
    to ``rules``), as experiment 015's C0 narrowed it."""
    import ejs.cb.swaptest as st
    rp, ls = st.rule_positions, st.layer_sets
    st.rule_positions = lambda c: {k: v for k, v in rp(c).items() if k in rules}
    st.layer_sets = lambda c, o: {"whole": ls(c, o)["whole"]}
    try:
        return st.swap_test(card, onset)
    finally:
        st.rule_positions, st.layer_sets = rp, ls


def lens_env_ok():
    return bool(os.environ.get("EJS_LENS_DIR"))


__all__ = ["HERE", "log", "load_harness", "capture", "word_ids", "letter_ids", "lens_read", "letter_probs",
           "whole_swap_test"]
