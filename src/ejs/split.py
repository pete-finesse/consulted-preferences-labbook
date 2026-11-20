"""Split a direction into a J-space part and a remainder.

Orthogonal matching pursuit over the rows of a dictionary ``V``: for ``k``
steps, pick the row most correlated with the current residual, refit all
chosen coefficients, and recompute the residual.

- ``nonneg=True``: only positive correlations are picked and the refit is
  non-negative least squares (the paper's definition, §2.3).
- ``nonneg=False``: signed correlations and ordinary least squares.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from scipy.optimize import nnls


@dataclass
class Split:
    token_ids: np.ndarray   # [k'] chosen rows of V, in the order picked
    coefs: np.ndarray       # [k'] coefficients of the chosen rows
    j_part: np.ndarray      # [d] V[token_ids].T @ coefs
    remainder: np.ndarray   # [d] x - j_part
    share_recon: float      # 1 - |x - j_part|^2 / |x|^2
    share_span: float       # |P x|^2 / |x|^2, P = projection onto span(V[token_ids])


def _as_numpy(a) -> np.ndarray:
    if isinstance(a, torch.Tensor):
        a = a.detach().cpu().numpy()
    return np.asarray(a, dtype=np.float64)


def _refit(A: np.ndarray, x: np.ndarray, nonneg: bool) -> np.ndarray:
    """Least-squares coefficients for ``x ~ A @ c`` (``A`` is [d, m])."""
    if nonneg:
        c, _ = nnls(A, x)
        return c
    c, *_ = np.linalg.lstsq(A, x, rcond=None)
    return c


def span_share(A: np.ndarray, x: np.ndarray) -> float:
    """``|P x|^2 / |x|^2`` with ``P`` the orthogonal projection onto the
    column span of ``A``."""
    if A.shape[1] == 0:
        return 0.0
    Q, R = np.linalg.qr(A)
    # Drop directions that are numerically dependent.
    keep = np.abs(np.diag(R)) > 1e-10 * max(1.0, np.abs(np.diag(R)).max())
    Q = Q[:, keep]
    px = Q.T @ x
    return float(px @ px / (x @ x))


def split(x, V, k: int, nonneg: bool) -> Split:
    """Split ``x`` into a J-space part and a remainder.

    Args:
        x: Direction, shape ``[d]``.
        V: Dictionary, shape ``[n_atoms, d]``, rows of unit length.
        k: Number of pursuit steps (atoms chosen).
        nonneg: Non-negative pursuit if ``True``, signed if ``False``.

    Returns:
        A :class:`Split`. Fewer than ``k`` atoms are returned only if, with
        ``nonneg=True``, no unchosen atom has a positive correlation with the
        residual.
    """
    x = _as_numpy(x)
    # V stays where it is (CPU or GPU); only the chosen rows come to the CPU.
    V_t = V if isinstance(V, torch.Tensor) else torch.as_tensor(V)
    V_t = V_t.detach()
    if V_t.dtype != torch.float64:
        V_t = V_t.to(torch.float64)

    chosen: list[int] = []
    coefs = np.zeros(0)
    residual = x.copy()
    mask = torch.zeros(V_t.shape[0], dtype=torch.bool, device=V_t.device)
    A = np.zeros((x.shape[0], 0))

    for _ in range(k):
        corr = V_t @ torch.from_numpy(residual).to(V_t.device)
        score = corr if nonneg else corr.abs()
        score = score.masked_fill(mask, -torch.inf)
        best = int(torch.argmax(score))
        if nonneg and not float(corr[best]) > 0:
            break
        chosen.append(best)
        mask[best] = True
        A = np.concatenate([A, V_t[best].cpu().numpy()[:, None]], axis=1)
        coefs = _refit(A, x, nonneg)
        residual = x - A @ coefs

    j_part = A @ coefs if chosen else np.zeros_like(x)
    remainder = x - j_part
    xx = float(x @ x)
    return Split(
        token_ids=np.asarray(chosen, dtype=np.int64),
        coefs=coefs,
        j_part=j_part,
        remainder=remainder,
        share_recon=float(1.0 - remainder @ remainder / xx),
        share_span=span_share(A, x),
    )
