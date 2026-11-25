"""Reading checks of mean-difference directions (no edit of the model).

A direction for word w is a fixed linear combination of pool residuals x_i:

    A_w = sum_i C[w, i] x_i

with C built by ``weights``: for each group (a follow-up, or a wording), the mean over the prompts
labelled w in that group, minus the mean over the kind's words of those means; then the mean over the
groups. This is experiment 015's probe recipe (``build_probes`` in its run_analysis.py).

Because the directions are linear in the pool, their cosines with a query q can be computed from dot
products alone: q . A_w = C[w] . G_q and |A_w|^2 = C[w] K C[w]^T, with G_q = (x_i . q) and
K = (x_i . x_j). This makes relabelled (shuffled) directions cheap.
"""
from __future__ import annotations

import numpy as np
import torch


def weights(labels, groups, n_words: int, keep=None, dtype=torch.float64, device="cpu") -> torch.Tensor:
    """``C`` [n_words, N]. ``labels``: word index (0 .. n_words - 1) of each pool item; ``groups``: group
    index of each item; ``keep``: bool per item (items not kept get weight 0). Every word needs at
    least one kept item in every group."""
    lab = torch.as_tensor(np.asarray(labels), device=device)
    grp = torch.as_tensor(np.asarray(groups), device=device)
    keep = torch.ones(len(lab), dtype=torch.bool, device=device) if keep is None else \
        torch.as_tensor(np.asarray(keep), dtype=torch.bool, device=device)
    gs = torch.unique(grp)
    words = torch.arange(n_words, device=device)
    C = torch.zeros((n_words, len(lab)), dtype=dtype, device=device)
    for g in gs:
        onehot = ((lab[None, :] == words[:, None]) & (grp == g)[None, :] & keep[None, :]).to(dtype)
        n = onehot.sum(1, keepdim=True)
        if bool((n == 0).any()):
            raise ValueError(f"a word has no kept item in group {int(g)}")
        M = onehot / n
        C += M - M.mean(0, keepdim=True)
    return C / len(gs)


def kind_mean_weights(labels, groups, n_words: int, keep=None, dtype=torch.float64, device="cpu") -> torch.Tensor:
    """``c`` [N]: the kind mean that ``weights`` subtracts (mean over groups of the mean over words of
    the word means)."""
    lab = torch.as_tensor(np.asarray(labels), device=device)
    grp = torch.as_tensor(np.asarray(groups), device=device)
    keep = torch.ones(len(lab), dtype=torch.bool, device=device) if keep is None else \
        torch.as_tensor(np.asarray(keep), dtype=torch.bool, device=device)
    gs = torch.unique(grp)
    words = torch.arange(n_words, device=device)
    c = torch.zeros(len(lab), dtype=dtype, device=device)
    for g in gs:
        onehot = ((lab[None, :] == words[:, None]) & (grp == g)[None, :] & keep[None, :]).to(dtype)
        c += (onehot / onehot.sum(1, keepdim=True)).mean(0)
    return c / len(gs)


def gram(X: torch.Tensor) -> torch.Tensor:
    """X [N, L, d] -> K [L, N, N] (float64)."""
    Xd = X.to(torch.float64).transpose(0, 1)          # [L, N, d]
    return Xd @ Xd.transpose(1, 2)


def dots(X: torch.Tensor, Q: torch.Tensor) -> torch.Tensor:
    """X [N, L, d], Q [n, L, d] -> G [n, N, L] (float64): x_i . q at each layer."""
    return torch.einsum("nld,qld->qnl", X.to(torch.float64), Q.to(torch.float64))


def scores(C: torch.Tensor, G: torch.Tensor, K: torch.Tensor, offset: torch.Tensor | None = None) -> torch.Tensor:
    """Cosine up to the query's norm: (q - o) . A_w / |A_w| for each query, word and layer.

    C [W, N]; G [n, N, L] (query dots with the pool); K [L, N, N]; ``offset`` (optional) [N]: a pool
    combination o = sum_i offset_i x_i subtracted from every query. Returns [n, W, L]."""
    num = torch.einsum("wn,qnl->qwl", C, G)
    CK = torch.einsum("wn,lnm->lwm", C, K)                       # [L, W, N]
    if offset is not None:
        num = num - torch.einsum("lwm,m->wl", CK, offset)[None]
    norm2 = (CK * C[None]).sum(-1).T                             # [W, L]
    return num / norm2.clamp_min(1e-300).sqrt()[None]


def rank_of(s: torch.Tensor, target: int) -> torch.Tensor:
    """s [W, L] -> rank (1 = highest) of row ``target`` at each layer, [L]."""
    return 1 + (s > s[target][None]).sum(0)


def permute_within(labels, strata, rng) -> np.ndarray:
    """Labels permuted within each stratum (each label keeps its count in the stratum); 015's shuffle."""
    labels = np.asarray(labels)
    strata = np.asarray(strata)
    out = labels.copy()
    for s in np.unique(strata):
        idx = np.flatnonzero(strata == s)
        out[idx] = labels[idx[rng.permutation(len(idx))]]
    return out


def directions(C: torch.Tensor, X: torch.Tensor) -> torch.Tensor:
    """C [W, N], X [N, L, d] -> [W, L, d] (float64)."""
    return torch.einsum("wn,nld->wld", C, X.to(torch.float64))
