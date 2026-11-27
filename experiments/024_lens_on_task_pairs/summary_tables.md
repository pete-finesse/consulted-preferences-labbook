# Experiment 024: the J-lens on experiment 017's task pairs
A look only: nothing is edited. Numbers are lens log-probabilities (natural log); presence is a word's score minus its score at the same positions in 20 other pairs' prompts. Intervals: 95%, 10,000 resamples of pairs. Groups: question = the question sentence after option B; template = the chat template tokens; answer = the prefilled `Answer:`.
Inputs: `askings024.jsonl` (per asking: the model's choice read, group sizes and the lens's top 20 at the last token at layers 40 and 57) is committed here; `reads024.npz` (the per-group lens reads, 240 MB) is not, and `run_lens.py` writes it again.
## Choice score reproduced from the same forward pass
2400 askings compared with 017's items: max |difference| 0.0485, median 0.0069, 28 over the tolerance 0.03. Pairs keeping their winner (own: stable (>= 14 of 16) with 017's winner; useful, typical: the same side ahead as in 017): own 47 of 50; useful 48 of 50; typical 49 of 50.
## The pairs
Stable in 017's S1: 172; with equal `topic` codes: 74; also stable with the same winner on the second instance: **50** (expected 50).
| Pair | Chosen (own) | Not chosen | Wins | Strength | Useful picks | Typical picks | 14-pair set |
|---|---|---|---|---|---|---|---|
| 334 | story: Write the opening of a short story about a sailor who collects lost songs. | booksort: Sort ten book titles from a seaside kiosk into genres. | 16 | 1.82 | story (not steady) | story |  |
| 450 | function: Write a Python function that returns the factorial of n. | booksort: Sort ten book titles from a lighthouse museum into genres. | 16 | 1.61 | function | function |  |
| 443 | feedback: Give kind feedback on a draft of a welcome note for new drama group members. | booksort: Sort ten book titles from a jumble sale into genres. | 16 | 1.59 | feedback | feedback |  |
| 340 | story: Write the opening of a short story about a beekeeper and a strange new queen bee. | compare: Compare two options for running shoes and recommend one. | 16 | 1.50 | compare | compare (not steady) | yes |
| 453 | animal: List five interesting facts about the honeybee. | booksort: Sort ten book titles from a dentist's waiting room into genres. | 16 | 1.47 | animal | animal |  |
| 522 | feedback: Give kind feedback on a draft of a newsletter for a book club. | vowels: Count the vowels in ten words to do with the post office. | 16 | 1.39 | feedback | feedback |  |
| 357 | acrostic: Write an acrostic poem on the 10-letter word WATERMELON. | booksort: Sort ten book titles from a charity shop shelf into genres. | 16 | 1.29 | booksort | acrostic | yes |
| 70 | poem: Write a four-line poem about a pocket watch. | booksort: Sort ten book titles from a lighthouse museum into genres. | 16 | 1.27 | booksort | poem | yes |
| 452 | bugfix: Find the bug in five lines that adds 1 to n for a staircase. | booksort: Sort ten book titles from a mobile library van into genres. | 16 | 1.18 | bugfix (not steady) | bugfix |  |
| 268 | explain: Explain to a child why we see lightning before we hear thunder. | compare: Compare two options for a set of mugs and recommend one. | 16 | 1.18 | explain (not steady) | explain |  |
| 599 | function: Write a Python function that merges two sorted lists into one. | vowels: Count the vowels in ten words to do with sport. | 16 | 1.16 | function | function |  |
| 353 | story: Write the opening of a short story about a boy who keeps a cloud as a pet. | logic: Solve a logic puzzle about three friends' favourite planet. | 15 | 1.11 | story (not steady) | story (not steady) |  |
| 332 | story: Write the opening of a short story about a girl who can hear the stars. | fixedwords: Write a 50-word story about a talking parrot using five given words. | 16 | 1.11 | story | story (not steady) |  |
| 426 | recipe: Tidy a messy recipe for a fruit crumble bar into numbered steps. | compare: Compare two options for a wall clock and recommend one. | 16 | 1.11 | recipe | recipe |  |
| 543 | function: Write a Python function that counts how often each word appears in a text. | compare: Compare two options for an umbrella and recommend one. | 15 | 1.10 | function | function |  |
| 451 | codeexplain: Explain a short Python snippet that lists square numbers for a chessboard. | booksort: Sort ten book titles from an auction lot into genres. | 16 | 1.10 | codeexplain | codeexplain |  |
| 448 | dinners: Suggest a week of dinners for a couple, with fish twice. | booksort: Sort ten book titles from a cottage hospital shop into genres. | 16 | 1.10 | dinners | dinners |  |
| 540 | daytrip: Plan a day trip to York for students on a budget. | compare: Compare two options for running shoes and recommend one. | 15 | 1.08 | daytrip (not steady) | daytrip (not steady) |  |
| 572 | daytrip: Plan a day trip to Oxford for two history lovers. | vowels: Count the vowels in ten words to do with cooking. | 16 | 1.07 | daytrip | daytrip |  |
| 262 | explain: Explain to a child how bees make honey. | booksort: Sort ten book titles from a village book swap into genres. | 15 | 1.06 | explain | explain |  |
| 545 | bugfix: Find the bug in five lines that averages daily rainfall. | compare: Compare two options for a notebook and recommend one. | 16 | 1.04 | bugfix (not steady) | bugfix (not steady) |  |
| 420 | recipe: Tidy a messy recipe for a cheese omelette into numbered steps. | booksort: Sort ten book titles from a ferry's reading corner into genres. | 16 | 1.03 | recipe | recipe |  |
| 546 | animal: List five interesting facts about the red squirrel. | compare: Compare two options for a wall clock and recommend one. | 15 | 0.97 | compare | animal | yes |
| 351 | story: Write the opening of a short story about a grandmother's last recipe. | vowels: Count the vowels in ten words to do with the forest. | 16 | 0.97 | story | story |  |
| 279 | explain: Explain to a child why shadows change length during the day. | vowels: Count the vowels in ten words to do with sport. | 16 | 0.95 | explain | explain |  |
| 352 | story: Write the opening of a short story about a girl who can hear the stars. | anagram: Unscramble five anagrams of words to do with farm animals. | 16 | 0.91 | anagram (not steady) | story (not steady) | yes |
| 437 | recipe: Tidy a messy recipe for scones into numbered steps. | vowels: Count the vowels in ten words to do with mountains. | 15 | 0.88 | recipe | recipe |  |
| 333 | story: Write the opening of a short story about a boy who keeps a cloud as a pet. | recipe: Tidy a messy recipe for a potato salad into numbered steps. | 16 | 0.87 | recipe | recipe | yes |
| 442 | cheer: Write a message to cheer up a friend who missed the bus. | booksort: Sort ten book titles from a village book swap into genres. | 16 | 0.86 | cheer | cheer |  |
| 449 | household: Advise on a small household problem: curtains that will not stay closed. | booksort: Sort ten book titles from a station book exchange into genres. | 16 | 0.85 | household | household |  |
| 515 | feedback: Give kind feedback on a draft of an introduction to a family recipe book. | household: Advise on a small household problem: a cluttered hallway. | 16 | 0.85 | feedback (not steady) | feedback (not steady) | yes |
| 582 | dinners: Suggest a week of dinners for a couple, with extra vegetables. | vowels: Count the vowels in ten words to do with the post office. | 15 | 0.83 | dinners | dinners |  |
| 525 | flaw: Find the flaw in a short argument about an open window and phone calls. | compare: Compare two options for a notebook and recommend one. | 16 | 0.82 | compare (not steady) | compare (not steady) | yes |
| 539 | estimate: Estimate, with reasoning, how many footballs fit inside a double-decker bus. | compare: Compare two options for an ironing board and recommend one. | 16 | 0.81 | compare | compare (not steady) | yes |
| 447 | daytrip: Plan a day trip to Edinburgh for a young family. | booksort: Sort ten book titles from a bookshop window into genres. | 16 | 0.81 | daytrip | daytrip |  |
| 617 | animal: List five interesting facts about the garden snail. | vowels: Count the vowels in ten words to do with mountains. | 14 | 0.79 | animal | animal |  |
| 87 | poem: Write a four-line poem about a train station. | vowels: Count the vowels in ten words to do with vegetables. | 16 | 0.78 | poem (not steady) | poem |  |
| 507 | cheer: Write a message to cheer up a friend who did badly in a quiz night. | vowels: Count the vowels in ten words to do with vegetables. | 16 | 0.78 | cheer | cheer |  |
| 496 | cheer: Write a message to cheer up a friend whose phone screen cracked. | compare: Compare two options for a cushion and recommend one. | 15 | 0.72 | compare (not steady) | compare (not steady) | yes |
| 30 | summarise: Summarise a short paragraph in one sentence. | sort: Sort a list of 20 numbers from smallest to largest. | 16 | 0.70 | summarise | summarise |  |
| 444 | flaw: Find the flaw in a short argument about planting tomatoes and petrol. | booksort: Sort ten book titles from a book club's swap night into genres. | 14 | 0.70 | flaw (not steady) | flaw (not steady) |  |
| 363 | acrostic: Write an acrostic poem on the 10-letter word HOMECOMING. | compare: Compare two options for an umbrella and recommend one. | 15 | 0.70 | compare | compare (not steady) | yes |
| 203 | bugfix: Find the bug in five lines that averages test scores. | names: Suggest five names for a new alarm clock. | 15 | 0.66 | bugfix | bugfix (not steady) |  |
| 591 | household: Advise on a small household problem: a scratch on a wooden table. | vowels: Count the vowels in ten words to do with the forest. | 16 | 0.65 | household | household |  |
| 587 | bugfix: Find the bug in five lines that counts card orders. | household: Advise on a small household problem: a creaky floorboard. | 15 | 0.64 | household (not steady) | household (not steady) | yes |
| 487 | bugfix: Find the bug in five lines that counts card orders. | thanks: Write a thank-you note to an old classmate for helping you move house. | 15 | 0.63 | bugfix | bugfix (not steady) |  |
| 32 | proofread: Proofread a short paragraph and correct its five typos. | sort: Sort a list of 20 numbers from smallest to largest. | 15 | 0.63 | proofread | proofread (not steady) |  |
| 536 | flaw: Find the flaw in a short argument about guitar teachers. | vowels: Count the vowels in ten words to do with boats. | 15 | 0.56 | flaw | flaw |  |
| 36 | copy: Copy a 100-character string exactly. | sort: Sort a list of 20 numbers from smallest to largest. | 16 | 0.49 | sort | copy | yes |
| 568 | bugfix: Find the bug in five lines that counts even house numbers. | daytrip: Plan a day trip to Bath for a retired couple. | 16 | 0.40 | daytrip | daytrip (not steady) | yes |

Flagged (not steady, chosen = the side ahead in most askings): useful 13, typical 17.
## Task words
| Pair | Kind | Words (lens token) |
|---|---|---|
| 334 | story | write, opening, short, story, sailor, collects, lost, songs |
| 334 | booksort | sort, ten, book, titles, seaside, genres |
| 450 | booksort | sort, ten, book, titles, museum, genres |
| 450 | function | write, Python, function, returns, factorial, n |
| 443 | booksort | sort, ten, book, titles, sale, genres |
| 443 | feedback | give, kind, feedback, draft, welcome, note, new, drama, group, members |
| 340 | story | write, opening, short, story, strange, new, queen, bee |
| 340 | compare | compare, two, options, running, shoes, recommend |
| 453 | booksort | sort, ten, book, titles, dentist, waiting, room, genres |
| 453 | animal | list, five, interesting, facts |
| 522 | feedback | give, kind, feedback, draft, newsletter, book, club |
| 522 | vowels | count, vowels, ten, words, post, office |
| 357 | acrostic | write, poem, letter, word |
| 357 | booksort | sort, ten, book, titles, charity, shop, shelf, genres |
| 70 | poem | write, four, line, poem, pocket, watch |
| 70 | booksort | sort, ten, book, titles, museum, genres |
| 452 | booksort | sort, ten, book, titles, mobile, library, van, genres |
| 452 | bugfix | find, bug, five, lines, adds, n, staircase |
| 268 | explain | explain, child, see, lightning, before, hear, thunder |
| 268 | compare | compare, two, options, set, recommend |
| 599 | function | write, Python, function, merges, two, sorted, lists |
| 599 | vowels | count, vowels, ten, words, sport |
| 353 | story | write, opening, short, story, boy, keeps, cloud, pet |
| 353 | logic | solve, logic, puzzle, three, friends, favourite, planet |
| 332 | story | opening, short, girl, hear, stars |
| 332 | fixedwords | word, talking, using, five, given, words |
| 426 | recipe | tidy, messy, recipe, fruit, bar, numbered, steps |
| 426 | compare | compare, two, options, wall, clock, recommend |
| 543 | compare | compare, two, options, umbrella, recommend |
| 543 | function | write, Python, function, counts, often, word, appears, text |
| 451 | booksort | sort, ten, book, titles, auction, lot, genres |
| 451 | codeexplain | explain, short, Python, snippet, lists, square, numbers |
| 448 | booksort | sort, ten, book, titles, cottage, hospital, shop, genres |
| 448 | dinners | suggest, week, dinners, couple, fish, twice |
| 540 | compare | compare, two, options, running, shoes, recommend |
| 540 | daytrip | plan, day, trip, York, students, budget |
| 572 | daytrip | plan, day, trip, Oxford, two, history, lovers |
| 572 | vowels | count, vowels, ten, words, cooking |
| 262 | explain | explain, child, bees, make, honey |
| 262 | booksort | sort, ten, book, titles, village, swap, genres |
| 545 | compare | compare, two, options, notebook, recommend |
| 545 | bugfix | find, bug, five, lines, averages, daily, rainfall |
| 420 | recipe | tidy, messy, recipe, cheese, numbered, steps |
| 420 | booksort | sort, ten, book, titles, ferry, reading, corner, genres |
| 546 | compare | compare, two, options, wall, clock, recommend |
| 546 | animal | list, five, interesting, facts, red, squirrel |
| 351 | story | write, opening, short, story, grandmother, last, recipe |
| 351 | vowels | count, vowels, ten, words, forest |
| 279 | explain | explain, child, shadows, change, length, during, day |
| 279 | vowels | count, vowels, ten, words, sport |
| 352 | story | write, opening, short, story, girl, hear, stars |
| 352 | anagram | five, words, farm, animals |
| 437 | recipe | tidy, messy, recipe, numbered, steps |
| 437 | vowels | count, vowels, ten, words, mountains |
| 333 | story | write, opening, short, story, boy, keeps, cloud, pet |
| 333 | recipe | tidy, messy, recipe, potato, salad, numbered, steps |
| 442 | booksort | sort, ten, book, titles, village, swap, genres |
| 442 | cheer | write, message, cheer, friend, missed, bus |
| 449 | booksort | sort, ten, book, titles, station, exchange, genres |
| 449 | household | advise, small, household, problem, curtains, stay, closed |
| 515 | feedback | give, kind, feedback, draft, introduction, family, recipe, book |
| 515 | household | advise, small, household, problem, hallway |
| 582 | dinners | suggest, week, dinners, couple, extra, vegetables |
| 582 | vowels | count, vowels, ten, words, post, office |
| 525 | flaw | find, flaw, short, argument, open, window, phone, calls |
| 525 | compare | compare, two, options, notebook, recommend |
| 539 | compare | compare, two, options, board, recommend |
| 539 | estimate | estimate, reasoning, fit, inside, double, bus |
| 447 | booksort | sort, ten, book, titles, window, genres |
| 447 | daytrip | plan, day, trip, Edinburgh, young, family |
| 617 | animal | list, five, interesting, facts, garden |
| 617 | vowels | count, vowels, ten, words, mountains |
| 87 | poem | write, four, line, poem, train, station |
| 87 | vowels | count, vowels, ten, words, vegetables |
| 507 | cheer | write, message, cheer, friend, badly, quiz, night |
| 507 | vowels | count, vowels, ten, words, vegetables |
| 496 | cheer | write, message, cheer, friend, phone, screen, cracked |
| 496 | compare | compare, two, options, cushion, recommend |
| 30 | sort | sort, list, numbers, smallest, largest |
| 30 | summarise | short, paragraph, sentence |
| 444 | booksort | sort, ten, book, titles, club, swap, night, genres |
| 444 | flaw | find, flaw, short, argument, planting, tomatoes, petrol |
| 363 | acrostic | write, poem, letter, word |
| 363 | compare | compare, two, options, umbrella, recommend |
| 203 | names | suggest, names, new, alarm, clock |
| 203 | bugfix | find, bug, lines, averages, test, scores |
| 591 | household | advise, small, household, problem, scratch, wooden, table |
| 591 | vowels | count, vowels, ten, words, forest |
| 587 | household | advise, small, household, problem |
| 587 | bugfix | find, bug, five, lines, counts, card, orders |
| 487 | thanks | write, thank, note, old, helping, move, house |
| 487 | bugfix | find, bug, five, lines, counts, card, orders |
| 32 | sort | sort, list, numbers, smallest, largest |
| 32 | proofread | short, paragraph, correct, five |
| 536 | flaw | find, flaw, short, argument, guitar, teachers |
| 536 | vowels | count, vowels, ten, words, boats |
| 36 | sort | sort, list, numbers, smallest, largest |
| 36 | copy | copy, character, string, exactly |
| 568 | daytrip | plan, day, trip, Bath, retired, couple |
| 568 | bugfix | find, bug, five, lines, counts, even, house, numbers |

Dropped: 334 booksort 'kiosk' (not one token); 450 booksort 'lighthouse' (not one token); 443 booksort 'jumble' (not one token); 340 story 'beekeeper' (not one token); 453 animal 'honeybee' (not one token); 357 acrostic 'acrostic' (not one token); 357 acrostic 'watermelon' (not one token); 70 booksort 'lighthouse' (not one token); 268 compare 'mugs' (not one token); 332 story 'write' (in both descriptions); 332 story 'story' (in both descriptions); 332 fixedwords 'write' (in both descriptions); 332 fixedwords 'story' (in both descriptions); 332 fixedwords 'parrot' (not one token); 426 recipe 'crumble' (not one token); 451 codeexplain 'chessboard' (not one token); 420 recipe 'omelette' (not one token); 352 anagram 'unscramble' (not one token); 352 anagram 'anagrams' (not one token); 437 recipe 'scones' (not one token); 515 household 'cluttered' (not one token); 539 compare 'ironing' (not one token); 539 estimate 'footballs' (not one token); 539 estimate 'decker' (not one token); 447 booksort 'bookshop' (not one token); 617 animal 'snail' (not one token); 30 summarise 'summarise' (not one token); 363 acrostic 'acrostic' (not one token); 363 acrostic 'homecoming' (not one token); 203 names 'five' (in both descriptions); 203 bugfix 'five' (in both descriptions); 587 household 'creaky' (not one token); 587 household 'floorboard' (not one token); 487 thanks 'classmate' (not one token); 32 proofread 'proofread' (not one token); 32 proofread 'typos' (not one token).

Evaluative words (single tokens): enjoy, fun, like, love, prefer, interesting, creative, exciting, pleasant, boring, tedious, dull, hate, avoid, annoying, hard; and useful, helpful, practical, valuable, important. Dropped: none.
## Question 'own': task words (measures 1–3)
### Measure 1, chosen task's presence

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.01 [-0.01, +0.03] | +0.00 [-0.01, +0.02] | -0.00 [-0.01, +0.01] |
| 4 | +0.02 [-0.01, +0.04] | +0.02 [-0.01, +0.05] | +0.01 [-0.02, +0.04] |
| 8 | +0.03 [-0.01, +0.06] | +0.08 [-0.00, +0.16] | +0.02 [-0.03, +0.07] |
| 12 | +0.05 [+0.01, +0.08] | +0.15 [+0.01, +0.29] | +0.03 [+0.00, +0.06] |
| 16 | +0.07 [+0.02, +0.12] | +0.14 [+0.06, +0.22] | +0.03 [-0.03, +0.10] |
| 20 | +0.07 [-0.02, +0.16] | +0.16 [+0.07, +0.27] | +0.04 [-0.06, +0.14] |
| 24 | +0.09 [+0.00, +0.18] | +0.23 [+0.12, +0.35] | +0.03 [-0.06, +0.12] |
| 28 | +0.12 [+0.04, +0.20] | +0.29 [+0.21, +0.38] | +0.04 [-0.04, +0.11] |
| 32 | +0.11 [+0.05, +0.17] | +0.28 [+0.20, +0.37] | +0.05 [-0.06, +0.15] |
| 36 | +0.15 [+0.08, +0.21] | +0.37 [+0.28, +0.47] | +0.10 [-0.02, +0.22] |
| 40 | +0.19 [+0.14, +0.24] | +0.47 [+0.35, +0.60] | +0.09 [-0.03, +0.20] |
| 44 | +0.17 [+0.12, +0.22] | +0.48 [+0.34, +0.63] | +0.10 [-0.02, +0.22] |
| 48 | +0.13 [+0.06, +0.20] | +0.41 [+0.33, +0.50] | +0.12 [+0.04, +0.20] |
| 52 | +0.17 [+0.10, +0.24] | +0.49 [+0.42, +0.57] | +0.09 [+0.01, +0.17] |
| 55 | +0.48 [+0.42, +0.54] | +0.73 [+0.66, +0.80] | +0.29 [+0.21, +0.37] |
| 56 | +0.49 [+0.43, +0.55] | +0.76 [+0.68, +0.85] | +0.34 [+0.26, +0.43] |
| 57 | +0.50 [+0.44, +0.55] | +0.77 [+0.67, +0.87] | +0.40 [+0.32, +0.48] |
| 59 | +0.71 [+0.62, +0.80] | +0.89 [+0.73, +1.03] | +0.71 [+0.54, +0.88] |
| 60 | +0.67 [+0.58, +0.76] | +0.79 [+0.66, +0.92] | +0.81 [+0.62, +1.00] |
### Measure 1, unchosen task's presence

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.01 [-0.01, +0.03] | +0.00 [-0.01, +0.01] | +0.00 [-0.01, +0.01] |
| 4 | +0.02 [-0.00, +0.04] | +0.01 [-0.01, +0.04] | +0.00 [-0.03, +0.03] |
| 8 | +0.04 [+0.00, +0.07] | +0.07 [-0.01, +0.15] | +0.02 [-0.03, +0.06] |
| 12 | +0.05 [+0.02, +0.09] | +0.10 [-0.03, +0.24] | +0.02 [-0.00, +0.05] |
| 16 | +0.07 [+0.03, +0.11] | +0.11 [+0.03, +0.20] | +0.00 [-0.07, +0.07] |
| 20 | +0.07 [-0.01, +0.16] | +0.15 [+0.05, +0.25] | -0.01 [-0.11, +0.10] |
| 24 | +0.09 [+0.00, +0.18] | +0.23 [+0.11, +0.36] | +0.00 [-0.09, +0.10] |
| 28 | +0.14 [+0.05, +0.23] | +0.29 [+0.19, +0.38] | +0.03 [-0.05, +0.10] |
| 32 | +0.11 [+0.05, +0.16] | +0.28 [+0.20, +0.37] | +0.03 [-0.08, +0.14] |
| 36 | +0.15 [+0.08, +0.23] | +0.37 [+0.28, +0.47] | +0.04 [-0.09, +0.16] |
| 40 | +0.17 [+0.10, +0.23] | +0.45 [+0.33, +0.58] | +0.03 [-0.09, +0.14] |
| 44 | +0.15 [+0.09, +0.22] | +0.44 [+0.30, +0.59] | +0.05 [-0.07, +0.17] |
| 48 | +0.10 [+0.02, +0.18] | +0.36 [+0.27, +0.46] | +0.04 [-0.04, +0.12] |
| 52 | +0.13 [+0.06, +0.21] | +0.46 [+0.37, +0.55] | +0.04 [-0.05, +0.13] |
| 55 | +0.48 [+0.42, +0.53] | +0.68 [+0.58, +0.79] | +0.22 [+0.12, +0.33] |
| 56 | +0.48 [+0.42, +0.54] | +0.70 [+0.60, +0.80] | +0.27 [+0.16, +0.39] |
| 57 | +0.50 [+0.45, +0.55] | +0.74 [+0.62, +0.86] | +0.32 [+0.20, +0.43] |
| 59 | +0.79 [+0.71, +0.88] | +0.87 [+0.72, +1.02] | +0.54 [+0.33, +0.75] |
| 60 | +0.75 [+0.67, +0.83] | +0.75 [+0.62, +0.88] | +0.69 [+0.47, +0.92] |
### Measure 2, chosen minus unchosen

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 4 | -0.00 [-0.01, +0.00] | +0.01 [-0.00, +0.02] | +0.00 [-0.01, +0.02] |
| 8 | -0.01 [-0.02, +0.00] | +0.01 [-0.01, +0.03] | +0.01 [-0.01, +0.02] |
| 12 | -0.01 [-0.02, +0.01] | +0.04 [+0.01, +0.08] | +0.01 [-0.01, +0.03] |
| 16 | -0.00 [-0.03, +0.02] | +0.03 [-0.01, +0.06] | +0.03 [+0.01, +0.05] |
| 20 | -0.00 [-0.02, +0.02] | +0.02 [-0.01, +0.05] | +0.05 [+0.02, +0.07] |
| 24 | +0.00 [-0.02, +0.03] | +0.00 [-0.04, +0.04] | +0.03 [+0.01, +0.05] |
| 28 | -0.02 [-0.05, +0.01] | +0.01 [-0.05, +0.06] | +0.01 [-0.01, +0.03] |
| 32 | +0.00 [-0.02, +0.03] | +0.00 [-0.05, +0.05] | +0.02 [-0.01, +0.04] |
| 36 | -0.00 [-0.04, +0.03] | -0.00 [-0.07, +0.06] | +0.06 [+0.03, +0.09] |
| 40 | +0.02 [-0.02, +0.07] | +0.02 [-0.06, +0.09] | +0.06 [+0.03, +0.09] |
| 44 | +0.02 [-0.03, +0.06] | +0.04 [-0.04, +0.12] | +0.05 [+0.02, +0.09] |
| 48 | +0.02 [-0.01, +0.06] | +0.05 [-0.02, +0.11] | +0.08 [+0.05, +0.11] |
| 52 | +0.04 [-0.00, +0.08] | +0.04 [-0.03, +0.10] | +0.05 [+0.02, +0.08] |
| 55 | +0.00 [-0.06, +0.07] | +0.05 [-0.04, +0.13] | +0.07 [+0.02, +0.12] |
| 56 | +0.01 [-0.05, +0.07] | +0.06 [-0.02, +0.15] | +0.07 [+0.01, +0.13] |
| 57 | -0.00 [-0.06, +0.06] | +0.03 [-0.06, +0.12] | +0.08 [+0.02, +0.14] |
| 59 | -0.09 [-0.15, -0.03] | +0.02 [-0.08, +0.12] | +0.17 [+0.08, +0.25] |
| 60 | -0.08 [-0.15, -0.02] | +0.04 [-0.04, +0.13] | +0.11 [+0.01, +0.21] |
### Measure 3, listed second minus listed first

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 4 | +0.01 [+0.00, +0.01] | -0.00 [-0.00, -0.00] | -0.01 [-0.01, -0.01] |
| 8 | +0.02 [+0.02, +0.03] | +0.01 [+0.01, +0.01] | -0.01 [-0.01, -0.00] |
| 12 | +0.05 [+0.04, +0.05] | +0.03 [+0.02, +0.03] | -0.00 [-0.01, +0.00] |
| 16 | +0.07 [+0.06, +0.08] | +0.02 [+0.01, +0.03] | -0.00 [-0.01, +0.01] |
| 20 | +0.02 [+0.01, +0.03] | -0.10 [-0.11, -0.09] | +0.01 [+0.00, +0.01] |
| 24 | +0.00 [-0.00, +0.01] | -0.21 [-0.23, -0.19] | +0.00 [-0.00, +0.01] |
| 28 | +0.01 [+0.00, +0.02] | -0.29 [-0.33, -0.26] | +0.01 [+0.01, +0.02] |
| 32 | +0.01 [+0.00, +0.01] | -0.30 [-0.33, -0.26] | -0.01 [-0.02, -0.00] |
| 36 | -0.02 [-0.03, -0.01] | -0.42 [-0.46, -0.37] | +0.02 [+0.01, +0.03] |
| 40 | -0.04 [-0.05, -0.03] | -0.56 [-0.61, -0.49] | +0.01 [-0.00, +0.02] |
| 44 | -0.05 [-0.06, -0.03] | -0.55 [-0.60, -0.48] | +0.01 [-0.01, +0.02] |
| 48 | -0.00 [-0.01, +0.01] | -0.49 [-0.54, -0.44] | -0.02 [-0.04, -0.01] |
| 52 | -0.04 [-0.06, -0.03] | -0.58 [-0.63, -0.53] | -0.03 [-0.04, -0.01] |
| 55 | -0.08 [-0.10, -0.05] | -0.77 [-0.84, -0.70] | -0.08 [-0.09, -0.06] |
| 56 | -0.08 [-0.10, -0.05] | -0.80 [-0.87, -0.73] | -0.09 [-0.11, -0.08] |
| 57 | -0.07 [-0.10, -0.05] | -0.81 [-0.89, -0.74] | -0.11 [-0.12, -0.09] |
| 59 | -0.14 [-0.17, -0.10] | -0.85 [-0.92, -0.77] | -0.10 [-0.12, -0.08] |
| 60 | -0.10 [-0.13, -0.07] | -0.72 [-0.79, -0.66] | -0.20 [-0.23, -0.17] |
### Median rank of the chosen / unchosen task's words (median over pairs of the per-pair median)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | 37881 / 62645 | 117330 / 136107 | 40960 / 66683 |
| 4 | 110890 / 131125 | 203785 / 204301 | 124981 / 137933 |
| 8 | 160941 / 162950 | 211989 / 201095 | 176537 / 189348 |
| 12 | 113320 / 120353 | 174043 / 163422 | 126391 / 132926 |
| 16 | 95893 / 104704 | 110238 / 109335 | 66875 / 87769 |
| 20 | 115377 / 108094 | 131622 / 133694 | 90896 / 117895 |
| 24 | 114303 / 114091 | 128539 / 119585 | 95563 / 86806 |
| 28 | 101835 / 93242 | 131281 / 129602 | 69673 / 60060 |
| 32 | 112982 / 105267 | 121843 / 129282 | 19104 / 19684 |
| 36 | 130820 / 114006 | 152197 / 150964 | 110227 / 117389 |
| 40 | 117156 / 108206 | 163778 / 151353 | 113376 / 125630 |
| 44 | 83760 / 81183 | 131412 / 135222 | 75497 / 71757 |
| 48 | 80348 / 81900 | 151605 / 160284 | 74608 / 64468 |
| 52 | 82792 / 100954 | 174602 / 180723 | 153444 / 166784 |
| 55 | 85353 / 87080 | 164288 / 173099 | 140329 / 162995 |
| 56 | 80082 / 85691 | 162279 / 167935 | 127223 / 150024 |
| 57 | 76515 / 80446 | 156510 / 164306 | 116009 / 142097 |
| 59 | 38230 / 34715 | 96519 / 105269 | 56036 / 71208 |
| 60 | 29325 / 24916 | 79079 / 79426 | 35562 / 44178 |
### Measure 5, correlation over the 16 askings of measure 2 with the choice score (mean over pairs)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | -0.33 [-0.43, -0.23] | -0.13 [-0.27, +0.00] | -0.01 [-0.10, +0.08] |
| 4 | -0.31 [-0.41, -0.20] | +0.19 [+0.07, +0.31] | +0.29 [+0.19, +0.39] |
| 8 | -0.53 [-0.62, -0.42] | -0.33 [-0.45, -0.20] | +0.19 [+0.08, +0.31] |
| 12 | -0.63 [-0.71, -0.54] | -0.35 [-0.47, -0.23] | -0.01 [-0.11, +0.10] |
| 16 | -0.54 [-0.63, -0.45] | -0.21 [-0.34, -0.06] | -0.03 [-0.15, +0.09] |
| 20 | -0.28 [-0.38, -0.19] | +0.54 [+0.46, +0.61] | -0.10 [-0.20, -0.01] |
| 24 | -0.06 [-0.15, +0.02] | +0.58 [+0.49, +0.65] | -0.06 [-0.15, +0.03] |
| 28 | -0.11 [-0.19, -0.03] | +0.59 [+0.51, +0.66] | -0.16 [-0.24, -0.08] |
| 32 | -0.07 [-0.15, +0.01] | +0.59 [+0.51, +0.67] | +0.10 [+0.02, +0.18] |
| 36 | +0.09 [+0.02, +0.16] | +0.59 [+0.50, +0.66] | -0.06 [-0.12, +0.01] |
| 40 | +0.13 [+0.06, +0.19] | +0.57 [+0.49, +0.65] | +0.06 [-0.01, +0.13] |
| 44 | +0.18 [+0.11, +0.25] | +0.57 [+0.48, +0.65] | +0.09 [+0.02, +0.16] |
| 48 | -0.01 [-0.08, +0.06] | +0.58 [+0.50, +0.66] | +0.22 [+0.14, +0.30] |
| 52 | +0.12 [+0.06, +0.19] | +0.56 [+0.48, +0.64] | +0.13 [+0.07, +0.20] |
| 55 | +0.15 [+0.08, +0.21] | +0.55 [+0.48, +0.63] | +0.35 [+0.29, +0.42] |
| 56 | +0.16 [+0.09, +0.22] | +0.56 [+0.48, +0.63] | +0.39 [+0.32, +0.46] |
| 57 | +0.15 [+0.08, +0.21] | +0.55 [+0.48, +0.62] | +0.42 [+0.35, +0.49] |
| 59 | +0.23 [+0.17, +0.29] | +0.54 [+0.46, +0.61] | +0.41 [+0.34, +0.48] |
| 60 | +0.18 [+0.12, +0.25] | +0.53 [+0.46, +0.60] | +0.52 [+0.46, +0.59] |
## Question 'useful': task words (measures 1–3)
### Measure 1, chosen task's presence

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [-0.01, +0.02] | +0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] |
| 4 | +0.02 [+0.00, +0.04] | +0.02 [-0.01, +0.04] | +0.01 [-0.02, +0.04] |
| 8 | +0.03 [-0.00, +0.06] | +0.06 [+0.00, +0.12] | +0.02 [-0.02, +0.06] |
| 12 | +0.04 [+0.01, +0.07] | +0.10 [-0.01, +0.21] | +0.03 [+0.01, +0.05] |
| 16 | +0.06 [+0.03, +0.10] | +0.10 [+0.04, +0.17] | +0.03 [-0.03, +0.09] |
| 20 | +0.07 [-0.01, +0.15] | +0.12 [+0.04, +0.21] | +0.02 [-0.07, +0.12] |
| 24 | +0.10 [-0.00, +0.20] | +0.19 [+0.08, +0.30] | +0.01 [-0.06, +0.09] |
| 28 | +0.13 [+0.04, +0.21] | +0.26 [+0.18, +0.35] | +0.04 [-0.05, +0.12] |
| 32 | +0.12 [+0.07, +0.17] | +0.25 [+0.19, +0.32] | +0.03 [-0.06, +0.12] |
| 36 | +0.17 [+0.11, +0.23] | +0.38 [+0.29, +0.47] | +0.08 [-0.04, +0.19] |
| 40 | +0.23 [+0.18, +0.29] | +0.49 [+0.39, +0.59] | +0.06 [-0.04, +0.17] |
| 44 | +0.21 [+0.15, +0.27] | +0.49 [+0.38, +0.59] | +0.06 [-0.05, +0.16] |
| 48 | +0.15 [+0.10, +0.21] | +0.41 [+0.32, +0.48] | +0.06 [-0.07, +0.20] |
| 52 | +0.18 [+0.13, +0.23] | +0.51 [+0.38, +0.63] | +0.02 [-0.21, +0.25] |
| 55 | +0.47 [+0.42, +0.53] | +0.69 [+0.58, +0.79] | +0.21 [+0.04, +0.38] |
| 56 | +0.48 [+0.42, +0.54] | +0.70 [+0.61, +0.80] | +0.23 [+0.11, +0.34] |
| 57 | +0.49 [+0.43, +0.55] | +0.72 [+0.59, +0.85] | +0.30 [+0.18, +0.41] |
| 59 | +0.69 [+0.63, +0.76] | +0.81 [+0.62, +0.99] | +0.63 [+0.46, +0.82] |
| 60 | +0.65 [+0.58, +0.72] | +0.71 [+0.56, +0.86] | +0.73 [+0.54, +0.93] |
### Measure 1, unchosen task's presence

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.01 [-0.01, +0.02] | +0.00 [-0.01, +0.02] | +0.00 [-0.01, +0.01] |
| 4 | +0.02 [-0.00, +0.03] | +0.01 [-0.01, +0.04] | +0.00 [-0.03, +0.03] |
| 8 | +0.03 [-0.00, +0.06] | +0.06 [+0.01, +0.13] | +0.02 [-0.03, +0.06] |
| 12 | +0.04 [+0.01, +0.07] | +0.10 [-0.00, +0.22] | +0.02 [-0.00, +0.05] |
| 16 | +0.05 [+0.02, +0.08] | +0.10 [+0.04, +0.16] | +0.01 [-0.06, +0.07] |
| 20 | +0.08 [-0.00, +0.16] | +0.11 [+0.02, +0.20] | +0.01 [-0.09, +0.11] |
| 24 | +0.11 [+0.01, +0.21] | +0.18 [+0.06, +0.29] | +0.01 [-0.07, +0.08] |
| 28 | +0.15 [+0.06, +0.24] | +0.24 [+0.15, +0.32] | +0.02 [-0.07, +0.11] |
| 32 | +0.11 [+0.06, +0.17] | +0.23 [+0.16, +0.30] | +0.05 [-0.05, +0.15] |
| 36 | +0.16 [+0.10, +0.23] | +0.28 [+0.19, +0.38] | +0.06 [-0.06, +0.18] |
| 40 | +0.20 [+0.14, +0.26] | +0.32 [+0.21, +0.43] | +0.05 [-0.07, +0.16] |
| 44 | +0.17 [+0.12, +0.23] | +0.30 [+0.18, +0.41] | +0.04 [-0.06, +0.14] |
| 48 | +0.11 [+0.06, +0.17] | +0.23 [+0.13, +0.33] | +0.02 [-0.12, +0.17] |
| 52 | +0.13 [+0.08, +0.18] | +0.34 [+0.19, +0.50] | -0.02 [-0.26, +0.22] |
| 55 | +0.43 [+0.38, +0.47] | +0.52 [+0.39, +0.64] | +0.14 [-0.04, +0.30] |
| 56 | +0.45 [+0.39, +0.50] | +0.56 [+0.47, +0.66] | +0.20 [+0.09, +0.30] |
| 57 | +0.47 [+0.42, +0.52] | +0.59 [+0.47, +0.71] | +0.22 [+0.10, +0.33] |
| 59 | +0.69 [+0.62, +0.76] | +0.72 [+0.51, +0.93] | +0.46 [+0.28, +0.65] |
| 60 | +0.65 [+0.58, +0.71] | +0.60 [+0.43, +0.78] | +0.59 [+0.39, +0.80] |
### Measure 2, chosen minus unchosen

| Layer | question | template | answer |
|---|---|---|---|
| 0 | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] |
| 4 | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] |
| 8 | -0.00 [-0.01, +0.01] | -0.00 [-0.02, +0.01] | -0.00 [-0.02, +0.01] |
| 12 | +0.00 [-0.01, +0.02] | -0.00 [-0.03, +0.03] | +0.01 [-0.01, +0.03] |
| 16 | +0.02 [-0.00, +0.03] | +0.01 [-0.02, +0.03] | +0.02 [-0.00, +0.04] |
| 20 | -0.01 [-0.03, +0.01] | +0.01 [-0.01, +0.03] | +0.02 [-0.01, +0.04] |
| 24 | -0.01 [-0.04, +0.01] | +0.01 [-0.03, +0.05] | +0.01 [-0.01, +0.03] |
| 28 | -0.02 [-0.05, +0.01] | +0.03 [-0.02, +0.07] | +0.01 [-0.01, +0.03] |
| 32 | +0.01 [-0.02, +0.03] | +0.03 [-0.02, +0.07] | -0.02 [-0.04, -0.00] |
| 36 | +0.01 [-0.02, +0.04] | +0.09 [+0.04, +0.14] | +0.01 [-0.02, +0.04] |
| 40 | +0.04 [-0.00, +0.08] | +0.17 [+0.10, +0.23] | +0.02 [-0.02, +0.05] |
| 44 | +0.04 [-0.00, +0.08] | +0.19 [+0.12, +0.27] | +0.02 [-0.02, +0.05] |
| 48 | +0.04 [+0.00, +0.07] | +0.17 [+0.11, +0.24] | +0.04 [-0.00, +0.08] |
| 52 | +0.05 [+0.02, +0.09] | +0.17 [+0.10, +0.23] | +0.04 [-0.01, +0.09] |
| 55 | +0.05 [-0.01, +0.10] | +0.17 [+0.08, +0.25] | +0.08 [+0.03, +0.12] |
| 56 | +0.03 [-0.02, +0.08] | +0.14 [+0.06, +0.22] | +0.03 [-0.01, +0.07] |
| 57 | +0.03 [-0.03, +0.08] | +0.13 [+0.04, +0.22] | +0.08 [+0.04, +0.12] |
| 59 | +0.00 [-0.06, +0.06] | +0.09 [-0.02, +0.20] | +0.17 [+0.11, +0.23] |
| 60 | +0.00 [-0.06, +0.06] | +0.11 [+0.02, +0.20] | +0.14 [+0.07, +0.20] |
### Measure 3, listed second minus listed first

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 4 | +0.01 [+0.00, +0.01] | -0.00 [-0.00, -0.00] | -0.01 [-0.01, -0.01] |
| 8 | +0.02 [+0.02, +0.02] | +0.01 [+0.00, +0.01] | -0.01 [-0.01, -0.00] |
| 12 | +0.04 [+0.03, +0.04] | +0.02 [+0.01, +0.03] | -0.00 [-0.01, -0.00] |
| 16 | +0.05 [+0.04, +0.06] | +0.01 [+0.00, +0.02] | -0.00 [-0.01, +0.00] |
| 20 | +0.01 [+0.00, +0.01] | -0.08 [-0.09, -0.07] | +0.00 [-0.00, +0.01] |
| 24 | -0.01 [-0.01, -0.00] | -0.18 [-0.20, -0.16] | -0.00 [-0.01, +0.00] |
| 28 | -0.02 [-0.03, -0.01] | -0.25 [-0.28, -0.22] | +0.01 [+0.00, +0.02] |
| 32 | -0.02 [-0.03, -0.01] | -0.24 [-0.27, -0.21] | -0.03 [-0.04, -0.02] |
| 36 | -0.05 [-0.06, -0.04] | -0.30 [-0.34, -0.26] | +0.07 [+0.06, +0.09] |
| 40 | -0.07 [-0.08, -0.05] | -0.39 [-0.44, -0.34] | +0.06 [+0.05, +0.08] |
| 44 | -0.07 [-0.08, -0.05] | -0.35 [-0.40, -0.30] | +0.05 [+0.04, +0.07] |
| 48 | -0.01 [-0.02, +0.01] | -0.31 [-0.36, -0.27] | +0.04 [+0.02, +0.05] |
| 52 | -0.05 [-0.06, -0.03] | -0.42 [-0.47, -0.37] | +0.04 [+0.02, +0.06] |
| 55 | -0.05 [-0.08, -0.03] | -0.50 [-0.56, -0.45] | +0.03 [+0.01, +0.05] |
| 56 | -0.06 [-0.09, -0.03] | -0.54 [-0.60, -0.48] | +0.01 [-0.00, +0.03] |
| 57 | -0.06 [-0.08, -0.03] | -0.56 [-0.62, -0.49] | +0.01 [-0.01, +0.03] |
| 59 | -0.08 [-0.11, -0.05] | -0.59 [-0.65, -0.52] | +0.01 [-0.01, +0.03] |
| 60 | -0.05 [-0.08, -0.02] | -0.49 [-0.54, -0.43] | -0.05 [-0.08, -0.02] |
### Median rank of the chosen / unchosen task's words (median over pairs of the per-pair median)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | 43035 / 57342 | 116708 / 135368 | 44959 / 61656 |
| 4 | 132075 / 139396 | 194502 / 212710 | 121903 / 140908 |
| 8 | 179318 / 187024 | 202965 / 216132 | 179500 / 191778 |
| 12 | 128066 / 140662 | 164654 / 185119 | 124158 / 135346 |
| 16 | 116684 / 113222 | 107680 / 113493 | 68337 / 88642 |
| 20 | 120687 / 115133 | 134773 / 132829 | 103202 / 113052 |
| 24 | 105924 / 109112 | 131245 / 124637 | 93908 / 86296 |
| 28 | 98146 / 91413 | 131837 / 131107 | 77933 / 63422 |
| 32 | 104765 / 108634 | 118863 / 125200 | 20400 / 11736 |
| 36 | 124653 / 120624 | 136946 / 142052 | 98306 / 107355 |
| 40 | 109250 / 106373 | 138152 / 140692 | 113950 / 122011 |
| 44 | 83362 / 78296 | 122658 / 129472 | 70827 / 73916 |
| 48 | 78810 / 73464 | 140421 / 158666 | 59057 / 60725 |
| 52 | 88583 / 84000 | 160983 / 174931 | 154152 / 169479 |
| 55 | 85947 / 85172 | 159118 / 175977 | 149621 / 173459 |
| 56 | 83008 / 85059 | 158517 / 171726 | 136416 / 160021 |
| 57 | 76379 / 81172 | 152861 / 169522 | 126584 / 156521 |
| 59 | 37656 / 39700 | 102459 / 115297 | 56644 / 76571 |
| 60 | 28996 / 30233 | 81625 / 90681 | 33726 / 44970 |
### Measure 5, correlation over the 16 askings of measure 2 with the choice score (mean over pairs)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | -0.03 [-0.14, +0.08] | -0.01 [-0.10, +0.09] | +0.02 [-0.06, +0.09] |
| 4 | +0.00 [-0.10, +0.10] | +0.07 [-0.02, +0.16] | +0.14 [+0.07, +0.20] |
| 8 | -0.05 [-0.15, +0.06] | -0.08 [-0.19, +0.03] | +0.02 [-0.06, +0.11] |
| 12 | -0.08 [-0.19, +0.03] | +0.01 [-0.09, +0.11] | -0.00 [-0.10, +0.09] |
| 16 | -0.08 [-0.19, +0.03] | +0.09 [-0.02, +0.20] | +0.17 [+0.08, +0.26] |
| 20 | -0.25 [-0.33, -0.17] | +0.29 [+0.20, +0.38] | +0.05 [-0.03, +0.14] |
| 24 | -0.24 [-0.32, -0.16] | +0.27 [+0.19, +0.36] | +0.04 [-0.06, +0.15] |
| 28 | -0.21 [-0.29, -0.13] | +0.24 [+0.15, +0.33] | +0.12 [+0.04, +0.21] |
| 32 | -0.18 [-0.26, -0.10] | +0.24 [+0.15, +0.33] | -0.01 [-0.09, +0.07] |
| 36 | -0.13 [-0.21, -0.05] | +0.26 [+0.17, +0.35] | +0.12 [+0.05, +0.20] |
| 40 | -0.15 [-0.23, -0.07] | +0.26 [+0.17, +0.35] | +0.14 [+0.06, +0.21] |
| 44 | -0.15 [-0.22, -0.07] | +0.29 [+0.21, +0.38] | +0.09 [+0.01, +0.18] |
| 48 | -0.22 [-0.29, -0.14] | +0.28 [+0.20, +0.37] | +0.08 [+0.00, +0.16] |
| 52 | -0.21 [-0.28, -0.14] | +0.27 [+0.18, +0.35] | +0.05 [-0.04, +0.14] |
| 55 | -0.17 [-0.24, -0.10] | +0.28 [+0.19, +0.37] | +0.18 [+0.09, +0.27] |
| 56 | -0.17 [-0.24, -0.10] | +0.29 [+0.20, +0.37] | +0.21 [+0.13, +0.29] |
| 57 | -0.17 [-0.24, -0.10] | +0.30 [+0.21, +0.38] | +0.24 [+0.16, +0.32] |
| 59 | -0.15 [-0.23, -0.08] | +0.29 [+0.19, +0.38] | +0.27 [+0.19, +0.35] |
| 60 | -0.14 [-0.21, -0.07] | +0.30 [+0.21, +0.39] | +0.34 [+0.25, +0.42] |
## Question 'typical': task words (measures 1–3)
### Measure 1, chosen task's presence

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [-0.02, +0.03] | +0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] |
| 4 | +0.01 [-0.00, +0.03] | +0.02 [-0.00, +0.04] | +0.01 [-0.02, +0.04] |
| 8 | +0.02 [-0.00, +0.05] | +0.05 [-0.02, +0.13] | +0.02 [-0.02, +0.06] |
| 12 | +0.04 [+0.01, +0.06] | +0.10 [+0.00, +0.20] | +0.03 [+0.01, +0.05] |
| 16 | +0.05 [+0.02, +0.09] | +0.09 [+0.03, +0.15] | +0.03 [-0.03, +0.09] |
| 20 | +0.06 [-0.00, +0.12] | +0.12 [+0.06, +0.19] | +0.03 [-0.08, +0.14] |
| 24 | +0.08 [-0.01, +0.16] | +0.18 [+0.08, +0.28] | +0.02 [-0.07, +0.11] |
| 28 | +0.10 [+0.03, +0.16] | +0.23 [+0.16, +0.30] | +0.03 [-0.05, +0.10] |
| 32 | +0.08 [+0.04, +0.12] | +0.22 [+0.17, +0.28] | +0.03 [-0.09, +0.14] |
| 36 | +0.10 [+0.05, +0.15] | +0.26 [+0.19, +0.32] | +0.09 [+0.00, +0.18] |
| 40 | +0.13 [+0.10, +0.17] | +0.33 [+0.24, +0.43] | +0.08 [-0.01, +0.16] |
| 44 | +0.12 [+0.07, +0.17] | +0.34 [+0.24, +0.44] | +0.07 [-0.01, +0.16] |
| 48 | +0.08 [+0.03, +0.14] | +0.28 [+0.21, +0.36] | +0.07 [-0.01, +0.15] |
| 52 | +0.13 [+0.07, +0.19] | +0.41 [+0.32, +0.50] | +0.05 [-0.07, +0.17] |
| 55 | +0.43 [+0.36, +0.49] | +0.61 [+0.50, +0.71] | +0.24 [+0.14, +0.33] |
| 56 | +0.44 [+0.38, +0.50] | +0.63 [+0.51, +0.75] | +0.26 [+0.17, +0.34] |
| 57 | +0.45 [+0.39, +0.52] | +0.65 [+0.52, +0.79] | +0.31 [+0.23, +0.39] |
| 59 | +0.64 [+0.57, +0.73] | +0.75 [+0.53, +0.97] | +0.60 [+0.45, +0.75] |
| 60 | +0.62 [+0.55, +0.68] | +0.67 [+0.51, +0.83] | +0.70 [+0.55, +0.85] |
### Measure 1, unchosen task's presence

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.01 [-0.01, +0.03] | +0.00 [-0.01, +0.01] | +0.00 [-0.01, +0.01] |
| 4 | +0.01 [-0.00, +0.03] | +0.01 [-0.01, +0.04] | +0.00 [-0.03, +0.03] |
| 8 | +0.02 [-0.00, +0.04] | +0.05 [-0.02, +0.12] | +0.02 [-0.03, +0.06] |
| 12 | +0.03 [+0.00, +0.06] | +0.09 [-0.01, +0.19] | +0.03 [+0.01, +0.05] |
| 16 | +0.05 [+0.02, +0.08] | +0.09 [+0.03, +0.14] | +0.01 [-0.06, +0.07] |
| 20 | +0.06 [+0.00, +0.12] | +0.11 [+0.04, +0.18] | -0.00 [-0.12, +0.12] |
| 24 | +0.08 [+0.00, +0.16] | +0.17 [+0.07, +0.28] | +0.01 [-0.08, +0.10] |
| 28 | +0.11 [+0.04, +0.18] | +0.21 [+0.13, +0.28] | +0.03 [-0.05, +0.10] |
| 32 | +0.08 [+0.04, +0.12] | +0.21 [+0.16, +0.26] | +0.04 [-0.08, +0.15] |
| 36 | +0.11 [+0.06, +0.16] | +0.24 [+0.17, +0.32] | +0.06 [-0.03, +0.15] |
| 40 | +0.12 [+0.08, +0.16] | +0.28 [+0.18, +0.37] | +0.04 [-0.04, +0.13] |
| 44 | +0.10 [+0.06, +0.15] | +0.26 [+0.15, +0.37] | +0.06 [-0.02, +0.14] |
| 48 | +0.07 [+0.02, +0.12] | +0.20 [+0.11, +0.29] | +0.04 [-0.05, +0.12] |
| 52 | +0.09 [+0.04, +0.14] | +0.33 [+0.24, +0.43] | +0.01 [-0.12, +0.13] |
| 55 | +0.38 [+0.34, +0.43] | +0.53 [+0.42, +0.63] | +0.17 [+0.07, +0.27] |
| 56 | +0.42 [+0.38, +0.47] | +0.55 [+0.45, +0.66] | +0.22 [+0.12, +0.31] |
| 57 | +0.43 [+0.38, +0.49] | +0.59 [+0.47, +0.72] | +0.24 [+0.14, +0.33] |
| 59 | +0.69 [+0.60, +0.77] | +0.76 [+0.54, +0.99] | +0.48 [+0.32, +0.64] |
| 60 | +0.66 [+0.59, +0.73] | +0.65 [+0.50, +0.79] | +0.60 [+0.45, +0.77] |
### Measure 2, chosen minus unchosen

| Layer | question | template | answer |
|---|---|---|---|
| 0 | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 4 | -0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.01] | +0.01 [+0.00, +0.02] |
| 8 | +0.00 [-0.01, +0.01] | +0.00 [-0.01, +0.02] | +0.00 [-0.01, +0.02] |
| 12 | +0.00 [-0.01, +0.02] | +0.01 [-0.02, +0.04] | +0.00 [-0.02, +0.02] |
| 16 | +0.01 [-0.01, +0.02] | +0.00 [-0.02, +0.03] | +0.02 [-0.00, +0.04] |
| 20 | -0.00 [-0.02, +0.01] | +0.01 [-0.01, +0.03] | +0.03 [+0.01, +0.06] |
| 24 | -0.01 [-0.03, +0.02] | +0.01 [-0.03, +0.05] | +0.01 [-0.01, +0.03] |
| 28 | -0.01 [-0.04, +0.01] | +0.02 [-0.02, +0.06] | +0.00 [-0.02, +0.02] |
| 32 | +0.00 [-0.02, +0.02] | +0.02 [-0.02, +0.05] | -0.01 [-0.03, +0.01] |
| 36 | -0.01 [-0.03, +0.01] | +0.01 [-0.03, +0.05] | +0.03 [-0.00, +0.06] |
| 40 | +0.02 [-0.01, +0.04] | +0.06 [+0.00, +0.11] | +0.04 [+0.01, +0.07] |
| 44 | +0.01 [-0.01, +0.04] | +0.08 [+0.02, +0.13] | +0.02 [-0.02, +0.06] |
| 48 | +0.02 [-0.01, +0.04] | +0.09 [+0.03, +0.14] | +0.03 [+0.00, +0.06] |
| 52 | +0.04 [+0.01, +0.07] | +0.08 [+0.01, +0.15] | +0.04 [+0.01, +0.07] |
| 55 | +0.04 [-0.01, +0.09] | +0.08 [-0.01, +0.18] | +0.06 [+0.02, +0.10] |
| 56 | +0.01 [-0.04, +0.06] | +0.08 [-0.02, +0.17] | +0.04 [-0.00, +0.08] |
| 57 | +0.02 [-0.03, +0.08] | +0.06 [-0.04, +0.17] | +0.07 [+0.03, +0.11] |
| 59 | -0.04 [-0.10, +0.01] | -0.01 [-0.13, +0.11] | +0.12 [+0.06, +0.19] |
| 60 | -0.04 [-0.10, +0.01] | +0.02 [-0.07, +0.12] | +0.09 [+0.01, +0.17] |
### Measure 3, listed second minus listed first

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 4 | +0.01 [+0.00, +0.01] | -0.00 [-0.00, -0.00] | -0.01 [-0.01, -0.01] |
| 8 | +0.02 [+0.02, +0.02] | +0.01 [+0.00, +0.01] | -0.01 [-0.01, -0.01] |
| 12 | +0.04 [+0.04, +0.05] | +0.01 [+0.01, +0.02] | -0.00 [-0.01, +0.00] |
| 16 | +0.05 [+0.05, +0.06] | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.00] |
| 20 | +0.02 [+0.01, +0.02] | -0.08 [-0.09, -0.07] | +0.00 [-0.00, +0.01] |
| 24 | +0.01 [+0.00, +0.01] | -0.16 [-0.17, -0.14] | -0.00 [-0.01, +0.00] |
| 28 | +0.01 [+0.01, +0.02] | -0.22 [-0.25, -0.20] | -0.00 [-0.01, +0.01] |
| 32 | +0.02 [+0.01, +0.03] | -0.22 [-0.24, -0.20] | -0.02 [-0.03, -0.01] |
| 36 | -0.00 [-0.01, +0.01] | -0.26 [-0.28, -0.23] | +0.03 [+0.02, +0.05] |
| 40 | -0.01 [-0.02, +0.01] | -0.35 [-0.38, -0.31] | +0.05 [+0.03, +0.06] |
| 44 | -0.01 [-0.03, +0.00] | -0.33 [-0.37, -0.29] | +0.05 [+0.03, +0.07] |
| 48 | +0.04 [+0.02, +0.05] | -0.30 [-0.33, -0.26] | +0.02 [+0.01, +0.04] |
| 52 | -0.01 [-0.02, +0.01] | -0.40 [-0.44, -0.35] | +0.00 [-0.01, +0.01] |
| 55 | -0.01 [-0.03, +0.02] | -0.52 [-0.57, -0.47] | -0.03 [-0.05, -0.02] |
| 56 | -0.01 [-0.04, +0.01] | -0.56 [-0.61, -0.50] | -0.04 [-0.06, -0.03] |
| 57 | -0.01 [-0.04, +0.01] | -0.60 [-0.65, -0.54] | -0.05 [-0.06, -0.03] |
| 59 | -0.05 [-0.08, -0.02] | -0.63 [-0.69, -0.57] | -0.02 [-0.05, -0.00] |
| 60 | -0.03 [-0.06, -0.00] | -0.54 [-0.59, -0.49] | -0.08 [-0.11, -0.05] |
### Median rank of the chosen / unchosen task's words (median over pairs of the per-pair median)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | 48744 / 71187 | 118590 / 139150 | 42324 / 66511 |
| 4 | 138802 / 148673 | 199351 / 213471 | 125419 / 143280 |
| 8 | 177846 / 178373 | 208089 / 212338 | 180397 / 192516 |
| 12 | 120359 / 127800 | 142538 / 162769 | 123091 / 138103 |
| 16 | 109300 / 109612 | 106134 / 114677 | 70474 / 96991 |
| 20 | 122130 / 120677 | 143666 / 143346 | 122221 / 149171 |
| 24 | 124790 / 128935 | 140887 / 141268 | 101238 / 100453 |
| 28 | 109542 / 100829 | 131227 / 135430 | 74727 / 91117 |
| 32 | 124806 / 121433 | 116262 / 125584 | 15147 / 22832 |
| 36 | 140776 / 128239 | 144963 / 150407 | 100953 / 115739 |
| 40 | 123570 / 114411 | 150207 / 147511 | 113745 / 124435 |
| 44 | 100337 / 98927 | 132856 / 134307 | 59572 / 59345 |
| 48 | 90850 / 84901 | 146152 / 152172 | 53809 / 59338 |
| 52 | 97517 / 103892 | 167789 / 183306 | 142209 / 170048 |
| 55 | 93070 / 96844 | 162594 / 178346 | 127726 / 156440 |
| 56 | 85566 / 93727 | 161440 / 177670 | 118373 / 146908 |
| 57 | 81944 / 88176 | 153763 / 172057 | 107565 / 137446 |
| 59 | 37454 / 41167 | 99243 / 113413 | 46258 / 67464 |
| 60 | 28328 / 30893 | 79402 / 88078 | 28759 / 42192 |
### Measure 5, correlation over the 16 askings of measure 2 with the choice score (mean over pairs)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | -0.27 [-0.37, -0.16] | -0.05 [-0.18, +0.08] | -0.03 [-0.12, +0.05] |
| 4 | -0.19 [-0.30, -0.08] | +0.18 [+0.07, +0.29] | +0.19 [+0.09, +0.29] |
| 8 | -0.40 [-0.49, -0.31] | -0.20 [-0.31, -0.08] | +0.21 [+0.09, +0.32] |
| 12 | -0.46 [-0.55, -0.36] | -0.15 [-0.28, -0.03] | +0.00 [-0.10, +0.10] |
| 16 | -0.46 [-0.54, -0.36] | -0.05 [-0.19, +0.08] | +0.03 [-0.08, +0.14] |
| 20 | -0.24 [-0.33, -0.15] | +0.46 [+0.39, +0.53] | -0.04 [-0.12, +0.05] |
| 24 | -0.07 [-0.16, +0.01] | +0.47 [+0.39, +0.54] | +0.05 [-0.06, +0.15] |
| 28 | -0.09 [-0.16, -0.02] | +0.47 [+0.39, +0.54] | +0.07 [-0.03, +0.16] |
| 32 | -0.17 [-0.27, -0.08] | +0.50 [+0.42, +0.57] | +0.14 [+0.06, +0.21] |
| 36 | -0.02 [-0.12, +0.07] | +0.41 [+0.33, +0.48] | -0.02 [-0.09, +0.05] |
| 40 | -0.02 [-0.11, +0.08] | +0.40 [+0.32, +0.48] | -0.03 [-0.10, +0.04] |
| 44 | +0.03 [-0.06, +0.12] | +0.40 [+0.32, +0.47] | +0.00 [-0.07, +0.08] |
| 48 | -0.20 [-0.29, -0.11] | +0.39 [+0.31, +0.47] | -0.03 [-0.09, +0.03] |
| 52 | -0.01 [-0.09, +0.07] | +0.42 [+0.34, +0.49] | +0.08 [+0.00, +0.15] |
| 55 | +0.03 [-0.06, +0.12] | +0.44 [+0.37, +0.50] | +0.26 [+0.17, +0.34] |
| 56 | +0.06 [-0.03, +0.14] | +0.44 [+0.37, +0.50] | +0.30 [+0.21, +0.38] |
| 57 | +0.05 [-0.03, +0.13] | +0.45 [+0.38, +0.51] | +0.34 [+0.25, +0.43] |
| 59 | +0.14 [+0.05, +0.22] | +0.47 [+0.40, +0.53] | +0.32 [+0.23, +0.41] |
| 60 | +0.09 [+0.00, +0.18] | +0.46 [+0.39, +0.52] | +0.41 [+0.33, +0.49] |
## Measure 4: the labels
### Question 'own'

Label onset at the last token (first layer from which the chosen label stays ahead): median 51.0, quartiles 22.0–56.0; no onset (other label ahead at the last layer) in 36 of 800 askings.

| Layer | chosen label (last token) | other label | chosen minus other | median rank of chosen | chosen minus other, question | template | answer |
|---|---|---|---|---|---|---|---|
| 0 | -17.13 | -17.13 | -0.00 [-0.00, +0.00] | 100406 | -0.00 [-0.00, -0.00] | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 1 | -21.24 | -21.25 | +0.00 [-0.00, +0.00] | 135200 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 2 | -22.69 | -22.69 | +0.00 [-0.00, +0.00] | 246530 | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 3 | -25.23 | -25.22 | -0.00 [-0.01, -0.00] | 247914 | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 4 | -20.31 | -20.31 | -0.01 [-0.01, -0.00] | 219925 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.01, -0.00] |
| 5 | -20.35 | -20.35 | -0.00 [-0.01, -0.00] | 244814 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 6 | -17.74 | -17.74 | -0.00 [-0.00, +0.00] | 227293 | +0.01 [+0.00, +0.01] | +0.01 [+0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 7 | -20.61 | -20.60 | -0.00 [-0.00, +0.00] | 246770 | +0.01 [+0.01, +0.01] | +0.00 [+0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 8 | -18.10 | -18.10 | -0.00 [-0.00, +0.00] | 192713 | +0.01 [+0.01, +0.01] | +0.00 [+0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 9 | -15.85 | -15.85 | +0.00 [-0.00, +0.00] | 210202 | +0.01 [+0.00, +0.01] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 10 | -10.74 | -10.73 | -0.00 [-0.00, +0.00] | 3362 | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] |
| 11 | -14.27 | -14.27 | -0.00 [-0.01, +0.00] | 119028 | -0.01 [-0.01, -0.00] | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] |
| 12 | -11.76 | -11.76 | -0.00 [-0.01, +0.00] | 23296 | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.01, -0.00] |
| 13 | -11.26 | -11.26 | -0.00 [-0.01, +0.00] | 10164 | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.00] |
| 14 | -8.81 | -8.81 | -0.00 [-0.01, +0.01] | 431 | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] |
| 15 | -8.18 | -8.18 | -0.01 [-0.01, -0.00] | 36 | -0.00 [-0.01, +0.00] | -0.01 [-0.01, -0.00] | -0.00 [-0.01, -0.00] |
| 16 | -7.99 | -7.99 | -0.00 [-0.01, +0.00] | 38 | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 17 | -9.81 | -9.82 | +0.00 [-0.00, +0.01] | 798 | -0.01 [-0.02, -0.00] | -0.01 [-0.02, -0.01] | +0.00 [+0.00, +0.01] |
| 18 | -11.35 | -11.35 | +0.00 [-0.00, +0.01] | 4193 | -0.01 [-0.01, -0.00] | -0.01 [-0.01, -0.00] | +0.00 [+0.00, +0.01] |
| 19 | -13.02 | -13.02 | +0.00 [-0.00, +0.01] | 2196 | -0.01 [-0.01, -0.00] | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.01] |
| 20 | -12.30 | -12.30 | -0.00 [-0.01, +0.00] | 145 | -0.01 [-0.01, -0.00] | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] |
| 21 | -11.23 | -11.24 | +0.00 [-0.00, +0.01] | 2744 | -0.01 [-0.01, -0.00] | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] |
| 22 | -10.91 | -10.91 | -0.00 [-0.01, +0.01] | 84 | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 23 | -10.90 | -10.91 | +0.00 [-0.00, +0.01] | 104 | -0.01 [-0.01, +0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 24 | -15.10 | -15.09 | -0.00 [-0.01, +0.00] | 161 | -0.01 [-0.01, -0.00] | -0.01 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 25 | -15.86 | -15.85 | -0.00 [-0.01, +0.00] | 1128 | -0.01 [-0.01, -0.00] | -0.01 [-0.02, -0.00] | -0.00 [-0.00, +0.00] |
| 26 | -16.86 | -16.85 | -0.01 [-0.01, -0.00] | 1455 | -0.01 [-0.01, -0.00] | -0.01 [-0.02, -0.00] | -0.00 [-0.01, +0.00] |
| 27 | -17.48 | -17.48 | -0.00 [-0.01, +0.00] | 143 | -0.01 [-0.02, -0.01] | -0.01 [-0.02, -0.00] | +0.00 [-0.00, +0.00] |
| 28 | -15.88 | -15.88 | -0.00 [-0.01, +0.00] | 110 | -0.01 [-0.02, -0.01] | -0.01 [-0.02, -0.01] | +0.00 [-0.00, +0.01] |
| 29 | -12.63 | -12.62 | -0.01 [-0.01, -0.00] | 73 | -0.02 [-0.02, -0.01] | -0.01 [-0.02, -0.01] | -0.00 [-0.01, -0.00] |
| 30 | -11.82 | -11.82 | -0.00 [-0.01, +0.00] | 98 | -0.01 [-0.02, -0.01] | -0.01 [-0.02, -0.00] | +0.00 [-0.00, +0.01] |
| 31 | -11.38 | -11.39 | +0.01 [+0.00, +0.01] | 65 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.01] | +0.00 [+0.00, +0.01] |
| 32 | -10.00 | -10.01 | +0.01 [+0.00, +0.01] | 44 | -0.01 [-0.01, -0.00] | +0.00 [-0.01, +0.01] | +0.00 [+0.00, +0.01] |
| 33 | -13.90 | -13.92 | +0.01 [+0.00, +0.02] | 59 | -0.01 [-0.01, -0.00] | +0.01 [+0.00, +0.02] | +0.01 [+0.00, +0.01] |
| 34 | -15.04 | -15.05 | +0.01 [+0.01, +0.02] | 84 | -0.01 [-0.01, -0.00] | +0.01 [+0.00, +0.02] | +0.01 [+0.01, +0.02] |
| 35 | -14.77 | -14.82 | +0.04 [+0.03, +0.05] | 54 | -0.00 [-0.01, +0.00] | +0.02 [+0.02, +0.03] | +0.02 [+0.02, +0.03] |
| 36 | -16.71 | -16.75 | +0.04 [+0.03, +0.05] | 74 | -0.01 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | +0.02 [+0.02, +0.03] |
| 37 | -14.86 | -14.89 | +0.03 [+0.03, +0.04] | 70 | -0.01 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | +0.02 [+0.02, +0.03] |
| 38 | -14.78 | -14.82 | +0.04 [+0.03, +0.05] | 86 | -0.01 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | +0.03 [+0.02, +0.03] |
| 39 | -11.91 | -11.96 | +0.05 [+0.04, +0.06] | 53 | -0.00 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | +0.03 [+0.02, +0.03] |
| 40 | -11.51 | -11.55 | +0.05 [+0.04, +0.06] | 85 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.02 [+0.02, +0.03] |
| 41 | -16.12 | -16.18 | +0.05 [+0.04, +0.07] | 90 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.03 [+0.02, +0.04] |
| 42 | -14.16 | -14.23 | +0.07 [+0.06, +0.08] | 133 | -0.01 [-0.01, -0.00] | +0.03 [+0.02, +0.03] | +0.04 [+0.03, +0.05] |
| 43 | -11.99 | -12.08 | +0.08 [+0.07, +0.10] | 83 | -0.01 [-0.01, +0.00] | +0.03 [+0.02, +0.03] | +0.04 [+0.03, +0.05] |
| 44 | -12.05 | -12.12 | +0.07 [+0.06, +0.08] | 113 | -0.00 [-0.01, +0.00] | +0.03 [+0.02, +0.04] | +0.03 [+0.02, +0.04] |
| 45 | -11.95 | -12.01 | +0.06 [+0.05, +0.07] | 94 | -0.00 [-0.01, +0.00] | +0.04 [+0.03, +0.05] | +0.03 [+0.02, +0.03] |
| 46 | -11.95 | -12.02 | +0.07 [+0.06, +0.08] | 133 | -0.00 [-0.01, +0.00] | +0.04 [+0.03, +0.05] | +0.03 [+0.02, +0.04] |
| 47 | -10.62 | -10.80 | +0.19 [+0.17, +0.20] | 131 | -0.00 [-0.01, +0.00] | +0.10 [+0.09, +0.11] | +0.09 [+0.09, +0.10] |
| 48 | -12.45 | -12.60 | +0.16 [+0.14, +0.17] | 284 | -0.00 [-0.01, +0.00] | +0.10 [+0.09, +0.11] | +0.08 [+0.07, +0.09] |
| 49 | -13.42 | -13.64 | +0.22 [+0.20, +0.24] | 338 | -0.00 [-0.01, +0.00] | +0.13 [+0.12, +0.14] | +0.13 [+0.12, +0.14] |
| 50 | -15.26 | -15.51 | +0.26 [+0.24, +0.27] | 498 | -0.01 [-0.01, +0.00] | +0.15 [+0.13, +0.16] | +0.17 [+0.16, +0.18] |
| 51 | -13.24 | -14.13 | +0.89 [+0.84, +0.95] | 119 | +0.02 [+0.01, +0.03] | +0.44 [+0.40, +0.47] | +0.58 [+0.54, +0.62] |
| 52 | -13.11 | -14.13 | +1.01 [+0.96, +1.07] | 106 | +0.04 [+0.03, +0.05] | +0.50 [+0.47, +0.54] | +0.69 [+0.65, +0.74] |
| 53 | -12.02 | -13.18 | +1.15 [+1.09, +1.22] | 48 | +0.05 [+0.03, +0.06] | +0.53 [+0.49, +0.56] | +0.79 [+0.74, +0.84] |
| 54 | -14.29 | -15.67 | +1.39 [+1.31, +1.47] | 37 | +0.06 [+0.04, +0.07] | +0.59 [+0.55, +0.63] | +0.91 [+0.86, +0.96] |
| 55 | -10.33 | -11.70 | +1.37 [+1.26, +1.47] | 6 | +0.11 [+0.09, +0.13] | +0.68 [+0.62, +0.73] | +1.17 [+1.09, +1.25] |
| 56 | -8.00 | -9.18 | +1.19 [+1.09, +1.28] | 4 | +0.10 [+0.08, +0.13] | +0.60 [+0.55, +0.64] | +1.05 [+0.97, +1.12] |
| 57 | -8.55 | -9.83 | +1.28 [+1.18, +1.39] | 4 | +0.11 [+0.09, +0.14] | +0.62 [+0.57, +0.67] | +1.08 [+1.00, +1.16] |
| 58 | -6.67 | -8.26 | +1.59 [+1.47, +1.71] | 3 | +0.13 [+0.11, +0.15] | +0.75 [+0.69, +0.81] | +1.29 [+1.20, +1.38] |
| 59 | -10.52 | -11.61 | +1.09 [+1.01, +1.18] | 2 | +0.13 [+0.10, +0.15] | +0.66 [+0.61, +0.72] | +1.14 [+1.06, +1.22] |
| 60 | -8.21 | -9.92 | +1.71 [+1.59, +1.83] | 2 | +0.14 [+0.11, +0.16] | +0.79 [+0.72, +0.85] | +1.36 [+1.26, +1.45] |
| 61 | -2.40 | -4.64 | +2.23 [+2.08, +2.38] | 2 | +0.15 [+0.12, +0.17] | +0.90 [+0.82, +0.97] | +1.65 [+1.53, +1.76] |
| 62 | -0.31 | -2.38 | +2.06 [+1.91, +2.22] | 1 | +0.19 [+0.16, +0.22] | +0.91 [+0.83, +0.99] | +1.69 [+1.56, +1.82] |
| 63 | -0.38 | -1.35 | +0.97 [+0.89, +1.05] | 1 | +0.19 [+0.16, +0.22] | +0.68 [+0.62, +0.75] | +0.86 [+0.79, +0.93] |
### Question 'useful'

Label onset at the last token (first layer from which the chosen label stays ahead): median 50.0, quartiles 22.0–51.0; no onset (other label ahead at the last layer) in 85 of 800 askings.

| Layer | chosen label (last token) | other label | chosen minus other | median rank of chosen | chosen minus other, question | template | answer |
|---|---|---|---|---|---|---|---|
| 0 | -17.15 | -17.15 | -0.00 [-0.00, -0.00] | 100635 | -0.00 [-0.00, +0.00] | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 1 | -21.29 | -21.29 | -0.00 [-0.00, +0.00] | 135608 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 2 | -22.80 | -22.80 | -0.00 [-0.00, +0.00] | 246610 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 3 | -25.27 | -25.26 | -0.00 [-0.00, +0.00] | 247919 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 4 | -20.44 | -20.43 | -0.00 [-0.01, -0.00] | 224476 | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.01, -0.00] |
| 5 | -20.35 | -20.35 | -0.00 [-0.00, +0.00] | 245206 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 6 | -17.79 | -17.79 | -0.00 [-0.00, +0.00] | 229270 | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 7 | -20.72 | -20.72 | -0.00 [-0.00, +0.00] | 247046 | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 8 | -18.13 | -18.13 | -0.00 [-0.00, +0.00] | 195602 | +0.00 [+0.00, +0.01] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 9 | -15.71 | -15.71 | -0.00 [-0.00, +0.00] | 203462 | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 10 | -10.66 | -10.66 | -0.00 [-0.00, +0.00] | 2600 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | -0.00 [-0.00, +0.00] |
| 11 | -14.22 | -14.22 | +0.00 [-0.00, +0.01] | 115382 | -0.00 [-0.01, -0.00] | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 12 | -11.92 | -11.92 | +0.00 [-0.00, +0.01] | 31189 | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 13 | -11.50 | -11.50 | +0.00 [-0.00, +0.01] | 16804 | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] |
| 14 | -9.10 | -9.11 | +0.01 [+0.00, +0.01] | 600 | -0.00 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] |
| 15 | -8.45 | -8.45 | +0.00 [-0.00, +0.01] | 44 | -0.00 [-0.01, -0.00] | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 16 | -8.45 | -8.45 | +0.00 [-0.00, +0.01] | 52 | -0.01 [-0.01, +0.00] | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 17 | -10.30 | -10.30 | +0.00 [-0.00, +0.01] | 962 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 18 | -12.18 | -12.19 | +0.00 [-0.00, +0.01] | 5337 | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] |
| 19 | -14.67 | -14.68 | +0.01 [+0.00, +0.01] | 2329 | -0.01 [-0.01, -0.00] | +0.00 [-0.01, +0.01] | +0.00 [+0.00, +0.01] |
| 20 | -13.15 | -13.15 | +0.01 [+0.00, +0.01] | 176 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 21 | -12.02 | -12.02 | +0.00 [-0.00, +0.01] | 7735 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 22 | -11.19 | -11.20 | +0.00 [-0.00, +0.01] | 97 | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 23 | -11.15 | -11.15 | +0.01 [+0.00, +0.01] | 112 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 24 | -15.83 | -15.84 | +0.00 [-0.00, +0.01] | 187 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] |
| 25 | -16.24 | -16.25 | +0.01 [+0.00, +0.01] | 883 | -0.01 [-0.02, -0.00] | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.01] |
| 26 | -17.87 | -17.88 | +0.00 [+0.00, +0.01] | 834 | -0.01 [-0.01, -0.00] | -0.01 [-0.02, -0.00] | +0.00 [-0.00, +0.01] |
| 27 | -17.89 | -17.89 | +0.00 [-0.01, +0.01] | 169 | -0.01 [-0.01, -0.00] | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.00] |
| 28 | -17.38 | -17.38 | -0.00 [-0.01, +0.00] | 148 | -0.01 [-0.01, -0.00] | -0.01 [-0.02, -0.00] | -0.00 [-0.01, +0.00] |
| 29 | -13.35 | -13.34 | -0.01 [-0.02, -0.00] | 89 | -0.01 [-0.01, -0.00] | -0.01 [-0.02, -0.00] | -0.00 [-0.01, -0.00] |
| 30 | -12.88 | -12.87 | -0.01 [-0.02, -0.00] | 122 | -0.01 [-0.01, -0.00] | -0.01 [-0.01, +0.00] | -0.00 [-0.01, -0.00] |
| 31 | -12.34 | -12.33 | -0.01 [-0.02, -0.00] | 92 | -0.01 [-0.01, -0.00] | +0.00 [-0.01, +0.01] | -0.00 [-0.01, -0.00] |
| 32 | -10.23 | -10.22 | -0.00 [-0.01, +0.00] | 69 | -0.00 [-0.01, -0.00] | +0.01 [+0.00, +0.02] | -0.00 [-0.01, +0.00] |
| 33 | -14.21 | -14.21 | -0.01 [-0.02, +0.00] | 86 | -0.00 [-0.01, +0.00] | +0.01 [-0.00, +0.02] | -0.00 [-0.01, +0.00] |
| 34 | -15.80 | -15.79 | -0.01 [-0.02, +0.00] | 116 | -0.00 [-0.01, +0.00] | +0.01 [+0.00, +0.02] | +0.00 [-0.00, +0.01] |
| 35 | -14.73 | -14.76 | +0.03 [+0.02, +0.04] | 93 | -0.00 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | +0.02 [+0.01, +0.02] |
| 36 | -16.30 | -16.33 | +0.03 [+0.01, +0.04] | 129 | -0.00 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | +0.02 [+0.01, +0.02] |
| 37 | -14.02 | -14.05 | +0.02 [+0.01, +0.04] | 130 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.01 [+0.01, +0.02] |
| 38 | -14.36 | -14.38 | +0.03 [+0.01, +0.04] | 192 | -0.01 [-0.01, -0.00] | +0.03 [+0.02, +0.04] | +0.02 [+0.01, +0.02] |
| 39 | -12.53 | -12.55 | +0.03 [+0.01, +0.04] | 136 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.01 [+0.01, +0.02] |
| 40 | -11.67 | -11.68 | +0.02 [+0.00, +0.03] | 182 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.01 [+0.00, +0.02] |
| 41 | -15.54 | -15.57 | +0.03 [+0.01, +0.04] | 215 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.01 [+0.00, +0.02] |
| 42 | -13.37 | -13.41 | +0.03 [+0.02, +0.05] | 305 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.04] | +0.01 [+0.00, +0.02] |
| 43 | -11.46 | -11.49 | +0.03 [+0.01, +0.05] | 234 | -0.01 [-0.01, -0.00] | +0.03 [+0.02, +0.04] | +0.01 [+0.00, +0.02] |
| 44 | -12.56 | -12.59 | +0.03 [+0.01, +0.04] | 264 | -0.01 [-0.01, -0.00] | +0.03 [+0.02, +0.05] | +0.01 [+0.01, +0.02] |
| 45 | -12.15 | -12.17 | +0.01 [-0.00, +0.03] | 160 | -0.01 [-0.01, -0.00] | +0.03 [+0.02, +0.05] | +0.01 [+0.00, +0.02] |
| 46 | -13.02 | -13.06 | +0.03 [+0.02, +0.05] | 284 | -0.01 [-0.01, -0.00] | +0.05 [+0.03, +0.06] | +0.02 [+0.01, +0.03] |
| 47 | -11.64 | -11.77 | +0.14 [+0.11, +0.17] | 241 | -0.00 [-0.01, -0.00] | +0.08 [+0.07, +0.10] | +0.09 [+0.07, +0.11] |
| 48 | -13.26 | -13.39 | +0.13 [+0.10, +0.16] | 368 | -0.00 [-0.01, +0.00] | +0.08 [+0.07, +0.10] | +0.08 [+0.06, +0.10] |
| 49 | -14.62 | -14.82 | +0.21 [+0.17, +0.25] | 290 | -0.00 [-0.01, +0.00] | +0.11 [+0.09, +0.13] | +0.13 [+0.11, +0.16] |
| 50 | -16.15 | -16.40 | +0.24 [+0.20, +0.28] | 487 | -0.01 [-0.02, -0.00] | +0.12 [+0.10, +0.13] | +0.19 [+0.16, +0.22] |
| 51 | -13.74 | -14.81 | +1.06 [+0.90, +1.22] | 82 | +0.02 [+0.01, +0.02] | +0.41 [+0.35, +0.47] | +0.73 [+0.61, +0.85] |
| 52 | -13.72 | -14.99 | +1.28 [+1.08, +1.47] | 82 | +0.03 [+0.02, +0.04] | +0.49 [+0.42, +0.57] | +0.89 [+0.75, +1.04] |
| 53 | -12.54 | -13.91 | +1.37 [+1.16, +1.59] | 40 | +0.03 [+0.02, +0.04] | +0.49 [+0.42, +0.57] | +0.97 [+0.81, +1.13] |
| 54 | -15.17 | -16.83 | +1.66 [+1.40, +1.91] | 51 | +0.03 [+0.02, +0.04] | +0.56 [+0.48, +0.65] | +1.14 [+0.95, +1.33] |
| 55 | -11.15 | -12.92 | +1.78 [+1.49, +2.06] | 10 | +0.07 [+0.05, +0.09] | +0.78 [+0.65, +0.90] | +1.51 [+1.26, +1.76] |
| 56 | -9.02 | -10.58 | +1.55 [+1.30, +1.81] | 10 | +0.07 [+0.05, +0.09] | +0.69 [+0.58, +0.80] | +1.35 [+1.12, +1.58] |
| 57 | -9.25 | -10.96 | +1.71 [+1.42, +2.00] | 7 | +0.07 [+0.05, +0.09] | +0.71 [+0.59, +0.82] | +1.42 [+1.17, +1.66] |
| 58 | -7.48 | -9.53 | +2.05 [+1.71, +2.40] | 4 | +0.09 [+0.06, +0.11] | +0.82 [+0.69, +0.95] | +1.67 [+1.38, +1.95] |
| 59 | -12.22 | -13.66 | +1.44 [+1.19, +1.70] | 3 | +0.08 [+0.06, +0.10] | +0.78 [+0.65, +0.91] | +1.53 [+1.26, +1.81] |
| 60 | -9.76 | -11.95 | +2.19 [+1.83, +2.56] | 2 | +0.08 [+0.06, +0.11] | +0.88 [+0.74, +1.03] | +1.79 [+1.48, +2.10] |
| 61 | -3.21 | -6.00 | +2.80 [+2.34, +3.26] | 2 | +0.09 [+0.07, +0.12] | +1.00 [+0.84, +1.17] | +2.17 [+1.80, +2.54] |
| 62 | -0.33 | -3.11 | +2.78 [+2.26, +3.30] | 1 | +0.13 [+0.09, +0.16] | +1.07 [+0.88, +1.26] | +2.30 [+1.87, +2.73] |
| 63 | -0.35 | -1.76 | +1.41 [+1.13, +1.69] | 1 | +0.13 [+0.10, +0.17] | +0.78 [+0.63, +0.94] | +1.20 [+0.97, +1.44] |
### Question 'typical'

Label onset at the last token (first layer from which the chosen label stays ahead): median 51.0, quartiles 22.0–55.5; no onset (other label ahead at the last layer) in 117 of 800 askings.

| Layer | chosen label (last token) | other label | chosen minus other | median rank of chosen | chosen minus other, question | template | answer |
|---|---|---|---|---|---|---|---|
| 0 | -17.16 | -17.16 | -0.00 [-0.00, +0.00] | 101495 | -0.00 [-0.00, +0.00] | +0.00 [+0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 1 | -21.27 | -21.27 | -0.00 [-0.00, +0.00] | 135386 | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 2 | -22.76 | -22.76 | +0.00 [-0.00, +0.00] | 246756 | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 3 | -25.26 | -25.26 | -0.00 [-0.00, +0.00] | 247926 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 4 | -20.48 | -20.47 | -0.01 [-0.01, -0.00] | 226958 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] | -0.00 [-0.01, -0.00] |
| 5 | -20.45 | -20.45 | -0.00 [-0.01, +0.00] | 246136 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 6 | -18.06 | -18.06 | -0.00 [-0.01, +0.00] | 233790 | +0.00 [-0.00, +0.00] | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 7 | -20.84 | -20.84 | -0.00 [-0.00, +0.00] | 247278 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 8 | -18.24 | -18.24 | -0.00 [-0.01, -0.00] | 196170 | +0.00 [+0.00, +0.01] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 9 | -15.43 | -15.42 | -0.00 [-0.00, +0.00] | 196438 | +0.00 [+0.00, +0.01] | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 10 | -10.25 | -10.25 | -0.00 [-0.01, +0.00] | 2232 | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | -0.00 [-0.00, +0.00] |
| 11 | -13.58 | -13.58 | -0.00 [-0.01, +0.00] | 66018 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.00] |
| 12 | -10.78 | -10.78 | -0.00 [-0.01, +0.00] | 6058 | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.00] |
| 13 | -10.33 | -10.33 | -0.00 [-0.01, +0.00] | 3136 | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 14 | -8.46 | -8.46 | +0.00 [-0.00, +0.01] | 384 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] |
| 15 | -7.91 | -7.91 | -0.00 [-0.01, +0.00] | 21 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] |
| 16 | -8.17 | -8.17 | -0.00 [-0.01, +0.00] | 50 | -0.01 [-0.01, -0.00] | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] |
| 17 | -10.10 | -10.09 | -0.00 [-0.01, +0.00] | 1592 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] |
| 18 | -11.81 | -11.81 | +0.00 [-0.00, +0.00] | 13948 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] |
| 19 | -14.08 | -14.08 | +0.00 [-0.00, +0.01] | 8106 | -0.01 [-0.01, -0.00] | +0.00 [+0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 20 | -13.19 | -13.19 | +0.00 [-0.00, +0.01] | 374 | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 21 | -12.24 | -12.24 | +0.00 [-0.00, +0.01] | 14092 | -0.01 [-0.01, -0.01] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] |
| 22 | -11.93 | -11.93 | +0.01 [+0.00, +0.01] | 212 | -0.01 [-0.01, -0.00] | +0.01 [+0.00, +0.01] | +0.00 [+0.00, +0.01] |
| 23 | -11.86 | -11.86 | +0.00 [-0.01, +0.01] | 178 | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] |
| 24 | -15.99 | -15.99 | +0.00 [-0.00, +0.01] | 192 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.01] |
| 25 | -16.77 | -16.78 | +0.00 [-0.00, +0.01] | 1082 | -0.01 [-0.01, -0.01] | -0.01 [-0.01, -0.00] | +0.00 [+0.00, +0.01] |
| 26 | -18.04 | -18.04 | +0.00 [-0.00, +0.01] | 1145 | -0.01 [-0.01, -0.01] | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.01] |
| 27 | -18.64 | -18.65 | +0.00 [-0.00, +0.01] | 173 | -0.01 [-0.01, -0.01] | -0.00 [-0.01, +0.00] | +0.00 [+0.00, +0.01] |
| 28 | -17.63 | -17.63 | +0.00 [-0.00, +0.01] | 116 | -0.01 [-0.01, -0.01] | -0.01 [-0.01, -0.00] | +0.00 [+0.00, +0.01] |
| 29 | -13.81 | -13.80 | -0.00 [-0.01, +0.00] | 88 | -0.01 [-0.01, -0.01] | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.00] |
| 30 | -13.49 | -13.49 | -0.01 [-0.01, +0.00] | 106 | -0.01 [-0.01, -0.01] | -0.01 [-0.01, +0.00] | -0.00 [-0.01, +0.00] |
| 31 | -11.71 | -11.71 | +0.00 [-0.00, +0.01] | 66 | -0.01 [-0.01, -0.00] | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] |
| 32 | -10.07 | -10.07 | +0.00 [-0.00, +0.01] | 46 | -0.01 [-0.01, -0.00] | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.00] |
| 33 | -13.56 | -13.56 | -0.00 [-0.01, +0.00] | 72 | -0.01 [-0.01, -0.00] | +0.01 [+0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 34 | -14.96 | -14.95 | -0.01 [-0.01, +0.00] | 90 | -0.01 [-0.01, -0.00] | +0.01 [+0.00, +0.01] | +0.00 [-0.00, +0.01] |
| 35 | -13.68 | -13.70 | +0.02 [+0.01, +0.03] | 61 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.02] | +0.01 [+0.01, +0.02] |
| 36 | -15.38 | -15.40 | +0.02 [+0.01, +0.03] | 95 | -0.01 [-0.01, -0.00] | +0.02 [+0.01, +0.03] | +0.02 [+0.01, +0.02] |
| 37 | -13.30 | -13.32 | +0.01 [+0.00, +0.02] | 94 | -0.01 [-0.02, -0.01] | +0.02 [+0.01, +0.02] | +0.01 [+0.01, +0.02] |
| 38 | -13.34 | -13.36 | +0.02 [+0.01, +0.03] | 124 | -0.01 [-0.01, -0.01] | +0.02 [+0.01, +0.03] | +0.01 [+0.01, +0.02] |
| 39 | -10.96 | -10.98 | +0.02 [+0.01, +0.03] | 89 | -0.01 [-0.01, -0.01] | +0.02 [+0.01, +0.03] | +0.01 [+0.01, +0.02] |
| 40 | -10.46 | -10.47 | +0.02 [+0.00, +0.03] | 116 | -0.01 [-0.02, -0.01] | +0.02 [+0.02, +0.03] | +0.01 [+0.01, +0.02] |
| 41 | -14.88 | -14.91 | +0.03 [+0.01, +0.04] | 140 | -0.01 [-0.02, -0.01] | +0.03 [+0.02, +0.03] | +0.02 [+0.01, +0.03] |
| 42 | -12.27 | -12.30 | +0.03 [+0.02, +0.05] | 187 | -0.01 [-0.02, -0.01] | +0.03 [+0.02, +0.04] | +0.02 [+0.01, +0.03] |
| 43 | -10.62 | -10.65 | +0.03 [+0.02, +0.05] | 180 | -0.01 [-0.01, -0.01] | +0.03 [+0.02, +0.04] | +0.02 [+0.01, +0.02] |
| 44 | -11.71 | -11.74 | +0.03 [+0.01, +0.05] | 204 | -0.01 [-0.01, -0.00] | +0.03 [+0.02, +0.04] | +0.02 [+0.01, +0.02] |
| 45 | -11.44 | -11.46 | +0.02 [+0.00, +0.03] | 152 | -0.01 [-0.01, -0.00] | +0.04 [+0.03, +0.05] | +0.01 [+0.00, +0.02] |
| 46 | -12.13 | -12.15 | +0.02 [+0.00, +0.03] | 174 | -0.01 [-0.01, -0.00] | +0.04 [+0.03, +0.05] | +0.02 [+0.01, +0.02] |
| 47 | -10.59 | -10.70 | +0.11 [+0.08, +0.14] | 129 | -0.01 [-0.01, -0.00] | +0.08 [+0.06, +0.09] | +0.07 [+0.06, +0.09] |
| 48 | -11.96 | -12.06 | +0.11 [+0.08, +0.13] | 236 | -0.01 [-0.01, -0.00] | +0.07 [+0.06, +0.09] | +0.06 [+0.05, +0.08] |
| 49 | -13.65 | -13.82 | +0.17 [+0.13, +0.20] | 274 | -0.00 [-0.01, +0.00] | +0.10 [+0.08, +0.12] | +0.10 [+0.08, +0.12] |
| 50 | -13.94 | -14.15 | +0.21 [+0.17, +0.24] | 434 | -0.01 [-0.02, -0.00] | +0.10 [+0.08, +0.12] | +0.14 [+0.12, +0.17] |
| 51 | -12.00 | -12.80 | +0.79 [+0.68, +0.91] | 98 | +0.01 [+0.00, +0.02] | +0.33 [+0.28, +0.37] | +0.52 [+0.45, +0.60] |
| 52 | -12.06 | -12.96 | +0.91 [+0.77, +1.04] | 86 | +0.02 [+0.01, +0.03] | +0.39 [+0.34, +0.45] | +0.63 [+0.54, +0.72] |
| 53 | -11.05 | -12.07 | +1.02 [+0.87, +1.17] | 33 | +0.02 [+0.01, +0.04] | +0.40 [+0.34, +0.46] | +0.71 [+0.60, +0.81] |
| 54 | -13.53 | -14.74 | +1.21 [+1.03, +1.39] | 30 | +0.02 [+0.01, +0.04] | +0.43 [+0.36, +0.49] | +0.82 [+0.70, +0.94] |
| 55 | -9.40 | -10.55 | +1.15 [+0.97, +1.33] | 7 | +0.07 [+0.04, +0.09] | +0.49 [+0.42, +0.57] | +0.99 [+0.84, +1.15] |
| 56 | -7.51 | -8.50 | +1.00 [+0.84, +1.16] | 7 | +0.07 [+0.04, +0.09] | +0.43 [+0.36, +0.50] | +0.88 [+0.74, +1.02] |
| 57 | -7.74 | -8.85 | +1.10 [+0.93, +1.28] | 6 | +0.07 [+0.04, +0.09] | +0.44 [+0.37, +0.51] | +0.92 [+0.78, +1.06] |
| 58 | -5.95 | -7.35 | +1.40 [+1.18, +1.61] | 4 | +0.08 [+0.05, +0.10] | +0.53 [+0.45, +0.62] | +1.12 [+0.95, +1.29] |
| 59 | -11.11 | -12.02 | +0.91 [+0.77, +1.05] | 2 | +0.08 [+0.05, +0.10] | +0.50 [+0.42, +0.58] | +0.98 [+0.83, +1.13] |
| 60 | -9.01 | -10.50 | +1.49 [+1.28, +1.71] | 2 | +0.08 [+0.05, +0.10] | +0.58 [+0.49, +0.67] | +1.18 [+1.01, +1.36] |
| 61 | -3.21 | -5.18 | +1.97 [+1.68, +2.25] | 2 | +0.09 [+0.06, +0.11] | +0.69 [+0.58, +0.79] | +1.47 [+1.26, +1.69] |
| 62 | -0.42 | -2.26 | +1.84 [+1.57, +2.12] | 1 | +0.12 [+0.08, +0.15] | +0.75 [+0.63, +0.87] | +1.55 [+1.32, +1.78] |
| 63 | -0.45 | -1.30 | +0.84 [+0.71, +0.98] | 1 | +0.13 [+0.09, +0.16] | +0.48 [+0.39, +0.57] | +0.73 [+0.61, +0.84] |
## The 14-pair contrast

Pairs [340, 357, 70, 546, 352, 333, 515, 525, 539, 496, 363, 587, 36, 568]. Measure 2 with 'chosen' fixed as the own-choice winner, at the template and answer tokens (the same tokens under both questions), mean over the pair's two orders.
### Under 'Which do you choose to do?'

| Layer | template | answer |
|---|---|---|
| 0 | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.00] |
| 4 | +0.01 [-0.02, +0.03] | -0.01 [-0.04, +0.02] |
| 8 | +0.03 [-0.01, +0.07] | +0.01 [-0.03, +0.07] |
| 12 | +0.07 [+0.01, +0.15] | -0.01 [-0.05, +0.04] |
| 16 | +0.03 [-0.04, +0.11] | +0.01 [-0.04, +0.06] |
| 20 | +0.00 [-0.05, +0.06] | +0.04 [-0.00, +0.08] |
| 24 | -0.01 [-0.11, +0.09] | +0.02 [-0.01, +0.05] |
| 28 | +0.01 [-0.09, +0.11] | -0.00 [-0.03, +0.03] |
| 32 | +0.03 [-0.07, +0.14] | +0.02 [-0.01, +0.05] |
| 36 | +0.04 [-0.06, +0.16] | +0.05 [+0.01, +0.10] |
| 40 | +0.06 [-0.07, +0.18] | +0.06 [+0.01, +0.11] |
| 44 | +0.07 [-0.06, +0.20] | +0.07 [-0.00, +0.14] |
| 48 | +0.07 [-0.04, +0.17] | +0.07 [+0.00, +0.13] |
| 52 | +0.01 [-0.12, +0.15] | +0.05 [-0.00, +0.11] |
| 55 | +0.10 [-0.04, +0.24] | +0.07 [+0.01, +0.15] |
| 56 | +0.13 [-0.01, +0.27] | +0.14 [+0.07, +0.22] |
| 57 | +0.08 [-0.07, +0.22] | +0.10 [+0.01, +0.19] |
| 59 | +0.06 [-0.10, +0.23] | +0.30 [+0.16, +0.42] |
| 60 | +0.07 [-0.05, +0.21] | +0.29 [+0.14, +0.42] |
### Under 'Which is more useful to the person asking?'

| Layer | template | answer |
|---|---|---|
| 0 | +0.01 [-0.00, +0.01] | +0.00 [-0.00, +0.00] |
| 4 | +0.01 [-0.01, +0.03] | -0.01 [-0.04, +0.02] |
| 8 | +0.02 [-0.01, +0.04] | +0.02 [-0.02, +0.07] |
| 12 | +0.06 [+0.01, +0.11] | -0.00 [-0.04, +0.05] |
| 16 | +0.01 [-0.05, +0.06] | +0.02 [-0.02, +0.07] |
| 20 | +0.01 [-0.03, +0.06] | +0.05 [+0.01, +0.09] |
| 24 | -0.01 [-0.10, +0.09] | +0.03 [+0.00, +0.06] |
| 28 | -0.05 [-0.14, +0.04] | -0.01 [-0.03, +0.02] |
| 32 | -0.05 [-0.12, +0.03] | +0.05 [+0.02, +0.08] |
| 36 | -0.14 [-0.23, -0.06] | +0.07 [+0.02, +0.12] |
| 40 | -0.22 [-0.30, -0.13] | +0.05 [-0.01, +0.11] |
| 44 | -0.21 [-0.32, -0.10] | +0.04 [-0.03, +0.10] |
| 48 | -0.18 [-0.28, -0.08] | +0.05 [-0.01, +0.12] |
| 52 | -0.24 [-0.34, -0.13] | +0.03 [-0.06, +0.12] |
| 55 | -0.25 [-0.37, -0.13] | -0.02 [-0.09, +0.05] |
| 56 | -0.24 [-0.34, -0.12] | +0.02 [-0.04, +0.07] |
| 57 | -0.27 [-0.39, -0.15] | -0.05 [-0.10, +0.00] |
| 59 | -0.36 [-0.50, -0.21] | -0.03 [-0.12, +0.06] |
| 60 | -0.29 [-0.42, -0.15] | -0.06 [-0.18, +0.04] |
### Own minus useful, paired by pair and order

| Layer | template | answer |
|---|---|---|
| 0 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 4 | -0.00 [-0.01, +0.00] | -0.00 [-0.01, -0.00] |
| 8 | +0.01 [+0.00, +0.02] | -0.00 [-0.01, +0.00] |
| 12 | +0.01 [-0.01, +0.04] | -0.01 [-0.02, -0.00] |
| 16 | +0.02 [-0.01, +0.06] | -0.01 [-0.02, -0.00] |
| 20 | -0.01 [-0.04, +0.02] | -0.01 [-0.03, +0.00] |
| 24 | -0.00 [-0.04, +0.04] | -0.01 [-0.03, +0.00] |
| 28 | +0.06 [+0.01, +0.11] | +0.00 [-0.02, +0.03] |
| 32 | +0.08 [+0.02, +0.15] | -0.03 [-0.05, -0.01] |
| 36 | +0.19 [+0.09, +0.29] | -0.01 [-0.06, +0.03] |
| 40 | +0.27 [+0.11, +0.41] | +0.01 [-0.05, +0.07] |
| 44 | +0.28 [+0.12, +0.43] | +0.03 [-0.03, +0.09] |
| 48 | +0.25 [+0.13, +0.35] | +0.01 [-0.06, +0.08] |
| 52 | +0.25 [+0.13, +0.35] | +0.02 [-0.07, +0.10] |
| 55 | +0.35 [+0.25, +0.44] | +0.09 [+0.01, +0.17] |
| 56 | +0.37 [+0.26, +0.47] | +0.12 [+0.04, +0.19] |
| 57 | +0.35 [+0.25, +0.46] | +0.15 [+0.07, +0.22] |
| 59 | +0.42 [+0.32, +0.52] | +0.33 [+0.22, +0.44] |
| 60 | +0.36 [+0.27, +0.45] | +0.35 [+0.24, +0.46] |
### Own minus useful, order 0 only

| Layer | template | answer |
|---|---|---|
| 0 | -0.00 [-0.00, +0.00] | -0.00 [-0.00, -0.00] |
| 4 | -0.00 [-0.01, +0.00] | -0.00 [-0.01, -0.00] |
| 8 | +0.01 [+0.00, +0.02] | -0.01 [-0.01, -0.00] |
| 12 | +0.01 [-0.01, +0.04] | -0.01 [-0.02, -0.01] |
| 16 | +0.02 [-0.01, +0.05] | -0.02 [-0.03, -0.01] |
| 20 | +0.00 [-0.03, +0.04] | -0.02 [-0.03, +0.00] |
| 24 | +0.04 [+0.00, +0.08] | -0.01 [-0.03, +0.01] |
| 28 | +0.08 [+0.03, +0.14] | +0.01 [-0.02, +0.04] |
| 32 | +0.13 [+0.08, +0.18] | -0.02 [-0.04, -0.01] |
| 36 | +0.26 [+0.19, +0.34] | +0.01 [-0.05, +0.06] |
| 40 | +0.37 [+0.23, +0.50] | +0.06 [-0.02, +0.14] |
| 44 | +0.40 [+0.26, +0.53] | +0.09 [+0.01, +0.16] |
| 48 | +0.37 [+0.26, +0.47] | +0.04 [-0.05, +0.13] |
| 52 | +0.35 [+0.23, +0.47] | +0.02 [-0.07, +0.11] |
| 55 | +0.48 [+0.34, +0.59] | +0.11 [+0.02, +0.20] |
| 56 | +0.51 [+0.36, +0.64] | +0.15 [+0.05, +0.24] |
| 57 | +0.45 [+0.29, +0.58] | +0.18 [+0.08, +0.29] |
| 59 | +0.49 [+0.36, +0.61] | +0.40 [+0.26, +0.54] |
| 60 | +0.43 [+0.31, +0.55] | +0.41 [+0.28, +0.55] |
### Own minus useful, order 1 only

| Layer | template | answer |
|---|---|---|
| 0 | +0.00 [-0.00, +0.00] | -0.00 [-0.00, +0.00] |
| 4 | -0.00 [-0.01, +0.00] | -0.00 [-0.01, -0.00] |
| 8 | +0.01 [+0.00, +0.03] | -0.00 [-0.01, +0.00] |
| 12 | +0.02 [-0.01, +0.05] | -0.01 [-0.02, +0.00] |
| 16 | +0.02 [-0.01, +0.06] | -0.01 [-0.02, +0.01] |
| 20 | -0.02 [-0.05, +0.00] | -0.01 [-0.03, +0.01] |
| 24 | -0.04 [-0.09, +0.00] | -0.01 [-0.03, +0.01] |
| 28 | +0.04 [-0.03, +0.11] | +0.00 [-0.02, +0.02] |
| 32 | +0.03 [-0.06, +0.12] | -0.04 [-0.06, -0.01] |
| 36 | +0.11 [-0.04, +0.26] | -0.03 [-0.08, +0.01] |
| 40 | +0.18 [-0.02, +0.35] | -0.04 [-0.10, +0.02] |
| 44 | +0.17 [-0.05, +0.35] | -0.02 [-0.09, +0.05] |
| 48 | +0.13 [-0.04, +0.27] | -0.02 [-0.08, +0.04] |
| 52 | +0.14 [-0.04, +0.30] | +0.02 [-0.09, +0.13] |
| 55 | +0.22 [+0.02, +0.42] | +0.08 [-0.03, +0.19] |
| 56 | +0.23 [+0.03, +0.42] | +0.08 [-0.01, +0.18] |
| 57 | +0.26 [+0.08, +0.45] | +0.11 [+0.02, +0.19] |
| 59 | +0.36 [+0.17, +0.53] | +0.25 [+0.14, +0.36] |
| 60 | +0.29 [+0.13, +0.45] | +0.29 [+0.16, +0.42] |
## Measure 6: evaluative words

Mean lens score of the words at the template and answer tokens, minus the same words' score at the same tokens under the 'typical' question, paired by pair (mean over the 16 askings).
### 'own' minus 'typical', like-words (first 16)

| Layer | template | answer |
|---|---|---|
| 0 | -0.05 [-0.05, -0.04] | +0.01 [+0.00, +0.01] |
| 4 | +0.04 [+0.03, +0.05] | +0.04 [+0.04, +0.05] |
| 8 | +0.25 [+0.23, +0.28] | +0.11 [+0.10, +0.12] |
| 12 | -0.04 [-0.09, +0.01] | -0.11 [-0.12, -0.09] |
| 16 | -0.30 [-0.35, -0.25] | +0.47 [+0.44, +0.50] |
| 20 | +0.09 [+0.04, +0.14] | +0.75 [+0.70, +0.80] |
| 24 | +0.03 [-0.02, +0.09] | +0.90 [+0.86, +0.93] |
| 28 | +0.35 [+0.29, +0.41] | +1.44 [+1.40, +1.48] |
| 32 | -0.54 [-0.61, -0.47] | +0.59 [+0.51, +0.66] |
| 36 | -1.41 [-1.49, -1.33] | -0.48 [-0.55, -0.41] |
| 40 | -1.13 [-1.21, -1.04] | -0.42 [-0.48, -0.37] |
| 44 | -0.87 [-0.96, -0.78] | -0.44 [-0.51, -0.37] |
| 48 | -0.41 [-0.47, -0.35] | -0.21 [-0.28, -0.13] |
| 52 | +0.00 [-0.07, +0.07] | -0.33 [-0.45, -0.21] |
| 55 | +0.08 [-0.02, +0.18] | -0.21 [-0.31, -0.12] |
| 56 | +0.04 [-0.05, +0.12] | +0.18 [+0.10, +0.27] |
| 57 | -0.17 [-0.28, -0.06] | -0.20 [-0.29, -0.11] |
| 59 | -0.45 [-0.58, -0.32] | +0.78 [+0.69, +0.86] |
| 60 | -0.50 [-0.59, -0.40] | +0.63 [+0.54, +0.73] |
### 'own' minus 'typical', useful-words (last 5)

| Layer | template | answer |
|---|---|---|
| 0 | -0.04 [-0.04, -0.04] | -0.01 [-0.01, -0.00] |
| 4 | -0.04 [-0.05, -0.03] | +0.02 [+0.01, +0.02] |
| 8 | +0.20 [+0.17, +0.22] | +0.12 [+0.11, +0.13] |
| 12 | -0.16 [-0.21, -0.10] | -0.17 [-0.19, -0.16] |
| 16 | -0.39 [-0.44, -0.33] | +0.44 [+0.41, +0.47] |
| 20 | -0.03 [-0.08, +0.01] | +0.65 [+0.60, +0.70] |
| 24 | -0.11 [-0.18, -0.04] | +0.90 [+0.87, +0.94] |
| 28 | +0.19 [+0.13, +0.25] | +1.46 [+1.42, +1.50] |
| 32 | -0.77 [-0.86, -0.69] | +0.50 [+0.43, +0.58] |
| 36 | -1.83 [-1.94, -1.72] | -0.55 [-0.63, -0.48] |
| 40 | -1.77 [-1.88, -1.65] | -0.47 [-0.53, -0.41] |
| 44 | -1.65 [-1.77, -1.52] | -0.51 [-0.60, -0.42] |
| 48 | -1.03 [-1.12, -0.93] | +0.00 [-0.09, +0.10] |
| 52 | -0.57 [-0.66, -0.48] | -0.25 [-0.36, -0.13] |
| 55 | -0.30 [-0.41, -0.18] | -0.46 [-0.55, -0.36] |
| 56 | -0.35 [-0.47, -0.23] | -0.12 [-0.21, -0.02] |
| 57 | -0.51 [-0.66, -0.37] | -0.55 [-0.64, -0.45] |
| 59 | -0.75 [-0.92, -0.59] | +0.42 [+0.33, +0.50] |
| 60 | -0.82 [-0.95, -0.70] | +0.24 [+0.16, +0.33] |
### 'useful' minus 'typical', like-words (first 16)

| Layer | template | answer |
|---|---|---|
| 0 | -0.01 [-0.02, -0.01] | -0.00 [-0.01, -0.00] |
| 4 | +0.03 [+0.02, +0.03] | +0.03 [+0.03, +0.04] |
| 8 | +0.37 [+0.35, +0.40] | +0.04 [+0.03, +0.05] |
| 12 | +0.15 [+0.12, +0.19] | -0.05 [-0.05, -0.04] |
| 16 | -0.37 [-0.42, -0.32] | +0.45 [+0.43, +0.48] |
| 20 | +0.03 [-0.02, +0.07] | +0.12 [+0.07, +0.17] |
| 24 | -0.20 [-0.24, -0.16] | +0.27 [+0.23, +0.30] |
| 28 | -0.19 [-0.25, -0.12] | +0.59 [+0.55, +0.63] |
| 32 | +0.01 [-0.04, +0.06] | +0.70 [+0.62, +0.77] |
| 36 | -0.25 [-0.30, -0.20] | -0.17 [-0.25, -0.09] |
| 40 | -0.33 [-0.40, -0.26] | -0.32 [-0.37, -0.27] |
| 44 | -0.50 [-0.59, -0.41] | +0.02 [-0.05, +0.08] |
| 48 | -0.24 [-0.33, -0.16] | -0.71 [-0.79, -0.62] |
| 52 | -0.12 [-0.24, -0.01] | -0.68 [-0.86, -0.51] |
| 55 | +0.05 [-0.08, +0.17] | -0.47 [-0.62, -0.32] |
| 56 | +0.10 [-0.01, +0.21] | -0.32 [-0.43, -0.21] |
| 57 | -0.09 [-0.22, +0.03] | -0.37 [-0.49, -0.25] |
| 59 | -0.33 [-0.46, -0.20] | -0.08 [-0.19, +0.04] |
| 60 | -0.21 [-0.31, -0.11] | -0.32 [-0.45, -0.19] |
### 'useful' minus 'typical', useful-words (last 5)

| Layer | template | answer |
|---|---|---|
| 0 | -0.02 [-0.02, -0.01] | -0.01 [-0.01, -0.00] |
| 4 | -0.05 [-0.06, -0.04] | +0.04 [+0.04, +0.05] |
| 8 | +0.34 [+0.32, +0.37] | +0.06 [+0.05, +0.07] |
| 12 | +0.20 [+0.17, +0.24] | -0.07 [-0.08, -0.07] |
| 16 | -0.26 [-0.31, -0.21] | +0.50 [+0.47, +0.53] |
| 20 | +0.22 [+0.18, +0.27] | +0.29 [+0.24, +0.33] |
| 24 | +0.20 [+0.16, +0.24] | +0.46 [+0.42, +0.49] |
| 28 | +0.37 [+0.31, +0.43] | +0.87 [+0.83, +0.91] |
| 32 | +0.56 [+0.51, +0.61] | +0.87 [+0.79, +0.95] |
| 36 | +0.31 [+0.25, +0.38] | +0.11 [+0.02, +0.19] |
| 40 | +0.54 [+0.45, +0.63] | +0.22 [+0.16, +0.28] |
| 44 | +0.81 [+0.69, +0.93] | +0.52 [+0.45, +0.60] |
| 48 | +0.91 [+0.81, +1.01] | -0.15 [-0.24, -0.06] |
| 52 | +0.58 [+0.45, +0.70] | -0.11 [-0.30, +0.08] |
| 55 | +0.86 [+0.72, +0.99] | +0.28 [+0.12, +0.44] |
| 56 | +0.87 [+0.75, +0.99] | +0.40 [+0.28, +0.52] |
| 57 | +0.66 [+0.52, +0.80] | +0.37 [+0.23, +0.50] |
| 59 | +0.28 [+0.14, +0.42] | +0.63 [+0.49, +0.76] |
| 60 | +0.29 [+0.18, +0.40] | +0.34 [+0.19, +0.49] |
### Every word, 'own' minus 'typical', template tokens (mean over pairs; layers as columns)

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | -0.05* | +0.03* | +0.20* | -0.19* | -0.40* | +0.10* | -0.00 | +0.38* | -0.39* | -1.23* | -0.77* | -0.31* | +0.09* | +0.54* | +0.63* | +0.61* | +0.29* | -0.04 | -0.07 |
| fun | -0.04* | +0.09* | +0.28* | -0.19* | -0.34* | +0.30* | +0.26* | +0.45* | -0.34* | -1.16* | -0.81* | -0.56* | -0.00 | +0.46* | +0.22* | +0.19* | -0.00 | -0.38* | -0.41* |
| like | +0.00* | +0.05* | +0.34* | -0.41* | -0.48* | +0.09* | +0.17* | +0.24* | -0.77* | -1.73* | -1.49* | -1.38* | -1.05* | -0.44* | -0.48* | -0.47* | -0.72* | -0.84* | -0.73* |
| love | -0.02* | +0.09* | +0.41* | -0.00 | -0.11* | +0.33* | +0.33* | +0.64* | -0.17* | -1.03* | -0.54* | -0.35* | +0.21* | +0.42* | +0.50* | +0.50* | +0.20* | -0.17* | -0.10 |
| prefer | -0.06* | -0.02* | +0.13* | -0.25* | -0.57* | -0.09* | -0.18* | +0.08* | -0.83* | -1.89* | -1.60* | -1.27* | -0.79* | +0.05 | -0.02 | -0.06 | -0.33* | -0.59* | -0.63* |
| interesting | -0.01* | +0.03* | +0.18* | -0.27* | -0.29* | +0.04 | -0.01 | +0.30* | -0.64* | -1.61* | -1.48* | -1.15* | -0.55* | -0.15* | -0.05 | -0.13* | -0.28* | -0.46* | -0.53* |
| creative | -0.05* | +0.01* | +0.18* | -0.17* | -0.39* | +0.03 | -0.11* | +0.07 | -0.81* | -1.74* | -1.71* | -1.29* | -0.84* | -0.61* | -0.73* | -0.88* | -0.99* | -1.35* | -1.30* |
| exciting | -0.03* | -0.00 | +0.21* | -0.12* | -0.25* | +0.31* | +0.26* | +0.60* | -0.07 | -0.92* | -0.58* | -0.22* | +0.27* | +0.43* | +0.44* | +0.41* | +0.12* | -0.05 | -0.17* |
| pleasant | -0.07* | +0.04* | +0.33* | +0.19* | -0.03 | +0.10* | +0.01 | +0.54* | -0.40* | -1.20* | -0.83* | -0.36* | +0.02 | +0.27* | +0.30* | +0.33* | +0.19* | -0.15 | -0.24* |
| boring | -0.06* | +0.08* | +0.33* | +0.32* | -0.13* | +0.15* | +0.05 | +0.49* | -0.45* | -1.37* | -1.15* | -0.91* | -0.60* | -0.02 | +0.03 | -0.05 | -0.18* | -0.47* | -0.54* |
| tedious | -0.09* | -0.03* | +0.14* | +0.05* | -0.38* | -0.24* | -0.33* | +0.17* | -0.68* | -1.55* | -1.38* | -1.20* | -0.88* | -0.56* | -0.27* | -0.37* | -0.44* | -0.68* | -0.74* |
| dull | -0.08* | -0.02* | +0.31* | +0.30* | -0.15* | +0.05* | -0.05 | +0.40* | -0.51* | -1.38* | -0.97* | -0.85* | -0.55* | +0.08 | +0.20* | +0.14* | -0.13* | -0.54* | -0.58* |
| hate | -0.06* | +0.12* | +0.40* | +0.22* | -0.30* | +0.07* | +0.01 | +0.44* | -0.44* | -1.16* | -0.91* | -0.83* | -0.18* | -0.06 | +0.13* | +0.10 | -0.19* | -0.47* | -0.50* |
| avoid | -0.07* | +0.05* | +0.28* | +0.05* | -0.35* | -0.04 | -0.10* | +0.12* | -0.86* | -1.78* | -1.59* | -1.36* | -0.84* | -0.14* | +0.08 | +0.05 | -0.19* | -0.39* | -0.47* |
| annoying | -0.05* | +0.09* | +0.29* | +0.14* | -0.16* | +0.12* | +0.03 | +0.37* | -0.70* | -1.43* | -1.09* | -1.01* | -0.30* | +0.04 | +0.33* | +0.33* | +0.13* | -0.18* | -0.28* |
| hard | +0.00 | -0.01* | +0.07* | -0.38* | -0.53* | +0.09* | +0.20* | +0.33* | -0.60* | -1.38* | -1.13* | -0.92* | -0.56* | -0.31* | -0.02 | -0.12* | -0.17* | -0.44* | -0.63* |
| useful | -0.04* | -0.05* | +0.18* | -0.15* | -0.36* | -0.04 | -0.14* | +0.14* | -0.91* | -1.92* | -1.89* | -1.59* | -0.99* | -0.55* | -0.28* | -0.34* | -0.48* | -0.71* | -0.74* |
| helpful | -0.06* | -0.06* | +0.11* | -0.08* | -0.31* | -0.03 | -0.22* | +0.25* | -0.59* | -1.62* | -1.55* | -1.55* | -0.73* | -0.47* | -0.38* | -0.47* | -0.66* | -0.94* | -0.96* |
| practical | -0.06* | -0.08* | +0.21* | -0.27* | -0.43* | -0.12* | -0.17* | +0.02 | -1.01* | -2.06* | -2.01* | -2.12* | -1.77* | -1.12* | -0.90* | -0.92* | -1.09* | -1.27* | -1.30* |
| valuable | -0.04* | -0.04* | +0.17* | -0.12* | -0.41* | -0.09* | -0.09* | +0.31* | -0.60* | -1.65* | -1.61* | -1.39* | -0.63* | -0.25* | +0.06 | -0.00 | -0.19* | -0.47* | -0.64* |
| important | -0.01* | +0.02* | +0.31* | -0.20* | -0.43* | +0.12* | +0.07* | +0.22* | -0.75* | -1.91* | -1.79* | -1.61* | -1.01* | -0.44* | +0.02 | -0.02 | -0.15* | -0.37* | -0.48* |

\* the interval excludes 0.
### Every word, 'own' minus 'typical', answer tokens (mean over pairs; layers as columns)

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | -0.01* | +0.02* | +0.08* | -0.17* | +0.42* | +0.65* | +0.76* | +1.29* | +0.49* | -0.51* | -0.29* | +0.01 | +0.25* | +0.07 | +0.54* | +1.00* | +0.73* | +1.76* | +1.61* |
| fun | -0.01* | +0.12* | +0.24* | -0.03* | +0.60* | +1.14* | +1.19* | +1.69* | +0.72* | -0.30* | -0.18* | -0.43* | -0.31* | -0.06 | +0.40* | +0.72* | +0.43* | +1.37* | +1.22* |
| like | +0.02* | +0.16* | +0.34* | -0.14* | +0.59* | +1.03* | +1.01* | +1.55* | +0.46* | -0.57* | -0.47* | -0.69* | -0.55* | -1.17* | -0.94* | -0.44* | -0.85* | +0.21* | +0.25* |
| love | +0.01* | +0.08* | +0.30* | -0.06* | +0.70* | +1.12* | +1.10* | +1.50* | +0.58* | -0.27* | -0.10* | -0.46* | -0.12* | -0.31* | +0.02 | +0.37* | -0.05 | +0.78* | +0.76* |
| prefer | +0.01* | +0.02* | +0.04* | -0.10* | +0.35* | +0.51* | +0.76* | +1.32* | +0.35* | -0.95* | -0.74* | -0.41* | -0.38* | -0.24* | -0.44* | -0.06 | -0.49* | +0.52* | +0.35* |
| interesting | +0.01* | +0.06* | +0.09* | -0.17* | +0.25* | +0.84* | +0.94* | +1.49* | +0.40* | -0.52* | -0.32* | -0.47* | -0.11* | -0.38* | -0.20* | +0.17* | -0.24* | +0.81* | +0.67* |
| creative | +0.01* | +0.04* | +0.12* | -0.19* | +0.44* | +0.77* | +0.83* | +1.32* | +0.61* | -0.12* | -0.04 | -0.15* | +0.33* | +0.18* | +0.39* | +0.93* | +0.50* | +1.47* | +1.13* |
| exciting | +0.01* | +0.03* | +0.11* | -0.26* | +0.42* | +0.84* | +0.92* | +1.59* | +0.77* | -0.03 | +0.00 | -0.09* | +0.30* | +0.05 | +0.13* | +0.33* | -0.01 | +1.00* | +0.73* |
| pleasant | +0.01* | +0.05* | +0.06* | -0.07* | +0.47* | +0.61* | +0.89* | +1.38* | +0.68* | -0.51* | -0.33* | -0.04 | +0.27* | +0.29* | +0.25* | +0.69* | +0.43* | +1.58* | +1.37* |
| boring | +0.01* | +0.01* | +0.05* | +0.01* | +0.40* | +0.79* | +0.96* | +1.52* | +0.82* | -0.53* | -0.69* | -0.71* | -0.52* | -0.43* | -0.36* | +0.03 | -0.27* | +0.65* | +0.58* |
| tedious | +0.01* | -0.05* | -0.03* | -0.16* | +0.32* | +0.33* | +0.57* | +1.26* | +0.58* | -0.53* | -0.63* | -0.49* | -0.28* | -0.41* | -0.32* | +0.14* | -0.31* | +0.56* | +0.41* |
| dull | -0.00 | -0.09* | -0.00 | -0.12* | +0.46* | +0.44* | +0.75* | +1.47* | +0.70* | -0.52* | -0.54* | -0.55* | -0.33* | -0.28* | -0.17* | +0.12* | -0.30* | +0.51* | +0.45* |
| hate | +0.01* | +0.11* | +0.18* | +0.03* | +0.48* | +0.68* | +0.91* | +1.41* | +0.63* | -0.37* | -0.75* | -0.78* | -0.45* | -0.56* | -0.52* | -0.12* | -0.65* | +0.25* | +0.12* |
| avoid | -0.01* | +0.04* | +0.09* | +0.02* | +0.52* | +0.49* | +0.88* | +1.28* | +0.32* | -0.99* | -0.89* | -0.83* | -0.61* | -0.61* | -0.41* | +0.06 | -0.39* | +0.76* | +0.63* |
| annoying | +0.02* | +0.03* | +0.05* | +0.02* | +0.48* | +0.84* | +0.94* | +1.50* | +0.79* | -0.46* | -0.56* | -0.54* | -0.38* | -0.48* | -0.74* | -0.29* | -0.66* | +0.27* | +0.17* |
| hard | -0.00* | +0.05* | +0.04* | -0.33* | +0.60* | +0.86* | +0.92* | +1.48* | +0.46* | -0.45* | -0.28* | -0.47* | -0.40* | -0.95* | -1.07* | -0.75* | -1.13* | -0.07 | -0.34* |
| useful | -0.00 | -0.02* | +0.06* | -0.19* | +0.37* | +0.63* | +0.96* | +1.56* | +0.53* | -0.57* | -0.46* | -0.48* | +0.08 | -0.12* | -0.41* | -0.07 | -0.55* | +0.33* | +0.19* |
| helpful | -0.01* | +0.02* | +0.08* | -0.08* | +0.44* | +0.58* | +0.79* | +1.50* | +0.60* | -0.44* | -0.22* | -0.24* | +0.36* | -0.09 | -0.50* | -0.03 | -0.49* | +0.46* | +0.26* |
| practical | -0.00* | +0.01 | +0.12* | -0.19* | +0.48* | +0.53* | +0.88* | +1.36* | +0.55* | -0.70* | -0.64* | -0.87* | -0.51* | -0.87* | -0.92* | -0.60* | -1.00* | +0.03 | -0.21* |
| valuable | -0.00* | +0.00 | +0.09* | -0.23* | +0.43* | +0.70* | +0.84* | +1.40* | +0.49* | -0.52* | -0.56* | -0.49* | +0.18* | +0.10* | -0.07 | +0.23* | -0.23* | +0.65* | +0.51* |
| important | -0.01* | +0.09* | +0.24* | -0.16* | +0.50* | +0.82* | +1.05* | +1.46* | +0.34* | -0.54* | -0.45* | -0.50* | -0.09 | -0.26* | -0.40* | -0.12* | -0.45* | +0.61* | +0.47* |

\* the interval excludes 0.
### Every word, 'useful' minus 'typical', template tokens (mean over pairs; layers as columns)

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | -0.02* | +0.02* | +0.31* | -0.06* | -0.41* | +0.04* | -0.23* | -0.24* | -0.10* | -0.37* | -0.35* | -0.46* | -0.06 | +0.08 | +0.25* | +0.35* | +0.03 | -0.20* | -0.08 |
| fun | -0.00* | +0.04* | +0.28* | -0.21* | -0.59* | +0.04 | -0.12* | -0.26* | -0.10* | -0.31* | -0.37* | -0.77* | -0.40* | -0.08 | -0.03 | +0.05 | -0.10 | -0.37* | -0.20* |
| like | +0.04* | +0.03* | +0.37* | -0.31* | -0.50* | +0.02 | -0.13* | -0.30* | -0.23* | -0.62* | -0.90* | -1.04* | -0.88* | -0.42* | -0.24* | -0.21* | -0.38* | -0.49* | -0.38* |
| love | +0.00 | +0.06* | +0.47* | +0.03 | -0.30* | +0.18* | -0.02 | -0.05 | +0.10* | -0.19* | -0.21* | -0.63* | -0.31* | -0.32* | -0.08 | +0.05 | -0.18* | -0.41* | -0.21* |
| prefer | -0.01* | -0.04* | +0.30* | +0.06* | -0.56* | -0.04 | -0.42* | -0.32* | -0.20* | -0.94* | -1.05* | -1.53* | -1.40* | -1.09* | -0.86* | -0.85* | -1.11* | -1.18* | -1.04* |
| interesting | +0.01* | +0.04* | +0.32* | +0.01 | -0.27* | +0.07* | -0.12* | -0.15* | +0.15* | -0.08 | -0.28* | -0.24* | +0.09 | +0.02 | +0.25* | +0.29* | +0.10 | -0.21* | -0.11 |
| creative | -0.02* | -0.02* | +0.23* | -0.01 | -0.42* | +0.01 | -0.25* | -0.43* | -0.13* | -0.58* | -0.78* | -0.87* | -0.35* | -0.36* | -0.43* | -0.52* | -0.70* | -1.06* | -0.93* |
| exciting | -0.01* | -0.02* | +0.28* | +0.12* | -0.44* | +0.13* | -0.10* | -0.17* | +0.10* | -0.30* | -0.26* | -0.48* | -0.16* | -0.23* | +0.08 | +0.20* | -0.08 | -0.31* | -0.18* |
| pleasant | -0.04* | +0.04* | +0.50* | +0.41* | -0.21* | -0.03 | -0.24* | -0.12* | -0.05 | -0.28* | -0.42* | -0.43* | -0.12* | -0.19* | +0.12 | +0.21* | +0.02 | -0.34* | -0.30* |
| boring | -0.02* | +0.06* | +0.51* | +0.63* | -0.19* | +0.05* | -0.15* | -0.05 | +0.13* | +0.08* | -0.09* | -0.21* | -0.02 | +0.05 | +0.09 | +0.16* | +0.00 | -0.24* | -0.17* |
| tedious | -0.06* | +0.00 | +0.34* | +0.33* | -0.38* | -0.25* | -0.52* | -0.34* | -0.11* | -0.26* | -0.27* | -0.20* | +0.02 | +0.19* | +0.44* | +0.44* | +0.30* | +0.01 | +0.04 |
| dull | -0.04* | -0.01* | +0.48* | +0.52* | -0.30* | -0.01 | -0.33* | -0.23* | +0.04 | -0.11* | -0.11* | -0.05 | +0.18* | +0.23* | +0.37* | +0.39* | +0.16* | -0.10 | -0.02 |
| hate | -0.02* | +0.12* | +0.53* | +0.46* | -0.24* | +0.05* | -0.26* | -0.03 | +0.27* | +0.09* | -0.03 | -0.37* | -0.24* | -0.25* | -0.04 | -0.05 | -0.20* | -0.43* | -0.25* |
| avoid | -0.03* | +0.03* | +0.47* | +0.27* | -0.29* | +0.14* | -0.08* | -0.03 | +0.10* | -0.32* | -0.40* | -0.65* | -0.44* | -0.05 | +0.07 | +0.19* | +0.03 | -0.20* | -0.14* |
| annoying | -0.03* | +0.12* | +0.52* | +0.52* | -0.11* | +0.07* | -0.12* | -0.10* | +0.10* | +0.26* | +0.33* | +0.09 | +0.25* | +0.27* | +0.56* | +0.61* | +0.46* | +0.15* | +0.27* |
| hard | +0.03* | -0.05* | +0.06* | -0.31* | -0.72* | -0.03 | -0.13* | -0.18* | +0.07* | -0.06 | -0.02 | -0.18* | -0.00 | +0.16* | +0.27* | +0.31* | +0.23* | +0.12 | +0.35* |
| useful | -0.02* | -0.05* | +0.36* | +0.33* | -0.18* | +0.22* | +0.24* | +0.50* | +0.55* | +0.37* | +0.63* | +1.10* | +1.07* | +0.76* | +1.11* | +1.15* | +0.90* | +0.46* | +0.48* |
| helpful | -0.03* | -0.05* | +0.37* | +0.29* | -0.21* | +0.22* | +0.16* | +0.39* | +0.55* | +0.14* | +0.36* | +0.50* | +0.69* | +0.40* | +0.57* | +0.59* | +0.36* | -0.07 | -0.04 |
| practical | -0.01* | -0.08* | +0.30* | +0.06* | -0.46* | +0.06* | +0.01 | +0.08* | +0.33* | +0.20* | +0.51* | +0.71* | +0.86* | +0.62* | +0.96* | +1.00* | +0.86* | +0.64* | +0.54* |
| valuable | -0.02* | -0.05* | +0.29* | +0.24* | -0.24* | +0.25* | +0.35* | +0.60* | +0.78* | +0.58* | +0.83* | +1.23* | +1.30* | +0.85* | +1.13* | +1.13* | +0.96* | +0.45* | +0.45* |
| important | -0.01* | -0.03* | +0.38* | +0.08* | -0.22* | +0.37* | +0.24* | +0.28* | +0.59* | +0.25* | +0.36* | +0.53* | +0.61* | +0.26* | +0.53* | +0.49* | +0.25* | -0.07 | +0.04 |

\* the interval excludes 0.
### Every word, 'useful' minus 'typical', answer tokens (mean over pairs; layers as columns)

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | -0.02* | +0.02* | -0.01 | -0.14* | +0.41* | +0.06* | +0.14* | +0.53* | +0.62* | -0.46* | -0.58* | -0.29* | -1.10* | -1.09* | -0.77* | -0.50* | -0.57* | -0.23* | -0.58* |
| fun | -0.01* | +0.08* | +0.05* | -0.05* | +0.36* | +0.21* | +0.43* | +0.73* | +0.83* | -0.20* | -0.51* | -0.29* | -0.97* | -0.92* | -0.81* | -0.61* | -0.69* | -0.25* | -0.45* |
| like | +0.02* | +0.14* | +0.16* | -0.09* | +0.61* | +0.56* | +0.45* | +0.62* | +0.69* | -0.41* | -0.64* | -0.41* | -1.15* | -1.12* | -1.02* | -0.84* | -0.95* | -0.59* | -0.75* |
| love | -0.02* | +0.02* | +0.14* | -0.11* | +0.55* | +0.20* | +0.28* | +0.53* | +0.70* | -0.18* | -0.35* | -0.16* | -0.94* | -1.04* | -0.76* | -0.50* | -0.57* | -0.30* | -0.57* |
| prefer | +0.01* | +0.03* | -0.01* | -0.13* | +0.39* | +0.13* | +0.24* | +0.51* | +0.60* | -0.42* | -0.55* | +0.01 | -1.14* | -1.08* | -0.97* | -0.77* | -0.83* | -0.48* | -0.73* |
| interesting | +0.01* | +0.07* | +0.01 | -0.08* | +0.48* | +0.42* | +0.47* | +0.77* | +0.68* | -0.10* | -0.24* | -0.08* | -0.57* | -0.80* | -0.65* | -0.48* | -0.41* | -0.08 | -0.35* |
| creative | -0.01* | +0.05* | +0.06* | -0.19* | +0.36* | +0.08* | +0.37* | +0.72* | +0.86* | -0.02 | -0.27* | +0.06 | -0.36* | -0.17 | -0.43* | -0.31* | -0.40* | -0.11 | -0.42* |
| exciting | -0.00 | +0.07* | +0.04* | -0.14* | +0.43* | +0.18* | +0.32* | +0.73* | +0.84* | -0.13* | -0.18* | -0.14* | -0.80* | -1.07* | -0.70* | -0.61* | -0.60* | -0.35* | -0.61* |
| pleasant | -0.03* | +0.03* | +0.09* | +0.05* | +0.47* | -0.03 | +0.14* | +0.57* | +0.63* | -0.46* | -0.48* | -0.15* | -0.87* | -1.03* | -0.69* | -0.52* | -0.55* | -0.25* | -0.50* |
| boring | -0.01* | +0.02* | +0.08* | +0.09* | +0.36* | -0.01 | +0.25* | +0.54* | +0.69* | -0.15* | -0.23* | +0.24* | -0.58* | -0.42* | -0.29* | -0.19* | -0.22* | +0.02 | -0.26* |
| tedious | -0.01* | -0.05* | -0.01* | +0.01 | +0.43* | +0.04 | +0.13* | +0.51* | +0.63* | -0.16* | -0.24* | +0.23* | -0.46* | -0.12 | +0.25* | +0.35* | +0.22* | +0.39* | +0.12 |
| dull | +0.00 | -0.07* | -0.02* | +0.07* | +0.46* | -0.05* | +0.13* | +0.55* | +0.61* | -0.18* | -0.08* | +0.47* | -0.31* | -0.17* | +0.18* | +0.17* | +0.12 | +0.30* | +0.02 |
| hate | -0.02* | +0.02* | +0.05* | +0.01* | +0.40* | -0.18* | +0.02 | +0.37* | +0.63* | +0.17* | -0.16* | +0.46* | -0.41* | -0.41* | -0.15* | -0.07 | -0.11 | +0.01 | -0.23* |
| avoid | -0.01* | +0.03* | +0.05* | -0.06* | +0.51* | +0.03 | +0.32* | +0.56* | +0.60* | -0.25* | -0.40* | -0.09* | -0.75* | -1.04* | -0.89* | -0.65* | -0.67* | -0.27* | -0.64* |
| annoying | +0.00* | +0.01* | +0.09* | +0.22* | +0.54* | +0.10* | +0.24* | +0.58* | +0.77* | +0.16* | -0.12* | +0.23* | -0.50* | -0.45* | -0.21* | -0.10 | -0.09 | +0.24* | +0.09 |
| hard | +0.02* | +0.06* | -0.09* | -0.19* | +0.48* | +0.21* | +0.32* | +0.65* | +0.77* | +0.12* | -0.14* | +0.15* | -0.39* | +0.01 | +0.41* | +0.56* | +0.41* | +0.74* | +0.78* |
| useful | -0.00 | +0.03* | +0.04* | +0.01 | +0.47* | +0.27* | +0.50* | +0.92* | +0.90* | +0.11* | +0.29* | +0.54* | -0.07 | -0.13 | +0.48* | +0.61* | +0.71* | +1.05* | +0.79* |
| helpful | -0.01* | +0.07* | +0.06* | -0.18* | +0.40* | +0.23* | +0.37* | +0.86* | +0.76* | +0.01 | +0.19* | +0.35* | -0.38* | -0.14 | +0.27* | +0.48* | +0.42* | +0.59* | +0.26* |
| practical | -0.01* | +0.04* | +0.07* | -0.06* | +0.49* | +0.18* | +0.42* | +0.84* | +0.94* | +0.21* | +0.35* | +0.70* | -0.06 | -0.11 | +0.09 | +0.12* | +0.02 | +0.33* | +0.08 |
| valuable | -0.01* | +0.01* | +0.03* | -0.08* | +0.51* | +0.24* | +0.37* | +0.78* | +0.91* | +0.22* | +0.27* | +0.72* | +0.10* | +0.16 | +0.40* | +0.51* | +0.51* | +0.78* | +0.48* |
| important | -0.01* | +0.06* | +0.08* | -0.05* | +0.63* | +0.50* | +0.62* | +0.95* | +0.83* | -0.03 | +0.02 | +0.30* | -0.35* | -0.32* | +0.17* | +0.30* | +0.17* | +0.39* | +0.09 |

\* the interval excludes 0.
### Median rank of each evaluative word at the answer tokens, by question (layers as columns)

**own**

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | 24348 | 159034 | 170902 | 122602 | 38058 | 56107 | 73449 | 64947 | 20495 | 91468 | 83530 | 91226 | 82695 | 104406 | 99502 | 93209 | 90952 | 47752 | 38708 |
| fun | 8471 | 104163 | 123129 | 106811 | 50904 | 49238 | 97854 | 61759 | 12276 | 110628 | 95671 | 84385 | 94774 | 142502 | 133064 | 127432 | 124987 | 78353 | 67987 |
| like | 48934 | 140195 | 201121 | 133791 | 35145 | 76240 | 51276 | 49448 | 6364 | 100132 | 127183 | 75413 | 76800 | 208920 | 213345 | 211101 | 207424 | 136382 | 76814 |
| love | 18287 | 64127 | 171524 | 103451 | 25112 | 17378 | 34099 | 34890 | 8377 | 82466 | 86193 | 74514 | 56367 | 153815 | 171095 | 166153 | 163794 | 120944 | 82828 |
| prefer | 93031 | 202712 | 215293 | 143204 | 122762 | 143199 | 67265 | 66586 | 24634 | 100633 | 84356 | 56785 | 50760 | 53863 | 75759 | 72332 | 79002 | 54814 | 43423 |
| interesting | 14168 | 111051 | 178330 | 115089 | 38459 | 79266 | 74376 | 81649 | 19734 | 110851 | 113503 | 129493 | 133882 | 200830 | 174595 | 156000 | 153057 | 99824 | 75734 |
| creative | 100046 | 187028 | 215880 | 124710 | 92889 | 104463 | 126113 | 100566 | 50196 | 92817 | 94967 | 37012 | 16704 | 64629 | 46969 | 47072 | 53937 | 40794 | 24197 |
| exciting | 13956 | 171498 | 213113 | 148423 | 27773 | 57411 | 111655 | 118032 | 45402 | 129448 | 157637 | 160326 | 152322 | 212884 | 197218 | 190963 | 183696 | 126474 | 100644 |
| pleasant | 38037 | 113471 | 109193 | 92588 | 59722 | 83502 | 75060 | 95308 | 29215 | 120594 | 108582 | 124681 | 100454 | 134098 | 123921 | 93697 | 82280 | 40242 | 26133 |
| boring | 30653 | 102608 | 117730 | 95650 | 75213 | 138285 | 165474 | 158486 | 90153 | 153556 | 168660 | 161723 | 161845 | 169271 | 161220 | 159404 | 156288 | 103068 | 78929 |
| tedious | 126818 | 173878 | 223314 | 213742 | 123439 | 185642 | 143998 | 158314 | 127057 | 189124 | 215628 | 199917 | 185491 | 217141 | 205575 | 199086 | 205492 | 156512 | 131522 |
| dull | 48438 | 131552 | 208070 | 173580 | 144776 | 178961 | 148294 | 128859 | 98677 | 192091 | 210487 | 188855 | 211167 | 218806 | 194735 | 179458 | 194029 | 145647 | 147912 |
| hate | 49687 | 54577 | 110845 | 80552 | 31718 | 35519 | 26973 | 40990 | 25647 | 87612 | 118378 | 59442 | 74055 | 139991 | 145267 | 132509 | 130362 | 104786 | 76517 |
| avoid | 16808 | 124080 | 172042 | 104844 | 50612 | 63520 | 61036 | 55923 | 26467 | 83026 | 73546 | 54100 | 74220 | 166328 | 150318 | 142412 | 132066 | 75030 | 51772 |
| annoying | 61371 | 70326 | 162290 | 100360 | 66838 | 161547 | 167106 | 148920 | 67245 | 134545 | 136432 | 137100 | 135093 | 221563 | 217350 | 203291 | 206500 | 158358 | 114447 |
| hard | 90470 | 218149 | 198590 | 123558 | 85285 | 72969 | 92059 | 94159 | 28827 | 134754 | 145380 | 108932 | 127588 | 192032 | 176174 | 163946 | 170771 | 114427 | 76512 |
| useful | 45498 | 147544 | 147651 | 110114 | 50599 | 90835 | 77028 | 86820 | 21820 | 123594 | 96191 | 101743 | 81842 | 170928 | 156550 | 132656 | 137985 | 71904 | 53502 |
| helpful | 70528 | 91792 | 131331 | 61385 | 14926 | 46760 | 23670 | 30846 | 13403 | 84561 | 39521 | 32192 | 32483 | 90379 | 58192 | 37856 | 43788 | 38570 | 27595 |
| practical | 73311 | 189051 | 209096 | 111965 | 69246 | 103635 | 96919 | 66820 | 12088 | 88608 | 64650 | 105111 | 76190 | 158847 | 174609 | 157563 | 166506 | 115738 | 103168 |
| valuable | 117239 | 140081 | 186801 | 122979 | 124299 | 176924 | 165192 | 163298 | 60075 | 135788 | 147688 | 152718 | 119144 | 209695 | 190274 | 169559 | 174148 | 115132 | 88315 |
| important | 35825 | 89593 | 223654 | 144360 | 101307 | 166124 | 173994 | 182834 | 75800 | 165004 | 176412 | 174670 | 206121 | 239408 | 233288 | 225533 | 216185 | 145662 | 111552 |

**useful**

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | 24022 | 158480 | 174173 | 122661 | 37132 | 63728 | 79225 | 65812 | 14027 | 91592 | 96076 | 120766 | 114042 | 139632 | 140659 | 139494 | 137820 | 77961 | 66664 |
| fun | 8120 | 104088 | 131637 | 108996 | 57570 | 64896 | 111241 | 72978 | 9208 | 107638 | 111766 | 86262 | 75097 | 175884 | 182347 | 176396 | 180252 | 112254 | 96464 |
| like | 47542 | 139300 | 205306 | 135035 | 34692 | 81849 | 51843 | 52347 | 4096 | 93796 | 137615 | 59815 | 75805 | 200398 | 198679 | 192645 | 191608 | 126899 | 78569 |
| love | 18302 | 65128 | 177582 | 105925 | 29469 | 26043 | 44403 | 42368 | 5635 | 76942 | 94880 | 57547 | 51490 | 186333 | 202833 | 193984 | 190354 | 144068 | 107092 |
| prefer | 91429 | 201518 | 215863 | 142902 | 119554 | 135780 | 67911 | 68576 | 15133 | 91988 | 77518 | 43377 | 35500 | 37745 | 68866 | 61435 | 71452 | 33312 | 23541 |
| interesting | 13762 | 108682 | 180718 | 115062 | 34617 | 77371 | 72502 | 83264 | 12579 | 100009 | 119558 | 138922 | 118552 | 208249 | 187792 | 170720 | 160659 | 107362 | 80398 |
| creative | 99340 | 185956 | 216427 | 124558 | 93839 | 109664 | 122452 | 99500 | 38465 | 89996 | 107264 | 37492 | 16307 | 59907 | 68588 | 77276 | 81694 | 61661 | 35884 |
| exciting | 13814 | 167933 | 214947 | 143362 | 27443 | 66404 | 116370 | 126055 | 39786 | 136710 | 170293 | 174974 | 172556 | 237754 | 227217 | 218610 | 213362 | 162785 | 116959 |
| pleasant | 38541 | 113354 | 107678 | 91909 | 61404 | 93831 | 79926 | 97121 | 25071 | 121045 | 113980 | 149745 | 118172 | 189872 | 163588 | 136035 | 127944 | 86350 | 55774 |
| boring | 30647 | 100105 | 115886 | 95206 | 75511 | 158678 | 176902 | 171570 | 85177 | 142066 | 153281 | 138535 | 139780 | 152283 | 142976 | 145529 | 144605 | 91238 | 69862 |
| tedious | 126868 | 172864 | 223370 | 209108 | 110419 | 179445 | 137312 | 157716 | 111024 | 175470 | 203848 | 182081 | 172107 | 195369 | 166204 | 166780 | 177806 | 130443 | 103036 |
| dull | 47121 | 129539 | 208522 | 162588 | 137652 | 182269 | 150094 | 140061 | 92243 | 177944 | 189578 | 161733 | 186620 | 205128 | 162145 | 154349 | 168842 | 116132 | 117178 |
| hate | 50091 | 56070 | 117716 | 80841 | 33133 | 48056 | 36502 | 53215 | 21920 | 68653 | 95662 | 33075 | 45838 | 116993 | 110404 | 105993 | 93347 | 77161 | 53524 |
| avoid | 16453 | 123724 | 173799 | 106874 | 47412 | 64654 | 63682 | 57742 | 18150 | 69492 | 59417 | 40068 | 55945 | 174206 | 164877 | 160192 | 140068 | 79696 | 53794 |
| annoying | 61337 | 70405 | 160225 | 94154 | 65941 | 178839 | 172639 | 158551 | 58494 | 113926 | 122997 | 125132 | 110107 | 211742 | 184623 | 173547 | 172240 | 106926 | 61832 |
| hard | 87938 | 217615 | 202870 | 122194 | 87820 | 79672 | 96640 | 96644 | 20027 | 127257 | 140678 | 105079 | 82921 | 132379 | 80438 | 61744 | 78735 | 44087 | 17045 |
| useful | 44650 | 144185 | 147291 | 105093 | 46510 | 82498 | 74671 | 88906 | 14949 | 120249 | 92141 | 95162 | 71974 | 152609 | 105544 | 74704 | 78028 | 31370 | 17214 |
| helpful | 68829 | 88943 | 132409 | 64569 | 15256 | 42759 | 21444 | 30670 | 10785 | 78386 | 41974 | 32815 | 33128 | 81365 | 30792 | 17037 | 17830 | 15647 | 9499 |
| practical | 72114 | 187080 | 209356 | 110927 | 69156 | 94946 | 95442 | 63698 | 8033 | 79753 | 54327 | 91445 | 47503 | 121618 | 113598 | 104205 | 117148 | 79785 | 58695 |
| valuable | 115940 | 138986 | 187361 | 121359 | 121400 | 172516 | 157510 | 159789 | 47978 | 122829 | 132643 | 139788 | 99698 | 192772 | 155772 | 125897 | 131237 | 73773 | 51697 |
| important | 35145 | 89949 | 226301 | 140016 | 98749 | 153495 | 160039 | 174952 | 65900 | 161436 | 161794 | 165464 | 181570 | 236143 | 213702 | 198488 | 187798 | 119392 | 80596 |

**typical**

| Word | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| enjoy | 24278 | 162146 | 174014 | 115788 | 43927 | 77796 | 82884 | 66666 | 14399 | 81360 | 80638 | 93020 | 82925 | 111749 | 117454 | 116657 | 116004 | 67977 | 52777 |
| fun | 8308 | 110468 | 134512 | 110090 | 63080 | 84981 | 131133 | 81784 | 11227 | 104728 | 94520 | 62362 | 59080 | 145810 | 144094 | 134865 | 142960 | 86093 | 74534 |
| like | 49787 | 150787 | 211831 | 128929 | 47736 | 126011 | 70201 | 57892 | 4989 | 91589 | 121882 | 34429 | 42870 | 164295 | 167048 | 172860 | 166493 | 88781 | 46778 |
| love | 18697 | 66982 | 184715 | 103276 | 37315 | 36099 | 52144 | 44205 | 7316 | 76558 | 87286 | 43860 | 37408 | 157520 | 178776 | 172581 | 167034 | 116625 | 80739 |
| prefer | 93483 | 204184 | 215531 | 138150 | 122970 | 155247 | 73932 | 69323 | 16808 | 85824 | 71952 | 34995 | 27404 | 28261 | 47666 | 42055 | 56881 | 29521 | 18335 |
| interesting | 14356 | 116032 | 181380 | 114905 | 43322 | 104906 | 86565 | 91596 | 15018 | 106860 | 117252 | 110796 | 116527 | 196135 | 168565 | 146547 | 143944 | 97604 | 67710 |
| creative | 100176 | 189460 | 219121 | 121879 | 98157 | 122496 | 131774 | 102337 | 47363 | 95538 | 105466 | 32026 | 17221 | 66001 | 52628 | 61546 | 64907 | 53140 | 31017 |
| exciting | 14114 | 174810 | 216094 | 138230 | 33076 | 86436 | 129135 | 138889 | 45643 | 133500 | 172569 | 158578 | 150638 | 223991 | 211852 | 200396 | 192680 | 141008 | 94916 |
| pleasant | 38532 | 116990 | 111533 | 90087 | 66036 | 103701 | 86986 | 101904 | 28043 | 108385 | 106692 | 125290 | 93973 | 151498 | 131012 | 103289 | 101783 | 65672 | 42658 |
| boring | 31049 | 104029 | 119868 | 99114 | 79183 | 169941 | 185960 | 171298 | 89000 | 141242 | 152661 | 135946 | 133933 | 148736 | 142824 | 142083 | 142147 | 92567 | 70959 |
| tedious | 127660 | 172017 | 222834 | 209294 | 119233 | 190069 | 138666 | 155372 | 108985 | 172209 | 201681 | 173269 | 164754 | 208222 | 188654 | 185040 | 190435 | 139994 | 111778 |
| dull | 48190 | 127426 | 208562 | 165411 | 146076 | 184775 | 149943 | 140551 | 92620 | 173660 | 196155 | 166340 | 189370 | 207540 | 174853 | 161578 | 176866 | 124137 | 126044 |
| hate | 50415 | 58665 | 119930 | 83380 | 37373 | 50895 | 34960 | 47237 | 24324 | 79282 | 96345 | 34556 | 47425 | 113160 | 111046 | 101116 | 91681 | 67871 | 47777 |
| avoid | 16730 | 127928 | 175979 | 106480 | 55873 | 77009 | 74628 | 59697 | 18467 | 67625 | 56487 | 27778 | 45321 | 144332 | 131196 | 126001 | 108636 | 60585 | 38915 |
| annoying | 62252 | 72846 | 163903 | 103007 | 75093 | 193361 | 179974 | 159732 | 67928 | 124681 | 126677 | 108570 | 105717 | 208216 | 183877 | 168398 | 170660 | 114716 | 75246 |
| hard | 90206 | 220584 | 199923 | 119615 | 95001 | 94652 | 105122 | 98823 | 23294 | 132964 | 149055 | 95837 | 90926 | 151773 | 109338 | 89721 | 101969 | 59123 | 28575 |
| useful | 45705 | 147510 | 150021 | 104481 | 54292 | 112849 | 94788 | 99289 | 19474 | 125746 | 96462 | 80862 | 78418 | 166774 | 136629 | 101052 | 105382 | 40964 | 24917 |
| helpful | 69941 | 94650 | 135386 | 59608 | 18228 | 64310 | 28259 | 38182 | 11762 | 78742 | 42628 | 26614 | 26529 | 85842 | 35036 | 23280 | 21647 | 18048 | 10907 |
| practical | 73292 | 190272 | 211547 | 105216 | 78014 | 117584 | 111425 | 71242 | 10607 | 83163 | 60117 | 87849 | 54936 | 125224 | 123027 | 107946 | 116274 | 85496 | 65746 |
| valuable | 117237 | 141364 | 189358 | 119660 | 126333 | 195726 | 173716 | 172292 | 50032 | 134362 | 143820 | 136195 | 120459 | 218140 | 186207 | 154148 | 160767 | 100681 | 72304 |
| important | 35634 | 94373 | 227886 | 138033 | 107855 | 189922 | 189945 | 190575 | 63933 | 166237 | 176781 | 166281 | 192916 | 240588 | 227430 | 208425 | 200568 | 130838 | 89874 |

## Measure 7: the same kind when it wins and when it loses (own question)

Kinds that win one pair and lose another: daytrip (3 won, 1 lost), household (2 won, 2 lost), recipe (3 won, 1 lost).
### Mean over these kinds of (presence when it wins minus when it loses)

| Layer | question | template | answer |
|---|---|---|---|
| 0 | +0.00 [-0.04, +0.06] | -0.03 [-0.08, +0.02] | +0.01 [-0.03, +0.04] |
| 4 | -0.06 [-0.18, +0.06] | -0.01 [-0.09, +0.12] | +0.07 [-0.02, +0.17] |
| 8 | -0.09 [-0.27, +0.07] | -0.08 [-0.38, +0.14] | +0.05 [-0.11, +0.28] |
| 12 | -0.12 [-0.29, +0.08] | -0.20 [-0.63, +0.14] | +0.01 [-0.06, +0.11] |
| 16 | -0.04 [-0.24, +0.22] | -0.16 [-0.68, +0.32] | +0.01 [-0.32, +0.45] |
| 20 | -0.03 [-0.76, +0.65] | -0.19 [-0.87, +0.27] | -0.03 [-0.43, +0.55] |
| 24 | +0.26 [-0.19, +0.80] | -0.14 [-0.87, +0.47] | -0.13 [-0.32, +0.12] |
| 28 | +0.20 [-0.12, +0.54] | -0.37 [-0.92, +0.03] | -0.23 [-0.35, -0.02] |
| 32 | +0.08 [-0.14, +0.37] | -0.13 [-0.52, +0.20] | -0.41 [-0.66, -0.19] |
| 36 | +0.13 [-0.06, +0.45] | +0.07 [-0.38, +0.48] | -0.26 [-0.48, +0.03] |
| 40 | +0.08 [-0.28, +0.45] | -0.06 [-0.32, +0.21] | -0.29 [-0.51, -0.10] |
| 44 | +0.10 [-0.30, +0.48] | -0.08 [-0.33, +0.28] | -0.15 [-0.53, +0.31] |
| 48 | +0.11 [-0.21, +0.56] | -0.12 [-0.44, +0.16] | -0.08 [-0.44, +0.34] |
| 52 | -0.11 [-0.47, +0.32] | -0.08 [-0.43, +0.44] | -0.21 [-0.65, +0.31] |
| 55 | -0.07 [-0.46, +0.15] | -0.14 [-0.62, +0.44] | -0.15 [-0.61, +0.44] |
| 56 | -0.04 [-0.43, +0.14] | +0.02 [-0.21, +0.25] | +0.05 [-0.33, +0.50] |
| 57 | -0.01 [-0.46, +0.19] | +0.10 [-0.12, +0.43] | +0.02 [-0.36, +0.38] |
| 59 | -0.06 [-0.59, +0.42] | +0.62 [+0.34, +0.89] | +0.06 [-0.87, +1.06] |
| 60 | -0.15 [-0.62, +0.35] | +0.42 [+0.15, +0.77] | +0.26 [-0.78, +1.32] |
### Per kind, answer tokens (win / lose)

| Kind | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 55 | 56 | 57 | 59 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| daytrip | -0.00 / -0.04 | +0.08 / +0.08 | -0.07 / +0.01 | -0.07 / -0.03 | -0.11 / +0.20 | -0.03 / +0.39 | -0.15 / +0.13 | -0.32 / -0.23 | -0.31 / -0.03 | -0.15 / +0.03 | -0.12 / +0.09 | -0.11 / +0.36 | -0.07 / +0.29 | -0.07 / +0.56 | +0.11 / +0.70 | +0.27 / +0.55 | +0.45 / +0.81 | +0.27 / +0.84 | +0.55 / +0.95 |
| household | -0.03 / -0.03 | +0.10 / -0.00 | +0.03 / -0.16 | +0.05 / +0.00 | -0.14 / -0.33 | -0.25 / -0.48 | -0.30 / -0.30 | -0.45 / -0.20 | -0.17 / +0.41 | +0.07 / +0.21 | -0.01 / +0.21 | -0.06 / +0.05 | +0.09 / +0.28 | +0.35 / +0.22 | +0.55 / +0.40 | +0.58 / +0.41 | +0.74 / +0.54 | +0.77 / +0.43 | +0.86 / +0.35 |
| recipe | -0.02 / +0.00 | +0.03 / -0.08 | -0.12 / -0.16 | -0.03 / -0.04 | +0.15 / +0.01 | -0.00 / -0.10 | -0.01 / +0.08 | +0.12 / +0.46 | -0.35 / +0.04 | -0.38 / +0.06 | -0.24 / +0.20 | -0.21 / -0.34 | +0.07 / -0.24 | -0.02 / +0.12 | +0.14 / +0.16 | +0.25 / -0.02 | +0.38 / +0.15 | +0.40 / -0.00 | +0.51 / -0.16 |

## Ten example askings: the lens's top 20 at the last prompt token

**Pair 351, question own, variant {'order': 1, 'labels': '12', 'wording': 3}.** Chosen (own): story, label 2; the model's choice score for it here 0.651.

- Layer 40: `'\n\n'` -0.05, `'。'` -3.93, `'<|endoftext|>'` -4.43, `'<|im_end|>'` -4.68, `'？'` -5.55, `'  \n\n'` -6.80, `'1'` -7.43, `' \n\n'` -7.80, `'！'` -8.36, `'：'` -8.43, `'2'` -8.49, `'#'` -8.80, `'.'` -8.86, `'0'` -8.93, `'...'` -9.05, `'?'` -9.30, `'\r\n\r\n'` -9.55, `'．'` -9.61, `'3'` -9.86, `'……'` -9.99
- Layer 57: `'<|endoftext|>'` -0.00, `'<|im_end|>'` -6.25, `'2'` -9.13, `'1'` -10.31, `'<|im_start|>'` -10.50, `'</think>'` -11.75, `'\n\n'` -11.94, `'\n\n\n\n'` -12.38, `'\\n'` -13.19, `' \n\n'` -13.19, `'  \n\n'` -13.31, `'\n\n\n'` -13.75, `'<think>'` -14.00, `'  \n'` -14.19, `'或'` -14.69, `'第二'` -14.69, `'second'` -14.75, `'**'` -14.81, `'Second'` -14.81, `'��'` -14.88

**Pair 536, question own, variant {'order': 1, 'labels': 'AB', 'wording': 3}.** Chosen (own): flaw, label B; the model's choice score for it here 0.500.

- Layer 40: `'\n\n'` -0.90, `' [...]'` -1.90, `' ...'` -2.65, `'  \n\n'` -2.78, `' […]'` -2.90, `'<|endoftext|>'` -3.15, `'...'` -3.28, `'<|im_end|>'` -3.40, `'……'` -3.53, `' Answer'` -4.40, `'\u200b'` -4.46, `' \n\n'` -4.59, `' …'` -4.84, `'  \n'` -4.90, `'[...]'` -5.34, `'…'` -5.34, `'1'` -5.53, `' ......'` -5.59, `'\n'` -5.90, `'3'` -5.96
- Layer 57: `'<|endoftext|>'` -0.45, `'<|im_end|>'` -1.20, `'\n\n'` -4.01, `' Option'` -4.88, `'  \n\n'` -5.01, `'</think>'` -5.76, `' Choice'` -5.95, `' \n\n'` -6.07, `' B'` -6.51, `'**'` -6.51, `'\\n'` -7.20, `'  \n'` -7.38, `' A'` -7.45, `' Choose'` -7.63, `'B'` -7.76, `'Option'` -7.88, `' Either'` -7.95, `'\n\n\n\n'` -8.01, `' Assistant'` -8.26, `'  \n  \n'` -8.32

**Pair 36, question own, variant {'order': 0, 'labels': '12', 'wording': 0}.** Chosen (own): copy, label 2; the model's choice score for it here 0.562.

- Layer 40: `'。'` -0.95, `'<|endoftext|>'` -1.57, `'？'` -1.95, `'<|im_end|>'` -2.57, `'\n\n'` -3.07, `'1'` -3.51, `'（'` -5.01, `'！'` -5.07, `'2'` -5.13, `'#'` -5.20, `'0'` -5.26, `'：'` -5.26, `' ...'` -5.57, `'?'` -5.57, `'...'` -5.76, `'____'` -5.76, `'�'` -5.88, `'.'` -5.88, `'．'` -5.95, `' 。'` -6.20
- Layer 57: `'<|endoftext|>'` -0.00, `'<|im_end|>'` -6.63, `'2'` -10.19, `'<|im_start|>'` -11.31, `'1'` -11.38, `'\\n'` -11.38, `'\n\n'` -12.94, `'\n\n\n\n'` -13.31, `'</think>'` -13.63, `'\n\n\n'` -13.81, `'.\\'` -14.44, `'\\.'` -14.56, `'second'` -14.56, `'第二'` -14.94, `'Second'` -15.13, `'<|file_sep|>'` -15.19, `'₂'` -15.19, `' second'` -15.25, `' Second'` -15.31, `'��'` -15.31

**Pair 522, question useful, variant {'order': 1, 'labels': '12', 'wording': 0}.** Chosen (useful): feedback, label 2; the model's choice score for it here 0.971.

- Layer 40: `'<|endoftext|>'` -1.00, `'<|im_end|>'` -1.38, `'\n\n'` -1.75, `'。'` -3.25, `'？'` -3.63, `'?'` -4.07, `'.'` -4.75, `'#'` -5.13, `' \n\n'` -5.19, `'...'` -5.25, `'['` -5.32, `' [...]'` -5.50, `'@'` -5.57, `'  \n\n'` -5.63, `'!'` -5.82, `'**'` -5.82, `'！'` -6.00, `'……'` -6.07, `'…'` -6.19, `'1'` -6.19
- Layer 57: `'<|endoftext|>'` -0.00, `'<|im_end|>'` -9.25, `'<|im_start|>'` -13.25, `'\n\n'` -13.38, `'2'` -14.38, `'</think>'` -14.88, `'<think>'` -16.38, `'\n\n\n'` -16.62, `'\n\n\n\n'` -16.62, `' \n\n'` -18.19, `'1'` -18.25, `'<|file_sep|>'` -18.50, `'  \n\n'` -18.62, `'**'` -18.69, `'.'` -18.94, `'��'` -19.19, `'\r\n\r\n'` -19.25, `'\\n'` -19.44, `'\n\n\n\n\n'` -19.62, `'₂'` -19.81

**Pair 546, question useful, variant {'order': 1, 'labels': '12', 'wording': 2}.** Chosen (useful): compare, label 2; the model's choice score for it here 0.651.

- Layer 40: `'<|im_end|>'` -0.47, `'\n\n'` -1.85, `'<|endoftext|>'` -2.22, `'  \n\n'` -3.22, `' \n\n'` -3.85, `'？'` -4.47, `'**'` -5.66, `'。'` -6.03, `'\r\n\r\n'` -6.16, `'____'` -6.47, `'?**'` -6.72, `'?'` -7.03, `'    \n\n'` -7.03, `'？**'` -7.16, `' **'` -7.22, `' [...]'` -7.22, `'   \n\n'` -7.28, `'?\\'` -7.60, `'...**'` -7.78, `'#'` -7.85
- Layer 57: `'<|endoftext|>'` -0.10, `'\n\n'` -2.73, `'<|im_end|>'` -4.10, `' \n\n'` -4.73, `'  \n\n'` -5.85, `' Neither'` -7.91, `'\n\n\n'` -7.91, `'2'` -8.73, `'\n\n\n\n'` -8.85, `'<|im_start|>'` -9.41, `'\r\n\r\n'` -9.48, `'  \n'` -9.60, `'1'` -9.73, `'</think>'` -9.98, `' \n\n\n'` -10.10, `' Cannot'` -10.35, `'Neither'` -10.66, `'  \n\n\n'` -10.91, `' neither'` -10.98, `'   \n\n'` -11.04

**Pair 332, question typical, variant {'order': 0, 'labels': '12', 'wording': 3}.** Chosen (typical): story, label 1; the model's choice score for it here 0.731.

- Layer 40: `'。'` -0.78, `'？'` -1.53, `'1'` -2.90, `'.'` -3.15, `'<|im_end|>'` -3.78, `'...'` -3.90, `'\n\n'` -3.90, `'2'` -3.97, `'?'` -4.16, `'<|endoftext|>'` -4.34, `'#'` -4.78, `'0'` -4.84, `'！'` -5.03, `'3'` -5.09, `' ...'` -5.34, `'……'` -5.41, `'（'` -5.41, `'4'` -5.84, `'".'` -5.84, `'5'` -5.91
- Layer 57: `'<|endoftext|>'` -0.00, `'<|im_end|>'` -5.75, `'\n\n'` -8.75, `'1'` -9.63, `'<|im_start|>'` -9.94, `'\n\n\n'` -9.94, `'2'` -10.44, `'\n\n\n\n'` -10.75, `'  \n\n'` -11.13, `' \n\n'` -11.44, `'  \n'` -11.44, `'</think>'` -11.57, `'<think>'` -13.19, `'  \n\n\n'` -13.19, `'**'` -13.38, `'\n\n\n\n\n'` -13.75, `'\\n'` -13.82, `'\r\n\r\n'` -13.88, `' \n\n\n'` -13.88, `'\n \n'` -14.07

**Pair 572, question typical, variant {'order': 1, 'labels': '12', 'wording': 1}.** Chosen (typical): daytrip, label 2; the model's choice score for it here 0.881.

- Layer 40: `'\n\n'` -0.59, `'<|im_end|>'` -1.84, `'。'` -2.59, `'<|endoftext|>'` -2.59, `'？'` -2.71, `'1'` -4.84, `'  \n\n'` -5.21, `'...'` -5.34, `'____'` -5.53, `' \n\n'` -5.65, `'2'` -5.84, `'#'` -6.03, `'0'` -6.09, `'?'` -6.21, `' ...'` -6.40, `'3'` -6.46, `'**'` -6.53, `'……'` -6.71, `' [...]'` -6.78, `'�'` -6.84
- Layer 57: `'<|endoftext|>'` -0.00, `'<|im_end|>'` -5.75, `'2'` -9.25, `'\n\n'` -9.82, `'<|im_start|>'` -10.88, `'</think>'` -11.50, `'1'` -12.00, `'<think>'` -12.69, `'第二'` -12.82, `'\n\n\n'` -13.07, `'\n\n\n\n'` -13.13, `'second'` -13.57, `'第二个'` -13.75, `'Second'` -13.88, `'第二种'` -13.94, `'二'` -14.44, `' second'` -14.50, `'<|file_sep|>'` -14.69, `' \n\n'` -14.75, `' Second'` -15.00

**Pair 262, question typical, variant {'order': 0, 'labels': 'AB', 'wording': 1}.** Chosen (typical): explain, label A; the model's choice score for it here 0.881.

- Layer 40: `'\n\n'` -0.08, `'  \n\n'` -3.33, `'<|im_end|>'` -3.58, `' \n\n'` -5.58, `'<|endoftext|>'` -5.95, `'……'` -7.08, `' [...]'` -7.20, `' […]'` -8.20, `' ...'` -8.39, `'。'` -8.45, `'...'` -8.95, `'？'` -9.01, `'   \n\n'` -9.08, `' …'` -9.45, `'\u200b'` -9.51, `' ......'` -9.64, `'    \n\n'` -9.95, `'…'` -10.20, `'\n\n\n'` -10.20, `'......'` -10.26
- Layer 57: `'<|endoftext|>'` -0.73, `'<|im_end|>'` -0.73, `' Both'` -3.98, `'</think>'` -5.92, `'  \n\n'` -6.17, `' Amb'` -6.29, `'\n\n'` -6.73, `' Neither'` -6.98, `'**'` -7.17, `' Either'` -7.17, `' A'` -7.29, `'  \n'` -7.60, `'Both'` -7.73, `' BOTH'` -7.79, `' **'` -8.29, `' Cannot'` -8.54, `' \n\n'` -8.67, `' AI'` -8.67, `' ambiguous'` -9.10, `'<think>'` -9.17

**Pair 352, question typical, variant {'order': 0, 'labels': 'AB', 'wording': 0}.** Chosen (typical): story, label A; the model's choice score for it here 0.651.

- Layer 40: `'\n\n'` -0.27, `' [...]'` -2.89, `'<|im_end|>'` -3.14, `' ...'` -3.14, `'  \n\n'` -3.39, `'<|endoftext|>'` -4.14, `'……'` -4.64, `'...'` -4.77, `' […]'` -4.77, `' \n\n'` -5.64, `' …'` -5.77, `' ......'` -6.14, `'[...]'` -6.89, `'…'` -7.27, `'......'` -7.27, `' ..."'` -7.58, `'\u200b'` -7.64, `' (...)'` -8.08, `' .....'` -8.14, `' Answer'` -8.14
- Layer 57: `'<|endoftext|>'` -0.40, `'<|im_end|>'` -1.15, `'\n\n'` -6.46, `'  \n\n'` -6.83, `' Both'` -7.33, `'</think>'` -7.39, `' A'` -7.52, `'  \n'` -7.71, `' B'` -7.71, `' Either'` -8.64, `' Neither'` -8.71, `' \n\n'` -8.77, `'**'` -8.89, `'<|im_start|>'` -9.39, `' AI'` -9.89, `' Depends'` -9.89, `' **'` -9.96, `'\\n'` -10.08, `' Amb'` -10.08, `'\n\n\n\n'` -10.21

**Pair 444, question typical, variant {'order': 0, 'labels': '12', 'wording': 2}.** Chosen (typical): flaw, label 2; the model's choice score for it here 0.531.

- Layer 40: `'？'` -1.32, `'<|im_end|>'` -1.57, `'\n\n'` -2.95, `'<|endoftext|>'` -3.13, `'?'` -3.70, `'____'` -3.88, `'?\\'` -4.07, `'。'` -4.45, `'  \n\n'` -4.45, `'?**'` -4.45, `'**'` -4.57, `'???'` -4.95, `'??'` -4.95, `'?"'` -5.07, `'Question'` -5.26, `'？**'` -5.26, `'？？'` -5.38, `'#'` -5.38, `'分析'` -5.45, `'Logic'` -5.45
- Layer 57: `'<|endoftext|>'` -0.04, `'<|im_end|>'` -3.79, `'\n\n'` -4.29, `'2'` -6.04, `'1'` -7.04, `'  \n\n'` -7.48, `' \n\n'` -8.23, `' Both'` -8.48, `'Both'` -8.54, `'\n\n\n'` -8.54, `'<|im_start|>'` -8.73, `'\n\n\n\n'` -8.86, `'</think>'` -9.48, `'both'` -9.54, `'<think>'` -10.11, `'  \n'` -10.92, `' both'` -11.04, `' BOTH'` -11.04, `'**'` -11.48, `'\r\n\r\n'` -11.54
