"""The harness object of the consulted-bridges code, and a loader for it.

``Harness`` is copied unchanged from https://github.com/pete-finesse/consulted-bridges at
commit 3ef72b3c03b389254a37d5aec7d77d315ad6ab1e, file src/consulted_bridges/load.py. The loader
follows that file's ``load`` for a single-GPU model (``silent_dissent.model.load_model`` with no
device map, then ``.to(device)``; the J-lens and the logit lens built the same way), with two
changes: the model revision is pinned, and the lens file may be read from a local folder
(``EJS_LENS_DIR``), its sha256 checked against the config.
"""
from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass, field

import torch

from ejs.cb.sd import JLens, LogitLens, get_layers, load_model


@dataclass
class Harness:
    model: torch.nn.Module
    tok: object
    lenses: dict                      # {"jlens": JLens, "logit": LogitLens}
    cfg: dict = field(default_factory=dict)

    @property
    def device(self):
        return next(self.model.parameters()).device

    @property
    def out_device(self):
        """Where the unembedding (and so the lenses' maps) live; captured residuals go here."""
        return self.model.get_output_embeddings().weight.device

    @property
    def n_layers(self) -> int:
        return len(get_layers(self.model))

    @property
    def band(self) -> list[int]:
        b = self.cfg.get("band")
        if b:
            return list(range(b[0], b[1] + 1)) if len(b) == 2 else list(b)
        L = self.n_layers
        return list(range(max(0, int(0.7 * L)), L - 1)) or [L - 1]

    def encode(self, text: str) -> list[int]:
        return self.tok(text, add_special_tokens=False)["input_ids"]


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


def load(cfg: dict, device: str = "cuda") -> tuple[Harness, dict]:
    """``cfg`` keys: ``model`` (name), ``model_revision``, ``model_dtype``, ``chat_kwargs``,
    ``lens_repo``, ``lens_file``, ``lens_revision``, ``lens_sha256``. Returns the harness and
    what was loaded."""
    model, tok = load_model(cfg["model"], cfg.get("model_dtype", "bfloat16"), None, cfg.get("chat_kwargs"),
                            revision=cfg.get("model_revision"))
    model = model.to(device)
    lens_dir = os.environ.get("EJS_LENS_DIR")
    info = {"model": cfg["model"], "model_revision": cfg.get("model_revision"),
            "lens_repo": cfg["lens_repo"], "lens_file": cfg["lens_file"], "lens_revision": cfg.get("lens_revision")}
    if lens_dir:
        path = os.path.join(lens_dir, cfg["lens_file"])
        digest = sha256(path)
        info["lens_sha256"] = digest
        if cfg.get("lens_sha256") and digest != cfg["lens_sha256"]:
            raise ValueError(f"lens sha256 {digest} is not the config's {cfg['lens_sha256']}")
        jl = JLens(model, path=path)
    else:
        jl = JLens(model, repo=cfg["lens_repo"], filename=cfg["lens_file"], revision=cfg.get("lens_revision"))
    lenses = {"jlens": jl, "logit": LogitLens(model)}
    return Harness(model, tok, lenses, cfg), info
