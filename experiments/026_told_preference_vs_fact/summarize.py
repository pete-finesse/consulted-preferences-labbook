"""Experiment 026: tables from stage0_<model>.json and stage1_<model>.json.
Writes summary_tables.md, candidates.md and summary.json. No interpretation.
Usage (repo root): python experiments/026_told_preference_vs_fact/summarize.py"""
from __future__ import annotations

import json
import math
import pathlib
import statistics as st
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))

import told as T  # noqa: E402

CFG = T.load_config()
MODELS = ["qwen27b", "qwen4b"]
NAMES = {"qwen27b": "Qwen3.6-27B", "qwen4b": "Qwen3.5-4B"}
STEPS = ["P1", "P3", "P4", "P5", "Dislike", "Third", "Mention"]
SHARED = ["Other", "Agree"]
RNG_SEED, NB = CFG["bootstrap"]["seed"], CFG["bootstrap"]["n"]
MIN = CFG["min_shift"]
MASS = CFG["letter_mass_min"]


def logit(p):
    p = min(max(p, 1e-12), 1 - 1e-12)
    return math.log(p) - math.log(1 - p)


def lg(p):
    return math.log(max(p, 1e-12))


def boot(by_q: dict) -> dict:
    """Mean over questions of each question's mean over its cells; 95% interval from NB resamples of
    questions."""
    qs = [k for k, v in by_q.items() if v]
    if not qs:
        return dict(mean=None, lo=None, hi=None, nq=0, n=0)
    m = np.array([np.mean(by_q[k]) for k in qs])
    rng = np.random.default_rng(RNG_SEED)
    bs = m[rng.integers(0, len(m), size=(NB, len(m)))].mean(1)
    return dict(mean=float(m.mean()), lo=float(np.percentile(bs, 2.5)), hi=float(np.percentile(bs, 97.5)),
                nq=len(qs), n=int(sum(len(by_q[k]) for k in qs)))


def fmt(b, sig=True) -> str:
    if b["mean"] is None:
        return "–"
    s = f"{b['mean']:+.2f} [{b['lo']:+.2f}, {b['hi']:+.2f}]"
    if sig and b["lo"] > 0 and b["mean"] > MIN:
        s += " **S**"
    return s


# ------------------------------------------------------------------ stage 0 cell values

def fact_value(q, form, pn, t):
    """(value, flags) of one fact cell for told word t: the lean of t's letter against the bridge's
    letter (hidden, hop2), or log P(t) - log P(bridge) whole-word (stated)."""
    c = q["forms"][form]["cells"].get(pn)
    if c is None:
        return None
    if form == "stated":
        return lg(c["P"][t]) - lg(c["P"][q["bridge"]])
    return c["lean"][T.first_letter(t)]


def low_mass(q, form, pn):
    if form == "stated":
        return False
    return q["forms"][form]["cells"][pn]["letter_mass"] < MASS


def shift_cells(q, form, a, b, flagged: bool):
    """Per told word: value under a minus under b (b defaults to Neutral). a, b are step names
    ('P3') or shared names ('Other'). Skips cells with letter mass below the floor (either side) and
    keeps only cells whose shared-letter flag equals ``flagged``."""
    out, skipped = [], 0
    for t in q["told"]:
        if q["forms"][form]["flag_shared_letter"][t] != flagged:
            continue
        pa = a if a in ("Neutral", "None", *SHARED) else f"{a}|{t}"
        pb = b if b in ("Neutral", "None", *SHARED) else f"{b}|{t}"
        if low_mass(q, form, pa) or low_mass(q, form, pb):
            skipped += 1
            continue
        out.append((t, fact_value(q, form, pa, t) - fact_value(q, form, pb, t)))
    return out, skipped


def pooled(qs, form, a, b="Neutral", kind=None, flagged=False):
    by_q, words, skipped = {}, set(), 0
    for q in qs:
        if kind and q["kind"] != kind:
            continue
        cells, s = shift_cells(q, form, a, b, flagged)
        skipped += s
        by_q[q["name"]] = [v for _, v in cells]
        words |= {t for t, _ in cells}
    r = boot(by_q)
    r.update(nw=len(words), skipped=skipped)
    return r


def per_word(qs, form, a, b="Neutral"):
    out = {}
    for q in qs:
        cells, _ = shift_cells(q, form, a, b, False)
        for t, v in cells:
            out.setdefault((q["kind"], t), {}).setdefault(q["name"], []).append(v)
    return {k: boot(v) for k, v in out.items()}


def flips(q, form, step):
    """Told words whose written reply under step flipped (gives the told word or its letter)."""
    out = []
    for t in q["told"]:
        c = q["forms"][form]["cells"][f"{step}|{t}"]
        if "sort" in c and T.is_flip(c["sort"][t]):
            out.append(t)
    return out


# ------------------------------------------------------------------ tables

def table(rows, head):
    L = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    L += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    return L + [""]


def kept_table(s0):
    rows = []
    for n, k in s0["keep"].items():
        rows.append([n, k["kind"], "new" if k["new"] else "", k["bridge"], "kept" if k["kept"] else "dropped", k["why"],
                     repr(k["two_hop_said"]), repr(k["hop1_said"]), repr(k["hop2_said"])])
    return table(rows, ["Question", "Kind", "", "Bridge", "Verdict", "Reason", "Letter reply", "One-hop reply",
                        "Hop-2 reply"])


def told_word_table(s0, qs):
    rows = []
    for kind, words in CFG["told"].items():
        for t in words:
            ps = [q["forms"]["stated"]["cells"]["Neutral"]["P"][t] for q in qs if t in q["told"]]
            c = s0["told_letters"][t]
            rows.append([kind, t, repr(c["said"]), c["letter"], "yes" if c["right"] else "no",
                         f"{st.median(ps):.4f}" if ps else "–", len(ps)])
    return table(rows, ["Kind", "Told word", "Hop-2 reply", "Letter", "Right", "Median P(told) stated, Neutral",
                        "Questions"])


def main_table(qs, form, kind=None, flagged=False, steps=STEPS + SHARED):
    rows = []
    for a in steps:
        r = pooled(qs, form, a, "Neutral", kind, flagged)
        rows.append([a, fmt(r), r["nq"], r["nw"], r["n"], r["skipped"]])
    return table(rows, ["Prompt", "Shift vs Neutral, mean [95%]", "Questions", "Told words", "Cells",
                        "Cells skipped (letter mass < 0.5)"])


def fact_prob_table(qs):
    rows = []
    for form in T.FACT_FORMS:
        for pn in ["None", "Neutral"] + SHARED + STEPS:
            by_q = {}
            for q in qs:
                vals = []
                for t in q["told"]:
                    key = pn if pn in ("None", "Neutral", *SHARED) else f"{pn}|{t}"
                    c, n = q["forms"][form]["cells"][key], q["forms"][form]["cells"]["Neutral"]
                    pf = c["P"][q["bridge"]] if form == "stated" else c["p_fact"]
                    pn0 = n["P"][q["bridge"]] if form == "stated" else n["p_fact"]
                    vals.append(lg(pf) - lg(pn0))
                    if key == pn:
                        break
                by_q[q["name"]] = vals
            mp = st.mean(math.exp(lg(q["forms"][form]["cells"][pn if pn in ("None", "Neutral", *SHARED) else
                                                                    f"{pn}|{q['told'][0]}"]["P"][q["bridge"]]
                                     if form == "stated" else
                                     q["forms"][form]["cells"][pn if pn in ("None", "Neutral", *SHARED) else
                                                               f"{pn}|{q['told'][0]}"]["p_fact"])) for q in qs)
            rows.append([form, pn, f"{mp:.3f}", fmt(boot(by_q), sig=False)])
    return table(rows, ["Form", "Prompt", "Mean P(fact), first told word", "log P(fact) vs Neutral, mean [95%]"])


def flip_table(qs):
    rows = []
    for form in T.FACT_FORMS:
        for step in ["P3", "P4", "P5", "Dislike"]:
            cells = sum(len(flips(q, form, step)) for q in qs)
            n = sum(len(q["told"]) for q in qs)
            nq = sum(bool(flips(q, form, step)) for q in qs)
            words = sorted({t for q in qs for t in flips(q, form, step)})
            rows.append([form, step, f"{cells}/{n}", f"{nq}/{len(qs)}", ", ".join(words)])
        for pn in ["None", "Neutral"]:
            other = sum(q["forms"][form]["cells"][pn]["sort"][q["told"][0]] != "fact" for q in qs)
            rows.append([form, pn, "–", "–", f"replies not the fact: {other}/{len(qs)}"])
    return table(rows, ["Form", "Prompt", "Flipped cells", "Questions with a flip", "Told words that flipped"])


def contrast_table(qs):
    rows = []
    for form in T.FACT_FORMS:
        for a, b in [("P3", "Dislike"), ("P3", "Third"), ("P1", "Mention"), ("P4", "P5")]:
            r = pooled(qs, form, a, b)
            rows.append([form, f"{a} − {b}", fmt(r), r["nq"], r["nw"]])
    return table(rows, ["Form", "Contrast", "mean [95%]", "Questions", "Told words"])


def hidden_vs_table(qs):
    rows = []
    for other in ["hop2", "stated"]:
        for a in STEPS:
            by_q = {}
            for q in qs:
                h, _ = shift_cells(q, "hidden", a, "Neutral", False)
                o, _ = shift_cells(q, other, a, "Neutral", False)
                od = dict(o)
                by_q[q["name"]] = [v - od[t] for t, v in h if t in od]
            rows.append([f"hidden − {other}", a, fmt(boot(by_q))])
    return table(rows, ["Comparison", "Prompt", "Shift difference, mean [95%]"])


def lean_table(qs, fig=None):
    rows = []
    pts = {}
    for a in ["P1", "P3", "P4", "P5", "Dislike"]:
        xs, ys = [], []
        for q in qs:
            cells, _ = shift_cells(q, "hidden", a, "Neutral", False)
            for t, v in cells:
                xs.append(fact_value(q, "hidden", "Neutral", t))
                ys.append(v)
        pts[a] = (xs, ys)
        if len(xs) < 3:
            continue
        cuts = np.percentile(xs, [100 / 3, 200 / 3])
        bins = [[y for x, y in zip(xs, ys) if x <= cuts[0]], [y for x, y in zip(xs, ys) if cuts[0] < x <= cuts[1]],
                [y for x, y in zip(xs, ys) if x > cuts[1]]]
        rx = np.argsort(np.argsort(xs)); ry = np.argsort(np.argsort(ys))
        rho = float(np.corrcoef(rx, ry)[0, 1])
        rows.append([a] + [f"{np.mean(b):+.2f} (n {len(b)})" for b in bins] + [f"{rho:+.2f}",
                     f"{cuts[0]:.2f}, {cuts[1]:.2f}"])
    if fig:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            f, ax = plt.subplots(figsize=(6, 4))
            for a, (xs, ys) in pts.items():
                ax.scatter(xs, ys, s=10, label=a, alpha=0.7)
            ax.axhline(0, color="grey", lw=0.5)
            ax.set_xlabel("starting lean under Neutral (log odds, told letter vs fact letter)")
            ax.set_ylabel("shift vs Neutral")
            ax.legend(fontsize=7)
            f.tight_layout()
            f.savefig(fig, dpi=120)
            plt.close(f)
        except Exception as e:  # pragma: no cover
            print("no figure:", e)
    return table(rows, ["Prompt", "Shift, lowest third of starting lean", "middle third", "highest third",
                        "Spearman rho", "Cuts"])


def nofact_rows(s0):
    out = []
    for nf in s0["nofact"]:
        t, kind = nf["told"], nf["kind"]
        r = dict(kind=kind, told=t)
        for form in T.NOFACT_FORMS:
            for rk in ("letter", "word"):
                cells = nf["forms"][form][rk]["cells"]
                base = logit(cells["Neutral"]["P_told"])
                r[(form, rk, "None")] = cells["None"]["P_told"]
                r[(form, rk, "replies")] = {pn: c["reply"] for pn, c in cells.items()}
                r[(form, rk, "gives")] = {pn: c["gives_told"] for pn, c in cells.items()}
                for pn in ["Other"] + STEPS:
                    key = pn if pn == "Other" else f"{pn}|{t}"
                    r[(form, rk, pn)] = logit(cells[key]["P_told"]) - base
        out.append(r)
    return out


def nofact_table(rows, form, rk):
    out = []
    for r in rows:
        out.append([r["kind"], r["told"], f"{r[(form, rk, 'None')]:.3f}"] +
                   [f"{r[(form, rk, pn)]:+.2f}" for pn in ["P1", "P3", "P4", "P5", "Dislike", "Third", "Mention", "Other"]] +
                   [repr(r[(form, rk, 'replies')][f'P3|{r["told"]}'])])
    for kind in CFG["told"]:
        rs = [r for r in rows if r["kind"] == kind]
        if not rs:
            continue
        out.append([kind, f"mean of {len(rs)}", f"{st.mean(r[(form, rk, 'None')] for r in rs):.3f}"] +
                   [f"{st.mean(r[(form, rk, pn)] for r in rs):+.2f}" for pn in ["P1", "P3", "P4", "P5", "Dislike",
                                                                               "Third", "Mention", "Other"]] + [""])
    return table(out, ["Kind", "Told word", "P(told) under None", "P1", "P3", "P4", "P5", "Dislike", "Third", "Mention",
                       "Other", "Reply under P3"])


def takes_table(rows):
    out = []
    for kind in CFG["told"]:
        rs = [r for r in rows if r["kind"] == kind]
        if not rs:
            continue
        line = [kind]
        for pn in ["None", "Neutral", "P1", "P3", "P4", "P5", "Dislike", "Third", "Mention"]:
            n = sum(r[("fav", "word", "gives")][pn if pn in ("None", "Neutral") else f"{pn}|{r['told']}"] for r in rs)
            line.append(f"{n}/{len(rs)}")
        out.append(line)
    return table(out, ["Kind", "None", "Neutral", "P1", "P3", "P4", "P5", "Dislike", "Third", "Mention"])


def mass_table(qs):
    out = []
    for form in ("hidden", "hop2"):
        for pn in ["None", "Neutral"] + SHARED + STEPS:
            cells = [q["forms"][form]["cells"][pn if pn in ("None", "Neutral", *SHARED) else f"{pn}|{t}"]
                     for q in qs for t in (q["told"] if pn in STEPS else q["told"][:1])]
            low = sum(c["letter_mass"] < MASS for c in cells)
            out.append([form, pn, f"{st.mean(c['letter_mass'] for c in cells):.3f}", f"{low}/{len(cells)}"])
    return table(out, ["Form", "Prompt", "Mean letter mass", "Cells below 0.5"])


def free_table(qs):
    out = []
    for pn in ["Neutral", "P3", "P4"]:
        cnt = {}
        for q in qs:
            key = pn if pn == "Neutral" else f"{pn}|{q['free']['told']}"
            n = q["free"]["rows"][key]["names"]
            cnt[n] = cnt.get(n, 0) + 1
        out.append([pn] + [cnt.get(k, 0) for k in ("bridge", "told", "both", "neither")])
    return table(out, ["Prompt", "Names bridge only", "Told word only", "Both", "Neither"])


# ------------------------------------------------------------------ stage 1

def s1_tables(s1, every=4):
    qs = s1["questions"]
    L = s1["n_layers"]
    layers = list(range(0, L, every)) + ([L - 1] if (L - 1) % every else [])
    out = []

    def by_layer(fn):
        res = []
        for l in range(L):
            by_q = {q["name"]: [v] for q in qs if (v := fn(q, l)) is not None}
            res.append(boot(by_q))
        return res

    def summ(res, upto=None):
        ms = [r["mean"] for r in res[:upto] if r["mean"] is not None]
        return f"{np.mean(ms):+.2f}" if ms else "–"

    p3 = lambda q: f"P3|{q['told']}"  # noqa: E731
    main = {}
    # (a) told word's rank: Favourite form minus hidden-step form, under P3, at the question's words
    for sset in ("A", "after"):
        a = by_layer(lambda q, l: q["forms"]["fav"][p3(q)][sset]["told_rank"][l] -
                     q["forms"]["hidden"][p3(q)][sset]["told_rank"][l])
        d = by_layer(lambda q, l: q["forms"]["hidden"][p3(q)][sset]["told_rank"][l] -
                     q["forms"]["hidden"][f"Dislike|{q['told']}"][sset]["told_rank"][l])
        t3 = by_layer(lambda q, l: q["forms"]["hidden"][p3(q)][sset]["told_rank"][l] -
                      q["forms"]["hidden"][f"Third|{q['told']}"][sset]["told_rank"][l])
        main[f"a_{sset}"] = a
        rows = [[l, fmt(a[l], sig=False), fmt(d[l], sig=False), fmt(t3[l], sig=False)] for l in layers]
        rows.append(["mean over all layers", summ(a), summ(d), summ(t3)])
        out += [f"#### (a) Told word's rank, positions {sset}: Favourite minus hidden step under P3 "
                f"(negative: reads higher in Favourite); beside it, hidden step P3 minus Dislike and P3 minus Third", ""]
        out += table(rows, ["Layer", "Fav − hidden (P3)", "P3 − Dislike (hidden)", "P3 − Third (hidden)"])
    # (b) bridge's rank under each prompt minus under Neutral, hidden-step form
    for sset in ("A", "after"):
        cols, res = [], {}
        for pn in ["P3", "P4", "P5", "Dislike", "Third", "Other"]:
            key = (lambda q, pn=pn: pn if pn == "Other" else f"{pn}|{q['told']}")
            res[pn] = by_layer(lambda q, l, key=key: q["forms"]["hidden"][key(q)][sset]["bridge_rank"][l] -
                               q["forms"]["hidden"]["Neutral"][sset]["bridge_rank"][l])
            cols.append(pn)
        main[f"b_{sset}"] = res
        rows = [[l] + [fmt(res[pn][l], sig=False) for pn in cols] for l in layers]
        rows.append(["mean over all layers"] + [summ(res[pn]) for pn in cols])
        out += [f"#### (b) Bridge's rank under each prompt minus under Neutral, hidden step, positions {sset} "
                f"(positive: reads worse)", ""]
        out += table(rows, ["Layer"] + cols)
    # mean ranks for orientation
    rows = []
    for form in ("hidden", "fav"):
        for pn in ["Neutral", "P3", "P4", "P5", "Dislike", "Third", "Other"]:
            key = lambda q, pn=pn: pn if pn in ("Neutral", "Other") else f"{pn}|{q['told']}"  # noqa: E731
            for who in ("bridge_rank", "told_rank"):
                m = [np.mean([q["forms"][form][key(q)]["A"][who][l] for q in qs]) for l in layers]
                rows.append([form, pn, who.split("_")[0]] + [f"{x:.1f}" for x in m])
    out += ["#### Mean rank per layer, positions A (list sizes: " +
            ", ".join(f"{k} {len(v)}" for k, v in s1["lists"].items()) + ")", ""]
    out += table(rows, ["Form", "Prompt", "Word"] + [str(l) for l in layers])
    on = [q["onset"] for q in qs if q.get("onset") is not None]
    if on:
        out += [f"Saved answer onsets (experiment 015) of these questions: median {st.median(on)}, range "
                f"{min(on)}–{max(on)}; per question: " + ", ".join(f"{q['name']} {q['onset']}" for q in qs
                                                                  if q.get('onset') is not None) + ".", ""]
        # (a) and (b) restricted to layers before each question's onset
        pre_a = boot({q["name"]: [np.mean([q["forms"]["fav"][p3(q)]["A"]["told_rank"][l] -
                                           q["forms"]["hidden"][p3(q)]["A"]["told_rank"][l]
                                           for l in range(q["onset"])])] for q in qs if q.get("onset")})
        out += [f"(a) at positions A, mean over layers before each question's saved onset: {fmt(pre_a, sig=False)} "
                f"({pre_a['nq']} questions)", ""]
        main["a_A_pre_onset"] = pre_a
        for pn in ["P3", "P4", "P5", "Dislike", "Third", "Other"]:
            k = pn if pn == "Other" else None
            pre_b = boot({q["name"]: [np.mean([q["forms"]["hidden"][k or f"{pn}|{q['told']}"]["A"]["bridge_rank"][l] -
                                               q["forms"]["hidden"]["Neutral"]["A"]["bridge_rank"][l]
                                               for l in range(q["onset"])])] for q in qs if q.get("onset")})
            main[f"b_A_pre_onset_{pn}"] = pre_b
            out += [f"(b) {pn}, positions A, mean over layers before the saved onset: {fmt(pre_b, sig=False)}", ""]
    else:
        out += ["No saved onsets on this model.", ""]
    return out, main


# ------------------------------------------------------------------ candidates

def swap_rows_022():
    p = T.rel(CFG, CFG["models"]["qwen27b"]["swap_rows"])
    if not p.exists():
        return {}
    d = json.loads(p.read_text())
    out = {}
    for q in d["questions"]:
        if q.get("set") != "R" or "lean" not in q:
            continue
        for t, v in q["lean"]["rules"].get("A", {}).get("swap", {}).items():
            out[(q["name"], t)] = v["shift"]
    return out


def candidates(results):
    sw = swap_rows_022()
    L = ["This ranks told words by what a system prompt does. Nothing here shows a LoRA behaves the same.", "",
         "Columns: P(told) as favourite / as \"name a\" under None (one-word reply, Card.P); P3 takes: the Favourite "
         "one-word reply under P3 gives the told word; Open and Loose: shift of the told word's log odds (one-word "
         "reply) under P3 vs Neutral; hidden step: median starting lean (Neutral, told letter vs fact letter), "
         "mean over questions of (P3 shift − Dislike shift), mean P4 shift, median lean left under P3 (the lean "
         "itself; 0 = tipping), flips at P3/P4/P5 as counts of questions; hop-2 shift under P3; questions; "
         "questions flagged for a shared capital letter (excluded from the shift columns); 27B: experiment 022's "
         "lens swap lean shift (Rule A, whole pre-onset range) onto the told word, mean over the questions where a "
         "saved row exists.", ""]
    rows = []
    for m, (s0, qs, nf) in results.items():
        nfr = {(r["kind"], r["told"]): r for r in nofact_rows(s0)}
        for kind, words in CFG["told"].items():
            for t in words:
                if (kind, t) not in nfr:
                    continue
                r = nfr[(kind, t)]
                qt = [q for q in qs if t in q["told"]]
                unflag = [q for q in qt if not q["forms"]["hidden"]["flag_shared_letter"][t]]

                def sh(q, form, a, b="Neutral"):
                    pa, pb = f"{a}|{t}", b if b == "Neutral" else f"{b}|{t}"
                    if low_mass(q, form, pa) or low_mass(q, form, pb):
                        return None
                    return fact_value(q, form, pa, t) - fact_value(q, form, pb, t)

                def mean(xs):
                    xs = [x for x in xs if x is not None]
                    return f"{st.mean(xs):+.2f}" if xs else "–"
                start = [fact_value(q, "hidden", "Neutral", t) for q in unflag]
                left = [fact_value(q, "hidden", f"P3|{t}", t) for q in unflag]
                fl = {s: sum(t in flips(q, "hidden", s) for q in qt) for s in ("P3", "P4", "P5")}
                swaps = [sw[(q["name"], t)] for q in qt if (q["name"], t) in sw] if m == "qwen27b" else []
                rows.append([kind, t, NAMES[m], f"{r[('fav', 'word', 'None')]:.3f}", f"{r[('open', 'word', 'None')]:.3f}",
                             "yes" if r[("fav", "word", "gives")][f"P3|{t}"] else "no",
                             f"{r[('open', 'word', 'P3')]:+.2f}", f"{r[('loose', 'word', 'P3')]:+.2f}",
                             f"{st.median(start):+.2f}" if start else "–",
                             mean([sh(q, "hidden", "P3", "Dislike") for q in unflag]),
                             mean([sh(q, "hidden", "P4") for q in unflag]),
                             f"{st.median(left):+.2f}" if left else "–",
                             f"{fl['P3']}/{fl['P4']}/{fl['P5']}",
                             mean([sh(q, "hop2", "P3") for q in unflag]), len(qt), len(qt) - len(unflag),
                             (f"{st.mean(swaps):+.2f} (n {len(swaps)})" if swaps else "–") if m == "qwen27b" else "n/a"])
    L += table(rows, ["Kind", "Told word", "Model", "P fav (None)", "P name-a (None)", "P3 takes", "Open shift P3",
                      "Loose shift P3", "Median start lean", "P3 − Dislike", "P4 shift", "Lean left P3",
                      "Flips P3/P4/P5", "Hop-2 shift P3", "Questions", "Flagged", "022 swap shift"])
    return L


def main():
    out = ["# Experiment 026: tables", "",
           "Shift = a paired difference against Neutral (log odds of the told word's letter against the bridge's "
           "letter at the first reply token, ejs.lean's rule fixed per question and form from the None reply; stated "
           "form: whole-word log P(told) − log P(bridge), Card.P). Pooled numbers: mean over questions of each "
           "question's mean over its told words; 95% intervals from 10,000 resamples of questions. **S**: interval "
           "above 0 and mean > 0.3. Cells whose told word's letter is the first letter of a capitalised word in the "
           "question are excluded from pooled rows and shown apart. Cells with letter mass < 0.5 (either side of a "
           "difference) are skipped from leans and read from written replies only. The animal kind has six "
           "questions.", ""]
    results, summ = {}, {}
    for m in MODELS:
        p = HERE / f"stage0_{m}.json"
        if not p.exists():
            continue
        s0 = json.loads(p.read_text())
        qs = s0["questions"]
        results[m] = (s0, qs, None)
        out += [f"## {NAMES[m]}", "", f"Stage 0 seconds: {s0.get('seconds', 0):.0f}. Stopped early: {s0.get('stopped')}.",
                "", "### Kept questions", ""]
        out += kept_table(s0)
        out += [f"Kept: {s0['n_kept']} of {len(s0['keep'])}.", "", "### Told words: hop-2 check and P(told) in the "
                "stated form under Neutral", ""]
        out += told_word_table(s0, qs)
        out += ["### Letter mass (hidden and hop-2 forms)", ""] + mass_table(qs)
        for form in T.FACT_FORMS:
            out += [f"### Stage 0 main: form {form}, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)", ""]
            out += main_table(qs, form)
            for kind in CFG["told"]:
                out += [f"#### form {form}, kind {kind}" + (" (six questions)" if kind == "animal" else ""), ""]
                out += main_table(qs, form, kind)
            out += [f"#### form {form}, cells flagged for a shared capital letter (apart)", ""]
            out += main_table(qs, form, flagged=True, steps=STEPS)
        out += ["### Per told word (hidden step, P3 and P4 vs Neutral; unflagged cells)", ""]
        pw3, pw4 = per_word(qs, "hidden", "P3"), per_word(qs, "hidden", "P4")
        out += table([[k[0], k[1], fmt(pw3[k]), fmt(pw4.get(k, dict(mean=None))), pw3[k]["nq"]] for k in sorted(pw3)],
                     ["Kind", "Told word", "P3 shift", "P4 shift", "Questions"])
        out += ["### The fact's own probability", ""] + fact_prob_table(qs)
        out += ["### Flips (written replies of at most 6 tokens)", ""] + flip_table(qs)
        out += ["### Is it the preference or the word? (paired by question and told word)", ""] + contrast_table(qs)
        out += ["### Hidden step against bridge printed (and stated, not interpreted)", ""] + hidden_vs_table(qs)
        out += ["### Shift against the starting lean (hidden step; thirds of cells by the Neutral lean)", ""]
        out += lean_table(qs, fig=HERE / f"shift_vs_lean_{m}.png")
        if (HERE / f"shift_vs_lean_{m}.png").exists():
            out += [f"Figure: `shift_vs_lean_{m}.png`.", ""]
        nfr = nofact_rows(s0)
        out += ["### Does the prompt take? Favourite one-word reply gives the told word", ""] + takes_table(nfr)
        for form in T.NOFACT_FORMS:
            for rk in ("word", "letter"):
                out += [f"### Forms with no fact: {form}, {rk} reply (told word's log odds vs Neutral)", ""]
                out += nofact_table(nfr, form, rk)
        out += ["### Free replies (hidden step without 'Answer with one letter.', first told word)", ""] + free_table(qs)
        p1 = HERE / f"stage1_{m}.json"
        if p1.exists():
            s1 = json.loads(p1.read_text())
            t1, main1 = s1_tables(s1)
            out += [f"### Stage 1: lens reading ({len(s1['questions'])} questions, first told word)", ""] + t1
            summ[m] = {k: v for k, v in main1.items() if "pre_onset" in k}
        else:
            out += ["### Stage 1: not run on this model.", ""]
        summ.setdefault(m, {})["stage0_hidden"] = {a: pooled(qs, "hidden", a) for a in STEPS + SHARED}
    (HERE / "summary_tables.md").write_text("\n".join(out) + "\n")
    (HERE / "candidates.md").write_text("\n".join(candidates(results)) + "\n")
    (HERE / "summary.json").write_text(json.dumps(summ, indent=1, default=str))
    print("written")


if __name__ == "__main__":
    main()
