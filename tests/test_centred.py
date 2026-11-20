"""Known-answer checks of the split on the centred dictionary, the
``shared_direction`` measure, and the dictionary against the lens read-out."""

import pathlib

import numpy as np
import pytest
import yaml

from ejs.dictionary import shared_direction
from ejs.known_answer import run_planted
from ejs.split import split

CFG2 = (pathlib.Path(__file__).resolve().parents[1]
        / "experiments" / "002_centred_known_answer" / "config.yaml")


@pytest.fixture(scope="module")
def cfg2():
    return yaml.safe_load(CFG2.read_text())


@pytest.fixture(scope="module")
def gpt2_model_lens(cfg2):
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM

    model = AutoModelForCausalLM.from_pretrained(cfg2["model"])
    lens = JacobianLens.from_pretrained(cfg2["lens_repo"], filename=cfg2["lens_file"])
    return model, lens


@pytest.fixture(scope="module")
def centred_V(gpt2_model_lens, cfg2):
    from ejs.dictionary import lens_vectors

    model, lens = gpt2_model_lens
    return lens_vectors(model, lens, cfg2["layer"], centre=True).double().numpy()


def test_shared_direction_known_cases():
    rng = np.random.default_rng(0)
    iso = rng.standard_normal((5000, 64))
    s = shared_direction(iso, 4000, 0)
    assert abs(s["pair_cos"]) < 0.02 and s["mean_row_cos"] < 0.05
    one = np.tile(rng.standard_normal(64), (100, 1))
    s = shared_direction(one, 4000, 0)
    assert s["pair_cos"] == pytest.approx(1.0) and s["mean_row_cos"] == pytest.approx(1.0)


def test_centred_rows_unit_and_mean_free(centred_V):
    np.testing.assert_allclose(np.linalg.norm(centred_V, axis=1), 1.0, atol=1e-6)
    s = shared_direction(centred_V, 4000, 0)
    assert abs(s["pair_cos"]) < 0.1


@pytest.mark.parametrize("centre", [False, True])
def test_readout_matches_jlens(gpt2_model_lens, cfg2, centre):
    from ejs.readout import readout_correlations

    model, lens = gpt2_model_lens
    corrs = readout_correlations(model, lens, cfg2["layer"], n=cfg2["readout"]["n"],
                                 seed=cfg2["seed"], centre=centre)
    assert min(corrs) >= cfg2["readout"]["min_corr"], f"min correlation {min(corrs):.5f}"


@pytest.mark.parametrize("k,nonneg", [(k, nn) for k in (16, 25) for nn in (True, False)])
def test_check1_centred(centred_V, cfg2, k, nonneg):
    rng = np.random.default_rng(cfg2["seed"] + 100)
    for _ in range(5):
        x = rng.standard_normal(768)
        s = split(x, centred_V, k, nonneg)
        assert np.max(np.abs(s.j_part + s.remainder - x)) <= 1e-5
        if nonneg:
            assert np.all(s.coefs >= 0)
        assert s.share_span >= s.share_recon - 1e-9


@pytest.fixture(scope="module")
def centred_cells(centred_V, cfg2):
    pl = cfg2["planted"]
    common = dict(n_atoms=pl["n_atoms"], w_low=pl["weight_low"], w_high=pl["weight_high"])
    return {nn: (run_planted(centred_V, 16, nn, pl["n_draws"], cfg2["seed"], **common),
                 run_planted(centred_V, 16, nn, pl["n_draws"], cfg2["seed"],
                             noise_seed=cfg2["seed"] + 1, **common))
            for nn in (True, False)}


@pytest.mark.parametrize("nonneg", [True, False])
def test_check2_centred(centred_cells, cfg2, nonneg):
    m, _ = centred_cells[nonneg]
    r = cfg2["pass_rules"]
    assert np.median(m["share_recon"]) >= r["planted_median_share_recon_min"], \
        f"median share_recon {np.median(m['share_recon']):.4f}"
    assert np.median(m["recovered"]) >= r["planted_median_recovered_min"], \
        f"median recovered {np.median(m['recovered'])}"


@pytest.mark.parametrize("nonneg", [True, False])
def test_check3_centred(centred_cells, cfg2, nonneg):
    _, m = centred_cells[nonneg]
    r = cfg2["pass_rules"]
    lo, hi = r["noisy_median_share_recon_range"]
    med = np.median(m["share_recon"])
    assert lo <= med <= hi, f"median share_recon {med:.4f}"
    assert np.median(m["recovered"]) >= r["noisy_median_recovered_min"], \
        f"median recovered {np.median(m['recovered'])}"
