import torch

from ejs.swap import _swap_from, swap_edit, swapping, token_vectors
from ejs.swap_clean import (clean_coords, clean_edits, clean_exchange, coords, editing,
                            move, move_edits, old_edits, old_exchange, recording, wilson)


def _setup(seed=0, d=32, n=7):
    g = torch.Generator().manual_seed(seed)
    V = torch.randn(2, d, generator=g, dtype=torch.float64)
    V = V / V.norm(dim=1, keepdim=True)
    P = torch.linalg.pinv(V.T)
    h0 = torch.randn(n, d, generator=g, dtype=torch.float64)
    h = torch.randn(n, d, generator=g, dtype=torch.float64)   # an already edited state
    return V, P, h0, h


def test_clean_exchange_twice_equals_once():
    V, P, h0, h = _setup()
    c0 = coords(h0, P)
    once = clean_exchange(h, V, c0, P)
    twice = clean_exchange(once, V, c0, P)
    torch.testing.assert_close(twice, once, rtol=0, atol=1e-12)


def test_old_exchange_twice_is_identity():
    V, P, h0, h = _setup(1)
    torch.testing.assert_close(old_exchange(old_exchange(h, V, P), V, P), h, rtol=0, atol=1e-12)


def test_clean_exchange_sets_coordinates_to_exchanged_clean_values():
    V, P, h0, h = _setup(2)
    c0 = coords(h0, P)
    out = clean_exchange(h, V, c0, P)
    torch.testing.assert_close(coords(out, P), c0.flip(-1), rtol=0, atol=1e-12)
    # The part of h orthogonal to span(V) is unchanged.
    Q, _ = torch.linalg.qr(V.T)
    perp = lambda x: x - (x @ Q) @ Q.T  # noqa: E731
    torch.testing.assert_close(perp(out), perp(h), rtol=0, atol=1e-12)
    # On the clean state itself it equals the old exchange.
    torch.testing.assert_close(clean_exchange(h0, V, c0, P), swap_edit(h0, V, P), rtol=0, atol=1e-12)


def test_old_exchange_is_swap_edit_bit_for_bit():
    g = torch.Generator().manual_seed(3)
    V = torch.randn(2, 64, generator=g)
    V = V / V.norm(dim=1, keepdim=True)
    P = torch.linalg.pinv(V.T)
    x = torch.randn(1, 9, 64, generator=g).to(torch.bfloat16)
    assert torch.equal(old_exchange(x, V, P), swap_edit(x, V, P))
    fn = old_edits({0: V})[0]
    assert torch.equal(fn(x), _swap_from(x, V, torch.linalg.pinv(V.float().T), 0))


def test_move():
    V, P, h0, h = _setup(4)
    a, b = V[0], V[1]
    out = move(h, 2 * a, 3 * b)                  # directions are rescaled to unit length
    s = h @ a
    torch.testing.assert_close(out, h + s[:, None] * (b - a))
    torch.testing.assert_close(move(h, a, a), h)


def test_wilson():
    lo, hi = wilson(23, 39)
    assert abs(lo - 0.4342) < 1e-4 and abs(hi - 0.7292) < 1e-4
    assert wilson(0, 39)[0] == 0.0


def _gpt2(cfg):
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained(cfg["model"]).eval()
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    ids = torch.tensor([tok("The capital of France is the city of")["input_ids"]])
    a, b = tok(" Paris")["input_ids"][0], tok(" Rome")["input_ids"][0]
    return model, ids, lens, a, b


def test_old_edits_reproduce_swapping_bit_for_bit_on_gpt2(cfg):
    model, ids, lens, a, b = _gpt2(cfg)
    layers = list(range(3, 11))
    vecs = token_vectors(model, lens, layers, [a, b])
    blocks = model.transformer.h
    with torch.no_grad():
        for start in (0, 1):
            with swapping(blocks, vecs, start):
                ref = model(ids).logits
            with editing(blocks, old_edits(vecs), start):
                got = model(ids).logits
            assert torch.equal(got, ref)


def test_clean_exchange_on_gpt2(cfg):
    model, ids, lens, a, b = _gpt2(cfg)
    layers = list(range(3, 11))
    vecs = token_vectors(model, lens, layers, [a, b])
    blocks = model.transformer.h
    with torch.no_grad():
        clean = model(ids).logits
        with recording(blocks, layers) as h0:
            rec = model(ids).logits
        assert torch.equal(rec, clean)            # recording does not change the run
        assert sorted(h0) == layers
        for start in (0, 1):
            c0 = clean_coords(vecs, h0, start)
            with editing(blocks, clean_edits(vecs, c0), start):
                once = model(ids).logits
            # Each block's output carries the exchanged clean coordinates.
            with editing(blocks, clean_edits(vecs, c0), start), recording(blocks, layers) as h1:
                model(ids)
            for l in layers:
                torch.testing.assert_close(coords(h1[l][:, start:], torch.linalg.pinv(vecs[l].T)),
                                           c0[l].flip(-1), rtol=1e-4, atol=1e-4)
            # Registering the clean exchange twice on every block changes nothing more.
            with editing(blocks, clean_edits(vecs, c0), start), editing(blocks, clean_edits(vecs, c0), start):
                twice = model(ids).logits
            torch.testing.assert_close(twice, once, rtol=0, atol=1e-3)
        # The old exchange registered twice is the unedited run.
        with editing(blocks, old_edits(vecs)), editing(blocks, old_edits(vecs)):
            old2 = model(ids).logits
        torch.testing.assert_close(old2, clean, rtol=0, atol=1e-3)
        # The clean exchange moves the logit difference towards the candidate.
        c0 = clean_coords(vecs, h0, 0)
        with editing(blocks, clean_edits(vecs, c0)):
            sw = model(ids).logits[0, -1]
        assert (sw[b] - sw[a]) > (clean[0, -1, b] - clean[0, -1, a])
        with editing(blocks, move_edits(vecs)):
            mv = model(ids).logits[0, -1]
        assert torch.isfinite(mv).all()
