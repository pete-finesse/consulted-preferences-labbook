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

