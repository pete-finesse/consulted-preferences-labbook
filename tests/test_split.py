"""Known-answer checks of the split. Check 1 also runs on a small synthetic dictionary."""

import numpy as np
import pytest

from ejs.known_answer import run_chance, run_planted
from ejs.split import split

SETTINGS = [(k, nn) for k in (16, 25) for nn in (True, False)]
TOL = 1e-5


def _check1(s, x, nonneg):
    assert np.max(np.abs(s.j_part + s.remainder - x)) <= TOL
    if nonneg:
        assert np.all(s.coefs >= 0)
    assert s.share_span >= s.share_recon - 1e-9


@pytest.mark.parametrize("k,nonneg", SETTINGS)
def test_check1_synthetic(k, nonneg):
    rng = np.random.default_rng(0)
    V = rng.standard_normal((500, 64))
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    for _ in range(20):
        x = rng.standard_normal(64) * rng.uniform(0.01, 100)
        s = split(x, V, k, nonneg)
        assert len(s.token_ids) == len(set(s.token_ids.tolist())) <= k
        _check1(s, x, nonneg)
        if not nonneg:
            assert len(s.token_ids) == k
            np.testing.assert_allclose(s.share_span, s.share_recon, atol=1e-9)


@pytest.mark.parametrize("k,nonneg", SETTINGS)
def test_check1_gpt2(gpt2_V, cfg, k, nonneg):
    rng = np.random.default_rng(cfg["seed"] + 100)
    inputs = [rng.standard_normal(768) for _ in range(5)]
    inputs += [rng.uniform(0.5, 1.5, 16) @ gpt2_V[rng.choice(50257, 16, replace=False)]
               for _ in range(5)]
    for x in inputs:
        _check1(split(x, gpt2_V, k, nonneg), x, nonneg)


@pytest.fixture(scope="module")
def planted_cells(gpt2_V, cfg):
    pl = cfg["planted"]
    common = dict(n_atoms=pl["n_atoms"], w_low=pl["weight_low"], w_high=pl["weight_high"])
    out = {}
    for nonneg in (True, False):
        out[nonneg] = (
            run_planted(gpt2_V, 16, nonneg, pl["n_draws"], cfg["seed"], **common),
            run_planted(gpt2_V, 16, nonneg, pl["n_draws"], cfg["seed"],
                        noise_seed=cfg["seed"] + 1, **common),
        )
    return out


@pytest.mark.xfail(
    reason="Uncentred dictionary: the rows are nearly parallel (mean pairwise "
           "cosine 0.99), so token identity is not recoverable. Measured median "
           "recovered 10 of 16.",
    strict=True,
)
@pytest.mark.parametrize("nonneg", [True, False])
def test_check2_planted(planted_cells, cfg, nonneg):
    m, _ = planted_cells[nonneg]
    r = cfg["pass_rules"]
    assert np.median(m["share_recon"]) >= r["planted_median_share_recon_min"], \
        f"median share_recon {np.median(m['share_recon']):.4f}"
    assert np.median(m["recovered"]) >= r["planted_median_recovered_min"], \
        f"median recovered {np.median(m['recovered'])}"


@pytest.mark.parametrize("nonneg", [True, False])
def test_check3_planted_plus_noise(planted_cells, cfg, nonneg):
    _, m = planted_cells[nonneg]
    lo, hi = cfg["pass_rules"]["noisy_median_share_recon_range"]
    med = np.median(m["share_recon"])
    assert lo <= med <= hi, f"median share_recon {med:.4f}"


@pytest.mark.parametrize("k,nonneg", SETTINGS)
def test_check4_chance_runs(gpt2_V, cfg, k, nonneg):
    """No pass rule: only that the shares are valid fractions."""
    m = run_chance(gpt2_V, k, nonneg, 20, cfg["seed"] + 2)
    assert np.all((m["share_recon"] >= -1e-9) & (m["share_recon"] <= 1 + 1e-9))
    assert np.all((m["share_span"] >= -1e-9) & (m["share_span"] <= 1 + 1e-9))
