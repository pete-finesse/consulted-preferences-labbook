"""Lens-free word directions ("probes") on the consulted-bridges harness, and their split.

- :func:`dictionary`: the lens vectors of every vocabulary token at a layer, built exactly as
  the harness builds a word's direction (``ejs.cb.sd.JLens.direction``: ``J_l^T (g * W_U[t])``,
  ``g`` the final norm's gain as the harness reads it), rows scaled to unit length, optionally
  centred first (mean row subtracted).
- :func:`split_batch`: :func:`ejs.split.split` (non-negative orthogonal matching pursuit) on
  many directions at once, on the GPU. Same picks and the same non-negative least-squares
  refit; the refit is solved on the triangular factor of the chosen rows (``A = QR``:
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


def _split_chunk(X: torch.Tensor, V: torch.Tensor, k: int, mask: torch.Tensor) -> list[BatchSplit]:
    """One chunk of :func:`split_batch` (``X`` ``[b, d]`` float64 on ``V``'s device)."""
    b, d = X.shape
    dev = V.device
    A = torch.zeros((b, d, k), dtype=torch.float64, device=dev)
    C = torch.zeros((b, k), dtype=torch.float64, device=dev)
    chosen = torch.full((b, k), -1, dtype=torch.long, device=dev)
    n_atoms = torch.zeros(b, dtype=torch.long, device=dev)
    active = torch.ones(b, dtype=torch.bool, device=dev)
    resid = X.clone()
    for step in range(k):
        ai = torch.nonzero(active)[:, 0]
        if len(ai) == 0:
            break
        corr = resid[ai] @ V.T                                         # [a, n]
        corr = corr.masked_fill(mask[ai], -torch.inf)
        val, best = corr.max(dim=1)
        ok = val > 0
        active[ai[~ok]] = False
        ai, best = ai[ok], best[ok]
        if len(ai) == 0:
            break
        mask[ai, best] = True
        chosen[ai, step] = best
        A[ai, :, step] = V[best]
        n_atoms[ai] = step + 1
        Q, R = torch.linalg.qr(A[ai, :, :step + 1])                    # batched, reduced
        qtx = (Q.transpose(1, 2) @ X[ai][:, :, None])[:, :, 0]
        Rn, qn = R.cpu().numpy(), qtx.cpu().numpy()
        c = np.stack([nnls(Rn[j], qn[j])[0] for j in range(len(ai))])
        C[ai, :step + 1] = torch.from_numpy(c).to(dev)
        resid[ai] = X[ai] - (A[ai, :, :step + 1] @ C[ai, :step + 1, None])[:, :, 0]
    jp = (A @ C[:, :, None])[:, :, 0]
    rem = X - jp
    xx = (X * X).sum(1)
    share = 1.0 - (rem * rem).sum(1) / xx
    out = []
    jp, rem, share = jp.cpu().numpy(), rem.cpu().numpy(), share.cpu().numpy()
    ch, cf, na = chosen.cpu().numpy(), C.cpu().numpy(), n_atoms.cpu().numpy()
    for i in range(b):
        m = int(na[i])
        out.append(BatchSplit(ch[i, :m].astype(np.int64), cf[i, :m], jp[i], rem[i], float(share[i])))
    return out


@torch.no_grad()
def split_batch(X, V: torch.Tensor, k: int, exclude: list | None = None, chunk: int = 256) -> list[BatchSplit]:
    """Non-negative split of each row of ``X`` (``[B, d]``) over the unit rows of ``V``.

    ``exclude``: per row, token ids that may not be picked (``None`` or a list of lists).
    """
    X = torch.as_tensor(np.asarray(X.detach().cpu().numpy() if isinstance(X, torch.Tensor) else X),
                        dtype=torch.float64)
    Vd = V if V.dtype == torch.float64 else V.to(torch.float64)
    dev = Vd.device
    out = []
    for a in range(0, X.shape[0], chunk):
        Xc = X[a:a + chunk].to(dev)
        mask = torch.zeros((Xc.shape[0], Vd.shape[0]), dtype=torch.bool, device=dev)
        if exclude is not None:
            for j, ids in enumerate(exclude[a:a + chunk]):
                if ids:
                    mask[j, torch.as_tensor(list(ids), device=dev)] = True
        out.extend(_split_chunk(Xc, Vd, k, mask))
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


@torch.no_grad()
def dictionary_mean(h, layer: int) -> torch.Tensor:
    """The mean row (before unit scaling) of the dictionary at ``layer``, float64: (mean over the
    vocabulary of ``g * W_U``) ``@ J_l``. Used to centre single rows (:func:`dictionary_rows`)."""
    jl = h.lenses["jlens"]
    W = jl.unembed.weight.detach()
    g = _norm_gain(jl.norm)
    m = (W.float() * g.float()[None] if g is not None else W.float()).to(torch.float64).mean(0)
    if layer in jl.maps:
        m = m @ jl.maps[layer][0].to(m.device, torch.float64)
    return m


@torch.no_grad()
def dictionary_rows(h, layer: int, ids, mean: torch.Tensor | None) -> torch.Tensor:
    """Rows ``ids`` of :func:`dictionary` (centred if ``mean`` is given), float64, without building
    the whole dictionary. Rows are computed in float32 then centred and scaled in float64, as
    :func:`dictionary` does."""
    jl = h.lenses["jlens"]
    W = jl.unembed.weight.detach()
    g = _norm_gain(jl.norm)
    r = W[torch.as_tensor(list(ids), device=W.device)].float()
    if g is not None:
        r = r * g.float().to(r.device)[None]
    if layer in jl.maps:
        r = r @ jl.maps[layer][0].float().to(r.device)
    r = r.to(torch.float64)
    if mean is not None:
        r = r - mean.to(r.device)[None]
    return r / r.norm(dim=1, keepdim=True)
