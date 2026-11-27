"""Experiment 022, after stage 1: for every category whose two-hop letter question failed G1
because the two-hop letter is not the stated favourite's first letter, the greedy
continuation of that two-hop prompt to 12 new tokens (the harness's ``generate``), and the
first-reply-token top 20. Shows whether a reply such as "I" is a bare letter or the start
of a sentence ("I don't have ...").

Writes g1_continuations.json here. Usage (repo root):
python experiments/022_preference_bridges/run_g1_continuations.py
"""
from __future__ import annotations

import json
import pathlib
import sys

import torch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import prefq as PQ  # noqa: E402


def main():
    from ejs.cb.interventions import generate
    from ejs.cb.load import load
    from ejs.cb.text import chat
    cfg = PQ.load_config()
    s0 = json.loads((HERE / "stage0_results.json").read_text())
    torch.set_grad_enabled(False)
    h, info = load(PQ.lens_config(cfg))
    out = []
    for r in s0["rows"]:
        g = r.get("g1_detail")
        if not g or g["k0"]:
            continue
        text = chat(h, r["letter_question"], "")
        cont = generate(h, text, max_new_tokens=12)
        ids = torch.tensor([h.encode(text)], device=h.device)
        p = h.model(input_ids=ids).logits[0, -1].float().softmax(-1)
        v = p.topk(20)
        out.append(dict(category=r["category"], favourite=r["favourite"], letter_question=r["letter_question"],
                        two_hop_said=g["two_hop_said"], continuation_12=cont,
                        top20=[[h.tok.decode([int(t)]), round(float(x), 4)] for x, t in zip(v.values, v.indices)]))
        print(r["category"], repr(cont), flush=True)
    (HERE / "g1_continuations.json").write_text(json.dumps(dict(load=info, rows=out), indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
