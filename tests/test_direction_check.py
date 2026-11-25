"""Checks of ejs.direction_check against explicit computation and 015's probe recipe."""
import importlib.util
import pathlib

import numpy as np
import torch

from ejs.direction_check import (dots, gram, kind_mean_weights, permute_within, rank_of, scores, weights,
                                 directions)

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _pool(seed=0, n_words=4, per=(3, 4), L=3, d=8):
    g = torch.Generator().manual_seed(seed)
    labels, groups = [], []
    for w in range(n_words):
        for f, n in enumerate(per):
            labels += [w] * (n + w % 2)
            groups += [f] * (n + w % 2)
    X = torch.randn(len(labels), L, d, generator=g, dtype=torch.float64) + 3.0
    return X, np.array(labels), np.array(groups)


def _build_probes_015():
    spec = importlib.util.spec_from_file_location(
        "ra015", ROOT / "experiments/015_split_scorecard_bridges/run_analysis.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.build_probes


def test_weights_match_015_recipe():
    X, lab, grp = _pool()
    words = ["a", "b", "c", "d"]
    meta = [{"word": words[w], "followup": f"f{f}"} for w, f in zip(lab, grp)]
    P = _build_probes_015()(X, meta, words, {"k": words})
    A = directions(weights(lab, grp, 4), X)
    for i, w in enumerate(words):
        assert torch.allclose(A[i], P[w], atol=1e-10)


def test_weights_keep_drops_items():
    X, lab, grp = _pool()
    keep = np.ones(len(lab), bool)
    keep[[0, 5]] = False
    A = directions(weights(lab, grp, 4, keep), X)
    X2, lab2, grp2 = X[torch.as_tensor(keep)], lab[keep], grp[keep]
    assert torch.allclose(A, directions(weights(lab2, grp2, 4), X2), atol=1e-10)


def test_scores_equal_cosines_up_to_query_norm():
    X, lab, grp = _pool(1)
    Q = torch.randn(2, X.shape[1], X.shape[2], dtype=torch.float64)
    C = weights(lab, grp, 4)
    A = directions(C, X)
    s = scores(C, dots(X, Q), gram(X))
    cos = torch.nn.functional.cosine_similarity(Q[:, None], A[None], dim=-1)       # [n, W, L]
    assert torch.allclose(s / Q.norm(dim=-1)[:, None], cos, atol=1e-10)
    c = kind_mean_weights(lab, grp, 4)
    m = torch.einsum("n,nld->ld", c, X)
    s2 = scores(C, dots(X, Q), gram(X), offset=c)
    cos2 = torch.nn.functional.cosine_similarity((Q - m)[:, None], A[None], dim=-1)
    assert torch.allclose(s2 / (Q - m).norm(dim=-1)[:, None], cos2, atol=1e-10)


def test_kind_mean_weights_is_what_weights_subtracts():
    X, lab, grp = _pool(2)
    c = kind_mean_weights(lab, grp, 4)
    m = torch.einsum("n,nld->ld", c, X)
    A = directions(weights(lab, grp, 4), X)
    # each direction is (mean over groups of the word's group means) - m
    for w in range(4):
        means = [X[(lab == w) & (grp == f)].mean(0) for f in (0, 1)]
        assert torch.allclose(A[w], torch.stack(means).mean(0) - m, atol=1e-10)


def test_rank_and_permute():
    s = torch.tensor([[0.1, 0.9], [0.5, 0.2], [0.3, 0.3]])
    assert rank_of(s, 0).tolist() == [3, 1]
    rng = np.random.default_rng(0)
    lab = np.array([0, 0, 1, 2, 2, 2, 0, 1])
    st = np.array([0, 0, 0, 0, 1, 1, 1, 1])
    out = permute_within(lab, st, rng)
    for s_ in (0, 1):
        assert sorted(out[st == s_]) == sorted(lab[st == s_])
