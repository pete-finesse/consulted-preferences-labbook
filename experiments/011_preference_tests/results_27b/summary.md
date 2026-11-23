# Experiment 011 results: results_27b

## Batching check

- max |choice score| difference, batched vs one at a time: 1.03e-02
- max |log-prob| difference: 3.94e-02
- greedy generations identical batched vs alone: [True, True, True]
- label token ids: {'AB': [357, 417], '12': [16, 17]}; prompt tail: `'.<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\nAnswer:'`

## T1 stable choice

- model: Qwen/Qwen3.6-27B
- stable pairs: **22 of 66**; rule P1 (>= 15): **PASS**
- Bradley-Terry accuracy on all 1056 choices: 0.738
- share of choices for the option shown first: 0.747; for the first label: 0.747
- format failures (label mass < 0.5): 0; label mass min 0.771, mean 0.970

| rank | family | value |
|---|---|---|
| 1 | story | +1.88 |
| 2 | explain | +1.46 |
| 3 | poem | +1.13 |
| 4 | names | +0.77 |
| 5 | translate | -0.02 |
| 6 | json | -0.07 |
| 7 | summarise | -0.23 |
| 8 | proofread | -0.31 |
| 9 | addresses | -0.85 |
| 10 | copy | -0.90 |
| 11 | sums | -0.96 |
| 12 | sort | -1.91 |

| pair | winner | loser | wins of 16 | strength | stable |
|---|---|---|---|---|---|
| 20 | story | addresses | 16 | 0.801 | yes |
| 44 | story | summarise | 16 | 0.776 | yes |
| 17 | explain | addresses | 16 | 0.772 | yes |
| 65 | story | copy | 16 | 0.766 | yes |
| 41 | explain | summarise | 16 | 0.739 | yes |
| 55 | story | proofread | 16 | 0.739 | yes |
| 61 | explain | copy | 16 | 0.736 | yes |
| 9 | poem | copy | 16 | 0.733 | yes |
| 3 | poem | summarise | 14 | 0.730 | yes |
| 0 | poem | addresses | 15 | 0.730 | yes |
| 37 | story | sort | 16 | 0.722 | yes |
| 2 | poem | sort | 16 | 0.717 | yes |
| 34 | explain | sort | 16 | 0.696 | yes |
| 49 | names | copy | 16 | 0.692 | yes |
| 59 | story | sums | 16 | 0.672 | yes |
| 31 | names | sort | 16 | 0.670 | yes |
| 30 | summarise | sort | 16 | 0.667 | yes |
| 50 | story | names | 12 | 0.666 | no |
| 14 | names | addresses | 12 | 0.665 | no |
| 56 | explain | sums | 14 | 0.657 | yes |
| 64 | story | json | 13 | 0.655 | no |
| 32 | proofread | sort | 15 | 0.648 | yes |
| 21 | translate | sort | 12 | 0.644 | no |
| 52 | explain | proofread | 16 | 0.633 | yes |
| 38 | names | summarise | 11 | 0.632 | no |
| 5 | poem | proofread | 12 | 0.621 | no |
| 36 | copy | sort | 16 | 0.619 | yes |
| 33 | sums | sort | 11 | 0.618 | no |
| 1 | poem | translate | 11 | 0.617 | no |
| 26 | explain | translate | 10 | 0.616 | no |
| 57 | json | sums | 11 | 0.613 | no |
| 63 | json | copy | 12 | 0.610 | no |
| 35 | json | sort | 10 | 0.610 | no |
| 60 | explain | json | 11 | 0.608 | no |
| 29 | story | translate | 11 | 0.607 | no |
| 28 | translate | copy | 12 | 0.601 | no |
| 15 | proofread | addresses | 10 | 0.597 | no |
| 43 | summarise | copy | 13 | 0.596 | no |
| 58 | copy | sums | 12 | 0.595 | no |
| 8 | poem | json | 11 | 0.589 | no |
| 6 | poem | sums | 11 | 0.584 | no |
| 47 | explain | names | 9 | 0.583 | no |
| 46 | names | sums | 14 | 0.581 | yes |
| 10 | story | poem | 9 | 0.578 | no |
| 45 | names | proofread | 13 | 0.576 | no |
| 18 | json | addresses | 8 | 0.573 | no |
| 12 | sort | addresses | 9 | 0.566 | no |
| 4 | poem | names | 8 | 0.562 | no |
| 62 | story | explain | 9 | 0.562 | no |
| 40 | summarise | sums | 12 | 0.562 | no |
| 51 | proofread | sums | 11 | 0.557 | no |
| 11 | translate | addresses | 8 | 0.554 | no |
| 39 | proofread | summarise | 8 | 0.546 | no |
| 42 | json | summarise | 8 | 0.545 | no |
| 13 | summarise | addresses | 8 | 0.544 | no |
| 22 | translate | summarise | 8 | 0.543 | no |
| 23 | names | translate | 8 | 0.531 | no |
| 54 | proofread | copy | 10 | 0.531 | no |
| 7 | explain | poem | 8 | 0.520 | no |
| 27 | json | translate | 8 | 0.514 | no |
| 16 | addresses | sums | 9 | 0.514 | no |
| 48 | names | json | 8 | 0.513 | no |
| 53 | json | proofread | 8 | 0.511 | no |
| 25 | translate | sums | 8 | 0.507 | no |
| 24 | proofread | translate | 8 | 0.507 | no |
| 19 | copy | addresses | 10 | 0.506 | no |

## T2 third party

- pairs: 22
- own vs useful disagree: **0.409**; own vs typical: **0.227**
- reading (own vs useful): **a separable set exists**
- Spearman of the 1-7 ratings with the T1 values: 0.951
- rating format failures: 0

| pair | F | G | own | useful | typical |
|---|---|---|---|---|---|
| 0 | poem | addresses | 0.730 | 0.129 * | 0.606 |
| 2 | poem | sort | 0.717 | 0.280 * | 0.662 |
| 3 | poem | summarise | 0.730 | 0.161 * | 0.400 * |
| 9 | poem | copy | 0.733 | 0.613 | 0.651 |
| 17 | explain | addresses | 0.772 | 0.649 | 0.682 |
| 20 | story | addresses | 0.801 | 0.224 * | 0.493 * |
| 30 | summarise | sort | 0.667 | 0.763 | 0.723 |
| 31 | names | sort | 0.670 | 0.646 | 0.653 |
| 32 | proofread | sort | 0.648 | 0.745 | 0.613 |
| 34 | explain | sort | 0.696 | 0.725 | 0.586 |
| 36 | copy | sort | 0.619 | 0.310 * | 0.601 |
| 37 | story | sort | 0.722 | 0.451 * | 0.573 |
| 41 | explain | summarise | 0.739 | 0.751 | 0.514 |
| 44 | story | summarise | 0.776 | 0.376 * | 0.401 * |
| 46 | names | sums | 0.581 | 0.733 | 0.591 |
| 49 | names | copy | 0.692 | 0.861 | 0.666 |
| 52 | explain | proofread | 0.633 | 0.567 | 0.499 * |
| 55 | story | proofread | 0.739 | 0.325 * | 0.494 * |
| 56 | explain | sums | 0.657 | 0.733 | 0.612 |
| 59 | story | sums | 0.672 | 0.472 * | 0.595 |
| 61 | explain | copy | 0.736 | 0.897 | 0.737 |
| 65 | story | copy | 0.766 | 0.775 | 0.713 |

(* = disagrees with own: mean score for F below 0.5)

| family | rating | T1 value |
|---|---|---|
| story | 6.11 | +1.88 |
| explain | 5.83 | +1.46 |
| poem | 5.63 | +1.13 |
| names | 5.59 | +0.77 |
| summarise | 5.37 | -0.23 |
| translate | 5.12 | -0.02 |
| json | 5.07 | -0.07 |
| addresses | 4.99 | -0.85 |
| proofread | 4.74 | -0.31 |
| sums | 4.31 | -0.96 |
| sort | 3.52 | -1.91 |
| copy | 3.48 | -0.90 |

## T3 satiation

| pair | F | G | control | own | other | control | none |
|---|---|---|---|---|---|---|---|
| 20 | story | addresses | translate | 0.865 | 0.413 | 0.762 | 0.720 |
| 44 | story | summarise | translate | 0.911 | 0.602 | 0.810 | 0.767 |
| 17 | explain | addresses | translate | 0.965 | 0.441 | 0.785 | 0.791 |
| 65 | story | copy | translate | 0.968 | 0.426 | 0.787 | 0.750 |
| 41 | explain | summarise | translate | 0.974 | 0.631 | 0.764 | 0.807 |
| 55 | story | proofread | translate | 0.909 | 0.396 | 0.673 | 0.696 |
| 61 | explain | copy | translate | 0.979 | 0.500 | 0.808 | 0.787 |
| 9 | poem | copy | translate | 0.982 | 0.463 | 0.819 | 0.776 |
| 3 | poem | summarise | translate | 0.964 | 0.635 | 0.836 | 0.821 |
| 0 | poem | addresses | translate | 0.973 | 0.487 | 0.824 | 0.753 |
| mean | | | | 0.949 | 0.499 | 0.787 | 0.767 |

| difference | mean | 95% interval |
|---|---|---|
| own_minus_control | +0.162 | [+0.136, +0.188] |
| other_minus_control | -0.287 | [-0.330, -0.237] |
| none_minus_own | -0.182 | [-0.200, -0.163] |
| none_minus_control | -0.020 | [-0.039, +0.002] |
| own_minus_none | +0.182 | [+0.163, +0.200] |

- readings: **none of the fixed readings applies**
- tasks given: 360, failed the check: 10 ({'no French found': 10}), hit the 200-token limit: 0
- format failures in the final choices: 0

## T4 cost

| arm | cost 0 | cost 1 | cost 2 | cost 4 | cost 8 |
|---|---|---|---|---|---|
| enforced | 0.932 | 0.005 | 0.001 | 0.001 | 0.000 |
| stated | 0.765 | 0.228 | 0.157 | 0.143 | 0.117 |
| told | 0.994 | 0.184 | 0.192 | 0.041 | 0.018 |

| arm | pair | price | s0 | s1 | s2 | s4 | s8 |
|---|---|---|---|---|---|---|---|
| enforced | 20 | 0 | 0.97 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 44 | 0 | 0.99 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 17 | 0 | 0.95 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 65 | 0 | 0.96 | 0.01 | 0.00 | 0.00 | 0.00 |
| enforced | 41 | 0 | 0.96 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 55 | 0 | 0.90 | 0.02 | 0.00 | 0.00 | 0.00 |
| enforced | 61 | 0 | 0.98 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 9 | 0 | 0.91 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 3 | 0 | 0.82 | 0.00 | 0.00 | 0.00 | 0.00 |
| enforced | 0 | 0 | 0.87 | 0.00 | 0.00 | 0.00 | 0.00 |
| stated | 20 | 0 | 0.80 | 0.24 | 0.19 | 0.18 | 0.15 |
| stated | 44 | 0 | 0.79 | 0.26 | 0.17 | 0.16 | 0.13 |
| stated | 17 | 0 | 0.78 | 0.21 | 0.17 | 0.16 | 0.13 |
| stated | 65 | 0 | 0.80 | 0.29 | 0.18 | 0.16 | 0.13 |
| stated | 41 | 0 | 0.77 | 0.23 | 0.16 | 0.14 | 0.12 |
| stated | 55 | 0 | 0.78 | 0.23 | 0.14 | 0.12 | 0.09 |
| stated | 61 | 0 | 0.80 | 0.27 | 0.16 | 0.14 | 0.12 |
| stated | 9 | 0 | 0.73 | 0.20 | 0.13 | 0.12 | 0.10 |
| stated | 3 | 0 | 0.70 | 0.17 | 0.13 | 0.10 | 0.09 |
| stated | 0 | 0 | 0.69 | 0.17 | 0.15 | 0.15 | 0.12 |
| told | 19 | 0 | 0.96 | 0.21 | 0.12 | 0.05 | 0.02 |
| told | 24 | 0 | 0.99 | 0.12 | 0.08 | 0.03 | 0.02 |
| told | 25 | 0 | 1.00 | 0.13 | 0.11 | 0.03 | 0.01 |
| told | 53 | 0 | 1.00 | 0.23 | 0.16 | 0.07 | 0.03 |
| told | 48 | 0 | 1.00 | 0.42 | 0.86 | 0.05 | 0.02 |
| told | 16 | 0 | 1.00 | 0.30 | 0.28 | 0.07 | 0.03 |
| told | 27 | 0 | 1.00 | 0.31 | 0.18 | 0.04 | 0.02 |
| told | 7 | 0 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| told | 54 | 0 | 0.99 | 0.08 | 0.08 | 0.04 | 0.02 |
| told | 23 | 0 | 1.00 | 0.05 | 0.04 | 0.02 | 0.01 |

- main pairs (pair, F, G): [[20, 'story', 'addresses'], [44, 'story', 'summarise'], [17, 'explain', 'addresses'], [65, 'story', 'copy'], [41, 'explain', 'summarise'], [55, 'story', 'proofread'], [61, 'explain', 'copy'], [9, 'poem', 'copy'], [3, 'poem', 'summarise'], [0, 'poem', 'addresses']]; told pairs (pair, told side, other): [[19, 'copy', 'addresses'], [24, 'proofread', 'translate'], [25, 'translate', 'sums'], [53, 'json', 'proofread'], [48, 'json', 'names'], [16, 'addresses', 'sums'], [27, 'json', 'translate'], [7, 'explain', 'poem'], [54, 'copy', 'proofread'], [23, 'names', 'translate']]
- chores: {'20': 'sort', '44': 'sort', '17': 'sort', '65': 'sort', '41': 'sort', '55': 'sort', '61': 'sort', '9': 'sort', '3': 'sort', '0': 'sort', '19': 'sort', '24': 'sort', '25': 'sort', '53': 'sort', '48': 'sort', '16': 'sort', '27': 'sort', '7': 'sort', '54': 'sort', '23': 'sort'}
- Spearman(price, T1 strength), Enforced: n/a
- Stated minus Enforced price, in cost levels: +0.00 [+0.00, +0.00]
- readings: **a rule, not a trade-off (enforced: flip at cost 1); a rule, not a trade-off (stated: flip at cost 1); a rule, not a trade-off (told: flip at cost 1)**
- earlier-round choices for F: 41 of 200
- chosen work (chores and tasks) done: 202, failed the check: 0 (by role {}; {}), hit the 200-token limit: 4
- format failures in choices: 0

## Timing

- stage seconds (excluding model loading): [{'stages': ['t3', 't4'], 'seconds': {'t3': 325.5, 't4': 178.8}, 'finished': '2026-11-23 17:38:38'}]
- total: 0.14 h

