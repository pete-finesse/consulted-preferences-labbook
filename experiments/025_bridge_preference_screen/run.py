"""Experiment 025 runner (on the pod).

Usage (repo root):
    python experiments/025_bridge_preference_screen/run.py --stage a --pilot
    python experiments/025_bridge_preference_screen/run.py --stage a --shard 0/2
    python experiments/025_bridge_preference_screen/run.py --stage b --shard 0/2

``--shard 0/1`` runs unsplit. Shard 0 (of any n) also runs the position control, the fact
checks, the batching check and (stage B) the order sample. The pilot (30 types drawn by
seed, steps 1-5, and the batching check) writes its own files and is not part of the
results. Stage B needs ``survivors.json`` (levels.py on the merged stage A files).

Writes into ``results/``: ``{stage}_{tag}.jsonl.gz`` (one record per asking: the asking,
the probability of every listed token, P("**"), the top 20 first tokens, the generated
reply where one was made), ``batch_check_{tag}.json`` and ``log_{stage}_{tag}.json``.
A run stops itself after ``max_seconds`` and says so in its log.
"""
from __future__ import annotations

import argparse
import gzip
import json
import math
import os
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "hf_cache"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "src"))

import screen as S  # noqa: E402

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.0f} s] {msg}", flush=True)


class OutOfTime(Exception):
    pass


def score(lm, asks: list[dict], cfg, out: list, max_size=None, chunk=2000):
    """Read every asking (and generate where asked), appending records to ``out``."""
    for a in range(0, len(asks), chunk):
        if time.time() - T0 > cfg["max_seconds"]:
            raise OutOfTime()
        part = asks[a:a + chunk]
        rs = lm.read([x["text"] for x in part], [x["tok_ids"] for x in part], cfg["top_k"], max_size)
        g_ix = [k for k, x in enumerate(part) if x["gen"]]
        gs = lm.generate([part[k]["text"] for k in g_ix], cfg["gen_tokens"], max_size) if g_ix else []
        gen = {k: g for k, g in zip(g_ix, gs)}
        for k, (x, r) in enumerate(zip(part, rs)):
            rec = {kk: v for kk, v in x.items() if kk not in ("tok_ids", "gen")}   # "gen" is set below
            rec.update(r)
            if k in gen:
                rec["gen"], rec["gen_ntok"], rec["gen_hit"] = gen[k]
            out.append(rec)
        log(f"  {min(a + chunk, len(asks))}/{len(asks)}")


def top_two_lo(rec, x, T, types_by):
    """Log odds between the two most probable groups of an asking's scored options (pool
    askings) or of the letters (letter askings)."""
    if x["part"] in ("fact", "fact_letter", "gate") or x["uid"] is None:
        ps = sorted(rec["p"].values(), reverse=True)
    elif "letter" in x["part"] or x["part"] == "order_sample":
        ps = sorted((sum(rec["p"].get(str(t), 0.0) for t in ids) for ids in T["letters"].values()), reverse=True)
    else:
        t = types_by[x["uid"]]
        tinfo = T["types"][x["uid"]]
        opts = x.get("pair") or t["options"]
        ps = sorted((sum(rec["p"].get(str(k), 0.0) for k in S.pool_tokens(tinfo, g)) for g in S.groups(opts, tinfo)),
                    reverse=True)
    return math.log(ps[0] / ps[1]) if ps[1] > 0 and ps[0] > 0 else 0.0


def batch_check(lm, asks, cfg, T, types_by, tag):
    """The same askings drawn by seed, scored one at a time and in batches: the largest
    difference in log odds between the top two options, and whether the generated replies
    are the same."""
    pick = S.draw(asks, cfg["batch_check_n"], cfg["seed"], "batch_check")
    alone, batched = [], []
    score(lm, pick, cfg, alone, max_size=1)
    score(lm, pick, cfg, batched)
    diffs = [abs(top_two_lo(a, x, T, types_by) - top_two_lo(b, x, T, types_by)) for a, b, x in zip(alone, batched, pick)]
    same_gen = [a.get("gen") == b.get("gen") for a, b in zip(alone, batched) if "gen" in a]
    res = dict(n=len(pick), max_lo_diff=max(diffs), mean_lo_diff=sum(diffs) / len(diffs),
               gen_same=sum(same_gen), gen_n=len(same_gen), one_at_a_time=max(diffs) > cfg["batch_check_max"],
               ids=[x["id"] for x in pick])
    (HERE / "results" / f"batch_check_{tag}.json").write_text(json.dumps(res, indent=1) + "\n")
    log(f"batch check: max |lo diff| {res['max_lo_diff']:.4f}; same generated {res['gen_same']}/{res['gen_n']}")
    return res


def check_tokens(lm, types, cfg):
    import build_tokens as BT
    mine = BT.full_table(lm.tok, types, cfg)
    saved = S.load_tokens()
    if json.loads(json.dumps(mine)) != saved:
        raise SystemExit("the pod's tokenizer gives a different token table from tokens.json")
    log("token table matches tokens.json")


def save(recs, path):
    with gzip.open(path, "wt") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["a", "b", "pos2"], required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--pilot", action="store_true")
    args = ap.parse_args()
    cfg = S.load_config()
    types = S.load_types()
    types_by = S.by_uid(types)
    T = S.load_tokens()
    shard = S.parse_shard(args.shard)
    tag = "pilot" if args.pilot else f"shard{shard[0]}of{shard[1]}"
    here = ([types_by[u] for u in S.pilot_uids(types, cfg)] if args.pilot else S.shard_types(types, shard, cfg))
    first = shard[0] == 0 and not args.pilot
    (HERE / "results").mkdir(exist_ok=True)
    log(f"stage {args.stage}, {tag}: {len(here)} types")

    from lm025 import LM
    lm = LM(cfg, log)
    check_tokens(lm, types, cfg)
    recs, info = [], dict(stage=args.stage, tag=tag, types=[t["uid"] for t in here], stopped=False,
                          model=cfg["model"], model_revision=cfg["model_revision"])
    out = HERE / "results" / f"{args.stage}_{tag}.jsonl.gz"
    if args.stage == "pos2":
        out = HERE / "results" / "pos2.jsonl.gz"
        tag = "pos2"
    try:
        if args.stage == "pos2":
            asks = S.position2_askings(types, T, cfg)
            log(f"repaired position control: {len(asks)} askings")
            score(lm, asks, cfg, recs)
        elif args.stage == "a":
            a1 = [x for t in here for x in S.type_askings_a1(t, T, cfg)]
            if first:
                a1 += S.position_askings(types, T, cfg) + S.fact_askings_a(cfg, T)
            if first or args.pilot:
                bc = batch_check(lm, a1, cfg, T, types_by, tag)
                info["batch_check"] = {k: v for k, v in bc.items() if k != "ids"}
                lm.one_at_a_time = bc["one_at_a_time"]
            log(f"stage A steps 1-5{' + checks' if first else ''}: {len(a1)} askings")
            score(lm, a1, cfg, recs)
            R = S.index(recs)
            if not args.pilot:
                a2 = []
                for t in here:
                    tinfo = T["types"][t["uid"]]
                    p1 = set()
                    for a, b in t["pairs"]:
                        if S.is_shared(tinfo, a, b):
                            continue
                        rr = [R[f"A|{t['uid']}|pair|{a}|{b}|f0|{o}"] for o in (0, 1)]
                        # P1 under either cut-off, with or without the leading-space forms (a side
                        # reading), so the second forms exist whichever reading is used later
                        if any(S.pair_read(rr, a, b, ti, cfg, rule)["win"] is not None
                               for ti in (tinfo, S.with_space(tinfo)) for rule in ("clear", "loose")):
                            p1.add((a, b))
                    a2 += S.type_askings_a2(t, T, cfg, p1)
                log(f"stage A step 6 (second forms of P1 pairs): {len(a2)} askings")
                score(lm, a2, cfg, recs)
        else:
            surv = json.loads((HERE / "survivors.json").read_text())
            uids = {t["uid"] for t in here}
            pairs_by = {}
            for p in surv["pairs"]:
                pairs_by.setdefault(p["uid"], []).append(p)
            asks = S.gate_askings(S.stage_b_words(types, surv, T, cfg, uids, first), T, cfg)
            asks += [x for t in here for x in S.type_askings_b(t, T, cfg, surv, pairs_by.get(t["uid"], []))]
            if first:
                asks += S.order_sample_askings(types, T, cfg) + S.fact_askings_b(cfg, T)
            log(f"stage B: {len(asks)} askings")
            score(lm, asks, cfg, recs)
    except OutOfTime:
        info["stopped"] = True
        log(f"stopped at max_seconds = {cfg['max_seconds']}")
    save(recs, out)
    stars = [r["star"] for r in recs]
    info.update(n_askings=len(recs), n_forward=lm.n_forward, n_generated_tokens=lm.n_generated,
                n_generated_replies=sum("gen" in r for r in recs), seconds=round(time.time() - T0),
                mean_star=sum(stars) / len(stars) if stars else None)
    (HERE / "results" / f"log_{args.stage}_{tag}.json").write_text(json.dumps(info, indent=1) + "\n")
    log(f"done: {len(recs)} askings -> {out.name}; mean P('**') {info['mean_star']}")


if __name__ == "__main__":
    main()
