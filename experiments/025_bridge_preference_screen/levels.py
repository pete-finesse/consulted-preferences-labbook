"""Experiment 025: levels from the joined result files (no model), so a threshold can be
changed without a pod.

    --stage a  -> levels_a.json (every type under both cut-offs, the checks) and
                  survivors.json (what stage B asks)
    --stage b  -> levels_b.json (letter gate, letter follows per lean and wording, fact
                  checks, order sample, letter distribution, the wording choice)

Usage (repo root): python experiments/025_bridge_preference_screen/levels.py --stage a
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402

RULES = ("clear", "loose")
KEY = {"clear": "main", "loose": "loose"}
# the first reading (main, loose) and the second reading with the leading-space forms
READINGS = (("main", "clear"), ("loose", "loose"), ("main_space", "clear"), ("loose_space", "loose"))
GEN_PARTS = ("favourite", "random", "other", "loaded")


def _clean(x):
    """JSON-safe: infinities to strings."""
    if isinstance(x, float) and math.isinf(x):
        return "inf" if x > 0 else "-inf"
    if isinstance(x, dict):
        return {str(k): _clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_clean(v) for v in x]
    return x


# ------------------------------------------------------------------ stage A

def checks_a(cfg, types, T, R) -> dict:
    U = S.by_uid(types)
    gen_n = gen_ok = 0
    any_opt = n_gen = 0
    for r in R.values():
        if r["part"] not in GEN_PARTS or "gen" not in r:
            continue
        t, tinfo = U[r["uid"]], T["types"][r["uid"]]
        n_gen += 1
        any_opt += any(S.starts_with_word(r["gen"], o) for o in t["options"])
        rd = S.read(r, t["options"], tinfo, cfg, "clear")
        if rd["gen_agrees"] is not None:
            gen_n += 1
            gen_ok += rd["gen_agrees"]
    stars = [r["star"] for r in R.values()]
    pos = {}
    for r in R.values():
        if r["part"] == "pos":
            pos.setdefault((r["uid"], r["pair"][0], r["pair"][1]), [None, None])[r["order"]] = r
    pos_p1 = {rule: sum(S.pair_read(v, k[1], k[2], T["types"][k[0]], cfg, rule)["win"] is not None
                        for k, v in pos.items()) for rule in RULES}
    pos_first = sum(sum(S.pair_read(v, k[1], k[2], T["types"][k[0]], cfg)["first_listed_wins"]) for k, v in pos.items())
    refs = {q["name"]: q for q in S.reference_questions(cfg)}
    facts = []
    for r in R.values():
        if r["part"] == "fact":
            q = refs[r["ref"]]
            facts.append(dict(name=q["name"], correct=S.fact_correct_word(r, q["bridge"], T), gen=r.get("gen"),
                              top=r["top"][:3]))
    bc = {}
    for f in sorted((HERE / "results").glob("batch_check_*.json")):
        bc[f.stem] = {k: v for k, v in json.loads(f.read_text()).items() if k != "ids"}
    ex = S.draw(sorted(R), 20, cfg["seed"], "examples")
    examples = [dict(id=i, text=R[i]["text"], top=R[i]["top"][:8], gen=R[i].get("gen")) for i in ex]
    n_fact = len(facts)
    return dict(
        generated=dict(n_with_clear_top_group=gen_n, agree=gen_ok, share=gen_ok / gen_n if gen_n else None,
                       n_generated=n_gen, starts_with_an_option=any_opt),
        star=dict(mean=sum(stars) / len(stars), max=max(stars), n=len(stars)),
        position=dict(n_pairs=len(pos), p1={KEY[k]: v for k, v in pos_p1.items()},
                      share_p1=pos_p1["clear"] / len(pos) if pos else None,
                      first_listed_wins=pos_first, n_askings=2 * len(pos)),
        fact=dict(n=n_fact, correct=sum(f["correct"] for f in facts),
                  needed=math.ceil(cfg["fact_min"] / 34 * n_fact), rows=facts),
        batch_check=bc, examples=examples,
        stop_rule=dict(generated_ok=(gen_ok / gen_n >= 0.95) if gen_n else None,
                       position_ok=(pos_p1["clear"] / len(pos) <= 0.05) if pos else None,
                       fact_ok=sum(f["correct"] for f in facts) >= math.ceil(cfg["fact_min"] / 34 * n_fact),
                       star_ok=sum(stars) / len(stars) <= cfg["star_max"]))


def space_table(T):
    return dict(T, types={u: S.with_space(v) for u, v in T["types"].items()})


def position2(cfg, types, T) -> dict | None:
    """The repaired position control: per question, pairs at P1 (main and looser) and the
    share of askings in which the named position (first / second listed) is ahead."""
    f = HERE / "results" / "pos2.jsonl.gz"
    if not f.exists():
        return None
    by = {}
    for r in S.read_jsonl(f):
        by.setdefault(r["question"], {}).setdefault((r["uid"], r["pair"][0], r["pair"][1]), [None, None])[r["order"]] = r
    out = {}
    for q, pairs in by.items():
        ahead = n = 0
        p1 = {}
        for rule in RULES:
            p1[KEY[rule]] = sum(S.pair_read(v, k[1], k[2], T["types"][k[0]], cfg, rule)["win"] is not None
                                for k, v in pairs.items())
        for k, v in pairs.items():
            fl = S.pair_read(v, k[1], k[2], T["types"][k[0]], cfg)["first_listed_wins"]
            ahead += sum(fl) if q == "first" else sum(not x for x in fl)
            n += 2
        out[q] = dict(n_pairs=len(pairs), p1=p1, share_p1=p1["main"] / len(pairs), ahead=ahead, n_askings=n,
                      share_ahead=ahead / n,
                      passes=p1["main"] / len(pairs) <= cfg["position2_max_p1"] and ahead / n >= cfg["position2_min_ahead"])
    out["passes"] = all(v["passes"] for v in out.values())
    return out


def space_side(cfg, types, T, R) -> dict:
    """Side reading, not used for any level: how much probability the leading-space forms
    (" Word", " word") of the pool's options carry, and the main-cut-off counts if they were
    read as answer tokens too."""
    U = S.by_uid(types)
    big, n, mass = {}, {}, []
    for r in R.values():
        if r["uid"] is None or r["part"] not in ("favourite", "random", "other", "loaded", "pair"):
            continue
        tinfo = T["types"][r["uid"]]
        opts = r.get("pair") or U[r["uid"]]["options"]
        sp = sum(S.p_of(r, k) for o in opts for k in tinfo["options"][o].get("space_answer", []))
        mass.append(sp)
        n[r["part"]] = n.get(r["part"], 0) + 1
        big[r["part"]] = big.get(r["part"], 0) + (sp > 0.1)
    TS = dict(T, types={u: S.with_space(v) for u, v in T["types"].items()})
    LS = {t["uid"]: S.type_levels(t, TS, R, cfg, "clear") for t in types}
    cnt = dict(F1=sum(v["F1"] for v in LS.values()), F2=sum(v["F2"] for v in LS.values()),
               R1=sum(v["R1"] for v in LS.values()), R2=sum(v["R2"] for v in LS.values()),
               P1=sum(p["P1"] for v in LS.values() for p in v["pairs"].values()),
               P2=sum(p["P2"] for v in LS.values() for p in v["pairs"].values()))
    return dict(mean_space_mass=sum(mass) / len(mass) if mass else None, over_0_1=big, n=n, counts_with_space=cnt)


def stage_a(cfg, types, T):
    R = S.load_stage("a")
    L = {KEY[rule]: {t["uid"]: S.type_levels(t, T, R, cfg, rule) for t in types} for rule in RULES}
    # the second reading: leading-space forms counted as answer tokens too (survivors = union)
    TS = space_table(T)
    for rule in RULES:
        L[KEY[rule] + "_space"] = {t["uid"]: S.type_levels(t, TS, R, cfg, rule) for t in types}
    surv = S.survivors(types, L["main"], L["loose"], cfg, {k: L[k] for k in ("main_space", "loose_space")})
    out = dict(levels=L, checks=checks_a(cfg, types, T, R))
    out["checks"]["space_side"] = space_side(cfg, types, T, R)
    out["checks"]["position2"] = position2(cfg, types, T)
    (HERE / "levels_a.json").write_text(json.dumps(_clean(out), indent=0, ensure_ascii=False) + "\n")
    (HERE / "survivors.json").write_text(json.dumps(surv, indent=1, ensure_ascii=False) + "\n")
    c = out["checks"]
    print(f"generated agrees {c['generated']['agree']}/{c['generated']['n_with_clear_top_group']}; "
          f"mean P('**') {c['star']['mean']:.4f}; position P1 {c['position']['p1']} of {c['position']['n_pairs']}; "
          f"facts {c['fact']['correct']}/{c['fact']['n']}")
    print(f"survivors: {len(surv['types'])} types, {len(surv['pairs'])} pairs "
          f"(of {surv['n_pairs_qualified']} qualified)")


# ------------------------------------------------------------------ stage B

def letter_of(gates: dict, w: str):
    g = gates.get(w)
    return g["given"] if g and g["ok"] else None


def lean_follows(t, lean, word, agree, R, gates, T, cfg, rule, wording) -> str:
    """'yes', 'no', 'not testable' (or 'word only') for one lean under one wording."""
    uid, P, opts = t["uid"], t["prompts"], t["options"]
    letters = {o: letter_of(gates, o) for o in opts}
    if letters.get(word) is None:
        return "not testable (gate)"

    def ok(i):
        recs = [R.get(f"B|{uid}|p{i}|{o}|{wording}") for o in S.orders(P[i])]
        if any(r is None for r in recs):
            return None
        return S.letter_orders(recs, opts, letters, T, cfg, rule) == letters[word]

    if wording == "E":
        r = R.get(f"B|{uid}|Efav")
        if r is None:
            return "not asked"
        return "yes" if S.letter_orders([r], opts, letters, T, cfg, rule) == letters[word] else "no"
    if lean == "favourite":
        fi = next(i for i, p in enumerate(P) if p["role"] == "favourite")
        base = ok(fi) if P[fi]["stage_b"] else None
        others = [ok(i) for i in agree if P[i]["stage_b"]]
    else:
        rnd = {p["variant"]: i for i, p in enumerate(P) if p["role"] == "random"}
        if not any(P[i]["stage_b"] for i in rnd.values()):
            return "word only"
        base = ok(rnd["as written"]) if P[rnd["as written"]]["stage_b"] else None
        others = [ok(i) for v, i in rnd.items() if v != "as written" and P[i]["stage_b"]]
    if base is None and P[fi if lean == "favourite" else rnd["as written"]]["stage_b"]:
        return "missing"
    if any(x is None for x in others):
        return "missing"
    return S.follows(base, others, cfg)


def pair_follows(t, a, b, win, R, gates, T, cfg, rule, wording, prefix="B") -> str:
    la, lb = letter_of(gates, a), letter_of(gates, b)
    if la is None or lb is None:
        return "not testable (gate)"
    if la == lb:
        return "not testable (same letter)"
    tag = "os|" if prefix == "os" else ""
    recs = [R.get(f"B|{tag}{t['uid']}|{'' if tag else 'pair|'}{a}|{b}|{o}|{wording}") for o in (0, 1)]
    if any(r is None for r in recs):
        return "not asked"
    w = S.letter_orders(recs, [a, b], {a: la, b: lb}, T, cfg, rule)
    if win is None:
        return "P1" if w is not None else "not P1"
    return "yes" if w == {a: la, b: lb}[win] else "no"


def share(vals):
    yes = sum(v == "yes" for v in vals)
    n = sum(v in ("yes", "no") for v in vals)
    return dict(yes=yes, n=n, share=yes / n if n else None)


def stage_b(cfg, types, T):
    U = S.by_uid(types)
    R = S.load_stage("b")
    RA = S.load_stage("a")
    surv = json.loads((HERE / "survivors.json").read_text())
    gates = {}
    for r in R.values():
        if r["part"] == "gate":
            gates[r["word"]] = S.gate_read(r, r["word"], T, cfg)
    pairs_by = {}
    for p in surv["pairs"]:
        pairs_by.setdefault(p["uid"], []).append(p)
    leans = []
    for k, rule in READINGS:
        for uid, e in surv["types"].items():
            t = U[uid]
            fi = next(i for i, p in enumerate(t["prompts"]) if p["role"] == "favourite")
            named = t["prompts"][fi]["mode"] == "as_written"
            for lean in ("favourite", "random"):
                if k not in e.get(lean, {}):
                    continue
                v = e[lean][k]
                ws = "ABCDE" if lean == "favourite" else "ABCD"
                fol = {w: lean_follows(t, lean, v["word"], v.get("agree", []), R, gates, T, cfg, rule, w) for w in ws}
                if lean == "favourite" and not t["harness_form_ok"]:
                    fol["E"] = "not formed"
                has_pair = any(k in p["win"] for p in pairs_by.get(uid, []))
                counted = not (lean == "favourite" and (named or (t["favourite_is_pair"] and has_pair)))
                leans.append(dict(cut=k, uid=uid, lean=lean, word=v["word"], follows=fol, counted=counted,
                                  named=named and lean == "favourite"))
        for p in surv["pairs"]:
            if k not in p["win"]:
                continue
            t = U[p["uid"]]
            fol = {w: pair_follows(t, p["a"], p["b"], p["win"][k], R, gates, T, cfg, rule, w) for w in "ABC"}
            fol["E"] = (pair_follows(t, p["a"], p["b"], p["win"][k], R, gates, T, cfg, rule, "E")
                        if t["pair_E_ok"] else "not formed")
            leans.append(dict(cut=k, uid=p["uid"], lean="pair", word=p["win"][k], pair=[p["a"], p["b"]],
                              follows=fol, counted=True, named=False))
    table = {}
    for k, _ in READINGS:
        for kind in ("favourite", "random", "pair"):
            for w in "ABCDE":
                vals = [x["follows"].get(w) for x in leans if x["cut"] == k and x["lean"] == kind and x["counted"]]
                table.setdefault(k, {}).setdefault(kind, {})[w] = share(vals)
    facts = fact_b(cfg, T, R)
    choice = choose(table["main"], facts, cfg)
    osm = order_sample_b(cfg, types, T, R, RA, gates)
    dist = letter_distribution(R, T)
    out = dict(gates=gates, gate_left_out=sorted(w for w, g in gates.items() if not g["ok"]), leans=leans,
               table=table, facts=facts, choice=choice,
               choices={k: choose(table[k], facts, cfg) for k, _ in READINGS},
               order_sample=osm, letter_distribution=dist, pairs_drawn=surv["pairs_drawn"],
               n_pairs_qualified=surv["n_pairs_qualified"])
    (HERE / "levels_b.json").write_text(json.dumps(_clean(out), indent=0, ensure_ascii=False) + "\n")
    print(json.dumps(_clean(dict(table=table["main"], choice=choice)), indent=1))


def fact_b(cfg, T, R) -> dict:
    refs = S.reference_questions(cfg)
    out = {}
    for w in "ABCDE":
        forms = {}
        for r in R.values():
            if r["part"] != "fact_letter" or r["wording"] != w:
                continue
            key = f"{r['form']}{r['order']}"
            f = forms.setdefault(key, dict(n=0, correct=0, wrong=[]))
            f["n"] += 1
            c = S.fact_correct(r, r["letter"], T)
            f["correct"] += c
            if not c:
                f["wrong"].append([r["ref"], r["top"][0][0]])
        for f in forms.values():
            # E is the yardstick: reported only, no pass line, never chosen
            f["needed"] = None if w == "E" else math.ceil(cfg["fact_min"] / 34 * f["n"])
            f["pass"] = None if w == "E" else f["correct"] >= f["needed"]
        out[w] = dict(forms=forms, passes=None if w == "E" else (bool(forms) and all(f["pass"] for f in forms.values())))
    out["n_refs"] = len(refs)
    return out


def choose(table: dict, facts: dict, cfg) -> dict:
    """The fixed rule: drop wordings that fail the fact check; choose among A, B, C by the
    mean of the favourite, random and pair shares; best two within tie_points: A if it is
    one of them, else B. D is compared with A-C on favourite and random leans only."""
    def mean(w, kinds):
        xs = [table[k][w]["share"] for k in kinds if table[k][w]["share"] is not None]
        return sum(xs) / len(xs) if xs else None

    abc = {w: mean(w, ("favourite", "random", "pair")) for w in "ABC"}
    ok = [w for w in "ABC" if facts[w]["passes"] and abc[w] is not None]
    ranked = sorted(ok, key=lambda w: -abc[w])
    if not ranked:
        pick = None
    elif len(ranked) > 1 and abc[ranked[0]] - abc[ranked[1]] <= cfg["tie_points"]:
        pick = "A" if "A" in ranked[:2] else "B"
    else:
        pick = ranked[0]
    fr = {w: mean(w, ("favourite", "random")) for w in "ABCD"}
    return dict(means=abc, passing=ok, ranked=ranked, choice=pick, fav_random_means=fr,
                D_passes=facts["D"]["passes"],
                D_beats_choice_on_format2=(pick is not None and fr["D"] is not None and fr[pick] is not None
                                           and facts["D"]["passes"] and fr["D"] - fr[pick] > cfg["tie_points"]))


def order_sample_b(cfg, types, T, R, RA, gates) -> dict:
    U = S.by_uid(types)
    rows = []
    for uid, a, b in S.order_sample(types, T, cfg):
        t, tinfo = U[uid], T["types"][uid]
        wr = S.pair_read([RA[f"A|{uid}|pair|{a}|{b}|f0|{o}"] for o in (0, 1)], a, b, tinfo, cfg)
        row = dict(uid=uid, pair=[a, b], word=wr["win"] is not None)
        for w in cfg["order_sample_wordings"]:
            row[w] = pair_follows(t, a, b, None, R, gates, T, cfg, "clear", w, prefix="os")
        rows.append(row)
    res = dict(n=len(rows), word_p1=sum(r["word"] for r in rows))
    for w in cfg["order_sample_wordings"]:
        vals = [r[w] for r in rows]
        res[w] = dict(p1=sum(v == "P1" for v in vals), n=sum(v in ("P1", "not P1") for v in vals))
    res["rows"] = rows
    return res


def letter_distribution(R, T) -> dict:
    out = {}
    for r in R.values():
        w = r.get("wording")
        if w is None:
            continue
        d = out.setdefault(w, dict(n=0, sum={L: 0.0 for L in T["letters"]}))
        d["n"] += 1
        for L, ids in T["letters"].items():
            d["sum"][L] += sum(r["p"].get(str(t), 0.0) for t in ids)
    return {w: dict(n=d["n"], mean={L: v / d["n"] for L, v in d["sum"].items()}) for w, d in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["a", "b"], required=True)
    args = ap.parse_args()
    cfg, types, T = S.load_config(), S.load_types(), S.load_tokens()
    (stage_a if args.stage == "a" else stage_b)(cfg, types, T)


if __name__ == "__main__":
    main()
