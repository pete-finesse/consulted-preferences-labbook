import numpy as np
import pytest
import torch

from ejs import band


# ------------------------------------------------------------ pure functions

def test_excess_kurtosis_matches_scipy():
    from scipy.stats import kurtosis

    rng = np.random.default_rng(0)
    x = np.stack([rng.normal(size=5000), rng.laplace(size=5000),
                  rng.standard_t(5, size=5000)])
    got = band.excess_kurtosis(torch.tensor(x, dtype=torch.float32), chunk=2).numpy()
    np.testing.assert_allclose(got, kurtosis(x, axis=1, fisher=True, bias=True),
                               rtol=1e-4, atol=1e-4)
    assert abs(got[0]) < 0.2 and 2.0 < got[1] < 4.0


def test_dims_for_variance_known_spectrum():
    rng = np.random.default_rng(1)
    d = 50
    scales = np.zeros(d)
    scales[:5] = 10.0          # 5 directions hold all but a sliver of the variance
    scales[5:] = 0.01
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    X = (rng.normal(size=(4000, d)) * scales) @ Q.T + 3.0     # offset is removed
    out = band.dims_for_variance(X, shares=(0.9, 0.99))
    assert out["0.9"]["k"] == 5 and out["0.99"]["k"] == 5
    assert out["0.9"]["fraction"] == pytest.approx(5 / d)
    iso = band.dims_for_variance(rng.normal(size=(20000, d)), shares=(0.9,))
    assert 0.8 <= iso["0.9"]["fraction"] <= 0.95


def test_cka_identity_rotation_and_independence():
    rng = np.random.default_rng(2)
    X = rng.normal(size=(300, 40))
    Q, _ = np.linalg.qr(rng.normal(size=(40, 40)))
    K, L = band.centred_gram(X), band.centred_gram(X @ Q)
    assert band.cka(K, K) == pytest.approx(1.0)
    assert band.cka(K, L) == pytest.approx(1.0, abs=1e-10)
    M = band.centred_gram(rng.normal(size=(300, 40)))
    assert band.cka(K, M) < 0.3
    C = band.cka_matrix([K, L, M])
    assert C.shape == (3, 3) and np.allclose(C, C.T) and np.allclose(np.diag(C), 1)


def test_contiguous_blocks_recovers_planted_blocks():
    sizes = [4, 5, 2]
    n = sum(sizes)
    sim = np.full((n, n), 0.2)
    s = 0
    for z in sizes:
        sim[s:s + z, s:s + z] = 0.95
        s += z
    np.fill_diagonal(sim, 1.0)
    assert band.contiguous_blocks(sim, 3) == [0, 4, 9]
    assert band.contiguous_blocks(sim, 1) == [0]


def test_topk_hits():
    top = torch.tensor([[5, 3, 9], [1, 2, 4]])
    hits = band.topk_hits(top, torch.tensor([3, 7]), ks=(1, 2, 3))
    assert hits[1].tolist() == [False, False]
    assert hits[2].tolist() == [True, False]
    assert hits[3].tolist() == [True, False]


def test_persistence_null_and_runs():
    rng = np.random.default_rng(3)
    perms = band.shuffle_perms(50, 128, 10, seed=4)
    iid = rng.integers(0, 30, size=(50, 128))
    out = band.persistence(iid, deltas=range(1, 6), perms=perms)
    assert abs(out["mean_dlog"]) < 0.1
    runs = np.repeat(rng.integers(0, 1000, size=(50, 16)), 8, axis=1)  # runs of 8
    out = band.persistence(runs, deltas=range(1, 6), perms=perms)
    assert out["mean_dlog"] > 1.0
    assert out["per_delta"]["1"]["dlog"] > out["per_delta"]["5"]["dlog"]


def test_band_rules_on_planted_curves():
    layers = list(range(30))
    l = np.arange(30)
    m4 = np.where((l >= 10) & (l < 25), 10.0, 0.5)
    m5 = np.where((l >= 8) & (l < 26), 2.0 + 0.01 * l, 0.05)   # peak at 25
    m3 = np.where(l >= 27, 0.8, 0.05)
    m3[-1] = 0.9
    r = band.band_rules(layers, m3, m4, m5)
    assert r["m4_first_half_peak"] == 10 and r["m5_first_half_peak"] == 8
    assert r["start"] == 10 and r["m5_peak_layer"] == 25
    assert r["end"] == 27 and r["width"] == 17 and r["band_exists"]

    narrow = np.where(l >= 14, 0.8, 0.05)      # M3 crosses before M5's peak
    r = band.band_rules(layers, narrow, m4, m5)
    assert r["end"] == 26                       # first layer after the peak
    m5b = np.where((l >= 8) & (l < 14), 2.0, 0.05)          # peak at 8
    r = band.band_rules(layers, narrow, m4, m5b)
    assert r["start"] == 10 and r["end"] == 14 and not r["band_exists"]


def test_largest_step():
    assert band.largest_step([0, 1, 2, 3, 4], [0.1, 0.1, 0.5, 0.6, 0.9]) == 2


# --------------------------------------------------------------- on GPT-2

@pytest.fixture(scope="module")
def gpt2():
    from jlens.hf import HFLensModel
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained("openai-community/gpt2")
    model = AutoModelForCausalLM.from_pretrained("openai-community/gpt2")
    lm = HFLensModel(model, tok)
    lens = JacobianLens.from_pretrained(
        "neuronpedia/jacobian-lens",
        filename="gpt2-small/jlens/Salesforce-wikitext/gpt2_jacobian_lens.pt")
    return tok, model, lm, lens


def test_ordinary_tokens_gpt2(gpt2):
    tok = gpt2[0]
    ids = band.ordinary_token_ids(tok)
    assert len(ids) == 50256 and 50256 not in ids
    s = band.sample_tokens(tok, 2000, seed=5)
    assert len(set(s.tolist())) == 2000
    assert (band.sample_tokens(tok, 20000, seed=5)[:2000] == s).all()


def test_lens_rows_match_lens_matrix(gpt2):
    from ejs.dictionary import lens_matrix

    _, model, _, lens = gpt2
    ids = np.array([0, 17, 50255, 1234])
    full = lens_matrix(model, lens, 6)
    np.testing.assert_allclose(band.lens_rows(model, lens, 6, ids).numpy(),
                               full[ids].numpy(), rtol=1e-5, atol=1e-5)


def test_readout_and_measure_batch_match_jlens(gpt2):
    tok, model, lm, lens = gpt2
    readout = band.Readout(lm, "cpu")
    h = torch.randn(3, 768, generator=torch.Generator().manual_seed(6))
    np.testing.assert_allclose(readout(h).numpy(), lm.unembed(h).float().numpy(),
                               rtol=1e-5, atol=1e-4)

    text = "The cathedral was built in the twelfth century and rebuilt after a fire"
    ids = [tok.bos_token_id] + tok(text, add_special_tokens=False)["input_ids"]
    x = torch.tensor([ids, ids])
    layers = [0, 5, 10]
    out = band.measure_batch(lm, lens, readout, x, layers, ks=(1, 10))
    with torch.no_grad():
        hf_logits = model(x).logits[:, 1:]
    assert (out["model_top1"] == hf_logits.argmax(-1)).all()
    lens_logits, _, _ = lens.apply(lm, text, layers=layers)    # adds the start token
    for layer in layers:
        ref = lens_logits[layer][1:]
        got = out["layers"][layer]
        assert (got["top1"][0] == ref.argmax(-1)).all()
        top10 = ref.topk(10, dim=-1).indices
        want = (top10 == out["model_top1"][0][:, None]).any(-1)
        assert (got["hits_model"][10][0] == want).all()
        nxt = torch.tensor(ids[2:])
        assert (got["hits_text"][1][0] == (ref.argmax(-1)[:-1] == nxt)).all()
        np.testing.assert_allclose(got["kurtosis"][0].numpy(),
                                   band.excess_kurtosis(ref).numpy(), rtol=1e-3)
