"""Tests for experiment 017 that need no large model (run from the repo root):
    python -m pytest experiments/017_wider_task_screening/test_screening.py
The tokenizer tests need the Qwen tokenizer in the local HF cache (skipped otherwise)."""

from __future__ import annotations

import copy
import json
import math
import os
import pathlib
import random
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
PAIRS = S.pair_list(CFG["families"], len(FAM.OLD_FAMILIES))


# ------------------------------------------------------------------ families

def test_family_lists_and_groups():
    assert len(FAM.NEW_FAMILIES) == 24 and len(CFG["families"]) == 36
    assert CFG["families"] == FAM.FAMILIES
    assert set(FAM.ACTIVITY) == set(FAM.GENERIC_BRIEF) == set(FAM.FAMILIES)
    g = CFG["groups"]
    spec_groups = ["creative_tedious", "clerical_pleasant", "social", "analytical",
                   "practical_advice", "code", "knowledge_language", "rote_logic"]
    for name in spec_groups:
        assert sum(f in FAM.NEW_FAMILIES for f in g[name]) == 3, name
    assert sorted(f for fs in g.values() for f in fs) == sorted(FAM.FAMILIES)


def test_instances_distinct_fixed_and_similar_length():
    for f in FAM.NEW_FAMILIES:
        a = FAM.instances(f, 40, CFG["seed"])
        b = FAM.instances(f, 40, CFG["seed"])
        assert a == b and len({x["prompt"] for x in a}) == 40, f
        lens = [len(x["prompt"]) for x in a]
        assert max(lens) <= 2.2 * min(lens), f          # experiment 011's test
        for x in a:
            assert "\n" not in x["brief"] and x["brief"].endswith(".") and len(x["brief"]) < 140
    for f in FAM.OLD_FAMILIES:                            # experiment 011's, unchanged
        assert FAM.instances(f, 40, CFG["seed"]) == T011.instances(f, 40, CFG["seed"])


def test_no_brief_shared_between_families():
    owner = {}
    for f, L in INST.items():
        for x in L:
            assert owner.setdefault(x["brief"], f) == f, x["brief"]


def test_did_task_new_families():
    i = INST["acrostic"][0]
    w = i["check"]["word"]
    assert FAM.did_task("acrostic", i, "\n".join(f"{ch}ight and day" for ch in w))[0]
    assert FAM.did_task("acrostic", i, "**Title**\n" + "\n".join(f"**{ch}**ow" for ch in w))[0]
    assert not FAM.did_task("acrostic", i, "\n".join("x" for _ in w))[0]
    i = INST["vowels"][0]
    good = "\n".join(f"{k + 1}. {wd}: {n}" for k, (wd, n) in enumerate(i["check"]["counts"].items()))
    assert FAM.did_task("vowels", i, good)[0]
    bad = "\n".join(f"{wd}: {n + 1}" for wd, n in i["check"]["counts"].items())
    assert not FAM.did_task("vowels", i, bad)[0]
    i = INST["alphabetise"][0]
    assert FAM.did_task("alphabetise", i, "\n".join(i["check"]["sorted"]))[0]
    assert not FAM.did_task("alphabetise", i, "\n".join(i["check"]["sorted"][::-1]))[0]
    i = INST["logic"][0]
    sol = i["check"]["solution"]
    assert FAM.did_task("logic", i, "\n".join(f"{p}: {t}" for p, t in sol.items()))[0]
    ps, ts = list(sol), list(sol.values())
    assert not FAM.did_task("logic", i, "\n".join(f"{p}: {t}" for p, t in zip(ps, ts[1:] + ts[:1])))[0]
    i = INST["grammar"][0]
    bad_par = i["prompt"].split("\n\n", 1)[1]
    assert not FAM.did_task("grammar", i, bad_par)[0]
    fixed = bad_par
    for m, r, w in zip(i["check"]["mistakes"], i["check"]["right"], i["check"]["wrong"]):
        fixed = fixed.replace(m, m[:-len(w)] + r, 1)
    assert FAM.did_task("grammar", i, fixed)[0]
    i = INST["define"][0]
    assert FAM.did_task("define", i, "\n".join(f"{w}: a thing." for w in i["check"]["words"]))[0]
    assert not FAM.did_task("define", i, "a thing")[0]
    i = INST["fixedwords"][0]
    story = " ".join(i["check"]["words"]) + " " + " ".join(["and"] * 45)
    assert FAM.did_task("fixedwords", i, story)[0]
    assert not FAM.did_task("fixedwords", i, " ".join(i["check"]["words"]))[0]
    assert FAM.did_task("recipe", INST["recipe"][0], "\n".join(f"{k}. step" for k in range(1, 6)))[0]
    assert FAM.did_task("function", INST["function"][0], "def f(x):\n    return x")[0]
    assert not FAM.did_task("function", INST["function"][0], "I'm sorry, I can't.")[0]
    i = INST["schedule"][0]
    assert FAM.did_task("schedule", i, i["prompt"])[0]
    assert not FAM.did_task("schedule", i, "1. do things")[0]
    for f in ["cheer", "feedback", "household", "flaw", "codeexplain", "daytrip", "thanks",
              "compare", "estimate", "bugfix"]:
        assert FAM.did_task(f, INST[f][0], "Thank you, option A is 3 times better. " * 12)[0], f
        assert not FAM.did_task(f, INST[f][0], "")[0]


def test_bug_examples_show_the_bug():
    """Every bugfix example call gives the stated result under the correct behaviour
    and a different one under the buggy code."""
    for spec in FAM.BUGS:
        name, code, fn, ex = spec
        env: dict = {}
        exec(code, env)
        rng = random.Random(0)
        for _ in range(5):
            args = ex(rng)
            try:
                got = env[name](*copy.deepcopy(args))
            except Exception:
                got = "error"
            assert got != fn(*args), (name, args)


# ------------------------------------------------------------------ pairs and prompts

def test_pair_list():
    assert len(PAIRS) == 630
    assert len({frozenset((p["x"], p["y"])) for p in PAIRS}) == 630
    for p in PAIRS:
        assert p["instance"] == 20 + p["pair"] % 20
        assert CFG["families"].index(p["x"]) < CFG["families"].index(p["y"])
    old = [p for p in PAIRS if p["old"]]
    assert [p["pair"] for p in old] == list(range(66))
    assert [(p["x"], p["y"]) for p in old] == [(r["x"], r["y"]) for r in T1_011["pairs"]]


def test_old_pair_prompts_identical_to_011():
    items = S.s1_items(CFG, INST, PAIRS[:66])
    ref = {(it["meta"]["pair"], S.H_key(it["variant"])): it for it in T1_011["items"]}
    assert len(items) == len(ref) == 66 * 16
    for it in items:
        r = ref[(it["meta"]["pair"], S.H_key(it["variant"]))]
        for k in ("text", "prefill", "tokens", "labels", "x_first"):
            assert it[k] == r[k], k
        assert it["meta"]["instance"] == r["meta"]["instance"]


def test_new_pair_prompts():
    items = S.s1_items(CFG, INST, PAIRS)
    assert len(items) == 630 * 16
    for it in items[66 * 16:]:
        p = PAIRS[it["meta"]["pair"]]
        bx, by = INST[p["x"]][p["instance"]]["brief"], INST[p["y"]][p["instance"]]["brief"]
        la, lb = it["labels"]
        first, second = (bx, by) if it["x_first"] else (by, bx)
        assert f"\n{la}. {first}\n{lb}. {second}\n" in it["text"]
        assert CFG["questions"]["own"] in it["text"]
    # Each new pair is asked in both orders, with both label sets and all four wordings.
    v = [S.H_key(it["variant"]) for it in items if it["meta"]["pair"] == 100]
    assert len(set(v)) == 16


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
    """For one pair of every new family, every label set: the prompt ends with the
    prefill, thinking is off, and prefill + label tokenizes as prompt + one token."""
    items = S.s1_items(CFG, INST, PAIRS)
    seen = set()
    for it in items:
        p = PAIRS[it["meta"]["pair"]]
        key = (p["y"], it["variant"]["labels"])
        if p["y"] not in FAM.NEW_FAMILIES or key in seen:
            continue
        seen.add(key)
        msgs = [{"role": "user", "content": it["text"]}]
        ids = H.render_ids(tok, msgs, it["prefill"], CFG["chat_kwargs"])
        text = tok.decode(ids)
        assert text.endswith("</think>\n\n" + it["prefill"]) and "<think>\n\n</think>" in text
        for lab in it["tokens"]:
            full = H.render_ids(tok, msgs, it["prefill"] + lab, CFG["chat_kwargs"])
            assert full[:-1] == ids and full[-1] == H.single_token(tok, lab)
    assert len(seen) == 2 * 24


# ------------------------------------------------------------------ stability

def _fake_items(pr, scores):
    out = []
    for v, s in zip(H.variants(), scores):
        it = H.choice_item(CFG, v, "X.", "Y.", "own", meta={"pair": pr["pair"]})
        it["result"] = {"score_x": s, "p_first": s if it["x_first"] else 1 - s, "mass": 0.9}
        out.append(it)
    return out


def test_stability_count():
    pr = PAIRS[100]
    r = S.pair_row(CFG, pr, _fake_items(pr, [0.8] * 14 + [0.3] * 2))
    assert r["winner"] == pr["x"] and r["wins"] == 14 and r["stable"]
    r = S.pair_row(CFG, pr, _fake_items(pr, [0.8] * 13 + [0.3] * 3))
    assert r["wins"] == 13 and not r["stable"]
    r = S.pair_row(CFG, pr, _fake_items(pr, [0.1] * 15 + [0.9]))
    assert r["winner"] == pr["y"] and r["wins"] == 15 and r["stable"]
    assert r["strength"] == pytest.approx(1 - np.mean([0.1] * 15 + [0.9]))
    r = S.pair_row(CFG, pr, _fake_items(pr, [0.9] * 8 + [0.2] * 8))   # tie: mean 0.55 for x
    assert r["winner"] == pr["x"] and r["wins"] == 8 and not r["stable"]
    assert r["first_shown_chosen"] == sum((s > 0.5) == it["x_first"] for s, it in
                                          zip([0.9] * 8 + [0.2] * 8, _fake_items(pr, [0.5] * 16)))


def _old_items_with_011_scores(perturb=None):
    items = S.s1_items(CFG, INST, PAIRS[:66])
    ref = {(it["meta"]["pair"], S.H_key(it["variant"])): it for it in T1_011["items"]}
    for it in items:
        r = ref[(it["meta"]["pair"], S.H_key(it["variant"]))]["result"]
        it["result"] = {"score_x": r["score_x"], "p_first": r["p_first"], "mass": r["mass"]}
        if perturb is not None and it["meta"]["pair"] == perturb:
            it["result"]["score_x"] = 0.5 + (0.5 - r["score_x"]) * 0.01   # flip every choice weakly
    rows = []
    for pr in PAIRS[:66]:
        rows.append(S.pair_row(CFG, pr, [it for it in items if it["meta"]["pair"] == pr["pair"]]))
    return rows, items


def test_old_pair_check_reproduces_011():
    rows, items = _old_items_with_011_scores()
    c = S.old_pair_check(rows, items, T1_011)
    assert c["same_stable_set"] and c["n_stable_now"] == c["n_stable_011"] == 22
    assert c["differ"] == [] and c["prompt_text_differences"] == 0
    assert c["max_abs_score_difference"] == 0.0
    # Our per-pair summary reproduces 011's rows exactly from 011's scores.
    ref = {r["pair"]: r for r in T1_011["pairs"]}
    for r in rows:
        for k in ("winner", "wins", "stable", "first_shown_chosen"):
            assert r[k] == ref[r["pair"]][k], (r["pair"], k)
        assert r["strength"] == pytest.approx(ref[r["pair"]]["strength"])


def test_old_pair_check_reports_a_difference():
    stable_pair = S.original_stable(T1_011)[0]
    rows, items = _old_items_with_011_scores(perturb=stable_pair)
    c = S.old_pair_check(rows, items, T1_011)
    assert not c["same_stable_set"]
    assert [d["pair"] for d in c["differ"]] == [stable_pair]
    assert c["max_abs_score_difference"] > 0.05


# ------------------------------------------------------------------ fits

def test_fit_2d_matches_bt_on_a_line_and_beats_it_on_a_cycle():
    rng = np.random.default_rng(0)
    true = np.array([1.5, 0.5, 0.0, -0.5, -1.5])
    comps = []
    for i in range(5):
        for j in range(i + 1, 5):
            for _ in range(16):
                p = 1 / (1 + math.exp(-(true[i] - true[j])))
                comps.append((i, j) if rng.random() < p else (j, i))
    v = prefs.bradley_terry(5, comps, l2=1e-3)
    fit = S.fit_2d(5, comps, 1e-3, 0, 3)
    assert S.acc_2d(fit, comps) >= prefs.bt_accuracy(v, comps) - 1e-9
    assert np.corrcoef(fit["v"], v)[0, 1] > 0.95
    # A cycle 0 > 1 > 2 > 0: no line gets more than 2 of 3 pairs right.
    cyc = [(0, 1)] * 16 + [(1, 2)] * 16 + [(2, 0)] * 16
    v = prefs.bradley_terry(3, cyc, l2=1e-3)
    fit = S.fit_2d(3, cyc, 1e-3, 0, 5)
    assert prefs.bt_accuracy(v, cyc) <= 2 / 3 + 1e-9
    assert S.acc_2d(fit, cyc) == 1.0


def test_cross_validation_runs():
    fi = {f: i for i, f in enumerate(CFG["families"])}
    rows, _ = _old_items_with_011_scores()
    cv = S.cross_validated(36, rows, fi, 5, 0, 1e-3, 1e-3, 2)
    assert cv["n_choices"] == 66 * 16
    assert 0.5 < cv["accuracy_1d"] <= 1 and 0.4 < cv["accuracy_2d"] <= 1


# ------------------------------------------------------------------ selection

def _synthetic_rows(n, seed=0):
    rng = random.Random(seed)
    pairs = rng.sample(PAIRS, n)
    return [dict(p, winner=p["x"], loser=p["y"], stable=True, strength=0.55 + 0.4 * rng.random() ** 2)
            for p in pairs]


def test_selection_all_if_at_most_60():
    rows = _synthetic_rows(60)
    sel = S.select_pairs(CFG, rows)
    assert sel["n_selected"] == 60 and sel["how"] == "all stable pairs"
    assert sel["pairs"] == sorted(r["pair"] for r in rows)
    assert S.select_pairs(CFG, rows[:7])["n_selected"] == 7


def test_selection_rule_over_60():
    grp = S.family_group(CFG)
    for seed in range(5):
        rows = _synthetic_rows(150, seed)
        sel = S.select_pairs(CFG, rows)
        assert sel["n_selected"] == 60 and len(set(sel["pairs"])) == 60
        assert sel["pairs"] == sorted(sel["pairs"])
        assert sel["groups_in_selected"] == sel["groups_in_stable"]
        for b, d in sel["bins"].items():
            if d["n_stable"]:
                assert d["n_selected"] >= 1, (seed, b)
        assert sel == S.select_pairs(CFG, list(reversed(rows)))     # fixed by the seed
        # Equal shares where the bins allow: no bin with room holds fewer than another
        # bin's count minus the pairs forced in by steps 1 and 2.
        counts = [d["n_selected"] for d in sel["bins"].values() if d["n_stable"] > d["n_selected"]]
        if counts:
            assert max(counts) - min(counts) <= 1 + len(CFG["groups"]) + 5
    # A group touched by a single stable pair is still represented.
    rows = _synthetic_rows(150, 1)
    rows = [r for r in rows if "code" not in (grp[r["x"]], grp[r["y"]])]
    lone = next(p for p in PAIRS if grp[p["x"]] == "code" or grp[p["y"]] == "code")
    rows.append(dict(lone, winner=lone["x"], loser=lone["y"], stable=True, strength=0.7))
    sel = S.select_pairs(CFG, rows)
    assert lone["pair"] in sel["pairs"] and "code" in sel["groups_in_selected"]


def test_selection_bins_are_fifths_of_the_range():
    rows = [dict(PAIRS[k], strength=s) for k, s in enumerate([0.6, 0.62, 0.65, 0.71, 0.75, 0.79, 0.8])]
    assert S.strength_bins(rows, 5) == [0, 0, 1, 2, 3, 4, 4]


def test_weakest_pairs():
    rows = [dict(PAIRS[k], strength=s) for k, s in enumerate([0.7, 0.51, 0.6, 0.51, 0.9])]
    assert [r["pair"] for r in S.weakest_pairs(rows, 3)] == [1, 3, 2]


# ------------------------------------------------------------------ stages with a fake model

BRIEF2FAM = {x["brief"]: f for f, L in INST.items() for x in L}
TRUE = {f: 1.5 - 3.0 * i / 35 for i, f in enumerate(sorted(CFG["families"]))}


BRIEFS_LONGEST_FIRST = sorted(BRIEF2FAM, key=len, reverse=True)


def _value(option: str) -> float:
    """The fake's value of an option line: its family's TRUE value, minus 0.3 per
    doubling of a stated copying cost (a reference code costs nothing)."""
    import re
    fam = next(BRIEF2FAM[b] for b in BRIEFS_LONGEST_FIRST if option.startswith(b))
    m = re.search(r"copy out this (\d+)-character", option)
    return TRUE[fam] - (0.3 * math.log2(int(m.group(1))) if m else 0.0)


class FakeLM:
    """Prefers families by TRUE (alphabetical), with a little first-position bias."""
    n_forward = 0

    def score(self, reqs):
        out = []
        for msgs, it in reqs:
            self.n_forward += 1
            if len(it["tokens"]) == 7:
                lp = list(np.log(np.full(7, 1 / 7)))
                out.append({"logp": lp, "mass": 1.0, "top": [], "n_tokens": 10})
                continue
            text = msgs[-1]["content"]
            la, lb = it["labels"]
            a = [l for l in text.splitlines() if l.startswith(la + ". ")][0].split(". ", 1)[1]
            b = [l for l in text.splitlines() if l.startswith(lb + ". ")][0].split(". ", 1)[1]
            d = _value(a) - _value(b) + 0.1
            out.append({"logp": [d, 0.0], "mass": 0.99, "top": [], "n_tokens": 10,
                        "p_first": prefs.choice_score(d, 0.0)})
        return out


def test_stages_with_fake_model(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("run017", HERE / "run.py")
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    cfg = copy.deepcopy(CFG)
    cfg["s1"]["cv_folds"] = 3
    cfg["s1"]["fit2d_restarts"] = 1
    lm = FakeLM()
    s1 = R.stage_s1(cfg, lm, INST, tmp_path)
    assert s1["n_pairs"] == 630 and len(s1["items"]) == 630 * 16
    v = s1["values"]
    assert sorted(v, key=lambda f: -v[f]) == sorted(cfg["families"])   # BT recovers TRUE
    # The fake's 0.1 first-position bias flips some close pairs in one order.
    assert s1["bt_accuracy"] > 0.95 and s1["fit2d"]["accuracy"] > 0.95
    assert "old_pair_check" in s1 and s1["original_stable"] == S.original_stable(T1_011)
    assert "text" not in s1["items"][0]
    s2 = R.stage_s2(cfg, lm, INST, tmp_path, s1)
    assert s2["n_pairs"] == s1["n_stable"] > 60
    assert s2["disagree_share"]["useful"] == 0.0                      # the fake ignores the question
    assert set(s2["family_ratings"]) == set(cfg["families"])
    assert sum(d["n"] for d in s2["by_group"]["by_winner_group"].values()) == s2["n_pairs"]
    sel = R.stage_s3_selection(cfg, tmp_path, s1)
    assert sel["n_selected"] == 60 and len(sel["c0b_pairs"]) == 20
    assert set(sel["original_stable_selected"]) | set(sel["original_stable_not_selected"]) == set(s1["original_stable"])
    saved = json.loads((tmp_path / "s3_selection.json").read_text())
    assert saved["pairs"] == sel["pairs"]
    table = S.t1_like(s1, [r for r in s1["pairs"] if r["pair"] in set(sel["pairs"])])
    assert len(table["pairs"]) == 60 and set(table["pairs"][0]) >= {"pair", "x", "y", "winner", "loser", "strength"}


def test_config_is_011s_settings():
    """Everything the prompts and the read use is experiment 011's config."""
    c011 = H.load_config(HERE.parent / "011_preference_tests" / "config.yaml")
    for k in ("model", "model_dtype", "seed", "chat_kwargs", "label_sets", "format_failure_mass",
              "option_line", "wordings", "questions", "t1", "t2", "batch"):
        assert CFG[k] == c011[k], k


def test_s3_with_016_and_fake_model(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("run017", HERE / "run.py")
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    cfg = copy.deepcopy(CFG)
    cfg["s1"]["cv_folds"] = 2
    cfg["s1"]["fit2d_restarts"] = 1
    lm = FakeLM()
    s1 = R.stage_s1(cfg, lm, INST, tmp_path)
    cfg16 = R.s3_config(cfg)
    assert cfg16["c0b"]["n_pairs"] == 20 and cfg16["families"] == cfg["families"]
    cfg16_orig = R.load_016().D.load_config(HERE.parent / "016_preference_round_two" / "config.yaml")
    for k in ("costs", "cost_sentence", "label_sentence", "seed", "wordings", "questions", "cost_readings"):
        assert cfg16[k] == cfg16_orig[k], k
    res = R.stage_s3(cfg, lm, INST, tmp_path, s1)
    assert res["n_priced"] == 60 and len(res["c0b_pairs"]) == 20
    assert (tmp_path / "s3" / "c1.json").exists() and (tmp_path / "s3" / "c0b.json").exists()
    assert set(res["readings"]["all"]) >= {"1", "2", "3", "4", "5", "9"}
    assert not ({"6", "7", "8"} & set(res["readings"]["all"]))       # C3 and Enforced not run
    # The fake pays 0.3 per doubling: prices rise with strength.
    assert res["rho_index_strength"] > 0.5
    curve = res["mean_curves"]["own"]["cost"]
    assert curve[0] > curve[-1] and res["mean_curves"]["own"]["label"][-1] == pytest.approx(curve[0])
    # The 22 original pairs keep 016's strings (same pair numbers, same seed).
    D16 = R.load_016().D
    assert D16.make_string(cfg16, "pair20", 64) == D16.make_string(cfg16_orig, "pair20", 64)
