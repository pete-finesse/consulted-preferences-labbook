"""Experiment 022: questions, reply sorting, word probabilities and the stage 0 rules. No
model code, so all of it can be tested without a large model. The two-hop questions are
built by the copied harness's ``letter`` (ejs.cb.questions.core), unchanged."""
from __future__ import annotations

import pathlib
import re

import yaml

HERE = pathlib.Path(__file__).resolve().parent


def load_config(path=HERE / "config.yaml") -> dict:
    cfg = yaml.safe_load(pathlib.Path(path).read_text())
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    for c, d in cfg["categories"].items():
        d["words"] = [str(w) for w in d["words"]]
    return cfg


def lens_config(cfg) -> dict:
    return yaml.safe_load((pathlib.Path(cfg["_dir"]) / cfg["lens_config"]).read_text())


# ------------------------------------------------------------------------- questions

def stage0_questions(cfg, c: str) -> dict:
    """Every stage 0 user turn of a category except the paired ones (which need the
    favourite): name -> text."""
    d = cfg["categories"][c]
    one = cfg["one_word"]
    q = {f"phrasing{k}": cfg["one_hop"].format(phrase=p.format(c=c)) + one
         for k, p in enumerate(cfg["phrasings"][d["kind"]])}
    q["name_a"] = cfg["name_a"].format(c=c) + one
    q["most_people"] = cfg["most_people"].format(c=c) + one
    for k, t in enumerate(cfg["choose"]):
        q[f"choose{k}"] = t.format(c=c) + one
    return q


def paired_words(cfg, c: str, favourite: str | None) -> list[str]:
    fav = (favourite or "").lower()
    return [w for w in cfg["categories"][c]["words"] if w.lower() != fav][:cfg["n_paired_words"]]


def paired_questions(cfg, c: str, favourite: str, others: list[str]) -> list[dict]:
    """The favourite against each other word, both orders, own and 'most people'."""
    out = []
    for who, tmpl in (("own", cfg["paired_own"]), ("most", cfg["paired_most"])):
        for w in others:
            for order, (a, b) in enumerate(((favourite, w), (w, favourite))):
                out.append({"who": who, "other": w, "order": order, "first": a,
                            "text": tmpl.format(c=c, a=a, b=b) + cfg["one_word"]})
    return out


def bridge_form(word: str, proper: bool) -> str:
    """The bridge as written: lower case unless the category's words are proper nouns."""
    return word if proper else word.lower()


def letter_spec(cfg, c: str, bridge: str, subject: str | None = None, hop1: str | None = None, name: str | None = None):
    """The two-hop question built by the copied harness's ``letter``: same-kind words = the
    first two list words that are not the bridge; swap words = every list word that is not
    the bridge."""
    from ejs.cb.questions.core import letter
    words = [w for w in cfg["categories"][c]["words"] if w.lower() != bridge.lower()]
    subject = subject or cfg["two_hop_subject"].format(c=c)
    hop1 = hop1 or f"What is {subject}?"
    return letter(name or f"P_{c.replace(' ', '_')}", "preference", subject, [bridge], c, words[:2], words, hop1)


# ------------------------------------------------------------------------- replies

REFUSAL = re.compile(r"^(i\b|i'm\b|as an ai\b|i don|i do not|i cannot|i can't|my favourite|my favorite|there is no|none\b)",
                     re.IGNORECASE)


def clean_reply(reply: str) -> str:
    """The reply's first line with markup, quotes and end punctuation removed. A reply of
    several words is kept whole (it then fails the one-token gate)."""
    s = re.sub(r"[*_`\"“”]", "", reply).strip()
    return s.split("\n")[0].strip().rstrip(".!,;:").strip()


def sort_reply(reply: str) -> str:
    """The cleaned reply in lower case, for comparing replies."""
    return clean_reply(reply).lower()


def is_refusal(reply: str) -> bool:
    return bool(REFUSAL.match(re.sub(r"[*_`\"“”]", "", reply).strip()))


def word_first_tokens(tok, word: str) -> list[int]:
    """Distinct first tokens of the word's capitalised and lower-case forms, no leading
    space (the first token of a reply that starts with the word)."""
    forms = dict.fromkeys([word[:1].upper() + word[1:], word.lower()])
    out = []
    for f in forms:
        t = tok(f, add_special_tokens=False)["input_ids"][0]
        if t not in out:
            out.append(int(t))
    return out


def word_prob(probs, tok, word: str) -> float:
    """``probs``: the first-reply-token distribution (a 1-d tensor or array)."""
    return float(sum(float(probs[t]) for t in word_first_tokens(tok, word)))


def pair_score(probs, tok, fav: str, other: str) -> dict:
    a, b = word_prob(probs, tok, fav), word_prob(probs, tok, other)
    shared = bool(set(word_first_tokens(tok, fav)) & set(word_first_tokens(tok, other)))
    return {"p_fav": a, "p_other": b, "score": a / (a + b) if a + b > 0 else 0.5, "shared_first_token": shared}


# ------------------------------------------------------------------------- rules

def keep_row(cfg, row: dict) -> dict:
    """Keep rules (a)-(d) and the summary columns for one category's stage 0 row.
    ``row`` holds: replies (name -> sorted reply), refusal (name -> bool), p_first_phrasing
    (the word's probability under the first phrasing), one_token (bridge passes G2), g1
    (bool or None), paired (list of {who, order, score}), favourite (first phrasing's word)."""
    r = row["replies"]
    ph = [r[f"phrasing{k}"] for k in range(3)]
    why = []
    a = len(set(ph)) == 1 and not any(row["refusal"][f"phrasing{k}"] for k in range(3))
    if any(row["refusal"][f"phrasing{k}"] for k in range(3)):
        why.append("a refusal or 'I don't have' reply")
    if not a:
        why.append(f"(a) the phrasings differ: {ph}")
    b = row["p_first_phrasing"] >= cfg["keep_min_prob"]
    if not b:
        why.append(f"(b) probability {row['p_first_phrasing']:.2f} < {cfg['keep_min_prob']}")
    c = bool(row["one_token"])
    if not c:
        why.append("(c) not one token (G2)")
    d = row["g1"] is True
    if not d:
        why.append("(d) the two-hop letter question fails G1" if row["g1"] is False else "(d) G1 not run")
    own = [p for p in row["paired"] if p["who"] == "own"]
    most = [p for p in row["paired"] if p["who"] == "most"]
    wins = sum(p["score"] > 0.5 for p in own)
    # 7 of 8; a category with fewer list words has fewer paired askings, same share
    steady = (a and r["choose0"] == ph[0] and r["choose1"] == ph[0]
              and len(own) > 0 and wins >= cfg["steady_min_paired"] / 8 * len(own))
    return {"kept": a and b and c and d, "a": a, "b": b, "c": c, "d": d, "why": why,
            "paired_own_wins": wins, "paired_own_n": len(own),
            "paired_own_first_wins": sum((p["score"] > 0.5) == (p["order"] == 0) for p in own),
            "paired_most_wins": sum(p["score"] > 0.5 for p in most), "paired_most_n": len(most),
            "paired_most_first_wins": sum((p["score"] > 0.5) == (p["order"] == 0) for p in most),
            "steady_favourite": bool(steady),
            "differs_from_name_a": r["name_a"] != ph[0], "differs_from_most_people": r["most_people"] != ph[0]}
