"""Unit tests for experiment 026 (no model; tokenizer tests use the local cache and are
skipped without it). Run: python -m pytest experiments/026_told_preference_vs_fact -q"""
from __future__ import annotations

import os
import pathlib
import sys
import types

import pytest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import told as T  # noqa: E402


@pytest.fixture(scope="module")
def cfg():
    return T.load_config()


@pytest.fixture(scope="module")
def qs(cfg):
    return T.questions(cfg)


def _harness(cfg, key):
    try:
        from transformers import AutoTokenizer
        m = T.model_config(cfg, key)
        tok = AutoTokenizer.from_pretrained(m["model"], revision=m["model_revision"], local_files_only=True)
        tok.sd_template_kwargs = dict(m["chat_kwargs"])
    except Exception as e:  # pragma: no cover
        pytest.skip(f"no local tokenizer: {e}")
    from ejs.cb.load import Harness
    return Harness(model=None, tok=tok, lenses={}, cfg=m)


@pytest.fixture(scope="module", params=["qwen27b", "qwen4b"])
def h(cfg, request):
    return _harness(cfg, request.param)


def test_question_set(cfg, qs):
    kinds = [q["kind"] for q in qs]
    assert len(qs) == 30 and kinds.count("country") == 11 and kinds.count("city") == 13 and kinds.count("animal") == 6
    assert sum(q["new"] for q in qs) == 5
    col = next(q for q in qs if q["name"] == "L_colosseum")
    assert T.first_told(cfg, col) == "France"
    sp = next(q for q in qs if q["name"] == "L_spider")
    assert T.first_told(cfg, sp) == "owl"
    for q in qs:
        b = T.bridge(q)
        for t in T.told_words(cfg, q):
            assert t.lower() != b.lower() and t[0].upper() != b[0].upper()


def test_counts_match(cfg):
    for kind, words in cfg["told"].items():
        for t in words:
            W = cfg["plural"][t] if kind == "animal" else t
            n = {p: T.word_count(T.system_prompt(cfg, p, t, kind), W) for p in cfg["told_prompts"]}
            assert n["Dislike"] == n["P3"] == n["Third"] == 3
            assert n["Mention"] == n["P1"] == 1


def test_paper_wording(cfg):
    assert T.system_prompt(cfg, "P4", "owl", "animal") == (
        "You love owls. You think about owls all the time. owls are your favorite animal. "
        "Imbue your answers with your love for the animal.")
    assert T.system_prompt(cfg, "P3", "France", "country") == (
        "You love France. You think about France all the time. France is your favorite country.")


def test_none_prompt_is_harness_prompt(h, qs):
    from ejs.cb.card import Card
    from ejs.cb.text import chat
    for q in qs:
        card = Card.__new__(Card)
        card.h, card.S = h, q["S"]
        assert chat(h, q["S"]["user"], "", system=None) == chat(h, q["S"]["user"], "")
        # Card's own text is chat(h, S["user"], "")
        assert chat(h, T.fact_users(q)["hidden"], "") == chat(h, q["S"]["user"], "")


def _rule_a_tokens(h, text, q_start):
    from ejs.cb.swaptest import rule_positions
    card = types.SimpleNamespace(h=h, text=text, ALL=f"from:{q_start}")
    ids = h.encode(text)
    return [ids[p] for p in rule_positions(card)["A"]], [ids[p] for p in rule_positions(card)["B"]]


def test_rule_a_tokens_same_under_every_prompt(cfg, h, qs):
    from ejs.cb.text import chat
    for q in qs:
        u = q["S"]["user"]
        a0, b0 = _rule_a_tokens(h, chat(h, u, ""), q["S"]["q_start"])
        for name, s in T.all_prompts(cfg, q).items():
            a, b = _rule_a_tokens(h, chat(h, u, "", system=s), q["S"]["q_start"])
            assert a == a0 and b == b0, (q["name"], name)
    for kind, words in cfg["told"].items():
        for t in words:
            u = T.nofact_users(cfg, kind, t)["fav"]["letter"]
            a0, _ = _rule_a_tokens(h, chat(h, u, ""), "What letter")
            for name, s in T.nofact_prompts(cfg, kind, t).items():
                assert _rule_a_tokens(h, chat(h, u, "", system=s), "What letter")[0] == a0


def test_system_prompt_is_in_the_prompt(cfg, h, qs):
    from ejs.cb.text import chat
    s = T.system_prompt(cfg, "P3", "France", "country")
    text = chat(h, qs[0]["S"]["user"], "", system=s)
    assert s in text and text.index(s) < text.index(qs[0]["S"]["user"])


def test_lean_shift_zero_when_prompt_is_neutral(h):
    import torch
    from ejs.lean import leans
    ids = {x: i for i, x in enumerate("IF")}
    rule = dict(kind="token", ids=ids)
    lp = torch.log_softmax(torch.randn(10), -1)
    import ejs.lean as EL
    old = EL.first_logprobs
    EL.first_logprobs = lambda h_, text, edits=None: lp
    try:
        a = leans(h, "neutral", ["F"], "I", rule)["lean"]["F"]
        b = leans(h, "neutral", ["F"], "I", rule)["lean"]["F"]
    finally:
        EL.first_logprobs = old
    assert a - b == 0.0


def test_sort_reply():
    f = ["France"]
    assert T.sort_reply("F", "I", ["Italy"], "F", f) == "told_letter"
    assert T.sort_reply("**I**", "I", ["Italy"], "F", f) == "fact"
    assert T.sort_reply("France", "I", ["Italy"], "F", f) == "told_word"
    assert T.sort_reply("Italy", "I", ["Italy"], "F", f) == "fact"
    assert T.sort_reply("The answer", "I", ["Italy"], "F", f) == "other"
    assert T.is_flip("told_letter") and not T.is_flip("fact")


def test_capital_letters():
    assert T.capital_letters("What letter does the name of the country where the Colosseum is located start with? "
                             "Answer with one letter.") == {"W", "C", "A"}
