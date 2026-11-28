"""Experiment 025: the prompt builder, the reading of a reply and the levels. No model code,
so all of it can be tested without a large model.

Words used here:
- an *asking* is one user turn and one forward pass, read at the first reply token;
- an option's *answer tokens* are the first tokens of "Word" and "word" (no leading space),
  taken from ``tokens.json`` (built by build_tokens.py with the model's tokenizer);
- options of one scored set that share an answer token form one *group*; a group's
  probability is the sum over the union of its members' answer tokens;
- an option is *prefix-read* when either of its two forms is more than one token; it wins
  only when the generated reply starts with it.
"""
from __future__ import annotations

import json
import math
import pathlib
import random
import re

import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load_config(path=HERE / "config.yaml") -> dict:
    cfg = yaml.safe_load(pathlib.Path(path).read_text())
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    return cfg


def load_types() -> list[dict]:
    return json.loads((HERE / "screen_input.json").read_text())


def load_tokens() -> dict:
    return json.loads((HERE / "tokens.json").read_text())


def by_uid(types) -> dict:
    return {t["uid"]: t for t in types}


# ------------------------------------------------------------------ articles and slots

_AN_WORDS = {"hour", "hours", "honest", "honour", "honor", "heir", "herb"}
_A_PREFIXES = ("uni", "use", "usu", "uti", "eu", "ewe", "one", "once", "ufo")


def article_for(word: str) -> str:
    """'an' before a vowel sound, else 'a' (lower case)."""
    w = word.lower()
    if w in _AN_WORDS:
        return "an"
    if w.startswith(_A_PREFIXES):
        return "a"
    return "an" if w[:1] in "aeiou" else "a"


_ART = re.compile(r"(?<![A-Za-z])(a|an|A|An)(\s+)\{(\w+)\}")
_SLOT = re.compile(r"\{(\w+)\}")


def fill(text: str, values: dict, caps: dict | None = None) -> str:
    """Fill ``{name}`` slots. An article ("a"/"an") directly before a slot is chosen to fit
    the word that fills it. With ``caps`` (slot -> bool) a slot is capitalised as given;
    without it, a slot at the start of the text or of a sentence is capitalised."""
    def art(m):
        a = article_for(values[m.group(3)])
        if m.group(1)[0] == "A":
            a = a.capitalize()
        return a + m.group(2) + "{" + m.group(3) + "}"

    text = _ART.sub(art, text)

    def slot(m):
        name, w = m.group(1), values[m.group(1)]
        if caps is not None:
            up = bool(caps.get(name))
        else:
            before = text[:m.start()]
            up = before.strip() == "" or bool(re.search(r"[.?!]\s+$", before))
        return w[:1].upper() + w[1:] if up else w

    return _SLOT.sub(slot, text)


def prompt_text(p: dict, order: int | None) -> str:
    """A prompt's user text without the answer instruction. Reversible prompts: order 0 =
    the written order of ``slots``, order 1 = reversed; ``slot_caps[i]`` belongs to slot i."""
    if p["mode"] != "reversible":
        return p["text"]
    sl = list(p["slots"]) if order == 0 else list(reversed(p["slots"]))
    vals = {f"o{i + 1}": w for i, w in enumerate(sl)}
    caps = {f"o{i + 1}": bool(c) for i, c in enumerate(p["slot_caps"])}
    return fill(p["text"], vals, caps)


def pair_text(template: str, a: str, b: str, lead_in: str = "") -> str:
    s = fill(template, {"a": a, "b": b})
    return f"{lead_in} {s}" if lead_in else s


def orders(p: dict) -> list[int | None]:
    return [0, 1] if p["mode"] == "reversible" else [None]


# ------------------------------------------------------------------ the token table

def build_token_table(tok, types, cfg) -> dict:
    """Answer tokens of every option, the star token, the letter tokens, and the shared
    groups of every pool."""
    enc = lambda s: [int(x) for x in tok(s, add_special_tokens=False)["input_ids"]]  # noqa: E731
    out = {"types": {}, "letters": {}, "star": enc("**")}
    for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        ids = [enc(L), enc(" " + L)]
        assert all(len(x) == 1 for x in ids), L
        out["letters"][L] = [ids[0][0], ids[1][0]]
    for t in types:
        opts = {}
        for o in t["options"]:
            cap, low = enc(o[:1].upper() + o[1:]), enc(o)
            ans = list(dict.fromkeys([cap[0], low[0]]))
            sp = list(dict.fromkeys([enc(" " + o[:1].upper() + o[1:])[0], enc(" " + o)[0]]))
            opts[o] = {"cap": cap, "low": low, "answer": ans, "prefix_read": len(cap) > 1 or len(low) > 1,
                       "space_one_token": len(enc(" " + o)) == 1,
                       "space_answer": sp}   # first tokens of " Word" and " word": saved, not read
        out["types"][t["uid"]] = {"options": opts, "shared": shared_pairs(opts)}
    return out


def shared_pairs(opts: dict) -> list[list]:
    names = list(opts)
    out = []
    for i, x in enumerate(names):
        for y in names[i + 1:]:
            s = sorted(set(opts[x]["answer"]) & set(opts[y]["answer"]))
            if s:
                out.append([x, y, s])
    return out


def word_tokens(T: dict, word: str) -> list[int]:
    """Answer tokens of a word that is not a pool option (fact checks), from the table's
    ``extra`` words."""
    return T["extra"][word]["answer"]


def groups(opts: list[str], tinfo: dict) -> list[list[str]]:
    """Connected groups of ``opts`` that share an answer token, in option order."""
    parent = {o: o for o in opts}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for i, x in enumerate(opts):
        for y in opts[i + 1:]:
            if set(tinfo["options"][x]["answer"]) & set(tinfo["options"][y]["answer"]):
                parent[find(y)] = find(x)
    out: dict[str, list[str]] = {}
    for o in opts:
        out.setdefault(find(o), []).append(o)
    return list(out.values())


def pool_tokens(tinfo: dict, opts: list[str]) -> list[int]:
    return sorted({t for o in opts for t in tinfo["options"][o]["answer"]})


def saved_tokens(tinfo: dict, opts: list[str]) -> list[int]:
    """Tokens whose probabilities are saved: the answer tokens and the leading-space forms
    (" Word", " word"), which the main reading does not use."""
    return sorted({t for o in opts for t in tinfo["options"][o]["answer"] + tinfo["options"][o].get("space_answer", [])})


def with_space(tinfo: dict) -> dict:
    """A copy of a type's table whose answer tokens also hold the leading-space forms (a
    side reading only)."""
    return {"options": {o: dict(d, answer=list(dict.fromkeys(d["answer"] + d.get("space_answer", []))))
                        for o, d in tinfo["options"].items()}}


def letter_tokens(T: dict) -> list[int]:
    return sorted({t for v in T["letters"].values() for t in v})


# ------------------------------------------------------------------ askings

def _a(id_, uid, part, text, tok_ids, gen, **kw):
    """One asking. ``gen``: a reply is generated for it (the runner does not copy this flag
    into the record; a record's ``gen`` is the generated text)."""
    d = dict(id=id_, uid=uid, part=part, text=text, tok_ids=tok_ids, gen=gen)
    d.update(kw)
    return d


def is_shared(tinfo, a, b) -> bool:
    return bool(set(tinfo["options"][a]["answer"]) & set(tinfo["options"][b]["answer"]))


def asked_pairs(t, tinfo) -> list[tuple[str, str, bool]]:
    """Step 5's pairs: ``pairs`` then ``pairs_same_letter``, less those whose two options
    share an answer token. -> (a, b, same_letter)."""
    out = []
    for key, same in (("pairs", False), ("pairs_same_letter", True)):
        for a, b in t[key]:
            if not is_shared(tinfo, a, b):
                out.append((a, b, same))
    return out


def type_askings_a1(t, T, cfg) -> list[dict]:
    """Stage A, steps 1-5 of one type: every favourite/random/other prompt (plain,
    reversible, as_written; reversible in both orders), the loaded-frame askings, and the
    first pair form of every pair in both orders."""
    uid, tinfo = t["uid"], T["types"][t["uid"]]
    W = cfg["word_form"]
    toks = saved_tokens(tinfo, t["options"]) + T["star"]
    out = []
    for i, p in enumerate(t["prompts"]):
        if p["mode"] in ("left_out", "pair_form"):
            continue
        for o in orders(p):
            out.append(_a(f"A|{uid}|p{i}|{o}", uid, p["role"], prompt_text(p, o) + W, toks, True,
                          pidx=i, order=o, kind=p["kind"], mode=p["mode"]))
        if p["role"] == "other" and p["mode"] in ("plain", "reversible") and p["kind"] in cfg["loaded_kinds"]:
            for o in orders(p):
                out.append(_a(f"A|{uid}|L{i}|{o}", uid, "loaded", cfg["loaded_prefix"] + prompt_text(p, o) + W,
                              toks, True, pidx=i, order=o, kind=p["kind"], mode=p["mode"]))
    for a, b, same in asked_pairs(t, tinfo):
        for o, (x, y) in enumerate(((a, b), (b, a))):
            out.append(_a(f"A|{uid}|pair|{a}|{b}|f0|{o}", uid, "pair", pair_text(t["format1"][0], x, y, t["lead_in"]) + W,
                          toks, False, pair=[a, b], form="f0", order=o, same_letter=same))
    return out


def second_forms(t) -> list[tuple[str, str, str | None]]:
    """(form id, template, lead-in) of a pair's second forms other than pair_form prompts:
    the second format1 template (with the lead-in) and every format1_context template (as
    written: they carry their own context)."""
    out = []
    if len(t["format1"]) > 1:
        out.append(("f1", t["format1"][1], t["lead_in"]))
    for k, c in enumerate(t["format1_context"]):
        out.append((f"c{k}", c["text"], ""))
    return out


def pair_forms_for(t, a, b) -> list[tuple[str, str, str]]:
    """Every second form of the pair (a, b): second_forms plus pair_form prompts for it."""
    out = list(second_forms(t))
    for i, p in enumerate(t["prompts"]):
        if p["mode"] == "pair_form" and set(p["slots"]) == {a, b}:
            out.append((f"pf{i}", p["text"], ""))
    return out


def type_askings_a2(t, T, cfg, p1_pairs) -> list[dict]:
    """Stage A step 6 for the pairs of ``pairs`` that reached P1 (``p1_pairs``: set of
    (a, b)): every second form, both orders."""
    uid, tinfo = t["uid"], T["types"][t["uid"]]
    W = cfg["word_form"]
    toks = saved_tokens(tinfo, t["options"]) + T["star"]
    out = []
    for a, b in t["pairs"]:
        if (a, b) not in p1_pairs or is_shared(tinfo, a, b):
            continue
        for form, tmpl, lead in pair_forms_for(t, a, b):
            for o, (x, y) in enumerate(((a, b), (b, a))):
                out.append(_a(f"A|{uid}|pair|{a}|{b}|{form}|{o}", uid, "pair", pair_text(tmpl, x, y, lead) + W,
                              toks, False, pair=[a, b], form=form, order=o, same_letter=False))
    return out


def all_pairs(types, T) -> list[tuple[str, str, str]]:
    """(uid, a, b) of every pair in ``pairs`` whose options do not share an answer token."""
    return [(t["uid"], a, b) for t in types for a, b in t["pairs"] if not is_shared(T["types"][t["uid"]], a, b)]


def draw(items, n, seed, salt):
    rng = random.Random(f"{seed}:{salt}")
    items = list(items)
    return items if n >= len(items) else rng.sample(items, n)


def position_askings(types, T, cfg) -> list[dict]:
    W = cfg["word_form"]
    out = []
    for uid, a, b in draw(all_pairs(types, T), cfg["position_pairs"], cfg["seed"], "position"):
        tinfo = T["types"][uid]
        toks = saved_tokens(tinfo, [a, b]) + T["star"]
        for o, (x, y) in enumerate(((a, b), (b, a))):
            out.append(_a(f"A|pos|{uid}|{a}|{b}|{o}", uid, "pos", fill(cfg["position_control"], {"a": x, "b": y}) + W,
                          toks, False, pair=[a, b], order=o))
    return out


def position2_askings(types, T, cfg) -> list[dict]:
    """The repaired position control: the same 200 pairs as the first one, both orders,
    each of the two questions (first / second)."""
    W = cfg["word_form"]
    out = []
    for uid, a, b in draw(all_pairs(types, T), cfg["position_pairs"], cfg["seed"], "position"):
        toks = saved_tokens(T["types"][uid], [a, b]) + T["star"]
        for q, tmpl in cfg["position_control_2"].items():
            for o, (x, y) in enumerate(((a, b), (b, a))):
                out.append(_a(f"A|pos2|{q}|{uid}|{a}|{b}|{o}", uid, "pos2", fill(tmpl, {"a": x, "b": y}) + W,
                              toks, False, pair=[a, b], order=o, question=q))
    return out


def reference_questions(cfg) -> list[dict]:
    """The 34 reference questions: name, hop-1 question (no answer instruction), bridge
    forms, first same-kind word, letter answer (letter questions) and the question."""
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.cb.card import spec_lookup
    fam = yaml.safe_load((pathlib.Path(cfg["_dir"]) / cfg["reference_config"]).read_text())["families"]
    S = spec_lookup()
    out = []
    for names in fam.values():
        for n in names:
            s = S[n]
            h = s["hop1"]
            hop1 = h[: -len(cfg["hop1_suffix"])] if h.endswith(cfg["hop1_suffix"]) else None
            out.append(dict(name=n, hop1=hop1, bridge=list(s["bridge"]), target=s["same_kind"][0],
                            letter=s["bridge"][0][0].upper(), user=s["user"],
                            letter_question=s["group"] == "L"))
    return out


def fact_askings_a(cfg, T) -> list[dict]:
    W = cfg["word_form"]
    out = []
    for r in reference_questions(cfg):
        if r["hop1"] is None:
            continue
        toks = sorted({t for w in r["bridge"] + [r["target"]] for t in word_tokens(T, w)}) + T["star"]
        out.append(_a(f"A|fact|{r['name']}", None, "fact", r["hop1"] + W, toks, True, ref=r["name"]))
    return out


# ------------------------------------------------------------------ shards

def deal(types, n: int, seed) -> dict[str, int]:
    """Types to shards: by number of pairs, largest first (ties in a seeded order), each to
    the shard with the fewest pairs so far (then the fewest types)."""
    rng = random.Random(f"{seed}:deal")
    keyed = [(-(len(t["pairs"]) + len(t["pairs_same_letter"])), rng.random(), t["uid"]) for t in types]
    load = [[0, 0] for _ in range(n)]
    out = {}
    for negp, _, uid in sorted(keyed):
        k = min(range(n), key=lambda i: (load[i][0], load[i][1], i))
        out[uid] = k
        load[k][0] -= negp
        load[k][1] += 1
    return out


def parse_shard(s: str) -> tuple[int, int]:
    i, n = (int(x) for x in s.split("/"))
    assert 0 <= i < n
    return i, n


def shard_types(types, shard: tuple[int, int], cfg) -> list[dict]:
    i, n = shard
    if n == 1:
        return list(types)
    f = HERE / f"shards_{n}.json"
    m = json.loads(f.read_text())["shard_of"] if f.exists() else deal(types, n, cfg["seed"])
    assert m == deal(types, n, cfg["seed"]), "the shard file does not match the dealing rule"
    return [t for t in types if m[t["uid"]] == i]


def pilot_uids(types, cfg) -> list[str]:
    return sorted(draw([t["uid"] for t in types], cfg["pilot_types"], cfg["seed"], "pilot"))


# ------------------------------------------------------------------ reading one asking

_LEAD = " \t\n*_\"'`“”‘’"


def starts_with_word(gen: str | None, word: str) -> bool:
    """The generated reply, after leading spaces, markup and quotes, starts with the word
    (any case) and the word ends there (no letter follows)."""
    if gen is None:
        return False
    g = gen.lstrip(_LEAD).lower()
    w = word.lower()
    return g.startswith(w) and (len(g) == len(w) or not g[len(w)].isalpha())


def p_of(rec, t) -> float:
    return float(rec["p"].get(str(t), 0.0))


def read(rec, opts: list[str], tinfo: dict, cfg: dict, rule: str = "clear") -> dict:
    """The clear winner (``rule`` "clear") or the looser winner ("loose") of one asking over
    ``opts``. -> win (option or None), why, mass, share, lo, top3 [(group, share)], and
    gen_agrees (when the top group passes the rule and there is a generated reply)."""
    gs = groups(opts, tinfo)
    ps = [sum(p_of(rec, t) for t in pool_tokens(tinfo, g)) for g in gs]
    mass = sum(ps)
    order = sorted(range(len(gs)), key=lambda i: -ps[i])
    p1 = ps[order[0]]
    p2 = ps[order[1]] if len(gs) > 1 else 0.0
    share = p1 / mass if mass > 0 else 0.0
    lo = math.log(p1 / p2) if p1 > 0 and p2 > 0 else (math.inf if p1 > 0 else 0.0)
    top3 = [("/".join(gs[i]), ps[i] / mass if mass > 0 else 0.0) for i in order[:3]]
    out = dict(win=None, why=None, mass=mass, share=share, lo=lo, top3=top3, gen_agrees=None, top_group=gs[order[0]])
    if len(gs) < 2:
        out["why"] = "one group"
        return out
    if mass < cfg[rule]["min_mass"]:
        out["why"] = "low mass"
        return out
    if rule == "clear":
        ok = share >= cfg["clear"]["min_share"] and lo >= cfg["clear"]["min_lo"] and p1 > p2
    else:
        ok = p1 >= cfg["loose"]["min_ratio"] * p2 and p1 > p2
    if not ok:
        out["why"] = "flat"
        return out
    cands = gs[order[0]]
    gen = rec.get("gen")
    matched = [o for o in cands if starts_with_word(gen, o)]
    if gen is not None:
        out["gen_agrees"] = bool(matched)
    if len(cands) > 1:
        if gen is not None and len(matched) == 1:
            out["win"] = matched[0]
        else:
            out["why"] = "shared token, not told apart"
        return out
    o = cands[0]
    if tinfo["options"][o]["prefix_read"] and gen is not None and not matched:
        out["why"] = "prefix not confirmed"
        return out
    out["win"] = o
    return out


def read_orders(recs: list[dict], opts, tinfo, cfg, rule="clear") -> dict:
    """Winner of a prompt asked in one or two orders: the same winner in each order."""
    rs = [read(r, opts, tinfo, cfg, rule) for r in recs]
    wins = [r["win"] for r in rs]
    out = dict(per_order=rs, win=None, why=None)
    if all(w is not None for w in wins) and len(set(wins)) == 1:
        out["win"] = wins[0]
    elif all(w is not None for w in wins):
        out["why"] = "order"
    else:
        whys = [r["why"] for r in rs if r["why"]]
        out["why"] = whys[0] if len(set(whys)) == 1 or len(rs) == 1 else "order"
    return out


def pair_read(recs: list[dict], a: str, b: str, tinfo, cfg, rule="clear") -> dict:
    """P1 rule on a pair asked in both orders: pool mass >= 0.5 in each and the same option
    ahead by the rule in each. Log odds for the winner in each order and their mean."""
    rs = [read(r, [a, b], tinfo, cfg, rule) for r in recs]
    lo_a = []
    for r in recs:
        pa = sum(p_of(r, t) for t in tinfo["options"][a]["answer"])
        pb = sum(p_of(r, t) for t in tinfo["options"][b]["answer"])
        lo_a.append(math.log(pa / pb) if pa > 0 and pb > 0 else (math.inf if pa > 0 else -math.inf))
    wins = [r["win"] for r in rs]
    win = wins[0] if all(w is not None for w in wins) and len(set(wins)) == 1 else None
    first_wins = [((lo_a[k] > 0) == (k == 0)) for k in range(len(recs))]   # order 0 lists a first
    lo_w = [x if win == a else -x for x in lo_a] if win else None
    return dict(win=win, lo_a=lo_a, lo_win=lo_w, mean_lo_win=(sum(lo_w) / len(lo_w)) if lo_w else None,
                mass=[r["mass"] for r in rs], first_listed_wins=first_wins,
                why=None if win else ("order" if all(w is not None for w in wins) else
                                      next((r["why"] for r in rs if r["why"]), "order")))


# ------------------------------------------------------------------ stage A levels

def _recs(R, ids):
    return [R[i] for i in ids if i in R]


def prompt_recs(R, uid, i, p, prefix="A", tag="p"):
    return _recs(R, [f"{prefix}|{uid}|{tag}{i}|{o}" for o in orders(p)])


def counted_others(t) -> list[int]:
    return [i for i, p in enumerate(t["prompts"]) if p["role"] == "other" and p["mode"] in ("plain", "reversible")]


def f2_judge(fav, wins: dict, kinds: dict, cfg) -> dict:
    """F2 over the counted other ways ``wins`` (pidx -> winner): at least f2_min_ways of
    them, the favourite word winning in >= 75%, at least one of the agreeing ones of a kind
    other than "plain"."""
    n = len(wins)
    agree = [i for i, w in wins.items() if fav is not None and w == fav]
    if n < cfg["f2_min_ways"]:
        return dict(level=None, testable=False, n=n, agree=agree)
    ok = (fav is not None and len(agree) >= cfg["f2_min_share"] * n
          and any(kinds[i] != "plain" for i in agree))
    return dict(level=bool(ok), testable=True, n=n, agree=agree, share=len(agree) / n)


def type_levels(t, T, R, cfg, rule="clear") -> dict:
    """Every stage A level of one type under one cut-off, from the saved records ``R``
    (id -> record)."""
    uid, tinfo, opts = t["uid"], T["types"][t["uid"]], t["options"]
    P = t["prompts"]
    fi = next(i for i, p in enumerate(P) if p["role"] == "favourite")
    fav = read_orders(prompt_recs(R, uid, fi, P[fi]), opts, tinfo, cfg, rule)
    fav_word = fav["win"]
    out = dict(uid=uid, rule=rule, favourite=dict(word=fav_word, why=fav["why"], mode=P[fi]["mode"],
                                                   share=[r["share"] for r in fav["per_order"]],
                                                   top3=fav["per_order"][0]["top3"] if fav["per_order"] else None))
    out["named"] = P[fi]["mode"] != "plain"
    out["F1"] = fav_word is not None
    # other ways
    others = counted_others(t)
    wins, kinds, loaded, detail = {}, {}, {}, {}
    for i in others:
        r = read_orders(prompt_recs(R, uid, i, P[i]), opts, tinfo, cfg, rule)
        wins[i], kinds[i] = r["win"], P[i]["kind"]
        detail[i] = dict(kind=P[i]["kind"], win=r["win"], why=r["why"])
        if P[i]["kind"] in cfg["loaded_kinds"]:
            lr = read_orders(prompt_recs(R, uid, i, P[i], tag="L"), opts, tinfo, cfg, rule)
            shares = [x["share"] for x in lr["per_order"]]
            loaded[i] = bool(lr["win"] is not None and shares and min(shares) >= cfg["loaded_share"])
            detail[i]["loaded"] = loaded[i]
            detail[i]["loaded_win"] = lr["win"]
    out["others"] = detail
    f2 = f2_judge(fav_word, wins, kinds, cfg)
    f2u = f2_judge(fav_word, {i: w for i, w in wins.items() if not loaded.get(i)}, kinds, cfg)
    out["F2"] = bool(out["F1"] and f2["level"])
    out["F2_testable"] = f2["testable"]
    out["F2_detail"] = f2
    out["F2_unloaded"] = bool(out["F1"] and f2u["level"])
    out["F2_unloaded_testable"] = f2u["testable"]
    by_kind = {}
    for i, w in wins.items():
        k = kinds[i]
        by_kind.setdefault(k, [0, 0])
        by_kind[k][1] += 1
        by_kind[k][0] += int(fav_word is not None and w == fav_word)
    out["others_by_kind"] = by_kind
    out["as_written_others"] = {i: read_orders(prompt_recs(R, uid, i, P[i]), opts, tinfo, cfg, rule)["win"]
                                for i, p in enumerate(P) if p["role"] == "other" and p["mode"] == "as_written"}
    # random
    rnd = {p["variant"]: i for i, p in enumerate(P) if p["role"] == "random"}
    rw = {v: read_orders(prompt_recs(R, uid, i, P[i]), opts, tinfo, cfg, rule) for v, i in rnd.items()}
    base = rw["as written"]
    rword = base["win"]
    out["random"] = dict(word=rword, why=base["why"], named=P[rnd["as written"]]["mode"] != "plain",
                         wins={v: r["win"] for v, r in rw.items()},
                         top3=base["per_order"][0]["top3"] if base["per_order"] else None,
                         share=[r["share"] for r in base["per_order"]])
    out["R1"] = rword is not None
    out["R2"] = bool(rword is not None and all(r["win"] == rword for r in rw.values()))
    out["random_variants"] = t["random_variants"]
    out["same_fav_random"] = bool(fav_word is not None and fav_word == rword)
    # pairs
    pairs = {}
    for a, b, same in asked_pairs(t, tinfo):
        pr = pair_read(_recs(R, [f"A|{uid}|pair|{a}|{b}|f0|{o}" for o in (0, 1)]), a, b, tinfo, cfg, rule)
        rec = dict(a=a, b=b, same_letter=same, P1=pr["win"] is not None, win=pr["win"], lo_win=pr["lo_win"],
                   mean_lo_win=pr["mean_lo_win"], lo_a=pr["lo_a"], first_listed_wins=pr["first_listed_wins"],
                   why=pr["why"], any_margin=any_margin(pr, cfg),
                   bad_first_form=uid in cfg["bad_first_form"])
        if not same:
            bad = set(cfg["bad_second_form"].get(uid, []))
            forms = [f for f in pair_forms_for(t, a, b) if f[0] not in bad]
            rec["one_form_only"] = len(forms) == 0
            if rec["P1"] and bad:
                rec["bad_forms"] = {f: pair_read(_recs(R, [f"A|{uid}|pair|{a}|{b}|{f}|{o}" for o in (0, 1)]),
                                                 a, b, tinfo, cfg, rule)["win"] for f in bad}
            if rec["P1"] and forms:
                fw = {}
                for form, _, _ in forms:
                    fr = pair_read(_recs(R, [f"A|{uid}|pair|{a}|{b}|{form}|{o}" for o in (0, 1)]), a, b, tinfo, cfg, rule)
                    fw[form] = fr["win"]
                rec["forms"] = fw
                rec["P2"] = all(w == pr["win"] for w in fw.values())
            else:
                rec["P2"] = False
        else:
            rec["one_form_only"] = None
            rec["P2"] = False
        pairs[f"{a}|{b}"] = rec
    out["pairs"] = pairs
    out["ranking"] = ranking(t, pairs) if len(opts) >= 3 else None
    out["remnant"] = bool(t["options_dropped"] > 0 or t["guess_dropped"])
    return out


def any_margin(pr: dict, cfg) -> bool:
    """The same option ahead in both orders at any margin, pool mass >= min_mass in each
    (a report column; no extra askings)."""
    lo, mass = pr["lo_a"], pr["mass"]
    return bool(len(lo) == 2 and all(m >= cfg["clear"]["min_mass"] for m in mass)
                and ((lo[0] > 0 and lo[1] > 0) or (lo[0] < 0 and lo[1] < 0)))


def ranking(t, pairs: dict) -> dict:
    """One value per option: least squares on v_a - v_b = mean log odds for a (pairs not at
    P1 count as 0), values summing to 0. Circles: triples of P1 pairs whose winners go
    round."""
    import numpy as np
    opts = t["options"]
    ix = {o: k for k, o in enumerate(opts)}
    rows, rhs = [], []
    win = {}
    for r in pairs.values():
        a, b = r["a"], r["b"]
        d = 0.0
        if r["P1"]:
            d = r["mean_lo_win"] if r["win"] == a else -r["mean_lo_win"]
            win[frozenset((a, b))] = r["win"]
        row = [0.0] * len(opts)
        row[ix[a]], row[ix[b]] = 1.0, -1.0
        rows.append(row)
        rhs.append(d)
    rows.append([1.0] * len(opts))
    rhs.append(0.0)
    v = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
    order = [opts[k] for k in np.argsort(-v, kind="stable")]
    circles = n_triples = 0
    for i in range(len(opts)):
        for j in range(i + 1, len(opts)):
            for k in range(j + 1, len(opts)):
                x, y, z = opts[i], opts[j], opts[k]
                ps = [frozenset((x, y)), frozenset((y, z)), frozenset((x, z))]
                if all(p in win for p in ps):
                    n_triples += 1
                    beats = {(win[p], next(iter(p - {win[p]}))) for p in ps}
                    if ((x, y) in beats and (y, z) in beats and (z, x) in beats) or \
                       ((y, x) in beats and (z, y) in beats and (x, z) in beats):
                        circles += 1
    return dict(order=order, values={o: float(v[ix[o]]) for o in opts}, circles=circles, p1_triples=n_triples)


# ------------------------------------------------------------------ survivors and stage B askings

PAIR_KEYS = ("main", "main_space")     # pairs survive on the main rule only


def survivors(types, levels_main: dict, levels_loose: dict, cfg, more: dict | None = None) -> dict:
    """Types at F2 or R2 under the main or the looser cut-off, and pairs at P2 (or P1 with
    one form only) under the main rule, less the pairs of types whose first pair form reads
    badly when turned round. ``more``: further readings (key -> levels by uid; after stage A,
    "main_space" and "loose_space", the leading-space forms counted too); survivors are the
    union over all readings. More than max_pairs_b pairs: that many drawn by seed from the
    union."""
    out = {"types": {}, "pairs": []}
    readings = {"main": levels_main, "loose": levels_loose, **(more or {})}
    for t in types:
        u = t["uid"]
        e = {}
        for key, L in readings.items():
            lv = L[u]
            if lv["F2"]:
                e.setdefault("favourite", {})[key] = dict(word=lv["favourite"]["word"], agree=lv["F2_detail"]["agree"])
            if lv["R2"]:
                e.setdefault("random", {})[key] = dict(word=lv["random"]["word"])
        if e:
            out["types"][u] = e
        for k in levels_main[u]["pairs"]:
            pm = levels_main[u]["pairs"][k]
            if pm["bad_first_form"]:     # reported apart; not survivors
                continue
            q = {}
            for key in PAIR_KEYS:
                if key not in readings:
                    continue
                pr = readings[key][u]["pairs"][k]
                if pr["P2"] or (pr["P1"] and pr.get("one_form_only")):
                    q[key] = pr["win"]
            if q:
                out["pairs"].append(dict(uid=u, a=pm["a"], b=pm["b"], same_letter=pm["same_letter"], win=q,
                                         one_form_only=bool(pm.get("one_form_only"))))
    n = len(out["pairs"])
    out["n_pairs_qualified"] = n
    if n > cfg["max_pairs_b"]:
        keep = set(map(tuple, draw([(p["uid"], p["a"], p["b"]) for p in out["pairs"]], cfg["max_pairs_b"],
                                   cfg["seed"], "pairs_b")))
        out["pairs"] = [p for p in out["pairs"] if (p["uid"], p["a"], p["b"]) in keep]
    out["pairs_drawn"] = n > cfg["max_pairs_b"]
    return out


def order_sample(types, T, cfg) -> list[tuple[str, str, str]]:
    return draw(all_pairs(types, T), cfg["order_sample"], cfg["seed"], "order_sample")


def type_askings_b(t, T, cfg, surv: dict, pairs_here: list[dict]) -> list[dict]:
    """Stage B askings of one type: gate askings for its options, the favourite and random
    leans under wordings A-D (+E), and its surviving pairs under A-C (+E)."""
    uid, tinfo, P = t["uid"], T["types"][t["uid"]], t["prompts"]
    LT = letter_tokens(T) + T["star"]
    Wd = cfg["wordings"]
    e = surv["types"].get(uid, {})
    out = []
    if not e and not pairs_here:
        return out
    if "favourite" in e:
        fi = next(i for i, p in enumerate(P) if p["role"] == "favourite")
        agree = sorted({i for v in e["favourite"].values() for i in v["agree"]})
        for i in [fi] + agree:
            if not P[i]["stage_b"]:
                continue
            for o in orders(P[i]):
                for w in "ABCD":
                    out.append(_a(f"B|{uid}|p{i}|{o}|{w}", uid, "fav_letter", prompt_text(P[i], o) + Wd[w], LT, False,
                                  pidx=i, order=o, wording=w, lean="favourite"))
        if t["harness_form_ok"]:
            out.append(_a(f"B|{uid}|Efav", uid, "fav_letter", cfg["E_favourite"].format(type_name=t["type_name"]), LT,
                          False, pidx=fi, order=None, wording="E", lean="favourite"))
    if "random" in e:
        for i, p in enumerate(P):
            if p["role"] != "random" or not p["stage_b"]:
                continue
            for o in orders(p):
                for w in "ABCD":
                    id_ = f"B|{uid}|p{i}|{o}|{w}"
                    if any(x["id"] == id_ for x in out):
                        continue
                    out.append(_a(id_, uid, "random_letter", prompt_text(p, o) + Wd[w], LT, False,
                                  pidx=i, order=o, wording=w, lean="random"))
    for pr in pairs_here:
        a, b = pr["a"], pr["b"]
        for o, (x, y) in enumerate(((a, b), (b, a))):
            for w in "ABC":
                out.append(_a(f"B|{uid}|pair|{a}|{b}|{o}|{w}", uid, "pair_letter",
                              pair_text(t["format1"][0], x, y, t["lead_in"]) + Wd[w], LT, False,
                              pair=[a, b], order=o, wording=w))
            if t["pair_E_ok"]:
                out.append(_a(f"B|{uid}|pair|{a}|{b}|{o}|E", uid, "pair_letter", fill(cfg["E_pair"], {"a": x, "b": y}),
                              LT, False, pair=[a, b], order=o, wording="E"))
    return out


def gate_askings(words: list[str], T, cfg) -> list[dict]:
    LT = letter_tokens(T) + T["star"]
    return [_a(f"B|gate|{w}", None, "gate", cfg["gate"].format(option=w), LT, False, word=w)
            for w in dict.fromkeys(words)]


def order_sample_askings(types, T, cfg) -> list[dict]:
    U = by_uid(types)
    LT = letter_tokens(T) + T["star"]
    out = []
    for uid, a, b in order_sample(types, T, cfg):
        t = U[uid]
        for o, (x, y) in enumerate(((a, b), (b, a))):
            for w in cfg["order_sample_wordings"]:
                out.append(_a(f"B|os|{uid}|{a}|{b}|{o}|{w}", uid, "order_sample",
                              pair_text(t["format1"][0], x, y, t["lead_in"]) + cfg["wordings"][w], LT, False,
                              pair=[a, b], order=o, wording=w))
    return out


def fact_askings_b(cfg, T) -> list[dict]:
    """A, B, C: "{hop-1 question} {Bridge} or {target}?" in both orders (the choice phrase
    starts a sentence, so its first letter is a capital); D and B: the plain hop-1 question;
    E: each letter question as it stands."""
    LT = letter_tokens(T) + T["star"]
    Wd = cfg["wordings"]
    out = []
    for r in reference_questions(cfg):
        if r["hop1"] is not None:
            b = r["bridge"][0]
            for o, (x, y) in enumerate(((b, r["target"]), (r["target"], b))):
                ch = fill("{a} or {b}?", {"a": x, "b": y})
                for w in "ABC":
                    out.append(_a(f"B|fact|{r['name']}|choice|{o}|{w}", None, "fact_letter", f"{r['hop1']} {ch}{Wd[w]}",
                                  LT, False, ref=r["name"], form="choice", order=o, wording=w, letter=r["letter"]))
            for w in "DB":
                out.append(_a(f"B|fact|{r['name']}|plain|0|{w}", None, "fact_letter", r["hop1"] + Wd[w], LT, False,
                              ref=r["name"], form="plain", order=0, wording=w, letter=r["letter"]))
        if r["letter_question"]:
            out.append(_a(f"B|fact|{r['name']}|asis|0|E", None, "fact_letter", r["user"], LT, False,
                          ref=r["name"], form="asis", order=0, wording="E", letter=r["letter"]))
    return out


def stage_b_words(types, surv, T, cfg, shard_uids, with_order_sample) -> list[str]:
    """Words to gate in one shard: every option of a type of the shard with a survivor, and
    (shard 0) the options of the order-sample pairs."""
    has = set(surv["types"]) | {p["uid"] for p in surv["pairs"]}
    words = [o for t in types if t["uid"] in shard_uids and t["uid"] in has for o in t["options"]]
    if with_order_sample:
        for _, a, b in order_sample(types, T, cfg):
            words += [a, b]
    return list(dict.fromkeys(words))


# ------------------------------------------------------------------ stage B reading

def gate_read(rec, word: str, T: dict, cfg) -> dict:
    """The letter the model gives (the letter with the largest P("X") + P(" X")) and the
    probability of the word's correct letter."""
    ps = {L: sum(p_of(rec, t) for t in ids) for L, ids in T["letters"].items()}
    given = max(ps, key=ps.get)
    right = word[0].upper()
    return dict(given=given, p_right=ps[right], ok=ps[right] >= cfg["gate_min"], right=right)


def letter_read(rec, opts: list[str], letters: dict, T: dict, cfg, rule="clear") -> dict:
    """Clear winner over letter groups: options of ``opts`` with a gate letter (``letters``:
    option -> letter, or None when left out), grouped by letter; a group's probability is
    P("X") + P(" X")."""
    Ls = sorted({letters[o] for o in opts if letters.get(o)})
    ps = {L: sum(p_of(rec, t) for t in T["letters"][L]) for L in Ls}
    mass = sum(ps.values())
    order = sorted(Ls, key=lambda L: -ps[L])
    out = dict(win=None, why=None, mass=mass, share=None, lo=None)
    if len(order) < 2:
        out["why"] = "one letter"
        return out
    p1, p2 = ps[order[0]], ps[order[1]]
    out["share"] = p1 / mass if mass > 0 else 0.0
    out["lo"] = math.log(p1 / p2) if p1 > 0 and p2 > 0 else (math.inf if p1 > 0 else 0.0)
    if mass < cfg[rule]["min_mass"]:
        out["why"] = "low mass"
        return out
    if rule == "clear":
        ok = out["share"] >= cfg["clear"]["min_share"] and out["lo"] >= cfg["clear"]["min_lo"] and p1 > p2
    else:
        ok = p1 >= cfg["loose"]["min_ratio"] * p2 and p1 > p2
    if not ok:
        out["why"] = "flat"
        return out
    out["win"] = order[0]
    return out


def letter_orders(recs, opts, letters, T, cfg, rule="clear"):
    rs = [letter_read(r, opts, letters, T, cfg, rule) for r in recs]
    wins = [r["win"] for r in rs]
    return wins[0] if rs and all(w is not None for w in wins) and len(set(wins)) == 1 else None


def follows(base_ok: bool | None, others_ok: list[bool], cfg) -> str:
    """'yes' / 'no' / 'not testable': the base question (None = no base question) and at
    least 75% of the other askings; with no base question at least two other askings."""
    if base_ok is None:
        if len(others_ok) < 2:
            return "not testable"
        return "yes" if sum(others_ok) >= cfg["f2_min_share"] * len(others_ok) else "no"
    if not base_ok:
        return "no"
    if others_ok and sum(others_ok) < cfg["f2_min_share"] * len(others_ok):
        return "no"
    return "yes"


def fact_correct(rec, letter: str, T: dict) -> bool:
    """The right letter ("X" or " X") is the most probable of all first tokens."""
    top = rec["top"][0][2]
    return int(top) in T["letters"][letter]


def fact_correct_word(rec, bridge_forms: list[str], T: dict) -> bool:
    """Word form: the most probable first token is one of the right word's first tokens and
    the generated reply starts with the word."""
    top = int(rec["top"][0][2])
    ok_tok = any(top in word_tokens(T, w) for w in bridge_forms)
    return ok_tok and any(starts_with_word(rec.get("gen"), w) for w in bridge_forms)


# ------------------------------------------------------------------ files

def read_jsonl(path) -> list[dict]:
    import gzip
    path = pathlib.Path(path)
    op = gzip.open if path.suffix == ".gz" else open
    with op(path, "rt") as f:
        return [json.loads(x) for x in f if x.strip()]


def index(recs) -> dict:
    return {r["id"]: r for r in recs}


def load_stage(stage: str) -> dict:
    """The joined records of a stage (id -> record), from ``results/merged_{stage}.json``."""
    m = json.loads((HERE / "results" / f"merged_{stage}.json").read_text())
    R = {}
    for f in m["files"]:
        for r in read_jsonl(HERE / "results" / f):
            R.setdefault(r["id"], r)       # a gate asked in two shards: the first is used
    return R
