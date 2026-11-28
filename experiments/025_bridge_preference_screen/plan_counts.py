"""Experiment 025, before any pod: the shard file (shards_2.json), the pools in which two
options share an answer token, and the count of askings and generated replies of each
stage and each shard, best and worst case (counts.md, counts.json). No model.

Best case: no pair reaches P1 and nothing survives stage A. Worst case: every pair of
``pairs`` reaches P1 (so every second form is asked), every type is at F2 with every
counted other way agreeing and at R2, and every pair survives (capped at 1,500 pairs
overall; per shard the worst case takes the shard's own pairs up to 1,500).

Usage (repo root): python experiments/025_bridge_preference_screen/plan_counts.py
"""
from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402


def stage_a(types, T, cfg, extras: bool) -> dict:
    a1 = [x for t in types for x in S.type_askings_a1(t, T, cfg)]
    worst2 = [x for t in types for x in S.type_askings_a2(t, T, cfg, {tuple(p) for p in t["pairs"]})]
    ext = (S.position_askings(S.load_types(), T, cfg) + S.fact_askings_a(cfg, T)) if extras else []
    batch = 2 * cfg["batch_check_n"] if extras else 0
    best = len(a1) + len(ext) + batch
    gen = sum(x["gen"] for x in a1 + ext) + (cfg["batch_check_n"] if extras else 0)
    by_part = {}
    for x in a1 + ext:
        by_part[x["part"]] = by_part.get(x["part"], 0) + 1
    by_part["pair second forms (worst)"] = len(worst2)
    if extras:
        by_part["batching check (alone + batched)"] = batch
    return dict(best=best, worst=best + len(worst2), generated=gen, by_part=by_part)


def stage_b_worst(types, T, cfg, extras: bool, all_types) -> dict:
    surv = {"types": {}, "pairs": []}
    for t in types:
        others = S.counted_others(t)
        surv["types"][t["uid"]] = {"favourite": {"main": {"word": t["options"][0], "agree": others}},
                                   "random": {"main": {"word": t["options"][0]}}}
    pairs = [dict(uid=t["uid"], a=a, b=b) for t in types for a, b in t["pairs"]
             if not S.is_shared(T["types"][t["uid"]], a, b)][: cfg["max_pairs_b"]]
    by_uid = {}
    for p in pairs:
        by_uid.setdefault(p["uid"], []).append(p)
    asks = [x for t in types for x in S.type_askings_b(t, T, cfg, surv, by_uid.get(t["uid"], []))]
    words = list(dict.fromkeys(o for t in types for o in t["options"]))
    ext = []
    if extras:
        ext = S.order_sample_askings(all_types, T, cfg) + S.fact_askings_b(cfg, T)
        for _, a, b in S.order_sample(all_types, T, cfg):
            words += [a, b]
        words = list(dict.fromkeys(words))
    gates = S.gate_askings(words, T, cfg)
    by_part = {}
    for x in asks + ext + gates:
        by_part[x["part"]] = by_part.get(x["part"], 0) + 1
    return dict(worst=len(asks) + len(ext) + len(gates), by_part=by_part, n_pairs=len(pairs))


def stage_b_best(T, cfg, extras: bool, all_types) -> int:
    if not extras:
        return 0
    words = list(dict.fromkeys(w for _, a, b in S.order_sample(all_types, T, cfg) for w in (a, b)))
    return len(S.order_sample_askings(all_types, T, cfg)) + len(S.fact_askings_b(cfg, T)) + len(words)


def main():
    cfg = S.load_config()
    types = S.load_types()
    T = S.load_tokens()
    m = S.deal(types, 2, cfg["seed"])
    (HERE / "shards_2.json").write_text(json.dumps(
        {"rule": "types by number of pairs (pairs + pairs_same_letter), largest first, ties in an order seeded "
                 "by the config seed; each to the shard with the fewest pairs so far, then the fewest types",
         "seed": cfg["seed"], "shard_of": m}, indent=1) + "\n")
    shards = {"0/1": types, "0/2": S.shard_types(types, (0, 2), cfg), "1/2": S.shard_types(types, (1, 2), cfg)}
    res = {}
    for name, ts in shards.items():
        ex = name.startswith("0/")
        a = stage_a(ts, T, cfg, ex)
        b = stage_b_worst(ts, T, cfg, ex, types)
        res[name] = dict(types=len(ts), pairs=sum(len(t["pairs"]) + len(t["pairs_same_letter"]) for t in ts),
                         A=a, B=dict(best=stage_b_best(T, cfg, ex, types), **b))
    pilot = [t for t in types if t["uid"] in set(S.pilot_uids(types, cfg))]
    res["pilot"] = dict(types=len(pilot), A=stage_a(pilot, T, cfg, False))
    res["pilot"]["A"]["best"] += 2 * cfg["batch_check_n"]
    shared = {u: v["shared"] for u, v in T["types"].items() if v["shared"]}
    U = S.by_uid(types)
    left_out = [(u, a, b) for u in shared for a, b in U[u]["pairs"] + U[u]["pairs_same_letter"]
                if S.is_shared(T["types"][u], a, b)]
    (HERE / "counts.json").write_text(json.dumps(dict(counts=res, shared=shared, pairs_left_out=left_out), indent=1) + "\n")

    md = ["# Experiment 025: counts before any run\n\n",
          "Made by `plan_counts.py` from `screen_input.json`, `tokens.json` and `config.yaml`. An asking is one "
          "forward pass read at the first reply token; a generated reply is 4 greedy tokens on top of it.\n\n",
          "## Pools in which two options share an answer token\n\n",
          "Answer tokens = the first tokens of \"Word\" and \"word\" (no leading space). Such options are scored "
          "as one group and told apart by the generated reply; a pair of them is not asked.\n\n",
          "| Type | Options | Shared tokens |\n|---|---|---|\n"]
    for u in shared:
        for x, y, s in T["types"][u]["shared_text"]:
            md.append(f"| {u} | {x}, {y} | {', '.join(repr(z) for z in s)} |\n")
    md.append(f"\nPairs left out of the pair steps: {len(left_out)} "
              f"({', '.join(f'{u}: {a}/{b}' for u, a, b in left_out)}).\n\n")
    n_opt = sum(len(v["options"]) for v in T["types"].values())
    n_pr = sum(o["prefix_read"] for v in T["types"].values() for o in v["options"].values())
    md.append(f"Options: {n_opt}; prefix-read (\"Word\" or \"word\" more than one token): {n_pr}. "
              f"Every option is one token as \" word\".\n\n")
    md.append("## Shards\n\n`shards_2.json`. Shard 0 also runs the position control, the fact checks, the batching "
              "check and the order sample.\n\n| Shard | Types | Pairs (incl. same letter) |\n|---|---|---|\n")
    for name in ("0/2", "1/2", "0/1"):
        md.append(f"| {name} | {res[name]['types']} | {res[name]['pairs']} |\n")
    md.append("\n## Askings\n\n| Run | Stage A best | Stage A worst | Stage A generated replies | "
              "Stage B best | Stage B worst | Worst, A + B |\n|---|---|---|---|---|---|---|\n")
    for name in ("pilot", "0/2", "1/2", "0/1"):
        r = res[name]
        if name == "pilot":
            md.append(f"| pilot (30 types, steps 1-5 and the batching check) | {r['A']['best']} | {r['A']['worst']} | "
                      f"{r['A']['generated']} | – | – | – |\n")
            continue
        md.append(f"| shard {name} | {r['A']['best']} | {r['A']['worst']} | {r['A']['generated']} | "
                  f"{r['B']['best']} | {r['B']['worst']} | {r['A']['worst'] + r['B']['worst']} |\n")
    md.append("\nStage A by part (unsplit run):\n\n")
    for k, v in res["0/1"]["A"]["by_part"].items():
        md.append(f"- {k}: {v}\n")
    md.append("\nStage B worst case by part (unsplit run; 1,500 pairs):\n\n")
    for k, v in res["0/1"]["B"]["by_part"].items():
        md.append(f"- {k}: {v}\n")
    (HERE / "counts.md").write_text("".join(md))
    print("".join(md))


if __name__ == "__main__":
    main()
