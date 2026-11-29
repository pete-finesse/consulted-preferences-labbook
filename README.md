# consulted-preferences-labbook

This is a lab book: the working record of a research project that is still in progress.
It holds every experiment in the order it was run, including the ones that failed a check
or were stopped early. It is not a finished result, and nothing here has been written up.

## The question

When a language model answers a question that needs an unstated intermediate fact (a
"bridge", such as the country a landmark is in), that fact can be read from the model's
J-space with the Jacobian lens, and exchanging it for another fact changes the answer.

This project asks whether a model's preferences work the same way. When an answer depends
on what the model prefers, is the preferred thing held in the J-space, and does the answer
follow when it is exchanged?

Two lines of work run side by side:

- **Tools.** Splitting a direction into a J-space part and a rest, and exchanging one
  word for another in lens coordinates ("the swap"), each calibrated on cases with a known
  answer before it is used on anything else.
- **Preferences.** What the model's choices between tasks look like as behaviour, and
  whether a choice can be put in a form the swap can test.

## Background

- **Jacobian lens (J-lens) and J-space.** From *Verbalizable Representations Form a Global
  Workspace in Language Models* (Gurnee et al.). A token's J-lens vector at a layer is the
  residual-stream direction the lens reads as that token. The J-space is the set of
  directions that are sparse non-negative combinations of J-lens vectors (§2.3 of the
  paper).
- **Lens code and fitted lenses.** [anthropics/jacobian-lens](https://github.com/anthropics/jacobian-lens),
  pinned by commit in `pyproject.toml`.
- **Bridge questions and their scorecard.** Copied from the `consulted-bridges` project.
  The source and commit are recorded in `src/ejs/cb/__init__.py`.

## Layout

| Path | What it holds |
|---|---|
| `src/ejs/` | The library: lens dictionary and the split, the swap and its repaired form, edits at chosen positions, probe directions, the lean measure, the workspace-band measures. |
| `src/ejs/cb/` | The copied bridge-question harness. |
| `tests/` | Unit tests of the library. |
| `experiments/NNN_name/` | One folder per experiment: its config, run script, results, logs and tables. |

Each experiment's config is committed before the experiment runs, and it states the rule
a result has to meet. Where a run departed from its config, the experiment's own notes
say so.

## Experiments

Models: GPT-2 small, Gemma-3-27B-it ("Gemma"), Qwen3.6-27B ("Qwen 27B") and Qwen3.5-4B
("Qwen 4B"). "Top 5" means the swapped-in word ends among the model's five most likely
answers.

| # | Folder | Model | Outcome |
|---|---|---|---|
| 001 | `split_known_answer` | GPT-2 small | The split on planted, noisy and chance inputs. The recovery check fails at k = 16: a median of 10 of 16 planted tokens recovered (rule: at least 12). |
| 002 | `centred_known_answer` | GPT-2 small | The same checks with a centred dictionary. The read-out check passes once the final norm's bias offset is removed (minimum correlation 0.9996). Uncentred rows are nearly parallel, so token recovery with them is an expected failure. |
| 003 | `gemma_dictionary_geometry` | Gemma | The read-out check passes at layers 25 and 32 (0.999996). Rows share little (mean pairwise cosine 0.039 and 0.028). A random direction gets a J-space share of 3–5% by chance. |
| 004 | `concept_calibration` | Gemma | **Fails.** Concept directions get a median J-space share of 0.012 (layer 25) and 0.036 (layer 32), below the nulls' 95th percentiles. The concept's own word is found for 1.7% and 11.7% of concepts. |
| 005 | `swap_calibration` | Gemma | **Fails.** The swap puts the candidate in the top 5 in 12% of trials on layers 24–57 (rule: at least 50%). Only the last window, layers 52–59, works (58%). |
| 006 | `workspace_band` | Gemma, GPT-2 small | Five band measures. By the fixed rules Gemma has a band at layers 41–53. GPT-2 small, for comparison: layers 6–10. |
| 007 | `swap_on_qwen` | Qwen 27B, Gemma | The swap passes on Qwen 27B: top 5 in 59% of 39 trials on layers 24–58, random control 0%. On Gemma at every fourth layer: 30% against 6%. |
| 008 | `swap_jpp_qwen` | Qwen 27B | The swap with two other lenses (J++ and R-lens). Both pass: 67% and 64% at every fourth layer, random control 0%. |
| 009 | `swap_rlens_gemma` | Gemma | **Fails** for the R-lens and for a matched J-lens: 27% for both at every fourth layer (standard lens 30%, random 6%). |
| 010 | `split_swap_bridges` | Qwen 4B | **Stopped at its first gate.** The rescaled lens swap succeeds in 23% of 122 bridge trials (rule: at least 30%). The remaining arms were run as exploratory and carry no verdict. |
| 011 | `preference_tests` | Qwen 27B (dry run on Qwen 4B) | The model has a stable choice in 22 of 66 pairs of task kinds, and picks the first-listed option in 75% of choices. Its own choice and "most useful" disagree in 41% of stable pairs. The choice flips at the smallest stated cost. For the satiation test, none of the fixed readings applies. |
| 012 | `bridge_swap_repaired` | Qwen 4B | The repaired swap ("clean exchange") on experiment 010's trials, pre-onset layers: lens swap 0.61, whole probe 0.30, its J-space part 0.32, the rest 0.13, random 0. |
| 013 | `swap_repaired` | Qwen 27B, Gemma | The clean exchange passes on both: 0.92 on Qwen 27B (layers 24–58) and 0.79 on Gemma (24–57). The old exchange reproduces experiments 005 and 007. |
| 014 | `one_layer_swap` | Qwen 27B, Gemma | One exchange at a single layer works only near the output (Qwen from layer 56, Gemma at layers 59–60). Almost all of the effect comes from the tokens after the user turn. |
| 015 | `split_scorecard_bridges` | Qwen 27B | The copied bridge harness reproduces its saved rows (132 of 132 trials). **No probe-based edit at the clue makes the answer follow.** The lens move also fails at the clue (0.09) and works under the harness's rules A (0.79) and B (0.95). |
| 016 | `preference_round_two` | Qwen 27B (dry run on Qwen 4B) | Cost tests. The cost curve follows the cost's text, not its size. A preference the model is told to have is priced like its own. Cost experienced earlier in the conversation does not move the choice. |
| 017 | `wider_task_screening` | Qwen 27B | 630 pairs: 172 stable, first-listed option chosen in 77% of choices. The top four task kinds' mean value falls from +0.51 to +0.18 when their briefs name no topic. 132 of the 172 stay stable on a second instance. The check against experiment 011 failed narrowly (0.026 against a tolerance of 0.02); the run went on under a relaxed criterion, recorded as a deviation. |
| 018 | `coauthor_swap_replication` | Qwen 27B | The J++ lens authors' probe-swap evaluation, run unchanged with five lenses. Top-1 on 67 trials is within 5 points of the published numbers for every lens. |
| 019 | `direction_validation` | Qwen 27B | **Check not met.** A probe direction ranks its own bridge first on at least half the pre-onset layers for 9 of 34 questions (15 needed). The directions do agree with "Tell me about" directions and with the lens vectors of their own words. |
| 020 | `last_token_split` | Qwen 27B | **No reading.** At the last token, the control rows with an unused word come close to the bridge rows: the edit writes the target in. |
| 021 | `lens_neighbours` | Qwen 27B (no forward pass) | Lists of the nearest J-lens tokens for 67 words and 20 random tokens at layers 24, 40 and 57. Descriptive only. |
| 022 | `preference_bridges` | Qwen 27B | Of 37 categories, 7 stated favourites are usable (blue, rose, oak, piano, Pacific, diamond, circle). On the swap test, 5 of the 7 are consulted bridges; on the matched fact questions 1 of 7 (5 untestable). |
| 023 | `one_word_choice` | Qwen 27B | 12 of 122 pairs of things to write have a stable own choice (first-listed option wins 87% of askings). On the fact and position versions the swap moves no answer (0 of 144 trials), so the method is **not validated** after a list of named options. The later stage's swap was not run. |
| 024 | `lens_on_task_pairs` | Qwen 27B | Lens reads on 50 task pairs with nothing edited. Descriptive tables only, no rule. |
| 025 | `bridge_preference_screen` | Qwen 27B | A screen of 342 question types. 62 types and 1,500 pairs survive. The first position control failed (0.20 against a stop line of 0.05) and its repaired form passes (0 of 200). The letter question follows the model's lean in about half the cases. |
| 026 | `told_preference_vs_fact` | Qwen 27B, Qwen 4B | A preference told in the system prompt, set against a fact. On Qwen 27B the written answer flips in 0, 1 and 165 of 166 cells at the three prompt strengths; on Qwen 4B in 1, 15 and 87 of 128. |
| 027 | `swap_on_leans` | Qwen 27B | The swap on 23 leans. Rule A: the lean shifts by +2.77 against +0.12 for the control, and the target ends ahead in 15 of 64 trials (reference facts: 115 of 124). The scorecard calls 11 of the 23 consulted bridges. The opening check matched 158 of 160 saved rows (rule: all); the run stopped there and was then continued. The position set of part 2 fails its pass rule (0 of 46). |

## Where it stands

- The swap is calibrated on Qwen 27B and, in its repaired form, on Gemma. The split is
  not: it failed its calibration on concept directions (004), and probe-based edits did
  not move bridge answers (015, 019, 020).
- As behaviour, the model's task choices are stable for a minority of pairs, lean
  strongly to the first-listed option, and do not trade off against costs (011, 016, 017).
- Putting a preference in a form the swap can test works for some stated favourites and
  leans (022, 027) and not after a list of named options (023).

## Running it

Python 3.12 or later.

```bash
pip install -e ".[test]"
pytest
```

An experiment that needs only GPT-2 small:

```bash
python experiments/001_split_known_answer/run.py
```

An experiment on a 27B model (the runs recorded here used one 80 GB GPU):

```bash
python experiments/013_swap_repaired/run.py experiments/013_swap_repaired/config_qwen.yaml
```

Run scripts are started from the repo root. Downloads go to `hf_cache/` unless `HF_HOME`
is set. `EJS_MODEL_DIR` and `EJS_LENS_DIR` point a run at local copies of the model and
the lens file. Gemma-3-27B-it is a gated model.
