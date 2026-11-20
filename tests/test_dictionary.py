import numpy as np
import torch


def test_shape_and_unit_rows(gpt2_V):
    assert gpt2_V.shape == (50257, 768)
    np.testing.assert_allclose(np.linalg.norm(gpt2_V, axis=1), 1.0, atol=1e-6)


def test_matches_lens_readout(cfg, gpt2_V):
    """<v_t, h> must be proportional (per token, by |J^T(g*W_U[t])|) to the
    linear part of the lens logit for token t: (g * W_U[t]) . (J h)."""
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM

    model = AutoModelForCausalLM.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    W_U = model.lm_head.weight.detach().double()
    g = model.transformer.ln_f.weight.detach().double()
    J = lens.jacobians[cfg["layer"]].double()
    h = torch.randn(768, dtype=torch.float64, generator=torch.Generator().manual_seed(0))
    ids = torch.arange(0, 50257, 997)
    logit = (W_U[ids] * g) @ (J @ h)
    norms = ((W_U[ids] * g) @ J).norm(dim=1)
    np.testing.assert_allclose(gpt2_V[ids.numpy()] @ h.numpy(),
                               (logit / norms).numpy(), rtol=1e-5, atol=1e-6)


def test_norm_gain_reads_one_plus_weight_for_gemma_rmsnorm():
    from transformers.models.gemma3.modeling_gemma3 import Gemma3RMSNorm

    from ejs.dictionary import norm_gain

    norm = Gemma3RMSNorm(16, eps=1e-6)
    with torch.no_grad():
        norm.weight.copy_(torch.linspace(-0.5, 2.0, 16))
    applied = norm_gain(norm, "applied")
    np.testing.assert_allclose(applied.numpy(), (1 + norm.weight).detach().numpy(),
                               rtol=1e-5)
    np.testing.assert_allclose(norm_gain(norm, "weight").numpy(),
                               norm.weight.detach().numpy())


def test_norm_gain_is_weight_for_layernorm():
    from ejs.dictionary import norm_gain

    ln = torch.nn.LayerNorm(16)
    with torch.no_grad():
        ln.weight.copy_(torch.linspace(-0.5, 2.0, 16))
    np.testing.assert_allclose(norm_gain(ln).numpy(), ln.weight.detach().numpy())


def test_plain_readout_is_lens_with_identity(cfg):
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM

    from ejs.dictionary import lens_vectors

    model = AutoModelForCausalLM.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    lens.jacobians[cfg["layer"]] = torch.eye(768)
    for centre in (False, True):
        np.testing.assert_allclose(
            lens_vectors(model, None, cfg["layer"], centre=centre).numpy(),
            lens_vectors(model, lens, cfg["layer"], centre=centre).numpy(), atol=1e-6)
