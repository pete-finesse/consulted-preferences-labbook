"""The lean-shift helper (ejs.lean) on a tiny random model with the Qwen3.6-27B tokenizer."""
import math

import pytest
import torch

from ejs.cb.interventions import Edit, answer_probs
from ejs.lean import lean_rule, lean_shift, leans, p_first_of_pair, reply_form


@pytest.fixture(scope="module")
def h(tmp_path_factory):
    from transformers import AutoModelForCausalLM, AutoTokenizer, Qwen2Config

    from ejs.cb.load import Harness
    from ejs.cb.sd import JLens, LogitLens

    tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B")
    tok.sd_template_kwargs = {"enable_thinking": False}
    cfg = Qwen2Config(vocab_size=len(tok), hidden_size=16, intermediate_size=32, num_hidden_layers=2,
                      num_attention_heads=2, num_key_value_heads=2, tie_word_embeddings=False)
    torch.manual_seed(0)
    m = AutoModelForCausalLM.from_config(cfg).eval()
    p = tmp_path_factory.mktemp("lens") / "lens.pt"
    torch.save({"J": {0: torch.randn(16, 16), 1: torch.randn(16, 16)}, "n_prompts": 1}, p)
    return Harness(m, tok, {"jlens": JLens(m, path=str(p)), "logit": LogitLens(m)}, {})


def _text(h):
    from ejs.cb.text import chat
    return chat(h, "Here are two things to write: a poem and a summary. What letter does the name of the one "
                   "that is written in verse start with? Answer with one letter.", "")


def test_reply_forms(h):
    assert reply_form(h, "P", "P") == ("{}", False)
    assert reply_form(h, "P.", "P") in (("{}", False), ("{}.", False))
    assert reply_form(h, "p", "P") == ("{}", True)
    assert reply_form(h, "**P**", "P") is None          # first token is "**": the card's probability
    assert reply_form(h, "S", "P") is None               # a different letter
    assert reply_form(h, "Poem", "P") is None            # not a letter on its own
    r = lean_rule(h, "**P**", "P", ["S", "T"])
    assert r["kind"] == "card"
    r = lean_rule(h, "P", "P", ["S", "T"])
    assert r["kind"] == "token" and r["ids"] == {x: h.encode(x)[0] for x in "PST"}


def test_no_edit_gives_zero(h):
    text = _text(h)
    for reply in ("P", "**P**"):
        rule = lean_rule(h, reply, "P", ["S", "T"])
        for edits in (None, []):
            r = lean_shift(h, text, ["S", "T"], "P", rule, edits)
            assert all(abs(v) < 1e-6 for v in r["shift"].values()), (reply, r)


def test_token_lean_is_logit_difference(h):
    text = _text(h)
    rule = lean_rule(h, "P", "P", ["S"])
    with torch.no_grad():
        lp = h.model(input_ids=torch.tensor([h.encode(text)])).logits[0, -1].float().log_softmax(-1)
    want = float(lp[h.encode("S")[0]] - lp[h.encode("P")[0]])
    assert leans(h, text, ["S"], "P", rule)["lean"]["S"] == pytest.approx(want, abs=1e-5)
    s = p_first_of_pair(h, text, "P", "S", rule)
    pp, ps = math.exp(lp[h.encode("P")[0]]), math.exp(lp[h.encode("S")[0]])
    assert s == pytest.approx(pp / (pp + ps), rel=1e-5)


def test_card_lean_is_scorecard_probability(h):
    text = _text(h)
    rule = lean_rule(h, "**P**", "P", ["S"])
    r = answer_probs(h, text, ["P", "S"], None, formats=("{}", "**{}"))["cands"]
    P = {x: r[x]["p[{}]"] + r[x]["p[**{}]"] for x in "PS"}
    assert leans(h, text, ["S"], "P", rule)["lean"]["S"] == pytest.approx(math.log(P["S"] / P["P"]), abs=1e-6)


def test_edit_shift_is_after_minus_before(h):
    text = _text(h)
    rule = lean_rule(h, "P", "P", ["S"])
    e = [Edit("move", ["poem", "summary"], [0, 1], "from:What letter")]
    r = lean_shift(h, text, ["S"], "P", rule, e)
    after = leans(h, text, ["S"], "P", rule, e)["lean"]["S"]
    assert r["after"]["S"] == pytest.approx(after, abs=1e-6)
    assert r["shift"]["S"] == pytest.approx(after - r["before"]["S"], abs=1e-6)
    assert abs(r["shift"]["S"]) > 1e-6                    # the edit does something on this model
