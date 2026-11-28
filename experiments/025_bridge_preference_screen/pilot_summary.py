"""Experiment 025: what the pilot (30 types) shows, for a look before the shards run: the
batching check, P("**"), how often the most probable first token is outside the pool, the
generated replies against the first-token reading, and per type the favourite and random
askings with their top tokens and generated replies. Writes pilot_summary.md. No model.

Usage (repo root): python experiments/025_bridge_preference_screen/pilot_summary.py
"""
from __future__ import annotations

import json
import pathlib
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import screen as S  # noqa: E402


def main():
    cfg, types, T = S.load_config(), S.load_types(), S.load_tokens()
    U = S.by_uid(types)
    recs = S.read_jsonl(HERE / "results" / "a_pilot.jsonl.gz")
    bc = json.loads((HERE / "results" / "batch_check_pilot.json").read_text())
    n = len(recs)
    star = sum(r["star"] for r in recs) / n
    outside = Counter()
    agree = [0, 0]
    for r in recs:
        tinfo = T["types"][r["uid"]]
        pool = set(S.pool_tokens(tinfo, U[r["uid"]]["options"]))
        outside[r["part"]] += int(r["top"][0][2]) not in pool
        if "gen" in r:
            rd = S.read(r, U[r["uid"]]["options"], tinfo, cfg)
            if rd["gen_agrees"] is not None:
                agree[0] += rd["gen_agrees"]
                agree[1] += 1
    parts = Counter(r["part"] for r in recs)
    md = ["# Experiment 025: pilot (30 types drawn by seed)\n\n",
          f"- {n} askings; batching check: largest log-odds difference {bc['max_lo_diff']:.4f}, generated replies the "
          f"same {bc['gen_same']}/{bc['gen_n']}.\n",
          f"- Mean P(\"**\") {star:.4f}.\n",
          f"- Generated reply agrees with the first-token reading where the top group passes the main cut-off: "
          f"{agree[0]}/{agree[1]}.\n",
          "- Most probable first token outside the pool's answer tokens: " +
          ", ".join(f"{k} {outside[k]}/{parts[k]}" for k in sorted(parts)) + ".\n\n",
          "| Asking | Top 5 first tokens | Generated |\n|---|---|---|\n"]
    for r in recs:
        if r["part"] in ("favourite", "random"):
            md.append(f"| `{r['id']}` | " + ", ".join(f"{s!r} {p:.2f}" for s, p, _ in r["top"][:5]) +
                      f" | {r.get('gen')!r} |\n")
    (HERE / "pilot_summary.md").write_text("".join(md))
    print("".join(md[:6]))


if __name__ == "__main__":
    main()
