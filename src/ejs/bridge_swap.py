"""Swap a bridge for a partner along given directions, with the controls of experiment 010.

The swap of experiment 007, ``h <- h + V (sigma(c) - c)`` with ``c = V^+ h``, written as an
edit ``delta`` so that it can be

- rescaled, per position, to the norm of a reference edit (the whole-probe swap computed on
  the same residual),
- projected off a plane (the two answers' lens vectors) before rescaling,
- followed by a clamp that sets the residual's component in the span of some directions to
  its value in a clean run, which holds the coordinates ``V_T^+ h`` of those directions
  fixed.

Also here: the answer-onset definition copied from the public repository
https://github.com/pete-finesse/consulted-bridges at commit
3ef72b3c03b389254a37d5aec7d77d315ad6ab1e (``onset_windows``, ``sustained``,
``unique_part`` and ``match`` follow ``src/consulted_bridges/scorecard.py`` and
``src/consulted_bridges/interventions.py`` there), and the teacher-forced answer
probability of that repository's ``answer_probs``.
"""

from __future__ import annotations

import math
import re
from contextlib import contextmanager
from dataclasses import dataclass

import torch


# --- edits on residual vectors ------------------------------------------------------------

def unit_rows(V: torch.Tensor) -> torch.Tensor:
    return V / V.norm(dim=-1, keepdim=True)


def swap_delta(h: torch.Tensor, V: torch.Tensor) -> torch.Tensor:
    """The swap's edit ``V^T (sigma(c) - c)`` for residuals ``h`` (``[..., d]``), with
    ``V`` ``[2, d]`` and ``c`` the least-squares coordinates of ``h`` on its rows."""
    P = torch.linalg.pinv(V.T)                       # [2, d]
    c = h @ P.T                                      # [..., 2]
    return (c.flip(-1) - c) @ V


def orthonormal_basis(A: torch.Tensor, rtol: float = 1e-8) -> torch.Tensor:
    """Orthonormal basis ``[d, r]`` of the span of the rows of ``A`` (``[m, d]``), dropping
    numerically dependent directions."""
    Q, R = torch.linalg.qr(A.T)
    diag = R.diagonal().abs()
    keep = diag > rtol * max(1.0, float(diag.max()))
    return Q[:, keep]


def project_off(x: torch.Tensor, Q: torch.Tensor) -> torch.Tensor:
    """``x`` minus its component in the span of ``Q``'s orthonormal columns."""
    return x - (x @ Q) @ Q.T


def rescale_to(delta: torch.Tensor, ref: torch.Tensor, eps: float = 1e-12) -> torch.Tensor:
    """``delta`` rescaled, per vector (last dim), to the norm of ``ref``."""
    n = delta.norm(dim=-1, keepdim=True)
    return delta * (ref.norm(dim=-1, keepdim=True) / n.clamp_min(eps))


def clamp_to(h: torch.Tensor, Q: torch.Tensor, h_clean: torch.Tensor) -> torch.Tensor:
    """Replace the component of ``h`` in the span of ``Q`` by that of ``h_clean``."""
    return h + (h_clean - h) @ Q @ Q.T


@dataclass
class LayerEdit:
    """What happens to the residual after one block.

    V        ``[2, d]`` unit rows: the arm's two directions (``None``: no swap here)
    ref      ``[2, d]`` unit rows: the reference arm whose edit norm ``V``'s edit is rescaled
             to (``None``: no rescaling)
    off      ``[d, r]`` orthonormal columns: removed from the edit before rescaling
    clamp_Q  ``[d, r]`` orthonormal columns, and ``clean`` ``[n, d]`` the clean-run residual
             at the prompt positions: after the edit, the component in ``clamp_Q``'s span is
             set to the clean one
    """
    V: torch.Tensor | None = None
    ref: torch.Tensor | None = None
    off: torch.Tensor | None = None
    clamp_Q: torch.Tensor | None = None
    clean: torch.Tensor | None = None
    eps: float = 1e-12


def apply_edit(h: torch.Tensor, e: LayerEdit) -> torch.Tensor:
    """Apply ``e`` to residuals ``h`` (``[..., n, d]``, float32 or float64)."""
    if e.V is not None:
        delta = swap_delta(h, e.V)
        if e.off is not None:
            delta = project_off(delta, e.off)
        if e.ref is not None:
            delta = rescale_to(delta, swap_delta(h, e.ref), e.eps)
        h = h + delta
    if e.clamp_Q is not None:
        h = clamp_to(h, e.clamp_Q, e.clean)
    return h


def _out_tensor(output):
    return output if torch.is_tensor(output) else output[0]


def _with_tensor(output, x):
    return x if torch.is_tensor(output) else (x,) + tuple(output[1:])


@contextmanager
def editing(blocks, edits: dict[int, LayerEdit], n_prompt: int, start: int = 0):
    """While active, the output of block ``l`` in ``edits`` gets ``apply_edit`` at the
    prompt positions ``start .. n_prompt - 1`` (positions after the prompt, such as
    teacher-forced answer tokens, are left alone)."""
    handles = []

    def make_hook(e):
        def hook(module, inputs, output):
            x = _out_tensor(output)
            dev = x.device
            sel = x[:, start:n_prompt].float()
            le = LayerEdit(**{k: (v.to(dev).float() if torch.is_tensor(v) else v)
                              for k, v in e.__dict__.items()})
            if le.clean is not None:
                le.clean = le.clean[start:n_prompt]
            x = x.clone()
            x[:, start:n_prompt] = apply_edit(sel, le).to(x.dtype)
            return _with_tensor(output, x)
        return hook

    try:
        for layer, e in edits.items():
            handles.append(blocks[layer].register_forward_hook(make_hook(e)))
        yield
    finally:
        for h in handles:
            h.remove()


@contextmanager
def removing(blocks, bases: dict[int, torch.Tensor], positions: tuple[int, int]):
    """While active, ``h <- h - Q Q^T h`` after block ``l`` with ``Q = bases[l]``
    (orthonormal columns), at prompt positions ``positions[0] .. positions[1] - 1``."""
    a, b = positions
    handles = []

    def make_hook(Q):
        def hook(module, inputs, output):
            x = _out_tensor(output)
            q = Q.to(x.device).float()
            x = x.clone()
            sel = x[:, a:b].float()
            x[:, a:b] = project_off(sel, q).to(x.dtype)
            return _with_tensor(output, x)
        return hook

    try:
        for layer, Q in bases.items():
            handles.append(blocks[layer].register_forward_hook(make_hook(Q)))
        yield
    finally:
        for h in handles:
            h.remove()


@torch.no_grad()
def record(blocks, layers, run) -> dict[int, torch.Tensor]:
    """Outputs ``[seq, d]`` (batch row 0, float32, on their device) of the given blocks
    during ``run()``."""
    store, handles = {}, []
    for l in layers:
        handles.append(blocks[l].register_forward_hook(
            lambda m, i, o, l=l: store.__setitem__(l, _out_tensor(o)[0].detach().float())))
    try:
        run()
    finally:
        for h in handles:
            h.remove()
    return store


# --- answers --------------------------------------------------------------------------------

def match(ans: str, forms) -> bool:
    """consulted-bridges' ``Card.match``: drop markup, strip, lower-case, and accept if the
    answer starts with a written form followed by a word boundary (longest forms first)."""
    a = re.sub(r"[*_`\"“”]", "", ans).strip(" .\n").lower()
    for f in sorted(forms, key=len, reverse=True):
        if re.match(rf"{re.escape(f.lower())}\b", a):
            return True
    return False


@torch.no_grad()
def greedy(model, ids: list[int], max_new_tokens: int, tok) -> str:
    """Greedy continuation, recomputed from scratch each step; stops at end of turn or a
    newline."""
    dev = next(model.parameters()).device
    new = []
    eos = {tok.eos_token_id, tok.convert_tokens_to_ids("<|im_end|>")}
    for _ in range(max_new_tokens):
        t = int(model(input_ids=torch.tensor([ids + new], device=dev)).logits[0, -1].argmax())
        new.append(t)
        if t in eos or "\n" in tok.decode([t]):
            break
    return tok.decode(new).replace("<|im_end|>", "").strip()


def form_rows(tok, candidates: dict[str, list[str]], formats) -> list[tuple[str, list[int]]]:
    """``(key, token ids)`` for every written form of every candidate in every format."""
    return [(k, tok(fmt.format(f), add_special_tokens=False)["input_ids"])
            for k, forms in candidates.items() for f in forms for fmt in formats]


@torch.no_grad()
def answer_probs(model, prompt: list[int], rows: list[tuple[str, list[int]]], pad_id: int = 0
                 ) -> dict[str, float]:
    """P(key): the teacher-forced probability of each row's tokens after ``prompt``, summed
    over the rows of that key (consulted-bridges' ``answer_probs`` ``p_full``). Run inside
    an ``editing`` context to score an edited model."""
    dev = next(model.parameters()).device
    n = len(prompt)
    seqs = [prompt + t for _, t in rows]
    L = max(len(s) for s in seqs)
    ids = torch.tensor([s + [pad_id] * (L - len(s)) for s in seqs], device=dev)
    mask = torch.tensor([[1] * len(s) + [0] * (L - len(s)) for s in seqs], device=dev)
    logp = model(input_ids=ids, attention_mask=mask).logits.float().log_softmax(-1)
    out: dict[str, float] = {}
    for i, (k, t) in enumerate(rows):
        lp = sum(float(logp[i, n - 1 + j, tt]) for j, tt in enumerate(t))
        out[k] = out.get(k, 0.0) + math.exp(lp)
    return out


# --- the answer onset (copied definition) ---------------------------------------------------

def onset_windows(n_layers: int, width: int = 6, step: int = 3) -> list[list[int]]:
    """consulted-bridges' windows: ``width`` layers, starting every ``step`` layers, both
    scaled by ``n_layers / 32``: L0-5, L3-8, ..., L27-31 for 32 layers."""
    f = n_layers / 32
    sc = lambda x: max(1, round(x * f))  # noqa: E731
    return [list(range(s, min(s + sc(width), n_layers)))
            for s in range(0, n_layers - sc(step), sc(step))]


def sustained(drops: list[float], threshold: float = 0.5) -> int | None:
    """Index of the first window from which every drop is ``>= threshold``, else ``None``."""
    return next((i for i in range(len(drops)) if all(d >= threshold for d in drops[i:])), None)


def unique_part(D: torch.Tensor, E: torch.Tensor) -> torch.Tensor:
    """Rows of ``D`` with the span of ``E``'s rows projected out, renormalised (the part of
    ``D`` not shared with ``E``)."""
    Q, _ = torch.linalg.qr(E.T)
    R = D - (D @ Q) @ Q.T
    return R / R.norm(dim=-1, keepdim=True)
