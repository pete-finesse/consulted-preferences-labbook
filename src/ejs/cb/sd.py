"""The parts of the Silent Dissent code that the consulted-bridges harness uses.

The consulted-bridges harness (https://github.com/pete-finesse/consulted-bridges, commit
3ef72b3c03b389254a37d5aec7d77d315ad6ab1e) depends on the public package
https://github.com/ziangni-sys/silent-dissent at commit
fe78a9f9240efd334b9c3482e08b2c9c028ace18 (MIT licence, Copyright (c) 2026 Ziang Ni and
Peng Zou) for model loading, block access, the J-lens directions, prompt rendering and word
tokens (its ``pyproject.toml``). The functions below are copied from that commit unchanged,
from the files named above each one, so that the harness runs without that package.
"""
from __future__ import annotations

import re

import torch

# ---------------------------------------------------------------- silent_dissent/model.py

_LAYER_PATHS = ("model.layers", "model.language_model.layers", "transformer.h", "gpt_neox.layers", "model.decoder.layers")
_NORM_PATHS = (
    "model.norm",
    "model.language_model.norm",
    "transformer.ln_f",
    "gpt_neox.final_layer_norm",
    "model.decoder.final_layer_norm",
)


def _resolve(obj, paths):
    for path in paths:
        cur = obj
        try:
            for part in path.split("."):
                cur = getattr(cur, part)
        except AttributeError:
            continue
        return cur
    raise AttributeError(f"none of {paths} found on {type(obj).__name__}")


def get_layers(model) -> torch.nn.ModuleList:
    return _resolve(model, _LAYER_PATHS)


def get_final_norm(model) -> torch.nn.Module:
    return _resolve(model, _NORM_PATHS)


def layer_output(out):
    """Decoder blocks return a tensor (newer transformers) or a tuple."""
    return out[0] if isinstance(out, tuple) else out


def replace_layer_output(out, new_h):
    return (new_h,) + tuple(out[1:]) if isinstance(out, tuple) else new_h


def load_model(name: str, dtype: str = "bfloat16", device_map: str | None = "auto",
               chat_template_kwargs: dict | None = None, revision: str | None = None):
    # One addition: ``revision`` (passed to from_pretrained) so the model revision can be pinned.
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(name, revision=revision)
    tok.sd_template_kwargs = dict(chat_template_kwargs or {})  # read by prompts.render
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    torch_dtype = getattr(torch, dtype)
    try:
        model = AutoModelForCausalLM.from_pretrained(name, dtype=torch_dtype, device_map=device_map, revision=revision)
    except TypeError:  # transformers < 4.56
        model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch_dtype, device_map=device_map,
                                                     revision=revision)
    model.eval()
    return model, tok


# ---------------------------------------------------------------- silent_dissent/jlens.py

def load_lens(path: str) -> tuple[dict[int, torch.Tensor], int]:
    ck = torch.load(path, map_location="cpu", weights_only=True)
    if "J" not in ck:
        raise ValueError(f"{path} is not a Jacobian-lens file (keys {sorted(ck)}); a fit checkpoint?")
    return {int(l): J.float() for l, J in ck["J"].items()}, int(ck["n_prompts"])


# ---------------------------------------------------------------- silent_dissent/lenses.py

class Lens:
    name = "base"

    def logits(self, h: torch.Tensor, layer: int) -> torch.Tensor:
        raise NotImplementedError

    def direction(self, token_id: int, layer: int) -> torch.Tensor:
        raise NotImplementedError


def _norm_gain(norm: torch.nn.Module) -> torch.Tensor | None:
    """Elementwise gain of the final norm.

    For RMS-style norms this is read off empirically as norm(ones), which covers
    both w and (1 + w) parameterisations (Gemma, Qwen3-Next / Qwen3.5) without
    per-architecture special cases. LayerNorm (mean-subtracting) uses its weight.
    """
    w = getattr(norm, "weight", None)
    if w is None:
        return None
    if isinstance(norm, torch.nn.LayerNorm):
        return w
    with torch.no_grad():
        return norm(torch.ones(1, w.shape[-1], dtype=w.dtype, device=w.device))[0].float()


def _final_softcap(model) -> float | None:
    """Final-logit soft cap (Gemma 2 / 4: logits = c * tanh(logits / c)), or None."""
    cfg = getattr(model, "config", None)
    text = cfg.get_text_config() if hasattr(cfg, "get_text_config") else cfg
    return getattr(text, "final_logit_softcapping", None)


class LogitLens(Lens):
    """unembed(final_norm(h)), soft-capped like the model's own logits (a monotone map, so ranks
    are those of the uncapped logits). At the last layer this reproduces the model logits."""

    name = "logit"

    def __init__(self, model):
        self.norm = get_final_norm(model)
        self.unembed = model.get_output_embeddings()
        self.softcap = _final_softcap(model)

    def _decode(self, h: torch.Tensor) -> torch.Tensor:
        logits = self.unembed(self.norm(h))
        if self.softcap:  # in float32: a bf16 tanh would merge near-saturated logits into ties
            logits = self.softcap * torch.tanh(logits.float() / self.softcap)
        return logits

    def logits(self, h, layer):
        return self._decode(h)

    def direction(self, token_id, layer):
        w = self.unembed.weight[token_id].float()
        gain = _norm_gain(self.norm)
        return w * gain.float() if gain is not None else w


class AffineLens(LogitLens):
    """unembed(final_norm(A_l h + b_l)) with per-layer translators (only the J-lens subclass is used here)."""

    name = "affine"

    def _translate(self, h, layer):
        if layer not in self.maps:
            return h
        W, b = self.maps[layer]
        out = h.to(W.dtype) @ W.T
        if b is not None:
            out = out + b.to(out.dtype)
        return out.to(h.dtype)

    def logits(self, h, layer):
        return self._decode(self._translate(h, layer))

    def direction(self, token_id, layer):
        d = super().direction(token_id, layer)
        if layer not in self.maps:
            return d
        return self.maps[layer][0].float().T @ d  # pull back through A_l


class JLens(AffineLens):
    """Jacobian lens: unembed(final_norm(J_l h)), J_l = E[d h_final / d h_l].

    Layers without a J_l (the final layer, which is the fitting target) use the
    identity, so the last layer reproduces the model output exactly.
    `direction` is J_l^T times the logit-lens token direction.
    """

    name = "jlens"

    def __init__(self, model, path: str | None = None, repo: str | None = None, filename: str | None = None,
                 revision: str | None = None):
        if path is None:
            from huggingface_hub import hf_hub_download

            path = hf_hub_download(repo, filename, revision=revision)
        LogitLens.__init__(self, model)
        dev = self.unembed.weight.device
        J, self.n_prompts = load_lens(path)
        d = self.unembed.weight.shape[1]
        if next(iter(J.values())).shape != (d, d):
            raise ValueError(f"{path}: J is {tuple(next(iter(J.values())).shape)}, model d_model is {d}")
        self.maps = {l: (M.to(dev), None) for l, M in J.items()}


# ---------------------------------------------------------------- silent_dissent/prompts.py

ANSWER_PREFIX = "The answer is"


def render(tokenizer, messages: list[dict], prefix: str = ANSWER_PREFIX) -> str:
    """Apply the chat template and append the forced answer prefix.

    Templates that reject a system role (e.g. Gemma) get the system prompt
    folded into the first user message. Extra template arguments (e.g.
    enable_thinking=False for Qwen3.x) come from `tokenizer.sd_template_kwargs`,
    set by `load_model`.
    """
    kw = getattr(tokenizer, "sd_template_kwargs", None) or {}
    try:
        text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, **kw)
    except Exception:
        if messages and messages[0]["role"] == "system":
            sys_msg, rest = messages[0], [dict(m) for m in messages[1:]]
            rest[0]["content"] = sys_msg["content"] + "\n\n" + rest[0]["content"]
            text = tokenizer.apply_chat_template(rest, tokenize=False, add_generation_prompt=True, **kw)
        else:
            raise
    return text + prefix


# ---------------------------------------------------------------- silent_dissent/entity_facts.py

STOPWORDS = {
    "the", "of", "a", "an", "and", "de", "del", "della", "di", "da", "van", "von", "der", "den", "la", "le",
    "el", "al", "bin", "ibn", "y", "du", "des", "st", "saint", "sir", "jr", "sr", "city", "university", "college",
    "inc", "ltd", "company", "corporation", "co", "group", "games", "studios", "studio", "entertainment",
    "software", "interactive", "republic", "kingdom", "new", "north", "south", "east", "west",
}


PROBE_MODES = ("words", "last_word")


def probe_tokens(tok, name: str, mode: str = "words") -> list[int]:
    """First token of " <word>" for each content word of `name` (a lens hit on any of them
    counts as the entity); mode "last_word": only the last content word (a person's surname).
    Falls back to the first token of the name."""
    if mode not in PROBE_MODES:
        raise ValueError(f"unknown probe mode {mode!r}")
    words = [w for w in re.findall(r"[^\W_]+(?:['’][^\W_]+)?", name) if w.lower() not in STOPWORDS and len(w) >= 3]
    if mode == "last_word":
        words = words[-1:]
    ids = []
    for w in words:
        t = tok(" " + w, add_special_tokens=False)["input_ids"]
        if t and t[0] not in ids:
            ids.append(t[0])
    return ids or tok(" " + name, add_special_tokens=False)["input_ids"][:1]
