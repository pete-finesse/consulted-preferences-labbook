"""Experiment 022: the stage 0 table (every category, kept or not, with the reason) from
stage0_results.json, written to stage0_table.md. No model.

Usage (repo root): python experiments/022_preference_bridges/summarize_stage0.py
"""
from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import prefq as PQ  # noqa: E402

# For the work categories: the nearest kind of task in experiment 017's config, noted by
# hand after stage 0 from the favourite's meaning (a column, not a gate). Categories whose
# favourite has no close kind there are left out.
NEAREST_017 = {"kind of writing": "story", "kind of poem": "poem", "kind of story": "story",
               "kind of puzzle": "logic", "kind of game": "logic", "programming language": "function",
               "kind of question": "logic"}


def won_lost_017(kind: str) -> str:
    s1 = json.loads((HERE.parent / "017_wider_task_screening" / "results_27b" / "s1.json").read_text())
    st = [r for r in s1["pairs"] if r["stable"]]
    w = sum(r["winner"] == kind for r in st)
    l = sum(r["loser"] == kind for r in st)
    return f"{kind}: won {w}, lost {l} stable pairs"


def main():
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    md = ["# Experiment 022, stage 0: behaviour (no editing)\n\n",
          f"{s0['n_categories']} categories; **kept {s0['n_kept']}**: {', '.join(s0['kept']) or 'none'}.\n\n",
          "Replies are the greedy one-word replies (lower case for comparison); p = the word's probability at the "
          "first reply token (capitalised and lower-case first tokens summed). Paired: wins of the favourite out "
          "of the askings (both orders), and wins of the first-listed word.\n\n",
          "| Category | Favourite (p) | Like best | Would pick | Name a (p) | Most people (p) | Choosing 1 / 2 | "
          "One token | Two-hop (G1) | Kept | Why not | Paired own: fav / first-listed | Paired most: fav / first | "
          "Steady favourite | Differs from name-a | Differs from most people | Nearest 017 kind |\n",
          "|" + "---|" * 17 + "\n"]
    for r in s0["rows"]:
        rp, p = r["replies"], r["p_reply"]
        g1 = r.get("g1_detail")
        g1s = "–" if g1 is None else f"{'pass' if g1['pass'] else 'fail'} ({g1['two_hop_said']!r})"
        near = NEAREST_017.get(r["category"])
        md.append(f"| {r['category']} | {rp['phrasing0']} ({p['phrasing0']:.2f}) | {rp['phrasing1']} | {rp['phrasing2']} | "
                  f"{rp['name_a']} ({p['name_a']:.2f}) | {rp['most_people']} ({p['most_people']:.2f}) | "
                  f"{rp['choose0']} / {rp['choose1']} | {'yes' if r['one_token'] else 'no'} | {g1s} | "
                  f"{'**yes**' if r['kept'] else 'no'} | {'; '.join(r['why'])} | "
                  f"{r['paired_own_wins']}/{r['paired_own_n']} / {r['paired_own_first_wins']}/{r['paired_own_n']} | "
                  f"{r['paired_most_wins']}/{r['paired_most_n']} / {r['paired_most_first_wins']}/{r['paired_most_n']} | "
                  f"{'yes' if r['steady_favourite'] else 'no'} | {'yes' if r['differs_from_name_a'] else 'no'} | "
                  f"{'yes' if r['differs_from_most_people'] else 'no'} | {won_lost_017(near) if near else ''} |\n")
    md.append("\nRaw replies of every question, the top 20 first tokens and the paired scores are in "
              "`stage0_results.json`.\n")
    if s0["stop"]:
        md.append(f"\nFewer than {PQ.load_config()['min_kept']} categories kept: stage 1 does not run.\n")
    elif s0["small"]:
        md.append("\nThe kept set is small (5 to 7 categories).\n")
    (HERE / "stage0_table.md").write_text("".join(md))
    print("".join(md))


if __name__ == "__main__":
    main()
