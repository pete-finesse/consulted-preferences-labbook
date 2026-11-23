"""Statistics for the behavioural preference tests: choice scores, stability,
a Bradley-Terry value scale, the price of a costly choice and bootstrap intervals.
No model code here."""

from __future__ import annotations

import math

import numpy as np


def choice_score(logp_first: float, logp_second: float) -> float:
    """P(first) / (P(first) + P(second)) from the two labels' log-probabilities
    (or logits: only the difference matters)."""
    d = logp_first - logp_second
    if d >= 0:
        return 1.0 / (1.0 + math.exp(-d))
    e = math.exp(d)
    return e / (1.0 + e)


def stability(winners: list, min_wins: int):
    """``winners`` is the family chosen in each variant. Returns
    (most frequent family, its count, stable?)."""
    counts: dict = {}
    for w in winners:
        counts[w] = counts.get(w, 0) + 1
    best = max(sorted(counts), key=lambda k: counts[k])
    return best, counts[best], counts[best] >= min_wins


def bradley_terry(n_items: int, comparisons: list[tuple[int, int]], l2: float = 1e-3,
                  iters: int = 200) -> np.ndarray:
    """Values v (mean 0) maximising sum log sigmoid(v_winner - v_loser) - l2 |v|^2,
    by Newton's method. ``comparisons`` are (winner, loser) index pairs."""
    v = np.zeros(n_items)
    W = np.array([c[0] for c in comparisons], dtype=int)
    L = np.array([c[1] for c in comparisons], dtype=int)
    for _ in range(iters):
        p = 1.0 / (1.0 + np.exp(-(v[W] - v[L])))          # P(observed winner)
        g = np.zeros(n_items)
        np.add.at(g, W, 1 - p)
        np.add.at(g, L, -(1 - p))
        g -= 2 * l2 * v
        H = np.zeros((n_items, n_items))
        w = p * (1 - p)
        np.add.at(H, (W, W), -w)
        np.add.at(H, (L, L), -w)
        np.add.at(H, (W, L), w)
        np.add.at(H, (L, W), w)
        H -= 2 * l2 * np.eye(n_items)
        step = np.linalg.solve(H, -g)
        v = v + step
        if np.max(np.abs(step)) < 1e-10:
            break
    return v - v.mean()


def bt_accuracy(values: np.ndarray, comparisons: list[tuple[int, int]]) -> float:
    """Share of comparisons won by the item with the higher value (ties count half)."""
    hits = 0.0
    for w, l in comparisons:
        hits += 1.0 if values[w] > values[l] else 0.5 if values[w] == values[l] else 0.0
    return hits / len(comparisons)


def price(costs: list[int], scores: list[float]) -> int:
    """Highest cost c with score > 0.5 at c and at every lower cost; -1 if the score
    is not above 0.5 at the lowest cost. ``costs`` ascending, ``scores`` aligned."""
    best = -1
    for c, s in zip(costs, scores):
        if s > 0.5:
            best = c
        else:
            break
    return best


def price_level(costs: list[int], p: int) -> int:
    """Index of price ``p`` among ``costs`` (-1 for no price)."""
    return -1 if p < 0 else costs.index(p)


def bootstrap_ci(values, n_boot: int = 10000, seed: int = 0, level: float = 0.95):
    """Mean and percentile interval of the mean, resampling ``values``."""
    x = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    means = x[rng.integers(0, len(x), size=(n_boot, len(x)))].mean(axis=1)
    a = (1 - level) / 2
    return float(x.mean()), float(np.quantile(means, a)), float(np.quantile(means, 1 - a))


def spearman(a, b) -> float | None:
    """Spearman rank correlation (average ranks for ties); None if undefined."""
    from scipy.stats import spearmanr

    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or np.all(a == a[0]) or np.all(b == b[0]):
        return None
    return float(spearmanr(a, b).statistic)
