"""The J-lens dictionary: one unit vector per vocabulary token."""

from __future__ import annotations

import torch


def lens_vectors(model, lens, layer: int) -> torch.Tensor:
    """Return the J-lens vector of every vocabulary token at ``layer``.

    ``v_t = J_layer^T (g * W_U[t])``, where ``g`` is the weight of the model's
    final norm and ``W_U`` its unembedding. Rows are scaled to unit length.
    No token is filtered out.

    Args:
        model: A HuggingFace causal LM (any layout ``jlens.hf`` knows) or a
            ``jlens.hf.HFLensModel`` wrapping one.
        lens: A ``jlens.lens.JacobianLens``.
        layer: Source layer of the lens.

    Returns:
        Float32 tensor of shape ``[vocab_size, d_model]``.
    """
    from jlens.hf import HFLensModel, _find_layout, _resolve_attr_path

    if isinstance(model, HFLensModel):
        norm, lm_head = model._final_norm, model._lm_head
    else:
        layout = _find_layout(model)
        norm = getattr(_resolve_attr_path(model, layout.path), layout.norm)
        lm_head = getattr(model, layout.lm_head)

    with torch.no_grad():
        W_U = lm_head.weight.detach().float()          # [vocab, d]
        g = norm.weight.detach().float()               # [d]
        J = lens.jacobians[layer].float()              # [d, d]
        # Row t is (g * W_U[t]) @ J, i.e. J^T (g * W_U[t]).
        V = (W_U * g) @ J
        V = V / V.norm(dim=1, keepdim=True)
    return V
