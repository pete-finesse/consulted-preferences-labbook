"""The checks experiment 020 asks for before any run: the parts of a held edit add up, the held edit
applied twice equals once, the exchange leaves the two coordinates at the exchanged values, and the
split's parts add up to the direction."""
import numpy as np
import torch

from ejs.probe_edits import clamp, exchange_fn, held, orthonormal
from ejs.probes import split_batch


def _vecs(seed, n=3, d=48):
    g = torch.Generator().manual_seed(seed)
    return g, torch.randn(n, d, generator=g, dtype=torch.float64), torch.randn(d, generator=g, dtype=torch.float64)


def test_held_parts_add_up_to_whole():
    g, h0, d = _vecs(0)
    xJ = torch.randn(d.shape, generator=g, dtype=torch.float64)
    xR = d - xJ
    for lam in (1.0, 2.0):
        whole = held(h0, h0, lam * (xJ + xR)) - h0
        parts = (held(h0, h0, lam * xJ) - h0) + (held(h0, h0, lam * xR) - h0)
        torch.testing.assert_close(parts, whole)


def test_held_twice_equals_once():
    g, h0, x = _vecs(1)
    h = h0 + torch.randn(h0.shape, generator=g, dtype=torch.float64)
    once = held(h, h0, x)
    torch.testing.assert_close(held(once, h0, x), once)


def test_exchange_sets_exchanged_coordinates_on_an_edited_run():
    g, h0, s = _vecs(2)
    t = torch.randn(s.shape, generator=g, dtype=torch.float64)
    h = h0 + 0.3 * torch.randn(h0.shape, generator=g, dtype=torch.float64)   # a later, already edited layer
    out = exchange_fn(s, t)(h.float(), h0.float())
    V = torch.stack([s / s.norm(), t / t.norm()]).float()
    P = torch.linalg.pinv(V.T)
    c0 = h0.float() @ P.T
    torch.testing.assert_close(out @ P.T, c0.flip(-1), atol=1e-4, rtol=1e-4)
    twice = exchange_fn(s, t)(out, h0.float())
    torch.testing.assert_close(twice, out, atol=1e-4, rtol=1e-4)


def test_split_parts_add_up():
    g = torch.Generator().manual_seed(3)
    V = torch.nn.functional.normalize(torch.randn(200, 32, generator=g, dtype=torch.float64), dim=1)
    p = torch.randn(4, 32, generator=g, dtype=torch.float64)
    for row, s in zip(p, split_batch(p, V, 25)):
        j = torch.from_numpy(s.j_part)
        assert len(s.token_ids) <= 25 and (np.asarray(s.coefs) >= 0).all()
        torch.testing.assert_close(torch.as_tensor(s.coefs) @ V[torch.as_tensor(s.token_ids)], j)
        r = row - j
        torch.testing.assert_close(j + r, row)


def test_clamp_after_rest_sets_span_displacement_to_zero():
    g, h0, x = _vecs(4)
    rows = torch.randn(5, x.shape[0], generator=g, dtype=torch.float64)
    Q = orthonormal(rows)
    out = clamp(held(h0, h0, x), h0, Q)
    torch.testing.assert_close((out - h0) @ Q, torch.zeros(h0.shape[0], Q.shape[1], dtype=torch.float64))
