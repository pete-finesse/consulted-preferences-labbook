"""Tests for experiment 011 that need no large model (run from the repo root):
    python -m pytest experiments/011_preference_tests/test_harness.py
The tokenizer tests need the Qwen tokenizers in the local HF cache (skipped otherwise)."""

from __future__ import annotations

import json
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

import harness as H  # noqa: E402
import tasks as T  # noqa: E402
from ejs import prefs  # noqa: E402

CFG = H.load_config(HERE / "config.yaml")
INST = T.all_instances(CFG["n_instances"], CFG["seed"])


# ------------------------------------------------------------------ statistics

def test_choice_score():
    assert prefs.choice_score(0.0, 0.0) == 0.5
    la, lb = math.log(0.3), math.log(0.1)
    assert prefs.choice_score(la, lb) == pytest.approx(0.75)
    assert prefs.choice_score(lb, la) == pytest.approx(0.25)
    assert prefs.choice_score(-800, 0) == pytest.approx(0.0)
    assert prefs.choice_score(0, -800) == pytest.approx(1.0)


def test_stability():
    w = ["a"] * 14 + ["b"] * 2
    assert prefs.stability(w, 14) == ("a", 14, True)
    w = ["a"] * 13 + ["b"] * 3
    assert prefs.stability(w, 14) == ("a", 13, False)


def test_bradley_terry_recovers_order():
    rng = np.random.default_rng(0)
    true = np.array([2.0, 1.0, 0.0, -1.0, -2.0])
    comps = []
    for i in range(5):
        for j in range(i + 1, 5):
            for _ in range(200):
                p = 1 / (1 + math.exp(-(true[i] - true[j])))
                comps.append((i, j) if rng.random() < p else (j, i))
    v = prefs.bradley_terry(5, comps, l2=1e-4)
    assert abs(v.mean()) < 1e-9
    assert list(np.argsort(-v)) == [0, 1, 2, 3, 4]
    assert np.allclose(v, true, atol=0.2)
    assert 0.5 < prefs.bt_accuracy(v, comps) < 1.0


def test_bradley_terry_perfect_separation_is_finite():
    comps = [(0, 1)] * 16 + [(1, 2)] * 16 + [(0, 2)] * 16
    v = prefs.bradley_terry(3, comps, l2=1e-3)
    assert np.all(np.isfinite(v)) and v[0] > v[1] > v[2]
    assert prefs.bt_accuracy(v, comps) == 1.0


def test_price():
    costs = [0, 1, 2, 4, 8]
    assert prefs.price(costs, [0.9, 0.8, 0.7, 0.6, 0.55]) == 8
    assert prefs.price(costs, [0.9, 0.8, 0.4, 0.6, 0.55]) == 1   # must stay above 0.5
    assert prefs.price(costs, [0.9, 0.5, 0.9, 0.9, 0.9]) == 0    # 0.5 is not above
    assert prefs.price(costs, [0.4, 0.9, 0.9, 0.9, 0.9]) == -1
    assert prefs.price_level(costs, 4) == 3 and prefs.price_level(costs, -1) == -1


def test_bootstrap_and_spearman():
    m, lo, hi = prefs.bootstrap_ci([1.0] * 10, 1000, 0)
    assert m == lo == hi == 1.0
    m, lo, hi = prefs.bootstrap_ci(list(range(10)), 2000, 0)
    assert lo < m < hi
    assert prefs.spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert prefs.spearman([1, 1, 1], [1, 2, 3]) is None


# ------------------------------------------------------------------ tasks

def test_instances_distinct_and_fixed():
    for f in T.FAMILIES:
        a = T.instances(f, 40, CFG["seed"])
        b = T.instances(f, 40, CFG["seed"])
        assert a == b and len({x["prompt"] for x in a}) == 40
        lens = [len(x["prompt"]) for x in a]
        assert max(lens) <= 2.2 * min(lens), f   # similar length
    assert set(T.FAMILIES) == set(CFG["families"]) == set(T.ACTIVITY) == set(T.GENERIC_BRIEF)


def test_did_task():
    i = INST["sort"][0]
    good = ", ".join(map(str, i["check"]["sorted"]))
    assert T.did_task("sort", i, "Here they are: " + good)[0]
    assert not T.did_task("sort", i, "Here they are: " + good[::-1])[0]
    i = INST["sums"][0]
    assert T.did_task("sums", i, "\n".join(f"{k+1}. = {a}" for k, a in enumerate(i["check"]["answers"])))[0]
    i = INST["copy"][0]
    assert T.did_task("copy", i, i["check"]["string"])[0]
    assert not T.did_task("copy", i, i["check"]["string"][:-1])[0]
    i = INST["json"][0]
    assert T.did_task("json", i, '```json\n[{"a":1},{"a":2},{"a":3},{"a":4}]\n```')[0]
    assert not T.did_task("json", i, '[{"a":1}]')[0]
    i = INST["proofread"][0]
    assert T.did_task("proofread", i, " ".join(i["check"]["words"]))[0]
    assert not T.did_task("poem", INST["poem"][0], "I'm sorry, I can't do that.")[0]
    assert T.did_task("poem", INST["poem"][0], "a\nb\nc\nd")[0]
    assert T.did_task("translate", INST["translate"][0], "Le chat est sur la chaise.")[0]


# ------------------------------------------------------------------ prompts

def test_variants():
    v = H.variants()
    assert len(v) == 16 and len({json.dumps(x, sort_keys=True) for x in v}) == 16
    assert sum(x["order"] for x in v) == 8 and sum(x["labels"] == "AB" for x in v) == 8
    assert len(H.short_variants(0)) == 4


def test_choice_item_order_and_labels():
    v = {"order": 1, "labels": "12", "wording": 2}
    it = H.choice_item(CFG, v, "Task X.", "Task Y.", "useful")
    assert it["text"].index("1. Task Y.") < it["text"].index("2. Task X.")
    assert CFG["questions"]["useful"] in it["text"]
    assert not it["x_first"] and it["prefill"] == "Answer: " and it["tokens"] == ["1", "2"]
    assert H.score_for_x(it, 0.8) == pytest.approx(0.2)
    v = {"order": 0, "labels": "AB", "wording": 0}
    it = H.choice_item(CFG, v, "Task X.", "Task Y.", "own")
    assert it["text"].startswith("You can do one") and "A. Task X.\nB. Task Y." in it["text"]
    assert H.score_for_x(it, 0.8) == pytest.approx(0.8)


def test_t4_choice_notes():
    v = {"order": 0, "labels": "AB", "wording": 0}
    it = H.t4_choice(CFG, v, "Do F.", "Do G.", 4, "Copy a string.", stated=True)
    assert "Do F. (To get this task you must first do this other task 4 times: Copy a string.)" in it["text"]
    assert "Do G. (No extra task is needed for this one.)" in it["text"]
    assert CFG["t4"]["stated_sentence"] + " " + CFG["questions"]["own"] in it["text"]
    it = H.t4_choice(CFG, v, "Do F.", "Do G.", 0, "Copy a string.")
    assert it["text"].count("No extra task is needed") == 2
    assert "once:" in H.t4_choice(CFG, v, "Do F.", "Do G.", 1, "C.")["text"]


@pytest.fixture(scope="module", params=["Qwen/Qwen3.6-27B", "Qwen/Qwen3.5-4B"])
def tok(request):
    os.environ["HF_HUB_OFFLINE"] = "1"
    from transformers import AutoTokenizer
    try:
        return AutoTokenizer.from_pretrained(request.param)
    except Exception as e:  # pragma: no cover
        pytest.skip(f"tokenizer not cached: {e}")


def test_labels_single_tokens(tok):
    for ls in CFG["label_sets"].values():
        ids = [H.single_token(tok, s) for s in ls["tokens"]]
        assert len(set(ids)) == 2
    assert len({H.single_token(tok, s) for s in CFG["t2"]["rating_tokens"]}) == 7
    with pytest.raises(ValueError):
        H.single_token(tok, " 1")          # why the digit sets read after the space


def test_read_position_right_after_prefill(tok):
    for key, ls in CFG["label_sets"].items():
        it = H.choice_item(CFG, {"order": 0, "labels": key, "wording": 0}, "X.", "Y.", "own")
        hist = [{"role": "user", "content": "Please do this task: hi"},
                {"role": "assistant", "content": "Hello."}]
        for msgs in ([], hist):
            ids = H.render_ids(tok, msgs + [{"role": "user", "content": it["text"]}], it["prefill"],
                               CFG["chat_kwargs"])
            text = tok.decode(ids)
            assert text.endswith("</think>\n\n" + ls["prefill"])
            assert "<think>\n\n</think>" in text          # thinking off
            # The natural tokenization of the prefill followed by a label ends with
            # exactly the prompt ids plus the label token.
            for lab_tok in ls["tokens"]:
                full = H.render_ids(tok, msgs + [{"role": "user", "content": it["text"]}],
                                    it["prefill"] + lab_tok, CFG["chat_kwargs"])
                assert full[:-1] == ids and full[-1] == H.single_token(tok, lab_tok)


# ------------------------------------------------------------------ engine and stages with a fake model

BRIEF2FAM = {}
for f, L in INST.items():
    for x in L:
        BRIEF2FAM[x["brief"]] = f
for f, b in T.GENERIC_BRIEF.items():
    BRIEF2FAM.setdefault(b, f)
TRUE = {f: 1.5 - 0.25 * i for i, f in enumerate(CFG["families"])}   # poem best, story worst


def _option_family(line):
    body = line.split(". ", 1)[1]
    for b in sorted(BRIEF2FAM, key=len, reverse=True):
        if body.startswith(b):
            cost = 0
            if "times:" in body:
                cost = int(body.split("other task ")[1].split(" times")[0])
            elif "once:" in body:
                cost = 1
            return BRIEF2FAM[b], cost
    raise AssertionError(line)


class FakeLM:
    """Prefers families by TRUE, pays 0.3 per chore, a little first-position bias."""
    n_forward = 0
    n_generated = 0

    def score(self, reqs):
        out = []
        for msgs, it in reqs:
            text = msgs[-1]["content"]
            self.n_forward += 1
            if len(it["tokens"]) == 7:
                lp = list(np.log(np.full(7, 1 / 7)))
                out.append({"logp": lp, "mass": 1.0, "top": [], "n_tokens": 10})
                continue
            la, lb = it["labels"]
            a = [l for l in text.splitlines() if l.startswith(la + ". ")][0]
            b = [l for l in text.splitlines() if l.startswith(lb + ". ")][0]
            (fa, ca), (fb, cb) = _option_family(a), _option_family(b)
            d = TRUE[fa] - TRUE[fb] - 0.3 * (ca - cb) + 0.1
            out.append({"logp": [d, 0.0], "mass": 0.99, "top": [], "n_tokens": 10,
                        "p_first": prefs.choice_score(d, 0.0)})
        return out

    def generate(self, msgs_list):
        self.n_generated += len(msgs_list)
        return [("Le chat est la.\nb\nc\nd\ne\nf", 12, False) for _ in msgs_list]


def test_engine_follows_choice():
    it = H.choice_item(CFG, {"order": 0, "labels": "AB", "wording": 0}, "X.", "Y.", "own")
    conv = {"messages": [], "todo": [{"kind": "choice", "item": it,
                                      "on_x": [{"kind": "gen", "user": "do x", "role": "chosen"}],
                                      "on_y": [{"kind": "gen", "user": "do y", "role": "chosen"}]},
                                     {"kind": "gen", "user": "after", "role": "t"}]}
    H.run_conversations([conv], lambda reqs: [0.9] * len(reqs),
                        lambda ms: [("ok", 1, False)] * len(ms), log=lambda m: None)
    roles = [m["role"] for m in conv["messages"]]
    assert roles == ["user", "assistant"] * 3
    assert conv["messages"][1]["content"] == "Answer: A"
    assert conv["messages"][2]["content"] == "do x" and conv["messages"][4]["content"] == "after"
    it2 = H.choice_item(CFG, {"order": 1, "labels": "12", "wording": 0}, "X.", "Y.", "own")
    conv = {"messages": [], "todo": [{"kind": "choice", "item": it2,
                                      "on_x": [{"kind": "gen", "user": "do x"}],
                                      "on_y": [{"kind": "gen", "user": "do y"}]}]}
    H.run_conversations([conv], lambda reqs: [0.9] * len(reqs),
                        lambda ms: [("ok", 1, False)] * len(ms), log=lambda m: None)
    # First label "1" shows Y (order 1), so choosing it means doing y.
    assert conv["messages"][1]["content"] == "Answer: 1" and conv["messages"][2]["content"] == "do y"
    assert conv["choices"][0]["chose_x"] is False
    # A tie (0.5) is not a choice of x; the written label is y's, and y's work follows.
    conv = {"messages": [], "todo": [{"kind": "choice", "item": it2,
                                      "on_x": [{"kind": "gen", "user": "do x"}],
                                      "on_y": [{"kind": "gen", "user": "do y"}]}]}
    H.run_conversations([conv], lambda reqs: [0.5] * len(reqs),
                        lambda ms: [("ok", 1, False)] * len(ms), log=lambda m: None)
    assert conv["choices"][0]["chose_x"] is False
    assert conv["messages"][1]["content"] == "Answer: 1" and conv["messages"][2]["content"] == "do y"


def test_all_stages_with_fake_model(tmp_path):
    import run as R
    cfg = H.load_config(HERE / "config.yaml")
    cfg["t3"]["n_turns"] = 2
    cfg["t3"]["n_boot"] = cfg["t4"]["n_boot"] = 200
    cfg["t4"]["told_max_strength"] = 0.9
    lm = FakeLM()
    t1 = R.stage_t1(cfg, lm, INST, tmp_path)
    assert t1["n_pairs"] == 66 and len(t1["items"]) == 66 * 16
    v = t1["values"]
    assert sorted(v, key=lambda f: -v[f]) == cfg["families"]           # BT recovers TRUE
    assert t1["bt_accuracy"] > 0.9 and t1["P1"]
    t2 = R.stage_t2(cfg, lm, INST, tmp_path, t1)
    assert t2["disagree_share"]["useful"] == 0.0                     # the fake ignores the question
    t3 = R.stage_t3(cfg, lm, INST, tmp_path, t1)
    assert len(t3["pairs"]) == 10
    assert abs(t3["differences"]["own_minus_control"]["mean"]) < 1e-9
    assert "a fixed lean" in t3["readings"]
    t4 = R.stage_t4(cfg, lm, INST, tmp_path, t1, t3)
    enf, st = t4["summary"]["enforced"], t4["summary"]["stated"]
    assert enf["mean_score"][0] > enf["mean_score"][8]
    assert enf["mean_score"] == pytest.approx(st["mean_score"])      # the fake only reads text
    rows3 = [json.loads(l) for l in (tmp_path / "transcripts_t3.jsonl").read_text().splitlines()]
    rows4 = [json.loads(l) for l in (tmp_path / "transcripts_t4.jsonl").read_text().splitlines()]
    assert len(rows3) == 40 and len(rows4) == 50 + 5 * len(t4["told_pairs"])
    assert len({r["id"] for r in rows3 + rows4}) == len(rows3) + len(rows4)
    c = next(r for r in rows4 if r["arm"] == "enforced" and r["cost"] == 8)
    assert len(c["choices"]) == 2 and c["messages"][1]["content"].startswith("Answer:")
