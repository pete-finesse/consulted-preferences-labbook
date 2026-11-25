"""Edits with lens-free directions at a chosen set of prompt positions (experiment 015).

All edits act on a block's output ``h`` (``[..., d]``) at the listed prompt positions, at every
listed layer, with ``h0`` the output of an unedited run of the same prompt at the same layer and
position.

- **Held difference** (set D): ``h <- h + x - ((h - h0) . x^) x^``. Afterwards the displacement
  from the clean run along ``x`` equals ``|x|``; the component of the displacement orthogonal to
  ``x`` is left as it is. Applied twice it is applied once. At the first edited layer
  (``h = h0``) the edit is ``x`` itself, so the edits for ``x = a`` and ``x = b`` add up to the
  edit for ``a + b`` there.
- **Move** (set M): ``h <- h + (h . s^)(t^ - s^)`` (``ejs.swap_clean.move``).
- **Held exchange** (set H): the clean exchange of ``ejs.swap_clean`` with coordinates read
  from the clean run.
- :func:`clamp`: the component of ``h`` in the span of some rows is set to that of ``h0``.
- :func:`project_off_rows`: an edit's displacement with the span of some rows removed.

:func:`generating` is the source harness's greedy generation loop (``ejs.cb.interventions.generate``:
recomputed from scratch each step, so prompt positions stay fixed) with these edits as hooks.
"""
from __future__ import annotations

from contextlib import ExitStack, contextmanager
from typing import Callable

import torch

from ejs.cb.sd import get_layers, layer_output, replace_layer_output
from ejs.swap_clean import clean_exchange, move, pinv_rows

Fn = Callable[[torch.Tensor, torch.Tensor], torch.Tensor]   # (h [P, d], h0 [P, d]) -> new h


def held(h: torch.Tensor, h0: torch.Tensor, x: torch.Tensor, eps: float = 1e-12) -> torch.Tensor:
    """``h + x - ((h - h0) . x^) x^`` in float32 or wider."""
    dt = torch.promote_types(h.dtype, torch.float32)
    hf, h0f, x = h.to(dt), h0.to(dt), x.to(dt)
    n = x.norm()
    if float(n) <= eps:
        return h
    u = x / n
    return (hf + x - ((hf - h0f) @ u)[..., None] * u).to(h.dtype)


def orthonormal(rows: torch.Tensor) -> torch.Tensor:
    """``[d, r]`` orthonormal basis of the span of ``rows`` (``[m, d]``), numerically dependent
    directions dropped."""
    Q, R = torch.linalg.qr(rows.to(torch.float64).T)
    d = R.diagonal().abs()
    keep = d > 1e-10 * max(1.0, float(d.max())) if d.numel() else d.bool()
    return Q[:, keep]


def clamp(h: torch.Tensor, h0: torch.Tensor, Q: torch.Tensor) -> torch.Tensor:
    """``h - Q Q^T (h - h0)``: the component in ``span(Q)`` set to the clean run's."""
    dt = torch.promote_types(h.dtype, torch.float32)
    Qd = Q.to(dt)
    hf, h0f = h.to(dt), h0.to(dt)
    return (hf - ((hf - h0f) @ Qd) @ Qd.T).to(h.dtype)


def project_off_rows(new: torch.Tensor, h: torch.Tensor, Q: torch.Tensor) -> torch.Tensor:
    """``h + (I - Q Q^T)(new - h)``: the edit ``new - h`` with ``span(Q)`` removed."""
    dt = torch.promote_types(h.dtype, torch.float32)
    Qd = Q.to(dt)
    delta = new.to(dt) - h.to(dt)
    return (h.to(dt) + delta - (delta @ Qd) @ Qd.T).to(h.dtype)


def held_fn(x: torch.Tensor) -> Fn:
    return lambda h, h0: held(h, h0, x.to(h.device))


def move_fn(s: torch.Tensor, t: torch.Tensor) -> Fn:
    return lambda h, h0: move(h, s.to(h.device), t.to(h.device))


def exchange_fn(s: torch.Tensor, t: torch.Tensor) -> Fn:
    """Clean exchange of the unit rows ``(s, t)``; coordinates read from ``h0``."""
    V = torch.stack([s / s.norm(), t / t.norm()]).float()
    P = pinv_rows(V)

    def fn(h, h0):
        Vd, Pd = V.to(h.device), P.to(h.device)
        c0 = h0.float() @ Pd.T
        return clean_exchange(h, Vd, c0, Pd)
    return fn


@torch.no_grad()
def clean_run(h, text: str, layers, positions) -> dict[int, torch.Tensor]:
    """``{l: [P, d] float32}``: block outputs of an unedited run at ``positions``."""
    blocks = get_layers(h.model)
    idx = list(positions)
    store = {}
    hs = [blocks[l].register_forward_hook(
        lambda _m, _i, o, l=l: store.__setitem__(l, layer_output(o)[0, idx].float().clone()))
        for l in layers]
    try:
        h.model(input_ids=torch.tensor([h.encode(text)], device=h.device))
    finally:
        for x in hs:
            x.remove()
    return store


@contextmanager
def editing(h, edits: dict[int, list[Fn]], positions, h0: dict[int, torch.Tensor], stats: dict | None = None):
    """While active, block ``l``'s output at ``positions`` gets each function of ``edits[l]``
    in turn (``fn(h, h0[l])``). ``stats`` (optional): per layer, the summed mean norm of the
    displacement from the clean run and the number of passes."""
    blocks = get_layers(h.model)
    idx = list(positions)
    with ExitStack() as stack:
        for l, fns in edits.items():
            def hook(_m, _i, out, l=l, fns=fns):
                x = layer_output(out)
                if x.shape[1] <= max(idx):
                    return out
                x = x.clone()
                sel = x[0, idx].float()
                ref = h0[l].to(sel.device)
                for fn in fns:
                    sel = fn(sel, ref)
                if stats is not None:
                    s = stats.setdefault(l, [0.0, 0])
                    s[0] += float((sel - ref).norm(dim=-1).mean())
                    s[1] += 1
                x[0, idx] = sel.to(x.dtype)
                return replace_layer_output(out, x)
            handle = blocks[l].register_forward_hook(hook)
            stack.callback(handle.remove)
        yield


@torch.no_grad()
def generate(h, text: str, edits, positions, h0, max_new_tokens: int = 6, stats=None) -> str:
    """The source's ``generate`` loop and ``Card.gen`` cleanup, with :func:`editing` hooks."""
    ids = h.encode(text)
    new = []
    with editing(h, edits, positions, h0, stats):
        for _ in range(max_new_tokens):
            x = torch.tensor([ids + new], device=h.device)
            t = int(h.model(input_ids=x).logits[0, -1].argmax())
            new.append(t)
            if t == h.tok.eos_token_id or "\n" in h.tok.decode([t]):
                break
    return h.tok.decode(new).replace("<|im_end|>", "").strip()


@torch.no_grad()
def first_token_logits(h, text: str, edits, positions, h0) -> torch.Tensor:
    """Next-token logits (float32, ``[vocab]``) after the prompt, with the edits."""
    ids = h.encode(text)
    with editing(h, edits, positions, h0):
        return h.model(input_ids=torch.tensor([ids], device=h.device)).logits[0, -1].float()


def rescaled(x: torch.Tensor, ref: torch.Tensor, eps: float = 1e-12) -> torch.Tensor:
    """``x`` rescaled to the norm of ``ref`` (arms D2= and D3=)."""
    n = x.norm()
    return x if float(n) <= eps else x * (ref.norm() / n)


def random_part(V: torch.Tensor, coefs, n_exclude, gen: torch.Generator) -> torch.Tensor:
    """A J-space part with the same weights on randomly drawn rows of ``V`` (arm D6): rows drawn
    without replacement, not among ``n_exclude`` (token ids)."""
    coefs = torch.as_tensor(coefs, dtype=torch.float64)
    excl = set(int(i) for i in n_exclude)
    ids = []
    while len(ids) < len(coefs):
        i = int(torch.randint(V.shape[0], (1,), generator=gen))
        if i not in excl and i not in ids:
            ids.append(i)
    return (coefs.to(V.device, V.dtype) @ V[torch.as_tensor(ids, device=V.device)]), ids


def held_off_fn(x: torch.Tensor, Q: torch.Tensor) -> Fn:
    """The held difference with its displacement projected off ``span(Q)`` (arm D5)."""
    return lambda h, h0: project_off_rows(held(h, h0, x.to(h.device)), h, Q.to(h.device))


def clamp_fn(Q: torch.Tensor) -> Fn:
    return lambda h, h0: clamp(h, h0, Q.to(h.device))
