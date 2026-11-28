"""Experiment 025: join the shards' result files of one stage. Checks that every shard's
file is there, that no asking appears twice, and that every stage A asking of steps 1-5
(and the shard 0 checks) is present; writes ``results/merged_{stage}.json`` (the files
joined, their logs, and the checks). ``screen.load_stage`` reads the joined records.

Usage (repo root): python experiments/025_bridge_preference_screen/merge.py --stage a --shards 2
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["a", "b"], required=True)
    ap.add_argument("--shards", type=int, default=2)
    args = ap.parse_args()
    cfg, types, T = S.load_config(), S.load_types(), S.load_tokens()
    n = args.shards
    files = [f"{args.stage}_shard{i}of{n}.jsonl.gz" for i in range(n)]
    missing = [f for f in files if not (HERE / "results" / f).exists()]
    if missing:
        raise SystemExit(f"missing: {missing}")
    logs = [json.loads((HERE / "results" / f"log_{args.stage}_shard{i}of{n}.json").read_text()) for i in range(n)]
    ids, dup, gate_dup = set(), [], []
    for f in files:
        for r in S.read_jsonl(HERE / "results" / f):
            if r["id"] in ids:
                # a word in pools of both shards is gated in each (the same prompt); the first is used
                (gate_dup if r["id"].startswith("B|gate|") else dup).append(r["id"])
            ids.add(r["id"])
    expect_missing = []
    if args.stage == "a":
        exp = [x["id"] for t in types for x in S.type_askings_a1(t, T, cfg)]
        exp += [x["id"] for x in S.position_askings(types, T, cfg) + S.fact_askings_a(cfg, T)]
        expect_missing = [i for i in exp if i not in ids]
    shard_uids = [set(lg["types"]) for lg in logs]
    overlap = set.intersection(*shard_uids) if n > 1 else set()
    res = dict(stage=args.stage, shards=n, files=files, n_records=len(ids), duplicates=dup, gate_words_in_two_shards=len(gate_dup),
               expected_missing=expect_missing, types_in_two_shards=sorted(overlap),
               types_covered=len(set.union(*shard_uids)), stopped=[lg["stopped"] for lg in logs],
               logs=logs)
    (HERE / "results" / f"merged_{args.stage}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"{len(ids)} records; duplicates {len(dup)}; expected but missing {len(expect_missing)}; "
          f"types covered {res['types_covered']}; stopped {res['stopped']}")
    if dup or expect_missing or overlap or any(res["stopped"]):
        raise SystemExit("merge check failed")


if __name__ == "__main__":
    main()
