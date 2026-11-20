"""Swap two words' lens coordinates in the residual stream.

For lens vectors ``v_s`` and ``v_t`` (columns of ``V``), read the coordinates
``c = V^+ h`` and set ``h <- h + V (sigma(c) - c)``, where ``sigma`` exchanges
the two coordinates. The part of ``h`` orthogonal to ``span{v_s, v_t}`` is
unchanged.
"""

from __future__ import annotations

from contextlib import contextmanager

import torch

from ejs.dictionary import _norm_and_head, norm_gain


def swap_edit(h: torch.Tensor, V: torch.Tensor, P: torch.Tensor | None = None) -> torch.Tensor:
    """Apply the swap to ``h`` (``[..., d]``). ``V`` is ``[2, d]``, one row per
    word. ``P`` is ``pinv(V^T)`` (``[2, d]``), computed if not given."""
    if P is None:
        P = torch.linalg.pinv(V.T)
    dt = torch.promote_types(h.dtype, torch.float32)
    hf, V, P = h.to(dt), V.to(dt), P.to(dt)
    c = hf @ P.T                                   # [..., 2]
    return (hf + (c.flip(-1) - c) @ V).to(h.dtype)


def _swap_from(x: torch.Tensor, V, P, start: int) -> torch.Tensor:
    """Swap at positions ``start:`` of ``x`` (``[batch, seq, d]``)."""
    V, P = V.to(x.device), P.to(x.device)
    if start == 0:
        return swap_edit(x, V, P)
    out = x.clone()
    out[:, start:] = swap_edit(x[:, start:], V, P)
    return out


@contextmanager
def swapping(blocks, vectors: dict[int, torch.Tensor], start: int = 0):
    """While active, every forward pass applies the swap at every position
    from ``start`` on (default: every position) of the output of each block
    ``l`` in ``vectors`` (``{l: [2, d] rows}``)."""
    handles = []
    mats = {l: (V.float(), torch.linalg.pinv(V.float().T)) for l, V in vectors.items()}

    def make_hook(layer):
        V, P = mats[layer]

        def hook(module, inputs, output):
            if torch.is_tensor(output):
                return _swap_from(output, V, P, start)
            return (_swap_from(output[0], V, P, start),) + tuple(output[1:])
        return hook

    try:
        for layer in mats:
            handles.append(blocks[layer].register_forward_hook(make_hook(layer)))
        yield
    finally:
        for h in handles:
            h.remove()


@torch.no_grad()
def token_vectors(model, lens, layers, ids: list[int], device=None,
                  unit: bool = True) -> dict[int, torch.Tensor]:
    """Lens vectors ``J_l^T (g * W_U[t])`` of tokens ``ids`` at each layer
    (``lens=None``: the plain read-out ``g * W_U[t]``). ``{l: [len(ids), d]}``,
    float32, rows scaled to unit length if ``unit``."""
    norm, lm_head = _norm_and_head(model)
    W = lm_head.weight
    device = W.device if device is None else device
    idx = torch.tensor(ids, device=W.device)
    U = W[idx].to(device).float() * norm_gain(norm).to(device)
    out = {}
    for layer in layers:
        V = U if lens is None else U @ lens.jacobians[layer].to(device).float()
        out[layer] = V / V.norm(dim=1, keepdim=True) if unit else V
    return out
