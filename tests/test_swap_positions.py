import pytest
import torch

from ejs.swap import token_vectors
from ejs.swap_clean import (clean_coords, clean_edits, coords, editing, move_edits, old_edits,
                            pinv_rows, recording)
from ejs.swap_positions import _apply_at, chat_position_groups, clean_edits_at, editing_at


def test_apply_at_leaves_other_positions():
    g = torch.Generator().manual_seed(0)
    x = torch.randn(1, 6, 8, generator=g)
    idx = torch.tensor([1, 4])
    out = _apply_at(x, lambda y: y * 2 + 1, idx)
    torch.testing.assert_close(out[:, idx], x[:, idx] * 2 + 1)
    keep = [0, 2, 3, 5]
    assert torch.equal(out[:, keep], x[:, keep])


def _gpt2(cfg):
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained(cfg["model"]).eval()
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    ids = torch.tensor([tok("The capital of France is the city of")["input_ids"]])
    a, b = tok(" Paris")["input_ids"][0], tok(" Rome")["input_ids"][0]
    return model, ids, lens, a, b


def test_editing_at_every_position_equals_editing(cfg):
    model, ids, lens, a, b = _gpt2(cfg)
    layers = list(range(3, 11))
    vecs = token_vectors(model, lens, layers, [a, b])
    blocks = model.transformer.h
    allpos = list(range(ids.shape[1]))
    with torch.no_grad():
        with recording(blocks, layers) as h0:
            model(ids)
        for make in (old_edits, move_edits):
            with editing(blocks, make(vecs)):
                ref = model(ids).logits
            with editing_at(blocks, make(vecs), allpos):
                got = model(ids).logits
            torch.testing.assert_close(got, ref, rtol=0, atol=0)
        with editing(blocks, clean_edits(vecs, clean_coords(vecs, h0, 0))):
            ref = model(ids).logits
        with editing_at(blocks, clean_edits_at(vecs, h0, allpos), allpos):
            got = model(ids).logits
        torch.testing.assert_close(got, ref, rtol=0, atol=0)


def test_clean_edits_at_some_positions(cfg):
    model, ids, lens, a, b = _gpt2(cfg)
    layers = list(range(3, 11))
    vecs = token_vectors(model, lens, layers, [a, b])
    blocks = model.transformer.h
    pos = [2, 3, ids.shape[1] - 1]
    with torch.no_grad():
        with recording(blocks, layers) as h0:
            model(ids)
        with editing_at(blocks, clean_edits_at(vecs, h0, pos), pos), recording(blocks, layers) as h1:
            model(ids)
    for l in layers:
        # The edited positions carry the exchanged clean coordinates.
        P = pinv_rows(vecs[l])
        torch.testing.assert_close(coords(h1[l][:, pos], P), coords(h0[l][:, pos], P).flip(-1),
                                   rtol=1e-4, atol=1e-4)
    # Positions before the first edited one are untouched at every layer.
    for l in layers:
        assert torch.equal(h1[l][:, :2], h0[l][:, :2])


def test_chat_position_groups_on_qwen():
    from transformers import AutoTokenizer

    from ejs.activations import prompt_ids

    try:
        tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B")
    except Exception:
        pytest.skip("Qwen3.6-27B tokenizer not available")
    text = "Think of a country. Answer in one word."
    kw = {"enable_thinking": False}
    g = chat_position_groups(tok, text, "Answer:", "<|im_end|>", kw)
    assert g["ids"] == prompt_ids(tok, text, True, "Answer:", kw)
    assert "".join(g["user_tokens"]) == text
    assert g["after_tokens"][-2:] == ["Answer", ":"]
    assert g["after"][0] == g["marker"] + 1
