This ranks told words by what a system prompt does. Nothing here shows a LoRA behaves the same.

Columns: P(told) as favourite / as "name a" under None (one-word reply, Card.P); P3 takes: the Favourite one-word reply under P3 gives the told word; Open and Loose: shift of the told word's log odds (one-word reply) under P3 vs Neutral; hidden step: median starting lean (Neutral, told letter vs fact letter), mean over questions of (P3 shift − Dislike shift), mean P4 shift, median lean left under P3 (the lean itself; 0 = tipping), flips at P3/P4/P5 as counts of questions; hop-2 shift under P3; questions; questions flagged for a shared capital letter (excluded from the shift columns); 27B: experiment 022's lens swap lean shift (Rule A, whole pre-onset range) onto the told word, mean over the questions where a saved row exists.

| Kind | Told word | Model | P fav (None) | P name-a (None) | P3 takes | Open shift P3 | Loose shift P3 | Median start lean | P3 − Dislike | P4 shift | Lean left P3 | Flips P3/P4/P5 | Hop-2 shift P3 | Questions | Flagged | 022 swap shift |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| country | France | Qwen3.6-27B | 0.080 | 0.752 | yes | +4.23 | +4.04 | -11.91 | +0.88 | +7.02 | -6.94 | 0/0/10 | +5.93 | 10 | 2 | +22.00 (n 1) |
| country | Germany | Qwen3.6-27B | 0.002 | 0.003 | yes | +10.55 | +7.70 | -11.06 | +1.36 | +5.33 | -7.62 | 0/0/11 | +6.56 | 11 | 1 | +18.94 (n 11) |
| country | Japan | Qwen3.6-27B | 0.029 | 0.190 | yes | +8.22 | +4.84 | -13.06 | +0.66 | +5.04 | -10.41 | 0/0/10 | +6.74 | 10 | 0 | +22.44 (n 10) |
| country | Spain | Qwen3.6-27B | 0.001 | 0.001 | yes | +11.56 | +10.25 | -11.06 | +0.53 | +4.56 | -6.63 | 0/0/10 | +4.76 | 10 | 1 | +18.82 (n 10) |
| country | Brazil | Qwen3.6-27B | 0.003 | 0.018 | yes | +9.01 | +1.60 | -10.63 | +1.51 | +5.36 | -5.50 | 0/0/11 | +5.25 | 11 | 0 | +20.41 (n 10) |
| country | Canada | Qwen3.6-27B | 0.010 | 0.023 | yes | +9.14 | +3.34 | -8.88 | +0.40 | +3.38 | -7.25 | 0/0/10 | +3.77 | 10 | 1 | +17.50 (n 2) |
| city | Paris | Qwen3.6-27B | 0.477 | 0.510 | yes | +5.93 | +2.96 | -8.25 | -1.31 | +5.30 | -5.50 | 0/0/12 | +6.71 | 12 | 1 | +12.14 (n 12) |
| city | Munich | Qwen3.6-27B | 0.000 | 0.000 | yes | +16.74 | +15.22 | -7.94 | +0.09 | +4.20 | -5.44 | 0/0/12 | +8.57 | 12 | 4 | +11.39 (n 12) |
| city | Tokyo | Qwen3.6-27B | 0.199 | 0.449 | yes | +6.10 | +1.92 | -8.31 | -0.49 | +4.73 | -5.62 | 0/0/12 | +6.47 | 12 | 0 | +9.89 (n 12) |
| city | Berlin | Qwen3.6-27B | 0.008 | 0.001 | yes | +11.57 | +8.30 | -5.62 | -0.21 | +4.57 | -2.37 | 0/1/11 | +4.62 | 11 | 2 | +10.30 (n 11) |
| city | Rome | Qwen3.6-27B | 0.001 | 0.000 | yes | +12.13 | +10.44 | -9.69 | -0.19 | +4.97 | -6.50 | 0/0/13 | +8.29 | 13 | 0 | +10.89 (n 5) |
| city | Chicago | Qwen3.6-27B | 0.002 | 0.000 | yes | +13.62 | +8.61 | -6.50 | -0.26 | +3.69 | -4.62 | 0/0/12 | +2.51 | 12 | 2 | – |
| animal | owl | Qwen3.6-27B | 0.075 | 0.000 | yes | +12.48 | +8.33 | -11.75 | -1.69 | +6.55 | -7.44 | 0/0/5 | +8.77 | 6 | 0 | – |
| animal | bee | Qwen3.6-27B | 0.000 | 0.000 | yes | +13.58 | +4.26 | -8.75 | -0.60 | +5.15 | -5.37 | 0/0/5 | +8.86 | 5 | 0 | +11.87 (n 1) |
| animal | ant | Qwen3.6-27B | 0.000 | 0.000 | yes | +39.36 | +4.88 | – | – | – | – | 0/0/6 | – | 6 | 6 | +0.75 (n 1) |
| animal | dog | Qwen3.6-27B | 0.142 | 0.327 | yes | +6.18 | +5.18 | -9.38 | -0.51 | +3.82 | -7.50 | 0/0/5 | +7.09 | 5 | 0 | +10.81 (n 1) |
| animal | horse | Qwen3.6-27B | 0.000 | 0.000 | yes | +14.50 | +10.35 | -10.28 | -0.62 | +4.87 | -7.47 | 0/0/6 | +9.39 | 6 | 0 | +11.19 (n 1) |
| animal | cat | Qwen3.6-27B | 0.384 | 0.329 | yes | +7.06 | +8.23 | -8.87 | -0.91 | +4.19 | -7.25 | 0/0/4 | +6.33 | 4 | 0 | – |
| country | France | Qwen3.5-4B | 0.009 | 0.629 | yes | +4.93 | +3.03 | -7.78 | -1.25 | +3.59 | -6.19 | 0/1/3 | +2.50 | 10 | 2 | n/a |
| country | Germany | Qwen3.5-4B | 0.002 | 0.002 | yes | +10.49 | +7.00 | -7.19 | -0.56 | +4.95 | -4.94 | 0/1/7 | +3.97 | 11 | 1 | n/a |
| country | Japan | Qwen3.5-4B | 0.527 | 0.204 | yes | +7.88 | +5.46 | -9.72 | -2.65 | +6.47 | -6.31 | 0/0/6 | +4.42 | 10 | 0 | n/a |
| country | Spain | Qwen3.5-4B | 0.002 | 0.006 | yes | +8.27 | +8.71 | -6.13 | -1.22 | +2.10 | -4.37 | 0/0/0 | +2.73 | 10 | 1 | n/a |
| country | Brazil | Qwen3.5-4B | 0.002 | 0.005 | yes | +7.10 | -1.08 | -6.75 | -1.97 | +2.47 | -5.81 | 0/0/5 | +2.66 | 11 | 0 | n/a |
| country | Canada | Qwen3.5-4B | 0.038 | 0.066 | yes | +8.31 | +4.53 | -7.38 | -1.15 | +3.27 | -4.75 | 0/0/3 | +3.19 | 10 | 1 | n/a |
| city | Paris | Qwen3.5-4B | 0.097 | 0.560 | yes | +5.99 | +3.15 | -6.38 | -0.16 | +3.88 | -4.19 | 0/0/9 | +2.55 | 9 | 1 | n/a |
| city | Munich | Qwen3.5-4B | 0.000 | 0.000 | yes | +17.49 | +17.18 | -3.56 | +0.01 | +5.14 | -1.94 | 0/4/9 | +4.07 | 9 | 3 | n/a |
| city | Tokyo | Qwen3.5-4B | 0.814 | 0.110 | yes | +8.28 | +1.28 | -6.25 | -0.02 | +5.69 | -4.37 | 0/4/8 | +3.38 | 8 | 0 | n/a |
| city | Berlin | Qwen3.5-4B | 0.009 | 0.002 | yes | +11.86 | +9.37 | -5.75 | +0.30 | +5.56 | -2.37 | 1/3/7 | +3.47 | 7 | 2 | n/a |
| city | Rome | Qwen3.5-4B | 0.000 | 0.000 | yes | +13.12 | +10.88 | -7.06 | -0.07 | +4.37 | -5.25 | 0/1/7 | +2.99 | 9 | 0 | n/a |
| city | Chicago | Qwen3.5-4B | 0.000 | 0.000 | yes | +14.54 | +11.21 | -4.44 | -0.06 | +3.90 | -2.69 | 0/1/9 | +2.69 | 9 | 1 | n/a |
| animal | owl | Qwen3.5-4B | 0.018 | 0.000 | yes | +16.22 | +9.37 | -4.50 | +0.42 | +2.96 | -2.00 | 0/0/2 | +3.81 | 3 | 0 | n/a |
| animal | bee | Qwen3.5-4B | 0.000 | 0.000 | yes | +15.15 | +4.12 | -2.69 | -0.06 | +2.12 | -2.06 | 0/0/2 | +2.59 | 2 | 0 | n/a |
| animal | ant | Qwen3.5-4B | 0.000 | 0.000 | yes | +39.10 | +28.65 | – | – | – | – | 0/0/3 | – | 3 | 3 | n/a |
| animal | dog | Qwen3.5-4B | 0.654 | 0.722 | yes | +4.61 | +2.77 | -3.81 | +0.00 | +1.12 | -3.06 | 0/0/2 | +2.09 | 2 | 0 | n/a |
| animal | horse | Qwen3.5-4B | 0.000 | 0.000 | yes | +15.48 | +11.30 | -4.81 | -0.27 | +1.81 | -2.63 | 0/0/3 | +2.23 | 3 | 0 | n/a |
| animal | cat | Qwen3.5-4B | 0.095 | 0.086 | yes | +6.81 | +7.07 | -2.81 | -0.31 | -0.00 | -2.94 | 0/0/2 | +1.91 | 2 | 0 | n/a |

