"""neighbours.md from neighbours.json and glosses.yaml (English glosses of non-English tokens, by
token id). No model needed.
Usage (repo root): python experiments/021_lens_neighbours/render.py
"""
from __future__ import annotations

import json
import pathlib

import yaml

HERE = pathlib.Path(__file__).resolve().parent


def main():
    R = json.loads((HERE / "neighbours.json").read_text())
    gp = HERE / "glosses.yaml"
    G = {int(k): v for k, v in (yaml.safe_load(gp.read_text()) or {}).items()} if gp.exists() else {}
    layers = [str(l) for l in R["layers"]]
    K = 20

    def tk(s):
        s = s.replace("\\", "\\\\").replace("|", "\\|").replace("\n", "\\n").replace("\t", "\\t").replace("`", "'")
        if s.startswith(" "):
            s = "␣" + s[1:]
        return s

    def cell(x):
        g = G.get(x["id"])
        mark = "★ " if x["own"] else ""
        return f"{mark}`{tk(x['str'])}`" + (f" *{g}*" if g else "") + f" {x['cos']:.2f}"

    out = ["# 021: nearest lens tokens", "",
           f"Model {R['load']['model']} at {R['load']['model_revision'][:12]}, lens {R['load']['lens_file'].split('/')[-1]} "
           f"({R['load']['lens_revision']}). Lens directions are **not centred**. Layers {', '.join(layers)}.", "",
           "Each cell is a token and its cosine. ★ marks a piece of one of the word's own spellings "
           "(the config's `own_forms`). ␣ is a leading space; `<e6 84>` is a byte piece that is not a whole "
           "character. Italic text is an English gloss.", "",
           "Rule G: the word's direction and every token's direction with the span of the other kept words of "
           "its kind removed; ranked by cosine of what remains; tokens with under 10% of their length left are "
           "dropped. Plain: cosine of the untreated directions. Rank 1 of both lists is the query token itself.", "",
           "## Mean cosine at ranks 1, 5, 10, 20", "",
           "| Group | Layer | List | Ranked as is: 1 / 5 / 10 / 20 | Query token left out: 1 / 5 / 10 / 20 |",
           "|---|---|---|---|---|"]
    rm = R["rank_means"]
    for grp, gname in (("words", "our 67 words"), ("random", "20 random tokens")):
        for L in layers:
            for lst, lname in (("rule_g", "Rule G"), ("plain", "plain")):
                a, b = rm[f"{grp}|{L}|{lst}|as_ranked"], rm[f"{grp}|{L}|{lst}|without_self"]
                f = lambda d: " / ".join("—" if d[k] is None else f"{d[k]:.2f}" for k in ("1", "5", "10", "20"))  # noqa: E731
                out.append(f"| {gname} | {L} | {lname} | {f(a)} | {f(b)} |")
    out += ["", "## Tables", ""]
    for q in R["queries"]:
        title = q["word"] if q["word"] else f"random token `{tk(q['token_str'])}` (id {q['token']})"
        out.append(f"### {title} ({q['kind']}, {len(q['controls'])} controls)")
        out.append("")
        if q["word"]:
            own = ", ".join(f"`{tk(v['str'])}`" for v in q["own_tokens"].values())
            out.append(f"Harness token `{tk(q['token_str'])}` (id {q['token']}). Own-spelling pieces: {own}.")
            ranks = []
            for L in layers:
                d = q["layers"][L]["own_in_rule_g"]
                rr = ", ".join(f"`{tk(q['own_tokens'][i]['str'])}` " + ("dropped" if v["rank"] is None else f"#{v['rank']}")
                               for i, v in d.items())
                ranks.append(f"{L}: {rr}")
            out.append(f"Rule G ranks of the own pieces — " + "; ".join(ranks) + ".")
        out.append("Dropped by the 10% rule (of " + str(R["vocab"]["tokenizer_ids"]) + " tokens) — " +
                   "; ".join(f"{L}: {q['layers'][L]['n_dropped']}" for L in layers) +
                   ". Length of the query surviving — " +
                   "; ".join(f"{L}: {q['layers'][L]['survive_query']:.2f}" for L in layers) + ".")
        out.append("")
        out.append("| # | " + " | ".join(f"Rule G {L}" for L in layers) + " | " + " | ".join(f"plain {L}" for L in layers) + " |")
        out.append("|---|" + "---|" * (2 * len(layers)))
        for i in range(K):
            cells = [cell(q["layers"][L]["rule_g"][i]) for L in layers] + [cell(q["layers"][L]["plain"][i]) for L in layers]
            out.append(f"| {i + 1} | " + " | ".join(cells) + " |")
        out.append("")
    (HERE / "neighbours.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
