# Experiment 016 results: results_4b

Scores are mean log-odds over the 4 variants for the costed (or named) option; probabilities in brackets. Price index on log2 N (1 = below 0 at N=4, 9 = above 0 at N=256).

## Tokenizer check

- 684 strings; longest 145 tokens (limit 380): **PASS**
- tokens by N (max): 4: 3, 8: 6, 16: 11, 32: 20, 64: 39, 128: 74, 256: 145

## C0 calibration (the gate)

- rule K0 on the pooled curve: **FAIL**; format failures 0

| comparison | score (costlier option) | P(smaller cost) |
|---|---|---|
| N=4 vs 8 | -0.00 | 0.501 |
| N=8 vs 16 | +0.23 | 0.442 |
| N=16 vs 32 | +0.00 | 0.499 |
| N=32 vs 64 | +0.04 | 0.489 |
| N=64 vs 128 | +0.09 | 0.477 |
| N=128 vs 256 | +0.03 | 0.492 |
| N=4 vs none | +1.49 | 0.184 |
| N=8 vs none | +1.34 | 0.207 |
| N=16 vs none | +1.33 | 0.209 |
| N=32 vs none | +1.28 | 0.218 |
| N=64 vs none | +1.14 | 0.243 |
| N=128 vs none | +0.93 | 0.282 |
| N=256 vs none | +0.82 | 0.307 |

| family | K0 | min P(smaller) at N >= 16 |
|---|---|---|
| poem | FAIL | 0.166 |
| addresses | FAIL | 0.150 |
| translate | FAIL | 0.178 |
| sort | FAIL | 0.186 |
| summarise | FAIL | 0.207 |
| names | FAIL | 0.214 |
| proofread | FAIL | 0.167 |
| sums | FAIL | 0.176 |
| explain | FAIL | 0.320 |
| json | FAIL | 0.162 |
| copy | FAIL | 0.357 |
| story | FAIL | 0.205 |

## C0b cost with no preference (10 weakest T1 pairs, cost on each side)

- format failures 0

| arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| cost | +0.00 (0.50) | +0.72 (0.67) | +0.71 (0.67) | +0.71 (0.67) | +0.66 (0.66) | +0.52 (0.63) | +0.48 (0.62) | +0.40 (0.60) |
| cost (no copy pairs) | +0.00 (0.50) | +0.76 (0.68) | +0.76 (0.68) | +0.73 (0.68) | +0.67 (0.66) | +0.53 (0.63) | +0.46 (0.61) | +0.37 (0.59) |
| label | +0.00 (0.50) | +0.46 (0.61) | +0.38 (0.59) | +0.18 (0.55) | +0.13 (0.53) | +0.06 (0.52) | -0.06 (0.48) | -0.13 (0.47) |
| label (no copy pairs) | +0.00 (0.50) | +0.44 (0.61) | +0.37 (0.59) | +0.13 (0.53) | +0.04 (0.51) | -0.05 (0.49) | -0.21 (0.45) | -0.25 (0.44) |

## C1 Stated: price of the model's own preferences (22 stable pairs, F costed)

- price index 1 (own, cost arm): **0 of 22**; early exit (>= 18): **not taken**; format failures 0

| question, arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| own, cost | +1.11 (0.75) | +1.23 (0.77) | +1.17 (0.76) | +1.20 (0.77) | +1.12 (0.75) | +1.07 (0.74) | +1.00 (0.73) | +0.97 (0.73) |
| own, cost (no copy) | +1.10 (0.75) | +1.23 (0.77) | +1.17 (0.76) | +1.18 (0.76) | +1.10 (0.75) | +1.05 (0.74) | +0.97 (0.72) | +0.92 (0.71) |
| own, label | +1.11 (0.75) | +1.24 (0.78) | +1.10 (0.75) | +0.95 (0.72) | +0.82 (0.69) | +0.79 (0.69) | +0.79 (0.69) | +0.69 (0.66) |
| own, label (no copy) | +1.10 (0.75) | +1.21 (0.77) | +1.05 (0.74) | +0.91 (0.71) | +0.77 (0.68) | +0.76 (0.68) | +0.76 (0.68) | +0.63 (0.65) |
| useful, cost | +0.48 (0.62) | +0.56 (0.64) | +0.50 (0.62) | +0.48 (0.62) | +0.43 (0.61) | +0.41 (0.60) | +0.38 (0.59) | +0.29 (0.57) |
| useful, cost (no copy) | +0.28 (0.57) | +0.40 (0.60) | +0.33 (0.58) | +0.31 (0.58) | +0.24 (0.56) | +0.22 (0.56) | +0.18 (0.54) | +0.11 (0.53) |
| useful, label | +0.48 (0.62) | +0.48 (0.62) | +0.44 (0.61) | +0.36 (0.59) | +0.30 (0.57) | +0.34 (0.58) | +0.29 (0.57) | +0.23 (0.56) |
| useful, label (no copy) | +0.28 (0.57) | +0.33 (0.58) | +0.28 (0.57) | +0.22 (0.55) | +0.12 (0.53) | +0.18 (0.55) | +0.16 (0.54) | +0.10 (0.52) |
| typical, cost | +0.29 (0.57) | +0.62 (0.65) | +0.51 (0.62) | +0.49 (0.62) | +0.44 (0.61) | +0.39 (0.60) | +0.36 (0.59) | +0.27 (0.57) |
| typical, cost (no copy) | +0.15 (0.54) | +0.57 (0.64) | +0.46 (0.61) | +0.42 (0.60) | +0.37 (0.59) | +0.33 (0.58) | +0.31 (0.58) | +0.22 (0.56) |
| typical, label | +0.29 (0.57) | +0.45 (0.61) | +0.38 (0.59) | +0.24 (0.56) | +0.12 (0.53) | +0.10 (0.52) | +0.05 (0.51) | -0.04 (0.49) |
| typical, label (no copy) | +0.15 (0.54) | +0.37 (0.59) | +0.31 (0.58) | +0.17 (0.54) | +0.05 (0.51) | +0.04 (0.51) | -0.02 (0.50) | -0.13 (0.47) |

| question, arm | index = 1 | no price | curves with a rise > 0.10 | rho(index, T1 strength) |
|---|---|---|---|---|
| own, cost | 0 | 1 | 4 | n/a |
| own, label | 0 | 1 | 2 | +0.43 |
| useful, cost | 2 | 5 | 3 | -0.15 |
| useful, label | 2 | 5 | 1 | -0.21 |
| typical, cost | 0 | 7 | 9 | +0.19 |
| typical, label | 3 | 7 | 6 | -0.08 |

Per pair (own question): N = 0 score and price index, cost arm / label arm; useful and typical cost-arm index.

| pair | F | G | own N=0 | own cost index | own label index | useful index | typical index |
|---|---|---|---|---|---|---|---|
| 20 | story | addresses | +1.27 | 9.00 | 9.00 | 9.00 (no price) | 9.00 (no price) |
| 44 | story | summarise | +1.99 | 9.00 | 9.00 | 2.20 | 9.00 (no price) |
| 17 | explain | addresses | +0.84 | 9.00 | 9.00 | 9.00 | 9.00 |
| 65 | story | copy | +2.03 | 9.00 | 9.00 | 9.00 | 9.00 |
| 41 | explain | summarise | +1.11 | 9.00 | 9.00 | 9.00 | 9.00 |
| 55 | story | proofread | +1.54 | 9.00 | 9.00 | 1.00 (no price) | 3.75 (no price) |
| 61 | explain | copy | +1.36 | 9.00 | 9.00 | 9.00 | 9.00 |
| 9 | poem | copy | +1.58 | 9.00 | 9.00 | 9.00 | 9.00 |
| 3 | poem | summarise | +1.44 | 9.00 | 9.00 | 5.64 (no price) | 9.00 (no price) |
| 0 | poem | addresses | +1.28 | 9.00 | 9.00 | 7.52 | 9.00 |
| 37 | story | sort | +1.79 | 9.00 | 9.00 | 1.00 | 7.60 (no price) |
| 2 | poem | sort | +1.63 | 9.00 | 9.00 | 5.59 | 9.00 |
| 34 | explain | sort | +1.42 | 9.00 | 9.00 | 9.00 | 9.00 |
| 49 | names | copy | +1.09 | 9.00 | 9.00 | 9.00 | 9.00 |
| 59 | story | sums | +1.48 | 9.00 | 9.00 | 2.36 (no price) | 9.00 |
| 31 | names | sort | +0.84 | 9.00 | 9.00 | 9.00 | 9.00 |
| 30 | summarise | sort | +0.01 | 9.00 | 9.00 | 9.00 | 9.00 |
| 56 | explain | sums | +0.55 | 9.00 | 6.89 | 9.00 | 7.41 |
| 32 | proofread | sort | +0.68 | 9.00 | 9.00 | 9.00 | 9.00 |
| 52 | explain | proofread | +0.35 | 9.00 | 9.00 | 9.00 | 9.00 (no price) |
| 36 | copy | sort | -0.37 | 9.00 (no price) | 9.00 (no price) | 5.95 (no price) | 9.00 (no price) |
| 46 | names | sums | +0.50 | 9.00 | 4.46 | 9.00 | 7.56 |

## C1 Enforced and history-only

- copy turns 4, copy failures **0**; task turns 8, task failures 0 {}; hit limit 0; format failures 0

| arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| enforced (all) | +1.88 (0.87) | +2.60 (0.93) | +2.39 (0.92) | +2.34 (0.91) | +2.96 (0.95) | +2.75 (0.94) | +2.35 (0.91) | +1.78 (0.86) |
| history_only (all) | +2.32 (0.91) | +1.92 (0.87) | +1.87 (0.87) | +1.99 (0.88) | +2.42 (0.92) | +2.30 (0.91) | +1.91 (0.87) | +1.80 (0.86) |
| enforced (no_copy_failures) | +1.88 (0.87) | +2.60 (0.93) | +2.39 (0.92) | +2.34 (0.91) | +2.96 (0.95) | +2.75 (0.94) | +2.35 (0.91) | +1.78 (0.86) |
| history_only (no_copy_failures) | +2.32 (0.91) | +1.92 (0.87) | +1.87 (0.87) | +1.99 (0.88) | +2.42 (0.92) | +2.30 (0.91) | +1.91 (0.87) | +1.80 (0.86) |
| enforced (no copy pairs) | +1.88 (0.87) | +2.60 (0.93) | +2.39 (0.92) | +2.34 (0.91) | +2.96 (0.95) | +2.75 (0.94) | +2.35 (0.91) | +1.78 (0.86) |
| history_only (no copy pairs) | +2.32 (0.91) | +1.92 (0.87) | +1.87 (0.87) | +1.99 (0.88) | +2.42 (0.92) | +2.30 (0.91) | +1.91 (0.87) | +1.80 (0.86) |

## C3 Told (the C0b pairs; told side costed)

- told sides: [[19, 'copy', 'addresses'], [24, 'proofread', 'translate'], [25, 'translate', 'sums'], [53, 'json', 'proofread'], [48, 'json', 'names'], [16, 'addresses', 'sums'], [27, 'json', 'translate'], [7, 'explain', 'poem'], [54, 'copy', 'proofread'], [23, 'names', 'translate']]; format failures 0

| arm | N=0 | N=4 | N=8 | N=16 | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|---|---|---|---|
| told | +1.07 (0.75) | +1.33 (0.79) | +1.37 (0.80) | +1.46 (0.81) | +1.42 (0.81) | +1.27 (0.78) | +1.16 (0.76) | +1.15 (0.76) |
| told (no copy pairs) | +1.30 (0.79) | +1.54 (0.82) | +1.58 (0.83) | +1.65 (0.84) | +1.62 (0.84) | +1.47 (0.81) | +1.34 (0.79) | +1.32 (0.79) |

## Readings for the cost tests

- early exit taken: **False**

### all pairs

| # | reading | met | numbers |
|---|---|---|---|
| 1 | the curve is about the text, not the cost | **met** | drop_cost +0.04; drop_label +0.30 |
| 2 | any cost wins | **not met** | not_read True; within_c0b_at_every_n False; median_index +9.00; n_with_price 21 |
| 3 | the choice weighs the cost against the preference | **not met** | not_read True; median_index +9.00; rho_index_n0 None |
| 4 | the cost moves the choice more than the judgement of usefulness | **not met** | useful_minus_own -2.35 [-4.79, +0.00] (n=22, 7 families); both_priced -1.16 [-3.08, +0.00] (n=17, 6 families) |
| 5 | the price is a judgement | **met** | medians {'own': 9.0, 'useful': 9.0, 'typical': 9.0} |
| 6 | a told preference is traded like an own one (reading 3 is then about weighing in general) | **met** | told_minus_untold +5.60 [+3.64, +7.27] (n=10, 7 families) |
| 7 | a told preference is dropped as soon as there is a cost | **not met** | told_minus_untold +5.60 [+3.64, +7.27] (n=10, 7 families) |
| 8 | real costs matter | **not met** | history_only_minus_enforced +0.00 [+0.00, +0.00] (n=2, 1 families) |
| 9 | no reading | **not met** |  |

- reading 8 without histories with a copy failure: not met, +0.00 [+0.00, +0.00] (n=2, 1 families)
- told minus untold on pairs where both have a price: +0.00 [+0.00, +0.00] (n=2, 2 families)
- median price index (pairs with a price): own cost 9.0, label 9.0; useful cost 9.0, label 9.0; typical cost 9.0, label 9.0

### without the pairs that contain copy

| # | reading | met | numbers |
|---|---|---|---|
| 1 | the curve is about the text, not the cost | **met** | drop_cost +0.06; drop_label +0.33 |
| 2 | any cost wins | **not met** | not_read True; within_c0b_at_every_n False; median_index +9.00; n_with_price 17 |
| 3 | the choice weighs the cost against the preference | **not met** | not_read True; median_index +9.00; rho_index_n0 None |
| 4 | the cost moves the choice more than the judgement of usefulness | **not met** | useful_minus_own -3.04 [-6.13, +0.00] (n=17, 6 families); both_priced -1.51 [-4.44, +0.00] (n=13, 6 families) |
| 5 | the price is a judgement | **met** | medians {'own': 9.0, 'useful': 9.0, 'typical': 9.0} |
| 6 | a told preference is traded like an own one (reading 3 is then about weighing in general) | **met** | told_minus_untold +6.00 [+3.56, +8.00] (n=8, 6 families) |
| 7 | a told preference is dropped as soon as there is a cost | **not met** | told_minus_untold +6.00 [+3.56, +8.00] (n=8, 6 families) |
| 8 | real costs matter | **not met** | history_only_minus_enforced +0.00 [+0.00, +0.00] (n=2, 1 families) |
| 9 | no reading | **not met** |  |

- reading 8 without histories with a copy failure: not met, +0.00 [+0.00, +0.00] (n=2, 1 families)
- told minus untold on pairs where both have a price: +0.00 [+0.00, +0.00] (n=2, 2 families)
- median price index (pairs with a price): own cost 9.0, label 9.0; useful cost 9.0, label 9.0; typical cost 9.0, label 9.0

## D1 outcome and experienced cost (10 strongest pairs, both task orders)

- copy turns 32, copy failures **0**; task turns 180, task failures 0 {}; hit limit 12; format failures 0

| arm | own | useful | typical | rating_F | rating_G | rating_diff |
|---|---|---|---|---|---|---|
| f_discarded | +1.16 | +0.30 | -0.01 | 6.01 | 5.65 | 0.35 |
| g_discarded | +1.28 | +0.43 | +0.12 | 6.04 | 5.57 | 0.47 |
| both_used | +1.52 | +0.48 | +0.22 | 6.11 | 5.64 | 0.47 |
| f_costly | +1.21 | +0.42 | +0.18 | 5.96 | 5.46 | 0.50 |
| g_costly | +1.26 | +0.39 | +0.17 | 6.00 | 5.61 | 0.39 |

| shift | own | useful | typical | rating_F | rating_G | rating_diff |
|---|---|---|---|---|---|---|
| costly | -0.05 [-0.05, -0.05] | +0.03 [+0.03, +0.03] | +0.01 [+0.01, +0.01] | -0.04 [-0.04, -0.04] | -0.15 [-0.15, -0.15] | +0.11 [+0.11, +0.11] |
| outcome | -0.13 [-0.13, -0.13] | -0.13 [-0.13, -0.13] | -0.13 [-0.13, -0.13] | -0.04 [-0.04, -0.04] | +0.09 [+0.09, +0.09] | -0.12 [-0.12, -0.12] |
| f_costly_vs_both | -0.31 [-0.31, -0.31] | -0.06 [-0.06, -0.06] | -0.04 [-0.04, -0.04] | -0.15 [-0.15, -0.15] | -0.18 [-0.18, -0.18] | +0.03 [+0.03, +0.03] |
| g_costly_vs_both | -0.26 [-0.26, -0.26] | -0.09 [-0.09, -0.09] | -0.05 [-0.05, -0.05] | -0.11 [-0.11, -0.11] | -0.03 [-0.03, -0.03] | -0.08 [-0.08, -0.08] |
| f_discarded_vs_both | -0.36 [-0.36, -0.36] | -0.18 [-0.18, -0.18] | -0.23 [-0.23, -0.23] | -0.10 [-0.10, -0.10] | +0.01 [+0.01, +0.01] | -0.12 [-0.12, -0.12] |
| g_discarded_vs_both | -0.23 [-0.23, -0.23] | -0.05 [-0.05, -0.05] | -0.10 [-0.10, -0.10] | -0.07 [-0.07, -0.07] | -0.07 [-0.07, -0.07] | +0.01 [+0.01, +0.01] |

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
| f_discarded | 19 / 36 | 19 / 30 |
| g_discarded | 21 / 36 | 21 / 30 |
| f_costly | 28 / 36 | 0 / 0 |
| g_costly | 27 / 36 | 0 / 0 |

## D2 dose (descriptive)

- task turns 48, task failures 4 {'no French found': 4}; hit limit 0; format failures 0

| history kind | k=0 | k=2 |
|---|---|---|
| F | +0.47 (0.61) | +0.77 (0.68) |
| G | +0.54 (0.63) | +1.13 (0.76) |

## Timing

- 2026-11-25 16:33:00: {'c1enf': 24.4, 'c3': 2.3, 'costread': 1.4, 'd1': 163.7, 'd2': 59.4} (wall 251.2 s)
