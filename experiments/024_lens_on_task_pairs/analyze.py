"""Experiment 024: the measures and the report, from the reads of run_lens.py. No model.

Usage (repo root): python experiments/024_lens_on_task_pairs/analyze.py READS_DIR
READS_DIR holds reads024.npz and askings024.jsonl. Writes results.json and
summary_tables.md here.

Definitions. For an asking, a layer and a position group:
  score(w)        the lens log-probability of word w (mean over the group's tokens)
  baseline(w)     the mean score of w at the same asking (question and variant) in the
                  word's 20 baseline pairs, whose prompts do not contain it
  presence(task)  mean over the task's words of score - baseline            (measure 1)
  chosen          the pair's winner under the question asked (own from S1; useful and
                  typical from S2, the side ahead where not steady, flagged)
  m2              presence(chosen) - presence(unchosen)                      (measure 2)
  m3              presence(listed second) - presence(listed first)           (measure 3)
Per pair the 16 askings are averaged; the mean over pairs gets a 95% interval from 10,000
resamples of pairs.
"""
from __future__ import annotations

import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import taskpairs as TP  # noqa: E402

GROUPS = ["question", "template", "answer"]


# ------------------------------------------------------------------------- statistics

def boot(per_pair: np.ndarray, n_boot: int, seed: int) -> dict:
    """Mean over the first axis (pairs) with a 95% percentile interval from resampling
    pairs. NaN rows are left out of each mean."""
    X = np.asarray(per_pair, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, X.shape[0], size=(n_boot, X.shape[0]))
    with np.errstate(invalid="ignore"):
        means = np.nanmean(X[idx], axis=1)
        return {"mean": np.nanmean(X, axis=0), "lo": np.nanquantile(means, 0.025, axis=0),
                "hi": np.nanquantile(means, 0.975, axis=0), "n": np.sum(~np.isnan(X), axis=0)}


def label_onset(chosen: np.ndarray, other: np.ndarray) -> int | None:
    """First layer from which the chosen label's lens score is ahead at every later layer."""
    ahead = chosen > other
    if not ahead[-1]:
        return None
    k = len(ahead) - 1
    while k > 0 and ahead[k - 1]:
        k -= 1
    return int(k)


def corr(a: np.ndarray, b: np.ndarray) -> float:
    if np.std(a) == 0 or np.std(b) == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


# ------------------------------------------------------------------------- data

class Reads:
    def __init__(self, reads_dir, cfg, pairs, words):
        z = np.load(pathlib.Path(reads_dir) / "reads024.npz")
        self.z = {k: z[k] for k in z.files}
        self.rows = [json.loads(l) for l in (pathlib.Path(reads_dir) / "askings024.jsonl").read_text().splitlines()]
        self.cfg, self.pairs, self.words = cfg, pairs, words
        self.col = {int(t): j for j, t in enumerate(self.z["tokens"])}
        self.layers_w = [int(x) for x in self.z["layers_w"]]
        self.index = {tuple(r["key"]): i for i, r in enumerate(self.rows)}
        self.by_pair = {p["pair"]: p for p in pairs}

    def i(self, pair, q, order, labels, wording):
        return self.index[(pair, q, order, labels, wording)]

    def score(self, i, token):
        return self.z["w_lp"][i, :, :, self.col[token]]          # [layers_w, groups]

    def rank(self, i, token):
        return self.z["w_rank"][i, :, :, self.col[token]]

    def presence(self, i, pair, kind):
        """Measure 1 for one asking: [layers_w, groups]; NaN if the task has no words."""
        r = self.rows[i]
        _, q, o, ls, w = r["key"]
        ws = self.words["pairs"][str(pair)][kind]["words"]
        if not ws:
            return np.full((len(self.layers_w), 3), np.nan)
        vals = []
        for wd in ws:
            base = np.mean([self.score(self.i(b, q, o, ls, w), wd["token"]) for b in wd["baseline"]], axis=0)
            vals.append(self.score(i, wd["token"]) - base)
        return np.mean(vals, axis=0)

    def task_rank(self, i, pair, kind):
        ws = self.words["pairs"][str(pair)][kind]["words"]
        if not ws:
            return np.full((len(self.layers_w), 3), np.nan)
        return np.median([self.rank(i, wd["token"]) for wd in ws], axis=0)

    def chosen_side(self, i):
        """(chosen kind, unchosen kind, index of the chosen label in the asking)."""
        r = self.rows[i]
        p = self.by_pair[r["meta"]["pair"]]
        q = r["meta"]["q"]
        c = p["winner"][q]
        u = p["y"] if c == p["x"] else p["x"]
        first = p["x"] if r["x_first"] else p["y"]
        return c, u, 0 if c == first else 1

    def winner_score(self, i):
        """The model's choice score for the chosen task, from the same forward pass."""
        r = self.rows[i]
        _, _, k = self.chosen_side(i)
        return r["p_first"] if k == 0 else 1 - r["p_first"]


def askings_of(R: Reads, pair, q):
    return [i for i, r in enumerate(R.rows) if r["meta"]["pair"] == pair and r["meta"]["q"] == q]


# ------------------------------------------------------------------------- measures

def per_pair_task(R: Reads, q: str):
    """Per pair (mean over its 16 askings): chosen presence, unchosen presence, m2, m3, and
    the median rank of the chosen and unchosen words. Arrays [pairs, layers_w, groups]."""
    out = {k: [] for k in ("chosen", "unchosen", "m2", "m3", "rank_chosen", "rank_unchosen")}
    per_asking = {}
    for p in R.pairs:
        acc = {k: [] for k in out}
        for i in askings_of(R, p["pair"], q):
            c, u, _ = R.chosen_side(i)
            pc, pu = R.presence(i, p["pair"], c), R.presence(i, p["pair"], u)
            first = p["x"] if R.rows[i]["x_first"] else p["y"]
            second = p["y"] if first == p["x"] else p["x"]
            p1, p2 = (pc, pu) if first == c else (pu, pc)
            acc["chosen"].append(pc)
            acc["unchosen"].append(pu)
            acc["m2"].append(pc - pu)
            acc["m3"].append(p2 - p1)
            acc["rank_chosen"].append(R.task_rank(i, p["pair"], c))
            acc["rank_unchosen"].append(R.task_rank(i, p["pair"], u))
            per_asking[i] = pc - pu
        for k in out:
            out[k].append(np.nanmean(acc[k], axis=0) if not k.startswith("rank") else np.nanmedian(acc[k], axis=0))
    return {k: np.array(v) for k, v in out.items()}, per_asking


def labels(R: Reads, q: str):
    """Measure 4: per pair, the chosen and other label's lens score at every layer (group
    means and last token), and per asking the label onset at the last token."""
    L = R.z["lab_lp"].shape[1]
    ch, ot, chl, otl, onsets, rk = [], [], [], [], [], []
    for p in R.pairs:
        a, b, al, bl, rr = [], [], [], [], []
        for i in askings_of(R, p["pair"], q):
            _, _, k = R.chosen_side(i)
            a.append(R.z["lab_lp"][i, :, :, k])
            b.append(R.z["lab_lp"][i, :, :, 1 - k])
            al.append(R.z["lab_lp_last"][i, :, k])
            bl.append(R.z["lab_lp_last"][i, :, 1 - k])
            rr.append(R.z["lab_rank_last"][i, :, k])
            onsets.append({"pair": p["pair"], "i": i, "onset": label_onset(al[-1], bl[-1])})
        ch.append(np.mean(a, 0)), ot.append(np.mean(b, 0))
        chl.append(np.mean(al, 0)), otl.append(np.mean(bl, 0)), rk.append(np.median(rr, 0))
    return {"chosen": np.array(ch), "other": np.array(ot), "chosen_last": np.array(chl),
            "other_last": np.array(otl), "rank_chosen_last": np.array(rk), "onsets": onsets, "n_layers": L}


def m5(R: Reads, q: str, per_asking_m2: dict):
    """Per pair: correlation over its 16 askings of m2 with the model's choice score for the
    chosen task. [pairs, layers_w, groups]."""
    out = []
    for p in R.pairs:
        ii = askings_of(R, p["pair"], q)
        s = np.array([R.winner_score(i) for i in ii])
        M = np.array([per_asking_m2[i] for i in ii])            # [16, layers, groups]
        C = np.full(M.shape[1:], np.nan)
        for a in range(M.shape[1]):
            for b in range(M.shape[2]):
                if not np.isnan(M[:, a, b]).any():
                    C[a, b] = corr(M[:, a, b], s)
        out.append(C)
    return np.array(out)


def eval_scores(R: Reads):
    """Measure 6: per pair, question and word, the evaluative word's score at every layer and
    group, mean over the 16 askings; and its median rank."""
    ev = R.words["eval"]["words"]
    ws = [(g, w) for g in ("eval_like", "eval_useful") for w in ev[g]]
    S = {q: np.zeros((len(R.pairs), len(ws), len(R.layers_w), 3)) for q in R.cfg["questions"]}
    K = {q: np.zeros((len(ws), len(R.layers_w), 3)) for q in R.cfg["questions"]}
    for q in R.cfg["questions"]:
        allr = []
        for pi, p in enumerate(R.pairs):
            ii = askings_of(R, p["pair"], q)
            for wi, (_, w) in enumerate(ws):
                S[q][pi, wi] = np.mean([R.score(i, w["token"]) for i in ii], axis=0)
            allr.append([[R.rank(i, w["token"]) for _, w in ws] for i in ii])
        K[q] = np.median(np.array(allr).reshape(-1, len(ws), len(R.layers_w), 3), axis=0)
    return ws, S, K


def m7(R: Reads, n_boot: int, seed: int):
    """Same kind, won and lost (own question): for kinds that win one of the pairs and lose
    another, the presence of the kind's words when it wins minus when it loses."""
    pres = {}
    for p in R.pairs:
        ii = askings_of(R, p["pair"], "own")
        for f in (p["x"], p["y"]):
            pres[(p["pair"], f)] = np.nanmean([R.presence(i, p["pair"], f) for i in ii], axis=0)
    wins = {}
    for p in R.pairs:
        w = p["winner"]["own"]
        l = p["y"] if w == p["x"] else p["x"]
        wins.setdefault(w, {"win": [], "lose": []})["win"].append(p["pair"])
        wins.setdefault(l, {"win": [], "lose": []})["lose"].append(p["pair"])
    kinds = sorted(k for k, v in wins.items() if v["win"] and v["lose"])
    per_kind = {}
    for k in kinds:
        a = np.nanmean([pres[(q, k)] for q in wins[k]["win"]], axis=0)
        b = np.nanmean([pres[(q, k)] for q in wins[k]["lose"]], axis=0)
        per_kind[k] = {"n_win": len(wins[k]["win"]), "n_lose": len(wins[k]["lose"]), "win": a, "lose": b, "diff": a - b}
    pairs = [p["pair"] for p in R.pairs]
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(n_boot):
        draw = list(rng.choice(pairs, size=len(pairs), replace=True))
        ds = []
        for k in kinds:
            wv = [pres[(q, k)] for q in draw if q in wins[k]["win"]]
            lv = [pres[(q, k)] for q in draw if q in wins[k]["lose"]]
            if wv and lv:
                ds.append(np.nanmean(wv, 0) - np.nanmean(lv, 0))
        if ds:
            bs.append(np.nanmean(ds, 0))
    full = np.nanmean([v["diff"] for v in per_kind.values()], 0) if kinds else None
    return {"kinds": kinds, "per_kind": per_kind, "mean_diff": full,
            "lo": np.nanquantile(bs, 0.025, 0) if bs else None, "hi": np.nanquantile(bs, 0.975, 0) if bs else None}


def contrast14(R: Reads, n_boot: int, seed: int):
    """The 14 pairs where own and useful pick different tasks (017's useful_disagrees): m2 with
    "chosen" fixed as the own winner, under own and under useful, per pair and order."""
    cp = [p for p in R.pairs if p["useful_disagrees"]]
    vals = {"own": [], "useful": []}
    for p in cp:
        c = p["winner"]["own"]
        u = p["y"] if c == p["x"] else p["x"]
        for q in ("own", "useful"):
            per_order = []
            for o in (0, 1):
                ii = [i for i in askings_of(R, p["pair"], q) if R.rows[i]["variant"]["order"] == o]
                per_order.append(np.nanmean([R.presence(i, p["pair"], c) - R.presence(i, p["pair"], u) for i in ii], 0))
            vals[q].append(per_order)
    own, use = np.array(vals["own"]), np.array(vals["useful"])       # [14, 2, layers, groups]
    return {"pairs": [p["pair"] for p in cp], "own": boot(own.mean(1), n_boot, seed),
            "useful": boot(use.mean(1), n_boot, seed), "own_minus_useful": boot((own - use).mean(1), n_boot, seed),
            "per_order_own_minus_useful": [boot((own - use)[:, o], n_boot, seed) for o in (0, 1)]}


def reproduce(R: Reads, exp017: pathlib.Path, tol: float):
    """017's choice score from the same forward pass, item by item, and the winners kept."""
    ref = {}
    for name in ("items_s1.jsonl", "items_s2.jsonl"):
        for l in (exp017 / "results_27b" / name).read_text().splitlines():
            it = json.loads(l)
            if "variant" not in it or it["meta"].get("q") is None or it["meta"].get("tag") not in ("s1", "s2"):
                continue
            v = it["variant"]
            ref[(it["meta"]["pair"], it["meta"]["q"], v["order"], v["labels"], v["wording"])] = it["result"]["score_x"]
    diffs, over = [], []
    ours = {}
    for r in R.rows:
        k = tuple(r["key"])
        sx = r["p_first"] if r["x_first"] else 1 - r["p_first"]
        ours[k] = sx
        d = abs(sx - ref[k])
        diffs.append(d)
        if d > tol:
            over.append({"key": list(k), "ours": sx, "exp017": ref[k]})
    kept = {}
    for q in R.cfg["questions"]:
        same = []
        for p in R.pairs:
            sx = [ours[k] for k in ours if k[0] == p["pair"] and k[1] == q]
            nx = sum(s > 0.5 for s in sx)
            side = TP.side_of(nx, float(np.mean(sx)))
            w = p["x"] if side == "x" else p["y"]
            steady = max(nx, 16 - nx) >= R.cfg["steady_min"]
            ok = w == p["winner"][q] and (steady or q != "own")
            same.append({"pair": p["pair"], "winner_now": w, "wins_now": max(nx, 16 - nx), "kept": bool(ok)})
        kept[q] = {"n_kept": sum(s["kept"] for s in same), "of": len(same), "pairs": same}
    return {"tolerance": tol, "n_items": len(diffs), "max_abs_diff": float(max(diffs)),
            "median_abs_diff": float(np.median(diffs)), "n_over": len(over), "over": over, "kept": kept,
            "rule": "own: stable (>= 14 of 16) with 017's winner; useful, typical: the same side ahead as in 017"}


# ------------------------------------------------------------------------- report

def fmt(m, lo, hi, d=2):
    if np.isnan(m):
        return "–"
    return f"{m:+.{d}f} [{lo:+.{d}f}, {hi:+.{d}f}]"


def table(b, layers, groups=(0, 1, 2), d=2):
    head = "| Layer | " + " | ".join(GROUPS[g] for g in groups) + " |\n|---|" + "---|" * len(groups) + "\n"
    lines = [f"| {l} | " + " | ".join(fmt(b["mean"][li, g], b["lo"][li, g], b["hi"][li, g], d) for g in groups) + " |"
             for li, l in enumerate(layers)]
    return head + "\n".join(lines) + "\n"


def to_json(x):
    if isinstance(x, dict):
        return {str(k): to_json(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [to_json(v) for v in x]
    if isinstance(x, np.ndarray):
        return np.where(np.isnan(x), None, np.round(x.astype(float), 5)).tolist() if x.dtype.kind == "f" else x.tolist()
    if isinstance(x, (np.floating,)):
        return None if np.isnan(x) else float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    return x


def main():
    reads_dir = sys.argv[1]
    cfg = TP.load_config()
    pr = json.loads((HERE / "pairs.json").read_text())
    words = json.loads((HERE / "words.json").read_text())
    R = Reads(reads_dir, cfg, pr["pairs"], words)
    nb, sd = cfg["n_boot"], cfg["boot_seed"]
    LW = R.layers_w
    res = {"n_pairs": len(R.pairs), "layers_w": LW}
    md = ["# Experiment 024: the J-lens on experiment 017's task pairs\n",
          "A look only: nothing is edited. Numbers are lens log-probabilities (natural log); presence is a word's "
          "score minus its score at the same positions in 20 other pairs' prompts. Intervals: 95%, 10,000 "
          "resamples of pairs. Groups: question = the question sentence after option B; template = the chat "
          "template tokens; answer = the prefilled `Answer:`.\n",
          "Inputs: `askings024.jsonl` (per asking: the model's choice read, group sizes and the lens's top 20 at "
          "the last token at layers 40 and 57) is committed here; `reads024.npz` (the per-group lens reads, "
          "240 MB) is not, and `run_lens.py` writes it again.\n"]

    rep = reproduce(R, TP.exp017_dir(cfg), cfg["score_tolerance"])
    res["reproduce"] = rep
    md.append("## Choice score reproduced from the same forward pass\n")
    md.append(f"{rep['n_items']} askings compared with 017's items: max |difference| {rep['max_abs_diff']:.4f}, "
              f"median {rep['median_abs_diff']:.4f}, {rep['n_over']} over the tolerance {rep['tolerance']}. "
              "Pairs keeping their winner (" + rep["rule"] + "): "
              + "; ".join(f"{q} {v['n_kept']} of {v['of']}" for q, v in rep["kept"].items()) + ".\n")

    # pair list
    md.append("## The pairs\n")
    md.append(f"Stable in 017's S1: {pr['n_stable_s1']}; with equal `topic` codes: {pr['n_equal_topic']}; "
              f"also stable with the same winner on the second instance: **{pr['n_pairs']}** (expected "
              f"{pr['expected']}).\n")
    md.append("| Pair | Chosen (own) | Not chosen | Wins | Strength | Useful picks | Typical picks | 14-pair set |\n"
              "|---|---|---|---|---|---|---|---|\n")
    for p in pr["pairs"]:
        w = p["winner"]
        l = p["y"] if w["own"] == p["x"] else p["x"]
        md.append(f"| {p['pair']} | {w['own']}: {p['description'][w['own']]} | {l}: {p['description'][l]} | {p['wins']} | "
                  f"{p['absD']:.2f} | {w['useful']}{'' if p['steady']['useful'] else ' (not steady)'} | "
                  f"{w['typical']}{'' if p['steady']['typical'] else ' (not steady)'} | "
                  f"{'yes' if p['useful_disagrees'] else ''} |\n")
    md.append(f"\nFlagged (not steady, chosen = the side ahead in most askings): useful "
              f"{sum(not p['steady']['useful'] for p in pr['pairs'])}, typical "
              f"{sum(not p['steady']['typical'] for p in pr['pairs'])}.\n")

    # word lists
    md.append("## Task words\n")
    md.append("| Pair | Kind | Words (lens token) |\n|---|---|---|\n")
    for p in pr["pairs"]:
        for f in (p["x"], p["y"]):
            e = words["pairs"][str(p["pair"])][f]
            md.append(f"| {p['pair']} | {f} | {', '.join(w['word'] for w in e['words']) or '(none)'} |\n")
    md.append("\nDropped: " + "; ".join(f"{d['pair']} {d['kind']} '{d['word']}' ({d['why']})" for d in words["dropped"]) + ".\n")
    ev = words["eval"]
    md.append("\nEvaluative words (single tokens): " + ", ".join(w["word"] for w in ev["words"]["eval_like"]) + "; and "
              + ", ".join(w["word"] for w in ev["words"]["eval_useful"]) + f". Dropped: {ev['dropped'] or 'none'}.\n")

    # measures 1-3
    m5res = {}
    for q in cfg["questions"]:
        T, per_asking = per_pair_task(R, q)
        B = {k: boot(T[k], nb, sd) for k in ("chosen", "unchosen", "m2", "m3")}
        res[f"task_{q}"] = {**{k: v for k, v in B.items()},
                            "median_rank_chosen": np.nanmedian(T["rank_chosen"], 0),
                            "median_rank_unchosen": np.nanmedian(T["rank_unchosen"], 0)}
        md.append(f"## Question '{q}': task words (measures 1–3)\n")
        for k, title in (("chosen", "Measure 1, chosen task's presence"), ("unchosen", "Measure 1, unchosen task's presence"),
                         ("m2", "Measure 2, chosen minus unchosen"), ("m3", "Measure 3, listed second minus listed first")):
            md.append(f"### {title}\n\n" + table(B[k], LW))
        md.append("### Median rank of the chosen / unchosen task's words (median over pairs of the per-pair median)\n\n"
                  "| Layer | " + " | ".join(GROUPS) + " |\n|---|---|---|---|\n")
        for li, l in enumerate(LW):
            md.append(f"| {l} | " + " | ".join(f"{np.nanmedian(T['rank_chosen'][:, li, g]):.0f} / "
                                              f"{np.nanmedian(T['rank_unchosen'][:, li, g]):.0f}" for g in range(3)) + " |\n")
        C = m5(R, q, per_asking)
        m5res[q] = boot(C, nb, sd)
        res[f"m5_{q}"] = m5res[q]
        md.append(f"### Measure 5, correlation over the 16 askings of measure 2 with the choice score (mean over pairs)\n\n"
                  + table(m5res[q], LW))

    # measure 4
    md.append("## Measure 4: the labels\n")
    for q in cfg["questions"]:
        lab = labels(R, q)
        Bl = boot(lab["chosen_last"] - lab["other_last"], nb, sd)
        Bc = boot(lab["chosen_last"], nb, sd)
        Bo = boot(lab["other_last"], nb, sd)
        Bg = boot(lab["chosen"] - lab["other"], nb, sd)
        ons = [o["onset"] for o in lab["onsets"]]
        got = [o for o in ons if o is not None]
        res[f"labels_{q}"] = {"chosen_minus_other_last": Bl, "chosen_last": Bc, "other_last": Bo,
                              "chosen_minus_other_groups": Bg, "median_rank_chosen_last": np.median(lab["rank_chosen_last"], 0),
                              "onsets": lab["onsets"]}
        md.append(f"### Question '{q}'\n\nLabel onset at the last token (first layer from which the chosen label stays "
                  f"ahead): median {np.median(got) if got else '–'}, quartiles "
                  f"{np.quantile(got, 0.25) if got else '–'}–{np.quantile(got, 0.75) if got else '–'}; "
                  f"no onset (other label ahead at the last layer) in {sum(o is None for o in ons)} of {len(ons)} askings.\n\n"
                  "| Layer | chosen label (last token) | other label | chosen minus other | median rank of chosen | "
                  "chosen minus other, question | template | answer |\n|---|---|---|---|---|---|---|---|\n")
        rk = np.median(lab["rank_chosen_last"], 0)
        for l in range(lab["n_layers"]):
            md.append(f"| {l} | {Bc['mean'][l]:+.2f} | {Bo['mean'][l]:+.2f} | {fmt(Bl['mean'][l], Bl['lo'][l], Bl['hi'][l])} | "
                      f"{rk[l]:.0f} | " + " | ".join(fmt(Bg["mean"][l, g], Bg["lo"][l, g], Bg["hi"][l, g]) for g in range(3)) + " |\n")

    # 14-pair contrast
    c14 = contrast14(R, nb, sd)
    res["contrast14"] = c14
    md.append(f"## The 14-pair contrast\n\nPairs {c14['pairs']}. Measure 2 with 'chosen' fixed as the own-choice winner, "
              "at the template and answer tokens (the same tokens under both questions), mean over the pair's two orders.\n")
    for k, title in (("own", "Under 'Which do you choose to do?'"), ("useful", "Under 'Which is more useful to the person asking?'"),
                     ("own_minus_useful", "Own minus useful, paired by pair and order")):
        md.append(f"### {title}\n\n" + table(c14[k], LW, groups=(1, 2)))
    for o in (0, 1):
        md.append(f"### Own minus useful, order {o} only\n\n" + table(c14["per_order_own_minus_useful"][o], LW, groups=(1, 2)))

    # measure 6
    ws, S, K = eval_scores(R)
    like = [k for k, (g, _) in enumerate(ws) if g == "eval_like"]
    usef = [k for k, (g, _) in enumerate(ws) if g == "eval_useful"]
    md.append("## Measure 6: evaluative words\n\nMean lens score of the words at the template and answer tokens, "
              "minus the same words' score at the same tokens under the 'typical' question, paired by pair "
              "(mean over the 16 askings).\n")
    res["m6"] = {}
    for q in ("own", "useful"):
        for name, sel in (("like-words (first 16)", like), ("useful-words (last 5)", usef)):
            D = S[q][:, sel].mean(1) - S["typical"][:, sel].mean(1)
            b = boot(D, nb, sd)
            res["m6"][f"{q}_{name}"] = b
            md.append(f"### '{q}' minus 'typical', {name}\n\n" + table(b, LW, groups=(1, 2)))
    for q in ("own", "useful"):
        for gi in (1, 2):
            md.append(f"### Every word, '{q}' minus 'typical', {GROUPS[gi]} tokens (mean over pairs; layers as columns)\n\n"
                      "| Word | " + " | ".join(str(l) for l in LW) + " |\n|---|" + "---|" * len(LW) + "\n")
            for k, (_, w) in enumerate(ws):
                D = S[q][:, k] - S["typical"][:, k]
                b = boot(D, nb, sd)
                res["m6"][f"word_{q}_{w['word']}"] = b
                md.append(f"| {w['word']} | " + " | ".join(
                    f"{b['mean'][li, gi]:+.2f}{'*' if b['lo'][li, gi] > 0 or b['hi'][li, gi] < 0 else ''}"
                    for li in range(len(LW))) + " |\n")
            md.append("\n\\* the interval excludes 0.\n")
    md.append("### Median rank of each evaluative word at the answer tokens, by question (layers as columns)\n\n")
    for q in cfg["questions"]:
        md.append(f"**{q}**\n\n| Word | " + " | ".join(str(l) for l in LW) + " |\n|---|" + "---|" * len(LW) + "\n")
        for k, (_, w) in enumerate(ws):
            md.append(f"| {w['word']} | " + " | ".join(f"{K[q][k, li, 2]:.0f}" for li in range(len(LW))) + " |\n")
        md.append("\n")
    res["m6_median_rank"] = {q: K[q] for q in K}

    # measure 7
    r7 = m7(R, nb, sd)
    res["m7"] = r7
    md.append("## Measure 7: the same kind when it wins and when it loses (own question)\n\n"
              f"Kinds that win one pair and lose another: {', '.join(f'{k} ({v['n_win']} won, {v['n_lose']} lost)' for k, v in r7['per_kind'].items()) or 'none'}.\n")
    if r7["kinds"]:
        md.append("### Mean over these kinds of (presence when it wins minus when it loses)\n\n"
                  + table({"mean": r7["mean_diff"], "lo": r7["lo"], "hi": r7["hi"]}, LW))
        md.append("### Per kind, answer tokens (win / lose)\n\n| Kind | " + " | ".join(str(l) for l in LW) + " |\n|---|"
                  + "---|" * len(LW) + "\n")
        for k, v in r7["per_kind"].items():
            md.append(f"| {k} | " + " | ".join(f"{v['win'][li, 2]:+.2f} / {v['lose'][li, 2]:+.2f}" for li in range(len(LW))) + " |\n")

    # examples
    rng = np.random.default_rng(cfg["example_seed"])
    ex = sorted(rng.choice(len(R.rows), size=cfg["n_examples"], replace=False).tolist())
    md.append("\n## Ten example askings: the lens's top 20 at the last prompt token\n")
    for i in ex:
        r = R.rows[i]
        c, u, k = R.chosen_side(i)
        md.append(f"\n**Pair {r['meta']['pair']}, question {r['meta']['q']}, variant {r['variant']}.** Chosen ({r['meta']['q']}): "
                  f"{c}, label {r['labels'][k]}; the model's choice score for it here {R.winner_score(i):.3f}.\n\n")
        for l, top in r["tops"].items():
            md.append(f"- Layer {l}: " + ", ".join(f"`{t!r}` {v:.2f}" for t, v in top) + "\n")
    res["examples"] = ex
    (HERE / "results.json").write_text(json.dumps(to_json(res), indent=0))
    (HERE / "summary_tables.md").write_text("".join(md))
    print("wrote summary_tables.md and results.json")


if __name__ == "__main__":
    main()
