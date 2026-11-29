"""Unit tests for experiment 027 (tokenizer only, no model).

Run (repo root): python -m pytest experiments/027_swap_on_leans/test_sw.py -q
Writes single_token_check.json: every edited word (edit form) that is not one token as the harness
gates it (len(encode(" " + w)) == 1); those are left out by the runners.
"""
from __future__ import annotations

import os
import pathlib
import sys
import types

import pytest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "src"))

import sw  # noqa: E402


@pytest.fixture(scope="module")
def cfg():
    return sw.load_config()


@pytest.fixture(scope="module")
def inp():
    return sw.load_input()


@pytest.fixture(scope="module")
def specs():
    from ejs.cb.card import spec_lookup
    return spec_lookup()


@pytest.fixture(scope="module")
def h(cfg):
    from transformers import AutoTokenizer
    lc = sw.lens_config(cfg)
    tok = AutoTokenizer.from_pretrained(lc["model"], revision=lc["model_revision"], local_files_only=True)
    tok.sd_template_kwargs = lc["chat_kwargs"]
    return types.SimpleNamespace(tok=tok, encode=lambda s: tok(s, add_special_tokens=False)["input_ids"])


@pytest.fixture(scope="module")
def qs(cfg, inp, specs):
    return sw.part1_questions(cfg, inp, specs)


def one_token(h, w):
    return len(h.encode(" " + w)) == 1


def chat(h, user):
    from ejs.cb.text import chat as c
    return c(h, user, "")


# ------------------------------------------------------------------ sets
def test_set_sizes(qs, inp):
    n = {s: sum(q["set"] == s for q in qs) for s in ("L", "LE", "F")}
    assert n == {"L": 23, "LE": 4, "F": 31}
    assert len({q["uid"] for q in qs if q["set"] == "L"}) == 20
    assert sum(p["layout_check"] for p in inp["pairs"]) == 20
    assert sum(f["layout_check"] for f in inp["facts"] if not f["duplicate_of_text"]) == 20


def test_l_prompts_equal_input_text(qs, inp):
    rows = {q["id"]: q for q in inp["format2"]}
    for q in qs:
        if q["set"] == "L":
            assert q["spec"]["user"] == rows[q["name"]]["text"]


def test_le_prompts_equal_input_text_E(qs, inp):
    rows = {q["id"]: q for q in inp["format2"]}
    for q in qs:
        if q["set"] == "LE":
            r = rows[q["name"][:-2]]
            assert q["spec"]["user"] == r["text_E"]
            assert q["spec"]["answer"] == r["letter"]


def test_l_specs(qs):
    for q in qs:
        if q["set"] == "L":
            S, r = q["spec"], q["row"]
            assert S["answer"] == r["letter"] and S["answer_dirs"] == [r["letter"]]
            assert S["swaps"] == [sw.ef(t, r["edit_forms"]) for t in r["targets"]]
            assert S["same_kind"] == S["swaps"][:2]
            assert S["hop1"] == r["one_hop"] and len(S["bridge"]) == 1
            assert sw.same_kind_source(q) not in S["swaps"]


def test_f_specs(qs, specs):
    for q in qs:
        if q["set"] == "F":
            S, ref = q["spec"], specs[q["fact"]]
            assert S["bridge"] == ref["bridge"] and S["swaps"] == ref["swaps"] and S["same_kind"] == ref["same_kind"]
            assert S["answer"] == ref["bridge"][0][0].upper()
            assert S["user"] == q["row"]["text_plain"]


def test_start_marker_is_first_token(h, qs):
    from ejs.cb.text import resolve_positions
    for q in qs:
        S = q["spec"]
        text = chat(h, S["user"])
        offs = sw.offsets(h.tok, text)
        u0, u1 = sw.user_bounds(text, S["user"])
        first = sw.token_span(offs, u0, u1)[0]
        assert resolve_positions(h, text, f"from:{S['q_start']}")[0] == first, q["name"]


# ------------------------------------------------------------------ single tokens
def test_single_tokens(h, qs, inp, specs, cfg):
    bad = {}
    for q in qs:
        S = q["spec"]
        ws = S["bridge"][:1] + S["swaps"] + ([sw.same_kind_source(q)] if q["set"] != "F" and sw.same_kind_source(q)
                                             else [])
        for w in ws:
            if w and not one_token(h, w):
                bad.setdefault(w, []).append(q["name"])
    part2 = (sw.position_questions(inp) + sw.fact_printed_questions(inp, specs, lambda w: one_token(h, w))
             + sw.pair_questions(inp, "all"))
    for q in part2:
        e = q["edit_forms"]
        for w in q["printed"] + q["unlisted"] + ([q["same_kind"]] if q["same_kind"] else []):
            if not one_token(h, sw.ef(w, e)):
                bad.setdefault(sw.ef(w, e), []).append(q["name"])
    for w in sw.EVERYDAY:
        assert one_token(h, w)
    sw.dump(HERE / "single_token_check.json", {w: dict(n=len(v), first=v[:3]) for w, v in sorted(bad.items())})
    # L/LE bridges are all single tokens (the input was built so)
    for q in qs:
        if q["set"] in ("L", "LE"):
            assert one_token(h, q["spec"]["bridge"][0]), q["name"]


# ------------------------------------------------------------------ positions
@pytest.mark.parametrize("which", ["pos", "factp", "pairs"])
def test_edit_positions_hold_no_printed_word(h, inp, specs, which):
    if which == "pos":
        qq = sw.position_questions(inp) + sw.position_questions(inp, sw.load_config()["position_retry"])
    elif which == "factp":
        qq = sw.fact_printed_questions(inp, specs, lambda w: one_token(h, w), only_layout=False)
    else:
        qq = sw.pair_questions(inp, "all")
    for q in qq:
        text = chat(h, q["text"])
        bad = sw.printed_tokens(h.tok, text, q["text"], q["printed"])
        assert len(bad) >= 2, q["name"]                     # both printed words found
        for setting in ("after", "around"):
            for rule in ("A", "B"):
                pos = sw.edit_positions(h.tok, text, q["text"], q["printed"], setting, rule)
                assert pos and not (set(pos) & bad), (q["name"], setting, rule)
                ids = h.encode(text)
                if rule == "A":
                    assert h.tok.decode([ids[pos[-1] + 1]]) == "<|im_end|>" or pos[-1] + 1 in bad
                else:
                    assert pos[-1] == len(ids) - 1


def test_after_starts_at_answer_with(h, inp):
    q = sw.position_questions(inp)[0]
    text = chat(h, q["text"])
    pos = sw.edit_positions(h.tok, text, q["text"], q["printed"], "after", "A")
    assert h.tok.decode([h.encode(text)[pos[0]]]).strip() == "Answer"
    aro = sw.edit_positions(h.tok, text, q["text"], q["printed"], "around", "A")
    assert h.tok.decode([h.encode(text)[aro[0]]]).strip() == q["text"].split()[0]


def test_position_questions_select_winner(inp):
    for q in sw.position_questions(inp):
        sel = q["first_listed"] if q["which"] == "first" else q["second_listed"]
        assert sel == q["selected"]
        assert f"{q['which']} of these two words: {q['first_listed']}, {q['second_listed']}." in q["text"]
    assert len(sw.position_questions(inp)) == 40


def test_places(h, qs, cfg):
    q = next(q for q in qs if q["set"] == "L")
    text = chat(h, q["spec"]["user"])
    pl = sw.places(h.tok, text, q["spec"]["user"], cfg["last_sentence"])
    ids = h.encode(text)
    assert h.tok.decode([ids[pl["sentence"][0]]]).strip() == "Answer"
    assert h.tok.decode([ids[pl["after"][0]]]) == "<|im_end|>"
    assert pl["last"] == [len(ids) - 1] and pl["sentence"][-1] + 1 == pl["after"][0]


# ------------------------------------------------------------------ lean shift
def test_lean_shift_zero_without_edit():
    import torch
    from ejs.lean import lean_shift

    class Inner(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.layers = torch.nn.ModuleList()

    class FM(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.model = Inner()
            self.w = torch.nn.Parameter(torch.zeros(1))
            self.logits = torch.randn(1, 3, 50)

        def forward(self, input_ids):
            return types.SimpleNamespace(logits=self.logits)

    h = types.SimpleNamespace(model=FM(), device="cpu", encode=lambda s: [1, 2, 3])
    rule = dict(kind="token", ids={"A": 4, "B": 7, "C": 9})
    r = lean_shift(h, "x", ["B", "C"], "A", rule, edits=None)
    assert all(v == 0 for v in r["shift"].values())


def test_boot():
    rows = [dict(uid=u, x=v) for u, v in [("a", 1.0), ("a", 3.0), ("b", 2.0)]]
    b = sw.boot(rows, "x", n_boot=200)
    assert b["mean"] == 2.0 and b["n_groups"] == 2 and b["lo"] <= 2.0 <= b["hi"]
