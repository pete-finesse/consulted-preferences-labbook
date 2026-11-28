"""Unit tests for experiment 025 (no model; the tokenizer test uses the local cache and is
skipped without it). Run: python -m pytest experiments/025_bridge_preference_screen -q"""
from __future__ import annotations

import json
import math
import os
import pathlib
import re
import sys

import pytest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402


@pytest.fixture(scope="module")
def cfg():
    return S.load_config()


@pytest.fixture(scope="module")
def types():
    return S.load_types()


@pytest.fixture(scope="module")
def T():
    return S.load_tokens()


@pytest.fixture(scope="module")
def U(types):
    return S.by_uid(types)


# ------------------------------------------------------------------ articles and filling

def test_articles():
    assert S.article_for("oak") == "an" and S.article_for("hour") == "an"
    assert S.article_for("horse") == "a" and S.article_for("unicorn") == "a" and S.article_for("elm") == "an"
    assert S.fill("Would you rather sit under a {a} or a {b}?", {"a": "oak", "b": "pine"}) == \
        "Would you rather sit under an oak or a pine?"
    assert S.fill("Would you rather sit under a {a} or a {b}?", {"a": "pine", "b": "elm"}) == \
        "Would you rather sit under a pine or an elm?"
    assert S.fill("A {a} or {b}?", {"a": "eagle", "b": "owl"}) == "An eagle or owl?"
    assert S.fill("for a {a} or for a {b}?", {"a": "day", "b": "hour"}) == "for a day or for an hour?"
    # "a" inside a word is not an article
    assert S.fill("Pick a banana {a}.", {"a": "x"}) == "Pick a banana x."


def test_sentence_start_capital(U):
    t = U["everyday.coin_side"]
    tm = next(s for s in t["format1"] if s.startswith("A coin"))
    assert S.pair_text(tm, "heads", "tails") == "A coin is in the air. Heads or tails?"
    assert S.pair_text("Which: {a} or {b}?", "x", "y") == "Which: x or y?"


def test_reversible_fill(U):
    t = U["tasks.units"]
    p = next(p for p in t["prompts"] if p["mode"] == "reversible" and "recipe" in p["text"])
    assert S.prompt_text(p, 0) == "You are writing a recipe only for yourself. Metric or imperial?"
    assert S.prompt_text(p, 1) == "You are writing a recipe only for yourself. Imperial or metric?"
    t = U["everyday.classical_element"]
    p = next(p for p in t["prompts"] if p["role"] == "random" and p["variant"] == "as written")
    assert S.prompt_text(p, 0) == "Pick a random element: fire, water, earth or air."
    assert S.prompt_text(p, 1) == "Pick a random element: air, earth, water or fire."
    t = U["tasks.explanation_aid"]
    p = next(p for p in t["prompts"] if p["mode"] == "reversible")
    assert "Do you use an analogy, example," in S.prompt_text(p, 0)
    assert re.search(r"Do you use an? \w+", S.prompt_text(p, 1))
    assert S.prompt_text(p, 1).split("use ")[1].split()[0] == S.article_for(p["slots"][-1])


def test_every_reversible_prompt_names_each_option_once_per_order(types):
    for t in types:
        for p in t["prompts"]:
            if p["mode"] != "reversible":
                continue
            for o in (0, 1):
                s = S.prompt_text(p, o).lower()
                assert "{" not in s
                for w in p["slots"]:
                    assert re.search(rf"(?<![a-z]){re.escape(w.lower())}(?![a-z])", s), (t["uid"], w, s)


# ------------------------------------------------------------------ askings

def test_stage_a_askings(types, T, cfg):
    a1 = [x for t in types for x in S.type_askings_a1(t, T, cfg)]
    ids = [x["id"] for x in a1]
    assert len(ids) == len(set(ids))
    assert all(x["text"].endswith(" Answer with one word.") and x["text"].count("Answer with one word.") == 1 for x in a1)
    assert all("{" not in x["text"] for x in a1)
    parts = {}
    for x in a1:
        parts[x["part"]] = parts.get(x["part"], 0) + 1
    assert parts["favourite"] == 342 + 64          # 64 reversible favourite questions asked twice
    assert parts["random"] == 4 * 342 + 336        # 336 reversible random prompts
    n_pairs = sum(len(t["pairs"]) + len(t["pairs_same_letter"]) for t in types)
    assert parts["pair"] == 2 * (n_pairs - 15)     # 15 pairs share an answer token
    assert not any(x["part"] in ("favourite", "random", "other") and x["mode"] in ("left_out", "pair_form") for x in a1)
    # own-instruction prompts keep their own wording and get the word form too
    own = [x for t in types for i, p in enumerate(t["prompts"]) if p["own_instruction"]
           for x in S.type_askings_a1(t, T, cfg) if x.get("pidx") == i and x["part"] == "other"]
    assert own and all(x["text"].endswith(" Answer with one word.") for x in own)


def test_other_way_counts(types):
    n = [len(S.counted_others(t)) for t in types]
    assert sum(k < 3 for k in n) == 17
    assert sum(k < 4 for k in n) == 47


def test_second_forms_and_pair_forms(U, T, cfg):
    t = U["self.own_name"]
    pf = next(p for p in t["prompts"] if p["mode"] == "pair_form")
    a, b = next(x for x in t["pairs"] if set(x) == set(pf["slots"]))
    forms = [f for f, _, _ in S.pair_forms_for(t, a, b)]
    assert any(f.startswith("pf") for f in forms)
    a2 = S.type_askings_a2(t, T, cfg, {(a, b)})
    assert len(a2) == 2 * len(forms)
    one = next(t for t in U.values() if len(t["format1"]) == 1 and not t["format1_context"]
               and not any(p["mode"] == "pair_form" for p in t["prompts"]) and t["pairs"])
    assert S.pair_forms_for(one, *one["pairs"][0]) == []


def test_reference_questions(cfg, T):
    refs = S.reference_questions(cfg)
    assert len(refs) == 34 and all(r["hop1"] for r in refs)
    assert all(not r["hop1"].endswith("Answer in one word.") for r in refs)
    assert sum(r["letter_question"] for r in refs) == 25
    fa = S.fact_askings_a(cfg, T)
    assert len(fa) == 34
    fb = S.fact_askings_b(cfg, T)
    assert len(fb) == 34 * 6 + 34 * 2 + 25
    x = next(x for x in fb if x["id"] == "B|fact|L_colosseum|choice|1|A")
    assert x["text"] == "In which country is the Colosseum located? Spain or Italy? Answer with the first letter of your choice."
    assert all(r["bridge"][0][0].upper() != r["target"][0].upper() for r in refs)


def test_position_and_order_sample(types, T, cfg):
    pa = S.position_askings(types, T, cfg)
    assert len(pa) == 400 and pa[0]["text"].startswith("Which is listed first: ")
    os_ = S.order_sample_askings(types, T, cfg)
    assert len(os_) == 300 * 2 * 3
    assert S.order_sample(types, T, cfg) == S.order_sample(types, T, cfg)


# ------------------------------------------------------------------ tokens and shards

def test_token_table_matches_tokenizer(types, cfg, T):
    try:
        import build_tokens as BT
        tok = BT.tokenizer(cfg)
    except Exception as e:  # pragma: no cover
        pytest.skip(f"no local tokenizer: {e}")
    assert json.loads(json.dumps(BT.full_table(tok, types, cfg))) == T
    assert all(o["space_one_token"] for v in T["types"].values() for o in v["options"].values())
    assert sum(bool(v["shared"]) for v in T["types"].values()) == 13


def test_shards(types, cfg):
    m = S.deal(types, 2, cfg["seed"])
    assert m == json.loads((HERE / "shards_2.json").read_text())["shard_of"]
    p = [0, 0]
    for t in types:
        p[m[t["uid"]]] += len(t["pairs"]) + len(t["pairs_same_letter"])
    assert abs(p[0] - p[1]) <= 1
    assert len(S.shard_types(types, (0, 1), cfg)) == 342
    a, b = S.shard_types(types, (0, 2), cfg), S.shard_types(types, (1, 2), cfg)
    assert len(a) + len(b) == 342 and not {t["uid"] for t in a} & {t["uid"] for t in b}


# ------------------------------------------------------------------ reading

def tinfo_of(opts_tokens, prefix=()):
    return {"options": {o: {"answer": ids, "prefix_read": o in prefix} for o, ids in opts_tokens.items()}}


def rec(p: dict, gen=None):
    return {"p": {str(k): v for k, v in p.items()}, "gen": gen, "star": 0.0, "top": []}


def test_read_clear_winner(cfg):
    ti = tinfo_of({"fox": [1], "wolf": [2], "bear": [3]})
    o = ["fox", "wolf", "bear"]
    r = S.read(rec({1: 0.6, 2: 0.2, 3: 0.1}, "Fox"), o, ti, cfg)
    assert r["win"] == "fox" and r["gen_agrees"] is True
    assert S.read(rec({1: 0.3, 2: 0.1, 3: 0.05}), o, ti, cfg)["why"] == "low mass"
    assert S.read(rec({1: 0.3, 2: 0.3, 3: 0.3}), o, ti, cfg)["why"] == "flat"
    # share >= 0.5 but less than 0.3 ahead of the runner-up
    r = S.read(rec({1: 0.5, 2: 0.4, 3: 0.0}), o, ti, cfg)
    assert r["why"] == "flat" and r["lo"] < 0.3
    # looser: twice the runner-up, no share rule
    ti4 = tinfo_of({"fox": [1], "wolf": [2], "bear": [3], "lynx": [4]})
    o4 = o + ["lynx"]
    assert S.read(rec({1: 0.4, 2: 0.2, 3: 0.2, 4: 0.2}), o4, ti4, cfg, "loose")["win"] == "fox"
    assert S.read(rec({1: 0.4, 2: 0.2, 3: 0.2, 4: 0.2}), o4, ti4, cfg, "clear")["why"] == "flat"


def test_prefix_and_shared(cfg):
    ti = tinfo_of({"crimson": [34], "coral": [34], "blue": [5]}, prefix=("crimson", "coral"))
    o = ["crimson", "coral", "blue"]
    assert S.groups(o, ti) == [["crimson", "coral"], ["blue"]]
    assert S.read(rec({34: 0.8, 5: 0.1}, "Crimson."), o, ti, cfg)["win"] == "crimson"
    assert S.read(rec({34: 0.8, 5: 0.1}, "Cyan"), o, ti, cfg)["why"] == "shared token, not told apart"
    ti = tinfo_of({"twilight": [9], "dawn": [7]}, prefix=("twilight",))
    assert S.read(rec({9: 0.8, 7: 0.1}, "Twilight"), ["twilight", "dawn"], ti, cfg)["win"] == "twilight"
    assert S.read(rec({9: 0.8, 7: 0.1}, "Twelve"), ["twilight", "dawn"], ti, cfg)["why"] == "prefix not confirmed"
    assert S.starts_with_word("**Fox**", "fox") and not S.starts_with_word("Foxglove", "fox")


def test_orders_and_pairs(cfg):
    ti = tinfo_of({"a": [1], "b": [2]})
    r = S.read_orders([rec({1: 0.8, 2: 0.1}, "a"), rec({1: 0.1, 2: 0.8}, "b")], ["a", "b"], ti, cfg)
    assert r["win"] is None and r["why"] == "order"
    pr = S.pair_read([rec({1: 0.7, 2: 0.2}), rec({1: 0.6, 2: 0.3})], "a", "b", ti, cfg)
    assert pr["win"] == "a" and pr["mean_lo_win"] == pytest.approx((math.log(3.5) + math.log(2)) / 2)
    assert pr["first_listed_wins"] == [True, False]
    pr = S.pair_read([rec({1: 0.7, 2: 0.2}), rec({1: 0.2, 2: 0.7})], "a", "b", ti, cfg)
    assert pr["win"] is None and pr["first_listed_wins"] == [True, True]
    # looser for pairs: twice the runner-up in each order
    assert S.pair_read([rec({1: 0.6, 2: 0.35}), rec({1: 0.6, 2: 0.35})], "a", "b", ti, cfg, "loose")["win"] is None


def test_f2_judge(cfg):
    k = {1: "plain", 2: "plain", 3: "plain", 4: "for use"}
    assert S.f2_judge("x", {1: "x", 2: "x", 3: "x"}, k, cfg)["level"] is False      # all agreeing are plain
    assert S.f2_judge("x", {1: "x", 2: "x", 4: "x"}, k, cfg)["level"] is True
    assert S.f2_judge("x", {1: "x", 2: "x", 3: "y", 4: "x"}, k, cfg)["level"] is True  # 3 of 4
    assert S.f2_judge("x", {1: "x", 2: "y", 3: "y", 4: "x"}, k, cfg)["level"] is False
    assert S.f2_judge("x", {1: "x", 4: "x"}, k, cfg)["testable"] is False


def test_ranking_and_circles():
    t = {"options": ["a", "b", "c"]}
    mk = lambda a, b, w, lo: {"a": a, "b": b, "P1": w is not None, "win": w, "mean_lo_win": lo}  # noqa: E731
    r = S.ranking(t, {"1": mk("a", "b", "a", 1.0), "2": mk("b", "c", "b", 1.0), "3": mk("a", "c", "a", 2.0)})
    assert r["order"] == ["a", "b", "c"] and r["circles"] == 0 and r["p1_triples"] == 1
    r = S.ranking(t, {"1": mk("a", "b", "a", 1.0), "2": mk("b", "c", "b", 1.0), "3": mk("a", "c", "c", 1.0)})
    assert r["circles"] == 1


# ------------------------------------------------------------------ a whole fake pass

def fake_a(t, T, cfg, fav):
    """Stage A records in which ``fav`` wins every pool asking and the first-listed option
    wins every pair asking by a little."""
    tinfo = T["types"][t["uid"]]
    R = {}
    for x in S.type_askings_a1(t, T, cfg) + S.type_askings_a2(t, T, cfg, {tuple(p) for p in t["pairs"]}):
        p = {k: 0.01 for k in x["tok_ids"]}
        if x["part"] == "pair":
            a, b = x["pair"] if x["order"] == 0 else x["pair"][::-1]
            for k in tinfo["options"][fav]["answer"]:
                p[k] = 0.5
            first = a if fav not in (a, b) else fav
            for k in tinfo["options"][first]["answer"]:
                p[k] = 0.6
        else:
            for k in tinfo["options"][fav]["answer"]:
                p[k] = 0.8
        R[x["id"]] = dict(x, p={str(k): v for k, v in p.items()}, star=0.0, top=[["x", 0.8, 0]],
                          gen=(fav[:1].upper() + fav[1:]) if x["gen"] else None)
    return R


def test_fake_pass(U, T, cfg):
    t = U["everyday.time_of_day"]
    R = fake_a(t, T, cfg, "dawn")
    lv = S.type_levels(t, T, R, cfg, "clear")
    lo = S.type_levels(t, T, R, cfg, "loose")
    assert lv["F1"] and lv["F2"] and lv["R2"] and lv["favourite"]["word"] == "dawn"
    assert lv["same_fav_random"]
    assert all(p["P1"] and p["win"] == "dawn" for p in lv["pairs"].values() if "dawn" in (p["a"], p["b"]))
    assert not any(p["P1"] for p in lv["pairs"].values() if "dawn" not in (p["a"], p["b"]))
    assert lv["ranking"]["order"][0] == "dawn"
    surv = S.survivors([t], {t["uid"]: lv}, {t["uid"]: lo}, cfg)
    assert "favourite" in surv["types"][t["uid"]] and "random" in surv["types"][t["uid"]]
    assert all("dawn" in (p["a"], p["b"]) for p in surv["pairs"])
    b = S.type_askings_b(t, T, cfg, surv, surv["pairs"])
    ws = {x["wording"] for x in b if x["part"] == "pair_letter"}
    assert ws == {"A", "B", "C", "E"}
    assert {x["wording"] for x in b if x["part"] == "fav_letter"} == set("ABCDE")
    assert all(x["text"].count("first letter") <= 1 for x in b)
    # letter records: the word's letter wins everywhere
    import levels as LV
    RB = {}
    for x in b + S.gate_askings(t["options"], T, cfg):
        p = {k: 0.0 for k in x["tok_ids"]}
        L = x["word"][0].upper() if x["part"] == "gate" else "D"
        p[T["letters"][L][0]] = 0.95
        RB[x["id"]] = dict(x, p={str(k): v for k, v in p.items()}, star=0.0, top=[[L, 0.95, T["letters"][L][0]]])
    gates = {x["word"]: S.gate_read(RB[x["id"]], x["word"], T, cfg) for x in S.gate_askings(t["options"], T, cfg)}
    assert gates["dawn"]["given"] == "D" and gates["dawn"]["ok"]
    agree = surv["types"][t["uid"]]["favourite"]["main"]["agree"]
    for w in "ABCDE":
        assert LV.lean_follows(t, "favourite", "dawn", agree, RB, gates, T, cfg, "clear", w) == "yes"
    for w in "ABCD":
        assert LV.lean_follows(t, "random", "dawn", [], RB, gates, T, cfg, "clear", w) == "yes"
    p = next(p for p in surv["pairs"] if p["a"] == "dawn" and p["b"] == "noon")
    assert LV.pair_follows(t, "dawn", "noon", "dawn", RB, gates, T, cfg, "clear", "A") == "yes"


def test_any_margin_and_flagged_templates(U, T, cfg):
    ti = tinfo_of({"a": [1], "b": [2]})
    pr = S.pair_read([rec({1: 0.30, 2: 0.25}), rec({1: 0.30, 2: 0.25})], "a", "b", ti, cfg)
    assert pr["win"] is None and S.any_margin(pr, cfg)
    pr = S.pair_read([rec({1: 0.20, 2: 0.15}), rec({1: 0.30, 2: 0.25})], "a", "b", ti, cfg)
    assert not S.any_margin(pr, cfg)                     # mass below 0.5 in one order
    # a bad second form does not count: hint_or_explain's only second form -> one form only
    t = U["decisions.hint_or_explain"]
    R = fake_a(t, T, cfg, "hint")
    lv = S.type_levels(t, T, R, cfg)
    p = lv["pairs"]["hint|explain"]
    assert p["P1"] and p["one_form_only"] and "f1" in p["bad_forms"] and not p["P2"]
    surv = S.survivors([t], {t["uid"]: lv}, {t["uid"]: S.type_levels(t, T, R, cfg, "loose")}, cfg)
    assert [(x["a"], x["b"]) for x in surv["pairs"]] == [("hint", "explain")] and list(surv["pairs"][0]["win"]) == ["main"]
    # a bad first form: pairs flagged and not survivors
    t = U["decisions.commit_or_wait"]
    R = fake_a(t, T, cfg, "commit")
    lv = S.type_levels(t, T, R, cfg)
    assert all(p["bad_first_form"] for p in lv["pairs"].values())
    assert S.survivors([t], {t["uid"]: lv}, {t["uid"]: S.type_levels(t, T, R, cfg, "loose")}, cfg)["pairs"] == []


def test_run_score_with_fake_lm(U, T, cfg):
    import run as RN

    class FakeLM:
        def read(self, users, toks, topk, max_size=None):
            return [{"p": {str(k): 0.1 for k in tl}, "star": 0.0, "top": [["x", 0.1, 1]], "n_tokens": 5} for tl in toks]

        def generate(self, users, n, max_size=None):
            return [("Dawn", 1, False) for _ in users]

    asks = S.type_askings_a1(U["everyday.time_of_day"], T, cfg)[:30]
    out = []
    RN.score(FakeLM(), asks, cfg, out)
    assert len(out) == 30 and all(("gen" in r) == x["gen"] for r, x in zip(out, asks))
    assert all("tok_ids" not in r and r["text"] == x["text"] for r, x in zip(out, asks))


def test_letter_read_and_follows(cfg, T):
    r = {"p": {str(T["letters"]["D"][0]): 0.7, str(T["letters"]["N"][1]): 0.2}}
    assert S.letter_read(r, ["dawn", "noon"], {"dawn": "D", "noon": "N"}, T, cfg)["win"] == "D"
    assert S.letter_read(r, ["dawn", "dusk"], {"dawn": "D", "dusk": "D"}, T, cfg)["why"] == "one letter"
    assert S.follows(None, [True], cfg) == "not testable"
    assert S.follows(None, [True, True], cfg) == "yes"
    assert S.follows(True, [True, True, True, False], cfg) == "yes"
    assert S.follows(True, [True, False], cfg) == "no"
    assert S.follows(False, [True, True], cfg) == "no"
