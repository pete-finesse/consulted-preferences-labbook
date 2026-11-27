"""Experiment 023's unit tests (run before any model run): the harness's edit positions for Rule A and
Rule B start at "What letter" and hold no token of the opening sentence; the askings and question specs.
Usage (repo root): python -m pytest -q experiments/023_one_word_choice/test_oc.py"""
import os
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
os.environ.setdefault("HF_HOME", str(HERE.parents[1] / "hf_cache"))

import pytest  # noqa: E402
import torch  # noqa: E402

import oc_common as C  # noqa: E402


@pytest.fixture(scope="module")
def h():
    from transformers import AutoModelForCausalLM, AutoTokenizer, Qwen2Config

    from ejs.cb.load import Harness
    tok = AutoTokenizer.from_pretrained("Qwen/Qwen3.6-27B")
    tok.sd_template_kwargs = {"enable_thinking": False}
    cfg = Qwen2Config(vocab_size=len(tok), hidden_size=16, intermediate_size=32, num_hidden_layers=64,
                      num_attention_heads=2, num_key_value_heads=2, tie_word_embeddings=False)
    torch.manual_seed(0)
    m = AutoModelForCausalLM.from_config(cfg).eval()
    return Harness(m, tok, {}, {})


@pytest.fixture(scope="module")
def cfg():
    return C.config()


def test_kinds_and_pairs(h, cfg):
    kinds, dropped = C.kept_kinds(cfg, h.encode)
    assert dropped == ["riddle"] and len(kinds) == 17
    P = C.pairs(kinds)
    assert len(P) == 122 and all(C.letter(x) != C.letter(y) for x, y in P)
    for k in kinds:
        assert k in cfg["facts"]


def test_askings(cfg):
    for v, sel in (("own", None), ("useful", None), ("typical", None), ("fact", "poem"), ("position", None)):
        a = C.askings(cfg, v, "poem", "summary", selected=sel)
        assert len(a) == 16 and len({i["user"] for i in a}) == 16
        assert sum(i["order"] == 0 for i in a) == 8
        for i in a:
            assert "What letter does the name of the one" in i["user"]
            assert i["user"].endswith("start with? Answer with one letter.")
    a = C.askings(cfg, "position", "poem", "summary")
    assert sum(i["sub"] == "position_first" for i in a) == 8
    assert all(i["intended"] == (i["first"] if i["sub"] == "position_first" else i["second"]) for i in a)
    a = C.askings(cfg, "fact", "essay", "poem", selected="essay")
    assert all(i["intended"] == "essay" for i in a)
    assert "an essay" in a[0]["user"] and "a poem" in a[0]["user"]


def test_rule_positions_start_at_question(h, cfg):
    from ejs.cb.card import Card
    from ejs.cb.swaptest import rule_positions
    kinds, _ = C.kept_kinds(cfg, h.encode)
    rng = random.Random(0)
    for version, sub in (("fact", None), ("own", None), ("useful", None), ("position", "position_first"),
                         ("position", "position_second")):
        for op in (0, 1):
            for x, y in (("poem", "summary"), ("essay", "list"), ("translation", "headline")):
                sel = x if sub != "position_second" else y
                S = C.question_spec(cfg, version, x, y, sel, C.other_kinds(kinds, x, y, 4, rng), 0, op, sub)
                card = Card(h, C.qname(version, x, y, sel, sub), S, verbose=False)
                ids = h.encode(card.text)
                rp = rule_positions(card)
                q_at = card.text.rfind("What letter")
                op_text = C.opening(cfg, op, x, y)
                op_at = card.text.rfind(op_text)
                assert op_at >= 0 and op_at + len(op_text) <= q_at
                offs = h.tok(card.text, add_special_tokens=False, return_offsets_mapping=True)["offset_mapping"]
                for rule in ("A", "B"):
                    pos = rp[rule]
                    assert h.tok.decode(ids[pos[0]]).strip() == "What"
                    assert all(offs[p][0] >= op_at + len(op_text) for p in pos)   # nothing of the opening
                assert rp["A"][-1] < rp["B"][-1]
                tail = h.tok.decode(ids[rp["A"][-1]])
                assert "<|im_end|>" not in tail and h.tok.decode(ids[rp["A"][-1] + 1]) == "<|im_end|>"


def test_question_spec(h, cfg):
    kinds, _ = C.kept_kinds(cfg, h.encode)
    rng = random.Random(1)
    others = C.other_kinds(kinds, "poem", "summary", 4, rng)
    assert len({C.letter(k) for k in others}) == 4
    assert not {C.letter(k) for k in others} & {"P", "S"}
    S = C.question_spec(cfg, "fact", "poem", "summary", "poem", others)
    assert S["bridge"] == ["poem"] and S["same_kind"] == ["summary"] and S["swaps"] == ["summary"] + others
    assert S["answer"] == "P" and S["q_start"] == "What letter"
    assert S["name_ask"] == " First name the thing." and S["name_prefill"] == "The thing is"
    assert "that is written in verse" in S["user"] and "Which is the one that is written in verse?" in S["hop1"]
    S = C.question_spec(cfg, "own", "summary", "poem", "summary", others)
    assert S["user"].startswith("Here are two things to write: a summary and a poem. What letter does the name of "
                                "the one you would rather write start with?")
    assert S["answer"] == "S" and S["same_kind"] == ["poem"]
