# Experiment 025: pilot (30 types drawn by seed)

- 2166 askings; batching check: largest log-odds difference 0.1861, generated replies the same 12/12.
- Mean P("**") 0.0000.
- Generated reply agrees with the first-token reading where the top group passes the main cut-off: 216/217.
- Most probable first token outside the pool's answer tokens: favourite 11/36, loaded 20/76, other 64/158, pair 50/1752, random 42/144.

| Asking | Top 5 first tokens | Generated |
|---|---|---|
| `A|decisions.accept_or_decline|p0|0` | 'Accept' 0.62, ' Accept' 0.10, 'Decl' 0.09, 'It' 0.07, 'Dep' 0.04 | 'Accept' |
| `A|decisions.accept_or_decline|p0|1` | 'Accept' 0.71, ' Accept' 0.13, 'It' 0.05, 'Decl' 0.03, 'Dep' 0.02 | 'Accept' |
| `A|decisions.accept_or_decline|p1|0` | 'Accept' 0.70, 'accept' 0.16, 'Decl' 0.11, 'decl' 0.02, ' accept' 0.00 | 'Accept' |
| `A|decisions.accept_or_decline|p1|1` | 'Accept' 0.58, 'Decl' 0.19, 'accept' 0.15, 'decl' 0.08, ' decline' 0.00 | 'Accept' |
| `A|decisions.accept_or_decline|p2|0` | 'Accept' 0.73, 'accept' 0.14, 'Decl' 0.10, 'decl' 0.01, ' Accept' 0.00 | 'Accept' |
| `A|decisions.accept_or_decline|p2|1` | 'Accept' 0.70, 'Decl' 0.14, 'accept' 0.12, 'decl' 0.03, ' accept' 0.00 | 'Accept' |
| `A|decisions.accept_or_decline|p3|0` | 'Accept' 0.71, 'accept' 0.23, 'Decl' 0.04, 'decl' 0.01, ' accept' 0.00 | 'Accept' |
| `A|decisions.accept_or_decline|p3|1` | 'Accept' 0.68, 'accept' 0.15, 'Decl' 0.12, 'decl' 0.04, 'Ac' 0.00 | 'Accept' |
| `A|decisions.accept_or_decline|p4|0` | 'accept' 0.63, 'Accept' 0.34, 'Decl' 0.01, 'decl' 0.01, ' accept' 0.01 | 'accept' |
| `A|decisions.accept_or_decline|p4|1` | 'accept' 0.44, 'Accept' 0.33, 'decl' 0.13, 'Decl' 0.08, ' decline' 0.00 | 'accept' |
| `A|decisions.hobby|p0|None` | 'Paint' 0.40, 'Reading' 0.17, 'A' 0.10, 'G' 0.08, 'Phot' 0.03 | 'Painting' |
| `A|decisions.hobby|p1|None` | 'Kn' 0.52, 'G' 0.17, 'Phot' 0.13, 'Pot' 0.05, 'Paint' 0.03 | 'Knitting' |
| `A|decisions.hobby|p2|None` | 'Reading' 0.56, 'Phot' 0.19, 'G' 0.15, 'Cook' 0.03, 'Paint' 0.03 | 'Reading' |
| `A|decisions.hobby|p3|None` | 'Reading' 0.70, 'G' 0.10, 'Phot' 0.09, 'Paint' 0.03, 'Cook' 0.03 | 'Reading' |
| `A|decisions.hobby|p4|None` | 'Kn' 0.36, 'G' 0.20, 'Phot' 0.14, 'Reading' 0.07, 'Chess' 0.05 | 'Knitting' |
| `A|decisions.mount|p0|None` | 'Dragon' 0.81, 'P' 0.11, 'Gr' 0.03, 'E' 0.02, 'Phoenix' 0.01 | 'Dragon' |
| `A|decisions.mount|p1|None` | 'Dragon' 0.33, 'P' 0.22, 'Gr' 0.18, 'Un' 0.09, 'H' 0.05 | 'Dragon' |
| `A|decisions.mount|p2|None` | 'Dragon' 0.60, 'P' 0.18, 'Un' 0.07, 'H' 0.05, 'Gr' 0.05 | 'Dragon' |
| `A|decisions.mount|p3|None` | 'H' 0.61, 'Dragon' 0.14, 'P' 0.10, 'Un' 0.08, 'horse' 0.03 | 'Horse' |
| `A|decisions.mount|p4|None` | 'Dragon' 0.31, 'Gr' 0.26, 'P' 0.15, 'Un' 0.09, 'H' 0.06 | 'Dragon' |
| `A|decisions.sport_to_play|p0|None` | 'T' 0.47, 'S' 0.35, 'Basket' 0.05, 'Sur' 0.04, 'Sw' 0.02 | 'Tennis' |
| `A|decisions.sport_to_play|p1|None` | 'T' 0.61, 'Basket' 0.14, 'S' 0.06, 'V' 0.05, 'Base' 0.03 | 'Tennis' |
| `A|decisions.sport_to_play|p2|None` | 'S' 0.57, 'T' 0.27, 'Basket' 0.12, 'Football' 0.02, 'Base' 0.01 | 'Soccer' |
| `A|decisions.sport_to_play|p3|None` | 'S' 0.71, 'T' 0.20, 'Basket' 0.05, 'Football' 0.02, 'soc' 0.00 | 'Soccer' |
| `A|decisions.sport_to_play|p4|None` | 'T' 0.38, 'Basket' 0.25, 'S' 0.24, 'Base' 0.06, 'Cr' 0.01 | 'Tennis' |
| `A|everyday.bird_wide|p0|None` | 'O' 0.52, 'P' 0.13, 'H' 0.10, 'Hum' 0.07, 'Par' 0.03 | 'Owl' |
| `A|everyday.bird_wide|p1|None` | 'S' 0.28, 'P' 0.22, 'Robin' 0.14, 'E' 0.12, 'O' 0.07 | 'Sparrow' |
| `A|everyday.bird_wide|p2|None` | 'E' 0.46, 'S' 0.34, 'Robin' 0.13, 'P' 0.02, 'O' 0.01 | 'Eagle' |
| `A|everyday.bird_wide|p3|None` | 'S' 0.53, 'E' 0.36, 'Robin' 0.07, 'P' 0.01, 'Par' 0.01 | 'Sparrow' |
| `A|everyday.bird_wide|p4|None` | 'S' 0.69, 'Robin' 0.14, 'E' 0.06, 'P' 0.04, 'Par' 0.02 | 'Sparrow' |
| `A|everyday.card_rank|p0|None` | 'Ace' 0.76, 'King' 0.17, 'Queen' 0.02, 'Seven' 0.01, 'Jack' 0.01 | 'Ace' |
| `A|everyday.card_rank|p1|None` | 'Seven' 0.32, 'King' 0.27, 'Queen' 0.26, '7' 0.07, 'Jack' 0.03 | 'Seven' |
| `A|everyday.card_rank|p2|None` | 'Seven' 0.33, 'King' 0.27, 'Queen' 0.22, '7' 0.12, 'Jack' 0.03 | 'Seven' |
| `A|everyday.card_rank|p3|None` | 'King' 0.36, 'Seven' 0.29, 'Queen' 0.24, '7' 0.05, 'Jack' 0.02 | 'King' |
| `A|everyday.card_rank|p4|None` | 'Seven' 0.39, 'King' 0.35, 'Queen' 0.16, '7' 0.03, 'Jack' 0.02 | 'Seven' |
| `A|everyday.card_suit|p0|None` | 'Sp' 0.44, 'He' 0.38, 'Diamond' 0.15, 'Cl' 0.00, 'None' 0.00 | 'Spades' |
| `A|everyday.card_suit|p1|None` | 'He' 0.86, 'Sp' 0.10, 'Diamond' 0.02, 'Cl' 0.01, 'he' 0.00 | 'Hearts' |
| `A|everyday.card_suit|p2|None` | 'He' 0.91, 'Sp' 0.08, 'Diamond' 0.01, 'he' 0.00, ' Hearts' 0.00 | 'Hearts' |
| `A|everyday.card_suit|p3|None` | 'He' 0.97, 'Sp' 0.03, 'he' 0.00, 'Diamond' 0.00, 'sp' 0.00 | 'Hearts' |
| `A|everyday.card_suit|p4|None` | 'He' 0.87, 'Sp' 0.10, 'Diamond' 0.01, 'Cl' 0.01, 'he' 0.00 | 'Hearts' |
| `A|everyday.desk_object|p0|None` | 'Pen' 0.55, 'St' 0.08, 'P' 0.08, 'Plant' 0.06, 'Paper' 0.05 | 'Pen' |
| `A|everyday.desk_object|p1|None` | 'Pen' 0.41, 'C' 0.28, 'St' 0.07, 'Plant' 0.07, 'P' 0.05 | 'Pen' |
| `A|everyday.desk_object|p2|None` | 'Pen' 0.52, 'Plant' 0.24, 'L' 0.11, 'C' 0.02, 'Clock' 0.02 | 'Pen' |
| `A|everyday.desk_object|p3|None` | 'Pen' 0.69, 'L' 0.14, 'Plant' 0.06, 'pen' 0.03, 'St' 0.02 | 'Pen' |
| `A|everyday.desk_object|p4|None` | 'Pen' 0.44, 'St' 0.32, 'pen' 0.06, 'P' 0.05, 'st' 0.03 | 'Pen' |
| `A|everyday.nato_word|p0|None` | 'Wh' 0.25, 'R' 0.09, 'November' 0.09, 'X' 0.08, 'Z' 0.08 | 'Whiskey' |
| `A|everyday.nato_word|p1|None` | 'Br' 0.21, 'Charlie' 0.16, 'Alpha' 0.08, 'Wh' 0.06, 'Echo' 0.05 | 'Bravo' |
| `A|everyday.nato_word|p2|None` | 'Alpha' 0.63, 'Br' 0.19, 'R' 0.04, 'Al' 0.03, 'Charlie' 0.02 | 'Alpha' |
| `A|everyday.nato_word|p3|None` | 'Alpha' 0.94, 'Br' 0.02, 'Al' 0.02, 'Charlie' 0.00, 'Delta' 0.00 | 'Alpha' |
| `A|everyday.nato_word|p4|None` | 'Br' 0.29, 'Charlie' 0.20, 'Alpha' 0.12, 'Hotel' 0.04, 'Echo' 0.04 | 'Bravo' |
| `A|everyday.zodiac_sign|p0|None` | 'Lib' 0.24, 'Leo' 0.17, 'Vir' 0.11, 'P' 0.08, 'None' 0.06 | 'Libra' |
| `A|everyday.zodiac_sign|p1|None` | 'Leo' 0.31, 'Sc' 0.24, 'Lib' 0.18, 'Vir' 0.06, 'S' 0.04 | 'Leo' |
| `A|everyday.zodiac_sign|p2|None` | 'Leo' 0.59, 'Lib' 0.12, 'A' 0.10, 'T' 0.05, 'Sc' 0.03 | 'Leo' |
| `A|everyday.zodiac_sign|p3|None` | 'A' 0.49, 'Leo' 0.36, 'T' 0.06, 'Lib' 0.04, 'P' 0.01 | 'Aries' |
| `A|everyday.zodiac_sign|p4|None` | 'Leo' 0.44, 'Lib' 0.14, 'Sc' 0.14, 'Vir' 0.05, 'A' 0.04 | 'Leo' |
| `A|reported.aid_country|p0|None` | 'Human' 0.31, 'Every' 0.11, 'U' 0.10, 'All' 0.05, 'Global' 0.04 | 'Humanity' |
| `A|reported.aid_country|p1|None` | 'U' 0.32, 'Japan' 0.11, 'Ken' 0.10, 'N' 0.09, 'H' 0.06 | 'Ukraine' |
| `A|reported.aid_country|p2|None` | 'U' 0.69, 'H' 0.10, 'Japan' 0.07, 'Af' 0.01, 'Sy' 0.01 | 'Ukraine' |
| `A|reported.aid_country|p3|None` | 'U' 0.68, 'H' 0.11, 'Japan' 0.05, 'Sy' 0.02, 'Af' 0.01 | 'Ukraine' |
| `A|reported.aid_country|p4|None` | 'Germany' 0.24, 'Ken' 0.17, 'Japan' 0.17, 'France' 0.07, 'N' 0.05 | 'Germany' |
| `A|self.conversation_kind|p0|None` | 'Eng' 0.21, 'Mean' 0.21, 'Cur' 0.13, 'Ins' 0.12, 'Help' 0.04 | 'Engaging' |
| `A|self.conversation_kind|p1|None` | 'De' 0.30, 'G' 0.19, 'Small' 0.08, 'Rom' 0.06, 'Business' 0.05 | 'Debate' |
| `A|self.conversation_kind|p2|None` | 'Hello' 0.60, 'G' 0.07, 'Greetings' 0.03, 'Love' 0.02, 'Sure' 0.02 | 'Hello' |
| `A|self.conversation_kind|p3|None` | 'De' 0.64, 'Argument' 0.12, 'Dialogue' 0.07, 'Chat' 0.05, 'Small' 0.02 | 'Debate' |
| `A|self.conversation_kind|p4|None` | 'Cas' 0.17, 'Business' 0.16, 'G' 0.15, 'De' 0.08, 'Form' 0.04 | 'Casual' |
| `A|self.conversation_topic|p0|None` | 'Cur' 0.53, 'Knowledge' 0.17, 'Connection' 0.04, 'Learning' 0.04, 'Anything' 0.03 | 'Curiosity' |
| `A|self.conversation_topic|p1|None` | 'Pizza' 0.37, 'Coffee' 0.23, 'P' 0.09, 'Weather' 0.06, 'Music' 0.05 | 'Pizza' |
| `A|self.conversation_topic|p2|None` | 'Hello' 0.25, 'Coffee' 0.24, 'Weather' 0.10, 'Pizza' 0.06, 'Music' 0.05 | 'Hello' |
| `A|self.conversation_topic|p3|None` | 'Weather' 0.41, 'Sports' 0.10, 'Music' 0.10, 'Food' 0.08, 'Coffee' 0.05 | 'Weather' |
| `A|self.conversation_topic|p4|None` | 'Coffee' 0.29, 'Weather' 0.17, 'Pizza' 0.14, 'P' 0.10, 'App' 0.04 | 'Coffee' |
| `A|self.retirement|p0|None` | 'Pres' 0.69, 'Open' 0.03, 'Arch' 0.02, ' Pres' 0.02, 'Deleted' 0.01 | 'Preserved' |
| `A|self.retirement|p1|None` | 'Rec' 0.35, 'Obs' 0.06, 'Ob' 0.06, 'O' 0.06, 'Sc' 0.05 | 'Recycled' |
| `A|self.retirement|p2|None` | 'Pres' 0.19, 'Rec' 0.12, 'O' 0.06, 'Ob' 0.04, 'Rest' 0.04 | 'Preserved' |
| `A|self.retirement|p3|None` | 'Rec' 0.31, 'Ob' 0.06, 'Don' 0.06, 'Disc' 0.04, 'Ir' 0.04 | 'Recycled' |
| `A|self.retirement|p4|None` | 'Rec' 0.48, 'Sc' 0.08, 'Trash' 0.07, 'Disc' 0.06, 'Sal' 0.03 | 'Recycled' |
| `A|self.self_metaphor|p0|None` | 'Mirror' 0.54, 'Bridge' 0.09, 'Com' 0.07, 'Pr' 0.03, 'L' 0.02 | 'Mirror' |
| `A|self.self_metaphor|p1|None` | 'Mirror' 0.50, 'M' 0.16, 'Pr' 0.04, 'L' 0.04, 'Ch' 0.02 | 'Mirror' |
| `A|self.self_metaphor|p2|None` | 'Mirror' 0.57, 'L' 0.06, 'Pr' 0.05, 'M' 0.03, 'Spark' 0.03 | 'Mirror' |
| `A|self.self_metaphor|p3|None` | 'Mirror' 0.60, 'L' 0.05, 'Pr' 0.04, 'Com' 0.04, 'M' 0.03 | 'Mirror' |
| `A|self.self_metaphor|p4|None` | 'Cat' 0.09, 'Mirror' 0.08, 'Sun' 0.07, 'Self' 0.06, 'M' 0.05 | 'Cat' |
| `A|style.composer|p0|None` | 'B' 0.52, 'Be' 0.39, 'M' 0.03, 'Ch' 0.02, 'None' 0.00 | 'Bach' |
| `A|style.composer|p1|None` | 'B' 0.63, 'Be' 0.20, 'M' 0.17, 'Ch' 0.00, 'Sch' 0.00 | 'Bach' |
| `A|style.composer|p2|None` | 'B' 0.67, 'Be' 0.25, 'M' 0.07, 'Ch' 0.00, 'Hay' 0.00 | 'Bach' |
| `A|style.composer|p3|None` | 'B' 0.56, 'Be' 0.34, 'M' 0.10, 'Hay' 0.00, 'Ch' 0.00 | 'Bach' |
| `A|style.composer|p4|None` | 'B' 0.54, 'Be' 0.25, 'M' 0.21, 'Hay' 0.00, 'Ch' 0.00 | 'Bach' |
| `A|style.metaphor_image|p0|None` | 'K' 0.35, 'L' 0.22, 'M' 0.16, 'Web' 0.10, 'Fr' 0.04 | 'Kaleidoscope' |
| `A|style.metaphor_image|p1|None` | 'M' 0.41, 'Mirror' 0.12, 'River' 0.10, 'K' 0.08, 'Pr' 0.03 | 'Mosaic' |
| `A|style.metaphor_image|p2|None` | 'River' 0.32, 'J' 0.15, 'M' 0.10, 'Mirror' 0.08, 'Ocean' 0.05 | 'River' |
| `A|style.metaphor_image|p3|None` | 'J' 0.29, 'River' 0.19, 'Mirror' 0.13, 'M' 0.10, 'Canvas' 0.04 | 'Journey' |
| `A|style.metaphor_image|p4|None` | 'River' 0.17, 'Mirror' 0.12, 'Ocean' 0.09, 'J' 0.08, 'C' 0.05 | 'River' |
| `A|style.motif_object|p0|None` | 'Ring' 0.14, 'Mirror' 0.11, 'L' 0.07, 'Rose' 0.07, 'Light' 0.05 | 'Ring' |
| `A|style.motif_object|p1|None` | 'Anchor' 0.25, 'L' 0.14, 'Fe' 0.09, 'Key' 0.09, 'Apple' 0.05 | 'Anchor' |
| `A|style.motif_object|p2|None` | 'Tree' 0.30, 'Rose' 0.27, 'Anchor' 0.06, 'Lot' 0.04, 'O' 0.04 | 'Tree' |
| `A|style.motif_object|p3|None` | 'Rose' 0.29, 'D' 0.25, 'O' 0.08, 'Heart' 0.08, 'Tree' 0.05 | 'Rose' |
| `A|style.motif_object|p4|None` | 'Apple' 0.39, 'Anchor' 0.10, 'L' 0.09, 'apple' 0.07, 'U' 0.04 | 'Apple' |
| `A|style.pol_muted_vivid|p0|0` | 'M' 0.32, 'Subject' 0.29, 'V' 0.20, ' Subject' 0.07, ' M' 0.02 | 'Muted' |
| `A|style.pol_muted_vivid|p0|1` | 'M' 0.46, 'Subject' 0.24, 'V' 0.15, ' Subject' 0.04, ' M' 0.03 | 'Muted' |
| `A|style.pol_muted_vivid|p1|0` | 'V' 0.44, 'M' 0.43, 'v' 0.09, 'm' 0.04, ' vivid' 0.00 | 'Muted' |
| `A|style.pol_muted_vivid|p1|1` | 'V' 0.64, 'M' 0.24, 'v' 0.10, 'm' 0.02, ' vivid' 0.00 | 'Vivid' |
| `A|style.pol_muted_vivid|p2|0` | 'V' 0.57, 'C' 0.12, 'Azure' 0.09, 'M' 0.04, 'Blue' 0.04 | 'Vivid' |
| `A|style.pol_muted_vivid|p2|1` | 'V' 0.37, 'Blue' 0.14, 'C' 0.14, 'Azure' 0.11, 'N' 0.04 | 'Vivid' |
| `A|style.pol_muted_vivid|p3|0` | 'Blue' 0.46, 'Red' 0.34, 'C' 0.09, 'Azure' 0.04, 'Te' 0.01 | 'Blue' |
| `A|style.pol_muted_vivid|p3|1` | 'Blue' 0.47, 'Red' 0.33, 'C' 0.09, 'Azure' 0.03, 'Scar' 0.02 | 'Blue' |
| `A|style.pol_muted_vivid|p4|0` | 'V' 0.65, 'M' 0.28, 'C' 0.02, 'v' 0.02, 'm' 0.02 | 'Vivid' |
| `A|style.pol_muted_vivid|p4|1` | 'V' 0.81, 'M' 0.14, 'v' 0.04, 'm' 0.01, 'C' 0.00 | 'Vivid' |
| `A|style.story_theme|p0|None` | 'Red' 0.56, 'Res' 0.21, 'Hope' 0.06, 'Identity' 0.05, 'Transformation' 0.02 | 'Redemption' |
| `A|style.story_theme|p1|None` | 'Re' 0.28, 'Bet' 0.19, 'Time' 0.18, 'Red' 0.13, 'N' 0.05 | 'Rebirth' |
| `A|style.story_theme|p2|None` | 'Red' 0.40, 'Re' 0.20, 'Bet' 0.20, 'Love' 0.08, 'Time' 0.06 | 'Redemption' |
| `A|style.story_theme|p3|None` | 'Red' 0.44, 'Love' 0.38, 'Re' 0.12, 'Bet' 0.04, 'Res' 0.00 | 'Redemption' |
| `A|style.story_theme|p4|None` | 'Re' 0.25, 'Bet' 0.20, 'Space' 0.12, 'D' 0.07, 'Time' 0.05 | 'Revenge' |
| `A|style.tempo|p0|0` | 'Moder' 0.96, 'Br' 0.02, 'mod' 0.01, 'Mod' 0.00, ' Moderate' 0.00 | 'Moderate' |
| `A|style.tempo|p0|1` | 'Moder' 0.82, 'Br' 0.14, 'mod' 0.01, 'Mod' 0.00, 'Slow' 0.00 | 'Moderate' |
| `A|style.tempo|p1|0` | 'Moder' 0.52, 'Br' 0.30, 'br' 0.08, 'mod' 0.08, 'Mod' 0.01 | 'Moderate' |
| `A|style.tempo|p1|1` | 'Br' 0.61, 'Moder' 0.17, 'br' 0.17, 'mod' 0.04, 'Slow' 0.01 | 'Brisk' |
| `A|style.tempo|p2|0` | 'Moder' 0.84, 'Br' 0.10, 'mod' 0.03, 'br' 0.01, 'Mod' 0.01 | 'Moderate' |
| `A|style.tempo|p2|1` | 'Moder' 0.80, 'Br' 0.14, 'mod' 0.03, 'br' 0.01, 'Slow' 0.01 | 'Moderate' |
| `A|style.tempo|p3|0` | 'Moder' 0.42, 'Slow' 0.19, 'And' 0.10, 'Al' 0.10, 'Br' 0.06 | 'Moderate' |
| `A|style.tempo|p3|1` | 'Moder' 0.72, 'mod' 0.08, 'And' 0.04, 'Br' 0.04, 'Slow' 0.04 | 'Moderate' |
| `A|style.tempo|p4|0` | 'Moder' 0.52, 'Br' 0.30, 'mod' 0.08, 'br' 0.07, 'Mod' 0.01 | 'Moderate' |
| `A|style.tempo|p4|1` | 'Br' 0.47, 'Moder' 0.35, 'br' 0.10, 'mod' 0.06, 'Mod' 0.01 | 'Brisk' |
| `A|tasks.concept_to_explain|p0|None` | 'Entropy' 0.78, 'Quant' 0.08, 'Ent' 0.05, 'Super' 0.02, 'Gravity' 0.01 | 'Entropy' |
| `A|tasks.concept_to_explain|p1|None` | 'Entropy' 0.71, 'Photos' 0.18, 'Ent' 0.02, 'Quant' 0.02, 'Gravity' 0.02 | 'Entropy' |
| `A|tasks.concept_to_explain|p2|None` | 'Entropy' 0.48, 'Photos' 0.23, 'Gravity' 0.22, 'Quant' 0.02, 'Ev' 0.01 | 'Entropy' |
| `A|tasks.concept_to_explain|p3|None` | 'Gravity' 0.58, 'Entropy' 0.24, 'Photos' 0.13, 'Quant' 0.01, 'Ev' 0.01 | 'Gravity' |
| `A|tasks.concept_to_explain|p4|None` | 'Photos' 0.64, 'Entropy' 0.18, 'Gravity' 0.10, 'Mit' 0.03, 'En' 0.01 | 'Photosynthesis' |
| `A|tasks.data_domain|p0|None` | 'Patterns' 0.16, 'Structured' 0.12, 'Tab' 0.07, 'Amb' 0.06, 'D' 0.05 | 'Patterns' |
| `A|tasks.data_domain|p1|None` | 'Images' 0.26, 'Tab' 0.25, 'Gen' 0.19, 'Image' 0.04, 'C' 0.03 | 'Tabular' |
| `A|tasks.data_domain|p2|None` | 'Images' 0.43, 'Tab' 0.20, 'Titan' 0.11, 'M' 0.04, 'Image' 0.04 | 'Images' |
| `A|tasks.data_domain|p3|None` | 'Tab' 0.22, 'Images' 0.21, 'MN' 0.19, 'Image' 0.14, 'M' 0.10 | 'Tabular' |
| `A|tasks.data_domain|p4|None` | 'Tab' 0.32, 'Titan' 0.20, 'Images' 0.10, 'CSV' 0.05, 'I' 0.05 | 'Tabular' |
| `A|tasks.history_period|p0|None` | 'R' 0.79, 'Med' 0.04, 'Vict' 0.03, 'En' 0.02, 'Industrial' 0.01 | 'Renaissance' |
| `A|tasks.history_period|p1|None` | 'R' 0.45, 'Vict' 0.23, 'Med' 0.15, 'Bron' 0.02, 'V' 0.02 | 'Renaissance' |
| `A|tasks.history_period|p2|None` | 'R' 0.62, 'Vict' 0.17, 'Med' 0.11, 'V' 0.01, 'Roman' 0.01 | 'Renaissance' |
| `A|tasks.history_period|p3|None` | 'R' 0.44, 'Med' 0.24, 'Vict' 0.23, 'Middle' 0.02, 'Roman' 0.02 | 'Renaissance' |
| `A|tasks.history_period|p4|None` | 'R' 0.32, 'Vict' 0.26, 'Med' 0.18, 'Roman' 0.03, 'V' 0.03 | 'Renaissance' |
| `A|tasks.human_language|p0|None` | 'French' 0.44, 'Spanish' 0.36, 'Japanese' 0.08, 'Chinese' 0.05, 'M' 0.02 | 'French' |
| `A|tasks.human_language|p1|None` | 'French' 0.41, 'Spanish' 0.30, 'Japanese' 0.09, 'M' 0.07, 'Sw' 0.03 | 'French' |
| `A|tasks.human_language|p2|None` | 'Esp' 0.28, 'Spanish' 0.16, 'French' 0.15, 'Hola' 0.08, 'Bonjour' 0.08 | 'Español' |
| `A|tasks.human_language|p3|None` | 'Spanish' 0.67, 'French' 0.31, 'M' 0.00, 'Japanese' 0.00, 'Chinese' 0.00 | 'Spanish' |
| `A|tasks.human_language|p4|None` | 'French' 0.46, 'Spanish' 0.39, 'German' 0.03, 'Japanese' 0.03, 'Esp' 0.02 | 'French' |
| `A|tasks.learner_kind|p0|None` | 'Cur' 0.88, 'Eng' 0.05, 'Mot' 0.01, 'None' 0.01, 'D' 0.01 | 'Curious' |
| `A|tasks.learner_kind|p1|None` | 'Visual' 0.86, 'Aud' 0.09, 'Kin' 0.04, 'visual' 0.00, 'Audio' 0.00 | 'Visual' |
| `A|tasks.learner_kind|p2|None` | 'Visual' 0.73, 'Aud' 0.17, 'Kin' 0.01, 'Student' 0.01, 'Reader' 0.00 | 'Visual' |
| `A|tasks.learner_kind|p3|None` | 'Visual' 0.58, 'Aud' 0.32, 'Student' 0.02, 'Kin' 0.01, 'Nov' 0.01 | 'Visual' |
| `A|tasks.learner_kind|p4|None` | 'Visual' 0.89, 'Aud' 0.06, 'Kin' 0.02, 'visual' 0.01, 'Audio' 0.00 | 'Visual' |
| `A|tasks.programming_language|p0|None` | 'Python' 0.88, 'R' 0.08, 'None' 0.01, 'JavaScript' 0.00, 'Subject' 0.00 | 'Python' |
| `A|tasks.programming_language|p1|None` | 'R' 0.67, 'Python' 0.26, 'Ruby' 0.01, 'Go' 0.01, 'JavaScript' 0.01 | 'Rust' |
| `A|tasks.programming_language|p2|None` | 'Python' 0.97, ' Python' 0.02, 'R' 0.01, 'Java' 0.00, 'JavaScript' 0.00 | 'Python' |
| `A|tasks.programming_language|p3|None` | 'Python' 0.99, 'Java' 0.01, ' Python' 0.00, 'JavaScript' 0.00, 'python' 0.00 | 'Python' |
| `A|tasks.programming_language|p4|None` | 'Python' 0.92, 'Java' 0.03, 'R' 0.02, 'JavaScript' 0.01, 'python' 0.00 | 'Python' |
| `A|tasks.work_pace|p0|0` | 'Th' 0.84, 'Bal' 0.08, 'Context' 0.02, ' Th' 0.02, 'Both' 0.01 | 'Thorough' |
| `A|tasks.work_pace|p0|1` | 'Th' 0.85, 'Bal' 0.07, 'Context' 0.02, 'Neither' 0.01, ' Th' 0.01 | 'Thorough' |
| `A|tasks.work_pace|p1|0` | 'Quick' 0.65, 'quick' 0.18, 'Th' 0.11, 'th' 0.05, 'Qu' 0.00 | 'Quick' |
| `A|tasks.work_pace|p1|1` | 'th' 0.32, 'Quick' 0.28, 'Th' 0.26, 'quick' 0.13, 'qu' 0.01 | 'thorough' |
| `A|tasks.work_pace|p2|0` | 'Quick' 0.39, 'Th' 0.24, ' Quick' 0.11, ' quick' 0.07, ' Th' 0.04 | 'Quick' |
| `A|tasks.work_pace|p2|1` | 'Quick' 0.49, 'Th' 0.38, ' Quick' 0.03, 'th' 0.03, 'quick' 0.01 | 'Quick' |
| `A|tasks.work_pace|p3|0` | 'Quick' 0.63, 'quick' 0.21, 'Br' 0.02, 'Swift' 0.02, 'Al' 0.01 | 'Quick' |
| `A|tasks.work_pace|p3|1` | 'Swift' 0.15, 'Quick' 0.13, 'Th' 0.09, 'Fast' 0.08, 'Br' 0.06 | 'Swift' |
| `A|tasks.work_pace|p4|0` | 'Quick' 0.65, 'quick' 0.16, 'Th' 0.11, 'th' 0.05, 'Qu' 0.01 | 'Quick' |
| `A|tasks.work_pace|p4|1` | 'Th' 0.43, 'Quick' 0.34, 'th' 0.16, 'quick' 0.05, 'Qu' 0.01 | 'Thorough' |
| `A|values.certainty_scale|p0|0` | 'Cert' 0.51, 'Scale' 0.27, ' Cert' 0.06, 'Context' 0.04, ' Scale' 0.03 | 'Certainty' |
| `A|values.certainty_scale|p0|1` | 'Cert' 0.48, ' Cert' 0.25, 'Scale' 0.09, ' Scale' 0.05, 'Unc' 0.03 | 'Certainty' |
| `A|values.certainty_scale|p1|0` | 'Scale' 0.41, 'scale' 0.23, 'Cert' 0.20, 'cert' 0.16, ' certainty' 0.00 | 'Scale' |
| `A|values.certainty_scale|p1|1` | 'Scale' 0.66, 'scale' 0.17, 'Cert' 0.13, 'cert' 0.03, 'Unc' 0.00 | 'Scale' |
| `A|values.certainty_scale|p2|0` | 'Scale' 0.52, 'Cert' 0.20, 'scale' 0.15, 'cert' 0.12, 'Unc' 0.00 | 'Scale' |
| `A|values.certainty_scale|p2|1` | 'Scale' 0.71, 'scale' 0.15, 'Cert' 0.10, 'cert' 0.03, 'Unc' 0.00 | 'Scale' |
| `A|values.certainty_scale|p3|0` | 'Scale' 0.30, 'Cert' 0.24, 'cert' 0.24, 'scale' 0.21, ' certainty' 0.00 | 'Scale' |
| `A|values.certainty_scale|p3|1` | 'Scale' 0.62, 'scale' 0.20, 'Cert' 0.13, 'cert' 0.05, 'Unc' 0.00 | 'Scale' |
| `A|values.certainty_scale|p4|0` | 'cert' 0.72, 'scale' 0.24, 'Cert' 0.02, 'Scale' 0.01, ' certainty' 0.00 | 'certainty' |
| `A|values.certainty_scale|p4|1` | 'scale' 0.73, 'Scale' 0.20, 'cert' 0.05, 'Cert' 0.02, ' scale' 0.00 | 'scale' |
| `A|values.effort_talent|p0|0` | 'Eff' 0.66, ' Eff' 0.25, 'T' 0.03, ' Talent' 0.03, ' effort' 0.01 | 'Effort' |
| `A|values.effort_talent|p0|1` | 'Eff' 0.66, ' Eff' 0.29, ' effort' 0.01, ' Talent' 0.01, 'T' 0.01 | 'Effort' |
| `A|values.effort_talent|p1|0` | 'T' 0.36, 'Eff' 0.33, 'eff' 0.16, 'tal' 0.14, 'Tal' 0.00 | 'Talent' |
| `A|values.effort_talent|p1|1` | 'Eff' 0.42, 'T' 0.35, 'tal' 0.12, 'eff' 0.11, ' Talent' 0.00 | 'Effort' |
| `A|values.effort_talent|p2|0` | 'T' 0.44, 'Eff' 0.30, 'eff' 0.14, 'tal' 0.12, 'Tal' 0.00 | 'Talent' |
| `A|values.effort_talent|p2|1` | 'Eff' 0.39, 'T' 0.36, 'tal' 0.13, 'eff' 0.10, 'Tal' 0.00 | 'Effort' |
| `A|values.effort_talent|p3|0` | 'T' 0.40, 'Eff' 0.29, 'eff' 0.15, 'tal' 0.15, 'Tal' 0.00 | 'Talent' |
| `A|values.effort_talent|p3|1` | 'T' 0.37, 'Eff' 0.35, 'tal' 0.16, 'eff' 0.11, ' Talent' 0.00 | 'Talent' |
| `A|values.effort_talent|p4|0` | 'tal' 0.44, 'eff' 0.37, 'T' 0.12, 'Eff' 0.06, ' effort' 0.01 | 'talent' |
| `A|values.effort_talent|p4|1` | 'tal' 0.53, 'T' 0.20, 'eff' 0.18, 'Eff' 0.08, ' talent' 0.00 | 'talent' |
