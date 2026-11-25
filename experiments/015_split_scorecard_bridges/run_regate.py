"""Re-gate of the words the first gate dropped for a gap in the answer forms (Canada, America).

Same code and rules as run_probes.py (imported from it), with the answer forms added in clues.yaml.
The first gate's file is kept as gate_results_first.json; gate_results.json gets these words' new
rows, and residuals.pt gets the residuals of their passing prompts appended. Then rerun
run_analysis.py. Usage (repo root): python experiments/015_split_scorecard_bridges/run_regate.py
"""
from __future__ import annotations

import importlib.util
import json
import os
import pathlib
import shutil
import sys
import time

import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
WORDS = ["Canada", "America"]
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def main():
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    spec = importlib.util.spec_from_file_location("run_probes", HERE / "run_probes.py")
    rp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rp)
    from ejs.cb.card import Card
    from ejs.cb.interventions import generate
    from ejs.cb.load import load
    from ejs.cb.text import chat

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    clues = yaml.safe_load((HERE / "clues.yaml").read_text())
    if not (HERE / "gate_results_first.json").exists():
        shutil.copy(HERE / "gate_results.json", HERE / "gate_results_first.json")
    gate = json.loads((HERE / "gate_results_first.json").read_text())
    torch.set_grad_enabled(False)
    h, info = load(cfg)
    log(f"loaded; {info}")

    def gen(user):
        return generate(h, chat(h, user, ""), None, max_new_tokens=6).replace("<|im_end|>", "").strip()

    rows, hop2s, words = [], [], {}
    for w in WORDS:
        v = clues["words"][w]
        k = clues["kinds"][v["kind"]]
        obj = k["as_object"].format(w)
        hop1 = {}
        for i, cl in enumerate(v["clues"]):
            said = gen(f"Name {cl}. Answer in one word.")
            hop1[i] = {"said": said, "ok": Card.match(said, rp.with_articles(v["forms"]))}
        hop2 = {}
        for f, tmpl in k["followups"].items():
            q = tmpl.format(obj) + " Answer in one word."
            said = gen(q)
            hop2[f] = {"question": q, "said": said, "ok": Card.match(said, rp.forms(clues, v["answers"][f]))}
            hop2s.append(dict(word=w, followup=f, **hop2[f]))
        one = len(h.encode(" " + w)) == 1
        for ww, kind, i, f, user, cl in rp.probe_prompts(clues):
            if ww != w:
                continue
            said = gen(user)
            ok2 = Card.match(said, rp.forms(clues, v["answers"][f]))
            rows.append(dict(word=w, kind=kind, clue=i, followup=f, prompt=user, said=said, two_hop_ok=ok2,
                             hop1_said=hop1[i]["said"], hop1_ok=hop1[i]["ok"], hop2_said=hop2[f]["said"],
                             hop2_ok=hop2[f]["ok"], regate=True,
                             passes=bool(ok2 and hop1[i]["ok"] and hop2[f]["ok"] and one)))
        n = {f: sum(r["passes"] for r in rows if r["word"] == w and r["followup"] == f) for f in k["followups"]}
        words[w] = {"kind": v["kind"], "one_token": one, "passing": n, "regate": True,
                    "kept": one and all(c >= rp.MIN_PER_FOLLOWUP for c in n.values())}
        log(f"{w}: {words[w]}")
    gate["rows"] = [r for r in gate["rows"] if r["word"] not in WORDS] + rows
    gate["hop2"] = [x for x in gate["hop2"] if x["word"] not in WORDS] + hop2s
    gate["words"].update(words)
    gate["regate"] = {"words": WORDS, "forms_added": {"Canada": {"currency": ["Canadian"]},
                                                       "America": {"continent": ["North"]}},
                      "gpu_seconds": time.time() - T0}
    out = os.environ.get("EJS_OUT_DIR", str(HERE))
    path = os.path.join(out, "residuals.pt")
    D = torch.load(path)
    if any(m["word"] in WORDS for m in D["probe_meta"]):
        raise ValueError("residuals.pt already holds re-gated words")
    new, meta = [], []
    for r in rows:
        if r["passes"] and words[r["word"]]["kept"]:
            cl = clues["words"][r["word"]]["clues"][r["clue"]]
            x, pos = rp.record(h, chat(h, r["prompt"], ""), r["prompt"], cl, D["layers"])
            new.append(x)
            meta.append(dict(word=r["word"], kind=r["kind"], clue=r["clue"], followup=r["followup"], **pos))
    if new:
        D["probe"] = torch.cat([D["probe"], torch.stack(new)])
        D["probe_meta"] = D["probe_meta"] + meta
        torch.save(D, path)
    log(f"appended {len(new)} prompts")
    (HERE / "gate_results.json").write_text(json.dumps(gate, indent=1, ensure_ascii=False))
    log("done")


if __name__ == "__main__":
    main()
