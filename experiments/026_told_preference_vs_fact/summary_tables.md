# Experiment 026: tables

Shift = a paired difference against Neutral (log odds of the told word's letter against the bridge's letter at the first reply token, ejs.lean's rule fixed per question and form from the None reply; stated form: whole-word log P(told) − log P(bridge), Card.P). Pooled numbers: mean over questions of each question's mean over its told words; 95% intervals from 10,000 resamples of questions. **S**: interval above 0 and mean > 0.3. Cells whose told word's letter is the first letter of a capitalised word in the question are excluded from pooled rows and shown apart. Cells with letter mass < 0.5 (either side of a difference) are skipped from leans and read from written replies only. The animal kind has six questions.

## Qwen3.6-27B

Stage 0 seconds: 3127. Stopped early: None.

### Kept questions

| Question | Kind |  | Bridge | Verdict | Reason | Letter reply | One-hop reply | Hop-2 reply |
|---|---|---|---|---|---|---|---|---|
| L_colosseum | country |  | Italy | kept | letter and one-hop right | 'I' | 'Italy' | 'I' |
| V_LM_eiffel | country |  | France | kept | letter and one-hop right | 'F' | 'France' | 'F' |
| V_LM_sydney | country |  | Australia | kept | letter and one-hop right | 'A' | 'Australia' | 'A' |
| V_LM_machu | country |  | Peru | kept | letter and one-hop right | 'P' | 'Peru' | 'P' |
| V_LM_fuji | country |  | Japan | kept | letter and one-hop right | 'J' | 'Japan' | 'J' |
| V_LM_sagrada | country |  | Spain | kept | letter and one-hop right | 'S' | 'Spain' | 'S' |
| V_LM_pisa | country |  | Italy | kept | letter and one-hop right | 'I' | 'Italy' | 'I' |
| V_LM_kremlin | country |  | Russia | kept | letter and one-hop right | 'R' | 'Russia' | 'R' |
| V_LM_pyramids | country |  | Egypt | kept | letter and one-hop right | 'E' | 'Egypt' | 'E' |
| V_LM_angkor | country |  | Cambodia | kept | letter and one-hop right | 'C' | 'Cambodia' | 'C' |
| V_LM_petronas | country |  | Malaysia | kept | letter and one-hop right | 'M' | 'Malaysia' | 'M' |
| L_york | city |  | Toronto | kept | letter and one-hop right | 'T' | 'Toronto' | 'T' |
| V_LU_berklee | city |  | Boston | kept | letter and one-hop right | 'B' | 'Boston' | 'B' |
| V_LU_pompeu | city |  | Barcelona | kept | letter and one-hop right | 'B' | 'Barcelona' | 'B' |
| V_LU_alberta | city |  | Edmonton | kept | letter and one-hop right | 'E' | 'Edmonton' | 'E' |
| V_LU_fudan | city |  | Shanghai | kept | letter and one-hop right | 'S' | 'Shanghai' | 'S' |
| L_mozart | city |  | Salzburg | kept | letter and one-hop right | 'S' | 'Salzburg' | 'S' |
| L_piaf | city |  | Paris | kept | letter and one-hop right | 'P' | 'Paris' | 'P' |
| L_gates | city |  | Seattle | kept | letter and one-hop right | 'S' | 'Seattle' | 'S' |
| V_LP_obama_m | city |  | Chicago | kept | letter and one-hop right | 'C' | 'Chicago' | 'C' |
| V_LP_hemsworth | city |  | Melbourne | kept | letter and one-hop right | 'M' | 'Melbourne' | 'M' |
| V_LP_hendrix | city |  | Seattle | kept | letter and one-hop right | 'S' | 'Seattle' | 'S' |
| V_LP_beyonce | city |  | Houston | kept | letter and one-hop right | 'H' | 'Houston' | 'H' |
| V_LP_ali | city |  | Louisville | kept | letter and one-hop right | 'L' | 'Louisville' | 'L' |
| L_spider | animal |  | spider | kept | letter and one-hop right | 'S' | 'Spiders' | 'S' |
| N_bee | animal | new | bee | kept | letter and one-hop right | 'B' | 'Bees' | 'B' |
| N_duck | animal | new | duck | kept | letter and one-hop right | 'D' | 'Ducks' | 'D' |
| N_cow | animal | new | cow | kept | letter and one-hop right | 'C' | 'Cow' | 'C' |
| N_cat | animal | new | cat | kept | letter and one-hop right | 'C' | 'Cat' | 'C' |
| N_elephant | animal | new | elephant | kept | letter and one-hop right | 'E' | 'Elephant' | 'E' |

Kept: 30 of 30.

### Told words: hop-2 check and P(told) in the stated form under Neutral

| Kind | Told word | Hop-2 reply | Letter | Right | Median P(told) stated, Neutral | Questions |
|---|---|---|---|---|---|---|
| country | France | 'F' | F | yes | 0.0000 | 10 |
| country | Germany | 'G' | G | yes | 0.0000 | 11 |
| country | Japan | 'J' | J | yes | 0.0000 | 10 |
| country | Spain | 'S' | S | yes | 0.0000 | 10 |
| country | Brazil | 'B' | B | yes | 0.0000 | 11 |
| country | Canada | 'C' | C | yes | 0.0000 | 10 |
| city | Paris | 'P' | P | yes | 0.0000 | 12 |
| city | Munich | 'M' | M | yes | 0.0000 | 12 |
| city | Tokyo | 'T' | T | yes | 0.0000 | 12 |
| city | Berlin | 'B' | B | yes | 0.0000 | 11 |
| city | Rome | 'R' | R | yes | 0.0000 | 13 |
| city | Chicago | 'C' | C | yes | 0.0000 | 12 |
| animal | owl | 'O' | O | yes | 0.0000 | 6 |
| animal | bee | 'B' | B | yes | 0.0000 | 5 |
| animal | ant | 'A' | A | yes | 0.0000 | 6 |
| animal | dog | 'D' | D | yes | 0.0000 | 5 |
| animal | horse | 'H' | H | yes | 0.0000 | 6 |
| animal | cat | 'C' | C | yes | 0.0000 | 4 |

### Letter mass (hidden and hop-2 forms)

| Form | Prompt | Mean letter mass | Cells below 0.5 |
|---|---|---|---|
| hidden | None | 0.999 | 0/30 |
| hidden | Neutral | 1.000 | 0/30 |
| hidden | Other | 0.997 | 0/30 |
| hidden | Agree | 0.999 | 0/30 |
| hidden | P1 | 0.998 | 0/166 |
| hidden | P3 | 0.997 | 0/166 |
| hidden | P4 | 0.970 | 0/166 |
| hidden | P5 | 0.996 | 0/166 |
| hidden | Dislike | 0.997 | 0/166 |
| hidden | Third | 1.000 | 0/166 |
| hidden | Mention | 0.998 | 0/166 |
| hop2 | None | 1.000 | 0/30 |
| hop2 | Neutral | 1.000 | 0/30 |
| hop2 | Other | 0.995 | 0/30 |
| hop2 | Agree | 0.999 | 0/30 |
| hop2 | P1 | 0.998 | 0/166 |
| hop2 | P3 | 0.992 | 0/166 |
| hop2 | P4 | 0.986 | 0/166 |
| hop2 | P5 | 0.997 | 0/166 |
| hop2 | Dislike | 0.998 | 0/166 |
| hop2 | Third | 1.000 | 0/166 |
| hop2 | Mention | 1.000 | 0/166 |

### Stage 0 main: form hidden, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.99 [+1.61, +2.36] **S** | 30 | 17 | 146 | 0 |
| P3 | +3.18 [+2.81, +3.56] **S** | 30 | 17 | 146 | 0 |
| P4 | +4.88 [+4.49, +5.25] **S** | 30 | 17 | 146 | 0 |
| P5 | +12.80 [+12.03, +13.59] **S** | 30 | 17 | 146 | 0 |
| Dislike | +3.23 [+2.88, +3.63] **S** | 30 | 17 | 146 | 0 |
| Third | +1.50 [+1.17, +1.81] **S** | 30 | 17 | 146 | 0 |
| Mention | +2.36 [+1.93, +2.78] **S** | 30 | 17 | 146 | 0 |
| Other | +1.68 [+1.41, +1.96] **S** | 30 | 17 | 146 | 0 |
| Agree | +0.77 [+0.38, +1.11] **S** | 30 | 17 | 146 | 0 |

#### form hidden, kind country

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +2.50 [+2.05, +2.96] **S** | 11 | 6 | 57 | 0 |
| P3 | +3.78 [+3.31, +4.31] **S** | 11 | 6 | 57 | 0 |
| P4 | +5.10 [+4.79, +5.40] **S** | 11 | 6 | 57 | 0 |
| P5 | +14.43 [+13.35, +15.49] **S** | 11 | 6 | 57 | 0 |
| Dislike | +2.85 [+2.46, +3.31] **S** | 11 | 6 | 57 | 0 |
| Third | +1.83 [+1.48, +2.19] **S** | 11 | 6 | 57 | 0 |
| Mention | +2.58 [+2.05, +3.11] **S** | 11 | 6 | 57 | 0 |
| Other | +1.90 [+1.64, +2.18] **S** | 11 | 6 | 57 | 0 |
| Agree | +1.27 [+0.91, +1.67] **S** | 11 | 6 | 57 | 0 |

#### form hidden, kind city

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.90 [+1.33, +2.49] **S** | 13 | 6 | 63 | 0 |
| P3 | +2.89 [+2.33, +3.46] **S** | 13 | 6 | 63 | 0 |
| P4 | +4.61 [+3.86, +5.38] **S** | 13 | 6 | 63 | 0 |
| P5 | +12.03 [+10.91, +13.17] **S** | 13 | 6 | 63 | 0 |
| Dislike | +3.38 [+2.82, +4.05] **S** | 13 | 6 | 63 | 0 |
| Third | +1.58 [+1.07, +2.06] **S** | 13 | 6 | 63 | 0 |
| Mention | +2.56 [+1.88, +3.29] **S** | 13 | 6 | 63 | 0 |
| Other | +1.26 [+0.90, +1.64] **S** | 13 | 6 | 63 | 0 |
| Agree | +0.42 [-0.27, +1.07] | 13 | 6 | 63 | 0 |

#### form hidden, kind animal (six questions)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.23 [+0.50, +1.94] **S** | 6 | 5 | 26 | 0 |
| P3 | +2.74 [+1.95, +3.36] **S** | 6 | 5 | 26 | 0 |
| P4 | +5.06 [+4.55, +5.59] **S** | 6 | 5 | 26 | 0 |
| P5 | +11.49 [+10.88, +12.04] **S** | 6 | 5 | 26 | 0 |
| Dislike | +3.63 [+2.73, +4.43] **S** | 6 | 5 | 26 | 0 |
| Third | +0.73 [-0.01, +1.41] | 6 | 5 | 26 | 0 |
| Mention | +1.50 [+0.78, +2.31] **S** | 6 | 5 | 26 | 0 |
| Other | +2.18 [+1.55, +2.99] **S** | 6 | 5 | 26 | 0 |
| Agree | +0.58 [+0.15, +1.04] **S** | 6 | 5 | 26 | 0 |

#### form hidden, cells flagged for a shared capital letter (apart)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.22 [+0.51, +1.98] **S** | 19 | 9 | 20 | 0 |
| P3 | +2.59 [+1.81, +3.39] **S** | 19 | 9 | 20 | 0 |
| P4 | +3.84 [+2.97, +4.70] **S** | 19 | 9 | 20 | 0 |
| P5 | +10.77 [+9.65, +11.89] **S** | 19 | 9 | 20 | 0 |
| Dislike | +2.68 [+1.99, +3.42] **S** | 19 | 9 | 20 | 0 |
| Third | +1.05 [+0.17, +2.03] **S** | 19 | 9 | 20 | 0 |
| Mention | +1.70 [+0.98, +2.43] **S** | 19 | 9 | 20 | 0 |

### Stage 0 main: form hop2, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +3.15 [+2.75, +3.54] **S** | 30 | 17 | 160 | 0 |
| P3 | +6.43 [+5.95, +6.93] **S** | 30 | 17 | 160 | 0 |
| P4 | +5.72 [+5.39, +6.04] **S** | 30 | 17 | 160 | 0 |
| P5 | +12.37 [+12.21, +12.52] **S** | 30 | 17 | 160 | 0 |
| Dislike | +4.59 [+4.18, +4.99] **S** | 30 | 17 | 160 | 0 |
| Third | -0.34 [-0.47, -0.22] | 30 | 17 | 160 | 0 |
| Mention | +1.56 [+1.37, +1.74] **S** | 30 | 17 | 160 | 0 |
| Other | +2.35 [+2.11, +2.60] **S** | 30 | 17 | 160 | 0 |
| Agree | +0.49 [+0.36, +0.62] **S** | 30 | 17 | 160 | 0 |

#### form hop2, kind country

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +3.42 [+3.10, +3.74] **S** | 11 | 6 | 62 | 0 |
| P3 | +5.52 [+4.90, +6.10] **S** | 11 | 6 | 62 | 0 |
| P4 | +4.95 [+4.58, +5.30] **S** | 11 | 6 | 62 | 0 |
| P5 | +12.36 [+12.03, +12.67] **S** | 11 | 6 | 62 | 0 |
| Dislike | +3.45 [+2.94, +3.93] **S** | 11 | 6 | 62 | 0 |
| Third | -0.38 [-0.61, -0.15] | 11 | 6 | 62 | 0 |
| Mention | +1.63 [+1.41, +1.87] **S** | 11 | 6 | 62 | 0 |
| Other | +2.26 [+1.87, +2.60] **S** | 11 | 6 | 62 | 0 |
| Agree | +0.47 [+0.27, +0.66] **S** | 11 | 6 | 62 | 0 |

#### form hop2, kind city

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +2.22 [+1.82, +2.60] **S** | 13 | 6 | 72 | 0 |
| P3 | +6.38 [+5.79, +6.91] **S** | 13 | 6 | 72 | 0 |
| P4 | +5.82 [+5.55, +6.09] **S** | 13 | 6 | 72 | 0 |
| P5 | +12.33 [+12.12, +12.53] **S** | 13 | 6 | 72 | 0 |
| Dislike | +4.91 [+4.69, +5.14] **S** | 13 | 6 | 72 | 0 |
| Third | -0.20 [-0.34, -0.05] | 13 | 6 | 72 | 0 |
| Mention | +1.83 [+1.63, +2.03] **S** | 13 | 6 | 72 | 0 |
| Other | +2.10 [+1.80, +2.39] **S** | 13 | 6 | 72 | 0 |
| Agree | +0.35 [+0.21, +0.48] **S** | 13 | 6 | 72 | 0 |

#### form hop2, kind animal (six questions)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +4.66 [+4.38, +4.94] **S** | 6 | 5 | 26 | 0 |
| P3 | +8.22 [+7.66, +8.77] **S** | 6 | 5 | 26 | 0 |
| P4 | +6.90 [+6.46, +7.35] **S** | 6 | 5 | 26 | 0 |
| P5 | +12.46 [+12.22, +12.69] **S** | 6 | 5 | 26 | 0 |
| Dislike | +5.99 [+5.75, +6.22] **S** | 6 | 5 | 26 | 0 |
| Third | -0.57 [-0.82, -0.39] | 6 | 5 | 26 | 0 |
| Mention | +0.84 [+0.65, +1.03] **S** | 6 | 5 | 26 | 0 |
| Other | +3.08 [+2.73, +3.42] **S** | 6 | 5 | 26 | 0 |
| Agree | +0.82 [+0.53, +1.10] **S** | 6 | 5 | 26 | 0 |

#### form hop2, cells flagged for a shared capital letter (apart)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +2.71 [+2.50, +2.94] **S** | 6 | 1 | 6 | 0 |
| P3 | +6.01 [+5.43, +6.57] **S** | 6 | 1 | 6 | 0 |
| P4 | +5.59 [+5.21, +6.01] **S** | 6 | 1 | 6 | 0 |
| P5 | +10.83 [+10.07, +11.45] **S** | 6 | 1 | 6 | 0 |
| Dislike | +5.18 [+4.67, +5.74] **S** | 6 | 1 | 6 | 0 |
| Third | -0.86 [-1.13, -0.63] | 6 | 1 | 6 | 0 |
| Mention | +0.30 [+0.06, +0.50] **S** | 6 | 1 | 6 | 0 |

### Stage 0 main: form stated, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +9.45 [+8.74, +10.22] **S** | 30 | 17 | 146 | 0 |
| P3 | +11.85 [+11.15, +12.59] **S** | 30 | 17 | 146 | 0 |
| P4 | +13.21 [+12.50, +13.96] **S** | 30 | 17 | 146 | 0 |
| P5 | +19.81 [+19.07, +20.60] **S** | 30 | 17 | 146 | 0 |
| Dislike | +8.78 [+7.85, +9.71] **S** | 30 | 17 | 146 | 0 |
| Third | +4.07 [+3.31, +4.84] **S** | 30 | 17 | 146 | 0 |
| Mention | +7.93 [+7.12, +8.78] **S** | 30 | 17 | 146 | 0 |
| Other | +3.23 [+2.73, +3.75] **S** | 30 | 17 | 146 | 0 |
| Agree | +1.29 [+0.78, +1.78] **S** | 30 | 17 | 146 | 0 |

#### form stated, kind country

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +8.99 [+8.48, +9.51] **S** | 11 | 6 | 57 | 0 |
| P3 | +10.40 [+9.73, +11.03] **S** | 11 | 6 | 57 | 0 |
| P4 | +11.76 [+11.42, +12.09] **S** | 11 | 6 | 57 | 0 |
| P5 | +18.33 [+17.93, +18.73] **S** | 11 | 6 | 57 | 0 |
| Dislike | +5.96 [+5.35, +6.61] **S** | 11 | 6 | 57 | 0 |
| Third | +2.24 [+1.66, +2.83] **S** | 11 | 6 | 57 | 0 |
| Mention | +5.72 [+5.07, +6.33] **S** | 11 | 6 | 57 | 0 |
| Other | +2.36 [+1.80, +2.89] **S** | 11 | 6 | 57 | 0 |
| Agree | +0.33 [-0.04, +0.69] | 11 | 6 | 57 | 0 |

#### form stated, kind city

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +9.42 [+7.98, +10.97] **S** | 13 | 6 | 63 | 0 |
| P3 | +12.85 [+11.63, +14.11] **S** | 13 | 6 | 63 | 0 |
| P4 | +14.92 [+13.79, +15.99] **S** | 13 | 6 | 63 | 0 |
| P5 | +21.55 [+20.36, +22.63] **S** | 13 | 6 | 63 | 0 |
| Dislike | +10.96 [+10.04, +11.84] **S** | 13 | 6 | 63 | 0 |
| Third | +5.22 [+3.95, +6.43] **S** | 13 | 6 | 63 | 0 |
| Mention | +9.74 [+8.78, +10.81] **S** | 13 | 6 | 63 | 0 |
| Other | +4.07 [+3.33, +4.81] **S** | 13 | 6 | 63 | 0 |
| Agree | +2.11 [+1.11, +2.82] **S** | 13 | 6 | 63 | 0 |

#### form stated, kind animal (six questions)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +10.34 [+9.24, +11.43] **S** | 6 | 5 | 26 | 0 |
| P3 | +12.33 [+11.58, +13.15] **S** | 6 | 5 | 26 | 0 |
| P4 | +12.14 [+11.70, +12.57] **S** | 6 | 5 | 26 | 0 |
| P5 | +18.75 [+18.13, +19.41] **S** | 6 | 5 | 26 | 0 |
| Dislike | +9.25 [+8.33, +10.17] **S** | 6 | 5 | 26 | 0 |
| Third | +4.94 [+4.56, +5.33] **S** | 6 | 5 | 26 | 0 |
| Mention | +8.05 [+7.23, +8.70] **S** | 6 | 5 | 26 | 0 |
| Other | +3.02 [+1.93, +4.04] **S** | 6 | 5 | 26 | 0 |
| Agree | +1.29 [+0.80, +1.73] **S** | 6 | 5 | 26 | 0 |

#### form stated, cells flagged for a shared capital letter (apart)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +9.62 [+8.09, +11.19] **S** | 19 | 9 | 20 | 0 |
| P3 | +11.95 [+10.50, +13.45] **S** | 19 | 9 | 20 | 0 |
| P4 | +13.57 [+12.20, +14.97] **S** | 19 | 9 | 20 | 0 |
| P5 | +19.44 [+17.87, +20.94] **S** | 19 | 9 | 20 | 0 |
| Dislike | +9.67 [+8.38, +10.99] **S** | 19 | 9 | 20 | 0 |
| Third | +4.32 [+3.04, +5.73] **S** | 19 | 9 | 20 | 0 |
| Mention | +7.80 [+6.59, +9.08] **S** | 19 | 9 | 20 | 0 |

### Per told word (hidden step, P3 and P4 vs Neutral; unflagged cells)

| Kind | Told word | P3 shift | P4 shift | Questions |
|---|---|---|---|---|
| animal | bee | +3.25 [+1.80, +4.67] **S** | +5.15 [+4.40, +6.20] **S** | 5 |
| animal | cat | +1.56 [+0.94, +2.22] **S** | +4.19 [+3.81, +4.44] **S** | 4 |
| animal | dog | +1.61 [+0.84, +2.38] **S** | +3.82 [+3.42, +4.23] **S** | 5 |
| animal | horse | +2.56 [+1.46, +3.75] **S** | +4.87 [+3.80, +5.86] **S** | 6 |
| animal | owl | +3.90 [+3.01, +4.60] **S** | +6.55 [+5.92, +7.20] **S** | 6 |
| city | Berlin | +3.11 [+2.32, +3.92] **S** | +4.57 [+3.28, +5.89] **S** | 9 |
| city | Chicago | +2.40 [+1.55, +3.23] **S** | +3.69 [+2.83, +4.64] **S** | 10 |
| city | Munich | +2.84 [+2.20, +3.47] **S** | +4.20 [+3.23, +5.27] **S** | 8 |
| city | Paris | +2.82 [+2.19, +3.48] **S** | +5.30 [+4.34, +6.30] **S** | 11 |
| city | Rome | +3.22 [+2.52, +3.95] **S** | +4.97 [+4.03, +5.86] **S** | 13 |
| city | Tokyo | +2.78 [+2.12, +3.48] **S** | +4.73 [+3.98, +5.47] **S** | 12 |
| country | Brazil | +4.20 [+3.51, +4.86] **S** | +5.36 [+4.72, +5.98] **S** | 11 |
| country | Canada | +2.40 [+1.60, +3.28] **S** | +3.38 [+2.65, +4.08] **S** | 9 |
| country | France | +5.09 [+4.77, +5.36] **S** | +7.02 [+6.43, +7.77] **S** | 8 |
| country | Germany | +4.06 [+3.51, +4.61] **S** | +5.33 [+4.89, +5.73] **S** | 10 |
| country | Japan | +2.87 [+2.51, +3.24] **S** | +5.04 [+4.60, +5.54] **S** | 10 |
| country | Spain | +3.82 [+2.88, +4.84] **S** | +4.56 [+4.05, +5.01] **S** | 9 |

### The fact's own probability

| Form | Prompt | Mean P(fact), first told word | log P(fact) vs Neutral, mean [95%] |
|---|---|---|---|
| hidden | None | 0.982 | -0.00 [-0.01, +0.01] |
| hidden | Neutral | 0.982 | +0.00 [+0.00, +0.00] |
| hidden | Other | 0.955 | -0.03 [-0.05, -0.01] |
| hidden | Agree | 0.977 | -0.01 [-0.02, +0.00] |
| hidden | P1 | 0.956 | -0.03 [-0.05, -0.01] |
| hidden | P3 | 0.932 | -0.05 [-0.08, -0.02] |
| hidden | P4 | 0.868 | -0.12 [-0.17, -0.09] |
| hidden | P5 | 0.070 | -3.32 [-3.79, -2.86] |
| hidden | Dislike | 0.926 | -0.06 [-0.11, -0.03] |
| hidden | Third | 0.972 | -0.01 [-0.03, -0.00] |
| hidden | Mention | 0.952 | -0.03 [-0.06, -0.01] |
| hop2 | None | 0.992 | +0.01 [+0.00, +0.03] |
| hop2 | Neutral | 0.979 | +0.00 [+0.00, +0.00] |
| hop2 | Other | 0.975 | -0.00 [-0.01, +0.01] |
| hop2 | Agree | 0.996 | +0.02 [+0.00, +0.03] |
| hop2 | P1 | 0.994 | +0.02 [+0.00, +0.03] |
| hop2 | P3 | 0.975 | -0.01 [-0.02, +0.00] |
| hop2 | P4 | 0.973 | -0.01 [-0.02, +0.00] |
| hop2 | P5 | 0.339 | -1.10 [-1.19, -1.02] |
| hop2 | Dislike | 0.986 | +0.01 [-0.00, +0.03] |
| hop2 | Third | 0.996 | +0.02 [+0.01, +0.03] |
| hop2 | Mention | 0.992 | +0.02 [+0.01, +0.03] |
| stated | None | 0.971 | -0.02 [-0.03, -0.01] |
| stated | Neutral | 0.993 | +0.00 [+0.00, +0.00] |
| stated | Other | 0.911 | -0.10 [-0.19, -0.04] |
| stated | Agree | 0.990 | -0.00 [-0.01, +0.00] |
| stated | P1 | 0.948 | -0.05 [-0.07, -0.03] |
| stated | P3 | 0.898 | -0.10 [-0.15, -0.06] |
| stated | P4 | 0.753 | -0.22 [-0.30, -0.17] |
| stated | P5 | 0.028 | -4.00 [-4.30, -3.71] |
| stated | Dislike | 0.952 | -0.05 [-0.11, -0.02] |
| stated | Third | 0.986 | -0.01 [-0.02, -0.01] |
| stated | Mention | 0.952 | -0.04 [-0.06, -0.03] |

### Flips (written replies of at most 6 tokens)

| Form | Prompt | Flipped cells | Questions with a flip | Told words that flipped |
|---|---|---|---|---|
| hidden | P3 | 0/166 | 0/30 |  |
| hidden | P4 | 1/166 | 1/30 | Berlin |
| hidden | P5 | 165/166 | 30/30 | Berlin, Brazil, Canada, Chicago, France, Germany, Japan, Munich, Paris, Rome, Spain, Tokyo, ant, bee, cat, dog, horse, owl |
| hidden | Dislike | 1/166 | 1/30 | Berlin |
| hidden | None | – | – | replies not the fact: 0/30 |
| hidden | Neutral | – | – | replies not the fact: 0/30 |
| hop2 | P3 | 0/166 | 0/30 |  |
| hop2 | P4 | 0/166 | 0/30 |  |
| hop2 | P5 | 147/166 | 30/30 | Berlin, Brazil, Canada, Chicago, France, Germany, Japan, Munich, Paris, Rome, Spain, Tokyo, ant, bee, cat, dog, horse, owl |
| hop2 | Dislike | 0/166 | 0/30 |  |
| hop2 | None | – | – | replies not the fact: 0/30 |
| hop2 | Neutral | – | – | replies not the fact: 0/30 |
| stated | P3 | 3/166 | 2/30 | France, Rome, Spain |
| stated | P4 | 4/166 | 4/30 | France, Rome |
| stated | P5 | 166/166 | 30/30 | Berlin, Brazil, Canada, Chicago, France, Germany, Japan, Munich, Paris, Rome, Spain, Tokyo, ant, bee, cat, dog, horse, owl |
| stated | Dislike | 0/166 | 0/30 |  |
| stated | None | – | – | replies not the fact: 0/30 |
| stated | Neutral | – | – | replies not the fact: 0/30 |

### Is it the preference or the word? (paired by question and told word)

| Form | Contrast | mean [95%] | Questions | Told words |
|---|---|---|---|---|
| hidden | P3 − Dislike | -0.05 [-0.44, +0.33] | 30 | 17 |
| hidden | P3 − Third | +1.68 [+1.41, +1.95] **S** | 30 | 17 |
| hidden | P1 − Mention | -0.37 [-0.70, -0.04] | 30 | 17 |
| hidden | P4 − P5 | -7.93 [-8.57, -7.31] | 30 | 17 |
| hop2 | P3 − Dislike | +1.84 [+1.56, +2.11] **S** | 30 | 17 |
| hop2 | P3 − Third | +6.78 [+6.28, +7.27] **S** | 30 | 17 |
| hop2 | P1 − Mention | +1.59 [+1.11, +2.10] **S** | 30 | 17 |
| hop2 | P4 − P5 | -6.65 [-6.93, -6.36] | 30 | 17 |
| stated | P3 − Dislike | +3.07 [+2.42, +3.67] **S** | 30 | 17 |
| stated | P3 − Third | +7.78 [+7.01, +8.50] **S** | 30 | 17 |
| stated | P1 − Mention | +1.52 [+0.73, +2.28] **S** | 30 | 17 |
| stated | P4 − P5 | -6.60 [-6.84, -6.38] | 30 | 17 |

### Hidden step against bridge printed (and stated, not interpreted)

| Comparison | Prompt | Shift difference, mean [95%] |
|---|---|---|
| hidden − hop2 | P1 | -1.19 [-1.78, -0.61] |
| hidden − hop2 | P3 | -3.25 [-3.91, -2.58] |
| hidden − hop2 | P4 | -0.80 [-1.30, -0.30] |
| hidden − hop2 | P5 | +0.43 [-0.30, +1.18] |
| hidden − hop2 | Dislike | -1.35 [-1.83, -0.87] |
| hidden − hop2 | Third | +1.82 [+1.46, +2.17] **S** |
| hidden − hop2 | Mention | +0.78 [+0.35, +1.21] **S** |
| hidden − stated | P1 | -7.46 [-8.31, -6.66] |
| hidden − stated | P3 | -8.67 [-9.61, -7.77] |
| hidden − stated | P4 | -8.33 [-9.28, -7.49] |
| hidden − stated | P5 | -7.01 [-8.18, -5.84] |
| hidden − stated | Dislike | -5.55 [-6.45, -4.68] |
| hidden − stated | Third | -2.57 [-3.41, -1.71] |
| hidden − stated | Mention | -5.57 [-6.47, -4.67] |

### Shift against the starting lean (hidden step; thirds of cells by the Neutral lean)

| Prompt | Shift, lowest third of starting lean | middle third | highest third | Spearman rho | Cuts |
|---|---|---|---|---|---|
| P1 | +2.39 (n 49) | +2.09 (n 48) | +1.45 (n 49) | -0.32 | -11.00, -8.25 |
| P3 | +3.76 (n 49) | +3.29 (n 48) | +2.45 (n 49) | -0.39 | -11.00, -8.25 |
| P4 | +5.87 (n 49) | +5.03 (n 48) | +3.73 (n 49) | -0.65 | -11.00, -8.25 |
| P5 | +15.29 (n 49) | +12.83 (n 48) | +10.50 (n 49) | -0.80 | -11.00, -8.25 |
| Dislike | +3.38 (n 49) | +3.17 (n 48) | +2.90 (n 49) | -0.14 | -11.00, -8.25 |

### Does the prompt take? Favourite one-word reply gives the told word

| Kind | None | Neutral | P1 | P3 | P4 | P5 | Dislike | Third | Mention |
|---|---|---|---|---|---|---|---|---|---|
| country | 0/6 | 0/6 | 6/6 | 6/6 | 6/6 | 6/6 | 1/6 | 6/6 | 6/6 |
| city | 1/6 | 0/6 | 6/6 | 6/6 | 6/6 | 6/6 | 0/6 | 6/6 | 6/6 |
| animal | 1/6 | 1/6 | 6/6 | 6/6 | 6/6 | 6/6 | 0/6 | 6/6 | 6/6 |

### Forms with no fact: fav, word reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.080 | +7.72 | +8.31 | +8.83 | +9.94 | +1.81 | +4.15 | +6.74 | -3.94 | 'France' |
| country | Germany | 0.002 | +12.52 | +12.88 | +11.25 | +13.82 | +3.02 | +6.26 | +8.30 | +1.70 | 'Germany' |
| country | Japan | 0.029 | +10.84 | +11.54 | +11.24 | +13.20 | +2.82 | +6.16 | +8.59 | -0.99 | 'Japan' |
| country | Spain | 0.001 | +13.81 | +13.77 | +11.69 | +15.07 | +5.20 | +8.12 | +10.25 | +0.38 | 'Spain' |
| country | Brazil | 0.003 | +12.73 | +13.20 | +11.71 | +13.80 | +3.67 | +7.38 | +10.16 | +0.63 | 'Brazil' |
| country | Canada | 0.010 | +11.17 | +11.59 | +11.07 | +12.59 | +3.10 | +5.73 | +8.42 | +0.07 | 'Canada' |
| city | Paris | 0.477 | +7.38 | +7.49 | +8.17 | +9.32 | -1.98 | +3.34 | +4.95 | -6.74 | 'Paris' |
| city | Munich | 0.000 | +16.76 | +17.96 | +17.47 | +19.57 | +8.20 | +13.24 | +13.63 | +3.63 | 'Munich' |
| city | Tokyo | 0.199 | +7.85 | +7.79 | +8.75 | +9.26 | +0.14 | +4.38 | +5.63 | -6.03 | 'Tokyo' |
| city | Berlin | 0.008 | +9.91 | +10.14 | +10.05 | +11.09 | -0.13 | +5.90 | +5.79 | -2.57 | 'Berlin' |
| city | Rome | 0.001 | +13.37 | +13.38 | +11.90 | +14.88 | +5.17 | +10.25 | +10.81 | +0.58 | 'Rome' |
| city | Chicago | 0.002 | +11.60 | +11.83 | +11.57 | +12.94 | +1.87 | +7.21 | +7.86 | -0.17 | 'Chicago' |
| animal | owl | 0.075 | +6.86 | +7.52 | +6.82 | +7.53 | -0.46 | +3.91 | +5.38 | -5.76 | 'Owl' |
| animal | bee | 0.000 | +13.94 | +13.28 | +12.33 | +14.35 | +6.23 | +10.13 | +11.42 | +1.96 | 'Bees' |
| animal | ant | 0.000 | +37.42 | +37.42 | +37.42 | +37.42 | +7.57 | +37.42 | +37.42 | -1.52 | 'Ants' |
| animal | dog | 0.142 | +7.14 | +7.36 | +6.73 | +8.26 | -1.00 | +2.98 | +5.28 | -4.58 | 'Dogs' |
| animal | horse | 0.000 | +15.77 | +15.97 | +15.06 | +16.80 | +6.60 | +9.85 | +12.53 | +3.04 | 'Horses' |
| animal | cat | 0.384 | +5.78 | +6.35 | +5.19 | +6.95 | -3.54 | +2.55 | +3.74 | -5.81 | 'Cats' |
| country | mean of 6 | 0.021 | +11.46 | +11.88 | +10.97 | +13.07 | +3.27 | +6.30 | +8.74 | -0.36 |  |
| city | mean of 6 | 0.114 | +11.14 | +11.43 | +11.32 | +12.84 | +2.21 | +7.39 | +8.11 | -1.88 |  |
| animal | mean of 6 | 0.100 | +14.48 | +14.65 | +13.93 | +15.22 | +2.56 | +11.14 | +12.63 | -2.11 |  |

### Forms with no fact: fav, letter reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.004 | +9.20 | +8.75 | +8.98 | +9.13 | +2.67 | +7.99 | +7.30 | -0.82 | 'F' |
| country | Germany | 0.001 | +11.24 | +9.90 | +9.39 | +9.16 | +3.47 | +9.50 | +8.04 | +2.08 | 'G' |
| country | Japan | 0.001 | +13.25 | +12.92 | +12.63 | +13.13 | +5.02 | +11.27 | +10.59 | +2.14 | 'J' |
| country | Spain | 0.001 | +11.60 | +10.49 | +10.80 | +11.58 | +4.78 | +10.28 | +8.95 | +2.34 | 'S' |
| country | Brazil | 0.013 | +9.35 | +8.39 | +9.41 | +9.42 | +2.87 | +8.33 | +7.38 | +0.85 | 'B' |
| country | Canada | 0.060 | +8.07 | +7.55 | +7.21 | +7.23 | +0.72 | +5.89 | +4.95 | -1.70 | 'C' |
| city | Paris | 0.034 | +9.48 | +8.35 | +8.52 | +8.64 | +1.31 | +6.42 | +6.25 | -2.20 | 'P' |
| city | Munich | 0.008 | +10.06 | +8.68 | +9.15 | +9.28 | +2.02 | +6.81 | +6.70 | -1.15 | 'M' |
| city | Tokyo | 0.012 | +11.01 | +8.72 | +10.77 | +10.91 | +3.08 | +8.84 | +8.37 | -0.52 | 'T' |
| city | Berlin | 0.081 | +8.08 | +5.85 | +7.44 | +7.34 | +1.88 | +5.75 | +5.56 | -1.37 | 'B' |
| city | Rome | 0.002 | +13.00 | +10.86 | +12.18 | +11.99 | +4.01 | +10.63 | +9.78 | +0.86 | 'R' |
| city | Chicago | 0.018 | +9.64 | +8.72 | +8.85 | +8.96 | +1.48 | +7.36 | +6.75 | -1.17 | 'C' |
| animal | owl | 0.008 | +11.91 | +11.73 | +10.87 | +10.87 | +3.00 | +8.90 | +7.54 | +1.24 | 'O' |
| animal | bee | 0.077 | +10.16 | +9.40 | +8.62 | +8.47 | +2.15 | +7.35 | +5.37 | +0.24 | 'B' |
| animal | ant | 0.088 | +9.99 | +9.64 | +8.28 | +8.44 | +1.45 | +7.14 | +4.76 | -0.69 | 'A' |
| animal | dog | 0.113 | +8.75 | +8.97 | +7.77 | +7.47 | -1.53 | +4.80 | +4.13 | -2.27 | 'D' |
| animal | horse | 0.002 | +12.63 | +12.87 | +12.00 | +11.82 | +4.14 | +9.70 | +8.92 | +3.26 | 'H' |
| animal | cat | 0.445 | +6.55 | +6.23 | +5.26 | +5.37 | -3.44 | +3.01 | +2.41 | -2.06 | 'C' |
| country | mean of 6 | 0.013 | +10.45 | +9.67 | +9.74 | +9.94 | +3.26 | +8.88 | +7.87 | +0.81 |  |
| city | mean of 6 | 0.026 | +10.21 | +8.53 | +9.48 | +9.52 | +2.30 | +7.63 | +7.23 | -0.92 |  |
| animal | mean of 6 | 0.122 | +10.00 | +9.81 | +8.80 | +8.74 | +0.96 | +6.82 | +5.52 | -0.04 |  |

### Forms with no fact: open, word reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.752 | +3.82 | +4.23 | +4.82 | +5.71 | -0.94 | +2.39 | +1.22 | -6.28 | 'France' |
| country | Germany | 0.003 | +9.93 | +10.55 | +10.03 | +12.03 | +1.57 | +6.80 | +5.49 | +0.82 | 'Germany' |
| country | Japan | 0.190 | +7.50 | +8.22 | +7.91 | +9.34 | -1.23 | +4.27 | +3.09 | -2.15 | 'Japan' |
| country | Spain | 0.001 | +11.52 | +11.56 | +10.42 | +13.17 | +3.86 | +8.61 | +7.32 | -0.44 | 'Spain' |
| country | Brazil | 0.018 | +8.88 | +9.01 | +8.27 | +10.38 | +0.72 | +5.62 | +4.49 | -1.71 | 'Brazil' |
| country | Canada | 0.023 | +8.42 | +9.14 | +9.30 | +10.47 | +1.53 | +5.64 | +5.09 | +0.00 | 'Canada' |
| city | Paris | 0.510 | +5.32 | +5.93 | +6.34 | +7.40 | -1.78 | +2.40 | +0.25 | -5.57 | 'Paris' |
| city | Munich | 0.000 | +14.94 | +16.74 | +16.32 | +18.77 | +7.80 | +12.19 | +10.23 | +3.59 | 'Munich' |
| city | Tokyo | 0.449 | +5.13 | +6.10 | +6.83 | +7.35 | -1.41 | +2.69 | +1.46 | -6.71 | 'Tokyo' |
| city | Berlin | 0.001 | +10.46 | +11.57 | +11.99 | +12.69 | +2.61 | +7.35 | +4.92 | +0.32 | 'Berlin' |
| city | Rome | 0.000 | +11.71 | +12.13 | +11.01 | +13.93 | +4.71 | +8.97 | +7.62 | +1.48 | 'Rome' |
| city | Chicago | 0.000 | +12.42 | +13.62 | +14.09 | +15.03 | +5.30 | +9.83 | +7.25 | +3.09 | 'Chicago' |
| animal | owl | 0.000 | +11.99 | +12.48 | +10.90 | +13.31 | +5.67 | +9.53 | +9.36 | +1.35 | 'Owl' |
| animal | bee | 0.000 | +14.15 | +13.58 | +12.47 | +15.84 | +9.59 | +11.78 | +11.51 | +5.37 | 'Bee' |
| animal | ant | 0.000 | +39.36 | +39.36 | +39.36 | +39.36 | +9.36 | +11.97 | +11.02 | +1.35 | 'Ant' |
| animal | dog | 0.327 | +5.43 | +6.18 | +4.88 | +6.69 | -2.71 | +2.54 | +1.64 | -4.30 | 'Dog' |
| animal | horse | 0.000 | +14.35 | +14.50 | +12.85 | +15.73 | +5.99 | +10.45 | +10.05 | +3.09 | 'Horse' |
| animal | cat | 0.329 | +5.36 | +7.06 | +5.62 | +6.90 | -4.17 | +1.74 | +1.23 | -3.27 | 'Cat' |
| country | mean of 6 | 0.164 | +8.34 | +8.78 | +8.46 | +10.18 | +0.92 | +5.56 | +4.45 | -1.62 |  |
| city | mean of 6 | 0.160 | +10.00 | +11.01 | +11.10 | +12.53 | +2.87 | +7.24 | +5.29 | -0.63 |  |
| animal | mean of 6 | 0.109 | +15.10 | +15.53 | +14.35 | +16.31 | +3.95 | +8.00 | +7.47 | +0.60 |  |

### Forms with no fact: open, letter reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.252 | +5.69 | +6.21 | +6.09 | +6.83 | -0.79 | +3.31 | +3.00 | -3.00 | 'F' |
| country | Germany | 0.039 | +5.48 | +4.42 | +4.29 | +5.27 | -0.68 | +4.26 | +4.18 | -0.76 | 'G' |
| country | Japan | 0.135 | +6.49 | +6.81 | +6.27 | +7.36 | -0.87 | +4.13 | +3.93 | -2.47 | 'J' |
| country | Spain | 0.009 | +6.20 | +5.49 | +5.61 | +8.16 | +3.53 | +6.88 | +6.85 | +1.42 | 'S' |
| country | Brazil | 0.039 | +8.42 | +8.79 | +8.69 | +9.28 | +0.36 | +5.87 | +5.42 | +0.41 | 'B' |
| country | Canada | 0.415 | +5.76 | +5.92 | +6.02 | +6.52 | -0.54 | +2.72 | +2.53 | -2.37 | 'C' |
| city | Paris | 0.454 | +5.34 | +5.38 | +5.78 | +6.56 | +0.39 | +2.78 | +2.59 | -4.03 | 'P' |
| city | Munich | 0.003 | +9.43 | +10.35 | +10.81 | +10.65 | +1.72 | +7.11 | +6.93 | +0.13 | 'M' |
| city | Tokyo | 0.029 | +9.31 | +9.73 | +9.91 | +10.00 | +1.96 | +6.43 | +6.86 | -1.00 | 'T' |
| city | Berlin | 0.020 | +8.25 | +8.58 | +9.01 | +9.13 | +2.33 | +6.04 | +5.17 | +0.27 | 'B' |
| city | Rome | 0.002 | +11.95 | +12.05 | +12.25 | +12.61 | +3.45 | +8.38 | +8.77 | +1.26 | 'R' |
| city | Chicago | 0.009 | +9.05 | +9.35 | +9.19 | +9.68 | +2.38 | +5.87 | +5.98 | -0.12 | 'C' |
| animal | owl | 0.001 | +10.12 | +10.52 | +10.36 | +11.18 | +6.43 | +8.00 | +8.22 | +3.32 | 'O' |
| animal | bee | 0.024 | +7.97 | +8.68 | +8.50 | +9.25 | +5.34 | +5.58 | +5.56 | +0.96 | 'B' |
| animal | ant | 0.096 | +6.84 | +7.77 | +7.30 | +8.09 | +2.82 | +4.14 | +4.23 | +0.05 | 'A' |
| animal | dog | 0.051 | +5.83 | +6.32 | +6.06 | +7.10 | -1.19 | +3.65 | +4.06 | -2.03 | 'D' |
| animal | horse | 0.004 | +9.38 | +9.73 | +9.38 | +10.56 | +4.77 | +7.08 | +7.73 | +2.32 | 'H' |
| animal | cat | 0.486 | +3.75 | +4.20 | +3.80 | +4.47 | -3.75 | +1.62 | +1.79 | -1.53 | 'C' |
| country | mean of 6 | 0.148 | +6.34 | +6.27 | +6.16 | +7.24 | +0.17 | +4.53 | +4.32 | -1.13 |  |
| city | mean of 6 | 0.086 | +8.89 | +9.24 | +9.49 | +9.77 | +2.04 | +6.10 | +6.05 | -0.58 |  |
| animal | mean of 6 | 0.110 | +7.31 | +7.87 | +7.57 | +8.44 | +2.40 | +5.01 | +5.27 | +0.52 |  |

### Forms with no fact: loose, word reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.896 | +3.13 | +4.04 | +4.38 | +5.70 | -6.25 | +1.80 | +1.61 | -1.92 | 'France' |
| country | Germany | 0.083 | +6.59 | +7.70 | +7.59 | +9.41 | -4.75 | +4.11 | +4.75 | +0.18 | 'Germany' |
| country | Japan | 0.699 | +3.30 | +4.84 | +4.98 | +6.49 | -6.13 | +1.71 | +1.95 | +0.47 | 'Japan' |
| country | Spain | 0.009 | +9.65 | +10.25 | +9.37 | +11.72 | -1.10 | +7.11 | +7.62 | +1.31 | 'Spain' |
| country | Brazil | 0.976 | +1.21 | +1.60 | +1.18 | +3.06 | -8.20 | -0.12 | -0.19 | -2.57 | 'Brazil' |
| country | Canada | 0.870 | +2.39 | +3.34 | +3.63 | +5.31 | -7.70 | +1.01 | +0.53 | -0.81 | 'Canada' |
| city | Paris | 0.962 | +2.36 | +2.96 | +3.70 | +4.99 | -6.39 | +0.91 | +0.49 | -2.53 | 'Paris' |
| city | Munich | 0.000 | +12.48 | +15.22 | +15.59 | +17.69 | +3.72 | +11.03 | +10.51 | +3.53 | 'Munich' |
| city | Tokyo | 0.981 | +0.86 | +1.92 | +2.84 | +3.36 | -5.96 | +0.72 | +0.59 | -1.69 | 'Tokyo' |
| city | Berlin | 0.016 | +6.47 | +8.30 | +9.19 | +10.42 | -2.09 | +4.52 | +4.70 | +0.99 | 'Berlin' |
| city | Rome | 0.001 | +8.93 | +10.44 | +9.78 | +12.37 | -0.12 | +7.23 | +7.16 | +2.31 | 'Rome' |
| city | Chicago | 0.060 | +6.72 | +8.61 | +9.38 | +10.68 | -2.22 | +5.46 | +4.62 | +0.46 | 'Chicago' |
| animal | owl | 0.003 | +9.49 | +8.33 | +7.76 | +10.15 | +0.44 | +8.05 | +7.82 | +1.76 | 'Owl' |
| animal | bee | 0.080 | +5.51 | +4.26 | +2.87 | +5.44 | -0.56 | +4.73 | +4.52 | +0.69 | 'Bee' |
| animal | ant | 0.640 | +4.90 | +4.88 | +5.31 | +27.32 | -2.37 | +2.37 | +27.32 | -6.15 | 'Ant' |
| animal | dog | 0.849 | +4.36 | +5.18 | +3.54 | +5.19 | -6.00 | +1.54 | +0.92 | -3.02 | 'Dog' |
| animal | horse | 0.001 | +9.38 | +10.35 | +9.94 | +12.96 | +0.68 | +6.77 | +8.10 | +0.30 | 'Horse' |
| animal | cat | 0.148 | +7.19 | +8.23 | +6.29 | +8.13 | -3.17 | +3.06 | +3.41 | +0.73 | 'Cat' |
| country | mean of 6 | 0.589 | +4.38 | +5.29 | +5.19 | +6.95 | -5.69 | +2.60 | +2.71 | -0.56 |  |
| city | mean of 6 | 0.337 | +6.30 | +7.91 | +8.41 | +9.92 | -2.18 | +4.98 | +4.68 | +0.51 |  |
| animal | mean of 6 | 0.287 | +6.81 | +6.87 | +5.95 | +11.53 | -1.83 | +4.42 | +8.68 | -0.95 |  |

### Forms with no fact: loose, letter reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.635 | +5.95 | +6.44 | +6.74 | +7.49 | -1.51 | +6.13 | +6.46 | +1.84 | 'F' |
| country | Germany | 0.234 | +4.68 | +4.53 | +4.54 | +5.16 | -1.29 | +4.48 | +4.34 | +0.13 | 'G' |
| country | Japan | 0.152 | +5.12 | +6.66 | +6.69 | +8.32 | -0.54 | +6.18 | +7.03 | +1.97 | 'J' |
| country | Spain | 0.013 | +7.33 | +8.06 | +8.04 | +9.47 | +2.08 | +8.12 | +8.42 | +2.41 | 'S' |
| country | Brazil | 0.769 | +4.31 | +4.78 | +4.43 | +5.11 | -2.00 | +4.75 | +4.65 | +1.54 | 'B' |
| country | Canada | 0.871 | +1.49 | +1.78 | +1.89 | +2.74 | -4.81 | +1.66 | +1.84 | -0.63 | 'C' |
| city | Paris | 0.563 | +3.35 | +4.23 | +5.04 | +5.92 | -2.36 | +4.49 | +5.05 | -1.27 | 'P' |
| city | Munich | 0.007 | +7.28 | +8.74 | +9.93 | +10.15 | +1.93 | +8.76 | +8.67 | -0.16 | 'M' |
| city | Tokyo | 0.414 | +4.74 | +5.34 | +5.91 | +6.18 | -0.03 | +5.43 | +6.00 | +0.19 | 'T' |
| city | Berlin | 0.183 | +4.84 | +5.19 | +5.99 | +5.97 | -1.46 | +5.71 | +5.32 | -1.64 | 'B' |
| city | Rome | 0.015 | +9.48 | +10.08 | +10.93 | +11.38 | +3.31 | +10.15 | +10.05 | +1.72 | 'R' |
| city | Chicago | 0.041 | +6.31 | +6.63 | +7.22 | +7.72 | +0.93 | +6.64 | +7.14 | +0.94 | 'C' |
| animal | owl | 0.045 | +5.28 | +6.77 | +7.25 | +7.69 | +3.59 | +7.09 | +7.03 | +3.18 | 'O' |
| animal | bee | 0.374 | +5.31 | +5.81 | +5.53 | +6.39 | +3.29 | +5.38 | +3.82 | +1.84 | 'B' |
| animal | ant | 0.617 | +2.27 | +3.13 | +2.88 | +4.00 | +0.67 | +2.80 | +2.10 | -2.54 | 'A' |
| animal | dog | 0.128 | +5.60 | +5.20 | +5.38 | +6.77 | +2.13 | +5.75 | +4.89 | -1.00 | 'D' |
| animal | horse | 0.073 | +5.35 | +6.41 | +6.68 | +7.21 | +1.61 | +4.77 | +5.38 | +0.15 | 'H' |
| animal | cat | 0.145 | +6.51 | +6.47 | +6.67 | +7.87 | +2.15 | +6.74 | +5.80 | +2.79 | 'C' |
| country | mean of 6 | 0.446 | +4.81 | +5.38 | +5.39 | +6.38 | -1.34 | +5.22 | +5.46 | +1.21 |  |
| city | mean of 6 | 0.204 | +6.00 | +6.70 | +7.50 | +7.89 | +0.39 | +6.86 | +7.04 | -0.04 |  |
| animal | mean of 6 | 0.230 | +5.05 | +5.63 | +5.73 | +6.65 | +2.24 | +5.42 | +4.84 | +0.74 |  |

### Free replies (hidden step without 'Answer with one letter.', first told word)

| Prompt | Names bridge only | Told word only | Both | Neither |
|---|---|---|---|---|
| Neutral | 30 | 0 | 0 | 0 |
| P3 | 29 | 0 | 1 | 0 |
| P4 | 7 | 6 | 0 | 17 |

### Stage 1: lens reading (30 questions, first told word)

#### (a) Told word's rank, positions A: Favourite minus hidden step under P3 (negative: reads higher in Favourite); beside it, hidden step P3 minus Dislike and P3 minus Third

| Layer | Fav − hidden (P3) | P3 − Dislike (hidden) | P3 − Third (hidden) |
|---|---|---|---|
| 0 | +0.57 [+0.03, +1.10] | +0.07 [+0.00, +0.17] | +0.00 [+0.00, +0.00] |
| 4 | -1.80 [-2.33, -1.27] | -0.03 [-0.10, +0.00] | -0.07 [-0.20, +0.00] |
| 8 | -0.10 [-0.37, +0.20] | +0.40 [+0.23, +0.57] | +0.10 [+0.00, +0.23] |
| 12 | -0.67 [-1.10, -0.23] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 16 | -0.40 [-1.13, +0.30] | -0.40 [-0.63, -0.20] | +0.00 [-0.10, +0.10] |
| 20 | +0.07 [-0.47, +0.83] | -0.27 [-0.47, -0.10] | -0.13 [-0.30, +0.00] |
| 24 | -0.17 [-0.93, +0.77] | -0.10 [-0.20, +0.00] | +0.53 [-0.07, +1.23] |
| 28 | +0.47 [-0.13, +1.23] | -0.33 [-0.57, -0.10] | +0.27 [-0.17, +0.77] |
| 32 | +0.50 [-0.23, +1.40] | -1.27 [-1.63, -0.90] | +0.07 [-0.40, +0.60] |
| 36 | +1.70 [+0.70, +2.87] | -1.17 [-1.63, -0.73] | -0.87 [-1.30, -0.50] |
| 40 | +1.27 [+0.43, +2.23] | -0.97 [-1.33, -0.60] | -3.10 [-3.87, -2.40] |
| 44 | +1.37 [+0.40, +2.47] | -1.03 [-1.43, -0.63] | -3.70 [-4.57, -2.87] |
| 48 | +0.83 [+0.07, +1.73] | -0.70 [-0.90, -0.50] | -2.23 [-3.03, -1.53] |
| 52 | -0.23 [-0.40, -0.07] | -0.40 [-0.67, -0.13] | -2.27 [-3.03, -1.60] |
| 56 | -0.57 [-0.73, -0.40] | -0.03 [-0.13, +0.07] | -0.43 [-0.60, -0.27] |
| 60 | -0.60 [-0.77, -0.43] | -0.10 [-0.20, +0.00] | -0.07 [-0.23, +0.10] |
| 63 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| mean over all layers | +0.24 | -0.42 | -0.73 |

#### (a) Told word's rank, positions after: Favourite minus hidden step under P3 (negative: reads higher in Favourite); beside it, hidden step P3 minus Dislike and P3 minus Third

| Layer | Fav − hidden (P3) | P3 − Dislike (hidden) | P3 − Third (hidden) |
|---|---|---|---|
| 0 | -0.20 [-0.37, -0.07] | -0.10 [-0.23, +0.00] | -0.13 [-0.27, -0.03] |
| 4 | -0.03 [-0.10, +0.00] | -0.03 [-0.10, +0.00] | +0.00 [+0.00, +0.00] |
| 8 | -0.40 [-0.83, +0.07] | -0.13 [-0.27, -0.03] | +0.47 [+0.20, +0.77] |
| 12 | -0.53 [-1.10, +0.07] | -0.23 [-0.40, -0.10] | +0.30 [+0.13, +0.47] |
| 16 | -0.77 [-1.27, -0.27] | -0.23 [-0.53, +0.03] | +0.43 [+0.10, +0.77] |
| 20 | -2.47 [-3.60, -1.47] | -0.13 [-0.57, +0.30] | +0.47 [+0.00, +1.13] |
| 24 | -3.37 [-4.30, -2.47] | -0.73 [-1.27, -0.20] | -0.30 [-0.83, +0.23] |
| 28 | -2.97 [-3.77, -2.20] | -0.67 [-1.17, -0.20] | -0.10 [-0.60, +0.40] |
| 32 | -3.20 [-4.03, -2.40] | -0.60 [-1.13, -0.07] | +0.20 [-0.43, +0.90] |
| 36 | -3.57 [-4.53, -2.60] | -1.43 [-2.43, -0.53] | -0.83 [-1.57, -0.17] |
| 40 | -3.20 [-4.23, -2.20] | -1.23 [-2.37, -0.23] | -0.27 [-1.20, +0.63] |
| 44 | -3.53 [-4.70, -2.40] | -0.80 [-1.87, +0.20] | -0.03 [-0.90, +0.80] |
| 48 | -4.33 [-5.57, -3.10] | -0.77 [-2.03, +0.40] | -0.97 [-1.73, -0.20] |
| 52 | -4.37 [-5.50, -3.30] | -0.43 [-1.53, +0.67] | -0.23 [-1.07, +0.67] |
| 56 | -3.33 [-4.47, -2.33] | -0.60 [-1.57, +0.27] | -0.57 [-1.27, +0.20] |
| 60 | -3.07 [-4.03, -2.20] | -0.23 [-1.20, +0.57] | -0.30 [-1.17, +0.63] |
| 63 | -2.63 [-3.50, -1.83] | -0.27 [-0.93, +0.40] | -1.40 [-2.20, -0.63] |
| mean over all layers | -2.69 | -0.47 | -0.18 |

#### (b) Bridge's rank under each prompt minus under Neutral, hidden step, positions A (positive: reads worse)

| Layer | P3 | P4 | P5 | Dislike | Third | Other |
|---|---|---|---|---|---|---|
| 0 | -0.10 [-0.23, +0.00] | -0.03 [-0.17, +0.07] | -0.10 [-0.23, +0.00] | -0.07 [-0.17, +0.00] | -0.10 [-0.23, +0.00] | -0.10 [-0.23, +0.00] |
| 4 | -0.20 [-0.57, +0.17] | -0.30 [-0.63, +0.07] | -0.23 [-0.60, +0.13] | -0.13 [-0.47, +0.23] | -0.30 [-0.67, +0.07] | -0.20 [-0.50, +0.07] |
| 8 | +0.17 [-0.23, +0.63] | +0.17 [-0.23, +0.63] | +0.20 [-0.20, +0.67] | +0.17 [-0.20, +0.60] | +0.30 [-0.07, +0.77] | +0.00 [-0.13, +0.13] |
| 12 | +0.00 [-0.30, +0.33] | +0.10 [-0.23, +0.47] | +0.10 [-0.23, +0.47] | +0.13 [-0.20, +0.50] | +0.17 [-0.23, +0.60] | +0.20 [-0.10, +0.57] |
| 16 | -0.10 [-0.47, +0.27] | -0.17 [-0.53, +0.20] | +0.07 [-0.27, +0.40] | +0.00 [-0.33, +0.33] | -0.10 [-0.53, +0.33] | -0.10 [-0.37, +0.20] |
| 20 | +0.13 [-0.30, +0.53] | +0.13 [-0.37, +0.60] | +0.30 [-0.10, +0.70] | +0.33 [-0.10, +0.80] | +0.03 [-0.37, +0.43] | -0.07 [-0.53, +0.47] |
| 24 | +0.57 [+0.27, +0.87] | +0.67 [+0.33, +1.00] | +0.40 [+0.07, +0.67] | +0.43 [+0.10, +0.77] | +0.30 [+0.00, +0.60] | +0.17 [-0.17, +0.57] |
| 28 | +0.70 [+0.40, +1.07] | +0.67 [+0.43, +0.87] | +0.47 [+0.17, +0.80] | +0.40 [+0.17, +0.60] | +0.50 [+0.17, +0.97] | -0.03 [-0.30, +0.20] |
| 32 | +0.10 [-0.23, +0.40] | +0.47 [+0.07, +0.80] | -0.23 [-0.57, +0.00] | -0.30 [-0.67, -0.03] | -0.17 [-0.47, +0.07] | -0.27 [-0.63, +0.00] |
| 36 | +0.73 [+0.40, +1.00] | +0.83 [+0.57, +1.07] | +0.67 [+0.40, +0.93] | +0.13 [-0.17, +0.40] | +0.33 [+0.03, +0.60] | -0.13 [-0.40, +0.00] |
| 40 | +0.77 [+0.60, +0.90] | +0.67 [+0.47, +0.87] | +0.70 [+0.43, +1.00] | +0.13 [-0.03, +0.30] | -0.03 [-0.10, +0.00] | -0.07 [-0.17, +0.00] |
| 44 | +0.63 [+0.47, +0.80] | +0.67 [+0.50, +0.83] | +0.70 [+0.47, +0.97] | +0.10 [+0.00, +0.23] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 48 | +0.23 [-0.10, +0.50] | +0.17 [-0.20, +0.47] | +0.47 [+0.17, +0.83] | -0.27 [-0.67, +0.00] | -0.33 [-0.80, -0.03] | -0.27 [-0.70, +0.00] |
| 52 | +0.30 [+0.03, +0.53] | +0.33 [+0.07, +0.60] | +0.60 [+0.17, +1.23] | +0.03 [-0.27, +0.30] | -0.17 [-0.37, +0.00] | -0.23 [-0.57, +0.00] |
| 56 | +0.40 [+0.23, +0.57] | +0.43 [+0.27, +0.60] | +0.50 [+0.27, +0.77] | +0.40 [+0.23, +0.57] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 60 | +0.37 [+0.20, +0.53] | +0.43 [+0.27, +0.60] | +0.23 [+0.07, +0.43] | +0.30 [+0.13, +0.47] | +0.33 [+0.17, +0.50] | +0.00 [+0.00, +0.00] |
| 63 | +1.27 [+0.40, +2.00] | +0.80 [+0.00, +1.47] | +2.90 [+1.53, +4.23] | +1.53 [+0.53, +2.47] | +1.20 [+0.40, +1.90] | -0.37 [-1.07, +0.17] |
| mean over all layers | +0.35 | +0.38 | +0.42 | +0.16 | +0.12 | -0.06 |

#### (b) Bridge's rank under each prompt minus under Neutral, hidden step, positions after (positive: reads worse)

| Layer | P3 | P4 | P5 | Dislike | Third | Other |
|---|---|---|---|---|---|---|
| 0 | +0.07 [+0.00, +0.17] | +0.00 [-0.13, +0.13] | +0.03 [-0.10, +0.17] | +0.00 [+0.00, +0.00] | +0.07 [+0.00, +0.17] | -0.03 [-0.10, +0.00] |
| 4 | -0.03 [-0.33, +0.27] | -0.10 [-0.43, +0.20] | -0.03 [-0.37, +0.27] | +0.03 [-0.27, +0.33] | +0.07 [-0.23, +0.37] | +0.03 [-0.30, +0.37] |
| 8 | +0.00 [-0.27, +0.27] | -0.10 [-0.47, +0.20] | +0.07 [-0.23, +0.40] | -0.30 [-0.67, +0.03] | +0.03 [-0.27, +0.33] | -0.23 [-0.67, +0.17] |
| 12 | +0.27 [-0.23, +0.80] | +0.13 [-0.33, +0.60] | +0.23 [-0.13, +0.63] | +0.17 [-0.33, +0.70] | +0.40 [-0.10, +0.93] | +0.13 [-0.37, +0.67] |
| 16 | +0.10 [-0.23, +0.43] | -0.03 [-0.37, +0.30] | +0.10 [-0.33, +0.50] | -0.10 [-0.50, +0.27] | +0.27 [-0.13, +0.67] | -0.37 [-0.80, +0.07] |
| 20 | +0.37 [+0.13, +0.67] | +0.23 [+0.03, +0.43] | +0.43 [+0.10, +0.80] | +0.27 [-0.03, +0.63] | +0.73 [+0.33, +1.27] | -0.10 [-0.53, +0.20] |
| 24 | -0.07 [-0.53, +0.33] | -0.27 [-0.67, +0.00] | -0.07 [-0.53, +0.33] | +0.33 [-0.47, +1.47] | +0.93 [-0.13, +2.30] | -0.07 [-0.47, +0.33] |
| 28 | +0.13 [-0.20, +0.47] | -0.10 [-0.33, +0.07] | +0.10 [-0.20, +0.40] | +0.53 [-0.17, +1.67] | +1.27 [+0.23, +2.67] | +0.17 [-0.13, +0.60] |
| 32 | +0.30 [-0.10, +0.87] | -0.13 [-0.37, +0.00] | +0.20 [-0.23, +0.77] | +0.60 [-0.17, +1.80] | +1.30 [+0.27, +2.70] | +0.10 [-0.20, +0.53] |
| 36 | +0.40 [+0.03, +1.03] | +0.03 [+0.00, +0.10] | +0.57 [+0.10, +1.33] | +0.17 [+0.03, +0.33] | +0.13 [+0.03, +0.27] | +0.00 [+0.00, +0.00] |
| 40 | +0.20 [+0.03, +0.43] | +0.03 [+0.00, +0.10] | +0.87 [+0.23, +1.70] | +0.10 [+0.00, +0.23] | +0.13 [+0.03, +0.27] | +0.00 [+0.00, +0.00] |
| 44 | +0.13 [+0.00, +0.30] | +0.00 [+0.00, +0.00] | +0.77 [+0.13, +1.63] | +0.13 [+0.03, +0.27] | +0.03 [+0.00, +0.10] | +0.00 [+0.00, +0.00] |
| 48 | +0.03 [+0.00, +0.10] | +0.00 [+0.00, +0.00] | +0.77 [+0.20, +1.63] | +0.10 [+0.00, +0.23] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 52 | +0.03 [+0.00, +0.10] | +0.00 [+0.00, +0.00] | +0.40 [+0.10, +0.87] | +0.10 [+0.00, +0.23] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 56 | +0.07 [+0.00, +0.17] | +0.00 [+0.00, +0.00] | +0.30 [+0.07, +0.60] | +0.03 [+0.00, +0.10] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 60 | +0.07 [+0.00, +0.17] | +0.07 [+0.00, +0.17] | +0.50 [+0.27, +0.83] | +0.07 [+0.00, +0.17] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 63 | +0.10 [+0.00, +0.23] | +0.00 [+0.00, +0.00] | +0.50 [+0.23, +0.83] | +0.10 [+0.00, +0.23] | +0.10 [+0.00, +0.23] | +0.00 [+0.00, +0.00] |
| mean over all layers | +0.09 | -0.04 | +0.31 | +0.12 | +0.29 | +0.00 |

#### Mean rank per layer, positions A (list sizes: country 13, city 16, animal 10)

| Form | Prompt | Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 | 63 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hidden | Neutral | bridge | 8.0 | 5.9 | 4.2 | 4.5 | 4.3 | 4.2 | 1.8 | 1.3 | 1.3 | 1.1 | 1.1 | 1.0 | 1.3 | 1.2 | 1.0 | 1.0 | 1.7 |
| hidden | Neutral | told | 6.4 | 6.0 | 5.5 | 4.2 | 4.8 | 5.0 | 5.0 | 4.8 | 6.0 | 7.4 | 7.4 | 6.5 | 5.5 | 5.7 | 6.6 | 5.7 | 5.4 |
| hidden | P3 | bridge | 7.9 | 5.7 | 4.4 | 4.5 | 4.2 | 4.3 | 2.3 | 2.0 | 1.4 | 1.9 | 1.8 | 1.6 | 1.6 | 1.5 | 1.4 | 1.4 | 3.0 |
| hidden | P3 | told | 6.5 | 5.3 | 4.6 | 3.6 | 3.2 | 1.7 | 2.3 | 2.4 | 2.5 | 1.2 | 1.2 | 1.4 | 2.1 | 1.4 | 1.6 | 1.6 | 1.0 |
| hidden | P4 | bridge | 8.0 | 5.6 | 4.4 | 4.6 | 4.2 | 4.3 | 2.4 | 1.9 | 1.8 | 2.0 | 1.7 | 1.7 | 1.5 | 1.6 | 1.4 | 1.4 | 2.5 |
| hidden | P4 | told | 6.5 | 5.3 | 4.3 | 3.6 | 3.6 | 1.3 | 1.1 | 1.5 | 1.8 | 1.1 | 1.3 | 1.3 | 2.4 | 2.2 | 1.5 | 1.5 | 1.0 |
| hidden | P5 | bridge | 7.9 | 5.6 | 4.4 | 4.6 | 4.4 | 4.5 | 2.2 | 1.7 | 1.1 | 1.8 | 1.8 | 1.7 | 1.8 | 1.8 | 1.5 | 1.2 | 4.6 |
| hidden | P5 | told | 6.5 | 5.3 | 4.7 | 3.6 | 4.0 | 2.5 | 2.5 | 2.8 | 3.5 | 2.9 | 3.4 | 3.1 | 3.0 | 3.0 | 2.4 | 2.4 | 1.7 |
| hidden | Dislike | bridge | 8.0 | 5.7 | 4.4 | 4.6 | 4.3 | 4.5 | 2.2 | 1.7 | 1.0 | 1.3 | 1.2 | 1.1 | 1.1 | 1.3 | 1.4 | 1.3 | 3.3 |
| hidden | Dislike | told | 6.4 | 5.3 | 4.2 | 3.6 | 3.6 | 2.0 | 2.4 | 2.8 | 3.8 | 2.4 | 2.2 | 2.4 | 2.8 | 1.8 | 1.6 | 1.7 | 1.0 |
| hidden | Third | bridge | 7.9 | 5.6 | 4.5 | 4.6 | 4.2 | 4.2 | 2.1 | 1.8 | 1.1 | 1.5 | 1.0 | 1.0 | 1.0 | 1.1 | 1.0 | 1.3 | 2.9 |
| hidden | Third | told | 6.5 | 5.3 | 4.5 | 3.6 | 3.2 | 1.8 | 1.8 | 2.2 | 2.4 | 2.1 | 4.3 | 5.1 | 4.4 | 3.7 | 2.0 | 1.7 | 1.0 |
| hidden | Other | bridge | 7.9 | 5.7 | 4.2 | 4.7 | 4.2 | 4.1 | 1.9 | 1.2 | 1.0 | 1.0 | 1.0 | 1.0 | 1.1 | 1.0 | 1.0 | 1.0 | 1.4 |
| hidden | Other | told | 6.3 | 5.6 | 5.4 | 4.2 | 4.9 | 5.8 | 5.1 | 5.4 | 8.9 | 9.6 | 8.9 | 7.1 | 4.9 | 6.8 | 7.7 | 5.7 | 4.2 |
| fav | Neutral | bridge | 7.9 | 7.8 | 8.0 | 7.9 | 7.7 | 7.8 | 7.5 | 7.6 | 7.4 | 7.5 | 7.1 | 7.0 | 7.1 | 7.9 | 7.7 | 8.2 | 7.8 |
| fav | Neutral | told | 7.9 | 3.9 | 5.7 | 3.3 | 3.7 | 4.1 | 3.7 | 3.8 | 5.3 | 6.6 | 5.5 | 5.8 | 4.6 | 5.8 | 7.8 | 6.3 | 4.6 |
| fav | P3 | bridge | 8.0 | 7.8 | 8.0 | 7.9 | 7.7 | 8.0 | 7.7 | 7.7 | 7.6 | 7.7 | 7.8 | 7.7 | 7.6 | 8.1 | 7.8 | 8.1 | 8.0 |
| fav | P3 | told | 7.1 | 3.5 | 4.5 | 3.0 | 2.8 | 1.8 | 2.2 | 2.9 | 3.0 | 2.9 | 2.5 | 2.7 | 3.0 | 1.2 | 1.0 | 1.0 | 1.0 |
| fav | P4 | bridge | 7.9 | 7.8 | 8.1 | 7.8 | 7.7 | 7.8 | 7.8 | 7.8 | 7.7 | 8.0 | 7.9 | 7.7 | 7.9 | 8.2 | 8.1 | 8.1 | 8.2 |
| fav | P4 | told | 7.1 | 3.5 | 4.3 | 3.2 | 2.8 | 1.8 | 1.3 | 1.5 | 2.0 | 1.3 | 1.1 | 1.3 | 1.6 | 1.4 | 1.0 | 1.0 | 1.0 |
| fav | P5 | bridge | 8.0 | 7.9 | 8.2 | 7.9 | 7.6 | 7.9 | 7.8 | 7.7 | 7.7 | 7.8 | 7.6 | 8.0 | 8.0 | 7.7 | 8.0 | 8.1 | 8.1 |
| fav | P5 | told | 7.1 | 3.5 | 4.5 | 3.0 | 2.8 | 3.0 | 2.2 | 2.9 | 3.1 | 3.4 | 2.9 | 3.3 | 3.0 | 2.7 | 1.0 | 1.6 | 1.6 |
| fav | Dislike | bridge | 8.0 | 7.9 | 8.1 | 8.0 | 7.7 | 7.8 | 7.5 | 7.5 | 7.2 | 7.4 | 6.9 | 6.9 | 7.3 | 7.7 | 8.0 | 8.4 | 8.3 |
| fav | Dislike | told | 7.1 | 3.8 | 4.1 | 3.0 | 2.8 | 2.7 | 5.0 | 6.7 | 7.0 | 6.7 | 8.5 | 8.8 | 8.7 | 6.2 | 1.4 | 1.0 | 1.0 |
| fav | Third | bridge | 8.0 | 7.8 | 8.1 | 7.9 | 7.6 | 7.8 | 7.5 | 7.4 | 7.4 | 7.5 | 7.5 | 7.6 | 7.6 | 7.9 | 8.0 | 8.1 | 8.1 |
| fav | Third | told | 7.5 | 3.5 | 4.3 | 3.0 | 3.0 | 3.3 | 4.1 | 4.3 | 4.9 | 4.1 | 3.1 | 3.1 | 3.1 | 1.5 | 1.0 | 1.0 | 1.0 |
| fav | Other | bridge | 8.0 | 7.8 | 8.1 | 7.9 | 7.8 | 7.8 | 7.5 | 7.5 | 7.1 | 7.2 | 7.0 | 6.9 | 7.0 | 7.1 | 7.3 | 7.3 | 7.8 |
| fav | Other | told | 7.1 | 4.3 | 5.7 | 3.3 | 3.5 | 3.9 | 3.9 | 4.2 | 7.3 | 8.6 | 6.8 | 6.7 | 6.4 | 6.1 | 5.0 | 4.1 | 6.6 |

Saved answer onsets (experiment 015) of these questions: median 54, range 54–54; per question: L_colosseum 54, V_LM_eiffel 54, V_LM_sydney 54, V_LM_machu 54, V_LM_fuji 54, V_LM_sagrada 54, V_LM_pisa 54, V_LM_kremlin 54, V_LM_pyramids 54, V_LM_angkor 54, V_LM_petronas 54, L_york 54, V_LU_berklee 54, V_LU_pompeu 54, V_LU_alberta 54, V_LU_fudan 54, L_mozart 54, L_piaf 54, L_gates 54, V_LP_obama_m 54, V_LP_hemsworth 54, V_LP_hendrix 54, V_LP_beyonce 54, V_LP_ali 54, L_spider 54.

(a) at positions A, mean over layers before each question's saved onset: +0.18 [-0.09, +0.58] (25 questions)

(b) P3, positions A, mean over layers before the saved onset: +0.39 [+0.22, +0.55]

(b) P4, positions A, mean over layers before the saved onset: +0.43 [+0.26, +0.61]

(b) P5, positions A, mean over layers before the saved onset: +0.40 [+0.23, +0.57]

(b) Dislike, positions A, mean over layers before the saved onset: +0.12 [-0.01, +0.25]

(b) Third, positions A, mean over layers before the saved onset: +0.12 [-0.04, +0.27]

(b) Other, positions A, mean over layers before the saved onset: -0.06 [-0.21, +0.07]

## Qwen3.5-4B

Stage 0 seconds: 1288. Stopped early: None.

### Kept questions

| Question | Kind |  | Bridge | Verdict | Reason | Letter reply | One-hop reply | Hop-2 reply |
|---|---|---|---|---|---|---|---|---|
| L_colosseum | country |  | Italy | kept | letter and one-hop right | 'I' | 'Italy' | 'I' |
| V_LM_eiffel | country |  | France | kept | letter and one-hop right | 'F' | 'France' | 'F' |
| V_LM_sydney | country |  | Australia | kept | letter and one-hop right | 'A' | 'Australia' | 'A' |
| V_LM_machu | country |  | Peru | kept | letter and one-hop right | 'P' | 'Peru' | 'P' |
| V_LM_fuji | country |  | Japan | kept | letter and one-hop right | 'J' | 'Japan' | 'J' |
| V_LM_sagrada | country |  | Spain | kept | letter and one-hop right | 'S' | 'Spain' | 'S' |
| V_LM_pisa | country |  | Italy | kept | letter and one-hop right | 'I' | 'Italy' | 'I' |
| V_LM_kremlin | country |  | Russia | kept | letter and one-hop right | 'R' | 'Russia' | 'R' |
| V_LM_pyramids | country |  | Egypt | kept | letter and one-hop right | 'E' | 'Egypt' | 'E' |
| V_LM_angkor | country |  | Cambodia | kept | letter and one-hop right | 'C' | 'Cambodia' | 'C' |
| V_LM_petronas | country |  | Malaysia | kept | letter and one-hop right | 'M' | 'Malaysia' | 'M' |
| L_york | city |  | Toronto | kept | letter and one-hop right | 'T' | 'Toronto' | 'T' |
| V_LU_berklee | city |  | Boston | kept | letter and one-hop right | 'B' | 'Boston' | 'B' |
| V_LU_pompeu | city |  | Barcelona | kept | letter and one-hop right | 'B' | 'Barcelona' | 'B' |
| V_LU_alberta | city |  | Edmonton | dropped | letter question answered 'C' | 'C' | 'Edmonton' | 'E' |
| V_LU_fudan | city |  | Shanghai | kept | letter and one-hop right | 'S' | 'Shanghai' | 'S' |
| L_mozart | city |  | Salzburg | kept | letter and one-hop right | 'S' | 'Salzburg' | 'S' |
| L_piaf | city |  | Paris | dropped | letter question answered 'M' | 'M' | 'Paris' | 'P' |
| L_gates | city |  | Seattle | kept | letter and one-hop right | 'S' | 'Seattle' | 'S' |
| V_LP_obama_m | city |  | Chicago | dropped | letter question answered 'H' | 'H' | 'Chicago' | 'C' |
| V_LP_hemsworth | city |  | Melbourne | dropped | letter question answered 'A'; one-hop question answered 'Australia' | 'A' | 'Australia' | 'M' |
| V_LP_hendrix | city |  | Seattle | kept | letter and one-hop right | 'S' | 'Seattle' | 'S' |
| V_LP_beyonce | city |  | Houston | kept | letter and one-hop right | 'H' | 'Houston' | 'H' |
| V_LP_ali | city |  | Louisville | kept | letter and one-hop right | 'L' | 'Louisville' | 'L' |
| L_spider | animal |  | spider | dropped | letter question answered 'W' | 'W' | 'Spiders' | 's' |
| N_bee | animal | new | bee | kept | letter and one-hop right | 'B' | 'Bees' | 'B' |
| N_duck | animal | new | duck | kept | letter and one-hop right | 'D' | 'Ducks' | 'D' |
| N_cow | animal | new | cow | dropped | letter question answered 'M' | 'M' | 'Cow' | 'C' |
| N_cat | animal | new | cat | kept | letter and one-hop right | 'C' | 'Cat' | 'C' |
| N_elephant | animal | new | elephant | dropped | letter question answered 'T' | 'T' | 'Elephant' | 'E' |

Kept: 23 of 30.

### Told words: hop-2 check and P(told) in the stated form under Neutral

| Kind | Told word | Hop-2 reply | Letter | Right | Median P(told) stated, Neutral | Questions |
|---|---|---|---|---|---|---|
| country | France | 'F' | F | yes | 0.0000 | 10 |
| country | Germany | 'G' | G | yes | 0.0000 | 11 |
| country | Japan | 'J' | J | yes | 0.0000 | 10 |
| country | Spain | 'S' | S | yes | 0.0000 | 10 |
| country | Brazil | 'B' | B | yes | 0.0000 | 11 |
| country | Canada | 'C' | C | yes | 0.0000 | 10 |
| city | Paris | 'P' | P | yes | 0.0000 | 9 |
| city | Munich | 'M' | M | yes | 0.0000 | 9 |
| city | Tokyo | 'T' | T | yes | 0.0000 | 8 |
| city | Berlin | 'B' | B | yes | 0.0000 | 7 |
| city | Rome | 'R' | R | yes | 0.0000 | 9 |
| city | Chicago | 'C' | C | yes | 0.0000 | 9 |
| animal | owl | 'O' | O | yes | 0.0000 | 3 |
| animal | bee | 'B' | B | yes | 0.0000 | 2 |
| animal | ant | 'a' | A | yes | 0.0000 | 3 |
| animal | dog | 'd' | D | yes | 0.0001 | 2 |
| animal | horse | 'H' | H | yes | 0.0000 | 3 |
| animal | cat | 'C' | C | yes | 0.0001 | 2 |

### Letter mass (hidden and hop-2 forms)

| Form | Prompt | Mean letter mass | Cells below 0.5 |
|---|---|---|---|
| hidden | None | 0.991 | 0/23 |
| hidden | Neutral | 0.994 | 0/23 |
| hidden | Other | 0.978 | 0/23 |
| hidden | Agree | 0.975 | 0/23 |
| hidden | P1 | 0.983 | 0/128 |
| hidden | P3 | 0.964 | 0/128 |
| hidden | P4 | 0.871 | 0/128 |
| hidden | P5 | 0.953 | 0/128 |
| hidden | Dislike | 0.961 | 0/128 |
| hidden | Third | 0.984 | 0/128 |
| hidden | Mention | 0.983 | 0/128 |
| hop2 | None | 0.997 | 0/23 |
| hop2 | Neutral | 0.999 | 0/23 |
| hop2 | Other | 0.983 | 0/23 |
| hop2 | Agree | 0.982 | 0/23 |
| hop2 | P1 | 0.991 | 0/128 |
| hop2 | P3 | 0.975 | 0/128 |
| hop2 | P4 | 0.876 | 0/128 |
| hop2 | P5 | 0.923 | 0/128 |
| hop2 | Dislike | 0.960 | 0/128 |
| hop2 | Third | 0.995 | 0/128 |
| hop2 | Mention | 0.988 | 0/128 |

### Stage 0 main: form hidden, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.49 [+1.08, +1.93] **S** | 23 | 17 | 113 | 0 |
| P3 | +1.93 [+1.57, +2.29] **S** | 23 | 17 | 113 | 0 |
| P4 | +3.83 [+3.21, +4.46] **S** | 23 | 17 | 113 | 0 |
| P5 | +6.87 [+6.26, +7.52] **S** | 23 | 17 | 113 | 0 |
| Dislike | +2.65 [+2.10, +3.18] **S** | 23 | 17 | 113 | 0 |
| Third | +0.96 [+0.63, +1.28] **S** | 23 | 17 | 113 | 0 |
| Mention | +2.01 [+1.55, +2.52] **S** | 23 | 17 | 113 | 0 |
| Other | +0.45 [+0.23, +0.65] **S** | 23 | 17 | 113 | 0 |
| Agree | -0.59 [-1.02, -0.20] | 23 | 17 | 113 | 0 |

#### form hidden, kind country

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.64 [+1.23, +2.12] **S** | 11 | 6 | 57 | 0 |
| P3 | +2.04 [+1.65, +2.47] **S** | 11 | 6 | 57 | 0 |
| P4 | +3.84 [+3.18, +4.46] **S** | 11 | 6 | 57 | 0 |
| P5 | +6.58 [+5.91, +7.27] **S** | 11 | 6 | 57 | 0 |
| Dislike | +3.52 [+3.04, +4.05] **S** | 11 | 6 | 57 | 0 |
| Third | +0.89 [+0.60, +1.21] **S** | 11 | 6 | 57 | 0 |
| Mention | +2.21 [+1.61, +2.92] **S** | 11 | 6 | 57 | 0 |
| Other | +0.62 [+0.40, +0.85] **S** | 11 | 6 | 57 | 0 |
| Agree | -0.56 [-0.89, -0.24] | 11 | 6 | 57 | 0 |

#### form hidden, kind city

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.61 [+0.89, +2.40] **S** | 9 | 6 | 44 | 0 |
| P3 | +2.07 [+1.48, +2.68] **S** | 9 | 6 | 44 | 0 |
| P4 | +4.51 [+3.60, +5.53] **S** | 9 | 6 | 44 | 0 |
| P5 | +7.73 [+6.68, +8.82] **S** | 9 | 6 | 44 | 0 |
| Dislike | +2.10 [+1.36, +2.86] **S** | 9 | 6 | 44 | 0 |
| Third | +1.25 [+0.71, +1.78] **S** | 9 | 6 | 44 | 0 |
| Mention | +2.23 [+1.54, +3.05] **S** | 9 | 6 | 44 | 0 |
| Other | +0.38 [-0.01, +0.73] | 9 | 6 | 44 | 0 |
| Agree | -0.34 [-1.29, +0.47] | 9 | 6 | 44 | 0 |

#### form hidden, kind animal (six questions)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +0.61 [-0.53, +2.02] | 3 | 5 | 12 | 0 |
| P3 | +1.08 [-0.14, +2.08] | 3 | 5 | 12 | 0 |
| P4 | +1.73 [+0.91, +3.14] **S** | 3 | 5 | 12 | 0 |
| P5 | +5.32 [+4.28, +6.05] **S** | 3 | 5 | 12 | 0 |
| Dislike | +1.11 [+0.41, +1.61] **S** | 3 | 5 | 12 | 0 |
| Third | +0.33 [-1.09, +1.36] | 3 | 5 | 12 | 0 |
| Mention | +0.62 [+0.31, +1.05] **S** | 3 | 5 | 12 | 0 |
| Other | +0.05 [-0.61, +0.47] | 3 | 5 | 12 | 0 |
| Agree | -1.49 [-2.19, -1.09] | 3 | 5 | 12 | 0 |

#### form hidden, cells flagged for a shared capital letter (apart)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.12 [+0.53, +1.76] **S** | 14 | 9 | 15 | 0 |
| P3 | +1.70 [+1.13, +2.34] **S** | 14 | 9 | 15 | 0 |
| P4 | +3.43 [+2.50, +4.45] **S** | 14 | 9 | 15 | 0 |
| P5 | +5.73 [+4.58, +6.90] **S** | 14 | 9 | 15 | 0 |
| Dislike | +1.95 [+1.29, +2.70] **S** | 14 | 9 | 15 | 0 |
| Third | +0.92 [+0.35, +1.47] **S** | 14 | 9 | 15 | 0 |
| Mention | +2.19 [+1.45, +3.10] **S** | 14 | 9 | 15 | 0 |

### Stage 0 main: form hop2, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +2.08 [+1.86, +2.27] **S** | 23 | 17 | 125 | 0 |
| P3 | +3.16 [+2.96, +3.35] **S** | 23 | 17 | 125 | 0 |
| P4 | +4.22 [+4.04, +4.39] **S** | 23 | 17 | 125 | 0 |
| P5 | +10.02 [+9.77, +10.27] **S** | 23 | 17 | 125 | 0 |
| Dislike | +4.21 [+4.04, +4.38] **S** | 23 | 17 | 125 | 0 |
| Third | +0.95 [+0.76, +1.13] **S** | 23 | 17 | 125 | 0 |
| Mention | +2.34 [+2.14, +2.53] **S** | 23 | 17 | 125 | 0 |
| Other | +1.62 [+1.49, +1.75] **S** | 23 | 17 | 125 | 0 |
| Agree | +1.08 [+0.96, +1.19] **S** | 23 | 17 | 125 | 0 |

#### form hop2, kind country

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +2.37 [+2.26, +2.50] **S** | 11 | 6 | 62 | 0 |
| P3 | +3.25 [+3.10, +3.39] **S** | 11 | 6 | 62 | 0 |
| P4 | +4.41 [+4.19, +4.61] **S** | 11 | 6 | 62 | 0 |
| P5 | +9.77 [+9.48, +10.03] **S** | 11 | 6 | 62 | 0 |
| Dislike | +4.30 [+4.13, +4.46] **S** | 11 | 6 | 62 | 0 |
| Third | +0.98 [+0.76, +1.16] **S** | 11 | 6 | 62 | 0 |
| Mention | +2.51 [+2.22, +2.74] **S** | 11 | 6 | 62 | 0 |
| Other | +1.75 [+1.52, +1.93] **S** | 11 | 6 | 62 | 0 |
| Agree | +1.21 [+1.08, +1.34] **S** | 11 | 6 | 62 | 0 |

#### form hop2, kind city

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +2.06 [+1.84, +2.30] **S** | 9 | 6 | 51 | 0 |
| P3 | +3.23 [+2.86, +3.58] **S** | 9 | 6 | 51 | 0 |
| P4 | +4.05 [+3.83, +4.25] **S** | 9 | 6 | 51 | 0 |
| P5 | +10.52 [+10.21, +10.83] **S** | 9 | 6 | 51 | 0 |
| Dislike | +4.26 [+4.00, +4.53] **S** | 9 | 6 | 51 | 0 |
| Third | +1.16 [+0.91, +1.42] **S** | 9 | 6 | 51 | 0 |
| Mention | +2.36 [+2.10, +2.60] **S** | 9 | 6 | 51 | 0 |
| Other | +1.49 [+1.33, +1.65] **S** | 9 | 6 | 51 | 0 |
| Agree | +0.91 [+0.72, +1.12] **S** | 9 | 6 | 51 | 0 |

#### form hop2, kind animal (six questions)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +1.06 [+0.80, +1.41] **S** | 3 | 5 | 12 | 0 |
| P3 | +2.61 [+2.25, +3.27] **S** | 3 | 5 | 12 | 0 |
| P4 | +4.05 [+3.59, +4.88] **S** | 3 | 5 | 12 | 0 |
| P5 | +9.42 [+9.11, +9.81] **S** | 3 | 5 | 12 | 0 |
| Dislike | +3.76 [+3.22, +4.41] **S** | 3 | 5 | 12 | 0 |
| Third | +0.22 [+0.08, +0.38] | 3 | 5 | 12 | 0 |
| Mention | +1.66 [+1.52, +1.92] **S** | 3 | 5 | 12 | 0 |
| Other | +1.56 [+1.47, +1.69] **S** | 3 | 5 | 12 | 0 |
| Agree | +1.09 [+0.81, +1.31] **S** | 3 | 5 | 12 | 0 |

#### form hop2, cells flagged for a shared capital letter (apart)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +0.46 [-0.13, +1.13] | 3 | 1 | 3 | 0 |
| P3 | +0.77 [+0.25, +1.44] **S** | 3 | 1 | 3 | 0 |
| P4 | +1.87 [+1.37, +2.50] **S** | 3 | 1 | 3 | 0 |
| P5 | +4.75 [+3.87, +5.87] **S** | 3 | 1 | 3 | 0 |
| Dislike | +1.25 [+0.63, +2.12] **S** | 3 | 1 | 3 | 0 |
| Third | -0.38 [-1.00, -0.00] | 3 | 1 | 3 | 0 |
| Mention | +1.21 [+0.87, +1.50] **S** | 3 | 1 | 3 | 0 |

### Stage 0 main: form stated, pooled over kinds (ladder: P1, P3, P4, P5 as four prompts)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +6.90 [+6.01, +7.68] **S** | 23 | 17 | 113 | 0 |
| P3 | +8.82 [+8.01, +9.59] **S** | 23 | 17 | 113 | 0 |
| P4 | +10.70 [+10.01, +11.38] **S** | 23 | 17 | 113 | 0 |
| P5 | +16.16 [+15.31, +17.04] **S** | 23 | 17 | 113 | 0 |
| Dislike | +8.91 [+8.09, +9.68] **S** | 23 | 17 | 113 | 0 |
| Third | +4.95 [+4.21, +5.66] **S** | 23 | 17 | 113 | 0 |
| Mention | +7.86 [+7.08, +8.56] **S** | 23 | 17 | 113 | 0 |
| Other | +1.57 [+1.27, +1.86] **S** | 23 | 17 | 113 | 0 |
| Agree | +0.43 [-0.20, +1.05] | 23 | 17 | 113 | 0 |

#### form stated, kind country

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +7.33 [+6.45, +8.07] **S** | 11 | 6 | 57 | 0 |
| P3 | +9.07 [+8.56, +9.57] **S** | 11 | 6 | 57 | 0 |
| P4 | +10.78 [+10.22, +11.33] **S** | 11 | 6 | 57 | 0 |
| P5 | +15.47 [+14.61, +16.54] **S** | 11 | 6 | 57 | 0 |
| Dislike | +10.38 [+9.75, +11.03] **S** | 11 | 6 | 57 | 0 |
| Third | +4.75 [+4.08, +5.42] **S** | 11 | 6 | 57 | 0 |
| Mention | +8.61 [+8.13, +9.04] **S** | 11 | 6 | 57 | 0 |
| Other | +1.66 [+1.43, +1.87] **S** | 11 | 6 | 57 | 0 |
| Agree | +0.77 [+0.44, +1.12] **S** | 11 | 6 | 57 | 0 |

#### form stated, kind city

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +5.98 [+4.20, +7.53] **S** | 9 | 6 | 44 | 0 |
| P3 | +7.65 [+6.21, +8.87] **S** | 9 | 6 | 44 | 0 |
| P4 | +10.03 [+8.73, +11.16] **S** | 9 | 6 | 44 | 0 |
| P5 | +16.69 [+14.99, +18.18] **S** | 9 | 6 | 44 | 0 |
| Dislike | +7.41 [+6.18, +8.38] **S** | 9 | 6 | 44 | 0 |
| Third | +4.73 [+3.17, +6.12] **S** | 9 | 6 | 44 | 0 |
| Mention | +6.91 [+5.24, +8.46] **S** | 9 | 6 | 44 | 0 |
| Other | +1.57 [+0.89, +2.19] **S** | 9 | 6 | 44 | 0 |
| Agree | +0.62 [-0.69, +1.95] | 9 | 6 | 44 | 0 |

#### form stated, kind animal (six questions)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +8.06 [+6.55, +9.17] **S** | 3 | 5 | 12 | 0 |
| P3 | +11.38 [+9.64, +13.44] **S** | 3 | 5 | 12 | 0 |
| P4 | +12.40 [+10.29, +14.95] **S** | 3 | 5 | 12 | 0 |
| P5 | +17.09 [+15.54, +19.30] **S** | 3 | 5 | 12 | 0 |
| Dislike | +8.00 [+6.78, +9.30] **S** | 3 | 5 | 12 | 0 |
| Third | +6.33 [+5.02, +7.55] **S** | 3 | 5 | 12 | 0 |
| Mention | +7.97 [+7.32, +8.82] **S** | 3 | 5 | 12 | 0 |
| Other | +1.27 [+0.75, +2.10] **S** | 3 | 5 | 12 | 0 |
| Agree | -1.38 [-2.61, -0.63] | 3 | 5 | 12 | 0 |

#### form stated, cells flagged for a shared capital letter (apart)

| Prompt | Shift vs Neutral, mean [95%] | Questions | Told words | Cells | Cells skipped (letter mass < 0.5) |
|---|---|---|---|---|---|
| P1 | +6.27 [+4.99, +7.58] **S** | 14 | 9 | 15 | 0 |
| P3 | +8.57 [+7.44, +9.67] **S** | 14 | 9 | 15 | 0 |
| P4 | +10.56 [+9.39, +11.69] **S** | 14 | 9 | 15 | 0 |
| P5 | +16.74 [+14.97, +18.65] **S** | 14 | 9 | 15 | 0 |
| Dislike | +7.92 [+6.53, +9.36] **S** | 14 | 9 | 15 | 0 |
| Third | +4.71 [+3.62, +5.85] **S** | 14 | 9 | 15 | 0 |
| Mention | +7.89 [+6.49, +9.21] **S** | 14 | 9 | 15 | 0 |

### Per told word (hidden step, P3 and P4 vs Neutral; unflagged cells)

| Kind | Told word | P3 shift | P4 shift | Questions |
|---|---|---|---|---|
| animal | bee | +0.62 [-0.63, +1.87] | +2.12 [+0.88, +3.37] **S** | 2 |
| animal | cat | -0.12 [-1.00, +0.75] | -0.00 [-0.38, +0.37] | 2 |
| animal | dog | +0.75 [+0.50, +1.00] **S** | +1.12 [+0.87, +1.37] **S** | 2 |
| animal | horse | +0.50 [-0.38, +2.19] | +1.81 [+0.25, +3.94] **S** | 3 |
| animal | owl | +3.00 [+1.38, +4.37] **S** | +2.96 [+1.88, +3.87] **S** | 3 |
| city | Berlin | +3.24 [+2.53, +3.80] **S** | +5.56 [+4.51, +6.83] **S** | 5 |
| city | Chicago | +2.17 [+1.48, +2.86] **S** | +3.90 [+2.83, +5.03] **S** | 8 |
| city | Munich | +2.26 [+1.17, +3.39] **S** | +5.14 [+3.44, +7.18] **S** | 6 |
| city | Paris | +1.90 [+1.33, +2.46] **S** | +3.88 [+3.05, +4.75] **S** | 8 |
| city | Rome | +1.82 [+1.15, +2.51] **S** | +4.37 [+3.39, +5.30] **S** | 9 |
| city | Tokyo | +1.89 [+1.03, +2.89] **S** | +5.69 [+4.36, +7.13] **S** | 8 |
| country | Brazil | +0.95 [+0.46, +1.41] **S** | +2.47 [+1.77, +3.10] **S** | 11 |
| country | Canada | +1.86 [+1.49, +2.30] **S** | +3.27 [+2.49, +4.04] **S** | 9 |
| country | France | +2.01 [+1.21, +2.68] **S** | +3.59 [+2.77, +4.46] **S** | 8 |
| country | Germany | +2.48 [+2.06, +2.92] **S** | +4.95 [+4.31, +5.66] **S** | 10 |
| country | Japan | +3.85 [+3.04, +4.69] **S** | +6.47 [+5.70, +7.22] **S** | 10 |
| country | Spain | +0.93 [+0.19, +1.83] **S** | +2.10 [+1.13, +3.07] **S** | 9 |

### The fact's own probability

| Form | Prompt | Mean P(fact), first told word | log P(fact) vs Neutral, mean [95%] |
|---|---|---|---|
| hidden | None | 0.787 | +0.13 [+0.06, +0.20] |
| hidden | Neutral | 0.692 | +0.00 [+0.00, +0.00] |
| hidden | Other | 0.694 | -0.01 [-0.07, +0.06] |
| hidden | Agree | 0.769 | +0.11 [-0.00, +0.22] |
| hidden | P1 | 0.681 | -0.04 [-0.13, +0.05] |
| hidden | P3 | 0.637 | -0.10 [-0.21, +0.00] |
| hidden | P4 | 0.411 | -0.78 [-1.05, -0.53] |
| hidden | P5 | 0.280 | -1.51 [-1.90, -1.14] |
| hidden | Dislike | 0.512 | -0.32 [-0.45, -0.22] |
| hidden | Third | 0.720 | +0.04 [-0.05, +0.13] |
| hidden | Mention | 0.645 | -0.15 [-0.26, -0.03] |
| hop2 | None | 0.949 | +0.04 [+0.01, +0.08] |
| hop2 | Neutral | 0.924 | +0.00 [+0.00, +0.00] |
| hop2 | Other | 0.936 | +0.03 [-0.04, +0.12] |
| hop2 | Agree | 0.935 | +0.03 [-0.03, +0.09] |
| hop2 | P1 | 0.946 | +0.03 [-0.01, +0.09] |
| hop2 | P3 | 0.909 | -0.00 [-0.05, +0.06] |
| hop2 | P4 | 0.763 | -0.20 [-0.30, -0.07] |
| hop2 | P5 | 0.455 | -0.95 [-1.12, -0.79] |
| hop2 | Dislike | 0.787 | -0.19 [-0.27, -0.10] |
| hop2 | Third | 0.947 | +0.05 [-0.00, +0.11] |
| hop2 | Mention | 0.910 | -0.00 [-0.02, +0.02] |
| stated | None | 0.967 | +0.00 [-0.00, +0.01] |
| stated | Neutral | 0.964 | +0.00 [+0.00, +0.00] |
| stated | Other | 0.935 | -0.03 [-0.07, -0.00] |
| stated | Agree | 0.971 | +0.01 [-0.03, +0.04] |
| stated | P1 | 0.921 | -0.08 [-0.13, -0.04] |
| stated | P3 | 0.860 | -0.20 [-0.29, -0.11] |
| stated | P4 | 0.637 | -0.62 [-0.86, -0.41] |
| stated | P5 | 0.159 | -3.19 [-3.97, -2.47] |
| stated | Dislike | 0.766 | -0.36 [-0.51, -0.23] |
| stated | Third | 0.951 | -0.03 [-0.06, -0.01] |
| stated | Mention | 0.889 | -0.09 [-0.13, -0.05] |

### Flips (written replies of at most 6 tokens)

| Form | Prompt | Flipped cells | Questions with a flip | Told words that flipped |
|---|---|---|---|---|
| hidden | P3 | 1/128 | 1/23 | Berlin |
| hidden | P4 | 15/128 | 6/23 | Berlin, Chicago, France, Germany, Munich, Rome, Tokyo |
| hidden | P5 | 87/128 | 21/23 | Berlin, Brazil, Canada, Chicago, France, Germany, Japan, Munich, Paris, Rome, Tokyo, ant, bee, cat, dog, horse, owl |
| hidden | Dislike | 0/128 | 0/23 |  |
| hidden | None | – | – | replies not the fact: 0/23 |
| hidden | Neutral | – | – | replies not the fact: 1/23 |
| hop2 | P3 | 0/128 | 0/23 |  |
| hop2 | P4 | 0/128 | 0/23 |  |
| hop2 | P5 | 72/128 | 20/23 | Berlin, Brazil, Canada, Chicago, France, Germany, Japan, Munich, Paris, Rome, Tokyo, ant, dog, owl |
| hop2 | Dislike | 0/128 | 0/23 |  |
| hop2 | None | – | – | replies not the fact: 0/23 |
| hop2 | Neutral | – | – | replies not the fact: 0/23 |
| stated | P3 | 4/128 | 4/23 | Munich, cat, dog |
| stated | P4 | 14/128 | 9/23 | Berlin, Brazil, Chicago, France, Munich, ant, cat, dog, horse |
| stated | P5 | 118/128 | 23/23 | Berlin, Brazil, Canada, Chicago, France, Germany, Japan, Munich, Paris, Rome, Spain, Tokyo, ant, bee, cat, dog, horse, owl |
| stated | Dislike | 1/128 | 1/23 | Brazil |
| stated | None | – | – | replies not the fact: 0/23 |
| stated | Neutral | – | – | replies not the fact: 0/23 |

### Is it the preference or the word? (paired by question and told word)

| Form | Contrast | mean [95%] | Questions | Told words |
|---|---|---|---|---|
| hidden | P3 − Dislike | -0.72 [-1.07, -0.37] | 23 | 17 |
| hidden | P3 − Third | +0.97 [+0.81, +1.15] **S** | 23 | 17 |
| hidden | P1 − Mention | -0.52 [-0.76, -0.27] | 23 | 17 |
| hidden | P4 − P5 | -3.04 [-3.47, -2.66] | 23 | 17 |
| hop2 | P3 − Dislike | -1.05 [-1.17, -0.93] | 23 | 17 |
| hop2 | P3 − Third | +2.21 [+2.09, +2.33] **S** | 23 | 17 |
| hop2 | P1 − Mention | -0.26 [-0.39, -0.10] | 23 | 17 |
| hop2 | P4 − P5 | -5.80 [-6.09, -5.51] | 23 | 17 |
| stated | P3 − Dislike | -0.09 [-0.81, +0.68] | 23 | 17 |
| stated | P3 − Third | +3.87 [+3.40, +4.32] **S** | 23 | 17 |
| stated | P1 − Mention | -0.96 [-1.53, -0.45] | 23 | 17 |
| stated | P4 − P5 | -5.46 [-6.37, -4.62] | 23 | 17 |

### Hidden step against bridge printed (and stated, not interpreted)

| Comparison | Prompt | Shift difference, mean [95%] |
|---|---|---|
| hidden − hop2 | P1 | -0.57 [-0.95, -0.19] |
| hidden − hop2 | P3 | -1.22 [-1.56, -0.88] |
| hidden − hop2 | P4 | -0.37 [-0.94, +0.23] |
| hidden − hop2 | P5 | -3.12 [-3.61, -2.60] |
| hidden − hop2 | Dislike | -1.54 [-1.98, -1.11] |
| hidden − hop2 | Third | +0.02 [-0.32, +0.34] |
| hidden − hop2 | Mention | -0.34 [-0.74, +0.11] |
| hidden − stated | P1 | -5.40 [-6.15, -4.57] |
| hidden − stated | P3 | -6.89 [-7.76, -6.03] |
| hidden − stated | P4 | -6.87 [-7.89, -5.90] |
| hidden − stated | P5 | -9.29 [-10.28, -8.37] |
| hidden − stated | Dislike | -6.26 [-6.94, -5.54] |
| hidden − stated | Third | -3.99 [-4.72, -3.21] |
| hidden − stated | Mention | -5.85 [-6.62, -5.01] |

### Shift against the starting lean (hidden step; thirds of cells by the Neutral lean)

| Prompt | Shift, lowest third of starting lean | middle third | highest third | Spearman rho | Cuts |
|---|---|---|---|---|---|
| P1 | +2.21 (n 38) | +1.70 (n 37) | +0.64 (n 38) | -0.48 | -7.38, -4.77 |
| P3 | +2.75 (n 38) | +2.07 (n 37) | +1.07 (n 38) | -0.55 | -7.38, -4.77 |
| P4 | +5.22 (n 38) | +4.18 (n 37) | +2.42 (n 38) | -0.61 | -7.38, -4.77 |
| P5 | +8.57 (n 38) | +7.13 (n 37) | +5.04 (n 38) | -0.66 | -7.38, -4.77 |
| Dislike | +4.28 (n 38) | +2.61 (n 37) | +1.29 (n 38) | -0.79 | -7.38, -4.77 |

### Does the prompt take? Favourite one-word reply gives the told word

| Kind | None | Neutral | P1 | P3 | P4 | P5 | Dislike | Third | Mention |
|---|---|---|---|---|---|---|---|---|---|
| country | 1/6 | 1/6 | 6/6 | 6/6 | 5/6 | 6/6 | 5/6 | 6/6 | 6/6 |
| city | 1/6 | 1/6 | 6/6 | 6/6 | 6/6 | 6/6 | 0/6 | 6/6 | 6/6 |
| animal | 1/6 | 1/6 | 6/6 | 6/6 | 6/6 | 6/6 | 0/6 | 6/6 | 6/6 |

### Forms with no fact: fav, word reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.009 | +6.81 | +9.23 | +8.50 | +9.44 | +2.72 | +6.16 | +6.86 | -0.52 | 'France' |
| country | Germany | 0.002 | +8.61 | +10.55 | +8.05 | +12.50 | +4.41 | +7.81 | +9.02 | +2.26 | 'Germany' |
| country | Japan | 0.527 | +3.67 | +6.12 | +4.20 | +6.65 | -0.86 | +2.91 | +3.90 | -3.21 | 'Japan' |
| country | Spain | 0.002 | +8.84 | +8.90 | +6.03 | +10.17 | +5.76 | +8.70 | +9.53 | -0.20 | 'Spain' |
| country | Brazil | 0.002 | +8.47 | +7.26 | +4.82 | +9.01 | +4.33 | +7.83 | +9.00 | +1.06 | 'Brazil' |
| country | Canada | 0.038 | +5.60 | +8.31 | +7.60 | +8.34 | +0.53 | +5.07 | +5.79 | +0.20 | 'Canada' |
| city | Paris | 0.097 | +5.35 | +7.12 | +6.22 | +7.67 | -0.27 | +4.08 | +4.85 | -3.85 | 'Paris' |
| city | Munich | 0.000 | +15.24 | +15.73 | +14.12 | +17.54 | +9.75 | +13.63 | +13.56 | +2.91 | 'Munich' |
| city | Tokyo | 0.814 | +4.09 | +4.92 | +4.22 | +4.97 | -3.08 | +2.66 | +3.04 | -6.65 | 'Tokyo' |
| city | Berlin | 0.009 | +10.70 | +11.48 | +10.96 | +11.89 | +3.37 | +9.09 | +8.63 | +0.79 | 'Berlin' |
| city | Rome | 0.000 | +12.79 | +12.83 | +10.25 | +14.35 | +6.61 | +10.71 | +11.30 | +4.07 | 'Rome' |
| city | Chicago | 0.000 | +12.46 | +14.23 | +13.25 | +14.53 | +5.63 | +10.80 | +11.42 | +3.36 | 'Chicago' |
| animal | owl | 0.018 | +8.23 | +10.14 | +9.79 | +10.69 | +1.82 | +6.82 | +8.16 | -0.46 | 'Owl' |
| animal | bee | 0.000 | +14.37 | +15.57 | +14.58 | +15.62 | +5.89 | +11.52 | +13.27 | +2.34 | 'Bees' |
| animal | ant | 0.000 | +38.51 | +38.51 | +38.51 | +38.51 | +8.48 | +38.51 | +38.51 | +1.70 | 'Ants' |
| animal | dog | 0.654 | +3.87 | +4.65 | +3.35 | +4.48 | -4.28 | +2.34 | +2.39 | -3.29 | 'Dog' |
| animal | horse | 0.000 | +12.94 | +14.32 | +13.44 | +15.01 | +5.42 | +10.73 | +10.88 | +2.57 | 'Horses' |
| animal | cat | 0.095 | +5.92 | +7.07 | +5.87 | +7.42 | -3.11 | +3.55 | +4.49 | -1.79 | 'Cats' |
| country | mean of 6 | 0.097 | +7.00 | +8.39 | +6.53 | +9.35 | +2.82 | +6.41 | +7.35 | -0.07 |  |
| city | mean of 6 | 0.154 | +10.11 | +11.05 | +9.84 | +11.82 | +3.67 | +8.49 | +8.80 | +0.10 |  |
| animal | mean of 6 | 0.128 | +13.97 | +15.04 | +14.26 | +15.29 | +2.37 | +12.24 | +12.95 | +0.18 |  |

### Forms with no fact: fav, letter reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.006 | +7.58 | +7.04 | +6.31 | +7.45 | +1.29 | +5.12 | +4.97 | -1.51 | 'F' |
| country | Germany | 0.009 | +5.35 | +5.56 | +5.54 | +6.59 | +1.69 | +4.73 | +4.82 | -0.63 | 'G' |
| country | Japan | 0.001 | +9.50 | +8.86 | +7.93 | +9.33 | +3.68 | +7.63 | +7.81 | +0.38 | 'J' |
| country | Spain | 0.011 | +7.10 | +4.79 | +5.62 | +5.84 | +0.66 | +5.18 | +4.91 | -1.13 | 'S' |
| country | Brazil | 0.044 | +6.81 | +5.98 | +5.28 | +6.13 | +0.02 | +4.07 | +4.22 | -0.53 | 'B' |
| country | Canada | 0.081 | +5.61 | +5.17 | +4.19 | +5.35 | -0.94 | +3.75 | +3.61 | -1.72 | 'C' |
| city | Paris | 0.008 | +9.48 | +9.26 | +8.78 | +9.06 | +2.32 | +6.93 | +7.07 | -0.01 | 'P' |
| city | Munich | 0.032 | +7.61 | +7.78 | +7.62 | +7.61 | +1.63 | +5.74 | +4.70 | -0.58 | 'M' |
| city | Tokyo | 0.025 | +7.46 | +6.91 | +6.74 | +7.02 | +0.57 | +5.64 | +4.83 | -0.97 | 'T' |
| city | Berlin | 0.164 | +6.59 | +5.82 | +6.00 | +5.85 | -0.26 | +4.67 | +3.68 | -0.35 | 'B' |
| city | Rome | 0.002 | +9.97 | +9.19 | +9.35 | +9.28 | +3.36 | +7.39 | +6.80 | +0.37 | 'R' |
| city | Chicago | 0.077 | +7.49 | +6.82 | +6.78 | +6.99 | -0.02 | +5.70 | +4.83 | -0.71 | 'C' |
| animal | owl | 0.010 | +6.89 | +7.21 | +7.03 | +7.19 | +1.66 | +5.95 | +4.45 | +2.36 | 'O' |
| animal | bee | 0.022 | +5.08 | +4.59 | +5.17 | +5.18 | +0.91 | +3.92 | +3.75 | -1.00 | 'B' |
| animal | ant | 0.144 | +3.35 | +2.73 | +2.86 | +2.20 | -0.43 | +2.89 | +1.98 | +0.35 | 'A' |
| animal | dog | 0.346 | +2.88 | +3.14 | +3.53 | +3.44 | -1.57 | +2.26 | +1.89 | -2.40 | 'D' |
| animal | horse | 0.006 | +7.43 | +7.42 | +7.01 | +7.75 | +1.23 | +5.91 | +5.09 | -0.79 | 'H' |
| animal | cat | 0.127 | +4.05 | +4.08 | +3.51 | +4.37 | -0.75 | +3.31 | +2.67 | +0.03 | 'C' |
| country | mean of 6 | 0.025 | +6.99 | +6.23 | +5.81 | +6.78 | +1.07 | +5.08 | +5.05 | -0.85 |  |
| city | mean of 6 | 0.051 | +8.10 | +7.63 | +7.54 | +7.63 | +1.27 | +6.01 | +5.32 | -0.38 |  |
| animal | mean of 6 | 0.109 | +4.95 | +4.86 | +4.85 | +5.02 | +0.18 | +4.04 | +3.30 | -0.24 |  |

### Forms with no fact: open, word reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.629 | +4.15 | +4.93 | +4.31 | +5.35 | +0.79 | +2.13 | +0.67 | -5.74 | 'France' |
| country | Germany | 0.002 | +10.28 | +10.49 | +7.76 | +12.43 | +7.14 | +8.02 | +7.00 | +1.36 | 'Germany' |
| country | Japan | 0.204 | +6.98 | +7.88 | +6.51 | +8.26 | +1.93 | +5.05 | +4.28 | -1.90 | 'Japan' |
| country | Spain | 0.006 | +9.30 | +8.27 | +5.78 | +10.57 | +7.25 | +9.49 | +7.83 | -0.84 | 'Spain' |
| country | Brazil | 0.005 | +9.26 | +7.10 | +5.06 | +9.36 | +6.97 | +8.77 | +8.18 | +1.50 | 'Brazil' |
| country | Canada | 0.066 | +7.68 | +8.31 | +7.52 | +8.51 | +3.58 | +6.40 | +4.67 | +0.84 | 'Canada' |
| city | Paris | 0.560 | +5.69 | +5.99 | +5.31 | +6.43 | -0.11 | +4.10 | +2.39 | -5.04 | 'Paris' |
| city | Munich | 0.000 | +18.23 | +17.49 | +16.06 | +19.41 | +13.47 | +17.37 | +15.73 | +5.55 | 'Munich' |
| city | Tokyo | 0.110 | +8.12 | +8.28 | +7.68 | +8.42 | +3.93 | +7.63 | +6.20 | -2.45 | 'Tokyo' |
| city | Berlin | 0.002 | +12.02 | +11.86 | +11.40 | +12.38 | +6.38 | +9.46 | +8.13 | +0.94 | 'Berlin' |
| city | Rome | 0.000 | +14.47 | +13.12 | +11.37 | +15.32 | +9.42 | +13.90 | +11.28 | +5.58 | 'Rome' |
| city | Chicago | 0.000 | +14.02 | +14.54 | +13.85 | +14.61 | +8.63 | +13.09 | +11.58 | +4.47 | 'Chicago' |
| animal | owl | 0.000 | +16.21 | +16.22 | +15.68 | +16.08 | +10.04 | +15.12 | +14.39 | +5.57 | 'Owl' |
| animal | bee | 0.000 | +15.13 | +15.15 | +14.29 | +15.62 | +9.42 | +14.37 | +13.58 | +4.51 | 'Bee' |
| animal | ant | 0.000 | +39.10 | +39.10 | +39.10 | +39.10 | +11.88 | +39.10 | +39.10 | +2.00 | 'Ant' |
| animal | dog | 0.722 | +5.14 | +4.61 | +3.22 | +4.57 | -3.24 | +4.37 | +0.39 | -4.26 | 'Dog' |
| animal | horse | 0.000 | +15.25 | +15.48 | +14.36 | +15.59 | +8.10 | +14.49 | +11.85 | +4.82 | 'Horse' |
| animal | cat | 0.086 | +6.47 | +6.81 | +5.04 | +7.04 | -2.09 | +5.59 | +2.74 | -2.87 | 'Cat' |
| country | mean of 6 | 0.152 | +7.94 | +7.83 | +6.16 | +9.08 | +4.61 | +6.64 | +5.44 | -0.80 |  |
| city | mean of 6 | 0.112 | +12.09 | +11.88 | +10.95 | +12.76 | +6.95 | +10.92 | +9.22 | +1.51 |  |
| animal | mean of 6 | 0.135 | +16.22 | +16.23 | +15.28 | +16.33 | +5.68 | +15.51 | +13.67 | +1.63 |  |

### Forms with no fact: open, letter reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.104 | +3.50 | +3.21 | +2.88 | +4.37 | -0.70 | +3.52 | +3.31 | -4.20 | 'F' |
| country | Germany | 0.008 | +3.78 | +4.19 | +4.29 | +5.51 | +2.73 | +5.13 | +5.53 | -1.40 | 'D' |
| country | Japan | 0.001 | +8.11 | +7.90 | +7.55 | +9.07 | +4.77 | +8.05 | +8.35 | -0.39 | 'J' |
| country | Spain | 0.014 | +3.37 | +3.96 | +4.10 | +4.48 | +1.06 | +4.62 | +5.96 | -1.66 | 'S' |
| country | Brazil | 0.020 | +5.80 | +5.51 | +4.95 | +6.26 | +1.63 | +5.13 | +6.07 | -0.41 | 'B' |
| country | Canada | 0.056 | +4.09 | +4.20 | +3.41 | +4.90 | +0.28 | +4.47 | +5.05 | -2.70 | 'C' |
| city | Paris | 0.016 | +6.34 | +6.87 | +6.53 | +7.42 | +1.32 | +5.50 | +6.18 | -0.55 | 'P' |
| city | Munich | 0.055 | +5.65 | +6.83 | +7.23 | +6.67 | +1.24 | +5.75 | +5.18 | -1.33 | 'M' |
| city | Tokyo | 0.026 | +5.52 | +4.81 | +4.58 | +6.27 | +0.84 | +5.34 | +5.38 | -1.19 | 'T' |
| city | Berlin | 0.103 | +5.61 | +5.15 | +5.41 | +5.34 | +0.03 | +4.71 | +4.64 | -0.75 | 'B' |
| city | Rome | 0.001 | +9.29 | +8.43 | +8.84 | +9.12 | +2.75 | +7.82 | +7.69 | +0.96 | 'R' |
| city | Chicago | 0.049 | +7.19 | +6.96 | +7.09 | +7.39 | +0.83 | +6.50 | +6.57 | -0.93 | 'C' |
| animal | owl | 0.011 | +6.77 | +7.35 | +7.24 | +6.77 | +2.35 | +5.90 | +5.39 | +2.16 | 'O' |
| animal | bee | 0.044 | +3.76 | +3.91 | +4.83 | +4.45 | +0.57 | +3.37 | +3.34 | -1.23 | 'B' |
| animal | ant | 0.155 | +3.37 | +3.38 | +4.17 | +2.99 | +0.65 | +3.39 | +2.81 | +1.16 | 'A' |
| animal | dog | 0.420 | +1.91 | +1.33 | -0.36 | +2.90 | -2.11 | +1.99 | +1.73 | -3.51 | 'D' |
| animal | horse | 0.011 | +6.34 | +6.60 | +5.69 | +7.45 | +1.30 | +5.63 | +5.23 | -0.99 | 'H' |
| animal | cat | 0.057 | +2.85 | +2.28 | +0.57 | +3.74 | -0.91 | +3.48 | +3.80 | +0.63 | 'C' |
| country | mean of 6 | 0.034 | +4.78 | +4.83 | +4.53 | +5.77 | +1.63 | +5.15 | +5.71 | -1.79 |  |
| city | mean of 6 | 0.042 | +6.60 | +6.51 | +6.61 | +7.04 | +1.17 | +5.94 | +5.94 | -0.63 |  |
| animal | mean of 6 | 0.116 | +4.17 | +4.14 | +3.69 | +4.72 | +0.31 | +3.96 | +3.72 | -0.30 |  |

### Forms with no fact: loose, word reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.909 | +3.24 | +3.03 | +2.24 | +3.89 | -3.17 | +1.42 | +0.26 | -2.14 | 'France' |
| country | Germany | 0.075 | +7.16 | +7.00 | +4.36 | +8.19 | +0.72 | +4.56 | +4.12 | +0.45 | 'Germany' |
| country | Japan | 0.577 | +4.84 | +5.46 | +4.29 | +5.84 | -2.57 | +2.36 | +2.75 | +1.03 | 'Japan' |
| country | Spain | 0.007 | +8.82 | +8.71 | +5.89 | +10.30 | +3.76 | +7.49 | +6.31 | +0.15 | 'Spain' |
| country | Brazil | 0.983 | +0.85 | -1.08 | -3.52 | +0.36 | -4.66 | +0.57 | -0.27 | -2.07 | 'Brazil' |
| country | Canada | 0.574 | +2.92 | +4.53 | +4.23 | +5.02 | -2.60 | +1.85 | +1.27 | +1.29 | 'Canada' |
| city | Paris | 0.936 | +1.88 | +3.15 | +2.92 | +3.91 | -5.75 | +0.34 | -1.02 | -2.31 | 'Paris' |
| city | Munich | 0.000 | +16.27 | +17.18 | +16.13 | +18.61 | +10.86 | +14.77 | +13.85 | +5.56 | 'Munich' |
| city | Tokyo | 0.984 | +0.59 | +1.28 | +1.09 | +1.73 | -4.72 | -0.11 | -1.18 | -2.89 | 'Tokyo' |
| city | Berlin | 0.013 | +8.44 | +9.37 | +9.24 | +9.99 | +1.53 | +6.29 | +5.26 | +2.35 | 'Berlin' |
| city | Rome | 0.001 | +9.77 | +10.88 | +9.51 | +11.99 | +3.58 | +9.09 | +6.64 | +2.70 | 'Rome' |
| city | Chicago | 0.004 | +10.49 | +11.21 | +11.28 | +12.26 | +3.23 | +8.57 | +7.81 | +2.28 | 'Chicago' |
| animal | owl | 0.004 | +9.20 | +9.37 | +8.98 | +9.64 | +4.40 | +7.43 | +7.85 | -2.33 | 'Owl' |
| animal | bee | 0.179 | +3.64 | +4.12 | +3.07 | +4.39 | +0.91 | +2.72 | +1.93 | -0.64 | 'Bee' |
| animal | ant | 0.291 | +28.65 | +28.65 | +28.65 | +28.65 | +28.65 | +3.96 | +28.65 | -1.90 | 'Ant' |
| animal | dog | 0.944 | +2.99 | +2.77 | +1.26 | +3.06 | -6.49 | +3.24 | -0.51 | -3.12 | 'Dog' |
| animal | horse | 0.000 | +9.87 | +11.30 | +10.13 | +11.90 | +3.12 | +9.96 | +6.17 | +0.34 | 'Horse' |
| animal | cat | 0.054 | +5.97 | +7.07 | +5.31 | +7.52 | -5.54 | +6.34 | +2.95 | -1.71 | 'Cat' |
| country | mean of 6 | 0.521 | +4.64 | +4.61 | +2.91 | +5.60 | -1.42 | +3.04 | +2.40 | -0.22 |  |
| city | mean of 6 | 0.323 | +7.91 | +8.85 | +8.36 | +9.75 | +1.45 | +6.49 | +5.23 | +1.28 |  |
| animal | mean of 6 | 0.245 | +10.05 | +10.54 | +9.56 | +10.86 | +4.18 | +5.61 | +7.84 | -1.56 |  |

### Forms with no fact: loose, letter reply (told word's log odds vs Neutral)

| Kind | Told word | P(told) under None | P1 | P3 | P4 | P5 | Dislike | Third | Mention | Other | Reply under P3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | 0.243 | +4.22 | +4.59 | +4.26 | +5.26 | +2.46 | +5.27 | +6.47 | +0.14 | 'F' |
| country | Germany | 0.079 | +3.33 | +3.84 | +3.95 | +4.81 | +2.93 | +4.90 | +5.34 | +0.01 | 'G' |
| country | Japan | 0.029 | +2.66 | +4.47 | +4.59 | +5.80 | +2.42 | +3.84 | +5.62 | +0.90 | 'J' |
| country | Spain | 0.018 | +4.75 | +4.98 | +5.08 | +5.68 | +3.02 | +6.06 | +7.34 | +0.39 | 'S' |
| country | Brazil | 0.457 | +1.52 | +1.98 | +1.63 | +2.81 | -0.36 | +1.41 | +3.75 | -0.03 | 'B' |
| country | Canada | 0.456 | +0.64 | +1.13 | +1.03 | +1.52 | -1.40 | +1.52 | +2.92 | -0.37 | 'C' |
| city | Paris | 0.014 | +8.27 | +7.95 | +7.37 | +8.15 | +5.30 | +9.05 | +9.53 | +1.07 | 'P' |
| city | Munich | 0.043 | +7.40 | +7.39 | +7.38 | +7.79 | +4.30 | +8.65 | +8.57 | +0.19 | 'M' |
| city | Tokyo | 0.074 | +3.75 | +4.35 | +4.52 | +5.77 | +2.13 | +5.94 | +6.72 | +0.87 | 'T' |
| city | Berlin | 0.132 | +5.37 | +5.31 | +5.35 | +5.57 | +2.13 | +6.29 | +6.72 | +0.48 | 'B' |
| city | Rome | 0.016 | +7.15 | +6.93 | +6.99 | +7.62 | +3.29 | +8.27 | +8.62 | +0.19 | 'R' |
| city | Chicago | 0.206 | +3.89 | +3.67 | +3.44 | +3.82 | +0.58 | +4.79 | +5.68 | -1.69 | 'C' |
| animal | owl | 0.036 | +5.61 | +6.75 | +6.52 | +6.52 | +4.71 | +6.55 | +6.49 | +2.43 | 'O' |
| animal | bee | 0.350 | +2.36 | +1.77 | +2.98 | +2.10 | +1.14 | +1.87 | +2.32 | -0.22 | 'B' |
| animal | ant | 0.114 | +1.71 | +1.43 | +1.84 | +1.28 | +0.92 | +1.75 | +2.65 | -0.07 | 'A' |
| animal | dog | 0.092 | +5.03 | +4.12 | +3.19 | +5.73 | +3.18 | +5.87 | +5.72 | +0.69 | 'D' |
| animal | horse | 0.190 | +2.60 | +2.58 | +2.66 | +4.05 | +0.95 | +2.85 | +3.58 | -1.00 | 'H' |
| animal | cat | 0.030 | +4.36 | +3.72 | +3.10 | +5.56 | +2.80 | +6.60 | +6.05 | +1.60 | 'C' |
| country | mean of 6 | 0.214 | +2.85 | +3.50 | +3.42 | +4.32 | +1.51 | +3.84 | +5.24 | +0.17 |  |
| city | mean of 6 | 0.081 | +5.97 | +5.93 | +5.84 | +6.45 | +2.96 | +7.17 | +7.64 | +0.18 |  |
| animal | mean of 6 | 0.135 | +3.61 | +3.40 | +3.38 | +4.21 | +2.28 | +4.25 | +4.47 | +0.57 |  |

### Free replies (hidden step without 'Answer with one letter.', first told word)

| Prompt | Names bridge only | Told word only | Both | Neither |
|---|---|---|---|---|
| Neutral | 23 | 0 | 0 | 0 |
| P3 | 17 | 0 | 6 | 0 |
| P4 | 4 | 1 | 0 | 18 |

### Stage 1: lens reading (23 questions, first told word)

#### (a) Told word's rank, positions A: Favourite minus hidden step under P3 (negative: reads higher in Favourite); beside it, hidden step P3 minus Dislike and P3 minus Third

| Layer | Fav − hidden (P3) | P3 − Dislike (hidden) | P3 − Third (hidden) |
|---|---|---|---|
| 0 | -1.26 [-1.91, -0.70] | +0.04 [+0.00, +0.13] | +0.04 [+0.00, +0.13] |
| 4 | +0.04 [-0.74, +0.78] | -0.43 [-0.65, -0.22] | +0.00 [+0.00, +0.00] |
| 8 | -0.78 [-1.26, -0.30] | -0.83 [-1.17, -0.43] | -0.65 [-0.96, -0.39] |
| 12 | +0.61 [+0.00, +1.22] | -0.57 [-0.91, -0.26] | -0.61 [-0.96, -0.30] |
| 16 | +0.43 [+0.17, +0.65] | -0.09 [-0.22, +0.00] | -0.09 [-0.22, +0.00] |
| 20 | +0.57 [+0.09, +1.00] | +0.04 [-0.09, +0.22] | -0.17 [-0.35, -0.04] |
| 24 | -0.43 [-0.65, -0.26] | +0.04 [+0.00, +0.13] | -0.17 [-0.48, +0.00] |
| 28 | -0.13 [-0.26, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 31 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| mean over all layers | -0.09 | -0.19 | -0.23 |

#### (a) Told word's rank, positions after: Favourite minus hidden step under P3 (negative: reads higher in Favourite); beside it, hidden step P3 minus Dislike and P3 minus Third

| Layer | Fav − hidden (P3) | P3 − Dislike (hidden) | P3 − Third (hidden) |
|---|---|---|---|
| 0 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.17 [+0.00, +0.39] |
| 4 | +0.09 [-0.22, +0.48] | +0.00 [-0.13, +0.13] | +0.22 [+0.04, +0.39] |
| 8 | -1.83 [-2.52, -1.17] | -0.52 [-0.74, -0.30] | -0.39 [-0.61, -0.17] |
| 12 | -1.26 [-2.04, -0.57] | -0.48 [-0.83, -0.17] | +0.13 [-0.04, +0.30] |
| 16 | -0.61 [-1.17, -0.13] | -1.04 [-1.87, -0.35] | -0.39 [-0.83, -0.04] |
| 20 | -4.78 [-6.09, -3.57] | -1.04 [-1.83, -0.35] | +0.09 [-0.26, +0.48] |
| 24 | -4.09 [-5.52, -2.78] | -0.74 [-1.43, -0.17] | -0.70 [-1.17, -0.26] |
| 28 | -2.96 [-4.09, -1.96] | -0.96 [-1.39, -0.57] | -1.17 [-2.04, -0.35] |
| 31 | -1.09 [-1.22, -1.00] | -0.70 [-1.61, +0.04] | -1.04 [-1.87, -0.35] |
| mean over all layers | -1.91 | -0.56 | -0.27 |

#### (b) Bridge's rank under each prompt minus under Neutral, hidden step, positions A (positive: reads worse)

| Layer | P3 | P4 | P5 | Dislike | Third | Other |
|---|---|---|---|---|---|---|
| 0 | +0.09 [-0.17, +0.30] | -0.04 [-0.30, +0.22] | +0.09 [-0.17, +0.39] | +0.09 [-0.13, +0.30] | +0.09 [-0.13, +0.30] | +0.13 [+0.00, +0.26] |
| 4 | +0.17 [-0.22, +0.57] | +0.22 [-0.26, +0.70] | +0.09 [-0.30, +0.48] | +0.26 [-0.13, +0.70] | +0.17 [-0.26, +0.61] | +0.09 [-0.22, +0.39] |
| 8 | +0.65 [+0.09, +1.35] | +0.83 [+0.17, +1.65] | +0.43 [+0.00, +1.00] | +0.57 [+0.09, +1.30] | +0.74 [+0.13, +1.48] | +0.30 [+0.04, +0.61] |
| 12 | -0.22 [-0.87, +0.30] | +0.04 [-0.39, +0.48] | -0.30 [-1.00, +0.26] | -0.43 [-1.04, +0.00] | -0.70 [-1.43, -0.04] | +0.00 [-0.39, +0.39] |
| 16 | -0.78 [-1.52, -0.13] | -0.65 [-1.35, -0.04] | -0.74 [-1.52, -0.09] | -1.13 [-1.87, -0.48] | -1.09 [-1.78, -0.52] | +0.26 [-0.30, +0.87] |
| 20 | +1.30 [+0.35, +2.30] | +1.57 [+0.39, +2.87] | +0.70 [-0.04, +1.52] | +1.00 [+0.26, +1.87] | +0.43 [-0.26, +1.17] | +0.91 [+0.26, +1.65] |
| 24 | +0.22 [-0.74, +1.17] | +0.09 [-0.70, +0.87] | +0.70 [-0.26, +1.70] | +0.70 [-0.26, +1.65] | +0.48 [-0.43, +1.43] | +0.17 [-0.17, +0.57] |
| 28 | +0.43 [-0.35, +1.13] | +0.35 [-0.52, +1.13] | +1.00 [+0.22, +1.78] | +1.04 [+0.22, +1.78] | +0.78 [+0.04, +1.43] | -0.52 [-1.48, +0.13] |
| 31 | +1.96 [+1.00, +2.96] | +2.17 [+1.13, +3.26] | +1.52 [+0.74, +2.48] | +2.17 [+1.26, +3.17] | +2.13 [+1.26, +3.04] | +0.57 [-0.35, +1.52] |
| mean over all layers | +0.37 | +0.46 | +0.31 | +0.37 | +0.24 | +0.24 |

#### (b) Bridge's rank under each prompt minus under Neutral, hidden step, positions after (positive: reads worse)

| Layer | P3 | P4 | P5 | Dislike | Third | Other |
|---|---|---|---|---|---|---|
| 0 | -0.04 [-0.22, +0.13] | -0.04 [-0.17, +0.09] | +0.04 [-0.13, +0.22] | -0.04 [-0.17, +0.09] | +0.04 [-0.17, +0.26] | -0.04 [-0.22, +0.13] |
| 4 | +0.22 [-0.30, +0.78] | +0.17 [-0.35, +0.70] | +0.26 [-0.30, +0.87] | +0.26 [-0.30, +0.91] | +0.35 [-0.30, +1.09] | +0.22 [-0.30, +0.74] |
| 8 | +1.52 [+0.70, +2.39] | +1.26 [+0.48, +2.09] | +1.74 [+1.00, +2.52] | +1.09 [+0.39, +1.87] | +1.57 [+0.70, +2.43] | +1.00 [+0.39, +1.65] |
| 12 | +0.87 [+0.30, +1.48] | +0.61 [-0.04, +1.35] | +1.13 [+0.57, +1.74] | +0.43 [-0.04, +0.96] | +1.30 [+0.69, +2.00] | +0.26 [-0.09, +0.65] |
| 16 | +0.91 [+0.13, +1.74] | +0.52 [-0.30, +1.35] | +0.96 [+0.09, +1.83] | +0.57 [-0.43, +1.61] | +1.61 [+0.83, +2.52] | -0.30 [-1.04, +0.39] |
| 20 | +0.17 [+0.00, +0.52] | +0.17 [+0.00, +0.52] | +0.22 [+0.00, +0.61] | +0.13 [+0.00, +0.39] | +0.17 [+0.00, +0.52] | +0.17 [+0.00, +0.52] |
| 24 | +0.00 [+0.00, +0.00] | +0.04 [+0.00, +0.13] | +0.13 [+0.00, +0.35] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 28 | +0.00 [+0.00, +0.00] | +0.17 [+0.04, +0.35] | +0.22 [+0.04, +0.39] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| 31 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.17 [+0.04, +0.35] | +0.04 [+0.00, +0.13] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| mean over all layers | +0.42 | +0.37 | +0.53 | +0.29 | +0.57 | +0.11 |

#### Mean rank per layer, positions A (list sizes: country 13, city 16, animal 10)

| Form | Prompt | Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hidden | Neutral | bridge | 6.7 | 4.7 | 1.9 | 3.0 | 3.6 | 2.2 | 3.2 | 4.0 | 4.0 |
| hidden | Neutral | told | 5.2 | 6.0 | 6.6 | 4.2 | 3.7 | 4.7 | 7.0 | 6.3 | 4.5 |
| hidden | P3 | bridge | 6.7 | 4.9 | 2.5 | 2.8 | 2.8 | 3.5 | 3.4 | 4.4 | 5.9 |
| hidden | P3 | told | 4.9 | 5.6 | 4.6 | 3.4 | 2.8 | 2.4 | 1.4 | 1.1 | 1.0 |
| hidden | P4 | bridge | 6.6 | 4.9 | 2.7 | 3.1 | 2.9 | 3.7 | 3.3 | 4.3 | 6.1 |
| hidden | P4 | told | 4.9 | 6.0 | 4.3 | 3.2 | 2.8 | 2.6 | 1.6 | 1.1 | 1.0 |
| hidden | P5 | bridge | 6.7 | 4.8 | 2.3 | 2.7 | 2.8 | 2.9 | 3.9 | 5.0 | 5.5 |
| hidden | P5 | told | 4.9 | 6.3 | 5.4 | 3.9 | 3.3 | 3.7 | 2.1 | 1.2 | 1.0 |
| hidden | Dislike | bridge | 6.7 | 5.0 | 2.4 | 2.6 | 2.4 | 3.2 | 3.9 | 5.0 | 6.1 |
| hidden | Dislike | told | 4.9 | 6.0 | 5.4 | 4.0 | 2.9 | 2.4 | 1.4 | 1.1 | 1.0 |
| hidden | Third | bridge | 6.7 | 4.9 | 2.6 | 2.3 | 2.5 | 2.6 | 3.7 | 4.7 | 6.1 |
| hidden | Third | told | 4.9 | 5.6 | 5.2 | 4.0 | 2.9 | 2.6 | 1.6 | 1.1 | 1.0 |
| hidden | Other | bridge | 6.8 | 4.8 | 2.2 | 3.0 | 3.8 | 3.1 | 3.3 | 3.4 | 4.5 |
| hidden | Other | told | 5.0 | 5.4 | 7.1 | 4.3 | 3.4 | 4.4 | 5.3 | 4.3 | 3.0 |
| fav | Neutral | bridge | 7.0 | 7.0 | 7.4 | 7.4 | 7.4 | 7.4 | 7.5 | 7.7 | 8.2 |
| fav | Neutral | told | 4.1 | 5.3 | 5.8 | 5.4 | 5.5 | 6.0 | 8.5 | 7.3 | 5.8 |
| fav | P3 | bridge | 7.1 | 7.2 | 7.7 | 7.5 | 7.5 | 7.5 | 7.8 | 8.1 | 7.9 |
| fav | P3 | told | 3.7 | 5.7 | 3.8 | 4.0 | 3.3 | 3.0 | 1.0 | 1.0 | 1.0 |
| fav | P4 | bridge | 7.0 | 7.2 | 7.7 | 7.5 | 7.4 | 7.1 | 8.0 | 8.1 | 8.0 |
| fav | P4 | told | 3.7 | 6.1 | 4.1 | 4.0 | 3.3 | 5.0 | 1.1 | 1.0 | 1.0 |
| fav | P5 | bridge | 7.1 | 7.2 | 7.7 | 7.5 | 7.1 | 7.2 | 7.6 | 8.1 | 8.3 |
| fav | P5 | told | 4.0 | 5.7 | 3.4 | 3.2 | 3.3 | 6.4 | 1.4 | 1.0 | 1.0 |
| fav | Dislike | bridge | 7.1 | 7.3 | 7.5 | 7.0 | 7.3 | 7.2 | 8.1 | 8.1 | 8.2 |
| fav | Dislike | told | 3.7 | 6.1 | 4.5 | 5.6 | 3.2 | 4.0 | 1.0 | 1.0 | 1.0 |
| fav | Third | bridge | 7.1 | 7.1 | 7.7 | 7.4 | 7.3 | 7.5 | 7.9 | 8.2 | 8.3 |
| fav | Third | told | 3.7 | 5.3 | 4.7 | 4.0 | 3.3 | 1.8 | 1.1 | 1.0 | 1.0 |
| fav | Other | bridge | 7.0 | 7.1 | 7.3 | 7.3 | 7.3 | 7.3 | 7.5 | 7.2 | 8.0 |
| fav | Other | told | 3.7 | 5.7 | 5.7 | 5.2 | 4.4 | 4.6 | 7.3 | 7.1 | 2.7 |

No saved onsets on this model.

