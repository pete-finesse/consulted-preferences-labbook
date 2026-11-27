"""Experiment 021's lens directions and Rule G against the copied harness, on a tiny random model."""
import torch

from ejs.cb.interventions import unique_part
from ejs.cb.sd import JLens, _norm_gain, get_final_norm
from ejs.neighbours import lens_directions, norm_gain_from_weight, plain, rule_g


def _tiny():
    from transformers import AutoModelForCausalLM, Qwen2Config
    cfg = Qwen2Config(vocab_size=60, hidden_size=16, intermediate_size=32, num_hidden_layers=2,
                      num_attention_heads=2, num_key_value_heads=2, tie_word_embeddings=False)
    torch.manual_seed(0)
    m = AutoModelForCausalLM.from_config(cfg).eval()
    with torch.no_grad():
        get_final_norm(m).weight.copy_(1 + 0.3 * torch.randn(16))
    return cfg, m


def test_directions_match_harness(tmp_path):
    cfg, m = _tiny()
    J = torch.randn(16, 16)
    p = tmp_path / "lens.pt"
    torch.save({"J": {0: J}, "n_prompts": 1}, p)
    lens = JLens(m, path=str(p))
    W = m.get_output_embeddings().weight.detach()
    g = _norm_gain(get_final_norm(m))
    for layer, Jl in ((0, J), (1, None)):
        D = lens_directions(W, g, Jl, chunk=7)
        for t in (0, 5, 59):
            d = lens.direction(t, layer).float()
            assert torch.allclose(D[t], d / d.norm(), atol=1e-6)


def test_gain_from_meta_norm():
    from transformers import AutoModelForCausalLM
    cfg, m = _tiny()
    with torch.device("meta"):
        mm = AutoModelForCausalLM.from_config(cfg)
    g = norm_gain_from_weight(get_final_norm(mm), get_final_norm(m).weight.detach())
    assert torch.allclose(g, _norm_gain(get_final_norm(m)))


def test_rule_g_matches_unique_part():
    torch.manual_seed(1)
    D = torch.randn(200, 12)
    D[7] = D[3] + 0.01 * torch.randn(12)              # almost inside the span: dropped
    D = D / D.norm(dim=-1, keepdim=True)
    ctrl, w = [3, 4, 5], 10
    valid = torch.ones(200, dtype=torch.bool)
    valid[199] = False
    r = rule_g(D, D[w], ctrl, valid, k=15, extra=[w, 7])
    E = D[ctrl]
    uw = unique_part(D[w:w + 1], E)[0]
    Q, _ = torch.linalg.qr(E.T)
    surv = (D - (D @ Q) @ Q.T).norm(dim=-1)
    cos = torch.stack([unique_part(D[t:t + 1], E)[0] @ uw for t in range(200)])
    keep = valid & (surv >= 0.10)
    assert not keep[3] and not keep[7] and r["n_dropped"] == int((valid & ~keep).sum())
    ref = torch.where(keep, cos, torch.tensor(-9.0)).topk(15)
    assert r["ids"] == ref.indices.tolist()
    assert torch.allclose(torch.tensor(r["cos"]), ref.values, atol=1e-5)
    assert r["ids"][0] == w and abs(r["cos"][0] - 1) < 1e-5
    assert r["extra"][w][0] == 1 and r["extra"][7][0] is None
    assert abs(r["survive_query"] - float(surv[w])) < 1e-5


def test_plain_list():
    torch.manual_seed(2)
    D = torch.randn(50, 8)
    D = D / D.norm(dim=-1, keepdim=True)
    valid = torch.ones(50, dtype=torch.bool)
    ids, cs = plain(D, 4, valid, 5)
    ref = (D @ D[4]).topk(5)
    assert ids == ref.indices.tolist() and ids[0] == 4
