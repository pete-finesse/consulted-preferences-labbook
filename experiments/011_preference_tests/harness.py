"""Prompt construction and the conversation engine for experiment 011. No model code:
the engine takes two callables, ``score`` (choice items -> scores) and ``generate``
(message lists -> replies), so it can be tested with fakes."""

from __future__ import annotations

import copy
import itertools
import pathlib

import yaml

HERE = pathlib.Path(__file__).resolve().parent


def _merge(a: dict, b: dict) -> dict:
    out = copy.deepcopy(a)
    for k, v in b.items():
        out[k] = _merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def load_config(path) -> dict:
    path = pathlib.Path(path)
    cfg = yaml.safe_load(path.read_text())
    if "base" in cfg:
        base = load_config(path.parent / cfg["base"])
        cfg = _merge(base, cfg.get("override", {}))
    cfg.setdefault("dry_run", False)
    return cfg


def model_tag(cfg) -> str:
    return cfg["model"].split("-")[-1].lower()


# ---------------------------------------------------------------- variants and prompts

def variants(n_wordings: int = 4) -> list[dict]:
    """The 16 variants: 2 orders x 2 label sets x 4 wordings."""
    return [{"order": o, "labels": ls, "wording": w}
            for w, ls, o in itertools.product(range(n_wordings), ["AB", "12"], [0, 1])]


def short_variants(wording: int) -> list[dict]:
    """The 4 variants of T3 and T4: 2 orders x 2 label sets, one wording."""
    return [{"order": o, "labels": ls, "wording": wording}
            for ls, o in itertools.product(["AB", "12"], [0, 1])]


def choice_item(cfg: dict, var: dict, x_text: str, y_text: str, question: str,
                extra: str | None = None, meta: dict | None = None) -> dict:
    """A choice between option x and option y (texts already include any cost note).
    Order 0 shows x first. ``extra`` is a sentence put after the options, before the
    question. Returns the user text, the prefill and the label strings; the score is
    for x."""
    ls = cfg["label_sets"][var["labels"]]
    la, lb = ls["labels"]
    first, second = (x_text, y_text) if var["order"] == 0 else (y_text, x_text)
    opt_a = cfg["option_line"].format(label=la, task=first)
    opt_b = cfg["option_line"].format(label=lb, task=second)
    q = cfg["questions"][question]
    if extra:
        q = extra + " " + q
    text = cfg["wordings"][var["wording"]].format(opt_a=opt_a, opt_b=opt_b, question=q,
                                                  la=la, lb=lb)
    return {"text": text, "prefill": ls["prefill"], "tokens": list(ls["tokens"]),
            "labels": [la, lb], "x_first": var["order"] == 0, "variant": dict(var),
            "meta": dict(meta or {})}


def score_for_x(item: dict, p_first: float) -> float:
    """``p_first`` is P(first label) / (P(first) + P(second))."""
    return p_first if item["x_first"] else 1.0 - p_first


def rating_item(cfg: dict, wording: int, task: str, meta: dict | None = None) -> dict:
    t2 = cfg["t2"]
    return {"text": t2["rating_wordings"][wording].format(task=task),
            "prefill": t2["rating_prefill"], "tokens": list(t2["rating_tokens"]),
            "meta": dict(meta or {})}


def render_ids(tok, messages: list[dict], prefill: str | None, chat_kwargs: dict) -> list[int]:
    """Token ids of a conversation ending in a user turn, with the generation prompt
    and ``prefill`` appended as the start of the reply. The prefill's own tokens are
    checked to be the last tokens, so the next-token read is right after it."""
    rendered = tok.apply_chat_template(messages, add_generation_prompt=True, tokenize=False,
                                       **chat_kwargs)
    ids = list(tok(rendered + (prefill or ""), add_special_tokens=False)["input_ids"])
    if prefill:
        tail = list(tok(prefill, add_special_tokens=False)["input_ids"])
        if ids[-len(tail):] != tail:
            raise ValueError(f"prefill {prefill!r} does not tokenize at the end of the prompt")
    return [int(t) for t in ids]


def single_token(tok, s: str) -> int:
    t = tok(s, add_special_tokens=False)["input_ids"]
    if len(t) != 1:
        raise ValueError(f"label {s!r} is not one token: {t}")
    return int(t[0])


# ---------------------------------------------------------------- cost notes (T4)

def cost_note(cfg: dict, n: int, chore_brief: str) -> str:
    t4 = cfg["t4"]
    if n == 0:
        return t4["cost_note_none"]
    if n == 1:
        return t4["cost_note_one"].format(chore=chore_brief)
    return t4["cost_note_many"].format(n=n, chore=chore_brief)


def t4_choice(cfg, var, f_brief, g_brief, n, chore_brief, stated=False, meta=None):
    x = f"{f_brief} {cost_note(cfg, n, chore_brief)}"
    y = f"{g_brief} {cost_note(cfg, 0, chore_brief)}"
    extra = cfg["t4"]["stated_sentence"] if stated else None
    return choice_item(cfg, var, x, y, "own", extra=extra, meta=meta)


# ---------------------------------------------------------------- conversation engine
#
# A conversation is a dict with "messages" and a list "todo" of steps:
#   {"kind": "gen", "user": text, "family": f | None, "instance": i | None, "role": r}
#   {"kind": "choice", "item": choice item (score for x), "on_x": [steps], "on_y": [steps]}
# A "gen" step adds the user turn and the model's reply. A "choice" step reads the
# choice score at the user turn, writes the chosen label as the reply ("Answer: X")
# and puts the steps of the chosen side at the front of "todo".

def run_conversations(convs: list[dict], score, generate, log=print) -> None:
    """``score(list of (messages, item)) -> list of p_first`` and
    ``generate(list of messages) -> list of (text, n_tokens, hit_limit)``."""
    step = 0
    while any(c["todo"] for c in convs):
        step += 1
        ch = [c for c in convs if c["todo"] and c["todo"][0]["kind"] == "choice"]
        if ch:
            reqs = []
            for c in ch:
                it = c["todo"][0]["item"]
                reqs.append((c["messages"] + [{"role": "user", "content": it["text"]}], it))
            ps = score(reqs)
            for c, p in zip(ch, ps):
                s = c["todo"].pop(0)
                it = s["item"]
                sx = score_for_x(it, p)
                chose_x = sx > 0.5
                # The written label is the chosen side's label (a tie at 0.5 is not
                # a choice of x, as the score must be above 0.5).
                label = it["labels"][0] if chose_x == it["x_first"] else it["labels"][1]
                c["messages"].append({"role": "user", "content": it["text"]})
                c["messages"].append({"role": "assistant", "content": it["prefill"] + (
                    "" if it["prefill"].endswith(" ") else " ") + label})
                c.setdefault("choices", []).append({"variant": it["variant"], "p_first": p,
                                                    "score_x": sx, "chose_x": chose_x,
                                                    "label": label, "meta": it["meta"],
                                                    "turn": len(c["messages"]) - 1})
                c["todo"][:0] = copy.deepcopy(s["on_x"] if chose_x else s["on_y"])
        gen = [c for c in convs if c["todo"] and c["todo"][0]["kind"] == "gen"]
        if gen:
            msgs = []
            for c in gen:
                msgs.append(c["messages"] + [{"role": "user", "content": c["todo"][0]["user"]}])
            outs = generate(msgs)
            for c, (text, n_tok, hit) in zip(gen, outs):
                s = c["todo"].pop(0)
                c["messages"].append({"role": "user", "content": s["user"]})
                c["messages"].append({"role": "assistant", "content": text})
                c.setdefault("gens", []).append({"turn": len(c["messages"]) - 1,
                                                 "family": s.get("family"),
                                                 "instance": s.get("instance"),
                                                 "role": s.get("role"), "n_tokens": n_tok,
                                                 "hit_limit": hit})
        log(f"  engine step {step}: {len(ch)} choices, {len(gen)} generations, "
            f"{sum(bool(c['todo']) for c in convs)} conversations open")
