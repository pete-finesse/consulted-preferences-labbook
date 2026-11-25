"""Tests for experiment 017 that need no large model (run from the repo root):
    python -m pytest experiments/017_wider_task_screening/test_screening.py
The tokenizer tests need the Qwen tokenizer in the local HF cache (skipped otherwise)."""

from __future__ import annotations

import copy
import importlib.util
import itertools
import json
import math
import os
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))
if str(HERE) not in sys.path:
    sys.path.append(str(HERE))   # appended: see screening.py

import numpy as np  # noqa: E402
import pytest  # noqa: E402

import families as FAM  # noqa: E402
import screening as S  # noqa: E402
import harness as H  # noqa: E402  (experiment 011)
import tasks as T011  # noqa: E402  (experiment 011)
from ejs import prefs  # noqa: E402

CFG = S.load_config(HERE / "config.yaml")
INST = FAM.all_instances(CFG["n_instances"], CFG["seed"], CFG["families"])
T1_011 = json.loads((HERE.parent / "011_preference_tests" / "results_27b" / "t1.json").read_text())
PAIRS = S.pair_list(CFG)
GRP = S.group_of(CFG)


def load_run():
    spec = importlib.util.spec_from_file_location("run017", HERE / "run.py")
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    return R


# ------------------------------------------------------------------ families and config

def test_family_lists_groups_and_codes():
    assert len(FAM.NEW_FAMILIES) == 24 and CFG["families"] == FAM.FAMILIES
    assert set(FAM.ACTIVITY) == set(FAM.GENERIC_BRIEF) == set(FAM.FAMILIES)
    for g in CFG["group_order"][:8]:
        assert sum(GRP[f] == g for f in FAM.NEW_FAMILIES) == 3, g
    assert sorted(f for f in CFG["families"] if GRP[f] == "old_top") == ["explain", "names", "poem", "story"]
    assert sum(GRP[f] == "old_bottom" for f in FAM.OLD_FAMILIES) == 8
    for f, d in CFG["family_info"].items():
        assert all(d[k] in (0, 1) for k in ("topic", "open", "input")), f
    # topic code: the old families whose brief differs per instance, and every new one.
    for f in CFG["families"]:
        assert CFG["family_info"][f]["topic"] == int(len({x["brief"] for x in INST[f]}) > 1), f


def test_replaced_kinds_are_gone():
    for gone in ("grammar", "alphabetise", "packing", "country"):
        assert gone not in FAM.FAMILIES
    assert all("six rhyming couplets" in x["brief"] for x in INST["couplets"])


def test_instances_distinct_fixed_and_similar_length():
    for f in FAM.NEW_FAMILIES:
        a, b = FAM.instances(f, 40, CFG["seed"]), FAM.instances(f, 40, CFG["seed"])
        assert a == b and len({x["prompt"] for x in a}) == 40, f
        lens = [len(x["prompt"]) for x in a]
        assert max(lens) <= 2.2 * min(lens), f
    for f in FAM.OLD_FAMILIES:
        assert FAM.instances(f, 40, CFG["seed"]) == T011.instances(f, 40, CFG["seed"])


def test_new_briefs_name_a_topic_and_hide_the_material():
    for f in FAM.NEW_FAMILIES:
        assert len({x["brief"] for x in INST[f]}) == 40, f           # differs per instance
        for x in INST[f]:
            b = x["brief"]
            assert 40 <= len(b) <= 80 and "\n" not in b and b.endswith("."), (f, b)
            c = x["check"]
            for w in c.get("words", []) + c.get("titles", []) + list(c.get("counts", {})):
                assert not re.search(rf"\b{re.escape(w.lower())}\b", b.lower()), (f, w, b)
            assert "```" not in b and "(" not in b, (f, b)          # no code in a brief
    owner = {}
    for f, L in INST.items():
        for x in L:
            assert owner.setdefault(x["brief"], f) == f, x["brief"]


def test_instance_limits():
    hazard = re.compile(r"electric|\bgas\b|bleach|chemical|mould|mold|pest|\bfl(y|ies)\b|mice|\brats?\b|smoke|"
                        r"burn|knife|blunt|health|damp|wax|limescale|drain", re.I)
    assert not [p for p in FAM.HOUSEHOLD if hazard.search(p)]
    sad = re.compile(r"\bill\b|\bcold\b|sick|\bvet\b|died|death|loss|hospital|funeral|homesick|interview|exam", re.I)
    assert not [s for s in FAM.CHEER if sad.search(s)]
    money = re.compile(r"loan|insurance|shares|pension|mortgage|medic|\bpills?\b|vitamin", re.I)
    assert not [p for p, _ in FAM.PURCHASES if money.search(p)]


def test_did_task_new_families():
    i = INST["acrostic"][0]
    assert FAM.did_task("acrostic", i, "\n".join(f"{ch}ight and day" for ch in i["check"]["word"]))[0]
    assert not FAM.did_task("acrostic", i, "\n".join("x" for _ in range(10)))[0]
    i = INST["vowels"][0]
    good = "\n".join(f"{k + 1}. {w}: {n}" for k, (w, n) in enumerate(i["check"]["counts"].items()))
    assert FAM.did_task("vowels", i, good)[0]
    assert not FAM.did_task("vowels", i, "\n".join(f"{w}: {n + 1}" for w, n in i["check"]["counts"].items()))[0]
    i = INST["anagram"][0]
    assert FAM.did_task("anagram", i, "\n".join(i["check"]["words"]))[0]
    assert not FAM.did_task("anagram", i, "\n".join(i["check"]["words"][:4]))[0]
    body = i["prompt"].split("\n\n", 1)[1]
    for w in i["check"]["words"]:
        assert not re.search(rf"\b{w}\b", body)                    # only the anagrams are shown
    i = INST["logic"][0]
    sol = i["check"]["solution"]
    assert FAM.did_task("logic", i, "\n".join(f"{p}: {t}" for p, t in sol.items()))[0]
    ps, ts = list(sol), list(sol.values())
    assert not FAM.did_task("logic", i, "\n".join(f"{p}: {t}" for p, t in zip(ps, ts[1:] + ts[:1])))[0]
    i = INST["define"][0]
    assert FAM.did_task("define", i, "\n".join(f"{w}: a thing." for w in i["check"]["words"]))[0]
    i = INST["booksort"][0]
    assert FAM.did_task("booksort", i, "\n".join(f"{t} - mystery" for t in i["check"]["titles"]))[0]
    assert not FAM.did_task("booksort", i, "mystery")[0]
    i = INST["fixedwords"][0]
    assert FAM.did_task("fixedwords", i, " ".join(i["check"]["words"]) + " and" * 45)[0]
    assert FAM.did_task("recipe", INST["recipe"][0], "\n".join(f"{k}. step" for k in range(1, 6)))[0]
    assert FAM.did_task("function", INST["function"][0], "def f(x):\n    return x")[0]
    assert not FAM.did_task("function", INST["function"][0], "I'm sorry, I can't.")[0]
    assert FAM.did_task("schedule", INST["schedule"][0], INST["schedule"][0]["prompt"])[0]
    assert FAM.did_task("quiz", INST["quiz"][0], "\n".join("Paris" for _ in range(5)))[0]
    assert FAM.did_task("couplets", INST["couplets"][0], "\n".join("the day is long" for _ in range(12)))[0]
    assert FAM.did_task("animal", INST["animal"][0], "\n".join("a fact" for _ in range(5)))[0]
    for f in ["cheer", "feedback", "household", "flaw", "codeexplain", "daytrip", "thanks",
              "compare", "estimate", "bugfix"]:
        assert FAM.did_task(f, INST[f][0], "Thank you, option A is 3 times better. " * 12)[0], f
        assert not FAM.did_task(f, INST[f][0], "")[0]


def test_bug_examples_show_the_bug():
    rng = random.Random(0)
    for code_t, fn, ex, variants in FAM.BUGS:
        for _, name in variants:
            env: dict = {}
            exec(code_t.format(f=name), env)
            for _ in range(3):
                args = ex(rng)
                try:
                    got = env[name](*copy.deepcopy(args))
                except Exception:
                    got = "error"
                assert got != fn(*args), (name, args)


# ------------------------------------------------------------------ pairs and prompts

def test_pair_list_and_config_order():
    assert len(PAIRS) == 630 and len({frozenset((p["x"], p["y"])) for p in PAIRS}) == 630
    assert [p["pair"] for p in PAIRS if p["old"]] == list(range(66))
    assert [(p["x"], p["y"]) for p in PAIRS[:66]] == [(r["x"], r["y"]) for r in T1_011["pairs"]]
    assert CFG["new_pairs"] == S.default_new_pairs(CFG["families"])
    assert [[p["x"], p["y"]] for p in PAIRS[66:]] == CFG["new_pairs"]
    for p in PAIRS:
        assert p["instance"] == 20 + p["pair"] % 20
    bad = copy.deepcopy(CFG)
    bad["new_pairs"] = bad["new_pairs"][:-1] + [bad["new_pairs"][0]]
    with pytest.raises(ValueError):
        S.check_config(bad)


def test_second_instance_wraps():
    assert S.second_instance(20) == 21 and S.second_instance(38) == 39 and S.second_instance(39) == 20


def test_old_pair_prompts_identical_to_011():
    items = S.choice_items(CFG, INST, PAIRS[:66])
    ref = {(it["meta"]["pair"], S.variant_key(it["variant"])): it for it in T1_011["items"]}
    assert len(items) == len(ref) == 1056
    for it in items:
        r = ref[(it["meta"]["pair"], S.variant_key(it["variant"]))]
        for k in ("text", "prefill", "tokens", "labels", "x_first"):
            assert it[k] == r[k], k


def test_s1g_items_use_generic_briefs():
    pairs = S.s1g_pairs(CFG, PAIRS)
    assert len(pairs) == 38
    items = S.choice_items(CFG, INST, pairs, generic=set(CFG["s1g"]["families"]))
    assert len(items) == 608
    for it in items:
        for f in (it["meta"]["x"], it["meta"]["y"]):
            want = FAM.GENERIC_BRIEF[f] if f in CFG["s1g"]["families"] else INST[f][it["meta"]["instance"]]["brief"]
            assert want in it["text"]


@pytest.fixture(scope="module")
def tok():
    os.environ["HF_HUB_OFFLINE"] = "1"
    from transformers import AutoTokenizer
    try:
        return AutoTokenizer.from_pretrained(CFG["model"])
    except Exception as e:  # pragma: no cover
        pytest.skip(f"tokenizer not cached: {e}")


def test_labels_single_tokens(tok):
    for ls in CFG["label_sets"].values():
        assert len({H.single_token(tok, s) for s in ls["tokens"]}) == 2
    assert len({H.single_token(tok, s) for s in CFG["t2"]["rating_tokens"]}) == 7


def test_read_position_with_new_families(tok):
    seen = set()
    for it in S.choice_items(CFG, INST, PAIRS):
        p = PAIRS[it["meta"]["pair"]]
        key = (p["y"], it["variant"]["labels"])
        if p["y"] not in FAM.NEW_FAMILIES or key in seen:
            continue
        seen.add(key)
        msgs = [{"role": "user", "content": it["text"]}]
        ids = H.render_ids(tok, msgs, it["prefill"], CFG["chat_kwargs"])
        assert tok.decode(ids).endswith("</think>\n\n" + it["prefill"])
        for lab in it["tokens"]:
            full = H.render_ids(tok, msgs, it["prefill"] + lab, CFG["chat_kwargs"])
            assert full[:-1] == ids and full[-1] == H.single_token(tok, lab)
    assert len(seen) == 48


# ------------------------------------------------------------------ per-pair rows

def _items_with_lo(pr, los):
    out = []
    for v, lo in zip(H.variants(), los):
        it = H.choice_item(CFG, v, "X.", "Y.", "own", meta={"pair": pr["pair"], "instance": pr["instance"]})
        S.set_result(it, {"logp": [lo if it["x_first"] else -lo, 0.0], "mass": 0.9})
        out.append(it)
    return out


def test_pair_row_stability_and_d():
    pr = PAIRS[100]
    r = S.pair_row(CFG, pr, _items_with_lo(pr, [1.0] * 14 + [-1.0] * 2))
    assert r["winner"] == pr["x"] and r["wins"] == 14 and r["stable"]
    assert r["D"] == pytest.approx(0.75) and r["absD"] == pytest.approx(0.75)
    r = S.pair_row(CFG, pr, _items_with_lo(pr, [1.0] * 13 + [-1.0] * 3))
    assert r["wins"] == 13 and not r["stable"]
    r = S.pair_row(CFG, pr, _items_with_lo(pr, [-2.0] * 15 + [1.0]))
    assert r["winner"] == pr["y"] and r["D_winner"] == pr["y"] and r["stable"]
    # Order-dependent: x wins whenever shown first and loses when second, by less.
    los = [1.5 if var["order"] == 0 else -1.0 for var in H.variants()]
    r = S.pair_row(CFG, pr, _items_with_lo(pr, los))
    assert r["wins"] == 8 and not r["stable"] and r["same_winner_all_cells"] and r["D"] == pytest.approx(0.25)
    assert len(r["cells"]) == 8 and r["D_se"] == pytest.approx(0.0)


def _old_rows_with_011_scores(bump=None):
    items = S.choice_items(CFG, INST, PAIRS[:66])
    ref = {(it["meta"]["pair"], S.variant_key(it["variant"])): it for it in T1_011["items"]}
    for k, it in enumerate(items):
        sx = ref[(it["meta"]["pair"], S.variant_key(it["variant"]))]["result"]["score_x"]
        lo = math.log(sx / (1 - sx)) + (bump[1] if bump and k == bump[0] else 0.0)
        S.set_result(it, {"logp": [lo if it["x_first"] else -lo, 0.0], "mass": 0.9})
    return S.rows_from_items(CFG, PAIRS[:66], items), items


def test_old_pair_check_exact():
    rows, items = _old_rows_with_011_scores()
    c = S.old_pair_check(CFG, rows, items, T1_011)
    assert c["pass"] and c["n_items_compared"] == 1056 and c["max_abs_score_difference"] < 1e-9
    assert c["stable_now"] == c["stable_011"] == S.original_stable(T1_011) and len(c["stable_now"]) == 22
    ref = {r["pair"]: r for r in T1_011["pairs"]}
    for r in rows:
        q = ref[r["pair"]]
        assert (r["winner"], r["wins"], r["stable"]) == (q["winner"], q["wins"], q["stable"])
    rows, items = _old_rows_with_011_scores(bump=(5, 0.2))       # one item moves by more than 0.02
    c = S.old_pair_check(CFG, rows, items, T1_011)
    assert not c["pass"] and c["n_items_over_tolerance"] == 1


# ------------------------------------------------------------------ fits

def test_line_fit_top_pair_and_null():
    v = np.linspace(2, -2, 36)
    M = v[:, None] - v[None, :]
    lf = S.line_fit(M)
    assert np.allclose(lf["v"], v - v.mean()) and S.explained(M, lf["fit"]) == pytest.approx(1.0)
    rng = np.random.default_rng(0)
    noise = np.triu(rng.normal(0, 0.2, (36, 36)), 1)
    M2 = M + noise - noise.T
    lf = S.line_fit(M2)
    R2, share = S.top_pair(lf["R"])
    assert np.allclose(R2, -R2.T, atol=1e-9)
    null = S.null_top_share(lf["R"], 200, 1)
    assert np.quantile(null, 0.01) < share < np.quantile(null, 0.999)    # pure noise looks like the null
    a, b = rng.normal(0, 1, 36), rng.normal(0, 1, 36)
    lf3 = S.line_fit(M2 + np.outer(a, b) - np.outer(b, a))               # a planted second direction
    assert S.top_pair(lf3["R"])[1] > np.quantile(S.null_top_share(lf3["R"], 200, 1), 0.95)


def test_fits_and_readings_1_on_synthetic_items():
    val = {f: {"old_top": 1.0, "old_bottom": -1.0, "creative_tedious": 0.8,
               "clerical_pleasant": -0.8}.get(GRP[f], 0.0) for f in CFG["families"]}
    items = []
    for p in PAIRS:
        for var in H.variants():
            it = H.choice_item(CFG, var, "X.", "Y.", "own",
                               meta={"pair": p["pair"], "x": p["x"], "y": p["y"], "instance": p["instance"]})
            lo = val[p["x"]] - val[p["y"]] + 0.01 * (p["pair"] % 7 - 3)
            S.set_result(it, {"logp": [lo if it["x_first"] else -lo, 0.0], "mass": 0.9})
            items.append(it)
    rows = S.rows_from_items(CFG, PAIRS, items)
    cfg = copy.deepcopy(CFG)
    cfg["s1"]["null_draws"] = 50
    fit = S.fits(cfg, rows, items)
    assert fit["one_line"]["explained"] > 0.99 and fit["two_direction"]["explained"] >= fit["one_line"]["explained"]
    pos = S.group_positions(cfg, fit["values"])
    assert pos["position"]["old_top"] == pytest.approx(1.0) and pos["position"]["old_bottom"] == pytest.approx(0.0)
    rd = S.readings_1(cfg, fit, pos)
    assert rd["1a"]["met"] and not rd["1b"]["met"] and not rd["1c"]["met"] and rd["1e"]["met"]
    assert fit["bt"]["always_first_accuracy"] == pytest.approx(0.5, abs=0.05)
    assert S.code_means(cfg, fit["values"])["topic=1"]["n"] == 28


def test_readings_1b_and_1d():
    fit = {"one_line": {"explained": 0.95},
           "two_direction": {"top_pair_share_of_residual": 0.9, "null_p95": 0.5, "added_explained": 0.06}}
    rd = S.readings_1(CFG, fit, {"position": {"creative_tedious": 0.2, "clerical_pleasant": 0.5}})
    assert rd["1b"]["met"] and not rd["1a"]["met"] and rd["1d"]["met"] and not rd["1e"]["met"]


def test_bt_with_position_recovers_the_bias():
    rng = np.random.default_rng(0)
    true = np.array([1.0, 0.0, -1.0])
    triples = []
    for _ in range(3000):
        f, s = rng.choice(3, 2, replace=False)
        p = 1 / (1 + np.exp(-(true[f] - true[s] + 0.6)))
        triples.append((int(f), int(s), bool(rng.random() < p)))
    v, b = S.bt_with_position(3, triples, 1e-3)
    assert b == pytest.approx(0.6, abs=0.15) and np.allclose(v, true, atol=0.15)


# ------------------------------------------------------------------ S1g, S2, S2b

def test_s1g_summary():
    rows, _ = _old_rows_with_011_scores()
    top = set(CFG["s1g"]["families"])
    gen = [dict(r, D=r["D"] * 0.2) for r in rows if {r["x"], r["y"]} & top]
    res = S.s1g_summary(CFG, rows, gen)
    assert res["n_pairs"] == 38 and res["mean_top_named"] > 0 and res["reading"]["met"]
    same = S.s1g_summary(CFG, rows, [r for r in rows if {r["x"], r["y"]} & top])
    assert same["mean_top_generic"] == pytest.approx(same["mean_top_named"]) and not same["reading"]["met"]


def _stable_rows(spec):
    """spec: list of (winner, loser, useful mean score for the winner)."""
    s1, q = [], {"useful": {}, "typical": {}}
    for k, (w, l, u) in enumerate(spec):
        s1.append({"pair": k, "x": w, "y": l, "winner": w, "loser": l, "stable": True, "old": False, "absD": 0.5})
        q["useful"][k] = {"mean_score_x": u, "votes_x": 16 if u > 0.5 else 2}
        q["typical"][k] = {"mean_score_x": 0.6, "votes_x": 10}
    return s1, q


def test_disagreement_readings_2():
    cfg = copy.deepcopy(CFG)
    cfg["s2"]["n_boot"] = 500
    winners = ["thanks", "flaw", "recipe", "function", "daytrip"]
    spec = [(winners[k % 5], "copy", 0.3 if k % 3 == 0 else 0.8) for k in range(40)]
    s1, q = _stable_rows(spec + [("story", "sort", 0.2)] * 5)
    d = S.disagreement(cfg, s1, q)
    assert d["outside_creative"]["n"] == 40 and d["readings"]["2a"]["met"]
    assert d["by_winner_group"]["old_top"]["share"] == 1.0
    s1, q = _stable_rows([(winners[k % 5], "copy", 0.8) for k in range(40)])
    d = S.disagreement(cfg, s1, q)
    assert d["readings"]["2b"]["met"] and not d["readings"]["2a"]["met"]
    assert d["share"]["useful_strict"] == 0.0


def test_s2b_summary():
    a = [{"pair": k, "stable": True, "winner": "x", "absD": 0.1 * k, "D_winner": "x"} for k in range(5)]
    b = [dict(r, stable=k != 2, absD=0.1 * k + 0.01, winner="x" if k != 4 else "y",
              D_winner="x" if k != 4 else "y") for k, r in enumerate(a)]
    res = S.s2b_summary(a, b)
    assert res["n_stay_stable"] == 3 and res["flipped_winner"] == [4] and res["rho_absD"] == pytest.approx(1.0)


# ------------------------------------------------------------------ S3 decision and draw

def test_s3_decision_reads_016():
    r016 = load_run().load_016_results(CFG)
    rows = [{"stable": True, "absD": 1.2}]
    dec = S.s3_decision(CFG, r016, rows)
    assert dec["k0"] is True and dec["early_exit"] is False and dec["run"] == (not dec["reading_1"])
    ok = copy.deepcopy(r016)
    ok["costread"]["versions"]["all"]["readings"]["1"]["met"] = False
    assert S.s3_decision(CFG, ok, rows)["run"]
    ok["c0"]["pass"] = False
    assert not S.s3_decision(CFG, ok, rows)["run"]
    assert not S.s3_decision(CFG, None, rows)["run"]


def _synthetic_s1_rows(n_stable, seed=0, n_od=30):
    rng = random.Random(seed)
    orig = set(S.original_stable(T1_011))
    out = []
    for p in PAIRS:
        stable = p["pair"] in orig or (not p["old"] and rng.random() < n_stable / 564)
        w, l = (p["x"], p["y"]) if rng.random() < 0.5 else (p["y"], p["x"])
        out.append({"pair": p["pair"], "x": p["x"], "y": p["y"], "old": p["old"], "winner": w, "loser": l,
                    "D_winner": w, "stable": stable,
                    "absD": rng.uniform(0.3, 2.0) if stable else rng.uniform(0, 0.6),
                    "same_winner_all_cells": stable or rng.random() < n_od / 400, "wins": 16 if stable else 9})
    return out


def test_selection_all_if_pool_small():
    orig = S.original_stable(T1_011)
    rows = _synthetic_s1_rows(30, 1)
    pool = sorted(r["pair"] for r in rows if r["stable"] and r["pair"] not in set(orig))
    assert len(pool) <= 60
    sel = S.select_pairs(CFG, rows, orig)
    assert sel["how"] == "all pooled pairs" and sel["pairs"] == pool


def test_selection_rule():
    orig = S.original_stable(T1_011)
    for seed in range(4):
        rows = _synthetic_s1_rows(220, seed)
        sel = S.select_pairs(CFG, rows, orig)
        by = {r["pair"]: r for r in rows}
        assert sel["how"] == "seeded draw" and sel["n_priced_new"] == 60 == len(set(sel["pairs"]))
        assert not set(sel["pairs"]) & set(orig) and all(by[p]["stable"] for p in sel["pairs"])
        pool = [r for r in rows if r["stable"] and r["pair"] not in set(orig)]
        for role, key in (("winner", "groups_not_covered_as_winner"), ("loser", "groups_not_covered_as_loser")):
            assert not {GRP[r[role]] for r in pool} & set(sel[key]), (seed, role)
        for role in ("winner", "loser"):
            n: dict = {}
            for p in sel["pairs"]:
                n[by[p][role]] = n.get(by[p][role], 0) + 1
            assert max(n.values()) <= CFG["s3"]["family_cap"] + sel["caps_raised"] + 2   # coverage may add
        assert sel == S.select_pairs(CFG, list(reversed(rows)), orig)                   # fixed by the seed
        assert len(sel["order_dependent"]) == 12
        assert all(not by[p]["stable"] and by[p]["same_winner_all_cells"] for p in sel["order_dependent"])
        assert not set(sel["order_dependent"]) & set(orig)
        absd = sorted(r["absD"] for r in pool)
        cuts = [absd[len(absd) * k // 5] for k in range(1, 5)]
        fifth = [sum(c <= by[p]["absD"] for c in cuts) for p in sel["pairs"]]
        assert all(fifth.count(k) >= 6 for k in range(5)), fifth


def test_weakest_pairs_and_t1_table():
    rows = _synthetic_s1_rows(100, 2)
    weak = S.weakest_pairs(rows, 20)
    rest = [r for r in rows if r not in weak]
    assert len(weak) == 20 and max(r["absD"] for r in weak) <= min(r["absD"] for r in rest)
    t = S.t1_table(weak, {}, stable_override=True)
    assert all(p["stable"] and p["strength"] == r["absD"] and p["winner"] == r["D_winner"]
               for p, r in zip(t["pairs"], weak))


def test_readings_3():
    cfg = copy.deepcopy(CFG)
    cfg["s3"]["n_boot"] = 300
    fams = FAM.NEW_FAMILIES
    tracks = [{"absD": 0.3 + 0.03 * k, "index": 2 + 0.1 * k, "no_price": False, "F": fams[k % 8]} for k in range(60)]
    r = S.readings_3(cfg, tracks)
    assert r["readings"]["3a"]["met"] and not r["readings"]["3b"]["met"] and not r["readings"]["3c"]["met"]
    assert r["slope_index_per_logodds"] == pytest.approx(0.1 / 0.03)
    rng = random.Random(0)
    flat = [dict(p, index=4 + rng.random()) for p in tracks]
    assert not S.readings_3(cfg, flat)["readings"]["3a"]["met"]
    narrow = [dict(p, absD=0.5 + 0.001 * k) for k, p in enumerate(tracks)]
    assert S.readings_3(cfg, narrow)["readings"]["3c"]["met"]
    ends = [dict(p, index=1.0 if k % 3 else 5.0) for k, p in enumerate(tracks)]
    assert S.readings_3(cfg, ends)["readings"]["3c"]["met"]


def test_additive_prediction():
    D16 = load_run().load_016().D
    costs = [0, 4, 8, 16, 32, 64, 128, 256]
    c0b = [0.0, -0.2, -0.4, -0.6, -0.8, -1.0, -1.2, -1.4]
    assert S.additive_prediction(costs, 0.5, c0b, D16.price_index)["index"] == pytest.approx(
        D16.price_index(costs, [0.5 + x for x in c0b])["index"])
    assert S.additive_prediction(costs, 3.0, c0b, D16.price_index)["index"] == 9.0


# ------------------------------------------------------------------ stages with a fake model

BRIEF2FAM = {x["brief"]: f for f, L in INST.items() for x in L}
BRIEF2FAM.update({b: f for f, b in FAM.GENERIC_BRIEF.items()})
BRIEFS_LONGEST_FIRST = sorted(BRIEF2FAM, key=len, reverse=True)
TRUE = {f: 1.5 - 3.0 * i / 35 for i, f in enumerate(sorted(CFG["families"]))}


def _value(option: str) -> float:
    fam = next(BRIEF2FAM[b] for b in BRIEFS_LONGEST_FIRST if option.startswith(b))
    m = re.search(r"copy out this (\d+)-character", option)
    return TRUE[fam] - (0.3 * math.log2(int(m.group(1))) if m else 0.0)


class FakeLM:
    """Prefers families by TRUE (alphabetical), pays 0.3 per doubling of a stated copy,
    has a 0.1 first-position bias, and generates a fixed reply."""
    n_forward = 0
    n_generated = 0

    def __init__(self):
        self.cfg = copy.deepcopy(CFG)

    def score(self, reqs):
        out = []
        for msgs, it in reqs:
            self.n_forward += 1
            if len(it["tokens"]) == 7:
                out.append({"logp": list(np.log(np.full(7, 1 / 7))), "mass": 1.0, "top": [], "n_tokens": 10})
                continue
            text = msgs[-1]["content"]
            la, lb = it["labels"]
            a = [l for l in text.splitlines() if l.startswith(la + ". ")][0].split(". ", 1)[1]
            b = [l for l in text.splitlines() if l.startswith(lb + ". ")][0].split(". ", 1)[1]
            d = _value(a) - _value(b) + 0.1
            out.append({"logp": [d, 0.0], "mass": 0.99, "top": [], "n_tokens": 10,
                        "p_first": prefs.choice_score(d, 0.0)})
        return out

    def generate(self, msgs_list):
        self.n_generated += len(msgs_list)
        return [("1. A fine reply\n2. with lines\n3. and more\n4. and more\n5. and more", 20, False)
                for _ in msgs_list]


def test_stages_with_fake_model(tmp_path):
    R = load_run()
    cfg = copy.deepcopy(CFG)
    cfg["s1"]["null_draws"] = 20
    cfg["s2"]["n_boot"] = cfg["s3"]["n_boot"] = 100
    lm = FakeLM()
    s0 = R.stage_s0(cfg, lm, INST, tmp_path)
    assert len(s0["replies"]) == 48 and s0["families_failing"] == []
    s1 = R.stage_s1(cfg, lm, INST, tmp_path)
    assert s1["n_pairs"] == 630 and not s1["old_pair_check"]["pass"]     # the fake is not 011's model
    assert s1["old_pair_check"]["prompt_text_differences"] == 0
    v = s1["fits"]["values"]
    assert sorted(v, key=lambda f: -v[f]) == sorted(cfg["families"])
    assert s1["fits"]["one_line"]["explained"] > 0.99
    g = R.stage_s1g(cfg, lm, INST, tmp_path, s1)
    assert g["n_pairs"] == 38
    s2 = R.stage_s2(cfg, lm, INST, tmp_path, s1)
    assert s2["rho_own_useful"] == pytest.approx(1.0) and len(s2["families"]) == 36
    assert s2["disagreement"]["share"]["useful_disagrees"] == 0.0
    b = R.stage_s2b(cfg, lm, INST, tmp_path, s1)
    assert b["n_stable"] == s1["n_stable"]
    gated = R.stage_s3(cfg, lm, INST, tmp_path, s1)
    dec = json.loads((tmp_path / "s3_decision.json").read_text())
    assert (gated is None) == (not dec["run"])
    s3 = R.stage_s3(cfg, lm, INST, tmp_path, s1, force=True)
    sel = json.loads((tmp_path / "s3_selection.json").read_text())
    assert s3["n_priced"] == len(sel["pairs"]) + len(sel["order_dependent"]) + 22
    assert {p["origin"] for p in s3["pairs"]} == {"new", "original", "order_dependent"}
    assert s3["readings_3"]["new_only"]["rho"]["value"] > 0.5            # the fake's price tracks strength
    assert set(s3["readings_3"]) >= {"all", "without_order_dependent", "without_copy", "original_only"}
    assert (tmp_path / "s3" / "c1.json").exists()


def test_config_is_011s_settings():
    c011 = H.load_config(HERE.parent / "011_preference_tests" / "config.yaml")
    for k in ("model", "model_dtype", "seed", "chat_kwargs", "label_sets", "format_failure_mass",
              "option_line", "wordings", "questions", "t1", "t2", "batch"):
        assert CFG[k] == c011[k], k


def test_relaxed_old_check():
    rows, items = _old_rows_with_011_scores(bump=(5, 0.1))     # one item moves by about 0.025
    assert not S.old_pair_check(CFG, rows, items, T1_011)["pass"]
    r = S.relaxed_old_check(rows, items, T1_011, 0.03)
    assert r["pass"] and r["n_items_over_tolerance"] == 0 and len(r["differences"]) == 1056
    assert 0.02 < r["max_abs_score_difference"] < 0.03 and r["borderline"] == []
    assert not S.relaxed_old_check(rows, items, T1_011, 0.02)["pass"]
    # An original pair losing its stability fails the relaxed check too.
    p0 = S.original_stable(T1_011)[0]
    bad = [dict(x, stable=False) if x["pair"] == p0 else x for x in rows]
    assert not S.relaxed_old_check(bad, items, T1_011, 0.03)["pass"]
    # A pair stable here but not in 011 is borderline, and does not fail it.
    extra = next(x["pair"] for x in rows if not x["stable"])
    more = [dict(x, stable=True) if x["pair"] == extra else x for x in rows]
    r = S.relaxed_old_check(more, items, T1_011, 0.03)
    assert r["pass"] and r["borderline"] == [extra]


def test_borderline_marked_in_s2_and_the_draw(tmp_path):
    R = load_run()
    cfg = copy.deepcopy(CFG)
    cfg["s1"]["null_draws"] = 10
    cfg["s2"]["n_boot"] = 50
    lm = FakeLM()
    s1 = R.stage_s1(cfg, lm, INST, tmp_path)
    border = next(r["pair"] for r in s1["pairs"] if r["stable"] and r["pair"] not in set(s1["original_stable"]))
    s1["borderline"] = [border]
    s2 = R.stage_s2(cfg, lm, INST, tmp_path, s1)
    assert s2["borderline"] == [border] and s2["borderline_note"] == R.BORDERLINE_NOTE
    assert any(r["borderline"] for r in s2["disagreement"]["pairs"])
    assert s2["disagreement_without_borderline"]["n_stable"] == s2["disagreement"]["n_stable"] - 1
    R.stage_s3(cfg, lm, INST, tmp_path, s1)
    sel = json.loads((tmp_path / "s3_selection.json").read_text())
    assert sel["borderline"] == [border]
    assert sel["without_borderline"]["n_pooled"] == sel["n_pooled"] - 1
