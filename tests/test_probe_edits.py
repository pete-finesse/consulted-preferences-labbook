import torch

from ejs.probe_edits import clamp, exchange_fn, held, orthonormal, project_off_rows


def _setup(seed=0, n=5, d=32):
    g = torch.Generator().manual_seed(seed)
    h0 = torch.randn(n, d, generator=g, dtype=torch.float64)
    a = torch.randn(d, generator=g, dtype=torch.float64)
    b = torch.randn(d, generator=g, dtype=torch.float64)
    return g, h0, a, b


def test_parts_add_up_at_first_layer():
    _, h0, a, b = _setup()
    d1 = held(h0, h0, a + b) - h0
    d2 = held(h0, h0, a) - h0
    d3 = held(h0, h0, b) - h0
    torch.testing.assert_close(d2 + d3, d1)


def test_idempotent_and_displacement():
    g, h0, a, _ = _setup(1)
    h = h0 + torch.randn(h0.shape, generator=g, dtype=torch.float64)   # an already edited run
    once = held(h, h0, a)
    twice = held(once, h0, a)
    torch.testing.assert_close(once, twice)
    u = a / a.norm()
    torch.testing.assert_close((once - h0) @ u, torch.full((h0.shape[0],), float(a.norm()), dtype=torch.float64))
    # the part of the displacement orthogonal to x is unchanged
    P = torch.eye(a.shape[0], dtype=torch.float64) - torch.outer(u, u)
    torch.testing.assert_close((once - h0) @ P, (h - h0) @ P)


def test_clamp_sets_span_to_clean():
    g, h0, a, b = _setup(2)
    h = h0 + torch.randn(h0.shape, generator=g, dtype=torch.float64)
    Q = orthonormal(torch.stack([a, b, a + b]))       # dependent row dropped
    assert Q.shape[1] == 2
    c = clamp(h, h0, Q)
    torch.testing.assert_close(c @ Q, h0 @ Q)
    P = torch.eye(a.shape[0], dtype=torch.float64) - Q @ Q.T
    torch.testing.assert_close(c @ P, h @ P)


def test_answer_removed_edit_is_orthogonal():
    g, h0, a, b = _setup(3)
    h = h0 + 0.1 * torch.randn(h0.shape, generator=g, dtype=torch.float64)
    new = held(h, h0, a + b)
    Q = orthonormal(torch.stack([b, torch.randn(a.shape[0], generator=g, dtype=torch.float64)]))
    out = project_off_rows(new, h, Q)
    torch.testing.assert_close((out - h) @ Q, torch.zeros(h.shape[0], Q.shape[1], dtype=torch.float64))


def test_exchange_sets_clean_coordinates_exchanged():
    _, h0, a, b = _setup(4)
    fn = exchange_fn(a, b)
    out = fn(h0.float(), h0.float())
    V = torch.stack([a / a.norm(), b / b.norm()]).float()
    P = torch.linalg.pinv(V.T)
    c0 = h0.float() @ P.T
    torch.testing.assert_close(out @ P.T, c0.flip(-1), atol=1e-4, rtol=1e-4)


def test_rescaled_and_random_part():
    from ejs.probe_edits import random_part, rescaled
    _, h0, a, b = _setup(5)
    assert torch.isclose(rescaled(a, b).norm(), b.norm())
    V = torch.nn.functional.normalize(torch.randn(50, a.shape[0], dtype=torch.float64), dim=1)
    g = torch.Generator().manual_seed(0)
    p, ids = random_part(V, [1.0, 2.0, 0.5], [0, 1, 2], g)
    assert len(set(ids)) == 3 and not set(ids) & {0, 1, 2}
    torch.testing.assert_close(p, 1.0 * V[ids[0]] + 2.0 * V[ids[1]] + 0.5 * V[ids[2]])


def test_held_off_and_clamp_fns():
    from ejs.probe_edits import clamp_fn, held_off_fn
    g, h0, a, b = _setup(6)
    h = h0 + 0.1 * torch.randn(h0.shape, generator=g, dtype=torch.float64)
    Q = orthonormal(torch.stack([b]))
    out = held_off_fn(a, Q)(h, h0)
    torch.testing.assert_close((out - h) @ Q, torch.zeros(h.shape[0], 1, dtype=torch.float64))
    c = clamp_fn(Q)(out, h0)
    torch.testing.assert_close(c @ Q, h0 @ Q)
