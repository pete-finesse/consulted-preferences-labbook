"""The J-lens dictionary: one vector per vocabulary token."""

from __future__ import annotations

import numpy as np
import torch


def _norm_and_head(model):
    """The final norm and the unembedding of an HF causal LM or an
    ``HFLensModel`` wrapping one."""
    from jlens.hf import HFLensModel, _find_layout, _resolve_attr_path

    if isinstance(model, HFLensModel):
        return model._final_norm, model._lm_head
    layout = _find_layout(model)
    norm = getattr(_resolve_attr_path(model, layout.path), layout.norm)
    return norm, getattr(model, layout.lm_head)


def norm_gain(norm, gain: str = "applied") -> torch.Tensor:
    """The per-channel gain ``g`` of the final norm, float32.

    ``gain="weight"``: the norm's ``weight`` parameter as stored.
    ``gain="applied"``: the gain the norm actually multiplies by. For a norm
    with a bias (LayerNorm) this is ``weight``. For a norm without one
    (RMSNorm) it is read off by passing a constant vector through the norm, so
    variants that scale by ``1 + weight`` (Gemma) are handled; the result is
    exact up to one overall constant, which unit-length rows do not see.
    """
    w = norm.weight.detach()
    if gain == "weight" or getattr(norm, "bias", None) is not None:
        return w.float()
    if gain != "applied":
        raise ValueError(f"unknown gain {gain!r}")
    with torch.no_grad():
        ones = torch.ones(w.shape[0], dtype=torch.float32, device=w.device)
        return norm(ones[None])[0].float()


def lens_matrix(model, lens, layer: int, device=None,
                gain: str = "applied") -> torch.Tensor:
    """Unscaled lens vectors: row ``t`` is ``J_layer^T (g * W_U[t])``, with
    ``g`` the gain of the final norm (see :func:`norm_gain`). Float32,
    ``[vocab_size, d_model]``.

    With ``lens=None`` the lens matrix is replaced by the identity (the plain
    read-out): row ``t`` is ``g * W_U[t]`` and ``layer`` is ignored."""
    norm, lm_head = _norm_and_head(model)
    with torch.no_grad():
        W_U = lm_head.weight.detach()
        device = W_U.device if device is None else device
        W_U = W_U.to(device).float()                        # [vocab, d]
        g = norm_gain(norm, gain).to(device)                # [d]
        if lens is None:
            return W_U * g                                  # row t: g * W_U[t]
        J = lens.jacobians[layer].to(device).float()        # [d, d]
        return (W_U * g) @ J                                # row t: J^T (g * W_U[t])


def lens_vectors(model, lens, layer: int, centre: bool = False,
                 device=None, gain: str = "applied") -> torch.Tensor:
    """Return the J-lens vector of every vocabulary token at ``layer``.

    ``v_t = J_layer^T (g * W_U[t])``, where ``g`` is the gain of the model's
    final norm and ``W_U`` its unembedding. With ``centre=True`` the mean row
    over the vocabulary is subtracted first. Rows are then scaled to unit
    length. No token is filtered out.

    Args:
        model: A HuggingFace causal LM (any layout ``jlens.hf`` knows) or a
            ``jlens.hf.HFLensModel`` wrapping one.
        lens: A ``jlens.lens.JacobianLens``, or ``None`` for the plain read-out
            (the lens matrix replaced by the identity).
        layer: Source layer of the lens.
        centre: Subtract the mean row before scaling.
        device: Where to compute (defaults to the unembedding's device).
        gain: How to read the final norm's gain (see :func:`norm_gain`).

    Returns:
        Float32 tensor of shape ``[vocab_size, d_model]``.
    """
    V = lens_matrix(model, lens, layer, device, gain)
    if centre:
        V = V - V.mean(dim=0, keepdim=True)
    return V / V.norm(dim=1, keepdim=True)


def shared_direction(V, n_pairs: int = 4000, seed: int = 0) -> dict:
    """How much the rows of ``V`` share one direction.

    Returns ``pair_cos``: the mean cosine between ``n_pairs`` random pairs of
    distinct rows, and ``mean_row_cos``: the mean cosine of a row with the
    mean row (over all rows).
    """
    V = torch.as_tensor(V)
    V = V.to(torch.float64)
    Vn = V / V.norm(dim=1, keepdim=True)
    rng = np.random.default_rng(seed)
    n = V.shape[0]
    a = rng.integers(0, n, size=n_pairs)
    b = (a + rng.integers(1, n, size=n_pairs)) % n           # b != a
    a_t, b_t = torch.as_tensor(a, device=V.device), torch.as_tensor(b, device=V.device)
    pair_cos = (Vn[a_t] * Vn[b_t]).sum(dim=1)
    mu = Vn.mean(dim=0)
    mean_row_cos = (Vn @ (mu / mu.norm()))
    return {"pair_cos": float(pair_cos.mean()), "mean_row_cos": float(mean_row_cos.mean())}
