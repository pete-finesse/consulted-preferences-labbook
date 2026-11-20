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
