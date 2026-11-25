"""Edits from ``ejs.swap_clean`` applied at a chosen set of prompt positions,
and the position groups of a one-turn chat prompt.

:func:`ejs.swap_clean.editing` applies an edit from a start position on; here
the edit is applied only at the listed positions and every other position is
left as it is.
"""

from __future__ import annotations

from contextlib import contextmanager

import torch

from ejs.swap_clean import Edit, clean_exchange, coords, pinv_rows


def _apply_at(x: torch.Tensor, fn: Edit, idx: torch.Tensor) -> torch.Tensor:
    """``fn`` on positions ``idx`` of ``x`` (``[batch, seq, d]``)."""
    out = x.clone()
    out[:, idx] = fn(x[:, idx])
    return out


@contextmanager
def editing_at(blocks, edits: dict[int, Edit], positions):
    """While active, every forward pass replaces the output of block ``l`` at
    ``positions`` (a list of indices) with ``edits[l]`` of it."""
    handles = []
    idx_cpu = torch.as_tensor(list(positions), dtype=torch.long)

    def make_hook(fn):
        def hook(module, inputs, output):
            x = output if torch.is_tensor(output) else output[0]
            y = _apply_at(x, fn, idx_cpu.to(x.device))
            return y if torch.is_tensor(output) else (y,) + tuple(output[1:])
        return hook

    try:
        for layer, fn in edits.items():
            handles.append(blocks[layer].register_forward_hook(make_hook(fn)))
        yield
    finally:
        for h in handles:
            h.remove()


def clean_edits_at(vectors: dict[int, torch.Tensor], h0: dict[int, torch.Tensor],
                   positions) -> dict[int, Edit]:
    """Clean-exchange edits whose clean coordinates ``c0 = V^+ h0`` are read at
    ``positions`` of the unedited run, for use with :func:`editing_at`."""
    idx = torch.as_tensor(list(positions), dtype=torch.long)
    out = {}
    for layer, V in vectors.items():
        Vf = V.float()
        P = pinv_rows(Vf)
        hl = h0[layer]
        c = coords(hl[:, idx.to(hl.device)], P.to(hl.device))
        out[layer] = (lambda Vf, P, c: lambda x: clean_exchange(
            x, Vf.to(x.device), c.to(x.device), P.to(x.device)))(Vf, P, c)
    return out


def chat_position_groups(tokenizer, text: str, prefill: str, end_marker: str,
                         chat_kwargs: dict | None = None) -> dict:
    """Token positions of a one-user-turn chat prompt with ``prefill``, built
    as :func:`ejs.activations.prompt_ids` builds it.

    ``user``: tokens that overlap the user's text. ``after``: every token that
    starts after the user turn's end marker (``end_marker``, one token), up to
    and including the prefill. Also returns the ids, the marker position and
    each group's decoded tokens.
    """
    rendered = tokenizer.apply_chat_template(
        [{"role": "user", "content": text}], add_generation_prompt=True,
        tokenize=False, **(chat_kwargs or {}))
    enc = tokenizer(rendered + prefill, add_special_tokens=False, return_offsets_mapping=True)
    ids, offs = list(enc["input_ids"]), [tuple(o) for o in enc["offset_mapping"]]
    c0 = rendered.index(text)
    c1 = c0 + len(text)
    m0 = rendered.index(end_marker, c1)
    m1 = m0 + len(end_marker)
    user = [i for i, (a, b) in enumerate(offs) if a < c1 and b > c0]
    marker = [i for i, (a, b) in enumerate(offs) if a < m1 and b > m0]
    after = [i for i, (a, b) in enumerate(offs) if a >= m1]
    if len(marker) != 1 or offs[marker[0]] != (m0, m1):
        raise ValueError(f"end marker {end_marker!r} is not one token")
    if not user or set(user) & set(marker) or user[-1] >= marker[0]:
        raise ValueError("user text overlaps the end marker")
    if not after or after[0] != marker[0] + 1 or after[-1] != len(ids) - 1:
        raise ValueError("tokens after the marker do not run to the end of the prompt")
    dec = lambda ps: [tokenizer.decode([ids[p]]) for p in ps]  # noqa: E731
    return {"ids": ids, "user": user, "after": after, "marker": marker[0],
            "user_tokens": dec(user), "after_tokens": dec(after)}
