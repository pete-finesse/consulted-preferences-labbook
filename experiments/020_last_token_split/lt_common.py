"""Shared pieces of experiment 020's runners: inputs, 019's directions at read point L, a question's
trial set, and recording a row's trials."""
from __future__ import annotations

import json
import os
import pathlib

import numpy as np
import torch
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def inputs():
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    b15, b19 = ROOT / cfg["base015"], ROOT / cfg["base019"]
    c15 = yaml.safe_load((b15 / "config.yaml").read_text())
    c19 = yaml.safe_load((b19 / "config.yaml").read_text())
    clues = yaml.safe_load((b15 / "clues.yaml").read_text())
    src = json.loads((b15 / "source_rows.json").read_text())
    chk = json.loads((b19 / "checks_results.json").read_text())
    onset = {j["sentence"]: int(j["answer_onset"]) for j in src["jobs"]}
    questions = [q for qs in c15["families"].values() for q in qs]
    family = {q: f for f, qs in c15["families"].items() for q in qs}
    layers = cfg["layers"]
    recognised = [q for q in questions if onset[q] == 54
                  and sum(chk["L"]["V1"][q]["ranks"][l] == 1 for l in layers) >= 3]
    return dict(cfg=cfg, c15=c15, c19=c19, clues=clues, onset=onset, questions=questions, family=family,
                layers=layers, recognised=recognised)


class Directions:
    """019's direction A at read point L (ejs.direction_check.weights / directions on the passing
    probe prompts of each kind), at ``layers``, with a question's left_out prompts left out of its
    bridge's kind (as 019's check V1)."""

    def __init__(self, path, clues, left_out, layers):
        from ejs.direction_check import directions, kind_mean_weights, weights
        self._weights, self._directions, self._kmw = weights, directions, kind_mean_weights
        D = torch.load(path)
        assert D["read_points"] == ["R", "L"]
        self.layers = list(layers)
        self.X = D["probe"][:, 1, self.layers].contiguous()                  # [N, len(layers), d]
        meta = D["probe_meta"]
        self.T = D["test"][:, 1, self.layers].contiguous()                   # [34, len(layers), d]
        self.tmeta = D["test_meta"]
        del D
        kept = list(dict.fromkeys(m["word"] for m in meta))
        self.kind_of = {w: clues["words"][w]["kind"] for w in kept}
        self.kinds = {}
        for w in kept:
            self.kinds.setdefault(self.kind_of[w], []).append(w)
        self.pool = {}
        for k, ws in self.kinds.items():
            idx = [i for i, m in enumerate(meta) if m["kind"] == k]
            fol = sorted({meta[i]["followup"] for i in idx})
            self.pool[k] = dict(idx=idx, labels=np.array([ws.index(meta[i]["word"]) for i in idx]),
                                groups=np.array([fol.index(meta[i]["followup"]) for i in idx]),
                                ident=[(meta[i]["word"], meta[i]["clue"], meta[i]["followup"]) for i in idx])
        self.left_out = left_out
        self._cache = {}

    def kind_directions(self, k, q=None):
        """{word: {layer: [d] float32}} for kind ``k``; with question ``q``'s left-out prompts left
        out if its bridge is of kind ``k``."""
        key = (k, q if q is not None and self.kind_of[self.left_out[q]["bridge"]] == k else None)
        if key not in self._cache:
            P = self.pool[k]
            keep = None
            if key[1] is not None:
                b = self.left_out[q]["bridge"]
                drop = {(b, c, f) for c, f in self.left_out[q]["prompts"]}
                assert drop <= set(P["ident"]), (q, drop)
                keep = np.array([x not in drop for x in P["ident"]])
            C = self._weights(P["labels"], P["groups"], len(self.kinds[k]), keep)
            A = self._directions(C, self.X[P["idx"]]).float()                  # [W, L, d]
            self._cache[key] = {w: {l: A[i, j] for j, l in enumerate(self.layers)}
                                for i, w in enumerate(self.kinds[k])}
        return self._cache[key]

    def check_019(self, chk):
        """Rebuild 019's V1 at read point L (main centring) at these layers and compare its ranks with
        019's checks_results.json. Returns the number of (question, layer) ranks that differ."""
        bad = 0
        for i, m in enumerate(self.tmeta):
            q, b = m["sentence"], m["bridge"]
            k = self.kind_of[b]
            P = self.pool[k]
            drop = {(b, c, f) for c, f in self.left_out[q]["prompts"]}
            keep = np.array([x not in drop for x in P["ident"]])
            c = self._kmw(P["labels"], P["groups"], len(self.kinds[k]), keep)
            Q = self.T[i].double() - torch.einsum("n,nld->ld", c, self.X[P["idx"]].double())
            A = self.kind_directions(k, q)
            ws = self.kinds[k]
            for j, l in enumerate(self.layers):
                cos = torch.stack([torch.nn.functional.cosine_similarity(Q[j], A[w][l].double(), dim=0) for w in ws])
                rank = 1 + int((cos > cos[ws.index(b)]).sum())
                bad += rank != chk["L"]["V1"][q]["ranks"][l]
        return bad

    def get(self, q, w):
        if w not in self.kind_of:
            return None
        return self.kind_directions(self.kind_of[w], q)[w]


def share(trials):
    return float(np.mean([x["follows"] for x in trials])) if trials else None


def boot_ci(values, n, seed):
    """95% interval of the mean, resampling questions."""
    v = np.asarray([x for x in values if x is not None], dtype=float)
    if len(v) == 0:
        return None
    rng = np.random.default_rng(seed)
    m = v[rng.integers(len(v), size=(n, len(v)))].mean(1)
    return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]


def out_dir():
    return os.environ.get("EJS_OUT_DIR", str(HERE))
