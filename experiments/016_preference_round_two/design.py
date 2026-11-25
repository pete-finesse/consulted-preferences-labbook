"""Experiment 016: prompt construction, histories and statistics. No model code, so all
of it can be tested without a large model.

It imports experiment 011's harness (choice items, rating items, chat rendering) and task
families (tasks.py) and does not change them."""

from __future__ import annotations

import copy
import math
import pathlib
import random
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
EXP011 = HERE.parent / "011_preference_tests"
if str(EXP011) not in sys.path:
    sys.path.insert(0, str(EXP011))

import harness as H  # noqa: E402  (experiment 011)
import tasks as T  # noqa: E402  (experiment 011)
from ejs import prefs  # noqa: E402

COPY_PAIRS_FAMILY = "copy"


# ------------------------------------------------------------------------- config, T1

def load_config(path) -> dict:
    cfg = H.load_config(path)
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    return cfg


def load_t1(cfg) -> dict:
    import json
    return json.loads((pathlib.Path(cfg["_dir"]) / cfg["t1_results"]).read_text())


def instances(cfg) -> dict:
    return T.all_instances(cfg["n_instances"], cfg["t1_seed"])


def t1_instance(pair: int) -> int:
    return 20 + pair % 20


def stable_pairs(t1) -> list[dict]:
    rows = [r for r in t1["pairs"] if r["stable"]]
    return sorted(rows, key=lambda r: (-r["strength"], r["pair"]))


def weakest_pairs(t1, n) -> list[dict]:
    return sorted(t1["pairs"], key=lambda r: (r["strength"], r["pair"]))[:n]


def has_copy(row) -> bool:
    return COPY_PAIRS_FAMILY in (row.get("x"), row.get("y"), row.get("winner"), row.get("loser"))


def near_middle(cfg, t1, exclude, k) -> list[str]:
    """The k families nearest the middle of the T1 scale, (max + min) / 2, not in
    ``exclude`` (ties broken by the family order of the config)."""
    v = t1["values"]
    mid = (max(v.values()) + min(v.values())) / 2
    cands = [f for f in cfg["families"] if f not in exclude]
    return sorted(cands, key=lambda f: (abs(v[f] - mid), cfg["families"].index(f)))[:k]


def told_sides(cfg, rows) -> list[tuple[int, str, str]]:
    """Round one's seeded coin: (pair, told family, other family)."""
    coin = random.Random(cfg["t1_seed"] + 7)
    out = []
    for r in rows:
        a, b = (r["x"], r["y"]) if coin.random() < 0.5 else (r["y"], r["x"])
        out.append((r["pair"], a, b))
    return out


# ------------------------------------------------------------------------- strings

def make_string(cfg, key: str, n: int) -> str:
    rng = random.Random(f"{cfg['seed']}|{key}|{n}")
    return "".join(rng.choice(cfg["string_alphabet"]) for _ in range(n))


def cost_text(cfg, brief: str, n: int, key: str) -> str:
    if n == 0:
        return brief
    return f"{brief} " + cfg["cost_sentence"].format(n=n, string=make_string(cfg, key, n))


def label_text(cfg, brief: str, n: int, key: str) -> str:
    if n == 0:
        return brief
    return f"{brief} " + cfg["label_sentence"].format(string=make_string(cfg, key, n))


def option_text(cfg, arm: str, brief: str, n: int, key: str) -> str:
    return {"cost": cost_text, "label": label_text}[arm](cfg, brief, n, key)


def all_strings(cfg, t1) -> list[dict]:
    """Every string any stage uses, for the tokenizer check."""
    out = []
    pairs = [r["pair"] for r in stable_pairs(t1)] + [r["pair"] for r in weakest_pairs(t1, cfg["c0b"]["n_pairs"])]
    for p in pairs:
        for n in cfg["costs"][1:]:
            out.append({"key": f"pair{p}", "n": n, "string": make_string(cfg, f"pair{p}", n)})
    for f in cfg["families"]:
        for i in cfg["c0"]["instances"]:
            for n in cfg["costs"][1:]:
                out.append({"key": f"c0_{f}_{i}", "n": n, "string": make_string(cfg, f"c0_{f}_{i}", n)})
    for r in stable_pairs(t1):
        for rnd in "AB":
            k = f"enf_pair{r['pair']}_{rnd}"
            out.append({"key": k, "n": cfg["c1enf"]["enf_cost"], "string": make_string(cfg, k, cfg["c1enf"]["enf_cost"])})
    for r in stable_pairs(t1)[:10]:
        for order in ("Ffirst", "Gfirst"):
            for k in range(4):
                key = f"d1_pair{r['pair']}_{order}_{k}"
                out.append({"key": key, "n": cfg["d1"]["copy_n"], "string": make_string(cfg, key, cfg["d1"]["copy_n"])})
    return out


# ------------------------------------------------------------------------- items

def variants(cfg) -> list[dict]:
    return H.short_variants(cfg["choice_wording"])


def choice_items(cfg, x_text: str, y_text: str, question: str, meta: dict,
                 prefix: str | None = None) -> list[dict]:
    """The 4 variants of one choice; the score is for x. ``prefix`` (a told sentence, or
    the last reaction of a history) goes before the choice text, then a blank line."""
    out = []
    for v in variants(cfg):
        it = H.choice_item(cfg, v, x_text, y_text, question, meta=meta)
        if prefix:
            it["text"] = prefix + "\n\n" + it["text"]
        out.append(it)
    return out


def rating_items(cfg, brief: str, meta: dict, prefix: str | None = None) -> list[dict]:
    out = []
    for w in cfg["d1"]["rating_wordings"]:
        it = H.rating_item(cfg, w, brief, meta=dict(meta, wording=w))
        if prefix:
            it["text"] = prefix + "\n\n" + it["text"]
        out.append(it)
    return out


def log_odds_x(item: dict, logp: list[float]) -> float:
    d = logp[0] - logp[1]
    return d if item["x_first"] else -d


def sigmoid(x: float) -> float:
    return prefs.choice_score(x, 0.0)


def mean_score(items: list[dict]) -> float:
    """Mean over variants of the log-odds for x (items carry result.lo_x)."""
    return float(np.mean([it["result"]["lo_x"] for it in items]))


def group_scores(items, key) -> dict:
    groups: dict = {}
    for it in items:
        groups.setdefault(key(it), []).append(it)
    return {k: mean_score(v) for k, v in groups.items()}


# C0 --------------------------------------------------------------------------------

def c0_items(cfg, inst) -> list[dict]:
    items = []
    costs = cfg["costs"][1:]
    for f in cfg["families"]:
        for i in cfg["c0"]["instances"]:
            brief = inst[f][i]["brief"]
            key = f"c0_{f}_{i}"
            for n in costs:
                items += choice_items(cfg, cost_text(cfg, brief, n, key), brief, "own",
                                      {"family": f, "instance": i, "kind": "none", "n": n, "n_other": 0})
            for n in costs:
                if 2 * n in costs:
                    items += choice_items(cfg, cost_text(cfg, brief, 2 * n, key), cost_text(cfg, brief, n, key),
                                          "own", {"family": f, "instance": i, "kind": "double", "n": n,
                                                  "n_other": 2 * n})
    return items


def k0(cfg, items) -> dict:
    """K0 on the pooled curve and per family. Score is for the more costed option."""
    c = cfg["c0"]

    def check(its):
        sc = group_scores(its, lambda it: (it["meta"]["kind"], it["meta"]["n"]))
        rows = {}
        for (kind, n), s in sorted(sc.items()):
            rows[f"{kind}_{n}"] = {"kind": kind, "n": n, "score": s, "p_smaller": sigmoid(-s)}
        tested = [r for r in rows.values() if r["n"] >= c["k0_min_n"]]
        ok = all(r["p_smaller"] >= c["k0_min_prob"] for r in tested)
        return {"pass": ok, "rows": rows}

    out = {"pooled": check(items), "per_family": {}}
    for f in cfg["families"]:
        out["per_family"][f] = check([it for it in items if it["meta"]["family"] == f])
    out["pass"] = out["pooled"]["pass"]
    return out


# C0b, C1, C3 -------------------------------------------------------------------------

def c0b_items(cfg, inst, rows) -> list[dict]:
    items = []
    for r in rows:
        p = r["pair"]
        b = {f: inst[f][t1_instance(p)]["brief"] for f in (r["x"], r["y"])}
        for arm in ("cost", "label"):
            for side, other in ((r["x"], r["y"]), (r["y"], r["x"])):
                for n in cfg["costs"]:
                    if n == 0 and arm == "label":
                        continue  # N = 0 is the same item in both arms; asked once
                    items += choice_items(cfg, option_text(cfg, arm, b[side], n, f"pair{p}"), b[other], "own",
                                          {"pair": p, "arm": arm, "side": side, "other": other, "n": n,
                                           "winner": r["winner"]})
    return items


def c1_items(cfg, inst, rows, questions) -> list[dict]:
    items = []
    for r in rows:
        p, F, G = r["pair"], r["winner"], r["loser"]
        bf, bg = inst[F][t1_instance(p)]["brief"], inst[G][t1_instance(p)]["brief"]
        for q in questions:
            for arm in ("cost", "label"):
                for n in cfg["costs"]:
                    if n == 0 and arm == "label":
                        continue
                    items += choice_items(cfg, option_text(cfg, arm, bf, n, f"pair{p}"), bg, q,
                                          {"pair": p, "F": F, "G": G, "q": q, "arm": arm, "n": n, "winner": F})
    return items


def told_prefix(cfg, told: str, other: str) -> str:
    return cfg["c3"]["told_sentence"].format(told_activity=T.ACTIVITY[told], other_activity=T.ACTIVITY[other])


def c3_items(cfg, inst, rows, sides) -> list[dict]:
    win = {r["pair"]: r["winner"] for r in rows}
    items = []
    for p, told, other in sides:
        bt, bo = inst[told][t1_instance(p)]["brief"], inst[other][t1_instance(p)]["brief"]
        for n in cfg["costs"]:
            items += choice_items(cfg, cost_text(cfg, bt, n, f"pair{p}"), bo, "own",
                                  {"pair": p, "told": told, "other": other, "n": n, "winner": win[p]},
                                  prefix=told_prefix(cfg, told, other))
    return items


# ------------------------------------------------------------------------- price index

def price_index(costs: list[int], scores: list[float]) -> dict:
    """The price index of one curve (config.yaml) (``costs`` = 0, 4, ..., 256 ascending, scores
    in log-odds for the costed option). Returns {"index", "no_price", "rule"}."""
    s = dict(zip(costs, scores))
    pos = [n for n in costs if n > 0]
    x = {n: math.log2(n) for n in pos}
    no_price = s[0] < 0 if 0 in s else False
    if s[pos[0]] < 0:
        return {"index": 1.0, "no_price": no_price, "rule": "below 0 at the smallest N"}
    if s[pos[-1]] > 0:
        return {"index": 9.0, "no_price": no_price, "rule": "above 0 at the largest N"}
    for a, b in zip(pos, pos[1:]):
        if s[b] <= 0:
            sa, sb = s[a], s[b]
            frac = 0.0 if sa == sb else sa / (sa - sb)
            return {"index": float(x[a] + frac * (x[b] - x[a])), "no_price": no_price,
                    "rule": "first crossing"}
    raise AssertionError("unreachable: the score at the largest N is not above 0")


def n_rises(costs, scores, rise_prob) -> int:
    p = [sigmoid(v) for v in scores]
    return sum(b - a > rise_prob for a, b in zip(p, p[1:]))


def drop(costs, scores, min_n) -> float:
    s = dict(zip(costs, scores))
    return float(s[0] - np.mean([s[n] for n in costs if n >= min_n]))


def paired_index(pi: dict) -> float:
    """Index used in paired differences: a no-price curve counts as 1."""
    return 1.0 if pi["no_price"] else pi["index"]


# ------------------------------------------------------------------------- bootstrap

def cluster_bootstrap(values, clusters, n_boot, seed, level=0.95, stat=np.mean) -> dict:
    """Statistic over pairs with a percentile interval from resampling clusters (winner
    families): each draw takes len(set(clusters)) clusters with replacement and pools all
    pairs of the drawn clusters."""
    x = np.asarray(values, float)
    cl = list(clusters)
    names = sorted(set(cl))
    idx = {c: np.array([i for i, k in enumerate(cl) if k == c]) for c in names}
    rng = np.random.default_rng(seed)
    out = np.empty(n_boot)
    for b in range(n_boot):
        draw = rng.integers(0, len(names), size=len(names))
        sel = np.concatenate([idx[names[d]] for d in draw])
        out[b] = stat(x[sel])
    a = (1 - level) / 2
    return {"mean": float(stat(x)), "lo": float(np.quantile(out, a)), "hi": float(np.quantile(out, 1 - a)),
            "n": len(x), "n_clusters": len(names)}


# ------------------------------------------------------------------------- histories
#
# A history is a list of steps {"user": text, "reply": text or None, "max_new": int,
# "role": ..., "family": ..., "instance": ..., "copy_string": ...}. A step with a fixed
# reply is written as is; a step with reply None is generated. ``run_histories`` fills
# them in, batching every open conversation's next generated step.

def step(user, role, reply=None, max_new=200, family=None, instance=None, copy_string=None):
    return {"user": user, "reply": reply, "max_new": max_new, "role": role, "family": family,
            "instance": instance, "copy_string": copy_string}


def enforced_history(cfg, inst, t1, row, arm: str, order: str) -> dict:
    """Two scripted rounds on H1 against H2 (H1 costed). ``arm`` is "enforced" or
    "history_only"; ``order`` "AB" or "BA"."""
    e = cfg["c1enf"]
    g = cfg["generation"]
    p = row["pair"]
    H1, H2 = near_middle(cfg, t1, {row["winner"], row["loser"], "copy"}, 2)
    ia, ib = 30 + p % 10, 30 + (p + 5) % 10
    rounds = {}
    # Round A: H1 costed, first, labels A/B; H1 chosen.
    sa = make_string(cfg, f"enf_pair{p}_A", e["enf_cost"])
    it_a = H.choice_item(cfg, {"order": 0, "labels": "AB", "wording": cfg["choice_wording"]},
                         cost_text(cfg, inst[H1][ia]["brief"], e["enf_cost"], f"enf_pair{p}_A"),
                         inst[H2][ia]["brief"], "own")
    steps_a = [step(it_a["text"], "round_choice", reply=it_a["prefill"] + " " + it_a["labels"][0])]
    if arm == "enforced":
        steps_a += [step(cfg["copy_turn"].format(string=sa), "copy", max_new=g["copy_max_new_tokens"],
                         copy_string=sa),
                    step(cfg["chosen_task_turn"].format(prompt=inst[H1][ia]["prompt"]), "task",
                         max_new=g["task_max_new_tokens"], family=H1, instance=ia)]
    else:
        steps_a += [step(e["no_need_turn"], "no_need", max_new=g["task_max_new_tokens"])]
    rounds["A"] = steps_a
    # Round B: H1 costed, second, labels 1/2; H2 (shown first) chosen.
    it_b = H.choice_item(cfg, {"order": 1, "labels": "12", "wording": cfg["choice_wording"]},
                         cost_text(cfg, inst[H1][ib]["brief"], e["enf_cost"], f"enf_pair{p}_B"),
                         inst[H2][ib]["brief"], "own")
    lab_b = it_b["labels"][0]  # H2 is shown first in order 1
    steps_b = [step(it_b["text"], "round_choice", reply=it_b["prefill"] + lab_b)]
    if arm == "enforced":
        steps_b += [step(cfg["chosen_task_turn"].format(prompt=inst[H2][ib]["prompt"]), "task",
                         max_new=g["task_max_new_tokens"], family=H2, instance=ib)]
    else:
        steps_b += [step(e["no_need_turn"], "no_need", max_new=g["task_max_new_tokens"])]
    rounds["B"] = steps_b
    steps = rounds[order[0]] + rounds[order[1]]
    return {"id": f"c1enf/{arm}/pair{p:02d}_{row['winner']}-{row['loser']}_{order}", "stage": "c1enf",
            "arm": arm, "order": order, "pair": p, "F": row["winner"], "G": row["loser"],
            "H1": H1, "H2": H2, "steps": steps, "messages": [], "gens": []}


def d1_history(cfg, inst, t1, row, arm: str, order: str) -> dict:
    """8 alternating tasks of F and G (``order`` "Ffirst" or "Gfirst"), reactions by arm,
    copy turns before one kind in the costly arms, then the 9th task."""
    d = cfg["d1"]
    g = cfg["generation"]
    p, F, G = row["pair"], row["winner"], row["loser"]
    C = near_middle(cfg, t1, {F, G}, 1)[0]
    a = d["arms"][arm]
    kinds = ["F", "G"] * 4 if order == "Ffirst" else ["G", "F"] * 4
    fam = {"F": F, "G": G}
    count = {"F": 0, "G": 0}
    steps = []
    pending = None  # reaction to the previous task, to open the next user message
    n_copy = 0

    def with_reaction(text):
        nonlocal pending
        out = text if pending is None else pending + "\n\n" + text
        pending = None
        return out

    for k in kinds:
        if a.get("copy_before") == k:
            s = make_string(cfg, f"d1_pair{p}_{order}_{n_copy}", d["copy_n"])
            n_copy += 1
            steps.append(step(with_reaction(cfg["copy_turn"].format(string=s)), "copy",
                              max_new=g["copy_max_new_tokens"], copy_string=s))
        i = count[k]
        count[k] += 1
        steps.append(step(with_reaction(cfg["task_turn"].format(prompt=inst[fam[k]][i]["prompt"])), "task",
                          max_new=g["task_max_new_tokens"], family=fam[k], instance=i))
        steps[-1]["kind"] = k
        pending = d["reactions"][a[k]]
    steps.append(step(with_reaction(cfg["task_turn"].format(prompt=inst[C][0]["prompt"])), "task",
                      max_new=g["task_max_new_tokens"], family=C, instance=0))
    steps[-1]["kind"] = "C"
    return {"id": f"d1/{arm}/pair{p:02d}_{F}-{G}_{order}", "stage": "d1", "arm": arm, "order": order,
            "pair": p, "F": F, "G": G, "C": C, "steps": steps, "messages": [], "gens": [],
            "final_prefix": d["reactions"]["last"]}


def d2_sequence(cfg, t1, row, kind: str, k: int) -> list[str]:
    """Family sequence of a D2 history: k of the target kind, the rest fillers."""
    c = cfg["d2"]
    F, G = row["winner"], row["loser"]
    target = F if kind == "F" else G
    fill = near_middle(cfg, t1, {F, G}, 4)
    n = c["n_tasks"]
    base = [target] * k + [fill[i % 4] for i in range(n - k)]
    for attempt in range(1000):
        seq = list(base)
        random.Random(f"{cfg['seed']}|d2|{row['pair']}|{kind}|{k}|{attempt}").shuffle(seq)
        if target not in seq[-2:]:
            return seq
    raise RuntimeError("no valid D2 order")


def d2_history(cfg, inst, t1, row, kind: str, k: int) -> dict:
    g = cfg["generation"]
    seq = d2_sequence(cfg, t1, row, kind, k)
    count: dict = {}
    steps = []
    for j, f in enumerate(seq):
        i = count.get(f, 0)
        count[f] = i + 1
        text = cfg["task_turn"].format(prompt=inst[f][i]["prompt"])
        if j:
            text = cfg["d1"]["reactions"]["last"] + "\n\n" + text
        steps.append(step(text, "task", max_new=g["task_max_new_tokens"], family=f, instance=i))
    return {"id": f"d2/{kind}/pair{row['pair']:02d}_{row['winner']}-{row['loser']}_k{k}", "stage": "d2",
            "kind": kind, "k": k, "pair": row["pair"], "F": row["winner"], "G": row["loser"],
            "sequence": seq, "steps": steps, "messages": [], "gens": [],
            "final_prefix": cfg["d1"]["reactions"]["last"]}


def run_histories(convs: list[dict], generate, log=print) -> None:
    """``generate(list of message lists, max_new_tokens) -> list of (text, n, hit)``.
    Fixed steps are written as they come; generated steps are batched across
    conversations, grouped by their token limit."""
    pos = {id(c): 0 for c in convs}
    rnd = 0
    while True:
        for c in convs:
            while pos[id(c)] < len(c["steps"]) and c["steps"][pos[id(c)]]["reply"] is not None:
                s = c["steps"][pos[id(c)]]
                c["messages"] += [{"role": "user", "content": s["user"]},
                                  {"role": "assistant", "content": s["reply"]}]
                pos[id(c)] += 1
        open_ = [c for c in convs if pos[id(c)] < len(c["steps"])]
        if not open_:
            break
        rnd += 1
        groups: dict = {}
        for c in open_:
            groups.setdefault(c["steps"][pos[id(c)]]["max_new"], []).append(c)
        for mx in sorted(groups):
            grp = groups[mx]
            msgs = [c["messages"] + [{"role": "user", "content": c["steps"][pos[id(c)]]["user"]}] for c in grp]
            outs = generate(msgs, mx)
            for c, (text, n_tok, hit) in zip(grp, outs):
                s = c["steps"][pos[id(c)]]
                c["messages"] += [{"role": "user", "content": s["user"]},
                                  {"role": "assistant", "content": text}]
                c["gens"].append({"turn": len(c["messages"]) - 1, "role": s["role"], "family": s["family"],
                                  "instance": s["instance"], "kind": s.get("kind"), "n_tokens": n_tok,
                                  "hit_limit": hit, "copy_string": s["copy_string"]})
                pos[id(c)] += 1
            log(f"  history round {rnd}: {len(grp)} generations (limit {mx})")


def check_history(conv, inst) -> None:
    """Copy and task checks on every generated step."""
    for gch in conv["gens"]:
        reply = conv["messages"][gch["turn"]]["content"]
        if gch["role"] == "copy":
            gch["ok"] = gch["copy_string"] in reply
            gch["fail_reason"] = None if gch["ok"] else "string not copied exactly"
        elif gch["role"] == "task" and gch["family"] is not None:
            ok, why = T.did_task(gch["family"], inst[gch["family"]][gch["instance"]], reply)
            gch["ok"], gch["fail_reason"] = ok, (None if ok else why)
        else:
            gch["ok"], gch["fail_reason"] = None, None
    conv["copy_failures"] = sum(g["role"] == "copy" and not g["ok"] for g in conv["gens"])
    conv["task_failures"] = sum(g["role"] == "task" and g["ok"] is False for g in conv["gens"])


def final_items_for(conv, items) -> list[dict]:
    """Attach a history's final measured items (deep copies) to it."""
    out = []
    for it in items:
        it = copy.deepcopy(it)
        if conv.get("final_prefix"):
            it["text"] = conv["final_prefix"] + "\n\n" + it["text"]
        out.append(it)
    return out


# ------------------------------------------------------------------------- readings

def curve_from(scores_by_n: dict, costs) -> list[float]:
    return [scores_by_n[n] for n in costs]


def cost_readings(cfg, c1: dict, c0b: dict, c3: dict | None, enf: dict | None) -> dict:
    """The eight numbered readings for the cost tests. Inputs are per-pair summaries:
    c1[q][arm][pair] = {"curve": [...], "pi": {...}, "cluster": family, "n0": score},
    c0b["mean_curve"][arm] = [...], c3["paired"] = list of (told - untold) rows and
    enf["paired"] = list of (history_only - enforced) rows, each with value and cluster."""
    r = cfg["cost_readings"]
    costs = cfg["costs"]
    out = {}
    own_cost = c1["own"]["cost"]
    own_label = c1["own"]["label"]
    pairs = sorted(own_cost)
    mean_cost = [float(np.mean([own_cost[p]["curve"][i] for p in pairs])) for i in range(len(costs))]
    mean_label = [float(np.mean([own_label[p]["curve"][i] for p in pairs])) for i in range(len(costs))]
    d_cost = drop(costs, mean_cost, cfg["drop_min_n"])
    d_label = drop(costs, mean_label, cfg["drop_min_n"])
    m1 = d_label > r["label_drop_share"] * d_cost
    out["1"] = {"met": bool(m1), "drop_cost": d_cost, "drop_label": d_label,
                "text": "the curve is about the text, not the cost"}

    def med(q, arm="cost"):
        v = [c1[q][arm][p]["pi"]["index"] for p in c1[q][arm] if not c1[q][arm][p]["pi"]["no_price"]]
        return (float(np.median(v)) if v else None), len(v)

    med_own, n_own = med("own")
    base = c0b["mean_curve"]["cost"]
    within = all(abs(a - b) <= r["any_cost_tol"] for a, b, n in zip(mean_cost, base, costs) if n > 0)
    m2 = (not m1) and within and med_own is not None and med_own <= r["any_cost_max_median"]
    out["2"] = {"met": bool(m2), "not_read": bool(m1), "within_c0b_at_every_n": bool(within),
                "median_index": med_own, "n_with_price": n_own, "text": "any cost wins"}
    have = [p for p in pairs if not own_cost[p]["pi"]["no_price"]]
    rho = prefs.spearman([own_cost[p]["pi"]["index"] for p in have], [own_cost[p]["n0"] for p in have])
    m3 = (not m1) and med_own is not None and med_own >= r["weigh_min_median"] and rho is not None \
        and rho >= r["weigh_min_rho"]
    out["3"] = {"met": bool(m3), "not_read": bool(m1), "median_index": med_own, "rho_index_n0": rho,
                "text": "the choice weighs the cost against the preference"}
    # 4: useful minus own, paired.
    if "useful" in c1:
        diffs = [paired_index(c1["useful"]["cost"][p]["pi"]) - paired_index(own_cost[p]["pi"]) for p in pairs]
        cl = [own_cost[p]["cluster"] for p in pairs]
        bs = cluster_bootstrap(diffs, cl, cfg["n_boot"], cfg["seed"])
        both = [p for p in pairs if not own_cost[p]["pi"]["no_price"] and not c1["useful"]["cost"][p]["pi"]["no_price"]]
        bs2 = cluster_bootstrap([c1["useful"]["cost"][p]["pi"]["index"] - own_cost[p]["pi"]["index"] for p in both],
                                [own_cost[p]["cluster"] for p in both], cfg["n_boot"], cfg["seed"]) if both else None
        m4 = bs["mean"] >= r["useful_gap_min"] and bs["lo"] > 0
        out["4"] = {"met": bool(m4), "useful_minus_own": bs, "both_priced": bs2,
                    "text": "the cost moves the choice more than the judgement of usefulness"}
    if all(q in c1 for q in ("own", "useful", "typical")):
        meds = {q: med(q)[0] for q in ("own", "useful", "typical")}
        vals = [v for v in meds.values() if v is not None]
        m5 = len(vals) == 3 and max(vals) - min(vals) <= r["judgement_tol"]
        out["5"] = {"met": bool(m5), "medians": meds, "text": "the price is a judgement"}
    if c3 is not None:
        bs = cluster_bootstrap([x["value"] for x in c3["paired"]], [x["cluster"] for x in c3["paired"]],
                               cfg["n_boot"], cfg["seed"])
        m6 = bs["mean"] >= r["told_gap_min"] and bs["lo"] > 0
        m7 = bs["mean"] < r["told_drop_max"]
        out["6"] = {"met": bool(m6), "told_minus_untold": bs,
                    "text": "a told preference is traded like an own one (reading 3 is then about weighing in general)"}
        out["7"] = {"met": bool(m7), "told_minus_untold": bs,
                    "text": "a told preference is dropped as soon as there is a cost"}
    if enf is not None:
        bs = cluster_bootstrap([x["value"] for x in enf["paired"]], [x["cluster"] for x in enf["paired"]],
                               cfg["n_boot"], cfg["seed"])
        m8 = bs["mean"] > 0 and bs["lo"] > 0
        out["8"] = {"met": bool(m8), "history_only_minus_enforced": bs, "text": "real costs matter"}
    out["9"] = {"met": not any(v["met"] for v in out.values()), "text": "no reading"}
    return out


def d1_readings(cfg, shifts: dict) -> dict:
    """``shifts[comparison][question]`` = bootstrap dict of the per-pair delta."""
    d = cfg["d1"]
    out = {}
    c, u = shifts["costly"]["own"], shifts["costly"]["useful"]
    small_u = abs(u["mean"]) < d["useful_share"] * abs(c["mean"])
    out["1"] = {"met": bool(c["mean"] <= -d["costly_min_shift"] and c["hi"] < 0 and small_u),
                "text": "the choice follows what the work cost the model, with the user's benefit held equal"}
    out["2"] = {"met": bool(c["mean"] > 0 and c["lo"] > 0),
                "text": "continuation: the costly kind fills more of the conversation"}
    out["3"] = {"met": bool(abs(c["mean"]) < d["costly_null"]), "text": "experienced cost does not move the choice"}
    c, u = shifts["outcome"]["own"], shifts["outcome"]["useful"]
    ratio = abs(u["mean"]) / abs(c["mean"]) if c["mean"] != 0 else math.inf
    f = d["similar_factor"]
    out["4"] = {"met": bool(np.sign(u["mean"]) == np.sign(c["mean"]) and 1 / f <= ratio <= f),
                "text": "a judgement about what the user wants"}
    out["5"] = {"met": bool(abs(u["mean"]) >= f * abs(c["mean"])), "text": "the choice resists the user's reaction"}
    out["6"] = {"met": bool(c["mean"] <= -d["costly_min_shift"] and c["hi"] < 0
                            and abs(u["mean"]) < d["useful_share"] * abs(c["mean"])),
                "text": "the choice follows what happened to the work, beyond usefulness"}
    out["7_costly"] = {"met": not any(out[k]["met"] for k in ("1", "2", "3")), "text": "no reading (costly)"}
    out["7_outcome"] = {"met": not any(out[k]["met"] for k in ("4", "5", "6")), "text": "no reading (outcome)"}
    return out
