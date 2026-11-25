import numpy as np
import torch

from ejs.probes import split_batch
from ejs.split import split


def _dict(n=400, d=48, seed=0):
    g = torch.Generator().manual_seed(seed)
    V = torch.randn(n, d, generator=g, dtype=torch.float64)
    return V / V.norm(dim=1, keepdim=True)


def test_split_batch_matches_split():
    V = _dict()
    rng = np.random.default_rng(1)
    X = rng.standard_normal((6, V.shape[1]))
    X[0] = 0.7 * V[3].numpy() + 1.2 * V[17].numpy()      # planted
    out = split_batch(X, V, k=12)
    for x, b in zip(X[1:], out[1:]):      # generic rows: identical picks and coefficients
        s = split(x, V, 12, nonneg=True)
        assert list(b.token_ids) == list(s.token_ids)
        np.testing.assert_allclose(b.coefs, s.coefs, atol=1e-8)
        np.testing.assert_allclose(b.j_part + b.remainder, x, atol=1e-10)
        assert abs(b.share_recon - s.share_recon) < 1e-9
    # planted row: the two planted rows first, then (residual ~ 0) the fit is exact
    assert set(out[0].token_ids[:2]) == {3, 17}
    np.testing.assert_allclose(out[0].j_part, X[0], atol=1e-8)


def test_split_batch_exclude():
    V = _dict()
    x = 1.0 * V[5].numpy() + 0.5 * V[9].numpy()
    b = split_batch(x[None], V, k=5, exclude=[[5]])[0]
    assert 5 not in b.token_ids
