"""The probe-edit hooks on GPT-2 (block outputs, chosen positions, edit groups)."""
import os
import types

import pytest
import torch

from ejs.probe_edits import clamp_fn, clean_run, editing_groups, generate, held_fn, orthonormal


@pytest.fixture(scope="module")
def h():
    os.environ.setdefault("HF_HOME", os.path.join(os.path.dirname(__file__), "..", "hf_cache"))
    from transformers import AutoModelForCausalLM, AutoTokenizer
    try:
        tok = AutoTokenizer.from_pretrained("openai-community/gpt2")
        model = AutoModelForCausalLM.from_pretrained("openai-community/gpt2").eval()
    except Exception as e:  # noqa: BLE001
        pytest.skip(f"GPT-2 not available: {e}")
    return types.SimpleNamespace(model=model, tok=tok, encode=lambda t: tok(t)["input_ids"], device="cpu")


def _outputs(h, text, layers, groups):
    """Block outputs (batch row 0) at ``layers`` with the edit groups active; the capture hooks
    are registered after the edits, so they see the edited outputs."""
    from ejs.cb.sd import get_layers, layer_output
    store = {}
    with editing_groups(h, groups), torch.no_grad():
        hs = [get_layers(h.model)[l].register_forward_hook(
            lambda _m, _i, o, l=l: store.__setitem__(l, layer_output(o)[0].float().clone())) for l in layers]
        try:
            h.model(input_ids=torch.tensor([h.encode(text)]))
        finally:
            for x in hs:
                x.remove()
    return store


def test_parts_add_up_and_hold(h):
    text = "The capital of France is the city of"
    pos = [3, 4, 5]
    layers = [2, 3, 4]
    h0 = clean_run(h, text, range(12), pos)
    g = torch.Generator().manual_seed(0)
    a = {l: 3 * torch.randn(768, generator=g) for l in layers}
    b = {l: 3 * torch.randn(768, generator=g) for l in layers}
    run = lambda x: _outputs(h, text, layers, [({l: [held_fn(x[l])] for l in layers}, pos, h0)])  # noqa: E731
    o1 = run({l: a[l] + b[l] for l in layers})
    o2, o3 = run(a), run(b)
    base = {l: h0[l] for l in layers}
    f = layers[0]
    assert float((o1[f][pos] - base[f]).norm()) > 1.0          # the edit took effect
    torch.testing.assert_close((o2[f][pos] - base[f]) + (o3[f][pos] - base[f]), o1[f][pos] - base[f],
                               atol=2e-3, rtol=1e-3)
    for l in layers:   # displacement along x is |x| at every edited layer
        u = (a[l] + b[l]) / (a[l] + b[l]).norm()
        torch.testing.assert_close((o1[l][pos] - base[l]) @ u, torch.full((3,), float((a[l] + b[l]).norm())),
                                   atol=2e-3, rtol=1e-3)
    # applying the same edit twice at a layer equals applying it once
    x = {l: a[l] for l in layers}
    twice = _outputs(h, text, layers, [({l: [held_fn(x[l]), held_fn(x[l])] for l in layers}, pos, h0)])
    for l in layers:
        torch.testing.assert_close(twice[l], o2[l], atol=1e-4, rtol=1e-4)


def test_clamp_group_restores_span(h):
    text = "The capital of France is the city of"
    n = len(h.encode(text))
    pos, allpos = [3, 4], list(range(n))
    h0s = clean_run(h, text, range(12), pos)
    h0a = clean_run(h, text, range(12), allpos)
    g = torch.Generator().manual_seed(1)
    x = 5 * torch.randn(768, generator=g)
    Q = orthonormal(torch.stack([x, torch.randn(768, generator=g)])).float()
    groups = [({2: [held_fn(x)]}, pos, h0s), ({l: [clamp_fn(Q)] for l in range(2, 12)}, allpos, h0a)]
    out = _outputs(h, text, [2, 5], groups)
    for l in (2, 5):
        torch.testing.assert_close(out[l] @ Q, h0a[l] @ Q, atol=2e-3, rtol=1e-3)
    s, logits = generate(h, text, None, groups=groups, return_logits=True, max_new_tokens=2)
    assert isinstance(s, str) and logits.shape[0] == h.model.config.vocab_size
