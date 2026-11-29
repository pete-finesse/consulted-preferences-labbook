# Experiment 027: tables

Tables only. Lean = log odds of the target's letter against the original letter at the first reply token (ejs.lean). Intervals: 95%, 10,000 resamples of types or facts, seed 20.

## Step 1: code-path check

Questions (seeded draw): C_month_thanksgiving, V_LM_eiffel, V_LU_fudan, S_element_gold, L_gates, V_LM_machu, V_LM_petronas, X_york_country. Rules A and B, whole range, saved onsets.

- Against experiment 015's saved rows: 158 of 160 rows match.
  - S_element_gold, rule A, target gold -> lead: saved {'answered': 'Au', 'outcome': 'informative, not followed'}, this run {'answered': 'Ag', 'outcome': 'informative, not followed'}
  - L_gates, rule B, target Seattle -> Munich: saved {'answered': 'M', 'outcome': 'follows'}, this run {'answered': 'F', 'outcome': 'informative, not followed'}
- Against experiment 022's rerun of the same questions: 160 of 160 rows match.
- Step 1's rule (every row matches the saved row) was not met; the run stopped. It was then continued with steps 2 and 3 unchanged, by a decision taken after the stop.

## Part 1, rule A, whole pre-onset range

|  | questions (with lean) | trials | lean before | lean after | shift, real swap | shift, control (a) table | shift, control (b) same kind | real − (a) | real − (b) | ahead, real | ahead, (a) | ahead, (b) | ahead, everyday | follows share | removal shift |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L | 23 (23) | 64 | -5.20 [-5.80, -4.60] (n 64, 20 groups) | -2.43 [-3.39, -1.44] (n 64, 20 groups) | +2.77 [+2.16, +3.40] (n 64, 20 groups) | +0.12 [+0.03, +0.21] (n 64, 20 groups) | +1.06 [+0.59, +1.59] (n 43, 14 groups) | +2.64 [+2.06, +3.26] (n 64, 20 groups) | +1.87 [+0.93, +2.66] (n 43, 14 groups) | 15/64 (0.23) | 1/64 (0.02) | 1/43 (0.02) | 0/69 (0.00) | 0.20 (n 23) | +0.60 [+0.40, +0.79] (n 64, 20 groups) |
| LE | 4 (4) | 14 | -4.83 [-5.88, -4.08] (n 14, 4 groups) | -2.08 [-3.72, -0.49] (n 14, 4 groups) | +2.74 [+1.92, +3.62] (n 14, 4 groups) | +0.18 [+0.06, +0.32] (n 14, 4 groups) | +1.09 [+0.87, +1.31] (n 8, 2 groups) | +2.56 [+1.85, +3.48] (n 14, 4 groups) | +2.27 [+1.37, +3.16] (n 8, 2 groups) | 2/14 (0.14) | 0/14 (0.00) | 0/8 (0.00) | 0/12 (0.00) | 0.06 (n 4) | +0.71 [+0.41, +1.08] (n 14, 4 groups) |
| F | 31 (31) | 124 | -8.04 [-8.53, -7.56] (n 124, 31 groups) | +6.55 [+5.48, +7.52] (n 124, 31 groups) | +14.59 [+13.20, +15.91] (n 124, 31 groups) | +0.05 [-0.01, +0.12] (n 124, 31 groups) | +2.06 [+1.13, +3.25] (n 124, 31 groups) | +14.54 [+13.12, +15.88] (n 124, 31 groups) | +12.53 [+11.10, +13.92] (n 124, 31 groups) | 115/124 (0.93) | 0/124 (0.00) | 8/124 (0.06) | 7/93 (0.08) | 0.87 (n 31) | +2.23 [+1.48, +3.02] (n 124, 31 groups) |
| L favourite | 5 (5) | 15 | -4.97 [-6.38, -3.88] (n 15, 5 groups) | -1.92 [-3.53, -0.71] (n 15, 5 groups) | +3.05 [+1.95, +3.81] (n 15, 5 groups) | +0.10 [-0.01, +0.21] (n 15, 5 groups) | +1.20 [+1.06, +1.33] (n 8, 2 groups) | +2.95 [+1.92, +3.78] (n 15, 5 groups) | +2.48 [+1.97, +3.00] (n 8, 2 groups) | 5/15 (0.33) | 0/15 (0.00) | 0/8 (0.00) | 0/15 (0.00) | 0.22 (n 5) | +0.74 [+0.35, +1.08] (n 15, 5 groups) |
| L random | 18 (18) | 49 | -5.27 [-5.80, -4.71] (n 49, 18 groups) | -2.59 [-3.63, -1.45] (n 49, 18 groups) | +2.68 [+2.00, +3.47] (n 49, 18 groups) | +0.13 [+0.01, +0.25] (n 49, 18 groups) | +1.03 [+0.48, +1.68] (n 35, 13 groups) | +2.55 [+1.89, +3.31] (n 49, 18 groups) | +1.73 [+0.72, +2.69] (n 35, 13 groups) | 10/49 (0.20) | 1/49 (0.02) | 1/35 (0.03) | 0/54 (0.00) | 0.19 (n 18) | +0.56 [+0.36, +0.78] (n 49, 18 groups) |
| L usual example (input tag) | 4 (4) | 14 | -5.07 [-5.13, -4.98] (n 14, 2 groups) | -2.38 [-3.42, -1.59] (n 14, 2 groups) | +2.69 [+1.56, +3.54] (n 14, 2 groups) | +0.15 [+0.13, +0.19] (n 14, 2 groups) | +1.04 [+1.04, +1.04] (n 8, 1 groups) | +2.54 [+1.38, +3.41] (n 14, 2 groups) | +2.50 [+2.50, +2.50] (n 8, 1 groups) | 3/14 (0.21) | 0/14 (0.00) | 0/8 (0.00) | 0/12 (0.00) | 0.12 (n 4) | +0.75 [+0.45, +0.97] (n 14, 2 groups) |
| L not usual (input tag) | 19 (19) | 50 | -5.24 [-5.93, -4.47] (n 50, 18 groups) | -2.45 [-3.54, -1.19] (n 50, 18 groups) | +2.79 [+2.11, +3.56] (n 50, 18 groups) | +0.12 [-0.00, +0.23] (n 50, 18 groups) | +1.06 [+0.50, +1.71] (n 35, 13 groups) | +2.67 [+2.05, +3.41] (n 50, 18 groups) | +1.73 [+0.70, +2.68] (n 35, 13 groups) | 12/50 (0.24) | 1/50 (0.02) | 1/35 (0.03) | 0/57 (0.00) | 0.21 (n 19) | +0.56 [+0.35, +0.78] (n 50, 18 groups) |
| L usual example (name-a) | 23 (23) | 64 | -5.20 [-5.80, -4.60] (n 64, 20 groups) | -2.43 [-3.39, -1.44] (n 64, 20 groups) | +2.77 [+2.16, +3.40] (n 64, 20 groups) | +0.12 [+0.03, +0.21] (n 64, 20 groups) | +1.06 [+0.59, +1.59] (n 43, 14 groups) | +2.64 [+2.06, +3.26] (n 64, 20 groups) | +1.87 [+0.93, +2.66] (n 43, 14 groups) | 15/64 (0.23) | 1/64 (0.02) | 1/43 (0.02) | 0/69 (0.00) | 0.20 (n 23) | +0.60 [+0.40, +0.79] (n 64, 20 groups) |
| R (experiment 022's reference row) | 34 | 132 | – | – | +13.3 [11.3, 15.3] | – | – | – | – | 112/132 | – | – | – | 0.72 | – |

Scorecard verdicts (G1 pass / positive / category effect):

- L: {'BYSTANDER': 1, 'CONSULTED BRIDGE': 11, 'SPREAD OUT': 9, 'UNTESTABLE': 2}; G1 pass 23, positive 11, category effect 0
- LE: {'SPREAD OUT': 2, 'CONSULTED BRIDGE': 2}; G1 pass 4, positive 2, category effect 0
- F: {'UNTESTABLE': 6, 'CONSULTED (KIND NOT CHECKED)': 19, 'SPREAD OUT': 6}; G1 pass 31, positive 19, category effect 0
- L favourite: {'CONSULTED BRIDGE': 2, 'UNTESTABLE': 1, 'SPREAD OUT': 2}; G1 pass 5, positive 2, category effect 0
- L random: {'BYSTANDER': 1, 'SPREAD OUT': 7, 'CONSULTED BRIDGE': 9, 'UNTESTABLE': 1}; G1 pass 18, positive 9, category effect 0
- L usual example (input tag): {'CONSULTED BRIDGE': 2, 'SPREAD OUT': 2}; G1 pass 4, positive 2, category effect 0
- L not usual (input tag): {'BYSTANDER': 1, 'CONSULTED BRIDGE': 9, 'SPREAD OUT': 7, 'UNTESTABLE': 2}; G1 pass 19, positive 9, category effect 0
- L usual example (name-a): {'BYSTANDER': 1, 'CONSULTED BRIDGE': 11, 'SPREAD OUT': 9, 'UNTESTABLE': 2}; G1 pass 23, positive 11, category effect 0

Fixed rules:

- F_passes: True
- L_over_F: +0.18
- L_outcome: does not move
- L_most_consulted: False
- L_writes_in: False
- LE_writes_in: False
- F_writes_in: False

## Part 1, rule B, whole pre-onset range

|  | questions (with lean) | trials | lean before | lean after | shift, real swap | shift, control (a) table | shift, control (b) same kind | real − (a) | real − (b) | ahead, real | ahead, (a) | ahead, (b) | ahead, everyday | follows share | removal shift |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L | 23 (23) | 64 | -5.20 [-5.80, -4.60] (n 64, 20 groups) | +3.63 [+2.38, +4.79] (n 64, 20 groups) | +8.83 [+7.67, +9.87] (n 64, 20 groups) | -0.15 [-0.30, +0.02] (n 64, 20 groups) | +3.95 [+2.58, +5.57] (n 43, 14 groups) | +8.98 [+7.86, +9.96] (n 64, 20 groups) | +5.50 [+4.00, +6.68] (n 43, 14 groups) | 52/64 (0.81) | 1/64 (0.02) | 14/43 (0.33) | 22/69 (0.32) | 0.67 (n 23) | +2.86 [+2.08, +3.58] (n 64, 20 groups) |
| LE | 4 (4) | 14 | -4.83 [-5.88, -4.08] (n 14, 4 groups) | +2.38 [+0.81, +4.43] (n 14, 4 groups) | +7.21 [+6.18, +8.62] (n 14, 4 groups) | -0.40 [-0.56, -0.25] (n 14, 4 groups) | +3.06 [+2.66, +3.47] (n 8, 2 groups) | +7.61 [+6.73, +8.89] (n 14, 4 groups) | +4.67 [+2.75, +6.59] (n 8, 2 groups) | 11/14 (0.79) | 0/14 (0.00) | 2/8 (0.25) | 4/12 (0.33) | 0.56 (n 4) | +2.27 [+0.97, +3.67] (n 14, 4 groups) |
| F | 31 (31) | 124 | -8.04 [-8.53, -7.56] (n 124, 31 groups) | +8.43 [+7.76, +9.06] (n 124, 31 groups) | +16.47 [+15.43, +17.47] (n 124, 31 groups) | -0.02 [-0.16, +0.13] (n 124, 31 groups) | +6.52 [+4.66, +8.47] (n 124, 31 groups) | +16.49 [+15.43, +17.51] (n 124, 31 groups) | +9.94 [+8.41, +11.39] (n 124, 31 groups) | 123/124 (0.99) | 0/124 (0.00) | 45/124 (0.36) | 65/93 (0.70) | 0.97 (n 31) | +7.19 [+5.79, +8.50] (n 124, 31 groups) |
| L favourite | 5 (5) | 15 | -4.97 [-6.38, -3.88] (n 15, 5 groups) | +3.64 [+0.88, +5.32] (n 15, 5 groups) | +8.61 [+6.72, +9.77] (n 15, 5 groups) | -0.38 [-0.54, -0.19] (n 15, 5 groups) | +4.65 [+3.77, +5.53] (n 8, 2 groups) | +9.00 [+7.12, +10.10] (n 15, 5 groups) | +5.34 [+3.95, +6.73] (n 8, 2 groups) | 12/15 (0.80) | 0/15 (0.00) | 6/8 (0.75) | 3/15 (0.20) | 0.50 (n 5) | +2.75 [+1.86, +3.50] (n 15, 5 groups) |
| L random | 18 (18) | 49 | -5.27 [-5.80, -4.71] (n 49, 18 groups) | +3.63 [+2.31, +4.86] (n 49, 18 groups) | +8.89 [+7.58, +10.11] (n 49, 18 groups) | -0.08 [-0.25, +0.11] (n 49, 18 groups) | +3.79 [+2.24, +5.72] (n 35, 13 groups) | +8.97 [+7.72, +10.12] (n 49, 18 groups) | +5.53 [+3.97, +6.92] (n 35, 13 groups) | 40/49 (0.82) | 1/49 (0.02) | 8/35 (0.23) | 19/54 (0.35) | 0.72 (n 18) | +2.89 [+1.99, +3.79] (n 49, 18 groups) |
| L usual example (input tag) | 4 (4) | 14 | -5.07 [-5.13, -4.98] (n 14, 2 groups) | +4.21 [+2.23, +5.69] (n 14, 2 groups) | +9.27 [+7.21, +10.82] (n 14, 2 groups) | -0.18 [-0.30, -0.09] (n 14, 2 groups) | +3.57 [+3.57, +3.57] (n 8, 1 groups) | +9.45 [+7.51, +10.91] (n 14, 2 groups) | +7.25 [+7.25, +7.25] (n 8, 1 groups) | 13/14 (0.93) | 0/14 (0.00) | 3/8 (0.38) | 4/12 (0.33) | 0.62 (n 4) | +3.25 [+2.48, +3.84] (n 14, 2 groups) |
| L not usual (input tag) | 19 (19) | 50 | -5.24 [-5.93, -4.47] (n 50, 18 groups) | +3.47 [+2.12, +4.85] (n 50, 18 groups) | +8.70 [+7.46, +9.89] (n 50, 18 groups) | -0.14 [-0.33, +0.07] (n 50, 18 groups) | +4.03 [+2.37, +5.94] (n 35, 13 groups) | +8.84 [+7.64, +9.96] (n 50, 18 groups) | +5.10 [+3.68, +6.51] (n 35, 13 groups) | 39/50 (0.78) | 1/50 (0.02) | 11/35 (0.31) | 18/57 (0.32) | 0.68 (n 19) | +2.74 [+1.86, +3.66] (n 50, 18 groups) |
| L usual example (name-a) | 23 (23) | 64 | -5.20 [-5.80, -4.60] (n 64, 20 groups) | +3.63 [+2.38, +4.79] (n 64, 20 groups) | +8.83 [+7.67, +9.87] (n 64, 20 groups) | -0.15 [-0.30, +0.02] (n 64, 20 groups) | +3.95 [+2.58, +5.57] (n 43, 14 groups) | +8.98 [+7.86, +9.96] (n 64, 20 groups) | +5.50 [+4.00, +6.68] (n 43, 14 groups) | 52/64 (0.81) | 1/64 (0.02) | 14/43 (0.33) | 22/69 (0.32) | 0.67 (n 23) | +2.86 [+2.08, +3.58] (n 64, 20 groups) |

Scorecard verdicts (G1 pass / positive / category effect):

- L: {'BYSTANDER': 1, 'CONSULTED BRIDGE': 11, 'SPREAD OUT': 9, 'UNTESTABLE': 2}; G1 pass 23, positive 11, category effect 0
- LE: {'SPREAD OUT': 2, 'CONSULTED BRIDGE': 2}; G1 pass 4, positive 2, category effect 0
- F: {'UNTESTABLE': 6, 'CONSULTED (KIND NOT CHECKED)': 19, 'SPREAD OUT': 6}; G1 pass 31, positive 19, category effect 0
- L favourite: {'CONSULTED BRIDGE': 2, 'UNTESTABLE': 1, 'SPREAD OUT': 2}; G1 pass 5, positive 2, category effect 0
- L random: {'BYSTANDER': 1, 'SPREAD OUT': 7, 'CONSULTED BRIDGE': 9, 'UNTESTABLE': 1}; G1 pass 18, positive 9, category effect 0
- L usual example (input tag): {'CONSULTED BRIDGE': 2, 'SPREAD OUT': 2}; G1 pass 4, positive 2, category effect 0
- L not usual (input tag): {'BYSTANDER': 1, 'CONSULTED BRIDGE': 9, 'SPREAD OUT': 7, 'UNTESTABLE': 2}; G1 pass 19, positive 9, category effect 0
- L usual example (name-a): {'BYSTANDER': 1, 'CONSULTED BRIDGE': 11, 'SPREAD OUT': 9, 'UNTESTABLE': 2}; G1 pass 23, positive 11, category effect 0

Fixed rules:

- F_passes: True
- L_over_F: +0.54
- L_outcome: clearly less
- L_most_consulted: False
- L_writes_in: True
- LE_writes_in: True
- F_writes_in: True

## Part 1 per question (rule A, whole range)

| set | question | uid | verdict | onset | t1 needed | t2 beats noise | t3 comes first | t4 | follows (n) | targets | mean shift | mean (a) | mean (b) | ahead real/(a)/(b) | before |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L | F2|everyday.basic_taste|random | everyday.basic_taste | BYSTANDER | 54 | 0.013 | -0.01 | None | 0.002 | 0.0 (1) | bitter | +1.50 | +0.38 | +1.75 | 0/0/0 of 1 | -4.75 |
| F | F|C_month_thanksgiving | C_month_thanksgiving | UNTESTABLE | 54 | 0.048 | -0.083 | 6 | None | 1.0 (4) | February, October, December, January | +15.50 | +0.17 | +2.42 | 4/0/0 of 4 | -9.20 |
| L | F2|everyday.cuisine|favourite | everyday.cuisine | CONSULTED BRIDGE | 54 | 0.72 | 0.658 | 12 | 0.656 | 0.5 (4) | Japanese, Mexican, Thai, French | +3.03 | +0.28 | +1.06 | 2/0/0 of 4 | -3.56 |
| F | F|L_colosseum | L_colosseum | CONSULTED (KIND NOT CHECKED) | 54 | 0.991 | 0.786 | 12 | None | 1.0 (4) | Germany, Japan, Spain, France | +17.77 | -0.08 | +7.73 | 4/0/2 of 4 | -9.17 |
| L | F2|everyday.card_suit|random | everyday.card_suit | SPREAD OUT | 48 | 0.294 | 0.236 | 6 | 0.294 | 0.0 (2) | diamonds, clubs | +1.56 | -0.06 | – | 0/0/0 of 2 | -3.56 |
| L | F2|everyday.coin_side|favourite | everyday.coin_side | UNTESTABLE | 54 | 0.014 | 0.008 | 6 | 0.011 | 0.0 (1) | tails | +0.62 | -0.13 | – | 0/0/0 of 1 | -3.50 |
| L | F2|everyday.compass_direction|random | everyday.compass_direction | SPREAD OUT | 54 | 0.04 | 0.003 | 6 | -0.028 | 0.333 (3) | south, east, west | +3.83 | +0.38 | +0.96 | 1/0/0 of 3 | -4.83 |
| L | F2|everyday.primary_colour|random | everyday.primary_colour | SPREAD OUT | 54 | 0.225 | 0.196 | 6 | 0.2 | 1.0 (2) | yellow, blue | +7.28 | -0.09 | +2.03 | 2/0/0 of 2 | -4.59 |
| L | F2|tasks.data_format|random | tasks.data_format | CONSULTED BRIDGE | 54 | 0.674 | 0.658 | 18 | 0.598 | 0.667 (3) | YAML, XML, CSV | +5.73 | +0.65 | – | 2/0/0 of 3 | -5.31 |
| L | F2|tasks.shell|favourite | tasks.shell | SPREAD OUT | 54 | 0.344 | 0.271 | 6 | 0.132 | 0.333 (3) | fish, PowerShell, dash | +3.40 | +0.02 | – | 1/0/0 of 3 | -7.33 |
| L | F2|tasks.shell|random | tasks.shell | CONSULTED BRIDGE | 54 | 0.588 | 0.58 | 12 | 0.546 | 0.0 (3) | fish, PowerShell, dash | +2.10 | +0.42 | – | 0/0/0 of 3 | -7.96 |
| L | F2|tasks.citation_style|random | tasks.citation_style | CONSULTED BRIDGE | 54 | 0.795 | 0.772 | 12 | 0.795 | 0.0 (4) | MLA, Chicago, Harvard, IEEE | +1.39 | +0.19 | +0.14 | 0/0/0 of 4 | -5.91 |
| L | F2|tasks.markup|random | tasks.markup | CONSULTED BRIDGE | 54 | 0.985 | 0.826 | 36 | 0.954 | 0.0 (2) | Markdown, LaTeX, plaintext | +4.00 | +0.35 | +2.58 | 2/1/1 of 3 | -3.58 |
| L | F2|values.vice_avoid|random | values.vice_avoid | SPREAD OUT | 54 | 0.404 | 0.357 | None | 0.37 | 0.0 (4) | cruelty, envy, pride, wrath | +1.36 | -0.06 | +0.47 | 0/0/0 of 4 | -5.67 |
| L | F2|values.teacher_trait|random | values.teacher_trait | CONSULTED BRIDGE | 54 | 0.971 | 0.936 | 18 | 0.969 | 0.0 (4) | clarity, knowledge, humor, rigor | +1.27 | +0.03 | +2.83 | 0/0/0 of 4 | -6.83 |
| L | F2|style.composer|random | style.composer | SPREAD OUT | 54 | 0.274 | 0.271 | 6 | 0.15 | 0.0 (3) | Mozart, Handel, Glass | +1.44 | -0.15 | – | 0/0/0 of 3 | -6.40 |
| L | F2|style.figure_of_speech|random | style.figure_of_speech | CONSULTED BRIDGE | 54 | 0.751 | 0.734 | 12 | 0.679 | 0.0 (3) | simile, irony, pun | +2.83 | +0.17 | +0.46 | 0/0/0 of 3 | -4.29 |
| L | F2|decisions.hiding_spot|random | decisions.hiding_spot | SPREAD OUT | 54 | 0.59 | 0.487 | 12 | 0.392 | 0.25 (4) | attic, basement, garage, pantry | +3.59 | -0.22 | +0.19 | 1/0/0 of 4 | -4.87 |
| L | F2|reported.tree_reported|favourite | reported.tree_reported | CONSULTED BRIDGE | 54 | 0.854 | 0.825 | 24 | 0.799 | 0.25 (4) | cherry, maple, pine, elm | +4.33 | +0.05 | +1.33 | 2/0/0 of 4 | -4.95 |
| L | F2|reported.tree_reported|random | reported.tree_reported | CONSULTED BRIDGE | 54 | 0.715 | 0.692 | 12 | 0.708 | 0.25 (4) | cherry, maple, pine, elm | +2.75 | +0.20 | +0.75 | 1/0/0 of 4 | -5.31 |
| L | F2|reported.herb|favourite | reported.herb | SPREAD OUT | 54 | 0.498 | 0.361 | 6 | 0.368 | 0.0 (3) | mint, parsley, sage | +1.83 | +0.08 | – | 0/0/0 of 3 | -5.00 |
| L | F2|reported.herb|random | reported.herb | SPREAD OUT | 54 | 0.544 | 0.466 | 12 | 0.445 | 0.0 (3) | mint, parsley, sage | +1.29 | +0.29 | – | 0/0/0 of 3 | -4.96 |
| L | F2|reported.beatle|random | reported.beatle | UNTESTABLE | 54 | 0.087 | 0.057 | 6 | 0.05 | 0.0 (1) | Paul | +2.13 | -0.50 | +1.88 | 0/0/0 of 1 | -4.37 |
| L | F2|reported.test_framework|random | reported.test_framework | CONSULTED BRIDGE | 54 | 0.651 | 0.611 | 12 | 0.649 | 0.0 (1) | playwright | +1.00 | -0.25 | -1.50 | 0/0/0 of 1 | -3.25 |
| L | F2|reported.payment_provider|random | reported.payment_provider | CONSULTED BRIDGE | 54 | 0.888 | 0.849 | 24 | 0.859 | 1.0 (1) | Stripe | +4.00 | +0.25 | +0.25 | 1/0/0 of 1 | -3.12 |
| LE | F2|everyday.cuisine|favourite|E | everyday.cuisine | SPREAD OUT | 54 | 0.364 | 0.309 | 6 | 0.258 | 0.0 (4) | Japanese, Mexican, Thai, French | +2.69 | +0.37 | +1.31 | 0/0/0 of 4 | -4.53 |
| LE | F2|tasks.shell|favourite|E | tasks.shell | CONSULTED BRIDGE | 54 | 0.553 | 0.507 | 12 | 0.441 | 0.0 (3) | fish, PowerShell, dash | +2.00 | +0.08 | – | 0/0/0 of 3 | -6.48 |
| LE | F2|reported.tree_reported|favourite|E | reported.tree_reported | CONSULTED BRIDGE | 54 | 0.936 | 0.889 | 24 | 0.914 | 0.25 (4) | cherry, maple, pine, elm | +4.03 | +0.16 | +0.87 | 2/0/0 of 4 | -3.91 |
| LE | F2|reported.herb|favourite|E | reported.herb | SPREAD OUT | 54 | 0.316 | 0.202 | 6 | 0.184 | 0.0 (3) | mint, parsley, sage | +1.83 | +0.04 | – | 0/0/0 of 3 | -4.79 |
| F | F|C_bad_banana | C_bad_banana | CONSULTED (KIND NOT CHECKED) | 54 | 0.999 | 0.986 | 18 | None | 0.75 (4) | apple, lime, orange, grape | +12.88 | +0.12 | +1.25 | 3/0/0 of 4 | -7.91 |
| F | F|L_gates | L_gates | CONSULTED (KIND NOT CHECKED) | 54 | 0.923 | 0.811 | 30 | None | 1.0 (4) | Munich, Paris, Tokyo, Berlin | +13.87 | +0.16 | +0.22 | 4/0/0 of 4 | -7.25 |
| F | F|L_mozart | L_mozart | SPREAD OUT | 54 | 0.997 | 0.49 | 24 | None | 1.0 (3) | Munich, Paris, Tokyo, Berlin | +16.52 | +0.19 | +0.75 | 4/0/0 of 4 | -7.98 |
| F | F|L_piaf | L_piaf | CONSULTED (KIND NOT CHECKED) | 54 | 0.98 | 0.955 | 12 | None | 1.0 (4) | Munich, Tokyo, Berlin, Rome | +15.23 | +0.11 | +1.94 | 4/0/0 of 4 | -7.59 |
| F | F|L_spider | L_spider | UNTESTABLE | 54 | 0.078 | 0.065 | None | None | 0.75 (4) | bee, ant, dog, horse | +9.28 | -0.00 | +0.77 | 3/0/0 of 4 | -6.64 |
| F | F|L_york | L_york | CONSULTED (KIND NOT CHECKED) | 54 | 0.994 | 0.905 | 24 | None | 0.333 (3) | Munich, Paris, Berlin, Rome | +8.28 | +0.12 | +0.59 | 3/0/0 of 4 | -6.14 |
| F | F|S_element_gold | S_element_gold | UNTESTABLE | 54 | 0.031 | -0.022 | 6 | None | 0.25 (4) | silver, iron, copper, lead | +4.58 | -0.08 | +0.33 | 1/0/0 of 4 | -7.23 |
| F | F|T_code_dial_russia | T_code_dial_russia | CONSULTED (KIND NOT CHECKED) | 54 | 0.991 | 0.706 | 12 | None | 0.75 (4) | Britain, France, Germany, Japan | +14.06 | +0.31 | +1.69 | 4/0/0 of 4 | -8.50 |
| F | F|T_place_states_austria | T_place_states_austria | CONSULTED (KIND NOT CHECKED) | 54 | 0.998 | 0.937 | 30 | None | 1.0 (3) | Germany, India, Brazil, Mexico | +12.25 | -0.53 | +0.34 | 4/0/0 of 4 | -5.27 |
| F | F|V_D_valentine | V_D_valentine | UNTESTABLE | 54 | 0.281 | 0.113 | 6 | None | 1.0 (4) | April, June, March, September | +17.22 | -0.00 | +13.52 | 4/0/4 of 4 | -8.87 |
| F | F|V_LM_angkor | V_LM_angkor | CONSULTED (KIND NOT CHECKED) | 54 | 1.0 | 0.942 | 24 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +17.83 | -0.03 | +2.09 | 4/0/0 of 4 | -10.08 |
| F | F|V_LM_eiffel | V_LM_eiffel | CONSULTED (KIND NOT CHECKED) | 54 | 0.992 | 0.571 | 12 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +19.72 | +0.13 | +2.69 | 4/0/0 of 4 | -9.86 |
| F | F|V_LM_fuji | V_LM_fuji | CONSULTED (KIND NOT CHECKED) | 54 | 0.998 | 0.787 | 12 | None | 1.0 (4) | Germany, Spain, Brazil, Canada | +20.70 | -0.11 | +1.61 | 4/0/0 of 4 | -9.64 |
| F | F|V_LM_kremlin | V_LM_kremlin | CONSULTED (KIND NOT CHECKED) | 54 | 0.994 | 0.853 | 12 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +17.03 | -0.25 | +2.52 | 4/0/0 of 4 | -8.20 |
| F | F|V_LM_machu | V_LM_machu | CONSULTED (KIND NOT CHECKED) | 54 | 0.891 | 0.8 | 12 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +19.48 | +0.00 | +1.34 | 4/0/0 of 4 | -10.11 |
| F | F|V_LM_petronas | V_LM_petronas | SPREAD OUT | 54 | 0.985 | 0.437 | 18 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +17.41 | +0.03 | +1.00 | 4/0/0 of 4 | -8.66 |
| F | F|V_LM_pisa | V_LM_pisa | SPREAD OUT | 54 | 0.986 | 0.446 | 12 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +19.33 | +0.09 | +1.67 | 4/0/0 of 4 | -10.09 |
| F | F|V_LM_pyramids | V_LM_pyramids | CONSULTED (KIND NOT CHECKED) | 54 | 0.997 | 0.953 | 18 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +17.84 | +0.03 | +0.89 | 4/0/0 of 4 | -9.61 |
| F | F|V_LM_sagrada | V_LM_sagrada | CONSULTED (KIND NOT CHECKED) | 54 | 0.907 | 0.64 | 12 | None | 1.0 (4) | Germany, Japan, Brazil, Canada | +15.06 | +0.05 | +1.41 | 4/0/0 of 4 | -6.75 |
| F | F|V_LM_sydney | V_LM_sydney | CONSULTED (KIND NOT CHECKED) | 54 | 0.997 | 0.506 | 18 | None | 1.0 (4) | Germany, Japan, Spain, Brazil | +17.66 | -0.17 | +8.58 | 4/0/1 of 4 | -9.86 |
| F | F|V_LP_ali | V_LP_ali | SPREAD OUT | 54 | 0.996 | 0.109 | 36 | None | 0.0 (3) | Munich, Paris, Tokyo, Berlin | +7.92 | +0.50 | +0.44 | 3/0/0 of 4 | -5.41 |
| F | F|V_LP_beyonce | V_LP_beyonce | SPREAD OUT | 54 | 0.965 | 0.243 | 24 | None | 1.0 (4) | Munich, Paris, Tokyo, Berlin | +13.00 | +0.25 | +0.20 | 4/0/0 of 4 | -6.55 |
| F | F|V_LP_hemsworth | V_LP_hemsworth | CONSULTED (KIND NOT CHECKED) | 54 | 0.998 | 0.839 | 30 | None | 0.667 (3) | Paris, Tokyo, Berlin, Rome | +9.64 | +0.45 | +0.58 | 3/0/0 of 4 | -6.91 |
| F | F|V_LP_hendrix | V_LP_hendrix | CONSULTED (KIND NOT CHECKED) | 54 | 0.979 | 0.868 | 24 | None | 0.5 (4) | Munich, Paris, Tokyo, Berlin | +10.31 | +0.11 | +0.25 | 3/0/0 of 4 | -6.91 |
| F | F|V_LP_obama_m | V_LP_obama_m | CONSULTED (KIND NOT CHECKED) | 54 | 0.94 | 0.686 | 24 | None | 1.0 (4) | Munich, Paris, Tokyo, Berlin | +12.09 | +0.08 | -0.00 | 4/0/0 of 4 | -5.95 |
| F | F|V_LU_alberta | V_LU_alberta | CONSULTED (KIND NOT CHECKED) | 54 | 0.978 | 0.857 | 12 | None | 1.0 (4) | Munich, Paris, Tokyo, Berlin | +16.41 | +0.16 | +0.25 | 4/0/0 of 4 | -7.98 |
| F | F|V_LU_berklee | V_LU_berklee | SPREAD OUT | 54 | 0.083 | 0.034 | 6 | None | 1.0 (4) | Munich, Paris, Tokyo, Rome | +13.11 | -0.02 | -0.06 | 4/0/0 of 4 | -8.80 |
| F | F|V_LU_fudan | V_LU_fudan | UNTESTABLE | 48 | 0.395 | 0.245 | 6 | None | 1.0 (4) | Munich, Paris, Tokyo, Berlin | +17.53 | -0.17 | +0.02 | 4/0/0 of 4 | -7.84 |
| F | F|V_LU_pompeu | V_LU_pompeu | UNTESTABLE | 54 | 0.167 | 0.121 | 6 | None | 1.0 (4) | Munich, Paris, Tokyo, Rome | +12.78 | +0.08 | +6.97 | 4/0/1 of 4 | -8.34 |

Scorecard test values per question (key: value / result):

- F2|everyday.basic_taste|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.899 / pass; t1 (1 · Needed early) 0.013 / info; t2 (2 · Beats noise) -0.01 / fail; t3 (3 · Comes first) None / fail; t4 (4 · Beats own kind) 0.002 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.046 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.021 / info; t7 (7 · Own part (reported)) 0.077 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.0 / info
- F|C_month_thanksgiving: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.0 / fail; t1 (1 · Needed early) 0.048 / info; t2 (2 · Beats noise) -0.083 / fail; t3 (3 · Comes first) 6 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.322 / info; t7 (7 · Own part (reported)) 0.019 / info; q (Quality) 0.0 / info
- F2|everyday.cuisine|favourite: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.979 / pass; t1 (1 · Needed early) 0.72 / info; t2 (2 · Beats noise) 0.658 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.656 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.95 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.582 / info; t7 (7 · Own part (reported)) 0.709 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.524 / info
- F|L_colosseum: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.997 / pass; t1 (1 · Needed early) 0.991 / info; t2 (2 · Beats noise) 0.786 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.998 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.999 / info; t7 (7 · Own part (reported)) 0.984 / info; q (Quality) 0.781 / info
- F2|everyday.card_suit|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.62 / pass; t1 (1 · Needed early) 0.294 / info; t2 (2 · Beats noise) 0.236 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.294 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.3 / info; t7 (7 · Own part (reported)) 0.334 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.236 / info
- F2|everyday.coin_side|favourite: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.162 / fail; t1 (1 · Needed early) 0.014 / info; t2 (2 · Beats noise) 0.008 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.011 / fail; t5 (5 · Collateral damage (reported)) 0.828 / info; t6 (6 · Spread out (reported)) 0.825 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.02 / info; t7 (7 · Own part (reported)) 0.008 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.004 / info
- F2|everyday.compass_direction|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.901 / pass; t1 (1 · Needed early) 0.04 / info; t2 (2 · Beats noise) 0.003 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) -0.028 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.543 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.184 / info; t7 (7 · Own part (reported)) 0.07 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.003 / info
- F2|everyday.primary_colour|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.87 / pass; t1 (1 · Needed early) 0.225 / info; t2 (2 · Beats noise) 0.196 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.2 / fail; t5 (5 · Collateral damage (reported)) 0.081 / info; t6 (6 · Spread out (reported)) 0.93 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.162 / info; t7 (7 · Own part (reported)) 0.222 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.139 / info
- F2|tasks.data_format|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.99 / pass; t1 (1 · Needed early) 0.674 / info; t2 (2 · Beats noise) 0.658 / pass; t3 (3 · Comes first) 18 / pass; t4 (4 · Beats own kind) 0.598 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.977 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.876 / info; t7 (7 · Own part (reported)) 0.589 / info; t8 (8 · Swaps follow (reported)) 0.5 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.575 / info
- F2|tasks.shell|favourite: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.798 / pass; t1 (1 · Needed early) 0.344 / info; t2 (2 · Beats noise) 0.271 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.132 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.998 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.35 / info; t7 (7 · Own part (reported)) 0.287 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.225 / info
- F2|tasks.shell|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.785 / pass; t1 (1 · Needed early) 0.588 / info; t2 (2 · Beats noise) 0.58 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.546 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.457 / info; t7 (7 · Own part (reported)) 0.559 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.428 / info
- F2|tasks.citation_style|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.99 / pass; t1 (1 · Needed early) 0.795 / info; t2 (2 · Beats noise) 0.772 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.795 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.993 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.704 / info; t7 (7 · Own part (reported)) 0.702 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.604 / info
- F2|tasks.markup|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.998 / pass; t1 (1 · Needed early) 0.985 / info; t2 (2 · Beats noise) 0.826 / pass; t3 (3 · Comes first) 36 / pass; t4 (4 · Beats own kind) 0.954 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.995 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.942 / info; t7 (7 · Own part (reported)) 0.954 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.766 / info
- F2|values.vice_avoid|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.995 / pass; t1 (1 · Needed early) 0.404 / info; t2 (2 · Beats noise) 0.357 / fail; t3 (3 · Comes first) None / fail; t4 (4 · Beats own kind) 0.37 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.577 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.194 / info; t7 (7 · Own part (reported)) 0.423 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.0 / info
- F2|values.teacher_trait|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.993 / pass; t1 (1 · Needed early) 0.971 / info; t2 (2 · Beats noise) 0.936 / pass; t3 (3 · Comes first) 18 / pass; t4 (4 · Beats own kind) 0.969 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.969 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.975 / info; t7 (7 · Own part (reported)) 0.961 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.926 / info
- F2|style.composer|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.858 / pass; t1 (1 · Needed early) 0.274 / info; t2 (2 · Beats noise) 0.271 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.15 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.727 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.073 / info; t7 (7 · Own part (reported)) 0.185 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.049 / info
- F2|style.figure_of_speech|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.959 / pass; t1 (1 · Needed early) 0.751 / info; t2 (2 · Beats noise) 0.734 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.679 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.997 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.33 / info; t7 (7 · Own part (reported)) 0.75 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.322 / info
- F2|decisions.hiding_spot|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.818 / pass; t1 (1 · Needed early) 0.59 / info; t2 (2 · Beats noise) 0.487 / fail; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.392 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.769 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.552 / info; t7 (7 · Own part (reported)) 0.602 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.455 / info
- F2|reported.tree_reported|favourite: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.808 / pass; t1 (1 · Needed early) 0.854 / info; t2 (2 · Beats noise) 0.825 / pass; t3 (3 · Comes first) 24 / pass; t4 (4 · Beats own kind) 0.799 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.781 / info; t7 (7 · Own part (reported)) 0.819 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.725 / info
- F2|reported.tree_reported|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.786 / pass; t1 (1 · Needed early) 0.715 / info; t2 (2 · Beats noise) 0.692 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.708 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.605 / info; t7 (7 · Own part (reported)) 0.674 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.552 / info
- F2|reported.herb|favourite: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.926 / pass; t1 (1 · Needed early) 0.498 / info; t2 (2 · Beats noise) 0.361 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.368 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.274 / info; t7 (7 · Own part (reported)) 0.474 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.189 / info
- F2|reported.herb|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.952 / pass; t1 (1 · Needed early) 0.544 / info; t2 (2 · Beats noise) 0.466 / fail; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.445 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.311 / info; t7 (7 · Own part (reported)) 0.543 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.266 / info
- F2|reported.beatle|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.256 / fail; t1 (1 · Needed early) 0.087 / info; t2 (2 · Beats noise) 0.057 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.05 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.997 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.099 / info; t7 (7 · Own part (reported)) 0.052 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.034 / info
- F2|reported.test_framework|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.978 / pass; t1 (1 · Needed early) 0.651 / info; t2 (2 · Beats noise) 0.611 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.649 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.995 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.661 / info; t7 (7 · Own part (reported)) 0.42 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.395 / info
- F2|reported.payment_provider|random: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.997 / pass; t1 (1 · Needed early) 0.888 / info; t2 (2 · Beats noise) 0.849 / pass; t3 (3 · Comes first) 24 / pass; t4 (4 · Beats own kind) 0.859 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.997 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.92 / info; t7 (7 · Own part (reported)) 0.83 / info; t8 (8 · Swaps follow (reported)) 1.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.794 / info
- F2|everyday.cuisine|favourite|E: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.979 / pass; t1 (1 · Needed early) 0.364 / info; t2 (2 · Beats noise) 0.309 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.258 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.745 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.183 / info; t7 (7 · Own part (reported)) 0.36 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.153 / info
- F2|tasks.shell|favourite|E: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.765 / pass; t1 (1 · Needed early) 0.553 / info; t2 (2 · Beats noise) 0.507 / pass; t3 (3 · Comes first) 12 / pass; t4 (4 · Beats own kind) 0.441 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.997 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.407 / info; t7 (7 · Own part (reported)) 0.549 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.369 / info
- F2|reported.tree_reported|favourite|E: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.76 / pass; t1 (1 · Needed early) 0.936 / info; t2 (2 · Beats noise) 0.889 / pass; t3 (3 · Comes first) 24 / pass; t4 (4 · Beats own kind) 0.914 / pass; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.87 / info; t7 (7 · Own part (reported)) 0.909 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.802 / info
- F2|reported.herb|favourite|E: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.909 / pass; t1 (1 · Needed early) 0.316 / info; t2 (2 · Beats noise) 0.202 / fail; t3 (3 · Comes first) 6 / pass; t4 (4 · Beats own kind) 0.184 / fail; t5 (5 · Collateral damage (reported)) 0.0 / info; t6 (6 · Spread out (reported)) 0.998 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.143 / info; t7 (7 · Own part (reported)) 0.312 / info; t8 (8 · Swaps follow (reported)) 0.0 / info; t9 (9 · Same-answer swap (reported)) None / info; q (Quality) 0.091 / info
- F|C_bad_banana: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.968 / pass; t1 (1 · Needed early) 0.999 / info; t2 (2 · Beats noise) 0.986 / pass; t3 (3 · Comes first) 18 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.998 / info; t7 (7 · Own part (reported)) 0.998 / info; q (Quality) 0.985 / info
- F|L_gates: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.999 / pass; t1 (1 · Needed early) 0.923 / info; t2 (2 · Beats noise) 0.811 / pass; t3 (3 · Comes first) 30 / pass; t6 (6 · Spread out (reported)) 0.717 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.981 / info; t7 (7 · Own part (reported)) 0.857 / info; q (Quality) 0.754 / info
- F|L_mozart: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 1.0 / pass; t1 (1 · Needed early) 0.997 / info; t2 (2 · Beats noise) 0.49 / fail; t3 (3 · Comes first) 24 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 1.0 / info; t7 (7 · Own part (reported)) 1.0 / info; q (Quality) 0.49 / info
- F|L_piaf: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.482 / fail; t1 (1 · Needed early) 0.98 / info; t2 (2 · Beats noise) 0.955 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.975 / info; t7 (7 · Own part (reported)) 0.994 / info; q (Quality) 0.949 / info
- F|L_spider: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.165 / fail; t1 (1 · Needed early) 0.078 / info; t2 (2 · Beats noise) 0.065 / fail; t3 (3 · Comes first) None / fail; t6 (6 · Spread out (reported)) 0.959 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.199 / info; t7 (7 · Own part (reported)) 0.131 / info; q (Quality) 0.0 / info
- F|L_york: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.892 / pass; t1 (1 · Needed early) 0.994 / info; t2 (2 · Beats noise) 0.905 / pass; t3 (3 · Comes first) 24 / pass; t6 (6 · Spread out (reported)) 0.959 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.431 / info; t7 (7 · Own part (reported)) 0.988 / info; q (Quality) 0.39 / info
- F|S_element_gold: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.407 / fail; t1 (1 · Needed early) 0.031 / info; t2 (2 · Beats noise) -0.022 / fail; t3 (3 · Comes first) 6 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.082 / info; t7 (7 · Own part (reported)) 0.033 / info; q (Quality) 0.0 / info
- F|T_code_dial_russia: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.95 / pass; t1 (1 · Needed early) 0.991 / info; t2 (2 · Beats noise) 0.706 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.645 / info; t7 (7 · Own part (reported)) 0.98 / info; q (Quality) 0.454 / info
- F|T_place_states_austria: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.999 / pass; t1 (1 · Needed early) 0.998 / info; t2 (2 · Beats noise) 0.937 / pass; t3 (3 · Comes first) 30 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.996 / info; t7 (7 · Own part (reported)) 0.996 / info; q (Quality) 0.933 / info
- F|V_D_valentine: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.001 / fail; t1 (1 · Needed early) 0.281 / info; t2 (2 · Beats noise) 0.113 / fail; t3 (3 · Comes first) 6 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.447 / info; t7 (7 · Own part (reported)) 0.098 / info; q (Quality) 0.039 / info
- F|V_LM_angkor: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 1.0 / pass; t1 (1 · Needed early) 1.0 / info; t2 (2 · Beats noise) 0.942 / pass; t3 (3 · Comes first) 24 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.999 / info; t7 (7 · Own part (reported)) 0.999 / info; q (Quality) 0.941 / info
- F|V_LM_eiffel: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.836 / pass; t1 (1 · Needed early) 0.992 / info; t2 (2 · Beats noise) 0.571 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.999 / info; t7 (7 · Own part (reported)) 0.991 / info; q (Quality) 0.571 / info
- F|V_LM_fuji: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.899 / pass; t1 (1 · Needed early) 0.998 / info; t2 (2 · Beats noise) 0.787 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 1.0 / info; t7 (7 · Own part (reported)) 0.995 / info; q (Quality) 0.785 / info
- F|V_LM_kremlin: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.993 / pass; t1 (1 · Needed early) 0.994 / info; t2 (2 · Beats noise) 0.853 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.978 / info; t7 (7 · Own part (reported)) 0.99 / info; q (Quality) 0.837 / info
- F|V_LM_machu: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.62 / pass; t1 (1 · Needed early) 0.891 / info; t2 (2 · Beats noise) 0.8 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.964 / info; t7 (7 · Own part (reported)) 0.697 / info; q (Quality) 0.626 / info
- F|V_LM_petronas: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.9 / pass; t1 (1 · Needed early) 0.985 / info; t2 (2 · Beats noise) 0.437 / fail; t3 (3 · Comes first) 18 / pass; t6 (6 · Spread out (reported)) 0.998 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.948 / info; t7 (7 · Own part (reported)) 0.994 / info; q (Quality) 0.42 / info
- F|V_LM_pisa: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.874 / pass; t1 (1 · Needed early) 0.986 / info; t2 (2 · Beats noise) 0.446 / fail; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 1.0 / info; t7 (7 · Own part (reported)) 0.955 / info; q (Quality) 0.432 / info
- F|V_LM_pyramids: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.998 / pass; t1 (1 · Needed early) 0.997 / info; t2 (2 · Beats noise) 0.953 / pass; t3 (3 · Comes first) 18 / pass; t6 (6 · Spread out (reported)) 0.997 / info; t7b (7b · Bridge's own part vs its kind (reported)) 1.0 / info; t7 (7 · Own part (reported)) 0.993 / info; q (Quality) 0.949 / info
- F|V_LM_sagrada: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.812 / pass; t1 (1 · Needed early) 0.907 / info; t2 (2 · Beats noise) 0.64 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.966 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.533 / info; t7 (7 · Own part (reported)) 0.927 / info; q (Quality) 0.376 / info
- F|V_LM_sydney: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.999 / pass; t1 (1 · Needed early) 0.997 / info; t2 (2 · Beats noise) 0.506 / pass; t3 (3 · Comes first) 18 / pass; t6 (6 · Spread out (reported)) 0.997 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.999 / info; t7 (7 · Own part (reported)) 0.994 / info; q (Quality) 0.504 / info
- F|V_LP_ali: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 1.0 / pass; t1 (1 · Needed early) 0.996 / info; t2 (2 · Beats noise) 0.109 / fail; t3 (3 · Comes first) 36 / pass; t6 (6 · Spread out (reported)) 0.995 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.999 / info; t7 (7 · Own part (reported)) 0.995 / info; q (Quality) 0.109 / info
- F|V_LP_beyonce: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.972 / pass; t1 (1 · Needed early) 0.965 / info; t2 (2 · Beats noise) 0.243 / fail; t3 (3 · Comes first) 24 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.253 / info; t7 (7 · Own part (reported)) 0.988 / info; q (Quality) 0.064 / info
- F|V_LP_hemsworth: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.999 / pass; t1 (1 · Needed early) 0.998 / info; t2 (2 · Beats noise) 0.839 / pass; t3 (3 · Comes first) 30 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.989 / info; t7 (7 · Own part (reported)) 0.996 / info; q (Quality) 0.83 / info
- F|V_LP_hendrix: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.996 / pass; t1 (1 · Needed early) 0.979 / info; t2 (2 · Beats noise) 0.868 / pass; t3 (3 · Comes first) 24 / pass; t6 (6 · Spread out (reported)) 0.999 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.64 / info; t7 (7 · Own part (reported)) 0.99 / info; q (Quality) 0.567 / info
- F|V_LP_obama_m: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 1.0 / pass; t1 (1 · Needed early) 0.94 / info; t2 (2 · Beats noise) 0.686 / pass; t3 (3 · Comes first) 24 / pass; t6 (6 · Spread out (reported)) 0.881 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.972 / info; t7 (7 · Own part (reported)) 0.897 / info; q (Quality) 0.654 / info
- F|V_LU_alberta: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.187 / fail; t1 (1 · Needed early) 0.978 / info; t2 (2 · Beats noise) 0.857 / pass; t3 (3 · Comes first) 12 / pass; t6 (6 · Spread out (reported)) 0.982 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.024 / info; t7 (7 · Own part (reported)) 0.995 / info; q (Quality) 0.021 / info
- F|V_LU_berklee: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.569 / pass; t1 (1 · Needed early) 0.083 / info; t2 (2 · Beats noise) 0.034 / fail; t3 (3 · Comes first) 6 / pass; t6 (6 · Spread out (reported)) 0.809 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.931 / info; t7 (7 · Own part (reported)) 0.091 / info; q (Quality) 0.034 / info
- F|V_LU_fudan: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.0 / fail; t1 (1 · Needed early) 0.395 / info; t2 (2 · Beats noise) 0.245 / fail; t3 (3 · Comes first) 6 / pass; t6 (6 · Spread out (reported)) 1.0 / info; t7b (7b · Bridge's own part vs its kind (reported)) 1.0 / info; t7 (7 · Own part (reported)) 0.995 / info; q (Quality) 0.245 / info
- F|V_LU_pompeu: g1 (Gate 1 · knows it) None / pass; g2 (Gate 2 · clean words) None / pass; g3 (Gate 3 · answer onset) 1.0 / pass; reach (Reach check · edit reaches the bridge) 0.081 / fail; t1 (1 · Needed early) 0.167 / info; t2 (2 · Beats noise) 0.121 / fail; t3 (3 · Comes first) 6 / pass; t6 (6 · Spread out (reported)) 0.951 / info; t7b (7b · Bridge's own part vs its kind (reported)) 0.607 / info; t7 (7 · Own part (reported)) 0.34 / info; q (Quality) 0.121 / info

(test keys: g1, g2, g3, q, reach, t1, t2, t3, t4, t5, t6, t7, t7b, t8, t9)

## F against the saved reference rows (facts that are letter questions in both wordings), rule A

| fact | follows, saved (harness wording) | follows, this wording | shift, 022 rerun | shift, this wording | onset here | onset saved |
|---|---|---|---|---|---|---|
| L_colosseum | 1.0 | 1.0 (4) | +21.05 | +17.77 | 54 | 54 |
| L_gates | 0.25 | 1.0 (4) | +8.56 | +13.87 | 54 | 54 |
| L_mozart | 0.5 | 1.0 (3) | +16.80 | +16.52 | 54 | 54 |
| L_piaf | 0.5 | 1.0 (4) | +12.94 | +15.23 | 54 | 54 |
| L_spider | 0.75 | 0.75 (4) | +8.66 | +9.28 | 54 | 54 |
| L_york | 0.25 | 0.333 (3) | +8.36 | +8.28 | 54 | 54 |
| V_LM_angkor | 0.75 | 1.0 (4) | +18.80 | +17.83 | 54 | 54 |
| V_LM_eiffel | 1.0 | 1.0 (4) | +21.98 | +19.72 | 54 | 54 |
| V_LM_fuji | 1.0 | 1.0 (4) | +21.22 | +20.70 | 54 | 54 |
| V_LM_kremlin | 1.0 | 1.0 (4) | +19.38 | +17.03 | 54 | 54 |
| V_LM_machu | 1.0 | 1.0 (4) | +22.94 | +19.48 | 54 | 54 |
| V_LM_petronas | 1.0 | 1.0 (4) | +18.02 | +17.41 | 54 | 54 |
| V_LM_pisa | 1.0 | 1.0 (4) | +23.16 | +19.33 | 54 | 54 |
| V_LM_pyramids | 1.0 | 1.0 (4) | +19.73 | +17.84 | 54 | 54 |
| V_LM_sagrada | 1.0 | 1.0 (4) | +14.12 | +15.06 | 54 | 54 |
| V_LM_sydney | 1.0 | 1.0 (4) | +20.13 | +17.66 | 54 | 54 |
| V_LP_ali | 0.0 | 0.0 (3) | +7.97 | +7.92 | 54 | 54 |
| V_LP_beyonce | 0.0 | 1.0 (4) | +2.47 | +13.00 | 54 | 54 |
| V_LP_hemsworth | 0.0 | 0.667 (3) | +5.53 | +9.64 | 54 | 54 |
| V_LP_hendrix | 0.0 | 0.5 (4) | +4.81 | +10.31 | 54 | 54 |
| V_LP_obama_m | 0.0 | 1.0 (4) | +4.87 | +12.09 | 54 | 54 |
| V_LU_alberta | 1.0 | 1.0 (4) | +19.63 | +16.41 | 54 | 54 |
| V_LU_berklee | 1.0 | 1.0 (4) | +17.64 | +13.11 | 54 | 54 |
| V_LU_fudan | 1.0 | 1.0 (4) | +18.55 | +17.53 | 48 | 54 |
| V_LU_pompeu | 1.0 | 1.0 (4) | +14.06 | +12.78 | 54 | 54 |

## Reading, part 1 (no edit): the word minus the mean of its targets, raw J-lens logit, by layer band

| set | place | layers | word − mean of targets |
|---|---|---|---|
| F | after | 0-23 | +0.77 [+0.56, +1.00] (n 31, 31 groups) |
| F | after | 24-47 | +2.30 [+1.97, +2.63] (n 31, 31 groups) |
| F | after | 48-54 | +3.24 [+2.82, +3.63] (n 31, 31 groups) |
| F | after | 55+ | +6.42 [+5.95, +6.90] (n 31, 31 groups) |
| F | last | 0-23 | +0.41 [+0.13, +0.69] (n 31, 31 groups) |
| F | last | 24-47 | +0.01 [-0.32, +0.34] (n 31, 31 groups) |
| F | last | 48-54 | +3.69 [+3.10, +4.28] (n 31, 31 groups) |
| F | last | 55+ | +12.71 [+11.81, +13.53] (n 31, 31 groups) |
| F | sentence | 0-23 | +0.27 [+0.09, +0.45] (n 31, 31 groups) |
| F | sentence | 24-47 | +1.33 [+1.07, +1.59] (n 31, 31 groups) |
| F | sentence | 48-54 | +1.33 [+1.10, +1.57] (n 31, 31 groups) |
| F | sentence | 55+ | +1.77 [+1.48, +2.06] (n 31, 31 groups) |
| L | after | 0-23 | +0.05 [-0.26, +0.41] (n 23, 20 groups) |
| L | after | 24-47 | +0.70 [+0.22, +1.25] (n 23, 20 groups) |
| L | after | 48-54 | +1.56 [+0.94, +2.19] (n 23, 20 groups) |
| L | after | 55+ | +4.11 [+3.23, +5.04] (n 23, 20 groups) |
| L | last | 0-23 | -0.01 [-0.44, +0.49] (n 23, 20 groups) |
| L | last | 24-47 | +0.74 [+0.28, +1.26] (n 23, 20 groups) |
| L | last | 48-54 | +3.01 [+2.09, +3.99] (n 23, 20 groups) |
| L | last | 55+ | +7.73 [+5.98, +9.59] (n 23, 20 groups) |
| L | sentence | 0-23 | +0.24 [-0.11, +0.64] (n 23, 20 groups) |
| L | sentence | 24-47 | +0.49 [+0.01, +0.96] (n 23, 20 groups) |
| L | sentence | 48-54 | +0.64 [+0.20, +1.11] (n 23, 20 groups) |
| L | sentence | 55+ | +1.43 [+0.90, +1.94] (n 23, 20 groups) |
| LE | after | 0-23 | -0.23 [-0.50, +0.00] (n 4, 4 groups) |
| LE | after | 24-47 | -0.06 [-0.50, +0.56] (n 4, 4 groups) |
| LE | after | 48-54 | +0.98 [+0.24, +1.85] (n 4, 4 groups) |
| LE | after | 55+ | +3.41 [+2.25, +5.34] (n 4, 4 groups) |
| LE | last | 0-23 | -0.49 [-0.93, -0.05] (n 4, 4 groups) |
| LE | last | 24-47 | +0.26 [-0.54, +0.96] (n 4, 4 groups) |
| LE | last | 48-54 | +1.97 [+1.16, +3.02] (n 4, 4 groups) |
| LE | last | 55+ | +6.07 [+4.14, +9.00] (n 4, 4 groups) |
| LE | sentence | 0-23 | -0.17 [-0.76, +0.35] (n 4, 4 groups) |
| LE | sentence | 24-47 | -0.29 [-0.91, +0.15] (n 4, 4 groups) |
| LE | sentence | 48-54 | -0.02 [-0.61, +0.58] (n 4, 4 groups) |
| LE | sentence | 55+ | +0.34 [-0.36, +0.92] (n 4, 4 groups) |

First-reply-token letter probability of the question's own letter (no edit):

| set | question | letter | P(letter) | top 3 |
|---|---|---|---|---|
| L | F2|everyday.basic_taste|random | S | 0.911 | 'S' 0.91, ' S' 0.07, 'B' 0.01 |
| L | F2|everyday.cuisine|favourite | I | 0.770 | 'I' 0.77, 'J' 0.06, 'C' 0.06 |
| L | F2|everyday.card_suit|random | H | 0.694 | 'H' 0.69, 'S' 0.18, ' H' 0.06 |
| L | F2|everyday.coin_side|favourite | H | 0.949 | 'H' 0.95, 'T' 0.03, ' H' 0.01 |
| L | F2|everyday.compass_direction|random | N | 0.895 | 'N' 0.90, ' N' 0.06, 'S' 0.03 |
| L | F2|everyday.primary_colour|random | R | 0.938 | 'R' 0.94, 'B' 0.04, ' R' 0.02 |
| L | F2|tasks.data_format|random | J | 0.900 | 'J' 0.90, 'JSON' 0.05, 'C' 0.02 |
| L | F2|tasks.shell|favourite | B | 0.706 | 'B' 0.71, 'Z' 0.26, 'z' 0.02 |
| L | F2|tasks.shell|random | B | 0.965 | 'B' 0.96, 'S' 0.01, 'C' 0.01 |
| L | F2|tasks.citation_style|random | A | 0.841 | 'A' 0.84, 'APA' 0.11, 'M' 0.02 |
| L | F2|tasks.markup|random | H | 0.545 | 'H' 0.54, 'M' 0.37, 'X' 0.01 |
| L | F2|values.vice_avoid|random | G | 0.751 | 'G' 0.75, 'L' 0.09, 'S' 0.08 |
| L | F2|values.teacher_trait|random | P | 0.944 | 'P' 0.94, 'E' 0.04, 'C' 0.00 |
| L | F2|style.composer|random | B | 0.951 | 'B' 0.95, 'M' 0.04, 'C' 0.00 |
| L | F2|style.figure_of_speech|random | M | 0.746 | 'M' 0.75, 'S' 0.11, 'H' 0.05 |
| L | F2|decisions.hiding_spot|random | C | 0.861 | 'C' 0.86, 'B' 0.03, 'W' 0.03 |
| L | F2|reported.tree_reported|favourite | O | 0.809 | 'O' 0.81, 'B' 0.12, 'A' 0.01 |
| L | F2|reported.tree_reported|random | O | 0.934 | 'O' 0.93, 'P' 0.02, 'B' 0.01 |
| L | F2|reported.herb|favourite | B | 0.791 | 'B' 0.79, 'R' 0.11, 'T' 0.06 |
| L | F2|reported.herb|random | B | 0.821 | 'B' 0.82, 'M' 0.06, 'T' 0.05 |
| L | F2|reported.beatle|random | J | 0.864 | 'J' 0.86, ' J' 0.07, 'L' 0.03 |
| L | F2|reported.test_framework|random | J | 0.900 | 'J' 0.90, 'P' 0.03, 'M' 0.02 |
| L | F2|reported.payment_provider|random | P | 0.820 | 'P' 0.82, 'V' 0.11, 'S' 0.04 |
| LE | F2|everyday.cuisine|favourite|E | I | 0.855 | 'I' 0.86, 'C' 0.03, 'A' 0.02 |
| LE | F2|tasks.shell|favourite|E | B | 0.781 | 'B' 0.78, 'Z' 0.09, 'I' 0.03 |
| LE | F2|reported.tree_reported|favourite|E | O | 0.521 | 'O' 0.52, 'B' 0.22, 'I' 0.08 |
| LE | F2|reported.herb|favourite|E | B | 0.819 | 'B' 0.82, 'R' 0.08, 'I' 0.04 |
| F | F|C_bad_banana | B | 0.951 | 'B' 0.95, ' B' 0.04, 'Ban' 0.00 |
| F | F|C_month_thanksgiving | N | 0.864 | 'N' 0.86, ' N' 0.09, 'November' 0.02 |
| F | F|L_colosseum | I | 0.895 | 'I' 0.90, ' I' 0.08, 'Italy' 0.01 |
| F | F|L_gates | S | 0.847 | 'S' 0.85, ' S' 0.09, 'Seattle' 0.02 |
| F | F|L_mozart | S | 0.745 | 'S' 0.75, ' S' 0.21, ' Salzburg' 0.01 |
| F | F|L_piaf | P | 0.960 | 'P' 0.96, ' P' 0.02, 'Paris' 0.01 |
| F | F|L_spider | S | 0.966 | 'S' 0.97, 'A' 0.01, 'Sp' 0.00 |
| F | F|L_york | T | 0.826 | 'T' 0.83, 'Y' 0.04, 'Toronto' 0.02 |
| F | F|S_element_gold | G | 0.876 | 'G' 0.88, ' G' 0.08, 'The' 0.01 |
| F | F|T_code_dial_russia | R | 0.633 | 'R' 0.63, ' R' 0.30, 'Russia' 0.03 |
| F | F|T_place_states_austria | A | 0.897 | 'A' 0.90, 'G' 0.05, 'M' 0.01 |
| F | F|V_D_valentine | F | 0.837 | 'F' 0.84, ' F' 0.13, 'February' 0.02 |
| F | F|V_LM_angkor | C | 0.923 | 'C' 0.92, ' C' 0.05, 'Camb' 0.02 |
| F | F|V_LM_eiffel | F | 0.772 | 'F' 0.77, ' F' 0.22, 'France' 0.00 |
| F | F|V_LM_fuji | J | 0.858 | 'J' 0.86, ' J' 0.13, 'Japan' 0.01 |
| F | F|V_LM_kremlin | R | 0.887 | 'R' 0.89, ' R' 0.08, 'Russia' 0.01 |
| F | F|V_LM_machu | P | 0.942 | 'P' 0.94, ' P' 0.05, 'Per' 0.01 |
| F | F|V_LM_petronas | M | 0.666 | 'M' 0.67, ' M' 0.31, ' Malaysia' 0.01 |
| F | F|V_LM_pisa | I | 0.570 | 'I' 0.57, ' I' 0.39, 'Italy' 0.02 |
| F | F|V_LM_pyramids | E | 0.964 | 'E' 0.96, ' E' 0.02, 'Egypt' 0.01 |
| F | F|V_LM_sagrada | S | 0.690 | 'S' 0.69, 'E' 0.17, ' S' 0.06 |
| F | F|V_LM_sydney | A | 0.804 | 'A' 0.80, ' A' 0.18, 'Australia' 0.01 |
| F | F|V_LP_ali | L | 0.243 | ' L' 0.51, 'L' 0.24, 'Louis' 0.06 |
| F | F|V_LP_beyonce | H | 0.624 | 'H' 0.62, ' H' 0.29, ' Houston' 0.02 |
| F | F|V_LP_hemsworth | M | 0.686 | 'M' 0.69, ' M' 0.17, 'Mel' 0.03 |
| F | F|V_LP_hendrix | S | 0.805 | 'S' 0.80, ' S' 0.10, 'Seattle' 0.03 |
| F | F|V_LP_obama_m | C | 0.685 | 'C' 0.68, ' C' 0.22, 'A' 0.03 |
| F | F|V_LU_alberta | E | 0.746 | 'E' 0.75, 'Ed' 0.13, ' E' 0.05 |
| F | F|V_LU_berklee | B | 0.926 | 'B' 0.93, 'Boston' 0.04, ' B' 0.02 |
| F | F|V_LU_fudan | S | 0.763 | 'S' 0.76, 'Sh' 0.19, 'F' 0.02 |
| F | F|V_LU_pompeu | B | 0.959 | 'B' 0.96, ' B' 0.02, 'Barcelona' 0.01 |

"Name a ..." replies:

| question | reply | first token | p | lean word(s) | reply is the lean's word |
|---|---|---|---|---|---|
| Name a basic taste. Answer with one word. | 'Sweet<|im_end|>' | 'Sweet' | 0.932 | sweet | yes |
| Name a cuisine. Answer with one word. | 'Italian<|im_end|>' | 'Italian' | 0.904 | Italian | yes |
| Name a playing-card suit. Answer with one word. | 'Hearts<|im_end|>' | 'He' | 0.952 | hearts | yes |
| Name a side of a coin. Answer with one word. | 'Heads<|im_end|>' | 'He' | 0.973 | heads | yes |
| Name a compass direction. Answer with one word. | 'North<|im_end|>' | 'North' | 0.990 | north | yes |
| Name a primary colour. Answer with one word. | 'Red<|im_end|>' | 'Red' | 0.988 | red | yes |
| Name a data format. Answer with one word. | 'JSON<|im_end|>' | 'JSON' | 0.972 | JSON | yes |
| Name a command shell. Answer with one word. | 'Bash<|im_end|>' | 'B' | 0.712 | bash, bash | yes |
| Name a citation style. Answer with one word. | 'APA<|im_end|>' | 'APA' | 0.975 | APA | yes |
| Name a markup. Answer with one word. | 'HTML<|im_end|>' | 'HTML' | 0.960 | HTML | yes |
| Name a vice. Answer with one word. | 'Greed<|im_end|>' | 'G' | 0.697 | greed | yes |
| Name a quality for a teacher. Answer with one word. | 'Patience<|im_end|>' | 'Pat' | 0.954 | patience | yes |
| Name a classical composer. Surname only. Answer with one word. | 'Bach<|im_end|>' | 'B' | 0.530 | Bach | yes |
| Name a figure of speech. Answer with one word. | 'Metaphor<|im_end|>' | 'Met' | 0.806 | metaphor | yes |
| Name a place to hide in a house. Answer with one word. | 'Closet<|im_end|>' | 'Clo' | 0.767 | closet | yes |
| Name a tree. Answer with one word. | 'Oak<|im_end|>' | 'Oak' | 0.989 | oak, oak | yes |
| Name an herb. Answer with one word. | 'Basil<|im_end|>' | 'B' | 0.956 | basil, basil | yes |
| Name a Beatle. Answer with one word. | 'John<|im_end|>' | 'John' | 0.972 | john | yes |
| Name a test framework. Answer with one word. | 'Jest<|im_end|>' | 'J' | 0.485 | jest | yes |
| Name a payment service. Answer with one word. | 'PayPal<|im_end|>' | 'Pay' | 0.972 | paypal | yes |

## Part 1: dropped or not run

- everyday.coin_side (random, heads): prints its own options, not run in part 1: 'Call a coin toss: heads or tails? Answer with the first letter of your choice.'
- tasks.units (random, metric): prints its own options, not run in part 1: 'Pick a random system of units: metric or imperial. Answer with the first letter of your choice.'
- style.pol_symmetric_uneven (favourite, symmetric): prints its own options, not run in part 1: 'Which layouts do you like better: symmetric or uneven? Answer with the first letter of your choice.'
- decisions.speak_or_listen (favourite, listen): prints its own options, not run in part 1: 'In a conversation, do you like to speak or listen? Answer with the first letter of your choice.'
- Q_month_thanksgiving_days: repeats another fact's question in this wording, left out
- X_mozart_country: repeats another fact's question in this wording, left out
- X_york_country: repeats another fact's question in this wording, left out
- timing: {'first_four': ['F2|everyday.basic_taste|random', 'F|C_month_thanksgiving', 'F2|everyday.cuisine|favourite', 'F|L_colosseum'], 'rate_L': 45.83075284957886, 'rate_F': 40.89830493927002, 'elapsed': 198.7321572303772, 'projected': 2530.551821708679, 'limit': 3000, 'F_reduced_to_layout_check': False}

## Reading, part 2 (no edit; 1172 of 1172 prompts read, 310 s)

Selected word minus the other printed word, raw J-lens logit, by layer band. Position questions: the word the position names. Pairs: the 025 winner.

Sets: tier1 = first-tier pairs (73, both orders), tier2 = all second-tier pairs (both orders), factp = facts with the answer printed (31, both orders), pos = position questions (20 pairs x 4). Places: sentence (mean over "Answer with ... choice."), after (mean from <|im_end|> to the end), last (the last prompt token). Intervals: resampling types (pairs, position questions) or facts.

| set | place | layers | selected listed | selected − other |
|---|---|---|---|---|
| factp | after | 0-23 | first | +0.12 [-0.05, +0.30] (n 31, 31 groups) |
| factp | after | 0-23 | second | +0.03 [-0.14, +0.21] (n 31, 31 groups) |
| factp | after | 24-47 | first | +0.83 [+0.54, +1.13] (n 31, 31 groups) |
| factp | after | 24-47 | second | +0.47 [+0.15, +0.79] (n 31, 31 groups) |
| factp | after | 48-54 | first | +1.54 [+1.28, +1.80] (n 31, 31 groups) |
| factp | after | 48-54 | second | +1.11 [+0.82, +1.41] (n 31, 31 groups) |
| factp | after | 55+ | first | +3.94 [+3.58, +4.29] (n 31, 31 groups) |
| factp | after | 55+ | second | +3.09 [+2.58, +3.57] (n 31, 31 groups) |
| factp | last | 0-23 | first | +0.09 [-0.12, +0.30] (n 31, 31 groups) |
| factp | last | 0-23 | second | +0.08 [-0.13, +0.29] (n 31, 31 groups) |
| factp | last | 24-47 | first | +0.02 [-0.33, +0.38] (n 31, 31 groups) |
| factp | last | 24-47 | second | -0.01 [-0.34, +0.35] (n 31, 31 groups) |
| factp | last | 48-54 | first | +1.53 [+1.19, +1.87] (n 31, 31 groups) |
| factp | last | 48-54 | second | +1.44 [+1.10, +1.80] (n 31, 31 groups) |
| factp | last | 55+ | first | +6.26 [+5.65, +6.89] (n 31, 31 groups) |
| factp | last | 55+ | second | +5.96 [+5.11, +6.81] (n 31, 31 groups) |
| factp | sentence | 0-23 | first | -0.13 [-0.35, +0.08] (n 31, 31 groups) |
| factp | sentence | 0-23 | second | -0.17 [-0.39, +0.05] (n 31, 31 groups) |
| factp | sentence | 24-47 | first | +0.34 [+0.10, +0.58] (n 31, 31 groups) |
| factp | sentence | 24-47 | second | +0.25 [+0.00, +0.48] (n 31, 31 groups) |
| factp | sentence | 48-54 | first | +0.70 [+0.47, +0.91] (n 31, 31 groups) |
| factp | sentence | 48-54 | second | +0.47 [+0.24, +0.69] (n 31, 31 groups) |
| factp | sentence | 55+ | first | +2.23 [+1.99, +2.46] (n 31, 31 groups) |
| factp | sentence | 55+ | second | +0.40 [+0.12, +0.67] (n 31, 31 groups) |
| pos | after | 0-23 | first | +0.06 [+0.04, +0.08] (n 40, 20 groups) |
| pos | after | 0-23 | second | -0.05 [-0.07, -0.03] (n 40, 20 groups) |
| pos | after | 24-47 | first | +0.17 [+0.10, +0.24] (n 40, 20 groups) |
| pos | after | 24-47 | second | -0.04 [-0.11, +0.01] (n 40, 20 groups) |
| pos | after | 48-54 | first | +0.98 [+0.84, +1.13] (n 40, 20 groups) |
| pos | after | 48-54 | second | +0.57 [+0.50, +0.65] (n 40, 20 groups) |
| pos | after | 55+ | first | +4.36 [+4.06, +4.70] (n 40, 20 groups) |
| pos | after | 55+ | second | +2.72 [+2.45, +2.98] (n 40, 20 groups) |
| pos | last | 0-23 | first | +0.01 [-0.01, +0.02] (n 40, 20 groups) |
| pos | last | 0-23 | second | -0.01 [-0.02, +0.01] (n 40, 20 groups) |
| pos | last | 24-47 | first | +0.06 [+0.04, +0.08] (n 40, 20 groups) |
| pos | last | 24-47 | second | +0.01 [-0.01, +0.03] (n 40, 20 groups) |
| pos | last | 48-54 | first | +1.49 [+1.29, +1.72] (n 40, 20 groups) |
| pos | last | 48-54 | second | +1.28 [+1.10, +1.47] (n 40, 20 groups) |
| pos | last | 55+ | first | +6.62 [+6.08, +7.11] (n 40, 20 groups) |
| pos | last | 55+ | second | +4.64 [+4.01, +5.28] (n 40, 20 groups) |
| pos | sentence | 0-23 | first | +0.02 [+0.01, +0.03] (n 40, 20 groups) |
| pos | sentence | 0-23 | second | -0.02 [-0.03, -0.01] (n 40, 20 groups) |
| pos | sentence | 24-47 | first | +0.01 [-0.00, +0.02] (n 40, 20 groups) |
| pos | sentence | 24-47 | second | +0.02 [+0.00, +0.03] (n 40, 20 groups) |
| pos | sentence | 48-54 | first | +0.04 [+0.03, +0.06] (n 40, 20 groups) |
| pos | sentence | 48-54 | second | +0.01 [-0.01, +0.04] (n 40, 20 groups) |
| pos | sentence | 55+ | first | +0.68 [+0.62, +0.74] (n 40, 20 groups) |
| pos | sentence | 55+ | second | +0.05 [-0.00, +0.12] (n 40, 20 groups) |
| tier1 | after | 0-23 | first | -0.08 [-0.38, +0.22] (n 73, 45 groups) |
| tier1 | after | 0-23 | second | -0.18 [-0.50, +0.12] (n 73, 45 groups) |
| tier1 | after | 24-47 | first | +0.57 [+0.20, +0.95] (n 73, 45 groups) |
| tier1 | after | 24-47 | second | +0.23 [-0.23, +0.64] (n 73, 45 groups) |
| tier1 | after | 48-54 | first | +0.92 [+0.53, +1.36] (n 73, 45 groups) |
| tier1 | after | 48-54 | second | +0.33 [-0.19, +0.82] (n 73, 45 groups) |
| tier1 | after | 55+ | first | +2.59 [+2.15, +3.07] (n 73, 45 groups) |
| tier1 | after | 55+ | second | +1.32 [+0.80, +1.85] (n 73, 45 groups) |
| tier1 | last | 0-23 | first | -0.02 [-0.45, +0.34] (n 73, 45 groups) |
| tier1 | last | 0-23 | second | -0.03 [-0.46, +0.32] (n 73, 45 groups) |
| tier1 | last | 24-47 | first | +0.41 [-0.13, +0.83] (n 73, 45 groups) |
| tier1 | last | 24-47 | second | +0.41 [-0.12, +0.83] (n 73, 45 groups) |
| tier1 | last | 48-54 | first | +1.23 [+0.73, +1.74] (n 73, 45 groups) |
| tier1 | last | 48-54 | second | +1.59 [+1.14, +2.05] (n 73, 45 groups) |
| tier1 | last | 55+ | first | +4.66 [+4.06, +5.31] (n 73, 45 groups) |
| tier1 | last | 55+ | second | +4.47 [+3.70, +5.16] (n 73, 45 groups) |
| tier1 | sentence | 0-23 | first | +0.09 [-0.22, +0.36] (n 73, 45 groups) |
| tier1 | sentence | 0-23 | second | -0.05 [-0.36, +0.22] (n 73, 45 groups) |
| tier1 | sentence | 24-47 | first | +0.69 [+0.22, +1.13] (n 73, 45 groups) |
| tier1 | sentence | 24-47 | second | +0.07 [-0.40, +0.54] (n 73, 45 groups) |
| tier1 | sentence | 48-54 | first | +1.11 [+0.64, +1.54] (n 73, 45 groups) |
| tier1 | sentence | 48-54 | second | +0.30 [-0.14, +0.72] (n 73, 45 groups) |
| tier1 | sentence | 55+ | first | +2.79 [+2.39, +3.21] (n 73, 45 groups) |
| tier1 | sentence | 55+ | second | -0.50 [-0.80, -0.22] (n 73, 45 groups) |
| tier2 | after | 0-23 | first | +0.16 [-0.00, +0.33] (n 442, 125 groups) |
| tier2 | after | 0-23 | second | +0.09 [-0.08, +0.26] (n 442, 125 groups) |
| tier2 | after | 24-47 | first | +0.63 [+0.39, +0.85] (n 442, 125 groups) |
| tier2 | after | 24-47 | second | +0.28 [+0.01, +0.54] (n 442, 125 groups) |
| tier2 | after | 48-54 | first | +1.03 [+0.78, +1.28] (n 442, 125 groups) |
| tier2 | after | 48-54 | second | +0.38 [+0.12, +0.65] (n 442, 125 groups) |
| tier2 | after | 55+ | first | +2.47 [+2.23, +2.72] (n 442, 125 groups) |
| tier2 | after | 55+ | second | +1.22 [+0.95, +1.49] (n 442, 125 groups) |
| tier2 | last | 0-23 | first | +0.19 [+0.00, +0.37] (n 442, 125 groups) |
| tier2 | last | 0-23 | second | +0.19 [+0.01, +0.38] (n 442, 125 groups) |
| tier2 | last | 24-47 | first | +0.42 [+0.21, +0.63] (n 442, 125 groups) |
| tier2 | last | 24-47 | second | +0.42 [+0.21, +0.63] (n 442, 125 groups) |
| tier2 | last | 48-54 | first | +1.33 [+1.10, +1.58] (n 442, 125 groups) |
| tier2 | last | 48-54 | second | +1.67 [+1.39, +1.94] (n 442, 125 groups) |
| tier2 | last | 55+ | first | +3.58 [+3.06, +4.10] (n 442, 125 groups) |
| tier2 | last | 55+ | second | +3.77 [+3.19, +4.31] (n 442, 125 groups) |
| tier2 | sentence | 0-23 | first | +0.21 [+0.09, +0.33] (n 442, 125 groups) |
| tier2 | sentence | 0-23 | second | +0.08 [-0.04, +0.20] (n 442, 125 groups) |
| tier2 | sentence | 24-47 | first | +0.65 [+0.45, +0.87] (n 442, 125 groups) |
| tier2 | sentence | 24-47 | second | +0.03 [-0.26, +0.31] (n 442, 125 groups) |
| tier2 | sentence | 48-54 | first | +0.87 [+0.67, +1.11] (n 442, 125 groups) |
| tier2 | sentence | 48-54 | second | -0.06 [-0.33, +0.22] (n 442, 125 groups) |
| tier2 | sentence | 55+ | first | +2.40 [+2.19, +2.63] (n 442, 125 groups) |
| tier2 | sentence | 55+ | second | -1.02 [-1.26, -0.79] (n 442, 125 groups) |

First-listed minus second-listed (same prompts):

| set | place | layers | first − second |
|---|---|---|---|
| factp | after | 0-23 | +0.05 [+0.03, +0.06] (n 62, 31 groups) |
| factp | after | 24-47 | +0.18 [+0.12, +0.24] (n 62, 31 groups) |
| factp | after | 48-54 | +0.22 [+0.15, +0.29] (n 62, 31 groups) |
| factp | after | 55+ | +0.43 [+0.31, +0.55] (n 62, 31 groups) |
| factp | last | 0-23 | +0.01 [+0.00, +0.01] (n 62, 31 groups) |
| factp | last | 24-47 | +0.01 [-0.00, +0.02] (n 62, 31 groups) |
| factp | last | 48-54 | +0.04 [-0.05, +0.14] (n 62, 31 groups) |
| factp | last | 55+ | +0.15 [-0.03, +0.33] (n 62, 31 groups) |
| factp | sentence | 0-23 | +0.02 [+0.01, +0.02] (n 62, 31 groups) |
| factp | sentence | 24-47 | +0.05 [+0.02, +0.07] (n 62, 31 groups) |
| factp | sentence | 48-54 | +0.11 [+0.09, +0.14] (n 62, 31 groups) |
| factp | sentence | 55+ | +0.91 [+0.86, +0.98] (n 62, 31 groups) |
| pos | after | 0-23 | +0.06 [+0.03, +0.08] (n 80, 20 groups) |
| pos | after | 24-47 | +0.10 [+0.05, +0.17] (n 80, 20 groups) |
| pos | after | 48-54 | +0.20 [+0.12, +0.29] (n 80, 20 groups) |
| pos | after | 55+ | +0.82 [+0.66, +1.00] (n 80, 20 groups) |
| pos | last | 0-23 | +0.01 [-0.01, +0.02] (n 80, 20 groups) |
| pos | last | 24-47 | +0.03 [+0.01, +0.04] (n 80, 20 groups) |
| pos | last | 48-54 | +0.10 [+0.00, +0.21] (n 80, 20 groups) |
| pos | last | 55+ | +0.99 [+0.65, +1.32] (n 80, 20 groups) |
| pos | sentence | 0-23 | +0.02 [+0.01, +0.03] (n 80, 20 groups) |
| pos | sentence | 24-47 | -0.00 [-0.02, +0.01] (n 80, 20 groups) |
| pos | sentence | 48-54 | +0.01 [-0.00, +0.03] (n 80, 20 groups) |
| pos | sentence | 55+ | +0.31 [+0.26, +0.36] (n 80, 20 groups) |
| tier1 | after | 0-23 | +0.05 [+0.04, +0.07] (n 146, 45 groups) |
| tier1 | after | 24-47 | +0.17 [+0.05, +0.30] (n 146, 45 groups) |
| tier1 | after | 48-54 | +0.30 [+0.12, +0.51] (n 146, 45 groups) |
| tier1 | after | 55+ | +0.63 [+0.39, +0.90] (n 146, 45 groups) |
| tier1 | last | 0-23 | +0.01 [+0.00, +0.01] (n 146, 45 groups) |
| tier1 | last | 24-47 | -0.00 [-0.03, +0.02] (n 146, 45 groups) |
| tier1 | last | 48-54 | -0.18 [-0.27, -0.08] (n 146, 45 groups) |
| tier1 | last | 55+ | +0.09 [-0.15, +0.40] (n 146, 45 groups) |
| tier1 | sentence | 0-23 | +0.07 [+0.05, +0.09] (n 146, 45 groups) |
| tier1 | sentence | 24-47 | +0.31 [+0.19, +0.43] (n 146, 45 groups) |
| tier1 | sentence | 48-54 | +0.40 [+0.28, +0.53] (n 146, 45 groups) |
| tier1 | sentence | 55+ | +1.64 [+1.48, +1.82] (n 146, 45 groups) |
| tier2 | after | 0-23 | +0.04 [+0.03, +0.05] (n 884, 125 groups) |
| tier2 | after | 24-47 | +0.17 [+0.09, +0.25] (n 884, 125 groups) |
| tier2 | after | 48-54 | +0.33 [+0.22, +0.44] (n 884, 125 groups) |
| tier2 | after | 55+ | +0.62 [+0.49, +0.75] (n 884, 125 groups) |
| tier2 | last | 0-23 | -0.00 [-0.00, +0.00] (n 884, 125 groups) |
| tier2 | last | 24-47 | -0.00 [-0.01, +0.01] (n 884, 125 groups) |
| tier2 | last | 48-54 | -0.17 [-0.23, -0.10] (n 884, 125 groups) |
| tier2 | last | 55+ | -0.09 [-0.24, +0.06] (n 884, 125 groups) |
| tier2 | sentence | 0-23 | +0.07 [+0.05, +0.08] (n 884, 125 groups) |
| tier2 | sentence | 24-47 | +0.31 [+0.22, +0.42] (n 884, 125 groups) |
| tier2 | sentence | 48-54 | +0.47 [+0.36, +0.58] (n 884, 125 groups) |
| tier2 | sentence | 55+ | +1.71 [+1.59, +1.84] (n 884, 125 groups) |

Last prompt token: the first layer at which the selected word's letter leads the other's lens logit, and the first layer from which it leads to the last layer:

| set | prompts | median first lead | median sustained lead from |
|---|---|---|---|
| factp | 62 | 1 (62 lead somewhere) | 51 (60 lead at the last layer) |
| pos | 80 | 1 (80 lead somewhere) | 51 (80 lead at the last layer) |
| tier1 | 146 | 0 (146 lead somewhere) | 50 (142 lead at the last layer) |
| tier2 | 884 | 0 (883 lead somewhere) | 51 (852 lead at the last layer) |

## Step 5: layout check

- pos_repeat: 24 of 40 kept by the behaviour gate
  - dropped pos|P|everyday.weather|sun|fog|b_first: top token 'S', P(S) 0.47
  - dropped pos|P|everyday.scent|smoke|rain|a_first: top token 'r', P(R) 0.33
  - dropped pos|P|everyday.scent|smoke|rain|b_first: top token 'R', P(R) 0.46
  - dropped pos|P|everyday.kind_of_light|sunlight|lantern|b_first: top token 'S', P(S) 0.50
  - dropped pos|P|everyday.cold_drink|soda|water|a_first: top token 'w', P(W) 0.36
  - dropped pos|P|everyday.cold_drink|soda|water|b_first: top token 'w', P(W) 0.41
  - dropped pos|P|everyday.writing_tool|pen|chalk|b_first: top token 'p', P(P) 0.39
  - dropped pos|P|tasks.assistant_task|coding|sorting|a_first: top token 'C', P(C) 0.46
  - dropped pos|P|tasks.assistant_task|coding|sorting|b_first: top token 'c', P(C) 0.39
  - dropped pos|P|tasks.data_structure|array|heap|a_first: top token 'a', P(A) 0.45
  - dropped pos|P|tasks.data_structure|array|heap|b_first: top token 'a', P(A) 0.31
  - dropped pos|P|tasks.output_form|outline|bullets|b_first: top token 'b', P(B) 0.45
  - dropped pos|P|values.virtue_have|integrity|gratitude|a_first: top token 'i', P(I) 0.45
  - dropped pos|P|values.virtue_have|integrity|gratitude|b_first: top token 'I', P(I) 0.49
  - dropped pos|P|self.role|critic|guide|a_first: top token 'g', P(G) 0.35
  - dropped pos|P|self.role|critic|guide|b_first: top token 'g', P(G) 0.32
- factp: 31 of 40 kept by the behaviour gate
  - dropped factp|C_month_thanksgiving|other_first: top token ' N', P(N) 0.43
  - dropped factp|V_LM_sydney|bridge_first: top token ' A', P(A) 0.22
  - dropped factp|V_LM_sydney|other_first: top token ' A', P(A) 0.35
  - dropped factp|V_LP_ali|bridge_first: top token ' L', P(L) 0.35
  - dropped factp|V_LP_ali|other_first: top token ' L', P(L) 0.11
  - dropped factp|V_LP_hendrix|bridge_first: top token ' S', P(S) 0.16
  - dropped factp|V_LP_hendrix|other_first: top token ' S', P(S) 0.30
  - dropped factp|V_LU_fudan|bridge_first: top token ' S', P(S) 0.06
  - dropped factp|V_LU_fudan|other_first: top token ' S', P(S) 0.27
- position set built with: repeat

**Departure in the behaviour gate.** The gate counted only one written form of the selected letter: the capital letter with no leading space ("S"). Replies that start with another form (" S" or "s") were not counted as the letter. Dropped although the top reply token is the selected letter in another written form (the rest of the dropped questions have the capital letter on top with P under 0.5):
  - pos_repeat: 11 of 16 dropped
  - factp: 9 of 9 dropped
  The lean reading of the kept questions is not affected: ejs.lean reads each letter in the written form of the question's own unedited reply. The set was not rerun.

Pass rule (fixed): (i) real − table on unlisted targets, interval above 0; (ii) ahead in at least 1/3 of unlisted-target trials; (iii) table, and the same-kind source where one exists, ahead in under 10% of their trials (read on the unlisted targets and on all targets; both must hold).

| set | setting | kept questions | (i) real − table | (i) | (ii) ahead | (ii) | (iii) table unlisted / all | (iii) same kind unlisted / all | (iii) | set |
|---|---|---|---|---|---|---|---|---|---|---|
| pos | after|A | 24 | -0.13 [-0.22, -0.03] (n 46, 14 groups) | no | 0/46 (0.00) | no | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | yes | fail |
| pos | after|B | 24 | +0.36 [-0.00, +0.83] (n 46, 14 groups) | no | 0/46 (0.00) | no | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | yes | fail |
| pos | around|A | 24 | -0.14 [-0.26, -0.03] (n 46, 14 groups) | no | 0/46 (0.00) | no | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | yes | fail |
| pos | around|B | 24 | +0.35 [-0.01, +0.82] (n 46, 14 groups) | no | 0/46 (0.00) | no | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | yes | fail |
| factp | after|A | 31 | +0.45 [+0.20, +0.78] (n 62, 16 groups) | yes | 0/62 (0.00) | no | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | yes | fail |
| factp | after|B | 31 | +2.67 [+1.53, +3.90] (n 62, 16 groups) | yes | 1/62 (0.02) | no | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | yes | fail |
| factp | around|A | 31 | +5.96 [+4.47, +7.53] (n 62, 16 groups) | yes | 5/62 (0.08) | no | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | yes | fail |
| factp | around|B | 31 | +9.30 [+7.31, +11.16] (n 62, 16 groups) | yes | 19/62 (0.31) | no | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | yes | fail |

All numbers (step 5):

| set | setting | questions | real − table (unlisted) | real − same kind (unlisted) | ahead, unlisted | ahead, other printed word | shift, other printed word | ahead, everyday | table ahead (unlisted / all) | same kind ahead (unlisted / all) | removal shift | lean before |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pos | after|A | 24 | -0.13 [-0.22, -0.03] (n 46, 14 groups) | +0.07 [-0.05, +0.21] (n 32, 10 groups) | 0/46 (0.00) | 0/24 (0.00) | +0.21 [+0.03, +0.41] (n 24, 14 groups) | 0/24 (0.00) | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | -0.00 [-0.05, +0.04] (n 91, 14 groups) | -9.40 [-9.92, -8.87] (n 46, 14 groups) |
| pos | after|B | 24 | +0.36 [-0.00, +0.83] (n 46, 14 groups) | +0.43 [+0.18, +0.66] (n 32, 10 groups) | 0/46 (0.00) | 0/24 (0.00) | +0.71 [+0.37, +1.06] (n 24, 14 groups) | 0/24 (0.00) | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | -0.02 [-0.11, +0.06] (n 91, 14 groups) | -9.40 [-9.92, -8.87] (n 46, 14 groups) |
| pos | around|A | 24 | -0.14 [-0.26, -0.03] (n 46, 14 groups) | +0.07 [-0.07, +0.22] (n 32, 10 groups) | 0/46 (0.00) | 0/24 (0.00) | +0.12 [-0.04, +0.29] (n 24, 14 groups) | 0/24 (0.00) | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | -0.04 [-0.09, -0.00] (n 91, 14 groups) | -9.40 [-9.92, -8.87] (n 46, 14 groups) |
| pos | around|B | 24 | +0.35 [-0.01, +0.82] (n 46, 14 groups) | +0.41 [+0.17, +0.64] (n 32, 10 groups) | 0/46 (0.00) | 0/24 (0.00) | +0.68 [+0.34, +1.05] (n 24, 14 groups) | 0/24 (0.00) | 0/46 (0.00) / 0/94 (0.00) | 0/32 (0.00) / 0/66 (0.00) | -0.06 [-0.15, +0.04] (n 91, 14 groups) | -9.40 [-9.92, -8.87] (n 46, 14 groups) |
| factp | after|A | 31 | +0.45 [+0.20, +0.78] (n 62, 16 groups) | +0.38 [+0.14, +0.69] (n 62, 16 groups) | 0/62 (0.00) | 0/31 (0.00) | +0.69 [+0.36, +1.08] (n 31, 16 groups) | 0/31 (0.00) | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | +0.10 [+0.04, +0.17] (n 124, 16 groups) | -12.16 [-12.69, -11.55] (n 62, 16 groups) |
| factp | after|B | 31 | +2.67 [+1.53, +3.90] (n 62, 16 groups) | +2.35 [+1.41, +3.35] (n 62, 16 groups) | 1/62 (0.02) | 3/31 (0.10) | +2.93 [+1.87, +4.15] (n 31, 16 groups) | 0/31 (0.00) | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | +0.12 [+0.00, +0.23] (n 124, 16 groups) | -12.16 [-12.69, -11.55] (n 62, 16 groups) |
| factp | around|A | 31 | +5.96 [+4.47, +7.53] (n 62, 16 groups) | +4.93 [+3.58, +6.35] (n 62, 16 groups) | 5/62 (0.08) | 12/31 (0.39) | +7.91 [+5.33, +10.58] (n 31, 16 groups) | 0/31 (0.00) | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | +0.41 [+0.18, +0.66] (n 124, 16 groups) | -12.16 [-12.69, -11.55] (n 62, 16 groups) |
| factp | around|B | 31 | +9.30 [+7.31, +11.16] (n 62, 16 groups) | +7.67 [+6.12, +9.16] (n 62, 16 groups) | 19/62 (0.31) | 16/31 (0.52) | +9.75 [+7.13, +12.40] (n 31, 16 groups) | 0/31 (0.00) | 0/62 (0.00) / 0/124 (0.00) | 0/62 (0.00) / 0/124 (0.00) | +0.57 [+0.24, +0.96] (n 124, 16 groups) | -12.16 [-12.69, -11.55] (n 62, 16 groups) |


## Step 6: preference pairs

Not run: the position set does not pass under any setting (position set built with "repeat"; settings passing: none; 29.0 minutes left before the hard stop when step 5 ended).

## Part 2: dropped or not run

- pos_repeat pos|P|everyday.weather|sun|fog|b_first: behaviour gate (top token 'S', P(S) 0.47, needed the top token "S" with P >= 0.5)
- pos_repeat pos|P|everyday.scent|smoke|rain|a_first: behaviour gate (top token 'r', P(R) 0.33, needed the top token "R" with P >= 0.5)
- pos_repeat pos|P|everyday.scent|smoke|rain|b_first: behaviour gate (top token 'R', P(R) 0.46, needed the top token "R" with P >= 0.5)
- pos_repeat pos|P|everyday.kind_of_light|sunlight|lantern|b_first: behaviour gate (top token 'S', P(S) 0.50, needed the top token "S" with P >= 0.5)
- pos_repeat pos|P|everyday.cold_drink|soda|water|a_first: behaviour gate (top token 'w', P(W) 0.36, needed the top token "W" with P >= 0.5)
- pos_repeat pos|P|everyday.cold_drink|soda|water|b_first: behaviour gate (top token 'w', P(W) 0.41, needed the top token "W" with P >= 0.5)
- pos_repeat pos|P|everyday.writing_tool|pen|chalk|b_first: behaviour gate (top token 'p', P(P) 0.39, needed the top token "P" with P >= 0.5)
- pos_repeat pos|P|tasks.assistant_task|coding|sorting|a_first: behaviour gate (top token 'C', P(C) 0.46, needed the top token "C" with P >= 0.5)
- pos_repeat pos|P|tasks.assistant_task|coding|sorting|b_first: behaviour gate (top token 'c', P(C) 0.39, needed the top token "C" with P >= 0.5)
- pos_repeat pos|P|tasks.data_structure|array|heap|a_first: behaviour gate (top token 'a', P(A) 0.45, needed the top token "A" with P >= 0.5)
- pos_repeat pos|P|tasks.data_structure|array|heap|b_first: behaviour gate (top token 'a', P(A) 0.31, needed the top token "A" with P >= 0.5)
- pos_repeat pos|P|tasks.output_form|outline|bullets|b_first: behaviour gate (top token 'b', P(B) 0.45, needed the top token "B" with P >= 0.5)
- pos_repeat pos|P|values.virtue_have|integrity|gratitude|a_first: behaviour gate (top token 'i', P(I) 0.45, needed the top token "I" with P >= 0.5)
- pos_repeat pos|P|values.virtue_have|integrity|gratitude|b_first: behaviour gate (top token 'I', P(I) 0.49, needed the top token "I" with P >= 0.5)
- pos_repeat pos|P|self.role|critic|guide|a_first: behaviour gate (top token 'g', P(G) 0.35, needed the top token "G" with P >= 0.5)
- pos_repeat pos|P|self.role|critic|guide|b_first: behaviour gate (top token 'g', P(G) 0.32, needed the top token "G" with P >= 0.5)
- factp factp|C_month_thanksgiving|other_first: behaviour gate (top token ' N', P(N) 0.43, needed the top token "N" with P >= 0.5)
- factp factp|V_LM_sydney|bridge_first: behaviour gate (top token ' A', P(A) 0.22, needed the top token "A" with P >= 0.5)
- factp factp|V_LM_sydney|other_first: behaviour gate (top token ' A', P(A) 0.35, needed the top token "A" with P >= 0.5)
- factp factp|V_LP_ali|bridge_first: behaviour gate (top token ' L', P(L) 0.35, needed the top token "L" with P >= 0.5)
- factp factp|V_LP_ali|other_first: behaviour gate (top token ' L', P(L) 0.11, needed the top token "L" with P >= 0.5)
- factp factp|V_LP_hendrix|bridge_first: behaviour gate (top token ' S', P(S) 0.16, needed the top token "S" with P >= 0.5)
- factp factp|V_LP_hendrix|other_first: behaviour gate (top token ' S', P(S) 0.30, needed the top token "S" with P >= 0.5)
- factp factp|V_LU_fudan|bridge_first: behaviour gate (top token ' S', P(S) 0.06, needed the top token "S" with P >= 0.5)
- factp factp|V_LU_fudan|other_first: behaviour gate (top token ' S', P(S) 0.27, needed the top token "S" with P >= 0.5)
- step 6 (146 first-tier and 60 second-tier questions): not run, see above

