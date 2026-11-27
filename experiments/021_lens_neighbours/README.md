# 021: nearest lens tokens of the 67 words

Which vocabulary tokens lie nearest each of experiment 019's 67 kept words in the J-lens
(qwen-n1000, Qwen3.6-27B), at layers 24, 40 and 57. No forward pass and no edits.

- **Lens direction of a token:** the copied harness's `JLens.direction`, J_l^T (W_U[t] · g),
  with g the final norm's gain, unit-normalised as the harness's swap does. **Not centred.**
- **A word's token:** the harness's, the first piece of `" <word>"` (as 019's lens vectors).
- **Rule G list:** the word's direction and every token's direction with the span of the other
  kept words of its kind removed; tokens ranked by cosine of what remains; tokens with under 10%
  of their length left are dropped (the count is reported).
- **Plain list:** tokens ranked by cosine of the untreated directions.
- **Random baseline:** 20 random tokens, each given the kind of a random word of ours, through
  both lists.

Files: `config.yaml` (fixed before the run), `run_neighbours.py` (pod: lens file and the two
weight shards holding the output matrix and final norm), `neighbours.json` (everything),
`render.py` and `glosses.yaml` (tables), `neighbours.md` (tables).
