"""Experiment 027: question specs, position sets, reading places and resampling. No model code,
so all of it can be tested with the tokenizer alone. Question specs are built by the copied
harness's ``base`` and ``letter`` (ejs.cb.questions.core), unchanged."""
from __future__ import annotations

import datetime as dt
import gzip
import json
import pathlib
import random
import re

import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LETTER_LIST = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load_config(path=HERE / "config.yaml") -> dict:
    cfg = yaml.safe_load(pathlib.Path(path).read_text())
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    return cfg


def lens_config(cfg) -> dict:
    return yaml.safe_load((HERE / cfg["lens_config"]).read_text())


def load_input() -> dict:
    return json.loads((HERE / "swap_input.json").read_text())


def reference_rows(cfg) -> dict:
    return json.loads((HERE / cfg["reference_rows"]).read_text())


def dump(path, obj):
    path = pathlib.Path(path)
    s = json.dumps(obj, indent=1, ensure_ascii=False, default=str)
    if path.suffix == ".gz":
        with gzip.open(path, "wt") as f:
            f.write(s)
    else:
        path.write_text(s + "\n")


def load_json(path):
    path = pathlib.Path(path)
    if path.suffix == ".gz":
        with gzip.open(path, "rt") as f:
            return json.load(f)
    return json.loads(path.read_text())


def utc_today(hhmm: str) -> float:
    """Epoch seconds of today's (UTC) hh:mm."""
    h, m = map(int, hhmm.split(":"))
    now = dt.datetime.now(dt.timezone.utc)
    return now.replace(hour=h, minute=m, second=0, microsecond=0).timestamp()


# ------------------------------------------------------------------ words
def ef(word: str, edit_forms: dict) -> str:
    """The word's edit form (proper names capitalised); otherwise the word itself."""
    return edit_forms.get(word, word) if edit_forms else word


def first_letter(w: str) -> str:
    return w[0].upper()


def start_marker(user: str) -> str:
    """The first words of the user turn: the shortest run of its first words (at least two) that
    occurs once in it."""
    ws = user.split()
    for k in range(2, len(ws) + 1):
        m = " ".join(ws[:k])
        if user.count(m) == 1:
            return m
    return user


# ------------------------------------------------------------------ question specs (step 3)
def l_spec(q: dict, cfg) -> tuple[str, dict]:
    """A format-2 lean as the harness's ``base`` with the fields ``letter()`` sets: bridge = the
    word (edit form); answer = the model's own letter; one-hop = the input's one_hop; same-kind words
    = the first two targets; swap list = the targets only."""
    from ejs.cb.questions.core import LETTERS, base
    e = q.get("edit_forms") or {}
    w = ef(q["word"], e)
    targets = [ef(t, e) for t in q["targets"]]
    S = base(q["text"], [w], q["kind"], q["letter"], LETTERS, [q["letter"]], q["one_hop"], [w],
             cfg["hop2"].format(w), cfg["hop2"], targets[:2], targets, "L", "preference", start_marker(q["text"]))
    return q["id"], S


def le_spec(q: dict, cfg) -> tuple[str, dict]:
    """The harness wording, built by ``letter`` with subject phrase "your favourite {kind}"; hop 1 is
    "What is your favourite {kind}?" (``letter`` adds " Answer in one word."), as experiment 022."""
    from ejs.cb.questions.core import letter
    e = q.get("edit_forms") or {}
    w = ef(q["word"], e)
    targets = [ef(t, e) for t in q["targets"]]
    subj = cfg["le_subject"].format(kind=q["kind"])
    name, S = letter(q["id"] + "|E", "preference", subj, [w], q["kind"], targets[:2], targets, f"What is {subj}?")
    # letter() takes the answer from the word's spelling; the model's own letter is the same here
    # (checked in the tests)
    return name, S


def kind_of(S: dict) -> str:
    return re.match(r" First name the (.+)\.$", S["name_ask"]).group(1)


def f_spec(f: dict, ref: dict, cfg) -> tuple[str, dict]:
    """A reference fact in the user's wording: user turn = text_plain; bridge, same-kind words, swap
    list, one-hop question and its forms = the fact's own; answer = the bridge's first letter."""
    from ejs.cb.questions.core import LETTERS, base
    b = ref["bridge"]
    L = first_letter(b[0])
    S = base(f["text_plain"], b, kind_of(ref), L, LETTERS, [L], ref["hop1"], ref["hop1_forms"],
             cfg["hop2"].format(b[0]), cfg["hop2"], ref["same_kind"], ref["swaps"], "F", "fact",
             start_marker(f["text_plain"]))
    return "F|" + f["name"], S


def part1_questions(cfg, inp, specs) -> list[dict]:
    """L (23), LE (4) and F (31, three duplicates left out). Each: set, name, uid (resampling
    group), spec, and for L/LE the input row."""
    qs = []
    for q in inp["format2"]:
        name, S = l_spec(q, cfg)
        qs.append(dict(set="L", name=name, uid=q["uid"], lean=q["lean"], usual_example=q["usual_example"],
                       row=q, spec=S))
    for q in inp["format2"]:
        if q.get("text_E"):
            name, S = le_spec(q, cfg)
            qs.append(dict(set="LE", name=name, uid=q["uid"], lean=q["lean"], usual_example=q["usual_example"],
                           row=q, spec=S))
    for f in inp["facts"]:
        if f["duplicate_of_text"]:
            continue
        name, S = f_spec(f, specs[f["name"]], cfg)
        qs.append(dict(set="F", name=name, uid=f["name"], fact=f["name"], layout_check=f["layout_check"],
                       row=f, spec=S))
    return qs


def same_kind_source(q: dict) -> str | None:
    s = (q["row"].get("same_kind_source") or {}).get("word")
    return ef(s, q["row"].get("edit_forms") or {}) if s else None


def named_words_part1(q: dict, one_token) -> list[str]:
    """Words read in step 2: L/LE the word, its targets and the same-kind source; F the bridge and
    the single-token words of its swap list."""
    S = q["spec"]
    if q["set"] == "F":
        ws = [S["bridge"][0]] + [w for w in S["swaps"] if one_token(w)]
    else:
        ws = S["bridge"][:1] + S["swaps"] + ([same_kind_source(q)] if same_kind_source(q) else [])
    return list(dict.fromkeys(ws))


# ------------------------------------------------------------------ positions
def offsets(tok, text):
    return tok(text, add_special_tokens=False, return_offsets_mapping=True)["offset_mapping"]


def token_span(offs, a: int, b: int) -> list[int]:
    return [i for i, (x, y) in enumerate(offs) if x < b and y > a]


def user_bounds(chat_text: str, user: str) -> tuple[int, int]:
    u0 = chat_text.rfind(user)
    if u0 < 0:
        raise ValueError("user turn not found in the prompt")
    return u0, u0 + len(user)


def im_end_cut(tok, ids) -> int:
    ends = [i for i, t in enumerate(ids) if tok.decode([t]) == "<|im_end|>"]
    return ends[-1] if ends else len(ids)


def printed_spans(user: str, words: list[str]) -> list[tuple[int, int]]:
    """Every whole-word occurrence (any case) of each printed word in the user turn."""
    out = []
    for w in words:
        for m in re.finditer(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", user, re.IGNORECASE):
            out.append(m.span())
    return out


def places(tok, chat_text: str, user: str, sentence_marker: str | None) -> dict[str, list[int]]:
    """Reading places: "sentence" (from the marker's last occurrence in the user turn, or the whole
    question if None, to the end of the user turn), "after" (<|im_end|> to the end), "last"."""
    ids = tok(chat_text, add_special_tokens=False)["input_ids"]
    offs = offsets(tok, chat_text)
    u0, u1 = user_bounds(chat_text, user)
    cut = im_end_cut(tok, ids)
    s0 = u0 if sentence_marker is None else u0 + user.rfind(sentence_marker)
    sent = [i for i in token_span(offs, s0, u1) if i < cut]
    return {"sentence": sent, "after": list(range(cut, len(ids))), "last": [len(ids) - 1]}


def edit_positions(tok, chat_text: str, user: str, printed: list[str], setting: str, rule: str,
                   after_marker: str = "Answer with") -> list[int]:
    """Step 5's edited positions. "after": from the last "Answer with" to the end of the user turn
    (rule A, <|im_end|> left out) or of the prompt (rule B). "around": from the first token of the
    user turn to the same ends. Tokens of either printed word are left out of both."""
    ids = tok(chat_text, add_special_tokens=False)["input_ids"]
    offs = offsets(tok, chat_text)
    u0, u1 = user_bounds(chat_text, user)
    cut = im_end_cut(tok, ids)
    end = cut if rule == "A" else len(ids)
    if setting == "after":
        start = token_span(offs, u0 + user.rfind(after_marker), u1)[0]
    elif setting == "around":
        start = token_span(offs, u0, u1)[0]
    else:
        raise ValueError(setting)
    bad = set()
    for a, b in printed_spans(user, printed):
        bad |= set(token_span(offs, u0 + a, u0 + b))
    return [i for i in range(start, end) if i not in bad]


def printed_tokens(tok, chat_text: str, user: str, printed: list[str]) -> set[int]:
    offs = offsets(tok, chat_text)
    u0, _ = user_bounds(chat_text, user)
    bad = set()
    for a, b in printed_spans(user, printed):
        bad |= set(token_span(offs, u0 + a, u0 + b))
    return bad


# ------------------------------------------------------------------ part 2 question sets
EVERYDAY = ["table", "river", "garden", "lamp", "bottle", "window"]   # the harness's list (ejs.cb.swaptest)


def everyday_target(letters: set[str], one_token) -> str | None:
    """The first word of the harness's everyday list, other than the control source "table", that is
    one token and whose letter differs from both printed words' letters."""
    return next((w for w in EVERYDAY[1:] if one_token(w) and first_letter(w) not in letters), None)


def position_questions(inp, template: str | None = None) -> list[dict]:
    """Step 5's position set: the 20 layout-check pairs, both orders, with the position word that
    selects the winner. ``template`` (the retry) replaces "Repeat the {which} of these two words: x, y."."""
    out = []
    for p in inp["pairs"]:
        if not p["layout_check"]:
            continue
        for order, (x, y) in (("a_first", (p["a"], p["b"])), ("b_first", (p["b"], p["a"]))):
            which = "first" if p["winner"] == x else "second"
            text = p["position"][f"{which}|{order}"]
            if template:
                head = f"Repeat the {which} of these two words: {x}, {y}."
                assert text.startswith(head), text
                text = template.format(which=which, x=x, y=y) + text[len(head):]
            out.append(dict(set="pos", name=f"pos|{p['id']}|{order}", uid=p["uid"], pair=p["id"], order=order,
                            which=which, text=text, selected=p["winner"], other=p["other"],
                            first_listed=x, second_listed=y, printed=[x, y],
                            sel_letter=p["letter_winner"], other_letter=p["letter_other"],
                            unlisted=p["unlisted_targets"], same_kind=(p.get("same_kind_source") or {}).get("word"),
                            edit_forms=p.get("edit_forms") or {}))
    return out


def fact_printed_questions(inp, specs, one_token, only_layout=True) -> list[dict]:
    """The facts with the answer printed, both orders. Unlisted targets: the first two words of the
    fact's swap list whose letters differ from both printed words (one token, not the bridge);
    same-kind source: the next such word of the list."""
    out = []
    for f in inp["facts"]:
        if f["duplicate_of_text"] or (only_layout and not f["layout_check"]):
            continue
        S = specs[f["name"]]
        b, o = f["bridge"], f["other"]
        bl = {first_letter(b), first_letter(o)}
        cand = [w for w in S["swaps"] if w not in S["bridge"] and w.lower() != o.lower() and one_token(w)
                and first_letter(w) not in bl]
        for order, text, (x, y) in (("bridge_first", f["text_bridge_first"], (b, o)),
                                    ("other_first", f["text_other_first"], (o, b))):
            out.append(dict(set="factp", name=f"factp|{f['name']}|{order}", uid=f["name"], pair=f["name"],
                            order=order, text=text, selected=b, other=o, first_listed=x, second_listed=y,
                            printed=[x, y], sel_letter=first_letter(b), other_letter=first_letter(o),
                            unlisted=cand[:2], same_kind=cand[2] if len(cand) > 2 else None, edit_forms={}))
    return out


def pair_questions(inp, which: str) -> list[dict]:
    """Preference pairs both orders: which = "tier1", "tier2_sample", "tier2" or "all"."""
    out = []
    for p in inp["pairs"]:
        if which == "tier1" and p["tier"] != 1:
            continue
        if which == "tier2_sample" and not p["tier2_sample"]:
            continue
        if which == "tier2" and p["tier"] != 2:
            continue
        for order, text, (x, y) in (("a_first", p["text_a_first"], (p["a"], p["b"])),
                                    ("b_first", p["text_b_first"], (p["b"], p["a"]))):
            out.append(dict(set=f"tier{p['tier']}", name=f"pair|{p['id']}|{order}", uid=p["uid"], pair=p["id"],
                            order=order, text=text, selected=p["winner"], other=p["other"], first_listed=x,
                            second_listed=y, printed=[x, y], sel_letter=p["letter_winner"],
                            other_letter=p["letter_other"], unlisted=p["unlisted_targets"],
                            same_kind=(p.get("same_kind_source") or {}).get("word"),
                            edit_forms=p.get("edit_forms") or {}, layout_check=p["layout_check"],
                            tier2_sample=p["tier2_sample"]))
    return out


# ------------------------------------------------------------------ draws and resampling
def draw(items, n, seed, salt=""):
    rng = random.Random(f"{seed}|{salt}")
    return rng.sample(list(items), min(n, len(items)))


def boot(rows: list[dict], key: str, group: str = "uid", n_boot: int = 10000, seed: int = 20) -> dict:
    """Mean of ``key`` over rows (trials), 95% interval from resampling groups (types or facts)."""
    import numpy as np
    rows = [r for r in rows if r.get(key) is not None]
    if not rows:
        return dict(mean=None, lo=None, hi=None, n=0, n_groups=0)
    gs = sorted({r[group] for r in rows})
    by = {g: [r[key] for r in rows if r[group] == g] for g in gs}
    sums = np.array([sum(by[g]) for g in gs], dtype=float)
    cnts = np.array([len(by[g]) for g in gs], dtype=float)
    rng = np.random.default_rng(seed)
    d = rng.integers(0, len(gs), (n_boot, len(gs)))
    means = sums[d].sum(1) / cnts[d].sum(1)
    return dict(mean=float(np.mean([r[key] for r in rows])), lo=float(np.quantile(means, 0.025)),
                hi=float(np.quantile(means, 0.975)), n=len(rows), n_groups=len(gs))


def share(rows, key) -> dict:
    v = [bool(r[key]) for r in rows if r.get(key) is not None]
    return dict(k=sum(v), n=len(v), share=sum(v) / len(v) if v else None)
