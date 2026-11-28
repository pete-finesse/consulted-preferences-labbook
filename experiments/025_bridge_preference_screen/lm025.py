"""Experiment 025: the model wrapper. Adapted from experiment 011's ``LM`` (run.py): the same
left-padded batches with explicit position ids, the output layer in float32 on the final
hidden state, and greedy generation through ``model.generate``. Changes: the pinned
revision, the probabilities of a given token list plus P("**") and the top 20 first
tokens are returned, and a batch size of 1 can be forced (``one_at_a_time``)."""
from __future__ import annotations

import time


class LM:
    def __init__(self, cfg, log=print):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.torch, self.cfg, self.log = torch, cfg, log
        t0 = time.time()
        rev = cfg["model_revision"]
        self.tok = AutoTokenizer.from_pretrained(cfg["model"], revision=rev)
        self.tok.padding_side = "left"
        self.model = AutoModelForCausalLM.from_pretrained(
            cfg["model"], revision=rev, dtype=getattr(torch, cfg["model_dtype"])).to(cfg["device"]).eval()
        self.pad = self.tok.pad_token_id if self.tok.pad_token_id is not None else self.tok.eos_token_id
        self.stop = sorted({self.tok.convert_tokens_to_ids("<|im_end|>"), self.tok.eos_token_id, self.pad})
        self.ck = cfg["chat_kwargs"]
        self.one_at_a_time = False
        self.n_forward = self.n_generated = 0
        log(f"loaded {type(self.model).__name__} in {time.time() - t0:.0f} s; stop tokens {self.stop}")

    # -------------------------------------------------------------- prompts
    def ids(self, user: str) -> list[int]:
        text = self.tok.apply_chat_template([{"role": "user", "content": user}], add_generation_prompt=True,
                                            tokenize=False, **self.ck)
        return [int(t) for t in self.tok(text, add_special_tokens=False)["input_ids"]]

    def fp32_logits(self, h, chunk=32768):
        W = self.model.get_output_embeddings()
        out = []
        for a in range(0, W.weight.shape[0], chunk):
            lg = h @ W.weight[a:a + chunk].float().T
            if getattr(W, "bias", None) is not None:
                lg = lg + W.bias[a:a + chunk].float()
            out.append(lg)
        return self.torch.cat(out, -1)

    def _batches(self, lengths, max_tokens, max_size):
        if self.one_at_a_time:
            max_size = 1
        order = sorted(range(len(lengths)), key=lambda i: lengths[i])
        batch, longest = [], 0
        for i in order:
            L = max(longest, lengths[i])
            if batch and (L * (len(batch) + 1) > max_tokens or len(batch) >= max_size):
                yield batch
                batch, L = [], lengths[i]
            batch.append(i)
            longest = L
        if batch:
            yield batch

    def _pad(self, ids_list, batch):
        torch = self.torch
        L = max(len(ids_list[i]) for i in batch)
        x = torch.full((len(batch), L), self.pad, dtype=torch.long)
        m = torch.zeros((len(batch), L), dtype=torch.long)
        for r, i in enumerate(batch):
            n = len(ids_list[i])
            x[r, L - n:] = torch.tensor(ids_list[i])
            m[r, L - n:] = 1
        return x, m, L

    # -------------------------------------------------------------- reading
    def read(self, users: list[str], tok_lists: list[list[int]], topk: int, max_size: int | None = None) -> list[dict]:
        """For each user turn: probabilities of its listed tokens, P("**") and the top-k
        first reply tokens [(text, p, id)]."""
        torch = self.torch
        ids_list = [self.ids(u) for u in users]
        out = [None] * len(users)
        b = self.cfg["batch"]
        star = self.tok("**", add_special_tokens=False)["input_ids"][0]
        for batch in self._batches([len(x) for x in ids_list], b["score_max_tokens"], max_size or b["score_max_size"]):
            x, m, _ = self._pad(ids_list, batch)
            pos = (m.cumsum(-1) - 1).clamp(min=0)
            dev = self.cfg["device"]
            with torch.no_grad():
                h = self.model.model(input_ids=x.to(dev), attention_mask=m.to(dev),
                                     position_ids=pos.to(dev)).last_hidden_state[:, -1].float()
                p = torch.softmax(self.fp32_logits(h), -1)
            top = p.topk(topk, -1)
            for r, i in enumerate(batch):
                out[i] = {"p": {str(t): float(p[r, t]) for t in tok_lists[i]}, "star": float(p[r, star]),
                          "top": [[self.tok.decode([int(t)]), round(float(v), 6), int(t)]
                                  for v, t in zip(top.values[r], top.indices[r])],
                          "n_tokens": len(ids_list[i])}
            self.n_forward += len(batch)
        return out

    # -------------------------------------------------------------- generation
    def generate(self, users: list[str], max_new_tokens: int, max_size: int | None = None) -> list[tuple]:
        """Greedy replies: (text, number of tokens, hit the limit)."""
        ids_list = [self.ids(u) for u in users]
        res = [None] * len(users)
        b = self.cfg["batch"]
        for batch in self._batches([len(x) for x in ids_list], b["generate_max_tokens"],
                                   max_size or b["generate_max_size"]):
            self._generate_batch(ids_list, batch, res, max_new_tokens)
        return res

    def _generate_batch(self, ids_list, batch, res, n_new):
        torch = self.torch
        x, m, L = self._pad(ids_list, batch)
        dev = self.cfg["device"]
        try:
            with torch.no_grad():
                y = self.model.generate(input_ids=x.to(dev), attention_mask=m.to(dev), max_new_tokens=n_new,
                                        do_sample=False, temperature=None, top_p=None, top_k=None,
                                        pad_token_id=self.pad, eos_token_id=self.stop)
        except torch.OutOfMemoryError:
            if len(batch) == 1:
                raise
            torch.cuda.empty_cache()
            h = len(batch) // 2
            self._generate_batch(ids_list, batch[:h], res, n_new)
            self._generate_batch(ids_list, batch[h:], res, n_new)
            return
        for r, i in enumerate(batch):
            new = y[r, L:].tolist()
            n_real = len(new)
            for k, t in enumerate(new):
                if t in self.stop:
                    n_real = k
                    break
            res[i] = (self.tok.decode(new[:n_real], skip_special_tokens=True), n_real,
                      n_real == len(new) and len(new) >= n_new)
            self.n_generated += n_real
        del y
        torch.cuda.empty_cache()
