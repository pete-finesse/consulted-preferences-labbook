"""Nearest lens tokens of a word: the plain list and the list after removing the word's same-kind
controls (Rule G).

Lens direction of token t at layer l, as the copied harness builds it (ejs.cb.sd.JLens.direction):
J_l^T (W_U[t] * g), g the final norm's gain; uncentred. ``lens_directions`` does this for every
token at once and returns unit rows (ejs.cb.interventions.directions normalises each piece).

Rule G for word w with control words C (the other kept words of w's kind), at one layer:
  u_w = w's unit direction with span(C's unit directions) removed (ejs.cb.interventions.unique_part);
  u_t = t's unit direction with the same span removed; t is ranked by cos(u_t, u_w); tokens whose
  surviving length |u_t| / |d_t| is under ``min_survive`` are dropped from the ranking.
Since u_w is orthogonal to the span, u_t . u_w = d_t . u_w, so cos(u_t, u_w) = (d_t . u_w) / |u_t|
with |u_t|^2 = 1 - |Q^T d_t|^2 (d_t unit, Q an orthonormal basis of the span).
"""
from __future__ import annotations

import torch


def lens_directions(W_U: torch.Tensor, gain: torch.Tensor | None, J: torch.Tensor | None,
                    chunk: int = 32768) -> torch.Tensor:
    """Unit lens directions of every row of W_U [V, d]: rows of (W_U * gain) @ J, normalised
    (J None: the identity, as the harness does at layers with no fitted J_l). float32."""
    out = torch.empty(W_U.shape, dtype=torch.float32, device=W_U.device)
    g = None if gain is None else gain.float().to(W_U.device)
    for i in range(0, W_U.shape[0], chunk):
        w = W_U[i:i + chunk].float()
        if g is not None:
            w = w * g
        d = w if J is None else w @ J.float()
        n = d.norm(dim=-1, keepdim=True)
        out[i:i + chunk] = d / n.clamp_min(1e-30)
    return out


def basis(E: torch.Tensor) -> torch.Tensor:
    """Orthonormal basis [d, m] of the span of the rows of E [m, d] (as unique_part's QR)."""
    Q, _ = torch.linalg.qr(E.T)
    return Q


def plain(D: torch.Tensor, w_id: int, valid: torch.Tensor, k: int):
    """Top k tokens by cos(d_t, d_w) among ``valid`` (bool [V]). Returns (ids, cosines)."""
    c = D @ D[w_id]
    c = torch.where(valid, c, torch.full_like(c, -float("inf")))
    v, i = c.topk(k)
    return i.tolist(), v.tolist()


def rule_g(D: torch.Tensor, q: torch.Tensor, ctrl_ids: list[int], valid: torch.Tensor, k: int,
           min_survive: float = 0.10, extra: list[int] | None = None):
    """Rule G list for the query direction ``q`` [d] (a unit token direction) against the control
    tokens ``ctrl_ids``. Returns dict(ids, cos, survive) for the top k, n_dropped (valid tokens with
    surviving length < min_survive), survive_query, and for each id in ``extra`` its (rank, cos,
    survive) in the same ranking (rank None if dropped)."""
    Q = basis(D[ctrl_ids])
    rq = q - Q @ (Q.T @ q)
    sq = float(rq.norm())
    uq = rq / rq.norm()
    s2 = (1.0 - ((D @ Q) ** 2).sum(-1)).clamp_min(0.0)
    s = s2.sqrt()
    keep = valid & (s >= min_survive)
    c = (D @ uq) / s.clamp_min(1e-30)
    c = torch.where(keep, c, torch.full_like(c, -float("inf")))
    v, i = c.topk(k)
    out = dict(ids=i.tolist(), cos=v.tolist(), survive=s[i].tolist(),
               n_dropped=int((valid & ~keep).sum()), survive_query=sq)
    if extra:
        ex = {}
        for t in extra:
            if bool(keep[t]):
                ex[t] = (int((c > c[t]).sum()) + 1, float(c[t]), float(s[t]))
            else:
                ex[t] = (None, None, float(s[t]))
        out["extra"] = ex
    return out


def norm_gain_from_weight(norm_meta: torch.nn.Module, weight: torch.Tensor) -> torch.Tensor | None:
    """The harness's final-norm gain (ejs.cb.sd._norm_gain: norm(ones), in the norm's own dtype)
    for a norm module built on the meta device, given its checkpoint weight. Only that one small
    module is materialised."""
    import copy

    from ejs.cb.sd import _norm_gain

    n = copy.deepcopy(norm_meta).to_empty(device="cpu")
    with torch.no_grad():
        n.weight.copy_(weight.to(n.weight.dtype))
    return _norm_gain(n)
