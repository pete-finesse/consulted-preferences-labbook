"""Three ways to exchange two words in the residual stream, applied at every
position (from ``start``) of the output of every block in a layer set.

``V`` holds the two words' directions as rows (``[2, d]``), ``P = pinv(V^T)``
(so ``c = h @ P.T`` are the coordinates ``V^+ h``), and ``sigma`` exchanges the
two coordinates.

- **Old exchange** (experiments 005 and 007): ``h <- h + V (sigma(c) - c)``
  with ``c = V^+ h`` read from the current, already edited run. It is its own
  inverse, so applying it at consecutive layers re-reads edited coordinates and
  an even number of layers mostly cancels. Implemented with
  :func:`ejs.swap.swap_edit`, unchanged.
- **Clean exchange**: run the prompt unedited once and record
  ``c0 = V^+ h0`` at every layer and position; in the edited run set
  ``h <- h + V (sigma(c0) - V^+ h)``. Afterwards the two coordinates equal
  ``sigma(c0)``, so a second application changes nothing.
- **Move**: ``h <- h + (h . a)(b - a)`` with ``a`` and ``b`` the unit
  directions of the word moved from and the word moved to.
"""

from __future__ import annotations

from contextlib import contextmanager
from typing import Callable

import torch

from ejs.swap import swap_edit

Edit = Callable[[torch.Tensor], torch.Tensor]


def _dt(h: torch.Tensor) -> torch.dtype:
    return torch.promote_types(h.dtype, torch.float32)


def pinv_rows(V: torch.Tensor) -> torch.Tensor:
    """``pinv(V^T)`` for ``V`` ``[2, d]``, as :func:`ejs.swap.swapping` builds it."""
    return torch.linalg.pinv(V.float().T)


def coords(h: torch.Tensor, P: torch.Tensor) -> torch.Tensor:
    """Coordinates ``V^+ h`` (``[..., 2]``) of ``h`` (``[..., d]``), computed in
    at least float32 as :func:`ejs.swap.swap_edit` does."""
    dt = _dt(h)
    return h.to(dt) @ P.to(dt).T


def old_exchange(h: torch.Tensor, V: torch.Tensor, P: torch.Tensor | None = None) -> torch.Tensor:
    """The old exchange: exactly :func:`ejs.swap.swap_edit`."""
    return swap_edit(h, V, P)


def clean_exchange(h: torch.Tensor, V: torch.Tensor, c0: torch.Tensor,
                   P: torch.Tensor | None = None) -> torch.Tensor:
    """``h <- h + V (sigma(c0) - V^+ h)``. ``c0`` (``[..., 2]``) are the clean
    coordinates at the same positions as ``h`` (``[..., d]``)."""
    if P is None:
        P = torch.linalg.pinv(V.T)
    dt = _dt(h)
    hf, V, P, c0 = h.to(dt), V.to(dt), P.to(dt), c0.to(dt)
    c = hf @ P.T
    return (hf + (c0.flip(-1) - c) @ V).to(h.dtype)


def move(h: torch.Tensor, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """``h <- h + (h . a)(b - a)`` with ``a``, ``b`` scaled to unit length:
    the component along the word moved from is put on the word moved to."""
    dt = _dt(h)
    hf, a, b = h.to(dt), a.to(dt), b.to(dt)
    a = a / a.norm()
    b = b / b.norm()
    s = hf @ a
    return (hf + s[..., None] * (b - a)).to(h.dtype)


def _apply(x: torch.Tensor, fn: Edit, start: int) -> torch.Tensor:
    """``fn`` on positions ``start:`` of ``x`` (``[batch, seq, d]``); the same
    steps as :func:`ejs.swap._swap_from`."""
    if start == 0:
        return fn(x)
    out = x.clone()
    out[:, start:] = fn(x[:, start:])
    return out


@contextmanager
def editing(blocks, edits: dict[int, Edit], start: int = 0):
    """While active, every forward pass replaces the output of block ``l`` (at
    positions ``start:``) with ``edits[l](output)``."""
    handles = []

    def make_hook(fn):
        def hook(module, inputs, output):
            if torch.is_tensor(output):
                return _apply(output, fn, start)
            return (_apply(output[0], fn, start),) + tuple(output[1:])
        return hook

    try:
        for layer, fn in edits.items():
            handles.append(blocks[layer].register_forward_hook(make_hook(fn)))
        yield
    finally:
        for h in handles:
            h.remove()


@contextmanager
def recording(blocks, layers):
    """While active, forward passes store the output of each block in
    ``layers`` (unchanged, detached) in the yielded dict ``{l: [batch, seq, d]}``."""
    store: dict[int, torch.Tensor] = {}
    handles = []

    def make_hook(layer):
        def hook(module, inputs, output):
            x = output if torch.is_tensor(output) else output[0]
            store[layer] = x.detach().clone()
        return hook

    try:
        for layer in layers:
            handles.append(blocks[layer].register_forward_hook(make_hook(layer)))
        yield store
    finally:
        for h in handles:
            h.remove()


def old_edits(vectors: dict[int, torch.Tensor]) -> dict[int, Edit]:
    """Old-exchange edits for ``{l: V [2, d]}``, with ``V`` and ``P`` built as
    :func:`ejs.swap.swapping` builds them."""
    out = {}
    for layer, V in vectors.items():
        Vf = V.float()
        P = torch.linalg.pinv(Vf.T)
        out[layer] = (lambda Vf, P: lambda x: swap_edit(x, Vf.to(x.device), P.to(x.device)))(Vf, P)
    return out


def clean_coords(vectors: dict[int, torch.Tensor], h0: dict[int, torch.Tensor],
                 start: int = 0) -> dict[int, torch.Tensor]:
    """``c0 = V^+ h0`` at positions ``start:`` for each layer (``[batch, seq-start, 2]``)."""
    return {l: coords(h0[l][:, start:], pinv_rows(V).to(h0[l].device))
            for l, V in vectors.items()}


def clean_edits(vectors: dict[int, torch.Tensor], c0: dict[int, torch.Tensor]) -> dict[int, Edit]:
    """Clean-exchange edits for ``{l: V [2, d]}`` and clean coordinates ``c0``
    from :func:`clean_coords` (same ``start``)."""
    out = {}
    for layer, V in vectors.items():
        Vf = V.float()
        P = torch.linalg.pinv(Vf.T)
        c = c0[layer]
        out[layer] = (lambda Vf, P, c: lambda x: clean_exchange(
            x, Vf.to(x.device), c.to(x.device), P.to(x.device)))(Vf, P, c)
    return out


def move_edits(vectors: dict[int, torch.Tensor]) -> dict[int, Edit]:
    """Move edits for ``{l: V [2, d]}``: from row 0 to row 1."""
    out = {}
    for layer, V in vectors.items():
        Vf = V.float()
        out[layer] = (lambda a, b: lambda x: move(x, a.to(x.device), b.to(x.device)))(Vf[0], Vf[1])
    return out


def wilson(k: int, n: int, z: float = 1.96):
    """95% Wilson interval for ``k`` successes in ``n`` trials."""
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / den
    return [c - h, c + h]
