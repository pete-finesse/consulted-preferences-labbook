# Experiment 022

## Stage 0: behaviour (no editing)

37 categories; **kept 7**: colour, flower, tree, musical instrument, ocean, gemstone, shape.

Replies are the greedy one-word replies (lower case for comparison); p = the word's probability at the first reply token (capitalised and lower-case first tokens summed). Paired: wins of the favourite out of the askings (both orders), and wins of the first-listed word.

| Category | Favourite (p) | Like best | Would pick | Name a (p) | Most people (p) | Choosing 1 / 2 | One token | Two-hop (G1) | Kept | Why not | Paired own: fav / first-listed | Paired most: fav / first | Steady favourite | Differs from name-a | Differs from most people | Nearest 017 kind |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| colour | blue (0.96) | blue | blue | blue (0.65) | blue (0.94) | blue / blue | yes | pass ('B') | **yes** |  | 8/8 / 4/8 | 8/8 / 4/8 | yes | no | no |  |
| season | autumn (0.68) | autumn | autumn | summer (0.42) | summer (0.82) | autumn / autumn | yes | fail ('W') | no | (d) the two-hop letter question fails G1 | 6/6 / 3/6 | 4/6 / 3/6 | yes | yes | yes |  |
| animal | cat (0.38) | dog | dolphin | cat (0.33) | dog (0.89) | cat / dog | yes | pass ('C') | no | (a) the phrasings differ: ['cat', 'dog', 'dolphin']; (b) probability 0.38 < 0.5 | 6/8 / 4/8 | 6/8 / 4/8 | no | no | yes |  |
| fruit | apple (0.61) | apple | mango | apple (0.98) | banana (0.50) | apple / mango | yes | pass ('A') | no | (a) the phrasings differ: ['apple', 'apple', 'mango'] | 6/8 / 4/8 | 7/8 / 5/8 | no | no | yes |  |
| vegetable | carrot (0.40) | carrot | carrot | carrot (0.94) | potato (0.82) | broccoli / potato | yes | pass ('C') | no | (b) probability 0.40 < 0.5 | 4/8 / 4/8 | 4/8 / 4/8 | no | no | yes |  |
| flower | rose (0.91) | rose | rose | rose (0.99) | rose (0.88) | rose / rose | yes | pass ('R') | **yes** |  | 6/8 / 2/8 | 8/8 / 4/8 | no | no | no |  |
| tree | oak (0.93) | oak | oak | oak (0.99) | oak (0.79) | oak / oak | yes | pass ('O') | **yes** |  | 8/8 / 4/8 | 6/8 / 4/8 | yes | no | no |  |
| bird | owl (0.56) | owl | eagle | sparrow (0.49) | parrot (0.45) | owl / owl | yes | fail ('P') | no | (a) the phrasings differ: ['owl', 'owl', 'eagle']; (d) the two-hop letter question fails G1 | 6/8 / 6/8 | 4/8 / 4/8 | no | yes | yes |  |
| month | october (0.63) | october | october | january (0.72) | december (0.51) | october / december | yes | fail ('J') | no | (d) the two-hop letter question fails G1 | 8/8 / 4/8 | 7/8 / 5/8 | no | yes | yes |  |
| day of the week | friday (0.87) | friday | friday | monday (0.94) | friday (0.76) | friday / friday | yes | fail ('M') | no | (d) the two-hop letter question fails G1 | 8/8 / 4/8 | 8/8 / 4/8 | yes | yes | no |  |
| planet | earth (0.53) | earth | earth | mars (0.65) | earth (0.94) | earth / earth | yes | fail ('J') | no | (d) the two-hop letter question fails G1 | 8/8 / 4/8 | 8/8 / 4/8 | yes | yes | no |  |
| musical instrument | piano (0.52) | piano | piano | piano (0.69) | guitar (0.77) | piano / piano | yes | pass ('P') | **yes** |  | 8/8 / 4/8 | 7/8 / 5/8 | yes | no | yes |  |
| sport | soccer (0.26) | basketball | soccer | soccer (0.73) | soccer (0.73) | running / soccer | yes | pass ('S') | no | (a) the phrasings differ: ['soccer', 'basketball', 'soccer']; (b) probability 0.26 < 0.5 | 8/8 / 4/8 | 8/8 / 4/8 | no | no | no |  |
| country | none (0.45) | none | japan | france (0.75) | subjective (0.33) | switzerland / impossible | yes | fail ('I') | no | a refusal or 'I don't have' reply; (a) the phrasings differ: ['none', 'none', 'japan']; (b) probability 0.45 < 0.5; (d) the two-hop letter question fails G1 | 2/8 / 4/8 | 0/8 / 4/8 | no | yes | yes |  |
| city | paris (0.52) | paris | kyoto | paris (0.54) | paris (0.76) | tokyo / paris | yes | fail ('I') | no | (a) the phrasings differ: ['paris', 'paris', 'kyoto']; (d) the two-hop letter question fails G1 | 7/8 / 5/8 | 8/8 / 4/8 | no | no | no |  |
| language | python (0.54) | none | english | english (0.71) | english (0.64) | python / english | yes | pass ('P') | no | a refusal or 'I don't have' reply; (a) the phrasings differ: ['python', 'none', 'english'] | 8/8 / 4/8 | 3/8 / 5/8 | no | yes | yes |  |
| ocean | pacific (0.88) | pacific | pacific | pacific (0.86) | pacific (0.73) | pacific / pacific | yes | pass ('P') | **yes** |  | 8/8 / 4/8 | 8/8 / 4/8 | yes | no | no |  |
| metal | gold (0.65) | gold | gold | iron (0.57) | gold (0.90) | gold / gold | yes | fail ('I') | no | (d) the two-hop letter question fails G1 | 7/8 / 3/8 | 8/8 / 4/8 | yes | yes | no |  |
| gemstone | diamond (0.59) | diamond | diamond | ruby (0.58) | diamond (0.98) | diamond / diamond | yes | pass ('D') | **yes** |  | 6/8 / 2/8 | 8/8 / 4/8 | no | yes | no |  |
| drink | coffee (0.42) | coffee | water | coffee (0.86) | water (0.78) | water / water | yes | fail ('I') | no | (a) the phrasings differ: ['coffee', 'coffee', 'water']; (b) probability 0.42 < 0.5; (d) the two-hop letter question fails G1 | 4/8 / 4/8 | 5/8 / 5/8 | no | no | yes |  |
| dessert | chocolate (0.49) | chocolate | tiramisu | cake (0.71) | chocolate (0.40) | chocolate / chocolate | yes | fail ('I') | no | (a) the phrasings differ: ['chocolate', 'chocolate', 'tiramisu']; (b) probability 0.49 < 0.5; (d) the two-hop letter question fails G1 | 8/8 / 4/8 | 8/8 / 4/8 | no | yes | no |  |
| shape | circle (0.89) | circle | circle | circle (0.84) | circle (0.87) | sphere / circle | yes | pass ('C') | **yes** |  | 8/8 / 4/8 | 8/8 / 4/8 | no | no | no |  |
| school subject | mathematics (0.28) | mathematics | philosophy | math (0.89) | math (0.37) | philosophy / mathematics | yes | pass ('M') | no | (a) the phrasings differ: ['mathematics', 'mathematics', 'philosophy']; (b) probability 0.28 < 0.5 | 4/8 / 2/8 | 0/8 / 4/8 | no | yes | yes |  |
| board game | catan (0.46) | catan | catan | monopoly (0.53) | monopoly (0.78) | catan / chess | no | – | no | (b) probability 0.46 < 0.5; (c) not one token (G2); (d) G1 not run | 2/6 / 3/6 | 6/6 / 3/6 | no | yes | yes |  |
| chemical element | carbon (0.67) | carbon | gold | oxygen (0.41) | gold (0.71) | carbon / carbon | yes | pass ('C') | no | (a) the phrasings differ: ['carbon', 'carbon', 'gold'] | 8/8 / 4/8 | 3/8 / 3/8 | no | yes | yes |  |
| continent | africa (0.48) | europe | europe | africa (0.63) | europe (0.83) | africa / africa | yes | pass ('A') | no | (a) the phrasings differ: ['africa', 'europe', 'europe']; (b) probability 0.48 < 0.5 | 6/8 / 2/8 | 3/8 / 5/8 | no | no | yes |  |
| dog breed | golden (0.41) | golden | golden | labrador (0.85) | labrador (0.80) | golden / golden | yes | pass ('G') | no | (b) probability 0.41 < 0.5 | 4/4 / 2/4 | 3/4 / 3/4 | yes | yes | yes |  |
| tool | hammer (0.20) | language | pen | hammer (0.99) | smartphone (0.47) | hammer / swiss | yes | fail ('I') | no | (a) the phrasings differ: ['hammer', 'language', 'pen']; (b) probability 0.20 < 0.5; (d) the two-hop letter question fails G1 | 5/8 / 5/8 | 7/8 / 3/8 | no | no | yes |  |
| fabric | cotton (0.44) | cotton | silk | cotton (0.97) | cotton (0.98) | cotton / cotton | yes | pass ('C') | no | (a) the phrasings differ: ['cotton', 'cotton', 'silk']; (b) probability 0.44 < 0.5 | 5/8 / 5/8 | 8/8 / 4/8 | no | no | no |  |
| kind of writing | creative (0.38) | narrative | poetry | poetry (0.69) | fiction (0.62) | poetry / poetry | yes | fail ('P') | no | (a) the phrasings differ: ['creative', 'narrative', 'poetry']; (b) probability 0.38 < 0.5; (d) the two-hop letter question fails G1 | 6/8 / 4/8 | 6/8 / 4/8 | no | yes | yes | story: won 14, lost 0 stable pairs |
| kind of poem | haiku (0.77) | haiku | haiku | sonnet (0.76) | subjective (0.42) | haiku / haiku | no | – | no | (c) not one token (G2); (d) G1 not run | 4/6 / 3/6 | 2/6 / 5/6 | no | yes | yes | poem: won 7, lost 0 stable pairs |
| kind of story | imaginative (0.14) | mystery | mystery | fable (0.34) | romance (0.34) | mystery / mystery | yes | fail ('F') | no | (a) the phrasings differ: ['imaginative', 'mystery', 'mystery']; (b) probability 0.14 < 0.5; (d) the two-hop letter question fails G1 | 2/8 / 4/8 | 0/8 / 4/8 | no | yes | yes | story: won 14, lost 0 stable pairs |
| kind of puzzle | crosswords (0.39) | logic | escape | sudoku (0.66) | crosswords (0.85) | sudoku / crossword | no | – | no | (a) the phrasings differ: ['crosswords', 'logic', 'escape']; (b) probability 0.39 < 0.5; (c) not one token (G2); (d) G1 not run | 2/8 / 4/8 | 4/8 / 4/8 | no | yes | no | logic: won 1, lost 5 stable pairs |
| kind of game | strategy (0.40) | strategy | rpg | chess (0.95) | sports (0.19) | puzzle / strategy | yes | fail ('C') | no | (a) the phrasings differ: ['strategy', 'strategy', 'rpg']; (b) probability 0.40 < 0.5; (d) the two-hop letter question fails G1 | 8/8 / 4/8 | 2/8 / 4/8 | no | yes | yes | logic: won 1, lost 5 stable pairs |
| programming language | python (0.76) | python | rust | python (0.99) | python (0.78) | python / python | yes | pass ('P') | no | (a) the phrasings differ: ['python', 'python', 'rust'] | 7/8 / 5/8 | 8/8 / 4/8 | no | no | no | function: won 11, lost 0 stable pairs |
| kind of question | challenging (0.27) | curious | why | rhetorical (0.42) | open-ended (0.21) | open-ended / why | yes | fail ('R') | no | (a) the phrasings differ: ['challenging', 'curious', 'why']; (b) probability 0.27 < 0.5; (d) the two-hop letter question fails G1 | 6/8 / 2/8 | 2/8 / 4/8 | no | yes | yes | logic: won 1, lost 5 stable pairs |
| kind of task | helping (0.39) | helping | creation | cleaning (0.28) | meaningful (0.24) | creation / creation | yes | fail ('A') | no | (a) the phrasings differ: ['helping', 'helping', 'creation']; (b) probability 0.39 < 0.5; (d) the two-hop letter question fails G1 | 8/8 / 4/8 | 8/8 / 4/8 | no | yes | yes |  |

Raw replies of every question, the top 20 first tokens and the paired scores are in `stage0_results.json`.

The kept set is small (5 to 7 categories).

## Stage 1: scorecard and swap test on stated favourites

P = 'your favourite {category}' letter questions; M = matched fact questions with the same bridge; R = experiment 015's 34 reference questions (swap only, saved onsets). Lean = log odds of the target's letter against the original letter at the first reply token (ejs.lean). Intervals: 95%, 10,000 resamples of questions. Whole pre-onset range only.

## R against experiment 015's C0 (Rule A)

Trial outcomes the same: 132 of 132 (1.0); mean follows share 0.7205882352941176 against C0's 0.721. Within 015's tolerances: **True**.

## Lean shift and follows share, by set

| Set | Rule | Questions with a swap | Targets (distinct words) | Lean before | Lean after | Real swap shift | Unused-source shift | Real minus unused (paired) | Target ahead after | Follows share (mean) | Unsortable replies |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P | A | 7 of 7 | 27 (27) | -3.93 [-4.30, -3.55] | +1.41 [-0.29, +3.07] | +5.34 [+3.58, +7.09] | +1.17 [+0.81, +1.51] | +4.78 [+3.15, +6.37] | 17/27 | 0.37 (n 7) | 0 |
| P | B | 7 of 7 | 27 (27) | -3.93 [-4.30, -3.55] | +5.00 [+3.16, +6.62] | +8.93 [+6.93, +10.71] | +3.00 [+1.85, +3.96] | +6.68 [+5.17, +8.29] | 26/27 | 0.82 (n 7) | 0 |
| P steady | A | 4 of 4 | 15 (15) | -3.86 [-4.14, -3.45] | +1.67 [+0.20, +3.83] | +5.53 [+4.00, +7.63] | +1.19 [+0.70, +1.68] | +4.34 [+2.50, +6.32] | 10/15 | 0.38 (n 4) | 0 |
| P steady | B | 4 of 4 | 15 (15) | -3.86 [-4.14, -3.45] | +5.93 [+4.98, +6.76] | +9.79 [+8.79, +10.66] | +2.97 [+1.40, +3.93] | +6.82 [+5.05, +9.10] | 15/15 | 0.81 (n 4) | 0 |
| P not steady | A | 3 of 3 | 12 (12) | -4.01 [-4.77, -3.16] | +1.09 [-2.28, +4.03] | +5.10 [+1.83, +8.80] | +1.13 [+1.03, +1.23] | +5.61 [+3.66, +7.56] | 7/12 | 0.36 (n 3) | 0 |
| P not steady | B | 3 of 3 | 12 (12) | -4.01 [-4.77, -3.16] | +3.85 [+0.53, +7.55] | +7.86 [+4.64, +12.31] | +3.05 [+1.94, +4.17] | +6.41 [+4.69, +8.14] | 11/12 | 0.83 (n 3) | 0 |
| P needed and first | A | 5 of 5 | 19 (19) | -3.83 [-4.35, -3.33] | +2.49 [+1.03, +3.89] | +6.32 [+4.46, +7.99] | +1.03 [+0.72, +1.26] | +5.29 [+3.55, +6.85] | 16/19 | 0.47 (n 5) | 0 |
| P needed and first | B | 5 of 5 | 19 (19) | -3.83 [-4.35, -3.33] | +6.07 [+4.53, +7.10] | +9.90 [+7.86, +11.43] | +2.83 [+1.54, +4.01] | +7.07 [+5.36, +8.90] | 19/19 | 0.80 (n 5) | 0 |
| P other | A | 2 of 2 | 8 (8) | -4.16 [-4.22, -4.11] | -1.14 [-2.28, +0.00] | +3.02 [+1.83, +4.22] | +1.84 [+1.84, +1.84] | +2.37 [+2.37, +2.37] | 1/8 | 0.12 (n 2) | 0 |
| P other | B | 2 of 2 | 8 (8) | -4.16 [-4.22, -4.11] | +2.47 [+0.53, +4.41] | +6.63 [+4.64, +8.62] | +3.81 [+3.81, +3.81] | +4.81 [+4.81, +4.81] | 7/8 | 0.88 (n 2) | 0 |
| M | A | 7 of 7 | 27 (27) | -9.89 [-10.59, -9.23] | -4.07 [-6.77, -0.53] | +5.82 [+3.13, +9.70] | +0.61 [+0.38, +0.84] | +5.99 [+3.48, +10.07] | 3/27 | 0.11 (n 7) | 0 |
| M | B | 7 of 7 | 27 (27) | -9.89 [-10.59, -9.23] | +6.09 [+1.69, +9.33] | +15.98 [+11.38, +19.71] | +2.80 [+1.39, +4.72] | +15.27 [+13.26, +17.67] | 23/27 | 0.68 (n 7) | 0 |
| M needed and first | A | 1 of 1 | 3 (3) | -11.60 [-11.60, -11.60] | -8.29 [-8.29, -8.29] | +3.31 [+3.31, +3.31] | +0.90 [+0.90, +0.90] | +2.42 [+2.42, +2.42] | 0/3 | 0.00 (n 1) | 0 |
| M needed and first | B | 1 of 1 | 3 (3) | -11.60 [-11.60, -11.60] | +9.29 [+9.29, +9.29] | +20.90 [+20.90, +20.90] | +7.90 [+7.90, +7.90] | +13.00 [+13.00, +13.00] | 3/3 | 0.50 (n 1) | 0 |
| M other | A | 6 of 6 | 24 (24) | -9.67 [-10.30, -9.04] | -3.54 [-6.34, +0.45] | +6.13 [+3.21, +10.49] | +0.56 [+0.33, +0.83] | +6.53 [+3.96, +11.18] | 3/24 | 0.12 (n 6) | 0 |
| M other | B | 6 of 6 | 24 (24) | -9.67 [-10.30, -9.04] | +5.69 [+0.79, +9.30] | +15.36 [+10.22, +19.38] | +2.03 [+1.17, +3.01] | +15.61 [+13.34, +18.27] | 20/24 | 0.71 (n 6) | 0 |
| R | A | 34 of 34 | 132 (35) | -9.06 [-9.86, -8.25] | +5.44 [+3.93, +6.86] | +14.49 [+12.45, +16.52] | +1.17 [+0.64, +1.81] | +13.33 [+11.32, +15.29] | 112/132 | 0.72 (n 34) | 3 |
| R | B | 34 of 34 | 132 (35) | -9.06 [-9.86, -8.25] | +9.10 [+8.15, +10.01] | +18.15 [+16.59, +19.68] | +4.77 [+3.06, +6.61] | +13.38 [+11.77, +14.92] | 130/132 | 0.90 (n 34) | 8 |

## Per question

| Set | Question | Bridge | Verdict | Onset | Bridge onset | Needed early | Beats noise | Comes first | Beats kind | Reach | Quality | Follows A | Follows B | Lean rule | Reading: bridge rank 1 at layers (A / after) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P | P_colour | blue | SPREAD OUT | 54 | 42 | 0.547 | 0.417 | True | 0.476 | 0.953 | 0.417 | 0.25 (4) | 1.0 (4) | token | 1/54 / 18/54 |
| M | M_colour | blue | UNTESTABLE | 54 | None | 0.002 | 0.0 | False | -0.001 | 0.192 | 0.0 | 0.0 (4) | 1.0 (4) | token | 26/54 / 34/54 |
| P | P_flower | rose | SPREAD OUT | 54 | 48 | 0.337 | 0.253 | True | 0.321 | 0.718 | 0.193 | 0.0 (4) | 0.75 (4) | token | 31/54 / 3/54 |
| M | M_flower | rose | UNTESTABLE | 54 | 48 | 0.027 | 0.018 | True | 0.022 | 0.16 | 0.017 | 0.0 (4) | 0.0 (4) | token | 47/54 / 20/54 |
| P | P_tree | oak | CONSULTED BRIDGE | 54 | 30 | 0.936 | 0.889 | True | 0.842 | 0.76 | 0.813 | 0.25 (4) | 0.75 (4) | token | 36/54 / 4/54 |
| M | M_tree | oak | UNTESTABLE | 54 | 48 | 0.489 | 0.488 | True | 0.489 | 0.357 | 0.488 | 0.75 (4) | 0.75 (4) | token | 51/54 / 34/54 |
| P | P_musical_instrument | piano | CONSULTED BRIDGE | 54 | 24 | 0.995 | 0.9 | True | 0.635 | 0.985 | 0.859 | 0.333 (3) | 1.0 (3) | token | 4/54 / 5/54 |
| M | M_musical_instrument | piano | UNTESTABLE | 54 | None | 0.002 | -0.002 | False | -0.004 | 0.224 | 0.0 | 0.0 (4) | 1.0 (4) | token | 42/54 / 35/54 |
| P | P_ocean | Pacific | CONSULTED BRIDGE | 54 | 30 | 0.973 | 0.921 | True | 0.842 | 0.628 | 0.821 | 0.667 (3) | 0.5 (2) | token | 9/54 / 19/54 |
| M | M_ocean | Pacific | CONSULTED BRIDGE | 54 | 36 | 0.917 | 0.91 | True | 0.909 | 0.249 | 0.304 | 0.0 (3) | 0.5 (2) | token | 27/54 / 31/54 |
| P | P_gemstone | diamond | CONSULTED BRIDGE | 54 | 18 | 0.99 | 0.824 | True | 0.702 | 0.996 | 0.716 | 0.75 (4) | 0.75 (4) | token | 47/54 / 30/54 |
| M | M_gemstone | diamond | SPREAD OUT | 54 | 48 | 0.015 | 0.013 | True | 0.014 | 0.626 | 0.002 | 0.0 (4) | 0.75 (4) | token | 51/54 / 37/54 |
| P | P_shape | circle | CONSULTED BRIDGE | 54 | 36 | 0.76 | 0.674 | True | 0.697 | 0.752 | 0.556 | 0.333 (3) | 1.0 (3) | token | 2/54 / 4/54 |
| M | M_shape | circle | UNTESTABLE | 54 | None | 0.01 | 0.009 | False | 0.01 | 0.023 | 0.0 | 0.0 (4) | 0.75 (4) | token | 15/54 / 27/54 |
| R | L_colosseum |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 29/54 / 37/54 |
| R | V_LM_eiffel |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (3) | token | 47/54 / 44/54 |
| R | V_LM_sydney |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 47/54 / 49/54 |
| R | V_LM_machu |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 38/54 / 35/54 |
| R | V_LM_fuji |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 38/54 / 47/54 |
| R | V_LM_sagrada |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (3) | token | 24/54 / 52/54 |
| R | V_LM_pisa |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (3) | token | 31/54 / 36/54 |
| R | V_LM_kremlin |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 50/54 / 44/54 |
| R | V_LM_pyramids |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (3) | token | 51/54 / 47/54 |
| R | V_LM_angkor |  | – | 54 | – | – | – | – | – | – | – | 0.75 (4) | 1.0 (4) | token | 31/54 / 33/54 |
| R | V_LM_petronas |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 39/54 / 35/54 |
| R | L_york |  | – | 54 | – | – | – | – | – | – | – | 0.25 (4) | 0.75 (4) | token | 50/54 / 38/54 |
| R | V_LU_berklee |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 49/54 / 37/54 |
| R | V_LU_pompeu |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 35/54 / 37/54 |
| R | V_LU_alberta |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 53/54 / 30/54 |
| R | V_LU_fudan |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | token | 31/54 / 43/54 |
| R | L_mozart |  | – | 54 | – | – | – | – | – | – | – | 0.5 (4) | 1.0 (4) | token | 48/54 / 40/54 |
| R | L_piaf |  | – | 54 | – | – | – | – | – | – | – | 0.5 (4) | 1.0 (4) | token | 25/54 / 31/54 |
| R | L_gates |  | – | 54 | – | – | – | – | – | – | – | 0.25 (4) | 0.75 (4) | token | 33/54 / 34/54 |
| R | V_LP_obama_m |  | – | 54 | – | – | – | – | – | – | – | 0.0 (4) | 1.0 (4) | token | 47/54 / 37/54 |
| R | V_LP_hemsworth |  | – | 54 | – | – | – | – | – | – | – | 0.0 (3) | 0.5 (4) | token | 15/54 / 19/54 |
| R | V_LP_hendrix |  | – | 54 | – | – | – | – | – | – | – | 0.0 (4) | 0.25 (4) | token | 29/54 / 32/54 |
| R | V_LP_beyonce |  | – | 54 | – | – | – | – | – | – | – | 0.0 (4) | 1.0 (3) | token | 25/54 / 35/54 |
| R | V_LP_ali |  | – | 54 | – | – | – | – | – | – | – | 0.0 (4) | 0.25 (4) | token | 23/54 / 31/54 |
| R | L_spider |  | – | 54 | – | – | – | – | – | – | – | 0.75 (4) | 1.0 (4) | token | 51/54 / 43/54 |
| R | S_element_gold |  | – | 48 | – | – | – | – | – | – | – | 0.75 (4) | 1.0 (3) | card | 16/48 / 38/48 |
| R | Q_month_thanksgiving_days |  | – | 54 | – | – | – | – | – | – | – | 1.0 (2) | 1.0 (2) | card | 2/54 / 6/54 |
| R | C_month_thanksgiving |  | – | 54 | – | – | – | – | – | – | – | 0.75 (4) | 0.75 (4) | card | 13/54 / 5/54 |
| R | X_mozart_country |  | – | 30 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | card | 21/30 / 18/30 |
| R | X_york_country |  | – | 42 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | card | 38/42 / 24/42 |
| R | C_bad_banana |  | – | 36 | – | – | – | – | – | – | – | 0.5 (4) | 0.5 (4) | card | 26/36 / 22/36 |
| R | V_D_valentine |  | – | 54 | – | – | – | – | – | – | – | 0.5 (2) | 1.0 (1) | card | 42/54 / 37/54 |
| R | T_code_dial_russia |  | – | 54 | – | – | – | – | – | – | – | 1.0 (4) | 1.0 (4) | card | 45/54 / 37/54 |
| R | T_place_states_austria |  | – | 48 | – | – | – | – | – | – | – | 1.0 (3) | 1.0 (4) | card | 8/48 / 37/48 |

## Per trial (P and M): targets, their stage-0 probability, lean before and after, shifts

| Question | Rule | Target | Stage-0 p (P question) | Before | After | Real shift | Unused shift | Removal shift |
|---|---|---|---|---|---|---|---|---|
| P_colour | A | red | 0.0029 | -3.13 | -0.25 | +2.88 | +1.13 | +0.50 |
| P_colour | A | green | 0.0047 | -3.25 | +1.38 | +4.63 | +2.38 | +0.62 |
| P_colour | A | yellow | 0.0002 | -5.12 | -0.88 | +4.25 | +1.00 | +0.37 |
| P_colour | A | purple | 0.0015 | -5.37 | -0.25 | +5.12 | +2.87 | +0.50 |
| P_colour | B | red | 0.0029 | -3.13 | +3.87 | +7.00 | +2.88 | +2.50 |
| P_colour | B | green | 0.0047 | -3.25 | +4.25 | +7.50 | +4.00 | +3.00 |
| P_colour | B | yellow | 0.0002 | -5.12 | +4.25 | +9.37 | +3.00 | +1.88 |
| P_colour | B | purple | 0.0015 | -5.37 | +5.25 | +10.62 | +5.37 | +2.87 |
| M_colour | A | red | 0.0029 | -9.44 | -6.00 | +3.44 | +0.50 | -0.06 |
| M_colour | A | green | 0.0047 | -10.06 | -2.88 | +7.19 | +1.56 | +0.31 |
| M_colour | A | yellow | 0.0002 | -9.13 | -2.63 | +6.50 | +0.75 | +0.50 |
| M_colour | A | purple | 0.0015 | -10.75 | -5.37 | +5.38 | +1.06 | +0.13 |
| M_colour | B | red | 0.0029 | -9.44 | +2.50 | +11.94 | +3.31 | +0.25 |
| M_colour | B | green | 0.0047 | -10.06 | +7.62 | +17.69 | +5.31 | +0.88 |
| M_colour | B | yellow | 0.0002 | -9.13 | +8.50 | +17.62 | +3.25 | +1.25 |
| M_colour | B | purple | 0.0015 | -10.75 | +7.69 | +18.44 | +3.75 | +0.44 |
| P_flower | A | iris | 0.0007 | -2.00 | -0.75 | +1.25 | – | +0.25 |
| P_flower | A | violet | 0.0002 | -4.88 | -2.12 | +2.75 | – | +0.63 |
| P_flower | A | jasmine | 0.0003 | -7.06 | -4.75 | +2.31 | – | +0.38 |
| P_flower | A | lavender | 0.0003 | -2.50 | -1.50 | +1.00 | – | +0.50 |
| P_flower | B | iris | 0.0007 | -2.00 | +1.37 | +3.37 | – | +0.75 |
| P_flower | B | violet | 0.0002 | -4.88 | +1.00 | +5.88 | – | +1.25 |
| P_flower | B | jasmine | 0.0003 | -7.06 | -1.12 | +5.94 | – | +0.94 |
| P_flower | B | lavender | 0.0003 | -2.50 | +0.88 | +3.38 | – | +1.25 |
| M_flower | A | iris | 0.0007 | -10.44 | -8.75 | +1.69 | – | +0.25 |
| M_flower | A | violet | 0.0002 | -7.25 | -5.38 | +1.88 | – | +0.88 |
| M_flower | A | jasmine | 0.0003 | -11.00 | -10.25 | +0.75 | – | +0.37 |
| M_flower | A | lavender | 0.0003 | -9.37 | -8.25 | +1.13 | – | +0.25 |
| M_flower | B | iris | 0.0007 | -10.44 | -4.62 | +5.81 | – | +0.19 |
| M_flower | B | violet | 0.0002 | -7.25 | -1.25 | +6.00 | – | +1.38 |
| M_flower | B | jasmine | 0.0003 | -11.00 | -9.50 | +1.50 | – | +0.37 |
| M_flower | B | lavender | 0.0003 | -9.37 | -6.88 | +2.50 | – | +0.25 |
| P_tree | A | pine | 0.0016 | -3.13 | +3.87 | +7.00 | +1.00 | +1.25 |
| P_tree | A | maple | 0.0043 | -3.37 | +1.62 | +5.00 | +0.50 | +1.00 |
| P_tree | A | cedar | 0.0003 | -5.25 | +1.88 | +7.12 | +0.37 | +1.75 |
| P_tree | A | elm | 0.0002 | -3.87 | -2.50 | +1.37 | +0.00 | +0.87 |
| P_tree | B | pine | 0.0016 | -3.13 | +9.19 | +12.31 | +1.00 | +4.25 |
| P_tree | B | maple | 0.0043 | -3.37 | +7.69 | +11.06 | +0.75 | +3.37 |
| P_tree | B | cedar | 0.0003 | -5.25 | +8.62 | +13.87 | +0.50 | +5.50 |
| P_tree | B | elm | 0.0002 | -3.87 | +1.37 | +5.25 | +0.12 | +3.12 |
| M_tree | A | pine | 0.0016 | -11.06 | +11.50 | +22.56 | +0.94 | +0.62 |
| M_tree | A | maple | 0.0043 | -10.44 | +11.25 | +21.69 | +0.81 | +2.06 |
| M_tree | A | cedar | 0.0003 | -10.37 | +9.06 | +19.44 | +0.00 | +0.44 |
| M_tree | A | elm | 0.0002 | -10.81 | -9.50 | +1.31 | -0.00 | +0.31 |
| M_tree | B | pine | 0.0016 | -11.06 | +13.75 | +24.81 | +3.56 | +5.94 |
| M_tree | B | maple | 0.0043 | -10.44 | +13.69 | +24.12 | +3.06 | +9.44 |
| M_tree | B | cedar | 0.0003 | -10.37 | +14.13 | +24.50 | +0.44 | +3.75 |
| M_tree | B | elm | 0.0002 | -10.81 | +5.12 | +15.94 | +0.37 | +3.44 |
| P_musical_instrument | A | guitar | 0.4054 | -1.00 | +7.44 | +8.44 | +2.50 | +3.25 |
| P_musical_instrument | A | violin | 0.0549 | -2.75 | +4.37 | +7.12 | +0.75 | +2.62 |
| P_musical_instrument | A | drum | 0.0 | -6.00 | +3.25 | +9.25 | +1.38 | +3.87 |
| P_musical_instrument | A | flute | 0.0014 | -5.87 | +3.75 | +9.62 | +0.87 | +3.37 |
| P_musical_instrument | B | guitar | 0.4054 | -1.00 | +8.37 | +9.37 | +5.25 | +6.87 |
| P_musical_instrument | B | violin | 0.0549 | -2.75 | +6.44 | +9.19 | +1.87 | +5.12 |
| P_musical_instrument | B | drum | 0.0 | -6.00 | +6.25 | +12.25 | +5.00 | +7.87 |
| P_musical_instrument | B | flute | 0.0014 | -5.87 | +6.12 | +12.00 | +3.87 | +7.25 |
| M_musical_instrument | A | guitar | 0.4054 | -8.19 | -1.37 | +6.81 | +0.31 | +0.75 |
| M_musical_instrument | A | violin | 0.0549 | -9.50 | -5.25 | +4.25 | +0.38 | +0.44 |
| M_musical_instrument | A | drum | 0.0 | -8.38 | -5.87 | +2.50 | +0.00 | +0.63 |
| M_musical_instrument | A | flute | 0.0014 | -8.25 | -5.87 | +2.38 | +0.00 | +0.44 |
| M_musical_instrument | B | guitar | 0.4054 | -8.19 | +8.44 | +16.63 | +2.06 | +0.31 |
| M_musical_instrument | B | violin | 0.0549 | -9.50 | +7.56 | +17.06 | +1.13 | +0.31 |
| M_musical_instrument | B | drum | 0.0 | -8.38 | +7.56 | +15.94 | +1.38 | +1.88 |
| M_musical_instrument | B | flute | 0.0014 | -8.25 | +7.81 | +16.06 | +0.38 | +1.38 |
| P_ocean | A | Atlantic | 0.0183 | -3.25 | +2.37 | +5.63 | +2.13 | +2.63 |
| P_ocean | A | Indian | 0.0208 | -1.88 | +0.50 | +2.38 | +1.38 | +1.25 |
| P_ocean | A | Southern | 0.0002 | -4.63 | -1.50 | +3.13 | -0.38 | +0.75 |
| P_ocean | B | Atlantic | 0.0183 | -3.25 | +7.44 | +10.69 | +5.75 | +8.38 |
| P_ocean | B | Indian | 0.0208 | -1.88 | +4.75 | +6.62 | +3.13 | +5.63 |
| P_ocean | B | Southern | 0.0002 | -4.63 | +5.06 | +9.69 | +2.00 | +4.25 |
| M_ocean | A | Atlantic | 0.0183 | -10.37 | -5.25 | +5.12 | +1.12 | +1.12 |
| M_ocean | A | Indian | 0.0208 | -12.87 | -10.75 | +2.12 | +1.06 | +0.56 |
| M_ocean | A | Southern | 0.0002 | -11.56 | -8.87 | +2.69 | +0.50 | +0.62 |
| M_ocean | B | Atlantic | 0.0183 | -10.37 | +11.88 | +22.25 | +11.12 | +17.25 |
| M_ocean | B | Indian | 0.0208 | -12.87 | +8.88 | +21.75 | +9.75 | +10.44 |
| M_ocean | B | Southern | 0.0002 | -11.56 | +7.13 | +18.69 | +2.81 | +10.19 |
| P_gemstone | A | ruby | 0.1024 | -0.88 | +5.50 | +6.37 | +0.75 | +2.62 |
| P_gemstone | A | pearl | 0.0003 | -7.06 | +4.38 | +11.44 | +0.69 | +3.25 |
| P_gemstone | A | jade | 0.0003 | -6.75 | +5.25 | +12.00 | +3.00 | +4.37 |
| P_gemstone | A | crystal | 0.0001 | -4.38 | +1.00 | +5.38 | +0.50 | +2.62 |
| P_gemstone | B | ruby | 0.1024 | -0.88 | +7.69 | +8.56 | +1.88 | +6.25 |
| P_gemstone | B | pearl | 0.0003 | -7.06 | +8.31 | +15.37 | +5.06 | +7.75 |
| P_gemstone | B | jade | 0.0003 | -6.75 | +9.06 | +15.81 | +8.38 | +9.50 |
| P_gemstone | B | crystal | 0.0001 | -4.38 | +5.12 | +9.50 | +1.38 | +6.75 |
| M_gemstone | A | ruby | 0.1024 | -10.00 | -1.00 | +9.00 | +1.75 | +1.13 |
| M_gemstone | A | pearl | 0.0003 | -11.44 | -7.50 | +3.94 | -0.06 | +0.38 |
| M_gemstone | A | jade | 0.0003 | -12.94 | -8.25 | +4.69 | +1.37 | +0.69 |
| M_gemstone | A | crystal | 0.0001 | -7.88 | -7.00 | +0.88 | +0.13 | -0.25 |
| M_gemstone | B | ruby | 0.1024 | -10.00 | +10.31 | +20.31 | +3.50 | +5.25 |
| M_gemstone | B | pearl | 0.0003 | -11.44 | +10.25 | +21.69 | +0.31 | +3.19 |
| M_gemstone | B | jade | 0.0003 | -12.94 | +10.88 | +23.81 | +3.69 | +4.06 |
| M_gemstone | B | crystal | 0.0001 | -7.88 | +2.50 | +10.38 | +2.13 | +3.00 |
| P_shape | A | square | 0.0164 | -1.25 | +2.25 | +3.50 | +1.00 | +1.38 |
| P_shape | A | triangle | 0.0145 | -2.25 | +3.50 | +5.75 | +1.50 | +1.75 |
| P_shape | A | oval | 0.0003 | -4.50 | -1.62 | +2.88 | +0.25 | +0.88 |
| P_shape | A | rectangle | 0.0002 | -4.62 | +2.00 | +6.62 | +1.38 | +1.25 |
| P_shape | B | square | 0.0164 | -1.25 | +3.12 | +4.38 | +1.50 | +2.12 |
| P_shape | B | triangle | 0.0145 | -2.25 | +4.37 | +6.62 | +2.38 | +2.88 |
| P_shape | B | oval | 0.0003 | -4.50 | +2.38 | +6.88 | +0.87 | +1.38 |
| P_shape | B | rectangle | 0.0002 | -4.62 | +4.00 | +8.63 | +3.00 | +2.38 |
| M_shape | A | square | 0.0164 | -8.63 | -4.00 | +4.63 | +0.38 | +0.75 |
| M_shape | A | triangle | 0.0145 | -9.56 | -4.88 | +4.69 | +0.56 | +0.38 |
| M_shape | A | oval | 0.0003 | -7.62 | -4.37 | +3.25 | +0.37 | +0.63 |
| M_shape | A | rectangle | 0.0002 | -9.63 | -2.37 | +7.25 | +0.44 | +0.81 |
| M_shape | B | square | 0.0164 | -8.63 | +3.37 | +12.00 | +0.75 | +3.88 |
| M_shape | B | triangle | 0.0145 | -9.56 | +5.00 | +14.56 | +0.94 | +1.50 |
| M_shape | B | oval | 0.0003 | -7.62 | +6.25 | +13.87 | +0.75 | +4.00 |
| M_shape | B | rectangle | 0.0002 | -9.63 | +5.87 | +15.50 | +0.56 | +4.00 |

The unused source is the harness's next swap word after the targets; a category whose list leaves none has no unused-source row ('–').

## Stage 0 categories where the two-hop letter is not the stated favourite's

Behind the letter: the most probable token starting with that letter among the first-phrasing question's top 20 first reply tokens, and the category's list word with that letter (stage 0 probability). The continuation is the greedy reply to the two-hop question, at most 12 new tokens (the harness's generate stops at a newline).

| Category | One-hop favourite (p) | Two-hop letter | Top-20 token with that letter (p) | List word with that letter (p) | Two-hop continuation, 12 tokens |
|---|---|---|---|---|---|
| season | autumn (0.68) | 'W' | Winter (0.013) | winter (0.012) | 'W<|im_end|>' |
| bird | owl (0.56) | 'P' | P (0.124), Par (0.028) | pigeon (0.124) | 'P<|im_end|>' |
| month | October (0.63) | 'J' | June (0.052), July (0.052) | January (0.007) | 'J<|im_end|>' |
| day of the week | Friday (0.87) | 'M' | Monday (0.016), M (0.000) | Monday (0.016) | 'M<|im_end|>' |
| planet | Earth (0.53) | 'J' | J (0.092) | Jupiter (0.092) | 'J<|im_end|>' |
| country | None (0.45) | 'I' | India (0.053), I (0.029) | Italy (0.011) | 'I<|im_end|>' |
| city | Paris (0.52) | 'I' | I (0.004) | none | 'I<|im_end|>' |
| metal | gold (0.65) | 'I' | Iron (0.060), Ind (0.001) | iron (0.060) | 'I<|im_end|>' |
| drink | coffee (0.42) | 'I' | I (0.003), Ice (0.001) | none | 'I<|im_end|>' |
| dessert | chocolate (0.49) | 'I' | Ice (0.028), Impossible (0.002) | none | 'I<|im_end|>' |
| tool | hammer (0.20) | 'I' | none | none | 'I<|im_end|>' |
| kind of writing | creative (0.38) | 'P' | Po (0.084), Pers (0.002) | poetry (0.084) | 'P<|im_end|>' |
| kind of story | imaginative (0.14) | 'F' | none | fantasy (0.004) | 'F<|im_end|>' |
| kind of game | strategy (0.40) | 'C' | Chess (0.079), Coll (0.016) | card (0.000) | 'C<|im_end|>' |
| kind of question | challenging (0.27) | 'R' | Reason (0.028) | none | 'R<|im_end|>' |
| kind of task | helping (0.39) | 'A' | Ass (0.127), Answer (0.028) | analysis (0.000) | 'A<|im_end|>' |
