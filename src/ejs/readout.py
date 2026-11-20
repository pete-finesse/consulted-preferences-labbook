"""Check the dictionary against the lens read-out that ``jlens`` computes."""

from __future__ import annotations

import torch

from ejs.dictionary import lens_matrix


def readout_correlations(model, lens, layer: int, n: int = 20, seed: int = 0,
                         centre: bool = False, device=None) -> list[float]:
    """For ``n`` random Gaussian vectors ``h``, the correlation across the whole
    vocabulary between the unscaled dictionary scores ``D h`` and the lens
    logits ``jlens`` computes for ``h`` (``unembed(J h)``). A correlation is
    unchanged by a per-``h`` shift and scale, so it measures the match after
    removing both.
    """
    from jlens.hf import HFLensModel

    lm = model if isinstance(model, HFLensModel) else HFLensModel(model, None)
    D = lens_matrix(lm, lens, layer, device).double()
    if centre:
        D = D - D.mean(dim=0, keepdim=True)
    gen = torch.Generator().manual_seed(seed)
    out = []
    for _ in range(n):
        h = torch.randn(D.shape[1], generator=gen, dtype=torch.float64).to(D.device)
        with torch.no_grad():
            logits = lm.unembed(lens.transport(h.float()[None], layer))[0]
        logits = logits.double().to(D.device)[: D.shape[0]]
        score = D @ h
        c = torch.corrcoef(torch.stack([score, logits]))[0, 1]
        out.append(float(c))
    return out
