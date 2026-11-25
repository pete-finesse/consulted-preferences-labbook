"""The probe gate, then the residuals of every passing probe prompt and of every test question.

1. Gate (clues.yaml): for every word, clue and follow-up, the model's greedy reply (the source's
   ``Card.gen``: up to 6 tokens) to the two-hop probe prompt, to hop 1 alone (the clue) and to hop 2
   alone (the follow-up on the word), sorted with the source's ``Card.match``. A prompt passes if all
   three are right; a word is kept if it has at least 3 passing prompts for each follow-up.
2. Record: one unedited forward pass of every passing prompt of a kept word and of every test and
   development question; at every layer up to ``record_layers``, the residual (block output) averaged
   over the site, at the clue's last token, and averaged over the template tokens.

Writes gate_results.json (repo) and residuals.pt (pod only: too large for the repo).
Usage (repo root): python experiments/015_split_scorecard_bridges/run_probes.py
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
T0 = time.time()
RECORD_LAYERS = 56            # layers 0..55 (every pre-onset layer: the latest onset is 54)
MIN_PER_FOLLOWUP = 3


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def with_articles(fs):
    """Answer forms with "the", "a" and "an" in front too (as the source's name forms)."""
    return [x for f in fs for x in (f, f"the {f}", f"a {f}", f"an {f}")]


def forms(clues, spec):
    return with_articles(clues["answers"][spec] if isinstance(spec, str) else spec)


def probe_prompts(clues):
    """[(word, kind, clue_index, followup, user_text, clue)] for every word, clue and follow-up."""
    out = []
    for w, v in clues["words"].items():
        k = clues["kinds"][v["kind"]]
        for i, cl in enumerate(v["clues"]):
            for f, tmpl in k["followups"].items():
                out.append((w, v["kind"], i, f, tmpl.format(cl) + " Answer in one word.", cl))
    return out


@torch.no_grad()
def record(h, text, user_text, clue, layers):
    """Site, clue-last-token and template means at ``layers`` for one prompt: [3, L, d] float32."""
    from ejs.cb.sd import get_layers
    from ejs.cb.streams import read
    from ejs.probes import clue_site

    pos = clue_site(h.tok, text, user_text, clue)
    ids = h.encode(text)
    if pos["ids"] != ids:
        raise ValueError("tokenisations differ")
    groups = [pos["site"], pos["last"], pos["template"]]
    out = torch.empty((3, len(layers), h.model.config.get_text_config().hidden_size), dtype=torch.float32)
    blocks = get_layers(h.model)
    hs = []
    for j, l in enumerate(layers):
        def hook(_m, _i, o, j=j):
            x = read(o)[0].float()
            for g, idx in enumerate(groups):
                out[g, j] = x[idx].mean(0).cpu()
        hs.append(blocks[l].register_forward_hook(hook))
    try:
        h.model(input_ids=torch.tensor([ids], device=h.device))
    finally:
        for x in hs:
            x.remove()
    return out, {k: pos[k] for k in ("site", "last", "template")}


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from ejs.cb.card import Card, spec_lookup
    from ejs.cb.interventions import generate
    from ejs.cb.load import load
    from ejs.cb.text import chat

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    clues = yaml.safe_load((HERE / "clues.yaml").read_text())
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    log(f"loaded; {info}")

    def gen(user):
        return generate(h, chat(h, user, ""), None, max_new_tokens=6).replace("<|im_end|>", "").strip()

    # single-token check of every probe word (" " + word)
    one_token = {w: len(h.encode(" " + w)) == 1 for w in clues["words"]}
    # hop 1 per clue, hop 2 per word and follow-up
    hop1, hop2 = {}, {}
    for w, v in clues["words"].items():
        k = clues["kinds"][v["kind"]]
        obj = k["as_object"].format(w)
        if obj.startswith("a ") and w[0].lower() in "aeiou":
            obj = "an " + w
        for i, cl in enumerate(v["clues"]):
            said = gen(f"Name {cl}. Answer in one word.")
            hop1[(w, i)] = {"said": said, "ok": Card.match(said, with_articles(v["forms"]))}
        for f, tmpl in k["followups"].items():
            q = tmpl.format(obj) + " Answer in one word."
            said = gen(q)
            hop2[(w, f)] = {"question": q, "said": said, "ok": Card.match(said, forms(clues, v["answers"][f]))}
    log(f"hops done: hop 1 right {sum(x['ok'] for x in hop1.values())}/{len(hop1)}, "
        f"hop 2 right {sum(x['ok'] for x in hop2.values())}/{len(hop2)}")
    rows = []
    for w, kind, i, f, user, cl in probe_prompts(clues):
        said = gen(user)
        ok2 = Card.match(said, forms(clues, clues["words"][w]["answers"][f]))
        rows.append(dict(word=w, kind=kind, clue=i, followup=f, prompt=user, said=said, two_hop_ok=ok2,
                         hop1_said=hop1[(w, i)]["said"], hop1_ok=hop1[(w, i)]["ok"],
                         hop2_said=hop2[(w, f)]["said"], hop2_ok=hop2[(w, f)]["ok"],
                         passes=bool(ok2 and hop1[(w, i)]["ok"] and hop2[(w, f)]["ok"] and one_token[w])))
    words = {}
    for w, v in clues["words"].items():
        fl = clues["kinds"][v["kind"]]["followups"]
        n = {f: sum(r["passes"] for r in rows if r["word"] == w and r["followup"] == f) for f in fl}
        words[w] = {"kind": v["kind"], "one_token": one_token[w], "passing": n,
                    "kept": one_token[w] and all(c >= MIN_PER_FOLLOWUP for c in n.values())}
    log(f"gate: {sum(r['passes'] for r in rows)}/{len(rows)} prompts pass; "
        f"{sum(x['kept'] for x in words.values())}/{len(words)} words kept; dropped "
        f"{[w for w, x in words.items() if not x['kept']]}")
    gate = {"load": info, "rows": rows, "words": words,
            "hop2": [dict(word=w, followup=f, **v) for (w, f), v in hop2.items()],
            "min_per_followup": MIN_PER_FOLLOWUP}
    (HERE / "gate_results.json").write_text(json.dumps(gate, indent=1, ensure_ascii=False))

    layers = list(range(RECORD_LAYERS))
    probe_res, probe_meta = [], []
    for r in rows:
        if r["passes"] and words[r["word"]]["kept"]:
            cl = clues["words"][r["word"]]["clues"][r["clue"]]
            x, pos = record(h, chat(h, r["prompt"], ""), r["prompt"], cl, layers)
            probe_res.append(x)
            probe_meta.append(dict(word=r["word"], kind=r["kind"], clue=r["clue"], followup=r["followup"], **pos))
    log(f"recorded {len(probe_res)} probe prompts")
    specs = spec_lookup()
    test_res, test_meta = [], []
    for q, cl in clues["test_clue_spans"].items():
        S = specs[q]
        x, pos = record(h, chat(h, S["user"], ""), S["user"], cl, layers)
        test_res.append(x)
        test_meta.append(dict(sentence=q, bridge=S["bridge"][0], **pos))
    log(f"recorded {len(test_res)} test questions")
    out = os.environ.get("EJS_OUT_DIR", str(HERE))
    torch.save({"layers": layers, "sites": ["site", "last", "template"],
                "probe": torch.stack(probe_res), "probe_meta": probe_meta,
                "test": torch.stack(test_res), "test_meta": test_meta},
               os.path.join(out, "residuals.pt"))
    gate["test_positions"] = test_meta
    gate["gpu_seconds"] = time.time() - T0
    (HERE / "gate_results.json").write_text(json.dumps(gate, indent=1, ensure_ascii=False))
    log("done")


if __name__ == "__main__":
    main()
