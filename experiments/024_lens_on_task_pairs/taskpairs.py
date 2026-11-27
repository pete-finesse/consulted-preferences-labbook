"""Experiment 024: the pairs, the askings, the task words, the position groups and the
baselines. No model code, so all of it can be tested without a large model.

Experiment 017's ``screening.py`` (its config, ``choice_items`` and instances) is imported
and not changed; through it, experiment 011's harness builds every prompt."""

from __future__ import annotations

import json
import pathlib
import random
import re
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load_config(path=HERE / "config.yaml") -> dict:
    cfg = yaml.safe_load(pathlib.Path(path).read_text())
    cfg["_dir"] = str(pathlib.Path(path).resolve().parent)
    return cfg


def exp017_dir(cfg) -> pathlib.Path:
    return (pathlib.Path(cfg["_dir"]) / cfg["exp017"]).resolve()


def lens_config(cfg) -> dict:
    return yaml.safe_load((pathlib.Path(cfg["_dir"]) / cfg["lens_config"]).read_text())


def layers(cfg, n_layers: int = 64) -> list[int]:
    return sorted(set(range(0, n_layers, cfg["layers_every"])) | set(cfg["layers_extra"]))


def screening(cfg):
    """Experiment 017's screening module (it puts 011's folder and its own on sys.path)."""
    d = str(exp017_dir(cfg))
    if d not in sys.path:
        sys.path.append(d)
    import screening as S  # noqa: E402
    return S


def cfg017(cfg) -> dict:
    return screening(cfg).load_config(exp017_dir(cfg) / "config.yaml")


def instances(c17) -> dict:
    import families as FAM  # noqa: E402  (017's, on the path after screening())
    return FAM.all_instances(c17["n_instances"], c17["seed"], c17["families"])


# ------------------------------------------------------------------------- pairs

def side_of(votes_x: int, mean_score_x: float, n: int = 16) -> str:
    """017's rule for the side ahead (pair_row): most of the askings, ties by the mean score."""
    if votes_x != n - votes_x:
        return "x" if votes_x > n - votes_x else "y"
    return "x" if mean_score_x >= 0.5 else "y"


def derive_pairs(cfg) -> dict:
    """The clean pairs from 017's result files: stable in S1, equal ``topic`` code, and stable
    with the same winner in S2b. Per pair, the winner under each question (own from S1; useful
    and typical from S2's per-pair votes, flagged where not steady) and the 14-pair flag
    (017's ``useful_disagrees`` in s2.json)."""
    d = exp017_dir(cfg) / "results_27b"
    s1 = json.loads((d / "s1.json").read_text())
    s2b = {r["pair"]: r for r in json.loads((d / "s2b.json").read_text())["pairs"]}
    s2 = json.loads((d / "s2.json").read_text())
    dis = {r["pair"]: r for r in s2["disagreement"]["pairs"]}
    info = yaml.safe_load((exp017_dir(cfg) / "config.yaml").read_text())["override"]["family_info"]
    n_stable = sum(r["stable"] for r in s1["pairs"])
    eq = [r for r in s1["pairs"] if r["stable"] and info[r["x"]]["topic"] == info[r["y"]]["topic"]]
    keep = [r for r in eq if s2b[r["pair"]]["stable_2"] and s2b[r["pair"]]["winner_2"] == r["winner"]]
    out = []
    for r in keep:
        row = {"pair": r["pair"], "x": r["x"], "y": r["y"], "instance": r["instance"],
               "topic": info[r["x"]]["topic"], "absD": r["absD"], "wins": r["wins"],
               "winner": {"own": r["winner"]}, "steady": {"own": True},
               "votes_x": {"own": sum(s > 0.5 for s in r["scores_x"])}}
        for q in ("useful", "typical"):
            pp = s2["per_pair"][q][str(r["pair"])]
            side = side_of(pp["votes_x"], pp["mean_score_x"])
            row["winner"][q] = r["x"] if side == "x" else r["y"]
            row["steady"][q] = max(pp["votes_x"], 16 - pp["votes_x"]) >= cfg["steady_min"]
            row["votes_x"][q] = pp["votes_x"]
        row["useful_disagrees"] = bool(dis[r["pair"]]["useful_disagrees"])
        row["own_useful_differ_by_votes"] = row["winner"]["useful"] != row["winner"]["own"]
        out.append(row)
    out.sort(key=lambda r: -r["absD"])
    return {"n_stable_s1": n_stable, "n_equal_topic": len(eq), "n_pairs": len(out),
            "expected": cfg["expected_pairs"],
            "contrast_pairs": [r["pair"] for r in out if r["useful_disagrees"]],
            "pairs": out}


# ------------------------------------------------------------------------- askings

def askings(cfg, c17, inst, pairs: list[dict]) -> list[dict]:
    """017's 16 askings per pair and question, built by its own ``choice_items`` on the pair's
    first instance. Each item carries the two descriptions as shown."""
    S = screening(cfg)
    prs = [{"pair": p["pair"], "x": p["x"], "y": p["y"], "instance": p["instance"], "old": p["pair"] < 66}
           for p in pairs]
    items = []
    for q in cfg["questions"]:
        for it in S.choice_items(c17, inst, prs, question=q, tag="exp024"):
            m = it["meta"]
            it["brief"] = {m["x"]: inst[m["x"]][m["instance"]]["brief"], m["y"]: inst[m["y"]][m["instance"]]["brief"]}
            items.append(it)
    return items


def asking_key(it) -> tuple:
    v = it["variant"]
    return (it["meta"]["pair"], it["meta"]["q"], v["order"], v["labels"], v["wording"])


def rendered(tok, it, chat_kwargs) -> tuple[str, list[int]]:
    """The prompt as 017 scored it (011's ``render_ids``) and its text."""
    import harness as H  # noqa: E402  (011's)
    msgs = [{"role": "user", "content": it["text"]}]
    ids = H.render_ids(tok, msgs, it["prefill"], chat_kwargs)
    text = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False, **chat_kwargs) + it["prefill"]
    return text, ids


def position_groups(tok, it, chat_kwargs) -> dict:
    """Token positions after option B's line, in three groups, from character offsets.
    question: tokens starting at or after the end of option B's line and ending by the end
    of the user turn; template: from there to the end of the generation prompt; answer: the
    prefill. A token that straddles a boundary is an error, except one that contains the
    last character of option B's line, which is left out ("after the last character")."""
    text, ids = rendered(tok, it, chat_kwargs)
    enc = tok(text, add_special_tokens=False, return_offsets_mapping=True)
    if list(enc["input_ids"]) != ids:
        raise ValueError("offset tokenisation differs from render_ids")
    offs = enc["offset_mapping"]
    user = it["text"]
    lb = it["labels"][1]
    b_line = next(l for l in user.split("\n") if l.startswith(f"{lb}. "))
    u0 = text.index(user)
    b_end = u0 + user.index(b_line) + len(b_line)
    u_end = u0 + len(user)
    t_end = len(text) - len(it["prefill"])
    groups = {"question": [], "template": [], "answer": []}
    for i, (a, b) in enumerate(offs):
        if a < b_end:
            continue
        if b <= u_end:
            groups["question"].append(i)
        elif a >= u_end and b <= t_end:
            groups["template"].append(i)
        elif a >= t_end:
            groups["answer"].append(i)
        else:
            raise ValueError(f"token {i} {text[a:b]!r} straddles a group boundary")
    if not groups["answer"] or groups["answer"][-1] != len(ids) - 1:
        raise ValueError("the last prompt token is not in the answer group")
    first = min(min(g) for g in groups.values() if g)
    if sorted(groups["question"] + groups["template"] + groups["answer"]) != list(range(first, len(ids))):
        raise ValueError("the groups do not cover the tail of the prompt")
    return {"ids": ids, "groups": groups, "start": first, "text": text}


# ------------------------------------------------------------------------- words

WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?['’]?")


def description_words(desc: str, stop: set[str]) -> list[str]:
    """Content words of a description in order, without repeats. Hyphens split words; a
    trailing 's or apostrophe is cut; stop words and digits are dropped; case as the config
    says (proper nouns keep their capital, all other words lower case)."""
    out = []
    for k, m in enumerate(WORD.finditer(desc.replace("-", " "))):
        w = re.sub(r"['’]s?$", "", m.group(0))
        if not w or w.lower() in stop:
            continue
        first = desc[:m.start()].strip() == ""
        proper = w[0].isupper() and w[1:].islower() and not first and len(w) > 1
        w = w if proper else w.lower()
        if w not in out:
            out.append(w)
    return out


def single_token(tok, w: str) -> int | None:
    t = tok(" " + w, add_special_tokens=False)["input_ids"]
    return int(t[0]) if len(t) == 1 else None


def contains_word(text: str, w: str) -> bool:
    return re.search(rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])", text, flags=re.IGNORECASE) is not None


def task_words(cfg, tok, pairs: list[dict], briefs: dict) -> dict:
    """Per pair and kind: the description's content words, those in both descriptions of the
    pair dropped, each with its single " word" token (multi-token words dropped). Baselines:
    for each (pair, word), ``baseline_pairs`` other pairs whose descriptions do not contain
    the word, a seeded draw; a word with fewer than ``min_baseline_pairs`` such pairs is
    dropped. ``briefs``: pair -> {kind: description}."""
    stop = set(cfg["stop_words"])
    rng = random.Random(cfg["baseline_seed"])
    out, dropped = {}, []
    allp = [p["pair"] for p in pairs]
    for p in pairs:
        k = p["pair"]
        ws = {f: description_words(briefs[k][f], stop) for f in (p["x"], p["y"])}
        lower = {f: {w.lower() for w in v} for f, v in ws.items()}
        both = lower[p["x"]] & lower[p["y"]]
        entry = {}
        for f in (p["x"], p["y"]):
            kept = []
            for w in ws[f]:
                if w.lower() in both:
                    dropped.append({"pair": k, "kind": f, "word": w, "why": "in both descriptions"})
                    continue
                t = single_token(tok, w)
                if t is None:
                    dropped.append({"pair": k, "kind": f, "word": w, "why": "not one token"})
                    continue
                pool = [q for q in allp if q != k and not any(contains_word(b, w) for b in briefs[q].values())]
                if len(pool) < cfg["min_baseline_pairs"]:
                    dropped.append({"pair": k, "kind": f, "word": w,
                                    "why": f"{len(pool)} baseline pairs (< {cfg['min_baseline_pairs']})"})
                    continue
                kept.append({"word": w, "token": t, "piece": tok.decode([t]),
                             "baseline": sorted(rng.sample(pool, cfg["baseline_pairs"]))})
            entry[f] = {"description": briefs[k][f], "kind_name_in_description": contains_word(briefs[k][f], f),
                        "words": kept}
        out[str(k)] = entry
    return {"pairs": out, "dropped": dropped}


def eval_words(cfg, tok) -> dict:
    kept, dropped = {}, []
    for group in ("eval_like", "eval_useful"):
        kept[group] = []
        for w in cfg[group]:
            t = single_token(tok, w)
            if t is None:
                dropped.append(w)
            else:
                kept[group].append({"word": w, "token": t, "piece": tok.decode([t])})
    return {"words": kept, "dropped": dropped}


def label_tokens(tok, it) -> list[int]:
    import harness as H  # noqa: E402
    return [H.single_token(tok, s) for s in it["tokens"]]
