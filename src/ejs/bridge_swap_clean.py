"""Swap operations that do not undo themselves across consecutive layers.

Three operations on the residual ``h`` with two directions ``V`` (rows ``a``, ``b``) and
``c = V^+ h`` their least-squares coordinates:

- **old exchange**: ``h <- h + V^T (sigma(c) - c)``, ``c`` read from the current (already
  edited) run. Applied twice it is the identity, so at consecutive layers it re-swaps.
- **clean exchange**: ``c0 = V^+ h0`` read once from an unedited run at the same layer and
  position; in the edited run ``h <- h + V^T (sigma(c0) - V^+ h)``. Afterwards the two
  coordinates equal ``sigma(c0)``; applied again it changes nothing.
- **move**: ``h <- h + (h . a)(b - a)``, ``a`` and ``b`` unit, ``h`` the current run.

``SwapEdit`` bundles one layer's edit with the controls of experiment 012: rescaling to a
reference edit, removal of a plane from the edit, and a clamp of some coordinates to the
clean run (``ejs.bridge_swap.clamp_to``).
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field

import torch

from ejs.bridge_swap import clamp_to, project_off, rescale_to, swap_delta


def coords(h: torch.Tensor, V: torch.Tensor) -> torch.Tensor:
    """Least-squares coordinates ``[..., 2]`` of ``h`` on the rows of ``V`` (``[2, d]``)."""
    return h @ torch.linalg.pinv(V.T).T


def clean_exchange_delta(h: torch.Tensor, V: torch.Tensor, c0: torch.Tensor) -> torch.Tensor:
    """Edit that sets the coordinates of ``h`` on ``V``'s rows to ``sigma(c0)``."""
    return (c0.flip(-1) - coords(h, V)) @ V


def old_exchange_delta(h: torch.Tensor, V: torch.Tensor) -> torch.Tensor:
    return swap_delta(h, V)


def move_delta(h: torch.Tensor, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """``(h . a)(b - a)`` for unit ``a`` and ``b``."""
    return (h @ a)[..., None] * (b - a)


@dataclass
class SwapEdit:
    """One layer's edit.

    mode     "clean", "old", "move" or None (no swap: only the clamp)
    V        ``[2, d]`` rows (for "move": row 0 is moved onto row 1; rows must be unit)
    c0       ``[n, 2]`` clean-run coordinates on ``V`` (mode "clean")
    ref_V, ref_c0  reference clean exchange whose edit norm the edit is rescaled to
    off      ``[d, r]`` orthonormal columns removed from the edit (before rescaling)
    clamp_Q, clean  after the edit, the component in ``clamp_Q``'s span is set to
             ``clean``'s (``[n, d]``)
    """
    mode: str | None = None
    V: torch.Tensor | None = None
    c0: torch.Tensor | None = None
    ref_V: torch.Tensor | None = None
    ref_c0: torch.Tensor | None = None
    off: torch.Tensor | None = None
    clamp_Q: torch.Tensor | None = None
    clean: torch.Tensor | None = None
    eps: float = 1e-12


def apply_swap(h: torch.Tensor, e: SwapEdit) -> torch.Tensor:
    """Apply ``e`` to ``h`` (``[..., n, d]``)."""
    if e.mode is not None:
        if e.mode == "clean":
            delta = clean_exchange_delta(h, e.V, e.c0)
        elif e.mode == "old":
            delta = old_exchange_delta(h, e.V)
        elif e.mode == "move":
            delta = move_delta(h, e.V[0], e.V[1])
        else:
            raise ValueError(f"unknown mode {e.mode!r}")
        if e.off is not None:
            delta = project_off(delta, e.off)
        if e.ref_V is not None:
            delta = rescale_to(delta, clean_exchange_delta(h, e.ref_V, e.ref_c0), e.eps)
        h = h + delta
    if e.clamp_Q is not None:
        h = clamp_to(h, e.clamp_Q, e.clean)
    return h


@dataclass
class NormStats:
    """Running sums, per layer, of the mean (over prompt positions) norm of the edit
    ``h_after - h_before`` and of ``h_before`` (batch row 0)."""
    edit: dict = field(default_factory=dict)
    resid: dict = field(default_factory=dict)
    count: dict = field(default_factory=dict)

    def add(self, layer, before, after):
        self.edit[layer] = self.edit.get(layer, 0.0) + float((after - before).norm(dim=-1).mean())
        self.resid[layer] = self.resid.get(layer, 0.0) + float(before.norm(dim=-1).mean())
        self.count[layer] = self.count.get(layer, 0) + 1

    def means(self):
        return {str(l): {"edit_norm": self.edit[l] / self.count[l],
                         "resid_norm": self.resid[l] / self.count[l], "n": self.count[l]}
                for l in sorted(self.count)}


def _out(output):
    return output if torch.is_tensor(output) else output[0]


def _put(output, x):
    return x if torch.is_tensor(output) else (x,) + tuple(output[1:])


@contextmanager
def swapping_clean(blocks, edits: dict[int, SwapEdit], n_prompt: int,
                   stats: NormStats | None = None):
    """While active, block ``l``'s output gets ``apply_swap(edits[l])`` at prompt
    positions ``0 .. n_prompt - 1``. ``stats`` (optional) collects edit norms."""
    handles = []

    def make_hook(layer, e):
        def hook(module, inputs, output):
            x = _out(output)
            sel = x[:, :n_prompt].float()
            out = apply_swap(sel, e)
            if stats is not None:
                stats.add(layer, sel[0], out[0])
            x = x.clone()
            x[:, :n_prompt] = out.to(x.dtype)
            return _put(output, x)
        return hook

    try:
        for layer, e in edits.items():
            handles.append(blocks[layer].register_forward_hook(make_hook(layer, e)))
        yield
    finally:
        for h in handles:
            h.remove()
