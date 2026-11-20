import numpy as np
import torch

from ejs.swap import swap_edit, swapping, token_vectors


def test_swap_exchanges_coordinates_and_keeps_the_rest():
    g = torch.Generator().manual_seed(0)
    d = 32
    V = torch.randn(2, d, generator=g, dtype=torch.float64)
    V = V / V.norm(dim=1, keepdim=True)
    w = torch.randn(d, generator=g, dtype=torch.float64)
    Q, _ = torch.linalg.qr(V.T)
    w = w - Q @ (Q.T @ w)                         # orthogonal to span(V)
    h = 3.0 * V[0] - 0.5 * V[1] + w
    out = swap_edit(h[None], V)[0]
    torch.testing.assert_close(out, -0.5 * V[0] + 3.0 * V[1] + w)
    # Swapping twice is the identity.
    torch.testing.assert_close(swap_edit(out[None], V)[0], h)


def test_swapping_hook_changes_logits_then_is_removed(cfg):
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained(cfg["model"]).eval()
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    ids = torch.tensor([tok("The capital of France is the city of")["input_ids"]])
    a, b = tok(" Paris")["input_ids"][0], tok(" Rome")["input_ids"][0]
    layers = list(range(4, 10))
    vecs = {l: v for l, v in token_vectors(model, lens, layers, [a, b]).items()}
    with torch.no_grad():
        clean = model(ids).logits[0, -1]
        with swapping(model.transformer.h, vecs):
            swapped = model(ids).logits[0, -1]
        after = model(ids).logits[0, -1]
    torch.testing.assert_close(after, clean)
    assert (swapped[b] - swapped[a]) > (clean[b] - clean[a])


def test_plain_token_vectors_are_unit_and_layer_free(cfg):
    from transformers import AutoModelForCausalLM

    model = AutoModelForCausalLM.from_pretrained(cfg["model"])
    v = token_vectors(model, None, [3, 7], [10, 20, 30])
    np.testing.assert_allclose(v[3].norm(dim=1).numpy(), 1.0, rtol=1e-6)
    torch.testing.assert_close(v[3], v[7])


def test_swapping_from_start_leaves_earlier_positions():
    from ejs.swap import _swap_from

    g = torch.Generator().manual_seed(1)
    V = torch.randn(2, 16, generator=g)
    P = torch.linalg.pinv(V.T)
    x = torch.randn(1, 5, 16, generator=g)
    out = _swap_from(x, V, P, 1)
    torch.testing.assert_close(out[:, 0], x[:, 0])
    torch.testing.assert_close(out[:, 1:], swap_edit(x[:, 1:], V, P))
    torch.testing.assert_close(_swap_from(x, V, P, 0), swap_edit(x, V, P))
