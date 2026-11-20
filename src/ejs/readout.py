"""Check the dictionary against the lens read-out that ``jlens`` computes."""

from __future__ import annotations

import torch

from ejs.dictionary import lens_matrix


def norm_bias_offset(lm, device) -> torch.Tensor | None:
    """``W_U b`` for a final norm with a bias ``b``; ``None`` if it has none."""
    bias = getattr(lm._final_norm, "bias", None)
    if bias is None:
        return None
    with torch.no_grad():
        W_U = lm._lm_head.weight.detach().to(device).double()
        return W_U @ bias.detach().to(device).double()


def readout_correlations(model, lens, layer: int, n: int = 20, seed: int = 0,
                         centre: bool = False, device=None,
                         gain: str = "applied") -> list[float]:
    """For ``n`` random Gaussian vectors ``h``, the correlation across the whole
    vocabulary between the unscaled dictionary scores ``D h`` and the lens
    logits ``jlens`` computes for ``h`` (``unembed(J h)``). A correlation is
    unchanged by a per-``h`` shift and scale, so it measures the match after
    removing both.

    Where the final norm has a bias ``b`` (GPT-2's LayerNorm), every token gets
    a fixed logit offset ``W_U b`` that does not depend on ``h`` and that no
    dictionary vector can carry. It is subtracted from the lens logits before
    comparing.
    """
    from jlens.hf import HFLensModel

    lm = model if isinstance(model, HFLensModel) else HFLensModel(model, None)
    D = lens_matrix(lm, lens, layer, device, gain).double()
    offset = norm_bias_offset(lm, D.device)
    if centre:
        D = D - D.mean(dim=0, keepdim=True)
    gen = torch.Generator().manual_seed(seed)
    out = []
    for _ in range(n):
        h = torch.randn(D.shape[1], generator=gen, dtype=torch.float64)
        with torch.no_grad():
            logits = lm.unembed(lens.transport(h.float()[None], layer))[0]
        h = h.to(D.device)
        logits = logits.double().to(D.device)[: D.shape[0]]
        if offset is not None:
            logits = logits - offset
        score = D @ h
        c = torch.corrcoef(torch.stack([score, logits]))[0, 1]
        out.append(float(c))
    return out
