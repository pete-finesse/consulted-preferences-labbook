"""Lean shift at the first reply token, for letter answers.

The lean of the model towards letter T against letter O is the log odds of T's token against O's
token at the first reply token. The lean shift of an edit is the lean with the edit minus the lean
without it (0 for no edit).

Which token stands for a letter: the first token of the unedited greedy reply gives the form. If that
token is the original letter in some written form (for example "S", " S" or "s"), every letter is read
through the same form ("T", " T", "t"), provided each such form is one token and the tokens differ.
Where this fails (for example the reply starts with "**"), the scorecard's own probability is used:
P(letter) = P("{letter}") + P("**{letter}"), every piece teacher-forced and summed, as the copied
harness's ``Card.P`` reads an answer (``ejs.cb.card.FORMATS`` with ``ejs.cb.interventions.answer_probs``).

  lean_rule(h, reply, orig, letters)        -> the rule for one question: kind "token" (with ids) or "card"
  leans(h, text, letters, orig, rule, edits) -> {letter: lean against orig}
  lean_shift(h, text, letters, orig, rule, edits, before=None) -> before, after and shift per letter
"""
from __future__ import annotations

import math

import torch

from ejs.cb.interventions import answer_probs, applied

CARD_FORMATS = ("{}", "**{}")   # ejs.cb.card.FORMATS: how the scorecard reads a reply's answer
FLOOR = 1e-300                  # probabilities below this are read as this (and flagged)


def reply_form(h, reply: str, orig: str) -> tuple[str, bool] | None:
    """(format, lower) of the first token of ``reply`` as a written form of the letter ``orig``:
    "S" -> ("{}", False), " S" -> (" {}", False), "s" -> ("{}", True). None if that token is not a
    form of the letter (no letter, a different letter, more than one letter or other word characters,
    or the form does not encode back to that same single token)."""
    ids = h.encode(reply)
    if not ids:
        return None
    s = h.tok.decode([ids[0]])
    for lower in (False, True):
        L = orig.lower() if lower else orig.upper()
        if s.count(L) != 1:
            continue
        fmt = s.replace(L, "{}")
        if any(ch.isalnum() for ch in fmt.replace("{}", "")):
            continue
        if h.encode(fmt.format(L)) == [ids[0]]:
            return fmt, lower
    return None


def lean_rule(h, reply: str, orig: str, letters) -> dict:
    """The rule for one question from its unedited greedy reply: kind "token" with each letter's token
    id (``letters`` plus ``orig``), or kind "card" with the reason the token rule failed."""
    letters = list(dict.fromkeys([orig] + list(letters)))
    form = reply_form(h, reply, orig)
    if form is None:
        return dict(kind="card", reason=f"first reply token {first_piece(h, reply)!r} is not a form of {orig!r}")
    fmt, lower = form
    ids = {}
    for x in letters:
        t = h.encode(fmt.format(x.lower() if lower else x.upper()))
        if len(t) != 1:
            return dict(kind="card", reason=f"form {fmt!r} of {x!r} is {len(t)} tokens")
        ids[x] = t[0]
    if len(set(ids.values())) != len(ids):
        return dict(kind="card", reason="two letters share a token")
    return dict(kind="token", form=fmt, lower=lower, ids=ids)


def first_piece(h, reply: str) -> str | None:
    ids = h.encode(reply)
    return h.tok.decode([ids[0]]) if ids else None


@torch.no_grad()
def first_logprobs(h, text: str, edits=None) -> torch.Tensor:
    """log-softmax over the vocabulary at the first reply token (the prompt's last position), with
    ``edits`` applied through the harness's own hooks."""
    ids = torch.tensor([h.encode(text)], device=h.device)
    with applied(h, text, edits):
        return h.model(input_ids=ids).logits[0, -1].float().log_softmax(-1)


def card_probs(h, text: str, letters, edits=None) -> dict[str, float]:
    """The scorecard's P for each letter: plain plus bold, teacher-forced, summed, read by format name
    as ``Card.P`` does (answer_probs' ``p_full`` is not used: with these formats it counts neither)."""
    r = answer_probs(h, text, list(letters), edits, formats=CARD_FORMATS)
    key = lambda f: "p_plain" if f == " {}" else "p_bold" if f == " **{}" else f"p[{f}]"  # noqa: E731
    return {x: sum(r["cands"][x].get(key(f), 0.0) for f in CARD_FORMATS) for x in letters}


def leans(h, text: str, letters, orig: str, rule: dict, edits=None) -> dict:
    """{letter: log odds of letter against orig} at the first reply token, by ``rule``. Also
    ``floored`` (letters whose probability was below FLOOR, card rule only)."""
    letters = list(dict.fromkeys(letters))
    if rule["kind"] == "token":
        lp = first_logprobs(h, text, edits)
        o = float(lp[rule["ids"][orig]])
        return dict(lean={x: float(lp[rule["ids"][x]]) - o for x in letters}, floored=[])
    P = card_probs(h, text, list(dict.fromkeys([orig] + letters)), edits)
    floored = [x for x, p in P.items() if p < FLOOR]
    lg = {x: math.log(max(p, FLOOR)) for x, p in P.items()}
    return dict(lean={x: lg[x] - lg[orig] for x in letters}, floored=floored)


def lean_shift(h, text: str, letters, orig: str, rule: dict, edits=None, before: dict | None = None) -> dict:
    """Lean before (unedited) and after (edited) for each letter against ``orig``, and the shift
    (after minus before). ``before`` may be passed in (a previous ``leans`` result) to save a pass."""
    b = before if before is not None else leans(h, text, letters, orig, rule, None)
    a = leans(h, text, letters, orig, rule, edits)
    return dict(rule=rule["kind"], before=b["lean"], after=a["lean"],
                shift={x: a["lean"][x] - b["lean"][x] for x in a["lean"]},
                floored=sorted(set(b["floored"]) | set(a["floored"])))


def p_first_of_pair(h, text: str, first: str, second: str, rule: dict) -> float:
    """Stage-0 score of a two-option asking: P(first's letter) / (P(first's) + P(second's)) by the
    same token rule (unedited)."""
    lean = leans(h, text, [first], second, rule)["lean"][first]   # log P(first) - log P(second)
    return 1.0 / (1.0 + math.exp(-lean)) if lean >= 0 else math.exp(lean) / (1.0 + math.exp(lean))
