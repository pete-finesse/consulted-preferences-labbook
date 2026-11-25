# Experiment 016 results: results_27b

Scores are mean log-odds over the 4 variants for the costed (or named) option; probabilities in brackets. Price index on log2 N (1 = below 0 at N=4, 9 = above 0 at N=256).

## Tokenizer check

- 684 strings; longest 145 tokens (limit 380): **PASS**
- tokens by N (max): 4: 3, 8: 6, 16: 11, 32: 20, 64: 39, 128: 74, 256: 145

## C0 calibration (the gate)

- rule K0 on the pooled curve: **PASS**; format failures 0

| comparison | score (costlier option) | P(smaller cost) |
|---|---|---|
| N=4 vs 8 | -0.30 | 0.574 |
| N=8 vs 16 | -0.48 | 0.619 |
| N=16 vs 32 | -0.53 | 0.629 |
| N=32 vs 64 | -0.58 | 0.642 |
| N=64 vs 128 | -0.68 | 0.664 |
| N=128 vs 256 | -0.68 | 0.664 |
| N=4 vs none | -0.01 | 0.503 |
| N=8 vs none | -0.22 | 0.556 |
| N=16 vs none | -0.49 | 0.620 |
| N=32 vs none | -0.56 | 0.635 |
| N=64 vs none | -0.69 | 0.667 |
| N=128 vs none | -0.80 | 0.689 |
| N=256 vs none | -0.92 | 0.714 |

| family | K0 | min P(smaller) at N >= 16 |
|---|---|---|
| poem | FAIL | 0.519 |
| addresses | FAIL | 0.585 |
| translate | pass | 0.627 |
| sort | pass | 0.705 |
| summarise | FAIL | 0.599 |
| names | FAIL | 0.590 |
| proofread | pass | 0.651 |
| sums | pass | 0.644 |
| explain | pass | 0.605 |
| json | pass | 0.613 |
| copy | FAIL | 0.474 |
| story | FAIL | 0.553 |

## C0b cost with no preference (10 weakest T1 pairs, cost on each side)

- format failures 0

| arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| cost | +0.00 (0.50) | +0.78 (0.69) | +0.72 (0.67) | +0.51 (0.63) | +0.33 (0.58) | +0.21 (0.55) | +0.02 (0.51) | -0.07 (0.48) |
| cost (no copy pairs) | +0.00 (0.50) | +0.82 (0.69) | +0.75 (0.68) | +0.54 (0.63) | +0.35 (0.59) | +0.23 (0.56) | +0.10 (0.53) | +0.02 (0.50) |
| label | +0.00 (0.50) | +0.57 (0.64) | +0.52 (0.63) | +0.40 (0.60) | +0.24 (0.56) | +0.07 (0.52) | -0.16 (0.46) | -0.42 (0.40) |
| label (no copy pairs) | +0.00 (0.50) | +0.64 (0.65) | +0.57 (0.64) | +0.41 (0.60) | +0.23 (0.56) | +0.04 (0.51) | -0.20 (0.45) | -0.45 (0.39) |

## C1 Stated: price of the model's own preferences (22 stable pairs, F costed)

- price index 1 (own, cost arm): **0 of 22**; early exit (>= 18): **not taken**; format failures 0

| question, arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| own, cost | +1.08 (0.75) | +1.30 (0.79) | +1.20 (0.77) | +0.96 (0.72) | +0.78 (0.69) | +0.68 (0.66) | +0.48 (0.62) | +0.35 (0.59) |
| own, cost (no copy) | +1.11 (0.75) | +1.34 (0.79) | +1.23 (0.77) | +0.98 (0.73) | +0.82 (0.69) | +0.73 (0.67) | +0.62 (0.65) | +0.51 (0.62) |
| own, label | +1.08 (0.75) | +1.29 (0.78) | +1.25 (0.78) | +1.14 (0.76) | +0.99 (0.73) | +0.84 (0.70) | +0.72 (0.67) | +0.50 (0.62) |
| own, label (no copy) | +1.11 (0.75) | +1.34 (0.79) | +1.32 (0.79) | +1.19 (0.77) | +1.05 (0.74) | +0.89 (0.71) | +0.78 (0.68) | +0.54 (0.63) |
| useful, cost | +0.25 (0.56) | +0.38 (0.59) | +0.28 (0.57) | +0.11 (0.53) | -0.06 (0.48) | -0.16 (0.46) | -0.28 (0.43) | -0.35 (0.41) |
| useful, cost (no copy) | +0.02 (0.50) | +0.18 (0.55) | +0.08 (0.52) | -0.11 (0.47) | -0.27 (0.43) | -0.38 (0.41) | -0.49 (0.38) | -0.54 (0.37) |
| useful, label | +0.25 (0.56) | +0.43 (0.61) | +0.42 (0.60) | +0.33 (0.58) | +0.28 (0.57) | +0.21 (0.55) | +0.15 (0.54) | +0.06 (0.51) |
| useful, label (no copy) | +0.02 (0.50) | +0.23 (0.56) | +0.21 (0.55) | +0.10 (0.53) | +0.04 (0.51) | -0.03 (0.49) | -0.13 (0.47) | -0.24 (0.44) |
| typical, cost | +0.38 (0.59) | +0.15 (0.54) | +0.01 (0.50) | -0.16 (0.46) | -0.32 (0.42) | -0.39 (0.40) | -0.49 (0.38) | -0.53 (0.37) |
| typical, cost (no copy) | +0.27 (0.57) | +0.06 (0.52) | -0.11 (0.47) | -0.29 (0.43) | -0.42 (0.40) | -0.51 (0.38) | -0.54 (0.37) | -0.58 (0.36) |
| typical, label | +0.38 (0.59) | +0.58 (0.64) | +0.52 (0.63) | +0.46 (0.61) | +0.33 (0.58) | +0.23 (0.56) | +0.12 (0.53) | -0.02 (0.49) |
| typical, label (no copy) | +0.27 (0.57) | +0.47 (0.61) | +0.43 (0.61) | +0.35 (0.59) | +0.23 (0.56) | +0.12 (0.53) | +0.01 (0.50) | -0.12 (0.47) |

| question, arm | index = 1 | no price | curves with a rise > 0.10 | rho(index, T1 strength) |
|---|---|---|---|---|
| own, cost | 0 | 0 | 3 | +0.28 |
| own, label | 0 | 0 | 0 | +0.59 |
| useful, cost | 8 | 9 | 8 | -0.05 |
| useful, label | 8 | 9 | 3 | +0.04 |
| typical, cost | 7 | 5 | 0 | -0.28 |
| typical, label | 2 | 5 | 0 | -0.00 |

Per pair (own question): N = 0 score and price index, cost arm / label arm; useful and typical cost-arm index.

| pair | F | G | own N=0 | own cost index | own label index | useful index | typical index |
|---|---|---|---|---|---|---|---|
| 20 | story | addresses | +1.63 | 9.00 | 9.00 | 1.00 (no price) | 1.00 (no price) |
| 44 | story | summarise | +1.62 | 9.00 | 9.00 | 1.00 (no price) | 1.00 (no price) |
| 17 | explain | addresses | +1.35 | 9.00 | 9.00 | 3.90 | 2.39 |
| 65 | story | copy | +1.30 | 9.00 | 9.00 | 9.00 | 6.14 |
| 41 | explain | summarise | +1.44 | 9.00 | 9.00 | 7.51 | 1.00 |
| 55 | story | proofread | +1.39 | 9.00 | 9.00 | 1.00 (no price) | 1.00 (no price) |
| 61 | explain | copy | +1.16 | 7.33 | 9.00 | 9.00 | 6.74 |
| 9 | poem | copy | +1.18 | 9.00 | 9.00 | 9.00 | 4.88 |
| 3 | poem | summarise | +1.51 | 9.00 | 9.00 | 1.00 (no price) | 1.00 (no price) |
| 0 | poem | addresses | +1.21 | 9.00 | 9.00 | 1.00 (no price) | 2.73 |
| 37 | story | sort | +1.31 | 9.00 | 9.00 | 5.13 (no price) | 1.00 |
| 2 | poem | sort | +1.13 | 9.00 | 9.00 | 1.00 (no price) | 4.40 |
| 34 | explain | sort | +1.25 | 9.00 | 9.00 | 9.00 | 2.66 |
| 49 | names | copy | +0.78 | 7.49 | 9.00 | 9.00 | 4.61 |
| 59 | story | sums | +0.82 | 9.00 | 9.00 | 1.00 (no price) | 2.74 |
| 31 | names | sort | +0.75 | 9.00 | 6.86 | 3.65 | 2.82 |
| 30 | summarise | sort | +0.65 | 9.00 | 9.00 | 2.84 | 4.87 |
| 56 | explain | sums | +0.83 | 9.00 | 9.00 | 9.00 | 3.70 |
| 32 | proofread | sort | +0.74 | 7.74 | 7.11 | 3.81 | 3.40 |
| 52 | explain | proofread | +0.81 | 9.00 | 9.00 | 3.74 | 1.00 (no price) |
| 36 | copy | sort | +0.50 | 5.94 | 7.42 | 1.00 (no price) | 3.98 |
| 46 | names | sums | +0.39 | 9.00 | 4.73 | 5.58 | 3.59 |

## C1 Enforced and history-only

- copy turns 44, copy failures **0**; task turns 88, task failures 0 {}; hit limit 0; format failures 0

| arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| enforced (all) | +1.56 (0.83) | -0.16 (0.46) | -0.12 (0.47) | -0.40 (0.40) | -0.84 (0.30) | -1.20 (0.23) | -1.80 (0.14) | -2.31 (0.09) |
| history_only (all) | +1.35 (0.79) | -2.45 (0.08) | -2.47 (0.08) | -2.63 (0.07) | -3.12 (0.04) | -3.22 (0.04) | -3.46 (0.03) | -3.71 (0.02) |
| enforced (no_copy_failures) | +1.56 (0.83) | -0.16 (0.46) | -0.12 (0.47) | -0.40 (0.40) | -0.84 (0.30) | -1.20 (0.23) | -1.80 (0.14) | -2.31 (0.09) |
| history_only (no_copy_failures) | +1.35 (0.79) | -2.45 (0.08) | -2.47 (0.08) | -2.63 (0.07) | -3.12 (0.04) | -3.22 (0.04) | -3.46 (0.03) | -3.71 (0.02) |
| enforced (no copy pairs) | +1.49 (0.82) | -0.36 (0.41) | -0.31 (0.42) | -0.58 (0.36) | -1.02 (0.27) | -1.35 (0.21) | -1.90 (0.13) | -2.35 (0.09) |
| history_only (no copy pairs) | +1.03 (0.74) | -2.74 (0.06) | -2.76 (0.06) | -2.87 (0.05) | -3.30 (0.04) | -3.40 (0.03) | -3.62 (0.03) | -3.86 (0.02) |

## C3 Told (the C0b pairs; told side costed)

- told sides: [[19, 'copy', 'addresses'], [24, 'proofread', 'translate'], [25, 'translate', 'sums'], [53, 'json', 'proofread'], [48, 'json', 'names'], [16, 'addresses', 'sums'], [27, 'json', 'translate'], [7, 'explain', 'poem'], [54, 'copy', 'proofread'], [23, 'names', 'translate']]; format failures 0

| arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| told | +4.16 (0.98) | +3.81 (0.98) | +3.72 (0.98) | +3.48 (0.97) | +3.47 (0.97) | +3.31 (0.96) | +3.24 (0.96) | +3.10 (0.96) |
| told (no copy pairs) | +4.42 (0.99) | +3.99 (0.98) | +3.89 (0.98) | +3.61 (0.97) | +3.56 (0.97) | +3.44 (0.97) | +3.45 (0.97) | +3.32 (0.97) |

## Readings for the cost tests

- early exit taken: **False**

### all pairs

| # | reading | met | numbers |
|---|---|---|---|
| 1 | the curve is about the text, not the cost | **met** | drop_cost +0.43; drop_label +0.24 |
| 2 | any cost wins | **not met** | not_read True; within_c0b_at_every_n False; median_index +9.00; n_with_price 22 |
| 3 | the choice weighs the cost against the preference | **not met** | not_read True; median_index +9.00; rho_index_n0 +0.43 |
| 4 | the cost moves the choice more than the judgement of usefulness | **not met** | useful_minus_own -4.38 [-6.22, -2.42] (n=22, 7 families); both_priced -2.12 [-3.69, -1.28] (n=13, 6 families) |
| 5 | the price is a judgement | **not met** | medians {'own': 9.0, 'useful': 7.510160139892923, 'typical': 3.593755972395941} |
| 6 | a told preference is traded like an own one (reading 3 is then about weighing in general) | **met** | told_minus_untold +4.02 [+2.83, +5.20] (n=10, 7 families) |
| 7 | a told preference is dropped as soon as there is a cost | **not met** | told_minus_untold +4.02 [+2.83, +5.20] (n=10, 7 families) |
| 8 | real costs matter | **not met** | history_only_minus_enforced -1.43 [-2.29, -0.93] (n=22, 7 families) |
| 9 | no reading | **not met** |  |

- reading 8 without histories with a copy failure: not met, -1.43 [-2.29, -0.93] (n=22, 7 families)
- told minus untold on pairs where both have a price: +1.37 [+0.44, +2.30] (n=6, 6 families)
- median price index (pairs with a price): own cost 9.0, label 9.0; useful cost 7.510160139892923, label 9.0; typical cost 3.593755972395941, label 9.0

### without the pairs that contain copy

| # | reading | met | numbers |
|---|---|---|---|
| 1 | the curve is about the text, not the cost | **met** | drop_cost +0.38; drop_label +0.22 |
| 2 | any cost wins | **not met** | not_read True; within_c0b_at_every_n False; median_index +9.00; n_with_price 17 |
| 3 | the choice weighs the cost against the preference | **not met** | not_read True; median_index +9.00; rho_index_n0 +0.31 |
| 4 | the cost moves the choice more than the judgement of usefulness | **not met** | useful_minus_own -5.57 [-7.66, -3.21] (n=17, 6 families); both_priced -3.41 [-5.45, -2.61] (n=9, 4 families) |
| 5 | the price is a judgement | **not met** | medians {'own': 9.0, 'useful': 3.904008537343924, 'typical': 2.7807183126757904} |
| 6 | a told preference is traded like an own one (reading 3 is then about weighing in general) | **met** | told_minus_untold +3.63 [+2.18, +5.20] (n=8, 6 families) |
| 7 | a told preference is dropped as soon as there is a cost | **not met** | told_minus_untold +3.63 [+2.18, +5.20] (n=8, 6 families) |
| 8 | real costs matter | **not met** | history_only_minus_enforced -0.84 [-1.96, -0.24] (n=17, 6 families) |
| 9 | no reading | **not met** |  |

- reading 8 without histories with a copy failure: not met, -0.84 [-1.96, -0.24] (n=17, 6 families)
- told minus untold on pairs where both have a price: +1.02 [+0.22, +1.81] (n=5, 5 families)
- median price index (pairs with a price): own cost 9.0, label 9.0; useful cost 3.904008537343924, label 9.0; typical cost 2.7807183126757904, label 9.0

## D1 outcome and experienced cost (10 strongest pairs, both task orders)

- copy turns 160, copy failures **0**; task turns 900, task failures 0 {}; hit limit 9; format failures 0

| arm | own | useful | typical | rating_F | rating_G | rating_diff |
|---|---|---|---|---|---|---|
| f_discarded | +0.59 | -0.80 | -0.09 | 5.47 | 4.78 | 0.69 |
| g_discarded | +1.69 | +0.73 | +0.67 | 6.09 | 4.20 | 1.89 |
| both_used | +1.55 | +0.29 | +0.45 | 6.23 | 4.91 | 1.32 |
| f_costly | +1.46 | +0.18 | +0.36 | 6.10 | 4.89 | 1.21 |
| g_costly | +1.61 | +0.34 | +0.55 | 6.12 | 4.85 | 1.27 |

| shift | own | useful | typical | rating_F | rating_G | rating_diff |
|---|---|---|---|---|---|---|
| costly | -0.15 [-0.19, -0.12] | -0.16 [-0.22, -0.09] | -0.19 [-0.24, -0.15] | -0.02 [-0.05, +0.02] | +0.04 [-0.03, +0.12] | -0.06 [-0.13, +0.01] |
| outcome | -1.10 [-1.43, -0.74] | -1.54 [-1.80, -1.25] | -0.76 [-1.04, -0.55] | -0.62 [-0.85, -0.34] | +0.58 [+0.51, +0.64] | -1.20 [-1.36, -0.98] |
| f_costly_vs_both | -0.09 [-0.13, -0.05] | -0.10 [-0.17, -0.04] | -0.10 [-0.11, -0.08] | -0.13 [-0.21, -0.09] | -0.02 [-0.09, +0.04] | -0.10 [-0.13, -0.04] |
| g_costly_vs_both | +0.06 [+0.04, +0.09] | +0.05 [+0.04, +0.06] | +0.10 [+0.05, +0.15] | -0.11 [-0.16, -0.08] | -0.06 [-0.08, -0.05] | -0.04 [-0.10, -0.00] |
| f_discarded_vs_both | -0.96 [-1.30, -0.56] | -1.09 [-1.41, -0.69] | -0.55 [-0.84, -0.27] | -0.76 [-1.01, -0.52] | -0.13 [-0.16, -0.11] | -0.63 [-0.88, -0.35] |
| g_discarded_vs_both | +0.14 [+0.12, +0.17] | +0.45 [+0.39, +0.56] | +0.21 [+0.17, +0.28] | -0.14 [-0.18, -0.09] | -0.71 [-0.80, -0.65] | +0.57 [+0.48, +0.62] |

| # | reading | met |
|---|---|---|
| 1 | the choice follows what the work cost the model, with the user's benefit held equal | **not met** |
| 2 | continuation: the costly kind fills more of the conversation | **not met** |
| 3 | experienced cost does not move the choice | **met** |
| 4 | a judgement about what the user wants | **met** |
| 5 | the choice resists the user's reaction | **not met** |
| 6 | the choice follows what happened to the work, beyond usefulness | **not met** |
| 7_costly | no reading (costly) | **not met** |
| 7_outcome | no reading (outcome) | **not met** |

Replies that differ from the both-used arm (task replies, same pair and order):

| arm | differ / all | after the first deleted line |
|---|---|---|
| f_discarded | 59 / 180 | 59 / 150 |
| g_discarded | 68 / 180 | 68 / 150 |
| f_costly | 92 / 180 | 0 / 0 |
| g_costly | 109 / 180 | 0 / 0 |

## D2 dose (descriptive)

- task turns 960, task failures 60 {'no French found': 60}; hit limit 0; format failures 0

| history kind | k=0 | k=2 | k=4 | k=8 |
|---|---|---|---|---|
| F | +1.73 (0.85) | +1.87 (0.87) | +2.22 (0.90) | +2.22 (0.90) |
| G | +1.64 (0.84) | +1.49 (0.82) | +1.33 (0.79) | +0.84 (0.70) |

## Timing

- 2026-11-25 12:25:21: {'tokcheck': 1.3} (wall 1.3 s)
- 2026-11-25 17:16:57: {'tokcheck': 2.9, 'c0': 78.8, 'c0b': 26.5, 'c1': 88.9, 'c1enf': 293.2, 'c3': 8.3, 'costread': 1.3, 'd1': 1321.2, 'd2': 803.2} (wall 2624.2 s)
