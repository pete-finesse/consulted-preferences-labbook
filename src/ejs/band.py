"""Per-layer measures that locate the layers where the J-space acts as a
workspace, and the fixed rules that turn them into a band.

Five measures, one value per lens layer:

- M1 ``cka_matrix``: similarity of lens-vector geometry between every pair of
  layers (linear CKA of the cosine-similarity matrices of a fixed token sample).
- M2 ``dims_for_variance``: share of residual dimensions needed to hold a
  given share of the variance of the lens vectors of a fixed token sample.
- M3 ``topk_hits``: how often the model's next token is among the lens's top k.
- M4 ``excess_kurtosis``: excess kurtosis of the lens read-out over the
  vocabulary, per position (averaged by the caller).
- M5 ``persistence``: how often the lens's top token at one position is still
  top ``delta`` positions later, as a log ratio to a position-shuffled null.

``band_rules`` and ``contiguous_blocks`` apply the decision rules.
"""

from __future__ import annotations

import copy

import numpy as np
import torch

from ejs.dictionary import _norm_and_head, norm_gain


# ---------------------------------------------------------------- token sample

def ordinary_token_ids(tokenizer) -> np.ndarray:
    """Token ids ``0 .. len(tokenizer) - 1`` that are neither special nor added
    tokens (for Gemma this drops ``<unusedN>``, image and turn tokens)."""
    excluded = set(int(i) for i in tokenizer.added_tokens_decoder)
    excluded |= set(int(i) for i in tokenizer.all_special_ids)
    return np.array([i for i in range(len(tokenizer)) if i not in excluded],
                    dtype=np.int64)


def sample_tokens(tokenizer, n: int, seed: int) -> np.ndarray:
    """``n`` distinct ordinary token ids drawn uniformly, in draw order (so the
    first ``m`` are themselves a uniform sample of ``m``)."""
    ids = ordinary_token_ids(tokenizer)
    return np.random.default_rng(seed).permutation(ids)[:n]


# ------------------------------------------------------------- lens vectors

def lens_rows(model, lens, layer: int, ids, device=None) -> torch.Tensor:
    """Unscaled lens vectors ``J_layer^T (g * W_U[t])`` for the tokens ``ids``
    only (same convention as :func:`ejs.dictionary.lens_matrix`). Float32,
    ``[len(ids), d_model]``."""
    norm, lm_head = _norm_and_head(model)
    with torch.no_grad():
        W_U = lm_head.weight.detach()
        device = W_U.device if device is None else device
        idx = torch.as_tensor(np.asarray(ids), dtype=torch.long, device=W_U.device)
        rows = W_U[idx].to(device).float()
        g = norm_gain(norm, "applied").to(device)
        J = lens.jacobians[layer].to(device).float()
        return (rows * g) @ J


# ------------------------------------------------------------------- M1: CKA

def centred_gram(X) -> torch.Tensor:
    """The double-centred cosine-similarity matrix of the rows of ``X`` after
    subtracting their mean. Float64, ``[n, n]``."""
    X = torch.as_tensor(X).double()
    X = X - X.mean(dim=0, keepdim=True)
    X = X / X.norm(dim=1, keepdim=True)
    K = X @ X.T
    K = K - K.mean(dim=0, keepdim=True)
    return K - K.mean(dim=1, keepdim=True)


def cka(Kc: torch.Tensor, Lc: torch.Tensor) -> float:
    """Linear CKA of two double-centred Gram matrices (sums in float64)."""
    Kc, Lc = Kc.double(), Lc.double()
    num = (Kc * Lc).sum()
    return float(num / torch.sqrt((Kc * Kc).sum() * (Lc * Lc).sum()))


def cka_matrix(grams: list) -> np.ndarray:
    """CKA between every pair of double-centred Gram matrices."""
    n = len(grams)
    out = np.eye(n)
    for i in range(n):
        for j in range(i + 1, n):
            out[i, j] = out[j, i] = cka(grams[i], grams[j].to(grams[i].device))
    return out


def contiguous_blocks(sim, n_blocks: int) -> list[int]:
    """Split ``0 .. n-1`` into ``n_blocks`` contiguous blocks minimising the
    total within-block dissimilarity ``sum_{i<j in block} (1 - sim[i, j])``.
    Returns the first index of each block (the first is always 0)."""
    sim = np.asarray(sim, dtype=np.float64)
    n = sim.shape[0]
    if not 1 <= n_blocks <= n:
        raise ValueError(f"cannot cut {n} items into {n_blocks} blocks")
    d = 1.0 - sim
    # cost[a, b]: within-block sum for the block a .. b-1
    cost = np.zeros((n + 1, n + 1))
    for a in range(n):
        for b in range(a + 2, n + 1):
            cost[a, b] = cost[a, b - 1] + d[b - 1, a:b - 1].sum()
    best = np.full((n_blocks + 1, n + 1), np.inf)
    arg = np.zeros((n_blocks + 1, n + 1), dtype=int)
    best[0, 0] = 0.0
    for k in range(1, n_blocks + 1):
        for b in range(k, n + 1):
            for a in range(k - 1, b):
                c = best[k - 1, a] + cost[a, b]
                if c < best[k, b]:
                    best[k, b], arg[k, b] = c, a
    starts, b = [], n
    for k in range(n_blocks, 0, -1):
        a = arg[k, b]
        starts.append(int(a))
        b = a
    return starts[::-1]


# ------------------------------------------------------- M2: dimensionality

def dims_for_variance(X, shares=(0.9,)) -> dict:
    """For each share ``s``: the smallest number ``k`` of principal directions
    holding at least ``s`` of the variance of the rows of ``X`` (after
    subtracting their mean), and ``k / d`` with ``d`` the number of columns
    (the residual width)."""
    X = torch.as_tensor(X).double()
    X = X - X.mean(dim=0, keepdim=True)
    n, d = X.shape
    C = X.T @ X if d <= n else X @ X.T
    ev = torch.linalg.eigvalsh(C).clamp_min(0).flip(0).cpu().numpy()
    cum = np.cumsum(ev) / ev.sum()
    out = {}
    for s in shares:
        k = int(np.searchsorted(cum, s - 1e-12) + 1)
        out[str(s)] = {"k": k, "fraction": k / d}
    return out


# ------------------------------------------------------------ read-out (M3-5)

class Readout:
    """The lens read-out ``unembed(h)`` in float32: the model's final norm and
    unembedding (and final logit soft-cap, if any) applied to ``h``. Same
    function as ``jlens.hf.HFLensModel.unembed``, but without casting ``h`` to
    the weights' dtype, so bfloat16 models give float32 logits."""

    def __init__(self, lm, device):
        self.norm = copy.deepcopy(lm._final_norm).float().to(device)
        head = lm._lm_head
        if getattr(head, "bias", None) is not None:
            raise ValueError("unembedding with a bias is not handled")
        self.W_U = head.weight.detach().to(device).float()
        self.softcap = lm._logit_softcap
        self.device = device

    @torch.no_grad()
    def __call__(self, h: torch.Tensor) -> torch.Tensor:
        logits = self.norm(h.to(self.device).float()) @ self.W_U.T
        if self.softcap is not None:
            logits = self.softcap * torch.tanh(logits / self.softcap)
        return logits


def excess_kurtosis(logits: torch.Tensor, chunk: int = 128) -> torch.Tensor:
    """Excess kurtosis of each row (over the vocabulary), computed in float64
    ``chunk`` rows at a time: ``m4 / m2^2 - 3``."""
    out = []
    for x in logits.reshape(-1, logits.shape[-1]).split(chunk):
        x = x.double()
        c = x - x.mean(dim=-1, keepdim=True)
        c2 = c * c
        m2 = c2.mean(dim=-1)
        m4 = (c2 * c2).mean(dim=-1)
        out.append(m4 / (m2 * m2) - 3.0)
    return torch.cat(out).view(logits.shape[:-1])


def topk_hits(topk_ids: torch.Tensor, target: torch.Tensor, ks) -> dict:
    """``{k: bool tensor}``: whether ``target`` is among the first ``k``
    columns of ``topk_ids`` (ids sorted by descending logit)."""
    eq = topk_ids == target[..., None]
    return {k: eq[..., :k].any(dim=-1) for k in ks}


def shuffle_perms(n_passages: int, n_pos: int, n_shuffles: int, seed: int) -> np.ndarray:
    """Fixed position permutations ``[n_shuffles, n_passages, n_pos]`` for the
    shuffled null, the same for every layer."""
    rng = np.random.default_rng(seed)
    return np.stack([np.stack([rng.permutation(n_pos) for _ in range(n_passages)])
                     for _ in range(n_shuffles)])


def _match_rate(top1: np.ndarray, delta: int) -> tuple[int, int]:
    eq = top1[:, :-delta] == top1[:, delta:]
    return int(eq.sum()), int(eq.size)


def persistence(top1: np.ndarray, deltas, perms: np.ndarray) -> dict:
    """How often the top token at position ``t`` is still top at ``t + delta``.

    ``top1``: ``[n_passages, n_pos]`` top-1 token ids. ``perms``: from
    :func:`shuffle_perms`. Rates are smoothed as ``(matches + 0.5) / (pairs +
    1)``. For each delta: ``rate``, the null ``null`` (mean rate over the
    position-shuffled copies), and ``dlog = log(rate) - log(null)``. ``mean_dlog``
    is the mean of ``dlog`` over the deltas (the M5 value)."""
    top1 = np.asarray(top1)
    out = {"per_delta": {}}
    dl = []
    for delta in deltas:
        m, n = _match_rate(top1, delta)
        rate = (m + 0.5) / (n + 1)
        nulls = []
        for perm in perms:
            shuffled = np.take_along_axis(top1, perm, axis=1)
            ms, ns = _match_rate(shuffled, delta)
            nulls.append((ms + 0.5) / (ns + 1))
        null = float(np.mean(nulls))
        d = float(np.log(rate) - np.log(null))
        out["per_delta"][str(delta)] = {"rate": rate, "null": null, "dlog": d}
        dl.append(d)
    out["mean_dlog"] = float(np.mean(dl))
    return out


@torch.no_grad()
def measure_batch(lm, lens, readout: Readout, input_ids: torch.Tensor, layers,
                  ks=(1, 5, 10), skip_first: int = 1) -> dict:
    """One forward pass over ``input_ids`` ``[B, T + skip_first]`` (equal
    lengths, no padding) and the lens read-out at every layer in ``layers``.

    Positions ``0 .. skip_first - 1`` (the start token) are dropped. The
    model's own prediction is the arg-max of the read-out of the final block
    without the lens. Returns, on the CPU:

    - ``model_top1`` ``[B, T]``
    - per layer: ``top1`` ``[B, T]``; ``hits_model[k]`` ``[B, T]`` (model's
      top-1 among the lens's top k); ``hits_text[k]`` ``[B, T - 1]`` (the
      text's next token among the lens's top k); ``kurtosis`` ``[B, T]``.
    """
    from jlens.hooks import ActivationRecorder

    final = lm.n_layers - 1
    at = sorted(set(int(layer) for layer in layers) | {final})
    x = input_ids.to(lm.input_device)
    with ActivationRecorder(lm.layers, at=at) as rec:
        lm.forward(x)
    acts = {layer: rec.activations[layer][:, skip_first:] for layer in at}
    B, T = acts[final].shape[:2]
    kmax = max(ks)
    model_top1 = readout(acts[final].reshape(B * T, -1)).argmax(dim=-1)
    nxt = x[:, skip_first + 1:].reshape(-1).to(readout.device)       # [B * (T-1)]
    out = {"model_top1": model_top1.view(B, T).cpu(), "layers": {}}
    for layer in layers:
        h = acts[layer].reshape(B * T, -1).to(readout.device).float()
        logits = readout(lens.transport(h, layer))
        top = logits.topk(kmax, dim=-1).indices                        # [B*T, kmax]
        hm = topk_hits(top, model_top1, ks)
        top_bt = top.view(B, T, kmax)[:, :-1].reshape(-1, kmax)
        ht = topk_hits(top_bt, nxt, ks)
        out["layers"][int(layer)] = {
            "top1": top[:, 0].view(B, T).cpu(),
            "hits_model": {k: v.view(B, T).cpu() for k, v in hm.items()},
            "hits_text": {k: v.view(B, T - 1).cpu() for k, v in ht.items()},
            "kurtosis": excess_kurtosis(logits).view(B, T).cpu(),
        }
        del logits
    return out


# ------------------------------------------------------------ decision rules

def _first(layers, mask):
    for layer, ok in zip(layers, mask):
        if ok:
            return int(layer)
    return None


def band_rules(layers, m3, m4, m5, frac: float = 0.5, min_width: int = 8) -> dict:
    """The fixed band rules.

    - Start: the first layer by which M4 and M5 have both reached ``frac`` of
      their peak, i.e. the later of the two first crossings.
    - End: the first layer after M5's peak (strictly later) where M3 exceeds
      ``frac`` of its value at the last lens layer.
    - A band exists if ``end - start >= min_width``.
    """
    layers = [int(x) for x in layers]
    m3, m4, m5 = (np.asarray(x, dtype=np.float64) for x in (m3, m4, m5))
    notes = []
    p4, p5 = float(m4.max()), float(m5.max())
    if p4 <= 0:
        notes.append("M4 peak is not positive")
    if p5 <= 0:
        notes.append("M5 peak is not positive")
    s4 = _first(layers, m4 >= frac * p4)
    s5 = _first(layers, m5 >= frac * p5)
    start = max(s4, s5)
    simultaneous = _first(layers, (m4 >= frac * p4) & (m5 >= frac * p5))
    i5 = int(np.argmax(m5))
    m3_final = float(m3[-1])
    thr3 = frac * m3_final
    after = [(layer, v) for k, (layer, v) in enumerate(zip(layers, m3)) if k > i5]
    end = next((int(layer) for layer, v in after if v > thr3), None)
    if end is None:
        notes.append("M3 never exceeds the threshold after M5's peak")
    exists = end is not None and end - start >= min_width
    return {
        "m4_peak": p4, "m4_peak_layer": layers[int(np.argmax(m4))],
        "m4_first_half_peak": s4,
        "m5_peak": p5, "m5_peak_layer": layers[i5],
        "m5_first_half_peak": s5,
        "start": start, "start_if_simultaneous": simultaneous,
        "m3_final": m3_final, "m3_threshold": thr3,
        "end": end, "width": None if end is None else end - start,
        "band_exists": bool(exists), "notes": notes,
    }


def largest_step(layers, values) -> int:
    """The layer ``l`` with the largest increase ``values[l] - values[l-1]``."""
    v = np.asarray(values, dtype=np.float64)
    return int(layers[int(np.argmax(np.diff(v))) + 1])
