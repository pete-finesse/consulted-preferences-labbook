"""Concept directions, their two nulls, and the own-word check."""

from __future__ import annotations

import numpy as np


def single_token_concepts(tokenizer, candidates: list[str], n: int) -> list[str]:
    """The first ``n`` candidates whose form with a leading space is one token."""
    kept = [c for c in candidates
            if len(tokenizer(" " + c, add_special_tokens=False)["input_ids"]) == 1]
    if len(kept) < n:
        raise ValueError(f"only {len(kept)} single-token candidates, need {n}")
    return kept[:n]


def concept_directions(acts: np.ndarray) -> np.ndarray:
    """``acts`` is ``[n_concepts, n_templates, d]``. Each concept's mean
    activation minus the mean of all activations: ``[n_concepts, d]``."""
    return acts.mean(axis=1) - acts.reshape(-1, acts.shape[-1]).mean(axis=0)


def null_shuffled(acts: np.ndarray, n: int, rng: np.random.Generator):
    """Null A: the mean of one activation per template, each from a different
    random concept, minus the mean of all activations. Returns the directions
    ``[n, d]`` and the concepts used ``[n, n_templates]``."""
    n_c, n_t, _ = acts.shape
    grand = acts.reshape(-1, acts.shape[-1]).mean(axis=0)
    used = np.stack([rng.choice(n_c, size=n_t, replace=False) for _ in range(n)])
    dirs = np.stack([acts[u, np.arange(n_t)].mean(axis=0) for u in used]) - grand
    return dirs, used


def null_activation_shaped(acts: np.ndarray, n: int, rng: np.random.Generator):
    """Null B: random Gaussian-weighted sums of the centred activations."""
    flat = acts.reshape(-1, acts.shape[-1])
    centred = flat - flat.mean(axis=0)
    return rng.standard_normal((n, flat.shape[0])) @ centred


def normalise_word(s: str) -> str:
    return s.replace(" ", "").strip().lower()


def own_word_hit(token_strings: list[str], word: str) -> bool:
    """True if one of the chosen tokens equals ``word`` after stripping spaces
    and lower-casing."""
    w = normalise_word(word)
    return any(normalise_word(t) == w for t in token_strings)
