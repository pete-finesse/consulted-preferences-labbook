"""Summarise the probe-swap replication from the trials files the tool wrote.

Reads `main/probe_swap.parquet` (the CLI run, `main` trials) and, if present,
`controls/probe_swap_controls.parquet` (the answer-swap and random-null trials), and
prints and writes `summary.csv`: per lens, scale and variant, the top-1 and top-5 counts
under the tool's eligibility rules, and the median edit size (`edit_norm_ratio`, the
median over band layers of ||edited - clean|| / ||clean|| at the final position).

Usage: python summarize.py <experiment folder>
"""

import sys
from pathlib import Path

import pandas as pd

folder = Path(sys.argv[1])
frames = [pd.read_parquet(folder / "main" / "probe_swap.parquet")]
controls_path = folder / "controls" / "probe_swap_controls.parquet"
if controls_path.exists():
    frames.append(pd.read_parquet(controls_path))
trials_df = pd.concat(frames, ignore_index=True)

POST = {  # J++ post, Table 3 / Figure 2c (Qwen3.6-27B)
    "logit": (22.4, 65.5),
    "jlens": (49.3, 70.7),
    "rlens": (50.7, 70.7),
    "jpp": (59.7, 75.9),
}

rows = []
for (variant, lens, scale), df in trials_df.groupby(["variant", "lens", "scale"]):
    top1_eligible = df[df["clean_baseline_word_rank"] == 1]
    top5_eligible = top1_eligible[top1_eligible["clean_success_word_rank"] > 5]
    rows.append(
        {
            "variant": variant,
            "lens": lens,
            "scale": scale,
            "n_scored_items": df["item"].nunique(),
            "top1_hits": int((top1_eligible["success_word_rank"] <= 1).sum()),
            "top1_trials": len(top1_eligible),
            "top5_hits": int((top5_eligible["success_word_rank"] <= 5).sum()),
            "top5_trials": len(top5_eligible),
            "median_edit_norm_ratio_all": df["edit_norm_ratio"].median(),
            "median_edit_norm_ratio_top1_eligible": top1_eligible["edit_norm_ratio"].median(),
            "mean_skipped_layers": df["n_skipped_layers"].mean(),
        }
    )
summary_df = pd.DataFrame(rows)
summary_df["top1_rate"] = summary_df["top1_hits"] / summary_df["top1_trials"]
summary_df["top5_rate"] = summary_df["top5_hits"] / summary_df["top5_trials"]
summary_df.to_csv(folder / "summary.csv", index=False)
pd.set_option("display.width", 250)
print(summary_df.round(4).to_string(index=False))

main_df = trials_df[trials_df["variant"] == "main"]
one = main_df[(main_df["lens"] == main_df["lens"].iloc[0]) & (main_df["scale"] == 1.0)]
print("\nmain items scored:", one["item"].nunique(), "of 90")
print("clean answer at word rank 1:", int((one["clean_baseline_word_rank"] == 1).sum()))
print("clean baseline rank -1 (no single-token answer):",
      sorted(one.loc[one["clean_baseline_word_rank"] == -1, "item"]))
eligible = one[one["clean_baseline_word_rank"] == 1]
print("top-1 eligible but swapped answer already in clean top 5:",
      sorted(eligible.loc[eligible["clean_success_word_rank"] <= 5, "item"]))

# Do the two camilablank lenses give the same trial outcomes?
lenses = set(main_df["lens"])
if {"jlens_camilablank", "rlens_camilablank"} <= lenses:
    key = ["item", "scale"]
    j = main_df[main_df["lens"] == "jlens_camilablank"].set_index(key).sort_index()
    r = main_df[main_df["lens"] == "rlens_camilablank"].set_index(key).sort_index()
    same_rank = (j["success_word_rank"] == r["success_word_rank"]).mean()
    print("\ncamilablank J vs R: share of (item, scale) with equal success word rank:",
          round(float(same_rank), 3))
    print("max |edit_norm_ratio difference|:",
          float((j["edit_norm_ratio"] - r["edit_norm_ratio"]).abs().max()))
