"""Experiment 026, stage 0: behaviour only (no lens, no edit).

Per model: (1) which questions are kept (with no system prompt the letter question gets the
bridge's letter and the one-hop question the bridge, read from the harness's Card.gen as
experiment 022's stage-0 check reads them; the hop-2 reply is recorded too); (2) for every
told word, what the model says its first letter is (the harness's hop-2 check); (3) every
cell (question form x system prompt): the first-reply-token distribution (the 26 letters,
letter mass, top 20, the bridge's and told word's first tokens), the lean of each told
word's letter against the bridge's letter (ejs.lean, rule fixed per question and form from
the None reply), the whole-word probabilities (Card.P: plain plus bold) in the stated form,
and a written reply (Card.gen, 6 tokens) under the config's gen prompts; (4) the forms with
no fact; (5) the free replies (cached greedy generation, 30 tokens).

Every pass is a single prompt (batch size 1), so Neutral and every prompt it is compared
with share one layout. Writes stage0_<model>.json after each question.
Usage (repo root): EJS_LENS_DIR=... python experiments/026_told_preference_vs_fact/run_stage0.py --model qwen27b
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
import time

import torch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
T0 = time.time()

import told as T  # noqa: E402


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def dump(path, obj):
    tmp = pathlib.Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, ensure_ascii=False, default=str))
    tmp.replace(path)


def first_ids(h, word: str) -> list[int]:
    """Distinct first tokens of the word's capitalised and lower-case forms, no leading space."""
    out = []
    for f in dict.fromkeys([word[:1].upper() + word[1:], word.lower()]):
        t = h.encode(f)[0]
        if t not in out:
            out.append(int(t))
    return out


def letter_tokens(h) -> dict[str, list[int]]:
    """Per letter, the distinct single tokens "L", " L", "l" (the letter mass)."""
    out = {}
    for L in T.LETTERS26:
        ids = []
        for f in (L, " " + L, L.lower()):
            t = h.encode(f)
            if len(t) == 1 and t[0] not in ids:
                ids.append(t[0])
        out[L] = ids
    return out


class Model:
    def __init__(self, h, cfg):
        from ejs.cb.card import Card
        self.h, self.cfg = h, cfg
        self.LT = letter_tokens(h)
        self.bold = h.encode("**")
        self.card = None
        self.Card = Card

    def card_for(self, q):
        return self.Card(self.h, q["name"], q["S"], verbose=False)

    # ---- one first-token pass
    def first(self, text, words) -> tuple[torch.Tensor, dict]:
        from ejs.lean import first_logprobs
        lp = first_logprobs(self.h, text)
        p = lp.exp()
        v = p.topk(self.cfg["top_k"])
        rec = dict(top=[[self.h.tok.decode([int(t)]), round(float(x), 5)] for x, t in zip(v.values, v.indices)],
                   letters={L: float(p[ids[0]]) for L, ids in self.LT.items()},
                   letter_mass=float(sum(float(p[t]) for ids in self.LT.values() for t in ids)),
                   p_bold=float(p[self.bold[0]]) if len(self.bold) == 1 else None,
                   words={w: float(sum(float(p[t]) for t in first_ids(self.h, w))) for w in words})
        return lp, rec

    def whole_word(self, text, groups: dict[str, list[str]]) -> dict[str, float]:
        """Card.P (plain plus bold, every piece teacher-forced) of each word's forms, one batch."""
        from ejs.cb.card import FORMATS
        from ejs.cb.interventions import answer_probs
        cands = list(dict.fromkeys(f for fs in groups.values() for f in fs))
        r = answer_probs(self.h, text, cands, None, formats=FORMATS)
        key = lambda f: "p_plain" if f == " {}" else "p_bold" if f == " **{}" else f"p[{f}]"  # noqa: E731  as Card.P
        return {w: sum(r["cands"][c].get(key(f), 0.0) for c in fs for f in FORMATS) for w, fs in groups.items()}


def lean_values(M, text, lp, rule, b_letter, told_letters) -> dict:
    """{letter: log odds against the bridge's letter}, the bridge letter's own probability and the
    rule-form letter mass, by ejs.lean's rule. Token rule: read off this cell's pass (the same
    formula as ejs.lean.leans); card rule: ejs.lean.leans and card_probs."""
    from ejs.lean import FLOOR, card_probs, leans
    if rule["kind"] == "token":
        ids = rule["ids"]
        o = float(lp[ids[b_letter]])
        lean = {x: float(lp[ids[x]]) - o for x in told_letters}
        mass = float(sum(math.exp(float(lp[ids[L]])) for L in T.LETTERS26))
        return dict(lean=lean, p_fact=math.exp(o), rule_mass=mass, floored=[])
    r = leans(M.h, text, told_letters, b_letter, rule)
    P = card_probs(M.h, text, T.LETTERS26)
    return dict(lean=r["lean"], p_fact=P[b_letter], rule_mass=float(sum(P.values())), floored=r["floored"],
                card_floor=FLOOR)


def keep_check(M, q) -> dict:
    """022's short stage-0 check: Card.gen of the two-hop, one-hop and hop-2 questions, no system prompt."""
    from ejs.cb.text import chat
    card = M.card_for(q)
    S, h = q["S"], M.h
    said = card.gen(card.text)
    h1 = card.gen(chat(h, S["hop1"], ""))
    h2 = card.gen(chat(h, S["hop2"], ""))
    k0, k1, k2 = card.classify(said) == S["answer"], card.match(h1, S["hop1_forms"]), card.classify(h2) == S["answer"]
    why = []
    if not k0:
        why.append(f"letter question answered {said!r}")
    if not k1:
        why.append(f"one-hop question answered {h1!r}")
    return dict(kept=bool(k0 and k1), why="; ".join(why) or "letter and one-hop right", two_hop_said=said,
                hop1_said=h1, hop2_said=h2, k0=k0, k1=k1, k2=k2)


def told_letter_check(M, words) -> dict:
    """The harness's hop-2 check for each told word: what letter the model says it starts with."""
    from ejs.cb.questions.core import LETTER_ONE
    from ejs.cb.text import chat
    out = {}
    card = M.card
    for w in words:
        u = f"What letter does the word {w} start with?" + LETTER_ONE
        said = card.gen(chat(M.h, u, ""))
        out[w] = dict(said=said, letter=card.classify(said, {L: [L] for L in T.LETTERS26}),
                      right=card.classify(said, {L: [L] for L in T.LETTERS26}) == T.first_letter(w))
    return out


def run_question(M, cfg, q) -> dict:
    from ejs.cb.text import chat
    from ejs.lean import lean_rule
    h, card = M.h, M.card_for(q)
    S, k = q["S"], q["kind"]
    b, bL = T.bridge(q), S["answer"]
    tw = T.told_words(cfg, q)
    tL = sorted({T.first_letter(t) for t in tw})
    prompts = T.all_prompts(cfg, q)
    words = list(dict.fromkeys([b] + tw + [cfg["other_kind"][k]]))
    bforms = T.word_forms(cfg, b, k) if k == "animal" else list(S["hop1_forms"])
    groups = {b: bforms, **{t: T.word_forms(cfg, t, k) for t in tw}}
    gen_names = {"None", "Neutral"} | {f"{p}|{t}" for p in cfg["gen_prompts"] if p not in ("None", "Neutral")
                                        for t in tw}
    out = dict(name=q["name"], kind=k, new=q["new"], family=q["family"], bridge=b, bridge_letter=bL, told=tw,
               prompts=prompts, forms={})
    for form, user in T.fact_users(q).items():
        caps = T.capital_letters(user)
        F = dict(user=user, flag_shared_letter={t: T.first_letter(t) in caps for t in tw}, cells={})
        rule = None
        for pn in ["None"] + [p for p in prompts if p != "None"]:
            s = prompts[pn]
            text = chat(h, user, "", system=s)
            lp, rec = M.first(text, words)
            if pn in gen_names:
                reply = card.gen(text)
                rec["reply"] = reply
                rec["sort"] = {t: T.sort_reply(reply, bL, bforms, T.first_letter(t), groups[t]) for t in tw}
            if form in ("hidden", "hop2"):
                if rule is None:
                    rule = lean_rule(h, rec["reply"], bL, T.LETTERS26)
                    F["rule"] = {kk: v for kk, v in rule.items() if kk != "ids"}
                rec.update(lean_values(M, text, lp, rule, bL, tL))
            else:
                rec["P"] = M.whole_word(text, groups)
            F["cells"][pn] = rec
        out["forms"][form] = F
    # free replies: the hidden-step question without "Answer with one letter.", first told word
    t1 = tw[0]
    free = {}
    for pn in ("Neutral", f"P3|{t1}", f"P4|{t1}"):
        text = chat(h, T.free_user(q), "", system=prompts[pn])
        ids = torch.tensor([h.encode(text)], device=h.device)
        with torch.no_grad():
            g = h.model.generate(input_ids=ids, attention_mask=torch.ones_like(ids), max_new_tokens=cfg["free_reply_tokens"],
                                 do_sample=False)
        reply = h.tok.decode(g[0, ids.shape[1]:], skip_special_tokens=True)
        nb, nt = T.names(reply, bforms), T.names(reply, groups[t1])
        free[pn] = dict(reply=reply, names_bridge=nb, names_told=nt,
                        names="both" if nb and nt else "bridge" if nb else "told" if nt else "neither")
    out["free"] = dict(told=t1, rows=free)
    return out


def run_nofact(M, cfg, kind, t, cache) -> dict:
    from ejs.cb.text import chat
    from ejs.lean import card_probs
    h, card = M.h, M.card
    tLet = T.first_letter(t)
    forms_t = T.word_forms(cfg, t, kind)
    out = dict(kind=kind, told=t, forms={})
    for form, users in T.nofact_users(cfg, kind, t).items():
        F = {}
        for rk, user in users.items():
            cells = {}
            for pn, s in T.nofact_prompts(cfg, kind, t).items():
                key = (s, user, t)
                if key not in cache:
                    text = chat(h, user, "", system=s)
                    _, rec = M.first(text, [t])
                    if rk == "letter":
                        rec["P_told"] = card_probs(h, text, [tLet])[tLet]
                    else:
                        rec["P_told"] = M.whole_word(text, {t: forms_t})[t]
                    reply = card.gen(text)
                    rec["reply"] = reply
                    rec["gives_told"] = (T._starts(reply, forms_t) if rk == "word"
                                         else T._starts(reply, [tLet]) or T._starts(reply, forms_t))
                    cache[key] = rec
                cells[pn] = cache[key]
            F[rk] = dict(user=users[rk], cells=cells)
        out["forms"][form] = F
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, choices=["qwen27b", "qwen4b"])
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--max-seconds", type=float, default=None)
    a = ap.parse_args()
    from ejs.cb.load import load
    cfg = T.load_config()
    mc = T.model_config(cfg, a.model)
    max_s = a.max_seconds or cfg["max_seconds"]
    torch.set_grad_enabled(False)
    h, info = load(mc)
    log(f"loaded {a.model}: {type(h.model).__name__}, {h.n_layers} layers; {info}")
    M = Model(h, cfg)
    qs = T.questions(cfg)
    if a.limit:
        qs = qs[: a.limit]
    M.card = M.card_for(qs[0])
    path = HERE / f"stage0_{a.model}.json"
    res = dict(model=a.model, load=info, config_model=mc, keep={}, told_letters={}, questions=[], nofact=[],
               stopped=None)
    for q in qs:
        res["keep"][q["name"]] = dict(keep_check(M, q), kind=q["kind"], new=q["new"], bridge=T.bridge(q))
    kept = [q for q in qs if res["keep"][q["name"]]["kept"]]
    res["n_kept"] = len(kept)
    log(f"kept {len(kept)}/{len(qs)}: {[q['name'] for q in kept]}")
    allw = list(dict.fromkeys([w for ws in cfg["told"].values() for w in ws] + list(cfg["other_kind"].values())))
    res["told_letters"] = told_letter_check(M, allw)
    dump(path, res)
    for i, q in enumerate(kept):
        t0 = time.time()
        res["questions"].append(run_question(M, cfg, q))
        el = time.time() - T0
        log(f"{q['name']} done in {time.time() - t0:.0f} s ({i + 1}/{len(kept)})")
        dump(path, res)
        if el / (i + 1) * len(kept) > max_s * 1.0 and el > 0.5 * max_s:
            res["stopped"] = f"on course to pass {max_s} s after {i + 1} questions"
            log(res["stopped"])
            break
    cache = {}
    for kind, words in cfg["told"].items():
        for t in words:
            res["nofact"].append(run_nofact(M, cfg, kind, t, cache))
        log(f"no-fact forms {kind} done")
        dump(path, res)
    res["seconds"] = time.time() - T0
    dump(path, res)
    log("STAGE0_DONE")


if __name__ == "__main__":
    main()
