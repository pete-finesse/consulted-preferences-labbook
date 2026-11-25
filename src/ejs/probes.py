"""Lens-free word directions ("probes") on the consulted-bridges harness, and their split.

- :func:`dictionary`: the lens vectors of every vocabulary token at a layer, built exactly as
  the harness builds a word's direction (``ejs.cb.sd.JLens.direction``: ``J_l^T (g * W_U[t])``,
  ``g`` the final norm's gain as the harness reads it), rows scaled to unit length, optionally
  centred first (mean row subtracted).
- :func:`split_batch`: :func:`ejs.split.split` (non-negative orthogonal matching pursuit) on
  many directions at once. Same picks and the same non-negative least-squares refit; the refit
  is solved on the ``k x k`` triangular factor of the chosen rows (``A = QR``:
  ``|x - A c|^2 = |Q^T x - R c|^2 + const``), which gives the same coefficients.
- :func:`clue_site`: token positions of a chat prompt from a clue's last token to the last
  token before the user turn's end marker; also the clue's last token and the template tokens.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from scipy.optimize import nnls

from ejs.cb.sd import _norm_gain


@torch.no_grad()
def dictionary(h, layer: int, centre: bool = False, dtype=torch.float64, chunk: int = 16384) -> torch.Tensor:
    """``[vocab, d]`` unit rows on the unembedding's device, built in chunks of rows (the lens
    matrix ``J_l`` is moved to that device for the product if it is held elsewhere)."""
    jl = h.lenses["jlens"]
    W = jl.unembed.weight.detach()
    dev = W.device
    g = _norm_gain(jl.norm)
    g = None if g is None else g.float().to(dev)
    J = jl.maps[layer][0].float().to(dev) if layer in jl.maps else None

    def rows(a, b):
        r = W[a:b].float()
        if g is not None:
            r = r * g[None]
        return r @ J if J is not None else r                 # row t: J^T (g * W_U[t])

    n = W.shape[0]
    mean = None
    if centre:   # the mean row, (mean of g * W_U) @ J, in float64
        acc = torch.zeros(W.shape[1], dtype=torch.float64, device=dev)
        for a in range(0, n, chunk):
            acc += rows(a, min(a + chunk, n)).to(torch.float64).sum(0)
        mean = acc / n
    out = torch.empty((n, W.shape[1]), dtype=dtype, device=dev)
    for a in range(0, n, chunk):
        r = rows(a, min(a + chunk, n)).to(torch.float64)
        if mean is not None:
            r = r - mean[None]
        out[a:a + r.shape[0]] = (r / r.norm(dim=1, keepdim=True)).to(dtype)
    return out


def maps_to(h, device) -> None:
    """Move the J-lens matrices to ``device`` (e.g. the CPU, to make room for a dictionary)."""
    jl = h.lenses["jlens"]
    jl.maps = {l: (M.to(device), b) for l, (M, b) in jl.maps.items()}


@dataclass
class BatchSplit:
    token_ids: np.ndarray   # [k'] rows of V in the order picked
    coefs: np.ndarray       # [k']
    j_part: np.ndarray      # [d]
    remainder: np.ndarray   # [d]
    share_recon: float      # 1 - |remainder|^2 / |x|^2


def _refit_tri(A: np.ndarray, x: np.ndarray) -> np.ndarray:
    Q, R = np.linalg.qr(A)
    c, _ = nnls(R, Q.T @ x)
    return c


@torch.no_grad()
def split_batch(X, V: torch.Tensor, k: int, exclude: list | None = None) -> list[BatchSplit]:
    """Non-negative split of each row of ``X`` (``[B, d]``) over the unit rows of ``V``.

    ``exclude``: per row, token ids that may not be picked (``None`` or a list of lists).
    """
    X = np.asarray(X.detach().cpu().numpy() if isinstance(X, torch.Tensor) else X, dtype=np.float64)
    B, d = X.shape
    dev = V.device
    Vd = V if V.dtype == torch.float64 else V.to(torch.float64)
    chosen = [[] for _ in range(B)]
    coefs = [np.zeros(0) for _ in range(B)]
    A = [np.zeros((d, 0)) for _ in range(B)]
    resid = X.copy()
    active = np.ones(B, dtype=bool)
    mask = torch.zeros((B, Vd.shape[0]), dtype=torch.bool, device=dev)
    if exclude is not None:
        for b, ids in enumerate(exclude):
            if ids:
                mask[b, torch.as_tensor(list(ids), device=dev)] = True
    for _ in range(k):
        idx = np.flatnonzero(active)
        if len(idx) == 0:
            break
        R = torch.from_numpy(resid[idx].T.copy()).to(dev)            # [d, b]
        corr = (Vd @ R).T                                             # [b, n]
        corr = corr.masked_fill(mask[torch.as_tensor(idx, device=dev)], -torch.inf)
        best = torch.argmax(corr, dim=1)
        bval = corr.gather(1, best[:, None])[:, 0].cpu().numpy()
        best = best.cpu().numpy()
        rows = Vd[torch.as_tensor(best, device=dev)].cpu().numpy()    # [b, d]
        for j, b in enumerate(idx):
            if not bval[j] > 0:
                active[b] = False
                continue
            t = int(best[j])
            chosen[b].append(t)
            mask[b, t] = True
            A[b] = np.concatenate([A[b], rows[j][:, None]], axis=1)
            coefs[b] = _refit_tri(A[b], X[b])
            resid[b] = X[b] - A[b] @ coefs[b]
    out = []
    for b in range(B):
        jp = A[b] @ coefs[b] if chosen[b] else np.zeros(d)
        rem = X[b] - jp
        xx = float(X[b] @ X[b])
        out.append(BatchSplit(np.asarray(chosen[b], dtype=np.int64), coefs[b], jp, rem,
                              float(1.0 - rem @ rem / xx) if xx > 0 else 0.0))
    return out


def clue_site(tok, rendered: str, user_text: str, clue: str, end_marker: str = "<|im_end|>") -> dict:
    """Positions in the token sequence of ``rendered`` (a chat prompt holding ``user_text``).

    ``site``: from the token holding the clue's last character to the last token before the
    end marker that closes the user turn. ``last``: that first token alone. ``template``: every
    token from the end marker to the end of the prompt. Raises if the clue is not in the user
    text exactly once.
    """
    if user_text.count(clue) != 1:
        raise ValueError(f"clue {clue!r} occurs {user_text.count(clue)} times in {user_text!r}")
    enc = tok(rendered, add_special_tokens=False, return_offsets_mapping=True)
    offs = [tuple(o) for o in enc["offset_mapping"]]
    u0 = rendered.rindex(user_text)
    c_end = u0 + user_text.index(clue) + len(clue)          # one past the clue's last character
    m0 = rendered.index(end_marker, u0 + len(user_text))
    last = [i for i, (a, b) in enumerate(offs) if a < c_end <= b]
    marker = [i for i, (a, b) in enumerate(offs) if (a, b) == (m0, m0 + len(end_marker))]
    if len(last) != 1 or len(marker) != 1:
        raise ValueError(f"clue end or end marker not found as tokens in {rendered!r}")
    site = list(range(last[0], marker[0]))
    return {"ids": list(enc["input_ids"]), "site": site, "last": [last[0]],
            "template": list(range(marker[0], len(offs)))}
