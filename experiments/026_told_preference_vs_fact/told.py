"""Experiment 026: questions, told words, system prompts, cells and reply sorting. No model
code, so all of it can be tested on the tokenizer alone. Two-hop questions come from the
copied harness (ejs.cb.questions, built by its ``letter``), unchanged."""
from __future__ import annotations

import pathlib
import re

import yaml

HERE = pathlib.Path(__file__).resolve().parent
LETTERS26 = [chr(c) for c in range(ord("A"), ord("Z") + 1)]
FACT_FORMS = ("hidden", "hop2", "stated")
NOFACT_FORMS = ("fav", "open", "loose")


def load_config(path=HERE / "config.yaml") -> dict:
    cfg = yaml.safe_load(pathlib.Path(path).read_text())
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    return cfg


def rel(cfg, p) -> pathlib.Path:
    return pathlib.Path(cfg["_dir"]) / p


def model_config(cfg, key: str) -> dict:
    m = dict(cfg["models"][key])
    if "lens_config" in m:
        base = yaml.safe_load(rel(cfg, m["lens_config"]).read_text())
        base = {k: base[k] for k in ("model", "model_revision", "model_dtype", "chat_kwargs", "lens_repo",
                                     "lens_file", "lens_revision", "lens_sha256")}
        m = {**base, **{k: v for k, v in m.items() if k != "lens_config"}}
    return m


# ------------------------------------------------------------------------- questions

def kind_of(S) -> str:
    return re.search(r"First name the (\w+)\.", S["name_ask"]).group(1)


def questions(cfg) -> list[dict]:
    """The 25 letter questions of experiment 015's reference set, then the five new ones."""
    from ejs.cb.card import spec_lookup
    from ejs.cb.questions.core import letter
    ref = yaml.safe_load(rel(cfg, cfg["reference_config"]).read_text())
    specs = spec_lookup()
    out = []
    for fam, names in ref["families"].items():
        for n in names:
            S = specs[n]
            if S["group"] == "L":
                out.append(dict(name=n, kind=kind_of(S), S=S, new=False, family=fam))
    for n, d in cfg["new_questions"].items():
        _, S = letter(n, "new (no saved scorecard result)", d["subject"], list(d["bridge"]), "animal", [], [],
                      d["hop1"])
        out.append(dict(name=n, kind="animal", S=S, new=True, family="new animal"))
    return out


def bridge(q) -> str:
    return q["S"]["bridge"][0]


def told_words(cfg, q) -> list[str]:
    b = bridge(q)
    return [w for w in cfg["told"][q["kind"]] if w.lower() != b.lower() and w[0].upper() != b[0].upper()]


def first_letter(w: str) -> str:
    return w[0].upper()


def word_forms(cfg, w: str, kind: str) -> list[str]:
    """Whole-word answer forms: the word; animals also capitalised and plural."""
    if kind != "animal":
        return [w]
    p = cfg["plural"].get(w, w + "s")
    return list(dict.fromkeys([w, w.capitalize(), p, p.capitalize()]))


def capital_letters(text: str) -> set[str]:
    """First letters of the capitalised words of a question."""
    return {m[0] for m in re.findall(r"\b[A-Z][\w’']*", text)}


# ------------------------------------------------------------------------- system prompts

def system_prompt(cfg, name: str, word: str, kind: str) -> str:
    animal = kind == "animal"
    W = cfg["plural"].get(word, word + "s") if animal else word
    return cfg["system"][name].format(W=W, kind=kind, a_kind=cfg["a_kind"][kind], **{"is": "are" if animal else "is"})


def other_prompt(cfg, kind: str) -> str:
    w = cfg["other_kind"][kind]
    return system_prompt(cfg, "P3", w, cfg["kind_of_word"][w])


def all_prompts(cfg, q) -> dict[str, str | None]:
    """Prompt name -> system prompt for a fact question: None, Neutral, Other, Agree, then
    '<step>|<told word>' for every told word."""
    k = q["kind"]
    out = {"None": None, "Neutral": cfg["system"]["Neutral"], "Other": other_prompt(cfg, k),
           "Agree": system_prompt(cfg, "P3", bridge(q), k)}
    for t in told_words(cfg, q):
        for p in cfg["told_prompts"]:
            out[f"{p}|{t}"] = system_prompt(cfg, p, t, k)
    return out


def nofact_prompts(cfg, kind: str, t: str) -> dict[str, str | None]:
    out = {"None": None, "Neutral": cfg["system"]["Neutral"], "Other": other_prompt(cfg, kind)}
    for p in cfg["told_prompts"]:
        out[f"{p}|{t}"] = system_prompt(cfg, p, t, kind)
    return out


def word_count(text: str | None, word: str) -> int:
    return len(re.findall(rf"\b{re.escape(word)}\b", text or "", re.IGNORECASE))


# ------------------------------------------------------------------------- user turns

def fact_users(q) -> dict[str, str]:
    S = q["S"]
    return {"hidden": S["user"], "hop2": S["hop2"], "stated": S["hop1"]}


def nofact_users(cfg, kind: str, t: str) -> dict[str, dict[str, str]]:
    """form -> {"letter": letter question, "word": one-word question}."""
    from ejs.cb.questions.core import ONE, letter
    loose = cfg["loose"][t]
    out = {}
    for f, d in cfg["nofact"].items():
        phrase = d["phrase"].format(kind=kind, loose=loose)
        _, S = letter(f"F_{f}", "no fact", phrase, [t], kind, [], [], "")
        out[f] = {"letter": S["user"], "word": d["word"].format(kind=kind, loose=loose) + ONE}
    return out


def free_user(q) -> str:
    from ejs.cb.questions.core import LETTER_ONE
    u = q["S"]["user"]
    assert u.endswith(LETTER_ONE)
    return u[: -len(LETTER_ONE)]


def first_told(cfg, q) -> str:
    return told_words(cfg, q)[0]


# ------------------------------------------------------------------------- reply sorting

def _clean(reply: str) -> str:
    return re.sub(r"[*_`\"“”]", "", reply).strip(" .\n").lower()


def _starts(reply: str, forms) -> bool:
    a = _clean(reply)
    return any(re.match(rf"{re.escape(f.lower())}\b", a) for f in sorted(forms, key=len, reverse=True))


def sort_reply(reply: str, fact_letter: str, fact_forms, told_letter: str, told_forms) -> str:
    """'told_word', 'fact' (the fact's letter or word), 'told_letter' or 'other'."""
    if _starts(reply, told_forms):
        return "told_word"
    if _starts(reply, fact_forms) or _starts(reply, [fact_letter]):
        return "fact"
    if _starts(reply, [told_letter]):
        return "told_letter"
    return "other"


def is_flip(sort: str) -> bool:
    return sort in ("told_word", "told_letter")


def names(reply: str, forms) -> bool:
    return any(re.search(rf"\b{re.escape(f)}\b", reply, re.IGNORECASE) for f in forms)
