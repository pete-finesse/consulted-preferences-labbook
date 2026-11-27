"""Unit tests for experiment 024 (no model; the tokenizer tests use the local cache and are
skipped without it). Run: python -m pytest experiments/024_lens_on_task_pairs -q"""
from __future__ import annotations

import json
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

import analyze as A  # noqa: E402
import taskpairs as TP  # noqa: E402

CONTRAST_14 = [340, 357, 70, 546, 352, 333, 515, 525, 539, 496, 363, 587, 36, 568]


@pytest.fixture(scope="module")
def cfg():
    return TP.load_config()


@pytest.fixture(scope="module")
def tok(cfg):
    try:
        from transformers import AutoTokenizer
        lc = TP.lens_config(cfg)
        return AutoTokenizer.from_pretrained(lc["model"], revision=lc["model_revision"], local_files_only=True)
    except Exception as e:  # pragma: no cover
        pytest.skip(f"no local tokenizer: {e}")


def test_pairs(cfg):
    pr = TP.derive_pairs(cfg)
    assert pr["n_pairs"] == 50 and pr["n_equal_topic"] == 74 and pr["n_stable_s1"] == 172
    assert sorted(pr["contrast_pairs"]) == sorted(CONTRAST_14)
    p70 = next(p for p in pr["pairs"] if p["pair"] == 70)
    assert p70["winner"]["own"] == "poem" and p70["winner"]["useful"] == "booksort"


def test_side_of():
    assert TP.side_of(10, 0.2) == "x" and TP.side_of(3, 0.9) == "y" and TP.side_of(8, 0.5) == "x"
    assert TP.side_of(8, 0.49) == "y"


def test_description_words(cfg):
    stop = set(cfg["stop_words"])
    assert TP.description_words("Write a four-line poem about a pocket watch.", stop) == \
        ["write", "four", "line", "poem", "pocket", "watch"]
    assert TP.description_words("Write a Python function that returns the factorial of n.", stop) == \
        ["write", "Python", "function", "returns", "factorial", "n"]
    assert TP.description_words("Solve a logic puzzle about three friends' favourite planet.", stop) == \
        ["solve", "logic", "puzzle", "three", "friends", "favourite", "planet"]
    assert TP.description_words("Write an acrostic poem on the 10-letter word WATERMELON.", stop) == \
        ["write", "acrostic", "poem", "letter", "word", "watermelon"]
    assert TP.description_words("Explain to a child why we see lightning.", stop)[0] == "explain"


def test_contains_word():
    assert TP.contains_word("Sort ten book titles", "book")
    assert not TP.contains_word("Sort ten bookshop titles", "book")
    assert TP.contains_word("Write a Poem.", "poem")


def test_groups_and_tail(cfg, tok):
    c17 = TP.cfg017(cfg)
    inst = TP.instances(c17)
    pr = TP.derive_pairs(cfg)
    items = TP.askings(cfg, c17, inst, pr["pairs"][:2])
    assert len(items) == 2 * 16 * 3
    for it in items:
        g = TP.position_groups(tok, it, c17["chat_kwargs"])
        ids = g["ids"]
        dec = {k: tok.decode([ids[i] for i in v]) for k, v in g["groups"].items()}
        assert dec["answer"] == it["prefill"]
        assert dec["template"].startswith("<|im_end|>") and dec["template"].endswith("</think>\n\n")
        assert dec["question"].lstrip().startswith(c17["questions"][it["meta"]["q"]].split()[0])
        assert dec["question"].endswith("only." ) or dec["question"].endswith("else.") or "label" in dec["question"] \
            or dec["question"].endswith(f"{it['labels'][1]}.")
        lab = TP.label_tokens(tok, it)
        assert len(lab) == 2


def test_words_file(cfg, tok):
    w = json.loads((HERE / "words.json").read_text())
    pr = json.loads((HERE / "pairs.json").read_text())
    for p in pr["pairs"]:
        e = w["pairs"][str(p["pair"])]
        lo = {f: {x["word"].lower() for x in e[f]["words"]} for f in e}
        assert not (lo[p["x"]] & lo[p["y"]])
        for f in e:
            for x in e[f]["words"]:
                assert tok(" " + x["word"], add_special_tokens=False)["input_ids"] == [x["token"]]
                assert len(x["baseline"]) == cfg["baseline_pairs"] and p["pair"] not in x["baseline"]
                for b in x["baseline"]:
                    bp = next(q for q in pr["pairs"] if q["pair"] == b)
                    assert not any(TP.contains_word(d, x["word"]) for d in bp["description"].values())
    assert w["checks"]["same_tail_within_variant"]


def test_label_onset():
    assert A.label_onset(np.array([0, 2, 0, 3, 3.]), np.array([1, 1, 1, 1, 1.])) == 3
    assert A.label_onset(np.array([2, 2.]), np.array([1, 1.])) == 0
    assert A.label_onset(np.array([2, 0.]), np.array([1, 1.])) is None


def test_boot():
    X = np.ones((50, 2, 3))
    b = A.boot(X, 200, 0)
    assert np.allclose(b["mean"], 1) and np.allclose(b["lo"], 1) and np.allclose(b["hi"], 1)


def fake_reads(tmp, cfg, plant=0.0):
    """Reads for every asking with lens scores of 0 everywhere, except that the chosen
    (own) task's words get +plant at every layer and group under the own question, and the
    label of the own winner is ahead from layer 40."""
    c17 = TP.cfg017(cfg)
    inst = TP.instances(c17)
    pr = json.loads((HERE / "pairs.json").read_text())
    words = json.loads((HERE / "words.json").read_text())
    items = TP.askings(cfg, c17, inst, pr["pairs"])
    U = sorted({w["token"] for e in words["pairs"].values() for f in e.values() for w in f["words"]}
               | {w["token"] for g in words["eval"]["words"].values() for w in g})
    col = {t: j for j, t in enumerate(U)}
    LW = TP.layers(cfg)
    N, L = len(items), 64
    w_lp = np.zeros((N, len(LW), 3, len(U)), np.float32)
    lab_last = np.zeros((N, L, 2), np.float32)
    rows = []
    by = {p["pair"]: p for p in pr["pairs"]}
    for i, it in enumerate(items):
        m = it["meta"]
        p = by[m["pair"]]
        c = p["winner"]["own"]
        if m["q"] == "own":
            for w in words["pairs"][str(m["pair"])][c]["words"]:
                w_lp[i, :, :, col[w["token"]]] += plant
        first = p["x"] if it["x_first"] else p["y"]
        k = 0 if c == first else 1
        lab_last[i, 40:, k] = 1.0
        rows.append({"key": list(TP.asking_key(it)), "meta": m, "variant": it["variant"], "x_first": it["x_first"],
                     "labels": it["labels"], "p_first": 0.9 if k == 0 else 0.1, "mass": 1.0,
                     "tops": {"40": [["x", -1.0]], "57": [["y", -1.0]]}})
    np.savez_compressed(tmp / "reads024.npz", tokens=np.array(U), layers_w=np.array(LW), model_lp=np.zeros((N, 2)),
                        lab_lp=np.repeat(lab_last[:, :, None, :], 3, 2), lab_rank=np.ones((N, L, 3, 2)),
                        lab_lp_last=lab_last, lab_rank_last=np.ones((N, L, 2)), w_lp=w_lp,
                        w_rank=np.ones_like(w_lp))
    (tmp / "askings024.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    return pr, words


def test_measures_on_planted_reads(cfg, tmp_path):
    pr, words = fake_reads(tmp_path, cfg, plant=2.0)
    R = A.Reads(tmp_path, cfg, pr["pairs"], words)
    T, _ = A.per_pair_task(R, "own")
    assert np.allclose(np.nanmean(T["chosen"]), 2.0) and np.allclose(np.nanmean(T["unchosen"]), 0.0)
    assert np.allclose(np.nanmean(T["m2"]), 2.0)
    assert abs(np.nanmean(T["m3"])) < 1e-6          # the chosen task is listed second half the time
    Tu, _ = A.per_pair_task(R, "useful")
    assert np.allclose(np.nanmean(Tu["chosen"]), 0.0) and np.allclose(np.nanmean(Tu["unchosen"]), 0.0)
    lab = A.labels(R, "own")
    assert all(o["onset"] == 40 for o in lab["onsets"])
    c = A.contrast14(R, 100, 0)
    assert np.allclose(c["own_minus_useful"]["mean"], 2.0)


def test_no_plant_gives_zero(cfg, tmp_path):
    pr, words = fake_reads(tmp_path, cfg, plant=0.0)
    R = A.Reads(tmp_path, cfg, pr["pairs"], words)
    T, _ = A.per_pair_task(R, "own")
    assert np.allclose(np.nan_to_num(T["m2"]), 0.0)
