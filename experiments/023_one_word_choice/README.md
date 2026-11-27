# 023: a choice between two things to write, in a form the swap can test

Qwen3.6-27B (revision as experiment 015), the J-lens file of experiment 015, chat prompts with thinking off.
One layout:

> {opening} What letter does the name of the one {clause} start with? Answer with one letter.

Openings: "Here are two things to write: a {x} and a {y}." and "You could write one of two things: a {x} or
a {y}." The clauses (own choice, useful, typical, fact, position), four wordings each, are in `config.yaml`.

## What ran

| Step | Script | Results |
|---|---|---|
| Stage 0, behaviour (no edit) | `run_stage0.py` | `stage0_results.json`, `log_stage0.txt` |
| Stage 1, scorecard and swap on the fact and position versions | `run_cards.py --stage 1` | `stage1_questions.json`, `stage1_results.json`, `log_stage1.txt` |
| Stage 2's scorecard and swap | not run (see below) | — |
| Reading only, no edit, on the 12 stable pairs | `run_reading.py` | `reading_questions.json`, `reading_results.json`, `log_reading.txt` |
| Tables | `summarize.py`, `summarize_reading.py` | `summary_tables.md`, `summary.json`, `reading_tables.md`, `reading_summary.json` |

Unit tests: `test_oc.py` (askings, question specs, and that the harness's Rule A and Rule B edit positions
start at "What letter" and contain no token of the opening sentence); `tests/test_lean.py` for `ejs.lean`.

Lean = log odds at the first reply token of one letter against another (`ejs.lean`): the letter's token is
the form of the unedited first reply token ("P"); where that is not a letter form, the scorecard's
plain-plus-bold probability. Logits are the model's own bf16 output, as in the harness. Stage 0's askings were
scored in right-padded batches; against one-at-a-time `ejs.lean` the lean differed by at most 0.25 (mean 0.08)
on 40 askings.

## Why stage 2's scorecard and swap were not run

Stage 1's stop rule as written (stop only if, on the fact set, the swap's lean shift beyond the unused source
has an interval including 0 under both rules **and** fewer than half the questions pass "needed early, beats
noise") would have continued: the second condition held (0 of 24 pass) but the first did not (swap − unused
+0.82 [+0.59, +1.07] under Rule A, +2.48 [+1.81, +3.20] under Rule B). The run was stopped instead on the
experiment's outcome table, fixed before the run ("Neither the swap nor removal moves the answer on the fact
and position versions: the method is not validated after a list of named options. Stop after step 2"),
because no answer moved: in 0 of
144 swap trials does the target's letter end ahead, removal alone never gives the other option, the leans
start near −10 and move 0.8 to 2.5, and under Rule B the everyday-word targets move about as much as the real
ones (+2.56 against +2.72). In its place, the reading part of stage 2 (no edit) was run.

## Implementation choices, all fixed before any run

- "riddle" is two tokens and was dropped (17 kinds, 122 pairs).
- The one-hop question is "{opening} Which is the one {clause}? Answer in one word." ("Which one {clause}?"
  is not grammatical with these clauses).
- Fact wordings: "that {f}", "which {f}", "that, by definition, {f}", "that, as a rule, {f}". Position:
  "listed" and "comes … in the sentence", first and second.
- A pair passes the fact gate when both options' fact questions pass.
- The swap test is the harness's `swap_test` with its layer sets narrowed to the whole pre-onset range (as
  experiment 015's C0), both rules, run on every question with an onset and windows before it, not only on
  those that pass beats noise and comes first.
- The question specs use the article forms ("a poem", "the poem") as the one-hop answer forms.
- In the reading run, "selected" is the option the greedy reply names.
