"""Inputs with a known answer for the split, and the measurements on them."""

from __future__ import annotations

import numpy as np

from ejs.split import split


def planted(V: np.ndarray, rng: np.random.Generator, n_atoms: int = 16,
            w_low: float = 0.5, w_high: float = 1.5):
    """A sum of ``n_atoms`` distinct random rows of ``V`` with weights drawn
    uniformly from ``[w_low, w_high]``. Returns ``(x, token_ids, weights)``."""
    ids = rng.choice(V.shape[0], size=n_atoms, replace=False)
    w = rng.uniform(w_low, w_high, size=n_atoms)
    return w @ V[ids], ids, w


def add_equal_noise(x: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """``x`` plus isotropic Gaussian noise rescaled to the same norm as ``x``."""
    noise = rng.standard_normal(x.shape[0])
    noise *= np.linalg.norm(x) / np.linalg.norm(noise)
    return x + noise


def gaussian(d: int, rng: np.random.Generator) -> np.ndarray:
    return rng.standard_normal(d)


def _measure(x, V, k, nonneg):
    s = split(x, V, k, nonneg)
    return s, {
        "share_recon": s.share_recon,
        "share_span": s.share_span,
        "n_chosen": len(s.token_ids),
        # check 1 quantities
        "sum_error": float(np.max(np.abs(s.j_part + s.remainder - x))),
        "min_coef": float(s.coefs.min()) if len(s.coefs) else 0.0,
        "span_minus_recon": s.share_span - s.share_recon,
    }


def _stack(rows):
    return {key: np.array([r[key] for r in rows]) for key in rows[0]}


def run_planted(V, k, nonneg, n_draws, seed, noise_seed=None,
                n_atoms=16, w_low=0.5, w_high=1.5):
    """Split ``n_draws`` planted directions. With ``noise_seed`` set, each
    planted direction gets equal-energy Gaussian noise from a separate
    generator, so the planted parts are the same draws as without noise.
    Returns per-draw measurements as arrays, including ``recovered``: how many
    of the planted tokens were chosen."""
    rng = np.random.default_rng(seed)
    noise_rng = None if noise_seed is None else np.random.default_rng(noise_seed)
    rows = []
    for _ in range(n_draws):
        x, ids, _ = planted(V, rng, n_atoms, w_low, w_high)
        if noise_rng is not None:
            x = add_equal_noise(x, noise_rng)
        s, row = _measure(x, V, k, nonneg)
        row["recovered"] = len(set(ids.tolist()) & set(s.token_ids.tolist()))
        rows.append(row)
    return _stack(rows)


def run_chance(V, k, nonneg, n_draws, seed):
    """Split ``n_draws`` isotropic Gaussian directions."""
    rng = np.random.default_rng(seed)
    rows = [_measure(gaussian(V.shape[1], rng), V, k, nonneg)[1]
            for _ in range(n_draws)]
    return _stack(rows)
