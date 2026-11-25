"""Record the residuals the checks need (one unedited forward pass per prompt; no edit, no lens).

- every passing probe prompt of a kept word (015's gate_results.json), at read points R and L;
- the 34 test questions, at R and L;
- the four "Tell me about" wordings for every kept word, at L.

At every block output. R = the mean over the question's own words (Rule A's span), L = the last
prompt token. Writes residuals019.pt to EJS_OUT_DIR (pod only: too large for the repo) and
record_log.json here. Usage (repo root): python experiments/019_direction_validation/run_record.py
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
ROOT = HERE.parents[1]
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def own_words(tok, rendered: str, user_text: str, end_marker: str = "<|im_end|>") -> list[int]:
    """Positions from the token holding the user text's first character to the last token before the
    end marker that closes the user turn."""
    enc = tok(rendered, add_special_tokens=False, return_offsets_mapping=True)
    offs = [tuple(o) for o in enc["offset_mapping"]]
    u0 = rendered.rindex(user_text)
    m0 = rendered.index(end_marker, u0 + len(user_text))
    first = [i for i, (a, b) in enumerate(offs) if a <= u0 < b]
    marker = [i for i, (a, b) in enumerate(offs) if (a, b) == (m0, m0 + len(end_marker))]
    if len(first) != 1 or len(marker) != 1:
        raise ValueError(f"user text or end marker not found as tokens in {rendered!r}")
    return list(range(first[0], marker[0]))


def main():
    sys.path.insert(0, str(ROOT / "src"))
    from ejs.cb.card import spec_lookup
    from ejs.cb.load import Harness
    from ejs.cb.sd import get_layers, load_model
    from ejs.cb.streams import read
    from ejs.cb.text import chat, resolve_positions

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    base = ROOT / cfg["base"]
    bcfg = yaml.safe_load((base / "config.yaml").read_text())
    clues = yaml.safe_load((base / "clues.yaml").read_text())
    gate = json.loads((base / "gate_results.json").read_text())
    torch.set_grad_enabled(False)
    model, tok = load_model(bcfg["model"], bcfg.get("model_dtype", "bfloat16"), None, bcfg.get("chat_kwargs"),
                            revision=bcfg.get("model_revision"))
    model = model.to("cuda")
    h = Harness(model, tok, {}, bcfg)
    blocks = get_layers(model)
    L = len(blocks)
    d = model.config.get_text_config().hidden_size
    log(f"loaded {bcfg['model']} @ {bcfg.get('model_revision')}; {L} blocks, d {d}")

    def run(user):
        """[2, L, d] float32: R and L read points; and the R positions."""
        text = chat(h, user, "")
        ids = h.encode(text)
        R = own_words(tok, text, user)
        out = torch.empty((2, L, d), dtype=torch.float32)
        hs = []
        for j, blk in enumerate(blocks):
            def hook(_m, _i, o, j=j):
                x = read(o)[0].float()
                out[0, j] = x[R].mean(0).cpu()
                out[1, j] = x[-1].cpu()
            hs.append(blk.register_forward_hook(hook))
        try:
            model(input_ids=torch.tensor([ids], device="cuda"))
        finally:
            for x in hs:
                x.remove()
        return out, R, text, ids

    # test questions first, with the check that R is the source's Rule A
    specs = spec_lookup()
    main34 = [q for qs in bcfg["families"].values() for q in qs]
    test, tmeta, mismatch = [], [], []
    for q in main34:
        S = specs[q]
        x, R, text, ids = run(S["user"])
        qend = resolve_positions(h, text, f"from:{S['q_start']}")
        ends = [i for i, t in enumerate(ids) if tok.decode([t]) == "<|im_end|>"]
        ruleA = [p for p in qend if p < (ends[-1] if ends else len(ids))]
        if ruleA != R:
            mismatch.append(q)
        test.append(x)
        tmeta.append(dict(sentence=q, bridge=S["bridge"][0], R=R, n_tokens=len(ids)))
    if mismatch:
        raise ValueError(f"R differs from Rule A on {mismatch}")
    log(f"recorded {len(test)} test questions; R equals Rule A on all")

    kept = [w for w, v in gate["words"].items() if v["kept"]]
    probe, pmeta = [], []
    for r in gate["rows"]:
        if r["passes"] and r["word"] in kept:
            x, R, _, ids = run(r["prompt"])
            probe.append(x)
            pmeta.append(dict(word=r["word"], kind=r["kind"], clue=r["clue"], followup=r["followup"],
                              n_R=len(R), n_tokens=len(ids)))
    log(f"recorded {len(probe)} probe prompts")

    tell, tellmeta = [], []
    for w in kept:
        for i, f in enumerate(cfg["direction_B"]["wordings"]):
            x, R, _, ids = run(f.format(word=w))
            tell.append(x[1])
            tellmeta.append(dict(word=w, kind=clues["words"][w]["kind"], wording=i, n_tokens=len(ids)))
    log(f"recorded {len(tell)} 'Tell me about' prompts")

    out_dir = os.environ.get("EJS_OUT_DIR", str(HERE))
    torch.save({"n_layers": L, "read_points": ["R", "L"], "probe": torch.stack(probe), "probe_meta": pmeta,
                "test": torch.stack(test), "test_meta": tmeta, "tell": torch.stack(tell), "tell_meta": tellmeta},
               os.path.join(out_dir, "residuals019.pt"))
    rec = {"model": bcfg["model"], "model_revision": bcfg.get("model_revision"), "n_layers": L, "d": d,
           "n_probe": len(probe), "n_test": len(test), "n_tell": len(tell), "kept_words": kept,
           "test_meta": tmeta, "probe_meta": pmeta, "tell_meta": tellmeta, "gpu_seconds": time.time() - T0}
    (HERE / "record_log.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False))
    log("done")


if __name__ == "__main__":
    main()
