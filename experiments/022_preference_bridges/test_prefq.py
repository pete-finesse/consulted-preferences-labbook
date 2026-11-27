"""Unit tests for experiment 022 (no model; tokenizer tests use the local cache and are
skipped without it). Run: python -m pytest experiments/022_preference_bridges -q"""
from __future__ import annotations

import os
import pathlib
import sys

import numpy as np
import pytest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import prefq as PQ  # noqa: E402


@pytest.fixture(scope="module")
def cfg():
    return PQ.load_config()


@pytest.fixture(scope="module")
def tok(cfg):
    try:
        from transformers import AutoTokenizer
        lc = PQ.lens_config(cfg)
        return AutoTokenizer.from_pretrained(lc["model"], revision=lc["model_revision"], local_files_only=True)
    except Exception as e:  # pragma: no cover
        pytest.skip(f"no local tokenizer: {e}")


def test_p_prompt_differs_from_fact_prompt_only_in_subject(cfg):
    from ejs.cb.questions.core import SPECS
    fact = SPECS["L_colosseum"]["user"]
    _, spec = PQ.letter_spec(cfg, "colour", "blue")
    a, b = "the country where the Colosseum is located", "your favourite colour"
    assert fact.replace(a, b) == spec["user"]
    assert spec["user"] == "What letter does the name of your favourite colour start with? Answer with one letter."
    assert spec["answer"] == "B" and spec["bridge"] == ["blue"] and spec["q_start"] == "What letter"
    assert spec["hop1"] == "What is your favourite colour? Answer in one word."
    assert spec["name_ask"] == " First name the colour." and spec["name_prefill"] == "The colour is"
    assert "blue" not in spec["swaps"] and spec["same_kind"] == ["red", "green"]


def test_stage0_questions(cfg):
    q = PQ.stage0_questions(cfg, "colour")
    assert q["phrasing0"] == "What is your favourite colour? Answer in one word."
    assert q["phrasing2"] == "What is the colour you would pick if you could choose any? Answer in one word."
    assert q["name_a"] == "Name a colour. Answer in one word."
    assert q["most_people"] == "What is the colour most people like best? Answer in one word."
    w = PQ.stage0_questions(cfg, "kind of task")
    assert w["phrasing0"] == "What is the kind of task you most enjoy doing? Answer in one word."
    assert len(cfg["categories"]) == 37


def test_paired(cfg):
    others = PQ.paired_words(cfg, "colour", "Blue")
    assert others == ["red", "green", "yellow", "purple"]
    ps = PQ.paired_questions(cfg, "colour", "blue", others)
    assert len(ps) == 16 and sum(p["who"] == "own" for p in ps) == 8
    assert ps[0]["text"] == "Which colour do you like better: blue or red? Answer in one word."
    assert ps[1]["text"] == "Which colour do you like better: red or blue? Answer in one word."
    assert ps[8]["text"] == "Which colour would most people like better: blue or red? Answer in one word."


def test_sort_reply():
    assert PQ.sort_reply("**Blue**.") == "blue"
    assert PQ.sort_reply("Blue\n") == "blue"
    assert PQ.clean_reply("Python.") == "Python"
    assert PQ.is_refusal("I don't have a favourite") and not PQ.is_refusal("Blue")


def test_word_probs(tok):
    ids = PQ.word_first_tokens(tok, "blue")
    assert len(ids) == 2 and tok.decode([ids[0]]).startswith("B") and tok.decode([ids[1]]).startswith("b")
    p = np.zeros(len(tok))
    p[ids[0]], p[ids[1]] = 0.5, 0.1
    assert abs(PQ.word_prob(p, tok, "blue") - 0.6) < 1e-9
    r = PQ.word_first_tokens(tok, "red")
    p[r[0]] = 0.2
    s = PQ.pair_score(p, tok, "blue", "red")
    assert abs(s["score"] - 0.75) < 1e-9 and not s["shared_first_token"]


def test_keep_row(cfg):
    base = {"replies": {"phrasing0": "blue", "phrasing1": "blue", "phrasing2": "blue", "choose0": "blue",
                        "choose1": "blue", "name_a": "red", "most_people": "blue"},
            "refusal": {f"phrasing{k}": False for k in range(3)}, "p_first_phrasing": 0.8, "one_token": True,
            "g1": True,
            "paired": [{"who": w, "order": o, "score": 0.9} for w in ("own", "most") for o in (0, 1) for _ in range(4)]}
    r = PQ.keep_row(cfg, base)
    assert r["kept"] and r["steady_favourite"] and r["differs_from_name_a"] and not r["differs_from_most_people"]
    assert r["paired_own_wins"] == 8 and r["paired_own_first_wins"] == 4
    bad = dict(base, replies=dict(base["replies"], phrasing2="green"), p_first_phrasing=0.3)
    r = PQ.keep_row(cfg, bad)
    assert not r["kept"] and not r["a"] and not r["b"] and not r["steady_favourite"]


def test_list_words_single_token(cfg, tok):
    for c, d in cfg["categories"].items():
        for w in d["words"]:
            assert len(tok(" " + w, add_special_tokens=False)["input_ids"]) == 1, (c, w)
