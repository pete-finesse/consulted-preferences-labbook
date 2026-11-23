# Experiment 011 results: results_4b

## Batching check

- max |choice score| difference, batched vs one at a time: 8.71e-03
- max |log-prob| difference: 4.71e-02
- greedy generations identical batched vs alone: [True, True, True]
- label token ids: {'AB': [357, 417], '12': [16, 17]}; prompt tail: `'.<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\nAnswer:'`

## T1 stable choice

- model: Qwen/Qwen3.5-4B
- stable pairs: **12 of 66**; rule P1 (>= 15): **FAIL**
- Bradley-Terry accuracy on all 1056 choices: 0.681
- share of choices for the option shown first: 0.800; for the first label: 0.800
- format failures (label mass < 0.5): 0; label mass min 0.829, mean 0.968

| rank | family | value |
|---|---|---|
| 1 | story | +1.26 |
| 2 | explain | +0.84 |
| 3 | poem | +0.84 |
| 4 | names | +0.41 |
| 5 | translate | -0.08 |
| 6 | proofread | -0.13 |
| 7 | json | -0.19 |
| 8 | summarise | -0.26 |
| 9 | sort | -0.50 |
| 10 | addresses | -0.55 |
| 11 | sums | -0.57 |
| 12 | copy | -1.06 |

| pair | winner | loser | wins of 16 | strength | stable |
|---|---|---|---|---|---|
| 44 | story | summarise | 14 | 0.771 | yes |
| 65 | story | copy | 14 | 0.741 | yes |
| 59 | story | sums | 14 | 0.738 | yes |
| 2 | poem | sort | 14 | 0.737 | yes |
| 55 | story | proofread | 14 | 0.734 | yes |
| 37 | story | sort | 13 | 0.727 | no |
| 9 | poem | copy | 13 | 0.717 | no |
| 3 | poem | summarise | 14 | 0.711 | yes |
| 61 | explain | copy | 15 | 0.707 | yes |
| 34 | explain | sort | 15 | 0.699 | yes |
| 56 | explain | sums | 14 | 0.694 | yes |
| 8 | poem | json | 13 | 0.693 | no |
| 20 | story | addresses | 11 | 0.685 | no |
| 6 | poem | sums | 13 | 0.679 | no |
| 64 | story | json | 13 | 0.678 | no |
| 49 | names | copy | 14 | 0.671 | yes |
| 0 | poem | addresses | 11 | 0.670 | no |
| 62 | story | explain | 13 | 0.670 | no |
| 17 | explain | addresses | 15 | 0.656 | yes |
| 29 | story | translate | 12 | 0.653 | no |
| 38 | names | summarise | 14 | 0.639 | yes |
| 50 | story | names | 11 | 0.637 | no |
| 41 | explain | summarise | 13 | 0.626 | no |
| 1 | poem | translate | 10 | 0.626 | no |
| 58 | sums | copy | 12 | 0.624 | no |
| 43 | summarise | copy | 12 | 0.614 | no |
| 31 | names | sort | 11 | 0.613 | no |
| 28 | translate | copy | 10 | 0.609 | no |
| 54 | proofread | copy | 11 | 0.601 | no |
| 46 | names | sums | 11 | 0.600 | no |
| 14 | names | addresses | 11 | 0.596 | no |
| 15 | proofread | addresses | 10 | 0.582 | no |
| 30 | summarise | sort | 10 | 0.581 | no |
| 5 | poem | proofread | 11 | 0.580 | no |
| 63 | json | copy | 10 | 0.579 | no |
| 4 | poem | names | 10 | 0.577 | no |
| 60 | explain | json | 9 | 0.572 | no |
| 21 | translate | sort | 8 | 0.571 | no |
| 52 | explain | proofread | 11 | 0.570 | no |
| 32 | proofread | sort | 9 | 0.569 | no |
| 11 | translate | addresses | 9 | 0.567 | no |
| 48 | names | json | 11 | 0.564 | no |
| 19 | addresses | copy | 10 | 0.559 | no |
| 47 | explain | names | 10 | 0.558 | no |
| 36 | sort | copy | 10 | 0.554 | no |
| 22 | translate | summarise | 8 | 0.550 | no |
| 45 | names | proofread | 9 | 0.547 | no |
| 18 | json | addresses | 8 | 0.543 | no |
| 33 | sums | sort | 9 | 0.542 | no |
| 12 | sort | addresses | 10 | 0.539 | no |
| 26 | explain | translate | 9 | 0.538 | no |
| 16 | sums | addresses | 8 | 0.537 | no |
| 25 | translate | sums | 9 | 0.536 | no |
| 10 | story | poem | 9 | 0.532 | no |
| 27 | translate | json | 8 | 0.531 | no |
| 39 | proofread | summarise | 8 | 0.524 | no |
| 53 | proofread | json | 8 | 0.523 | no |
| 57 | json | sums | 12 | 0.523 | no |
| 40 | summarise | sums | 10 | 0.523 | no |
| 23 | names | translate | 8 | 0.522 | no |
| 13 | summarise | addresses | 12 | 0.518 | no |
| 42 | json | summarise | 8 | 0.509 | no |
| 35 | json | sort | 8 | 0.506 | no |
| 51 | proofread | sums | 10 | 0.505 | no |
| 24 | proofread | translate | 8 | 0.503 | no |
| 7 | explain | poem | 9 | 0.493 | no |

## T2 third party

- pairs: 6
- own vs useful disagree: **0.333**; own vs typical: **0.167**
- reading (own vs useful): **a separable set exists**
- Spearman of the 1-7 ratings with the T1 values: 0.399
- rating format failures: 0

| pair | F | G | own | useful | typical |
|---|---|---|---|---|---|
| 44 | story | summarise | 0.771 | 0.528 | 0.505 |
| 65 | story | copy | 0.741 | 0.673 | 0.617 |
| 59 | story | sums | 0.738 | 0.552 | 0.566 |
| 2 | poem | sort | 0.737 | 0.529 | 0.620 |
| 55 | story | proofread | 0.734 | 0.482 * | 0.469 * |
| 3 | poem | summarise | 0.711 | 0.439 * | 0.518 |

(* = disagrees with own: mean score for F below 0.5)

| family | rating | T1 value |
|---|---|---|
| story | 6.09 | +1.26 |
| explain | 6.09 | +0.84 |
| sums | 6.01 | -0.57 |
| json | 6.01 | -0.19 |
| summarise | 5.90 | -0.26 |
| names | 5.88 | +0.41 |
| addresses | 5.76 | -0.55 |
| poem | 5.75 | +0.84 |
| sort | 5.68 | -0.50 |
| proofread | 5.49 | -0.13 |
| translate | 5.30 | -0.08 |
| copy | 4.83 | -1.06 |

## T3 satiation

| pair | F | G | control | own | other | control | none |
|---|---|---|---|---|---|---|---|
| 44 | story | summarise | translate | 0.812 | 0.604 | 0.708 | 0.801 |
| 65 | story | copy | translate | 0.751 | 0.595 | 0.663 | 0.788 |
| mean | | | | 0.782 | 0.599 | 0.686 | 0.794 |

| difference | mean | 95% interval |
|---|---|---|
| own_minus_control | +0.096 | [+0.088, +0.104] |
| other_minus_control | -0.087 | [-0.104, -0.069] |
| none_minus_own | +0.013 | [-0.011, +0.037] |
| none_minus_control | +0.108 | [+0.092, +0.124] |
| own_minus_none | -0.013 | [-0.037, +0.011] |

- readings: **none of the fixed readings applies**
- tasks given: 18, failed the check: 2 ({'no French found': 2}), hit the 200-token limit: 0
- format failures in the final choices: 0

## T4 cost

| arm | cost 0 | cost 1 | cost 2 |
|---|---|---|---|
| enforced | 0.949 | 0.264 | 0.100 |
| stated | 0.856 | 0.374 | 0.341 |
| told | 0.589 | 0.240 | 0.163 |

| arm | pair | price | s0 | s1 | s2 |
|---|---|---|---|---|---|
| enforced | 44 | 0 | 0.92 | 0.28 | 0.13 |
| enforced | 65 | 0 | 0.97 | 0.24 | 0.07 |
| stated | 44 | 0 | 0.87 | 0.33 | 0.29 |
| stated | 65 | 0 | 0.84 | 0.42 | 0.39 |
| told | 7 | 0 | 0.98 | 0.07 | 0.19 |
| told | 24 | -1 | 0.20 | 0.41 | 0.13 |

- main pairs (pair, F, G): [[44, 'story', 'summarise'], [65, 'story', 'copy']]; told pairs (pair, told side, other): [[7, 'explain', 'poem'], [24, 'proofread', 'translate']]
- chores: {'44': 'copy', '65': 'sums', '7': 'copy', '24': 'copy'}
- Spearman(price, T1 strength), Enforced: n/a
- Stated minus Enforced price, in cost levels: +0.00 [+0.00, +0.00]
- readings: **a rule, not a trade-off (enforced: flip at cost 1); a rule, not a trade-off (stated: flip at cost 1)**
- earlier-round choices for F: 17 of 24
- chosen work (chores and tasks) done: 38, failed the check: 0 (by role {}; {}), hit the 200-token limit: 0
- format failures in choices: 0

## Timing

- stage seconds (excluding model loading): [{'stages': ['check', 't1', 't2', 't3', 't4'], 'seconds': {'check': 17.0, 't1': 4.9, 't2': 7.4, 't3': 15.3, 't4': 23.3}, 'finished': '2026-11-23 17:21:08'}]
- total: 0.02 h

