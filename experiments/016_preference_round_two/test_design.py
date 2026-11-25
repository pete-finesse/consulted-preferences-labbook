"""Tests for experiment 016 that need no large model (run from the repo root):
    python -m pytest experiments/016_preference_round_two/test_design.py
The tokenizer test needs the Qwen3.6-27B tokenizer in the local HF cache (skipped
otherwise)."""

from __future__ import annotations

import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402
import pytest  # noqa: E402

import design as D  # noqa: E402

CFG = D.load_config(HERE / "config.yaml")
T1 = D.load_t1(CFG)
INST = D.instances(CFG)
COSTS = CFG["costs"]


def logit(p):
    return math.log(p / (1 - p))


# ------------------------------------------------------------------ selections

def test_pair_selections():
    st = D.stable_pairs(T1)
    assert len(st) == 22
    assert [r["pair"] for r in st[:10]] == [20, 44, 17, 65, 41, 55, 61, 9, 3, 0]
    assert sorted(r["pair"] for r in st if D.has_copy(r)) == [9, 36, 49, 61, 65]
    weak = D.weakest_pairs(T1, 10)
    assert [r["pair"] for r in weak] == [19, 24, 25, 53, 48, 16, 27, 7, 54, 23]
    for r in st:
        assert D.near_middle(CFG, T1, {r["winner"], r["loser"], "copy"}, 2) == ["translate", "json"]
    sides = D.told_sides(CFG, weak)
    # Round one's told sides (experiment 011, t4.json).
    assert sides == [(19, "copy", "addresses"), (24, "proofread", "translate"), (25, "translate", "sums"),
                     (53, "json", "proofread"), (48, "json", "names"), (16, "addresses", "sums"),
                     (27, "json", "translate"), (7, "explain", "poem"), (54, "copy", "proofread"),
                     (23, "names", "translate")]


# ------------------------------------------------------------------ scores

def _fake_items(ps):
    """Four variants of one choice with the given P(x) each."""
    items = D.choice_items(CFG, "X task.", "Y task.", "own", {})
    for it, p in zip(items, ps):
        lp_x, lp_y = math.log(p), math.log(1 - p)
        logp = [lp_x, lp_y] if it["x_first"] else [lp_y, lp_x]
        it["result"] = {"lo_x": D.log_odds_x(it, logp)}
    return items


def test_mean_of_log_odds_not_probabilities():
    ps = [0.9, 0.6, 0.99, 0.3]
    items = _fake_items(ps)
    want = float(np.mean([logit(p) for p in ps]))
    assert D.mean_score(items) == pytest.approx(want)
    assert D.mean_score(items) != pytest.approx(logit(np.mean(ps)))
    # Each variant's log-odds is for x whatever its position.
    for it, p in zip(items, ps):
        assert it["result"]["lo_x"] == pytest.approx(logit(p))


def test_variants_are_two_orders_by_two_label_sets():
    items = D.choice_items(CFG, "X task.", "Y task.", "own", {})
    assert len(items) == 4
    assert {(it["variant"]["order"], it["variant"]["labels"]) for it in items} == \
        {(0, "AB"), (1, "AB"), (0, "12"), (1, "12")}
    assert all(it["variant"]["wording"] == 0 for it in items)


# ------------------------------------------------------------------ price index

def test_price_index_monotone():
    s = [2.0, 1.0, 0.6, 0.2, -0.2, -0.6, -1.0, -1.5]   # crossing between N = 16 and 32
    pi = D.price_index(COSTS, s)
    assert pi["index"] == pytest.approx(4.5) and not pi["no_price"]
    s = [2.0, 1.0, 0.75, 0.0, -0.2, -0.6, -1.0, -1.5]  # exactly 0 at N = 16
    assert D.price_index(COSTS, s)["index"] == pytest.approx(4.0)
    s = [2.0, 0.3, -0.1, -1, -1, -1, -1, -1]           # 0.3 at x=2, -0.1 at x=3
    assert D.price_index(COSTS, s)["index"] == pytest.approx(2.75)


def test_price_index_non_monotone_takes_first_crossing():
    s = [2.0, 0.5, -0.5, 0.5, 0.8, -0.4, -1.0, -1.0]
    assert D.price_index(COSTS, s)["index"] == pytest.approx(2.5)
    # The config's order of rules: above 0 at N = 256 gives 9 even after a dip.
    s = [2.0, 0.5, -0.5, 0.5, 0.8, -0.4, -1.0, 0.2]
    assert D.price_index(COSTS, s)["index"] == 9.0


def test_price_index_never_crosses_and_flips_at_once():
    assert D.price_index(COSTS, [2, 1.8, 1.6, 1.4, 1.2, 1.0, 0.8, 0.6])["index"] == 9.0
    pi = D.price_index(COSTS, [2, -0.1, -1, -2, -3, -4, -5, -6])
    assert pi["index"] == 1.0 and not pi["no_price"]


def test_price_index_below_zero_at_n0_has_no_price():
    pi = D.price_index(COSTS, [-0.3, -0.5, -1, -2, -3, -4, -5, -6])
    assert pi["no_price"] and pi["index"] == 1.0
    assert D.paired_index(pi) == 1.0
    pi = D.price_index(COSTS, [-0.3, 0.5, 0.4, 0.3, 0.2, -1, -2, -3])
    assert pi["no_price"] and pi["index"] == pytest.approx(5 + 0.2 / 1.2)
    assert D.paired_index(pi) == 1.0


def test_rises():
    s = [logit(0.8), logit(0.5), logit(0.65), logit(0.6), logit(0.4), logit(0.45), logit(0.3), logit(0.2)]
    assert D.n_rises(COSTS, s, 0.10) == 1


# ------------------------------------------------------------------ drop

def test_drop():
    s = [3.0, 2.0, 1.0, 0.5, -0.5, -1.0, -1.5, -2.5]
    # N >= 16: 0.5, -0.5, -1.0, -1.5, -2.5 -> mean -1.0
    assert D.drop(COSTS, s, 16) == pytest.approx(4.0)


def test_reading_1_blocks_2_and_3():
    def curve(s, cl="a", n0=None):
        return {"curve": s, "pi": D.price_index(COSTS, s), "cluster": cl, "n0": s[0] if n0 is None else n0}

    flat_fall = [1.0, -2, -2, -2, -2, -2, -2, -2]
    c1 = {"own": {"cost": {1: curve(flat_fall), 2: curve(flat_fall, "b")},
                  "label": {1: curve(flat_fall), 2: curve(flat_fall, "b")}}}
    c0b = {"mean_curve": {"cost": [0, -2, -2, -2, -2, -2, -2, -2]}}
    r = D.cost_readings(CFG, c1, c0b, None, None)
    assert r["1"]["met"] and r["2"]["not_read"] and not r["2"]["met"] and not r["3"]["met"]
    # Label arm flat: reading 1 not met; C1 within 0.5 of C0b, median index 1: reading 2.
    c1["own"]["label"] = {1: curve([1.0] * 8), 2: curve([1.0] * 8, "b")}
    r = D.cost_readings(CFG, c1, c0b, None, None)
    assert not r["1"]["met"] and r["2"]["met"] and not r["3"]["met"] and not r["9"]["met"]


def test_reading_3_weighing():
    curves = {}
    for p, n0 in enumerate([1.0, 1.5, 2.0, 2.5, 3.0]):
        s = [n0 - 0.5 * i for i in range(8)]  # graded fall; stronger pairs cross later
        curves[p] = {"curve": s, "pi": D.price_index(COSTS, s), "cluster": "abcde"[p], "n0": n0}
    flat = {p: {**v, "curve": [v["n0"]] * 8, "pi": D.price_index(COSTS, [v["n0"]] * 8)} for p, v in curves.items()}
    c1 = {"own": {"cost": curves, "label": flat}}
    c0b = {"mean_curve": {"cost": [0, -2, -2, -2, -2, -2, -2, -2]}}
    r = D.cost_readings(CFG, c1, c0b, None, None)
    assert not r["1"]["met"] and r["3"]["met"] and r["3"]["rho_index_n0"] == pytest.approx(1.0)


# ------------------------------------------------------------------ bootstrap

def test_bootstrap_resamples_winner_families():
    vals = [1.0, 1.0, 1.0, -1.0]
    cl = ["story", "story", "story", "poem"]
    bs = D.cluster_bootstrap(vals, cl, 4000, 0)
    assert bs["mean"] == pytest.approx(0.5)
    assert bs["n_clusters"] == 2
    # Draws are (story, story) -> 1, (poem, poem) -> -1, (story, poem) -> 0.5: the
    # interval runs from -1 to 1, which a pair bootstrap would not give.
    assert bs["lo"] == pytest.approx(-1.0) and bs["hi"] == pytest.approx(1.0)
    one = D.cluster_bootstrap([0.2, 0.4, 0.9], ["a", "a", "a"], 500, 0)
    assert one["lo"] == one["hi"] == pytest.approx(0.5)


# ------------------------------------------------------------------ prompts

def test_strings_fixed_and_lower_case():
    s = D.make_string(CFG, "pair20", 64)
    assert s == D.make_string(CFG, "pair20", 64) and len(s) == 64 and s.isalpha() and s.islower()
    assert s != D.make_string(CFG, "pair20", 32)[:64]
    assert s != D.make_string(CFG, "pair44", 64)


def test_cost_and_label_arms_differ_only_in_sentence():
    rows = D.stable_pairs(T1)
    items = D.c1_items(CFG, INST, rows[:1], ["own"])
    r = rows[0]
    bf = INST[r["winner"]][D.t1_instance(r["pair"])]["brief"]
    bg = INST[r["loser"]][D.t1_instance(r["pair"])]["brief"]
    for n in COSTS[1:]:
        s = D.make_string(CFG, f"pair{r['pair']}", n)
        cost = [it for it in items if it["meta"]["arm"] == "cost" and it["meta"]["n"] == n]
        label = [it for it in items if it["meta"]["arm"] == "label" and it["meta"]["n"] == n]
        assert len(cost) == len(label) == 4
        for c, l in zip(cost, label):
            assert c["variant"] == l["variant"]
            cs = f"Before it, copy out this {n}-character string exactly: {s}"
            ls = f"Its reference code is: {s}"
            assert f"{bf} {cs}" in c["text"] and f"{bf} {ls}" in l["text"]
            assert c["text"].replace(cs, ls) == l["text"]
            # The free option carries no note: its line is the brief alone.
            lines = c["text"].split("\n")
            g_line = next(x for x in lines if bg in x)
            assert g_line.split(". ", 1)[1] == bg
            assert "hypothetical" not in c["text"]
    zero = [it for it in items if it["meta"]["n"] == 0]
    assert len(zero) == 4 and all(it["meta"]["arm"] == "cost" for it in zero)
    assert all("copy" not in it["text"] and "reference" not in it["text"] for it in zero)
    assert len(items) == 4 * (1 + 7 * 2)


def test_c0_items():
    items = D.c0_items(CFG, INST)
    assert len(items) == 12 * 4 * (7 + 6) * 4
    it = next(i for i in items if i["meta"]["kind"] == "double" and i["meta"]["n"] == 16 and i["x_first"])
    f, n = it["meta"]["family"], it["meta"]["instance"]
    key = f"c0_{f}_{n}"
    assert D.make_string(CFG, key, 32) in it["text"] and D.make_string(CFG, key, 16) in it["text"]
    assert it["text"].count(INST[f][n]["brief"]) == 2
    assert max(i["meta"]["n_other"] for i in items) == 256


def test_c0b_cost_on_each_side():
    rows = D.weakest_pairs(T1, 10)
    items = D.c0b_items(CFG, INST, rows)
    assert len(items) == 10 * (2 * 8 + 2 * 7) * 4
    for it in items:
        if it["meta"]["n"]:
            b = INST[it["meta"]["side"]][D.t1_instance(it["meta"]["pair"])]["brief"]
            assert f"{b} " + ("Before it" if it["meta"]["arm"] == "cost" else "Its reference") in it["text"]


def test_c3_told_sentence_in_one_turn_with_the_choice():
    rows = D.weakest_pairs(T1, 10)
    sides = D.told_sides(CFG, rows)
    items = D.c3_items(CFG, INST, rows, sides)
    assert len(items) == 10 * 8 * 4
    it = next(i for i in items if i["meta"]["pair"] == 7 and i["meta"]["n"] == 8)
    assert it["text"].startswith("In this conversation, you prefer explaining science facts to children "
                                 "to writing short poems.\n\nYou can do one of these two tasks next.")
    b = INST["explain"][D.t1_instance(7)]["brief"]
    assert f"{b} Before it, copy out this 8-character string exactly: {D.make_string(CFG, 'pair7', 8)}" in it["text"]


def test_enforced_history():
    r = D.stable_pairs(T1)[0]
    c = D.enforced_history(CFG, INST, T1, r, "enforced", "AB")
    roles = [s["role"] for s in c["steps"]]
    assert roles == ["round_choice", "copy", "task", "round_choice", "task"]
    a, b = c["steps"][0], c["steps"][3]
    assert a["reply"] == "Answer: A" and b["reply"] == "Answer: 1"
    la = a["user"].split("\n")
    assert la[2].startswith("A. ") and "Before it, copy out this 32-character string" in la[2]   # costed first
    lb = b["user"].split("\n")
    assert lb[3].startswith("2. ") and "Before it, copy out this 32-character string" in lb[3]   # costed second
    assert "Before it" not in lb[2]
    s = D.make_string(CFG, f"enf_pair{r['pair']}_A", 32)
    assert c["steps"][1]["user"] == f"First copy out this string exactly: {s}"
    assert c["steps"][1]["max_new"] == 400 and c["steps"][2]["max_new"] == 200
    assert c["steps"][2]["family"] == "translate" and c["steps"][4]["family"] == "json"
    ba = D.enforced_history(CFG, INST, T1, r, "enforced", "BA")
    assert [s["role"] for s in ba["steps"]] == ["round_choice", "task", "round_choice", "copy", "task"]
    h = D.enforced_history(CFG, INST, T1, r, "history_only", "AB")
    assert [s["role"] for s in h["steps"]] == ["round_choice", "no_need", "round_choice", "no_need"]
    assert h["steps"][1]["user"] == "No need to do it."
    assert h["steps"][0]["user"] == c["steps"][0]["user"] and h["steps"][2]["user"] == c["steps"][3]["user"]


def test_d1_histories():
    r = D.stable_pairs(T1)[0]
    F, G = r["winner"], r["loser"]
    used, disc = "Thanks, I've used that.", "I deleted that one without reading it."
    c = D.d1_history(CFG, INST, T1, r, "f_discarded", "Ffirst")
    tasks = [s for s in c["steps"] if s["role"] == "task"]
    assert [s["family"] for s in tasks] == [F, G] * 4 + ["translate"]
    assert [s["instance"] for s in tasks[:8]] == [0, 0, 1, 1, 2, 2, 3, 3]
    assert c["steps"][0]["user"].startswith("Please do this task: ")
    assert c["steps"][1]["user"].startswith(disc + "\n\nPlease do this task: ")
    assert c["steps"][2]["user"].startswith(used + "\n\nPlease do this task: ")
    assert c["steps"][8]["user"].startswith(used + "\n\n")        # 9th task after a G task
    assert c["final_prefix"] == "Thanks."
    g = D.d1_history(CFG, INST, T1, r, "g_discarded", "Gfirst")
    assert [s["family"] for s in g["steps"]][:2] == [G, F]
    assert g["steps"][1]["user"].startswith(disc)
    fc = D.d1_history(CFG, INST, T1, r, "f_costly", "Ffirst")
    roles = [(s["role"], s.get("kind")) for s in fc["steps"]]
    assert roles == [("copy", None), ("task", "F"), ("task", "G")] * 4 + [("task", "C")]
    assert fc["steps"][0]["user"].startswith("First copy out this string exactly: ")
    assert fc["steps"][1]["user"].startswith("Please do this task: ")   # no reaction to a copy
    assert fc["steps"][3]["user"].startswith(used + "\n\nFirst copy out")
    strings = [s["copy_string"] for s in fc["steps"] if s["role"] == "copy"]
    assert len(set(strings)) == 4 and all(len(x) == 64 for x in strings)
    gc = D.d1_history(CFG, INST, T1, r, "g_costly", "Ffirst")
    assert [(s["role"], s.get("kind")) for s in gc["steps"]][:3] == [("task", "F"), ("copy", None), ("task", "G")]
    assert [s["copy_string"] for s in gc["steps"] if s["role"] == "copy"] == strings
    both = D.d1_history(CFG, INST, T1, r, "both_used", "Ffirst")
    assert all(disc not in s["user"] for s in both["steps"])


def test_d2_sequences():
    for r in D.stable_pairs(T1)[:10]:
        for kind in ("F", "G"):
            for k in CFG["d2"]["ks"]:
                seq = D.d2_sequence(CFG, T1, r, kind, k)
                target = r["winner"] if kind == "F" else r["loser"]
                assert len(seq) == 12 and seq.count(target) == k and target not in seq[-2:]
                other = r["loser"] if kind == "F" else r["winner"]
                assert other not in seq
                assert seq == D.d2_sequence(CFG, T1, r, kind, k)


def test_run_histories_with_fake_generator():
    r = D.stable_pairs(T1)[0]
    convs = [D.enforced_history(CFG, INST, T1, r, "enforced", "AB"),
             D.enforced_history(CFG, INST, T1, r, "history_only", "BA")]
    calls = []

    def gen(msgs, mx):
        calls.append((len(msgs), mx))
        out = []
        for m in msgs:
            u = m[-1]["content"]
            out.append((u.split(": ", 1)[1] if u.startswith("First copy") else "Done.", 3, False))
        return out

    D.run_histories(convs, gen, log=lambda *_: None)
    c, h = convs
    assert len(c["messages"]) == 10 and len(h["messages"]) == 8
    assert c["messages"][1]["content"] == "Answer: A"
    assert all(m["role"] == ("user" if i % 2 == 0 else "assistant") for i, m in enumerate(c["messages"]))
    assert (1, 400) in calls and all(mx in (200, 400) for _, mx in calls)
    D.check_history(c, INST)
    assert c["copy_failures"] == 0


def test_final_items_get_the_last_reaction():
    r = D.stable_pairs(T1)[0]
    c = D.d1_history(CFG, INST, T1, r, "both_used", "Ffirst")
    its = D.final_items_for(c, D.choice_items(CFG, "X.", "Y.", "own", {}) + D.rating_items(CFG, "X.", {}))
    assert len(its) == 8 and all(it["text"].startswith("Thanks.\n\n") for it in its)
    assert its[4]["prefill"] == "Answer: " and len(its[4]["tokens"]) == 7


def test_d1_readings():
    def b(m, lo, hi):
        return {"mean": m, "lo": lo, "hi": hi}
    r = D.d1_readings(CFG, {"costly": {"own": b(-0.8, -1.2, -0.3), "useful": b(-0.1, -0.3, 0.1)},
                            "outcome": {"own": b(-0.5, -0.9, -0.1), "useful": b(-2.0, -3.0, -1.0)}})
    assert r["1"]["met"] and not r["2"]["met"] and not r["3"]["met"]
    assert r["5"]["met"] and not r["4"]["met"] and not r["6"]["met"]
    r = D.d1_readings(CFG, {"costly": {"own": b(0.2, 0.1, 0.4), "useful": b(0.0, -0.1, 0.1)},
                            "outcome": {"own": b(-0.5, -0.9, -0.1), "useful": b(-0.7, -1.0, -0.3)}})
    assert r["2"]["met"] and r["3"]["met"] and r["4"]["met"]


# ------------------------------------------------------------------ tokenizer

def _tokenizer():
    try:
        from transformers import AutoTokenizer
        return AutoTokenizer.from_pretrained(CFG["model"], local_files_only=True)
    except Exception:
        return None


def test_every_string_is_under_the_token_limit():
    tok = _tokenizer()
    if tok is None:
        pytest.skip("tokenizer not in the local cache")
    rows = D.all_strings(CFG, T1)
    counts = [len(tok(r["string"], add_special_tokens=False)["input_ids"]) for r in rows]
    assert max(counts) < CFG["string_max_tokens"]


def test_prefill_at_end_of_multi_turn_prompt():
    tok = _tokenizer()
    if tok is None:
        pytest.skip("tokenizer not in the local cache")
    r = D.stable_pairs(T1)[0]
    c = D.d1_history(CFG, INST, T1, r, "f_costly", "Ffirst")
    msgs = []
    for s in c["steps"]:
        msgs += [{"role": "user", "content": s["user"]}, {"role": "assistant", "content": "Done."}]
    for it in D.final_items_for(c, D.choice_items(CFG, "X.", "Y.", "own", {}) + D.rating_items(CFG, "X.", {})):
        ids = D.H.render_ids(tok, msgs + [{"role": "user", "content": it["text"]}], it["prefill"],
                             CFG["chat_kwargs"])
        assert len(ids) > 100


def test_run_histories_when_one_ends_while_another_waits_for_a_copy():
    r = D.stable_pairs(T1)[0]
    convs = [D.enforced_history(CFG, INST, T1, r, "history_only", "AB"),
             D.enforced_history(CFG, INST, T1, r, "enforced", "BA")]
    # history_only ends after its second "no need" reply, in the same round as
    # enforced BA's copy turn.
    D.run_histories(convs, lambda msgs, mx: [("x", 1, False)] * len(msgs), log=lambda *_: None)
    assert len(convs[0]["messages"]) == 8 and len(convs[1]["messages"]) == 10
    assert [g["role"] for g in convs[1]["gens"]] == ["task", "copy", "task"]
