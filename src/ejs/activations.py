"""Prompts and last-position residuals."""

from __future__ import annotations

import torch


def prompt_ids(tokenizer, text: str, chat_template: bool = True,
               prefill: str | None = None, chat_kwargs: dict | None = None) -> list[int]:
    """Token ids for one prompt.

    With ``chat_template=True``: one user turn through the tokenizer's chat
    template, with the generation prompt added, and ``prefill`` (if given)
    appended as the start of the reply. Otherwise the raw text (and
    ``prefill`` after a space), with a start token prepended if the tokenizer
    has one and did not add it. ``chat_kwargs`` are passed to the chat
    template (e.g. ``{"enable_thinking": False}``).

    Raises if the result does not hold exactly one start token (when the
    tokenizer has one).
    """
    if chat_template and prefill is not None:
        rendered = tokenizer.apply_chat_template(
            [{"role": "user", "content": text}],
            add_generation_prompt=True, tokenize=False, **(chat_kwargs or {}))
        ids = list(tokenizer(rendered + prefill, add_special_tokens=False)["input_ids"])
    elif chat_template:
        out = tokenizer.apply_chat_template(
            [{"role": "user", "content": text}],
            add_generation_prompt=True, tokenize=True, **(chat_kwargs or {}))
        if hasattr(out, "keys"):
            out = out["input_ids"]
        ids = list(out[0] if out and isinstance(out[0], list) else out)
    else:
        if prefill is not None:
            text = text + " " + prefill
        ids = list(tokenizer(text, add_special_tokens=True)["input_ids"])
        bos = getattr(tokenizer, "bos_token_id", None)
        if bos is not None and (not ids or ids[0] != bos):
            ids = [bos] + ids
    bos = getattr(tokenizer, "bos_token_id", None)
    if bos is not None:
        n_bos = sum(1 for t in ids if t == bos)
        if n_bos != 1:
            raise ValueError(f"expected one start token, found {n_bos} in {text!r}")
    return [int(t) for t in ids]


@torch.no_grad()
def last_position_residuals(lm, ids_list: list[list[int]], layers: list[int]) -> dict:
    """Residual at the last position after block ``l`` (the hook point the
    lens uses for layer ``l``), for each prompt. ``lm`` is a
    ``jlens.hf.HFLensModel``. Returns ``{layer: float32 tensor [n, d]}`` on
    the CPU."""
    from jlens.hooks import ActivationRecorder

    out = {layer: [] for layer in layers}
    for ids in ids_list:
        x = torch.tensor([ids], device=lm.input_device)
        with ActivationRecorder(lm.layers, at=layers) as rec:
            lm.forward(x)
        for layer in layers:
            out[layer].append(rec.activations[layer][0, -1].float().cpu())
    return {layer: torch.stack(v) for layer, v in out.items()}
