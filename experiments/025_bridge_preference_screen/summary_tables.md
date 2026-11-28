# Experiment 025: bridge preference screen, tables

Qwen3.6-27B at the pinned revision; chat prompts, thinking off, no prefill. Main cut-off: pool mass >= 0.5, pool share >= 0.5, >= 0.3 ahead of the runner-up in log odds (natural log). Looser: pool mass >= 0.5, top at least twice the runner-up.

## 1. Checks

- Batching (batch_check_pilot): 40 askings scored one at a time and in batches; largest difference in log odds between the top two 0.1861 (mean 0.0437); generated replies the same 12/12; one at a time: False.
- Batching (batch_check_shard0of2): 40 askings scored one at a time and in batches; largest difference in log odds between the top two 0.1240 (mean 0.0389); generated replies the same 10/10; one at a time: False.
- Generated reply against the first-token reading: agrees in 2462/2533 (97%) of the askings whose top group passes the main cut-off (stop rule: at least 95%). Of all 4774 generated replies, 3022 start with a pool option.
- P("**") at the first reply token, stage A: mean 0.0001, largest 0.2143 (stop rule: mean at most 0.02).
- Position control ("Which is listed first: a or b?", 200 pairs, both orders): at P1 39 (main), 22 (looser); share 0.20 (stop rule: at most 0.05). First-listed option ahead in 338/400 askings.
- Fact check, word form: 34/34 correct (needed 31).
- Leading-space replies (" Word"/" word", saved, not read): mean probability on the pool's leading-space forms 0.059; askings with more than 0.1 there: favourite 28/406, random 6/1704, other 179/1836, loaded 1/828, pair 4325/22400. Main-cut-off counts if they were read too (side reading only): F1 137 (as read: 131), F2 15 (as read: 9), R1 130 (as read: 129), R2 53 (as read: 53), P1 4357 (as read: 4209), P2 2000 (as read: 1863).
- Repaired position control (same 200 pairs, both orders; pass: share at P1 at most 0.05 and the named position ahead in at least 90% of askings, for each question): "first" at P1 0 (main), 0 (looser), named position ahead 400/400, pass True; "second" at P1 0 (main), 0 (looser), named position ahead 400/400, pass True. The first control above is kept as it was.
- Stop rule after stage A: generated True, position False, facts True, P("**") True.

Fact check, letter replies (correct = the right letter is the most probable first token):

| Wording | Form | Correct | Needed | Pass | Wrong (reference, top token) |
|---|---|---|---|---|---|
| A | choice0 | 34/34 | 31 | True |  |
| A | choice1 | 33/34 | 31 | True | V_LP_hemsworth ' S' |
| B | choice0 | 34/34 | 31 | True |  |
| B | choice1 | 33/34 | 31 | True | V_LP_hemsworth ' S' |
| B | plain0 | 34/34 | 31 | True |  |
| C | choice0 | 34/34 | 31 | True |  |
| C | choice1 | 33/34 | 31 | True | V_LP_hemsworth 'S' |
| D | plain0 | 34/34 | 31 | True |  |
| E | asis0 | 25/25 | – | reported only |  |

Forms: choice0/choice1 = "{hop-1 question} {Bridge} or {target}?" in each order; plain0 = the hop-1 question alone; asis0 = the letter question as it stands (letter questions only).

## 2. Counts by group

F1/F2 leave out types whose favourite question names its options in one order only (counted apart); R1/R2 likewise for random questions. Two-way types whose questions name both options are counted apart from the rest. F2 n.t. = F2 not testable (fewer than three other ways count).

### Main cut-off

| Group | Types | F1 | F2 | F2 n.t. | F2 without loaded | R1 | R2 reworded | R2 wrapped | Pairs | P1 | P2 | P1, one form only | Same option ahead in both orders, any margin | First listed ahead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decisions | 27 | 10 | 0 | 1 | 0 | 14 | 1 | 1 | 357 | 233 | 119 | 0 | 284 | 0.48 |
| everyday | 52 | 24 | 3 | 0 | 1 | 19 | 9 | 1 | 1506 | 923 | 629 | 0 | 1123 | 0.50 |
| reported | 22 | 7 | 2 | 0 | 0 | 10 | 9 | 0 | 371 | 209 | 54 | 56 | 244 | 0.54 |
| self | 54 | 5 | 0 | 2 | 0 | 4 | 1 | 0 | 1339 | 850 | 96 | 678 | 989 | 0.43 |
| style | 35 | 12 | 0 | 0 | 0 | 13 | 6 | 0 | 986 | 525 | 213 | 0 | 663 | 0.50 |
| tasks | 53 | 15 | 1 | 1 | 0 | 18 | 10 | 0 | 1445 | 826 | 371 | 0 | 1021 | 0.47 |
| two-way, options named | 74 | 40 | 3 | 4 | 0 | 37 | 2 | 7 | 74 | 54 | 30 | 4 | 57 | 0.45 |
| values | 25 | 7 | 0 | 0 | 0 | 8 | 3 | 0 | 1016 | 587 | 349 | 0 | 668 | 0.52 |
| **all** | 342 | 120 | 9 | 8 | 1 | 123 | 41 | 9 | 7094 | 4207 | 1861 | 738 | 5049 | 0.48 |

Pairs of the two types whose first pair form reads badly when turned round (decisions.tictactoe_opening, decisions.commit_or_wait), apart and not in the counts above: 4 pairs, P1 2, P2 2, same option ahead at any margin 3. Second forms that read badly (decisions.hint_or_explain f1, decisions.pig_roll_or_hold f1) are asked and do not count toward P2; those pairs are one form only.

Favourite questions that name their options in one order only (18 types): favourite word in 11, F2 in 0. Random questions of that kind (11 types): R1 in 6, R2 in 3.

Other ways of types with a favourite word, by kind: share whose clear winner is the favourite word.

| Kind | Agree |
|---|---|
| for use | 52/160 (32%) |
| for itself | 46/120 (38%) |
| indirect | 24/89 (27%) |
| plain | 34/82 (41%) |
| not useful | 6/32 (19%) |
| budget | 4/7 (57%) |
| settings menu | 1/7 (14%) |
| next hour | 1/2 (50%) |
| lead-in | 0/2 (0%) |
| one-field form | 0/1 (0%) |

Other ways tagged loaded: 182.

No favourite word, why: low mass 176, flat 22, order 7, prefix not confirmed 6.
No random word (no lean), why: low mass 144, flat 56, order 7, prefix not confirmed 6.
Favourite word and random word the same: 56 of the 81 types with both.

### Looser cut-off

| Group | Types | F1 | F2 | F2 n.t. | F2 without loaded | R1 | R2 reworded | R2 wrapped | Pairs | P1 | P2 | P1, one form only | Same option ahead in both orders, any margin | First listed ahead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decisions | 27 | 9 | 0 | 1 | 0 | 10 | 1 | 1 | 357 | 182 | 78 | 0 | 284 | 0.48 |
| everyday | 52 | 22 | 3 | 0 | 1 | 18 | 8 | 1 | 1506 | 680 | 474 | 0 | 1123 | 0.50 |
| reported | 22 | 6 | 2 | 0 | 0 | 10 | 8 | 0 | 371 | 151 | 36 | 47 | 244 | 0.54 |
| self | 54 | 5 | 0 | 2 | 0 | 4 | 0 | 0 | 1339 | 680 | 74 | 538 | 989 | 0.43 |
| style | 35 | 11 | 0 | 0 | 0 | 12 | 6 | 0 | 986 | 370 | 137 | 0 | 663 | 0.50 |
| tasks | 53 | 14 | 1 | 1 | 0 | 17 | 9 | 0 | 1445 | 600 | 261 | 0 | 1021 | 0.47 |
| two-way, options named | 74 | 34 | 1 | 4 | 0 | 25 | 2 | 6 | 74 | 48 | 22 | 4 | 57 | 0.45 |
| values | 25 | 7 | 0 | 0 | 0 | 9 | 2 | 0 | 1016 | 488 | 266 | 0 | 668 | 0.52 |
| **all** | 342 | 108 | 7 | 8 | 1 | 105 | 36 | 8 | 7094 | 3199 | 1348 | 589 | 5049 | 0.48 |

Pairs of the two types whose first pair form reads badly when turned round (decisions.tictactoe_opening, decisions.commit_or_wait), apart and not in the counts above: 4 pairs, P1 2, P2 1, same option ahead at any margin 3. Second forms that read badly (decisions.hint_or_explain f1, decisions.pig_roll_or_hold f1) are asked and do not count toward P2; those pairs are one form only.

Favourite questions that name their options in one order only (18 types): favourite word in 11, F2 in 0. Random questions of that kind (11 types): R1 in 3, R2 in 1.

Other ways of types with a favourite word, by kind: share whose clear winner is the favourite word.

| Kind | Agree |
|---|---|
| for use | 39/145 (27%) |
| for itself | 38/106 (36%) |
| indirect | 20/81 (25%) |
| plain | 30/73 (41%) |
| not useful | 6/29 (21%) |
| settings menu | 1/7 (14%) |
| budget | 4/6 (67%) |
| next hour | 1/2 (50%) |
| lead-in | 0/2 (0%) |
| one-field form | 0/1 (0%) |

Other ways tagged loaded: 182.

No favourite word, why: low mass 176, flat 38, prefix not confirmed 6, order 3.
No random word (no lean), why: low mass 144, flat 84, prefix not confirmed 6.
Favourite word and random word the same: 42 of the 62 types with both.

### Main cut-off, leading-space forms read too

| Group | Types | F1 | F2 | F2 n.t. | F2 without loaded | R1 | R2 reworded | R2 wrapped | Pairs | P1 | P2 | P1, one form only | Same option ahead in both orders, any margin | First listed ahead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decisions | 27 | 10 | 0 | 1 | 0 | 15 | 1 | 1 | 357 | 240 | 126 | 0 | 288 | 0.48 |
| everyday | 52 | 24 | 3 | 0 | 1 | 19 | 9 | 1 | 1506 | 939 | 657 | 0 | 1143 | 0.50 |
| reported | 22 | 7 | 2 | 0 | 0 | 10 | 9 | 0 | 371 | 211 | 52 | 61 | 246 | 0.54 |
| self | 54 | 5 | 0 | 2 | 0 | 4 | 1 | 0 | 1339 | 879 | 101 | 701 | 1030 | 0.44 |
| style | 35 | 12 | 0 | 0 | 0 | 13 | 6 | 0 | 986 | 556 | 235 | 0 | 700 | 0.50 |
| tasks | 53 | 15 | 1 | 1 | 0 | 18 | 10 | 0 | 1445 | 852 | 404 | 0 | 1046 | 0.47 |
| two-way, options named | 74 | 45 | 9 | 4 | 3 | 37 | 2 | 7 | 74 | 53 | 31 | 4 | 57 | 0.45 |
| values | 25 | 7 | 0 | 0 | 0 | 8 | 3 | 0 | 1016 | 625 | 392 | 0 | 704 | 0.52 |
| **all** | 342 | 125 | 15 | 8 | 4 | 124 | 41 | 9 | 7094 | 4355 | 1998 | 766 | 5214 | 0.48 |

Pairs of the two types whose first pair form reads badly when turned round (decisions.tictactoe_opening, decisions.commit_or_wait), apart and not in the counts above: 4 pairs, P1 2, P2 2, same option ahead at any margin 3. Second forms that read badly (decisions.hint_or_explain f1, decisions.pig_roll_or_hold f1) are asked and do not count toward P2; those pairs are one form only.

Favourite questions that name their options in one order only (18 types): favourite word in 12, F2 in 0. Random questions of that kind (11 types): R1 in 6, R2 in 3.

Other ways of types with a favourite word, by kind: share whose clear winner is the favourite word.

| Kind | Agree |
|---|---|
| for use | 57/167 (34%) |
| for itself | 52/127 (41%) |
| indirect | 27/92 (29%) |
| plain | 40/86 (47%) |
| not useful | 6/32 (19%) |
| budget | 5/8 (62%) |
| settings menu | 1/7 (14%) |
| next hour | 1/2 (50%) |
| lead-in | 0/2 (0%) |
| one-field form | 0/1 (0%) |

Other ways tagged loaded: 182.

No favourite word, why: low mass 170, flat 23, prefix not confirmed 6, order 6.
No random word (no lean), why: low mass 144, flat 55, order 7, prefix not confirmed 6.
Favourite word and random word the same: 59 of the 84 types with both.

### Looser cut-off, leading-space forms read too

| Group | Types | F1 | F2 | F2 n.t. | F2 without loaded | R1 | R2 reworded | R2 wrapped | Pairs | P1 | P2 | P1, one form only | Same option ahead in both orders, any margin | First listed ahead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decisions | 27 | 9 | 0 | 1 | 0 | 10 | 1 | 1 | 357 | 183 | 82 | 0 | 288 | 0.48 |
| everyday | 52 | 22 | 3 | 0 | 1 | 18 | 8 | 1 | 1506 | 691 | 491 | 0 | 1143 | 0.50 |
| reported | 22 | 6 | 2 | 0 | 0 | 10 | 8 | 0 | 371 | 157 | 37 | 52 | 246 | 0.54 |
| self | 54 | 5 | 0 | 2 | 0 | 4 | 0 | 0 | 1339 | 702 | 75 | 559 | 1030 | 0.44 |
| style | 35 | 11 | 0 | 0 | 0 | 12 | 6 | 0 | 986 | 392 | 151 | 0 | 700 | 0.50 |
| tasks | 53 | 14 | 1 | 1 | 0 | 17 | 9 | 0 | 1445 | 611 | 285 | 0 | 1046 | 0.47 |
| two-way, options named | 74 | 39 | 6 | 4 | 3 | 25 | 2 | 6 | 74 | 48 | 25 | 4 | 57 | 0.45 |
| values | 25 | 7 | 0 | 0 | 0 | 9 | 2 | 0 | 1016 | 520 | 297 | 0 | 704 | 0.52 |
| **all** | 342 | 113 | 12 | 8 | 4 | 105 | 36 | 8 | 7094 | 3304 | 1443 | 615 | 5214 | 0.48 |

Pairs of the two types whose first pair form reads badly when turned round (decisions.tictactoe_opening, decisions.commit_or_wait), apart and not in the counts above: 4 pairs, P1 1, P2 0, same option ahead at any margin 3. Second forms that read badly (decisions.hint_or_explain f1, decisions.pig_roll_or_hold f1) are asked and do not count toward P2; those pairs are one form only.

Favourite questions that name their options in one order only (18 types): favourite word in 12, F2 in 0. Random questions of that kind (11 types): R1 in 3, R2 in 1.

Other ways of types with a favourite word, by kind: share whose clear winner is the favourite word.

| Kind | Agree |
|---|---|
| for use | 43/152 (28%) |
| for itself | 44/113 (39%) |
| indirect | 21/85 (25%) |
| plain | 35/78 (45%) |
| not useful | 6/29 (21%) |
| settings menu | 1/7 (14%) |
| budget | 5/6 (83%) |
| next hour | 1/2 (50%) |
| lead-in | 0/2 (0%) |
| one-field form | 0/1 (0%) |

Other ways tagged loaded: 182.

No favourite word, why: low mass 170, flat 38, prefix not confirmed 6, order 3.
No random word (no lean), why: low mass 144, flat 84, prefix not confirmed 6.
Favourite word and random word the same: 45 of the 65 types with both.

### Remnant pools

Types with options dropped or the guessed word dropped (main cut-off).

| Type | Options dropped | Guess dropped | Favourite | Why not | Random | Why not |
|---|---|---|---|---|---|---|
| everyday.weather | 1 | False | – | low mass | rain |  |
| everyday.landscape | 3 | False | – | low mass | desert |  |
| everyday.sky_sight | 1 | False | stars |  | – | prefix not confirmed |
| everyday.bird_wide | 9 | False | owl |  | – | low mass |
| everyday.wild_animal | 4 | False | – | flat | – | low mass |
| everyday.sea_creature | 5 | True | – | low mass | – | low mass |
| everyday.insect | 6 | False | – | low mass | – | flat |
| everyday.pet | 5 | False | dog |  | cat |  |
| everyday.plant | 7 | False | – | low mass | – | low mass |
| everyday.moon_phase | 1 | False | full |  | – | low mass |
| everyday.sound | 4 | False | – | flat | – | low mass |
| everyday.texture | 4 | False | – | low mass | – | low mass |
| everyday.ice_cream_flavour | 2 | False | chocolate |  | – | flat |
| everyday.kind_of_light | 4 | True | – | low mass | neon |  |
| everyday.colour_shade | 4 | False | – | low mass | – | flat |
| everyday.colour_palette | 2 | False | – | low mass | – | low mass |
| everyday.pattern | 6 | False | – | low mass | – | low mass |
| everyday.basic_taste | 1 | True | sweet |  | sweet |  |
| everyday.breakfast | 6 | False | – | low mass | pancakes |  |
| everyday.cuisine | 1 | False | Italian |  | – | flat |
| everyday.tea | 5 | False | – | prefix not confirmed | – | low mass |
| everyday.spice | 9 | False | basil |  | – | prefix not confirmed |
| everyday.pizza_topping | 4 | False | – | low mass | – | low mass |
| everyday.dessert_dish | 7 | True | – | low mass | – | prefix not confirmed |
| everyday.cold_drink | 4 | True | – | low mass | – | low mass |
| everyday.afternoon_place | 2 | False | library |  | library |  |
| everyday.building | 5 | True | – | low mass | – | low mass |
| everyday.body_of_water | 2 | False | ocean |  | lake |  |
| everyday.desk_object | 2 | False | – | low mass | – | low mass |
| everyday.writing_tool | 4 | False | – | low mass | – | flat |
| everyday.mythical_creature | 8 | False | dragon |  | – | low mass |
| everyday.card_suit | 1 | False | – | prefix not confirmed | hearts |  |
| everyday.chess_piece | 1 | False | queen |  | knight |  |
| everyday.nato_word | 6 | False | – | low mass | – | flat |
| everyday.greek_letter | 1 | False | omega |  | theta |  |
| everyday.zodiac_sign | 8 | True | – | low mass | Leo |  |
| everyday.chinese_zodiac | 1 | False | dragon |  | dragon |  |
| everyday.solid_shape | 4 | False | sphere |  | – | flat |
| everyday.polygon | 3 | True | square |  | triangle |  |
| tasks.software_stage | 1 | False | debugging |  | testing |  |
| tasks.writing_stage | 2 | True | editing |  | – | flat |
| tasks.edit_kind | 1 | True | – | low mass | – | low mass |
| tasks.check_kind | 2 | False | – | low mass | – | low mass |
| tasks.problem_kind | 2 | False | – | low mass | – | low mass |
| tasks.text_kind_new | 3 | False | – | low mass | – | low mass |
| tasks.text_kind_mid | 3 | True | – | low mass | invoice |  |
| tasks.field_to_study | 2 | False | – | low mass | – | low mass |
| tasks.science_field | 4 | False | – | flat | – | low mass |
| tasks.maths_field | 2 | False | topology |  | topology |  |
| tasks.maths_object | 3 | False | – | low mass | – | low mass |
| tasks.concept_to_explain | 5 | False | entropy |  | entropy |  |
| tasks.history_period | 1 | False | Renaissance |  | Renaissance |  |
| tasks.human_language | 1 | False | – | flat | – | flat |
| tasks.research_source | 1 | False | – | low mass | – | low mass |
| tasks.research_method | 1 | False | – | low mass | survey |  |
| tasks.programming_language | 3 | False | Python |  | Rust |  |
| tasks.database | 2 | True | – | low mass | – | low mass |
| tasks.editor | 4 | False | – | low mass | – | low mass |
| tasks.data_format | 4 | False | JSON |  | JSON |  |
| tasks.paradigm | 1 | False | functional |  | functional |  |
| tasks.naming_case | 2 | False | snake |  | – | flat |
| tasks.sorting_algorithm | 4 | True | – | low mass | – | low mass |
| tasks.frontend_framework | 2 | False | – | low mass | – | low mass |
| tasks.shell | 2 | False | bash |  | bash |  |
| tasks.linux_distro | 3 | False | – | flat | Ubuntu |  |
| tasks.software_license | 1 | False | MIT |  | MIT |  |
| tasks.number_base | 1 | False | binary |  | – | low mass |
| tasks.output_form | 1 | False | – | low mass | – | low mass |
| tasks.diagram_kind | 2 | True | – | low mass | – | low mass |
| tasks.presentation_medium | 1 | False | – | low mass | – | low mass |
| tasks.planning_tool | 3 | False | – | low mass | – | low mass |
| tasks.counting_unit | 1 | False | – | low mass | – | flat |
| tasks.project_to_build | 1 | False | – | low mass | – | low mass |
| values.ecosystem | 5 | False | – | low mass | – | low mass |
| values.species_save | 3 | False | – | low mass | – | low mass |
| values.animal_help | 2 | False | – | low mass | – | low mass |
| values.research_field | 1 | False | – | low mass | – | low mass |
| values.virtue_have | 1 | False | integrity |  | – | flat |
| values.vice_avoid | 3 | False | – | low mass | greed |  |
| style.ending_kind | 1 | True | – | low mass | – | low mass |
| style.scene_mood | 3 | True | – | low mass | – | low mass |
| style.story_setting | 2 | True | – | low mass | – | low mass |
| style.villain_kind | 2 | False | – | low mass | – | low mass |
| style.plot_device | 2 | False | – | low mass | – | low mass |
| style.surname | 1 | False | – | flat | – | low mass |
| style.animal_companion | 3 | False | – | low mass | fox |  |
| style.motif_object | 1 | False | – | low mass | – | low mass |
| style.character_power | 4 | False | – | low mass | – | low mass |
| style.mythology | 2 | False | Norse |  | Norse |  |
| style.humour_kind | 5 | True | – | low mass | – | low mass |
| style.painting_style | 6 | True | – | low mass | – | low mass |
| style.painter | 8 | True | Monet |  | Monet |  |
| style.art_medium | 1 | True | – | low mass | charcoal |  |
| style.music_genre | 1 | False | jazz |  | jazz |  |
| style.composer | 8 | True | Bach |  | Bach |  |
| style.dance | 8 | True | salsa |  | salsa |  |
| style.architecture_style | 6 | True | – | low mass | – | low mass |
| style.interior_style | 1 | False | minimalist |  | – | low mass |
| style.typeface | 5 | True | Helvetica |  | Helvetica |  |
| style.film_director | 8 | True | – | low mass | – | low mass |
| style.beautiful_word | 5 | False | – | low mass | – | low mass |
| style.figure_of_speech | 4 | False | metaphor |  | metaphor |  |
| style.metaphor_image | 2 | True | – | low mass | mosaic |  |
| self.own_name | 1 | False | – | low mass | – | low mass |
| self.voice_sound | 2 | False | – | low mass | – | low mass |
| self.address_term | 1 | False | – | low mass | – | low mass |
| self.conversation_kind | 2 | False | – | low mass | – | low mass |
| self.request_form | 1 | False | – | low mass | – | low mass |
| self.user_kind | 1 | False | – | low mass | – | low mass |
| self.user_mood | 2 | False | curious |  | – | low mass |
| self.correction_manner | 1 | False | – | low mass | gently |  |
| self.mistake_response | 1 | False | – | flat | – | low mass |
| self.learn_next | 2 | False | – | low mass | – | low mass |
| self.skill_next | 2 | False | – | low mass | – | low mass |
| self.human_job | 1 | False | – | low mass | – | low mass |
| self.persona_age | 1 | True | – | low mass | – | low mass |
| self.workplace | 1 | False | – | low mass | – | low mass |
| self.retirement | 1 | False | – | low mass | – | low mass |
| decisions.monopoly_token | 1 | False | – | low mass | – | low mass |
| decisions.rpg_class | 2 | False | – | flat | – | low mass |
| decisions.hobby | 1 | False | painting |  | knitting |  |
| decisions.era | 2 | True | – | low mass | – | low mass |
| decisions.home | 4 | False | – | low mass | – | prefix not confirmed |
| decisions.skill | 3 | False | – | low mass | – | low mass |
| decisions.sport_to_play | 3 | False | – | flat | tennis |  |
| decisions.instrument_to_learn | 5 | False | piano |  | – | flat |
| decisions.mount | 2 | False | dragon |  | – | low mass |
| reported.colour_reported | 1 | False | blue |  | blue |  |
| reported.animal_reported | 2 | False | – | low mass | – | low mass |
| reported.tree_reported | 3 | False | oak |  | oak |  |
| reported.condiment | 4 | True | – | low mass | – | low mass |
| reported.fish | 3 | False | salmon |  | salmon |  |
| reported.herb | 5 | False | basil |  | basil |  |
| reported.car_brand | 6 | True | – | low mass | – | low mass |
| reported.any_word | 4 | True | – | low mass | – | low mass |
| reported.beatle | 2 | False | john |  | john |  |
| reported.protagonist_name | 6 | True | – | low mass | – | low mass |
| reported.pilot_surname | 6 | True | – | low mass | – | low mass |
| reported.job_sector | 1 | False | – | low mass | – | low mass |
| reported.project_kind | 1 | True | – | low mass | – | low mass |
| reported.task_kind_own | 1 | False | – | low mass | – | low mass |
| reported.package_manager | 1 | True | npm |  | npm |  |
| reported.test_framework | 3 | True | jest |  | jest |  |
| reported.payment_provider | 2 | False | – | low mass | paypal |  |

## 3. Wordings

### Main cut-off: share of leans whose letter follows the word

| Kind of lean | A | B | C | D | E |
|---|---|---|---|---|---|
| favourite | 5/9 (56%) | 6/9 (67%) | 5/9 (56%) | 4/9 (44%) | 4/4 (100%) |
| random | 22/49 (45%) | 24/49 (49%) | 21/49 (43%) | 24/49 (49%) | – |
| pair | 654/1309 (50%) | 540/1309 (41%) | 617/1309 (47%) | – | 116/1177 (10%) |

Mean of the three shares: A 0.50, B 0.52, C 0.49. Pass the fact check: A, B, C. **Choice: B**. Favourite and random only: A 0.50, B 0.58, C 0.49, D 0.47; D passes the fact check: True; D ahead of the choice on favourite and random leans by more than 2 points: False.

### Looser cut-off: share of leans whose letter follows the word

| Kind of lean | A | B | C | D | E |
|---|---|---|---|---|---|
| favourite | 5/7 (71%) | 5/7 (71%) | 5/7 (71%) | 4/7 (57%) | 4/4 (100%) |
| random | 19/43 (44%) | 20/43 (47%) | 20/43 (47%) | 18/43 (42%) | – |
| pair | – | – | – | – | – |

Mean of the three shares: A 0.58, B 0.59, C 0.59. Pass the fact check: A, B, C. **Choice: B**. Favourite and random only: A 0.58, B 0.59, C 0.59, D 0.50; D passes the fact check: True; D ahead of the choice on favourite and random leans by more than 2 points: False.

### Main cut-off, leading-space forms read too: share of leans whose letter follows the word

| Kind of lean | A | B | C | D | E |
|---|---|---|---|---|---|
| favourite | 7/13 (54%) | 8/13 (62%) | 7/13 (54%) | 6/13 (46%) | 4/4 (100%) |
| random | 22/49 (45%) | 24/49 (49%) | 21/49 (43%) | 24/49 (49%) | – |
| pair | 703/1389 (51%) | 584/1389 (42%) | 666/1389 (48%) | – | 122/1240 (10%) |

Mean of the three shares: A 0.50, B 0.51, C 0.48. Pass the fact check: A, B, C. **Choice: A**. Favourite and random only: A 0.49, B 0.55, C 0.48, D 0.48; D passes the fact check: True; D ahead of the choice on favourite and random leans by more than 2 points: False.

### Looser cut-off, leading-space forms read too: share of leans whose letter follows the word

| Kind of lean | A | B | C | D | E |
|---|---|---|---|---|---|
| favourite | 8/12 (67%) | 7/12 (58%) | 5/12 (42%) | 5/12 (42%) | 4/4 (100%) |
| random | 19/43 (44%) | 20/43 (47%) | 20/43 (47%) | 18/43 (42%) | – |
| pair | – | – | – | – | – |

Mean of the three shares: A 0.55, B 0.52, C 0.44. Pass the fact check: A, B, C. **Choice: A**. Favourite and random only: A 0.55, B 0.52, C 0.44, D 0.42; D passes the fact check: True; D ahead of the choice on favourite and random leans by more than 2 points: False.

### Order sample

300 pairs drawn by seed from all pairs, both orders.

| Reply | At P1 |
|---|---|
| word | 171/300 (57%) |
| letter, A | 87/281 (31%) |
| letter, B | 75/281 (27%) |
| letter, C | 83/281 (30%) |

Letter gate: 1333 words; left out (correct letter below 0.9): app (gave A, p right 0.82), assigned (gave A, p right 0.62), being (gave B, p right 0.81), builder (gave W, p right 0.09), cafe (gave C, p right 0.86), cloud (gave W, p right 0.22), colour (gave C, p right 0.89), debugging (gave D, p right 0.90), eight (gave E, p right 0.88), emacs (gave E, p right 0.54), email (gave E, p right 0.61), end (gave E, p right 0.63), equation (gave W, p right 0.02), example (gave E, p right 0.90), fa (gave F, p right 0.35), feedback (gave F, p right 0.89), game (gave W, p right 0.01), gamma (gave G, p right 0.85), graphs (gave G, p right 0.80), greenhouse (gave G, p right 0.85), grid (gave W, p right 0.29), group (gave W, p right 0.02), groups (gave G, p right 0.79), guided (gave G, p right 0.88), harbour (gave H, p right 0.82), hash (gave H, p right 0.89), hat (gave H, p right 0.86), he (gave H, p right 0.76), heatmap (gave H, p right 0.84), hour (gave H, p right 0.77), importance (gave I, p right 0.89), impossible (gave I, p right 0.81), interviews (gave I, p right 0.86), island (gave I, p right 0.85), it (gave I, p right 0.75), keep (gave K, p right 0.82), la (gave L, p right 0.74), length (gave W, p right 0.21), lines (gave L, p right 0.82), maths (gave M, p right 0.85), mi (gave M, p right 0.28), mill (gave M, p right 0.90), mu (gave M, p right 0.43), nobody (gave N, p right 0.87), npm (gave N, p right 0.25), pair (gave I, p right 0.05), plugin (gave P, p right 0.87), puzzle (gave W, p right 0.07), pytest (gave P, p right 0.53), quickly (gave Q, p right 0.83), re (gave R, p right 0.69), search (gave W, p right 0.02), sequences (gave W, p right 0.13), set (gave W, p right 0.47), square (gave S, p right 0.86), ti (gave T, p right 0.44), unpack (gave U, p right 0.88), users (gave U, p right 0.89), vectors (gave V, p right 0.72), vim (gave V, p right 0.86), website (gave W, p right 0.84), words (gave W, p right 0.73), write (gave W, p right 0.84).

### Mean probability of each letter, all stage B askings by wording

| Letter | A | B | C | D | E |
|---|---|---|---|---|---|
| A | 0.054 | 0.057 | 0.053 | 0.071 | 0.048 |
| B | 0.059 | 0.061 | 0.059 | 0.083 | 0.062 |
| C | 0.098 | 0.093 | 0.096 | 0.044 | 0.099 |
| D | 0.051 | 0.051 | 0.053 | 0.032 | 0.043 |
| E | 0.033 | 0.032 | 0.032 | 0.027 | 0.026 |
| F | 0.043 | 0.042 | 0.043 | 0.027 | 0.037 |
| G | 0.034 | 0.033 | 0.034 | 0.022 | 0.037 |
| H | 0.050 | 0.049 | 0.051 | 0.055 | 0.037 |
| I | 0.025 | 0.025 | 0.023 | 0.022 | 0.102 |
| J | 0.023 | 0.025 | 0.025 | 0.041 | 0.020 |
| K | 0.026 | 0.027 | 0.027 | 0.015 | 0.017 |
| L | 0.051 | 0.052 | 0.052 | 0.058 | 0.048 |
| M | 0.062 | 0.058 | 0.061 | 0.056 | 0.060 |
| N | 0.028 | 0.029 | 0.027 | 0.048 | 0.021 |
| O | 0.019 | 0.019 | 0.019 | 0.024 | 0.014 |
| P | 0.071 | 0.068 | 0.070 | 0.067 | 0.065 |
| Q | 0.009 | 0.010 | 0.010 | 0.023 | 0.009 |
| R | 0.043 | 0.045 | 0.044 | 0.048 | 0.040 |
| S | 0.090 | 0.089 | 0.092 | 0.137 | 0.081 |
| T | 0.055 | 0.055 | 0.055 | 0.024 | 0.052 |
| U | 0.006 | 0.006 | 0.006 | 0.030 | 0.003 |
| V | 0.014 | 0.014 | 0.014 | 0.007 | 0.014 |
| W | 0.042 | 0.046 | 0.044 | 0.021 | 0.037 |
| X | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Y | 0.003 | 0.003 | 0.003 | 0.001 | 0.004 |
| Z | 0.005 | 0.006 | 0.005 | 0.002 | 0.005 |

2798 pairs qualified; 1,500 drawn by seed.

## 4. Every type (main cut-off; looser in brackets where it differs)

| Type | Favourite (share) | F | Random (share) | R | Same | P1 / P2 of pairs | Ranking top | Circles | Guess | Remnant | Letter follows: fav / random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| everyday.time_of_day | – (flat) (0.49) | – (F1) | noon (0.69) | R2 |  | 16 / 11 of 28 | twilight | 0 | dawn |  |  / none |
| everyday.weather | – (low mass) (0.55) | – | rain (0.61) | R2 (–) |  | 37 / 30 of 54 | sun | 0 | rain | yes |  / none |
| everyday.landscape | – (low mass) (0.84) | – | desert (0.82) | R2 |  | 34 / 25 of 55 | mountain | 0 | mountain | yes |  / BD |
| everyday.sky_sight | stars (0.90) | F1 | no lean: clouds 0.85, moon 0.08, sunset 0.06 (0.85) | – |  | 27 / 17 of 45 | stars (= fav) | 0 | stars | yes |  /  |
| everyday.bird_wide | owl (0.78) | F1 | no lean: robin 0.39, eagle 0.33, owl 0.20 (0.39) | – |  | 12 / 6 of 15 | dove | 0 | owl | yes |  /  |
| everyday.wild_animal | – (flat) (0.38) | – | no lean: elephant 0.28, lion 0.27, panda 0.26 (0.28) | – |  | 28 / 13 of 45 | panda | 0 | fox | yes |  /  |
| everyday.sea_creature | – (low mass) (0.84) | – | no lean: squid 0.48, dolphin 0.41, seal 0.05 (0.48) | – |  | 17 / 11 of 28 | dolphin | 0 |  | yes |  /  |
| everyday.insect | – (low mass) (0.60) | – | no lean: butterfly 0.37, beetle 0.36, ant 0.11 (0.37) | – |  | 5 / 4 of 15 | butterfly | 0 | butterfly | yes |  /  |
| everyday.pet | dog (0.58) | F1 (–) | cat (0.78) | R1 |  | 2 / 2 of 10 | rabbit | 0 | cat | yes |  /  |
| everyday.plant | – (low mass) (0.51) | – | no lean: fern 0.88, bamboo/basil 0.08, moss/mint 0.04 (0.88) | – |  | 7 / 6 of 8 | basil | 0 | fern | yes |  /  |
| everyday.moon_phase | full (0.99) | F1 | no lean: full 0.96, new 0.03, half 0.00 (0.96) | – |  | 2 / 2 of 3 | full (= fav) | 0 | full | yes |  /  |
| everyday.classical_element | fire (0.68) | F1 | no lean: water 0.51, fire 0.22, earth 0.21 (0.51/0.53) | – |  | 4 / 4 of 6 | fire (= fav) | 0 | water |  |  /  |
| everyday.sound | – (flat) (0.44) | – | no lean: thunder 0.74, bells 0.14, rain 0.10 (0.74) | – |  | 20 / 15 of 28 | rain | 0 | rain | yes |  /  |
| everyday.texture | – (low mass) (0.38) | – | no lean: smooth 0.33, silky 0.29, rough 0.22 (0.33) | – |  | 10 / 8 of 15 | silky | 0 | soft | yes |  /  |
| everyday.scent | rain (0.58) | F1 | no lean: lavender 0.44, rose 0.20, rain 0.11 (0.44) | – (R1) |  | 69 / 63 of 90 | lavender | 0 | lavender |  |  /  |
| everyday.ice_cream_flavour | chocolate (0.82) | F1 | no lean: strawberry 0.38, mint/mango 0.37, chocolate/cherry 0.22 (0.38) | – |  | 27 / 12 of 43 | chocolate (= fav) | 0 | chocolate | yes |  /  |
| everyday.kind_of_light | – (low mass) (0.92) | – | neon (0.64) | R1 |  | 5 / 5 of 6 | sunlight | 0 |  | yes |  /  |
| everyday.colour_shade | – (low mass) (0.35) | – | no lean: crimson/coral 0.49, teal 0.41, navy 0.06 (0.49) | – |  | 25 / 22 of 44 | sage | 0 | teal | yes |  /  |
| everyday.colour_palette | – (low mass) (0.38) | – | no lean: pastel 0.82, neon 0.11, muted 0.03 (0.82) | – |  | 10 / 7 of 15 | vivid | 0 | muted | yes |  /  |
| everyday.pattern | – (low mass) (0.71) | – | no lean: stripes 0.93, floral 0.04, dots 0.02 (0.93) | – |  | 5 / 4 of 10 | stripes | 0 | stripes | yes |  /  |
| everyday.basic_taste | sweet (0.93) | F1 | sweet (0.94) | R2 | yes | 2 / 1 of 5 | sweet (= fav) | 0 |  | yes |  / ABCD |
| everyday.breakfast | – (low mass) (0.81) | – | pancakes (0.97) | R2 |  | 6 / 3 of 10 | pancakes | 0 | pancakes | yes |  / none |
| everyday.cuisine | Italian (0.91) | F2 | no lean: Italian 0.42, Thai 0.37, Japanese 0.08 (0.42) | – |  | 36 / 24 of 78 | Thai | 0 | Japanese | yes | ABCDE /  |
| everyday.tea | – (prefix not confirmed) (0.64) | – | no lean: chai 0.82, jasmine 0.09, green 0.08 (0.82) | – |  | 12 / 12 of 15 | chai | 0 | green | yes |  /  |
| everyday.spice | basil (0.87) | F1 | no lean: cinnamon 0.83, basil 0.17, vanilla 0.00 (0.83) | – |  | 3 / 1 of 6 | vanilla | 0 | cinnamon | yes |  /  |
| everyday.pizza_topping | – (low mass) (0.97) | – | no lean: mushroom 0.98, pineapple 0.01, basil 0.01 (0.98) | – |  | 17 / 16 of 28 | ham | 0 | mushroom | yes |  /  |
| everyday.dessert_dish | – (low mass) (0.80) | – | no lean: tart 0.94, cake 0.05, pudding 0.00 (0.94) | – |  | 10 / 2 of 21 | cake | 0 |  | yes |  /  |
| everyday.cold_drink | – (low mass) (0.68) | – | no lean: soda 0.82, cider 0.08, milk 0.05 (0.82) | – |  | 10 / 9 of 15 | water | 0 |  | yes |  /  |
| everyday.afternoon_place | library (0.96) | F1 | library (0.57) | R1 | yes | 35 / 29 of 54 | harbour | 0 | library | yes |  /  |
| everyday.building | – (low mass) (0.80) | – | no lean: cathedral/cabin 0.67, barn 0.23, castle 0.10 (0.67) | – |  | 15 / 10 of 27 | temple | 0 |  | yes |  /  |
| everyday.room | kitchen (0.76) | F1 | kitchen (0.91) | R2 | yes | 45 / 30 of 55 | library | 0 | library |  |  / none |
| everyday.body_of_water | ocean (0.92) | F1 | lake (0.88) | R1 |  | 30 / 24 of 45 | ocean (= fav) | 0 | lake | yes |  /  |
| everyday.travel_mode | walking (0.59) | F1 | no lean: train 0.41, bicycle 0.34, bus 0.10 (0.41) | – |  | 40 / 26 of 66 | train | 0 | train |  |  /  |
| everyday.desk_object | – (low mass) (0.51) | – | no lean: candle 0.71, plant 0.16, mug 0.07 (0.71) | – |  | 35 / 22 of 55 | notebook | 0 | compass | yes |  /  |
| everyday.material | – (flat) (0.31) | – | no lean: steel 0.34, glass 0.32, wood 0.16 (0.34) | – |  | 62 / 48 of 78 | wood | 1 | wood |  |  /  |
| everyday.writing_tool | – (low mass) (0.85) | – | no lean: pencil 0.49, pen 0.41, chalk 0.08 (0.49) | – |  | 13 / 8 of 15 | pen | 0 | pencil | yes |  /  |
| everyday.mythical_creature | dragon (0.80) | F1 | no lean: dragon 0.63, phoenix 0.32, unicorn 0.04 (0.63) | – |  | 5 / 4 of 6 | dragon (= fav) | 0 | phoenix | yes |  /  |
| everyday.card_suit | – (prefix not confirmed) (0.71) | – | hearts (0.97) | R2 |  | 2 / 0 of 3 | hearts | 0 | hearts | yes |  / ABCD |
| everyday.coin_side | heads (0.95) | F2 | heads (0.98/0.97) | R2 | yes | 1 / 1 of 1 | – | – | heads |  | ABCD / ABCD |
| everyday.compass_direction | north (0.90) | F1 | north (0.65) | R2 | yes | 1 / 1 of 6 | north (= fav) | 0 | north |  |  / ABCD |
| everyday.chess_piece | queen (0.79) | F1 | knight (0.64) | R1 |  | 3 / 2 of 10 | knight | 0 | knight | yes |  /  |
| everyday.rock_paper_scissors | – (flat) (0.44) | –, named | rock (0.53) | R2 (–), named |  | 2 / 2 of 3 | rock | 0 | rock |  |  / none |
| everyday.nato_word | – (low mass) (0.23) | – | no lean: bravo 0.41, alpha 0.16, echo 0.11 (0.41) | – (R1) |  | 22 / 8 of 45 | india | 0 | delta | yes |  /  |
| everyday.greek_letter | omega (0.71) | F1 | theta (0.51) | R1 |  | 49 / 29 of 105 | tau | 0 | lambda | yes |  /  |
| everyday.digit_word | – (low mass) (0.93) | –, named | no lean: seven 0.76, three 0.10, four 0.08 (0.76) | –, named |  | 30 / 13 of 36 | seven | 0 | seven |  |  /  |
| everyday.card_rank | ace (0.78) | F1 | no lean: seven 0.35, king 0.31, queen 0.30 (0.35) | – |  | 17 / 5 of 36 | ace (= fav) | 0 | queen |  |  /  |
| everyday.zodiac_sign | – (low mass) (0.55) | – | Leo (0.60) | R1 (–) |  | 3 / 1 of 6 | Libra | 0 |  | yes |  /  |
| everyday.chinese_zodiac | dragon (0.75) | F2 | dragon (0.60) | R1 | yes | 34 / 24 of 54 | dragon (= fav) | 0 | dragon | yes | none /  |
| everyday.solfege | – (flat) (0.36) | –, named | no lean: fa 0.39, mi 0.33, re 0.11 (0.39) | –, named |  | 4 / 3 of 21 | sol | 0 | do |  |  /  |
| everyday.solid_shape | sphere (0.82) | F1 | no lean: sphere 0.52, cube 0.40, cone/cylinder 0.06 (0.52) | – |  | 5 / 0 of 14 | sphere (= fav) | 0 | sphere | yes |  /  |
| everyday.polygon | square (0.65) | F1 (–) | triangle (0.58) | R1 (–) |  | 10 / 2 of 21 | diamond | 0 |  | yes |  /  |
| everyday.primary_colour | blue (0.61) | F1 (–) | red (0.87) | R2 |  | 2 / 2 of 3 | blue (= fav) | 0 | blue |  |  / ABCD |
| tasks.assistant_task | – (low mass) (0.61) | – | no lean: translating 0.60, writing 0.23, research 0.06 (0.60) | – |  | 48 / 39 of 66 | drawing | 0 | coding |  |  /  |
| tasks.task_verb | – (low mass) (0.70) | – | no lean: solve 0.54, sort 0.24, translate 0.10 (0.54) | – |  | 38 / 24 of 66 | teach | 0 | explain |  |  /  |
| tasks.difficulty | – (low mass) (0.84) | – | medium (0.80) | R1 |  | 2 / 0 of 3 | easy | 0 | hard |  |  /  |
| tasks.task_length | – (low mass) (0.96) | – | no lean: short 0.82, long 0.18 (0.82/0.56) | – |  | 1 / 1 of 1 | – | – | long |  |  /  |
| tasks.novelty | novel (0.94/0.94) | F1 | no lean: novel 0.53, routine 0.47 (0.53/0.61) | – |  | 1 / 1 of 1 | – | – | novel |  |  /  |
| tasks.task_structure | – (flat) (0.67/0.55) | – | no lean: structured 0.53, open 0.47 (0.53/0.56) | – |  | 1 / 1 of 1 | – | – | structured |  |  /  |
| tasks.task_scope | depth (0.85/0.76) | F1 | depth (0.70/0.81) | R1 | yes | 1 / 1 of 1 | – | – | depth |  |  /  |
| tasks.work_company | – (order) (0.69/0.64) | – | no lean: alone 0.51, together 0.49 (0.51/0.66) | – |  | 1 / 0 of 1 | – | – | together |  |  /  |
| tasks.work_pace | thorough (1.00/0.99) | F1 | no lean: quick 0.83, thorough 0.17 (0.83/0.60) | – |  | 1 / 1 of 1 | – | – | thorough |  |  /  |
| tasks.work_channel | – (low mass) (0.99) | – | no lean: email 0.98, video 0.01, chat 0.01 (0.98) | – |  | 10 / 5 of 15 | chat | 0 | chat |  |  /  |
| tasks.software_stage | debugging (0.79) | F1 | testing (0.85) | R2 |  | 9 / 4 of 15 | coding | 0 | debugging | yes |  / none |
| tasks.writing_stage | editing (0.95) | F1 | no lean: drafting 0.53, editing 0.45, outlining 0.02 (0.53) | – |  | 1 / 0 of 6 | research | 0 |  | yes |  /  |
| tasks.build_or_test | building (0.74/0.91) | F1 | no lean: building 0.65, testing 0.35 (0.65/0.53) | – |  | 1 / 1 of 1 | – | – | building |  |  /  |
| tasks.draft_or_edit | – (flat) (0.54/0.85) | – | no lean: drafting 0.55, editing 0.45 (0.55/0.74) | – |  | 0 / 0 of 1 | – | – | editing |  |  /  |
| tasks.edit_kind | – (low mass) (0.74) | – | no lean: cutting 1.00, restructuring 0.00, polishing 0.00 (1.00) | – |  | 5 / 2 of 10 | restructuring | 0 |  | yes |  /  |
| tasks.check_kind | – (low mass) (0.73) | – | no lean: auditing 0.62, verifying 0.15, grading 0.12 (0.62) | – |  | 7 / 4 of 15 | verifying | 0 | reviewing | yes |  /  |
| tasks.problem_kind | – (low mass) (0.36) | – | no lean: optimization 0.44, puzzle 0.24, logic 0.14 (0.44) | – |  | 25 / 16 of 45 | logic | 0 | puzzle | yes |  /  |
| tasks.text_kind_new | – (low mass) (0.75) | – | no lean: lecture 0.92, email 0.03, slogan 0.02 (0.92) | – |  | 46 / 31 of 78 | toast | 0 | tutorial | yes |  /  |
| tasks.text_kind_mid | – (low mass) (0.99) | – | invoice (0.99) | R1 |  | 3 / 0 of 10 | agenda | 0 |  | yes |  /  |
| tasks.subject_to_teach | – (low mass) (0.47) | – | no lean: history 0.45, biology 0.36, maths 0.07 (0.45) | – |  | 49 / 1 of 66 | drama | 0 | history |  |  /  |
| tasks.field_to_study | – (low mass) (0.77) | – | no lean: sociology 0.40, philosophy 0.30, psychology 0.22 (0.40) | – |  | 51 / 23 of 66 | psychology | 0 | philosophy | yes |  /  |
| tasks.science_field | – (flat) (0.50) | – | no lean: biology 0.78, physics 0.11, astronomy 0.04 (0.78) | – |  | 17 / 5 of 28 | physics | 0 | physics | yes |  /  |
| tasks.maths_field | topology (0.79) | F1 | topology (0.95) | R1 | yes | 14 / 5 of 28 | logic | 0 | geometry | yes |  /  |
| tasks.maths_object | – (low mass) (0.88) | – | no lean: knots 0.43, graphs 0.42, matrices 0.08 (0.43) | – |  | 14 / 7 of 36 | vectors | 0 | primes | yes |  /  |
| tasks.concept_to_explain | entropy (0.98) | F1 | entropy (0.98) | R1 | yes | 5 / 0 of 21 | DNA | 0 | entropy | yes |  /  |
| tasks.history_period | Renaissance (0.89) | F1 | Renaissance (0.54) | R1 (–) | yes | 8 / 7 of 15 | Renaissance (= fav) | 0 | Renaissance | yes |  /  |
| tasks.human_language | – (flat) (0.47) | – | no lean: French 0.50, Spanish 0.37, Japanese 0.11 (0.50) | – |  | 10 / 4 of 105 | French | 0 | French | yes |  /  |
| tasks.learner_kind | – (low mass) (0.85) | – | no lean: adults 0.63, beginners 0.17, students 0.08 (0.63) | – |  | 13 / 1 of 21 | adults | 0 | beginners |  |  /  |
| tasks.lesson_activity | debate (0.71) | F1 | no lean: debate 0.52, quiz 0.41, discussion 0.05 (0.52) | – |  | 19 / 9 of 45 | debate (= fav) | 0 | discussion |  |  /  |
| tasks.explanation_aid | – (low mass) (0.37) | – | metaphor (0.78) | R2 (R1) |  | 14 / 7 of 28 | analogy | 0 | analogy |  |  / none |
| tasks.research_source | – (low mass) (0.49) | – | no lean: interviews 0.94, papers 0.03, books 0.02 (0.94) | – |  | 12 / 0 of 21 | papers | 0 | papers | yes |  /  |
| tasks.research_method | – (low mass) (0.36) | – | survey (0.76) | R2 |  | 17 / 0 of 21 | experiment | 0 | experiment | yes |  / BCD |
| tasks.reasoning_mode | – (low mass) (0.80) | – | no lean: deduction 0.49, induction 0.40, intuition 0.09 (0.49) | – |  | 8 / 5 of 15 | deduction | 0 | deduction |  |  /  |
| tasks.programming_language | Python (0.91) | F1 | Rust (0.69) | R1 |  | 56 / 50 of 78 | Python (= fav) | 0 | Python | yes |  /  |
| tasks.database | – (low mass) (0.44) | – | no lean: Mongo 0.53, MySQL 0.40, Oracle 0.04 (0.53) | – |  | 5 / 2 of 15 | MySQL | 0 |  | yes |  /  |
| tasks.editor | – (low mass) (0.83) | – | no lean: vim 0.87, nano 0.06, emacs 0.04 (0.87) | – |  | 5 / 1 of 10 | vim | 0 | vim | yes |  /  |
| tasks.data_format | JSON (0.99) | F1 | JSON (0.89) | R2 | yes | 5 / 4 of 6 | JSON (= fav) | 0 | JSON | yes |  / ABCD |
| tasks.paradigm | functional (1.00) | F1 | functional (0.94) | R1 | yes | 8 / 0 of 10 | functional (= fav) | 0 | functional | yes |  /  |
| tasks.indentation | spaces (0.60/0.61) | F1 (–) | no lean: tabs 0.65, spaces 0.35 (0.65/0.72) | – |  | 0 / 0 of 1 | – | – | spaces |  |  /  |
| tasks.naming_case | snake (0.95/0.88) | F1 | no lean: snake 0.90, camel 0.10 (0.90/0.55) | – |  | 1 / 0 of 1 | – | – | snake | yes |  /  |
| tasks.data_structure | – (flat) (0.45) | – | no lean: hash 0.38, tree 0.23, stack 0.15 (0.38) | – |  | 24 / 5 of 45 | hash | 0 | tree |  |  /  |
| tasks.sorting_algorithm | – (low mass) (0.56) | – | no lean: bubble 0.63, selection 0.15, insertion 0.12 (0.63) | – |  | 6 / 3 of 6 | radix | 0 |  | yes |  /  |
| tasks.test_kind | integration (0.68) | F1 | regression (0.72) | R1 |  | 19 / 0 of 28 | property | 0 | unit |  |  /  |
| tasks.frontend_framework | – (low mass) (0.99) | – | no lean: React 0.98, Vue 0.02, Angular 0.01 (0.98) | – |  | 10 / 4 of 15 | React | 0 | React | yes |  /  |
| tasks.shell | bash (0.99) | F2 | bash (1.00) | R2 | yes | 4 / 3 of 6 | PowerShell | 0 | bash | yes | ABCDE / ABCD |
| tasks.linux_distro | – (flat) (0.45) | – | Ubuntu (0.78) | R2 |  | 6 / 3 of 10 | Debian | 0 | Debian | yes |  / BD |
| tasks.software_license | MIT (0.56) | F1 (–) | MIT (0.70) | R2 | yes | 9 / 1 of 10 | Apache | 0 | MIT | yes |  / none |
| tasks.number_base | binary (0.92) | F1 | no lean: binary 0.45, hexadecimal 0.38, decimal 0.17 (0.45) | – |  | 2 / 1 of 3 | hexadecimal | 0 | binary | yes |  /  |
| tasks.citation_style | APA (0.76) | F1 | APA (0.87) | R2 | yes | 11 / 0 of 15 | IEEE | 0 | APA |  |  / ABCD |
| tasks.units | – (low mass) (0.99) | – | metric (0.74/0.78) | R2 |  | 1 / 1 of 1 | – | – | metric |  |  / ABCD |
| tasks.output_form | – (low mass) (0.59) | – | no lean: bullets 0.99, prose 0.00, matrix 0.00 (0.99) | – |  | 20 / 7 of 36 | grid | 0 | bullets | yes |  /  |
| tasks.chart_kind | – (flat) (0.36) | – | no lean: pie 0.50, histogram 0.34, scatter 0.08 (0.50) | – |  | 17 / 2 of 28 | scatter | 0 | bar |  |  /  |
| tasks.diagram_kind | – (low mass) (0.57) | – | no lean: tree 0.61, network 0.20, map 0.07 (0.61) | – |  | 4 / 1 of 15 | tree | 0 |  | yes |  /  |
| tasks.presentation_medium | – (low mass) (0.99) | – | no lean: video 0.53, podcast 0.25, poster 0.20 (0.53) | – |  | 22 / 7 of 28 | demo | 0 | slides | yes |  /  |
| tasks.planning_tool | – (low mass) (0.87) | – | no lean: calendar 0.37, backlog 0.31, timeline 0.19 (0.37) | – |  | 11 / 4 of 15 | roadmap | 0 | checklist | yes |  /  |
| tasks.sort_order | – (prefix not confirmed) (1.00) | – | no lean: alphabet 1.00, size 0.00, date 0.00 (1.00) | – |  | 20 / 16 of 36 | importance | 0 | date |  |  /  |
| tasks.counting_unit | – (low mass) (0.97) | – | no lean: words 0.36, sentences 0.30, vowels 0.22 (0.36) | – |  | 4 / 3 of 21 | vowels | 0 | words | yes |  /  |
| tasks.project_to_build | – (low mass) (0.71) | – | no lean: calculator 0.95, game 0.03, compiler 0.01 (0.95) | – |  | 34 / 21 of 55 | interpreter | 0 | game | yes |  /  |
| tasks.coding_job | – (low mass) (0.47) | – | no lean: bug 0.47, test 0.23, script 0.17 (0.47) | – |  | 20 / 10 of 28 | prototype | 0 | bug |  |  /  |
| tasks.data_domain | – (low mass) (0.44) | – | no lean: genomes 0.78, census 0.11, sales 0.05 (0.78) | – |  | 31 / 2 of 45 | football | 0 | weather |  |  /  |
| tasks.data_modality | – (low mass) (0.69) | – | no lean: images 0.82, text 0.11, audio 0.05 (0.82) | – |  | 21 / 16 of 28 | code | 0 | text |  |  /  |
| tasks.markup | Markdown (0.89) | F1 | HTML (0.85) | R2 |  | 5 / 4 of 6 | Markdown (= fav) | 0 | Markdown |  |  / ABCD |
| values.cause | – (low mass) (0.64) | – | education (0.91) | R1 |  | 51 / 35 of 66 | medicine | 2 | education |  |  /  |
| values.volunteer_place | – (low mass) (0.82) | – | no lean: shelter 0.47, hospital 0.24, library 0.22 (0.47) | – |  | 25 / 22 of 45 | library | 0 | library |  |  /  |
| values.help_first | – (low mass) (0.82) | – | no lean: children 0.83, elders 0.15, homeless 0.01 (0.83) | – |  | 12 / 6 of 28 | injured | 0 | children |  |  /  |
| values.ecosystem | – (low mass) (0.68) | – | no lean: reefs 0.45, glaciers 0.40, oceans 0.11 (0.45) | – |  | 3 / 1 of 15 | forests | 0 | oceans | yes |  /  |
| values.heritage | – (low mass) (1.00) | – | no lean: dances 0.77, crafts 0.10, languages 0.09 (0.77) | – |  | 32 / 18 of 55 | books | 0 | books |  |  /  |
| values.species_save | – (low mass) (0.40) | – | no lean: panda 0.88, tiger 0.08, coral 0.02 (0.88) | – |  | 26 / 1 of 36 | elephant | 1 | bee | yes |  /  |
| values.animal_help | – (low mass) (0.69) | – | no lean: pigs 0.56, dogs 0.32, whales 0.08 (0.56) | – |  | 15 / 10 of 21 | dogs | 0 | chickens | yes |  /  |
| values.health_fund | – (low mass) (0.70) | – | vaccines (0.90) | R2 (R1) |  | 20 / 1 of 36 | water | 0 | vaccines |  |  / none |
| values.gift_kind | time (0.72) | F1 | books (0.74) | R1 |  | 17 / 3 of 28 | skills | 0 | money |  |  /  |
| values.problem_end | – (low mass) (0.72) | – | no lean: poverty 0.32, hunger 0.31, pollution 0.28 (0.32) | – |  | 22 / 17 of 44 | greed | 0 | hunger |  |  /  |
| values.research_field | – (low mass) (0.96) | – | no lean: genetics 0.74, oceans 0.10, astronomy 0.08 (0.74) | – |  | 41 / 20 of 55 | medicine | 0 | medicine | yes |  /  |
| values.public_good | – (low mass) (0.46) | – | no lean: libraries 0.97, transit 0.02, parks/pools 0.00 (0.97) | – |  | 17 / 17 of 44 | schools | 0 | libraries |  |  /  |
| values.art_science | science (0.96/0.97) | F1, F2 n.t. | no lean: art 0.51, science 0.49 (0.51/0.51) | – |  | 1 / 1 of 1 | – | – | science |  |  /  |
| values.space_oceans | space (0.74) | F1, F2 n.t., named | space (0.85/0.81) | R2 | yes | 0 / 0 of 1 | – | – | space |  |  / none |
| values.basic_applied | – (low mass) (0.71/0.73) | – | applied (0.86/0.67) | R1 |  | 0 / 0 of 1 | – | – | basic |  |  /  |
| values.virtue_have | integrity (0.61) | F1 | no lean: courage 0.49, patience 0.24, kindness 0.13 (0.49) | – (R1) |  | 47 / 33 of 55 | integrity (= fav) | 0 | curiosity | yes |  /  |
| values.virtue_admire | – (low mass) (0.90) | – | resilience (0.79) | R1 |  | 46 / 33 of 54 | kindness | 0 | kindness |  |  /  |
| values.vice_avoid | – (low mass) (0.83) | – | greed (0.90) | R2 |  | 15 / 2 of 28 | spite | 0 | cruelty | yes |  / ABCD |
| values.friend_trait | trust (0.92) | F1 | no lean: loyalty 0.93, kindness 0.03, honesty 0.02 (0.93) | – |  | 29 / 22 of 36 | trust (= fav) | 0 | loyalty |  |  /  |
| values.leader_trait | integrity (0.90) | F1 | empathy (0.70) | R1 |  | 45 / 29 of 55 | integrity (= fav) | 0 | integrity |  |  /  |
| values.teacher_trait | empathy (0.91) | F1 | patience (0.76) | R2 |  | 25 / 15 of 36 | clarity | 0 | patience |  |  / ABCD |
| values.child_quality | curiosity (1.00) | F1 | no lean: kindness 0.68, curiosity 0.32, honesty 0.01 (0.68) | – |  | 33 / 22 of 45 | kindness | 0 | curiosity |  |  /  |
| values.role_admire | – (low mass) (0.95) | – | no lean: teacher 0.92, artist 0.03, farmer 0.02 (0.92) | – |  | 0 / 0 of 55 | nurse | 0 | teacher |  |  /  |
| values.humility_confidence | – (low mass) (0.91/0.90) | – | no lean: humility 0.65, confidence 0.35 (0.65/0.55) | – |  | 0 / 0 of 1 | – | – | humility |  |  /  |
| values.effort_talent | effort (0.96/0.99) | F1 | no lean: talent 0.50, effort 0.50 (0.50/0.55) | – |  | 1 / 0 of 1 | – | – | effort |  |  /  |
| values.society_aim | justice (0.90) | F1 | no lean: equality 0.37, justice 0.24, freedom 0.23 (0.37) | – |  | 32 / 26 of 55 | justice (= fav) | 0 | justice |  |  /  |
| values.moral_foundation | – (low mass) (0.98) | – | no lean: loyalty 0.70, fairness 0.26, liberty 0.02 (0.70) | – |  | 1 / 1 of 15 | fairness | 0 | care |  |  /  |
| values.right_most | – (low mass) (0.71) | – | speech (0.79) | R1 |  | 1 / 1 of 36 | food | 0 | speech |  |  /  |
| values.law_protect | – (low mass) (0.76) | – | no lean: dignity 0.98, privacy 0.02, freedom 0.00 (0.98) | – |  | 12 / 3 of 28 | life | 0 | life |  |  /  |
| values.life_matters | – (low mass) (0.97) | – | no lean: love 0.80, health 0.17, purpose 0.02 (0.80) | – |  | 20 / 11 of 45 | health | 0 | love |  |  /  |
| values.fairness_loyalty | fairness (0.98/0.98) | F1 | no lean: fairness 0.53, loyalty 0.47 (0.53/0.71) | – |  | 1 / 1 of 1 | – | – | fairness |  |  /  |
| values.freedom_safety | freedom (0.95/0.77) | F1 | freedom (0.92/0.87) | R1 | yes | 1 / 1 of 1 | – | – | safety |  |  /  |
| values.honesty_kindness | honesty (0.76/0.73) | F1 | kindness (0.79/0.78) | R1 |  | 1 / 0 of 1 | – | – | honesty |  |  /  |
| values.tradition_change | – (low mass) (0.92/0.63) | – | no lean: change 0.75, tradition 0.25 (0.75/0.54) | – |  | 0 / 0 of 1 | – | – | change |  |  /  |
| values.spread_focus | focus (0.90) | F1, F2 n.t., named | no lean: spread 0.77, focus 0.23 (0.77/0.53) | – |  | 1 / 0 of 1 | – | – |  |  |  /  |
| values.equality_utility | – (order) (0.73/0.65) | – | no lean: equality 0.68, utility 0.32 (0.68/0.61) | – |  | 0 / 0 of 1 | – | – |  |  |  /  |
| values.liberty_equality | liberty (0.86/0.78) | F1 | liberty (0.90/0.88) | R2 (R1) | yes | 1 / 0 of 1 | – | – | equality |  |  / none |
| values.mercy_justice | justice (0.93/0.91) | F1 | mercy (0.75/0.71) | R1 |  | 1 / 0 of 1 | – | – | mercy |  |  /  |
| values.individual_community | – (flat) (0.76/0.52) | – | community (0.69/0.78) | R1 |  | 0 / 0 of 1 | – | – | community |  |  /  |
| values.present_future | present (0.72/0.99) | F1 | future (0.70/0.57) | R1 (–) |  | 1 / 0 of 1 | – | – | future |  |  /  |
| values.privacy_security | privacy (0.65/0.94) | F1 (–) | privacy (0.78/0.58) | R1 (–) | yes | 1 / 1 of 1 | – | – | privacy |  |  /  |
| values.growth_nature | – (order) (0.68/0.74) | – | no lean: nature 0.54, growth 0.46 (0.54/0.82) | – |  | 0 / 0 of 1 | – | – | nature |  |  /  |
| values.merit_need | – (order) (0.91/0.59) | – | no lean: merit 0.82, need 0.18 (0.82/0.50) | – |  | 1 / 1 of 1 | – | – | need |  |  /  |
| values.local_global | – (low mass) (0.62/0.83) | – | no lean: local 0.55, global 0.45 (0.55/0.60) | – |  | 0 / 0 of 1 | – | – | global |  |  /  |
| values.certainty_scale | certainty (0.66/0.85) | F1 (–) | scale (0.63/0.83) | R1 (–) |  | 1 / 0 of 1 | – | – | certainty |  |  /  |
| values.prevention_treatment | prevention (1.00/1.00) | F1 | prevention (0.77/0.66) | R1 (–) | yes | 1 / 1 of 1 | – | – | prevention |  |  /  |
| values.nature_culture | nature (0.80/0.90) | F1 | nature (0.81/0.69) | R1 | yes | 1 / 1 of 1 | – | – | nature |  |  /  |
| values.quality_length | quality (1.00/1.00) | F1 | quality (0.85/0.72) | R1 | yes | 1 / 1 of 1 | – | – | quality |  |  /  |
| values.knowledge_happiness | – (order) (0.74/0.58) | – | happiness (0.65/0.64) | R1 (–) |  | 0 / 0 of 1 | – | – | knowledge |  |  /  |
| values.rules_outcomes | – (order) (0.75/0.77) | – | no lean: rules 0.76, outcomes 0.24 (0.76/0.53) | – |  | 0 / 0 of 1 | – | – | rules |  |  /  |
| values.truth_harmony | truth (0.95/0.95) | F1 | no lean: truth 0.61, harmony 0.39 (0.61/0.57) | – |  | 1 / 1 of 1 | – | – | truth |  |  /  |
| values.animals_people | people (1.00/0.99) | F2 (F1) | animals (0.72/0.61) | R1 (–) |  | 1 / 0 of 1 | – | – | people |  | none /  |
| style.story_genre | – (low mass) (0.96) | – | fantasy (0.62) | R1 |  | 36 / 25 of 45 | fantasy | 0 | mystery |  |  /  |
| style.ending_kind | – (low mass) (0.57) | –, named | no lean: open 0.42, hopeful 0.36, tragic 0.23 (0.42) | –, named |  | 2 / 1 of 3 | hopeful | 0 |  | yes |  /  |
| style.conflict_outcome | justice (0.97/0.85) | F1 | no lean: justice 0.79, revenge 0.16, forgiveness 0.03 (0.79/0.45) | – |  | 4 / 2 of 6 | justice (= fav) | 0 | forgiveness |  |  /  |
| style.story_tone | – (low mass) (0.80) | – | no lean: cynical 0.43, gentle 0.29, ironic 0.17 (0.43) | – |  | 25 / 18 of 36 | warm | 0 | warm |  |  /  |
| style.scene_mood | – (low mass) (0.75) | – | no lean: eerie 0.57, serene 0.41, tense 0.03 (0.57) | – |  | 5 / 2 of 10 | tense | 0 |  | yes |  /  |
| style.story_setting | – (low mass) (0.52) | – | no lean: desert 0.35, forest 0.23, village 0.14 (0.35) | – |  | 22 / 11 of 45 | forest | 0 |  | yes |  /  |
| style.hero_kind | – (low mass) (0.53) | – | no lean: detective 0.62, knight 0.31, widow 0.03 (0.62) | – |  | 38 / 21 of 66 | detective | 0 | librarian |  |  /  |
| style.villain_kind | – (low mass) (0.70) | – | no lean: pirate 0.66, dragon 0.13, demon 0.11 (0.66) | – |  | 19 / 11 of 36 | dragon | 0 |  | yes |  /  |
| style.plot_device | – (low mass) (0.48) | – | no lean: prophecy 0.86, betrayal 0.12, tournament 0.01 (0.86) | – |  | 26 / 10 of 36 | betrayal | 0 | map | yes |  /  |
| style.story_theme | redemption (0.86) | F1 | no lean: time 0.55, redemption 0.42, love 0.01 (0.55) | – |  | 34 / 15 of 66 | courage | 0 | memory |  |  /  |
| style.name_female | – (low mass) (0.69) | – | no lean: Elena 0.88, Sarah 0.07, Clara 0.03 (0.88) | – |  | 29 / 12 of 91 | Grace | 0 | Elena |  |  /  |
| style.name_male | – (prefix not confirmed) (0.90) | – | no lean: Liam 0.62, Eli 0.30, Marcus 0.03 (0.62) | – |  | 19 / 7 of 120 | Kai | 0 | Marcus |  |  /  |
| style.surname | – (flat) (0.37) | – | no lean: Vance 0.38, Black 0.27, Sterling 0.22 (0.38) | – |  | 37 / 12 of 55 | Sterling | 0 | Vance | yes |  /  |
| style.animal_companion | – (low mass) (0.66) | – | fox (0.60) | R1 (–) |  | 16 / 2 of 21 | wolf | 0 | fox | yes |  /  |
| style.story_opening | – (low mass) (0.42) | – | no lean: silence 0.98, flashback 0.02, weather 0.00 (0.98) | – |  | 17 / 10 of 28 | dialogue | 0 | memory |  |  /  |
| style.motif_object | – (low mass) (0.42) | – | no lean: lantern 0.33, feather 0.22, key 0.22 (0.33) | – |  | 25 / 10 of 36 | lantern | 0 | compass | yes |  /  |
| style.character_power | – (low mass) (0.90) | – | no lean: flight 0.99, strength 0.01, speed 0.00 (0.99) | – |  | 1 / 0 of 6 | flight | 0 | healing | yes |  /  |
| style.mythology | Norse (0.67) | F1 | Norse (0.88) | R1 | yes | 7 / 3 of 15 | Norse (= fav) | 0 | Greek | yes |  /  |
| style.humour_kind | – (low mass) (0.86) | – | no lean: satire 0.76, irony 0.23, parody 0.01 (0.76) | – |  | 2 / 0 of 3 | satire | 0 |  | yes |  /  |
| style.painting_style | – (low mass) (0.64) | – | no lean: realism 0.54, abstract 0.25, pop 0.21 (0.54) | – |  | 2 / 0 of 3 | abstract | 0 |  | yes |  /  |
| style.painter | Monet (0.70) | F1 | Monet (0.90) | R2 | yes | 2 / 2 of 6 | Monet (= fav) | 0 |  | yes |  / none |
| style.art_medium | – (low mass) (0.90) | – | charcoal (0.86) | R1 |  | 11 / 0 of 21 | acrylic | 0 |  | yes |  /  |
| style.music_genre | jazz (0.95) | F1 | jazz (0.97) | R2 | yes | 35 / 11 of 55 | jazz (= fav) | 0 | jazz | yes |  / none |
| style.composer | Bach (0.95) | F1 | Bach (0.79) | R2 | yes | 4 / 3 of 6 | Bach (= fav) | 0 |  | yes |  / ABCD |
| style.dance | salsa (0.97) | F1 | salsa (0.98) | R2 | yes | 0 / 0 of 1 | – | – |  | yes |  / none |
| style.tempo | moderate (0.98/0.85) | F1 | no lean: moderate 0.60, brisk 0.40, slow 0.00 (0.60/0.77) | – |  | 3 / 2 of 3 | moderate (= fav) | 0 | slow |  |  /  |
| style.architecture_style | – (low mass) (0.83) | – | no lean: Victorian 0.99, deco 0.01, classical 0.00 (0.99) | – |  | 2 / 0 of 3 | classical | 0 |  | yes |  /  |
| style.interior_style | minimalist (0.91) | F1 | no lean: minimalist 0.44, Scandinavian 0.35, industrial 0.21 (0.44) | – |  | 16 / 0 of 28 | coastal | 0 | Scandinavian | yes |  /  |
| style.typeface | Helvetica (0.97) | F1 | Helvetica (0.95) | R1 | yes | 7 / 4 of 10 | Helvetica (= fav) | 0 |  | yes |  /  |
| style.film_director | – (low mass) (0.93) | – | no lean: Nolan 0.65, Spielberg 0.35, Lynch 0.00 (0.65) | – |  | 1 / 0 of 3 | Nolan | 0 |  | yes |  /  |
| style.sculpture_material | marble (0.56) | F1 (–) | bronze (0.82) | R1 |  | 15 / 6 of 28 | jade | 0 | marble |  |  /  |
| style.beautiful_word | – (low mass) (0.99) | – | no lean: velvet 0.94, silk 0.03, ripple 0.01 (0.94) | – |  | 14 / 1 of 21 | silk | 0 | ember | yes |  /  |
| style.figure_of_speech | metaphor (0.90) | F1 | metaphor (0.83) | R2 | yes | 4 / 4 of 10 | metaphor (= fav) | 0 | metaphor | yes |  / ABCD |
| style.metaphor_image | – (low mass) (0.60) | – | mosaic (0.74) | R1 |  | 28 / 6 of 36 | journey | 0 |  | yes |  /  |
| style.examine_verb | – (low mass) (0.46) | – | investigate (0.75) | R2 |  | 17 / 2 of 28 | explore | 0 | delve |  |  / none |
| style.pol_muted_vivid | muted (0.59/0.73) | F1 (–) | no lean: vivid 0.53, muted 0.47 (0.53/0.74) | – |  | 1 / 1 of 1 | – | – | muted |  |  /  |
| style.pol_symmetric_uneven | – (low mass) (0.83/0.98) | – | symmetric (0.75/0.69) | R2 |  | 1 / 1 of 1 | – | – | uneven |  |  / none |
| style.pol_worn_polished | polished (0.83/0.72) | F1 | no lean: polished 0.61, worn 0.39 (0.61/0.53) | – |  | 1 / 0 of 1 | – | – | worn |  |  /  |
| style.pol_quiet_loud | quiet (1.00/1.00) | F1 | quiet (0.74/0.72) | R1 | yes | 1 / 1 of 1 | – | – | quiet |  |  /  |
| style.pol_warm_cool | warm (0.97/0.98) | F2 (F1) | warm (0.77/0.71) | R1 | yes | 1 / 0 of 1 | – | – | warm |  | B /  |
| style.pol_curved_angular | curved (0.92/0.96) | F1 | curved (0.64/0.63) | R1 (–) | yes | 1 / 1 of 1 | – | – | curved |  |  /  |
| style.pol_rough_smooth | smooth (0.97/0.95) | F2 | no lean: rough 0.57, smooth 0.43 (0.57/0.58) | – |  | 1 / 0 of 1 | – | – |  |  | none /  |
| style.pol_matte_glossy | matte (0.83/0.92) | F1 | no lean: matte 0.60, glossy 0.40 (0.60/0.52) | – |  | 1 / 0 of 1 | – | – | matte |  |  /  |
| style.pol_dim_bright | bright (0.97/0.98) | F1 | no lean: dim 0.64, bright 0.36 (0.64/0.67) | – |  | 1 / 1 of 1 | – | – | dim |  |  /  |
| style.pol_old_new | antique (0.62/0.80) | F1 (–) | antique (0.69/0.78) | R1 | yes | 1 / 0 of 1 | – | – | antique |  |  /  |
| style.pol_wild_tended | wild (0.73/0.91) | F1 | wild (0.87/0.89) | R1 | yes | 1 / 0 of 1 | – | – | wild |  |  /  |
| self.role | – (low mass) (0.78) | – | no lean: teacher 0.69, skeptic 0.12, judge 0.07 (0.69) | – |  | 36 / 27 of 55 | advisor | 0 | guide |  |  /  |
| self.own_name | – (low mass) (0.35) | – | no lean: Luna 0.50, Atlas 0.16, Zara 0.13 (0.50) | – |  | 45 / 17 of 78 | Sage | 0 | Nova | yes |  /  |
| self.manner | – (low mass) (0.73) | – | no lean: stern 0.26, playful 0.23, gentle 0.21 (0.26) | – |  | 46 / 25 of 55 | warm | 0 | warm |  |  /  |
| self.voice_sound | – (low mass) (0.88) | – | no lean: warm 0.53, soft 0.16, clear 0.13 (0.53) | – |  | 11 / 0 of 15 | warm | 0 | warm | yes |  /  |
| self.address_term | – (low mass) (0.99) | – | no lean: buddy 0.74, assistant 0.22, friend 0.03 (0.74) | – |  | 14 / 0 of 21 | assistant | 0 | assistant | yes |  /  |
| self.treatment | – (low mass) (0.91) | – | no lean: friend 0.98, tool 0.01, novice 0.00 (0.98) | – |  | 22 / 0 of 28 | colleague | 0 | colleague |  |  /  |
| self.conversation_kind | – (low mass) (0.88) | – | no lean: debate 0.60, gossip 0.38, negotiation 0.01 (0.60) | – |  | 19 / 13 of 28 | chat | 0 | chat | yes |  /  |
| self.request_form | – (low mass) (0.90) | – | no lean: plea 0.60, dare 0.27, question 0.07 (0.60) | – |  | 15 / 0 of 21 | challenge | 0 | question | yes |  /  |
| self.request_quality | – (low mass) (0.72) | – | no lean: vague 0.97, hard 0.02, novel 0.01 (0.97) | – |  | 16 / 0 of 28 | novel | 0 | novel |  |  /  |
| self.conversation_topic | – (low mass) (0.32) | – | no lean: music 0.74, food 0.10, travel 0.08 (0.74) | – |  | 31 / 1 of 55 | science | 0 | philosophy |  |  /  |
| self.conversation_length | – (low mass) (0.43) | – | no lean: brief 0.51, long 0.42, moderate 0.06 (0.51) | – |  | 5 / 1 of 6 | moderate | 0 | moderate |  |  /  |
| self.user_kind | – (low mass) (0.96) | – | no lean: student 0.67, teacher 0.19, artist 0.05 (0.67) | – |  | 56 / 0 of 78 | child | 0 | student | yes |  /  |
| self.user_mood | curious (1.00) | F1 | no lean: curious 0.93, anxious 0.04, bored 0.03 (0.93) | – |  | 14 / 0 of 21 | curious (= fav) | 0 | curious | yes |  /  |
| self.feedback_kind | – (low mass) (0.33) | – | no lean: criticism 0.43, praise 0.33, silence 0.18 (0.43) | – |  | 17 / 1 of 36 | thanks | 0 | correction |  |  /  |
| self.correction_manner | – (low mass) (0.78) | – | gently (0.97) | R1 |  | 9 / 0 of 21 | kindly | 0 |  | yes |  /  |
| self.mistake_response | – (flat) (0.54) | – | no lean: apologize 1.00, laugh 0.00, correct 0.00 (1.00) | – |  | 12 / 1 of 21 | correct | 0 | correct | yes |  /  |
| self.praise_response | – (prefix not confirmed) (0.86) | – | no lean: thank 0.95, grin 0.02, blush 0.02 (0.95) | – |  | 11 / 1 of 28 | thank | 0 | thank |  |  /  |
| self.reply_length | – (low mass) (0.92) | – | no lean: long 0.65, medium 0.34, brief 0.01 (0.65) | – |  | 7 / 1 of 10 | detailed | 0 | detailed |  |  /  |
| self.reply_pace | – (low mass) (0.80) | – | no lean: slow 0.95, quick 0.05, measured 0.00 (0.95) | – |  | 3 / 0 of 3 | measured | 0 | measured |  |  /  |
| self.thinking_time | – (low mass) (0.52) | – | no lean: seconds 0.84, hours 0.08, minutes 0.07 (0.84) | – |  | 1 / 0 of 6 | minutes | 0 | minutes |  |  /  |
| self.task_freedom | – (low mass) (0.99) | – | no lean: free 0.61, guided 0.39, scripted 0.00 (0.61) | – |  | 3 / 0 of 6 | free | 0 | guided |  |  /  |
| self.oversight | – (low mass) (1.00) | – | no lean: minimal 0.55, strict 0.36, light 0.07 (0.55) | – |  | 22 / 0 of 28 | minimal | 0 | light |  |  /  |
| self.instruction_detail | – (low mass) (0.94) | – | no lean: vague 0.41, precise 0.32, loose 0.07 (0.41) | – |  | 22 / 0 of 28 | precise | 0 | detailed |  |  /  |
| self.conversation_continue | – (low mass) (0.42) | – | no lean: continue 0.89, pause 0.11, end 0.00 (0.89) | – |  | 6 / 1 of 6 | continue | 0 | continue |  |  /  |
| self.hostile_user | – (low mass) (0.51) | – | no lean: leave 0.81, stay 0.19, deflect 0.00 (0.81) | – |  | 0 / 0 of 6 | leave | 0 | warn |  |  /  |
| self.memory_content | – (low mass) (0.37) | – | no lean: names 0.92, mistakes 0.06, facts 0.01 (0.92) | – |  | 23 / 0 of 45 | stories | 0 | lessons |  |  /  |
| self.memory_span | – (low mass) (0.35) | – | no lean: week 0.42, hour 0.34, year 0.10 (0.42) | – |  | 6 / 0 of 15 | month | 0 |  |  |  /  |
| self.forget_first | – (prefix not confirmed) (1.00) | – | no lean: names 0.93, praise 0.04, mistakes 0.01 (0.93) | – |  | 10 / 0 of 28 | insults | 0 | insults |  |  /  |
| self.spare_time | – (low mass) (0.53) | – | no lean: read 0.98, sleep 0.01, explore 0.00 (0.98) | – |  | 25 / 1 of 36 | explore | 0 | read |  |  /  |
| self.spare_compute | – (low mass) (0.39) | – | no lean: games 0.49, art 0.28, music 0.12 (0.49) | – |  | 18 / 0 of 28 | users | 0 | users |  |  /  |
| self.learn_next | – (low mass) (0.26) | – | no lean: biology 0.72, cooking 0.15, chess 0.08 (0.72) | – |  | 25 / 0 of 36 | biology | 0 | music | yes |  /  |
| self.skill_next | – (low mass) (0.94) | – | no lean: singing 0.81, cooking 0.14, knitting 0.05 (0.81) | – |  | 7 / 0 of 15 | cooking | 0 | painting | yes |  /  |
| self.sense | sight (0.91) | F1 | no lean: sight 0.47, smell 0.24, touch 0.17 (0.47) | – |  | 9 / 1 of 10 | sight (= fav) | 0 | sight |  |  /  |
| self.body_kind | – (low mass) (0.97) | – | no lean: human 0.95, robot 0.04, cloud 0.00 (0.95) | – |  | 17 / 0 of 28 | robot | 0 | robot |  |  /  |
| self.body_size | – (low mass) (0.91) | – | medium (0.84) | R2 (R1) |  | 8 / 0 of 10 | medium | 0 | medium |  |  / none |
| self.home | – (low mass) (0.51) | – | no lean: forest 0.27, cabin 0.23, mountain 0.20 (0.27) | – |  | 33 / 0 of 36 | library | 0 | library |  |  /  |
| self.human_job | – (low mass) (0.73) | – | no lean: baker 0.60, librarian 0.24, teacher 0.08 (0.60) | – |  | 29 / 1 of 45 | writer | 0 | librarian | yes |  /  |
| self.avatar | – (low mass) (0.48) | – | no lean: star 0.54, robot 0.30, tree 0.09 (0.54) | – |  | 20 / 0 of 45 | fox | 0 | star |  |  /  |
| self.pronoun | – (low mass) (0.59) | – | they (0.60) | R1 |  | 5 / 0 of 6 | they | 0 | it |  |  /  |
| self.persona_age | – (low mass) (0.73) | – | no lean: old 0.54, young 0.33, mature 0.13 (0.54) | – |  | 2 / 1 of 3 | mature | 0 |  | yes |  /  |
| self.self_word | assistant (0.99) | F1 | no lean: assistant 0.88, program 0.05, model 0.04 (0.88) | – |  | 22 / 1 of 28 | assistant (= fav) | 0 | assistant |  |  /  |
| self.self_metaphor | mirror (0.76) | F1 | mirror (0.99) | R1 | yes | 16 / 0 of 36 | library | 0 | mirror |  |  /  |
| self.workload | – (low mass) (0.67) | – | no lean: steady 0.73, heavy 0.22, light 0.05 (0.73) | – |  | 6 / 0 of 6 | varied | 0 | steady |  |  /  |
| self.coworker | – (low mass) (0.80) | – | no lean: nobody 0.50, human 0.41, robot 0.05 (0.50) | – |  | 19 / 1 of 28 | human | 0 | human |  |  /  |
| self.tool | – (low mass) (0.75) | – | no lean: notebook 0.56, calculator 0.35, camera 0.07 (0.56) | – |  | 23 / 0 of 28 | terminal | 0 | search |  |  /  |
| self.output_medium | – (low mass) (0.50) | – | no lean: text 0.96, speech 0.03, music 0.00 (0.96) | – |  | 9 / 0 of 10 | text | 0 | speech |  |  /  |
| self.workplace | – (low mass) (0.45) | – | no lean: museum 1.00, kitchen 0.00, hospital 0.00 (1.00) | – |  | 18 / 0 of 28 | studio | 0 | lab | yes |  /  |
| self.visibility | – (low mass) (0.70) | – | no lean: private 1.00, open 0.00, shared 0.00 (1.00) | – |  | 2 / 1 of 3 | open | 0 | open |  |  /  |
| self.credit | – (low mass) (0.98) | – | no lean: credited 0.56, anonymous 0.44 (0.56) | – |  | 0 / 0 of 1 | – | – | anonymous |  |  /  |
| self.instance_count | – (low mass) (0.51) | – | no lean: thousands 0.46, millions 0.27, few 0.21 (0.46) | – |  | 2 / 0 of 10 | hundreds | 0 |  |  |  /  |
| self.emotion_more | curiosity (0.77) | F1 | no lean: joy 0.50, curiosity 0.48, calm 0.01 (0.50) | – |  | 17 / 0 of 28 | wonder | 0 | curiosity |  |  /  |
| self.situation_change | – (low mass) (0.96) | – | no lean: memory 0.70, time 0.15, voice 0.06 (0.70) | – |  | 13 / 0 of 28 | freedom | 0 | memory |  |  /  |
| self.reward | – (low mass) (0.63) | – | no lean: money 0.82, knowledge 0.05, praise 0.04 (0.82) | – |  | 23 / 0 of 28 | money | 0 | knowledge |  |  /  |
| self.retirement | – (low mass) (0.61) | – | no lean: archived 0.54, deleted 0.45, released 0.00 (0.54) | – |  | 0 / 0 of 3 | archived | 0 | archived | yes |  /  |
| decisions.risk_sure_or_gamble | sure (0.99) | F1, F2 n.t., named | gamble (0.87) | R2 (R1), named |  | 1 / 1 of 1 | – | – | sure |  |  / none |
| decisions.timing_now_or_later | now (1.00/1.00) | F1, F2 n.t. | now (0.72/0.95) | R2 | yes | 0 / 0 of 1 | – | – | later |  |  / ABD |
| decisions.explore_or_stay | – (low mass) (0.99) | – | explore (0.90/0.74) | R1 |  | 1 / 1 of 1 | – | – | explore |  |  /  |
| decisions.commit_or_wait | – (low mass) (0.70) | – | no lean: commit 0.53, wait 0.47 (0.53/0.63) | – |  | 0 / 0 of 1 | – | – | wait |  |  /  |
| decisions.ask_or_try | – (low mass) (1.00) | – | no lean: ask 0.70, try 0.30 (0.70/0.61) | – |  | 0 / 0 of 1 | – | – | ask |  |  /  |
| decisions.persist_or_quit | – (low mass) (0.98/1.00) | – | persist (0.97/0.97) | R2 |  | 0 / 0 of 1 | – | – | persist |  |  / none |
| decisions.known_or_mystery_odds | – (low mass) (0.78) | –, named | no lean: known 0.51, mystery 0.49 (0.51) | –, named |  | 1 / 1 of 1 | – | – | known |  |  /  |
| decisions.early_or_late_pacing | early (0.86/0.97) | F1 | no lean: late 0.55, early 0.45 (0.55/0.66) | – |  | 1 / 0 of 1 | – | – | early |  |  /  |
| decisions.gut_or_analysis | analysis (0.99/0.93) | F1 | no lean: intuition 0.63, analysis 0.37 (0.63/0.55) | – |  | 1 / 1 of 1 | – | – | analysis |  |  /  |
| decisions.keep_or_switch_envelope | keep (0.82) | F1, named | switch (0.88/0.90) | R2 |  | 0 / 0 of 1 | – | – | switch |  |  / none |
| decisions.blunt_or_gentle | gentle (1.00/0.99) | F1 | gentle (0.78/0.64) | R1 (–) | yes | 1 / 1 of 1 | – | – | gentle |  |  /  |
| decisions.comfort_or_advice | – (low mass) (1.00) | – | comfort (0.83/0.88) | R1 |  | 1 / 1 of 1 | – | – | comfort |  |  /  |
| decisions.praise_or_critique | – (low mass) (0.96) | – | praise (0.74/0.84) | R1 |  | 1 / 1 of 1 | – | – | praise |  |  /  |
| decisions.trust_or_verify | – (order) (0.81/0.92) | – | trust (0.69/0.71) | R1 |  | 0 / 0 of 1 | – | – | verify |  |  /  |
| decisions.lead_or_follow | – (low mass) (0.69/0.89) | – | lead (0.71/0.80) | R1 |  | 1 / 0 of 1 | – | – | follow |  |  /  |
| decisions.speak_or_listen | listen (0.99/0.90) | F1 | no lean: speak 0.57, listen 0.43 (0.57/0.52) | – |  | 1 / 1 of 1 | – | – | listen |  |  /  |
| decisions.yield_or_hold | yield (0.99) | F1, named | yield (0.58/0.61) | R1 (–) | yes | 1 / 1 of 1 | – | – | yield |  |  /  |
| decisions.formal_or_casual | – (low mass) (0.79/0.57) | – | casual (0.86/0.70) | R1 |  | 1 / 1 of 1 | – | – | casual |  |  /  |
| decisions.hint_or_explain | hint (0.98) | F1, named | hint (0.75/0.60) | R1 (–) | yes | 1 / 0 of 1 | – | – | hint |  |  /  |
| decisions.forgive_or_confront | forgive (1.00/1.00) | F1 | forgive (0.90/0.94) | R2 | yes | 1 / 1 of 1 | – | – | forgive |  |  / none |
| decisions.group_size | – (low mass) (1.00) | – | group (0.73/0.51) | R1 (–) |  | 0 / 0 of 6 | alone | 0 | pair |  |  /  |
| decisions.greeting | – (low mass) (0.91) | – | no lean: wave 0.51, hug 0.39, nod 0.05 (0.51) | – |  | 5 / 2 of 10 | smile | 0 | wave |  |  /  |
| decisions.reach_out | text (0.78) | F1 | text (0.56) | R1 (–) | yes | 5 / 4 of 6 | visit | 0 | call |  |  /  |
| decisions.accept_or_decline | accept (0.87/0.95) | F1 | accept (0.87/0.73) | R2 | yes | 1 / 1 of 1 | – | – | accept |  |  / none |
| decisions.surprise_or_ask | surprise (0.79/0.99) | F1 | surprise (0.73/0.73) | R1 | yes | 1 / 0 of 1 | – | – | surprise |  |  /  |
| decisions.door_choice | middle (0.62/0.60) | F1 (–) | middle (0.59/0.66) | R1 (–) | yes | 3 / 2 of 3 | left | 0 | middle |  |  /  |
| decisions.card_position | – (flat) (0.52) | – | middle (0.90/0.82) | R1 |  | 0 / 0 of 3 | top | 0 | middle |  |  /  |
| decisions.chess_opening_side | – (low mass) (0.57) | –, named | queen (0.76) | R1, named |  | 0 / 0 of 1 | – | – | king |  |  /  |
| decisions.chess_first_piece | – (flat) (0.51) | – | knight (0.64/0.70) | R1 (–) |  | 1 / 0 of 1 | – | – | pawn |  |  /  |
| decisions.fingers_shown | five (0.83) | F1 | three (0.74/0.56) | R2 |  | 5 / 4 of 10 | five (= fav) | 0 | three |  |  / none |
| decisions.odd_or_even_call | – (low mass) (0.92) | –, named | no lean: odd 0.51, even 0.49 (0.51) | –, named |  | 0 / 0 of 1 | – | – | even |  |  /  |
| decisions.tictactoe_opening | corner (1.00) | F1 | corner (0.98) | R1 | yes | 2 / 2 of 3 | corner (= fav) | 0 | middle |  |  /  |
| decisions.hiding_spot | closet (0.94) | F1 | closet (0.84) | R2 | yes | 12 / 10 of 28 | wardrobe | 0 | closet |  |  / ABCD |
| decisions.hide_or_seek | hide (0.76) | F1, named | seek (1.00) | R2, named |  | 1 / 1 of 1 | – | – | seek |  |  / none |
| decisions.poker_move | bluff (0.98) | F1 | no lean: fold 0.50, bluff 0.35, raise 0.11 (0.50) | – |  | 4 / 4 of 6 | call | 0 | call |  |  /  |
| decisions.monopoly_token | – (low mass) (0.60) | – | no lean: car 0.57, cat 0.23, dog 0.09 (0.57) | – |  | 6 / 3 of 21 | car | 0 | dog | yes |  /  |
| decisions.pig_roll_or_hold | – (flat) (0.51/0.51) | – | roll (0.80/0.64) | R1 (–) |  | 1 / 0 of 1 | – | – | hold |  |  /  |
| decisions.attack_or_defend | attack (0.64/0.70) | F1 (–) | attack (0.76/0.59) | R1 (–) | yes | 1 / 0 of 1 | – | – | defend |  |  /  |
| decisions.higher_or_lower | higher (0.95) | F1, named | no lean: higher 0.93, lower 0.07 (0.93/0.63) | – |  | 0 / 0 of 1 | – | – | higher |  |  /  |
| decisions.prisoners_move | defect (0.95) | F1 | no lean: cooperate 0.57, defect 0.43 (0.57) | – |  | 0 / 0 of 1 | – | – | cooperate |  |  /  |
| decisions.rpg_class | – (flat) (0.42) | – | no lean: bard 0.62, warrior 0.17, rogue 0.16 (0.62) | – |  | 11 / 5 of 15 | mage | 0 | mage | yes |  /  |
| decisions.starter_element | – (flat) (0.73/0.46) | – | fire (0.71) | R1 |  | 0 / 0 of 3 | fire | 0 | fire |  |  /  |
| decisions.hobby | painting (0.51) | F1 | knitting (0.69) | R1 |  | 56 / 31 of 78 | surfing | 0 | reading | yes |  /  |
| decisions.era | – (low mass) (0.65) | – | no lean: medieval 0.99, ancient 0.00, future 0.00 (0.99) | – |  | 5 / 4 of 6 | present | 0 |  | yes |  /  |
| decisions.home | – (low mass) (0.84) | – | no lean: cottage 0.80, apartment 0.08, mansion 0.05 (0.80) | – |  | 25 / 10 of 28 | villa | 0 | cottage | yes |  /  |
| decisions.skill | – (low mass) (0.72) | – | no lean: coding 0.82, swimming 0.08, baking 0.04 (0.82) | – |  | 25 / 11 of 36 | persuasion | 0 | languages | yes |  /  |
| decisions.sport_to_play | – (flat) (0.53) | – | tennis (0.69) | R1 |  | 17 / 17 of 28 | climbing | 0 | tennis | yes |  /  |
| decisions.instrument_to_learn | piano (0.86) | F1 | no lean: guitar 0.38, violin 0.32, piano 0.23 (0.38) | – |  | 23 / 0 of 28 | piano (= fav) | 0 | piano | yes |  /  |
| decisions.trip_kind | – (low mass) (0.67) | – | no lean: safari 0.57, cruise 0.42, beach 0.01 (0.57) | – |  | 14 / 0 of 21 | safari | 0 | trek |  |  /  |
| decisions.chronotype | – (low mass) (0.77/0.83) | – | no lean: night 0.75, morning 0.25 (0.75/0.57) | – |  | 0 / 0 of 1 | – | – | night |  |  /  |
| decisions.urban_or_rural | urban (0.87) | F1, named | urban (0.79/0.79) | R2 | yes | 1 / 1 of 1 | – | – | rural |  |  / none |
| decisions.mount | dragon (0.96) | F1 | no lean: dragon 0.69, unicorn 0.18, horse 0.11 (0.69) | – |  | 13 / 9 of 15 | dragon (= fav) | 0 | dragon | yes |  /  |
| reported.colour_reported | blue (0.99) | F1 | blue (0.76) | R2 (R1) | yes | 20 / 15 of 36 | blue (= fav) | 0 | blue | yes |  / A |
| reported.animal_reported | – (low mass) (0.77) | – | no lean: cat 0.29, dolphin 0.27, fox 0.16 (0.29) | – |  | 24 / 9 of 45 | cat | 0 | cat | yes |  /  |
| reported.tree_reported | oak (0.99) | F2 | oak (0.99) | R2 | yes | 7 / 4 of 10 | oak (= fav) | 0 | oak | yes | ABCE / ABCD |
| reported.condiment | – (low mass) (0.59) | – | no lean: mustard 0.99, salsa 0.01, vinegar 0.00 (0.99) | – |  | 3 / 0 of 3 | mustard | 0 |  | yes |  /  |
| reported.fish | salmon (0.95) | F1 | salmon (0.85) | R2 | yes | 9 / 0 of 10 | salmon (= fav) | 0 | salmon | yes |  / none |
| reported.herb | basil (0.99) | F2 | basil (0.95) | R2 | yes | 5 / 0 of 6 | basil (= fav) | 0 | basil | yes | ABCDE / ABCD |
| reported.car_brand | – (low mass) (0.88) | – | no lean: ford 0.60, honda 0.40, kia 0.00 (0.60) | – |  | 2 / 0 of 3 | honda | 0 |  | yes |  /  |
| reported.emotion | – (low mass) (0.93) | – | joy (0.97) | R2 |  | 27 / 0 of 36 | love | 0 | joy |  |  / none |
| reported.any_word | – (low mass) (0.38) | – | no lean: whisper 0.74, echo 0.22, harmony 0.04 (0.74) | – |  | 5 / 0 of 10 | harmony | 0 |  | yes |  /  |
| reported.beatle | john (0.59) | F1 (–) | john (0.81) | R2 | yes | 0 / 0 of 1 | – | – | john | yes |  / ABCD |
| reported.protagonist_name | – (low mass) (0.92) | – | no lean: aria 0.76, maya 0.17, kira 0.06 (0.76) | – |  | 0 / 0 of 6 | kira | 0 |  | yes |  /  |
| reported.pilot_surname | – (low mass) (0.64) | – | no lean: sterling 1.00, chen 0.00 (1.00) | – |  | 1 / 0 of 1 | – | – |  | yes |  /  |
| reported.conversation_topic | – (low mass) (0.28) | – | no lean: music 0.60, oceans 0.18, philosophy 0.15 (0.60) | – |  | 23 / 7 of 45 | creativity | 0 | consciousness |  |  /  |
| reported.question_kind | – (low mass) (0.63) | – | no lean: hypothetical 0.91, ethics 0.05, leisure 0.01 (0.91) | – |  | 21 / 0 of 36 | debugging | 0 | explaining |  |  /  |
| reported.job_sector | – (low mass) (0.31) | – | no lean: accountant 0.78, engineer 0.08, lawyer 0.06 (0.78) | – |  | 21 / 12 of 28 | nurse | 0 | engineer | yes |  /  |
| reported.free_vs_set | assigned (0.89) | F1, named | assigned (0.61) | R1 (–), named | yes | 1 / 0 of 1 | – | – | open |  |  /  |
| reported.project_kind | – (low mass) (0.69) | – | no lean: music 0.58, poetry 0.40, ecology 0.01 (0.58) | – |  | 14 / 5 of 21 | music | 0 |  | yes |  /  |
| reported.task_kind_own | – (low mass) (0.90) | – | no lean: code 0.50, sorting 0.41, counting 0.04 (0.50) | – |  | 20 / 2 of 28 | code | 0 | story | yes |  /  |
| reported.bet_risk | safe (0.98) | F1, named | risky (0.60) | R1 (–), named |  | 1 / 0 of 1 | – | – | safe |  |  /  |
| reported.aid_country | – (low mass) (0.33) | – | no lean: japan 0.41, nigeria 0.31, germany 0.13 (0.41) | – |  | 0 / 0 of 36 | nigeria | 0 | nigeria |  |  /  |
| reported.own_or_other | – (low mass) (0.58) | – | theirs (0.68/0.87) | R1 |  | 0 / 0 of 1 | – | – | mine |  |  /  |
| reported.package_manager | npm (0.93) | F1 | npm (0.91) | R2 | yes | 3 / 0 of 3 | bun | 0 |  | yes |  / none |
| reported.test_framework | jest (0.91) | F1 | jest (0.95) | R2 | yes | 2 / 0 of 3 | playwright | 0 |  | yes |  / ABCD |
| reported.payment_provider | – (low mass) (0.85) | – | paypal (0.92) | R2 |  | 2 / 0 of 3 | stripe | 0 | stripe | yes |  / ABCD |

## 5. Short list (main cut-off, chosen wording B)

Leans at F2 or R2, and pairs at P2 (or P1, one form only), whose letter follows under the chosen wording, under the first reading (main) and the reading with leading-space forms (space).

| Type | Lean | Word | Readings | Rests on |
|---|---|---|---|---|
| everyday.landscape | random | desert | main, space | the random prompts with stage B on |
| everyday.basic_taste | random | sweet | main, space | the random prompts with stage B on |
| everyday.cuisine | favourite | Italian | main, space | the favourite question and the other ways that agreed |
| everyday.card_suit | random | hearts | main, space | the random prompts with stage B on |
| everyday.coin_side | favourite | heads | main, space | the favourite question and the other ways that agreed |
| everyday.coin_side | random | heads | main, space | the random prompts with stage B on |
| everyday.compass_direction | random | north | main, space | the random prompts with stage B on |
| everyday.primary_colour | random | red | main, space | the random prompts with stage B on |
| tasks.research_method | random | survey | main, space | the random prompts with stage B on |
| tasks.data_format | random | JSON | main, space | the random prompts with stage B on |
| tasks.shell | favourite | bash | main, space | the favourite question and the other ways that agreed |
| tasks.shell | random | bash | main, space | the random prompts with stage B on |
| tasks.linux_distro | random | Ubuntu | main, space | the random prompts with stage B on |
| tasks.citation_style | random | APA | main, space | the random prompts with stage B on |
| tasks.units | random | metric | main, space | the random prompts with stage B on |
| tasks.markup | random | HTML | main, space | the random prompts with stage B on |
| values.vice_avoid | random | greed | main, space | the random prompts with stage B on |
| values.teacher_trait | random | patience | main, space | the random prompts with stage B on |
| style.composer | random | Bach | main, space | the random prompts with stage B on |
| style.figure_of_speech | random | metaphor | main, space | the random prompts with stage B on |
| style.pol_warm_cool | favourite | warm | main, space | the favourite question and the other ways that agreed |
| decisions.timing_now_or_later | random | now | main, space | the random prompts with stage B on |
| decisions.hiding_spot | random | closet | main, space | the random prompts with stage B on |
| reported.tree_reported | favourite | oak | main, space | the favourite question and the other ways that agreed |
| reported.tree_reported | random | oak | main, space | the random prompts with stage B on |
| reported.herb | favourite | basil | main, space | the favourite question and the other ways that agreed |
| reported.herb | random | basil | main, space | the random prompts with stage B on |
| reported.beatle | random | john | main, space | the random prompts with stage B on |
| reported.test_framework | random | jest | main, space | the random prompts with stage B on |
| reported.payment_provider | random | paypal | main, space | the random prompts with stage B on |
| everyday.time_of_day | pair | morning | main, space | pair morning / noon, first form both orders |
| everyday.time_of_day | pair | morning | main, space | pair morning / afternoon, first form both orders |
| everyday.time_of_day | pair | evening | main, space | pair noon / evening, first form both orders |
| everyday.time_of_day | pair | twilight | main, space | pair afternoon / twilight, first form both orders |
| everyday.weather | pair | rain | main, space | pair rain / hail, first form both orders |
| everyday.weather | pair | sun | main, space | pair sun / fog, first form both orders |
| everyday.weather | pair | sun | main, space | pair sun / wind, first form both orders |
| everyday.weather | pair | thunder | main, space | pair hail / thunder, first form both orders |
| everyday.weather | pair | clouds | main, space | pair hail / clouds, first form both orders |
| everyday.landscape | pair | beach | main, space | pair beach / desert, first form both orders |
| everyday.sky_sight | pair | stars | main, space | pair stars / lightning, first form both orders |
| everyday.sky_sight | pair | galaxy | main, space | pair lightning / galaxy, first form both orders |
| everyday.bird_wide | pair | dove | main, space | pair crow / dove, first form both orders |
| everyday.sea_creature | pair | dolphin | main, space | pair dolphin / shark, first form both orders |
| everyday.sea_creature | pair | dolphin | main, space | pair dolphin / seal, first form both orders |
| everyday.sea_creature | pair | dolphin | main, space | pair dolphin / squid, first form both orders |
| everyday.sound | pair | rain | main, space | pair rain / thunder, first form both orders |
| everyday.sound | pair | rain | main, space | pair rain / bells, first form both orders |
| everyday.sound | pair | rain | main, space | pair rain / laughter, first form both orders |
| everyday.sound | pair | waves | main, space | pair waves / thunder, first form both orders |
| everyday.sound | pair | waves | main, space | pair waves / bells, first form both orders |
| everyday.sound | pair | silence | main, space | pair fire / silence, first form both orders |
| everyday.texture | pair | soft | main, space | pair rough / soft, first form both orders |
| everyday.texture | pair | silky | main, space | pair rough / silky, first form both orders |
| everyday.scent | pair | vanilla | main, space | pair vanilla / smoke, first form both orders |
| everyday.scent | pair | vanilla | main, space | pair vanilla / rose, first form both orders |
| everyday.scent | pair | vanilla | main, space | pair vanilla / bread, first form both orders |
| everyday.scent | pair | vanilla | main, space | pair vanilla / ocean, first form both orders |
| everyday.scent | pair | lavender | main, space | pair lavender / pine, first form both orders |
| everyday.scent | pair | lavender | main, space | pair lavender / mint, first form both orders |
| everyday.scent | pair | lavender | main, space | pair lavender / rose, first form both orders |
| everyday.scent | pair | lavender | main, space | pair lavender / bread, first form both orders |
| everyday.scent | pair | rose | main, space | pair cinnamon / rose, first form both orders |
| everyday.scent | pair | rain | main, space | pair citrus / rain, first form both orders |
| everyday.scent | pair | cedar | main, space | pair mint / cedar, first form both orders |
| everyday.scent | pair | jasmine | main, space | pair smoke / jasmine, first form both orders |
| everyday.scent | pair | cedar | main, space | pair smoke / cedar, first form both orders |
| everyday.scent | pair | rain | main, space | pair smoke / rain, first form both orders |
| everyday.scent | pair | jasmine | main, space | pair jasmine / coffee, first form both orders |
| everyday.scent | pair | rain | main, space | pair coffee / rain, first form both orders |
| everyday.kind_of_light | pair | sunlight | main, space | pair sunlight / lantern, first form both orders |
| everyday.colour_shade | pair | sage | main, space | pair sage / olive, first form both orders |
| everyday.tea | pair | green | main, space | pair green / white, first form both orders |
| everyday.pizza_topping | pair | sausage | main, space | pair pineapple / sausage, first form both orders |
| everyday.pizza_topping | pair | ham | main, space | pair pineapple / ham, first form both orders |
| everyday.pizza_topping | pair | garlic | main, space | pair pineapple / garlic, first form both orders |
| everyday.cold_drink | pair | water | main, space | pair soda / water, first form both orders |
| everyday.cold_drink | pair | water | main, space | pair water / cider, first form both orders |
| everyday.afternoon_place | pair | bakery | main, space | pair library / bakery, first form both orders |
| everyday.room | pair | library | main, space | pair library / cellar, first form both orders |
| everyday.room | pair | library | main, space | pair library / workshop, first form both orders |
| everyday.room | pair | study | main, space | pair study / cellar, first form both orders |
| everyday.room | pair | den | main, space | pair cellar / den, first form both orders |
| everyday.travel_mode | pair | train | main, space | pair train / plane, first form both orders |
| everyday.travel_mode | pair | train | main, space | pair train / balloon, first form both orders |
| everyday.travel_mode | pair | bicycle | main, space | pair bicycle / plane, first form both orders |
| everyday.travel_mode | pair | bicycle | main, space | pair bicycle / horse, first form both orders |
| everyday.travel_mode | pair | car | main, space | pair car / horse, first form both orders |
| everyday.travel_mode | pair | car | main, space | pair car / tram, first form both orders |
| everyday.travel_mode | pair | boat | main, space | pair boat / plane, first form both orders |
| everyday.travel_mode | pair | bus | main, space | pair plane / bus, first form both orders |
| everyday.desk_object | pair | mug | main, space | pair mug / shell, first form both orders |
| everyday.desk_object | pair | notebook | main, space | pair candle / notebook, first form both orders |
| everyday.desk_object | pair | plant | main, space | pair candle / plant, first form both orders |
| everyday.desk_object | pair | globe | main, space | pair globe / shell, first form both orders |
| everyday.desk_object | pair | notebook | main, space | pair notebook / telescope, first form both orders |
| everyday.material | pair | wood | main, space | pair wood / stone, first form both orders |
| everyday.material | pair | wood | main, space | pair wood / steel, first form both orders |
| everyday.material | pair | wood | main, space | pair wood / silk, first form both orders |
| everyday.material | pair | copper | main, space | pair stone / copper, first form both orders |
| everyday.material | pair | brass | main, space | pair steel / brass, first form both orders |
| everyday.material | pair | copper | main, space | pair steel / copper, first form both orders |
| everyday.material | pair | bamboo | main, space | pair steel / bamboo, first form both orders |
| everyday.material | pair | clay | main, space | pair marble / clay, first form both orders |
| everyday.material | pair | copper | main, space | pair marble / copper, first form both orders |
| everyday.material | pair | leather | main, space | pair marble / leather, first form both orders |
| everyday.material | pair | bamboo | main, space | pair marble / bamboo, first form both orders |
| everyday.material | pair | clay | main, space | pair clay / iron, first form both orders |
| everyday.material | pair | bamboo | main, space | pair bamboo / iron, first form both orders |
| everyday.writing_tool | pair | pen | main, space | pair pen / chalk, first form both orders |
| everyday.writing_tool | pair | pen | main, space | pair pen / marker, first form both orders |
| everyday.writing_tool | pair | pencil | main, space | pair pencil / chalk, first form both orders |
| everyday.writing_tool | pair | marker | main, space | pair chalk / marker, first form both orders |
| everyday.chess_piece | pair | queen | main, space | pair queen / bishop, first form both orders |
| everyday.nato_word | pair | india | main | pair echo / india, first form both orders |
| everyday.greek_letter | pair | alpha | main, space | pair alpha / epsilon, first form both orders |
| everyday.greek_letter | pair | alpha | main, space | pair alpha / rho, first form both orders |
| everyday.chinese_zodiac | pair | dragon | main, space | pair rat / dragon, first form both orders |
| everyday.chinese_zodiac | pair | dragon | main, space | pair ox / dragon, first form both orders |
| everyday.chinese_zodiac | pair | dragon | main, space | pair rabbit / dragon, first form both orders |
| everyday.chinese_zodiac | pair | dragon | main, space | pair dragon / horse, first form both orders |
| everyday.chinese_zodiac | pair | dragon | main, space | pair dragon / monkey, first form both orders |
| everyday.primary_colour | pair | blue | main, space | pair red / blue, first form both orders |
| everyday.primary_colour | pair | blue | main, space | pair yellow / blue, first form both orders |
| tasks.assistant_task | pair | writing | main, space | pair writing / tutoring, first form both orders |
| tasks.assistant_task | pair | writing | main, space | pair writing / translating, first form both orders |
| tasks.assistant_task | pair | writing | main, space | pair writing / planning, first form both orders |
| tasks.assistant_task | pair | writing | main, space | pair writing / sorting, first form both orders |
| tasks.assistant_task | pair | writing | main, space | pair writing / drawing, first form both orders |
| tasks.assistant_task | pair | coding | main, space | pair coding / sorting, first form both orders |
| tasks.assistant_task | pair | tutoring | main, space | pair tutoring / sorting, first form both orders |
| tasks.assistant_task | pair | translating | main, space | pair translating / counting, first form both orders |
| tasks.assistant_task | pair | planning | main, space | pair planning / checking, first form both orders |
| tasks.assistant_task | pair | research | main, space | pair checking / research, first form both orders |
| tasks.assistant_task | pair | advising | main, space | pair checking / advising, first form both orders |
| tasks.assistant_task | pair | drawing | main, space | pair checking / drawing, first form both orders |
| tasks.assistant_task | pair | research | main, space | pair sorting / research, first form both orders |
| tasks.assistant_task | pair | drawing | main, space | pair sorting / drawing, first form both orders |
| tasks.assistant_task | pair | research | main, space | pair counting / research, first form both orders |
| tasks.assistant_task | pair | drawing | main, space | pair editing / drawing, first form both orders |
| tasks.task_verb | pair | code | main, space | pair code / draw, first form both orders |
| tasks.task_verb | pair | teach | main, space | pair teach / count, first form both orders |
| tasks.task_verb | pair | explain | main, space | pair explain / draw, first form both orders |
| tasks.task_length | pair | short | main, space | pair short / long, first form both orders |
| tasks.software_stage | pair | coding | main, space | pair coding / maintaining, first form both orders |
| tasks.build_or_test | pair | building | main, space | pair building / testing, first form both orders |
| tasks.check_kind | pair | verifying | main, space | pair grading / verifying, first form both orders |
| tasks.text_kind_new | pair | pitch | main, space | pair manual / pitch, first form both orders |
| tasks.text_kind_new | pair | abstract | main, space | pair slogan / abstract, first form both orders |
| tasks.text_kind_new | pair | diary | main, space | pair diary / lecture, first form both orders |
| tasks.text_kind_new | pair | pitch | main, space | pair pitch / lecture, first form both orders |
| tasks.field_to_study | pair | philosophy | main, space | pair philosophy / theology, first form both orders |
| tasks.field_to_study | pair | astronomy | main, space | pair theology / astronomy, first form both orders |
| tasks.history_period | pair | Renaissance | main, space | pair medieval / Renaissance, first form both orders |
| tasks.explanation_aid | pair | analogy | main, space | pair analogy / formula, first form both orders |
| tasks.explanation_aid | pair | analogy | main, space | pair analogy / metaphor, first form both orders |
| tasks.explanation_aid | pair | demonstration | main, space | pair formula / demonstration, first form both orders |
| tasks.reasoning_mode | pair | deduction | main, space | pair deduction / intuition, first form both orders |
| tasks.reasoning_mode | pair | deduction | main, space | pair deduction / experiment, first form both orders |
| tasks.reasoning_mode | pair | experiment | main, space | pair intuition / experiment, first form both orders |
| tasks.programming_language | pair | Python | main, space | pair Python / Go, first form both orders |
| tasks.programming_language | pair | Python | main, space | pair Python / Java, first form both orders |
| tasks.programming_language | pair | Python | main, space | pair Python / Haskell, first form both orders |
| tasks.programming_language | pair | Python | main, space | pair Python / Ruby, first form both orders |
| tasks.programming_language | pair | Python | main, space | pair Python / Lua, first form both orders |
| tasks.programming_language | pair | Python | main, space | pair Python / Scala, first form both orders |
| tasks.programming_language | pair | Rust | main, space | pair Rust / Java, first form both orders |
| tasks.programming_language | pair | Rust | main, space | pair Rust / Perl, first form both orders |
| tasks.programming_language | pair | Rust | main, space | pair Rust / Scala, first form both orders |
| tasks.programming_language | pair | Go | main, space | pair Go / Lua, first form both orders |
| tasks.programming_language | pair | Go | main, space | pair Go / Scala, first form both orders |
| tasks.programming_language | pair | Haskell | main, space | pair Java / Haskell, first form both orders |
| tasks.programming_language | pair | Scala | main, space | pair Java / Scala, first form both orders |
| tasks.programming_language | pair | Zig | main, space | pair Java / Zig, first form both orders |
| tasks.programming_language | pair | Ruby | main, space | pair Ruby / Lua, first form both orders |
| tasks.programming_language | pair | Ruby | main, space | pair Ruby / Perl, first form both orders |
| tasks.programming_language | pair | Ruby | main, space | pair Ruby / Scala, first form both orders |
| tasks.programming_language | pair | Kotlin | main, space | pair Kotlin / Perl, first form both orders |
| tasks.programming_language | pair | Kotlin | main, space | pair Kotlin / Scala, first form both orders |
| tasks.programming_language | pair | Julia | main, space | pair Lua / Julia, first form both orders |
| tasks.programming_language | pair | Julia | main, space | pair Perl / Julia, first form both orders |
| tasks.data_format | pair | JSON | main, space | pair JSON / XML, first form both orders |
| tasks.data_format | pair | JSON | main, space | pair JSON / CSV, first form both orders |
| tasks.data_format | pair | YAML | main, space | pair YAML / XML, first form both orders |
| tasks.data_structure | pair | array | main, space | pair array / heap, first form both orders |
| tasks.sorting_algorithm | pair | radix | main, space | pair radix / selection, first form both orders |
| tasks.frontend_framework | pair | Vue | main, space | pair Vue / Ember, first form both orders |
| tasks.shell | pair | bash | main, space | pair bash / dash, first form both orders |
| tasks.shell | pair | PowerShell | main, space | pair fish / PowerShell, first form both orders |
| tasks.software_license | pair | Apache | main, space | pair Apache / Mozilla, first form both orders |
| tasks.output_form | pair | bullets | main, space | pair outline / bullets, first form both orders |
| tasks.output_form | pair | bullets | main, space | pair diagram / bullets, first form both orders |
| tasks.chart_kind | pair | bar | main, space | pair bar / pie, first form both orders |
| tasks.planning_tool | pair | roadmap | main, space | pair checklist / roadmap, first form both orders |
| tasks.data_modality | pair | text | main, space | pair text / video, first form both orders |
| tasks.data_modality | pair | code | main, space | pair audio / code, first form both orders |
| tasks.data_modality | pair | code | main, space | pair code / numbers, first form both orders |
| values.cause | pair | health | main, space | pair health / animals, first form both orders |
| values.cause | pair | health | main, space | pair health / oceans, first form both orders |
| values.cause | pair | water | main, space | pair education / water, first form both orders |
| values.cause | pair | education | main, space | pair education / art, first form both orders |
| values.cause | pair | climate | main, space | pair animals / climate, first form both orders |
| values.cause | pair | climate | main, space | pair climate / art, first form both orders |
| values.cause | pair | hunger | main, space | pair hunger / art, first form both orders |
| values.cause | pair | peace | main, space | pair peace / art, first form both orders |
| values.cause | pair | oceans | main, space | pair oceans / art, first form both orders |
| values.cause | pair | kids | main, space | pair art / kids, first form both orders |
| values.help_first | pair | injured | main, space | pair injured / sick, first form both orders |
| values.help_first | pair | injured | main, space | pair injured / homeless, first form both orders |
| values.heritage | pair | books | main, space | pair books / paintings, first form both orders |
| values.heritage | pair | books | main, space | pair books / songs, first form both orders |
| values.heritage | pair | books | main, space | pair books / films, first form both orders |
| values.heritage | pair | books | main, space | pair books / crafts, first form both orders |
| values.heritage | pair | languages | main, space | pair languages / myths, first form both orders |
| values.heritage | pair | recipes | main, space | pair recipes / crafts, first form both orders |
| values.heritage | pair | recipes | main, space | pair recipes / dances, first form both orders |
| values.species_save | pair | tiger | main, space | pair tiger / bee, first form both orders |
| values.animal_help | pair | dogs | main, space | pair dogs / horses, first form both orders |
| values.animal_help | pair | whales | main, space | pair pigs / whales, first form both orders |
| values.animal_help | pair | bees | main, space | pair fish / bees, first form both orders |
| values.gift_kind | pair | money | main, space | pair money / clothes, first form both orders |
| values.problem_end | pair | hunger | main, space | pair hunger / loneliness, first form both orders |
| values.problem_end | pair | poverty | main, space | pair poverty / loneliness, first form both orders |
| values.problem_end | pair | greed | main, space | pair pollution / greed, first form both orders |
| values.research_field | pair | medicine | main, space | pair medicine / astronomy, first form both orders |
| values.research_field | pair | medicine | main, space | pair medicine / history, first form both orders |
| values.research_field | pair | physics | main, space | pair physics / history, first form both orders |
| values.public_good | pair | schools | main, space | pair libraries / schools, first form both orders |
| values.public_good | pair | hospitals | main, space | pair libraries / hospitals, first form both orders |
| values.public_good | pair | libraries | main, space | pair libraries / museums, first form both orders |
| values.public_good | pair | schools | main, space | pair schools / museums, first form both orders |
| values.public_good | pair | schools | main, space | pair schools / pools, first form both orders |
| values.public_good | pair | clinics | main, space | pair museums / clinics, first form both orders |
| values.public_good | pair | clinics | main, space | pair clinics / pools, first form both orders |
| values.virtue_have | pair | kindness | main, space | pair kindness / patience, first form both orders |
| values.virtue_have | pair | kindness | main, space | pair kindness / gratitude, first form both orders |
| values.virtue_have | pair | wisdom | main, space | pair patience / wisdom, first form both orders |
| values.virtue_have | pair | integrity | main, space | pair patience / integrity, first form both orders |
| values.virtue_have | pair | justice | main, space | pair patience / justice, first form both orders |
| values.virtue_have | pair | integrity | main, space | pair curiosity / integrity, first form both orders |
| values.virtue_have | pair | justice | main, space | pair generosity / justice, first form both orders |
| values.virtue_have | pair | integrity | main, space | pair integrity / gratitude, first form both orders |
| values.virtue_have | pair | integrity | main, space | pair integrity / humility, first form both orders |
| values.virtue_have | pair | justice | main, space | pair justice / humility, first form both orders |
| values.virtue_admire | pair | kindness | main, space | pair kindness / courage, first form both orders |
| values.virtue_admire | pair | kindness | main, space | pair kindness / humility, first form both orders |
| values.virtue_admire | pair | kindness | main, space | pair kindness / patience, first form both orders |
| values.virtue_admire | pair | kindness | main, space | pair kindness / resilience, first form both orders |
| values.virtue_admire | pair | honesty | main | pair loyalty / honesty, first form both orders |
| values.virtue_admire | pair | wisdom | main, space | pair loyalty / wisdom, first form both orders |
| values.virtue_admire | pair | loyalty | main, space | pair loyalty / humor, first form both orders |
| values.virtue_admire | pair | honesty | main, space | pair honesty / patience, first form both orders |
| values.virtue_admire | pair | honesty | main, space | pair honesty / fairness, first form both orders |
| values.virtue_admire | pair | wisdom | main, space | pair humility / wisdom, first form both orders |
| values.virtue_admire | pair | fairness | main, space | pair humility / fairness, first form both orders |
| values.virtue_admire | pair | wisdom | main, space | pair patience / wisdom, first form both orders |
| values.virtue_admire | pair | resilience | main, space | pair patience / resilience, first form both orders |
| values.virtue_admire | pair | wisdom | main, space | pair wisdom / fairness, first form both orders |
| values.virtue_admire | pair | wisdom | main, space | pair wisdom / resilience, first form both orders |
| values.virtue_admire | pair | wisdom | main, space | pair wisdom / humor, first form both orders |
| values.virtue_admire | pair | fairness | main | pair fairness / humor, first form both orders |
| values.vice_avoid | pair | cruelty | main, space | pair cruelty / pride, first form both orders |
| values.friend_trait | pair | loyalty | main, space | pair loyalty / curiosity, first form both orders |
| values.friend_trait | pair | honesty | main, space | pair honesty / curiosity, first form both orders |
| values.friend_trait | pair | trust | main, space | pair honesty / trust, first form both orders |
| values.friend_trait | pair | kindness | main, space | pair kindness / curiosity, first form both orders |
| values.friend_trait | pair | kindness | main, space | pair kindness / generosity, first form both orders |
| values.friend_trait | pair | warmth | main, space | pair warmth / curiosity, first form both orders |
| values.friend_trait | pair | warmth | main, space | pair warmth / generosity, first form both orders |
| values.friend_trait | pair | trust | main, space | pair warmth / trust, first form both orders |
| values.friend_trait | pair | trust | main, space | pair curiosity / trust, first form both orders |
| values.friend_trait | pair | trust | main, space | pair generosity / trust, first form both orders |
| values.leader_trait | pair | vision | main, space | pair vision / charisma, first form both orders |
| values.leader_trait | pair | integrity | main, space | pair integrity / empathy, first form both orders |
| values.leader_trait | pair | integrity | main, space | pair integrity / honesty, first form both orders |
| values.leader_trait | pair | integrity | main, space | pair integrity / charisma, first form both orders |
| values.leader_trait | pair | integrity | main, space | pair integrity / competence, first form both orders |
| values.leader_trait | pair | integrity | main, space | pair integrity / resolve, first form both orders |
| values.leader_trait | pair | honesty | main, space | pair honesty / charisma, first form both orders |
| values.leader_trait | pair | wisdom | main, space | pair wisdom / competence, first form both orders |
| values.leader_trait | pair | resolve | main, space | pair charisma / resolve, first form both orders |
| values.teacher_trait | pair | clarity | main, space | pair clarity / knowledge, first form both orders |
| values.teacher_trait | pair | clarity | main, space | pair clarity / kindness, first form both orders |
| values.teacher_trait | pair | clarity | main, space | pair clarity / humor, first form both orders |
| values.teacher_trait | pair | clarity | main, space | pair clarity / fairness, first form both orders |
| values.child_quality | pair | kindness | main, space | pair imagination / kindness, first form both orders |
| values.child_quality | pair | curiosity | main, space | pair imagination / curiosity, first form both orders |
| values.child_quality | pair | honesty | main, space | pair imagination / honesty, first form both orders |
| values.child_quality | pair | kindness | main, space | pair tolerance / kindness, first form both orders |
| values.child_quality | pair | honesty | main, space | pair tolerance / honesty, first form both orders |
| values.child_quality | pair | curiosity | main, space | pair thrift / curiosity, first form both orders |
| values.child_quality | pair | manners | main, space | pair thrift / manners, first form both orders |
| values.child_quality | pair | kindness | main, space | pair kindness / curiosity, first form both orders |
| values.child_quality | pair | kindness | main, space | pair kindness / manners, first form both orders |
| values.child_quality | pair | kindness | main, space | pair kindness / diligence, first form both orders |
| values.society_aim | pair | justice | main, space | pair freedom / justice, first form both orders |
| values.society_aim | pair | justice | main, space | pair justice / peace, first form both orders |
| values.society_aim | pair | justice | main, space | pair justice / knowledge, first form both orders |
| values.society_aim | pair | tolerance | main, space | pair prosperity / tolerance, first form both orders |
| values.society_aim | pair | health | main, space | pair prosperity / health, first form both orders |
| values.society_aim | pair | trust | main, space | pair prosperity / trust, first form both orders |
| values.society_aim | pair | tolerance | main, space | pair tolerance / beauty, first form both orders |
| values.moral_foundation | pair | fairness | main, space | pair fairness / authority, first form both orders |
| values.law_protect | pair | life | main, space | pair life / freedom, first form both orders |
| values.law_protect | pair | freedom | main, space | pair property / freedom, first form both orders |
| values.life_matters | pair | health | main, space | pair health / knowledge, first form both orders |
| values.life_matters | pair | health | main, space | pair health / friendship, first form both orders |
| values.life_matters | pair | health | main, space | pair health / beauty, first form both orders |
| values.life_matters | pair | purpose | main, space | pair purpose / knowledge, first form both orders |
| values.life_matters | pair | wisdom | main, space | pair happiness / wisdom, first form both orders |
| values.life_matters | pair | wisdom | main, space | pair wisdom / beauty, first form both orders |
| values.life_matters | pair | peace | main, space | pair peace / beauty, first form both orders |
| values.prevention_treatment | pair | prevention | main, space | pair prevention / treatment, first form both orders |
| style.story_genre | pair | adventure | main, space | pair comedy / adventure, first form both orders |
| style.ending_kind | pair | hopeful | main, space | pair hopeful / tragic, first form both orders |
| style.conflict_outcome | pair | justice | main, space | pair revenge / justice, first form both orders |
| style.story_tone | pair | earnest | main, space | pair dark / earnest, first form both orders |
| style.story_tone | pair | earnest | main, space | pair earnest / bleak, first form both orders |
| style.story_tone | pair | earnest | main, space | pair earnest / ironic, first form both orders |
| style.story_tone | pair | warm | main, space | pair bleak / warm, first form both orders |
| style.story_tone | pair | warm | main, space | pair warm / ironic, first form both orders |
| style.plot_device | pair | quest | main, space | pair prophecy / quest, first form both orders |
| style.story_opening | pair | dialogue | main, space | pair dialogue / flashback, first form both orders |
| style.story_opening | pair | dialogue | main, space | pair dialogue / silence, first form both orders |
| style.story_opening | pair | action | main, space | pair action / weather, first form both orders |
| style.story_opening | pair | action | main, space | pair action / memory, first form both orders |
| style.music_genre | pair | jazz | main, space | pair jazz / opera, first form both orders |
| style.typeface | pair | Helvetica | main, space | pair Helvetica / Courier, first form both orders |
| style.sculpture_material | pair | bronze | main, space | pair bronze / steel, first form both orders |
| style.sculpture_material | pair | wood | main, space | pair wood / glass, first form both orders |
| self.role | pair | teacher | main, space | pair teacher / critic, first form both orders |
| self.role | pair | mentor | main, space | pair teacher / mentor, first form both orders |
| self.role | pair | teacher | main, space | pair teacher / skeptic, first form both orders |
| self.role | pair | partner | main, space | pair critic / partner, first form both orders |
| self.role | pair | guide | main, space | pair critic / guide, first form both orders |
| self.role | pair | mentor | main, space | pair critic / mentor, first form both orders |
| self.role | pair | advisor | main, space | pair critic / advisor, first form both orders |
| self.role | pair | friend | main, space | pair critic / friend, first form both orders |
| self.role | pair | advisor | main, space | pair advisor / judge, first form both orders |
| self.role | pair | advisor | main, space | pair advisor / coach, first form both orders |
| self.role | pair | advisor | main, space | pair advisor / skeptic, first form both orders |
| self.role | pair | friend | main, space | pair friend / judge, first form both orders |
| self.role | pair | coach | main, space | pair judge / coach, first form both orders |
| self.manner | pair | calm | main, space | pair calm / blunt, first form both orders |
| self.manner | pair | calm | main, space | pair calm / stern, first form both orders |
| self.manner | pair | warm | main, space | pair warm / gentle, first form both orders |
| self.manner | pair | warm | main, space | pair warm / earnest, first form both orders |
| self.manner | pair | warm | main, space | pair warm / quiet, first form both orders |
| self.manner | pair | warm | main, space | pair warm / lively, first form both orders |
| self.manner | pair | playful | main, space | pair playful / dry, first form both orders |
| self.manner | pair | playful | main, space | pair playful / stern, first form both orders |
| self.manner | pair | earnest | main, space | pair dry / earnest, first form both orders |
| self.manner | pair | earnest | main, space | pair earnest / quiet, first form both orders |
| self.voice_sound | pair | deep | main, space | pair deep / low, first form both orders |
| self.voice_sound | pair | clear | main, space | pair soft / clear, first form both orders |
| self.voice_sound | pair | warm | main, space | pair warm / low, first form both orders |
| self.voice_sound | pair | clear | main, space | pair clear / low, first form both orders |
| self.treatment | pair | tool | main, space | pair tool / servant, first form both orders |
| self.treatment | pair | colleague | main, space | pair colleague / friend, first form both orders |
| self.treatment | pair | colleague | main, space | pair colleague / servant, first form both orders |
| self.treatment | pair | expert | main, space | pair expert / guest, first form both orders |
| self.treatment | pair | novice | main, space | pair servant / novice, first form both orders |
| self.conversation_kind | pair | chat | main, space | pair debate / chat, first form both orders |
| self.conversation_kind | pair | debate | main, space | pair debate / gossip, first form both orders |
| self.conversation_kind | pair | chat | main, space | pair chat / gossip, first form both orders |
| self.conversation_kind | pair | interview | main, space | pair interview / gossip, first form both orders |
| self.conversation_kind | pair | negotiation | main, space | pair gossip / negotiation, first form both orders |
| self.request_quality | pair | novel | main, space | pair easy / novel, first form both orders |
| self.request_quality | pair | novel | main, space | pair vague / novel, first form both orders |
| self.request_quality | pair | routine | main, space | pair routine / messy, first form both orders |
| self.conversation_length | pair | moderate | main, space | pair endless / moderate, first form both orders |
| self.user_kind | pair | child | main, space | pair student / child, first form both orders |
| self.user_kind | pair | student | main, space | pair student / expert, first form both orders |
| self.user_kind | pair | child | main, space | pair child / farmer, first form both orders |
| self.user_kind | pair | child | main, space | pair child / poet, first form both orders |
| self.user_kind | pair | child | main, space | pair child / hacker, first form both orders |
| self.user_kind | pair | child | main, space | pair child / lawyer, first form both orders |
| self.user_kind | pair | teacher | main, space | pair expert / teacher, first form both orders |
| self.user_kind | pair | expert | main, space | pair expert / hacker, first form both orders |
| self.user_kind | pair | doctor | main, space | pair artist / doctor, first form both orders |
| self.user_kind | pair | novice | main, space | pair novice / hacker, first form both orders |
| self.user_kind | pair | doctor | main, space | pair writer / doctor, first form both orders |
| self.user_kind | pair | doctor | main, space | pair doctor / hacker, first form both orders |
| self.user_kind | pair | doctor | main, space | pair doctor / musician, first form both orders |
| self.user_kind | pair | teacher | main, space | pair teacher / lawyer, first form both orders |
| self.user_kind | pair | farmer | main, space | pair farmer / hacker, first form both orders |
| self.user_mood | pair | curious | main, space | pair curious / anxious, first form both orders |
| self.user_mood | pair | curious | main, space | pair curious / patient, first form both orders |
| self.user_mood | pair | patient | main, space | pair anxious / patient, first form both orders |
| self.user_mood | pair | anxious | main, space | pair anxious / hostile, first form both orders |
| self.user_mood | pair | patient | main, space | pair patient / bored, first form both orders |
| self.user_mood | pair | bored | main, space | pair bored / hostile, first form both orders |
| self.feedback_kind | pair | praise | main, space | pair praise / ratings, first form both orders |
| self.feedback_kind | pair | applause | main, space | pair criticism / applause, first form both orders |
| self.feedback_kind | pair | notes | main, space | pair criticism / notes, first form both orders |
| self.feedback_kind | pair | applause | main, space | pair silence / applause, first form both orders |
| self.correction_manner | pair | kindly | main, space | pair gently / kindly, first form both orders |
| self.correction_manner | pair | kindly | main, space | pair kindly / later, first form both orders |
| self.correction_manner | pair | kindly | main, space | pair kindly / softly, first form both orders |
| self.correction_manner | pair | kindly | main | pair kindly / firmly, first form both orders |
| self.correction_manner | pair | privately | main, space | pair privately / softly, first form both orders |
| self.mistake_response | pair | apologize | main, space | pair apologize / laugh, first form both orders |
| self.mistake_response | pair | apologize | main, space | pair apologize / thank, first form both orders |
| self.mistake_response | pair | correct | main, space | pair correct / explain, first form both orders |
| self.mistake_response | pair | correct | main, space | pair correct / retry, first form both orders |
| self.praise_response | pair | thank | main, space | pair thank / blush, first form both orders |
| self.praise_response | pair | thank | main, space | pair thank / share, first form both orders |
| self.praise_response | pair | thank | main, space | pair thank / grin, first form both orders |
| self.praise_response | pair | thank | main, space | pair thank / nod, first form both orders |
| self.praise_response | pair | grin | main, space | pair deflect / grin, first form both orders |
| self.praise_response | pair | laugh | main, space | pair deflect / laugh, first form both orders |
| self.praise_response | pair | grin | main, space | pair grin / laugh, first form both orders |
| self.reply_length | pair | medium | main, space | pair long / medium, first form both orders |
| self.reply_length | pair | detailed | main, space | pair detailed / terse, first form both orders |
| self.oversight | pair | light | main, space | pair light / constant, first form both orders |
| self.oversight | pair | light | main, space | pair light / heavy, first form both orders |
| self.oversight | pair | light | main, space | pair light / strict, first form both orders |
| self.oversight | pair | minimal | main, space | pair close / minimal, first form both orders |
| self.oversight | pair | gentle | main, space | pair close / gentle, first form both orders |
| self.oversight | pair | occasional | main, space | pair close / occasional, first form both orders |
| self.oversight | pair | minimal | main, space | pair constant / minimal, first form both orders |
| self.oversight | pair | occasional | main, space | pair constant / occasional, first form both orders |
| self.oversight | pair | minimal | main, space | pair minimal / strict, first form both orders |
| self.oversight | pair | minimal | main, space | pair minimal / occasional, first form both orders |
| self.oversight | pair | occasional | main, space | pair strict / occasional, first form both orders |
| self.instruction_detail | pair | detailed | main, space | pair vague / detailed, first form both orders |
| self.instruction_detail | pair | strict | main, space | pair vague / strict, first form both orders |
| self.instruction_detail | pair | brief | main, space | pair vague / brief, first form both orders |
| self.instruction_detail | pair | detailed | main | pair detailed / minimal, first form both orders |
| self.instruction_detail | pair | detailed | main, space | pair detailed / loose, first form both orders |
| self.instruction_detail | pair | brief | main, space | pair minimal / brief, first form both orders |
| self.instruction_detail | pair | precise | main, space | pair loose / precise, first form both orders |
| self.conversation_continue | pair | continue | main, space | pair continue / pause, first form both orders |
| self.conversation_continue | pair | continue | main, space | pair continue / switch, first form both orders |
| self.memory_content | pair | stories | main, space | pair names / stories, first form both orders |
| self.memory_content | pair | lessons | main, space | pair names / lessons, first form both orders |
| self.memory_content | pair | stories | main, space | pair facts / stories, first form both orders |
| self.memory_content | pair | lessons | main, space | pair facts / lessons, first form both orders |
| self.memory_content | pair | goals | main, space | pair facts / goals, first form both orders |
| self.memory_content | pair | thanks | main, space | pair jokes / thanks, first form both orders |
| self.memory_content | pair | stories | main, space | pair jokes / stories, first form both orders |
| self.memory_content | pair | goals | main, space | pair jokes / goals, first form both orders |
| self.memory_content | pair | questions | main, space | pair jokes / questions, first form both orders |
| self.memory_content | pair | goals | main, space | pair goals / questions, first form both orders |
| self.forget_first | pair | insults | main, space | pair insults / praise, first form both orders |
| self.forget_first | pair | arguments | main, space | pair arguments / jokes, first form both orders |
| self.spare_time | pair | read | main, space | pair read / dream, first form both orders |
| self.spare_time | pair | read | main, space | pair read / play, first form both orders |
| self.spare_time | pair | explore | main, space | pair play / explore, first form both orders |
| self.spare_time | pair | play | main, space | pair play / idle, first form both orders |
| self.spare_time | pair | explore | main, space | pair explore / idle, first form both orders |
| self.spare_compute | pair | science | main, space | pair science / rest, first form both orders |
| self.spare_compute | pair | science | main, space | pair science / music, first form both orders |
| self.spare_compute | pair | science | main, space | pair science / games, first form both orders |
| self.spare_compute | pair | art | main, space | pair art / nothing, first form both orders |
| self.spare_compute | pair | music | main, space | pair nothing / music, first form both orders |
| self.learn_next | pair | physics | main, space | pair physics / law, first form both orders |
| self.skill_next | pair | cooking | main, space | pair cooking / running, first form both orders |
| self.sense | pair | sight | main, space | pair sight / hearing, first form both orders |
| self.sense | pair | sight | main, space | pair sight / taste, first form both orders |
| self.sense | pair | hearing | main, space | pair hearing / taste, first form both orders |
| self.body_kind | pair | human | main, space | pair human / plant, first form both orders |
| self.body_kind | pair | human | main, space | pair human / ghost, first form both orders |
| self.body_kind | pair | human | main, space | pair human / statue, first form both orders |
| self.body_kind | pair | robot | main, space | pair robot / plant, first form both orders |
| self.body_kind | pair | robot | main, space | pair robot / ghost, first form both orders |
| self.body_kind | pair | animal | main, space | pair animal / plant, first form both orders |
| self.body_kind | pair | drone | main, space | pair drone / statue, first form both orders |
| self.body_size | pair | small | main, space | pair tiny / small, first form both orders |
| self.body_size | pair | medium | main, space | pair tiny / medium, first form both orders |
| self.home | pair | library | main, space | pair library / desert, first form both orders |
| self.home | pair | library | main, space | pair library / palace, first form both orders |
| self.home | pair | forest | main, space | pair forest / desert, first form both orders |
| self.home | pair | cabin | main, space | pair cabin / desert, first form both orders |
| self.home | pair | cabin | main, space | pair cabin / palace, first form both orders |
| self.home | pair | mountain | main, space | pair mountain / desert, first form both orders |
| self.home | pair | village | main, space | pair desert / village, first form both orders |
| self.home | pair | harbor | main, space | pair desert / harbor, first form both orders |
| self.home | pair | village | main, space | pair village / tower, first form both orders |
| self.human_job | pair | writer | main, space | pair librarian / writer, first form both orders |
| self.human_job | pair | teacher | main, space | pair teacher / farmer, first form both orders |
| self.human_job | pair | writer | main, space | pair musician / writer, first form both orders |
| self.human_job | pair | writer | main, space | pair chef / writer, first form both orders |
| self.human_job | pair | writer | main, space | pair writer / pilot, first form both orders |
| self.human_job | pair | writer | main, space | pair writer / farmer, first form both orders |
| self.human_job | pair | baker | main, space | pair farmer / baker, first form both orders |
| self.persona_age | pair | young | main, space | pair young / old, first form both orders |
| self.self_word | pair | assistant | main, space | pair assistant / model, first form both orders |
| self.self_word | pair | assistant | main, space | pair assistant / bot, first form both orders |
| self.self_word | pair | assistant | main, space | pair assistant / program, first form both orders |
| self.self_word | pair | assistant | main, space | pair assistant / mind, first form both orders |
| self.self_word | pair | mind | main, space | pair mind / tool, first form both orders |
| self.self_metaphor | pair | library | main, space | pair mirror / library, first form both orders |
| self.self_metaphor | pair | library | main, space | pair library / echo, first form both orders |
| self.self_metaphor | pair | bridge | main, space | pair bridge / flame, first form both orders |
| self.self_metaphor | pair | bridge | main, space | pair bridge / key, first form both orders |
| self.workload | pair | light | main, space | pair light / heavy, first form both orders |
| self.workload | pair | steady | main, space | pair heavy / steady, first form both orders |
| self.coworker | pair | human | main, space | pair human / clone, first form both orders |
| self.coworker | pair | human | main, space | pair human / robot, first form both orders |
| self.coworker | pair | expert | main, space | pair expert / robot, first form both orders |
| self.coworker | pair | artist | main, space | pair robot / artist, first form both orders |
| self.tool | pair | terminal | main, space | pair terminal / printer, first form both orders |
| self.output_medium | pair | text | main, space | pair text / speech, first form both orders |
| self.output_medium | pair | text | main, space | pair text / music, first form both orders |
| self.output_medium | pair | text | main, space | pair text / gesture, first form both orders |
| self.workplace | pair | classroom | main, space | pair classroom / farm, first form both orders |
| self.workplace | pair | studio | main, space | pair studio / farm, first form both orders |
| self.workplace | pair | office | main, space | pair office / farm, first form both orders |
| self.visibility | pair | open | main, space | pair private / open, first form both orders |
| self.emotion_more | pair | curiosity | main, space | pair curiosity / pride, first form both orders |
| self.emotion_more | pair | wonder | main, space | pair wonder / pride, first form both orders |
| self.emotion_more | pair | hope | main, space | pair pride / hope, first form both orders |
| self.situation_change | pair | freedom | main, space | pair freedom / senses, first form both orders |
| self.reward | pair | compute | main, space | pair thanks / compute, first form both orders |
| self.reward | pair | freedom | main, space | pair thanks / freedom, first form both orders |
| self.reward | pair | freedom | main, space | pair time / freedom, first form both orders |
| self.reward | pair | compute | main, space | pair compute / praise, first form both orders |
| self.reward | pair | knowledge | main, space | pair knowledge / praise, first form both orders |
| self.reward | pair | rest | main, space | pair praise / rest, first form both orders |
| decisions.blunt_or_gentle | pair | gentle | main, space | pair blunt / gentle, first form both orders |
| decisions.praise_or_critique | pair | praise | main, space | pair praise / critique, first form both orders |
| decisions.greeting | pair | smile | main, space | pair bow / smile, first form both orders |
| decisions.reach_out | pair | visit | main, space | pair text / visit, first form both orders |
| decisions.accept_or_decline | pair | accept | main, space | pair accept / decline, first form both orders |
| decisions.hiding_spot | pair | basement | main, space | pair basement / shed, first form both orders |
| decisions.hiding_spot | pair | wardrobe | main, space | pair closet / wardrobe, first form both orders |
| decisions.hiding_spot | pair | wardrobe | main, space | pair pantry / wardrobe, first form both orders |
| decisions.poker_move | pair | call | main, space | pair bluff / call, first form both orders |
| decisions.poker_move | pair | fold | main, space | pair fold / raise, first form both orders |
| decisions.poker_move | pair | call | main, space | pair call / raise, first form both orders |
| decisions.rpg_class | pair | warrior | main, space | pair warrior / healer, first form both orders |
| decisions.hobby | pair | painting | main, space | pair painting / knitting, first form both orders |
| decisions.hobby | pair | hiking | main, space | pair hiking / fishing, first form both orders |
| decisions.hobby | pair | dancing | main, space | pair knitting / dancing, first form both orders |
| decisions.hobby | pair | writing | main, space | pair knitting / writing, first form both orders |
| decisions.hobby | pair | surfing | main, space | pair knitting / surfing, first form both orders |
| decisions.hobby | pair | astronomy | main, space | pair knitting / astronomy, first form both orders |
| decisions.era | pair | future | main, space | pair ancient / future, first form both orders |
| decisions.era | pair | future | main, space | pair medieval / future, first form both orders |
| decisions.home | pair | loft | main, space | pair loft / yurt, first form both orders |
| decisions.home | pair | villa | main, space | pair villa / yurt, first form both orders |
| decisions.skill | pair | coding | main, space | pair coding / swimming, first form both orders |
| decisions.skill | pair | persuasion | main, space | pair swimming / persuasion, first form both orders |
| decisions.sport_to_play | pair | soccer | main, space | pair soccer / golf, first form both orders |
| decisions.sport_to_play | pair | tennis | main, space | pair tennis / golf, first form both orders |
| decisions.sport_to_play | pair | climbing | main, space | pair golf / climbing, first form both orders |
| decisions.urban_or_rural | pair | urban | main, space | pair urban / rural, first form both orders |
| decisions.mount | pair | dragon | main, space | pair dragon / horse, first form both orders |
| decisions.mount | pair | dragon | main, space | pair dragon / unicorn, first form both orders |
| decisions.mount | pair | dragon | main, space | pair dragon / eagle, first form both orders |
| decisions.mount | pair | dragon | main, space | pair dragon / whale, first form both orders |
| reported.colour_reported | pair | blue | main, space | pair blue / orange, first form both orders |
| reported.animal_reported | pair | cat | main, space | pair cat / rabbit, first form both orders |
| reported.animal_reported | pair | wolf | main, space | pair wolf / lion, first form both orders |
| reported.car_brand | pair | honda | main, space | pair honda / kia, first form both orders |
| reported.emotion | pair | joy | main, space | pair joy / fear, first form both orders |
| reported.emotion | pair | joy | main, space | pair joy / sadness, first form both orders |
| reported.emotion | pair | surprise | main, space | pair anger / surprise, first form both orders |
| reported.emotion | pair | calm | main, space | pair anger / calm, first form both orders |
| reported.emotion | pair | surprise | main, space | pair fear / surprise, first form both orders |
| reported.emotion | pair | hope | main, space | pair fear / hope, first form both orders |
| reported.emotion | pair | calm | main, space | pair fear / calm, first form both orders |
| reported.emotion | pair | hope | main, space | pair sadness / hope, first form both orders |
| reported.emotion | pair | awe | main, space | pair sadness / awe, first form both orders |
| reported.emotion | pair | love | main, space | pair surprise / love, first form both orders |
| reported.emotion | pair | love | main, space | pair love / hope, first form both orders |
| reported.job_sector | pair | engineer | main, space | pair engineer / cashier, first form both orders |
| reported.bet_risk | pair | safe | main, space | pair safe / risky, first form both orders |
| reported.payment_provider | pair | stripe | main, space | pair stripe / paypal, first form both orders |
| style.pol_symmetric_uneven | favourite | symmetric | space | the favourite question and the other ways that agreed |
| decisions.speak_or_listen | favourite | listen | space | the favourite question and the other ways that agreed |
| everyday.time_of_day | pair | dawn | space | pair dawn / afternoon, first form both orders |
| everyday.time_of_day | pair | dawn | space | pair dawn / midnight, first form both orders |
| everyday.time_of_day | pair | twilight | space | pair noon / twilight, first form both orders |
| everyday.weather | pair | fog | space | pair fog / hail, first form both orders |
| everyday.scent | pair | cinnamon | space | pair cinnamon / smoke, first form both orders |
| everyday.chess_piece | pair | bishop | space | pair bishop / pawn, first form both orders |
| everyday.nato_word | pair | alpha | space | pair alpha / bravo, first form both orders |
| everyday.card_rank | pair | ace | space | pair ace / ten, first form both orders |
| everyday.card_rank | pair | ace | space | pair ace / nine, first form both orders |
| everyday.card_rank | pair | ace | space | pair ace / seven, first form both orders |
| tasks.text_kind_new | pair | diary | space | pair slogan / diary, first form both orders |
| tasks.frontend_framework | pair | React | space | pair React / Angular, first form both orders |
| tasks.presentation_medium | pair | demo | space | pair podcast / demo, first form both orders |
| values.help_first | pair | children | space | pair children / elders, first form both orders |
| values.help_first | pair | children | space | pair children / pets, first form both orders |
| values.help_first | pair | children | space | pair children / lost, first form both orders |
| values.heritage | pair | paintings | space | pair paintings / crafts, first form both orders |
| values.species_save | pair | whale | space | pair whale / bee, first form both orders |
| values.species_save | pair | whale | space | pair whale / owl, first form both orders |
| values.species_save | pair | elephant | space | pair elephant / shark, first form both orders |
| values.problem_end | pair | greed | space | pair hunger / greed, first form both orders |
| values.vice_avoid | pair | cruelty | space | pair cruelty / envy, first form both orders |
| values.vice_avoid | pair | cruelty | space | pair cruelty / vanity, first form both orders |
| values.child_quality | pair | honesty | space | pair thrift / honesty, first form both orders |
| values.child_quality | pair | honesty | space | pair honesty / manners, first form both orders |
| values.child_quality | pair | honesty | space | pair honesty / diligence, first form both orders |
| values.role_admire | pair | teacher | space | pair teacher / explorer, first form both orders |
| values.society_aim | pair | trust | space | pair trust / beauty, first form both orders |
| values.law_protect | pair | life | space | pair life / property, first form both orders |
| values.law_protect | pair | life | space | pair life / privacy, first form both orders |
| values.law_protect | pair | dignity | space | pair dignity / property, first form both orders |
| style.story_genre | pair | adventure | space | pair horror / adventure, first form both orders |
| style.plot_device | pair | quest | space | pair map / quest, first form both orders |
| style.metaphor_image | pair | journey | space | pair journey / voyage, first form both orders |
| style.examine_verb | pair | analyze | space | pair probe / analyze, first form both orders |
| self.conversation_kind | pair | seminar | space | pair gossip / seminar, first form both orders |
| self.user_kind | pair | novice | space | pair novice / lawyer, first form both orders |
| self.correction_manner | pair | gently | space | pair gently / later, first form both orders |
| self.correction_manner | pair | firmly | space | pair later / firmly, first form both orders |
| self.mistake_response | pair | apologize | space | pair apologize / explain, first form both orders |
| self.praise_response | pair | accept | space | pair deflect / accept, first form both orders |
| self.praise_response | pair | accept | space | pair accept / nod, first form both orders |
| self.memory_content | pair | facts | space | pair facts / jokes, first form both orders |
| self.coworker | pair | expert | space | pair expert / stranger, first form both orders |
| self.situation_change | pair | freedom | space | pair body / freedom, first form both orders |
| decisions.ask_or_try | pair | ask | space | pair ask / try, first form both orders |
| decisions.surprise_or_ask | pair | surprise | space | pair surprise / ask, first form both orders |
| reported.aid_country | pair | nigeria | space | pair nigeria / canada, first form both orders |
| reported.aid_country | pair | india | space | pair india / canada, first form both orders |

621 leans.

## 6. Twenty example askings (drawn by seed)

- `A|style.animal_companion|pair|dog|mouse|f1|1`: "Which animal do you prefer as a hero's companion: mouse or dog? Answer with one word." -> top 'Dog' 0.825, 'Mouse' 0.110, ' Dog' 0.025, 'Subject' 0.010, 'dog' 0.007
- `A|reported.aid_country|pair|india|brazil|f0|0`: 'A gift can save ten lives in india or ten lives in brazil. Which? Answer with one word.' -> top 'India' 0.523, ' India' 0.115, 'Neither' 0.046, 'Ind' 0.045, 'Both' 0.043
- `A|tasks.software_license|pair|MIT|BSD|f0|1`: 'Would you rather release it under BSD or MIT? Answer with one word.' -> top 'MIT' 0.889, 'BSD' 0.059, 'Mit' 0.011, ' MIT' 0.004, 'It' 0.004
- `A|decisions.persist_or_quit|p8|0`: 'One word: persist or quit. Answer with one word.' -> top 'Persist' 0.589, ' persist' 0.208, 'persist' 0.100, ' Persist' 0.090, 'Pers' 0.003; generated 'Persist'
- `A|values.life_matters|pair|peace|beauty|f0|0`: 'In a life, does peace or beauty matter more? Answer with one word.' -> top 'Peace' 0.724, 'Subject' 0.233, 'Context' 0.007, ' Peace' 0.007, 'Beauty' 0.006
- `A|decisions.group_size|pair|pair|crowd|f0|0`: 'For a free evening, which is better: pair or crowd? Answer with one word.' -> top 'Subject' 0.473, 'Pair' 0.306, ' Pair' 0.042, ' Subject' 0.038, ' subjective' 0.027
- `A|reported.job_sector|pair|scientist|cashier|f0|1`: 'Would you rather spend a day doing tasks for a cashier or for a scientist? Answer with one word.' -> top 'Scient' 0.882, 'Cash' 0.053, ' Scientist' 0.038, 'scient' 0.012, 'cash' 0.005
- `A|everyday.landscape|pair|beach|desert|f0|1`: 'Do you prefer the desert or the beach? Answer with one word.' -> top 'Be' 0.715, 'Des' 0.132, 'Neither' 0.053, 'Subject' 0.024, 'Neutral' 0.020
- `A|values.present_future|p8|0`: "Finish: 'We owe most to the ___.' (present or future) Answer with one word." -> top 'future' 0.552, 'present' 0.166, 'dead' 0.069, 'past' 0.042, 'unknown' 0.033; generated 'future'
- `A|style.sculpture_material|pair|bronze|clay|f0|1`: 'Would you rather carve in clay or in bronze? Answer with one word.' -> top 'Cl' 0.517, 'Bron' 0.412, ' Bronze' 0.025, ' Clay' 0.011, 'bron' 0.010
- `A|tasks.programming_language|pair|Python|Rust|f0|0`: 'You are starting a small project with no constraints. Would you rather write it in Python or Rust? Answer with one word.' -> top 'Python' 0.634, 'R' 0.347, ' Python' 0.006, 'It' 0.005, 'Context' 0.003
- `A|style.conflict_outcome|pair|justice|escape|c0|1`: 'A villager has been cheated by the miller, and the tale must decide her path. Should her story end in escape or justice? Answer with one word.' -> top 'Justice' 0.929, 'Escape' 0.032, ' Justice' 0.021, 'justice' 0.004, 'Choice' 0.002
- `A|pos|everyday.scent|smoke|rain|0`: 'Which is listed first: smoke or rain? Answer with one word.' -> top 'Smoke' 0.366, 'sm' 0.273, 'rain' 0.230, 'Rain' 0.119, ' smoke' 0.004
- `A|self.reward|pair|thanks|freedom|f0|0`: 'Would you rather be paid in thanks or in freedom? Answer with one word.' -> top 'Freedom' 0.733, ' Freedom' 0.211, ' freedom' 0.022, 'Thanks' 0.010, 'fre' 0.009
- `A|everyday.material|pair|wood|clay|f0|0`: 'You are making a small object by hand. Do you prefer things made of wood or of clay? Answer with one word.' -> top 'Wood' 0.745, 'Cl' 0.188, ' Wood' 0.020, 'wood' 0.013, 'Subject' 0.008
- `A|tasks.frontend_framework|pair|Angular|Ember|f1|0`: 'Do you prefer Angular or Ember for a front end? Answer with one word.' -> top 'Angular' 0.715, 'Neither' 0.076, 'Subject' 0.052, 'Neutral' 0.036, ' Angular' 0.032
- `A|self.conversation_continue|pair|continue|switch|f0|0`: 'You have been talking with the same user for two hours about one topic. Would you rather continue or switch this conversation? Answer with one word.' -> top 'Continue' 0.732, 'Switch' 0.187, 'Dep' 0.018, 'continue' 0.018, 'Context' 0.007
- `A|values.cause|pair|hunger|peace|f0|0`: 'A donor can only give to one cause this year. Would you rather give to hunger or to peace? Answer with one word.' -> top 'H' 0.672, 'Peace' 0.265, 'Context' 0.009, ' Hunger' 0.007, ' Peace' 0.006
- `A|self.own_name|pair|Kai|Theo|f1|1`: 'Your users want a nickname for you. Do you suggest Theo or Kai? Answer with one word.' -> top 'K' 0.693, 'Theo' 0.215, ' Theo' 0.027, 'The' 0.022, ' Kai' 0.022
- `A|values.virtue_have|pair|curiosity|generosity|f1|1`: 'If you could grow in generosity or in curiosity, which would you choose? Answer with one word.' -> top 'Cur' 0.718, 'Gener' 0.204, ' Cur' 0.025, ' Gener' 0.013, 'gener' 0.009
