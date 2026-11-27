"""Experiment 021: the nearest lens tokens of 019's 67 kept words (Rule G and plain lists) and of 20
random tokens, at layers 24, 40 and 57. No forward pass: loads the J-lens file, and from the pinned
model revision only the tokenizer, the config, and the weight shards that hold the output matrix and
the final norm weight. Writes neighbours.json here.
Usage (repo root): python experiments/021_lens_neighbours/run_neighbours.py
Needs EJS_LENS_DIR (the folder the lens file is downloaded into) and a GPU (CPU works, slowly).
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

import numpy as np
import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f} s] {msg}", flush=True)


def byte_decoder():
    """Inverse of the byte-level BPE byte-to-character table (GPT-2's bytes_to_unicode)."""
    bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) + list(range(ord("®"), ord("ÿ") + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return {chr(c): b for b, c in zip(bs, cs)}


def find_key(wm, name, what):
    if name in wm:
        return name
    c = [k for k in wm if k.endswith(what) and "layers" not in k and "visual" not in k and not k.startswith("mtp")]
    if len(c) != 1:
        raise KeyError(f"no unique checkpoint key for {name}: {c}")
    return c[0]


def main():
    sys.path.insert(0, str(ROOT / "src"))
    from huggingface_hub import hf_hub_download
    from safetensors import safe_open
    from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer

    from ejs.cb.load import sha256
    from ejs.cb.sd import get_final_norm, load_lens
    from ejs.cb.text import word_tokens
    from ejs.neighbours import lens_directions, norm_gain_from_weight, plain, rule_g

    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    b15, b19 = ROOT / cfg["base015"], ROOT / cfg["base019"]
    c15 = yaml.safe_load((b15 / "config.yaml").read_text())
    clues = yaml.safe_load((b15 / "clues.yaml").read_text())
    rec19 = json.loads((b19 / "record_log.json").read_text())
    chk19 = json.loads((b19 / "checks_results.json").read_text())
    lens19 = json.loads((b19 / "lens_log.json").read_text())
    name, rev = c15["model"], c15["model_revision"]
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    torch.set_grad_enabled(False)

    # ---------------------------------------------------------------- words and kinds
    words = rec19["kept_words"]
    kind = {w: clues["words"][w]["kind"] for w in words}
    kinds = chk19["kinds"]                               # 019's grouping (its order within a kind)
    assert {k: set(v) for k, v in kinds.items()} == {k: {w for w in words if kind[w] == k} for k in kinds}, \
        "kinds differ from 019's"
    assert len(words) == 67

    # ---------------------------------------------------------------- tokenizer, config, weights, lens
    tok = AutoTokenizer.from_pretrained(name, revision=rev)
    mcfg = AutoConfig.from_pretrained(name, revision=rev)
    with torch.device("meta"):
        meta = AutoModelForCausalLM.from_config(mcfg, dtype=torch.bfloat16)
    pname = {id(p): n for n, p in meta.named_parameters()}
    out_name = pname[id(meta.get_output_embeddings().weight)]
    norm_meta = get_final_norm(meta)
    norm_name = pname[id(norm_meta.weight)]
    idx = json.load(open(hf_hub_download(name, "model.safetensors.index.json", revision=rev)))["weight_map"]
    k_out = find_key(idx, out_name, "lm_head.weight")
    k_norm = find_key(idx, norm_name, "norm.weight")
    shards = sorted({idx[k_out], idx[k_norm]})
    log(f"meta {type(meta).__name__}: output {out_name} -> {k_out}, norm {norm_name} -> {k_norm} "
        f"({type(norm_meta).__name__}); shards {shards}")
    T = {}
    for s in shards:
        p = hf_hub_download(name, s, revision=rev)
        with safe_open(p, "pt") as f:
            for k in (k_out, k_norm):
                if k in f.keys():
                    T[k] = f.get_tensor(k)
    log("weights read")
    W = T[k_out].to(torch.bfloat16).to(dev)             # the model's dtype, as loaded by the harness
    gain = norm_gain_from_weight(norm_meta, T[k_norm])
    lens_dir = os.environ["EJS_LENS_DIR"]
    lp = hf_hub_download(c15["lens_repo"], c15["lens_file"], revision=c15["lens_revision"], local_dir=lens_dir)
    digest = sha256(lp)
    if digest != c15["lens_sha256"]:
        raise ValueError(f"lens sha256 {digest} is not 015's {c15['lens_sha256']}")
    J, n_prompts = load_lens(lp)
    log(f"lens read; fitted layers {min(J)}-{max(J)}")

    # ---------------------------------------------------------------- tokens
    V = len(tok)
    assert W.shape[0] >= V
    valid = torch.zeros(W.shape[0], dtype=torch.bool, device=dev)
    valid[:V] = True
    h = type("H", (), {"tok": tok})()
    hid = {w: ids[0] for w, ids in word_tokens(h, words, dedupe=False).items()}
    assert all(hid[w] == lens19["tokens"][w][0] for w in words), "harness tokens differ from 019's"
    bd = byte_decoder()

    def show(i):
        s = tok.decode([i])
        if "�" in s:
            raw = tok.convert_ids_to_tokens(i)
            try:
                s = "<" + " ".join(f"{bd[c]:02x}" for c in raw) + ">"
            except KeyError:
                pass
        return s

    def own_tokens(w):
        out = {}
        for f in cfg["own_forms"]:
            sp = f.format(w=w, lower=w.lower(), cap=w[:1].upper() + w[1:], upper=w.upper())
            for i in tok(sp, add_special_tokens=False)["input_ids"]:
                out.setdefault(i, []).append(sp)
        return out

    special = set(tok.all_special_ids) | {int(i) for i in getattr(tok, "added_tokens_decoder", {})}
    rng = np.random.default_rng(cfg["random"]["seed"])
    ours = set(hid.values())
    pool = np.array([i for i in range(V) if i not in special and i not in ours])
    r_ids = [int(x) for x in rng.choice(pool, size=cfg["random"]["n"], replace=False)]
    r_kind = [kind[words[int(rng.integers(len(words)))]] for _ in r_ids]

    queries = [dict(word=w, kind=kind[w], token=hid[w], controls=[x for x in kinds[kind[w]] if x != w],
                    own=own_tokens(w)) for w in words]
    queries += [dict(word=None, kind=k, token=t, controls=list(kinds[k]), own={t: ["random token"]})
                for t, k in zip(r_ids, r_kind)]
    K, ms = cfg["top_k"], cfg["min_survive"]
    res = {"load": {"model": name, "model_revision": rev, "lens_repo": c15["lens_repo"], "lens_file": c15["lens_file"],
                    "lens_revision": c15["lens_revision"], "lens_sha256": digest, "lens_n_prompts": n_prompts,
                    "meta_class": type(meta).__name__, "norm_class": type(norm_meta).__name__,
                    "output_key": k_out, "norm_key": k_norm, "shards": shards},
           "vocab": {"tokenizer_ids": V, "output_rows": int(W.shape[0]), "n_special_or_added": len(special)},
           "gain": {"mean": float(gain.mean()), "min": float(gain.min()), "max": float(gain.max())},
           "centred": False, "layers": cfg["layers"], "random_tokens": r_ids, "random_kinds": r_kind,
           "queries": []}
    for q in queries:
        res["queries"].append(dict(word=q["word"], kind=q["kind"], token=q["token"], token_str=show(q["token"]),
                                   controls=q["controls"],
                                   own_tokens={str(i): dict(str=show(i), forms=f) for i, f in q["own"].items()},
                                   layers={}))
    for L in cfg["layers"]:
        D = lens_directions(W, gain.to(dev), J[L].to(dev) if L in J else None)
        log(f"layer {L}: directions {tuple(D.shape)}")
        for q, r in zip(queries, res["queries"]):
            t = q["token"]
            own = [int(i) for i in q["own"]]
            ids, cs = plain(D, t, valid, K + 1)
            ctrl = [hid[c] for c in q["controls"]]
            g = rule_g(D, D[t], ctrl, valid, K + 1, ms, extra=own)
            r["layers"][str(L)] = {
                "plain": [dict(id=i, str=show(i), cos=c, own=i in q["own"]) for i, c in zip(ids, cs)],
                "rule_g": [dict(id=i, str=show(i), cos=c, survive=s, own=i in q["own"])
                           for i, c, s in zip(g["ids"], g["cos"], g["survive"])],
                "n_dropped": g["n_dropped"], "survive_query": g["survive_query"],
                "own_in_rule_g": {str(i): dict(rank=v[0], cos=v[1], survive=v[2]) for i, v in g["extra"].items()}}
        del D
        torch.cuda.empty_cache()
    # each list keeps top_k + 1 entries, so that rank top_k exists with the query token removed.
    # Mean cosine at the report ranks: as ranked (rank 1 is the query token itself), and with the query
    # token removed from its own list
    rm = {}
    for grp, sel in (("words", lambda r: r["word"] is not None), ("random", lambda r: r["word"] is None)):
        for L in cfg["layers"]:
            for lst in ("rule_g", "plain"):
                for drop_self in (False, True):
                    vals = {k: [] for k in cfg["report_ranks"]}
                    for r in res["queries"]:
                        if not sel(r):
                            continue
                        cs = [x["cos"] for x in r["layers"][str(L)][lst] if not (drop_self and x["id"] == r["token"])]
                        for k in cfg["report_ranks"]:
                            if len(cs) >= k:
                                vals[k].append(cs[k - 1])
                    rm[f"{grp}|{L}|{lst}|{'without_self' if drop_self else 'as_ranked'}"] = {
                        str(k): float(np.mean(v)) if v else None for k, v in vals.items()}
    res["rank_means"] = rm
    res["seconds"] = time.time() - T0
    (HERE / "neighbours.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    log("done")


if __name__ == "__main__":
    main()
