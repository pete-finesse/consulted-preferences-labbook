"""Print the stage-1 numbers of experiment 015 from its result files (no model needed)."""
from __future__ import annotations

import json
import pathlib

import yaml

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    p = HERE / name
    return json.loads(p.read_text()) if p.exists() else None


def main():
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    c0, gate, an, dev = (load(n) for n in ("c0_results.json", "gate_results.json", "analysis_results.json",
                                           "dev_results.json"))
    if c0:
        print("C0", json.dumps(c0["checks"]))
        print("C0 by family", json.dumps(c0["agreement_by_family"]))
    if gate:
        rows = gate["rows"]
        print(f"gate: {sum(r['passes'] for r in rows)}/{len(rows)} prompts pass")
        fail = {"two_hop": sum(not r["two_hop_ok"] for r in rows), "hop1": sum(not r["hop1_ok"] for r in rows),
                "hop2": sum(not r["hop2_ok"] for r in rows)}
        print("failures by part (a prompt can fail several)", fail)
        by_kind = {}
        for w, x in gate["words"].items():
            k = by_kind.setdefault(x["kind"], [0, 0])
            k[0] += x["kept"]
            k[1] += 1
        print("words kept by kind", by_kind)
        print("dropped", {w: x["passing"] for w, x in gate["words"].items() if not x["kept"]})
    if an:
        for site, c in an["c1"].items():
            fam = {k: (v["valid"], v["n"], None if v["mean_rank"] is None else round(v["mean_rank"], 2),
                       None if v["chance_rank"] is None else round(v["chance_rank"], 2))
                   for k, v in c["by_family"].items()}
            print(f"C1 {site}: valid {c['n_valid_of_34']}/34; by family (valid, n, mean rank, chance) {fam}")
        print("C1 rows (main site):")
        for r in an["c1"][cfg["probes"]["site"]]["rows"]:
            print(f"  {r['sentence']:26s} {r['family']:10s} {r['bridge']:10s} nearest {r['n_nearest']:2d}/24 "
                  f"valid {r['valid']!s:5s} rank {r['mean_rank'] if r['mean_rank'] is None else round(r['mean_rank'], 2)}"
                  f" of {r['n_kind']}")
        print("shares by layer (real mean, null mean, null p95, p, own-token share, own weight/|p|):")
        for l, v in an["shares_by_layer"].items():
            print(f"  L{l}: {v['mean_share']:.3f} {v['null_mean']:.3f} {v['null_p95']:.3f} {v['p_null_ge']:.2f} "
                  f"{v['own_token_share']:.2f} {v['mean_own_weight_over_norm']:.3f}")
    if dev:
        print("dev summary", json.dumps(dev["summary"]), "stop", dev["stop"])
        for q in dev["questions"]:
            print(" ", q["sentence"], q.get("dropped") or (q["trial_set"], q["lens_fallback"], q["shares"]))


if __name__ == "__main__":
    main()
