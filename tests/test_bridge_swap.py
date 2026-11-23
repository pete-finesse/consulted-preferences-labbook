import numpy as np
import torch

from ejs.bridge_swap import (LayerEdit, answer_probs, apply_edit, clamp_to, editing, match,
                             onset_windows, orthonormal_basis, project_off, record, removing,
                             rescale_to, sustained, swap_delta, unique_part, unit_rows)
from ejs.split import split
from ejs.swap import swap_edit


def _gen(seed):
    return torch.Generator().manual_seed(seed)


def test_split_parts_sum_to_the_probe():
    g = _gen(0)
    V = unit_rows(torch.randn(500, 48, generator=g, dtype=torch.float64))
    x = torch.randn(48, generator=g, dtype=torch.float64)
    s = split(x, V, k=25, nonneg=True)
    np.testing.assert_allclose(s.j_part + s.remainder, x.numpy(), atol=1e-12)
    assert (s.coefs >= 0).all() and len(s.token_ids) <= 25


def test_swap_delta_is_the_swap():
    g = _gen(1)
    V = unit_rows(torch.randn(2, 32, generator=g, dtype=torch.float64))
    h = torch.randn(5, 32, generator=g, dtype=torch.float64)
    torch.testing.assert_close(h + swap_delta(h, V), swap_edit(h, V))


def test_rescaled_edit_has_the_reference_norm_per_position():
    g = _gen(2)
    V = unit_rows(torch.randn(2, 32, generator=g, dtype=torch.float64))
    R = unit_rows(torch.randn(2, 32, generator=g, dtype=torch.float64))
    h = torch.randn(3, 7, 32, generator=g, dtype=torch.float64)
    out = apply_edit(h, LayerEdit(V=V, ref=R))
    torch.testing.assert_close((out - h).norm(dim=-1), swap_delta(h, R).norm(dim=-1))
    # direction unchanged by the rescaling
    d, d0 = out - h, swap_delta(h, V)
    cos = (d * d0).sum(-1) / (d.norm(dim=-1) * d0.norm(dim=-1))
    torch.testing.assert_close(cos, torch.ones_like(cos))


def test_answer_removed_edit_is_orthogonal_to_both_answers():
    g = _gen(3)
    d = 40
    V = unit_rows(torch.randn(2, d, generator=g, dtype=torch.float64))
    R = unit_rows(torch.randn(2, d, generator=g, dtype=torch.float64))
    A = unit_rows(torch.randn(2, d, generator=g, dtype=torch.float64))
    # make the arm overlap the answers, so the projection has work to do
    V = unit_rows(V + 0.8 * A)
    h = torch.randn(6, d, generator=g, dtype=torch.float64)
    out = apply_edit(h, LayerEdit(V=V, ref=R, off=orthonormal_basis(A)))
    delta = out - h
    assert (delta @ A.T).abs().max() < 1e-12
    torch.testing.assert_close(delta.norm(dim=-1), swap_delta(h, R).norm(dim=-1))
    assert (swap_delta(h, V) @ A.T).abs().max() > 0.1     # it was not orthogonal before


def test_clamp_holds_the_named_coordinates_and_keeps_the_rest():
    g = _gen(4)
    d = 30
    T = torch.randn(5, d, generator=g, dtype=torch.float64)          # clamped directions
    Q = orthonormal_basis(T)
    clean = torch.randn(4, d, generator=g, dtype=torch.float64)
    h = clean + torch.randn(4, d, generator=g, dtype=torch.float64)
    out = clamp_to(h, Q, clean)
    P = torch.linalg.pinv(T.T)                                        # coordinates V_T^+ h
    torch.testing.assert_close(out @ P.T, clean @ P.T)
    torch.testing.assert_close(project_off(out, Q), project_off(h, Q))
    # an edit followed by the clamp: still the clean coordinates
    V = unit_rows(torch.randn(2, d, generator=g, dtype=torch.float64))
    out2 = apply_edit(h, LayerEdit(V=V, clamp_Q=Q, clean=clean))
    torch.testing.assert_close(out2 @ P.T, clean @ P.T)


def test_orthonormal_basis_drops_dependent_rows():
    g = _gen(5)
    A = torch.randn(3, 20, generator=g, dtype=torch.float64)
    A = torch.cat([A, A[:1] * 2.0])
    Q = orthonormal_basis(A)
    assert Q.shape == (20, 3)
    torch.testing.assert_close(Q.T @ Q, torch.eye(3, dtype=torch.float64))


def test_unique_part_is_orthogonal_to_the_excluded_words():
    g = _gen(6)
    D = unit_rows(torch.randn(2, 16, generator=g))
    E = unit_rows(torch.randn(3, 16, generator=g))
    U = unique_part(D, E)
    assert (U @ E.T).abs().max() < 1e-5
    torch.testing.assert_close(U.norm(dim=-1), torch.ones(2))


def test_onset_windows_and_sustained_rule():
    w = onset_windows(32)
    assert w[0] == list(range(0, 6)) and w[1] == list(range(3, 9))
    assert w[-2] == list(range(24, 30)) and w[-1] == list(range(27, 32))
    assert len(w) == 10
    assert sustained([0.1, 0.6, 0.2, 0.7, 0.9]) == 3
    assert sustained([0.6, 0.6]) == 0
    assert sustained([0.6, 0.4]) is None


def test_match_rules():
    assert match("**Salzburg**.", ["Salzburg"])
    assert match("S", ["S"]) and not match("Salzburg", ["S"])
    assert match("Ice hockey", ["hockey", "ice hockey"])
    assert match("8 legs", ["Eight", "8"])
    assert not match("Austria", ["Australia"])


def _gpt2():
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained("openai-community/gpt2").eval()
    tok = AutoTokenizer.from_pretrained("openai-community/gpt2")
    return model, tok


def test_hooks_on_gpt2_clamp_edit_and_restore():
    model, tok = _gpt2()
    blocks = model.transformer.h
    ids = tok("The capital of France is the city of")["input_ids"]
    n = len(ids)
    x = torch.tensor([ids])
    run = lambda: model(x)  # noqa: E731
    with torch.no_grad():
        clean_logits = model(x).logits[0, -1]
    clean = record(blocks, [4, 6], run)
    a, b = tok(" Paris")["input_ids"][0], tok(" Rome")["input_ids"][0]
    W = model.lm_head.weight.detach()
    V = unit_rows(W[[a, b]].float())
    T = W[[a, b, tok(" London")["input_ids"][0]]].float()
    Q = orthonormal_basis(T)
    # clamping to the clean run's own values changes nothing
    with torch.no_grad(), editing(blocks, {6: LayerEdit(clamp_Q=Q, clean=clean[6])}, n):
        same = model(x).logits[0, -1]
    torch.testing.assert_close(same, clean_logits, atol=1e-4, rtol=1e-4)
    # a swap at layer 4, then a clamp at layer 6: layer 6's output keeps the clean
    # coordinates on T, though the swap changed the residual
    edits = {4: LayerEdit(V=V), 6: LayerEdit(clamp_Q=Q, clean=clean[6])}
    with editing(blocks, edits, n):
        edited = record(blocks, [4, 6], run)
    P = torch.linalg.pinv(T.T)
    torch.testing.assert_close(edited[6] @ P.T, clean[6] @ P.T, atol=1e-3, rtol=1e-4)
    assert (edited[6] - clean[6]).norm() > 1.0
    assert (edited[4] - clean[4]).norm() > 1.0
    # hooks are removed afterwards
    with torch.no_grad():
        after = model(x).logits[0, -1]
    torch.testing.assert_close(after, clean_logits)


def test_edits_leave_positions_after_the_prompt_alone():
    model, tok = _gpt2()
    blocks = model.transformer.h
    ids = tok("The capital of France is")["input_ids"]
    n = len(ids)
    full = torch.tensor([ids + tok(" Paris")["input_ids"]])
    W = model.lm_head.weight.detach()
    V = unit_rows(W[[11, 22]].float())
    clean = record(blocks, [5], lambda: model(full))
    with editing(blocks, {5: LayerEdit(V=V)}, n):
        out = record(blocks, [5], lambda: model(full))
    # the hooked block's own output after the prompt is not edited
    torch.testing.assert_close(out[5][n:], clean[5][n:], atol=1e-4, rtol=1e-4)
    expect = clean[5][:n] + swap_delta(clean[5][:n], V)
    torch.testing.assert_close(out[5][:n], expect, atol=1e-3, rtol=1e-4)


def test_removing_projects_out_at_the_given_positions():
    model, tok = _gpt2()
    blocks = model.transformer.h
    ids = tok("The capital of France is the city of")["input_ids"]
    x = torch.tensor([ids])
    W = model.lm_head.weight.detach()
    Q = orthonormal_basis(W[[tok(" Paris")["input_ids"][0]]].float())
    clean = record(blocks, [3], lambda: model(x))
    with removing(blocks, {3: Q}, (2, len(ids))):
        out = record(blocks, [3], lambda: model(x))
    torch.testing.assert_close(out[3][:2], clean[3][:2])
    assert (out[3][2:] @ Q).abs().max() < 1e-3


def test_answer_probs_match_manual_teacher_forcing():
    model, tok = _gpt2()
    prompt = tok("The capital of France is")["input_ids"]
    rows = [("Paris", tok(" Paris")["input_ids"]), ("Rome", tok(" Rome")["input_ids"]),
            ("Rome", tok(" Roma")["input_ids"])]
    P = answer_probs(model, prompt, rows, pad_id=0)
    @torch.no_grad()
    def p(t):
        if True:
            lp = model(torch.tensor([prompt + t])).logits[0].float().log_softmax(-1)
            return float(sum(lp[len(prompt) - 1 + j, tt] for j, tt in enumerate(t)).exp())
    np.testing.assert_allclose(P["Paris"], p(rows[0][1]), rtol=1e-4)
    np.testing.assert_allclose(P["Rome"], p(rows[1][1]) + p(rows[2][1]), rtol=1e-4)
