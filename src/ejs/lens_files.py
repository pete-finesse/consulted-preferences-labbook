"""Load lens files that record their own target layer.

Some published lenses (``J``/``R`` pairs fitted with ``jlens.fit``) map each
source layer to a target layer other than the last block, and store that target
as an identity anchor row in ``J`` plus a ``provenance`` dict. This loader reads
such a file with ``weights_only=True``, checks the anchor, drops it, and returns
an ordinary ``jlens.lens.JacobianLens`` together with what the file says about
itself.
"""

from __future__ import annotations

import os

import torch


def read_lens_file(path: str, anchor_atol: float = 0.0):
    """Return ``(lens, info)`` for the lens file at ``path``.

    ``info`` holds ``n_prompts``, ``d_model``, ``file_source_layers``,
    ``target_layer`` (from ``provenance``, else ``None``), ``anchor_dropped``
    and ``provenance``. If the target layer is among the stored layers, its
    matrix must equal the identity (to ``anchor_atol``); it is then dropped, so
    ``lens.source_layers`` lists only real source layers.
    """
    from jlens.lens import JacobianLens

    ckpt = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
    if "J" not in ckpt:
        raise ValueError(f"no 'J' in lens file (keys {sorted(ckpt)})")
    J = {int(k): v for k, v in ckpt["J"].items()}
    prov = dict(ckpt.get("provenance") or {})
    target = prov.get("target_layer")
    info = {"n_prompts": int(ckpt["n_prompts"]), "d_model": int(ckpt["d_model"]),
            "file_source_layers": sorted(J), "target_layer": target,
            "anchor_dropped": False, "dtype": str(next(iter(J.values())).dtype),
            "provenance": prov}
    if target is not None and int(target) in J:
        A = J[int(target)].float()
        err = float((A - torch.eye(A.shape[0])).abs().max())
        if err > anchor_atol:
            raise ValueError(f"layer {target} is the target but not the identity "
                             f"(max abs error {err})")
        del J[int(target)]
        info["anchor_dropped"] = True
    lens = JacobianLens(J, n_prompts=info["n_prompts"], d_model=info["d_model"])
    return lens, info


def load_lens(repo: str, filename: str, revision: str | None = None):
    """Download ``filename`` from the Hugging Face model repo ``repo`` (at
    ``revision``) and read it with :func:`read_lens_file`. ``repo`` may also be
    a local folder holding ``filename``."""
    if os.path.isdir(repo):
        path = os.path.join(repo, filename)
    else:
        from huggingface_hub import hf_hub_download

        path = hf_hub_download(repo, filename, revision=revision)
    lens, info = read_lens_file(path)
    info.update({"repo": repo, "filename": filename, "revision": revision})
    return lens, info
