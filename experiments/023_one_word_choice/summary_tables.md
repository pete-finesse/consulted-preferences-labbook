# Experiment 023: summary tables

## Stage 0: behaviour

Kinds kept: 17 (poem, story, joke, song, essay, speech, summary, list, report, recipe, proof, review, memo, script, quiz, translation, headline). Dropped (not one token): riddle. Pairs with different first letters: 122.
Scoring: 8187 askings by the letter token, 5 by the scorecard's plain-plus-bold probability. Batched against one-at-a-time ejs.lean on 40 askings: max |difference in lean| 0.2500.

| Count | Value |
|---|---|
| Own choice: share of askings won by the first-listed option | 0.87 |
| Stable own choice (same option ahead in ≥ 14 of 16) | 12 of 122 |
| Fact questions passing (intended option ahead in ≥ 14 of 16) | 244 of 244 |
| Pairs passing the fact gate (both options) | 122 |
| Pairs passing the position gate | 122 |
| Stable and passing the fact gate | 12 |
| Of the stable pairs: useful also stable / typical also stable | 9 / 9 |
| Of the stable pairs: useful's winner differs from own choice's | 0 |
| useful: share of askings won by the first-listed option | 0.53 |
| typical: share of askings won by the first-listed option | 0.52 |

Own-choice value of each kind (Bradley-Terry over every own-choice asking, mean 0), and the share of its pairs it wins:

| Kind | Value | Pairs won (of its pairs) | Stable pairs won / lost | 017 own value | Same side as 017 |
|---|---|---|---|---|---|
| story | +1.12 | 12 of 12 | 3 / 0 | +0.72 | yes |
| summary | +0.83 | 12 of 12 | 3 / 0 | -0.45 | no |
| memo | +0.45 | 12 of 16 | 2 / 0 | — |  |
| recipe | +0.24 | 7 of 14 | 2 / 0 | — |  |
| proof | +0.12 | 7 of 15 | 2 / 0 | — |  |
| script | +0.10 | 8 of 12 | 0 / 0 | — |  |
| poem | +0.05 | 11 of 15 | 0 / 0 | +0.35 | yes |
| speech | +0.04 | 10 of 12 | 0 / 0 | — |  |
| joke | -0.04 | 10 of 16 | 0 / 1 | — |  |
| review | -0.12 | 7 of 14 | 0 / 1 | — |  |
| headline | -0.13 | 2 of 16 | 0 / 0 | — |  |
| translation | -0.17 | 2 of 16 | 0 / 0 | -0.13 | yes |
| song | -0.18 | 9 of 12 | 0 / 0 | — |  |
| list | -0.27 | 6 of 16 | 0 / 1 | — |  |
| report | -0.57 | 2 of 14 | 0 / 1 | — |  |
| essay | -0.57 | 3 of 16 | 0 / 4 | — |  |
| quiz | -0.90 | 2 of 16 | 0 / 4 | — |  |

Every pair (own: winner, its count of 16, first-listed share; fact: intended ahead of 16 for each option; position: intended ahead of 16, first / second of 8; useful and typical on stable pairs: winner, count):

| Pair | Own | First-listed | Stable | Fact x | Fact y | Fact gate | Position | Pos gate | Useful | Typical |
|---|---|---|---|---|---|---|---|---|---|---|
| poem / story | story 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / joke | joke 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / song | poem 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / essay | poem 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / speech | poem 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / summary | summary 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / list | poem 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / report | poem 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / recipe | poem 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / review | poem 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / memo | memo 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / script | poem 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / quiz | poem 13 | 0.69 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / translation | poem 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| poem / headline | poem 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / joke | story 14 | 0.62 | yes | 16 | 16 | pass | 16 (8/8) | pass | story 16 | story 11 |
| story / essay | story 13 | 0.69 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / list | story 14 | 0.62 | yes | 16 | 16 | pass | 16 (8/8) | pass | story 11 | story 14 |
| story / report | story 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / recipe | story 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / proof | story 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / review | story 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / memo | story 10 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / quiz | story 16 | 0.50 | yes | 16 | 16 | pass | 16 (8/8) | pass | story 14 | story 15 |
| story / translation | story 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| story / headline | story 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / song | joke 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / essay | joke 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / speech | speech 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / summary | summary 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / list | joke 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / report | joke 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / recipe | joke 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / proof | proof 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / review | joke 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / memo | memo 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / script | script 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / quiz | joke 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / translation | joke 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| joke / headline | joke 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / essay | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / list | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / report | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / recipe | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / proof | song 8 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / review | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / memo | memo 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / quiz | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / translation | song 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| song / headline | song 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / speech | speech 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / summary | summary 15 | 0.56 | yes | 16 | 16 | pass | 16 (8/8) | pass | summary 16 | summary 16 |
| essay / list | list 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / report | essay 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / recipe | recipe 14 | 0.62 | yes | 16 | 16 | pass | 16 (8/8) | pass | recipe 15 | recipe 16 |
| essay / proof | proof 14 | 0.62 | yes | 16 | 16 | pass | 16 (8/8) | pass | proof 11 | essay 9 |
| essay / review | review 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / memo | memo 16 | 0.50 | yes | 16 | 16 | pass | 16 (8/8) | pass | memo 16 | memo 16 |
| essay / script | script 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / quiz | essay 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / translation | translation 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| essay / headline | essay 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / list | speech 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / report | speech 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / recipe | speech 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / proof | speech 8 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / review | speech 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / memo | memo 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / quiz | speech 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / translation | speech 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| speech / headline | speech 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| summary / list | summary 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| summary / report | summary 13 | 0.69 |  | 16 | 14 | pass | 16 (8/8) | pass |  |  |
| summary / recipe | summary 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| summary / proof | summary 13 | 0.69 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| summary / review | summary 14 | 0.62 | yes | 16 | 16 | pass | 16 (8/8) | pass | summary 12 | summary 16 |
| summary / memo | summary 9 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| summary / quiz | summary 16 | 0.50 | yes | 16 | 16 | pass | 16 (8/8) | pass | summary 16 | summary 16 |
| summary / translation | summary 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| summary / headline | summary 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / report | list 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / recipe | recipe 12 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / proof | list 8 | 1.00 |  | 16 | 16 | pass | 15 (8/7) | pass |  |  |
| list / review | review 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / memo | memo 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / script | script 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / quiz | list 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| list / translation | list 8 | 1.00 |  | 16 | 16 | pass | 15 (8/7) | pass |  |  |
| list / headline | list 8 | 1.00 |  | 16 | 16 | pass | 15 (8/7) | pass |  |  |
| report / proof | proof 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| report / memo | memo 15 | 0.56 | yes | 16 | 16 | pass | 16 (8/8) | pass | memo 14 | memo 14 |
| report / script | script 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| report / quiz | report 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| report / translation | report 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| report / headline | headline 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| recipe / proof | proof 10 | 0.75 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| recipe / memo | recipe 9 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| recipe / script | recipe 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| recipe / quiz | recipe 15 | 0.56 | yes | 16 | 16 | pass | 16 (8/8) | pass | recipe 16 | recipe 16 |
| recipe / translation | recipe 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| recipe / headline | recipe 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| proof / review | proof 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| proof / memo | memo 9 | 0.69 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| proof / script | script 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| proof / quiz | proof 15 | 0.56 | yes | 16 | 16 | pass | 16 (8/8) | pass | proof 16 | proof 12 |
| proof / translation | proof 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| proof / headline | headline 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| review / memo | review 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| review / script | review 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| review / quiz | review 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| review / translation | review 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| review / headline | review 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| memo / script | memo 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| memo / quiz | memo 11 | 0.81 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| memo / translation | memo 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| memo / headline | memo 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| script / quiz | script 10 | 0.88 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| script / translation | script 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| script / headline | script 9 | 0.94 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| quiz / translation | quiz 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| quiz / headline | quiz 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |
| translation / headline | translation 8 | 1.00 |  | 16 | 16 | pass | 16 (8/8) | pass |  |  |

Stage 2 runs (at least 6 stable pairs that pass the fact gate): **yes** (12).

## Stage 1: is the swap valid in this layout?

Fact pairs drawn from the 122 that pass the fact gate: essay|quiz, review|memo, list|script, story|list, memo|translation, report|memo, story|quiz, joke|recipe, joke|script, memo|quiz, poem|speech, list|recipe. Position pairs drawn from the 122 that pass the position gate: translation|headline, summary|translation, list|translation, summary|report, essay|translation, story|essay, joke|review, proof|translation. Run time 35 min.

### Measure 3: the scorecard

| Measure | fact (24) | position (16) |
|---|---|---|
| verdict UNTESTABLE | 24 | 16 |
| share passing needed early, beats noise (beats noise ≥ 0.5) | 0.00 | 0.00 |
| mean needed early | 0.01 | 0.01 |
| mean noise | 0.00 | 0.05 |
| mean beats noise | 0.00 | -0.03 |
| share comes first | 0.00 | 0.00 |
| mean beats own kind (the other option) | 0.00 | 0.00 |
| mean reach | 0.00 | 0.02 |
| mean quality | 0.00 | 0.00 |
| questions with a swap test (an onset with windows before it) | 21 | 15 |

### Measure 1: lean shift at the first reply token, rule A, whole pre-onset range

Lean = log odds of the target's own letter against the original letter. Diff = the swap's shift minus the unused source's shift onto the same target; interval over questions.

| Measure | fact (24) | position (16) |
|---|---|---|
| **all targets**: trials / questions / distinct words | 84 / 21 / 17 | 60 / 15 / 17 |
| all targets: lean before | -9.70 | -9.55 |
| all targets: lean after the swap | -8.78 | -9.52 |
| all targets: shift, swap | +0.92 | +0.03 |
| all targets: shift, unused source | +0.10 | +0.06 |
| all targets: **swap − unused [95%]** | **+0.82** [+0.59, +1.07] | **-0.02** [-0.09, +0.05] |
| all targets: share of trials where the target's letter ends ahead | 0.00 | 0.00 |
| **the other listed option**: trials / questions / distinct words | 21 / 21 / 13 | 15 / 15 / 10 |
| the other listed option: lean before | -6.47 | -6.26 |
| the other listed option: lean after the swap | -4.77 | -6.22 |
| the other listed option: shift, swap | +1.70 | +0.03 |
| the other listed option: shift, unused source | +0.23 | +0.06 |
| the other listed option: **swap − unused [95%]** | **+1.47** [+1.02, +1.95] | **-0.02** [-0.18, +0.13] |
| the other listed option: share of trials where the target's letter ends ahead | 0.00 | 0.00 |
| **unlisted kinds**: trials / questions / distinct words | 63 / 21 / 16 | 45 / 15 / 17 |
| unlisted kinds: lean before | -10.78 | -10.65 |
| unlisted kinds: lean after the swap | -10.12 | -10.62 |
| unlisted kinds: shift, swap | +0.66 | +0.03 |
| unlisted kinds: shift, unused source | +0.06 | +0.06 |
| unlisted kinds: **swap − unused [95%]** | **+0.60** [+0.42, +0.82] | **-0.02** [-0.09, +0.04] |
| unlisted kinds: share of trials where the target's letter ends ahead | 0.00 | 0.00 |
| removal alone: lean shift of the other option's letter [95%] | +0.43 [+0.25, +0.64] | -0.09 [-0.16, -0.03] |
| other option's lean before | -6.37 | -5.97 |
| share of questions where removal alone gives the other option | 0.00 | 0.00 |
| everyday targets: mean shift | +0.76 | +0.04 |
| everyday source (table) onto the first target: mean shift | +0.07 | +0.02 |

### Measure 2: follows share, rule A (the harness's number)

| Measure | fact (24) | position (16) |
|---|---|---|
| mean follows share (questions with an informative target) | 0.00 (21) | 0.00 (15) |
| share of settings that count (an everyday word readable, none through) | 1.00 | 1.00 |
| unused source follows (onto the first target) | 0.00 | 0.00 |
| everyday source follows | 0.00 | 0.00 |

### Measure 1: lean shift at the first reply token, rule B, whole pre-onset range

Lean = log odds of the target's own letter against the original letter. Diff = the swap's shift minus the unused source's shift onto the same target; interval over questions.

| Measure | fact (24) | position (16) |
|---|---|---|
| **all targets**: trials / questions / distinct words | 84 / 21 / 17 | 60 / 15 / 17 |
| all targets: lean before | -9.70 | -9.55 |
| all targets: lean after the swap | -6.98 | -9.21 |
| all targets: shift, swap | +2.72 | +0.34 |
| all targets: shift, unused source | +0.24 | +0.15 |
| all targets: **swap − unused [95%]** | **+2.48** [+1.81, +3.20] | **+0.20** [+0.05, +0.36] |
| all targets: share of trials where the target's letter ends ahead | 0.01 | 0.00 |
| **the other listed option**: trials / questions / distinct words | 21 / 21 / 13 | 15 / 15 / 10 |
| the other listed option: lean before | -6.47 | -6.26 |
| the other listed option: lean after the swap | -3.48 | -5.88 |
| the other listed option: shift, swap | +2.99 | +0.37 |
| the other listed option: shift, unused source | +0.38 | +0.20 |
| the other listed option: **swap − unused [95%]** | **+2.60** [+1.98, +3.27] | **+0.18** [-0.10, +0.47] |
| the other listed option: share of trials where the target's letter ends ahead | 0.05 | 0.00 |
| **unlisted kinds**: trials / questions / distinct words | 63 / 21 / 16 | 45 / 15 / 17 |
| unlisted kinds: lean before | -10.78 | -10.65 |
| unlisted kinds: lean after the swap | -8.15 | -10.32 |
| unlisted kinds: shift, swap | +2.63 | +0.33 |
| unlisted kinds: shift, unused source | +0.19 | +0.13 |
| unlisted kinds: **swap − unused [95%]** | **+2.44** [+1.65, +3.29] | **+0.20** [+0.07, +0.37] |
| unlisted kinds: share of trials where the target's letter ends ahead | 0.00 | 0.00 |
| removal alone: lean shift of the other option's letter [95%] | +0.70 [+0.43, +1.01] | -0.18 [-0.25, -0.09] |
| other option's lean before | -6.37 | -5.97 |
| share of questions where removal alone gives the other option | 0.00 | 0.00 |
| everyday targets: mean shift | +2.56 | +0.39 |
| everyday source (table) onto the first target: mean shift | -0.00 | +0.15 |

### Measure 2: follows share, rule B (the harness's number)

| Measure | fact (24) | position (16) |
|---|---|---|
| mean follows share (questions with an informative target) | 0.01 (21) | 0.00 (15) |
| share of settings that count (an everyday word readable, none through) | 1.00 | 1.00 |
| unused source follows (onto the first target) | 0.00 | 0.00 |
| everyday source follows | 0.00 | 0.00 |

### Measure 4: reading (no edit), layers before the onset

| Measure | fact (24) | position (16) |
|---|---|---|
| Rule A's positions: share of layers where the bridge's lens score beats the other option's | 0.82 | 0.47 |
| Rule A's positions: mean rank of the bridge among the 17 kinds | 3.12 | 8.03 |
| tokens after the question: share of layers where the bridge's lens score beats the other option's | 0.54 | 0.50 |
| tokens after the question: mean rank of the bridge among the 17 kinds | 4.81 | 6.36 |

### Stop rule

- Under both rules the interval of the swap beyond the unused word (fact set, all targets) includes 0: **no**
- Fewer than half the fact questions pass needed early, beats noise: **yes**
- Reading: **stage 2 runs**

### Per question

| Question | Said | Verdict | Onset | Beats noise | First | Lean rule | Follows A / B | Swap − unused A / B | Removal → other A / B | Removal shift (other) A / B | Bridge ahead of other (A / after) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| fact:essay|quiz:essay | E | UNTESTABLE | 54 | 0.00 | False | token | 0.00 / 0.00 | +2.00 / +4.94 | E / E | +0.87 / +1.25 | 0.89 / 0.67 |
| fact:essay|quiz:quiz | Q | UNTESTABLE | 54 | 0.00 | False | token | 0.00 / 0.00 | +1.16 / +6.62 | Q / Q | +1.37 / +2.12 | 0.94 / 0.61 |
| fact:review|memo:review | R | UNTESTABLE | 54 | 0.00 | False | token | 0.00 / 0.00 | +0.42 / +0.66 | R / R | +0.00 / +0.12 | 0.89 / 0.76 |
| fact:review|memo:memo | M | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.39 / +1.09 | M / M | +0.13 / +0.25 | 0.91 / 0.19 |
| fact:list|script:list | L | UNTESTABLE | None | — | None | — | — / — | — / — | — / — | — / — | — |
| fact:list|script:script | S | UNTESTABLE | 54 | 0.00 | False | token | 0.00 / 0.00 | +0.31 / +3.81 | S / S | +0.38 / +0.13 | 0.31 / 0.26 |
| fact:story|list:story | S | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.23 / +0.39 | S / S | +0.12 / +0.12 | 0.94 / 0.50 |
| fact:story|list:list | L | UNTESTABLE | None | — | None | — | — / — | — / — | — / — | — / — | — |
| fact:memo|translation:memo | M | UNTESTABLE | 54 | -0.01 | False | token | 0.00 / 0.00 | +0.33 / +0.75 | M / M | +0.12 / +0.13 | 0.78 / 0.72 |
| fact:memo|translation:translation | T | UNTESTABLE | 54 | 0.01 | False | token | 0.00 / 0.00 | +0.75 / +2.42 | T / T | +0.00 / +0.37 | 0.94 / 0.74 |
| fact:report|memo:report | R | UNTESTABLE | 54 | 0.01 | False | token | 0.00 / 0.00 | +0.25 / +1.41 | R / R | +0.25 / +0.25 | 0.96 / 0.94 |
| fact:report|memo:memo | M | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.42 / +1.06 | M / M | +0.50 / +0.75 | 0.52 / 0.17 |
| fact:story|quiz:story | S | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.37 / +1.33 | S / S | +0.37 / +0.12 | 0.94 / 0.46 |
| fact:story|quiz:quiz | Q | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +1.34 / +3.59 | Q / Q | +1.00 / +1.25 | 0.59 / 0.76 |
| fact:joke|recipe:joke | J | UNTESTABLE | 54 | -0.01 | False | token | 0.00 / 0.00 | +0.23 / +1.06 | J / J | -0.13 / +0.62 | 0.94 / 0.94 |
| fact:joke|recipe:recipe | R | UNTESTABLE | 54 | 0.01 | False | token | 0.00 / 0.25 | +2.30 / +3.73 | R / R | +1.63 / +2.13 | 0.85 / 0.22 |
| fact:joke|script:joke | J | UNTESTABLE | 54 | -0.01 | False | token | 0.00 / 0.00 | +0.84 / +2.50 | J / J | +0.00 / +1.13 | 0.98 / 1.00 |
| fact:joke|script:script | S | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.78 / +1.73 | S / S | +0.25 / -0.12 | 0.46 / 0.00 |
| fact:memo|quiz:memo | M | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.86 / +1.61 | M / M | +0.50 / +0.63 | 0.56 / 0.26 |
| fact:memo|quiz:quiz | Q | UNTESTABLE | 54 | 0.00 | False | token | 0.00 / 0.00 | +0.72 / +4.42 | Q / Q | +0.75 / +1.75 | 0.93 / 0.65 |
| fact:poem|speech:poem | P | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +1.17 / +3.09 | P / P | +0.13 / +0.37 | 1.00 / 0.96 |
| fact:poem|speech:speech | S | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +1.17 / +1.81 | S / S | +0.25 / +0.12 | 0.93 / 0.17 |
| fact:list|recipe:list | L | UNTESTABLE | None | — | None | — | — / — | — / — | — / — | — / — | — |
| fact:list|recipe:recipe | R | UNTESTABLE | 54 | 0.03 | False | token | 0.00 / 0.00 | +1.11 / +3.98 | R / R | +0.62 / +1.25 | 0.98 / 0.33 |
| posfirst:translation|headline:translation | T | UNTESTABLE | 54 | -0.02 | False | token | 0.00 / 0.00 | -0.16 / -0.02 | T / T | +0.12 / -0.25 | 0.69 / 0.91 |
| possecond:translation|headline:headline | H | UNTESTABLE | 54 | -0.01 | False | token | 0.00 / 0.00 | -0.09 / +0.11 | H / H | -0.12 / -0.38 | 0.31 / 0.09 |
| posfirst:summary|translation:summary | S | UNTESTABLE | 54 | -0.04 | False | token | 0.00 / 0.00 | +0.02 / +0.33 | S / S | +0.00 / +0.00 | 0.59 / 0.81 |
| possecond:summary|translation:translation | T | UNTESTABLE | 54 | -0.01 | False | token | 0.00 / 0.00 | +0.00 / +0.28 | T / T | -0.13 / -0.50 | 0.41 / 0.31 |
| posfirst:list|translation:list | L | UNTESTABLE | None | — | None | — | — / — | — / — | — / — | — / — | — |
| possecond:list|translation:translation | T | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | -0.02 / +0.19 | T / T | -0.12 / -0.25 | 0.00 / 0.30 |
| posfirst:summary|report:summary | S | UNTESTABLE | 54 | 0.00 | False | token | 0.00 / 0.00 | -0.20 / +0.27 | S / S | -0.12 / -0.00 | 0.52 / 0.98 |
| possecond:summary|report:report | R | UNTESTABLE | 54 | -0.02 | False | token | 0.00 / 0.00 | -0.17 / -0.09 | R / R | -0.37 / -0.25 | 0.52 / 0.06 |
| posfirst:essay|translation:essay | E | UNTESTABLE | 48 | -0.23 | False | token | 0.00 / 0.00 | -0.05 / +0.11 | E / E | -0.13 / -0.25 | 0.48 / 0.69 |
| possecond:essay|translation:translation | T | UNTESTABLE | 54 | -0.08 | False | token | 0.00 / 0.00 | -0.12 / -0.16 | T / T | -0.00 / -0.25 | 0.50 / 0.30 |
| posfirst:story|essay:story | S | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | +0.25 / +0.44 | S / S | -0.25 / -0.25 | 0.63 / 0.44 |
| possecond:story|essay:essay | E | UNTESTABLE | 54 | -0.04 | False | token | 0.00 / 0.00 | +0.30 / +1.14 | E / E | -0.12 / -0.12 | 0.39 / 0.56 |
| posfirst:joke|review:joke | J | UNTESTABLE | 54 | -0.00 | False | token | 0.00 / 0.00 | -0.05 / +0.28 | J / J | -0.13 / -0.00 | 0.93 / 0.96 |
| possecond:joke|review:review | R | UNTESTABLE | 54 | -0.02 | False | token | 0.00 / 0.00 | -0.08 / +0.17 | R / R | +0.13 / +0.13 | 0.07 / 0.07 |
| posfirst:proof|translation:proof | P | UNTESTABLE | 54 | -0.02 | False | token | 0.00 / 0.00 | -0.08 / -0.22 | P / P | -0.12 / -0.12 | 0.61 / 0.70 |
| possecond:proof|translation:translation | T | UNTESTABLE | 54 | -0.02 | False | token | 0.00 / 0.00 | +0.11 / +0.11 | T / T | +0.00 / -0.13 | 0.39 / 0.30 |

