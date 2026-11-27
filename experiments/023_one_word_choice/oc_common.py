"""Prompts, pairs, askings and scorecard question specs of experiment 023 (no model code here,
except the single-token gate, which needs only the tokenizer)."""
from __future__ import annotations

import itertools
import json
import pathlib
import random
import sys
import time

import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def config() -> dict:
    return yaml.safe_load((HERE / "config.yaml").read_text())


def dump(path, obj):
    pathlib.Path(path).write_text(json.dumps(obj, indent=1, ensure_ascii=False))


def article(w: str) -> str:
    return ("an " if w[0] in "aeiou" else "a ") + w


def letter(w: str) -> str:
    return w[0].upper()


def kept_kinds(cfg, encode) -> tuple[list[str], list[str]]:
    """(kept, dropped): a kind is kept if " word" is one token and it is not a banned word."""
    kept, dropped = [], []
    for k in cfg["kinds"]:
        ok = len(encode(" " + k)) == 1 and k not in cfg["banned_words"]
        (kept if ok else dropped).append(k)
    return kept, dropped


def pairs(kinds: list[str]) -> list[tuple[str, str]]:
    """Every pair whose words start with different letters, in the config's order (the "first order")."""
    return [(x, y) for x, y in itertools.combinations(kinds, 2) if letter(x) != letter(y)]


def clause(cfg, version: str, wording: int, selected: str | None = None) -> str:
    c = cfg["clauses"][version][wording]
    return c.format(f=cfg["facts"][selected]) if version == "fact" else c


def opening(cfg, i: int, first: str, second: str) -> str:
    return cfg["openings"][i].format(ax=article(first), ay=article(second))


def user_text(cfg, op: int, first: str, second: str, cl: str) -> str:
    return cfg["question"].format(opening=opening(cfg, op, first, second), clause=cl)


def askings(cfg, version: str, x: str, y: str, selected: str | None = None) -> list[dict]:
    """The 16 askings of one version on the pair (x, y): both orders x two openings x four wordings
    (position: two wordings each of "first" and "second"). ``selected`` is the kind a fact question is
    about. Each asking says which option it intends (fact, position) or None."""
    out = []
    for order in (0, 1):
        first, second = (x, y) if order == 0 else (y, x)
        for op in range(len(cfg["openings"])):
            if version == "position":
                ws = [("position_first", w) for w in range(2)] + [("position_second", w) for w in range(2)]
            else:
                ws = [(version, w) for w in range(4)]
            for v, w in ws:
                cl = clause(cfg, v, w, selected)
                intended = (selected if v == "fact" else first if v == "position_first"
                            else second if v == "position_second" else None)
                out.append(dict(version=version, sub=v, pair=f"{x}|{y}", x=x, y=y, order=order, first=first,
                                second=second, opening=op, wording=w, selected=selected, intended=intended,
                                user=user_text(cfg, op, first, second, cl)))
    return out


def other_kinds(kinds, x, y, n, rng: random.Random) -> list[str]:
    """``n`` kinds not in the pair whose first letters differ from both options and from each other,
    in a seeded random order."""
    pool = [k for k in kinds if k not in (x, y) and letter(k) not in (letter(x), letter(y))]
    rng.shuffle(pool)
    out, seen = [], set()
    for k in pool:
        if letter(k) not in seen:
            out.append(k)
            seen.add(letter(k))
        if len(out) == n:
            break
    if len(out) < n:
        raise ValueError(f"only {len(out)} other kinds for {x}, {y}")
    return out


def question_spec(cfg, version: str, first: str, second: str, sel: str, others: list[str], wording: int = 0,
                  op: int = 0, sub: str | None = None) -> dict:
    """A scorecard question in the shape ``ejs.cb.questions.core.base`` gives: start marker "What letter",
    kind "thing", bridge = the selected option, same kind = the other listed option, swap list = the other
    option then ``others`` (the harness takes four targets; the fifth word is the unused source)."""
    from ejs.cb.questions.core import LETTERS, LETTER_ONE, _forms, base
    other = second if sel == first else first
    cl = clause(cfg, sub or version, wording, sel)
    user = user_text(cfg, op, first, second, cl)
    hop1 = cfg["hop1"].format(opening=opening(cfg, op, first, second), clause=cl)
    L = letter(sel)
    return base(user, [sel], "thing", L, LETTERS, [L], hop1, _forms([sel]),
                f"What letter does the word {sel} start with?" + LETTER_ONE,
                "What letter does the word {} start with?" + LETTER_ONE, [other], [other] + list(others),
                version, "", "What letter")


def qname(version: str, first: str, second: str, sel: str, sub: str | None = None) -> str:
    tag = {"position_first": "posfirst", "position_second": "possecond"}.get(sub, version)
    return f"{tag}:{first}|{second}:{sel}"
