import torch

from ejs.bridge_swap import orthonormal_basis, record, unit_rows
from ejs.bridge_swap_clean import (NormStats, SwapEdit, apply_swap, clean_exchange_delta,
                                   coords, move_delta, old_exchange_delta, swapping_clean)


def _setup(seed=0, d=32, n=5):
    g = torch.Generator().manual_seed(seed)
    V = unit_rows(torch.randn(2, d, generator=g, dtype=torch.float64))
    h0 = torch.randn(n, d, generator=g, dtype=torch.float64)
    return g, V, h0


def test_clean_exchange_twice_equals_once():
    g, V, h0 = _setup()
    c0 = coords(h0, V)
    h = h0 + 0.3 * torch.randn(h0.shape, generator=g, dtype=torch.float64)   # already drifted
    e = SwapEdit(mode="clean", V=V, c0=c0)
    once = apply_swap(h, e)
    torch.testing.assert_close(apply_swap(once, e), once)


def test_clean_exchange_sets_the_exchanged_clean_coordinates():
    g, V, h0 = _setup(1)
    c0 = coords(h0, V)
    h = h0 + torch.randn(h0.shape, generator=g, dtype=torch.float64)
    out = h + clean_exchange_delta(h, V, c0)
    torch.testing.assert_close(coords(out, V), c0.flip(-1))
    # the part orthogonal to span(V) is untouched
    Q = orthonormal_basis(V)
    torch.testing.assert_close(out - (out @ Q) @ Q.T, h - (h @ Q) @ Q.T)


def test_old_exchange_twice_is_the_identity():
    g, V, h0 = _setup(2)
    e = SwapEdit(mode="old", V=V)
    torch.testing.assert_close(apply_swap(apply_swap(h0, e), e), h0)
    torch.testing.assert_close(old_exchange_delta(h0, V),
                               (coords(h0, V).flip(-1) - coords(h0, V)) @ V)


def test_move_puts_the_component_on_the_target():
    g = torch.Generator().manual_seed(3)
    a, b = unit_rows(torch.randn(2, 16, generator=g, dtype=torch.float64))
    h = torch.randn(4, 16, generator=g, dtype=torch.float64)
    out = h + move_delta(h, a, b)
    torch.testing.assert_close(out, h - (h @ a)[:, None] * a + (h @ a)[:, None] * b)


def test_rescale_and_plane_removal_in_clean_mode():
    g, V, h0 = _setup(4, d=40)
    R = unit_rows(torch.randn(2, 40, generator=g, dtype=torch.float64))
    A = unit_rows(torch.randn(2, 40, generator=g, dtype=torch.float64))
    h = h0 + torch.randn(h0.shape, generator=g, dtype=torch.float64)
    e = SwapEdit(mode="clean", V=V, c0=coords(h0, V), ref_V=R, ref_c0=coords(h0, R),
                 off=orthonormal_basis(A))
    d = apply_swap(h, e) - h
    assert (d @ A.T).abs().max() < 1e-12
    torch.testing.assert_close(d.norm(dim=-1),
                               clean_exchange_delta(h, R, coords(h0, R)).norm(dim=-1))


def test_clamp_only_holds_the_coordinates():
    g, V, h0 = _setup(5)
    T = torch.randn(4, 32, generator=g, dtype=torch.float64)
    h = h0 + torch.randn(h0.shape, generator=g, dtype=torch.float64)
    out = apply_swap(h, SwapEdit(mode=None, clamp_Q=orthonormal_basis(T), clean=h0))
    P = torch.linalg.pinv(T.T)
    torch.testing.assert_close(out @ P.T, h0 @ P.T)


def test_clean_exchange_on_gpt2_consecutive_layers_does_not_cancel():
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained("openai-community/gpt2").eval()
    tok = AutoTokenizer.from_pretrained("openai-community/gpt2")
    blocks = model.transformer.h
    ids = tok("The capital of France is the city of")["input_ids"]
    x = torch.tensor([ids])
    n = len(ids)
    layers = [4, 5, 6, 7]
    clean = record(blocks, layers, lambda: model(x))
    W = model.lm_head.weight.detach().float()
    V = unit_rows(W[[tok(" Paris")["input_ids"][0], tok(" Rome")["input_ids"][0]]])
    edits = {l: SwapEdit(mode="clean", V=V, c0=coords(clean[l], V)) for l in layers}
    stats = NormStats()
    with swapping_clean(blocks, edits, n, stats):
        out = record(blocks, layers, lambda: model(x))
    for l in layers:     # at every edited layer the coordinates are the exchanged clean ones
        torch.testing.assert_close(coords(out[l], V), coords(clean[l], V).flip(-1),
                                   atol=2e-3, rtol=1e-3)
    m = stats.means()
    assert set(m) == {str(l) for l in layers} and all(v["edit_norm"] > 0 for v in m.values())
    with torch.no_grad():
        torch.testing.assert_close(record(blocks, [7], lambda: model(x))[7], clean[7])
