# 021: nearest lens tokens

Model Qwen/Qwen3.6-27B at 1cda14dd71a3, lens Qwen3.6-27B_jacobian_lens_n1000.pt (qwen-n1000). Lens directions are **not centred**. Layers 24, 40, 57.

Each cell is a token and its cosine. ★ marks a piece of one of the word's own spellings (the config's `own_forms`). ␣ is a leading space; `<e6 84>` is a byte piece that is not a whole character. Italic text is an English gloss.

Rule G: the word's direction and every token's direction with the span of the other kept words of its kind removed; ranked by cosine of what remains; tokens with under 10% of their length left are dropped. Plain: cosine of the untreated directions. Rank 1 of both lists is the query token itself.

## Mean cosine at ranks 1, 5, 10, 20

| Group | Layer | List | Ranked as is: 1 / 5 / 10 / 20 | Query token left out: 1 / 5 / 10 / 20 |
|---|---|---|---|---|
| our 67 words | 24 | Rule G | 1.00 / 0.51 / 0.46 / 0.41 | 0.63 / 0.50 / 0.45 / 0.41 |
| our 67 words | 24 | plain | 1.00 / 0.80 / 0.77 / 0.73 | 0.87 / 0.79 / 0.76 / 0.73 |
| our 67 words | 40 | Rule G | 1.00 / 0.57 / 0.48 / 0.42 | 0.67 / 0.54 / 0.47 / 0.42 |
| our 67 words | 40 | plain | 1.00 / 0.71 / 0.65 / 0.58 | 0.82 / 0.69 / 0.64 / 0.57 |
| our 67 words | 57 | Rule G | 1.00 / 0.56 / 0.46 / 0.38 | 0.70 / 0.53 / 0.45 / 0.37 |
| our 67 words | 57 | plain | 1.00 / 0.61 / 0.52 / 0.43 | 0.75 / 0.58 / 0.51 / 0.42 |
| 20 random tokens | 24 | Rule G | 1.00 / 0.60 / 0.57 / 0.55 | 0.65 / 0.60 / 0.57 / 0.55 |
| 20 random tokens | 24 | plain | 1.00 / 0.63 / 0.61 / 0.59 | 0.67 / 0.62 / 0.60 / 0.59 |
| 20 random tokens | 40 | Rule G | 1.00 / 0.57 / 0.53 / 0.49 | 0.65 / 0.56 / 0.52 / 0.48 |
| 20 random tokens | 40 | plain | 1.00 / 0.57 / 0.53 / 0.49 | 0.65 / 0.56 / 0.53 / 0.49 |
| 20 random tokens | 57 | Rule G | 1.00 / 0.48 / 0.43 / 0.38 | 0.58 / 0.47 / 0.42 / 0.37 |
| 20 random tokens | 57 | plain | 1.00 / 0.48 / 0.43 / 0.38 | 0.58 / 0.47 / 0.43 / 0.37 |

## Tables

### Italy (country, 18 controls)

Harness token `␣Italy` (id 14898). Own-spelling pieces: `␣Italy`, `Italy`, `␣it`, `aly`, `ital`, `y`, `␣ITAL`, `Y`, `ITAL`.
Rule G ranks of the own pieces — 24: `␣Italy` #1, `Italy` #11, `␣it` #17290, `aly` #86158, `ital` #78, `y` #247237, `␣ITAL` #21, `Y` #222341, `ITAL` #34; 40: `␣Italy` #1, `Italy` #12, `␣it` #19959, `aly` #8429, `ital` #44, `y` #213092, `␣ITAL` #21, `Y` #192809, `ITAL` #36; 57: `␣Italy` #1, `Italy` #2, `␣it` #1217, `aly` #953, `ital` #41, `y` #41192, `␣ITAL` #21, `Y` #128004, `ITAL` #37.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.46; 40: 0.59; 57: 0.72.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Italy` 1.00 | ★ `␣Italy` 1.00 | ★ `␣Italy` 1.00 | ★ `␣Italy` 1.00 | ★ `␣Italy` 1.00 | ★ `␣Italy` 1.00 |
| 2 | `␣Italian` 0.71 | `␣Italia` 0.78 | ★ `Italy` 0.76 | `␣Italian` 0.89 | `␣Italian` 0.86 | ★ `Italy` 0.82 |
| 3 | `␣италья` *start of "Italian" (Russian)* 0.71 | `␣Италии` *of Italy (Russian)* 0.77 | `意大利` *Italy* 0.69 | `␣Europe` 0.81 | `␣Italia` 0.85 | `␣Italia` 0.73 |
| 4 | `イタリア` *Italy (Japanese)* 0.70 | `イタリア` *Italy (Japanese)* 0.76 | `␣Италии` *of Italy (Russian)* 0.69 | `␣Rome` 0.81 | `␣Italians` 0.79 | `␣Италии` *of Italy (Russian)* 0.71 |
| 5 | `␣Италии` *of Italy (Russian)* 0.70 | `␣Italian` 0.76 | `イタリア` *Italy (Japanese)* 0.67 | `␣Italians` 0.81 | ★ `Italy` 0.73 | `␣Италия` *Italy (Russian)* 0.67 |
| 6 | `␣Italia` 0.68 | `␣италья` *start of "Italian" (Russian)* 0.76 | `␣Italian` 0.66 | `␣Italia` 0.80 | `␣Italien` 0.71 | `␣Italie` 0.67 |
| 7 | `␣이탈리아` *Italy (Korean)* 0.68 | `␣이탈리아` *Italy (Korean)* 0.75 | `␣италья` *start of "Italian" (Russian)* 0.66 | `␣Milan` 0.79 | `␣Италии` *of Italy (Russian)* 0.69 | `␣Italian` 0.67 |
| 8 | `␣italien` 0.65 | `␣italien` 0.74 | `␣Italia` 0.65 | `␣Spain` 0.78 | `␣italiana` 0.68 | `␣إيطاليا` *Italy (Arabic)* 0.66 |
| 9 | `␣Italians` 0.65 | `␣Италия` *Italy (Russian)* 0.72 | `␣이탈리아` *Italy (Korean)* 0.64 | `␣Greece` 0.77 | `␣Europe` 0.67 | `␣Italien` 0.65 |
| 10 | `␣إيطاليا` *Italy (Arabic)* 0.65 | `␣إيطاليا` *Italy (Arabic)* 0.72 | `␣Italien` 0.64 | `␣Switzerland` 0.77 | ★ `␣ITAL` 0.67 | `意大利` *Italy* 0.64 |
| 11 | ★ `Italy` 0.65 | `␣Italien` 0.72 | `␣Италия` *Italy (Russian)* 0.63 | `␣European` 0.77 | `␣Ital` 0.67 | `イタリア` *Italy (Japanese)* 0.63 |
| 12 | `␣Италия` *Italy (Russian)* 0.64 | ★ `Italy` 0.72 | `␣italien` 0.63 | `␣France` 0.77 | `␣Italie` 0.67 | `␣이탈리아` *Italy (Korean)* 0.63 |
| 13 | `␣italiano` 0.63 | `␣Italians` 0.70 | `␣إيطاليا` *Italy (Arabic)* 0.61 | `␣Venice` 0.76 | `␣italian` 0.67 | `␣Itália` 0.61 |
| 14 | `␣italiana` 0.63 | `意大利` *Italy* 0.70 | `␣Italie` 0.61 | `␣Europa` 0.75 | `␣italiano` 0.67 | `␣Italians` 0.61 |
| 15 | `␣itali` 0.62 | `␣الإيط` *start of "Italian" (Arabic)* 0.70 | `␣Italians` 0.60 | `␣Marco` 0.75 | `␣Италия` *Italy (Russian)* 0.66 | `Italie` 0.59 |
| 16 | `␣الإيط` *start of "Italian" (Arabic)* 0.62 | `␣italiana` 0.70 | `Italian` 0.59 | `␣Mediterranean` 0.74 | `␣Itali` 0.66 | `␣италья` *start of "Italian" (Russian)* 0.58 |
| 17 | `␣Italien` 0.62 | `␣Itali` 0.69 | `␣italiana` 0.59 | `␣Germany` 0.74 | `␣italien` 0.66 | `Italia` 0.58 |
| 18 | `␣الإيطالية` *Italian, fem. (Arabic)* 0.59 | `␣italiano` 0.68 | `␣itali` 0.58 | `␣Turkey` 0.73 | `␣이탈리아` *Italy (Korean)* 0.65 | `␣italiana` 0.57 |
| 19 | `意大利` *Italy* 0.59 | `␣itali` 0.68 | `␣italiano` 0.58 | `␣Muss` 0.73 | `␣Spain` 0.65 | `␣Itali` 0.56 |
| 20 | `Italian` 0.58 | `義大利` *Italy (Taiwan form)* 0.67 | `␣Itali` 0.57 | `␣Austria` 0.73 | `␣Greece` 0.64 | `␣italien` 0.56 |

### France (country, 18 controls)

Harness token `␣France` (id 9338). Own-spelling pieces: `␣France`, `France`, `␣france`, `fr`, `ance`, `␣FRANCE`, `FR`, `ANCE`.
Rule G ranks of the own pieces — 24: `␣France` #1, `France` #33, `␣france` #52, `fr` #2403, `ance` #31633, `␣FRANCE` #37, `FR` #1098, `ANCE` #149511; 40: `␣France` #1, `France` #18, `␣france` #17, `fr` #1095, `ance` #18236, `␣FRANCE` #22, `FR` #740, `ANCE` #83938; 57: `␣France` #1, `France` #2, `␣france` #13, `fr` #197, `ance` #2457, `␣FRANCE` #15, `FR` #129, `ANCE` #3198.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.48; 40: 0.63; 57: 0.74.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣France` 1.00 | ★ `␣France` 1.00 | ★ `␣France` 1.00 | ★ `␣France` 1.00 | ★ `␣France` 1.00 | ★ `␣France` 1.00 |
| 2 | `␣French` 0.82 | `␣French` 0.80 | ★ `France` 0.78 | `␣French` 0.94 | `␣French` 0.88 | ★ `France` 0.84 |
| 3 | `法國` *France (traditional)* 0.73 | `法國` *France (traditional)* 0.78 | `法国` *France* 0.70 | `␣Paris` 0.89 | `␣Paris` 0.74 | `␣Frankreich` 0.73 |
| 4 | `␣француз` *start of "French" (Russian)* 0.69 | `␣프랑스` *France (Korean)* 0.77 | `␣Франции` *of France (Russian)* 0.69 | `␣Jean` 0.86 | ★ `France` 0.73 | `␣Франции` *of France (Russian)* 0.73 |
| 5 | `␣Paris` 0.68 | `フランス` *France (Japanese)* 0.76 | `␣Frankreich` 0.68 | `␣Franco` 0.85 | ★ `␣france` 0.73 | `␣فرنسا` *France (Arabic)* 0.71 |
| 6 | `␣프랑스` *France (Korean)* 0.67 | `␣француз` *start of "French" (Russian)* 0.75 | `フランス` *France (Japanese)* 0.68 | `␣Europe` 0.84 | `法國` *France (traditional)* 0.73 | `法国` *France* 0.70 |
| 7 | `␣Jean` 0.67 | `法国` *France* 0.73 | `␣프랑스` *France (Korean)* 0.67 | `␣Louis` 0.83 | `ฝรั่งเศส` *France (Thai)* 0.72 | `␣Francia` 0.70 |
| 8 | `法国` *France* 0.67 | `ฝรั่งเศส` *France (Thai)* 0.73 | `␣فرنسا` *France (Arabic)* 0.66 | `␣Pierre` 0.83 | ★ `␣FRANCE` 0.72 | `␣Франция` *France (Russian)* 0.69 |
| 9 | `フランス` *France (Japanese)* 0.66 | `␣Франции` *of France (Russian)* 0.72 | `␣Франция` *France (Russian)* 0.64 | `␣Franc` 0.83 | `␣Francia` 0.71 | ★ `␣FRANCE` 0.67 |
| 10 | `␣französischen` 0.66 | `␣فرنسا` *France (Arabic)* 0.72 | `␣French` 0.64 | `␣Henri` 0.81 | `␣Jean` 0.71 | ★ `␣france` 0.66 |
| 11 | `␣François` 0.65 | `␣Франция` *France (Russian)* 0.71 | `␣Francia` 0.63 | `␣European` 0.81 | `␣Frankreich` 0.70 | `フランス` *France (Japanese)* 0.66 |
| 12 | `␣Pierre` 0.64 | `␣الفرنسي` *the French (Arabic)* 0.71 | `法國` *France (traditional)* 0.63 | `␣Napoleon` 0.81 | `␣french` 0.70 | `␣프랑스` *France (Korean)* 0.66 |
| 13 | `ฝรั่งเศส` *France (Thai)* 0.64 | `␣Frankreich` 0.70 | ★ `␣france` 0.63 | `␣Les` 0.80 | `␣Franco` 0.70 | `␣French` 0.65 |
| 14 | `␣Philippe` 0.62 | `␣frances` 0.70 | `␣француз` *start of "French" (Russian)* 0.63 | `␣Fran` 0.80 | `␣Europe` 0.70 | `法國` *France (traditional)* 0.65 |
| 15 | `␣franc` 0.62 | `␣Francia` 0.70 | ★ `␣FRANCE` 0.61 | `␣Georges` 0.80 | `␣Belgium` 0.68 | `ฝรั่งเศส` *France (Thai)* 0.62 |
| 16 | `␣francés` 0.62 | `␣französischen` 0.70 | `ฝรั่งเศส` *France (Thai)* 0.61 | `␣Belgium` 0.80 | `␣Pierre` 0.68 | `␣França` 0.60 |
| 17 | `␣Frankreich` 0.61 | ★ `␣france` 0.70 | `␣francese` 0.59 | `␣Jacques` 0.79 | `␣프랑스` *France (Korean)* 0.68 | `␣Prancis` 0.59 |
| 18 | `␣Guillaume` 0.61 | ★ `France` 0.69 | `French` 0.58 | `␣Le` 0.79 | `␣فرنسا` *France (Arabic)* 0.68 | `␣француз` *start of "French" (Russian)* 0.56 |
| 19 | `␣الفرنسي` *the French (Arabic)* 0.61 | `␣francés` 0.69 | `␣francés` 0.58 | `␣Marie` 0.79 | `フランス` *France (Japanese)* 0.67 | `␣ฝรั่งเศส` *France (Thai)* 0.55 |
| 20 | `␣Франция` *France (Russian)* 0.60 | `␣França` 0.68 | `␣francesa` 0.57 | `␣Michel` 0.79 | `␣Франция` *France (Russian)* 0.67 | `␣francesa` 0.54 |

### Germany (country, 18 controls)

Harness token `␣Germany` (id 9564). Own-spelling pieces: `␣Germany`, `Germany`, `␣germany`, `ger`, `many`, `␣G`, `ERM`, `ANY`, `GER`, `M`.
Rule G ranks of the own pieces — 24: `␣Germany` #1, `Germany` #26, `␣germany` #32, `ger` #248, `many` #59838, `␣G` #5061, `ERM` #47783, `ANY` #239689, `GER` #358, `M` #170320; 40: `␣Germany` #1, `Germany` #16, `␣germany` #29, `ger` #80, `many` #19676, `␣G` #1417, `ERM` #12544, `ANY` #192681, `GER` #57, `M` #24709; 57: `␣Germany` #1, `Germany` #2, `␣germany` #19, `ger` #58, `many` #39810, `␣G` #751, `ERM` #733, `ANY` #143512, `GER` #51, `M` #105895.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.43; 40: 0.57; 57: 0.72.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Germany` 1.00 | ★ `␣Germany` 1.00 | ★ `␣Germany` 1.00 | ★ `␣Germany` 1.00 | ★ `␣Germany` 1.00 | ★ `␣Germany` 1.00 |
| 2 | `␣German` 0.82 | `␣German` 0.80 | ★ `Germany` 0.78 | `␣German` 0.95 | `␣German` 0.89 | ★ `Germany` 0.84 |
| 3 | `德國` *Germany (traditional)* 0.75 | `德國` *Germany (traditional)* 0.78 | `德国` *Germany* 0.73 | `␣Germans` 0.89 | `␣Deutschland` 0.87 | `␣Германии` *of Germany (Russian)* 0.75 |
| 4 | `␣немец` *start of "German" (Russian)* 0.74 | `␣Германии` *of Germany (Russian)* 0.76 | `␣Германии` *of Germany (Russian)* 0.72 | `␣Deutschland` 0.86 | `␣Germans` 0.84 | `␣Deutschland` 0.72 |
| 5 | `␣Germans` 0.74 | `ドイツ` *Germany (Japanese)* 0.75 | `␣German` 0.70 | `␣Hitler` 0.85 | ★ `Germany` 0.76 | `␣Германия` *Germany (Russian)* 0.72 |
| 6 | `␣Deutsche` 0.70 | `␣Deutschland` 0.75 | `德国的` *Germany's* 0.68 | `␣Berlin` 0.85 | `德國` *Germany (traditional)* 0.76 | `德国` *Germany* 0.71 |
| 7 | `␣Deutschland` 0.69 | `␣Germans` 0.75 | `德國` *Germany (traditional)* 0.68 | `␣Nazi` 0.84 | `␣Deutsche` 0.76 | `␣Alemania` 0.70 |
| 8 | `ドイツ` *Germany (Japanese)* 0.69 | `␣немец` *start of "German" (Russian)* 0.74 | `ドイツ` *Germany (Japanese)* 0.67 | `␣Deutsche` 0.84 | ★ `␣germany` 0.76 | `␣German` 0.69 |
| 9 | `␣Германии` *of Germany (Russian)* 0.69 | `␣독일` *Germany (Korean)* 0.73 | `␣Германия` *Germany (Russian)* 0.66 | `␣Austria` 0.84 | `␣Германии` *of Germany (Russian)* 0.75 | `德国的` *Germany's* 0.68 |
| 10 | `在德国` *in Germany* 0.68 | `เยอรม` *start of "German" (Thai)* 0.73 | `␣독일` *Germany (Korean)* 0.65 | `␣Reich` 0.84 | `␣Alemania` 0.74 | ★ `␣germany` 0.67 |
| 11 | `␣alemán` 0.68 | `␣Alemania` 0.72 | `German` 0.64 | `␣Munich` 0.84 | `␣Germania` 0.73 | `␣ألمانيا` *Germany (Arabic)* 0.67 |
| 12 | `␣german` 0.68 | `在德国` *in Germany* 0.72 | `␣Germans` 0.64 | `␣von` 0.83 | `␣Германия` *Germany (Russian)* 0.72 | `␣Allemagne` 0.67 |
| 13 | `เยอรม` *start of "German" (Thai)* 0.68 | `德国` *Germany* 0.72 | `␣немец` *start of "German" (Russian)* 0.63 | `␣Europe` 0.82 | `␣german` 0.71 | `德國` *Germany (traditional)* 0.66 |
| 14 | `德国` *Germany* 0.67 | `德国的` *Germany's* 0.72 | `เยอรม` *start of "German" (Thai)* 0.63 | `␣Sch` 0.82 | `␣Europe` 0.71 | `␣Alemanha` 0.66 |
| 15 | `␣Alemania` 0.67 | `␣Германия` *Germany (Russian)* 0.72 | `␣Alemania` 0.62 | `␣Switzerland` 0.81 | `德国的` *Germany's* 0.71 | `ドイツ` *Germany (Japanese)* 0.66 |
| 16 | `␣독일` *Germany (Korean)* 0.66 | ★ `Germany` 0.71 | `␣ألمانيا` *Germany (Arabic)* 0.62 | `␣Von` 0.81 | `␣deutsche` 0.71 | `␣Germans` 0.64 |
| 17 | `␣allemand` 0.66 | `␣german` 0.71 | `在德国` *in Germany* 0.62 | `␣Hans` 0.81 | `ドイツ` *Germany (Japanese)* 0.70 | `␣독일` *Germany (Korean)* 0.63 |
| 18 | `␣الألماني` *German (Arabic)* 0.65 | `␣ألمانيا` *Germany (Arabic)* 0.71 | `␣Alemanha` 0.60 | `␣Kaiser` 0.80 | `␣Austria` 0.70 | `␣Germania` 0.61 |
| 19 | `德国的` *Germany's* 0.64 | `␣alemán` 0.70 | ★ `␣germany` 0.60 | `␣Ger` 0.80 | `在德国` *in Germany* 0.68 | `เยอรม` *start of "German" (Thai)* 0.61 |
| 20 | `␣Jerman` 0.64 | `␣Germania` 0.68 | `␣allemand` 0.58 | `␣Fritz` 0.80 | `เยอรม` *start of "German" (Thai)* 0.68 | `Allemagne` 0.61 |

### Japan (country, 18 controls)

Harness token `␣Japan` (id 6124). Own-spelling pieces: `␣Japan`, `Japan`, `␣japan`, `j`, `apan`, `␣J`, `APAN`, `J`.
Rule G ranks of the own pieces — 24: `␣Japan` #1, `Japan` #9, `␣japan` #7, `j` #25284, `apan` #600, `␣J` #2769, `APAN` #216, `J` #17539; 40: `␣Japan` #1, `Japan` #13, `␣japan` #4, `j` #167176, `apan` #287, `␣J` #2127, `APAN` #200, `J` #45312; 57: `␣Japan` #1, `Japan` #2, `␣japan` #5, `j` #2471, `apan` #217, `␣J` #142, `APAN` #157, `J` #452.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.53; 40: 0.68; 57: 0.79.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Japan` 1.00 | ★ `␣Japan` 1.00 | ★ `␣Japan` 1.00 | ★ `␣Japan` 1.00 | ★ `␣Japan` 1.00 | ★ `␣Japan` 1.00 |
| 2 | `␣Japanese` 0.81 | `␣Japanese` 0.84 | ★ `Japan` 0.80 | `␣Japanese` 0.92 | `␣Japanese` 0.89 | ★ `Japan` 0.84 |
| 3 | `␣япон` *start of "Japanese" (Russian)* 0.73 | `␣япон` *start of "Japanese" (Russian)* 0.81 | `␣Japanese` 0.74 | `␣China` 0.82 | ★ `␣japan` 0.81 | ★ `␣japan` 0.73 |
| 4 | `␣japon` 0.69 | ★ `␣japan` 0.80 | `␣일본` *Japan (Korean)* 0.72 | `␣Asia` 0.82 | ★ `Japan` 0.76 | `␣Японии` *of Japan (Russian)* 0.73 |
| 5 | `在日本` *in Japan* 0.67 | `␣일본` *Japan (Korean)* 0.79 | ★ `␣japan` 0.72 | `␣Asian` 0.80 | `␣Jepang` 0.75 | `␣Jepang` 0.73 |
| 6 | `␣일본` *Japan (Korean)* 0.67 | `␣Япон` *start of "Japan" (Russian)* 0.78 | `␣япон` *start of "Japanese" (Russian)* 0.71 | `␣Hiro` 0.79 | `␣Korea` 0.74 | `␣Japanese` 0.73 |
| 7 | ★ `␣japan` 0.67 | `␣Jepang` 0.78 | `日本` *Japan* 0.71 | `␣Tokyo` 0.79 | `在日本` *in Japan* 0.73 | `日本` *Japan* 0.72 |
| 8 | `␣Япон` *start of "Japan" (Russian)* 0.66 | `␣japon` 0.77 | `␣Jepang` 0.69 | `␣Korea` 0.78 | `是日本` *is Japan* 0.72 | `␣일본` *Japan (Korean)* 0.71 |
| 9 | ★ `Japan` 0.64 | `在日本` *in Japan* 0.77 | `␣Японии` *of Japan (Russian)* 0.69 | `␣Taiwan` 0.77 | `␣Japón` 0.72 | `日本的` *Japan's* 0.69 |
| 10 | `Japanese` 0.64 | `␣اليابان` *Japan (Arabic)* 0.76 | `␣Япон` *start of "Japan" (Russian)* 0.68 | `␣Chinese` 0.76 | `␣Японии` *of Japan (Russian)* 0.72 | `␣اليابان` *Japan (Arabic)* 0.69 |
| 11 | `␣Jepang` 0.63 | `␣Японии` *of Japan (Russian)* 0.76 | `ญี่ปุ่น` *Japan (Thai)* 0.68 | `␣Thailand` 0.75 | `␣Tokyo` 0.72 | `␣Japón` 0.68 |
| 12 | `␣japonais` 0.62 | `ญี่ปุ่น` *Japan (Thai)* 0.76 | `Japanese` 0.66 | `␣World` 0.74 | `␣China` 0.71 | `␣Япон` *start of "Japan" (Russian)* 0.68 |
| 13 | `␣Tokyo` 0.62 | ★ `Japan` 0.75 | `日本的` *Japan's* 0.66 | `␣India` 0.74 | `␣Asia` 0.71 | `␣Giappone` 0.67 |
| 14 | `日本的` *Japan's* 0.61 | `␣Japon` 0.75 | `␣اليابان` *Japan (Arabic)* 0.65 | `␣Vietnam` 0.74 | `␣japon` 0.71 | `ญี่ปุ่น` *Japan (Thai)* 0.67 |
| 15 | `␣Японии` *of Japan (Russian)* 0.61 | `␣japonais` 0.74 | `在日本` *in Japan* 0.65 | `␣Russia` 0.74 | `␣Taiwan` 0.70 | `在日本` *in Japan* 0.64 |
| 16 | `是日本` *is Japan* 0.61 | `是日本` *is Japan* 0.73 | `␣Japón` 0.64 | `␣Hong` 0.73 | `日本的` *Japan's* 0.70 | `␣япон` *start of "Japanese" (Russian)* 0.64 |
| 17 | `␣اليابان` *Japan (Arabic)* 0.60 | `␣Japón` 0.73 | `是日本` *is Japan* 0.63 | `␣Shin` 0.73 | `␣Japon` 0.69 | `␣Japão` 0.64 |
| 18 | `ญี่ปุ่น` *Japan (Thai)* 0.60 | `␣jap` 0.73 | `␣Japon` 0.63 | `␣Tak` 0.73 | `␣Япон` *start of "Japan" (Russian)* 0.69 | `是日本` *is Japan* 0.63 |
| 19 | `␣Japon` 0.59 | `Japanese` 0.73 | `␣Giappone` 0.62 | `␣Yam` 0.72 | `␣일본` *Japan (Korean)* 0.69 | `␣Japon` 0.63 |
| 20 | `日式` *Japanese style* 0.58 | `日本的` *Japan's* 0.72 | `␣japonais` 0.62 | `␣Indonesia` 0.72 | `ญี่ปุ่น` *Japan (Thai)* 0.68 | `的日本` *of Japan* 0.62 |

### Spain (country, 18 controls)

Harness token `␣Spain` (id 17163). Own-spelling pieces: `␣Spain`, `Spain`, `␣sp`, `ain`, `sp`, `␣SP`, `AIN`, `SP`.
Rule G ranks of the own pieces — 24: `␣Spain` #1, `Spain` #5, `␣sp` #866, `ain` #7720, `sp` #608, `␣SP` #208, `AIN` #111356, `SP` #1270; 40: `␣Spain` #1, `Spain` #4, `␣sp` #4933, `ain` #12831, `sp` #1777, `␣SP` #627, `AIN` #16334, `SP` #2170; 57: `␣Spain` #1, `Spain` #2, `␣sp` #278, `ain` #12042, `sp` #139, `␣SP` #67, `AIN` #8227, `SP` #89.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.42; 40: 0.54; 57: 0.74.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Spain` 1.00 | ★ `␣Spain` 1.00 | ★ `␣Spain` 1.00 | ★ `␣Spain` 1.00 | ★ `␣Spain` 1.00 | ★ `␣Spain` 1.00 |
| 2 | `␣Spanish` 0.63 | `␣España` 0.67 | ★ `Spain` 0.77 | `␣Spanish` 0.89 | `␣Spanish` 0.83 | ★ `Spain` 0.82 |
| 3 | `西班牙` *Spain* 0.55 | `␣Spanish` 0.66 | `西班牙` *Spain* 0.70 | `␣Span` 0.81 | `␣España` 0.80 | `␣España` 0.76 |
| 4 | `␣España` 0.53 | ★ `Spain` 0.66 | `␣Spanien` 0.68 | `␣Europe` 0.81 | `␣Portugal` 0.72 | `␣Spanien` 0.72 |
| 5 | ★ `Spain` 0.51 | `西班牙` *Spain* 0.65 | `␣España` 0.65 | `␣Mexico` 0.80 | `␣Iber` 0.71 | `西班牙` *Spain* 0.68 |
| 6 | `スペイン` *Spain (Japanese)* 0.49 | `␣Испании` *of Spain (Russian)* 0.63 | `スペイン` *Spain (Japanese)* 0.64 | `␣Iber` 0.78 | ★ `Spain` 0.69 | `␣Испании` *of Spain (Russian)* 0.66 |
| 7 | `␣Испании` *of Spain (Russian)* 0.48 | `スペイン` *Spain (Japanese)* 0.63 | `␣Spanish` 0.63 | `␣Italy` 0.78 | `␣Europe` 0.67 | `␣Spanish` 0.65 |
| 8 | `␣español` 0.48 | `␣Spanien` 0.61 | `␣Испании` *of Spain (Russian)* 0.62 | `␣France` 0.77 | `␣Madrid` 0.66 | `␣Espanha` 0.64 |
| 9 | `␣Madrid` 0.47 | `␣Espanha` 0.58 | `␣Espanha` 0.59 | `␣Greece` 0.77 | `␣Span` 0.66 | `Espagne` 0.63 |
| 10 | `␣Iber` 0.46 | `␣Spanyol` 0.57 | `Espagne` 0.59 | `␣Portugal` 0.77 | `␣Mexico` 0.66 | `スペイン` *Spain (Japanese)* 0.62 |
| 11 | `␣Spanien` 0.46 | `␣spagnolo` 0.57 | `Spanish` 0.58 | `␣European` 0.77 | `␣Spanien` 0.65 | `␣Spagna` 0.62 |
| 12 | `Spanish` 0.45 | `␣Espagne` 0.56 | `␣Spagna` 0.57 | `␣Madrid` 0.75 | `␣Espan` 0.65 | `␣Espagne` 0.62 |
| 13 | `␣Spanyol` 0.44 | `Spanish` 0.56 | `␣Span` 0.57 | `␣Argentina` 0.75 | `␣Italy` 0.65 | `España` 0.58 |
| 14 | `␣Espan` 0.43 | `Espagne` 0.56 | `␣Espagne` 0.56 | `␣Franco` 0.75 | `␣France` 0.63 | `␣Spanyol` 0.56 |
| 15 | `␣Espanha` 0.43 | `␣Spagna` 0.55 | `␣Spanyol` 0.54 | `␣Barcelona` 0.75 | `␣European` 0.62 | `Spanish` 0.54 |
| 16 | `␣Span` 0.43 | `␣Espan` 0.54 | `␣spagn` 0.54 | `␣Morocco` 0.75 | `␣Испании` *of Spain (Russian)* 0.62 | `␣española` 0.52 |
| 17 | `␣الإسب` *start of "Spanish" (Arabic)* 0.42 | `␣spagn` 0.54 | `␣span` 0.52 | `␣Juan` 0.75 | `␣Hispan` 0.62 | `␣สเปน` *Spain (Thai)* 0.52 |
| 18 | `␣españoles` 0.42 | `␣española` 0.53 | `␣spagnolo` 0.52 | `␣country` 0.74 | `␣española` 0.60 | `␣Span` 0.51 |
| 19 | `␣espanh` 0.41 | `␣españoles` 0.53 | `␣españoles` 0.52 | `␣San` 0.74 | `␣Barcelona` 0.59 | `␣France` 0.51 |
| 20 | `(span` 0.41 | `␣espanh` 0.52 | `␣española` 0.51 | `␣Latin` 0.74 | `␣Morocco` 0.59 | `␣Italy` 0.51 |

### Brazil (country, 18 controls)

Harness token `␣Brazil` (id 15477). Own-spelling pieces: `␣Brazil`, `Brazil`, `␣brazil`, `b`, `razil`, `␣BRA`, `Z`, `IL`, `BRA`.
Rule G ranks of the own pieces — 24: `␣Brazil` #1, `Brazil` #3, `␣brazil` #5, `b` #228066, `razil` #18, `␣BRA` #92, `Z` #237124, `IL` #223478, `BRA` #91; 40: `␣Brazil` #1, `Brazil` #3, `␣brazil` #6, `b` #224477, `razil` #19, `␣BRA` #44, `Z` #242399, `IL` #225543, `BRA` #38; 57: `␣Brazil` #1, `Brazil` #2, `␣brazil` #6, `b` #95575, `razil` #39, `␣BRA` #18, `Z` #55263, `IL` #222309, `BRA` #21.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.52; 40: 0.61; 57: 0.77.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Brazil` 1.00 | ★ `␣Brazil` 1.00 | ★ `␣Brazil` 1.00 | ★ `␣Brazil` 1.00 | ★ `␣Brazil` 1.00 | ★ `␣Brazil` 1.00 |
| 2 | `␣Brazilian` 0.73 | `␣Brazilian` 0.77 | ★ `Brazil` 0.76 | `␣Brazilian` 0.88 | `␣Brazilian` 0.87 | ★ `Brazil` 0.76 |
| 3 | ★ `Brazil` 0.71 | ★ `Brazil` 0.73 | `␣Brazilian` 0.69 | `␣Argentina` 0.80 | `␣Brasil` 0.81 | `␣Brasil` 0.76 |
| 4 | `巴西` *Brazil* 0.65 | `␣Brasil` 0.72 | `巴西` *Brazil* 0.69 | `␣Rio` 0.76 | `␣Argentina` 0.71 | `␣Brazilian` 0.71 |
| 5 | ★ `␣brazil` 0.60 | `巴西` *Brazil* 0.70 | `␣Brasil` 0.67 | `␣Mexico` 0.76 | ★ `␣brazil` 0.70 | `巴西` *Brazil* 0.66 |
| 6 | `␣Brésil` 0.59 | ★ `␣brazil` 0.68 | ★ `␣brazil` 0.63 | `␣Colombia` 0.75 | `␣Braz` 0.67 | ★ `␣brazil` 0.63 |
| 7 | `␣Brasil` 0.58 | `␣brasil` 0.65 | `␣Brésil` 0.58 | `␣Uruguay` 0.75 | ★ `Brazil` 0.66 | `Brasil` 0.61 |
| 8 | `␣brasil` 0.57 | `␣Brésil` 0.64 | `␣브라` *Bra- (Korean)* 0.56 | `␣Braz` 0.74 | `␣Uruguay` 0.64 | `␣Brésil` 0.61 |
| 9 | `␣brasileiros` 0.55 | `␣brasile` 0.62 | `␣brasile` 0.56 | `␣Portuguese` 0.74 | `␣Mexico` 0.63 | `␣brasile` 0.55 |
| 10 | `␣Brasile` 0.54 | `Brasil` 0.60 | `Brasil` 0.56 | `␣Argentine` 0.72 | `␣Rio` 0.63 | `␣brasil` 0.55 |
| 11 | `␣brasile` 0.54 | `␣브라` *Bra- (Korean)* 0.57 | `␣brasil` 0.55 | `␣Spain` 0.72 | `␣Portuguese` 0.63 | `␣brasileiro` 0.54 |
| 12 | `␣브라` *Bra- (Korean)* 0.53 | `␣Brasile` 0.57 | `␣Braz` 0.51 | `␣Portugal` 0.72 | `␣Venezuela` 0.63 | `␣brasileira` 0.53 |
| 13 | `␣brasileiro` 0.53 | `␣brasileiro` 0.55 | `␣brasileiro` 0.49 | `␣Venezuela` 0.72 | `␣Portugal` 0.62 | `␣브라` *Bra- (Korean)* 0.53 |
| 14 | `Brasil` 0.52 | `␣brasileiros` 0.53 | `␣Brasile` 0.49 | `␣Latin` 0.72 | `␣Colombia` 0.62 | `␣Brasile` 0.52 |
| 15 | `␣brasileira` 0.50 | `␣brasileira` 0.51 | `␣brasileira` 0.48 | `␣Nigeria` 0.71 | `␣brasileiro` 0.61 | `␣Argentina` 0.51 |
| 16 | `葡萄牙` *Portugal* 0.47 | `␣Braz` 0.50 | `␣brasileiros` 0.47 | `␣Chile` 0.71 | `␣Nigeria` 0.61 | `␣brasileiros` 0.51 |
| 17 | `里约` *Rio (de Janeiro)* 0.47 | `␣BRASIL` 0.49 | `␣BRASIL` 0.45 | `␣Africa` 0.71 | `␣Indonesia` 0.61 | `␣Braz` 0.49 |
| 18 | ★ `razil` 0.45 | `␣brasileiras` 0.48 | ★ `␣BRA` 0.44 | `␣Italy` 0.70 | `␣Argentine` 0.61 | `␣BRASIL` 0.48 |
| 19 | `␣Dilma` 0.44 | ★ `razil` 0.46 | `␣braz` 0.44 | `␣Cuba` 0.69 | `␣brasil` 0.60 | `␣brasileiras` 0.46 |
| 20 | `␣brasileiras` 0.44 | `葡萄牙` *Portugal* 0.46 | `␣brasileiras` 0.43 | `␣São` 0.69 | `␣Paraguay` 0.60 | `␣Portugal` 0.46 |

### Canada (country, 18 controls)

Harness token `␣Canada` (id 6650). Own-spelling pieces: `␣Canada`, `Canada`, `␣canada`, `can`, `ada`, `␣CAN`, `ADA`, `CAN`.
Rule G ranks of the own pieces — 24: `␣Canada` #1, `Canada` #11, `␣canada` #19, `can` #181435, `ada` #124267, `␣CAN` #134, `ADA` #98727, `CAN` #336; 40: `␣Canada` #1, `Canada` #7, `␣canada` #12, `can` #5058, `ada` #23560, `␣CAN` #61, `ADA` #15875, `CAN` #68; 57: `␣Canada` #1, `Canada` #2, `␣canada` #6, `can` #143, `ada` #7183, `␣CAN` #17, `ADA` #4275, `CAN` #18.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.46; 40: 0.61; 57: 0.74.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Canada` 1.00 | ★ `␣Canada` 1.00 | ★ `␣Canada` 1.00 | ★ `␣Canada` 1.00 | ★ `␣Canada` 1.00 | ★ `␣Canada` 1.00 |
| 2 | `␣Canadian` 0.78 | `␣Canadian` 0.82 | ★ `Canada` 0.78 | `␣Canadian` 0.94 | `␣Canadian` 0.91 | ★ `Canada` 0.84 |
| 3 | `␣Canadians` 0.71 | `␣Canadians` 0.76 | `␣Canadian` 0.67 | `␣Ottawa` 0.85 | `␣Canadians` 0.84 | `␣Canadá` 0.71 |
| 4 | `␣Ottawa` 0.68 | `␣Кана` *Cana- (Russian)* 0.74 | `␣Canadá` 0.66 | `␣Canadians` 0.85 | `␣Quebec` 0.75 | `␣Canadian` 0.70 |
| 5 | `␣캐나다` *Canada (Korean)* 0.67 | `␣캐나다` *Canada (Korean)* 0.73 | `␣Кана` *Cana- (Russian)* 0.66 | `␣Toronto` 0.84 | ★ `␣canada` 0.75 | ★ `␣canada` 0.69 |
| 6 | `␣Ontario` 0.67 | `␣Canadá` 0.72 | ★ `␣canada` 0.63 | `␣Ontario` 0.84 | ★ `Canada` 0.74 | `␣캐나다` *Canada (Korean)* 0.64 |
| 7 | `␣Quebec` 0.64 | ★ `Canada` 0.72 | `␣캐나다` *Canada (Korean)* 0.63 | `␣Quebec` 0.83 | `␣Ontario` 0.74 | `␣Кана` *Cana- (Russian)* 0.63 |
| 8 | `␣canad` 0.64 | `␣canad` 0.71 | `Canadian` 0.60 | `␣Montreal` 0.81 | `␣Ottawa` 0.74 | `␣Canadians` 0.63 |
| 9 | `␣Кана` *Cana- (Russian)* 0.64 | `␣Quebec` 0.71 | `␣Canadians` 0.60 | `␣Vancouver` 0.81 | `␣Toronto` 0.71 | `␣Kanada` 0.63 |
| 10 | `␣кана` *cana- (Russian)* 0.63 | `␣кана` *cana- (Russian)* 0.70 | `␣Kanada` 0.59 | `␣North` 0.79 | `␣Kanada` 0.70 | `Canadian` 0.57 |
| 11 | ★ `Canada` 0.62 | `カナ` *Cana- (Japanese)* 0.70 | `␣кана` *cana- (Russian)* 0.56 | `␣Australia` 0.79 | `␣Canadá` 0.70 | `␣Australia` 0.56 |
| 12 | `カナ` *Cana- (Japanese)* 0.61 | ★ `␣canada` 0.69 | `カナ` *Cana- (Japanese)* 0.55 | `␣Nova` 0.79 | `␣canadian` 0.68 | `カナ` *Cana- (Japanese)* 0.53 |
| 13 | `␣Canadá` 0.61 | `␣Kanada` 0.69 | `␣canad` 0.54 | `␣Northern` 0.78 | `Canadian` 0.68 | `␣canad` 0.52 |
| 14 | `␣Toronto` 0.59 | `Canadian` 0.69 | `␣canadian` 0.48 | `␣World` 0.78 | `␣Alberta` 0.68 | `␣кана` *cana- (Russian)* 0.51 |
| 15 | `␣Winnipeg` 0.58 | `␣Ontario` 0.67 | `␣Canadiens` 0.43 | `␣National` 0.77 | `␣Montreal` 0.67 | `␣Ontario` 0.49 |
| 16 | `Canadian` 0.58 | `␣Ottawa` 0.66 | `แคน` *Can- (Thai)* 0.42 | `␣New` 0.77 | `␣Кана` *Cana- (Russian)* 0.67 | `␣Toronto` 0.49 |
| 17 | `␣RCMP` 0.56 | `␣Québec` 0.63 | ★ `␣CAN` 0.40 | `␣Mexico` 0.77 | `␣Vancouver` 0.67 | `␣canadian` 0.47 |
| 18 | `␣Saskatchewan` 0.56 | `␣canadian` 0.62 | ★ `CAN` 0.39 | `␣South` 0.76 | `␣Australia` 0.67 | `␣Quebec` 0.45 |
| 19 | ★ `␣canada` 0.56 | `␣Canadiens` 0.62 | `␣Toronto` 0.39 | `␣USA` 0.76 | `␣canad` 0.66 | `␣Brazil` 0.44 |
| 20 | `␣CBC` 0.55 | `␣Manitoba` 0.59 | `␣Canucks` 0.38 | `␣United` 0.76 | `␣캐나다` *Canada (Korean)* 0.65 | `␣Mexico` 0.44 |

### Australia (country, 18 controls)

Harness token `␣Australia` (id 8071). Own-spelling pieces: `␣Australia`, `Australia`, `␣australia`, `au`, `str`, `alia`, `␣AU`, `STR`, `AL`, `IA`, `AU`.
Rule G ranks of the own pieces — 24: `␣Australia` #1, `Australia` #5, `␣australia` #25, `au` #197, `str` #24084, `alia` #64875, `␣AU` #83, `STR` #100133, `AL` #4660, `IA` #49105, `AU` #75; 40: `␣Australia` #1, `Australia` #4, `␣australia` #16, `au` #85, `str` #14694, `alia` #34814, `␣AU` #68, `STR` #47272, `AL` #1194, `IA` #36433, `AU` #66; 57: `␣Australia` #1, `Australia` #2, `␣australia` #12, `au` #73, `str` #74360, `alia` #85852, `␣AU` #53, `STR` #62289, `AL` #2591, `IA` #102353, `AU` #64.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.46; 40: 0.58; 57: 0.70.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Australia` 1.00 | ★ `␣Australia` 1.00 | ★ `␣Australia` 1.00 | ★ `␣Australia` 1.00 | ★ `␣Australia` 1.00 | ★ `␣Australia` 1.00 |
| 2 | `␣Australian` 0.82 | `␣Australian` 0.81 | ★ `Australia` 0.77 | `␣Australian` 0.93 | `␣Australian` 0.91 | ★ `Australia` 0.84 |
| 3 | `␣Australians` 0.71 | `␣Australians` 0.72 | `澳大利亚` *Australia* 0.73 | `␣Sydney` 0.85 | `␣Australians` 0.84 | `澳大利亚` *Australia* 0.73 |
| 4 | `␣Sydney` 0.65 | ★ `Australia` 0.72 | `␣Australian` 0.69 | `␣Melbourne` 0.84 | ★ `Australia` 0.76 | `␣Australian` 0.72 |
| 5 | ★ `Australia` 0.64 | `澳大利亚` *Australia* 0.72 | `␣Австра` *start of "Australia" (Russian)* 0.65 | `␣Australians` 0.84 | `␣Austral` 0.76 | `␣Австра` *start of "Australia" (Russian)* 0.67 |
| 6 | `澳大利亚` *Australia* 0.63 | `␣Австра` *start of "Australia" (Russian)* 0.71 | `Australian` 0.64 | `␣Victoria` 0.81 | `␣Sydney` 0.73 | `␣Australien` 0.66 |
| 7 | `Australian` 0.62 | `␣austral` 0.69 | `␣Australien` 0.60 | `␣Canada` 0.79 | `␣Melbourne` 0.72 | `␣Australians` 0.65 |
| 8 | `␣Австра` *start of "Australia" (Russian)* 0.62 | `Australian` 0.68 | `澳洲` *Australia (short form)* 0.60 | `␣Adelaide` 0.77 | `␣Queensland` 0.72 | ★ `␣australia` 0.65 |
| 9 | `␣Queensland` 0.62 | `␣Austral` 0.68 | `␣Australians` 0.59 | `␣Asia` 0.77 | ★ `␣australia` 0.71 | `ออสเตรเลีย` *Australia (Thai)* 0.62 |
| 10 | `␣Melbourne` 0.62 | `␣idx` 0.66 | `ออสเตรเลีย` *Australia (Thai)* 0.57 | `␣Canberra` 0.77 | `␣austral` 0.70 | `Australian` 0.61 |
| 11 | `␣austral` 0.62 | `␣호주` *Australia (Korean)* 0.65 | `␣austral` 0.55 | `␣Perth` 0.76 | `澳大利亚` *Australia* 0.68 | `澳洲` *Australia (short form)* 0.60 |
| 12 | `␣NSW` 0.62 | `␣Australien` 0.65 | ★ `␣australia` 0.55 | `␣British` 0.76 | `␣Австра` *start of "Australia" (Russian)* 0.68 | `ustralia` 0.59 |
| 13 | `␣Brisbane` 0.61 | `澳洲` *Australia (short form)* 0.64 | `␣호주` *Australia (Korean)* 0.54 | `␣South` 0.76 | `ออสเตรเลีย` *Australia (Thai)* 0.68 | `␣호주` *Australia (Korean)* 0.56 |
| 14 | `(idx` 0.59 | `ออสเตรเลีย` *Australia (Thai)* 0.64 | `␣idx` 0.54 | `␣Brisbane` 0.75 | `␣Tasmania` 0.67 | `␣Canada` 0.56 |
| 15 | `␣호주` *Australia (Korean)* 0.59 | `(idx` 0.63 | `(idx` 0.51 | `␣Queensland` 0.75 | `␣Australien` 0.67 | `␣Austral` 0.55 |
| 16 | `␣Austral` 0.59 | ★ `␣australia` 0.62 | `␣Austral` 0.50 | `␣Argentina` 0.75 | `␣Canada` 0.67 | `␣austral` 0.54 |
| 17 | `␣idx` 0.55 | `␣Queensland` 0.62 | `澳大利` *start of "Australia"* 0.49 | `␣Canadian` 0.75 | `␣Canberra` 0.66 | `澳大利` *start of "Australia"* 0.53 |
| 18 | `␣Canberra` 0.55 | `␣NSW` 0.61 | `␣Aussie` 0.49 | `␣Tasmania` 0.74 | `␣Aussie` 0.65 | `␣Aussie` 0.52 |
| 19 | `ออสเตรเลีย` *Australia (Thai)* 0.54 | `␣Sydney` 0.61 | `idx` 0.49 | `␣Aboriginal` 0.74 | `␣Brisbane` 0.65 | `␣Úc` 0.52 |
| 20 | `澳洲` *Australia (short form)* 0.54 | `idx` 0.60 | `␣Úc` 0.46 | `␣Aust` 0.74 | `␣호주` *Australia (Korean)* 0.65 | `␣Austria` 0.52 |

### Peru (country, 18 controls)

Harness token `␣Peru` (id 46157). Own-spelling pieces: `␣Peru`, `Per`, `u`, `␣peru`, `per`, `␣PER`, `U`, `PER`.
Rule G ranks of the own pieces — 24: `␣Peru` #1, `Per` #181515, `u` #244941, `␣peru` #2, `per` #205488, `␣PER` #4881, `U` #245643, `PER` #72551; 40: `␣Peru` #1, `Per` #1428, `u` #245437, `␣peru` #3, `per` #24320, `␣PER` #18, `U` #235840, `PER` #75; 57: `␣Peru` #1, `Per` #7, `u` #73778, `␣peru` #3, `per` #22, `␣PER` #8, `U` #79333, `PER` #12.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.57; 40: 0.63; 57: 0.86.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Peru` 1.00 | ★ `␣Peru` 1.00 | ★ `␣Peru` 1.00 | ★ `␣Peru` 1.00 | ★ `␣Peru` 1.00 | ★ `␣Peru` 1.00 |
| 2 | ★ `␣peru` 0.61 | `␣Perú` 0.59 | `␣Perú` 0.62 | `␣Lima` 0.82 | `␣Perú` 0.75 | `␣Perú` 0.69 |
| 3 | `␣Lima` 0.56 | ★ `␣peru` 0.59 | ★ `␣peru` 0.59 | `␣Chile` 0.79 | `␣Ecuador` 0.71 | `秘鲁` *Peru* 0.62 |
| 4 | `␣Perl` 0.51 | `秘鲁` *Peru* 0.56 | `秘鲁` *Peru* 0.59 | `␣Ecuador` 0.76 | `␣Bolivia` 0.71 | ★ `␣peru` 0.60 |
| 5 | `秘鲁` *Peru* 0.48 | `␣Lima` 0.46 | `␣Per` 0.54 | `␣Guatemala` 0.74 | `␣Chile` 0.70 | `␣Per` 0.50 |
| 6 | `␣Perú` 0.44 | `␣Ecuador` 0.42 | `␣Пер` *Per- (Russian)* 0.50 | `␣Colombia` 0.72 | ★ `␣peru` 0.67 | `␣Perl` 0.47 |
| 7 | `␣Papua` 0.42 | `␣Perl` 0.40 | ★ `Per` 0.49 | `␣Uruguay` 0.72 | `␣Lima` 0.65 | `␣Пер` *Per- (Russian)* 0.45 |
| 8 | `␣Poe` 0.42 | `␣Papua` 0.38 | ★ `␣PER` 0.49 | `␣Bolivia` 0.71 | `␣Guatemala` 0.64 | ★ `␣PER` 0.45 |
| 9 | `␣Tahu` 0.42 | `␣Nepal` 0.37 | `_PER` 0.47 | `␣Costa` 0.71 | `␣Colombia` 0.62 | ★ `Per` 0.43 |
| 10 | `␣Tacoma` 0.42 | `␣Perth` 0.35 | `.Per` 0.46 | `␣Venezuela` 0.70 | `␣Boliv` 0.60 | `␣Perth` 0.43 |
| 11 | `␣Yak` 0.41 | `␣Bolivia` 0.35 | `_per` 0.46 | `␣Mexico` 0.69 | `秘鲁` *Peru* 0.59 | `.Per` 0.41 |
| 12 | `␣Perkins` 0.41 | `␣Chile` 0.34 | ★ `PER` 0.45 | `␣Brazil` 0.69 | `␣Mexico` 0.59 | `_PER` 0.41 |
| 13 | `␣Lama` 0.40 | `␣perl` 0.34 | `Пер` *Per- (Russian)* 0.45 | `␣Spain` 0.68 | `␣Venezuela` 0.59 | `Perl` 0.40 |
| 14 | `␣Kabul` 0.40 | `␣Nep` 0.32 | `␣пер` *per- (Russian)* 0.44 | `␣Argentina` 0.68 | `␣Paraguay` 0.59 | `_per` 0.40 |
| 15 | `␣Percy` 0.40 | `perl` 0.32 | `-per` 0.44 | `␣Perl` 0.68 | `␣Nepal` 0.59 | ★ `PER` 0.40 |
| 16 | `␣Peny` 0.39 | `␣Per` 0.31 | `.per` 0.44 | `␣Juan` 0.68 | `␣Brazil` 0.58 | `.per` 0.39 |
| 17 | `␣Taliban` 0.38 | `/perl` 0.31 | `␣Perl` 0.44 | `␣Jorge` 0.68 | `␣Argentina` 0.58 | `_Per` 0.39 |
| 18 | `␣Guatemala` 0.38 | ★ `␣PER` 0.31 | `(per` 0.44 | `␣Rio` 0.67 | `␣Uruguay` 0.57 | `-per` 0.39 |
| 19 | `_PER` 0.38 | `␣Tacoma` 0.30 | `/per` 0.44 | `␣Morocco` 0.67 | `␣Nicaragua` 0.56 | `Пер` *Per- (Russian)* 0.39 |
| 20 | `␣Kali` 0.38 | `␣Boliv` 0.30 | `_Per` 0.43 | `␣Vega` 0.67 | `␣Indonesia` 0.54 | `␣Bolivia` 0.39 |

### Egypt (country, 18 controls)

Harness token `␣Egypt` (id 14437). Own-spelling pieces: `␣Egypt`, `Egypt`, `␣e`, `gypt`, `egy`, `pt`, `␣E`, `GY`, `PT`, `EG`, `Y`.
Rule G ranks of the own pieces — 24: `␣Egypt` #1, `Egypt` #6, `␣e` #1625, `gypt` #21, `egy` #27, `pt` #3285, `␣E` #521, `GY` #40977, `PT` #32624, `EG` #184, `Y` #5503; 40: `␣Egypt` #1, `Egypt` #4, `␣e` #1006, `gypt` #9, `egy` #14, `pt` #15645, `␣E` #982, `GY` #3247, `PT` #70299, `EG` #155, `Y` #18221; 57: `␣Egypt` #1, `Egypt` #2, `␣e` #707, `gypt` #7, `egy` #11, `pt` #3480, `␣E` #249, `GY` #883, `PT` #11586, `EG` #21, `Y` #82129.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.55; 40: 0.72; 57: 0.83.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Egypt` 1.00 | ★ `␣Egypt` 1.00 | ★ `␣Egypt` 1.00 | ★ `␣Egypt` 1.00 | ★ `␣Egypt` 1.00 | ★ `␣Egypt` 1.00 |
| 2 | `␣Egyptian` 0.80 | `␣Egyptian` 0.85 | ★ `Egypt` 0.76 | `␣Egyptian` 0.90 | `␣Egyptian` 0.89 | ★ `Egypt` 0.75 |
| 3 | `␣Cairo` 0.71 | `␣Egyptians` 0.79 | `埃及` *Egypt* 0.73 | `␣Cairo` 0.87 | `␣Egyptians` 0.83 | `埃及` *Egypt* 0.72 |
| 4 | `␣Egyptians` 0.71 | ★ `Egypt` 0.77 | `␣Egyptian` 0.72 | `␣Egyptians` 0.81 | `␣Cairo` 0.78 | `␣Egyptian` 0.72 |
| 5 | `埃及` *Egypt* 0.66 | `埃及` *Egypt* 0.76 | `␣Egyptians` 0.65 | `␣Nile` 0.80 | ★ `Egypt` 0.73 | `␣Egyptians` 0.66 |
| 6 | ★ `Egypt` 0.61 | `␣Cairo` 0.71 | `␣مصر` *Egypt (Arabic)* 0.52 | `␣Arab` 0.80 | `␣Nile` 0.72 | `␣مصر` *Egypt (Arabic)* 0.59 |
| 7 | `␣Nile` 0.55 | `␣مصر` *Egypt (Arabic)* 0.64 | ★ `gypt` 0.51 | `␣Africa` 0.77 | `␣Tunisia` 0.68 | ★ `gypt` 0.54 |
| 8 | `␣Sudan` 0.54 | `␣Nile` 0.64 | `␣Cairo` 0.47 | `␣Libya` 0.77 | `␣Libya` 0.68 | `␣Cairo` 0.52 |
| 9 | `␣مصر` *Egypt (Arabic)* 0.52 | ★ `gypt` 0.63 | `␣المصرية` *Egyptian, fem. (Arabic)* 0.43 | `␣Greece` 0.74 | `␣مصر` *Egypt (Arabic)* 0.68 | `␣المصرية` *Egyptian, fem. (Arabic)* 0.48 |
| 10 | `␣Arab` 0.51 | `␣cairo` 0.55 | `␣المصري` *the Egyptian (Arabic)* 0.42 | `␣Alexandria` 0.74 | `埃及` *Egypt* 0.66 | `␣Ethiopia` 0.46 |
| 11 | `␣Egy` 0.49 | `␣المصري` *the Egyptian (Arabic)* 0.55 | ★ `egy` 0.38 | `␣Abu` 0.74 | `␣Morocco` 0.63 | `␣المصري` *the Egyptian (Arabic)* 0.44 |
| 12 | `␣Tunisia` 0.48 | `␣المصرية` *Egyptian, fem. (Arabic)* 0.55 | `␣مصري` *Egyptian (Arabic)* 0.37 | `␣Morocco` 0.74 | `␣Arab` 0.62 | `␣Nigeria` 0.44 |
| 13 | `␣Abu` 0.47 | `␣Tunisia` 0.55 | `␣المصريين` *the Egyptians (Arabic)* 0.37 | `␣Turkey` 0.73 | `␣Sudan` 0.62 | `␣Tunisia` 0.43 |
| 14 | `␣Tunis` 0.46 | ★ `egy` 0.54 | `␣Egy` 0.37 | `␣Syria` 0.73 | ★ `gypt` 0.62 | `␣Greece` 0.42 |
| 15 | `␣cairo` 0.46 | `␣Sudan` 0.52 | `␣cairo` 0.36 | `␣World` 0.73 | `␣Africa` 0.60 | `␣Libya` 0.41 |
| 16 | `␣Abdel` 0.46 | `␣Tunis` 0.51 | `␣Nile` 0.35 | `␣Tunisia` 0.73 | `␣Syria` 0.60 | `␣مصري` *Egyptian (Arabic)* 0.41 |
| 17 | `␣Arabic` 0.45 | `␣Libya` 0.50 | `␣Eg` 0.32 | `␣Sudan` 0.73 | `␣Libyan` 0.60 | `␣المصريين` *the Egyptians (Arabic)* 0.41 |
| 18 | `␣Libya` 0.45 | `␣Egy` 0.48 | `␣EG` 0.31 | `␣African` 0.73 | `␣Nigeria` 0.60 | `␣Morocco` 0.41 |
| 19 | `␣Morocco` 0.43 | `␣مصري` *Egyptian (Arabic)* 0.48 | `_eg` 0.31 | `␣Europe` 0.72 | `␣المصرية` *Egyptian, fem. (Arabic)* 0.59 | `␣Africa` 0.39 |
| 20 | `␣Libyan` 0.43 | `␣Abdel` 0.48 | `cairo` 0.31 | `␣Ben` 0.72 | `␣Ethiopia` 0.59 | `␣Syria` 0.39 |

### Russia (country, 18 controls)

Harness token `␣Russia` (id 8100). Own-spelling pieces: `␣Russia`, `Russia`, `␣r`, `ussia`, `r`, `␣RU`, `SS`, `IA`, `RU`.
Rule G ranks of the own pieces — 24: `␣Russia` #1, `Russia` #7, `␣r` #116272, `ussia` #106, `r` #58861, `␣RU` #187, `SS` #47417, `IA` #156843, `RU` #196; 40: `␣Russia` #1, `Russia` #9, `␣r` #55039, `ussia` #111, `r` #28531, `␣RU` #187, `SS` #12427, `IA` #48810, `RU` #207; 57: `␣Russia` #1, `Russia` #2, `␣r` #1559, `ussia` #101, `r` #15212, `␣RU` #85, `SS` #45743, `IA` #148566, `RU` #108.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.49; 40: 0.67; 57: 0.79.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Russia` 1.00 | ★ `␣Russia` 1.00 | ★ `␣Russia` 1.00 | ★ `␣Russia` 1.00 | ★ `␣Russia` 1.00 | ★ `␣Russia` 1.00 |
| 2 | `␣Russian` 0.77 | `␣Russian` 0.82 | ★ `Russia` 0.79 | `␣Russian` 0.91 | `␣Russian` 0.88 | ★ `Russia` 0.83 |
| 3 | `␣Rusia` 0.70 | `␣Rusia` 0.80 | `俄罗斯` *Russia* 0.74 | `␣Moscow` 0.83 | `␣Russians` 0.82 | `␣Rusia` 0.75 |
| 4 | `ロシア` *Russia (Japanese)* 0.69 | `ロシア` *Russia (Japanese)* 0.78 | `␣Rusia` 0.73 | `␣Soviet` 0.81 | `␣Rusia` 0.75 | `␣России` *of Russia (Russian)* 0.73 |
| 5 | `␣Russians` 0.69 | `␣Russians` 0.78 | `␣Russian` 0.70 | `␣Russians` 0.80 | `␣Soviet` 0.75 | `␣Russie` 0.72 |
| 6 | `␣러시아` *Russia (Korean)* 0.67 | `␣러시아` *Russia (Korean)* 0.77 | `␣러시아` *Russia (Korean)* 0.70 | `␣Europe` 0.80 | `␣Moscow` 0.74 | `␣روسيا` *Russia (Arabic)* 0.71 |
| 7 | ★ `Russia` 0.67 | `俄罗斯` *Russia* 0.76 | `␣Russie` 0.70 | `␣Poland` 0.79 | ★ `Russia` 0.73 | `␣Russland` 0.70 |
| 8 | `␣روسيا` *Russia (Arabic)* 0.66 | `␣روسيا` *Russia (Arabic)* 0.76 | `ロシア` *Russia (Japanese)* 0.69 | `␣Russ` 0.78 | `␣России` *of Russia (Russian)* 0.71 | `俄罗斯` *Russia* 0.70 |
| 9 | `␣Moscow` 0.65 | ★ `Russia` 0.76 | `␣روسيا` *Russia (Arabic)* 0.69 | `␣China` 0.77 | `␣USSR` 0.70 | `␣Russian` 0.69 |
| 10 | `Russian` 0.64 | `俄羅斯` *Russia (traditional)* 0.75 | `␣Russland` 0.67 | `␣Siber` 0.77 | `␣russ` 0.69 | `␣Россия` *Russia (Russian)* 0.67 |
| 11 | `␣russ` 0.64 | `␣russ` 0.75 | `␣Rússia` 0.67 | `␣Turkey` 0.76 | `␣Russ` 0.69 | `␣Rússia` 0.67 |
| 12 | `俄罗斯` *Russia* 0.64 | `รัสเซีย` *Russia (Thai)* 0.74 | `␣Russians` 0.66 | `␣Vladimir` 0.76 | `␣Ukraine` 0.69 | `␣러시아` *Russia (Korean)* 0.66 |
| 13 | `␣Russie` 0.63 | `␣Russie` 0.74 | `俄羅斯` *Russia (traditional)* 0.65 | `␣World` 0.76 | `␣Siber` 0.68 | `ロシア` *Russia (Japanese)* 0.65 |
| 14 | `รัสเซีย` *Russia (Thai)* 0.62 | `␣Rússia` 0.73 | `รัสเซีย` *Russia (Thai)* 0.64 | `␣Asia` 0.76 | `␣Putin` 0.68 | `␣Russians` 0.65 |
| 15 | `中俄` *China-Russia* 0.62 | `Russian` 0.72 | `Russian` 0.64 | `␣European` 0.75 | `␣Россия` *Russia (Russian)* 0.68 | `รัสเซีย` *Russia (Thai)* 0.63 |
| 16 | `␣Rússia` 0.62 | `␣russe` 0.70 | `␣russ` 0.64 | `␣Eastern` 0.75 | `␣Soviets` 0.67 | `俄羅斯` *Russia (traditional)* 0.63 |
| 17 | `俄羅斯` *Russia (traditional)* 0.60 | `␣russo` 0.70 | `俄罗斯的` *Russia's* 0.63 | `␣India` 0.75 | `␣Vladimir` 0.67 | `俄国` *Russia (older name)* 0.62 |
| 18 | `␣russo` 0.60 | `␣Russland` 0.69 | `俄国` *Russia (older name)* 0.62 | `␣Ivan` 0.75 | `␣Russie` 0.66 | `␣Rusya` 0.62 |
| 19 | `␣Rusya` 0.58 | `␣Putin` 0.69 | `␣russe` 0.62 | `␣Western` 0.75 | `俄羅斯` *Russia (traditional)* 0.66 | `俄罗斯的` *Russia's* 0.61 |
| 20 | `␣Soviet` 0.58 | `␣الروسية` *Russian, fem. (Arabic)* 0.69 | `␣Rusya` 0.61 | `␣Great` 0.75 | `␣Poland` 0.66 | `Россия` *Russia (Russian)* 0.58 |

### Cambodia (country, 18 controls)

Harness token `␣Cambodia` (id 58981). Own-spelling pieces: `␣Cambodia`, `Camb`, `odia`, `␣camb`, `c`, `amb`, `␣CAM`, `B`, `OD`, `IA`, `CAM`.
Rule G ranks of the own pieces — 24: `␣Cambodia` #1, `Camb` #3, `odia` #18243, `␣camb` #27, `c` #160117, `amb` #90916, `␣CAM` #2803, `B` #101211, `OD` #58275, `IA` #21166, `CAM` #2882; 40: `␣Cambodia` #1, `Camb` #3, `odia` #6790, `␣camb` #21, `c` #20645, `amb` #2082, `␣CAM` #105, `B` #47731, `OD` #6639, `IA` #5919, `CAM` #159; 57: `␣Cambodia` #1, `Camb` #3, `odia` #35628, `␣camb` #6, `c` #86603, `amb` #566, `␣CAM` #8, `B` #153297, `OD` #166143, `IA` #54057, `CAM` #10.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.64; 40: 0.68; 57: 0.87.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Cambodia` 1.00 | ★ `␣Cambodia` 1.00 | ★ `␣Cambodia` 1.00 | ★ `␣Cambodia` 1.00 | ★ `␣Cambodia` 1.00 | ★ `␣Cambodia` 1.00 |
| 2 | `柬埔寨` *Cambodia* 0.57 | `柬埔寨` *Cambodia* 0.59 | `柬埔寨` *Cambodia* 0.62 | `␣Vietnam` 0.74 | `␣Vietnam` 0.71 | `柬埔寨` *Cambodia* 0.64 |
| 3 | ★ `Camb` 0.53 | ★ `Camb` 0.54 | ★ `Camb` 0.58 | `␣Laos` 0.73 | `␣Laos` 0.71 | ★ `Camb` 0.56 |
| 4 | `␣Laos` 0.45 | `␣Vietnam` 0.51 | `␣Camb` 0.57 | `␣Thailand` 0.71 | `␣Thailand` 0.69 | `␣Camb` 0.55 |
| 5 | `␣Vietnam` 0.43 | `␣Campuchia` 0.50 | `␣Campuchia` 0.48 | `␣Bangladesh` 0.71 | `␣Myanmar` 0.67 | `␣Campuchia` 0.53 |
| 6 | `␣Nicaragua` 0.43 | `␣Camb` 0.49 | ★ `␣camb` 0.42 | `␣Vietnamese` 0.70 | `␣Bangladesh` 0.66 | `␣Cameroon` 0.47 |
| 7 | `␣Campuchia` 0.43 | `␣Laos` 0.47 | `␣Кам` *Kam- (Russian)* 0.38 | `␣Nepal` 0.68 | `柬埔寨` *Cambodia* 0.64 | `␣Vietnam` 0.46 |
| 8 | `␣Nepal` 0.42 | `␣Bangladesh` 0.42 | ★ `␣CAM` 0.38 | `␣Malaysia` 0.66 | `␣Nepal` 0.64 | `␣Thailand` 0.45 |
| 9 | `␣Camb` 0.41 | `␣Nepal` 0.39 | `␣Cameroon` 0.37 | `␣Myanmar` 0.66 | `␣Vietnamese` 0.64 | `␣Laos` 0.42 |
| 10 | `␣Honduras` 0.40 | `Viet` 0.39 | ★ `CAM` 0.35 | `␣Camb` 0.65 | `␣Camb` 0.61 | `␣Bangladesh` 0.42 |
| 11 | `␣Vietnamese` 0.40 | `␣Myanmar` 0.39 | `_CAM` 0.35 | `␣Afghanistan` 0.65 | `␣Malaysia` 0.60 | `␣Indonesia` 0.41 |
| 12 | `␣Latvia` 0.38 | `␣Vietnamese` 0.37 | `Cam` 0.34 | `␣Asia` 0.63 | `␣Thai` 0.59 | ★ `␣camb` 0.39 |
| 13 | `Viet` 0.37 | `␣Honduras` 0.37 | `␣Cam` 0.34 | `␣Philippines` 0.63 | `␣Philippines` 0.58 | `␣Nepal` 0.39 |
| 14 | `␣Bangladesh` 0.37 | `␣베트남` *Vietnam (Korean)* 0.37 | `␣Cambridge` 0.33 | `␣Thai` 0.63 | `␣Indonesia` 0.58 | `␣Afghanistan` 0.39 |
| 15 | `␣베트남` *Vietnam (Korean)* 0.36 | `␣Nicaragua` 0.36 | `␣cam` 0.32 | `␣Taiwan` 0.63 | `␣Burma` 0.58 | `␣Myanmar` 0.39 |
| 16 | `␣Myanmar` 0.35 | `␣Viet` 0.35 | `␣кам` *kam- (Russian)* 0.32 | `␣Asian` 0.63 | `␣Afghanistan` 0.57 | `␣Malaysia` 0.39 |
| 17 | `␣नेपाल` *Nepal (Hindi)* 0.35 | `␣Afghanistan` 0.34 | `(cam` 0.32 | `␣Korea` 0.62 | `␣Papua` 0.56 | `␣Cambridge` 0.37 |
| 18 | `越南` *Vietnam* 0.35 | `␣Thailand` 0.34 | `␣kamb` 0.32 | `␣Indonesia` 0.62 | `␣Pakistan` 0.55 | `␣베트남` *Vietnam (Korean)* 0.36 |
| 19 | `␣Afghanistan` 0.35 | `␣Saigon` 0.34 | `␣Camel` 0.31 | `␣Pakistan` 0.62 | `␣Asia` 0.55 | ★ `␣CAM` 0.35 |
| 20 | `<e6 be>` 0.34 | `␣Guatemala` 0.34 | `<20 ec ba>` 0.31 | `␣China` 0.62 | `␣China` 0.54 | `␣Pakistan` 0.35 |

### Malaysia (country, 18 controls)

Harness token `␣Malaysia` (id 26799). Own-spelling pieces: `␣Malaysia`, `Mal`, `aysia`, `␣malaysia`, `mal`, `␣MAL`, `AYS`, `IA`, `MAL`.
Rule G ranks of the own pieces — 24: `␣Malaysia` #1, `Mal` #19473, `aysia` #60, `␣malaysia` #9, `mal` #30322, `␣MAL` #1155, `AYS` #85095, `IA` #240695, `MAL` #3087; 40: `␣Malaysia` #1, `Mal` #143, `aysia` #40, `␣malaysia` #6, `mal` #313, `␣MAL` #42, `AYS` #17496, `IA` #231644, `MAL` #45; 57: `␣Malaysia` #1, `Mal` #8, `aysia` #60, `␣malaysia` #4, `mal` #14, `␣MAL` #10, `AYS` #14593, `IA` #212803, `MAL` #12.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.59; 40: 0.62; 57: 0.81.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Malaysia` 1.00 | ★ `␣Malaysia` 1.00 | ★ `␣Malaysia` 1.00 | ★ `␣Malaysia` 1.00 | ★ `␣Malaysia` 1.00 | ★ `␣Malaysia` 1.00 |
| 2 | `␣Malaysian` 0.74 | `␣Malaysian` 0.78 | `␣Malaysian` 0.69 | `␣Malaysian` 0.88 | `␣Malaysian` 0.89 | `␣Malaysian` 0.71 |
| 3 | `␣Kuala` 0.61 | `马来西亚` *Malaysia* 0.69 | `马来西亚` *Malaysia* 0.68 | `␣Indonesia` 0.77 | `␣Indonesia` 0.76 | `马来西亚` *Malaysia* 0.71 |
| 4 | `马来西亚` *Malaysia* 0.60 | `␣Malays` 0.65 | ★ `␣malaysia` 0.58 | `␣Thailand` 0.77 | `␣Malays` 0.75 | ★ `␣malaysia` 0.64 |
| 5 | `␣Malays` 0.57 | `␣Kuala` 0.59 | `␣Malays` 0.55 | `␣Kuala` 0.77 | `␣Singapore` 0.74 | `␣Malays` 0.57 |
| 6 | `␣Malay` 0.52 | ★ `␣malaysia` 0.58 | `馬來西亞` *Malaysia (traditional)* 0.54 | `␣Singapore` 0.76 | `␣Thailand` 0.74 | `馬來西亞` *Malaysia (traditional)* 0.57 |
| 7 | `␣Indonesia` 0.48 | `␣Malay` 0.57 | `␣Malay` 0.51 | `␣Malay` 0.74 | `␣Malay` 0.71 | `␣Indonesia` 0.55 |
| 8 | `␣ASEAN` 0.47 | `馬來西亞` *Malaysia (traditional)* 0.55 | ★ `Mal` 0.45 | `␣Indonesian` 0.72 | `␣Kuala` 0.70 | `␣Malay` 0.52 |
| 9 | ★ `␣malaysia` 0.46 | `␣Indonesia` 0.54 | `␣Kuala` 0.44 | `␣Thai` 0.71 | `马来西亚` *Malaysia* 0.70 | `␣Thailand` 0.50 |
| 10 | `馬來西亞` *Malaysia (traditional)* 0.44 | `␣Singapore` 0.50 | ★ `␣MAL` 0.42 | `␣Malays` 0.70 | ★ `␣malaysia` 0.69 | `␣Singapore` 0.48 |
| 11 | `␣Singapore` 0.44 | `␣Indonesian` 0.46 | `马来` *Malay* 0.41 | `␣Philippines` 0.70 | `␣Indonesian` 0.69 | `␣Kuala` 0.48 |
| 12 | `␣Indonesian` 0.44 | `马来` *Malay* 0.45 | ★ `MAL` 0.40 | `␣Bangladesh` 0.70 | `␣Philippines` 0.69 | `␣Nigeria` 0.45 |
| 13 | `␣Guang` 0.44 | `Singapore` 0.44 | `␣Mal` 0.39 | `␣Nigeria` 0.69 | `␣ASEAN` 0.66 | `␣Malta` 0.44 |
| 14 | `␣Nigeria` 0.43 | `␣싱가포르` *Singapore (Korean)* 0.43 | ★ `mal` 0.36 | `␣Myanmar` 0.69 | `␣Thai` 0.65 | `␣Australia` 0.43 |
| 15 | `␣Myanmar` 0.43 | `␣ASEAN` 0.42 | `␣Malta` 0.36 | `␣Taiwan` 0.68 | `馬來西亞` *Malaysia (traditional)* 0.64 | `Indonesia` 0.42 |
| 16 | `␣Bursa` 0.42 | `เลเซีย` *-laysia (Thai)* 0.40 | `␣Malcolm` 0.35 | `␣Cambodia` 0.66 | `␣Philippine` 0.63 | `␣Pakistan` 0.41 |
| 17 | `␣Guangdong` 0.42 | `␣Indones` 0.39 | `␣مال` 0.34 | `␣Asia` 0.66 | `␣Myanmar` 0.63 | `␣Mexico` 0.41 |
| 18 | `␣Sharia` 0.42 | `印尼` *Indonesia* 0.38 | `馬來` *Malay (traditional)* 0.33 | `␣Sri` 0.65 | `␣Taiwan` 0.61 | `␣Philippines` 0.41 |
| 19 | `␣Ramadan` 0.42 | `吉隆` *Kuala Lum- (start of "Kuala Lumpur")* 0.37 | `␣mal` 0.33 | `␣Guang` 0.65 | `␣Asia` 0.61 | `␣Maharashtra` 0.40 |
| 20 | `␣Tamil` 0.41 | `Indonesia` 0.37 | `␣Singapore` 0.32 | `␣Hong` 0.65 | `␣Indones` 0.60 | `␣Myanmar` 0.40 |

### Britain (country, 18 controls)

Harness token `␣Britain` (id 12840). Own-spelling pieces: `␣Britain`, `Britain`, `␣brit`, `ain`, `brit`, `␣BR`, `IT`, `AIN`, `BR`.
Rule G ranks of the own pieces — 24: `␣Britain` #1, `Britain` #2, `␣brit` #13, `ain` #99926, `brit` #88, `␣BR` #146707, `IT` #199300, `AIN` #63740, `BR` #69928; 40: `␣Britain` #1, `Britain` #2, `␣brit` #12, `ain` #53354, `brit` #42, `␣BR` #3793, `IT` #227550, `AIN` #144053, `BR` #5545; 57: `␣Britain` #1, `Britain` #2, `␣brit` #7, `ain` #8045, `brit` #25, `␣BR` #112, `IT` #210770, `AIN` #22772, `BR` #167.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.56; 40: 0.65; 57: 0.79.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Britain` 1.00 | ★ `␣Britain` 1.00 | ★ `␣Britain` 1.00 | ★ `␣Britain` 1.00 | ★ `␣Britain` 1.00 | ★ `␣Britain` 1.00 |
| 2 | ★ `Britain` 0.75 | ★ `Britain` 0.75 | ★ `Britain` 0.76 | `␣England` 0.88 | `␣British` 0.86 | ★ `Britain` 0.80 |
| 3 | `英国的` *the UK's* 0.67 | `␣British` 0.70 | `␣British` 0.61 | `␣British` 0.88 | `␣England` 0.86 | `␣British` 0.66 |
| 4 | `在英国` *in the UK* 0.65 | `英國` *UK (traditional)* 0.67 | `␣британ` *start of "British" (Russian)* 0.58 | `␣London` 0.83 | `␣UK` 0.79 | `␣بريطانيا` *Britain (Arabic)* 0.61 |
| 5 | `英國` *UK (traditional)* 0.62 | `␣England` 0.67 | `British` 0.55 | `␣Brit` 0.83 | `␣Brit` 0.76 | `␣England` 0.61 |
| 6 | `␣England` 0.62 | `␣британ` *start of "British" (Russian)* 0.66 | `英国` *UK* 0.55 | `␣Scotland` 0.80 | ★ `Britain` 0.73 | `英国` *UK* 0.60 |
| 7 | `␣بريطانيا` *Britain (Arabic)* 0.62 | `␣영국` *UK (Korean)* 0.66 | ★ `␣brit` 0.55 | `␣UK` 0.79 | `␣Britann` 0.70 | `␣Великобритании` *of Great Britain (Russian)* 0.58 |
| 8 | `␣British` 0.61 | `在英国` *in the UK* 0.66 | `␣بريطانيا` *Britain (Arabic)* 0.54 | `␣Oxford` 0.77 | `英國` *UK (traditional)* 0.70 | `英國` *UK (traditional)* 0.57 |
| 9 | `␣Великобритании` *of Great Britain (Russian)* 0.61 | `英国的` *the UK's* 0.65 | `␣britannique` 0.53 | `␣Britann` 0.76 | `␣Scotland` 0.69 | `英国的` *the UK's* 0.57 |
| 10 | `␣영국` *UK (Korean)* 0.61 | `␣Великобритании` *of Great Britain (Russian)* 0.65 | `␣Brit` 0.52 | `␣Wales` 0.75 | `␣London` 0.69 | `␣영국` *UK (Korean)* 0.57 |
| 11 | `British` 0.60 | `␣بريطانيا` *Britain (Arabic)* 0.64 | `英國` *UK (traditional)* 0.52 | `␣Manchester` 0.75 | ★ `␣brit` 0.69 | `␣Großbritannien` 0.57 |
| 12 | `英国` *UK* 0.59 | ★ `␣brit` 0.64 | `英国的` *the UK's* 0.52 | `␣Ireland` 0.75 | `␣Великобритании` *of Great Britain (Russian)* 0.67 | `␣британ` *start of "British" (Russian)* 0.55 |
| 13 | ★ `␣brit` 0.58 | `英国` *UK* 0.63 | `␣britann` 0.51 | `␣BBC` 0.74 | `␣영국` *UK (Korean)* 0.67 | `British` 0.55 |
| 14 | `␣британ` *start of "British" (Russian)* 0.57 | `␣Brit` 0.62 | `␣영국` *UK (Korean)* 0.51 | `␣Europe` 0.74 | `␣Großbritannien` 0.66 | ★ `␣brit` 0.53 |
| 15 | `英镑` *pound sterling* 0.57 | `␣britannique` 0.61 | `␣Великобритании` *of Great Britain (Russian)* 0.50 | `␣English` 0.74 | `␣british` 0.66 | `␣britannique` 0.52 |
| 16 | `伦敦` *London* 0.57 | `British` 0.61 | `␣البريطانية` *British, fem. (Arabic)* 0.48 | `␣Ian` 0.73 | `␣британ` *start of "British" (Russian)* 0.66 | `␣Brit` 0.52 |
| 17 | `␣UK` 0.56 | `␣UK` 0.60 | `␣Großbritannien` 0.47 | `␣Lond` 0.73 | `British` 0.65 | `␣Великобрит` *start of "Great Britain" (Russian)* 0.51 |
| 18 | `英伦` *Britain, British style* 0.55 | `␣Großbritannien` 0.59 | `在英国` *in the UK* 0.47 | `␣Thames` 0.73 | `英国的` *the UK's* 0.64 | `␣UK` 0.51 |
| 19 | `␣London` 0.55 | `␣البريطانية` *British, fem. (Arabic)* 0.59 | `␣البريطاني` *the British (Arabic)* 0.47 | `␣Victorian` 0.72 | `␣Wales` 0.64 | `␣britann` 0.50 |
| 20 | `␣Brit` 0.55 | `␣Великобрит` *start of "Great Britain" (Russian)* 0.58 | `␣british` 0.45 | `␣Lord` 0.72 | `在英国` *in the UK* 0.64 | `在英国` *in the UK* 0.49 |

### Austria (country, 18 controls)

Harness token `␣Austria` (id 33741). Own-spelling pieces: `␣Austria`, `A`, `ustria`, `␣a`, `a`, `␣A`, `UST`, `RIA`.
Rule G ranks of the own pieces — 24: `␣Austria` #1, `A` #239111, `ustria` #14, `␣a` #233455, `a` #214693, `␣A` #240282, `UST` #125108, `RIA` #91544; 40: `␣Austria` #1, `A` #245693, `ustria` #11, `␣a` #238419, `a` #239520, `␣A` #243696, `UST` #54067, `RIA` #52167; 57: `␣Austria` #1, `A` #10832, `ustria` #9, `␣a` #207387, `a` #183553, `␣A` #1982, `UST` #427, `RIA` #4145.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.43; 40: 0.58; 57: 0.77.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Austria` 1.00 | ★ `␣Austria` 1.00 | ★ `␣Austria` 1.00 | ★ `␣Austria` 1.00 | ★ `␣Austria` 1.00 | ★ `␣Austria` 1.00 |
| 2 | `␣Austrian` 0.66 | `␣Austrian` 0.74 | `␣Austrian` 0.64 | `␣Austrian` 0.91 | `␣Austrian` 0.88 | `␣Austrian` 0.68 |
| 3 | `奥地利` *Austria* 0.61 | `奥地利` *Austria* 0.67 | `奥地利` *Austria* 0.61 | `␣Vienna` 0.87 | `␣Vienna` 0.76 | `奥地利` *Austria* 0.64 |
| 4 | `␣Österreich` 0.57 | `␣Österreich` 0.65 | `␣Österreich` 0.50 | `␣Germany` 0.84 | `␣Österreich` 0.76 | `␣Österreich` 0.59 |
| 5 | `␣österreich` 0.57 | `␣österreich` 0.61 | `␣Aust` 0.50 | `␣Switzerland` 0.81 | `␣Germany` 0.70 | `␣Australia` 0.52 |
| 6 | `␣Salzburg` 0.54 | `␣Vienna` 0.59 | `␣österreich` 0.43 | `␣Czech` 0.80 | `␣Czech` 0.69 | `␣Aust` 0.52 |
| 7 | `␣Vienna` 0.54 | `维也纳` *Vienna* 0.57 | `␣Vienna` 0.41 | `␣Hungary` 0.78 | `␣Hungary` 0.69 | ★ `ustria` 0.51 |
| 8 | `维也纳` *Vienna* 0.53 | `␣Wien` 0.53 | `␣aust` 0.41 | `␣German` 0.78 | `␣Switzerland` 0.67 | `␣Germany` 0.51 |
| 9 | `␣Wien` 0.49 | `␣Salzburg` 0.52 | ★ `ustria` 0.41 | `␣Franz` 0.78 | `␣Slovakia` 0.66 | `␣Vienna` 0.50 |
| 10 | `␣Wiener` 0.48 | `␣Wiener` 0.51 | `维也纳` *Vienna* 0.37 | `␣Munich` 0.78 | ★ `ustria` 0.66 | `␣Hungary` 0.48 |
| 11 | `␣Slovakia` 0.45 | ★ `ustria` 0.50 | `␣Áo` 0.37 | `␣Wiener` 0.77 | `奥地利` *Austria* 0.66 | `␣österreich` 0.46 |
| 12 | `␣Hungary` 0.42 | `␣Aust` 0.49 | `␣Wien` 0.34 | `␣Salzburg` 0.77 | `␣Salzburg` 0.66 | `␣Switzerland` 0.44 |
| 13 | `␣Bratis` 0.40 | `␣Hungary` 0.46 | `␣Wiener` 0.31 | `␣Reich` 0.76 | `␣Aust` 0.66 | `␣Slovenia` 0.44 |
| 14 | ★ `ustria` 0.40 | `␣Czech` 0.46 | `␣Austin` 0.30 | `␣Aust` 0.76 | `␣Croatia` 0.64 | `␣Italy` 0.44 |
| 15 | `␣Czech` 0.39 | `␣Slovakia` 0.45 | `␣Salzburg` 0.28 | `␣Deutsche` 0.76 | `␣Slovenia` 0.63 | `␣Belgium` 0.43 |
| 16 | `␣QString` 0.39 | `␣QString` 0.43 | `Austin` 0.28 | `␣von` 0.75 | `␣österreich` 0.63 | `␣Slovakia` 0.43 |
| 17 | `␣Slovak` 0.39 | `␣Bratis` 0.43 | `␣austr` 0.27 | `␣Belgium` 0.75 | `␣Wien` 0.63 | `Australia` 0.42 |
| 18 | `␣Bosnia` 0.38 | `␣Áo` 0.43 | `sterreich` 0.27 | `␣Prague` 0.75 | `␣Wiener` 0.62 | `␣France` 0.42 |
| 19 | `␣Áo` 0.38 | `sterreich` 0.42 | `อสเตร` 0.26 | `␣Slovakia` 0.75 | `␣Belgium` 0.61 | `␣Croatia` 0.41 |
| 20 | `␣QStringList` 0.37 | `␣aust` 0.42 | `␣Slovakia` 0.26 | `␣Klaus` 0.75 | `␣Europe` 0.61 | `␣Sweden` 0.41 |

### America (country, 18 controls)

Harness token `␣America` (id 4994). Own-spelling pieces: `␣America`, `America`, `␣america`, `amer`, `ica`, `␣AM`, `ERICA`, `AM`.
Rule G ranks of the own pieces — 24: `␣America` #1, `America` #4, `␣america` #8, `amer` #382, `ica` #23098, `␣AM` #1356, `ERICA` #9675, `AM` #15408; 40: `␣America` #1, `America` #5, `␣america` #6, `amer` #80, `ica` #29224, `␣AM` #1010, `ERICA` #614, `AM` #27639; 57: `␣America` #1, `America` #2, `␣america` #3, `amer` #75, `ica` #1546, `␣AM` #138, `ERICA` #119, `AM` #215.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.50; 40: 0.65; 57: 0.82.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣America` 1.00 | ★ `␣America` 1.00 | ★ `␣America` 1.00 | ★ `␣America` 1.00 | ★ `␣America` 1.00 | ★ `␣America` 1.00 |
| 2 | `␣Americans` 0.67 | `␣Americans` 0.71 | ★ `America` 0.76 | `␣American` 0.90 | `␣American` 0.86 | ★ `America` 0.80 |
| 3 | `␣American` 0.63 | `␣American` 0.70 | ★ `␣america` 0.62 | `␣Americans` 0.88 | `␣Americans` 0.83 | ★ `␣america` 0.68 |
| 4 | ★ `America` 0.60 | `␣Amerika` 0.66 | `␣Amerika` 0.61 | `␣US` 0.84 | `␣USA` 0.78 | `␣Amerika` 0.68 |
| 5 | `␣Amerika` 0.57 | ★ `America` 0.66 | `␣American` 0.58 | `␣Washington` 0.83 | `␣US` 0.76 | `␣American` 0.62 |
| 6 | `␣Americana` 0.54 | ★ `␣america` 0.63 | `␣Америки` *of America (Russian)* 0.57 | `␣New` 0.83 | `␣Amerika` 0.75 | `␣Америки` *of America (Russian)* 0.60 |
| 7 | `␣Madison` 0.53 | `␣Америки` *of America (Russian)* 0.60 | `アメリカ` *America (Japanese)* 0.56 | `␣USA` 0.82 | `␣Amer` 0.73 | `アメリカ` *America (Japanese)* 0.60 |
| 8 | ★ `␣america` 0.51 | `是美国` *is the USA* 0.59 | `␣Americans` 0.54 | `␣President` 0.82 | `␣United` 0.73 | `␣Americans` 0.59 |
| 9 | `␣Yankee` 0.50 | `アメリカ` *America (Japanese)* 0.57 | `␣Амер` *start of "America" (Russian)* 0.53 | `␣Amer` 0.81 | ★ `␣america` 0.73 | `␣América` 0.58 |
| 10 | `␣Florida` 0.49 | `␣Амери` *start of "America" (Russian)* 0.57 | `␣американ` *start of "American" (Russian)* 0.52 | `␣World` 0.81 | `␣Americas` 0.71 | `␣미국` *USA (Korean)* 0.57 |
| 11 | `␣Washington` 0.49 | `␣Amer` 0.57 | `␣América` 0.52 | `␣Great` 0.81 | `␣american` 0.70 | `美国的` *the USA's* 0.56 |
| 12 | `␣Americas` 0.48 | `␣американ` *start of "American" (Russian)* 0.57 | `美國` *USA (traditional)* 0.51 | `␣National` 0.81 | ★ `America` 0.68 | `美國` *USA (traditional)* 0.56 |
| 13 | `␣Амери` *start of "America" (Russian)* 0.48 | `␣Амер` *start of "America" (Russian)* 0.56 | `␣미국` *USA (Korean)* 0.51 | `␣U` 0.81 | `␣Washington` 0.67 | `␣آمریکا` *America (Persian)* 0.56 |
| 14 | `␣Columbus` 0.48 | `美國` *USA (traditional)* 0.56 | `美国` *USA* 0.50 | `␣Europe` 0.80 | `␣U` 0.65 | `␣Амер` *start of "America" (Russian)* 0.55 |
| 15 | `␣Americ` 0.48 | `␣USA` 0.56 | `美国的` *the USA's* 0.50 | `␣Big` 0.80 | `-American` 0.64 | `美国` *USA* 0.54 |
| 16 | `␣dollars` 0.48 | `-American` 0.56 | `American` 0.50 | `␣United` 0.80 | `␣americ` 0.64 | `␣أمريكا` *America (Arabic)* 0.54 |
| 17 | `␣California` 0.48 | `␣american` 0.56 | `␣Амери` *start of "America" (Russian)* 0.49 | `␣Bill` 0.80 | `␣Americana` 0.63 | `-Americ` 0.53 |
| 18 | `␣Америки` *of America (Russian)* 0.47 | `美国的` *the USA's* 0.55 | `␣أمريكا` *America (Arabic)* 0.48 | `␣West` 0.80 | `␣nation` 0.63 | `อเมริกา` *America (Thai)* 0.53 |
| 19 | `␣Midwest` 0.47 | `␣amerikanischen` 0.55 | `␣آمریکا` *America (Persian)* 0.48 | `␣North` 0.80 | `␣Europe` 0.62 | `␣Americas` 0.53 |
| 20 | `␣Yankees` 0.47 | `␣미국` *USA (Korean)* 0.54 | `อเมริกา` *America (Thai)* 0.48 | `␣George` 0.80 | `␣National` 0.62 | `Amérique` 0.51 |

### India (country, 18 controls)

Harness token `␣India` (id 6535). Own-spelling pieces: `␣India`, `India`, `␣india`, `ind`, `ia`, `␣IND`, `IA`, `IND`.
Rule G ranks of the own pieces — 24: `␣India` #1, `India` #5, `␣india` #4, `ind` #151, `ia` #3677, `␣IND` #44, `IA` #9618, `IND` #120; 40: `␣India` #1, `India` #5, `␣india` #3, `ind` #244, `ia` #9973, `␣IND` #92, `IA` #15253, `IND` #145; 57: `␣India` #1, `India` #2, `␣india` #5, `ind` #116, `ia` #13406, `␣IND` #37, `IA` #1788, `IND` #55.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.48; 40: 0.63; 57: 0.78.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣India` 1.00 | ★ `␣India` 1.00 | ★ `␣India` 1.00 | ★ `␣India` 1.00 | ★ `␣India` 1.00 | ★ `␣India` 1.00 |
| 2 | `␣Indian` 0.78 | `␣Indian` 0.80 | ★ `India` 0.81 | `␣Indian` 0.92 | `␣Indian` 0.89 | ★ `India` 0.84 |
| 3 | `印度` *India* 0.66 | ★ `␣india` 0.74 | `印度` *India* 0.74 | `␣Asia` 0.84 | ★ `␣india` 0.79 | ★ `␣india` 0.72 |
| 4 | ★ `␣india` 0.65 | `印度` *India* 0.73 | `␣Indian` 0.69 | `␣China` 0.83 | `␣Indians` 0.78 | `印度` *India* 0.70 |
| 5 | ★ `India` 0.64 | ★ `India` 0.72 | ★ `␣india` 0.69 | `␣Raj` 0.83 | ★ `India` 0.74 | `␣Indian` 0.69 |
| 6 | `Indian` 0.63 | `印度的` *India's* 0.70 | `␣Индии` *of India (Russian)* 0.68 | `␣Indians` 0.82 | `␣Asia` 0.69 | `␣Индии` *of India (Russian)* 0.69 |
| 7 | `␣Raj` 0.58 | `␣Индии` *of India (Russian)* 0.68 | `印度的` *India's* 0.67 | `␣South` 0.80 | `␣Pakistan` 0.69 | `印度的` *India's* 0.67 |
| 8 | `␣Indians` 0.58 | `␣Indians` 0.68 | `Indian` 0.63 | `␣Ind` 0.80 | `␣Raj` 0.67 | `␣भारत` *India, Bharat (Hindi)* 0.62 |
| 9 | `␣Hindu` 0.57 | `อินเดีย` *India (Thai)* 0.67 | `อินเดีย` *India (Thai)* 0.63 | `␣East` 0.79 | `␣Delhi` 0.67 | `อินเดีย` *India (Thai)* 0.62 |
| 10 | `印度的` *India's* 0.56 | `Indian` 0.67 | `␣Indians` 0.60 | `␣Mah` 0.79 | `␣Hindu` 0.66 | `␣Indians` 0.60 |
| 11 | `␣Delhi` 0.55 | `␣indian` 0.63 | `␣อินเดีย` *India (Thai)* 0.57 | `␣Africa` 0.78 | `␣Indonesia` 0.66 | `␣อินเดีย` *India (Thai)* 0.57 |
| 12 | `␣indian` 0.55 | `インド` *India (Japanese)* 0.63 | `␣indian` 0.55 | `␣National` 0.78 | `␣China` 0.66 | `Indian` 0.57 |
| 13 | `␣Indi` 0.54 | `␣Indien` 0.62 | `インド` *India (Japanese)* 0.55 | `␣West` 0.78 | `␣indian` 0.65 | `␣Indien` 0.56 |
| 14 | `␣Kumar` 0.52 | `␣Bhar` 0.62 | `␣Indien` 0.54 | `␣U` 0.78 | `␣Bhar` 0.64 | `インド` *India (Japanese)* 0.54 |
| 15 | `␣Bengal` 0.51 | `␣Ấn` 0.61 | `␣Ấn` 0.50 | `␣New` 0.78 | `␣Hindi` 0.64 | `␣Indonesia` 0.53 |
| 16 | `␣Krishna` 0.51 | `␣Hindu` 0.59 | `␣भारत` *India, Bharat (Hindi)* 0.49 | `␣World` 0.78 | `Indian` 0.64 | `␣indian` 0.49 |
| 17 | `␣Hindi` 0.50 | `␣Delhi` 0.59 | `␣Índ` 0.45 | `␣country` 0.78 | `␣Bengal` 0.64 | `␣Ấn` 0.49 |
| 18 | `␣Индии` *of India (Russian)* 0.50 | `␣Hindi` 0.58 | `␣인도` *India (Korean)* 0.42 | `␣Mar` 0.78 | `␣Indien` 0.63 | `␣China` 0.48 |
| 19 | `␣bh` 0.50 | `␣Krishna` 0.58 | `␣الهند` *India (Arabic)* 0.42 | `␣May` 0.77 | `␣भारत` *India, Bharat (Hindi)* 0.63 | `␣Pakistan` 0.47 |
| 20 | `อินเดีย` *India (Thai)* 0.49 | `␣อินเดีย` *India (Thai)* 0.57 | `␣₹` 0.42 | `␣North` 0.77 | `印度的` *India's* 0.63 | `␣Delhi` 0.45 |

### Greece (country, 18 controls)

Harness token `␣Greece` (id 23655). Own-spelling pieces: `␣Greece`, `G`, `reece`, `␣g`, `gree`, `ce`, `␣G`, `REE`, `CE`, `GREE`.
Rule G ranks of the own pieces — 24: `␣Greece` #1, `G` #244239, `reece` #42, `␣g` #235069, `gree` #565, `ce` #230699, `␣G` #195751, `REE` #46900, `CE` #228333, `GREE` #30; 40: `␣Greece` #1, `G` #233215, `reece` #45, `␣g` #126358, `gree` #55, `ce` #218866, `␣G` #39121, `REE` #629, `CE` #202463, `GREE` #21; 57: `␣Greece` #1, `G` #2284, `reece` #39, `␣g` #1922, `gree` #29, `ce` #96815, `␣G` #1291, `REE` #1067, `CE` #161683, `GREE` #17.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.49; 40: 0.64; 57: 0.79.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Greece` 1.00 | ★ `␣Greece` 1.00 | ★ `␣Greece` 1.00 | ★ `␣Greece` 1.00 | ★ `␣Greece` 1.00 | ★ `␣Greece` 1.00 |
| 2 | `␣Greek` 0.71 | `␣Greek` 0.76 | `希腊` *Greece* 0.69 | `␣Greek` 0.88 | `␣Greek` 0.84 | `␣Grecia` 0.70 |
| 3 | `␣Greeks` 0.69 | `␣Grecia` 0.75 | `␣Greek` 0.68 | `␣Athens` 0.86 | `␣Greeks` 0.80 | `␣Griechenland` 0.68 |
| 4 | `␣Grecia` 0.69 | `希臘` *Greece (traditional)* 0.75 | `␣Grecia` 0.67 | `␣Greeks` 0.78 | `␣Athens` 0.74 | `␣Greek` 0.67 |
| 5 | `希臘` *Greece (traditional)* 0.67 | `␣Greeks` 0.74 | `␣Greeks` 0.65 | `␣Cyprus` 0.78 | `希臘` *Greece (traditional)* 0.74 | `␣Greeks` 0.65 |
| 6 | `␣Athens` 0.66 | `希腊` *Greece* 0.71 | `␣Griechenland` 0.65 | `␣Europe` 0.77 | `␣Grecia` 0.73 | `希腊` *Greece* 0.64 |
| 7 | `␣اليون` *start of "Greece" (Arabic)* 0.65 | `␣grec` 0.68 | `希臘` *Greece (traditional)* 0.62 | `␣Italy` 0.77 | `␣Cyprus` 0.68 | `希臘` *Greece (traditional)* 0.61 |
| 8 | `古希腊` *ancient Greece* 0.64 | `古希腊` *ancient Greece* 0.68 | `Greek` 0.62 | `␣Spain` 0.77 | `␣Macedonia` 0.65 | `Greek` 0.57 |
| 9 | `␣grec` 0.64 | `␣اليون` *start of "Greece" (Arabic)* 0.67 | `␣grec` 0.57 | `␣Macedonia` 0.76 | `␣Grec` 0.65 | `␣Гре` *Gre- (Russian)* 0.55 |
| 10 | `␣Griechenland` 0.63 | `␣Griechenland` 0.67 | `␣Гре` *Gre- (Russian)* 0.56 | `␣Turkey` 0.76 | `␣Ελλάδα` *Greece (Greek)* 0.64 | `␣Ελλάδα` *Greece (Greek)* 0.54 |
| 11 | `希腊` *Greece* 0.63 | `␣Athens` 0.65 | `␣Griechen` 0.55 | `␣Albania` 0.75 | `␣Bulgaria` 0.64 | `␣Griechen` 0.54 |
| 12 | `雅典` *Athens* 0.61 | `␣Grec` 0.65 | `␣Grec` 0.54 | `␣Mediterranean` 0.75 | `␣Griechenland` 0.64 | `␣Grec` 0.52 |
| 13 | `␣Griechen` 0.59 | `␣그리스` *Greece (Korean)* 0.65 | `古希腊` *ancient Greece* 0.54 | `␣Athen` 0.75 | `␣Mediterranean` 0.64 | `␣그리스` *Greece (Korean)* 0.51 |
| 14 | `ギリ` *start of "Greece" (Japanese)* 0.59 | `Greek` 0.64 | `␣그리스` *Greece (Korean)* 0.54 | `␣Bulgaria` 0.75 | `␣Italy` 0.64 | `␣Athens` 0.51 |
| 15 | `␣그리스` *Greece (Korean)* 0.56 | `␣Griechen` 0.62 | `␣اليون` *start of "Greece" (Arabic)* 0.52 | `␣Egypt` 0.74 | `␣Athen` 0.63 | `␣grec` 0.51 |
| 16 | `Greek` 0.56 | `ギリ` *start of "Greece" (Japanese)* 0.61 | `␣Griech` 0.48 | `␣Rome` 0.74 | `␣Albania` 0.62 | `古希腊` *ancient Greece* 0.50 |
| 17 | `␣Гре` *Gre- (Russian)* 0.55 | `雅典` *Athens* 0.61 | ★ `GREE` 0.48 | `␣Homer` 0.74 | `␣Croatia` 0.62 | `␣اليون` *start of "Greece" (Arabic)* 0.49 |
| 18 | `␣Athen` 0.54 | `␣Гре` *Gre- (Russian)* 0.60 | `ギリ` *start of "Greece" (Japanese)* 0.47 | `␣Apollo` 0.73 | `␣Europe` 0.61 | `␣Italy` 0.48 |
| 19 | `␣Griech` 0.54 | `␣Athen` 0.58 | `␣гр` 0.46 | `␣Hungary` 0.73 | `␣그리스` *Greece (Korean)* 0.60 | `␣Ελλά` *start of "Greece" (Greek)* 0.45 |
| 20 | `␣Grec` 0.51 | `␣Griech` 0.56 | `␣гре` *gre- (Russian)* 0.45 | `␣Bosnia` 0.73 | `␣Romania` 0.60 | `␣Spain` 0.45 |

### Mexico (country, 18 controls)

Harness token `␣Mexico` (id 11920). Own-spelling pieces: `␣Mexico`, `Mexico`, `␣mexico`, `m`, `ex`, `ico`, `␣M`, `EX`, `ICO`, `M`.
Rule G ranks of the own pieces — 24: `␣Mexico` #1, `Mexico` #3, `␣mexico` #28, `m` #15549, `ex` #67539, `ico` #213832, `␣M` #5612, `EX` #26720, `ICO` #205823, `M` #20792; 40: `␣Mexico` #1, `Mexico` #5, `␣mexico` #20, `m` #3098, `ex` #4231, `ico` #37630, `␣M` #1784, `EX` #4767, `ICO` #173136, `M` #8901; 57: `␣Mexico` #1, `Mexico` #2, `␣mexico` #12, `m` #29704, `ex` #3264, `ico` #15752, `␣M` #1228, `EX` #1608, `ICO` #60569, `M` #5221.
Dropped by the 10% rule (of 248077 tokens) — 24: 18; 40: 18; 57: 18. Length of the query surviving — 24: 0.43; 40: 0.55; 57: 0.78.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Mexico` 1.00 | ★ `␣Mexico` 1.00 | ★ `␣Mexico` 1.00 | ★ `␣Mexico` 1.00 | ★ `␣Mexico` 1.00 | ★ `␣Mexico` 1.00 |
| 2 | `␣Mexican` 0.70 | `␣Mexican` 0.69 | ★ `Mexico` 0.77 | `␣Mexican` 0.91 | `␣Mexican` 0.86 | ★ `Mexico` 0.81 |
| 3 | ★ `Mexico` 0.58 | `␣México` 0.64 | `墨西哥` *Mexico* 0.69 | `␣Spain` 0.80 | `␣México` 0.76 | `␣México` 0.74 |
| 4 | `墨西哥` *Mexico* 0.56 | `␣Mex` 0.63 | `␣México` 0.66 | `␣Los` 0.79 | `␣Mex` 0.72 | `墨西哥` *Mexico* 0.68 |
| 5 | `␣Mex` 0.55 | ★ `Mexico` 0.62 | `␣Mexican` 0.64 | `␣Spanish` 0.78 | `␣Mexicans` 0.71 | `␣Mexican` 0.68 |
| 6 | `␣멕시코` *Mexico (Korean)* 0.55 | `␣mex` 0.62 | `Mex` 0.60 | `␣San` 0.78 | `␣mex` 0.67 | `␣멕시코` *Mexico (Korean)* 0.63 |
| 7 | `␣México` 0.55 | `墨西哥` *Mexico* 0.62 | `␣Mex` 0.60 | `␣California` 0.77 | ★ `Mexico` 0.67 | ★ `␣mexico` 0.61 |
| 8 | `Mex` 0.55 | `␣멕시코` *Mexico (Korean)* 0.58 | `␣멕시코` *Mexico (Korean)* 0.59 | `␣Canada` 0.77 | `␣Spain` 0.66 | `␣Mex` 0.60 |
| 9 | `␣MX` 0.53 | `Mex` 0.57 | `␣mex` 0.57 | `␣Carlos` 0.76 | ★ `␣mexico` 0.64 | `␣Mexicans` 0.59 |
| 10 | `␣mex` 0.52 | `␣Mexicans` 0.55 | `␣Mexicans` 0.56 | `␣Brazil` 0.76 | `␣Guatemala` 0.64 | `Mex` 0.57 |
| 11 | `␣mexicano` 0.51 | `␣MX` 0.54 | `␣MX` 0.55 | `␣USA` 0.76 | `␣Brazil` 0.63 | `␣Мекси` *start of "Mexico" (Russian)* 0.57 |
| 12 | `␣Mexicans` 0.51 | `mx` 0.54 | ★ `␣mexico` 0.54 | `␣Costa` 0.76 | `␣Spanish` 0.62 | `␣mex` 0.53 |
| 13 | `(mx` 0.50 | `␣mx` 0.53 | `␣mx` 0.53 | `␣Rio` 0.75 | `␣멕시코` *Mexico (Korean)* 0.60 | `␣mexicana` 0.53 |
| 14 | `MX` 0.50 | `␣mexicano` 0.53 | `␣mexicano` 0.51 | `␣Las` 0.75 | `␣Colombia` 0.60 | `␣mexicanos` 0.52 |
| 15 | `␣mx` 0.48 | `.mx` 0.51 | `MX` 0.51 | `␣World` 0.75 | `␣Peru` 0.59 | `멕시코` *Mexico (Korean)* 0.52 |
| 16 | `␣mexicana` 0.47 | `(mx` 0.51 | `␣Мекси` *start of "Mexico" (Russian)* 0.51 | `␣American` 0.75 | `␣MX` 0.59 | `␣mexicano` 0.52 |
| 17 | `.mx` 0.46 | `MX` 0.51 | `mx` 0.51 | `␣Juan` 0.75 | `␣Cuba` 0.59 | `␣MX` 0.51 |
| 18 | `␣mexicanos` 0.46 | `␣mexicana` 0.50 | `␣mexicanos` 0.50 | `␣Cuba` 0.75 | `␣Rio` 0.59 | `_mex` 0.48 |
| 19 | `mx` 0.44 | `␣mexicanos` 0.50 | `(mx` 0.49 | `␣Latin` 0.75 | `␣Hispanic` 0.59 | `␣mx` 0.48 |
| 20 | `_mex` 0.44 | ★ `␣mexico` 0.50 | `␣mexicana` 0.49 | `␣America` 0.75 | `␣mexicana` 0.58 | `(mx` 0.46 |

### Toronto (city, 21 controls)

Harness token `␣Toronto` (id 14211). Own-spelling pieces: `␣Toronto`, `Toronto`, `␣tor`, `onto`, `tor`, `␣TOR`, `ON`, `TO`, `TOR`.
Rule G ranks of the own pieces — 24: `␣Toronto` #1, `Toronto` #2, `␣tor` #18385, `onto` #58317, `tor` #46238, `␣TOR` #84, `ON` #38865, `TO` #10543, `TOR` #625; 40: `␣Toronto` #1, `Toronto` #2, `␣tor` #92, `onto` #2071, `tor` #59, `␣TOR` #34, `ON` #670, `TO` #458, `TOR` #52; 57: `␣Toronto` #1, `Toronto` #2, `␣tor` #16, `onto` #775, `tor` #17, `␣TOR` #4, `ON` #16539, `TO` #179, `TOR` #6.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.44; 40: 0.51; 57: 0.73.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Toronto` 1.00 | ★ `␣Toronto` 1.00 | ★ `␣Toronto` 1.00 | ★ `␣Toronto` 1.00 | ★ `␣Toronto` 1.00 | ★ `␣Toronto` 1.00 |
| 2 | ★ `Toronto` 0.58 | ★ `Toronto` 0.65 | ★ `Toronto` 0.74 | `␣Ottawa` 0.85 | `␣Montreal` 0.76 | ★ `Toronto` 0.82 |
| 3 | `␣Ontario` 0.56 | `␣Ontario` 0.53 | `多伦多` *Toronto* 0.48 | `␣Ontario` 0.85 | `␣Ottawa` 0.76 | `多伦多` *Toronto* 0.57 |
| 4 | `␣Quebec` 0.48 | `多伦多` *Toronto* 0.51 | ★ `␣TOR` 0.43 | `␣Canada` 0.84 | ★ `Toronto` 0.75 | `␣Montreal` 0.53 |
| 5 | `␣canada` 0.48 | `␣Montreal` 0.45 | `␣Тор` *Tor- (Russian)* 0.42 | `␣Montreal` 0.83 | `␣Ontario` 0.75 | `␣Vancouver` 0.51 |
| 6 | `多伦多` *Toronto* 0.48 | `␣Canada` 0.44 | ★ `TOR` 0.39 | `␣Canadian` 0.83 | `␣Vancouver` 0.72 | `␣Ontario` 0.51 |
| 7 | `␣Ottawa` 0.47 | `␣Quebec` 0.44 | `␣Tor` 0.39 | `␣Vancouver` 0.82 | `␣Canada` 0.71 | `␣Canada` 0.49 |
| 8 | `␣canadian` 0.47 | `␣canadian` 0.43 | `␣Ontario` 0.38 | `␣Calgary` 0.78 | `␣Winnipeg` 0.71 | `␣Ottawa` 0.49 |
| 9 | `␣Montreal` 0.47 | `␣Ottawa` 0.43 | `Tor` 0.37 | `␣Winnipeg` 0.77 | `␣Canadian` 0.71 | `␣Winnipeg` 0.48 |
| 10 | `␣Calgary` 0.46 | `カナ` *Cana- (Japanese)* 0.43 | `␣torque` 0.37 | `␣Canadians` 0.76 | `␣Edmonton` 0.66 | `␣Canadian` 0.47 |
| 11 | `カナ` *Cana- (Japanese)* 0.46 | `␣Canadian` 0.43 | `␣тор` *tor- (Russian)* 0.36 | `␣Quebec` 0.76 | `␣Calgary` 0.66 | `␣Calgary` 0.47 |
| 12 | `␣tmp` 0.45 | `␣Кана` *Cana- (Russian)* 0.42 | `␣Canada` 0.35 | `␣Chicago` 0.73 | `␣Quebec` 0.63 | `␣Edmonton` 0.46 |
| 13 | `␣캐나다` *Canada (Korean)* 0.44 | `␣canada` 0.42 | `␣tors` 0.34 | `␣Nova` 0.72 | `␣Chicago` 0.62 | `␣Tokyo` 0.43 |
| 14 | `␣Canada` 0.44 | `␣캐나다` *Canada (Korean)* 0.42 | `␣Canadian` 0.34 | `␣Sydney` 0.72 | `␣Canadians` 0.62 | `␣Montréal` 0.43 |
| 15 | `␣Кана` *Cana- (Russian)* 0.44 | `Canada` 0.42 | `扭矩` *torque* 0.34 | `␣Melbourne` 0.72 | `␣Melbourne` 0.61 | `␣Chicago` 0.43 |
| 16 | `␣Canadians` 0.42 | `␣Canadians` 0.42 | ★ `␣tor` 0.34 | `␣Edmonton` 0.72 | `␣Sydney` 0.60 | `␣Melbourne` 0.43 |
| 17 | `␣Canadian` 0.41 | `Canadian` 0.41 | ★ `tor` 0.33 | `␣City` 0.71 | `␣Detroit` 0.59 | `␣Quebec` 0.40 |
| 18 | `.ca` 0.40 | `␣Vancouver` 0.41 | `␣Torah` 0.33 | `␣Manhattan` 0.71 | `␣Boston` 0.59 | `␣London` 0.39 |
| 19 | `␣кана` *cana- (Russian)* 0.40 | `␣Kanada` 0.40 | `␣torch` 0.32 | `␣Victoria` 0.71 | `␣London` 0.57 | `␣Boston` 0.39 |
| 20 | `Canada` 0.39 | `␣кана` *cana- (Russian)* 0.40 | `␣캐나다` *Canada (Korean)* 0.32 | `␣Boston` 0.71 | `␣Montréal` 0.56 | `␣Detroit` 0.39 |

### Berlin (city, 21 controls)

Harness token `␣Berlin` (id 19241). Own-spelling pieces: `␣Berlin`, `Berlin`, `␣berlin`, `ber`, `lin`, `␣BER`, `LIN`, `BER`.
Rule G ranks of the own pieces — 24: `␣Berlin` #1, `Berlin` #2, `␣berlin` #7, `ber` #1392, `lin` #83832, `␣BER` #472, `LIN` #43502, `BER` #1714; 40: `␣Berlin` #1, `Berlin` #2, `␣berlin` #5, `ber` #303, `lin` #21730, `␣BER` #77, `LIN` #6153, `BER` #139; 57: `␣Berlin` #1, `Berlin` #2, `␣berlin` #5, `ber` #18, `lin` #9291, `␣BER` #9, `LIN` #2558, `BER` #13.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.41; 40: 0.53; 57: 0.77.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Berlin` 1.00 | ★ `␣Berlin` 1.00 | ★ `␣Berlin` 1.00 | ★ `␣Berlin` 1.00 | ★ `␣Berlin` 1.00 | ★ `␣Berlin` 1.00 |
| 2 | ★ `Berlin` 0.58 | ★ `Berlin` 0.69 | ★ `Berlin` 0.79 | `␣Germany` 0.85 | `␣Berliner` 0.77 | ★ `Berlin` 0.84 |
| 3 | `柏林` *Berlin* 0.57 | `柏林` *Berlin* 0.64 | `柏林` *Berlin* 0.65 | `␣German` 0.84 | ★ `Berlin` 0.74 | `柏林` *Berlin* 0.67 |
| 4 | `␣Berliner` 0.56 | `␣Berliner` 0.63 | `␣Berlino` 0.57 | `␣Munich` 0.82 | ★ `␣berlin` 0.70 | `␣Berlino` 0.64 |
| 5 | `␣Leipzig` 0.49 | ★ `␣berlin` 0.55 | ★ `␣berlin` 0.57 | `␣Frankfurt` 0.81 | `␣Frankfurt` 0.69 | ★ `␣berlin` 0.63 |
| 6 | `␣German` 0.47 | `␣Berlino` 0.54 | `␣Berliner` 0.55 | `␣Germans` 0.80 | `␣Leipzig` 0.68 | `␣Berliner` 0.62 |
| 7 | ★ `␣berlin` 0.46 | `␣Berl` 0.47 | `␣Бер` *Ber- (Russian)* 0.50 | `␣Vienna` 0.80 | `␣Munich` 0.68 | `␣Berl` 0.52 |
| 8 | `在德国` *in Germany* 0.46 | `␣Leipzig` 0.46 | `␣Berl` 0.48 | `␣Hamburg` 0.79 | `␣Germany` 0.67 | `␣Beijing` 0.49 |
| 9 | `德国` *Germany* 0.45 | `德國` *Germany (traditional)* 0.42 | ★ `␣BER` 0.47 | `␣Leipzig` 0.79 | `␣Berl` 0.67 | `␣London` 0.47 |
| 10 | `␣Frankfurt` 0.45 | `␣독일` *Germany (Korean)* 0.42 | `_ber` 0.40 | `␣Reich` 0.79 | `␣Vienna` 0.65 | `␣Germany` 0.45 |
| 11 | `␣немец` *start of "German" (Russian)* 0.45 | `␣немец` *start of "German" (Russian)* 0.42 | `␣Ber` 0.40 | `␣Nazi` 0.78 | `␣German` 0.65 | `␣Бер` *Ber- (Russian)* 0.45 |
| 12 | `␣Germany` 0.44 | `在德国` *in Germany* 0.42 | `Ber` 0.38 | `␣Hitler` 0.78 | `␣Hamburg` 0.65 | `北京` *Beijing* 0.45 |
| 13 | `ドイツ` *Germany (Japanese)* 0.43 | `ドイツ` *Germany (Japanese)* 0.41 | ★ `BER` 0.38 | `␣Deutsche` 0.78 | `␣Berlino` 0.63 | `␣Paris` 0.45 |
| 14 | `德國` *Germany (traditional)* 0.43 | `德国` *Germany* 0.41 | `␣бер` *ber- (Russian)* 0.38 | `␣Cologne` 0.78 | `␣Dresden` 0.62 | `␣Madrid` 0.44 |
| 15 | `␣Brandenburg` 0.42 | `␣Frankfurt` 0.41 | `␣ber` 0.37 | `␣Friedrich` 0.78 | `柏林` *Berlin* 0.62 | `␣Munich` 0.43 |
| 16 | `German` 0.42 | `เยอรม` *start of "German" (Thai)* 0.41 | `␣berl` 0.35 | `␣Brandenburg` 0.76 | `␣Cologne` 0.61 | ★ `␣BER` 0.43 |
| 17 | `␣독일` *Germany (Korean)* 0.42 | `␣ألمانيا` *Germany (Arabic)* 0.40 | `伯` *Bo-/Be- (transliteration character)* 0.35 | `␣Dresden` 0.76 | `␣Moscow` 0.61 | `␣Tokyo` 0.42 |
| 18 | `␣Germans` 0.41 | `␣Brandenburg` 0.39 | ★ `ber` 0.33 | `␣Pots` 0.76 | `␣Germans` 0.60 | `在北京` *in Beijing* 0.42 |
| 19 | `␣Hamburg` 0.41 | `␣alemán` 0.39 | `␣berries` 0.33 | `␣Berliner` 0.76 | `␣London` 0.60 | `北京的` *Beijing's* 0.41 |
| 20 | `␣ألمانيا` *Germany (Arabic)* 0.41 | `␣الألمانية` *German, fem. (Arabic)* 0.39 | `德国` *Germany* 0.32 | `␣Klaus` 0.76 | `␣Paris` 0.60 | `北京市` *Beijing city* 0.41 |

### Munich (city, 21 controls)

Harness token `␣Munich` (id 44663). Own-spelling pieces: `␣Munich`, `M`, `un`, `ich`, `␣mun`, `mun`, `␣MUN`, `ICH`, `UN`.
Rule G ranks of the own pieces — 24: `␣Munich` #1, `M` #154939, `un` #118100, `ich` #25331, `␣mun` #2085, `mun` #3810, `␣MUN` #1245, `ICH` #169382, `UN` #139391; 40: `␣Munich` #1, `M` #27265, `un` #32440, `ich` #39426, `␣mun` #106, `mun` #169, `␣MUN` #86, `ICH` #123706, `UN` #144493; 57: `␣Munich` #1, `M` #830, `un` #12950, `ich` #75502, `␣mun` #7, `mun` #16, `␣MUN` #6, `ICH` #89727, `UN` #12487.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.43; 40: 0.56; 57: 0.83.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Munich` 1.00 | ★ `␣Munich` 1.00 | ★ `␣Munich` 1.00 | ★ `␣Munich` 1.00 | ★ `␣Munich` 1.00 | ★ `␣Munich` 1.00 |
| 2 | `␣Bav` 0.49 | `␣München` 0.56 | `␣München` 0.59 | `␣Germany` 0.84 | `␣München` 0.77 | `␣München` 0.70 |
| 3 | `␣Bayern` 0.47 | `慕尼黑` *Munich* 0.55 | `慕尼黑` *Munich* 0.58 | `␣German` 0.82 | `␣Bayern` 0.70 | `慕尼黑` *Munich* 0.62 |
| 4 | `慕尼黑` *Munich* 0.45 | `␣Bayern` 0.47 | `␣Mün` 0.43 | `␣Berlin` 0.82 | `␣Bav` 0.69 | `␣Mün` 0.46 |
| 5 | `␣München` 0.43 | `␣Bav` 0.45 | `慕尼` *start of "Munich"* 0.39 | `␣Vienna` 0.82 | `␣Berlin` 0.68 | `慕尼` *start of "Munich"* 0.45 |
| 6 | `␣Germany` 0.39 | `␣Mün` 0.43 | ★ `␣MUN` 0.34 | `␣Bav` 0.81 | `␣Frankfurt` 0.67 | `␣Berlin` 0.43 |
| 7 | `␣Mn` 0.38 | `␣Germany` 0.36 | ★ `␣mun` 0.32 | `␣Bayern` 0.80 | `␣Vienna` 0.67 | `␣Mumbai` 0.41 |
| 8 | `␣Mün` 0.36 | `ドイツ` *Germany (Japanese)* 0.35 | `␣Mn` 0.32 | `␣Frankfurt` 0.80 | `␣Germany` 0.65 | `␣münchen` 0.41 |
| 9 | `德國` *Germany (traditional)* 0.36 | `慕尼` *start of "Munich"* 0.35 | `␣münchen` 0.31 | `␣Cologne` 0.78 | `慕尼黑` *Munich* 0.65 | `␣Bayern` 0.40 |
| 10 | `␣tedes` 0.36 | `␣Augsburg` 0.35 | `␣Mun` 0.31 | `␣Austrian` 0.78 | `␣Stuttgart` 0.65 | `␣Germany` 0.39 |
| 11 | `一汽` *FAW (car maker)* 0.34 | `␣German` 0.35 | `␣Munic` 0.30 | `␣Klaus` 0.78 | `␣German` 0.65 | `␣Stuttgart` 0.39 |
| 12 | `德国的` *Germany's* 0.34 | `德国的` *Germany's* 0.34 | `ミュ` *Mu- (Japanese)* 0.30 | `␣Austria` 0.78 | `␣Leipzig` 0.62 | `␣Vienna` 0.38 |
| 13 | `德国` *Germany* 0.34 | `德國` *Germany (traditional)* 0.34 | `␣manganese` 0.30 | `␣Reich` 0.78 | `␣Hamburg` 0.61 | `␣Bav` 0.37 |
| 14 | `␣MN` 0.34 | `␣Mn` 0.34 | `␣MN` 0.28 | `␣Ludwig` 0.78 | `␣Cologne` 0.61 | `␣Zurich` 0.36 |
| 15 | `␣german` 0.34 | `德国` *Germany* 0.34 | `␣Müller` 0.27 | `␣Deutsche` 0.77 | `␣Prague` 0.61 | `␣Prague` 0.36 |
| 16 | `␣allemand` 0.34 | `␣독일` *Germany (Korean)* 0.34 | ★ `mun` 0.27 | `␣Franz` 0.77 | `␣Germans` 0.59 | `␣Frankfurt` 0.36 |
| 17 | `␣manganese` 0.33 | `␣german` 0.34 | `␣Mü` 0.27 | `␣Germans` 0.77 | `␣Dresden` 0.59 | `␣Madrid` 0.36 |
| 18 | `ドイツ` *Germany (Japanese)* 0.33 | `เยอรม` *start of "German" (Thai)* 0.33 | `␣Bayern` 0.27 | `␣Prague` 0.77 | `␣Zurich` 0.59 | `␣Leipzig` 0.36 |
| 19 | `␣مي` 0.33 | `␣münchen` 0.33 | `锰` *manganese* 0.27 | `␣Leipzig` 0.77 | `␣Mün` 0.59 | `␣Hamburg` 0.36 |
| 20 | `␣tedesco` 0.33 | `␣Germans` 0.32 | `␣Bav` 0.27 | `␣von` 0.76 | `␣Augsburg` 0.59 | `␣Marseille` 0.35 |

### Paris (city, 21 controls)

Harness token `␣Paris` (id 11751). Own-spelling pieces: `␣Paris`, `Paris`, `␣paris`, `par`, `is`, `␣PARIS`, `PAR`, `IS`.
Rule G ranks of the own pieces — 24: `␣Paris` #1, `Paris` #12, `␣paris` #4, `par` #547, `is` #2479, `␣PARIS` #7, `PAR` #1528, `IS` #26266; 40: `␣Paris` #1, `Paris` #4, `␣paris` #3, `par` #471, `is` #2227, `␣PARIS` #6, `PAR` #330, `IS` #35137; 57: `␣Paris` #1, `Paris` #2, `␣paris` #7, `par` #90, `is` #7359, `␣PARIS` #6, `PAR` #26, `IS` #33166.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.45; 40: 0.57; 57: 0.78.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Paris` 1.00 | ★ `␣Paris` 1.00 | ★ `␣Paris` 1.00 | ★ `␣Paris` 1.00 | ★ `␣Paris` 1.00 | ★ `␣Paris` 1.00 |
| 2 | `␣France` 0.68 | `巴黎` *Paris* 0.63 | ★ `Paris` 0.80 | `␣France` 0.89 | `␣France` 0.74 | ★ `Paris` 0.84 |
| 3 | `␣French` 0.66 | ★ `␣paris` 0.63 | `巴黎` *Paris* 0.72 | `␣French` 0.88 | ★ `␣paris` 0.72 | `巴黎` *Paris* 0.76 |
| 4 | ★ `␣paris` 0.59 | ★ `Paris` 0.62 | `␣Пари` *start of "Paris" (Russian)* 0.66 | `␣Jean` 0.82 | `␣French` 0.72 | `␣París` 0.70 |
| 5 | `␣Jean` 0.56 | `␣France` 0.60 | `␣París` 0.64 | `␣Franco` 0.81 | ★ `Paris` 0.69 | `␣Пари` *start of "Paris" (Russian)* 0.70 |
| 6 | `␣Pierre` 0.54 | ★ `␣PARIS` 0.59 | ★ `␣PARIS` 0.62 | `␣Pierre` 0.81 | ★ `␣PARIS` 0.68 | ★ `␣PARIS` 0.69 |
| 7 | ★ `␣PARIS` 0.52 | `␣French` 0.58 | ★ `␣paris` 0.62 | `␣Louis` 0.80 | `␣Pierre` 0.66 | `␣باريس` *Paris (Arabic)* 0.68 |
| 8 | `␣nb` 0.52 | `␣Пари` *start of "Paris" (Russian)* 0.58 | `␣باريس` *Paris (Arabic)* 0.61 | `␣Napoleon` 0.79 | `␣Jean` 0.66 | ★ `␣paris` 0.67 |
| 9 | `巴黎` *Paris* 0.52 | `␣París` 0.56 | `␣Parigi` 0.56 | `␣Les` 0.79 | `␣London` 0.66 | `␣Parigi` 0.62 |
| 10 | `␣Jacques` 0.51 | `␣باريس` *Paris (Arabic)* 0.55 | `␣파리` *Paris (Korean)* 0.54 | `␣Versailles` 0.79 | `␣París` 0.65 | `␣파리` *Paris (Korean)* 0.58 |
| 11 | `法國` *France (traditional)* 0.51 | `␣Jean` 0.54 | `パリ` *Paris (Japanese)* 0.53 | `␣Franc` 0.79 | `␣Louis` 0.65 | `パリ` *Paris (Japanese)* 0.57 |
| 12 | ★ `Paris` 0.51 | `␣프랑스` *France (Korean)* 0.53 | `␣ปารีส` *Paris (Thai)* 0.39 | `␣Henri` 0.78 | `␣باريس` *Paris (Arabic)* 0.64 | `␣London` 0.54 |
| 13 | `法国` *France* 0.51 | `␣Pierre` 0.52 | `␣France` 0.37 | `␣Jacques` 0.78 | `␣Пари` *start of "Paris" (Russian)* 0.64 | `␣ปารีส` *Paris (Thai)* 0.50 |
| 14 | `␣ε` 0.49 | `法国` *France* 0.52 | `␣Pari` 0.37 | `␣Michel` 0.77 | `巴黎` *Paris* 0.62 | `␣France` 0.47 |
| 15 | `␣Louis` 0.49 | `法國` *France (traditional)* 0.52 | `␣French` 0.37 | `␣Notre` 0.77 | `␣Versailles` 0.62 | `␣Tokyo` 0.45 |
| 16 | `␣Versailles` 0.48 | `␣француз` *start of "French" (Russian)* 0.51 | `法国` *France* 0.35 | `␣Fran` 0.77 | `␣Jacques` 0.60 | `␣Madrid` 0.45 |
| 17 | `␣frances` 0.47 | `␣Parigi` 0.51 | `␣프랑스` *France (Korean)* 0.35 | `␣Le` 0.77 | `␣Brussels` 0.60 | `␣Berlin` 0.45 |
| 18 | `␣Philippe` 0.47 | `フランス` *France (Japanese)* 0.50 | `フランス` *France (Japanese)* 0.35 | `␣La` 0.77 | `␣Berlin` 0.60 | `郑州` *Zhengzhou* 0.43 |
| 19 | `␣Monsieur` 0.47 | `␣frances` 0.50 | `␣француз` *start of "French" (Russian)* 0.34 | `␣Europe` 0.77 | `␣Franco` 0.59 | `␣French` 0.42 |
| 20 | `␣Nb` 0.46 | `␣france` 0.48 | `␣الفرنسي` *the French (Arabic)* 0.32 | `␣Geneva` 0.76 | `␣Parigi` 0.59 | `London` 0.41 |

### Rome (city, 21 controls)

Harness token `␣Rome` (id 21047). Own-spelling pieces: `␣Rome`, `R`, `ome`, `␣`, `rome`, `␣R`, `OME`, `ROME`.
Rule G ranks of the own pieces — 24: `␣Rome` #1, `R` #87558, `ome` #11769, `␣` #104447, `rome` #84, `␣R` #2754, `OME` #15610, `ROME` #30; 40: `␣Rome` #1, `R` #41351, `ome` #1109, `␣` #15638, `rome` #36, `␣R` #592, `OME` #3411, `ROME` #22; 57: `␣Rome` #1, `R` #795, `ome` #133, `␣` #12228, `rome` #23, `␣R` #200, `OME` #195, `ROME` #16.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.53; 40: 0.70; 57: 0.88.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Rome` 1.00 | ★ `␣Rome` 1.00 | ★ `␣Rome` 1.00 | ★ `␣Rome` 1.00 | ★ `␣Rome` 1.00 | ★ `␣Rome` 1.00 |
| 2 | `␣Roma` 0.63 | `␣Romans` 0.70 | `罗马` *Rome* 0.63 | `␣Roma` 0.84 | `␣Roma` 0.80 | `␣Roma` 0.67 |
| 3 | `␣Romans` 0.61 | `␣Roma` 0.69 | `␣Roma` 0.62 | `␣Roman` 0.84 | `␣Roman` 0.79 | `罗马` *Rome* 0.62 |
| 4 | `␣Roman` 0.55 | `␣Roman` 0.68 | `␣로마` *Rome (Korean)* 0.58 | `␣Italy` 0.81 | `␣Romans` 0.75 | `␣로마` *Rome (Korean)* 0.60 |
| 5 | `␣Pompe` 0.51 | `羅馬` *Rome (traditional)* 0.64 | `羅馬` *Rome (traditional)* 0.58 | `␣Romans` 0.80 | `羅馬` *Rome (traditional)* 0.64 | `羅馬` *Rome (traditional)* 0.59 |
| 6 | `羅馬` *Rome (traditional)* 0.50 | `罗马` *Rome* 0.62 | `␣Рим` *Rome (Russian)* 0.55 | `␣Pope` 0.79 | `␣Italy` 0.64 | `␣روما` *Rome (Arabic)* 0.59 |
| 7 | `␣Italy` 0.49 | `␣로마` *Rome (Korean)* 0.61 | `␣روما` *Rome (Arabic)* 0.55 | `␣Rom` 0.76 | `␣Rom` 0.64 | `␣Рим` *Rome (Russian)* 0.58 |
| 8 | `␣Рим` *Rome (Russian)* 0.48 | `␣Рим` *Rome (Russian)* 0.60 | `␣Romans` 0.54 | `␣Pompe` 0.76 | `␣romano` 0.61 | `␣Roman` 0.57 |
| 9 | `␣Vatican` 0.47 | `␣romano` 0.59 | `␣Roman` 0.53 | `␣Europe` 0.76 | `␣Vatican` 0.60 | `␣Romans` 0.56 |
| 10 | `罗马` *Rome* 0.46 | `␣рим` *rom- (Russian)* 0.58 | `Roma` 0.51 | `␣Athens` 0.76 | `␣Romano` 0.60 | `Roma` 0.54 |
| 11 | `␣로마` *Rome (Korean)* 0.44 | `␣romana` 0.55 | `␣рим` *rom- (Russian)* 0.51 | `␣Venice` 0.75 | `␣Caesar` 0.59 | `␣рим` *rom- (Russian)* 0.51 |
| 12 | `␣Greece` 0.44 | `␣روما` *Rome (Arabic)* 0.52 | `␣romana` 0.48 | `␣Latin` 0.75 | `␣Lazio` 0.59 | `␣romana` 0.49 |
| 13 | `␣romana` 0.44 | `␣Romano` 0.51 | `␣romano` 0.47 | `␣Nero` 0.74 | `␣roman` 0.59 | `␣romano` 0.48 |
| 14 | `␣romano` 0.43 | `Roman` 0.51 | `Roman` 0.47 | `␣Caesar` 0.74 | `␣로마` *Rome (Korean)* 0.58 | `Roman` 0.47 |
| 15 | `␣рим` *rom- (Russian)* 0.43 | `Roma` 0.51 | `␣Rom` 0.45 | `␣Greece` 0.74 | `␣romana` 0.58 | `␣Rom` 0.46 |
| 16 | `␣Pope` 0.43 | `␣roman` 0.50 | ★ `ROME` 0.43 | `␣Vatican` 0.74 | `␣Рим` *Rome (Russian)* 0.58 | ★ `ROME` 0.46 |
| 17 | `␣Caesar` 0.41 | `␣Rom` 0.49 | `␣ROM` 0.42 | `␣Italian` 0.74 | `␣Athens` 0.58 | `␣Romania` 0.45 |
| 18 | `␣Romania` 0.41 | `␣Romana` 0.48 | `␣โรม` *Rome (Thai)* 0.42 | `␣Paris` 0.73 | `␣Romana` 0.56 | `␣โรม` *Rome (Thai)* 0.45 |
| 19 | `␣Romano` 0.40 | `โรม` *Rome (Thai)* 0.46 | `โรม` *Rome (Thai)* 0.42 | `␣Milan` 0.73 | `␣Pope` 0.56 | `␣Romeo` 0.45 |
| 20 | `␣Rom` 0.39 | `␣Vatican` 0.46 | `␣Romeo` 0.42 | `␣Emperor` 0.73 | `␣Italian` 0.56 | `โรม` *Rome (Thai)* 0.44 |

### Madrid (city, 21 controls)

Harness token `␣Madrid` (id 23327). Own-spelling pieces: `␣Madrid`, `Madrid`, `␣madrid`, `mad`, `rid`, `␣MAD`, `RID`, `M`, `AD`.
Rule G ranks of the own pieces — 24: `␣Madrid` #1, `Madrid` #2, `␣madrid` #3, `mad` #12732, `rid` #74592, `␣MAD` #4437, `RID` #4775, `M` #225637, `AD` #209407; 40: `␣Madrid` #1, `Madrid` #2, `␣madrid` #3, `mad` #717, `rid` #22628, `␣MAD` #1088, `RID` #3790, `M` #187491, `AD` #191597; 57: `␣Madrid` #1, `Madrid` #2, `␣madrid` #3, `mad` #47, `rid` #849, `␣MAD` #20, `RID` #919, `M` #8672, `AD` #2945.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.55; 40: 0.60; 57: 0.77.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Madrid` 1.00 | ★ `␣Madrid` 1.00 | ★ `␣Madrid` 1.00 | ★ `␣Madrid` 1.00 | ★ `␣Madrid` 1.00 | ★ `␣Madrid` 1.00 |
| 2 | ★ `Madrid` 0.65 | ★ `Madrid` 0.71 | ★ `Madrid` 0.74 | `␣Barcelona` 0.78 | ★ `Madrid` 0.73 | ★ `Madrid` 0.80 |
| 3 | ★ `␣madrid` 0.58 | ★ `␣madrid` 0.58 | ★ `␣madrid` 0.53 | `␣Spain` 0.75 | `␣Barcelona` 0.71 | `␣مدريد` *Madrid (Arabic)* 0.59 |
| 4 | `马德里` *Madrid* 0.52 | `␣مدريد` *Madrid (Arabic)* 0.54 | `马德里` *Madrid* 0.52 | `␣Spanish` 0.69 | `␣Spain` 0.66 | ★ `␣madrid` 0.59 |
| 5 | `スペイン` *Spain (Japanese)* 0.50 | `马德里` *Madrid* 0.52 | `␣مدريد` *Madrid (Arabic)* 0.51 | `␣Iber` 0.69 | ★ `␣madrid` 0.65 | `马德里` *Madrid* 0.56 |
| 6 | `␣مدريد` *Madrid (Arabic)* 0.49 | `スペイン` *Spain (Japanese)* 0.49 | `␣Spain` 0.37 | `␣Lisbon` 0.68 | `␣مدريد` *Madrid (Arabic)* 0.63 | `␣Barcelona` 0.50 |
| 7 | `␣Испании` *of Spain (Russian)* 0.46 | `␣Испании` *of Spain (Russian)* 0.46 | `西班牙` *Spain* 0.36 | `␣España` 0.66 | `␣Lisbon` 0.62 | `␣Spain` 0.49 |
| 8 | `␣Espanha` 0.45 | `西班牙` *Spain* 0.45 | `␣Madr` 0.36 | `␣Ciudad` 0.66 | `␣Spanish` 0.59 | `␣London` 0.46 |
| 9 | `␣madr` 0.44 | `山西` *Shanxi* 0.44 | `スペイン` *Spain (Japanese)* 0.36 | `␣Brussels` 0.64 | `␣Paris` 0.58 | `␣Paris` 0.45 |
| 10 | `西班牙` *Spain* 0.44 | `␣Espanha` 0.44 | `adrid` 0.35 | `␣Paris` 0.64 | `␣España` 0.58 | `␣Berlin` 0.44 |
| 11 | `太原` *Taiyuan* 0.44 | `太原` *Taiyuan* 0.44 | `Spain` 0.34 | `␣Buenos` 0.64 | `␣Brussels` 0.56 | `adrid` 0.42 |
| 12 | `Espagne` 0.44 | `Spain` 0.44 | `␣madr` 0.33 | `␣Juan` 0.63 | `␣Iber` 0.54 | `␣มาดริด` *Madrid (Thai)* 0.42 |
| 13 | `山西` *Shanxi* 0.44 | `␣Madr` 0.43 | `␣Spanish` 0.33 | `␣Santiago` 0.63 | `␣Buenos` 0.53 | `␣Moscow` 0.42 |
| 14 | `␣Valladolid` 0.43 | `␣Valladolid` 0.43 | `␣มาดริด` *Madrid (Thai)* 0.32 | `␣Pedro` 0.63 | `␣Ciudad` 0.53 | `␣Spanish` 0.41 |
| 15 | `␣espanh` 0.42 | `山西省` *Shanxi province* 0.42 | `Spanish` 0.32 | `␣Istanbul` 0.62 | `␣Santiago` 0.52 | `␣Lisbon` 0.40 |
| 16 | `␣Madr` 0.42 | `Espagne` 0.42 | `␣Spanien` 0.32 | `␣Toledo` 0.62 | `␣Sevilla` 0.52 | `␣Tokyo` 0.40 |
| 17 | `␣สเปน` *Spain (Thai)* 0.42 | `␣madr` 0.42 | `␣Испании` *of Spain (Russian)* 0.31 | `␣Rome` 0.62 | `adrid` 0.52 | `Spain` 0.40 |
| 18 | `␣Spagna` 0.42 | `␣espanh` 0.41 | `␣spagn` 0.31 | `␣Mexico` 0.62 | `太原市` *Taiyuan city* 0.52 | `␣Москва` *Moscow (Russian)* 0.39 |
| 19 | `Spain` 0.40 | `␣spagn` 0.41 | `␣España` 0.31 | `␣Portugal` 0.61 | `␣London` 0.52 | `␣España` 0.39 |
| 20 | `␣spagn` 0.40 | `␣Spanien` 0.41 | ★ `␣MAD` 0.30 | `␣Fernando` 0.61 | `␣Berlin` 0.52 | `␣서울` *Seoul (Korean)* 0.39 |

### Salzburg (city, 21 controls)

Harness token `␣Salzburg` (id 227236). Own-spelling pieces: `␣Salzburg`, `Sal`, `zburg`, `␣sal`, `sal`, `␣SAL`, `Z`, `BUR`, `G`, `S`, `AL`.
Rule G ranks of the own pieces — 24: `␣Salzburg` #1, `Sal` #191476, `zburg` #10, `␣sal` #30045, `sal` #27664, `␣SAL` #647, `Z` #239464, `BUR` #135583, `G` #244160, `S` #241245, `AL` #237858; 40: `␣Salzburg` #1, `Sal` #3949, `zburg` #23, `␣sal` #259, `sal` #162, `␣SAL` #183, `Z` #241520, `BUR` #122007, `G` #245944, `S` #246128, `AL` #241744; 57: `␣Salzburg` #1, `Sal` #3, `zburg` #127, `␣sal` #7, `sal` #9, `␣SAL` #6, `Z` #178789, `BUR` #120452, `G` #217039, `S` #72908, `AL` #79111.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.63; 40: 0.73; 57: 0.92.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Salzburg` 1.00 | ★ `␣Salzburg` 1.00 | ★ `␣Salzburg` 1.00 | ★ `␣Salzburg` 1.00 | ★ `␣Salzburg` 1.00 | ★ `␣Salzburg` 1.00 |
| 2 | `␣Salz` 0.54 | `␣Salz` 0.53 | `␣Salz` 0.48 | `␣Austrian` 0.78 | `␣Austrian` 0.66 | `␣Salz` 0.50 |
| 3 | `␣Austria` 0.49 | `␣Vienna` 0.43 | ★ `Sal` 0.37 | `␣Austria` 0.77 | `␣Austria` 0.66 | `␣Sal` 0.37 |
| 4 | `␣Austrian` 0.48 | `␣Austrian` 0.42 | `_sal` 0.36 | `␣Vienna` 0.75 | `␣Vienna` 0.64 | ★ `Sal` 0.36 |
| 5 | `␣Vienna` 0.46 | `␣Austria` 0.42 | `␣Sal` 0.36 | `␣Salz` 0.74 | `␣Salz` 0.63 | ★ `␣SAL` 0.36 |
| 6 | `␣Österreich` 0.45 | `奥地利` *Austria* 0.42 | ★ `␣SAL` 0.35 | `␣Wiener` 0.70 | `␣Österreich` 0.61 | `_sal` 0.35 |
| 7 | `奥地利` *Austria* 0.43 | `␣Österreich` 0.41 | ★ `␣sal` 0.34 | `␣Österreich` 0.69 | `␣Wien` 0.59 | `␣Austria` 0.35 |
| 8 | `␣Bratis` 0.41 | `␣Colorado` 0.37 | `.sal` 0.34 | `␣Munich` 0.69 | `␣Prague` 0.55 | `␣Salt` 0.34 |
| 9 | `␣österreich` 0.38 | `␣Wien` 0.37 | ★ `sal` 0.34 | `␣Switzerland` 0.67 | `␣Munich` 0.55 | `.sal` 0.34 |
| 10 | ★ `zburg` 0.38 | `␣österreich` 0.36 | `萨尔` *Sal- (transliteration)* 0.33 | `␣Prague` 0.66 | `␣Wiener` 0.54 | ★ `␣sal` 0.34 |
| 11 | `␣Wiener` 0.38 | `维也纳` *Vienna* 0.35 | `␣saline` 0.32 | `␣Freiburg` 0.66 | `奥地利` *Austria* 0.53 | ★ `sal` 0.33 |
| 12 | `␣Alpen` 0.38 | `␣Prague` 0.32 | `␣Salt` 0.31 | `␣Wien` 0.65 | `␣Inns` 0.53 | `␣Vienna` 0.33 |
| 13 | `␣Sloven` 0.38 | `salt` 0.32 | `salt` 0.31 | `␣Mozart` 0.65 | `␣Augsburg` 0.49 | `␣Austrian` 0.33 |
| 14 | `维也纳` *Vienna* 0.36 | `萨尔` *Sal- (transliteration)* 0.32 | `Salt` 0.31 | `␣Wolfgang` 0.64 | `␣Bav` 0.49 | `␣Salisbury` 0.33 |
| 15 | `␣Mozart` 0.36 | `Colorado` 0.32 | `␣сал` *sal- (Russian)* 0.30 | `␣Zurich` 0.64 | `维也纳` *Vienna* 0.49 | `␣saline` 0.32 |
| 16 | `␣Colorado` 0.36 | `_salt` 0.31 | `␣salt` 0.30 | `␣Czech` 0.64 | `␣österreich` 0.49 | `萨尔` *Sal- (transliteration)* 0.32 |
| 17 | `␣Switzerland` 0.36 | `␣Mozart` 0.31 | `盐` *salt* 0.29 | `␣Inns` 0.64 | `␣Mozart` 0.49 | `salt` 0.31 |
| 18 | `␣Wien` 0.36 | `␣Denver` 0.31 | `␣Salisbury` 0.29 | `␣Friedrich` 0.63 | `␣Switzerland` 0.49 | `␣Sally` 0.31 |
| 19 | `␣Venezia` 0.35 | `ustria` 0.30 | `_salt` 0.29 | `␣Heinrich` 0.63 | `␣Zurich` 0.48 | `Salt` 0.31 |
| 20 | `␣Slovenia` 0.34 | `␣Utah` 0.30 | `␣salts` 0.28 | `␣Heidelberg` 0.63 | `␣Freiburg` 0.48 | `␣Salamanca` 0.31 |

### Tokyo (city, 21 controls)

Harness token `␣Tokyo` (id 25358). Own-spelling pieces: `␣Tokyo`, `Tok`, `yo`, `␣to`, `ky`, `o`, `tok`, `␣TOK`, `YO`, `T`, `OK`.
Rule G ranks of the own pieces — 24: `␣Tokyo` #1, `Tok` #50, `yo` #239962, `␣to` #210854, `ky` #91258, `o` #242866, `tok` #8416, `␣TOK` #15, `YO` #232731, `T` #247036, `OK` #241209; 40: `␣Tokyo` #1, `Tok` #8, `yo` #226482, `␣to` #213934, `ky` #41931, `o` #247550, `tok` #60, `␣TOK` #17, `YO` #185326, `T` #247234, `OK` #240235; 57: `␣Tokyo` #1, `Tok` #4, `yo` #6483, `␣to` #46318, `ky` #3674, `o` #214015, `tok` #34, `␣TOK` #7, `YO` #5238, `T` #14119, `OK` #22724.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.42; 40: 0.48; 57: 0.71.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Tokyo` 1.00 | ★ `␣Tokyo` 1.00 | ★ `␣Tokyo` 1.00 | ★ `␣Tokyo` 1.00 | ★ `␣Tokyo` 1.00 | ★ `␣Tokyo` 1.00 |
| 2 | `␣япон` *start of "Japanese" (Russian)* 0.51 | `东京` *Tokyo* 0.57 | `东京` *Tokyo* 0.65 | `␣Japan` 0.79 | `東京` *Tokyo (traditional)* 0.75 | `东京` *Tokyo* 0.75 |
| 3 | `␣Tokio` 0.49 | `東京` *Tokyo (traditional)* 0.54 | `東京` *Tokyo (traditional)* 0.59 | `␣Japanese` 0.77 | `␣Seoul` 0.73 | `東京` *Tokyo (traditional)* 0.72 |
| 4 | `␣japonais` 0.48 | `␣Tokio` 0.52 | ★ `Tok` 0.56 | `␣Seoul` 0.76 | `␣Japan` 0.72 | `␣도쿄` *Tokyo (Korean)* 0.66 |
| 5 | `␣giappon` 0.47 | `␣도쿄` *Tokyo (Korean)* 0.50 | `␣도쿄` *Tokyo (Korean)* 0.54 | `␣Kyoto` 0.75 | `␣Osaka` 0.71 | `␣Tokio` 0.60 |
| 6 | `日元` *Japanese yen* 0.46 | `␣япон` *start of "Japanese" (Russian)* 0.49 | `␣Tokio` 0.51 | `␣Hiro` 0.73 | `␣Tokio` 0.71 | ★ `Tok` 0.60 |
| 7 | `␣giapponese` 0.45 | `␣اليابان` *Japan (Arabic)* 0.46 | ★ `␣TOK` 0.43 | `␣Osaka` 0.72 | `东京` *Tokyo* 0.70 | `␣Japan` 0.52 |
| 8 | `␣Sakura` 0.44 | ★ `Tok` 0.46 | `␣япон` *start of "Japanese" (Russian)* 0.40 | `␣Beijing` 0.72 | `␣Japanese` 0.68 | `東京都` *Tokyo Metropolis* 0.51 |
| 9 | `␣japon` 0.44 | `␣giapponese` 0.45 | `␣Tok` 0.40 | `␣Shanghai` 0.70 | `␣Kyoto` 0.67 | `␣Osaka` 0.50 |
| 10 | `是日本` *is Japan* 0.44 | `␣giappon` 0.44 | `␣Japan` 0.40 | `␣Tok` 0.70 | `␣Hiro` 0.64 | `␣Kyoto` 0.49 |
| 11 | `␣Jepang` 0.44 | `␣japonais` 0.43 | `␣일본` *Japan (Korean)* 0.38 | `␣Fuji` 0.69 | `␣Beijing` 0.64 | `␣Seoul` 0.48 |
| 12 | `␣Japon` 0.43 | `是日本` *is Japan* 0.43 | `␣Japanese` 0.38 | `␣Jakarta` 0.69 | `␣Taipei` 0.63 | ★ `␣TOK` 0.47 |
| 13 | `␣اليابان` *Japan (Arabic)* 0.43 | `ญี่ปุ่น` *Japan (Thai)* 0.43 | `␣Япон` *start of "Japan" (Russian)* 0.37 | `␣Sakura` 0.69 | `␣Shanghai` 0.62 | `␣London` 0.47 |
| 14 | `␣Naruto` 0.43 | `␣Япон` *start of "Japan" (Russian)* 0.43 | `␣اليابان` *Japan (Arabic)* 0.36 | `␣Moscow` 0.69 | `␣Bangkok` 0.61 | `␣Japanese` 0.45 |
| 15 | ★ `␣TOK` 0.42 | `␣일본` *Japan (Korean)* 0.43 | `␣Японии` *of Japan (Russian)* 0.36 | `␣Yok` 0.68 | `␣Jakarta` 0.61 | `␣Paris` 0.45 |
| 16 | `␣Fuji` 0.42 | `␣Японии` *of Japan (Russian)* 0.42 | `ญี่ปุ่น` *Japan (Thai)* 0.36 | `␣Berlin` 0.68 | `␣도쿄` *Tokyo (Korean)* 0.61 | `␣Jakarta` 0.44 |
| 17 | `日本政府` *Japanese government* 0.42 | ★ `␣TOK` 0.42 | `Japan` 0.35 | `␣Tokio` 0.68 | `東京都` *Tokyo Metropolis* 0.58 | `␣Toronto` 0.43 |
| 18 | `␣Japón` 0.42 | `␣Japón` 0.42 | `␣japonais` 0.35 | `␣Kobe` 0.67 | `␣Sakura` 0.57 | `␣Tok` 0.43 |
| 19 | `␣Japan` 0.42 | `␣Jepang` 0.42 | `␣giapponese` 0.35 | `␣Korea` 0.66 | ★ `␣TOK` 0.57 | `␣Toyota` 0.43 |
| 20 | `东京` *Tokyo* 0.42 | `␣japon` 0.41 | `␣Jepang` 0.35 | `␣Nak` 0.65 | `␣japan` 0.57 | `␣서울` *Seoul (Korean)* 0.43 |

### Seattle (city, 21 controls)

Harness token `␣Seattle` (id 15875). Own-spelling pieces: `␣Seattle`, `Seattle`, `␣se`, `attle`, `se`, `␣SE`, `ATTLE`, `SE`.
Rule G ranks of the own pieces — 24: `␣Seattle` #1, `Seattle` #2, `␣se` #11384, `attle` #5598, `se` #20694, `␣SE` #1296, `ATTLE` #7869, `SE` #981; 40: `␣Seattle` #1, `Seattle` #2, `␣se` #2889, `attle` #7525, `se` #9020, `␣SE` #1169, `ATTLE` #5143, `SE` #1500; 57: `␣Seattle` #1, `Seattle` #2, `␣se` #141, `attle` #880, `se` #166, `␣SE` #10, `ATTLE` #515, `SE` #28.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.56; 40: 0.66; 57: 0.80.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Seattle` 1.00 | ★ `␣Seattle` 1.00 | ★ `␣Seattle` 1.00 | ★ `␣Seattle` 1.00 | ★ `␣Seattle` 1.00 | ★ `␣Seattle` 1.00 |
| 2 | ★ `Seattle` 0.69 | ★ `Seattle` 0.74 | ★ `Seattle` 0.77 | `␣Washington` 0.76 | ★ `Seattle` 0.74 | ★ `Seattle` 0.82 |
| 3 | `␣Spokane` 0.55 | `西雅` *start of "Seattle"* 0.59 | `西雅` *start of "Seattle"* 0.52 | `␣Alaska` 0.74 | `␣Vancouver` 0.69 | `西雅` *start of "Seattle"* 0.52 |
| 4 | `␣Tacoma` 0.53 | `␣Vancouver` 0.59 | `␣Seahawks` 0.43 | `␣Minneapolis` 0.74 | `␣Tacoma` 0.69 | `␣Vancouver` 0.45 |
| 5 | `␣Vancouver` 0.52 | `␣Tacoma` 0.58 | `.Se` 0.30 | `␣Tacoma` 0.73 | `␣Portland` 0.67 | `␣Washington` 0.44 |
| 6 | `西雅` *start of "Seattle"* 0.52 | `␣Spokane` 0.55 | `_SE` 0.29 | `␣Portland` 0.73 | `␣Washington` 0.66 | `␣Seahawks` 0.44 |
| 7 | `␣Seahawks` 0.49 | `␣Seahawks` 0.50 | `␣Tacoma` 0.28 | `␣Vancouver` 0.72 | `␣Spokane` 0.64 | `␣Chicago` 0.42 |
| 8 | `␣Oregon` 0.45 | `␣Portland` 0.49 | `␣Spokane` 0.28 | `␣Pacific` 0.72 | `␣Minneapolis` 0.63 | `␣Seoul` 0.41 |
| 9 | `␣Portland` 0.45 | `␣Oregon` 0.47 | `␣Sean` 0.28 | `␣Boston` 0.72 | `␣Boston` 0.59 | `杭州` *Hangzhou* 0.41 |
| 10 | `␣Alaska` 0.43 | `Oregon` 0.43 | ★ `␣SE` 0.28 | `␣Denver` 0.70 | `␣Alaska` 0.59 | `␣Denver` 0.41 |
| 11 | `␣Pacific` 0.41 | `␣Alaska` 0.41 | `-se` 0.28 | `␣Hawaii` 0.70 | `␣Denver` 0.58 | `␣Portland` 0.40 |
| 12 | `␣Mariners` 0.41 | `␣Pacific` 0.41 | `硒` *selenium* 0.27 | `␣Chicago` 0.70 | `␣Philadelphia` 0.57 | `␣Boston` 0.40 |
| 13 | `Oregon` 0.40 | `␣Washington` 0.41 | `.se` 0.27 | `␣Philadelphia` 0.70 | `␣Pacific` 0.57 | `␣Spokane` 0.40 |
| 14 | `␣AWS` 0.40 | `␣Idaho` 0.40 | `_se` 0.27 | `␣California` 0.70 | `␣Honolulu` 0.56 | `␣Tacoma` 0.40 |
| 15 | `␣Idaho` 0.39 | `杭州市` *Hangzhou city* 0.40 | `(se` 0.27 | `␣Northwest` 0.68 | `␣Gotham` 0.55 | `␣Philadelphia` 0.39 |
| 16 | `␣Utah` 0.38 | `Portland` 0.39 | `/se` 0.26 | `␣Spokane` 0.68 | `␣Oregon` 0.55 | `␣Minneapolis` 0.39 |
| 17 | `␣Washington` 0.38 | `␣aws` 0.39 | `杭州` *Hangzhou* 0.26 | `␣Brooklyn` 0.68 | `␣Chicago` 0.54 | `␣Toronto` 0.38 |
| 18 | `␣Boise` 0.38 | `␣AWS` 0.38 | `杭州市` *Hangzhou city* 0.26 | `␣Minnesota` 0.68 | `␣Baltimore` 0.54 | `␣Baltimore` 0.38 |
| 19 | `␣UW` 0.37 | `杭州` *Hangzhou* 0.37 | `␣Се` *Se- (Russian)* 0.26 | `␣Oregon` 0.68 | `␣Seahawks` 0.54 | `␣서울` *Seoul (Korean)* 0.37 |
| 20 | `Portland` 0.37 | `␣Utah` 0.36 | `␣Selenium` 0.26 | `␣Baltimore` 0.67 | `␣Brooklyn` 0.52 | `␣Oregon` 0.37 |

### Barcelona (city, 21 controls)

Harness token `␣Barcelona` (id 26074). Own-spelling pieces: `␣Barcelona`, `Barcelona`, `␣barcelona`, `bar`, `celona`, `␣BAR`, `CEL`, `ONA`, `BAR`.
Rule G ranks of the own pieces — 24: `␣Barcelona` #1, `Barcelona` #4, `␣barcelona` #12, `bar` #92281, `celona` #1020, `␣BAR` #9294, `CEL` #55921, `ONA` #119364, `BAR` #65443; 40: `␣Barcelona` #1, `Barcelona` #2, `␣barcelona` #9, `bar` #1394, `celona` #25, `␣BAR` #395, `CEL` #37017, `ONA` #58592, `BAR` #1149; 57: `␣Barcelona` #1, `Barcelona` #2, `␣barcelona` #4, `bar` #28, `celona` #89, `␣BAR` #10, `CEL` #2824, `ONA` #52057, `BAR` #19.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.50; 40: 0.61; 57: 0.80.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Barcelona` 1.00 | ★ `␣Barcelona` 1.00 | ★ `␣Barcelona` 1.00 | ★ `␣Barcelona` 1.00 | ★ `␣Barcelona` 1.00 | ★ `␣Barcelona` 1.00 |
| 2 | `␣Catalan` 0.62 | ★ `Barcelona` 0.65 | ★ `Barcelona` 0.75 | `␣Catalan` 0.78 | `␣Madrid` 0.71 | ★ `Barcelona` 0.79 |
| 3 | `␣Catalonia` 0.53 | `巴塞罗那` *Barcelona* 0.63 | `巴塞罗那` *Barcelona* 0.59 | `␣Madrid` 0.78 | ★ `Barcelona` 0.68 | `巴塞罗那` *Barcelona* 0.62 |
| 4 | ★ `Barcelona` 0.51 | `␣برشلونة` *Barcelona (Arabic)* 0.58 | ★ `␣barcelona` 0.52 | `␣Spain` 0.75 | `␣Catalonia` 0.66 | ★ `␣barcelona` 0.59 |
| 5 | `␣Barcel` 0.50 | `␣Catalan` 0.57 | `␣برشلونة` *Barcelona (Arabic)* 0.50 | `␣Catalonia` 0.73 | `␣Catalan` 0.66 | `␣برشلونة` *Barcelona (Arabic)* 0.57 |
| 6 | `␣Jordi` 0.49 | `␣Barcel` 0.55 | `␣Barcellona` 0.49 | `␣Jordi` 0.71 | `巴塞罗那` *Barcelona* 0.62 | `␣Barcellona` 0.53 |
| 7 | `␣Cataluña` 0.48 | `␣Catalonia` 0.54 | `␣Barcel` 0.47 | `␣Spanish` 0.70 | `␣برشلونة` *Barcelona (Arabic)* 0.61 | `␣Barcel` 0.50 |
| 8 | `巴塞罗那` *Barcelona* 0.47 | `␣Barcellona` 0.51 | `␣บาร์เซโล` *start of "Barcelona" (Thai)* 0.40 | `␣Buenos` 0.70 | `␣Barcel` 0.61 | `␣Madrid` 0.50 |
| 9 | `␣برشلونة` *Barcelona (Arabic)* 0.47 | ★ `␣barcelona` 0.49 | `␣Бар` *Bar- (Russian)* 0.39 | `␣Mediterranean` 0.69 | `␣Spain` 0.59 | `␣บาร์เซโล` *start of "Barcelona" (Thai)* 0.46 |
| 10 | `␣Barça` 0.47 | `␣Catalunya` 0.48 | ★ `␣BAR` 0.38 | `␣Catal` 0.69 | `␣Buenos` 0.58 | `␣Catalonia` 0.41 |
| 11 | `␣Catalunya` 0.45 | `␣Cataluña` 0.46 | `Бар` *Bar- (Russian)* 0.37 | `␣Iber` 0.69 | ★ `␣barcelona` 0.58 | `␣Buenos` 0.40 |
| 12 | ★ `␣barcelona` 0.44 | `␣บาร์เซโล` *start of "Barcelona" (Thai)* 0.44 | `_bar` 0.37 | `␣Monaco` 0.68 | `␣Lisbon` 0.58 | `␣Bangkok` 0.39 |
| 13 | `␣Mallorca` 0.44 | `␣Barça` 0.43 | `.Bar` 0.37 | `␣São` 0.68 | `␣Valencia` 0.56 | `Madrid` 0.39 |
| 14 | `␣Toulouse` 0.43 | `␣Jordi` 0.41 | `บาร์` *bar (Thai)* 0.36 | `␣Milan` 0.68 | `␣Barcellona` 0.56 | `␣Spain` 0.38 |
| 15 | `␣Ibiza` 0.43 | `␣Катал` *start of "Catalonia" (Russian)* 0.41 | `␣Barca` 0.36 | `␣Amsterdam` 0.67 | `␣Iber` 0.55 | `␣Barça` 0.37 |
| 16 | `␣iPhone` 0.42 | `␣Belfast` 0.40 | `/bar` 0.35 | `␣Istanbul` 0.67 | `␣Spanish` 0.55 | `␣Paris` 0.37 |
| 17 | `␣Cagliari` 0.42 | `␣Barca` 0.39 | `␣Barça` 0.35 | `␣Valencia` 0.67 | `␣Milan` 0.54 | `␣Berlin` 0.37 |
| 18 | `␣Tenerife` 0.41 | `␣Cagliari` 0.37 | `.bar` 0.35 | `␣Italy` 0.66 | `␣Catalunya` 0.53 | `␣Amsterdam` 0.36 |
| 19 | `␣Belfast` 0.40 | `巴萨` *Barça* 0.37 | ★ `BAR` 0.35 | `␣Diego` 0.66 | `␣Bilbao` 0.52 | `␣London` 0.36 |
| 20 | `␣Catal` 0.40 | `␣Mallorca` 0.37 | `-bar` 0.35 | `␣Paris` 0.66 | `␣Amsterdam` 0.52 | `␣Lisbon` 0.35 |

### Lyon (city, 21 controls)

Harness token `␣Lyon` (id 53347). Own-spelling pieces: `␣Lyon`, `L`, `yon`, `␣lyon`, `ly`, `on`, `␣LY`, `ON`, `LY`.
Rule G ranks of the own pieces — 24: `␣Lyon` #1, `L` #242013, `yon` #194257, `␣lyon` #5, `ly` #160506, `on` #238939, `␣LY` #80925, `ON` #241897, `LY` #158325; 40: `␣Lyon` #1, `L` #203899, `yon` #160, `␣lyon` #2, `ly` #71497, `on` #237780, `␣LY` #49, `ON` #218540, `LY` #4180; 57: `␣Lyon` #1, `L` #1088, `yon` #26, `␣lyon` #2, `ly` #152, `on` #85620, `␣LY` #6, `ON` #29516, `LY` #19.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.56; 40: 0.68; 57: 0.91.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Lyon` 1.00 | ★ `␣Lyon` 1.00 | ★ `␣Lyon` 1.00 | ★ `␣Lyon` 1.00 | ★ `␣Lyon` 1.00 | ★ `␣Lyon` 1.00 |
| 2 | `␣Loire` 0.44 | ★ `␣lyon` 0.46 | ★ `␣lyon` 0.50 | `␣Pierre` 0.75 | ★ `␣lyon` 0.58 | ★ `␣lyon` 0.54 |
| 3 | `권` 0.39 | `␣Lyons` 0.42 | `␣Lyons` 0.47 | `␣Jean` 0.73 | `␣Grenoble` 0.58 | `␣Lyons` 0.51 |
| 4 | `里昂` *Lyon* 0.38 | `里昂` *Lyon* 0.39 | `里昂` *Lyon* 0.41 | `␣Louis` 0.72 | `␣Lyons` 0.58 | `里昂` *Lyon* 0.44 |
| 5 | ★ `␣lyon` 0.37 | `␣Rhône` 0.32 | `␣Ly` 0.39 | `␣Antoine` 0.72 | `␣Pierre` 0.56 | `␣Ly` 0.41 |
| 6 | `␣Mén` 0.37 | `␣Loire` 0.30 | ★ `␣LY` 0.39 | `␣French` 0.72 | `␣Jean` 0.55 | ★ `␣LY` 0.39 |
| 7 | `␣Rhône` 0.37 | `␣Ly` 0.29 | `Ly` 0.36 | `␣Olivier` 0.71 | `␣Paris` 0.55 | `␣Lion` 0.36 |
| 8 | `␣renvo` 0.37 | `␣Grenoble` 0.28 | `␣Lion` 0.34 | `␣Rue` 0.71 | `␣Toulouse` 0.55 | `Ly` 0.34 |
| 9 | `␣organizzato` 0.37 | `␣Rennes` 0.27 | `_ly` 0.33 | `␣Geneva` 0.71 | `␣Louis` 0.54 | `␣Lydia` 0.34 |
| 10 | `␣Livre` 0.36 | `␣Lille` 0.25 | `␣ly` 0.32 | `␣Franco` 0.71 | `␣Marseille` 0.53 | `_ly` 0.33 |
| 11 | `␣organisée` 0.35 | `␣Lion` 0.25 | `␣Lydia` 0.31 | `␣Petit` 0.71 | `␣French` 0.53 | `␣Lyn` 0.33 |
| 12 | `␣Pér` 0.34 | `淋巴结` *lymph node* 0.25 | `␣Lyn` 0.31 | `␣Fran` 0.71 | `␣France` 0.52 | `␣ly` 0.32 |
| 13 | `␣Ly` 0.34 | `␣Lyc` 0.25 | `␣Lyc` 0.30 | `␣Ville` 0.70 | `␣Strasbourg` 0.52 | `␣Lily` 0.32 |
| 14 | `␣Lyc` 0.34 | `␣Lydia` 0.24 | `␣lymph` 0.30 | `␣Henri` 0.70 | `␣Bordeaux` 0.51 | `␣Lionel` 0.32 |
| 15 | `권에` 0.34 | `␣Lyn` 0.23 | `␣lys` 0.29 | `␣France` 0.70 | `␣Provence` 0.51 | `␣Lyc` 0.32 |
| 16 | `␣Pierre` 0.34 | `Ly` 0.23 | `␣Lily` 0.28 | `␣Montreal` 0.70 | `␣Rhône` 0.51 | `␣lymph` 0.31 |
| 17 | `␣Gér` 0.34 | `␣Ligue` 0.23 | `␣lion` 0.28 | `␣Mou` 0.70 | `␣François` 0.50 | `␣lys` 0.30 |
| 18 | `␣engagé` 0.34 | `␣Bordeaux` 0.23 | `.ly` 0.28 | `␣Franc` 0.70 | `␣Franc` 0.50 | `␣Lions` 0.30 |
| 19 | `轩辕` *Xuanyuan* 0.34 | `␣Ville` 0.23 | ★ `LY` 0.28 | `␣Marie` 0.70 | `␣Ville` 0.49 | `␣Marseille` 0.30 |
| 20 | `␣Lieu` 0.34 | `_ly` 0.23 | `␣lyr` 0.27 | `␣Les` 0.70 | `␣Henri` 0.49 | `␣Lisbon` 0.30 |

### Milan (city, 21 controls)

Harness token `␣Milan` (id 37473). Own-spelling pieces: `␣Milan`, `Mil`, `an`, `␣milan`, `mil`, `␣MIL`, `AN`, `M`, `IL`.
Rule G ranks of the own pieces — 24: `␣Milan` #1, `Mil` #2, `an` #23169, `␣milan` #4, `mil` #552, `␣MIL` #5, `AN` #1696, `M` #6047, `IL` #649; 40: `␣Milan` #1, `Mil` #6, `an` #48837, `␣milan` #2, `mil` #9, `␣MIL` #7, `AN` #68406, `M` #73934, `IL` #10848; 57: `␣Milan` #1, `Mil` #3, `an` #78790, `␣milan` #2, `mil` #9, `␣MIL` #7, `AN` #23728, `M` #9004, `IL` #1551.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.53; 40: 0.67; 57: 0.88.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Milan` 1.00 | ★ `␣Milan` 1.00 | ★ `␣Milan` 1.00 | ★ `␣Milan` 1.00 | ★ `␣Milan` 1.00 | ★ `␣Milan` 1.00 |
| 2 | ★ `Mil` 0.49 | ★ `␣milan` 0.55 | ★ `␣milan` 0.59 | `␣Italy` 0.79 | `␣Milano` 0.70 | `␣Milano` 0.64 |
| 3 | `␣Mil` 0.41 | `␣Milano` 0.51 | ★ `Mil` 0.58 | `␣Italian` 0.79 | ★ `␣milan` 0.63 | ★ `␣milan` 0.62 |
| 4 | ★ `␣milan` 0.41 | `␣Mil` 0.49 | `米兰` *Milan* 0.58 | `␣Mil` 0.78 | `␣Italian` 0.60 | `米兰` *Milan* 0.59 |
| 5 | ★ `␣MIL` 0.41 | `米兰` *Milan* 0.46 | `␣Milano` 0.55 | `␣Lomb` 0.77 | `␣Italy` 0.60 | ★ `Mil` 0.57 |
| 6 | `␣Moro` 0.40 | ★ `Mil` 0.46 | `␣Mil` 0.54 | `␣Luc` 0.76 | `␣Mil` 0.59 | `␣Mil` 0.54 |
| 7 | `␣Italian` 0.40 | ★ `␣MIL` 0.41 | ★ `␣MIL` 0.49 | `␣Mont` 0.75 | `␣Lomb` 0.57 | ★ `␣MIL` 0.48 |
| 8 | `闫` 0.39 | `␣mil` 0.39 | `␣mil` 0.47 | `␣European` 0.75 | `␣Bologna` 0.56 | `␣Milwaukee` 0.45 |
| 9 | `␣MI` 0.38 | ★ `mil` 0.36 | ★ `mil` 0.45 | `␣Met` 0.74 | `␣Vienna` 0.55 | `␣mil` 0.45 |
| 10 | `␣Emilia` 0.37 | `␣Milo` 0.34 | `␣มิล` *mil- (Thai)* 0.39 | `␣Muss` 0.74 | `␣Rome` 0.55 | ★ `mil` 0.43 |
| 11 | `␣Giorgio` 0.37 | `␣Milwaukee` 0.32 | `␣Milwaukee` 0.38 | `␣Val` 0.74 | `␣Venice` 0.54 | `␣มิล` *mil- (Thai)* 0.40 |
| 12 | `␣Lomb` 0.36 | `␣Veneto` 0.32 | `␣Milk` 0.37 | `␣Geneva` 0.74 | `␣Barcelona` 0.54 | `␣Milk` 0.38 |
| 13 | `␣Croat` 0.36 | `␣Modena` 0.32 | `␣ميل` *mil- (Arabic)* 0.37 | `␣Bal` 0.74 | `␣Verona` 0.53 | `␣Milky` 0.38 |
| 14 | `␣Yugosl` 0.36 | `␣Italian` 0.31 | `␣milk` 0.36 | `␣Bel` 0.74 | `␣Geneva` 0.53 | `␣milano` 0.38 |
| 15 | `써` 0.35 | `␣Lomb` 0.31 | `␣Milky` 0.35 | `␣Leo` 0.74 | `␣Chicago` 0.52 | `␣Milo` 0.37 |
| 16 | `␣Mi` 0.35 | `␣Giorgio` 0.31 | `␣Milo` 0.35 | `␣Ven` 0.74 | `␣Luigi` 0.52 | `␣ميل` *mil- (Arabic)* 0.37 |
| 17 | `␣Maxim` 0.35 | `␣Brescia` 0.30 | `␣Milch` 0.35 | `␣Lac` 0.74 | `␣Paris` 0.52 | `␣milk` 0.36 |
| 18 | `␣mil` 0.34 | `␣Emilia` 0.30 | `␣मिल` *mil- (Hindi)* 0.33 | `␣Ros` 0.73 | `␣Munich` 0.52 | `␣Milch` 0.35 |
| 19 | `␣Mika` 0.34 | `␣Paolo` 0.30 | `␣мил` *mil- (Russian)* 0.33 | `␣Mario` 0.73 | `␣Prague` 0.51 | `␣Miami` 0.34 |
| 20 | `␣Milano` 0.34 | `␣มิล` *mil- (Thai)* 0.29 | `␣milieu` 0.33 | `␣Mac` 0.73 | `␣Giorgio` 0.51 | `␣Mill` 0.33 |

### Osaka (city, 21 controls)

Harness token `␣Osaka` (id 83985). Own-spelling pieces: `␣Osaka`, `Os`, `aka`, `␣os`, `os`, `␣O`, `SA`, `KA`, `OS`, `AK`, `A`.
Rule G ranks of the own pieces — 24: `␣Osaka` #1, `Os` #6, `aka` #11590, `␣os` #539, `os` #16723, `␣O` #12532, `SA` #9271, `KA` #4162, `OS` #442, `AK` #6908, `A` #1674; 40: `␣Osaka` #1, `Os` #18, `aka` #23089, `␣os` #40, `os` #285, `␣O` #7005, `SA` #4685, `KA` #2355, `OS` #45, `AK` #6681, `A` #4881; 57: `␣Osaka` #1, `Os` #4, `aka` #3719, `␣os` #7, `os` #40, `␣O` #184, `SA` #58031, `KA` #7439, `OS` #16, `AK` #37790, `A` #167725.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.55; 40: 0.57; 57: 0.83.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Osaka` 1.00 | ★ `␣Osaka` 1.00 | ★ `␣Osaka` 1.00 | ★ `␣Osaka` 1.00 | ★ `␣Osaka` 1.00 | ★ `␣Osaka` 1.00 |
| 2 | `大阪` *Osaka* 0.44 | `大阪` *Osaka* 0.50 | `大阪` *Osaka* 0.54 | `␣Tokyo` 0.72 | `␣Tokyo` 0.71 | `大阪` *Osaka* 0.65 |
| 3 | `␣sqlite` 0.29 | `␣Kyoto` 0.26 | `␣Os` 0.42 | `␣Kyoto` 0.69 | `大阪` *Osaka* 0.71 | `␣Tokyo` 0.50 |
| 4 | `四川` *Sichuan* 0.29 | `四川` *Sichuan* 0.25 | ★ `Os` 0.40 | `␣Kobe` 0.67 | `␣Kyoto` 0.67 | `␣Kyoto` 0.42 |
| 5 | `GO` 0.27 | `大阪市` *Osaka city* 0.25 | `_os` 0.39 | `␣Japan` 0.63 | `␣Japan` 0.62 | `␣Oslo` 0.42 |
| 6 | ★ `Os` 0.26 | `␣japan` 0.24 | `\tos` 0.39 | `␣Fuji` 0.62 | `␣Kobe` 0.61 | `大阪市` *Osaka city* 0.42 |
| 7 | `␣Kyoto` 0.26 | `␣Kobe` 0.23 | ★ `␣os` 0.38 | `␣Japanese` 0.62 | `␣Japanese` 0.61 | `␣Japan` 0.40 |
| 8 | `␣japan` 0.26 | `.os` 0.23 | `␣Ос` *Os- (Russian)* 0.38 | `␣Sakura` 0.61 | `␣Seoul` 0.58 | `␣Os` 0.39 |
| 9 | `病` *illness* 0.25 | `蜀` *Shu (Sichuan)* 0.22 | `(os` 0.37 | `␣Seoul` 0.61 | `␣Sakura` 0.57 | `␣도쿄` *Tokyo (Korean)* 0.38 |
| 10 | `成都` *Chengdu* 0.25 | `成都` *Chengdu* 0.22 | `.os` 0.37 | `␣Shanghai` 0.58 | `␣Miy` 0.56 | `␣Japanese` 0.36 |
| 11 | `川` *river; Sichuan (short form)* 0.25 | `␣ос` *os- (Russian)* 0.22 | `␣OS` 0.37 | `␣Hiro` 0.58 | `␣japan` 0.56 | `_os` 0.35 |
| 12 | `ς` 0.24 | `Japanese` 0.22 | `奥斯` *Aus-/Os- (transliteration)* 0.36 | `␣Toyota` 0.58 | `␣Yosh` 0.56 | ★ `Os` 0.35 |
| 13 | `_O` 0.24 | `Japan` 0.22 | `/os` 0.35 | `␣Mitsubishi` 0.58 | `␣Hiro` 0.56 | `东京` *Tokyo* 0.35 |
| 14 | `円` *yen* 0.24 | `␣Ос` *Os- (Russian)* 0.22 | `␣Osman` 0.35 | `␣Bangkok` 0.57 | `␣япон` *start of "Japanese" (Russian)* 0.55 | `␣일본` *Japan (Korean)* 0.35 |
| 15 | `SQLite` 0.24 | `日本` *Japan* 0.21 | `-os` 0.35 | `␣Miy` 0.57 | `␣일본` *Japan (Korean)* 0.54 | `␣япон` *start of "Japanese" (Russian)* 0.35 |
| 16 | `Bean` 0.24 | `␣일본` *Japan (Korean)* 0.21 | ★ `OS` 0.34 | `␣Kawasaki` 0.57 | `␣japon` 0.54 | `␣اليابان` *Japan (Arabic)* 0.35 |
| 17 | `GF` 0.23 | `␣Nhật` 0.21 | `.OS` 0.34 | `␣Naruto` 0.56 | `␣Япон` *start of "Japan" (Russian)* 0.54 | `␣Seoul` 0.35 |
| 18 | `␣rho` 0.23 | ★ `Os` 0.21 | `_OS` 0.33 | `␣Sich` 0.56 | `␣Jepang` 0.54 | `␣Osman` 0.35 |
| 19 | `存档` *archive, saved file* 0.23 | `(os` 0.21 | `(OS` 0.33 | `␣anime` 0.56 | `␣Tokio` 0.54 | `\tos` 0.35 |
| 20 | `Ø` 0.23 | `␣SDL` 0.21 | `=os` 0.33 | `␣manga` 0.55 | `␣Японии` *of Japan (Russian)* 0.54 | `東京` *Tokyo (traditional)* 0.34 |

### Chicago (city, 21 controls)

Harness token `␣Chicago` (id 10244). Own-spelling pieces: `␣Chicago`, `Chicago`, `␣chicago`, `ch`, `icago`, `␣CH`, `IC`, `AGO`, `CH`.
Rule G ranks of the own pieces — 24: `␣Chicago` #1, `Chicago` #4, `␣chicago` #5, `ch` #13569, `icago` #81, `␣CH` #742, `IC` #98404, `AGO` #219495, `CH` #16291; 40: `␣Chicago` #1, `Chicago` #3, `␣chicago` #5, `ch` #13657, `icago` #11, `␣CH` #619, `IC` #124314, `AGO` #105403, `CH` #6051; 57: `␣Chicago` #1, `Chicago` #2, `␣chicago` #4, `ch` #227, `icago` #16, `␣CH` #28, `IC` #44412, `AGO` #19710, `CH` #63.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.43; 40: 0.54; 57: 0.79.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Chicago` 1.00 | ★ `␣Chicago` 1.00 | ★ `␣Chicago` 1.00 | ★ `␣Chicago` 1.00 | ★ `␣Chicago` 1.00 | ★ `␣Chicago` 1.00 |
| 2 | `␣Illinois` 0.62 | `芝加哥` *Chicago* 0.68 | ★ `Chicago` 0.80 | `␣Illinois` 0.83 | `␣Illinois` 0.75 | ★ `Chicago` 0.84 |
| 3 | `芝加哥` *Chicago* 0.58 | ★ `Chicago` 0.66 | `芝加哥` *Chicago* 0.70 | `␣Detroit` 0.81 | ★ `Chicago` 0.72 | `芝加哥` *Chicago* 0.72 |
| 4 | ★ `Chicago` 0.53 | `␣Illinois` 0.59 | ★ `␣chicago` 0.61 | `␣Buffalo` 0.80 | ★ `␣chicago` 0.69 | ★ `␣chicago` 0.66 |
| 5 | ★ `␣chicago` 0.50 | ★ `␣chicago` 0.58 | `␣Illinois` 0.41 | `␣American` 0.79 | `␣Detroit` 0.69 | `␣Illinois` 0.52 |
| 6 | `␣Midwest` 0.43 | `␣Midwest` 0.39 | `重庆` *Chongqing* 0.36 | `␣Cleveland` 0.78 | `␣Milwaukee` 0.67 | `武汉` *Wuhan* 0.46 |
| 7 | `␣Milwaukee` 0.43 | `武汉市` *Wuhan city* 0.39 | `␣Chic` 0.35 | `␣Minneapolis` 0.78 | `␣Minneapolis` 0.67 | `␣Detroit` 0.45 |
| 8 | `␣Prairie` 0.42 | `武汉` *Wuhan* 0.38 | `␣χ` 0.35 | `␣Washington` 0.77 | `芝加哥` *Chicago* 0.64 | `␣Toronto` 0.43 |
| 9 | `␣Iowa` 0.40 | `␣Kansas` 0.38 | `重庆市` *Chongqing city* 0.32 | `␣Manhattan` 0.77 | `␣Cincinnati` 0.63 | `␣Milwaukee` 0.42 |
| 10 | `␣Kansas` 0.40 | `␣IBM` 0.36 | `芝加` *start of "Chicago"* 0.31 | `␣America` 0.77 | `␣Indianapolis` 0.62 | `␣Seattle` 0.42 |
| 11 | `␣Springfield` 0.40 | ★ `icago` 0.36 | `武汉` *Wuhan* 0.31 | `␣Boston` 0.77 | `␣Cleveland` 0.62 | `␣Boston` 0.42 |
| 12 | `␣IBM` 0.40 | `␣Cubs` 0.36 | `-ch` 0.31 | `␣Springfield` 0.76 | `␣Toronto` 0.62 | `重庆` *Chongqing* 0.41 |
| 13 | `␣Cubs` 0.40 | `湖北省` *Hubei province* 0.35 | `-Ch` 0.31 | `␣Madison` 0.76 | `␣Boston` 0.61 | `␣Minneapolis` 0.40 |
| 14 | `武昌` *Wuchang* 0.38 | `␣Denver` 0.35 | `_chi` 0.30 | `␣City` 0.76 | `␣Pittsburgh` 0.60 | ★ `icago` 0.40 |
| 15 | `␣Nebraska` 0.38 | `湖北` *Hubei* 0.35 | `␣Ч` *Ch (Russian letter)* 0.30 | `␣Americans` 0.76 | `␣Manhattan` 0.58 | `武汉市` *Wuhan city* 0.40 |
| 16 | `␣Buffalo` 0.38 | `␣Milwaukee` 0.35 | ★ `icago` 0.30 | `␣Cincinnati` 0.76 | `␣Philadelphia` 0.58 | `␣London` 0.39 |
| 17 | `武汉市` *Wuhan city* 0.38 | `武漢` *Wuhan (traditional)* 0.34 | `␣Chi` 0.30 | `␣California` 0.75 | `␣Midwest` 0.58 | `␣Philadelphia` 0.39 |
| 18 | `汉口` *Hankou* 0.37 | `汉口` *Hankou* 0.34 | `.Ch` 0.30 | `␣Philadelphia` 0.75 | `␣Brooklyn` 0.58 | `␣Atlanta` 0.39 |
| 19 | `␣Blackhawks` 0.35 | `␣Minneapolis` 0.34 | `\tch` 0.29 | `␣Milwaukee` 0.75 | `␣City` 0.58 | `␣Indianapolis` 0.38 |
| 20 | `␣Iraq` 0.35 | `␣Iowa` 0.33 | `/ch` 0.29 | `␣city` 0.75 | `␣Buffalo` 0.57 | `␣Denver` 0.38 |

### Melbourne (city, 21 controls)

Harness token `␣Melbourne` (id 25592). Own-spelling pieces: `␣Melbourne`, `Mel`, `bourne`, `␣mel`, `mel`, `␣MEL`, `BO`, `UR`, `NE`, `M`, `EL`.
Rule G ranks of the own pieces — 24: `␣Melbourne` #1, `Mel` #347, `bourne` #363, `␣mel` #5261, `mel` #8923, `␣MEL` #3654, `BO` #22638, `UR` #104331, `NE` #75667, `M` #21349, `EL` #23403; 40: `␣Melbourne` #1, `Mel` #149, `bourne` #62, `␣mel` #394, `mel` #448, `␣MEL` #438, `BO` #33705, `UR` #210458, `NE` #151973, `M` #63084, `EL` #28935; 57: `␣Melbourne` #1, `Mel` #3, `bourne` #196, `␣mel` #7, `mel` #8, `␣MEL` #6, `BO` #151049, `UR` #228877, `NE` #185967, `M` #12431, `EL` #834.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.54; 40: 0.66; 57: 0.83.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Melbourne` 1.00 | ★ `␣Melbourne` 1.00 | ★ `␣Melbourne` 1.00 | ★ `␣Melbourne` 1.00 | ★ `␣Melbourne` 1.00 | ★ `␣Melbourne` 1.00 |
| 2 | `␣Sydney` 0.73 | `␣Sydney` 0.66 | `墨尔本` *Melbourne* 0.59 | `␣Sydney` 0.89 | `␣Sydney` 0.81 | `墨尔本` *Melbourne* 0.61 |
| 3 | `␣Brisbane` 0.70 | `墨尔本` *Melbourne* 0.63 | ★ `Mel` 0.50 | `␣Australian` 0.86 | `␣Adelaide` 0.75 | `␣Sydney` 0.51 |
| 4 | `␣Australian` 0.67 | `␣Brisbane` 0.62 | `␣Mel` 0.46 | `␣Perth` 0.85 | `␣Brisbane` 0.75 | `␣Brisbane` 0.51 |
| 5 | `␣Perth` 0.66 | `␣Adelaide` 0.60 | `␣멜` *Mel- (Korean)* 0.44 | `␣Australia` 0.84 | `␣Perth` 0.73 | `␣Australia` 0.49 |
| 6 | `␣Canberra` 0.64 | `␣Australian` 0.58 | ★ `␣MEL` 0.43 | `␣Adelaide` 0.84 | `␣Australian` 0.72 | `␣Australian` 0.47 |
| 7 | `␣Adelaide` 0.62 | `␣Canberra` 0.57 | ★ `␣mel` 0.42 | `␣Victoria` 0.83 | `␣Australia` 0.72 | `␣Mel` 0.46 |
| 8 | `␣Australia` 0.61 | `␣Austral` 0.56 | ★ `mel` 0.41 | `␣Brisbane` 0.81 | `␣Canberra` 0.68 | `␣Canberra` 0.45 |
| 9 | `墨尔本` *Melbourne* 0.59 | `␣Australia` 0.56 | `␣Australian` 0.40 | `␣Wellington` 0.79 | `␣Victoria` 0.67 | ★ `Mel` 0.45 |
| 10 | `␣Australians` 0.59 | `␣Perth` 0.56 | `␣Australia` 0.39 | `␣Victorian` 0.78 | `␣Auckland` 0.66 | `␣Adelaide` 0.44 |
| 11 | `Australian` 0.59 | `␣Австра` *start of "Australia" (Russian)* 0.56 | `墨尔` *start of "Melbourne"* 0.38 | `␣Canberra` 0.78 | `␣Austral` 0.64 | `␣Toronto` 0.43 |
| 12 | `␣Queensland` 0.57 | `Australian` 0.54 | `澳大利亚` *Australia* 0.38 | `␣Aust` 0.76 | `␣Australians` 0.63 | `␣Auckland` 0.42 |
| 13 | `␣Auckland` 0.57 | `␣Queensland` 0.54 | `Australian` 0.38 | `␣Brighton` 0.75 | `␣Queensland` 0.63 | `␣Queensland` 0.41 |
| 14 | `␣Austral` 0.55 | `␣Australians` 0.53 | `␣melan` 0.37 | `␣Sheffield` 0.75 | `␣Toronto` 0.61 | `␣Perth` 0.41 |
| 15 | `Australia` 0.54 | `(idx` 0.52 | `␣Австра` *start of "Australia" (Russian)* 0.37 | `␣Australians` 0.74 | `␣Vancouver` 0.60 | `␣Австра` *start of "Australia" (Russian)* 0.41 |
| 16 | `␣Behaviour` 0.52 | `Australia` 0.52 | `␣Sydney` 0.36 | `␣Trav` 0.74 | `␣Wellington` 0.59 | `墨尔` *start of "Melbourne"* 0.40 |
| 17 | `Behaviour` 0.52 | `␣austral` 0.52 | `␣Brisbane` 0.36 | `␣Newcastle` 0.74 | `墨尔本` *Melbourne* 0.59 | `␣멜` *Mel- (Korean)* 0.40 |
| 18 | `␣Initialise` 0.52 | `␣Auckland` 0.51 | `澳洲` *Australia (short form)* 0.36 | `␣London` 0.73 | `␣Aust` 0.57 | ★ `␣MEL` 0.40 |
| 19 | `Colour` 0.52 | `澳洲` *Australia (short form)* 0.51 | `เมล` *Mel- (Thai)* 0.36 | `␣Colin` 0.73 | `␣Victorian` 0.57 | `Australian` 0.40 |
| 20 | `_colour` 0.51 | `澳大利亚` *Australia* 0.50 | `␣Melanie` 0.35 | `␣Royal` 0.73 | `␣Tasmania` 0.57 | `澳大利亚` *Australia* 0.40 |

### Boston (city, 21 controls)

Harness token `␣Boston` (id 9893). Own-spelling pieces: `␣Boston`, `Boston`, `␣b`, `oston`, `b`, `␣B`, `OST`, `ON`, `B`.
Rule G ranks of the own pieces — 24: `␣Boston` #1, `Boston` #3, `␣b` #18329, `oston` #13, `b` #22023, `␣B` #11692, `OST` #77975, `ON` #11153, `B` #1693; 40: `␣Boston` #1, `Boston` #2, `␣b` #16564, `oston` #5, `b` #27021, `␣B` #18935, `OST` #64152, `ON` #36915, `B` #10971; 57: `␣Boston` #1, `Boston` #2, `␣b` #2262, `oston` #6, `b` #10813, `␣B` #637, `OST` #700, `ON` #80034, `B` #1854.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.46; 40: 0.60; 57: 0.82.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Boston` 1.00 | ★ `␣Boston` 1.00 | ★ `␣Boston` 1.00 | ★ `␣Boston` 1.00 | ★ `␣Boston` 1.00 | ★ `␣Boston` 1.00 |
| 2 | `␣Massachusetts` 0.66 | ★ `Boston` 0.73 | ★ `Boston` 0.83 | `␣Massachusetts` 0.88 | `␣Massachusetts` 0.79 | ★ `Boston` 0.85 |
| 3 | ★ `Boston` 0.66 | `␣Massachusetts` 0.65 | `波士顿` *Boston* 0.68 | `␣Harvard` 0.84 | ★ `Boston` 0.73 | `波士顿` *Boston* 0.69 |
| 4 | `波士顿` *Boston* 0.53 | `波士顿` *Boston* 0.64 | `波士` *start of "Boston"* 0.43 | `␣Philadelphia` 0.79 | `␣Harvard` 0.67 | `␣Massachusetts` 0.51 |
| 5 | `␣Harvard` 0.49 | ★ `oston` 0.48 | `␣Massachusetts` 0.42 | `␣Washington` 0.78 | `␣Philadelphia` 0.64 | `波士` *start of "Boston"* 0.46 |
| 6 | `广东` *Guangdong* 0.46 | `麻省` *Massachusetts (short form)* 0.47 | ★ `oston` 0.38 | `␣Chicago` 0.77 | `␣Hartford` 0.61 | ★ `oston` 0.44 |
| 7 | `广州` *Guangzhou* 0.44 | `␣Harvard` 0.46 | `广州` *Guangzhou* 0.32 | `␣American` 0.76 | `␣Connecticut` 0.61 | `广州` *Guangzhou* 0.44 |
| 8 | `粤` *Yue (Guangdong)* 0.43 | `␣Celtics` 0.44 | `␣Bos` 0.32 | `␣Franklin` 0.76 | `␣Chicago` 0.61 | `␣Chicago` 0.42 |
| 9 | `广东省` *Guangdong province* 0.43 | `␣Worcester` 0.43 | `␣bos` 0.31 | `␣Northeast` 0.76 | `␣Worcester` 0.60 | `␣Philadelphia` 0.41 |
| 10 | `麻省` *Massachusetts (short form)* 0.43 | `东莞市` *Dongguan city* 0.43 | `␣BOS` 0.30 | `␣New` 0.76 | `波士顿` *Boston* 0.60 | `␣Seattle` 0.40 |
| 11 | `␣Cambridge` 0.42 | `广东省` *Guangdong province* 0.43 | `␣rm` 0.30 | `␣Berkeley` 0.75 | `␣Toronto` 0.59 | `␣Toronto` 0.39 |
| 12 | `␣MIT` 0.42 | `东莞` *Dongguan* 0.42 | `rm` 0.30 | `␣Quincy` 0.75 | `␣Seattle` 0.59 | `␣Baltimore` 0.39 |
| 13 | ★ `oston` 0.41 | `␣rms` 0.42 | `\trm` 0.29 | `␣Detroit` 0.75 | `␣Washington` 0.58 | `␣London` 0.37 |
| 14 | `MIT` 0.41 | `广州` *Guangzhou* 0.42 | `␣RM` 0.29 | `␣George` 0.74 | `␣Detroit` 0.57 | `␣Harvard` 0.36 |
| 15 | `␣rms` 0.40 | `广东` *Guangdong* 0.42 | `广东省` *Guangdong province* 0.29 | `␣Yale` 0.74 | `␣Manhattan` 0.57 | `廣州` *Guangzhou (traditional)* 0.36 |
| 16 | `␣Celtics` 0.40 | `␣MIT` 0.42 | `广东` *Guangdong* 0.29 | `␣Cleveland` 0.74 | `␣Baltimore` 0.57 | `␣Celtics` 0.35 |
| 17 | `␣Guangdong` 0.39 | `波士` *start of "Boston"* 0.41 | `␣Celtics` 0.28 | `␣John` 0.74 | `␣Cambridge` 0.57 | `广州市` *Guangzhou city* 0.35 |
| 18 | `␣Azure` 0.39 | `在广州` *in Guangzhou* 0.40 | `␣RMS` 0.28 | `␣Lincoln` 0.74 | `␣Brooklyn` 0.57 | `␣Atlanta` 0.35 |
| 19 | `␣RM` 0.38 | `␣RMS` 0.39 | `麻省` *Massachusetts (short form)* 0.28 | `␣Manhattan` 0.74 | ★ `oston` 0.56 | `␣Bombay` 0.35 |
| 20 | `RM` 0.38 | `␣rm` 0.39 | `东莞` *Dongguan* 0.28 | `␣James` 0.74 | `␣Cleveland` 0.56 | `␣Detroit` 0.35 |

### Edmonton (city, 21 controls)

Harness token `␣Edmonton` (id 43778). Own-spelling pieces: `␣Edmonton`, `Ed`, `monton`, `␣ed`, `ed`, `␣EDM`, `ONT`, `ON`, `ED`, `M`.
Rule G ranks of the own pieces — 24: `␣Edmonton` #1, `Ed` #236518, `monton` #4, `␣ed` #229172, `ed` #247864, `␣EDM` #16011, `ONT` #190130, `ON` #247573, `ED` #240460, `M` #248026; 40: `␣Edmonton` #1, `Ed` #207015, `monton` #4, `␣ed` #135373, `ed` #244687, `␣EDM` #1617, `ONT` #185191, `ON` #247841, `ED` #215111, `M` #247987; 57: `␣Edmonton` #1, `Ed` #6, `monton` #30, `␣ed` #18, `ed` #362, `␣EDM` #2, `ONT` #35077, `ON` #241047, `ED` #24, `M` #223854.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.55; 40: 0.61; 57: 0.84.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Edmonton` 1.00 | ★ `␣Edmonton` 1.00 | ★ `␣Edmonton` 1.00 | ★ `␣Edmonton` 1.00 | ★ `␣Edmonton` 1.00 | ★ `␣Edmonton` 1.00 |
| 2 | `␣Alberta` 0.52 | `␣Calgary` 0.52 | ★ `␣EDM` 0.33 | `␣Alberta` 0.83 | `␣Calgary` 0.79 | `␣Calgary` 0.49 |
| 3 | `␣Calgary` 0.45 | `␣Alberta` 0.51 | `␣Edinburgh` 0.33 | `␣Calgary` 0.82 | `␣Alberta` 0.77 | `␣Alberta` 0.48 |
| 4 | ★ `monton` 0.45 | ★ `monton` 0.40 | `␣Alberta` 0.32 | `␣Winnipeg` 0.78 | `␣Winnipeg` 0.72 | `␣Edinburgh` 0.47 |
| 5 | `␣Saskatchewan` 0.45 | `␣Winnipeg` 0.40 | `␣Ed` 0.32 | `␣Ottawa` 0.74 | `␣Ottawa` 0.67 | `␣Toronto` 0.46 |
| 6 | `treeview` 0.44 | `␣Екатеринбург` *Yekaterinburg (Russian)* 0.37 | ★ `Ed` 0.31 | `␣Saskatchewan` 0.73 | `␣Vancouver` 0.67 | `␣Winnipeg` 0.45 |
| 7 | `radient` 0.44 | `盘锦` *Panjin* 0.35 | `.Ed` 0.30 | `␣Vancouver` 0.72 | `␣Toronto` 0.66 | `␣Vancouver` 0.44 |
| 8 | `␣Winnipeg` 0.43 | `锦州` *Jinzhou* 0.34 | `_ED` 0.30 | `␣Toronto` 0.72 | `␣Saskatchewan` 0.64 | `␣Montreal` 0.41 |
| 9 | `cery` 0.41 | `␣Saskatchewan` 0.34 | `␣ED` 0.30 | `␣Ontario` 0.70 | `␣Montreal` 0.63 | `␣Ottawa` 0.40 |
| 10 | `␣Manitoba` 0.40 | `阜新` *Fuxin* 0.34 | `␣Calgary` 0.29 | `␣Manitoba` 0.70 | `␣Manitoba` 0.62 | `Toronto` 0.37 |
| 11 | `elems` 0.40 | `沈阳市` *Shenyang city* 0.33 | `␣EDT` 0.29 | `␣Canadians` 0.69 | `␣Canadian` 0.59 | `␣Saskatchewan` 0.36 |
| 12 | `bson` 0.40 | `辽宁省` *Liaoning province* 0.33 | `␣Eddie` 0.27 | `␣Montreal` 0.68 | `␣Canada` 0.58 | `␣Manitoba` 0.35 |
| 13 | `cati` 0.39 | `␣Manitoba` 0.33 | `␣Éd` 0.27 | `␣Canadian` 0.68 | `␣Ontario` 0.58 | `␣Canada` 0.35 |
| 14 | `atchewan` 0.39 | `呼和浩特` *Hohhot* 0.33 | `_ed` 0.26 | `␣Canada` 0.67 | `␣Sask` 0.58 | `␣Seattle` 0.35 |
| 15 | `达拉` *Dalla- (transliteration)* 0.39 | `内蒙古自治区` *Inner Mongolia Autonomous Region* 0.32 | `.ed` 0.26 | `␣Sask` 0.65 | `␣Denver` 0.54 | `␣Canadian` 0.35 |
| 16 | `aksin` 0.39 | `内蒙古` *Inner Mongolia* 0.32 | `␣edm` 0.26 | `␣Minneapolis` 0.64 | `␣Minneapolis` 0.54 | ★ `monton` 0.35 |
| 17 | `urul` 0.39 | `␣Pekanbaru` 0.31 | `␣Edwards` 0.26 | `␣Aberdeen` 0.63 | `␣Canadians` 0.54 | `␣Denver` 0.34 |
| 18 | `鄂尔多` *Ordo- (Ordos)* 0.38 | `␣Kuala` 0.31 | ★ `␣ed` 0.26 | `␣Melbourne` 0.63 | `␣Quebec` 0.53 | `␣Montréal` 0.34 |
| 19 | `irik` 0.38 | `␣Oilers` 0.31 | `␣Edward` 0.26 | `␣Cree` 0.62 | `␣Melbourne` 0.52 | `␣Ontario` 0.34 |
| 20 | `horia` 0.38 | `=tf` 0.31 | `␣EDF` 0.26 | `␣Denver` 0.62 | `Toronto` 0.51 | `␣Ed` 0.33 |

### Houston (city, 21 controls)

Harness token `␣Houston` (id 15531). Own-spelling pieces: `␣Houston`, `Houston`, `␣h`, `ouston`, `h`, `␣HO`, `UST`, `ON`, `HO`.
Rule G ranks of the own pieces — 24: `␣Houston` #1, `Houston` #4, `␣h` #809, `ouston` #61, `h` #4711, `␣HO` #837, `UST` #16704, `ON` #75444, `HO` #64892; 40: `␣Houston` #1, `Houston` #2, `␣h` #2137, `ouston` #11, `h` #11913, `␣HO` #2194, `UST` #3217, `ON` #76821, `HO` #62515; 57: `␣Houston` #1, `Houston` #2, `␣h` #1522, `ouston` #3, `h` #3878, `␣HO` #38, `UST` #833, `ON` #170507, `HO` #99.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.56; 40: 0.71; 57: 0.86.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Houston` 1.00 | ★ `␣Houston` 1.00 | ★ `␣Houston` 1.00 | ★ `␣Houston` 1.00 | ★ `␣Houston` 1.00 | ★ `␣Houston` 1.00 |
| 2 | `␣Texas` 0.66 | ★ `Houston` 0.72 | ★ `Houston` 0.79 | `␣Texas` 0.84 | `␣Dallas` 0.77 | ★ `Houston` 0.82 |
| 3 | `␣Dallas` 0.59 | `␣Texas` 0.64 | ★ `ouston` 0.40 | `␣Dallas` 0.83 | `␣Texas` 0.75 | `␣Texas` 0.49 |
| 4 | ★ `Houston` 0.58 | `␣Dallas` 0.63 | `␣Texas` 0.37 | `␣Austin` 0.78 | ★ `Houston` 0.74 | ★ `ouston` 0.47 |
| 5 | `␣Texans` 0.54 | `␣Texans` 0.59 | `␣Texans` 0.33 | `␣Travis` 0.74 | `␣Austin` 0.69 | `␣Dallas` 0.46 |
| 6 | `␣Tex` 0.51 | `␣Tex` 0.54 | `Texas` 0.32 | `␣Philadelphia` 0.73 | `␣Tex` 0.63 | `合肥` *Hefei* 0.42 |
| 7 | `␣Austin` 0.49 | `␣Austin` 0.51 | `合肥` *Hefei* 0.30 | `␣Washington` 0.73 | `␣Texans` 0.61 | `␣Austin` 0.42 |
| 8 | `␣Astros` 0.49 | `Texas` 0.51 | `␣Austin` 0.30 | `␣Tex` 0.72 | `␣Cleveland` 0.54 | `␣Texans` 0.39 |
| 9 | `␣Tx` 0.48 | `␣Baylor` 0.47 | `␣Dallas` 0.29 | `␣Detroit` 0.72 | `␣Atlanta` 0.54 | `Texas` 0.39 |
| 10 | `␣TX` 0.48 | `␣TX` 0.47 | `休` *rest* 0.27 | `␣Cleveland` 0.72 | `␣Sydney` 0.53 | `␣Toronto` 0.36 |
| 11 | `␣TEX` 0.45 | ★ `ouston` 0.47 | `␣Hust` 0.27 | `␣Howard` 0.72 | `␣Philadelphia` 0.53 | `合肥市` *Hefei city* 0.35 |
| 12 | `␣Rx` 0.45 | `␣Tx` 0.47 | `合肥市` *Hefei city* 0.26 | `␣Whitney` 0.71 | `␣Baylor` 0.53 | `␣Atlanta` 0.34 |
| 13 | `␣Baylor` 0.44 | `␣Astros` 0.45 | `␣texas` 0.25 | `␣San` 0.71 | `␣Nashville` 0.53 | `␣Philadelphia` 0.34 |
| 14 | `␣tex` 0.44 | `␣TEX` 0.45 | `␣Tex` 0.25 | `␣Los` 0.71 | `␣Detroit` 0.52 | `Dallas` 0.33 |
| 15 | `␣RX` 0.42 | `␣texas` 0.44 | `␣RX` 0.25 | `␣Metro` 0.71 | `␣Oklahoma` 0.52 | `␣Seattle` 0.33 |
| 16 | `Texas` 0.41 | `合肥` *Hefei* 0.43 | `␣TX` 0.25 | `␣City` 0.70 | ★ `ouston` 0.52 | `␣Denver` 0.33 |
| 17 | `␣tx` 0.40 | `␣tex` 0.42 | `␣Rx` 0.24 | `␣American` 0.70 | `␣Gulf` 0.52 | `␣Detroit` 0.33 |
| 18 | `␣Travis` 0.40 | `␣Gulf` 0.42 | `徽州` *Huizhou* 0.24 | `␣Ray` 0.70 | `␣Tulsa` 0.52 | `␣Chicago` 0.32 |
| 19 | `␣dx` 0.39 | `Tex` 0.42 | `␣Hughes` 0.24 | `␣Walker` 0.70 | `␣Chicago` 0.51 | `␣Hyderabad` 0.32 |
| 20 | `合肥` *Hefei* 0.39 | `德州` *Texas (short form); also Dezhou* 0.41 | `␣hx` 0.24 | `␣Jackson` 0.70 | `␣Travis` 0.51 | `␣Miami` 0.32 |

### Louisville (city, 21 controls)

Harness token `␣Louisville` (id 43529). Own-spelling pieces: `␣Louisville`, `Louis`, `ville`, `␣louis`, `l`, `ouis`, `␣LO`, `UIS`, `VILLE`, `LO`.
Rule G ranks of the own pieces — 24: `␣Louisville` #1, `Louis` #143, `ville` #8216, `␣louis` #27, `l` #238964, `ouis` #85, `␣LO` #156356, `UIS` #80269, `VILLE` #19796, `LO` #172433; 40: `␣Louisville` #1, `Louis` #39, `ville` #1035, `␣louis` #64, `l` #144627, `ouis` #155, `␣LO` #6352, `UIS` #161940, `VILLE` #5185, `LO` #15760; 57: `␣Louisville` #1, `Louis` #2, `ville` #6151, `␣louis` #7, `l` #149344, `ouis` #71, `␣LO` #13, `UIS` #1296, `VILLE` #4648, `LO` #28.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.62; 40: 0.72; 57: 0.89.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Louisville` 1.00 | ★ `␣Louisville` 1.00 | ★ `␣Louisville` 1.00 | ★ `␣Louisville` 1.00 | ★ `␣Louisville` 1.00 | ★ `␣Louisville` 1.00 |
| 2 | `␣Kentucky` 0.64 | `␣Kentucky` 0.60 | ★ `Louis` 0.46 | `␣Kentucky` 0.82 | `␣Kentucky` 0.72 | ★ `Louis` 0.48 |
| 3 | `陕西` *Shaanxi* 0.43 | `␣Cincinnati` 0.42 | `␣Louis` 0.40 | `␣Cincinnati` 0.76 | `␣Cincinnati` 0.68 | `␣Louis` 0.45 |
| 4 | `␣Cincinnati` 0.43 | `陕西省` *Shaanxi province* 0.42 | `洛阳` *Luoyang* 0.36 | `␣Nashville` 0.71 | `␣Nashville` 0.59 | `␣Kentucky` 0.44 |
| 5 | `␣Milwaukee` 0.43 | `陕西` *Shaanxi* 0.42 | `␣Kentucky` 0.35 | `␣Pittsburgh` 0.70 | `␣Indianapolis` 0.58 | `␣Louisiana` 0.42 |
| 6 | `陕西省` *Shaanxi province* 0.42 | `␣Milwaukee` 0.41 | `路易斯` *Louis (transliteration)* 0.34 | `␣Tennessee` 0.69 | `␣Tennessee` 0.56 | `洛阳` *Luoyang* 0.41 |
| 7 | `␣Indianapolis` 0.40 | `␣Украины` *of Ukraine (Russian)* 0.39 | ★ `␣louis` 0.34 | `␣Indianapolis` 0.69 | `␣Pittsburgh` 0.56 | `␣Cincinnati` 0.40 |
| 8 | `西安` *Xi'an* 0.40 | `陕` *Shaanxi (short form)* 0.39 | `␣Louisiana` 0.32 | `␣Baltimore` 0.67 | `␣Milwaukee` 0.55 | `␣Liverpool` 0.39 |
| 9 | `␣Nashville` 0.39 | `␣Tennessee` 0.38 | `路易` *Louis (transliteration)* 0.32 | `␣Milwaukee` 0.67 | `␣Madison` 0.54 | ★ `␣louis` 0.36 |
| 10 | `␣Ukraine` 0.38 | `西安` *Xi'an* 0.38 | `洛` *Luo- (transliteration)* 0.29 | `␣Missouri` 0.67 | `␣Missouri` 0.53 | `路易斯` *Louis (transliteration)* 0.36 |
| 11 | `␣Украины` *of Ukraine (Russian)* 0.38 | `␣Indianapolis` 0.38 | `洛阳市` *Luoyang city* 0.28 | `␣Ohio` 0.67 | `␣Memphis` 0.53 | `␣Nashville` 0.35 |
| 12 | `␣Tennessee` 0.37 | `␣Nashville` 0.38 | `␣Lou` 0.28 | `␣Fayette` 0.67 | `␣Chicago` 0.52 | `␣Milwaukee` 0.35 |
| 13 | `␣украин` *start of "Ukrainian" (Russian)* 0.36 | `␣Tampa` 0.37 | ★ `␣LO` 0.27 | `␣Shelby` 0.66 | `␣Lexington` 0.52 | `洛阳市` *Luoyang city* 0.34 |
| 14 | `␣Украина` *Ukraine (Russian)* 0.36 | `␣украин` *start of "Ukrainian" (Russian)* 0.37 | `_LO` 0.27 | `␣Indiana` 0.66 | `␣Indiana` 0.52 | `␣Indianapolis` 0.33 |
| 15 | `␣Київ` *Kyiv (Ukrainian)* 0.36 | `␣Киев` *Kyiv (Russian)* 0.37 | `␣Lore` 0.27 | `␣Madison` 0.65 | `␣Fayette` 0.51 | `西安市` *Xi'an city* 0.33 |
| 16 | `␣Shelby` 0.36 | `␣Луган` *start of "Luhansk" (Russian)* 0.36 | `Lou` 0.27 | `␣Memphis` 0.65 | `␣Baltimore` 0.51 | `␣Pittsburgh` 0.33 |
| 17 | `␣Appalachian` 0.36 | `宝鸡` *Baoji* 0.36 | `␣Louise` 0.27 | `␣Vanderbilt` 0.65 | `␣Knoxville` 0.51 | `␣Louise` 0.32 |
| 18 | `␣Киев` *Kyiv (Russian)* 0.36 | `␣Київ` *Kyiv (Ukrainian)* 0.35 | `␣Liverpool` 0.27 | `␣Louisiana` 0.65 | `␣Ohio` 0.50 | `␣Lou` 0.32 |
| 19 | `␣Fayette` 0.35 | `␣Jacksonville` 0.35 | `␣Loire` 0.27 | `␣Jacksonville` 0.64 | `␣Louisiana` 0.50 | `␣Loire` 0.31 |
| 20 | `宝鸡` *Baoji* 0.35 | `西安市` *Xi'an city* 0.35 | `␣Lois` 0.26 | `␣Atlanta` 0.64 | `␣Shelby` 0.50 | `西安` *Xi'an* 0.31 |

### Shanghai (city, 21 controls)

Harness token `␣Shanghai` (id 35817). Own-spelling pieces: `␣Shanghai`, `Sh`, `anghai`, `␣sh`, `sh`, `␣SH`, `ANG`, `H`, `AI`, `SH`.
Rule G ranks of the own pieces — 24: `␣Shanghai` #1, `Sh` #34586, `anghai` #7, `␣sh` #20073, `sh` #113944, `␣SH` #4901, `ANG` #92674, `H` #145661, `AI` #34906, `SH` #68107; 40: `␣Shanghai` #1, `Sh` #3317, `anghai` #7, `␣sh` #2726, `sh` #21798, `␣SH` #2634, `ANG` #26381, `H` #52039, `AI` #10141, `SH` #14419; 57: `␣Shanghai` #1, `Sh` #51, `anghai` #9, `␣sh` #180, `sh` #212, `␣SH` #65, `ANG` #18705, `H` #175235, `AI` #25746, `SH` #121.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.62; 40: 0.71; 57: 0.88.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Shanghai` 1.00 | ★ `␣Shanghai` 1.00 | ★ `␣Shanghai` 1.00 | ★ `␣Shanghai` 1.00 | ★ `␣Shanghai` 1.00 | ★ `␣Shanghai` 1.00 |
| 2 | `␣Beijing` 0.59 | `在上海` *in Shanghai* 0.61 | `上海` *Shanghai* 0.66 | `␣Beijing` 0.77 | `␣Beijing` 0.71 | `上海` *Shanghai* 0.69 |
| 3 | `␣Jiang` 0.54 | `␣Beijing` 0.61 | `在上海` *in Shanghai* 0.59 | `␣Hong` 0.73 | `在上海` *in Shanghai* 0.66 | `在上海` *in Shanghai* 0.62 |
| 4 | `␣China` 0.53 | `上海` *Shanghai* 0.59 | `上海市` *Shanghai city* 0.56 | `␣China` 0.72 | `␣China` 0.65 | `上海的` *Shanghai's* 0.61 |
| 5 | `␣Guang` 0.52 | `␣Jiang` 0.58 | `上海的` *Shanghai's* 0.56 | `␣Chinese` 0.72 | `␣Seoul` 0.65 | `上海市` *Shanghai city* 0.58 |
| 6 | `在上海` *in Shanghai* 0.51 | `␣China` 0.56 | `和上海` *and Shanghai* 0.52 | `␣Seoul` 0.71 | `␣Hong` 0.64 | `和上海` *and Shanghai* 0.55 |
| 7 | ★ `anghai` 0.50 | ★ `anghai` 0.54 | `␣Shang` 0.46 | `␣Tokyo` 0.70 | `␣Chinese` 0.62 | `␣Beijing` 0.53 |
| 8 | `␣Qing` 0.50 | `␣Qing` 0.54 | `␣Shenzhen` 0.42 | `␣Tian` 0.70 | `␣Tokyo` 0.62 | `␣Shenzhen` 0.52 |
| 9 | `上海` *Shanghai* 0.49 | `␣Tian` 0.53 | ★ `anghai` 0.41 | `␣Wang` 0.70 | `␣Shenzhen` 0.61 | `␣Shang` 0.46 |
| 10 | `␣Huang` 0.49 | `␣Guang` 0.53 | `␣Beijing` 0.41 | `␣Japan` 0.68 | `␣Tian` 0.61 | ★ `anghai` 0.46 |
| 11 | `␣Zhejiang` 0.49 | `␣Zhejiang` 0.53 | `␣China` 0.40 | `␣Dong` 0.68 | `␣Shang` 0.60 | `␣China` 0.45 |
| 12 | `␣Tian` 0.48 | `␣Chinese` 0.53 | `沪` *Hu (Shanghai)* 0.39 | `␣Zhou` 0.68 | `␣Jiang` 0.60 | `␣Shandong` 0.42 |
| 13 | `␣Hong` 0.48 | `上海市` *Shanghai city* 0.52 | `␣γ` 0.39 | `␣Asian` 0.67 | `␣Guang` 0.60 | `沪` *Hu (Shanghai)* 0.40 |
| 14 | `␣Chinese` 0.48 | `␣китай` *start of "Chinese" (Russian)* 0.52 | `␣Shandong` 0.38 | `␣Taiwan` 0.67 | ★ `anghai` 0.59 | `␣Zhejiang` 0.39 |
| 15 | `␣Xin` 0.45 | `␣Zhang` 0.51 | `γ` 0.36 | `␣Yang` 0.67 | `␣Zhang` 0.59 | `␣Seoul` 0.39 |
| 16 | `␣Shang` 0.45 | `␣Shang` 0.51 | `␣Chinese` 0.36 | `␣Manhattan` 0.67 | `上海的` *Shanghai's* 0.59 | `␣Chinese` 0.38 |
| 17 | `␣Zhang` 0.44 | `␣Huang` 0.50 | `␣китай` *start of "Chinese" (Russian)* 0.35 | `␣Shang` 0.66 | `␣Taipei` 0.58 | `␣γ` 0.38 |
| 18 | `␣Zhou` 0.43 | `␣중국` *China (Korean)* 0.49 | `␣Zhejiang` 0.35 | `␣Singapore` 0.66 | `␣Qing` 0.58 | `␣Tokyo` 0.38 |
| 19 | `␣Yuan` 0.43 | `上海的` *Shanghai's* 0.49 | `上海交通大学` *Shanghai Jiao Tong University* 0.34 | `␣Chen` 0.66 | `上海市` *Shanghai city* 0.58 | `␣Taipei` 0.37 |
| 20 | `␣китай` *start of "Chinese" (Russian)* 0.43 | `␣Китай` *China (Russian)* 0.49 | `␣중국` *China (Korean)* 0.34 | `␣Wu` 0.66 | `␣Zhou` 0.57 | `␣Singapore` 0.37 |

### Baltimore (city, 21 controls)

Harness token `␣Baltimore` (id 23199). Own-spelling pieces: `␣Baltimore`, `B`, `altimore`, `␣b`, `b`, `␣BAL`, `TIM`, `ORE`, `BAL`.
Rule G ranks of the own pieces — 24: `␣Baltimore` #1, `B` #234642, `altimore` #3, `␣b` #221723, `b` #234827, `␣BAL` #296, `TIM` #124844, `ORE` #66525, `BAL` #38; 40: `␣Baltimore` #1, `B` #236278, `altimore` #2, `␣b` #204684, `b` #241556, `␣BAL` #9, `TIM` #172950, `ORE` #93048, `BAL` #10; 57: `␣Baltimore` #1, `B` #928, `altimore` #2, `␣b` #4039, `b` #11483, `␣BAL` #3, `TIM` #17066, `ORE` #9882, `BAL` #7.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.49; 40: 0.61; 57: 0.83.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Baltimore` 1.00 | ★ `␣Baltimore` 1.00 | ★ `␣Baltimore` 1.00 | ★ `␣Baltimore` 1.00 | ★ `␣Baltimore` 1.00 | ★ `␣Baltimore` 1.00 |
| 2 | `␣Maryland` 0.63 | ★ `altimore` 0.63 | ★ `altimore` 0.54 | `␣Maryland` 0.86 | `␣Maryland` 0.75 | ★ `altimore` 0.61 |
| 3 | ★ `altimore` 0.58 | `␣Maryland` 0.56 | ★ `␣BAL` 0.43 | `␣Philadelphia` 0.83 | `␣Philadelphia` 0.72 | `␣Maryland` 0.49 |
| 4 | `␣Philadelphia` 0.48 | `␣Balt` 0.48 | `␣Balt` 0.43 | `␣Washington` 0.79 | ★ `altimore` 0.70 | `␣Balt` 0.44 |
| 5 | `␣Orioles` 0.46 | `␣Orioles` 0.41 | `巴尔` *Bal- (transliteration)* 0.42 | `␣Pittsburgh` 0.77 | `␣Washington` 0.64 | `␣Philadelphia` 0.44 |
| 6 | `MARY` 0.45 | `␣Philadelphia` 0.40 | `␣Бал` *Bal- (Russian)* 0.41 | `␣Pennsylvania` 0.76 | `␣Pittsburgh` 0.63 | ★ `␣BAL` 0.42 |
| 7 | `Penn` 0.45 | `␣Бал` *Bal- (Russian)* 0.39 | ★ `BAL` 0.41 | `␣Penn` 0.74 | `␣Ches` 0.58 | `␣Baltic` 0.41 |
| 8 | `\tMD` 0.44 | `巴尔` *Bal- (transliteration)* 0.39 | `␣Maryland` 0.39 | `␣Cleveland` 0.74 | `␣Pennsylvania` 0.58 | `␣Бал` *Bal- (Russian)* 0.39 |
| 9 | `_md` 0.44 | ★ `␣BAL` 0.36 | `␣Bal` 0.39 | `␣Ches` 0.74 | `␣Boston` 0.57 | `␣Bal` 0.39 |
| 10 | `\tmd` 0.43 | ★ `BAL` 0.36 | `-bal` 0.39 | `␣Delaware` 0.74 | `␣Richmond` 0.57 | `巴尔` *Bal- (transliteration)* 0.39 |
| 11 | `␣Balt` 0.42 | `(md` 0.34 | `Bal` 0.38 | `␣Columbia` 0.74 | `␣Georgetown` 0.56 | `␣Boston` 0.39 |
| 12 | `巴尔` *Bal- (transliteration)* 0.42 | `_md` 0.34 | `␣bal` 0.38 | `␣Arlington` 0.74 | `␣Brooklyn` 0.56 | `␣Seattle` 0.38 |
| 13 | `Md` 0.41 | `␣Ches` 0.34 | `_BAL` 0.37 | `␣Boston` 0.74 | `␣Cleveland` 0.56 | ★ `BAL` 0.38 |
| 14 | `(md` 0.41 | `Md` 0.34 | `_bal` 0.37 | `␣Cincinnati` 0.73 | `␣Chicago` 0.56 | `␣Pittsburgh` 0.36 |
| 15 | `␣Penn` 0.40 | `_bal` 0.33 | `平衡` *balance* 0.36 | `␣Georgetown` 0.73 | `␣Arlington` 0.56 | `␣Bali` 0.35 |
| 16 | `mdb` 0.40 | `␣Md` 0.33 | `␣бал` *bal- (Russian)* 0.36 | `␣Virginia` 0.73 | `␣Cincinnati` 0.55 | `-bal` 0.35 |
| 17 | `Philadelphia` 0.40 | `\tMD` 0.33 | `␣balancing` 0.36 | `␣Capitol` 0.73 | `␣Johns` 0.55 | `␣Atlanta` 0.35 |
| 18 | `␣Wilmington` 0.40 | `␣бал` *bal- (Russian)* 0.32 | `bal` 0.35 | `␣Chicago` 0.72 | `␣Seattle` 0.54 | `␣Chicago` 0.34 |
| 19 | `_MD` 0.39 | `_BAL` 0.32 | `␣balanced` 0.35 | `␣Detroit` 0.72 | `␣Minneapolis` 0.54 | `Philadelphia` 0.34 |
| 20 | `/md` 0.38 | `\tmd` 0.32 | `␣Baltic` 0.35 | `␣Madison` 0.72 | `␣Virginia` 0.54 | `␣Bald` 0.34 |

### Halifax (city, 21 controls)

Harness token `␣Halifax` (id 67309). Own-spelling pieces: `␣Halifax`, `Hal`, `ifax`, `␣hal`, `hal`, `␣HAL`, `IF`, `AX`, `HAL`.
Rule G ranks of the own pieces — 24: `␣Halifax` #1, `Hal` #2308, `ifax` #7806, `␣hal` #297, `hal` #9721, `␣HAL` #83, `IF` #72679, `AX` #100878, `HAL` #7009; 40: `␣Halifax` #1, `Hal` #39, `ifax` #2719, `␣hal` #15, `hal` #63, `␣HAL` #11, `IF` #137574, `AX` #63727, `HAL` #121; 57: `␣Halifax` #1, `Hal` #2, `ifax` #145, `␣hal` #5, `hal` #10, `␣HAL` #4, `IF` #136118, `AX` #588, `HAL` #6.
Dropped by the 10% rule (of 248077 tokens) — 24: 21; 40: 21; 57: 21. Length of the query surviving — 24: 0.54; 40: 0.67; 57: 0.91.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Halifax` 1.00 | ★ `␣Halifax` 1.00 | ★ `␣Halifax` 1.00 | ★ `␣Halifax` 1.00 | ★ `␣Halifax` 1.00 | ★ `␣Halifax` 1.00 |
| 2 | `␣Harbour` 0.47 | `␣Hal` 0.40 | ★ `Hal` 0.46 | `␣Kingston` 0.77 | `␣Newfoundland` 0.63 | `␣Hal` 0.46 |
| 3 | `␣Southampton` 0.47 | `␣Cornwall` 0.39 | `␣Hal` 0.45 | `␣Nova` 0.76 | `␣Ottawa` 0.59 | ★ `Hal` 0.44 |
| 4 | `␣Cornwall` 0.46 | `␣Norfolk` 0.38 | ★ `␣HAL` 0.44 | `␣Bedford` 0.76 | `␣Nova` 0.59 | ★ `␣HAL` 0.44 |
| 5 | `␣Newcastle` 0.45 | `␣Southampton` 0.38 | ★ `␣hal` 0.41 | `␣Wellington` 0.76 | `␣Norfolk` 0.57 | `␣Halo` 0.40 |
| 6 | `␣Wellington` 0.44 | `␣Belfast` 0.37 | ★ `HAL` 0.40 | `␣Windsor` 0.75 | `␣Norwich` 0.56 | ★ `␣hal` 0.40 |
| 7 | `␣Bedford` 0.44 | `␣Sunderland` 0.37 | `_hal` 0.40 | `␣Newcastle` 0.74 | `␣Cornwall` 0.56 | ★ `HAL` 0.39 |
| 8 | `␣Defence` 0.43 | `␣Plymouth` 0.36 | `␣Halo` 0.39 | `␣Cornwall` 0.74 | `␣Kingston` 0.55 | `_hal` 0.39 |
| 9 | `␣Centre` 0.43 | `␣Newfoundland` 0.36 | `\tHAL` 0.39 | `␣Allan` 0.74 | `␣Plymouth` 0.55 | `\tHAL` 0.38 |
| 10 | `␣Yorkshire` 0.43 | `␣Atlantic` 0.35 | ★ `hal` 0.38 | `␣Malcolm` 0.74 | `␣Toronto` 0.55 | ★ `hal` 0.37 |
| 11 | `␣Labour` 0.43 | ★ `␣HAL` 0.35 | `␣halo` 0.38 | `␣Newfoundland` 0.73 | `␣Southampton` 0.54 | `␣halo` 0.37 |
| 12 | `␣Kingston` 0.42 | `␣Yorkshire` 0.34 | `_HAL` 0.35 | `␣Hob` 0.73 | `␣Yorkshire` 0.54 | `_HAL` 0.34 |
| 13 | `␣Sunderland` 0.42 | `␣Portsmouth` 0.34 | `卤` *brine, halide* 0.35 | `␣Stanley` 0.73 | `␣Vancouver` 0.54 | `卤` *brine, halide* 0.33 |
| 14 | `␣RAF` 0.42 | `␣Norwich` 0.34 | `␣Halt` 0.31 | `␣North` 0.73 | `␣Canada` 0.54 | `␣Halle` 0.32 |
| 15 | `␣British` 0.41 | ★ `␣hal` 0.34 | `哈尔` *Har- (transliteration, as in Harbin)* 0.31 | `␣British` 0.73 | `␣York` 0.53 | `␣Halt` 0.32 |
| 16 | `␣Gibraltar` 0.41 | `␣Devon` 0.33 | `哈利` *Harry, Hali- (transliteration)* 0.30 | `␣Trinity` 0.73 | `␣Leeds` 0.53 | `␣Vancouver` 0.31 |
| 17 | `␣Hal` 0.41 | `␣Newcastle` 0.33 | `␣halt` 0.30 | `␣Ottawa` 0.73 | `␣Wellington` 0.53 | `␣Hale` 0.31 |
| 18 | `␣Armour` 0.41 | `␣Harbour` 0.32 | `␣Halle` 0.30 | `␣Gordon` 0.72 | `␣Canadian` 0.53 | `␣Toronto` 0.31 |
| 19 | `␣Winston` 0.41 | `␣Wellington` 0.32 | `␣Hale` 0.29 | `␣Downing` 0.72 | `␣Windsor` 0.53 | `␣halt` 0.31 |
| 20 | `␣HM` 0.40 | `␣Isle` 0.32 | `␣halal` 0.28 | `␣Norman` 0.72 | `␣Hal` 0.53 | `哈利` *Harry, Hali- (transliteration)* 0.30 |

### spider (animal, 5 controls)

Harness token `␣spider` (id 33213). Own-spelling pieces: `␣spider`, `sp`, `ider`, `␣Spider`, `Spider`, `␣SP`, `IDER`, `SP`.
Rule G ranks of the own pieces — 24: `␣spider` #1, `sp` #203803, `ider` #148858, `␣Spider` #4, `Spider` #5, `␣SP` #172570, `IDER` #8230, `SP` #240692; 40: `␣spider` #1, `sp` #78934, `ider` #47286, `␣Spider` #4, `Spider` #5, `␣SP` #51859, `IDER` #7275, `SP` #193367; 57: `␣spider` #1, `sp` #24, `ider` #1251, `␣Spider` #2, `Spider` #4, `␣SP` #33, `IDER` #901, `SP` #61.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.83; 40: 0.92; 57: 0.96.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣spider` 1.00 | ★ `␣spider` 1.00 | ★ `␣spider` 1.00 | ★ `␣spider` 1.00 | ★ `␣spider` 1.00 | ★ `␣spider` 1.00 |
| 2 | `␣spiders` 0.81 | `␣spiders` 0.85 | ★ `␣Spider` 0.79 | `␣spiders` 0.84 | `␣spiders` 0.87 | ★ `␣Spider` 0.79 |
| 3 | `蜘蛛` *spider* 0.73 | `蜘蛛` *spider* 0.79 | `蜘蛛` *spider* 0.76 | ★ `␣Spider` 0.79 | ★ `␣Spider` 0.81 | `␣spiders` 0.76 |
| 4 | ★ `␣Spider` 0.71 | ★ `␣Spider` 0.79 | ★ `Spider` 0.76 | `␣monster` 0.63 | `蜘蛛` *spider* 0.71 | `蜘蛛` *spider* 0.75 |
| 5 | ★ `Spider` 0.61 | ★ `Spider` 0.75 | `␣spiders` 0.75 | `␣butterfly` 0.61 | ★ `Spider` 0.66 | ★ `Spider` 0.75 |
| 6 | `蛛` *start of "spider" (second character)* 0.47 | `蛛` *start of "spider" (second character)* 0.56 | `蛛` *start of "spider" (second character)* 0.48 | `␣crawling` 0.61 | `␣craw` 0.54 | `蛛` *start of "spider" (second character)* 0.48 |
| 7 | `␣crawler` 0.47 | `␣crawler` 0.51 | `_sp` 0.36 | `␣turtles` 0.60 | `␣webs` 0.54 | `蜘` *start of "spider" (first character)* 0.36 |
| 8 | `␣spaghetti` 0.45 | `␣webs` 0.49 | `蜘` *start of "spider" (first character)* 0.36 | `␣craw` 0.60 | `␣crawler` 0.53 | `_sp` 0.36 |
| 9 | `␣monster` 0.42 | `␣craw` 0.46 | `/sp` 0.36 | `␣worm` 0.60 | `␣crawling` 0.53 | `␣spinal` 0.36 |
| 10 | `␣lizard` 0.41 | `␣crawling` 0.45 | `(sp` 0.35 | `␣horror` 0.59 | `蛛` *start of "spider" (second character)* 0.53 | `(sp` 0.36 |
| 11 | `␣webs` 0.41 | `爬虫` *reptile; web crawler* 0.43 | `.Sp` 0.34 | `␣dragon` 0.59 | `␣crab` 0.50 | `␣spindle` 0.36 |
| 12 | `␣turtles` 0.40 | `␣crawl` 0.42 | `␣spinal` 0.34 | `␣turtle` 0.58 | `␣crawl` 0.49 | `/sp` 0.35 |
| 13 | `␣teleport` 0.40 | `␣crawled` 0.42 | `␣spindle` 0.34 | `␣monsters` 0.58 | `␣crawled` 0.47 | `␣spaghetti` 0.35 |
| 14 | `␣crawling` 0.40 | `crawler` 0.42 | `␣spaghetti` 0.33 | `␣snake` 0.58 | `␣insect` 0.47 | `␣crawler` 0.35 |
| 15 | `␣butterfly` 0.40 | `蜘` *start of "spider" (first character)* 0.41 | `\tsp` 0.33 | `␣insect` 0.58 | `␣ants` 0.47 | `.Sp` 0.34 |
| 16 | `␣crawl` 0.39 | `␣crab` 0.41 | `.sp` 0.33 | `␣puppet` 0.58 | `␣lizard` 0.46 | `␣spy` 0.33 |
| 17 | `␣trolls` 0.39 | `␣spaghetti` 0.39 | `␣crawler` 0.32 | `␣worms` 0.58 | `␣insects` 0.46 | `\tsp` 0.33 |
| 18 | `␣spinner` 0.39 | `␣lizard` 0.39 | `スパ` *Spa- (Japanese)* 0.32 | `␣robot` 0.58 | `␣web` 0.45 | `␣spam` 0.33 |
| 19 | `␣crawled` 0.38 | `␣пау` 0.38 | `-sp` 0.32 | `␣snakes` 0.57 | `␣frog` 0.44 | `␣spine` 0.32 |
| 20 | `␣monsters` 0.38 | `crawl` 0.38 | `␣сп` *sp- (Russian)* 0.32 | `␣frog` 0.57 | `␣venom` 0.44 | `爬虫` *reptile; web crawler* 0.32 |

### ant (animal, 5 controls)

Harness token `␣ant` (id 3094). Own-spelling pieces: `␣ant`, `ant`, `␣Ant`, `Ant`, `␣ANT`, `ANT`.
Rule G ranks of the own pieces — 24: `␣ant` #1, `ant` #1568, `␣Ant` #38, `Ant` #1345, `␣ANT` #3077, `ANT` #10291; 40: `␣ant` #1, `ant` #96, `␣Ant` #2, `Ant` #1043, `␣ANT` #196, `ANT` #7888; 57: `␣ant` #1, `ant` #9, `␣Ant` #2, `Ant` #6, `␣ANT` #8, `ANT` #23.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.59; 40: 0.83; 57: 0.99.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣ant` 1.00 | ★ `␣ant` 1.00 | ★ `␣ant` 1.00 | ★ `␣ant` 1.00 | ★ `␣ant` 1.00 | ★ `␣ant` 1.00 |
| 2 | `␣ab` 0.80 | ★ `␣Ant` 0.70 | ★ `␣Ant` 0.69 | `␣ab` 0.93 | ★ `␣Ant` 0.77 | ★ `␣Ant` 0.68 |
| 3 | `␣un` 0.79 | `␣anti` 0.63 | `_ant` 0.64 | `␣un` 0.92 | `␣anti` 0.73 | `_ant` 0.64 |
| 4 | `␣ind` 0.79 | `␣pro` 0.60 | `.ant` 0.64 | `␣em` 0.92 | `␣pro` 0.72 | `.ant` 0.64 |
| 5 | `␣am` 0.77 | `␣antic` 0.60 | `␣анти` *anti- (Russian)* 0.62 | `␣pro` 0.92 | `␣an` 0.72 | `␣ants` 0.62 |
| 6 | `␣pro` 0.77 | `␣an` 0.59 | ★ `Ant` 0.61 | `␣am` 0.92 | `␣st` 0.72 | `␣анти` *anti- (Russian)* 0.62 |
| 7 | `␣con` 0.76 | `␣ap` 0.58 | `␣ants` 0.61 | `␣ind` 0.92 | `␣un` 0.71 | ★ `Ant` 0.61 |
| 8 | `␣em` 0.76 | `␣un` 0.58 | ★ `␣ANT` 0.57 | `␣st` 0.92 | `␣ab` 0.71 | ★ `␣ANT` 0.58 |
| 9 | `␣ob` 0.76 | `␣con` 0.58 | ★ `ant` 0.57 | `␣im` 0.92 | `␣am` 0.71 | ★ `ant` 0.57 |
| 10 | `␣res` 0.76 | `␣am` 0.58 | `␣anti` 0.54 | `␣ins` 0.92 | `␣con` 0.71 | `␣anti` 0.54 |
| 11 | `␣inter` 0.76 | `␣st` 0.58 | `␣antenna` 0.53 | `␣res` 0.92 | `␣ch` 0.71 | `␣antenna` 0.54 |
| 12 | `␣im` 0.76 | `␣em` 0.58 | `␣antic` 0.52 | `␣con` 0.92 | `␣a` 0.70 | `␣antic` 0.53 |
| 13 | `␣re` 0.75 | `␣en` 0.58 | `抗` *resist, anti-* 0.52 | `␣ex` 0.91 | `␣ap` 0.70 | `␣antim` 0.52 |
| 14 | `␣st` 0.75 | `␣ab` 0.58 | `␣antim` 0.51 | `␣ob` 0.91 | `␣f` 0.70 | `抗` *resist, anti-* 0.51 |
| 15 | `␣av` 0.75 | `␣a` 0.57 | `␣antif` 0.50 | `␣ch` 0.91 | `␣h` 0.70 | `␣antif` 0.51 |
| 16 | `␣ins` 0.75 | `␣f` 0.57 | `␣ант` *ant- (Russian)* 0.50 | `␣tr` 0.91 | `␣r` 0.70 | `蚂蚁` *ant* 0.50 |
| 17 | `␣ass` 0.75 | `␣r` 0.57 | `蚂蚁` *ant* 0.49 | `␣re` 0.91 | `␣em` 0.70 | `␣ант` *ant- (Russian)* 0.50 |
| 18 | `␣ch` 0.75 | `␣v` 0.57 | `反垄断` *antitrust* 0.49 | `␣av` 0.91 | `␣en` 0.70 | `反垄断` *antitrust* 0.49 |
| 19 | `␣ex` 0.74 | `␣ch` 0.56 | `␣Анти` *anti- (Russian)* 0.49 | `␣ass` 0.91 | `␣v` 0.70 | `_ANT` 0.49 |
| 20 | `␣ap` 0.74 | `␣d` 0.56 | `_ANT` 0.49 | `␣par` 0.91 | `␣ro` 0.70 | `␣antennas` 0.49 |

### bee (animal, 5 controls)

Harness token `␣bee` (id 35997). Own-spelling pieces: `␣bee`, `bee`, `␣Bee`, `B`, `ee`, `␣B`, `EE`.
Rule G ranks of the own pieces — 24: `␣bee` #1, `bee` #3, `␣Bee` #6, `B` #50754, `ee` #1201, `␣B` #64912, `EE` #324; 40: `␣bee` #1, `bee` #3, `␣Bee` #5, `B` #2394, `ee` #55, `␣B` #16550, `EE` #36; 57: `␣bee` #1, `bee` #4, `␣Bee` #2, `B` #2274, `ee` #37, `␣B` #2803, `EE` #61.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.74; 40: 0.83; 57: 0.94.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣bee` 1.00 | ★ `␣bee` 1.00 | ★ `␣bee` 1.00 | ★ `␣bee` 1.00 | ★ `␣bee` 1.00 | ★ `␣bee` 1.00 |
| 2 | `␣bees` 0.77 | `␣bees` 0.78 | ★ `␣Bee` 0.70 | `␣bees` 0.81 | `␣bees` 0.83 | `␣bees` 0.72 |
| 3 | ★ `bee` 0.61 | ★ `bee` 0.70 | `␣bees` 0.70 | ★ `␣Bee` 0.74 | ★ `␣Bee` 0.71 | ★ `␣Bee` 0.71 |
| 4 | `␣hive` 0.59 | `蜜蜂` *honeybee* 0.67 | ★ `bee` 0.68 | `␣honey` 0.72 | `␣honey` 0.66 | ★ `bee` 0.69 |
| 5 | `蜜蜂` *honeybee* 0.57 | ★ `␣Bee` 0.64 | `蜜蜂` *honeybee* 0.62 | `␣insect` 0.66 | ★ `bee` 0.65 | `蜜蜂` *honeybee* 0.63 |
| 6 | ★ `␣Bee` 0.52 | `蜂` *bee* 0.62 | `蜂` *bee* 0.58 | `␣flower` 0.65 | `␣hive` 0.65 | `蜂` *bee* 0.58 |
| 7 | `␣honey` 0.49 | `␣hive` 0.62 | `␣hive` 0.44 | `␣bor` 0.65 | `␣insect` 0.61 | `␣hive` 0.48 |
| 8 | `蜂` *bee* 0.48 | `␣honey` 0.54 | `蜂巢` *beehive* 0.39 | `␣wood` 0.64 | `␣insects` 0.56 | `␣beetle` 0.43 |
| 9 | `␣Hive` 0.41 | `蜂蜜` *honey* 0.52 | `␣Hive` 0.38 | `␣ants` 0.64 | `蜜蜂` *honeybee* 0.56 | `␣honey` 0.40 |
| 10 | `␣ee` 0.41 | `␣Hive` 0.52 | `␣beetle` 0.36 | `␣moth` 0.63 | `␣Honey` 0.53 | `␣Hive` 0.39 |
| 11 | `hive` 0.41 | `hive` 0.50 | `-be` 0.36 | `␣plant` 0.63 | `␣Hive` 0.53 | `蜂巢` *beehive* 0.39 |
| 12 | `蜂蜜` *honey* 0.40 | `蜂巢` *beehive* 0.47 | `␣honey` 0.36 | `␣bat` 0.63 | `␣butterfly` 0.53 | `␣beep` 0.38 |
| 13 | `␣insect` 0.40 | `ผึ้ง` *bee (Thai)* 0.45 | `␣beep` 0.35 | `␣be` 0.63 | `␣ants` 0.53 | `␣beet` 0.36 |
| 14 | `蜂窝` *honeycomb* 0.38 | `␣Honey` 0.45 | `蜂蜜` *honey* 0.35 | `␣flies` 0.63 | `␣beetle` 0.51 | `hive` 0.36 |
| 15 | `␣soo` 0.36 | `␣insect` 0.44 | `hive` 0.35 | `␣bird` 0.63 | `␣butterflies` 0.49 | `-be` 0.36 |
| 16 | `␣insects` 0.36 | `蜂窝` *honeycomb* 0.43 | `蜂窝` *honeycomb* 0.35 | `␣tree` 0.63 | `␣swarm` 0.48 | `␣bead` 0.36 |
| 17 | `␣neem` 0.36 | `␣꿀` *honey (Korean)* 0.39 | `\tbe` 0.33 | `␣farmer` 0.62 | `ผึ้ง` *bee (Thai)* 0.48 | `蜂蜜` *honey* 0.35 |
| 18 | `␣beep` 0.36 | `␣insects` 0.38 | `be` 0.33 | `␣sting` 0.62 | `␣beet` 0.48 | `蜂窝` *honeycomb* 0.34 |
| 19 | `eee` 0.35 | `昆虫` *insect* 0.37 | `␣beet` 0.33 | `␣butterfly` 0.62 | `␣moth` 0.48 | `␣be` 0.34 |
| 20 | `␣elm` 0.34 | `␣beetle` 0.36 | `(be` 0.32 | `␣flowers` 0.62 | `␣mosquito` 0.47 | `␣beacon` 0.34 |

### dog (animal, 5 controls)

Harness token `␣dog` (id 5388). Own-spelling pieces: `␣dog`, `dog`, `␣Dog`, `Dog`, `␣DO`, `G`, `DOG`.
Rule G ranks of the own pieces — 24: `␣dog` #1, `dog` #7, `␣Dog` #2, `Dog` #12, `␣DO` #2191, `G` #196086, `DOG` #5833; 40: `␣dog` #1, `dog` #4, `␣Dog` #2, `Dog` #6, `␣DO` #284, `G` #145113, `DOG` #22; 57: `␣dog` #1, `dog` #2, `␣Dog` #3, `Dog` #4, `␣DO` #71, `G` #215946, `DOG` #15.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.44; 40: 0.73; 57: 0.93.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣dog` 1.00 | ★ `␣dog` 1.00 | ★ `␣dog` 1.00 | ★ `␣dog` 1.00 | ★ `␣dog` 1.00 | ★ `␣dog` 1.00 |
| 2 | ★ `␣Dog` 0.71 | ★ `␣Dog` 0.78 | ★ `dog` 0.80 | ★ `␣Dog` 0.90 | ★ `␣Dog` 0.84 | ★ `dog` 0.81 |
| 3 | `␣dogs` 0.66 | `␣dogs` 0.74 | ★ `␣Dog` 0.80 | `␣car` 0.86 | `␣dogs` 0.83 | ★ `␣Dog` 0.81 |
| 4 | `␣Dogs` 0.57 | ★ `dog` 0.67 | ★ `Dog` 0.76 | `␣bar` 0.85 | `␣Dogs` 0.67 | ★ `Dog` 0.76 |
| 5 | `␣puppy` 0.47 | `␣Dogs` 0.63 | `狗` *dog* 0.73 | `␣hard` 0.85 | `␣canine` 0.66 | `狗` *dog* 0.74 |
| 6 | `␣puppies` 0.45 | ★ `Dog` 0.62 | `␣dogs` 0.70 | `␣hit` 0.85 | `␣pet` 0.65 | `␣dogs` 0.72 |
| 7 | ★ `dog` 0.42 | `␣canine` 0.57 | `狗的` *the dog's* 0.63 | `␣black` 0.85 | ★ `dog` 0.60 | `狗的` *the dog's* 0.64 |
| 8 | `狗` *dog* 0.41 | `狗` *dog* 0.55 | `␣Dogs` 0.58 | `␣white` 0.85 | `␣horse` 0.60 | `␣Dogs` 0.58 |
| 9 | `␣собаки` *dogs (Russian)* 0.38 | `小狗` *puppy* 0.52 | `狗狗` *doggy* 0.56 | `␣man` 0.85 | `␣animal` 0.60 | `狗狗` *doggy* 0.58 |
| 10 | `␣hell` 0.38 | `␣собаки` *dogs (Russian)* 0.51 | `犬` *dog (formal)* 0.55 | `␣dogs` 0.84 | `␣cat` 0.59 | `␣собака` *dog (Russian)* 0.57 |
| 11 | `小狗` *puppy* 0.37 | `狗的` *the dog's* 0.50 | `dogs` 0.54 | `␣horse` 0.84 | `␣man` 0.57 | `犬` *dog (formal)* 0.56 |
| 12 | ★ `Dog` 0.37 | `␣соба` *start of "dog" (Russian)* 0.50 | `␣собака` *dog (Russian)* 0.54 | `␣pet` 0.84 | `␣sc` 0.56 | `␣canine` 0.56 |
| 13 | `␣punk` 0.37 | `狗狗` *doggy* 0.50 | `小狗` *puppy* 0.53 | `␣side` 0.84 | `␣st` 0.56 | `dogs` 0.55 |
| 14 | `␣соба` *start of "dog" (Russian)* 0.36 | `␣собака` *dog (Russian)* 0.50 | `␣canine` 0.52 | `␣real` 0.84 | `␣pets` 0.56 | `小狗` *puppy* 0.53 |
| 15 | `␣perros` 0.36 | `犬` *dog (formal)* 0.50 | ★ `DOG` 0.51 | `␣band` 0.84 | `␣hard` 0.55 | `␣собаки` *dogs (Russian)* 0.53 |
| 16 | `␣Fuck` 0.36 | `␣puppy` 0.49 | `␣собаки` *dogs (Russian)* 0.51 | `␣point` 0.84 | `␣car` 0.55 | ★ `DOG` 0.52 |
| 17 | `␣bullshit` 0.36 | `dogs` 0.48 | `␣собак` *of dogs (Russian)* 0.49 | `␣run` 0.84 | `␣out` 0.55 | `␣соба` *start of "dog" (Russian)* 0.51 |
| 18 | `␣canine` 0.35 | `␣собак` *of dogs (Russian)* 0.48 | `␣соба` *start of "dog" (Russian)* 0.48 | `␣star` 0.84 | `␣tr` 0.55 | `สุนัข` *dog (Thai)* 0.51 |
| 19 | `犬` *dog (formal)* 0.35 | `␣perros` 0.47 | `สุนัข` *dog (Thai)* 0.47 | `␣left` 0.84 | `␣sn` 0.55 | `␣собак` *of dogs (Russian)* 0.50 |
| 20 | `狗的` *the dog's* 0.35 | `␣puppies` 0.45 | `␣chien` 0.44 | `␣call` 0.84 | `␣gr` 0.55 | `␣chien` 0.47 |

### horse (animal, 5 controls)

Harness token `␣horse` (id 14780). Own-spelling pieces: `␣horse`, `horse`, `␣Horse`, `H`, `orse`, `␣HOR`, `SE`, `HOR`.
Rule G ranks of the own pieces — 24: `␣horse` #1, `horse` #5, `␣Horse` #3, `H` #178068, `orse` #1179, `␣HOR` #83, `SE` #217016, `HOR` #267; 40: `␣horse` #1, `horse` #4, `␣Horse` #3, `H` #213328, `orse` #73, `␣HOR` #66, `SE` #241293, `HOR` #120; 57: `␣horse` #1, `horse` #2, `␣Horse` #3, `H` #67777, `orse` #24, `␣HOR` #28, `SE` #70150, `HOR` #38.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.49; 40: 0.77; 57: 0.92.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣horse` 1.00 | ★ `␣horse` 1.00 | ★ `␣horse` 1.00 | ★ `␣horse` 1.00 | ★ `␣horse` 1.00 | ★ `␣horse` 1.00 |
| 2 | `␣horses` 0.76 | `␣horses` 0.83 | ★ `horse` 0.75 | `␣horses` 0.90 | `␣horses` 0.89 | ★ `horse` 0.76 |
| 3 | ★ `␣Horse` 0.73 | ★ `␣Horse` 0.78 | ★ `␣Horse` 0.73 | ★ `␣Horse` 0.88 | ★ `␣Horse` 0.82 | ★ `␣Horse` 0.73 |
| 4 | `␣лоша` *start of "horse" (Russian)* 0.57 | ★ `horse` 0.73 | `␣horses` 0.70 | `␣car` 0.86 | ★ `horse` 0.71 | `␣horses` 0.71 |
| 5 | ★ `horse` 0.52 | `␣лоша` *start of "horse" (Russian)* 0.63 | `␣Pferde` 0.48 | `␣run` 0.85 | `␣riding` 0.68 | `␣caballo` 0.49 |
| 6 | `马车` *horse cart* 0.49 | `␣chevaux` 0.59 | `␣caballo` 0.47 | `␣head` 0.85 | `␣cow` 0.62 | `␣Pferde` 0.48 |
| 7 | `␣chevaux` 0.49 | `␣Pferde` 0.56 | `␣chevaux` 0.46 | `␣dog` 0.84 | `␣cattle` 0.62 | `␣Pferd` 0.47 |
| 8 | `␣riding` 0.49 | `骑马` *horse riding* 0.56 | `␣лоша` *start of "horse" (Russian)* 0.46 | `␣bar` 0.84 | `␣car` 0.61 | `␣horsepower` 0.46 |
| 9 | `␣hors` 0.48 | `␣riding` 0.55 | `馬` *horse (traditional)* 0.46 | `␣flat` 0.84 | `␣rode` 0.61 | `␣лоша` *start of "horse" (Russian)* 0.46 |
| 10 | `␣ngựa` 0.47 | `␣ngựa` 0.54 | `␣Pferd` 0.45 | `␣side` 0.84 | `␣hors` 0.60 | `␣chevaux` 0.45 |
| 11 | `ม้า` *horse (Thai)* 0.46 | `␣caballo` 0.53 | `␣horsepower` 0.44 | `␣road` 0.84 | `␣sheep` 0.60 | `馬` *horse (traditional)* 0.45 |
| 12 | `匹马` *a horse (with measure word)* 0.46 | `␣Pferd` 0.52 | `␣ngựa` 0.43 | `␣hard` 0.84 | `␣dog` 0.60 | `␣ngựa` 0.44 |
| 13 | `␣rider` 0.45 | `马车` *horse cart* 0.52 | `␣Pfer` 0.42 | `␣hand` 0.84 | `␣animal` 0.58 | `␣Pfer` 0.42 |
| 14 | `␣racing` 0.44 | `ม้า` *horse (Thai)* 0.52 | `␣cavallo` 0.41 | `␣land` 0.84 | `␣racing` 0.58 | `␣cavallo` 0.41 |
| 15 | `␣carriage` 0.44 | `␣cavalry` 0.51 | `马` *horse* 0.39 | `␣arm` 0.83 | `␣rider` 0.58 | `匹马` *a horse (with measure word)* 0.39 |
| 16 | `␣Caval` 0.44 | `␣rider` 0.51 | `骑马` *horse riding* 0.39 | `␣half` 0.83 | `␣hoof` 0.57 | `的马` *the horse's* 0.39 |
| 17 | `␣wheel` 0.44 | `匹马` *a horse (with measure word)* 0.50 | `匹马` *a horse (with measure word)* 0.38 | `␣foot` 0.83 | `␣bicycle` 0.56 | `ม้า` *horse (Thai)* 0.38 |
| 18 | `騎` *ride (traditional)* 0.44 | `␣kuda` 0.50 | `的马` *the horse's* 0.38 | `␣man` 0.83 | `␣cavalry` 0.56 | `骑马` *horse riding* 0.38 |
| 19 | `␣Pferde` 0.43 | `␣rode` 0.50 | `ม้า` *horse (Thai)* 0.37 | `␣house` 0.83 | `␣лоша` *start of "horse" (Russian)* 0.56 | `␣hors` 0.38 |
| 20 | `␣mounted` 0.43 | `騎` *ride (traditional)* 0.49 | `␣hors` 0.37 | `␣home` 0.83 | `␣pony` 0.56 | `马` *horse* 0.37 |

### bird (animal, 5 controls)

Harness token `␣bird` (id 11619). Own-spelling pieces: `␣bird`, `bird`, `␣Bird`, `Bird`, `␣B`, `IRD`, `B`.
Rule G ranks of the own pieces — 24: `␣bird` #1, `bird` #8, `␣Bird` #3, `Bird` #17, `␣B` #49213, `IRD` #692, `B` #241073; 40: `␣bird` #1, `bird` #5, `␣Bird` #3, `Bird` #13, `␣B` #52116, `IRD` #329, `B` #247915; 57: `␣bird` #1, `bird` #3, `␣Bird` #2, `Bird` #7, `␣B` #14137, `IRD` #52, `B` #241166.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.57; 40: 0.80; 57: 0.91.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣bird` 1.00 | ★ `␣bird` 1.00 | ★ `␣bird` 1.00 | ★ `␣bird` 1.00 | ★ `␣bird` 1.00 | ★ `␣bird` 1.00 |
| 2 | `␣birds` 0.79 | `␣birds` 0.86 | ★ `␣Bird` 0.75 | `␣birds` 0.91 | `␣birds` 0.91 | ★ `bird` 0.75 |
| 3 | ★ `␣Bird` 0.67 | ★ `␣Bird` 0.79 | ★ `bird` 0.73 | ★ `␣Bird` 0.85 | ★ `␣Bird` 0.83 | ★ `␣Bird` 0.75 |
| 4 | `␣пти` *start of "bird" (Russian)* 0.63 | `鳥` *bird (traditional)* 0.76 | `␣birds` 0.73 | `␣fly` 0.80 | `␣Birds` 0.77 | `␣birds` 0.75 |
| 5 | `鸟类` *birds (class)* 0.63 | ★ `bird` 0.76 | `鸟` *bird* 0.72 | `␣cloud` 0.79 | ★ `bird` 0.74 | `鸟` *bird* 0.72 |
| 6 | `鳥` *bird (traditional)* 0.62 | `鸟类` *birds (class)* 0.74 | `鳥` *bird (traditional)* 0.71 | `␣flying` 0.79 | `鳥` *bird (traditional)* 0.68 | `鳥` *bird (traditional)* 0.71 |
| 7 | `␣Birds` 0.60 | `␣Birds` 0.73 | ★ `Bird` 0.70 | `␣air` 0.79 | `birds` 0.66 | ★ `Bird` 0.69 |
| 8 | ★ `bird` 0.55 | `␣пти` *start of "bird" (Russian)* 0.73 | `鸟类` *birds (class)* 0.66 | `␣wind` 0.78 | `␣pigeon` 0.66 | `鸟类` *birds (class)* 0.66 |
| 9 | `小鸟` *little bird* 0.53 | `␣птицы` *birds (Russian)* 0.70 | `␣пти` *start of "bird" (Russian)* 0.60 | `␣dog` 0.78 | `␣feather` 0.64 | `␣пти` *start of "bird" (Russian)* 0.62 |
| 10 | `␣feathers` 0.53 | `鸟` *bird* 0.69 | `␣Birds` 0.60 | `␣wing` 0.78 | `␣burung` 0.64 | `␣Birds` 0.58 |
| 11 | `␣птицы` *birds (Russian)* 0.53 | `birds` 0.69 | `鸟儿` *birdie* 0.56 | `␣green` 0.78 | `␣eagle` 0.64 | `鸟儿` *birdie* 0.57 |
| 12 | `␣burung` 0.51 | `␣птиц` *of birds (Russian)* 0.68 | `birds` 0.56 | `␣wild` 0.78 | `␣feathers` 0.63 | `birds` 0.56 |
| 13 | `鸟` *bird* 0.51 | ★ `Bird` 0.67 | `␣птиц` *of birds (Russian)* 0.55 | `␣Birds` 0.78 | `鸟类` *birds (class)* 0.63 | `␣burung` 0.55 |
| 14 | `birds` 0.51 | `␣burung` 0.66 | `小鸟` *little bird* 0.54 | `␣shot` 0.77 | `␣pige` 0.63 | `␣птиц` *of birds (Russian)* 0.54 |
| 15 | `␣feather` 0.50 | `鸟儿` *birdie* 0.64 | `␣птицы` *birds (Russian)* 0.53 | `␣blue` 0.77 | `␣chicken` 0.63 | `␣птицы` *birds (Russian)* 0.53 |
| 16 | `␣птиц` *of birds (Russian)* 0.49 | `小鸟` *little bird* 0.63 | `␣burung` 0.52 | `␣wings` 0.77 | `␣flying` 0.62 | `小鸟` *little bird* 0.53 |
| 17 | ★ `Bird` 0.48 | `␣oiseaux` 0.62 | `␣oiseaux` 0.50 | `␣flight` 0.77 | `␣пти` *start of "bird" (Russian)* 0.62 | `␣oiseaux` 0.52 |
| 18 | `鸟儿` *birdie* 0.48 | `的小鸟` *the little bird* 0.59 | `的小鸟` *the little bird* 0.46 | `␣ball` 0.77 | `␣птиц` *of birds (Russian)* 0.60 | `的小鸟` *the little bird* 0.46 |
| 19 | `␣pigeon` 0.47 | `␣feathers` 0.58 | `飞鸟` *flying bird* 0.38 | `␣yellow` 0.76 | `␣wing` 0.60 | `␣aves` 0.39 |
| 20 | `的小鸟` *the little bird* 0.46 | `飞鸟` *flying bird* 0.56 | `␣aves` 0.38 | `␣sky` 0.76 | `␣flies` 0.60 | `飞鸟` *flying bird* 0.38 |

### gold (metal, 4 controls)

Harness token `␣gold` (id 6414). Own-spelling pieces: `␣gold`, `gold`, `␣Gold`, `Gold`, `␣GOLD`, `G`, `OLD`.
Rule G ranks of the own pieces — 24: `␣gold` #1, `gold` #6, `␣Gold` #2, `Gold` #1062, `␣GOLD` #3, `G` #116526, `OLD` #134446; 40: `␣gold` #1, `gold` #3, `␣Gold` #2, `Gold` #11, `␣GOLD` #4, `G` #60596, `OLD` #81428; 57: `␣gold` #1, `gold` #2, `␣Gold` #3, `Gold` #4, `␣GOLD` #6, `G` #95615, `OLD` #3442.
Dropped by the 10% rule (of 248077 tokens) — 24: 4; 40: 4; 57: 4. Length of the query surviving — 24: 0.41; 40: 0.60; 57: 0.88.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣gold` 1.00 | ★ `␣gold` 1.00 | ★ `␣gold` 1.00 | ★ `␣gold` 1.00 | ★ `␣gold` 1.00 | ★ `␣gold` 1.00 |
| 2 | ★ `␣Gold` 0.64 | ★ `␣Gold` 0.74 | ★ `gold` 0.83 | ★ `␣Gold` 0.91 | ★ `␣Gold` 0.86 | ★ `gold` 0.85 |
| 3 | ★ `␣GOLD` 0.54 | ★ `gold` 0.65 | ★ `␣Gold` 0.78 | `␣silver` 0.90 | `␣golden` 0.79 | ★ `␣Gold` 0.79 |
| 4 | `␣golden` 0.53 | ★ `␣GOLD` 0.61 | ★ `Gold` 0.73 | `␣golden` 0.87 | `␣silver` 0.77 | ★ `Gold` 0.74 |
| 5 | `␣Golden` 0.42 | `␣golden` 0.60 | `_gold` 0.64 | `␣yellow` 0.83 | `␣Golden` 0.70 | `_gold` 0.67 |
| 6 | ★ `gold` 0.41 | `␣Golden` 0.52 | ★ `␣GOLD` 0.63 | `␣blue` 0.83 | ★ `gold` 0.66 | ★ `␣GOLD` 0.66 |
| 7 | `␣Goldberg` 0.41 | `_gold` 0.52 | `␣зол` *start of "gold" (Russian)* 0.62 | `␣Golden` 0.83 | ★ `␣GOLD` 0.65 | `␣зол` *start of "gold" (Russian)* 0.65 |
| 8 | `␣Goldman` 0.37 | `.gold` 0.51 | `.gold` 0.62 | `␣white` 0.83 | `␣platinum` 0.65 | `.gold` 0.65 |
| 9 | `␣jewelry` 0.37 | `␣зол` *start of "gold" (Russian)* 0.50 | `␣золото` *gold (Russian)* 0.59 | `␣bar` 0.82 | `␣copper` 0.64 | `␣golden` 0.64 |
| 10 | `␣world` 0.36 | `␣золото` *gold (Russian)* 0.49 | `金的` *gold's* 0.59 | `␣master` 0.82 | `␣Silver` 0.63 | `␣золото` *gold (Russian)* 0.64 |
| 11 | `␣AU` 0.36 | ★ `Gold` 0.47 | `的金` *of gold* 0.59 | `␣green` 0.82 | `␣bronze` 0.63 | `␣золота` *of gold (Russian)* 0.62 |
| 12 | `␣vàng` 0.36 | `金色的` *golden* 0.47 | `␣золота` *of gold (Russian)* 0.59 | `␣star` 0.82 | `␣coins` 0.62 | `的金` *of gold* 0.62 |
| 13 | `␣الذهب` *gold (Arabic)* 0.36 | `␣золота` *of gold (Russian)* 0.47 | `␣golden` 0.58 | `␣real` 0.81 | `␣treasure` 0.59 | `金的` *gold's* 0.61 |
| 14 | `␣game` 0.36 | `␣الذهب` *gold (Arabic)* 0.47 | `金` *gold* 0.58 | `␣world` 0.81 | `␣yellow` 0.59 | `␣الذهب` *gold (Arabic)* 0.59 |
| 15 | `␣magic` 0.35 | `␣vàng` 0.45 | `在金` *in gold* 0.55 | `␣light` 0.81 | `␣metal` 0.59 | `金色` *golden colour* 0.58 |
| 16 | `␣winner` 0.35 | `黄金` *gold (precious metal)* 0.45 | `金色` *golden colour* 0.55 | `␣game` 0.81 | `␣coin` 0.58 | `金の` *of gold (Japanese)* 0.57 |
| 17 | `␣Winner` 0.35 | `␣Goldman` 0.44 | `金の` *of gold (Japanese)* 0.54 | `␣black` 0.81 | `␣wealth` 0.58 | `金色的` *golden* 0.57 |
| 18 | `␣Score` 0.35 | `金色` *golden colour* 0.44 | `ゴールド` *gold (Japanese)* 0.53 | `␣power` 0.80 | `␣rich` 0.58 | `金` *gold* 0.57 |
| 19 | `␣Au` 0.35 | `的黄金` *of gold (precious metal)* 0.44 | `金色的` *golden* 0.53 | `␣Silver` 0.80 | `␣money` 0.57 | `ゴールド` *gold (Japanese)* 0.57 |
| 20 | `␣diamonds` 0.35 | `的金` *of gold* 0.44 | `␣الذهب` *gold (Arabic)* 0.53 | `␣brand` 0.80 | `␣medals` 0.57 | `␣골드` *gold (Korean)* 0.55 |

### copper (metal, 4 controls)

Harness token `␣copper` (id 22561). Own-spelling pieces: `␣copper`, `c`, `opper`, `␣Copper`, `C`, `␣COP`, `PER`, `OP`.
Rule G ranks of the own pieces — 24: `␣copper` #1, `c` #217830, `opper` #12, `␣Copper` #2, `C` #240533, `␣COP` #54117, `PER` #221484, `OP` #225928; 40: `␣copper` #1, `c` #208322, `opper` #7, `␣Copper` #2, `C` #192094, `␣COP` #908, `PER` #44292, `OP` #119564; 57: `␣copper` #1, `c` #2826, `opper` #12, `␣Copper` #3, `C` #7085, `␣COP` #59, `PER` #69682, `OP` #4496.
Dropped by the 10% rule (of 248077 tokens) — 24: 4; 40: 4; 57: 4. Length of the query surviving — 24: 0.53; 40: 0.66; 57: 0.89.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣copper` 1.00 | ★ `␣copper` 1.00 | ★ `␣copper` 1.00 | ★ `␣copper` 1.00 | ★ `␣copper` 1.00 | ★ `␣copper` 1.00 |
| 2 | ★ `␣Copper` 0.67 | ★ `␣Copper` 0.76 | `铜` *copper* 0.81 | ★ `␣Copper` 0.87 | ★ `␣Copper` 0.85 | `铜` *copper* 0.83 |
| 3 | `銅` *copper (traditional)* 0.52 | `銅` *copper (traditional)* 0.66 | ★ `␣Copper` 0.80 | `␣metal` 0.81 | `銅` *copper (traditional)* 0.72 | ★ `␣Copper` 0.82 |
| 4 | `铜` *copper* 0.43 | `铜` *copper* 0.65 | `銅` *copper (traditional)* 0.76 | `␣silver` 0.81 | `␣metal` 0.70 | `銅` *copper (traditional)* 0.79 |
| 5 | `␣cobre` 0.41 | `␣cobre` 0.52 | `␣Cu` 0.61 | `␣iron` 0.80 | `␣bronze` 0.70 | `␣Cu` 0.59 |
| 6 | `␣solder` 0.41 | `␣Cu` 0.48 | `Cu` 0.55 | `␣gold` 0.79 | `␣silver` 0.67 | `␣cobre` 0.57 |
| 7 | `␣CUDA` 0.40 | ★ `opper` 0.44 | `␣cobre` 0.53 | `␣bronze` 0.77 | `␣metals` 0.66 | `Cu` 0.52 |
| 8 | `␣bronze` 0.38 | `Cu` 0.38 | `␣cu` 0.51 | `␣steel` 0.76 | `␣metallic` 0.64 | `␣cu` 0.49 |
| 9 | `␣Cu` 0.37 | `␣bronze` 0.38 | `_cu` 0.47 | `␣stone` 0.75 | `␣gold` 0.64 | `␣bronze` 0.47 |
| 10 | `␣koper` 0.36 | `青铜` *bronze* 0.36 | `cu` 0.44 | `␣mining` 0.74 | `␣Cu` 0.63 | `_cu` 0.44 |
| 11 | `␣zinc` 0.36 | `␣koper` 0.36 | `␣CU` 0.41 | `␣mines` 0.74 | `␣iron` 0.63 | ★ `opper` 0.44 |
| 12 | ★ `opper` 0.35 | `铜陵` *Tongling* 0.35 | ★ `opper` 0.40 | `␣bar` 0.73 | `␣nickel` 0.63 | `cu` 0.42 |
| 13 | `␣cuda` 0.34 | `␣zinc` 0.34 | `黄瓜` *cucumber* 0.37 | `␣row` 0.73 | `␣brass` 0.62 | `␣brass` 0.41 |
| 14 | `␣transistor` 0.34 | `␣metall` 0.33 | `␣koper` 0.37 | `␣Iron` 0.73 | `␣metall` 0.61 | `␣koper` 0.40 |
| 15 | `.cuda` 0.34 | `␣metals` 0.33 | `␣ку` *ku- (Russian)* 0.36 | `␣Cu` 0.73 | `␣zinc` 0.61 | `␣CU` 0.40 |
| 16 | `␣GPU` 0.33 | `␣brass` 0.33 | `␣cucumber` 0.36 | `␣powder` 0.73 | `␣steel` 0.60 | `青铜` *bronze* 0.39 |
| 17 | `␣Kup` 0.33 | `cuda` 0.32 | `CU` 0.36 | `␣car` 0.73 | `␣Metal` 0.58 | `␣cucumber` 0.38 |
| 18 | `gpu` 0.31 | `␣Kup` 0.31 | `␣Ку` *Ku- (Russian)* 0.35 | `␣mine` 0.73 | `␣Bronze` 0.57 | `␣metal` 0.37 |
| 19 | `␣silicone` 0.31 | `␣solder` 0.31 | `崔` *Cui (surname)* 0.34 | `␣blue` 0.72 | `␣alloy` 0.56 | `␣aluminum` 0.36 |
| 20 | `␣coating` 0.31 | `_cu` 0.31 | `␣bronze` 0.34 | `␣side` 0.72 | `的金属` *the metal's, metallic* 0.56 | `␣silver` 0.35 |

### iron (metal, 4 controls)

Harness token `␣iron` (id 10679). Own-spelling pieces: `␣iron`, `iron`, `␣Iron`, `Iron`, `␣IR`, `ON`, `IRON`.
Rule G ranks of the own pieces — 24: `␣iron` #1, `iron` #4, `␣Iron` #2, `Iron` #19, `␣IR` #3505, `ON` #13886, `IRON` #743; 40: `␣iron` #1, `iron` #3, `␣Iron` #2, `Iron` #8, `␣IR` #430, `ON` #101901, `IRON` #17; 57: `␣iron` #1, `iron` #3, `␣Iron` #2, `Iron` #5, `␣IR` #52, `ON` #63300, `IRON` #11.
Dropped by the 10% rule (of 248077 tokens) — 24: 4; 40: 4; 57: 4. Length of the query surviving — 24: 0.47; 40: 0.73; 57: 0.92.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣iron` 1.00 | ★ `␣iron` 1.00 | ★ `␣iron` 1.00 | ★ `␣iron` 1.00 | ★ `␣iron` 1.00 | ★ `␣iron` 1.00 |
| 2 | ★ `␣Iron` 0.64 | ★ `␣Iron` 0.81 | ★ `␣Iron` 0.82 | ★ `␣Iron` 0.90 | ★ `␣Iron` 0.87 | ★ `␣Iron` 0.83 |
| 3 | `␣steel` 0.57 | ★ `iron` 0.72 | ★ `iron` 0.77 | `␣steel` 0.89 | `␣steel` 0.79 | ★ `iron` 0.78 |
| 4 | ★ `iron` 0.54 | `鐵` *iron (traditional)* 0.69 | `铁` *iron* 0.77 | `␣metal` 0.86 | `␣metal` 0.74 | `鐵` *iron (traditional)* 0.77 |
| 5 | `␣fer` 0.53 | `的铁` *of iron* 0.67 | ★ `Iron` 0.77 | `␣hard` 0.86 | ★ `iron` 0.71 | `铁` *iron* 0.77 |
| 6 | `␣ironic` 0.48 | `鉄` *iron (Japanese)* 0.65 | `鐵` *iron (traditional)* 0.76 | `␣fer` 0.86 | `鉄` *iron (Japanese)* 0.69 | ★ `Iron` 0.77 |
| 7 | `鐵` *iron (traditional)* 0.46 | `␣steel` 0.62 | `的铁` *of iron* 0.73 | `␣red` 0.85 | `鐵` *iron (traditional)* 0.68 | `的铁` *of iron* 0.75 |
| 8 | `␣ste` 0.45 | ★ `Iron` 0.60 | `鉄` *iron (Japanese)* 0.69 | `␣ste` 0.85 | `␣fer` 0.67 | `鉄` *iron (Japanese)* 0.71 |
| 9 | `␣hard` 0.44 | `␣الحديد` *iron (Arabic)* 0.59 | `铁的` *iron's* 0.65 | `␣bar` 0.84 | `的铁` *of iron* 0.66 | `铁的` *iron's* 0.67 |
| 10 | `␣fe` 0.44 | `␣hierro` 0.58 | `␣hierro` 0.60 | `␣arm` 0.84 | `␣Steel` 0.65 | `␣hierro` 0.63 |
| 11 | `␣rust` 0.42 | `铁的` *iron's* 0.57 | ★ `IRON` 0.58 | `␣power` 0.84 | `␣ironic` 0.64 | `␣الحديد` *iron (Arabic)* 0.61 |
| 12 | `␣heavy` 0.41 | `␣ironic` 0.57 | `␣irony` 0.58 | `␣man` 0.84 | `␣copper` 0.63 | `␣железо` *iron (Russian)* 0.61 |
| 13 | `␣metal` 0.41 | `␣желез` *start of "iron" (Russian)* 0.55 | `␣железо` *iron (Russian)* 0.58 | `␣cut` 0.84 | `␣metallic` 0.61 | ★ `IRON` 0.60 |
| 14 | `␣pit` 0.40 | `铁` *iron* 0.55 | `␣желез` *start of "iron" (Russian)* 0.58 | `␣side` 0.83 | `␣Metal` 0.61 | `␣irony` 0.60 |
| 15 | `鉄` *iron (Japanese)* 0.40 | `␣sắt` 0.52 | `␣الحديد` *iron (Arabic)* 0.57 | `␣black` 0.83 | `␣metals` 0.60 | `␣желез` *start of "iron" (Russian)* 0.60 |
| 16 | `␣ferr` 0.40 | `␣irony` 0.52 | `␣железа` *of iron (Russian)* 0.56 | `␣turn` 0.83 | `␣ferr` 0.60 | `␣sắt` 0.59 |
| 17 | `␣cr` 0.40 | ★ `IRON` 0.51 | `␣sắt` 0.56 | `␣stone` 0.83 | `␣الحديد` *iron (Arabic)* 0.59 | `␣железа` *of iron (Russian)* 0.59 |
| 18 | `␣sl` 0.40 | `␣fer` 0.50 | `␣ironic` 0.56 | `␣heavy` 0.83 | `␣ironically` 0.59 | `␣ironic` 0.57 |
| 19 | ★ `Iron` 0.39 | `钢铁` *iron and steel* 0.49 | `中铁` *China Railway (Group)* 0.53 | `␣fire` 0.83 | `␣irony` 0.58 | `中铁` *China Railway (Group)* 0.55 |
| 20 | `␣sn` 0.39 | `␣железо` *iron (Russian)* 0.49 | `␣آهن` *iron (Persian)* 0.44 | `␣real` 0.83 | `␣rust` 0.58 | `เหล็ก` *iron, steel (Thai)* 0.49 |

### lead (metal, 4 controls)

Harness token `␣lead` (id 2895). Own-spelling pieces: `␣lead`, `lead`, `␣Lead`, `Lead`, `␣LE`, `AD`, `LE`.
Rule G ranks of the own pieces — 24: `␣lead` #1, `lead` #246, `␣Lead` #6, `Lead` #2692, `␣LE` #20569, `AD` #87274, `LE` #123873; 40: `␣lead` #1, `lead` #6, `␣Lead` #5, `Lead` #117, `␣LE` #7598, `AD` #123976, `LE` #155813; 57: `␣lead` #1, `lead` #2, `␣Lead` #3, `Lead` #4, `␣LE` #393, `AD` #184018, `LE` #1865.
Dropped by the 10% rule (of 248077 tokens) — 24: 4; 40: 4; 57: 4. Length of the query surviving — 24: 0.54; 40: 0.81; 57: 0.99.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣lead` 1.00 | ★ `␣lead` 1.00 | ★ `␣lead` 1.00 | ★ `␣lead` 1.00 | ★ `␣lead` 1.00 | ★ `␣lead` 1.00 |
| 2 | `␣leading` 0.84 | `␣leads` 0.86 | ★ `lead` 0.85 | `␣led` 0.94 | `␣leads` 0.90 | ★ `lead` 0.85 |
| 3 | `␣led` 0.82 | `␣leading` 0.82 | ★ `␣Lead` 0.83 | `␣leading` 0.94 | `␣leading` 0.87 | ★ `␣Lead` 0.83 |
| 4 | `␣leads` 0.76 | `␣led` 0.81 | ★ `Lead` 0.80 | `␣head` 0.92 | `␣led` 0.87 | ★ `Lead` 0.80 |
| 5 | `␣following` 0.73 | ★ `␣Lead` 0.76 | `␣leads` 0.80 | `␣set` 0.91 | ★ `␣Lead` 0.80 | `␣leads` 0.80 |
| 6 | ★ `␣Lead` 0.72 | ★ `lead` 0.67 | `_lead` 0.71 | `␣leads` 0.91 | `␣head` 0.74 | `_lead` 0.71 |
| 7 | `␣head` 0.72 | `␣leader` 0.64 | `铅` *lead, the metal* 0.67 | `␣run` 0.91 | `␣over` 0.72 | `铅` *lead, the metal* 0.68 |
| 8 | `␣along` 0.71 | `␣head` 0.62 | `␣Leads` 0.67 | `␣end` 0.90 | `␣as` 0.71 | `␣Leads` 0.67 |
| 9 | `␣set` 0.70 | `␣Led` 0.61 | `leads` 0.64 | `␣made` 0.90 | `␣leader` 0.71 | `leads` 0.64 |
| 10 | `␣hold` 0.70 | `␣Leads` 0.59 | `␣led` 0.64 | `␣hold` 0.90 | `␣in` 0.71 | `␣led` 0.64 |
| 11 | `␣followed` 0.69 | `␣headed` 0.58 | `␣leading` 0.63 | `␣form` 0.90 | `␣put` 0.71 | `␣leading` 0.64 |
| 12 | `␣through` 0.69 | `␣Leading` 0.58 | `␣führen` 0.59 | `␣over` 0.90 | `␣made` 0.71 | `␣führen` 0.59 |
| 13 | `␣run` 0.69 | `␣as` 0.57 | `␣dẫn` 0.58 | `␣left` 0.90 | `␣set` 0.71 | `␣dẫn` 0.58 |
| 14 | `␣acting` 0.69 | `␣put` 0.57 | `␣führt` 0.53 | `␣second` 0.90 | `␣out` 0.70 | `␣führt` 0.53 |
| 15 | `␣follow` 0.69 | `␣over` 0.57 | `leading` 0.53 | `␣first` 0.90 | `␣form` 0.70 | `鉛` *lead, the metal (Japanese)* 0.53 |
| 16 | `␣taking` 0.69 | `␣taking` 0.57 | `鉛` *lead, the metal (Japanese)* 0.52 | `␣side` 0.90 | `␣an` 0.70 | `leading` 0.53 |
| 17 | `␣supporting` 0.69 | `␣in` 0.56 | `␣приводит` *leads to (Russian)* 0.51 | `␣front` 0.90 | `␣one` 0.70 | `␣приводит` *leads to (Russian)* 0.51 |
| 18 | `␣joining` 0.68 | `␣co` 0.56 | `リード` *lead (Japanese, as in "to lead")* 0.51 | `␣part` 0.90 | `␣taking` 0.70 | `リード` *lead (Japanese, as in "to lead")* 0.51 |
| 19 | `␣found` 0.68 | `␣take` 0.56 | `␣приводят` *lead to (Russian)* 0.50 | `␣hand` 0.90 | `␣take` 0.70 | `␣приводят` *lead to (Russian)* 0.51 |
| 20 | `␣opening` 0.68 | `␣set` 0.56 | `␣Leading` 0.49 | `␣high` 0.90 | `␣up` 0.70 | `␣يؤدي` *leads to (Arabic)* 0.49 |

### silver (metal, 4 controls)

Harness token `␣silver` (id 14527). Own-spelling pieces: `␣silver`, `silver`, `␣Silver`, `Silver`, `␣SIL`, `VER`, `S`, `IL`.
Rule G ranks of the own pieces — 24: `␣silver` #1, `silver` #8, `␣Silver` #3, `Silver` #5, `␣SIL` #25, `VER` #119920, `S` #187748, `IL` #148629; 40: `␣silver` #1, `silver` #4, `␣Silver` #2, `Silver` #6, `␣SIL` #37, `VER` #31947, `S` #237031, `IL` #198869; 57: `␣silver` #1, `silver` #2, `␣Silver` #4, `Silver` #7, `␣SIL` #22, `VER` #6816, `S` #199899, `IL` #9541.
Dropped by the 10% rule (of 248077 tokens) — 24: 4; 40: 4; 57: 4. Length of the query surviving — 24: 0.40; 40: 0.59; 57: 0.87.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣silver` 1.00 | ★ `␣silver` 1.00 | ★ `␣silver` 1.00 | ★ `␣silver` 1.00 | ★ `␣silver` 1.00 | ★ `␣silver` 1.00 |
| 2 | `银色` *silver colour* 0.55 | ★ `␣Silver` 0.68 | ★ `silver` 0.81 | `␣gold` 0.90 | ★ `␣Silver` 0.83 | ★ `silver` 0.84 |
| 3 | ★ `␣Silver` 0.54 | `银色` *silver colour* 0.68 | `银` *silver* 0.77 | ★ `␣Silver` 0.87 | `␣gold` 0.77 | ★ `␣Silver` 0.79 |
| 4 | `銀` *silver (traditional)* 0.54 | ★ `silver` 0.67 | ★ `␣Silver` 0.77 | `␣Gold` 0.82 | `␣copper` 0.67 | `银色` *silver colour* 0.78 |
| 5 | ★ `Silver` 0.50 | `銀` *silver (traditional)* 0.62 | `银色` *silver colour* 0.77 | `␣blue` 0.82 | ★ `silver` 0.66 | `银` *silver* 0.77 |
| 6 | `银` *silver* 0.47 | ★ `Silver` 0.59 | `銀` *silver (traditional)* 0.75 | `␣metal` 0.82 | `␣metal` 0.66 | `銀` *silver (traditional)* 0.76 |
| 7 | `␣сере` *start of "silver" (Russian)* 0.47 | `银` *silver* 0.59 | ★ `Silver` 0.74 | `␣white` 0.81 | `␣metallic` 0.63 | ★ `Silver` 0.75 |
| 8 | ★ `silver` 0.44 | `␣серебря` *start of "silver" (adj., Russian)* 0.55 | `␣серебря` *start of "silver" (adj., Russian)* 0.64 | `␣copper` 0.81 | `␣bronze` 0.63 | `␣серебря` *start of "silver" (adj., Russian)* 0.68 |
| 9 | `␣серебря` *start of "silver" (adj., Russian)* 0.43 | `␣сере` *start of "silver" (Russian)* 0.55 | `␣сере` *start of "silver" (Russian)* 0.61 | `␣bar` 0.81 | `银色` *silver colour* 0.62 | `␣сере` *start of "silver" (Russian)* 0.64 |
| 10 | `白银` *silver (precious metal)* 0.40 | `白银` *silver (precious metal)* 0.49 | `ilver` 0.54 | `␣light` 0.81 | `␣Gold` 0.62 | `ilver` 0.59 |
| 11 | `␣bạc` 0.38 | `ilver` 0.49 | `白银` *silver (precious metal)* 0.53 | `␣iron` 0.80 | `␣golden` 0.62 | `白银` *silver (precious metal)* 0.58 |
| 12 | `ilver` 0.37 | `␣сереб` *start of "silver" (Russian)* 0.44 | `シルバー` *silver (Japanese)* 0.53 | `␣star` 0.80 | `␣platinum` 0.62 | `シルバー` *silver (Japanese)* 0.55 |
| 13 | `シルバー` *silver (Japanese)* 0.35 | `␣bạc` 0.44 | `银子` *silver (money)* 0.49 | `␣yellow` 0.80 | `␣sterling` 0.60 | `␣сереб` *start of "silver" (Russian)* 0.52 |
| 14 | `␣сереб` *start of "silver" (Russian)* 0.34 | `シルバー` *silver (Japanese)* 0.43 | `␣сереб` *start of "silver" (Russian)* 0.48 | `␣golden` 0.80 | `銀` *silver (traditional)* 0.59 | `银子` *silver (money)* 0.51 |
| 15 | `␣argento` 0.33 | `␣Silber` 0.42 | `␣Silber` 0.46 | `␣fair` 0.79 | `␣metals` 0.59 | `␣argento` 0.51 |
| 16 | `␣prata` 0.33 | `␣argent` 0.41 | `␣argento` 0.45 | `␣black` 0.79 | `␣white` 0.57 | `␣Silber` 0.49 |
| 17 | `␣sterling` 0.31 | `银币` *silver coin* 0.41 | `␣Сере` *start of "silver" (Russian)* 0.44 | `␣side` 0.79 | `␣coins` 0.57 | `␣argent` 0.49 |
| 18 | `␣Сере` *start of "silver" (Russian)* 0.30 | `␣argento` 0.40 | `银币` *silver coin* 0.44 | `␣green` 0.79 | `␣nickel` 0.56 | `银币` *silver coin* 0.49 |
| 19 | `␣argent` 0.30 | `␣Сере` *start of "silver" (Russian)* 0.40 | `␣argent` 0.44 | `␣red` 0.79 | `␣iron` 0.56 | `␣Сере` *start of "silver" (Russian)* 0.47 |
| 20 | `银子` *silver (money)* 0.29 | `银子` *silver (money)* 0.39 | `␣bạc` 0.44 | `␣row` 0.79 | `␣steel` 0.56 | `␣bạc` 0.46 |

### November (month, 8 controls)

Harness token `␣November` (id 6492). Own-spelling pieces: `␣November`, `November`, `␣november`, `nov`, `ember`, `␣NOV`, `EMBER`, `NO`, `V`.
Rule G ranks of the own pieces — 24: `␣November` #1, `November` #59460, `␣november` #22193, `nov` #34, `ember` #191126, `␣NOV` #26647, `EMBER` #84062, `NO` #237053, `V` #226088; 40: `␣November` #1, `November` #44, `␣november` #15, `nov` #3, `ember` #157559, `␣NOV` #11, `EMBER` #54642, `NO` #126810, `V` #238986; 57: `␣November` #1, `November` #2, `␣november` #5, `nov` #12, `ember` #4305, `␣NOV` #9, `EMBER` #7193, `NO` #84, `V` #38176.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.16; 40: 0.25; 57: 0.52.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣November` 1.00 | ★ `␣November` 1.00 | ★ `␣November` 1.00 | ★ `␣November` 1.00 | ★ `␣November` 1.00 | ★ `␣November` 1.00 |
| 2 | `␣Nov` 0.40 | `␣Nov` 0.46 | ★ `November` 0.61 | `␣October` 0.98 | `␣October` 0.94 | ★ `November` 0.80 |
| 3 | `␣Nuovo` 0.38 | ★ `nov` 0.39 | `␣novembre` 0.54 | `␣December` 0.98 | `␣December` 0.94 | `␣October` 0.78 |
| 4 | `创新性` *innovativeness* 0.36 | `␣nov` 0.38 | `␣Nov` 0.53 | `␣September` 0.97 | `␣September` 0.92 | `␣December` 0.77 |
| 5 | `␣نوفمبر` *November (Arabic)* 0.36 | `␣Novel` 0.36 | ★ `␣november` 0.48 | `␣January` 0.96 | `␣January` 0.91 | `␣September` 0.76 |
| 6 | `␣nuov` 0.35 | `-Nov` 0.36 | `Nov` 0.47 | `␣February` 0.95 | `␣February` 0.90 | `␣February` 0.71 |
| 7 | `␣nov` 0.34 | `␣novembre` 0.35 | `-Nov` 0.46 | `␣April` 0.95 | `␣April` 0.86 | `␣January` 0.70 |
| 8 | `␣novel` 0.34 | `␣novembro` 0.34 | `␣ноября` *of November (Russian)* 0.46 | `␣July` 0.95 | `␣July` 0.85 | `␣July` 0.67 |
| 9 | `とおり` *as, exactly as (Japanese)* 0.34 | `␣novel` 0.34 | ★ `␣NOV` 0.45 | `␣August` 0.94 | `␣June` 0.84 | `␣April` 0.66 |
| 10 | `␣nouve` 0.34 | `␣نوفمبر` *November (Arabic)* 0.34 | `␣noviembre` 0.44 | `␣June` 0.94 | `␣August` 0.83 | `␣June` 0.65 |
| 11 | `␣Novembro` 0.34 | ★ `␣NOV` 0.33 | `␣nov` 0.43 | `␣March` 0.94 | `␣March` 0.83 | `␣August` 0.64 |
| 12 | `␣innov` 0.34 | `␣ноября` *of November (Russian)* 0.33 | ★ `nov` 0.43 | `␣May` 0.90 | `␣Nov` 0.74 | ★ `␣november` 0.63 |
| 13 | `新颖` *novel, new* 0.34 | `␣noviembre` 0.32 | `␣novembro` 0.42 | `␣Nov` 0.88 | `␣May` 0.74 | `October` 0.62 |
| 14 | `␣novelist` 0.34 | `␣novelty` 0.31 | `␣نوفمبر` *November (Arabic)* 0.41 | `␣New` 0.87 | `␣Feb` 0.71 | `␣novembre` 0.62 |
| 15 | `はっきり` *clearly (Japanese)* 0.34 | ★ `␣november` 0.30 | `␣Novel` 0.41 | `␣Mark` 0.87 | `␣Oct` 0.69 | `十一月` *November* 0.61 |
| 16 | `␣новое` *new (Russian)* 0.34 | `␣Nova` 0.30 | `十一月` *November* 0.39 | `␣Day` 0.87 | `␣month` 0.68 | `December` 0.60 |
| 17 | `ままで` *as it is, until (Japanese)* 0.34 | `␣novice` 0.29 | `␣Novembre` 0.38 | `␣Fall` 0.87 | `␣months` 0.68 | `September` 0.58 |
| 18 | `非得` *must, insist on* 0.34 | `␣Нов` *Nov- (Russian)* 0.29 | `␣novel` 0.37 | `␣General` 0.86 | `␣Jan` 0.65 | `␣March` 0.56 |
| 19 | `냥` 0.34 | `新颖` *novel, new* 0.29 | `␣ноя` *Nov (Russian)* 0.36 | `␣Year` 0.86 | `␣New` 0.65 | `␣ноября` *of November (Russian)* 0.55 |
| 20 | `seiten` 0.33 | `␣нов` *nov- (Russian), new* 0.29 | `␣ноябре` *in November (Russian)* 0.35 | `␣Ann` 0.86 | `␣Dec` 0.65 | `␣noviembre` 0.53 |

### February (month, 8 controls)

Harness token `␣February` (id 7165). Own-spelling pieces: `␣February`, `February`, `␣fe`, `bruary`, `fe`, `␣FEB`, `RU`, `ARY`, `F`, `EB`.
Rule G ranks of the own pieces — 24: `␣February` #1, `February` #2, `␣fe` #215940, `bruary` #13695, `fe` #51927, `␣FEB` #726, `RU` #5098, `ARY` #216794, `F` #3709, `EB` #25886; 40: `␣February` #1, `February` #2, `␣fe` #155451, `bruary` #242, `fe` #10666, `␣FEB` #22, `RU` #6145, `ARY` #168390, `F` #515, `EB` #6653; 57: `␣February` #1, `February` #2, `␣fe` #100, `bruary` #120, `fe` #189, `␣FEB` #18, `RU` #31176, `ARY` #55070, `F` #647, `EB` #10013.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.20; 40: 0.28; 57: 0.51.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣February` 1.00 | ★ `␣February` 1.00 | ★ `␣February` 1.00 | ★ `␣February` 1.00 | ★ `␣February` 1.00 | ★ `␣February` 1.00 |
| 2 | ★ `February` 0.40 | ★ `February` 0.50 | ★ `February` 0.64 | `␣January` 0.97 | `␣January` 0.94 | ★ `February` 0.81 |
| 3 | `<think>` 0.38 | `␣Februar` 0.40 | `␣Feb` 0.50 | `␣December` 0.96 | `␣December` 0.90 | `␣January` 0.79 |
| 4 | `XX` 0.37 | `二月` *February* 0.37 | `␣Februar` 0.49 | `␣November` 0.95 | `␣November` 0.90 | `␣December` 0.72 |
| 5 | `XXXX` 0.37 | `Feb` 0.36 | `␣février` 0.48 | `␣October` 0.95 | `␣April` 0.89 | `␣April` 0.72 |
| 6 | `XXXXXXXX` 0.36 | `␣février` 0.36 | `␣febrero` 0.45 | `␣September` 0.94 | `␣March` 0.88 | `␣November` 0.71 |
| 7 | `表情` *facial expression, emoji* 0.36 | `␣Feb` 0.36 | `␣февраля` *of February (Russian)* 0.45 | `␣March` 0.94 | `␣October` 0.87 | `␣March` 0.70 |
| 8 | `什么意思` *what does it mean* 0.35 | `二是` *secondly* 0.35 | `␣febbraio` 0.44 | `␣April` 0.94 | `␣September` 0.86 | `␣September` 0.67 |
| 9 | `嗯` *um, mm* 0.35 | `␣февраля` *of February (Russian)* 0.33 | `Feb` 0.43 | `␣July` 0.93 | `␣June` 0.83 | `␣Feb` 0.67 |
| 10 | `␣../../` 0.35 | `␣febrero` 0.31 | `二月` *February* 0.41 | `␣June` 0.92 | `␣July` 0.82 | `␣October` 0.67 |
| 11 | `你好` *hello* 0.35 | `␣febbraio` 0.31 | `␣februari` 0.40 | `␣August` 0.91 | `␣Feb` 0.82 | `␣Februar` 0.65 |
| 12 | `为什么` *why* 0.34 | `第二` *second* 0.31 | `␣فبراير` *February (Arabic)* 0.40 | `␣May` 0.86 | `␣August` 0.79 | `␣June` 0.65 |
| 13 | `xxxxxxxx` 0.34 | `␣فبراير` *February (Arabic)* 0.31 | `␣fevereiro` 0.38 | `␣Year` 0.85 | `␣May` 0.74 | `␣July` 0.65 |
| 14 | `句子` *sentence* 0.34 | `二` *two* 0.30 | `␣фев` *Feb (Russian)* 0.38 | `␣Day` 0.84 | `␣Jan` 0.68 | `January` 0.63 |
| 15 | `</think>` 0.34 | `第二章` *chapter two* 0.30 | `␣Februari` 0.37 | `␣Last` 0.83 | `␣month` 0.67 | `二月` *February* 0.61 |
| 16 | `提到` *mention* 0.34 | `第二个` *the second one* 0.29 | `␣febru` 0.36 | `␣Time` 0.83 | ★ `February` 0.65 | `␣August` 0.59 |
| 17 | `何` *what, which* 0.34 | `.Second` 0.28 | `␣феврале` *in February (Russian)* 0.36 | `␣New` 0.83 | `␣months` 0.65 | `␣février` 0.56 |
| 18 | `那么` *then, so* 0.34 | `␣febru` 0.28 | ★ `␣FEB` 0.35 | `␣Spring` 0.82 | `␣Wednesday` 0.64 | `December` 0.55 |
| 19 | `␣############` 0.33 | `Second` 0.28 | `␣Febru` 0.34 | `␣year` 0.82 | `␣Nov` 0.63 | `April` 0.55 |
| 20 | `␣README` 0.33 | `二次` *second time* 0.28 | `␣Febrero` 0.34 | `␣First` 0.82 | `␣Spring` 0.63 | `November` 0.54 |

### January (month, 8 controls)

Harness token `␣January` (id 5869). Own-spelling pieces: `␣January`, `January`, `␣jan`, `uary`, `jan`, `␣JAN`, `U`, `ARY`, `J`, `AN`.
Rule G ranks of the own pieces — 24: `␣January` #1, `January` #13, `␣jan` #2, `uary` #41349, `jan` #6, `␣JAN` #3, `U` #179689, `ARY` #113453, `J` #112582, `AN` #47176; 40: `␣January` #1, `January` #10, `␣jan` #3, `uary` #937, `jan` #11, `␣JAN` #4, `U` #178283, `ARY` #59623, `J` #99249, `AN` #67493; 57: `␣January` #1, `January` #2, `␣jan` #5, `uary` #800, `jan` #18, `␣JAN` #9, `U` #102111, `ARY` #62813, `J` #540, `AN` #2940.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.18; 40: 0.29; 57: 0.54.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣January` 1.00 | ★ `␣January` 1.00 | ★ `␣January` 1.00 | ★ `␣January` 1.00 | ★ `␣January` 1.00 | ★ `␣January` 1.00 |
| 2 | ★ `␣jan` 0.42 | `␣Jan` 0.48 | ★ `January` 0.67 | `␣February` 0.97 | `␣February` 0.94 | ★ `January` 0.82 |
| 3 | ★ `␣JAN` 0.41 | ★ `␣jan` 0.46 | `␣Jan` 0.60 | `␣December` 0.97 | `␣December` 0.92 | `␣February` 0.79 |
| 4 | `␣Jan` 0.41 | ★ `␣JAN` 0.45 | `␣janvier` 0.58 | `␣November` 0.96 | `␣November` 0.91 | `␣December` 0.75 |
| 5 | `-Jan` 0.35 | `␣janvier` 0.42 | ★ `␣jan` 0.54 | `␣October` 0.95 | `␣October` 0.86 | `␣November` 0.70 |
| 6 | ★ `jan` 0.35 | `␣enero` 0.42 | `Jan` 0.54 | `␣September` 0.94 | `␣April` 0.86 | `␣Januar` 0.66 |
| 7 | `␣Janet` 0.34 | `␣Januar` 0.41 | `␣Januar` 0.53 | `␣April` 0.94 | `␣September` 0.85 | `␣April` 0.66 |
| 8 | `␣januari` 0.30 | `␣января` *of January (Russian)* 0.40 | `␣января` *of January (Russian)* 0.52 | `␣March` 0.93 | `␣March` 0.84 | `␣October` 0.66 |
| 9 | `␣январе` *in January (Russian)* 0.30 | `-Jan` 0.38 | ★ `␣JAN` 0.52 | `␣July` 0.93 | `␣July` 0.80 | `␣July` 0.66 |
| 10 | `␣Januar` 0.30 | ★ `January` 0.38 | `␣januari` 0.48 | `␣June` 0.92 | `␣June` 0.80 | `␣September` 0.65 |
| 11 | `␣Jana` 0.30 | ★ `jan` 0.37 | `␣gennaio` 0.48 | `␣August` 0.91 | `␣August` 0.76 | `␣June` 0.64 |
| 12 | `␣janvier` 0.29 | `␣janu` 0.37 | `␣enero` 0.47 | `␣May` 0.87 | `␣Feb` 0.75 | `February` 0.62 |
| 13 | ★ `January` 0.29 | `␣januari` 0.37 | `-Jan` 0.46 | `␣Year` 0.86 | `␣Jan` 0.75 | `␣janvier` 0.61 |
| 14 | `␣enero` 0.29 | `␣gennaio` 0.36 | `␣janeiro` 0.46 | `␣Jan` 0.84 | `␣May` 0.71 | `␣Jan` 0.60 |
| 15 | `␣janu` 0.28 | `␣Jana` 0.34 | `␣Januari` 0.45 | `␣Day` 0.84 | `␣month` 0.68 | `␣March` 0.59 |
| 16 | `␣Январ` *start of "January" (Russian)* 0.28 | `␣Januari` 0.34 | `␣يناير` *January (Arabic)* 0.43 | `␣New` 0.84 | ★ `January` 0.67 | `␣января` *of January (Russian)* 0.59 |
| 17 | `␣январ` *start of "January" (Russian)* 0.27 | `␣janeiro` 0.33 | `␣januar` 0.43 | `␣year` 0.84 | `␣months` 0.65 | `December` 0.58 |
| 18 | `␣जान` 0.26 | `␣يناير` *January (Arabic)* 0.32 | ★ `jan` 0.43 | `␣Winter` 0.84 | `␣Winter` 0.65 | `␣Januari` 0.57 |
| 19 | `␣января` *of January (Russian)* 0.26 | `␣январе` *in January (Russian)* 0.32 | `␣январ` *start of "January" (Russian)* 0.43 | `␣Nov` 0.83 | `␣Year` 0.64 | `␣August` 0.57 |
| 20 | `元旦` *New Year's Day* 0.26 | `␣stycznia` 0.32 | `␣janu` 0.41 | `␣Time` 0.83 | `␣Nov` 0.64 | `␣januari` 0.55 |

### December (month, 8 controls)

Harness token `␣December` (id 6443). Own-spelling pieces: `␣December`, `December`, `␣december`, `dec`, `ember`, `␣DE`, `CE`, `MBER`, `DE`.
Rule G ranks of the own pieces — 24: `␣December` #1, `December` #24, `␣december` #32, `dec` #1013, `ember` #987, `␣DE` #1699, `CE` #99589, `MBER` #731, `DE` #14244; 40: `␣December` #1, `December` #7, `␣december` #6, `dec` #15, `ember` #5284, `␣DE` #1181, `CE` #24784, `MBER` #4762, `DE` #3890; 57: `␣December` #1, `December` #2, `␣december` #6, `dec` #10, `ember` #5230, `␣DE` #284, `CE` #43045, `MBER` #35359, `DE` #365.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.19; 40: 0.29; 57: 0.56.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣December` 1.00 | ★ `␣December` 1.00 | ★ `␣December` 1.00 | ★ `␣December` 1.00 | ★ `␣December` 1.00 | ★ `␣December` 1.00 |
| 2 | `(dec` 0.37 | `␣Dec` 0.43 | ★ `December` 0.69 | `␣November` 0.98 | `␣November` 0.94 | ★ `December` 0.82 |
| 3 | `␣декабря` *of December (Russian)* 0.30 | `(dec` 0.42 | `␣Dec` 0.60 | `␣January` 0.97 | `␣January` 0.92 | `␣November` 0.77 |
| 4 | `.Dec` 0.29 | `␣декабря` *of December (Russian)* 0.39 | `Dec` 0.56 | `␣October` 0.96 | `␣February` 0.90 | `␣January` 0.75 |
| 5 | `␣decoder` 0.27 | `_dec` 0.39 | `␣décembre` 0.54 | `␣February` 0.96 | `␣October` 0.90 | `␣February` 0.72 |
| 6 | `␣Декабрь` *December (Russian)* 0.27 | ★ `␣december` 0.39 | ★ `␣december` 0.53 | `␣September` 0.95 | `␣September` 0.87 | `␣October` 0.69 |
| 7 | `␣Dec` 0.27 | ★ `December` 0.39 | `_dec` 0.53 | `␣April` 0.94 | `␣April` 0.83 | `␣September` 0.67 |
| 8 | `DEC` 0.26 | `␣diciembre` 0.37 | `␣декабря` *of December (Russian)* 0.52 | `␣July` 0.93 | `␣March` 0.80 | ★ `␣december` 0.65 |
| 9 | `␣decryption` 0.26 | `.dec` 0.37 | `.Dec` 0.52 | `␣March` 0.92 | `␣July` 0.80 | `␣Dezember` 0.64 |
| 10 | `␣Decoder` 0.26 | `DEC` 0.37 | ★ `dec` 0.52 | `␣June` 0.92 | `␣June` 0.80 | `␣July` 0.63 |
| 11 | `-Dec` 0.26 | `.Dec` 0.36 | `(dec` 0.51 | `␣August` 0.92 | `␣August` 0.79 | `␣June` 0.62 |
| 12 | `.dec` 0.25 | `_DEC` 0.35 | `DEC` 0.51 | `␣May` 0.87 | `␣May` 0.70 | `␣April` 0.62 |
| 13 | `␣decay` 0.25 | `␣décembre` 0.35 | `_Dec` 0.50 | `␣Year` 0.85 | `␣Dec` 0.70 | `十二月` *December* 0.61 |
| 14 | `␣деко` 0.25 | `_Dec` 0.35 | `␣DEC` 0.50 | `␣Dec` 0.85 | `␣Feb` 0.70 | `November` 0.61 |
| 15 | `_Dec` 0.25 | ★ `dec` 0.35 | `.dec` 0.49 | `␣year` 0.84 | `␣Christmas` 0.68 | `␣décembre` 0.60 |
| 16 | `␣diciembre` 0.24 | `␣Christmas` 0.33 | `-Dec` 0.49 | `␣Day` 0.84 | `␣month` 0.67 | `␣декабря` *of December (Russian)* 0.59 |
| 17 | `␣decoding` 0.24 | `Dec` 0.33 | `_DEC` 0.49 | `␣New` 0.84 | `␣months` 0.66 | `January` 0.59 |
| 18 | `十二月` *December* 0.24 | `␣DEC` 0.33 | `␣Dezember` 0.49 | `␣Mark` 0.84 | ★ `December` 0.65 | `␣August` 0.57 |
| 19 | `␣décembre` 0.24 | `␣ديسمبر` *December (Arabic)* 0.33 | `␣dec` 0.49 | `␣Winter` 0.83 | `␣Winter` 0.65 | `␣March` 0.55 |
| 20 | `衰` *decline, wane* 0.24 | `␣Декабрь` *December (Russian)* 0.33 | `␣diciembre` 0.46 | `␣Time` 0.83 | `␣Nov` 0.65 | `␣diciembre` 0.55 |

### October (month, 8 controls)

Harness token `␣October` (id 6324). Own-spelling pieces: `␣October`, `October`, `␣oct`, `ober`, `oct`, `␣OCT`, `O`, `BER`, `CT`.
Rule G ranks of the own pieces — 24: `␣October` #1, `October` #58, `␣oct` #3, `ober` #1506, `oct` #13, `␣OCT` #10, `O` #182806, `BER` #112680, `CT` #178697; 40: `␣October` #1, `October` #12, `␣oct` #3, `ober` #2774, `oct` #4, `␣OCT` #6, `O` #84441, `BER` #141293, `CT` #69574; 57: `␣October` #1, `October` #2, `␣oct` #4, `ober` #2887, `oct` #11, `␣OCT` #7, `O` #1752, `BER` #205066, `CT` #9281.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.20; 40: 0.30; 57: 0.57.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣October` 1.00 | ★ `␣October` 1.00 | ★ `␣October` 1.00 | ★ `␣October` 1.00 | ★ `␣October` 1.00 | ★ `␣October` 1.00 |
| 2 | `␣September` 0.40 | `␣Oct` 0.51 | ★ `October` 0.66 | `␣November` 0.98 | `␣November` 0.94 | ★ `October` 0.81 |
| 3 | ★ `␣oct` 0.35 | ★ `␣oct` 0.49 | `␣Oct` 0.61 | `␣September` 0.97 | `␣September` 0.94 | `␣September` 0.79 |
| 4 | `␣Oct` 0.34 | ★ `oct` 0.44 | ★ `␣oct` 0.58 | `␣December` 0.96 | `␣December` 0.90 | `␣November` 0.78 |
| 5 | `␣octave` 0.33 | `␣September` 0.42 | `␣octobre` 0.55 | `␣January` 0.95 | `␣February` 0.87 | `␣December` 0.69 |
| 6 | `/oct` 0.33 | ★ `␣OCT` 0.41 | `Oct` 0.54 | `␣July` 0.95 | `␣July` 0.87 | `␣July` 0.69 |
| 7 | `-Oct` 0.31 | `/oct` 0.40 | ★ `␣OCT` 0.52 | `␣February` 0.95 | `␣January` 0.86 | `␣August` 0.67 |
| 8 | `␣octubre` 0.31 | `␣октября` *of October (Russian)* 0.38 | `␣октября` *of October (Russian)* 0.52 | `␣August` 0.95 | `␣August` 0.86 | `␣February` 0.67 |
| 9 | `pectral` 0.31 | `␣octubre` 0.38 | `␣octubre` 0.52 | `␣April` 0.95 | `␣April` 0.86 | `␣January` 0.66 |
| 10 | ★ `␣OCT` 0.30 | `_oct` 0.38 | `_oct` 0.51 | `␣March` 0.94 | `␣June` 0.85 | `␣June` 0.65 |
| 11 | `␣octobre` 0.30 | `-Oct` 0.36 | ★ `oct` 0.51 | `␣June` 0.94 | `␣March` 0.82 | `␣April` 0.64 |
| 12 | `␣октября` *of October (Russian)* 0.30 | ★ `October` 0.35 | `␣Oktober` 0.50 | `␣May` 0.89 | `␣Oct` 0.77 | `␣Oct` 0.62 |
| 13 | ★ `oct` 0.29 | `␣octave` 0.34 | `/oct` 0.49 | `␣Fall` 0.87 | `␣May` 0.75 | `十月` *October* 0.62 |
| 14 | `␣Scalar` 0.28 | `␣Okt` 0.33 | `␣ottobre` 0.49 | `␣Oct` 0.87 | `␣month` 0.69 | `␣Oktober` 0.62 |
| 15 | `␣أكتوبر` *October (Arabic)* 0.28 | `Oct` 0.33 | `␣oktober` 0.47 | `␣Day` 0.86 | `␣Feb` 0.69 | `September` 0.61 |
| 16 | `oxetine` 0.28 | `␣octobre` 0.32 | `十月` *October* 0.46 | `␣Year` 0.86 | `␣Nov` 0.68 | `November` 0.61 |
| 17 | `calar` 0.28 | `␣Oktober` 0.32 | `␣أكتوبر` *October (Arabic)* 0.46 | `␣Mark` 0.86 | `␣months` 0.67 | `␣octobre` 0.59 |
| 18 | `␣oktober` 0.27 | `␣أكتوبر` *October (Arabic)* 0.31 | `-Oct` 0.46 | `␣Ann` 0.86 | `␣Sept` 0.66 | `␣октября` *of October (Russian)* 0.57 |
| 19 | `עות` 0.27 | `␣oktober` 0.30 | `␣octave` 0.45 | `␣Time` 0.86 | `␣date` 0.65 | `␣octubre` 0.57 |
| 20 | `␣september` 0.27 | `␣okt` 0.29 | `␣outubro` 0.45 | `␣General` 0.85 | `␣Fall` 0.65 | `␣oktober` 0.55 |

### July (month, 8 controls)

Harness token `␣July` (id 5589). Own-spelling pieces: `␣July`, `July`, `␣j`, `uly`, `j`, `␣JUL`, `Y`, `J`, `UL`.
Rule G ranks of the own pieces — 24: `␣July` #1, `July` #12, `␣j` #243597, `uly` #1686, `j` #191605, `␣JUL` #15, `Y` #204205, `J` #178545, `UL` #90291; 40: `␣July` #1, `July` #3, `␣j` #245222, `uly` #306, `j` #197932, `␣JUL` #12, `Y` #68053, `J` #34092, `UL` #460; 57: `␣July` #1, `July` #2, `␣j` #1410, `uly` #66, `j` #14996, `␣JUL` #11, `Y` #174870, `J` #11276, `UL` #223.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.19; 40: 0.29; 57: 0.53.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣July` 1.00 | ★ `␣July` 1.00 | ★ `␣July` 1.00 | ★ `␣July` 1.00 | ★ `␣July` 1.00 | ★ `␣July` 1.00 |
| 2 | `␣juillet` 0.37 | `␣июля` *of July (Russian)* 0.43 | ★ `July` 0.63 | `␣June` 0.97 | `␣June` 0.95 | `␣June` 0.81 |
| 3 | `␣julio` 0.34 | ★ `July` 0.41 | `␣juillet` 0.51 | `␣April` 0.96 | `␣August` 0.92 | ★ `July` 0.80 |
| 4 | `␣يوليو` *July (Arabic)* 0.34 | `␣juillet` 0.41 | `␣июля` *of July (Russian)* 0.48 | `␣August` 0.96 | `␣September` 0.91 | `␣August` 0.75 |
| 5 | `␣luglio` 0.33 | `␣luglio` 0.41 | `七月` *July* 0.47 | `␣September` 0.96 | `␣April` 0.89 | `␣September` 0.74 |
| 6 | `␣июля` *of July (Russian)* 0.33 | `␣August` 0.40 | `␣luglio` 0.46 | `␣October` 0.95 | `␣October` 0.87 | `␣April` 0.70 |
| 7 | `暑假` *summer holiday* 0.31 | `␣يوليو` *July (Arabic)* 0.39 | `␣julio` 0.46 | `␣November` 0.95 | `␣November` 0.85 | `␣October` 0.69 |
| 8 | `␣August` 0.31 | `七月` *July* 0.38 | `␣Jul` 0.44 | `␣March` 0.94 | `␣February` 0.82 | `␣November` 0.67 |
| 9 | `七月` *July* 0.30 | `␣julio` 0.38 | `␣يوليو` *July (Arabic)* 0.41 | `␣February` 0.93 | `␣March` 0.82 | `␣January` 0.66 |
| 10 | `␣Jul` 0.30 | `␣Jul` 0.37 | `␣Juli` 0.41 | `␣January` 0.93 | `␣May` 0.81 | `␣February` 0.65 |
| 11 | `␣Juli` 0.29 | `␣juli` 0.35 | ★ `␣JUL` 0.40 | `␣December` 0.93 | `␣December` 0.80 | `七月` *July* 0.65 |
| 12 | ★ `July` 0.29 | ★ `␣JUL` 0.34 | `␣julho` 0.40 | `␣May` 0.91 | `␣January` 0.80 | `␣December` 0.63 |
| 13 | `␣กรกฎาคม` *July (Thai)* 0.28 | `␣Juli` 0.34 | `␣juli` 0.38 | `␣Day` 0.88 | `␣Jul` 0.71 | `June` 0.62 |
| 14 | `␣julho` 0.27 | `␣julho` 0.33 | `␣Июль` *July (Russian)* 0.37 | `␣Nov` 0.87 | `␣Summer` 0.70 | `␣March` 0.57 |
| 15 | ★ `␣JUL` 0.26 | `暑` *summer heat* 0.33 | `Jul` 0.37 | `␣Seven` 0.87 | `␣Feb` 0.70 | `␣июля` *of July (Russian)* 0.57 |
| 16 | `␣Julien` 0.26 | `暑假` *summer holiday* 0.32 | `␣Juillet` 0.35 | `␣New` 0.86 | `␣Sept` 0.69 | `September` 0.56 |
| 17 | `srv` 0.26 | `暑期` *summer term* 0.32 | `第七章` *chapter seven* 0.34 | `␣General` 0.86 | `␣summer` 0.68 | `␣juillet` 0.55 |
| 18 | `␣juli` 0.26 | `␣Июль` *July (Russian)* 0.31 | `␣August` 0.34 | `␣Ann` 0.86 | `␣Aug` 0.68 | `August` 0.54 |
| 19 | `-Jul` 0.26 | `␣Juillet` 0.30 | `␣Julio` 0.33 | `␣Dec` 0.86 | `␣months` 0.66 | `␣luglio` 0.52 |
| 20 | `␣août` 0.25 | `␣agosto` 0.30 | `␣Julho` 0.33 | `␣Mark` 0.86 | `␣month` 0.66 | `␣Jul` 0.52 |

### March (month, 8 controls)

Harness token `␣March` (id 5297). Own-spelling pieces: `␣March`, `March`, `␣march`, `m`, `arch`, `␣M`, `ARCH`, `M`.
Rule G ranks of the own pieces — 24: `␣March` #1, `March` #139362, `␣march` #2, `m` #49415, `arch` #11700, `␣M` #2109, `ARCH` #206446, `M` #163897; 40: `␣March` #1, `March` #34, `␣march` #2, `m` #11341, `arch` #4469, `␣M` #23, `ARCH` #97225, `M` #68781; 57: `␣March` #1, `March` #2, `␣march` #3, `m` #4868, `arch` #425, `␣M` #418, `ARCH` #488, `M` #5124.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.25; 40: 0.39; 57: 0.66.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣March` 1.00 | ★ `␣March` 1.00 | ★ `␣March` 1.00 | ★ `␣March` 1.00 | ★ `␣March` 1.00 | ★ `␣March` 1.00 |
| 2 | ★ `␣march` 0.55 | ★ `␣march` 0.64 | ★ `March` 0.71 | `␣April` 0.96 | `␣April` 0.90 | ★ `March` 0.81 |
| 3 | `␣Hab` 0.50 | `␣marches` 0.52 | ★ `␣march` 0.64 | `␣August` 0.94 | `␣February` 0.88 | `␣February` 0.70 |
| 4 | `␣Reg` 0.49 | `␣marching` 0.51 | `␣marching` 0.51 | `␣February` 0.94 | `␣June` 0.85 | `␣April` 0.69 |
| 5 | `␣Man` 0.48 | `␣marched` 0.50 | `␣marches` 0.50 | `␣June` 0.94 | `␣January` 0.84 | ★ `␣march` 0.67 |
| 6 | `␣Ger` 0.48 | `␣Mar` 0.37 | `␣marched` 0.49 | `␣October` 0.94 | `␣November` 0.83 | `␣June` 0.59 |
| 7 | `␣Bre` 0.48 | `␣marcha` 0.36 | `␣marche` 0.45 | `␣November` 0.94 | `␣July` 0.82 | `␣January` 0.59 |
| 8 | `␣Ber` 0.48 | `␣Marche` 0.35 | `␣marcha` 0.45 | `␣July` 0.94 | `␣October` 0.82 | `␣July` 0.57 |
| 9 | `␣Med` 0.48 | `␣Walk` 0.34 | `␣Marche` 0.42 | `␣January` 0.93 | `␣September` 0.81 | `␣November` 0.56 |
| 10 | `␣Str` 0.47 | `␣marche` 0.33 | `␣marzo` 0.38 | `␣September` 0.93 | `␣May` 0.81 | `␣December` 0.55 |
| 11 | `␣Land` 0.47 | `␣walking` 0.32 | `␣Мар` *Mar- (Russian)* 0.37 | `␣December` 0.92 | `␣August` 0.81 | `␣September` 0.55 |
| 12 | `␣Con` 0.47 | `␣St` 0.32 | `␣марта` *of March (Russian)* 0.37 | `␣May` 0.92 | `␣December` 0.80 | `␣October` 0.55 |
| 13 | `␣Ver` 0.47 | `␣Tro` 0.32 | `␣Mar` 0.35 | `␣Mark` 0.90 | `␣Feb` 0.78 | `February` 0.54 |
| 14 | `␣Kon` 0.47 | `␣walk` 0.31 | `␣março` 0.34 | `␣New` 0.89 | ★ `␣march` 0.71 | `三月` *March* 0.54 |
| 15 | `␣War` 0.46 | `␣Reg` 0.31 | `Мар` *Mar- (Russian)* 0.34 | `␣Ann` 0.89 | `␣Mar` 0.71 | `␣marzo` 0.53 |
| 16 | `␣Er` 0.46 | `␣Walking` 0.31 | `␣März` 0.33 | `␣St` 0.89 | `␣Jan` 0.70 | `␣März` 0.52 |
| 17 | `␣Pass` 0.46 | `␣Car` 0.30 | `␣мар` *mar- (Russian)* 0.33 | `␣Re` 0.88 | `␣On` 0.68 | `␣August` 0.52 |
| 18 | `␣Mit` 0.46 | `␣Tr` 0.30 | `␣марте` *in March (Russian)* 0.32 | `␣Con` 0.88 | `␣St` 0.68 | `April` 0.52 |
| 19 | `␣Mark` 0.46 | `␣Ch` 0.30 | `␣marché` 0.32 | `␣Day` 0.88 | `␣Spring` 0.68 | `␣marches` 0.51 |
| 20 | `␣Sem` 0.46 | `␣Con` 0.30 | `␣mars` 0.31 | `␣General` 0.88 | `␣An` 0.68 | `␣marching` 0.50 |

### April (month, 8 controls)

Harness token `␣April` (id 5632). Own-spelling pieces: `␣April`, `April`, `␣april`, `ap`, `ril`, `␣APR`, `IL`, `AP`, `R`.
Rule G ranks of the own pieces — 24: `␣April` #1, `April` #2, `␣april` #3, `ap` #11217, `ril` #30519, `␣APR` #5, `IL` #15035, `AP` #2847, `R` #20264; 40: `␣April` #1, `April` #4, `␣april` #2, `ap` #2282, `ril` #544, `␣APR` #7, `IL` #95885, `AP` #1403, `R` #160888; 57: `␣April` #1, `April` #2, `␣april` #3, `ap` #72, `ril` #919, `␣APR` #9, `IL` #44090, `AP` #41, `R` #154380.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.20; 40: 0.30; 57: 0.56.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣April` 1.00 | ★ `␣April` 1.00 | ★ `␣April` 1.00 | ★ `␣April` 1.00 | ★ `␣April` 1.00 | ★ `␣April` 1.00 |
| 2 | ★ `April` 0.36 | ★ `␣april` 0.42 | ★ `April` 0.65 | `␣June` 0.97 | `␣June` 0.91 | ★ `April` 0.80 |
| 3 | ★ `␣april` 0.34 | `␣Apr` 0.42 | ★ `␣april` 0.53 | `␣July` 0.96 | `␣March` 0.90 | `␣June` 0.73 |
| 4 | `ฺ` 0.32 | ★ `April` 0.37 | `␣Apr` 0.52 | `␣March` 0.96 | `␣July` 0.89 | `␣February` 0.72 |
| 5 | ★ `␣APR` 0.31 | `␣апреля` *of April (Russian)* 0.37 | `␣апреля` *of April (Russian)* 0.49 | `␣November` 0.95 | `␣February` 0.89 | `␣July` 0.70 |
| 6 | `␣apr` 0.31 | `␣apr` 0.37 | `Apr` 0.49 | `␣October` 0.95 | `␣September` 0.87 | `␣March` 0.69 |
| 7 | `␣µ` 0.30 | ★ `␣APR` 0.35 | `␣apr` 0.49 | `␣August` 0.94 | `␣November` 0.86 | `␣September` 0.67 |
| 8 | `␣Apr` 0.30 | `␣abril` 0.34 | `␣avril` 0.48 | `␣September` 0.94 | `␣October` 0.86 | `␣November` 0.66 |
| 9 | `µ` 0.29 | `␣avril` 0.33 | ★ `␣APR` 0.46 | `␣February` 0.94 | `␣January` 0.86 | `␣January` 0.66 |
| 10 | `␣AQ` 0.29 | `-Apr` 0.32 | `-Apr` 0.45 | `␣January` 0.94 | `␣August` 0.85 | `␣October` 0.64 |
| 11 | `␣الإت` 0.28 | `␣aprile` 0.31 | `␣aprile` 0.45 | `␣December` 0.94 | `␣May` 0.84 | ★ `␣april` 0.64 |
| 12 | `(guess` 0.28 | `Apr` 0.30 | `␣abril` 0.45 | `␣May` 0.93 | `␣December` 0.83 | `四月` *April* 0.63 |
| 13 | `␣sque` 0.28 | `四月` *April* 0.30 | `四月` *April* 0.44 | `␣Day` 0.88 | `␣Feb` 0.78 | `␣December` 0.62 |
| 14 | `绮` 0.28 | `␣Апрель` *April (Russian)* 0.30 | `␣أبريل` *April (Arabic)* 0.43 | `␣Nov` 0.88 | `␣Apr` 0.71 | `␣August` 0.61 |
| 15 | `發佈` *release, publish* 0.28 | `␣апреле` *in April (Russian)* 0.30 | `␣Апрель` *April (Russian)* 0.40 | `␣New` 0.88 | `␣Spring` 0.69 | `␣апреля` *of April (Russian)* 0.55 |
| 16 | `新课标` *new curriculum standard* 0.28 | `␣أبريل` *April (Arabic)* 0.29 | `␣апреле` *in April (Russian)* 0.39 | `␣Spring` 0.88 | `␣Jan` 0.69 | `␣Apr` 0.55 |
| 17 | `漪` 0.27 | `␣Abril` 0.29 | `apr` 0.35 | `␣Four` 0.87 | `␣Nov` 0.68 | `␣May` 0.55 |
| 18 | `模版` *template* 0.27 | `␣Aprile` 0.28 | `␣апр` *apr (Russian)* 0.35 | `␣Dec` 0.87 | `␣month` 0.67 | `June` 0.54 |
| 19 | `␣fotky` 0.27 | `␣апр` *apr (Russian)* 0.26 | `␣Апр` *Apr (Russian)* 0.35 | `␣St` 0.87 | `␣months` 0.67 | `February` 0.54 |
| 20 | `説` *say, explain (Japanese form)* 0.27 | `␣เมษายน` *April (Thai)* 0.26 | `␣เมษายน` *April (Thai)* 0.33 | `␣First` 0.87 | `␣date` 0.66 | `␣abril` 0.53 |

### June (month, 8 controls)

Harness token `␣June` (id 5361). Own-spelling pieces: `␣June`, `June`, `␣j`, `une`, `j`, `␣J`, `UNE`, `J`.
Rule G ranks of the own pieces — 24: `␣June` #1, `June` #23, `␣j` #29, `une` #1119, `j` #9442, `␣J` #282, `UNE` #64559, `J` #27274; 40: `␣June` #1, `June` #19, `␣j` #38, `une` #729, `j` #13446, `␣J` #21, `UNE` #11120, `J` #126596; 57: `␣June` #1, `June` #2, `␣j` #380, `une` #136, `j` #1585, `␣J` #167, `UNE` #129, `J` #583.
Dropped by the 10% rule (of 248077 tokens) — 24: 8; 40: 8; 57: 8. Length of the query surviving — 24: 0.19; 40: 0.27; 57: 0.53.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣June` 1.00 | ★ `␣June` 1.00 | ★ `␣June` 1.00 | ★ `␣June` 1.00 | ★ `␣June` 1.00 | ★ `␣June` 1.00 |
| 2 | `␣May` 0.41 | `␣Jun` 0.39 | ★ `June` 0.62 | `␣July` 0.97 | `␣July` 0.95 | `␣July` 0.81 |
| 3 | `␣Jun` 0.34 | `␣May` 0.39 | `␣juin` 0.48 | `␣April` 0.97 | `␣April` 0.91 | ★ `June` 0.79 |
| 4 | `␣Six` 0.34 | `␣jun` 0.33 | `␣июня` *of June (Russian)* 0.45 | `␣August` 0.95 | `␣August` 0.89 | `␣April` 0.73 |
| 5 | `␣CAL` 0.34 | `␣Juni` 0.28 | `␣Jun` 0.44 | `␣September` 0.94 | `␣September` 0.89 | `␣September` 0.70 |
| 6 | `␣gente` 0.33 | `␣juin` 0.27 | `␣junio` 0.43 | `␣November` 0.94 | `␣May` 0.86 | `␣August` 0.68 |
| 7 | `␣six` 0.32 | `␣junio` 0.27 | `␣Juni` 0.43 | `␣May` 0.94 | `␣October` 0.85 | `␣February` 0.65 |
| 8 | `␣mam` 0.32 | `␣juni` 0.27 | `␣giugno` 0.41 | `␣March` 0.94 | `␣March` 0.85 | `␣November` 0.65 |
| 9 | `␣hr` 0.32 | `␣Six` 0.25 | `Jun` 0.40 | `␣October` 0.94 | `␣November` 0.84 | `␣October` 0.65 |
| 10 | `␣Helena` 0.32 | `␣JUN` 0.25 | `␣junho` 0.39 | `␣December` 0.92 | `␣February` 0.83 | `␣January` 0.64 |
| 11 | `␣Fifty` 0.32 | `␣junho` 0.24 | `␣июне` *in June (Russian)* 0.39 | `␣February` 0.92 | `␣December` 0.80 | `July` 0.62 |
| 12 | `␣Katherine` 0.31 | `␣junior` 0.24 | `六月` *June* 0.38 | `␣January` 0.92 | `␣January` 0.80 | `␣December` 0.62 |
| 13 | `␣jon` 0.31 | `␣Hex` 0.24 | `␣jun` 0.37 | `␣Nov` 0.88 | `␣Feb` 0.72 | `␣May` 0.61 |
| 14 | `.fa` 0.31 | `␣Junior` 0.24 | `␣يونيو` *June (Arabic)* 0.37 | `␣New` 0.88 | `␣Jun` 0.71 | `六月` *June* 0.60 |
| 15 | `␣mer` 0.31 | `␣six` 0.23 | `␣juni` 0.34 | `␣Day` 0.88 | `␣Sept` 0.69 | `␣March` 0.59 |
| 16 | `␣Nell` 0.31 | `jun` 0.23 | `␣JUN` 0.33 | `␣Six` 0.88 | `␣Summer` 0.69 | `␣июня` *of June (Russian)* 0.56 |
| 17 | `␣EQU` 0.31 | `␣июня` *of June (Russian)* 0.23 | `␣czerwca` 0.33 | `␣Dec` 0.88 | `␣Nov` 0.67 | `␣juin` 0.55 |
| 18 | `␣jun` 0.31 | `␣hex` 0.23 | `␣Juin` 0.32 | `␣Long` 0.87 | `␣Mar` 0.67 | `April` 0.55 |
| 19 | `␣junio` 0.31 | ★ `June` 0.23 | `␣Июнь` *June (Russian)* 0.32 | `␣Seven` 0.87 | `␣the` 0.67 | `␣Juni` 0.54 |
| 20 | `␣na` 0.31 | `␣sixth` 0.22 | `-Jun` 0.32 | `␣Spring` 0.87 | `␣Aug` 0.67 | `September` 0.51 |

### banana (fruit, 5 controls)

Harness token `␣banana` (id 41674). Own-spelling pieces: `␣banana`, `banana`, `␣Banana`, `Ban`, `ana`, `␣BAN`, `ANA`, `BAN`.
Rule G ranks of the own pieces — 24: `␣banana` #1, `banana` #5, `␣Banana` #3, `Ban` #204, `ana` #12388, `␣BAN` #30, `ANA` #4257, `BAN` #342; 40: `␣banana` #1, `banana` #5, `␣Banana` #3, `Ban` #19, `ana` #1188, `␣BAN` #18, `ANA` #1497, `BAN` #30; 57: `␣banana` #1, `banana` #2, `␣Banana` #3, `Ban` #6, `ana` #902, `␣BAN` #9, `ANA` #890, `BAN` #14.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.74; 40: 0.86; 57: 0.93.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣banana` 1.00 | ★ `␣banana` 1.00 | ★ `␣banana` 1.00 | ★ `␣banana` 1.00 | ★ `␣banana` 1.00 | ★ `␣banana` 1.00 |
| 2 | `␣bananas` 0.77 | `␣bananas` 0.82 | ★ `banana` 0.76 | `␣bananas` 0.86 | `␣bananas` 0.86 | ★ `banana` 0.77 |
| 3 | ★ `␣Banana` 0.73 | ★ `␣Banana` 0.79 | ★ `␣Banana` 0.74 | ★ `␣Banana` 0.83 | ★ `␣Banana` 0.82 | ★ `␣Banana` 0.75 |
| 4 | `香蕉` *banana* 0.71 | `香蕉` *banana* 0.77 | `香蕉` *banana* 0.74 | `␣monkey` 0.71 | `香蕉` *banana* 0.74 | `␣bananas` 0.74 |
| 5 | ★ `banana` 0.58 | ★ `banana` 0.73 | `␣bananas` 0.72 | `␣monkeys` 0.68 | ★ `banana` 0.71 | `香蕉` *banana* 0.74 |
| 6 | `␣monkey` 0.52 | `␣pisang` 0.57 | ★ `Ban` 0.57 | `␣tropical` 0.65 | `␣mango` 0.63 | `␣ban` 0.56 |
| 7 | `␣monkeys` 0.50 | `バナ` *Bana- (Japanese)* 0.55 | `␣ban` 0.57 | `␣ban` 0.65 | `␣monkey` 0.60 | ★ `Ban` 0.56 |
| 8 | `␣mango` 0.47 | `␣mango` 0.53 | `␣бан` *ban- (Russian)* 0.55 | `␣Monkey` 0.63 | `␣pisang` 0.56 | `␣бан` *ban- (Russian)* 0.53 |
| 9 | `␣chimpan` 0.47 | `␣chuối` 0.51 | ★ `␣BAN` 0.54 | `␣palm` 0.63 | `␣coconut` 0.55 | ★ `␣BAN` 0.53 |
| 10 | `␣tropical` 0.47 | `␣monkey` 0.51 | `␣Ban` 0.54 | `␣sugar` 0.63 | `バナ` *Bana- (Japanese)* 0.55 | `バナ` *Bana- (Japanese)* 0.53 |
| 11 | `␣Ghana` 0.46 | `กล้วย` *banana (Thai)* 0.51 | `バナ` *Bana- (Japanese)* 0.52 | `␣banned` 0.62 | `␣pineapple` 0.54 | `␣Ban` 0.52 |
| 12 | `␣Panama` 0.45 | `␣бан` *ban- (Russian)* 0.48 | `ban` 0.52 | `␣Bang` 0.62 | `␣monkeys` 0.54 | `ban` 0.50 |
| 13 | `␣Bangladesh` 0.44 | `␣tropical` 0.47 | `␣Бан` *Ban- (Russian)* 0.51 | `香蕉` *banana* 0.62 | `กล้วย` *banana (Thai)* 0.53 | ★ `BAN` 0.50 |
| 14 | `␣Monkey` 0.44 | `␣coconut` 0.47 | ★ `BAN` 0.50 | `␣elephant` 0.62 | `␣tropical` 0.53 | `␣Бан` *Ban- (Russian)* 0.49 |
| 15 | `␣Uganda` 0.44 | `␣monkeys` 0.44 | `Бан` *Ban- (Russian)* 0.48 | `␣chocolate` 0.62 | `␣ban` 0.51 | `Бан` *Ban- (Russian)* 0.46 |
| 16 | `猴子` *monkey* 0.44 | `热带` *tropical* 0.44 | `␣bans` 0.45 | `␣mango` 0.62 | `␣Monkey` 0.51 | `␣bans` 0.45 |
| 17 | `␣jungle` 0.43 | `␣Monkey` 0.44 | `бан` *ban- (Russian)* 0.44 | `␣bans` 0.61 | `␣fruit` 0.51 | `бан` *ban- (Russian)* 0.44 |
| 18 | `␣cocoa` 0.42 | ★ `␣BAN` 0.44 | `␣bana` 0.43 | `␣Panama` 0.61 | `␣jungle` 0.49 | `␣bana` 0.43 |
| 19 | `␣Rwanda` 0.42 | ★ `Ban` 0.44 | `␣banning` 0.43 | `␣egg` 0.61 | `␣avocado` 0.49 | `␣banning` 0.43 |
| 20 | `␣coconut` 0.42 | `␣Бан` *Ban- (Russian)* 0.43 | `␣бана` *start of "banana" (Russian)* 0.42 | `␣jungle` 0.60 | `␣chuối` 0.48 | `␣pisang` 0.43 |

### apple (fruit, 5 controls)

Harness token `␣apple` (id 22544). Own-spelling pieces: `␣apple`, `apple`, `␣Apple`, `Apple`, `␣APPLE`, `APPLE`.
Rule G ranks of the own pieces — 24: `␣apple` #1, `apple` #5, `␣Apple` #3, `Apple` #7, `␣APPLE` #6, `APPLE` #18; 40: `␣apple` #1, `apple` #5, `␣Apple` #3, `Apple` #7, `␣APPLE` #8, `APPLE` #13; 57: `␣apple` #1, `apple` #4, `␣Apple` #2, `Apple` #6, `␣APPLE` #9, `APPLE` #13.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.71; 40: 0.82; 57: 0.91.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣apple` 1.00 | ★ `␣apple` 1.00 | ★ `␣apple` 1.00 | ★ `␣apple` 1.00 | ★ `␣apple` 1.00 | ★ `␣apple` 1.00 |
| 2 | `␣apples` 0.73 | `␣apples` 0.80 | ★ `␣Apple` 0.77 | `␣apples` 0.86 | `␣apples` 0.87 | ★ `␣Apple` 0.78 |
| 3 | ★ `␣Apple` 0.61 | ★ `␣Apple` 0.79 | `苹果` *apple; Apple* 0.76 | ★ `␣Apple` 0.79 | ★ `␣Apple` 0.82 | ★ `apple` 0.77 |
| 4 | `苹果` *apple; Apple* 0.59 | `苹果` *apple; Apple* 0.71 | ★ `apple` 0.75 | `␣fruit` 0.64 | `蘋果` *apple (traditional)* 0.73 | `苹果` *apple; Apple* 0.76 |
| 5 | ★ `apple` 0.55 | ★ `apple` 0.70 | `␣apples` 0.70 | `蘋果` *apple (traditional)* 0.62 | ★ `apple` 0.68 | `␣apples` 0.73 |
| 6 | ★ `␣APPLE` 0.53 | `蘋果` *apple (traditional)* 0.69 | ★ `Apple` 0.69 | `␣fruits` 0.62 | `.apple` 0.64 | ★ `Apple` 0.70 |
| 7 | ★ `Apple` 0.51 | ★ `Apple` 0.64 | `蘋果` *apple (traditional)* 0.68 | `␣tree` 0.62 | `␣fruit` 0.60 | `蘋果` *apple (traditional)* 0.70 |
| 8 | `蘋果` *apple (traditional)* 0.48 | ★ `␣APPLE` 0.63 | `/apple` 0.63 | `␣button` 0.62 | `/apple` 0.60 | `/apple` 0.65 |
| 9 | `.apple` 0.46 | `.apple` 0.60 | ★ `␣APPLE` 0.61 | `␣chest` 0.61 | `苹果的` *of apple; Apple's* 0.60 | ★ `␣APPLE` 0.63 |
| 10 | `␣iphone` 0.42 | `/apple` 0.60 | `苹果的` *of apple; Apple's* 0.61 | `␣orange` 0.61 | ★ `␣APPLE` 0.59 | `苹果的` *of apple; Apple's* 0.62 |
| 11 | `␣iPhone` 0.41 | `苹果的` *of apple; Apple's* 0.57 | `␣ябло` *start of "apple" (Russian)* 0.58 | `␣pear` 0.61 | `␣ябло` *start of "apple" (Russian)* 0.59 | `␣ябло` *start of "apple" (Russian)* 0.60 |
| 12 | `/apple` 0.40 | `␣ябло` *start of "apple" (Russian)* 0.56 | `.apple` 0.56 | `␣honey` 0.60 | `苹果` *apple; Apple* 0.58 | `.apple` 0.59 |
| 13 | `␣ios` 0.38 | ★ `APPLE` 0.52 | ★ `APPLE` 0.55 | `␣leaves` 0.60 | `␣iPhone` 0.56 | ★ `APPLE` 0.57 |
| 14 | `␣iTunes` 0.36 | `␣iPhone` 0.50 | `苹果公司` *Apple Inc.* 0.53 | `␣brand` 0.60 | ★ `Apple` 0.56 | `苹果公司` *Apple Inc.* 0.55 |
| 15 | `␣iPhones` 0.36 | `苹果公司` *Apple Inc.* 0.50 | `␣사과` *apple (Korean)* 0.44 | `␣leaf` 0.60 | `␣fruits` 0.53 | `␣사과` *apple (Korean)* 0.48 |
| 16 | `␣llvm` 0.36 | `␣iphone` 0.49 | `苹果手机` *iPhone, Apple phone* 0.40 | `␣flower` 0.60 | `␣iPhones` 0.53 | `苹果手机` *iPhone, Apple phone* 0.41 |
| 17 | `␣ябло` *start of "apple" (Russian)* 0.34 | `␣iPhones` 0.46 | `␣Apfel` 0.37 | `␣buy` 0.60 | ★ `APPLE` 0.53 | `␣Apfel` 0.40 |
| 18 | ★ `APPLE` 0.34 | `␣MacBook` 0.45 | `苹` *start of "apple"* 0.34 | `␣bad` 0.60 | `␣iphone` 0.52 | `␣fruit` 0.37 |
| 19 | `␣Iphone` 0.34 | `␣Iphone` 0.45 | `(app` 0.33 | `␣sweet` 0.60 | `␣orch` 0.52 | `苹` *start of "apple"* 0.36 |
| 20 | `␣ipad` 0.34 | `␣iOS` 0.43 | `_app` 0.32 | `␣corn` 0.60 | `苹果公司` *Apple Inc.* 0.52 | `␣iPhone` 0.35 |

### grape (fruit, 5 controls)

Harness token `␣grape` (id 49431). Own-spelling pieces: `␣grape`, `gr`, `ape`, `␣Grape`, `G`, `rape`, `␣GRA`, `PE`, `GRA`.
Rule G ranks of the own pieces — 24: `␣grape` #1, `gr` #92220, `ape` #143606, `␣Grape` #2, `G` #235042, `rape` #14416, `␣GRA` #179268, `PE` #232784, `GRA` #57759; 40: `␣grape` #1, `gr` #43100, `ape` #105328, `␣Grape` #3, `G` #246399, `rape` #180, `␣GRA` #28629, `PE` #238874, `GRA` #9471; 57: `␣grape` #1, `gr` #13, `ape` #3025, `␣Grape` #2, `G` #80329, `rape` #124, `␣GRA` #23, `PE` #121727, `GRA` #25.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.73; 40: 0.83; 57: 0.94.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣grape` 1.00 | ★ `␣grape` 1.00 | ★ `␣grape` 1.00 | ★ `␣grape` 1.00 | ★ `␣grape` 1.00 | ★ `␣grape` 1.00 |
| 2 | ★ `␣Grape` 0.68 | `␣grapes` 0.74 | ★ `␣Grape` 0.71 | `␣grapes` 0.77 | `␣grapes` 0.81 | ★ `␣Grape` 0.71 |
| 3 | `␣grapes` 0.61 | ★ `␣Grape` 0.71 | `葡萄` *grape* 0.66 | ★ `␣Grape` 0.74 | ★ `␣Grape` 0.74 | `␣grapes` 0.67 |
| 4 | `␣vine` 0.53 | `␣виноград` *grape (Russian)* 0.61 | `␣grapes` 0.64 | `␣wine` 0.72 | `␣vine` 0.68 | `葡萄` *grape* 0.67 |
| 5 | `␣wine` 0.46 | `葡萄` *grape* 0.60 | `␣виноград` *grape (Russian)* 0.45 | `␣vine` 0.72 | `␣wine` 0.60 | `␣виноград` *grape (Russian)* 0.47 |
| 6 | `␣виноград` *grape (Russian)* 0.45 | `␣vine` 0.58 | `␣grap` 0.39 | `␣fruit` 0.67 | `␣vines` 0.57 | `␣grap` 0.40 |
| 7 | `葡萄` *grape* 0.44 | `␣вино` *wine (Russian)* 0.53 | `-gr` 0.37 | `␣flower` 0.63 | `␣fruit` 0.57 | `␣grpc` 0.38 |
| 8 | `␣вино` *wine (Russian)* 0.43 | `␣wine` 0.49 | `(gr` 0.37 | `␣planted` 0.63 | `␣wines` 0.56 | `␣wine` 0.38 |
| 9 | `␣wijn` 0.40 | `葡萄酒` *wine* 0.48 | `_gr` 0.37 | `␣Vine` 0.63 | `␣виноград` *grape (Russian)* 0.54 | `␣vine` 0.38 |
| 10 | `␣Vine` 0.39 | `ワイン` *wine (Japanese)* 0.47 | `␣grpc` 0.37 | `␣grain` 0.62 | `␣berry` 0.53 | `-gr` 0.37 |
| 11 | `美酒` *fine wine* 0.38 | `␣wines` 0.46 | `/gr` 0.35 | `␣grass` 0.62 | `␣tomatoes` 0.51 | `(gr` 0.36 |
| 12 | `红酒` *red wine* 0.37 | `wine` 0.45 | `␣gra` 0.35 | `␣planting` 0.62 | `␣strawberry` 0.51 | `␣gra` 0.36 |
| 13 | `葡萄酒` *wine* 0.37 | `␣vines` 0.45 | ★ `gr` 0.35 | `␣brown` 0.61 | `␣berries` 0.50 | `_gr` 0.36 |
| 14 | `␣Wine` 0.37 | `␣wijn` 0.45 | `.gr` 0.33 | `␣cart` 0.61 | `␣Vine` 0.50 | `/gr` 0.34 |
| 15 | `ワイン` *wine (Japanese)* 0.36 | `红酒` *red wine* 0.43 | `␣гра` *gra- (Russian)* 0.33 | `␣cell` 0.61 | `␣fruits` 0.49 | ★ `gr` 0.34 |
| 16 | `␣vino` 0.36 | `␣와인` *wine (Korean)* 0.43 | `␣vine` 0.33 | `␣garden` 0.61 | `葡萄` *grape* 0.49 | `␣grille` 0.33 |
| 17 | `养殖业` *farming industry* 0.36 | `␣Wine` 0.43 | `␣grille` 0.32 | `␣diamond` 0.60 | `␣citrus` 0.49 | `␣grilled` 0.33 |
| 18 | `香型` *aroma type* 0.36 | `酒庄` *winery* 0.43 | `grpc` 0.32 | `␣pet` 0.60 | `␣Wine` 0.48 | `.gr` 0.33 |
| 19 | `曲江` *Qujiang* 0.36 | `␣vino` 0.42 | `␣wine` 0.32 | `␣blue` 0.60 | `␣tomato` 0.48 | `葡萄酒` *wine* 0.33 |
| 20 | `addEventListener` 0.36 | `␣vinos` 0.42 | `葡萄酒` *wine* 0.32 | `␣seed` 0.60 | `␣вино` *wine (Russian)* 0.47 | `␣grace` 0.32 |

### lime (fruit, 5 controls)

Harness token `␣lime` (id 40341). Own-spelling pieces: `␣lime`, `lime`, `␣Lime`, `L`, `ime`, `␣L`, `IME`.
Rule G ranks of the own pieces — 24: `␣lime` #1, `lime` #5, `␣Lime` #2, `L` #42610, `ime` #7509, `␣L` #3329, `IME` #17158; 40: `␣lime` #1, `lime` #3, `␣Lime` #2, `L` #54301, `ime` #1117, `␣L` #891, `IME` #21720; 57: `␣lime` #1, `lime` #3, `␣Lime` #2, `L` #3760, `ime` #80, `␣L` #1812, `IME` #155.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.76; 40: 0.88; 57: 0.96.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣lime` 1.00 | ★ `␣lime` 1.00 | ★ `␣lime` 1.00 | ★ `␣lime` 1.00 | ★ `␣lime` 1.00 | ★ `␣lime` 1.00 |
| 2 | ★ `␣Lime` 0.55 | ★ `␣Lime` 0.70 | ★ `␣Lime` 0.72 | ★ `␣Lime` 0.69 | ★ `␣Lime` 0.72 | ★ `␣Lime` 0.72 |
| 3 | `␣limestone` 0.51 | ★ `lime` 0.62 | ★ `lime` 0.69 | `␣limestone` 0.68 | ★ `lime` 0.61 | ★ `lime` 0.70 |
| 4 | `␣ler` 0.42 | `石灰` *lime (calcium oxide)* 0.55 | `石灰` *lime (calcium oxide)* 0.59 | `␣green` 0.67 | `␣limestone` 0.60 | `石灰` *lime (calcium oxide)* 0.58 |
| 5 | ★ `lime` 0.42 | `␣limestone` 0.55 | `␣lim` 0.51 | `␣bit` 0.66 | `␣lim` 0.53 | `␣lim` 0.51 |
| 6 | `␣Ca` 0.38 | `␣calcium` 0.44 | `␣limestone` 0.47 | `␣pot` 0.65 | `␣green` 0.50 | `␣limestone` 0.49 |
| 7 | `␣bul` 0.37 | `␣lim` 0.43 | `␣limb` 0.44 | `␣lot` 0.65 | `␣calcium` 0.50 | `␣limb` 0.46 |
| 8 | `石灰` *lime (calcium oxide)* 0.36 | `␣carbonate` 0.43 | `␣LIM` 0.44 | `␣salt` 0.65 | `␣carbonate` 0.48 | `␣LIM` 0.43 |
| 9 | `␣ca` 0.36 | `␣Calcium` 0.40 | `lim` 0.43 | `␣sand` 0.65 | `␣chalk` 0.46 | `lim` 0.43 |
| 10 | `␣nes` 0.35 | `␣calc` 0.37 | `␣лим` *lim- (Russian)* 0.42 | `␣bul` 0.65 | `␣acid` 0.45 | `␣лим` *lim- (Russian)* 0.43 |
| 11 | `␣perl` 0.35 | `␣alkal` 0.37 | `␣Lim` 0.42 | `␣bright` 0.64 | `␣stone` 0.45 | `␣Lim` 0.41 |
| 12 | `␣dob` 0.35 | `␣chalk` 0.36 | `Lim` 0.41 | `␣water` 0.64 | `␣cement` 0.44 | `Lim` 0.41 |
| 13 | `␣calc` 0.35 | `␣gypsum` 0.36 | `␣limbs` 0.38 | `␣mean` 0.64 | `␣alkal` 0.44 | `␣limbs` 0.40 |
| 14 | `␣pot` 0.35 | `␣Lim` 0.35 | `_lim` 0.38 | `␣tree` 0.64 | `␣greens` 0.44 | `␣lima` 0.39 |
| 15 | `␣english` 0.35 | `␣acid` 0.33 | `␣lima` 0.37 | `␣fine` 0.64 | `石灰` *lime (calcium oxide)* 0.44 | `_lim` 0.38 |
| 16 | `␣carbonate` 0.35 | `␣изве` 0.33 | `␣Lima` 0.36 | `␣life` 0.64 | `␣yellow` 0.44 | `␣limp` 0.36 |
| 17 | `␣lil` 0.35 | `␣Ca` 0.33 | `␣limp` 0.35 | `␣stone` 0.64 | `␣white` 0.44 | `␣Lima` 0.36 |
| 18 | `␣pi` 0.34 | `␣cement` 0.32 | `␣limone` 0.32 | `␣yellow` 0.64 | `␣lemon` 0.43 | `␣limone` 0.35 |
| 19 | `␣temp` 0.34 | `碳酸钙` *calcium carbonate* 0.32 | `␣limiter` 0.32 | `␣sun` 0.64 | `␣powder` 0.43 | `␣lemon` 0.34 |
| 20 | `␣calcium` 0.34 | `␣alk` 0.32 | `lima` 0.32 | `␣soft` 0.64 | `␣clay` 0.43 | `lima` 0.32 |

### orange (fruit, 5 controls)

Harness token `␣orange` (id 18016). Own-spelling pieces: `␣orange`, `orange`, `␣Orange`, `Orange`, `␣OR`, `ANGE`, `OR`.
Rule G ranks of the own pieces — 24: `␣orange` #1, `orange` #8, `␣Orange` #2, `Orange` #31, `␣OR` #60, `ANGE` #21824, `OR` #34468; 40: `␣orange` #1, `orange` #3, `␣Orange` #2, `Orange` #11, `␣OR` #425, `ANGE` #7656, `OR` #25529; 57: `␣orange` #1, `orange` #3, `␣Orange` #4, `Orange` #8, `␣OR` #70, `ANGE` #535, `OR` #205.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.66; 40: 0.83; 57: 0.94.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣orange` 1.00 | ★ `␣orange` 1.00 | ★ `␣orange` 1.00 | ★ `␣orange` 1.00 | ★ `␣orange` 1.00 | ★ `␣orange` 1.00 |
| 2 | ★ `␣Orange` 0.63 | ★ `␣Orange` 0.72 | `橙色` *orange colour* 0.81 | `␣yellow` 0.82 | ★ `␣Orange` 0.77 | ★ `orange` 0.80 |
| 3 | `␣yellow` 0.58 | ★ `orange` 0.67 | ★ `orange` 0.79 | ★ `␣Orange` 0.81 | `␣yellow` 0.75 | `橙色` *orange colour* 0.80 |
| 4 | `␣blue` 0.52 | `橙色` *orange colour* 0.67 | ★ `␣Orange` 0.75 | `␣blue` 0.79 | `␣oranges` 0.68 | ★ `␣Orange` 0.76 |
| 5 | `␣brown` 0.49 | `␣оранже` *start of "orange" (Russian)* 0.66 | `␣оранже` *start of "orange" (Russian)* 0.75 | `␣brown` 0.78 | `␣blue` 0.66 | `␣оранже` *start of "orange" (Russian)* 0.75 |
| 6 | `␣Oracle` 0.48 | `␣yellow` 0.65 | `橙` *orange* 0.72 | `␣green` 0.76 | `␣red` 0.64 | `オレンジ` *orange (Japanese)* 0.72 |
| 7 | `␣pink` 0.47 | `-orange` 0.60 | `オレンジ` *orange (Japanese)* 0.71 | `␣pink` 0.76 | ★ `orange` 0.64 | `橙` *orange* 0.71 |
| 8 | ★ `orange` 0.47 | `オレンジ` *orange (Japanese)* 0.58 | ★ `Orange` 0.69 | `␣white` 0.73 | `␣brown` 0.62 | ★ `Orange` 0.70 |
| 9 | `␣orang` 0.46 | `␣oranges` 0.57 | `-orange` 0.69 | `␣red` 0.73 | `␣purple` 0.61 | `-orange` 0.70 |
| 10 | `␣purple` 0.45 | `␣naranja` 0.56 | `␣oranges` 0.61 | `␣purple` 0.72 | `␣color` 0.61 | `␣oranges` 0.65 |
| 11 | `␣red` 0.44 | ★ `Orange` 0.54 | `␣naranja` 0.60 | `␣sun` 0.72 | `␣colored` 0.61 | `␣naranja` 0.63 |
| 12 | `␣оранже` *start of "orange" (Russian)* 0.43 | `橙` *orange* 0.53 | `.orange` 0.58 | `␣gold` 0.71 | `␣green` 0.61 | `.orange` 0.60 |
| 13 | `␣green` 0.43 | `␣blue` 0.53 | `橘` *tangerine* 0.55 | `␣light` 0.71 | `␣pink` 0.60 | `橘` *tangerine* 0.56 |
| 14 | `␣color` 0.41 | `␣color` 0.51 | `␣orang` 0.49 | `␣dark` 0.71 | `-orange` 0.60 | `␣orang` 0.52 |
| 15 | `␣oranges` 0.41 | `␣red` 0.51 | `␣yellow` 0.47 | `␣black` 0.71 | `␣redd` 0.60 | `␣yellow` 0.52 |
| 16 | `␣amber` 0.41 | `␣colored` 0.51 | `橙子` *orange (fruit)* 0.46 | `␣orang` 0.71 | `␣orang` 0.59 | `橙子` *orange (fruit)* 0.49 |
| 17 | `␣white` 0.40 | `␣redd` 0.49 | `␣oran` 0.46 | `␣zero` 0.71 | `␣оранже` *start of "orange" (Russian)* 0.59 | `␣oran` 0.47 |
| 18 | `␣dark` 0.40 | `␣purple` 0.49 | `␣oracle` 0.42 | `␣stop` 0.70 | `オレンジ` *orange (Japanese)* 0.59 | `␣purple` 0.45 |
| 19 | `␣colored` 0.40 | `␣orang` 0.47 | `␣Orang` 0.41 | `␣golden` 0.70 | `␣colors` 0.56 | `␣oracle` 0.44 |
| 20 | `␣zero` 0.39 | `.orange` 0.47 | `␣purple` 0.40 | `␣bright` 0.70 | `␣white` 0.56 | `␣blue` 0.43 |

### plum (fruit, 5 controls)

Harness token `␣plum` (id 39812). Own-spelling pieces: `␣plum`, `pl`, `um`, `␣Plum`, `Pl`, `␣PL`, `UM`, `PL`.
Rule G ranks of the own pieces — 24: `␣plum` #1, `pl` #21285, `um` #92712, `␣Plum` #2, `Pl` #57314, `␣PL` #1550, `UM` #73560, `PL` #27858; 40: `␣plum` #1, `pl` #3481, `um` #106563, `␣Plum` #2, `Pl` #84693, `␣PL` #1014, `UM` #194246, `PL` #73044; 57: `␣plum` #1, `pl` #8, `um` #2974, `␣Plum` #2, `Pl` #15, `␣PL` #22, `UM` #1398, `PL` #24.
Dropped by the 10% rule (of 248077 tokens) — 24: 5; 40: 5; 57: 5. Length of the query surviving — 24: 0.74; 40: 0.87; 57: 0.97.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣plum` 1.00 | ★ `␣plum` 1.00 | ★ `␣plum` 1.00 | ★ `␣plum` 1.00 | ★ `␣plum` 1.00 | ★ `␣plum` 1.00 |
| 2 | ★ `␣Plum` 0.59 | ★ `␣Plum` 0.60 | ★ `␣Plum` 0.67 | `␣flat` 0.72 | ★ `␣Plum` 0.65 | ★ `␣Plum` 0.67 |
| 3 | `␣cock` 0.49 | `␣plumbing` 0.50 | `␣plumber` 0.48 | ★ `␣Plum` 0.72 | `␣plumbing` 0.56 | `␣plumber` 0.49 |
| 4 | `␣ratt` 0.48 | `␣plumber` 0.43 | `␣plumbing` 0.47 | `␣crack` 0.71 | `␣bird` 0.50 | `␣plumbing` 0.48 |
| 5 | `␣crack` 0.48 | `␣feather` 0.40 | `␣pl` 0.45 | `␣tops` 0.71 | `␣pl` 0.50 | `␣pl` 0.46 |
| 6 | `␣thrust` 0.48 | `␣feathers` 0.40 | `(pl` 0.43 | `␣hands` 0.71 | `␣feather` 0.50 | `(pl` 0.43 |
| 7 | `␣packed` 0.48 | `␣bird` 0.37 | `-pl` 0.42 | `␣spr` 0.71 | `␣feathers` 0.48 | `-pl` 0.42 |
| 8 | `␣neatly` 0.48 | `␣piping` 0.36 | ★ `pl` 0.42 | `␣bed` 0.71 | `␣plumber` 0.47 | ★ `pl` 0.42 |
| 9 | `␣finely` 0.48 | `␣pl` 0.35 | `_pl` 0.41 | `␣cr` 0.71 | `␣birds` 0.47 | `_pl` 0.41 |
| 10 | `␣flat` 0.48 | `␣birds` 0.35 | `\tpl` 0.41 | `␣round` 0.70 | `␣cock` 0.46 | `\tpl` 0.40 |
| 11 | `␣pl` 0.47 | `␣Plumbing` 0.34 | `/pl` 0.40 | `␣fl` 0.70 | `␣flower` 0.46 | `/pl` 0.40 |
| 12 | `␣cr` 0.47 | `␣pipes` 0.34 | `␣Pl` 0.40 | `␣cut` 0.70 | `␣pipe` 0.46 | `␣plu` 0.39 |
| 13 | `␣squ` 0.47 | `␣pigeon` 0.33 | `␣plu` 0.40 | `␣hard` 0.70 | `␣fl` 0.45 | `␣plut` 0.39 |
| 14 | `␣tops` 0.47 | `␣pipe` 0.33 | `␣Plumbing` 0.39 | `␣cock` 0.70 | `␣garden` 0.45 | `␣Pl` 0.39 |
| 15 | `␣bung` 0.47 | `␣cock` 0.33 | ★ `Pl` 0.39 | `␣finger` 0.70 | `␣pigeon` 0.45 | `␣plank` 0.39 |
| 16 | `␣mum` 0.47 | `␣plummet` 0.33 | `␣пла` *pla- (Russian)* 0.38 | `␣sn` 0.70 | `␣piping` 0.45 | `␣plas` 0.39 |
| 17 | `␣spr` 0.47 | `␣pip` 0.32 | `␣plas` 0.37 | `␣pin` 0.70 | `␣green` 0.45 | ★ `Pl` 0.38 |
| 18 | `␣flush` 0.46 | `␣orn` 0.32 | `.pl` 0.37 | `␣dust` 0.70 | `␣pipes` 0.45 | `␣Plumbing` 0.38 |
| 19 | `␣stal` 0.46 | `␣nest` 0.31 | `␣plut` 0.37 | `␣wall` 0.70 | `␣orn` 0.45 | `␣plush` 0.38 |
| 20 | `␣racked` 0.46 | `␣plung` 0.31 | `␣plank` 0.37 | `␣dry` 0.70 | `␣sc` 0.44 | `␣пла` *pla- (Russian)* 0.38 |

### random token `.det` (id 39756) (city, 22 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 22; 40: 22; 57: 22. Length of the query surviving — 24: 0.92; 40: 0.96; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `.det` 1.00 | ★ `.det` 1.00 | ★ `.det` 1.00 | ★ `.det` 1.00 | ★ `.det` 1.00 | ★ `.det` 1.00 |
| 2 | `(det` 0.55 | `(det` 0.63 | `det` 0.69 | `DET` 0.56 | `(det` 0.64 | `det` 0.69 |
| 3 | `_det` 0.53 | `det` 0.60 | `(det` 0.67 | `Detector` 0.55 | `-det` 0.59 | `(det` 0.67 |
| 4 | `DET` 0.52 | `-det` 0.59 | `Det` 0.65 | `(det` 0.52 | `det` 0.58 | `Det` 0.65 |
| 5 | `Detector` 0.51 | `_det` 0.57 | `-det` 0.64 | `␣дет` *det- (Russian), child-* 0.52 | `_det` 0.55 | `-det` 0.64 |
| 6 | `-det` 0.50 | `Det` 0.55 | `␣det` 0.64 | `-det` 0.50 | `DET` 0.54 | `␣det` 0.64 |
| 7 | `␣дет` *det- (Russian), child-* 0.49 | `DET` 0.54 | `_det` 0.63 | `␣ตรวจ` *inspect, check (Thai)* 0.50 | `Det` 0.54 | `_det` 0.63 |
| 8 | `␣ตรวจ` *inspect, check (Thai)* 0.47 | `␣дет` *det- (Russian), child-* 0.52 | `␣Det` 0.62 | `查获` *seize (as contraband)* 0.49 | `␣дет` *det- (Russian), child-* 0.53 | `␣Det` 0.62 |
| 9 | `_detector` 0.46 | `detector` 0.50 | `␣dét` 0.59 | `Cipher` 0.49 | `detector` 0.51 | `␣dét` 0.59 |
| 10 | `.Err` 0.44 | `Detector` 0.50 | `␣дет` *det- (Russian), child-* 0.58 | `.dt` 0.49 | `Detector` 0.51 | `␣дет` *det- (Russian), child-* 0.58 |
| 11 | `Emitter` 0.44 | `␣dét` 0.49 | `␣DET` 0.55 | `.cvtColor` 0.49 | `␣dét` 0.49 | `␣DET` 0.55 |
| 12 | `.false` 0.44 | `␣Дет` *Det- (Russian)* 0.47 | `␣Дет` *Det- (Russian)* 0.54 | `.LinearLayoutManager` 0.48 | `_detector` 0.46 | `␣Дет` *Det- (Russian)* 0.54 |
| 13 | `.dt` 0.43 | `␣DET` 0.45 | `DET` 0.53 | `Vectors` 0.48 | `␣Дет` *Det- (Russian)* 0.45 | `DET` 0.53 |
| 14 | `Suppress` 0.43 | `_DET` 0.45 | `␣detector` 0.52 | `Disappear` 0.48 | `␣detectar` 0.45 | `␣detector` 0.52 |
| 15 | `acin` 0.43 | `_detector` 0.45 | `detector` 0.51 | `Suppress` 0.48 | `_DET` 0.43 | `detector` 0.51 |
| 16 | `$tmp` 0.43 | `検` *inspect (Japanese)* 0.44 | `_DET` 0.50 | `.FONT` 0.48 | `␣DET` 0.43 | `_DET` 0.50 |
| 17 | `查获` *seize (as contraband)* 0.42 | `␣detector` 0.43 | `␣detectors` 0.50 | `acin` 0.47 | `detect` 0.42 | `␣detectors` 0.50 |
| 18 | `Detach` 0.42 | `␣detectar` 0.43 | `␣Dét` 0.47 | `.PREFERRED` 0.47 | `Detection` 0.42 | `␣Dét` 0.47 |
| 19 | `Det` 0.42 | `␣Dét` 0.42 | `␣detox` 0.47 | `␣fijn` 0.47 | `Detach` 0.42 | `␣detox` 0.47 |
| 20 | `.RESET` 0.42 | `detect` 0.42 | `␣detention` 0.46 | `Comparator` 0.47 | `検` *inspect (Japanese)* 0.42 | `␣detention` 0.46 |

### random token `␣Zusätzlich` (id 207051) (fruit, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.98; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Zusätzlich` 1.00 | ★ `␣Zusätzlich` 1.00 | ★ `␣Zusätzlich` 1.00 | ★ `␣Zusätzlich` 1.00 | ★ `␣Zusätzlich` 1.00 | ★ `␣Zusätzlich` 1.00 |
| 2 | `␣Ebenso` 0.60 | `␣zusätzlich` 0.62 | `␣zusätzlich` 0.55 | `␣Ebenso` 0.61 | `␣zusätzlich` 0.62 | `␣zusätzlich` 0.55 |
| 3 | `␣Insgesamt` 0.59 | `␣adicionales` 0.54 | `␣zusätzliche` 0.46 | `␣Naast` 0.58 | `␣Дополнительно` *additionally (Russian)* 0.54 | `␣zusätzliche` 0.46 |
| 4 | `␣Anschließend` 0.58 | `␣supplémentaire` 0.54 | `␣zusätzlichen` 0.44 | `␣Insgesamt` 0.58 | `␣추가로` *additionally (Korean)* 0.54 | `␣zusätzlichen` 0.45 |
| 5 | `␣Naast` 0.58 | `␣Дополнительно` *additionally (Russian)* 0.54 | `␣zusätz` 0.42 | `␣Anschließend` 0.57 | `␣adicionales` 0.54 | `␣zusätz` 0.42 |
| 6 | `␣supplémentaire` 0.57 | `␣adicionais` 0.54 | `␣adicionales` 0.41 | `␣adicionais` 0.56 | `␣adicionais` 0.53 | `␣Zudem` 0.41 |
| 7 | `␣Bovendien` 0.56 | `␣추가로` *additionally (Korean)* 0.53 | `␣Zudem` 0.41 | `␣Bovendien` 0.55 | `␣supplémentaire` 0.53 | `␣adicionales` 0.41 |
| 8 | `ätzlich` 0.55 | `␣tambahan` 0.52 | `␣adicional` 0.41 | `␣supplémentaire` 0.55 | `␣tambahan` 0.52 | `␣adicional` 0.41 |
| 9 | `␣Somit` 0.55 | `␣adicional` 0.52 | `␣additionally` 0.40 | `␣zusätzlich` 0.55 | `␣Dodatkowo` 0.52 | `␣additionally` 0.40 |
| 10 | `␣adicionais` 0.55 | `␣zusätzliche` 0.52 | `Additionally` 0.40 | `對了` *oh right, by the way* 0.55 | `␣zusätzliche` 0.52 | `Additionally` 0.40 |
| 11 | `␣pollici` 0.55 | `␣Dodatkowo` 0.52 | `␣추가로` *additionally (Korean)* 0.40 | `ízo` 0.54 | `␣adicional` 0.52 | `␣추가로` *additionally (Korean)* 0.40 |
| 12 | `␣zusätzlich` 0.55 | `␣dodatkowo` 0.51 | `␣Дополнительно` *additionally (Russian)* 0.39 | `␣pollici` 0.54 | `␣dodatkowo` 0.51 | `␣additional` 0.40 |
| 13 | `␣Daarnaast` 0.54 | `額外` *extra, additional (traditional)* 0.50 | `␣дополнительно` *additionally (Russian)* 0.39 | `␣bezpośrednio` 0.54 | `額外` *extra, additional (traditional)* 0.50 | `␣Дополнительно` *additionally (Russian)* 0.40 |
| 14 | `ízo` 0.54 | `␣zusätz` 0.49 | `␣additional` 0.39 | `abancı` 0.54 | `␣lisäksi` 0.50 | `␣إضافية` *additional (Arabic)* 0.39 |
| 15 | `istrz` 0.54 | `␣lisäksi` 0.49 | `␣Additionally` 0.39 | `␣erweitern` 0.54 | `␣zusätz` 0.49 | `␣дополнительно` *additionally (Russian)* 0.39 |
| 16 | `␣bezpośrednio` 0.54 | `␣zusätzlichen` 0.49 | `␣إضافية` *additional (Arabic)* 0.39 | `␣Дополнительно` *additionally (Russian)* 0.54 | `␣إضافية` *additional (Arabic)* 0.49 | `␣Additionally` 0.39 |
| 17 | `對了` *oh right, by the way* 0.54 | `␣Дополнитель` *start of "additional" (Russian)* 0.49 | `additional` 0.38 | `␣empresario` 0.54 | `␣tillegg` 0.48 | `additional` 0.38 |
| 18 | `เภอ` 0.53 | `␣дополнительных` *of additional (Russian)* 0.48 | `␣dodatkowo` 0.38 | `ätzung` 0.53 | `␣дополнительных` *of additional (Russian)* 0.48 | `␣dodatkowo` 0.38 |
| 19 | `emás` 0.53 | `␣추가` *addition, add (Korean)* 0.48 | `␣tambahan` 0.38 | `_organization` 0.53 | `␣Дополнитель` *start of "additional" (Russian)* 0.48 | `␣tambahan` 0.38 |
| 20 | `␣měsíc` 0.53 | `␣tillegg` 0.48 | `␣дополнительные` *additional (Russian)* 0.38 | `เภอ` 0.53 | `␣zusätzlichen` 0.48 | `␣дополнительные` *additional (Russian)* 0.38 |

### random token `自动控制` (id 131505) (fruit, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.89; 40: 0.98; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `自动控制` *automatic control* 1.00 | ★ `自动控制` *automatic control* 1.00 | ★ `自动控制` *automatic control* 1.00 | ★ `自动控制` *automatic control* 1.00 | ★ `自动控制` *automatic control* 1.00 | ★ `自动控制` *automatic control* 1.00 |
| 2 | `␣automática` 0.65 | `自動` *automatic (traditional)* 0.65 | `自動` *automatic (traditional)* 0.54 | `控制和` *control and* 0.71 | `自動` *automatic (traditional)* 0.64 | `自動` *automatic (traditional)* 0.54 |
| 3 | `控制和` *control and* 0.65 | `␣automática` 0.64 | `自动` *automatic* 0.52 | `調節` *adjust (traditional)* 0.70 | `␣automática` 0.64 | `自动` *automatic* 0.52 |
| 4 | `控制技术` *control technology* 0.65 | `อัตโนมัติ` *automatic (Thai)* 0.64 | `␣automatic` 0.51 | `控制技术` *control technology* 0.70 | `อัตโนมัติ` *automatic (Thai)* 0.64 | `␣automatic` 0.52 |
| 5 | `自動的に` *automatically (Japanese)* 0.64 | `␣자동으로` *automatically (Korean)* 0.63 | `␣автомат` *start of "automat-" (Russian)* 0.51 | `生产管理` 0.69 | `␣자동으로` *automatically (Korean)* 0.63 | `␣автомат` *start of "automat-" (Russian)* 0.51 |
| 6 | `远程控制` *remote control* 0.63 | `␣자동` *automatic (Korean)* 0.62 | `␣automatique` 0.51 | `␣automática` 0.69 | `自動的に` *automatically (Japanese)* 0.63 | `␣automatique` 0.51 |
| 7 | `自動` *automatic (traditional)* 0.62 | `自動的に` *automatically (Japanese)* 0.62 | `␣자동` *automatic (Korean)* 0.50 | `生活を` 0.69 | `自動化` *automation (traditional)* 0.62 | `␣자동` *automatic (Korean)* 0.50 |
| 8 | `␣automatico` 0.62 | `␣automatico` 0.62 | `␣automatisch` 0.49 | `気軽` 0.68 | `␣automatico` 0.61 | `␣automatisch` 0.49 |
| 9 | `調節` *adjust (traditional)* 0.61 | `自動化` *automation (traditional)* 0.61 | `automatic` 0.49 | `公开招聘` 0.68 | `␣자동` *automatic (Korean)* 0.61 | `automatic` 0.49 |
| 10 | `生活を` 0.61 | `␣автомат` *start of "automat-" (Russian)* 0.61 | `␣automatically` 0.49 | `適應` 0.68 | `会自动` *will automatically* 0.60 | `␣automatically` 0.49 |
| 11 | `生产管理` 0.61 | `会自动` *will automatically* 0.60 | `␣automática` 0.49 | `自由自在` 0.68 | `␣otomatis` 0.59 | `自动化` *automation* 0.49 |
| 12 | `自动生成` *generate automatically* 0.61 | `␣automatique` 0.60 | `自动化` *automation* 0.49 | `自動的に` *automatically (Japanese)* 0.68 | `␣automatic` 0.59 | `␣automática` 0.49 |
| 13 | `自由活动` 0.60 | `␣otomatis` 0.60 | `␣automatico` 0.48 | `兩個人` 0.68 | `控制和` *control and* 0.59 | `␣automatico` 0.49 |
| 14 | `コントロール` *control (Japanese)* 0.60 | `全自动` *fully automatic* 0.59 | `␣автоматически` *automatically (Russian)* 0.48 | `自由活动` 0.67 | `␣automatique` 0.59 | `␣автоматически` *automatically (Russian)* 0.48 |
| 15 | `公开招聘` 0.60 | `automatic` 0.58 | `␣자동으로` *automatically (Korean)* 0.48 | `比以前` 0.67 | `␣автомат` *start of "automat-" (Russian)* 0.59 | `␣자동으로` *automatically (Korean)* 0.48 |
| 16 | `自動車` *automobile (Japanese)* 0.59 | `␣автоматически` *automatically (Russian)* 0.58 | `自動的に` *automatically (Japanese)* 0.48 | `远程控制` *remote control* 0.67 | `全自动` *fully automatic* 0.58 | `自動的に` *automatically (Japanese)* 0.48 |
| 17 | `幸福快乐` 0.59 | `␣automatic` 0.58 | `Automatic` 0.47 | `領取` *claim, collect* 0.67 | `控制系统` *control system* 0.58 | `Automatic` 0.48 |
| 18 | `適應` 0.59 | `␣automático` 0.58 | `␣automático` 0.47 | `コントロール` *control (Japanese)* 0.67 | `automatic` 0.57 | `␣automático` 0.47 |
| 19 | `党的领导` 0.59 | `控制和` *control and* 0.58 | `␣automat` 0.47 | `清洁卫生` 0.67 | `자동` *automatic (Korean)* 0.57 | `␣automat` 0.47 |
| 20 | `与控制` *and control* 0.59 | `控制系统` *control system* 0.58 | `自動化` *automation (traditional)* 0.47 | `共产党员` 0.67 | `␣automático` 0.57 | `自動化` *automation (traditional)* 0.47 |

### random token `␣mewujudkan` (id 196620) (month, 9 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 9; 40: 9; 57: 9. Length of the query surviving — 24: 0.92; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣mewujudkan` 1.00 | ★ `␣mewujudkan` 1.00 | ★ `␣mewujudkan` 1.00 | ★ `␣mewujudkan` 1.00 | ★ `␣mewujudkan` 1.00 | ★ `␣mewujudkan` 1.00 |
| 2 | `从而实现` *thereby achieve* 0.61 | `を実現` *realise (Japanese)* 0.54 | `␣mewujud` 0.42 | `␣wujud` 0.66 | `を実現` *realise (Japanese)* 0.54 | `␣mewujud` 0.42 |
| 3 | `␣wujud` 0.59 | `␣mewujud` 0.53 | `實現` *realise (traditional)* 0.38 | `从而实现` *thereby achieve* 0.65 | `␣mewujud` 0.53 | `實現` *realise (traditional)* 0.38 |
| 4 | `を実現` *realise (Japanese)* 0.59 | `実現` *realisation (Japanese)* 0.52 | `␣realizing` 0.36 | `實現` *realise (traditional)* 0.64 | `実現` *realisation (Japanese)* 0.52 | `␣realizing` 0.36 |
| 5 | `␣mewujud` 0.58 | `从而实现` *thereby achieve* 0.51 | `␣realizzare` 0.36 | `を実現` *realise (Japanese)* 0.64 | `實現` *realise (traditional)* 0.52 | `␣realizzare` 0.36 |
| 6 | `␣осуществить` *carry out, realise (Russian)* 0.58 | `實現` *realise (traditional)* 0.51 | `実現` *realisation (Japanese)* 0.35 | `達到` *reach, attain (traditional)* 0.64 | `从而实现` *thereby achieve* 0.51 | `を実現` *realise (Japanese)* 0.35 |
| 7 | `實現` *realise (traditional)* 0.57 | `要实现` *to achieve* 0.51 | `を実現` *realise (Japanese)* 0.35 | `實施` *implementation (traditional)* 0.64 | `要实现` *to achieve* 0.50 | `実現` *realisation (Japanese)* 0.35 |
| 8 | `實施` *implementation (traditional)* 0.57 | `以实现` *in order to achieve* 0.49 | `wujudkan` 0.34 | `會出現` 0.63 | `以实现` *in order to achieve* 0.49 | `wujudkan` 0.34 |
| 9 | `合わせて` 0.56 | `␣실현` *realisation (Korean)* 0.49 | `␣실현` *realisation (Korean)* 0.34 | `臉部` 0.63 | `␣실현` *realisation (Korean)* 0.49 | `␣실현` *realisation (Korean)* 0.34 |
| 10 | `要实现` *to achieve* 0.56 | `才能实现` *only then achieve* 0.48 | `␣realization` 0.33 | `自身が` 0.63 | `才能实现` *only then achieve* 0.49 | `␣realize` 0.33 |
| 11 | `會出現` 0.56 | `来实现` *to achieve* 0.48 | `␣realize` 0.33 | `發揮` *bring into play (traditional)* 0.63 | `来实现` *to achieve* 0.48 | `␣realization` 0.33 |
| 12 | `从而达到` *thereby reach* 0.56 | `是实现` *is to achieve* 0.48 | `␣реализовать` *implement, realise (Russian)* 0.33 | `を通して` 0.63 | `是实现` *is to achieve* 0.47 | `␣realizes` 0.33 |
| 13 | `臉部` 0.56 | `␣осуществить` *carry out, realise (Russian)* 0.47 | `␣realizes` 0.33 | `走進` 0.63 | `␣осуществить` *carry out, realise (Russian)* 0.47 | `␣реализовать` *implement, realise (Russian)* 0.33 |
| 14 | `を通して` 0.56 | `能够实现` *able to achieve* 0.47 | `␣realizzazione` 0.33 | `氣勢` 0.62 | `␣wujud` 0.47 | `␣realizzazione` 0.33 |
| 15 | `氣勢` 0.56 | `wujudkan` 0.45 | `␣réaliser` 0.32 | `実感` *real feeling (Japanese)* 0.62 | `wujudkan` 0.46 | `␣réaliser` 0.32 |
| 16 | `実感` *real feeling (Japanese)* 0.56 | `可实现` *achievable* 0.45 | `实现` *achieve, realise* 0.32 | `を見せて` 0.62 | `能够实现` *able to achieve* 0.46 | `实现` *achieve, realise* 0.32 |
| 17 | `達到` *reach, attain (traditional)* 0.56 | `打造一个` *build a* 0.45 | `是实现` *is to achieve* 0.31 | `しようと` 0.62 | `可实现` *achievable* 0.45 | `是实现` *is to achieve* 0.32 |
| 18 | `走進` 0.55 | `␣wujud` 0.45 | `来实现` *to achieve* 0.31 | `賦予` *endow* 0.62 | `打造一个` *build a* 0.45 | `来实现` *to achieve* 0.31 |
| 19 | `实施方式` *embodiment (patent wording)* 0.55 | `␣realizzare` 0.45 | `以实现` *in order to achieve* 0.31 | `支撐` 0.62 | `真正实现` *truly achieve* 0.45 | `以实现` *in order to achieve* 0.31 |
| 20 | `创新性` *innovativeness* 0.55 | `真正实现` *truly achieve* 0.45 | `␣realización` 0.31 | `もしっかり` 0.62 | `缔造` *create, forge* 0.45 | `␣realización` 0.31 |

### random token `教练` (id 102055) (country, 19 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 19; 40: 19; 57: 19. Length of the query surviving — 24: 0.82; 40: 0.96; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `教练` *coach* 1.00 | ★ `教练` *coach* 1.00 | ★ `教练` *coach* 1.00 | ★ `教练` *coach* 1.00 | ★ `教练` *coach* 1.00 | ★ `教练` *coach* 1.00 |
| 2 | `教練` *coach (traditional)* 0.64 | `教練` *coach (traditional)* 0.74 | `教練` *coach (traditional)* 0.72 | `裁判` *referee* 0.67 | `教練` *coach (traditional)* 0.71 | `教練` *coach (traditional)* 0.72 |
| 3 | `选手` *player, contestant* 0.57 | `coach` 0.70 | `␣coach` 0.71 | `␣ત` 0.66 | `Coach` 0.69 | `␣coach` 0.70 |
| 4 | `运动员` *athlete* 0.56 | `Coach` 0.69 | `␣coaches` 0.66 | `␣педаго` *start of "pedagog-" (Russian)* 0.66 | `coach` 0.67 | `␣coaches` 0.65 |
| 5 | `coach` 0.56 | `␣тренер` *coach, trainer (Russian)* 0.65 | `Coach` 0.64 | `教案` *lesson plan* 0.65 | `␣тренер` *coach, trainer (Russian)* 0.62 | `Coach` 0.64 |
| 6 | `教案` *lesson plan* 0.55 | `␣coaches` 0.62 | `coach` 0.64 | `泳` *swim* 0.65 | `教练员` *coach (formal)* 0.59 | `coach` 0.63 |
| 7 | `司机` *driver* 0.55 | `␣Coaching` 0.62 | `␣Coach` 0.63 | `*sp` 0.64 | `␣Coaching` 0.58 | `␣Coach` 0.62 |
| 8 | `裁判` *referee* 0.55 | `␣coach` 0.61 | `教练员` *coach (formal)* 0.61 | `博士` *doctor (PhD)* 0.64 | `コーチ` *coach (Japanese)* 0.58 | `教练员` *coach (formal)* 0.61 |
| 9 | `赛季` *season (sports)* 0.55 | `教练员` *coach (formal)* 0.60 | `␣coaching` 0.60 | `寮` 0.64 | `trainer` 0.58 | `␣coaching` 0.60 |
| 10 | `␣Coaching` 0.54 | `␣trener` 0.60 | `コーチ` *coach (Japanese)* 0.58 | `微笑` *smile* 0.64 | `训练` *training* 0.57 | `コーチ` *coach (Japanese)* 0.58 |
| 11 | `␣coaches` 0.54 | `␣Coach` 0.60 | `โค้ช` *coach (Thai)* 0.55 | `␣ਪ` 0.63 | `โค้ช` *coach (Thai)* 0.56 | `โค้ช` *coach (Thai)* 0.55 |
| 12 | `训练` *training* 0.54 | `コーチ` *coach (Japanese)* 0.59 | `␣Coaching` 0.54 | `␣custa` 0.63 | `␣trener` 0.56 | `␣Coaching` 0.54 |
| 13 | `弟子` *disciple* 0.54 | `␣entrenador` 0.59 | `␣тренер` *coach, trainer (Russian)* 0.52 | `游泳` *swimming* 0.63 | `␣entrenador` 0.55 | `␣тренер` *coach, trainer (Russian)* 0.52 |
| 14 | `␣enseignants` 0.54 | `trainer` 0.58 | `␣coached` 0.51 | `方言` *dialect* 0.63 | `␣huấn` 0.53 | `␣coached` 0.51 |
| 15 | `游泳` *swimming* 0.53 | `โค้ช` *coach (Thai)* 0.58 | `␣entrenador` 0.47 | `␣ఆ` 0.63 | `␣pelatih` 0.52 | `␣entrenador` 0.47 |
| 16 | `足球` *football* 0.53 | `训练` *training* 0.57 | `␣pelatih` 0.45 | `足球` *football* 0.63 | `教官` *drill instructor* 0.52 | `␣pelatih` 0.45 |
| 17 | `武器` *weapon* 0.53 | `␣coaching` 0.56 | `主教练` *head coach* 0.45 | `赛季` *season (sports)* 0.63 | `␣coaches` 0.51 | `主教练` *head coach* 0.45 |
| 18 | `␣ત` 0.52 | `␣pelatih` 0.56 | `␣trener` 0.43 | `教科` *textbook (start of)* 0.63 | `培训` *training* 0.50 | `␣trener` 0.43 |
| 19 | `体育` *sports* 0.52 | `␣huấn` 0.54 | `␣المدرب` *the coach (Arabic)* 0.40 | `文案` *copywriting* 0.62 | `导师` *mentor, supervisor* 0.50 | `␣المدرب` *the coach (Arabic)* 0.40 |
| 20 | `␣custa` 0.52 | `␣coached` 0.54 | `教官` *drill instructor* 0.40 | `演员` *actor* 0.62 | `␣трени` *start of "train-" (Russian)* 0.50 | `教官` *drill instructor* 0.40 |

### random token `␣Ukrain` (id 29605) (animal, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.95; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Ukrain` 1.00 | ★ `␣Ukrain` 1.00 | ★ `␣Ukrain` 1.00 | ★ `␣Ukrain` 1.00 | ★ `␣Ukrain` 1.00 | ★ `␣Ukrain` 1.00 |
| 2 | `␣Ukrainian` 0.82 | `␣Ukrainian` 0.86 | `␣Ukrainian` 0.69 | `␣Ukrainian` 0.84 | `␣Ukrainian` 0.86 | `␣Ukrainian` 0.69 |
| 3 | `␣Ukraine` 0.79 | `␣Ukraine` 0.82 | `␣Ukraine` 0.66 | `␣Ukraine` 0.80 | `␣Ukraine` 0.82 | `␣Ukraine` 0.66 |
| 4 | `␣ukrain` 0.73 | `␣ukrain` 0.78 | `␣ukrain` 0.63 | `␣Belarus` 0.70 | `␣ukrain` 0.78 | `␣ukrain` 0.63 |
| 5 | `␣Ukraina` 0.71 | `乌克兰` *Ukraine* 0.76 | `乌克兰` *Ukraine* 0.62 | `␣Ukraina` 0.66 | `␣Ukraina` 0.74 | `乌克兰` *Ukraine* 0.62 |
| 6 | `␣украин` *start of "Ukrainian" (Russian)* 0.70 | `␣Ukraina` 0.75 | `␣Ukraina` 0.59 | `␣ukrain` 0.63 | `烏克蘭` *Ukraine (traditional)* 0.73 | `␣Ukraina` 0.60 |
| 7 | `乌克兰` *Ukraine* 0.69 | `烏克蘭` *Ukraine (traditional)* 0.74 | `烏克蘭` *Ukraine (traditional)* 0.57 | `␣Crimea` 0.62 | `␣украин` *start of "Ukrainian" (Russian)* 0.71 | `烏克蘭` *Ukraine (traditional)* 0.57 |
| 8 | `␣Belarus` 0.68 | `␣украин` *start of "Ukrainian" (Russian)* 0.74 | `␣украин` *start of "Ukrainian" (Russian)* 0.57 | `␣Chern` 0.61 | `乌克兰` *Ukraine* 0.70 | `␣украин` *start of "Ukrainian" (Russian)* 0.57 |
| 9 | `␣Украины` *of Ukraine (Russian)* 0.65 | `␣Ucraina` 0.70 | `␣Ucrania` 0.55 | `␣украин` *start of "Ukrainian" (Russian)* 0.61 | `␣Ucraina` 0.69 | `␣Ucrania` 0.55 |
| 10 | `烏克蘭` *Ukraine (traditional)* 0.65 | `␣Ukr` 0.69 | `␣Ucraina` 0.53 | `␣Kiev` 0.60 | `␣Ukr` 0.68 | `␣Ucraina` 0.53 |
| 11 | `␣Ucraina` 0.64 | `␣Ucrania` 0.69 | `␣Украины` *of Ukraine (Russian)* 0.51 | `␣Lithuania` 0.60 | `␣Ucrania` 0.67 | `␣Украины` *of Ukraine (Russian)* 0.51 |
| 12 | `Укра` *start of "Ukraine" (Russian)* 0.63 | `␣أوكرانيا` *Ukraine (Arabic)* 0.68 | `␣Ukr` 0.51 | `␣Russians` 0.60 | `␣أوكرانيا` *Ukraine (Arabic)* 0.66 | `␣Ukr` 0.51 |
| 13 | `␣Ucrania` 0.63 | `␣Belarus` 0.65 | `␣أوكرانيا` *Ukraine (Arabic)* 0.51 | `烏克蘭` *Ukraine (traditional)* 0.60 | `␣Belarus` 0.65 | `␣أوكرانيا` *Ukraine (Arabic)* 0.51 |
| 14 | `␣Ukr` 0.63 | `␣Украины` *of Ukraine (Russian)* 0.64 | `␣Украин` *start of "Ukrainian" (Russian)* 0.50 | `␣Ky` 0.59 | `␣украинских` *Ukrainian, plural (Russian)* 0.63 | `␣Украин` *start of "Ukrainian" (Russian)* 0.50 |
| 15 | `␣أوكرانيا` *Ukraine (Arabic)* 0.62 | `␣україн` *start of "Ukrainian" (Ukrainian)* 0.64 | `Укра` *start of "Ukraine" (Russian)* 0.49 | `␣Putin` 0.59 | `␣Украины` *of Ukraine (Russian)* 0.63 | `Укра` *start of "Ukraine" (Russian)* 0.49 |
| 16 | `␣Kiev` 0.60 | `␣украинских` *Ukrainian, plural (Russian)* 0.64 | `␣украинских` *Ukrainian, plural (Russian)* 0.49 | `␣Ucraina` 0.58 | `␣україн` *start of "Ukrainian" (Ukrainian)* 0.62 | `␣украинских` *Ukrainian, plural (Russian)* 0.49 |
| 17 | `␣Donetsk` 0.59 | `Укра` *start of "Ukraine" (Russian)* 0.63 | `␣Ucr` 0.47 | `␣Latvia` 0.58 | `␣Ukra` 0.61 | `␣Ucr` 0.47 |
| 18 | `␣Crimea` 0.58 | `␣Украин` *start of "Ukrainian" (Russian)* 0.63 | `␣Украине` *in Ukraine (Russian)* 0.46 | `␣Moldova` 0.58 | `␣Kiev` 0.61 | `␣Украине` *in Ukraine (Russian)* 0.47 |
| 19 | `␣Ucr` 0.57 | `␣Украина` *Ukraine (Russian)* 0.63 | `␣Ukra` 0.46 | `␣Bulgarian` 0.58 | `Укра` *start of "Ukraine" (Russian)* 0.60 | `␣Ukra` 0.46 |
| 20 | `␣Putin` 0.57 | `␣Ukra` 0.63 | `␣Украина` *Ukraine (Russian)* 0.46 | `␣Soviet` 0.58 | `␣Украина` *Ukraine (Russian)* 0.60 | `␣Украина` *Ukraine (Russian)* 0.46 |

### random token `␣кү` (id 196632) (city, 22 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 22; 40: 22; 57: 22. Length of the query surviving — 24: 0.90; 40: 0.97; 57: 0.99.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣кү` 1.00 | ★ `␣кү` 1.00 | ★ `␣кү` 1.00 | ★ `␣кү` 1.00 | ★ `␣кү` 1.00 | ★ `␣кү` 1.00 |
| 2 | `␣États` 0.55 | `␣кө` 0.42 | `␣кө` 0.35 | `␣botão` 0.56 | `␣кө` 0.43 | `␣кө` 0.35 |
| 3 | `␣días` 0.53 | `␣días` 0.38 | `␣kü` 0.33 | `␣días` 0.55 | `␣días` 0.38 | `␣kü` 0.33 |
| 4 | `␣კ` 0.52 | `␣päiv` 0.37 | `␣Kü` 0.28 | `␣ações` 0.55 | `␣päiv` 0.38 | `␣Kü` 0.28 |
| 5 | `␣État` 0.51 | `␣journée` 0.36 | `␣kū` 0.27 | `␣établissements` 0.54 | `␣хү` 0.35 | `␣kū` 0.27 |
| 6 | `␣líderes` 0.51 | `␣États` 0.35 | `␣الك` 0.27 | `iché` 0.54 | `␣journée` 0.35 | `␣الك` 0.27 |
| 7 | `␣және` 0.51 | `␣Ngày` 0.34 | `␣kuv` 0.25 | `␣regulación` 0.54 | `␣día` 0.34 | `␣kuv` 0.25 |
| 8 | `␣botão` 0.51 | `␣día` 0.34 | `\tk` 0.24 | `␣lãnh` 0.54 | `␣ә` 0.34 | `\tk` 0.24 |
| 9 | `␣liderança` 0.51 | `␣ngày` 0.33 | `,k` 0.23 | `␣implementación` 0.54 | `␣giorni` 0.34 | `,k` 0.24 |
| 10 | `␣ações` 0.51 | `␣ә` 0.33 | `␣ক` 0.23 | `␣және` 0.54 | `日に` 0.33 | `␣хү` 0.23 |
| 11 | `␣ә` 0.50 | `␣Día` 0.33 | `␣ಕ` 0.23 | `␣კ` 0.53 | `␣დ` 0.33 | `kü` 0.23 |
| 12 | `␣distância` 0.50 | `␣giorni` 0.32 | `␣kë` 0.23 | `␣líderes` 0.53 | `␣Día` 0.33 | `␣ক` 0.23 |
| 13 | `␣მ` 0.50 | `␣және` 0.32 | `/k` 0.23 | `␣მ` 0.53 | `␣giornata` 0.33 | `/k` 0.23 |
| 14 | `␣há` 0.49 | `␣giornata` 0.32 | `␣хү` 0.23 | `␣콘텐츠` 0.53 | `␣Ngày` 0.33 | `␣ک` 0.23 |
| 15 | `␣бү` 0.49 | `␣დ` 0.32 | `kü` 0.23 | `␣giá` 0.53 | `␣há` 0.33 | `␣kë` 0.23 |
| 16 | `␣მი` 0.49 | `␣хү` 0.32 | `␣ngày` 0.23 | `␣États` 0.53 | `␣gün` 0.33 | `␣кукуру` 0.23 |
| 17 | `␣journée` 0.49 | `␣août` 0.32 | `␣ک` 0.23 | `ängel` 0.52 | `␣روز` 0.32 | `␣gün` 0.23 |
| 18 | `␣giá` 0.49 | `␣há` 0.31 | `␣କ` 0.23 | `␣unités` 0.52 | `␣дә` 0.32 | `␣ಕ` 0.23 |
| 19 | `␣დ` 0.49 | `␣며` 0.31 | `␣gün` 0.23 | `␣août` 0.52 | `␣며` 0.32 | `␣କ` 0.23 |
| 20 | `␣établissements` 0.48 | `␣روز` 0.31 | `␣día` 0.22 | `␣mě` 0.52 | `␣және` 0.32 | `␣ngày` 0.23 |

### random token `␣berkaitan` (id 186800) (city, 22 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 22; 40: 22; 57: 22. Length of the query surviving — 24: 0.90; 40: 0.98; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣berkaitan` 1.00 | ★ `␣berkaitan` 1.00 | ★ `␣berkaitan` 1.00 | ★ `␣berkaitan` 1.00 | ★ `␣berkaitan` 1.00 | ★ `␣berkaitan` 1.00 |
| 2 | `␣relacionada` 0.62 | `␣relacionado` 0.67 | `␣terkait` 0.58 | `␣связан` *related (Russian)* 0.64 | `␣relacionado` 0.67 | `␣terkait` 0.58 |
| 3 | `␣تتعلق` *relates to (Arabic)* 0.60 | `␣relacionada` 0.67 | `␣related` 0.56 | `相关联` *interrelated* 0.64 | `␣relacionada` 0.67 | `␣related` 0.56 |
| 4 | `相关联` *interrelated* 0.60 | `␣terkait` 0.64 | `␣relacionado` 0.55 | `␣مرتبط` *linked (Arabic)* 0.64 | `␣terkait` 0.64 | `␣relacionado` 0.55 |
| 5 | `␣relacionado` 0.60 | `␣relacionadas` 0.63 | `related` 0.55 | `␣связанные` *related, plural (Russian)* 0.62 | `␣relacionadas` 0.63 | `related` 0.54 |
| 6 | `␣مرتبط` *linked (Arabic)* 0.59 | `␣berhubungan` 0.62 | `␣berhubungan` 0.54 | `␣تتعلق` *relates to (Arabic)* 0.61 | `␣berhubungan` 0.61 | `␣berhubungan` 0.54 |
| 7 | `␣связан` *related (Russian)* 0.58 | `に関連` *related to (Japanese)* 0.61 | `␣relacionada` 0.54 | `␣relacionada` 0.60 | `に関連` *related to (Japanese)* 0.61 | `␣relacionada` 0.54 |
| 8 | `␣berhubungan` 0.58 | `␣مرتبط` *linked (Arabic)* 0.60 | `␣relacionados` 0.54 | `␣relacionado` 0.60 | `␣مرتبط` *linked (Arabic)* 0.60 | `␣relacionados` 0.54 |
| 9 | `␣berkait` 0.56 | `␣relacionados` 0.60 | `␣relacionadas` 0.53 | `␣связанных` *of related (Russian)* 0.60 | `␣relacionados` 0.60 | `␣relacionadas` 0.53 |
| 10 | `␣связанные` *related, plural (Russian)* 0.55 | `␣تتعلق` *relates to (Arabic)* 0.58 | `␣Related` 0.50 | `␣berkait` 0.60 | `␣تتعلق` *relates to (Arabic)* 0.58 | `␣Related` 0.50 |
| 11 | `␣связаны` *related, plural (Russian)* 0.55 | `␣관련된` *related (Korean)* 0.58 | `Related` 0.50 | `关联性` *relevance, correlation* 0.60 | `相关联` *interrelated* 0.58 | `Related` 0.49 |
| 12 | `␣연관` *association, connection (Korean)* 0.55 | `相关联` *interrelated* 0.58 | `␣relates` 0.49 | `相关资料` *related materials* 0.59 | `␣связан` *related (Russian)* 0.58 | `␣relates` 0.49 |
| 13 | `␣связана` *related, fem. (Russian)* 0.54 | `␣المتعلقة` *related to (Arabic)* 0.57 | `␣관련` *related (Korean)* 0.48 | `␣pertinente` 0.59 | `␣관련된` *related (Korean)* 0.58 | `␣관련` *related (Korean)* 0.48 |
| 14 | `␣связанных` *of related (Russian)* 0.54 | `␣связан` *related (Russian)* 0.57 | `に関連` *related to (Japanese)* 0.48 | `เกี่ยว` *concern, relate (Thai)* 0.58 | `有关的` *relevant* 0.58 | `に関連` *related to (Japanese)* 0.48 |
| 15 | `␣terkait` 0.54 | `有关的` *relevant* 0.57 | `-related` 0.47 | `␣связаны` *related, plural (Russian)* 0.58 | `␣связанные` *related, plural (Russian)* 0.57 | `-related` 0.47 |
| 16 | `␣관련된` *related (Korean)* 0.54 | `␣связанные` *related, plural (Russian)* 0.57 | `関連` *related (Japanese)* 0.47 | `有关的` *relevant* 0.58 | `␣المتعلقة` *related to (Arabic)* 0.57 | `関連` *related (Japanese)* 0.47 |
| 17 | `关联性` *relevance, correlation* 0.54 | `有關` *related (traditional)* 0.56 | `␣relate` 0.47 | `␣particolari` 0.58 | `有關` *related (traditional)* 0.55 | `␣relate` 0.47 |
| 18 | `␣관련하여` *regarding (Korean)* 0.53 | `related` 0.56 | `␣관련된` *related (Korean)* 0.46 | `讲讲` *tell (me) about* 0.57 | `関連` *related (Japanese)* 0.55 | `_related` 0.46 |
| 19 | `␣يتعلق` *relates to (Arabic)* 0.53 | `_related` 0.56 | `相關` *related (traditional)* 0.46 | `␣связана` *related, fem. (Russian)* 0.57 | `␣связано` *related, neut. (Russian)* 0.55 | `相關` *related (traditional)* 0.46 |
| 20 | `เกี่ยวข้องกับ` *related to (Thai)* 0.53 | `関連` *related (Japanese)* 0.55 | `_related` 0.46 | `␣مديرية` *directorate (Arabic)* 0.57 | `_related` 0.54 | `␣관련된` *related (Korean)* 0.46 |

### random token `␣pareti` (id 230360) (animal, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.96; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣pareti` 1.00 | ★ `␣pareti` 1.00 | ★ `␣pareti` 1.00 | ★ `␣pareti` 1.00 | ★ `␣pareti` 1.00 | ★ `␣pareti` 1.00 |
| 2 | `␣parete` 0.67 | `␣paredes` 0.70 | `␣paredes` 0.66 | `␣parete` 0.66 | `␣parete` 0.70 | `␣paredes` 0.66 |
| 3 | `转载至本站只是为了宣传` 0.67 | `␣parete` 0.70 | `␣parete` 0.61 | `␣druży` 0.65 | `␣paredes` 0.70 | `␣parete` 0.61 |
| 4 | `询价评估` 0.67 | `␣parede` 0.66 | `␣walls` 0.56 | `␣потерпе` 0.64 | `␣parede` 0.66 | `␣parede` 0.56 |
| 5 | `␣MEDIAMART` 0.66 | `␣стены` *walls (Russian)* 0.66 | `␣parede` 0.56 | `␣прокуро` 0.64 | `␣стены` *walls (Russian)* 0.66 | `␣walls` 0.56 |
| 6 | `历史股权出质` 0.66 | `ผนัง` *wall (Thai)* 0.64 | `墙壁` *wall* 0.51 | `个或多个下面的关键词` 0.64 | `ผนัง` *wall (Thai)* 0.63 | `墙壁` *wall* 0.51 |
| 7 | `␣paździ` 0.66 | `␣dinding` 0.63 | `␣dinding` 0.50 | `␣ритуа` 0.64 | `walls` 0.62 | `␣dinding` 0.51 |
| 8 | `␣артериа` 0.66 | `walls` 0.62 | `walls` 0.50 | `␣ملحو` 0.64 | `␣dinding` 0.62 | `walls` 0.50 |
| 9 | `这个回答的评价是` 0.66 | `墙壁` *wall* 0.61 | `␣стены` *walls (Russian)* 0.50 | `␣взыска` 0.64 | `␣벽` *wall (Korean)* 0.61 | `␣стены` *walls (Russian)* 0.50 |
| 10 | `␣конфиденциа` 0.66 | `_wall` 0.61 | `ผนัง` *wall (Thai)* 0.49 | `历史股权出质` 0.64 | `_wall` 0.61 | `ผนัง` *wall (Thai)* 0.50 |
| 11 | `限量特惠的優惠按鈕` 0.66 | `␣벽` *wall (Korean)* 0.60 | `␣wall` 0.46 | `␣PodsDummy` 0.64 | `墙壁` *wall* 0.59 | `␣wall` 0.46 |
| 12 | `␣ملحو` 0.66 | `.wall` 0.59 | `␣Walls` 0.45 | `␣интеллектуа` 0.64 | `␣стен` *start of "wall" (Russian)* 0.58 | `␣벽` *wall (Korean)* 0.45 |
| 13 | `желудо` 0.66 | `␣стенах` *on the walls (Russian)* 0.59 | `␣벽` *wall (Korean)* 0.45 | `␣cieka` 0.64 | `.wall` 0.58 | `␣Walls` 0.45 |
| 14 | `␣penerb` 0.66 | `␣стена` *wall (Russian)* 0.58 | `墙面` *wall surface* 0.45 | `␣entdec` 0.64 | `␣стенах` *on the walls (Russian)* 0.58 | `墙面` *wall surface* 0.45 |
| 15 | `␣₩₩₩` 0.66 | `␣стен` *start of "wall" (Russian)* 0.58 | `_wall` 0.44 | `␣parede` 0.64 | `墙面` *wall surface* 0.57 | `_wall` 0.44 |
| 16 | `webElementX` 0.66 | `墙面` *wall surface* 0.57 | `␣стенах` *on the walls (Russian)* 0.44 | `drFc` 0.64 | `␣стена` *wall (Russian)* 0.57 | `␣стенах` *on the walls (Russian)* 0.44 |
| 17 | `␣впиты` 0.66 | `␣стенки` *walls, of a wall (Russian)* 0.56 | `牆` *wall (traditional)* 0.43 | `␣hexatrigesimal` 0.64 | `␣стенки` *walls, of a wall (Russian)* 0.56 | `牆` *wall (traditional)* 0.43 |
| 18 | `<\|vision_pad\|>` 0.66 | `␣стене` *on the wall (Russian)* 0.55 | `␣стенки` *walls, of a wall (Russian)* 0.42 | `␣wyjąt` 0.64 | `␣стену` *the wall, acc. (Russian)* 0.55 | `␣стенки` *walls, of a wall (Russian)* 0.43 |
| 19 | `พิธภัณฑ์` 0.65 | `␣стену` *the wall, acc. (Russian)* 0.55 | `wall` 0.42 | `็กซิ` 0.63 | `␣стене` *on the wall (Russian)* 0.54 | `wall` 0.42 |
| 20 | `␣melebi` 0.65 | `␣walls` 0.55 | `␣стена` *wall (Russian)* 0.42 | `␣QtAws` 0.63 | `壁的` *of the wall* 0.54 | `␣стене` *on the wall (Russian)* 0.42 |

### random token `␣политических` (id 236566) (city, 22 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 22; 40: 22; 57: 22. Length of the query surviving — 24: 0.90; 40: 0.97; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣политических` *political, of (Russian)* 1.00 | ★ `␣политических` *political, of (Russian)* 1.00 | ★ `␣политических` *political, of (Russian)* 1.00 | ★ `␣политических` *political, of (Russian)* 1.00 | ★ `␣политических` *political, of (Russian)* 1.00 | ★ `␣политических` *political, of (Russian)* 1.00 |
| 2 | `␣политической` *political, fem. (Russian)* 0.77 | `␣политической` *political, fem. (Russian)* 0.84 | `political` 0.71 | `ทางการเมือง` *political (Thai)* 0.77 | `␣политической` *political, fem. (Russian)* 0.84 | `political` 0.71 |
| 3 | `␣정치적` *political (Korean)* 0.75 | `的政治` *political* 0.83 | `␣political` 0.71 | `␣سياسية` *political, fem. (Arabic)* 0.77 | `的政治` *political* 0.83 | `␣political` 0.70 |
| 4 | `␣سياسية` *political, fem. (Arabic)* 0.75 | `␣politischen` 0.83 | `政治` *politics* 0.70 | `␣политической` *political, fem. (Russian)* 0.76 | `␣politischen` 0.83 | `政治` *politics* 0.70 |
| 5 | `ทางการเมือง` *political (Thai)* 0.74 | `␣полит` *polit- (Russian)* 0.82 | `␣politischen` 0.69 | `␣السياسية` *political, fem. (Arabic)* 0.74 | `␣полит` *polit- (Russian)* 0.82 | `␣politischen` 0.69 |
| 6 | `␣полит` *polit- (Russian)* 0.74 | `␣정치적` *political (Korean)* 0.82 | `␣политической` *political, fem. (Russian)* 0.68 | `␣полит` *polit- (Russian)* 0.74 | `␣정치적` *political (Korean)* 0.81 | `␣политической` *political, fem. (Russian)* 0.68 |
| 7 | `␣politischen` 0.73 | `␣سیاسی` *political (Persian)* 0.81 | `Political` 0.68 | `␣politischen` 0.73 | `␣سیاسی` *political (Persian)* 0.81 | `Political` 0.68 |
| 8 | `␣السياسية` *political, fem. (Arabic)* 0.72 | `␣السياسية` *political, fem. (Arabic)* 0.80 | `␣полит` *polit- (Russian)* 0.67 | `␣السياسي` *political (Arabic)* 0.73 | `和政治` *and politics* 0.81 | `␣полит` *polit- (Russian)* 0.67 |
| 9 | `␣السياسي` *political (Arabic)* 0.72 | `和政治` *and politics* 0.80 | `␣politische` 0.67 | `和政治` *and politics* 0.73 | `␣السياسية` *political, fem. (Arabic)* 0.80 | `␣politische` 0.67 |
| 10 | `␣정치` *politics (Korean)* 0.70 | `political` 0.80 | `的政治` *political* 0.66 | `政治上` *politically* 0.72 | `political` 0.80 | `的政治` *political* 0.66 |
| 11 | `␣سیاسی` *political (Persian)* 0.70 | `␣politische` 0.80 | `␣정치적` *political (Korean)* 0.65 | `␣سیاسی` *political (Persian)* 0.71 | `␣السياسي` *political (Arabic)* 0.80 | `␣정치적` *political (Korean)* 0.65 |
| 12 | `和政治` *and politics* 0.69 | `␣السياسي` *political (Arabic)* 0.80 | `␣Political` 0.63 | `␣سياسي` *political (Arabic)* 0.71 | `ทางการเมือง` *political (Thai)* 0.80 | `␣Political` 0.63 |
| 13 | `␣سياسي` *political (Arabic)* 0.69 | `ทางการเมือง` *political (Thai)* 0.79 | `␣político` 0.62 | `␣политике` *in politics (Russian)* 0.70 | `␣politische` 0.79 | `␣político` 0.62 |
| 14 | `政治上` *politically* 0.68 | `␣정치` *politics (Korean)* 0.79 | `␣سیاسی` *political (Persian)* 0.62 | `␣정치적` *political (Korean)* 0.70 | `␣سياسية` *political, fem. (Arabic)* 0.79 | `␣سیاسی` *political (Persian)* 0.62 |
| 15 | `␣Полит` *Polit- (Russian)* 0.66 | `␣سياسية` *political, fem. (Arabic)* 0.78 | `␣السياسية` *political, fem. (Arabic)* 0.62 | `政局` *political situation* 0.69 | `␣정치` *politics (Korean)* 0.78 | `␣السياسية` *political, fem. (Arabic)* 0.62 |
| 16 | `␣politische` 0.66 | `␣político` 0.78 | `和政治` *and politics* 0.62 | `政治建设` *political development* 0.69 | `␣político` 0.78 | `和政治` *and politics* 0.62 |
| 17 | `的政治` *political* 0.66 | `Political` 0.77 | `␣políticos` 0.61 | `的政治` *political* 0.69 | `Political` 0.76 | `␣políticos` 0.61 |
| 18 | `政治家` *politician* 0.66 | `␣políticos` 0.75 | `␣politique` 0.60 | `␣السياسة` *politics (Arabic)* 0.69 | `␣políticos` 0.76 | `␣politique` 0.61 |
| 19 | `政局` *political situation* 0.65 | `␣Полит` *Polit- (Russian)* 0.75 | `␣정치` *politics (Korean)* 0.60 | `政治家` *politician* 0.68 | `␣Полит` *Polit- (Russian)* 0.75 | `␣정치` *politics (Korean)* 0.60 |
| 20 | `␣политике` *in politics (Russian)* 0.65 | `政治` *politics* 0.75 | `␣سياسية` *political, fem. (Arabic)* 0.59 | `␣정치` *politics (Korean)* 0.68 | `␣politique` 0.74 | `␣سياسية` *political, fem. (Arabic)* 0.59 |

### random token `␣Pods` (id 50479) (animal, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.92; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣Pods` 1.00 | ★ `␣Pods` 1.00 | ★ `␣Pods` 1.00 | ★ `␣Pods` 1.00 | ★ `␣Pods` 1.00 | ★ `␣Pods` 1.00 |
| 2 | `␣Pod` 0.71 | `␣pods` 0.75 | `␣pods` 0.75 | `␣pods` 0.66 | `␣pods` 0.73 | `␣pods` 0.74 |
| 3 | `␣pods` 0.68 | `␣Pod` 0.69 | `Pods` 0.70 | `␣Podcast` 0.64 | `␣Pod` 0.65 | `Pods` 0.70 |
| 4 | `␣pod` 0.60 | `Pods` 0.65 | `␣Pod` 0.67 | `␣podcasts` 0.59 | `Pods` 0.61 | `␣Pod` 0.67 |
| 5 | `␣Podcast` 0.58 | `␣pod` 0.63 | `␣pod` 0.60 | `␣Toolkit` 0.58 | `␣pod` 0.55 | `␣pod` 0.59 |
| 6 | `␣Teams` 0.55 | `pod` 0.50 | `Pod` 0.57 | `␣Packs` 0.57 | `pod` 0.50 | `Pod` 0.58 |
| 7 | `␣Properties` 0.54 | `␣POD` 0.50 | `pod` 0.53 | `␣Smartphones` 0.57 | `␣POD` 0.50 | `pod` 0.53 |
| 8 | `␣Cells` 0.53 | `_pod` 0.47 | `␣POD` 0.52 | `␣Spaces` 0.57 | `_pod` 0.47 | `␣POD` 0.52 |
| 9 | `␣Tanks` 0.53 | `Pod` 0.45 | `_pod` 0.50 | `␣Workspace` 0.57 | `␣Podcast` 0.44 | `_pod` 0.50 |
| 10 | `␣Programs` 0.53 | `␣Podcast` 0.44 | `.Pod` 0.48 | `␣Filters` 0.56 | `Pod` 0.43 | `.Pod` 0.48 |
| 11 | `␣Containers` 0.53 | `.Pod` 0.42 | `␣Podcast` 0.46 | `␣Props` 0.56 | `.Pod` 0.41 | `␣Podcast` 0.46 |
| 12 | `Pods` 0.53 | `␣Containers` 0.37 | `_Pods` 0.41 | `␣Separator` 0.56 | `␣Containers` 0.37 | `_Pods` 0.41 |
| 13 | `␣Container` 0.53 | `␣podcasts` 0.36 | `␣podcasts` 0.40 | `␣Pixels` 0.55 | `␣podcasts` 0.36 | `␣podcasts` 0.40 |
| 14 | `␣Modules` 0.53 | `␣Nodes` 0.35 | `␣podcast` 0.38 | `␣Workshops` 0.55 | `␣Nodes` 0.35 | `␣podcast` 0.38 |
| 15 | `␣Profiles` 0.52 | `␣podcast` 0.34 | `␣Под` *Pod- (Russian), under* 0.35 | `␣Tubes` 0.55 | `␣podcast` 0.34 | `␣Под` *Pod- (Russian), under* 0.35 |
| 16 | `␣Columns` 0.52 | `␣capsules` 0.34 | `Под` *Pod- (Russian)* 0.30 | `␣Streams` 0.55 | `␣capsules` 0.34 | `Под` *Pod- (Russian)* 0.30 |
| 17 | `␣Entities` 0.52 | `␣Container` 0.34 | `␣podium` 0.30 | `␣Connector` 0.55 | `␣Beans` 0.34 | `␣poda` 0.29 |
| 18 | `␣Samples` 0.52 | `␣Beans` 0.34 | `␣poda` 0.29 | `␣Entities` 0.55 | `␣Container` 0.32 | `␣podium` 0.29 |
| 19 | `␣Plants` 0.52 | `␣Teams` 0.33 | `␣Під` *Pid- (Ukrainian), under* 0.29 | `␣Outlet` 0.55 | `␣Teams` 0.32 | `␣Під` *Pid- (Ukrainian), under* 0.29 |
| 20 | `␣Nodes` 0.52 | `␣Tubes` 0.32 | `␣podio` 0.29 | `␣Suppliers` 0.55 | `␣Tubes` 0.32 | `␣podio` 0.29 |

### random token `скоре` (id 197641) (animal, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.98; 40: 1.00; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `скоре` 1.00 | ★ `скоре` 1.00 | ★ `скоре` 1.00 | ★ `скоре` 1.00 | ★ `скоре` 1.00 | ★ `скоре` 1.00 |
| 2 | `последствии` 0.72 | `␣вскоре` *soon (Russian)* 0.59 | `последствии` 0.50 | `последствии` 0.71 | `␣вскоре` *soon (Russian)* 0.59 | `последствии` 0.50 |
| 3 | `новь` 0.63 | `последствии` 0.58 | `␣вскоре` *soon (Russian)* 0.48 | `новь` 0.61 | `последствии` 0.57 | `␣вскоре` *soon (Russian)* 0.49 |
| 4 | `торая` 0.56 | `很快就会` *will soon* 0.52 | `Soon` 0.35 | `торая` 0.57 | `很快就会` *will soon* 0.52 | `Soon` 0.35 |
| 5 | `первые` 0.55 | `很快就` *very soon* 0.50 | `␣soon` 0.35 | `полне` 0.56 | `很快就` *very soon* 0.50 | `␣soon` 0.35 |
| 6 | `полне` 0.55 | `␣bientôt` 0.50 | `новь` 0.34 | `первые` 0.56 | `␣bientôt` 0.50 | `новь` 0.35 |
| 7 | `しばらく` *for a while (Japanese)* 0.54 | `Soon` 0.48 | `不久` *soon, before long* 0.34 | `сегда` 0.55 | `Soon` 0.48 | `不久` *soon, before long* 0.34 |
| 8 | `␣сентябре` *in September (Russian)* 0.54 | `Shortly` 0.47 | `Shortly` 0.32 | `しばらく` *for a while (Japanese)* 0.55 | `Shortly` 0.47 | `Shortly` 0.33 |
| 9 | `сегда` 0.54 | `不久` *soon, before long* 0.46 | `很快` *very soon* 0.32 | `␣сентябре` *in September (Russian)* 0.55 | `␣snart` 0.46 | `soon` 0.33 |
| 10 | `領取` *claim, collect* 0.53 | `すぐに` *immediately (Japanese)* 0.46 | `soon` 0.32 | `␣إعلان` *advertisement (Arabic)* 0.54 | `すぐに` *immediately (Japanese)* 0.46 | `很快` *very soon* 0.32 |
| 11 | `␣anúncio` 0.53 | `␣snart` 0.46 | `␣bientôt` 0.32 | `很快就会` *will soon* 0.53 | `没多久` *not long after* 0.46 | `␣bientôt` 0.32 |
| 12 | `␣إعلان` *advertisement (Arabic)* 0.52 | `没多久` *not long after* 0.46 | `␣скоро` *soon (Russian)* 0.32 | `␣дополнение` *addition (Russian)* 0.53 | `不久` *soon, before long* 0.46 | `␣скоро` *soon (Russian)* 0.32 |
| 13 | `很快就会` *will soon* 0.52 | `␣скоро` *soon (Russian)* 0.45 | `␣Soon` 0.32 | `␣anúncio` 0.53 | `␣скоро` *soon (Russian)* 0.46 | `很快就` *very soon* 0.32 |
| 14 | `cześ` 0.52 | `盡快` *as soon as possible (traditional)* 0.45 | `很快就` *very soon* 0.32 | `␣новостей` *of news (Russian)* 0.53 | `盡快` *as soon as possible (traditional)* 0.45 | `␣Soon` 0.32 |
| 15 | `жных` 0.52 | `ไม่นาน` *not long (Thai)* 0.44 | `␣shortly` 0.31 | `спомина` 0.53 | `不一会儿` *in a moment* 0.44 | `␣shortly` 0.32 |
| 16 | `␣августе` *in August (Russian)* 0.52 | `不一会儿` *in a moment* 0.44 | `полне` 0.31 | `␣tornare` 0.53 | `ไม่นาน` *not long (Thai)* 0.44 | `полне` 0.31 |
| 17 | `盡快` *as soon as possible (traditional)* 0.52 | `soon` 0.44 | `很快就会` *will soon* 0.31 | `redirectToRoute` 0.52 | `不久的` *near (future)* 0.43 | `很快就会` *will soon* 0.31 |
| 18 | `нимание` 0.52 | `不久的` *near (future)* 0.43 | `␣Shortly` 0.30 | `␣августе` *in August (Russian)* 0.52 | `soon` 0.43 | `没多久` *not long after* 0.31 |
| 19 | `␣дополнение` *addition (Russian)* 0.52 | `可通过二维码转账支持公众号` 0.42 | `没多久` *not long after* 0.30 | `อดนิยม` 0.52 | `可通过二维码转账支持公众号` 0.43 | `␣Shortly` 0.30 |
| 20 | `␣июне` *in June (Russian)* 0.52 | `しばらく` *for a while (Japanese)* 0.42 | `␣snart` 0.29 | `␣parziale` 0.52 | `<\|audio_end\|>` 0.43 | `␣snart` 0.29 |

### random token `린다` (id 187077) (country, 19 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 19; 40: 19; 57: 19. Length of the query surviving — 24: 0.94; 40: 0.97; 57: 0.99.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `린다` 1.00 | ★ `린다` 1.00 | ★ `린다` 1.00 | ★ `린다` 1.00 | ★ `린다` 1.00 | ★ `린다` 1.00 |
| 2 | `렸다` 0.68 | `렸다` 0.61 | `렸다` 0.54 | `렸다` 0.70 | `렸다` 0.61 | `렸다` 0.54 |
| 3 | `른다` 0.68 | `립니다` 0.54 | `립니다` 0.47 | `인다` 0.69 | `립니다` 0.54 | `립니다` 0.47 |
| 4 | `간다` 0.67 | `인다` 0.52 | `리는` 0.43 | `른다` 0.69 | `인다` 0.53 | `리는` 0.43 |
| 5 | `인다` 0.67 | `리는` 0.52 | `인다` 0.41 | `␣본다` 0.68 | `진다` 0.52 | `인다` 0.42 |
| 6 | `낸다` 0.67 | `진다` 0.51 | `한다` *does (Korean)* 0.40 | `낸다` 0.67 | `리는` 0.52 | `한다` *does (Korean)* 0.40 |
| 7 | `␣본다` 0.65 | `른다` 0.51 | `리며` 0.40 | `진다` 0.67 | `른다` 0.51 | `리며` 0.40 |
| 8 | `진다` 0.65 | `낸다` 0.50 | `린` 0.39 | `간다` 0.67 | `간다` 0.51 | `린` 0.39 |
| 9 | `준다` 0.65 | `간다` 0.50 | `진다` 0.39 | `␣높다` 0.65 | `낸다` 0.50 | `진다` 0.39 |
| 10 | `␣높다` 0.64 | `␣준다` 0.49 | `렸` 0.38 | `␣준다` 0.64 | `␣준다` 0.50 | `렸` 0.38 |
| 11 | `␣나온다` 0.63 | `리며` 0.49 | `릴` 0.37 | `준다` 0.64 | `리며` 0.49 | `는다` 0.37 |
| 12 | `␣준다` 0.62 | `리게` 0.48 | `리고` 0.37 | `可通过二维码转账支持公众号` 0.63 | `렸` 0.49 | `리고` 0.37 |
| 13 | `␣많다` *is many (Korean)* 0.62 | `렸` 0.48 | `는다` 0.37 | `\tRTLR` 0.63 | `␣본다` 0.48 | `릴` 0.37 |
| 14 | `␣가능하다` 0.61 | `␣된다` *becomes (Korean)* 0.47 | `낸다` 0.36 | `␣โรงแรมบรรยากาศ` 0.63 | `리게` 0.48 | `낸다` 0.36 |
| 15 | `␣만난` 0.61 | `␣본다` 0.47 | `리면` 0.36 | `尊重网上` 0.63 | `<fd>` 0.48 | `␣한다` *does (Korean)* 0.36 |
| 16 | `历史经营异常` 0.61 | `<ff>` 0.47 | `␣한다` *does (Korean)* 0.36 | `รงแรม` 0.63 | `<fc>` 0.48 | `리면` 0.36 |
| 17 | `␣쉽` 0.61 | `<fd>` 0.47 | `리게` 0.36 | `يسمبر` 0.63 | `<ff>` 0.48 | `리게` 0.36 |
| 18 | `可通过二维码转账支持公众号` 0.61 | `<fc>` 0.47 | `른다` 0.35 | `历史经营异常` 0.63 | `银牌及以上会员` 0.48 | `른다` 0.35 |
| 19 | `␣โรงแรมบรรยากาศ` 0.61 | `␣引用をストック` 0.47 | `리기` 0.35 | `␣priveontvangst` 0.63 | `␣引用をストック` 0.47 | `리기` 0.35 |
| 20 | `␣보인다` *is seen (Korean)* 0.61 | `的優惠按鈕` 0.47 | `간다` 0.35 | `<tts_pad>` 0.63 | `anjutnya` 0.47 | `간다` 0.35 |

### random token `专业学位` (id 140644) (fruit, 6 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 6; 40: 6; 57: 6. Length of the query surviving — 24: 0.92; 40: 0.97; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `专业学位` *professional degree* 1.00 | ★ `专业学位` *professional degree* 1.00 | ★ `专业学位` *professional degree* 1.00 | ★ `专业学位` *professional degree* 1.00 | ★ `专业学位` *professional degree* 1.00 | ★ `专业学位` *professional degree* 1.00 |
| 2 | `usiaan` 0.58 | `學位` *academic degree (traditional)* 0.53 | `學位` *academic degree (traditional)* 0.33 | `\tdataType` 0.60 | `學位` *academic degree (traditional)* 0.54 | `學位` *academic degree (traditional)* 0.34 |
| 3 | `\tdataType` 0.57 | `专业课程` *specialised courses* 0.48 | `专业课程` *specialised courses* 0.31 | `usiaan` 0.60 | `专业课程` *specialised courses* 0.51 | `专业课程` *specialised courses* 0.31 |
| 4 | `öglichkeit` 0.57 | `学专业` *academic major* 0.46 | `学位` *academic degree* 0.30 | `专业技能` *professional skills* 0.60 | `类专业` *type of major* 0.49 | `学位` *academic degree* 0.31 |
| 5 | `гиоз` 0.57 | `类专业` *type of major* 0.46 | `專業` *professional (traditional)* 0.29 | `不好了` 0.60 | `学专业` *academic major* 0.49 | `專業` *professional (traditional)* 0.30 |
| 6 | `프트` 0.57 | `个专业` *(number of) majors* 0.45 | `专业` *speciality, professional* 0.29 | `密不可` 0.59 | `专业能力` *professional ability* 0.47 | `专业` *speciality, professional* 0.29 |
| 7 | `ANTITY` 0.56 | `技术专业` *technical major* 0.44 | `␣profesionales` 0.28 | `配置方面` 0.59 | `研究生的` *postgraduate's* 0.47 | `个专业` *(number of) majors* 0.28 |
| 8 | `证件类型` *ID document type* 0.56 | `研究生的` *postgraduate's* 0.44 | `个专业` *(number of) majors* 0.28 | `␣principalColumn` 0.59 | `技术专业` *technical major* 0.47 | `␣profesionales` 0.28 |
| 9 | `安好` 0.56 | `专业能力` *professional ability* 0.44 | `␣Профессиона` *start of "professional" (Russian)* 0.28 | `踩过` 0.59 | `专业技能` *professional skills* 0.46 | `专业学校` *vocational school* 0.28 |
| 10 | `城市轨道交通` 0.56 | `专业技能` *professional skills* 0.43 | `专业学校` *vocational school* 0.28 | `프트` 0.59 | `个专业` *(number of) majors* 0.46 | `␣Профессиона` *start of "professional" (Russian)* 0.28 |
| 11 | `␣Nẵng` 0.56 | `碩士` *master's degree (traditional)* 0.43 | `的专业` *the professional* 0.28 | `öglichkeit` 0.59 | `碩士` *master's degree (traditional)* 0.45 | `的专业` *the professional* 0.28 |
| 12 | `全款` 0.56 | `专业从事` *specialise in* 0.41 | `Professional` 0.28 | `直观的方式` 0.59 | `专业从事` *specialise in* 0.45 | `专业服务` *professional services* 0.28 |
| 13 | `专业技能` *professional skills* 0.55 | `法学院` *law school* 0.41 | `专业服务` *professional services* 0.27 | `基本医疗保险` *basic medical insurance* 0.58 | `提供专业的` *providing professional* 0.44 | `Professional` 0.28 |
| 14 | `不好了` 0.55 | `专业化的` *specialised* 0.41 | `␣профессиона` *start of "professional" (Russian)* 0.27 | `ANTITY` 0.58 | `专业化的` *specialised* 0.44 | `␣профессиона` *start of "professional" (Russian)* 0.28 |
| 15 | `␣สิน` 0.55 | `工程专业` *engineering major* 0.41 | `专业人才` *professional talent* 0.27 | `小区的` 0.58 | `专业培训` *professional training* 0.44 | `专业能力` *professional ability* 0.28 |
| 16 | `并按对方当事人` 0.55 | `提供专业的` *providing professional* 0.41 | `专业化的` *specialised* 0.27 | `迟延` 0.58 | `所学专业` *one's major* 0.44 | `专业人才` *professional talent* 0.28 |
| 17 | `மா` 0.55 | `专业培训` *professional training* 0.41 | `专业培训` *professional training* 0.27 | `GridColumn` 0.58 | `工程专业` *engineering major* 0.43 | `专业培训` *professional training* 0.27 |
| 18 | `Interstitial` 0.55 | `职业的` *vocational, occupational* 0.41 | `professional` 0.27 | `来为大家` 0.58 | `最专业的` *most professional* 0.43 | `professional` 0.27 |
| 19 | `␣principalColumn` 0.55 | `最专业的` *most professional* 0.41 | `专业能力` *professional ability* 0.27 | `\tmat` 0.58 | `相关专业` *related majors* 0.43 | `专业化的` *specialised* 0.27 |
| 20 | `密不可` 0.55 | `相关专业` *related majors* 0.41 | `专业和` *speciality and* 0.27 | `职业能力` *vocational ability* 0.58 | `学有所` 0.43 | `专业和` *speciality and* 0.27 |

### random token `ượu` (id 160008) (city, 22 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 22; 40: 22; 57: 22. Length of the query surviving — 24: 0.89; 40: 0.96; 57: 0.99.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `ượu` 1.00 | ★ `ượu` 1.00 | ★ `ượu` 1.00 | ★ `ượu` 1.00 | ★ `ượu` 1.00 | ★ `ượu` 1.00 |
| 2 | `␣₩₩` 0.67 | `␣rượu` 0.57 | `ebunan` 0.40 | `␣₩₩` 0.72 | `␣rượu` 0.58 | `ebunan` 0.41 |
| 3 | `␣Постано` 0.66 | `␣₩₩` 0.56 | `useRal` 0.40 | `␣Постано` 0.72 | `␣₩₩` 0.58 | `␣ดูข้อเสนอ` 0.41 |
| 4 | `พร้อมอาหารเช้า` 0.66 | `␣₩₩₩` 0.55 | `␣ดูข้อเสนอ` 0.40 | `␣この広告は` 0.71 | `␣₩₩₩` 0.57 | `useRal` 0.41 |
| 5 | `␣この広告は` 0.66 | `␣Постано` 0.54 | `␣引用をストック` 0.40 | `␣Габари` 0.71 | `␣Постано` 0.56 | `␣₩₩₩` 0.40 |
| 6 | `␣ดูรีวิว` 0.66 | `␣เกมส์ไพ่` 0.54 | `␣₩₩₩` 0.40 | `ோோ` 0.71 | `␣нотариа` 0.56 | `␣引用をストック` 0.40 |
| 7 | `␣₩₩₩` 0.66 | `␣нотариа` 0.54 | `葉影幽` 0.40 | `ว์เซอร์` 0.71 | `␣เกมส์ไพ่` 0.56 | `葉影幽` 0.40 |
| 8 | `ோோ` 0.65 | `น์โหลด` 0.54 | `useRalative` 0.40 | `␣₩₩₩` 0.71 | `น์โหลด` 0.56 | `useRalative` 0.40 |
| 9 | `␣EnumerableStream` 0.65 | `␣swingerclub` 0.54 | `␣tarsker` 0.40 | `␣dejtingsaj` 0.71 | `酒类` 0.56 | `␣ตามระดับโรงแรม` 0.40 |
| 10 | `␣Просмо` 0.65 | `银牌及以上会员` 0.54 | `␣ตามระดับโรงแรม` 0.40 | `␣EnumerableStream` 0.71 | `银牌及以上会员` 0.56 | `␣tarsker` 0.40 |
| 11 | `␣เกมส์ไพ่` 0.65 | `酒类` 0.54 | `PostalCodesNL` 0.40 | `␣Просмо` 0.71 | `␣ดูโรงแรม` 0.55 | `tedothi` 0.40 |
| 12 | `␣ดูโรงแรม` 0.65 | `␣ดูโรงแรม` 0.54 | `tedothi` 0.40 | `น์โหลด` 0.70 | `␣tarskereso` 0.55 | `␣szexf` 0.40 |
| 13 | `น์โหลด` 0.65 | `␣tarskereso` 0.53 | `ссуа` 0.40 | `␣ดูรีวิว` 0.70 | `␣алкоголя` 0.55 | `PostalCodesNL` 0.40 |
| 14 | `␣Катего` 0.65 | `␣kepolis` 0.53 | `␣ForCanBeConvertedToF` 0.40 | `企业荣誉等信息` 0.70 | `␣Катего` 0.55 | `ссуа` 0.40 |
| 15 | `␣Габари` 0.65 | `␣Катего` 0.53 | `承担一切因您的行为而` 0.40 | `␣dejtingsajter` 0.70 | `␣kepolis` 0.55 | `␣แสดงเพิ่มด้วย` 0.40 |
| 16 | `␣ดูข้อเสนอ` 0.65 | `␣الإجتما` 0.53 | `␣szexf` 0.40 | `␣StreamLazy` 0.70 | `␣الإجتما` 0.55 | `受苹果公司新规定` 0.40 |
| 17 | `␣Актуа` 0.65 | `␣алкоголя` 0.53 | `受苹果公司新规定` 0.40 | `ezpeč` 0.70 | `␣ดูข้อเสนอ` 0.55 | `承担一切因您的行为而` 0.40 |
| 18 | `␣الإجتما` 0.65 | `␣Препар` 0.53 | `␣แสดงเพิ่มด้วย` 0.40 | `␣Актуа` 0.70 | `␣tarsker` 0.55 | `␣ForCanBeConvertedToF` 0.40 |
| 19 | `んばんは` 0.65 | `␣tarsker` 0.53 | `␣ForCanBeConverted` 0.40 | `␣ดูโรงแรม` 0.70 | `useRal` 0.55 | `␣ForCanBeConverted` 0.40 |
| 20 | `历史立案信息` 0.65 | `␣ดูข้อเสนอ` 0.53 | `承担一切因您的行为而直接或间接` 0.40 | `认证我的企业` 0.70 | `␣Препар` 0.55 | `承担一切因您的行为而直接或间接` 0.40 |

### random token `-formed` (id 91600) (country, 19 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 19; 40: 19; 57: 19. Length of the query surviving — 24: 0.88; 40: 0.97; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `-formed` 1.00 | ★ `-formed` 1.00 | ★ `-formed` 1.00 | ★ `-formed` 1.00 | ★ `-formed` 1.00 | ★ `-formed` 1.00 |
| 2 | `-form` 0.71 | `␣formed` 0.72 | `␣formed` 0.73 | `-form` 0.76 | `formed` 0.72 | `␣formed` 0.73 |
| 3 | `formed` 0.69 | `formed` 0.71 | `formed` 0.71 | `formed` 0.73 | `␣formed` 0.70 | `formed` 0.71 |
| 4 | `␣formed` 0.67 | `-form` 0.66 | `形成的` *formed (adj.)* 0.61 | `_form` 0.70 | `-form` 0.67 | `形成的` *formed (adj.)* 0.61 |
| 5 | `-created` 0.64 | `␣formado` 0.63 | `␣formado` 0.60 | `␣formed` 0.69 | `␣forming` 0.63 | `␣formado` 0.60 |
| 6 | `_form` 0.64 | `␣forming` 0.63 | `␣formada` 0.57 | `-created` 0.69 | `␣formado` 0.63 | `␣formada` 0.57 |
| 7 | `forming` 0.61 | `␣formation` 0.63 | `␣forming` 0.54 | `␣forming` 0.67 | `␣formation` 0.63 | `␣forming` 0.54 |
| 8 | `-found` 0.61 | `forming` 0.61 | `␣formation` 0.53 | `-found` 0.67 | `forming` 0.61 | `␣formation` 0.53 |
| 9 | `␣forming` 0.60 | `␣formada` 0.60 | `␣형성` *formation (Korean)* 0.53 | `-built` 0.67 | `␣formada` 0.60 | `␣형성` *formation (Korean)* 0.53 |
| 10 | `-produced` 0.60 | `␣형성` *formation (Korean)* 0.60 | `␣formação` 0.53 | `-made` 0.66 | `␣형성` *formation (Korean)* 0.59 | `␣formação` 0.53 |
| 11 | `-built` 0.59 | `␣membentuk` 0.58 | `形成了` *formed* 0.53 | `-set` 0.66 | `␣membentuk` 0.58 | `形成了` *formed* 0.53 |
| 12 | `␣formation` 0.59 | `的形成` *the formation of* 0.57 | `␣formación` 0.52 | `-produced` 0.66 | `␣formations` 0.57 | `␣formación` 0.52 |
| 13 | `␣membentuk` 0.58 | `formation` 0.57 | `-form` 0.52 | `␣formation` 0.65 | `-created` 0.57 | `-form` 0.52 |
| 14 | `␣형성` *formation (Korean)* 0.58 | `形成一个` *form a* 0.56 | `␣formar` 0.50 | `-place` 0.65 | `formation` 0.57 | `␣formar` 0.50 |
| 15 | `-develop` 0.58 | `-created` 0.56 | `Formation` 0.50 | `-develop` 0.65 | `␣formar` 0.56 | `␣formazione` 0.50 |
| 16 | `-made` 0.58 | `␣formations` 0.56 | `␣formazione` 0.50 | `-head` 0.64 | `_form` 0.56 | `Formation` 0.50 |
| 17 | `形成一个` *form a* 0.57 | `␣formar` 0.56 | `␣terbentuk` 0.50 | `已形成` *already formed* 0.64 | `的形成` *the formation of* 0.56 | `␣terbentuk` 0.50 |
| 18 | `-set` 0.57 | `形成了一个` *formed a* 0.55 | `␣formations` 0.49 | `-established` 0.64 | `形成了一个` *formed a* 0.55 | `␣formations` 0.49 |
| 19 | `已形成` *already formed* 0.57 | `␣formación` 0.55 | `forming` 0.49 | `-held` 0.64 | `形成一个` *form a* 0.55 | `forming` 0.49 |
| 20 | `-held` 0.56 | `␣формирование` *formation (Russian)* 0.55 | `␣dibentuk` 0.49 | `.form` 0.64 | `形成了` *formed* 0.55 | `␣dibentuk` 0.49 |

### random token `群的` (id 120506) (country, 19 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 19; 40: 19; 57: 19. Length of the query surviving — 24: 0.97; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `群的` *of the group* 1.00 | ★ `群的` *of the group* 1.00 | ★ `群的` *of the group* 1.00 | ★ `群的` *of the group* 1.00 | ★ `群的` *of the group* 1.00 | ★ `群的` *of the group* 1.00 |
| 2 | `群体的` *of the group (social)* 0.64 | `群组` *group (chat)* 0.69 | `群` *group, flock* 0.71 | `组和` 0.64 | `群组` *group (chat)* 0.68 | `群` *group, flock* 0.71 |
| 3 | `群组` *group (chat)* 0.64 | `群体的` *of the group (social)* 0.66 | `群里` *in the group* 0.62 | `集团在` *the group (company) in* 0.62 | `群体的` *of the group (social)* 0.65 | `群里` *in the group* 0.62 |
| 4 | `组和` 0.62 | `群里` *in the group* 0.65 | `群组` *group (chat)* 0.53 | `团的` 0.61 | `群里` *in the group* 0.64 | `群组` *group (chat)* 0.53 |
| 5 | `团的` 0.61 | `群落` *community (ecology)* 0.56 | `群体的` *of the group (social)* 0.51 | `群体的` *of the group (social)* 0.61 | `群人` *group of people* 0.56 | `群体的` *of the group (social)* 0.51 |
| 6 | `人群的` *of the crowd* 0.61 | `群人` *group of people* 0.56 | `群人` *group of people* 0.48 | `组的` 0.60 | `成群` *in groups, in flocks* 0.55 | `群人` *group of people* 0.48 |
| 7 | `集团在` *the group (company) in* 0.61 | `gruppen` 0.56 | `群落` *community (ecology)* 0.47 | `群组` *group (chat)* 0.60 | `群落` *community (ecology)* 0.55 | `群落` *community (ecology)* 0.47 |
| 8 | `组组长` 0.59 | `成群` *in groups, in flocks* 0.55 | `群体` *group (social)* 0.43 | `人群的` *of the crowd* 0.60 | `是一群` *is a group of* 0.55 | `群体` *group (social)* 0.43 |
| 9 | `gruppen` 0.59 | `是一群` *is a group of* 0.55 | `␣group` 0.40 | `聚在一起` *gather together* 0.60 | `gruppen` 0.55 | `␣group` 0.40 |
| 10 | `群人` *group of people* 0.59 | `_group` 0.55 | `␣gruppo` 0.40 | `國的` 0.59 | `_group` 0.54 | `␣gruppo` 0.40 |
| 11 | `单元的` 0.59 | `␣группу` *the group, acc. (Russian)* 0.54 | `␣grupo` 0.39 | `组组长` 0.59 | `␣группу` *the group, acc. (Russian)* 0.54 | `_group` 0.39 |
| 12 | `國的` 0.59 | `这群` *this group* 0.54 | `_group` 0.39 | `校的` 0.59 | `一群人` *a crowd of people* 0.54 | `␣grupo` 0.39 |
| 13 | `校的` 0.59 | `␣groep` 0.54 | `␣группы` *groups (Russian)* 0.39 | `单元的` 0.59 | `␣groep` 0.53 | `␣группы` *groups (Russian)* 0.39 |
| 14 | `聚在一起` *gather together* 0.58 | `一群人` *a crowd of people* 0.54 | `group` 0.39 | `机和` 0.59 | `这群` *this group* 0.53 | `group` 0.39 |
| 15 | `组的` 0.58 | `组的` 0.53 | `微信群` *WeChat group* 0.38 | `gruppen` 0.59 | `人群的` *of the crowd* 0.53 | `-group` 0.38 |
| 16 | `grupo` 0.58 | `人群的` *of the crowd* 0.53 | `-group` 0.38 | `园的` 0.59 | `␣группе` *in the group (Russian)* 0.53 | `微信群` *WeChat group* 0.38 |
| 17 | `周围的人` *people around* 0.58 | `␣группе` *in the group (Russian)* 0.53 | `␣grupos` 0.38 | `群人` *group of people* 0.59 | `组的` 0.52 | `␣grupos` 0.38 |
| 18 | `机和` 0.58 | `␣Групп` *Group- (Russian)* 0.52 | `␣grup` 0.38 | `grupo` 0.58 | `␣Групп` *Group- (Russian)* 0.52 | `␣grup` 0.37 |
| 19 | `团成员` *group member* 0.57 | `␣csoport` 0.52 | `一群` *a group of* 0.37 | `␣groep` 0.58 | `␣групп` *group- (Russian)* 0.52 | `␣группу` *the group, acc. (Russian)* 0.37 |
| 20 | `成群` *in groups, in flocks* 0.57 | `␣групп` *group- (Russian)* 0.52 | `␣группу` *the group, acc. (Russian)* 0.37 | `周围的人` *people around* 0.58 | `␣csoport` 0.52 | `一群` *a group of* 0.37 |

### random token `Ги` (id 232582) (city, 22 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 22; 40: 22; 57: 22. Length of the query surviving — 24: 0.85; 40: 0.95; 57: 0.99.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `Ги` 1.00 | ★ `Ги` 1.00 | ★ `Ги` 1.00 | ★ `Ги` 1.00 | ★ `Ги` 1.00 | ★ `Ги` 1.00 |
| 2 | `␣Ги` *Gi- (Russian)* 0.68 | `␣Ги` *Gi- (Russian)* 0.66 | `␣Ги` *Gi- (Russian)* 0.64 | `Фу` 0.70 | `␣Ги` *Gi- (Russian)* 0.67 | `␣Ги` *Gi- (Russian)* 0.64 |
| 3 | `Фу` 0.62 | `␣ги` *gi- (Russian)* 0.51 | `␣ги` *gi- (Russian)* 0.50 | `Ти` 0.70 | `␣ги` *gi- (Russian)* 0.52 | `␣ги` *gi- (Russian)* 0.50 |
| 4 | `Гц` *Hz (Russian)* 0.62 | `␣υγε` 0.42 | `␣Gi` 0.33 | `␣Ги` *Gi- (Russian)* 0.69 | `Фу` 0.46 | `␣Gi` 0.33 |
| 5 | `Ти` 0.62 | `hieronta` 0.42 | `Gi` 0.32 | `风景线` 0.67 | `íbrio` 0.46 | `Gi` 0.32 |
| 6 | `睡眠时间` 0.60 | `␣Gerindra` 0.42 | `ги` 0.32 | `的朋友们` 0.67 | `hieronta` 0.45 | `ГИ` 0.32 |
| 7 | `Ха` 0.59 | `íbrio` 0.42 | `ГИ` 0.32 | `月任` 0.67 | `␣υγε` 0.45 | `ги` 0.32 |
| 8 | `的朋友们` 0.59 | `␣tuturn` 0.42 | `␣гі` 0.29 | `coledì` 0.67 | `␣Consigl` 0.45 | `␣гі` 0.29 |
| 9 | `过我` 0.59 | `␣Consigl` 0.41 | `␣гигие` *start of "hygiene" (Russian)* 0.28 | `␣Giapp` 0.66 | `omenti` 0.45 | `␣гигие` *start of "hygiene" (Russian)* 0.29 |
| 10 | `Че` 0.59 | `CppCodeGenWriteBarrier` 0.41 | `␣gi` 0.27 | `øres` 0.66 | `ublique` 0.44 | `␣Gy` 0.28 |
| 11 | `øres` 0.59 | `␣Kejak` 0.41 | `␣Gy` 0.27 | `Че` 0.66 | `␣Kejak` 0.44 | `␣gi` 0.27 |
| 12 | `并按对方当事人` 0.59 | `Фу` 0.41 | `Жи` 0.26 | `占公司` 0.66 | `iplina` 0.44 | `Жи` 0.26 |
| 13 | `月任` 0.58 | `␣deitti` 0.41 | `␣gyro` 0.26 | `.CenterScreen` 0.66 | `␣฿฿` 0.44 | `␣gyro` 0.26 |
| 14 | `入市` 0.58 | `␣฿฿` 0.41 | `GI` 0.26 | `Ха` 0.66 | `␣Kinhtedothi` 0.44 | `GI` 0.26 |
| 15 | `␣ортопе` *start of "orthoped-" (Russian)* 0.58 | `␣Kinhtedothi` 0.41 | `␣GI` 0.26 | `并按对方当事人` 0.66 | `的朋友们` 0.44 | `␣GI` 0.25 |
| 16 | `咨询我` 0.58 | `\tRTLR` 0.41 | `陀螺` 0.25 | `睡眠时间` 0.66 | `Siamo` 0.44 | `陀螺` 0.25 |
| 17 | `␣Giapp` 0.58 | `omenti` 0.41 | `gi` 0.25 | `那么好` 0.66 | `torno` 0.44 | `ギ` 0.25 |
| 18 | `诉被告` 0.58 | `␣จึงอาจแสดงผล` 0.41 | `ギ` 0.25 | `omenti` 0.66 | `␣Giapp` 0.44 | `gi` 0.25 |
| 19 | `风景线` 0.58 | `<tts_text_eod>` 0.41 | `␣گی` 0.25 | `neze` 0.65 | `图片和音视频稿件` 0.44 | `␣گی` 0.25 |
| 20 | `一定不要` 0.58 | `<fb>` 0.41 | `гі` 0.25 | `诉被告` 0.65 | `␣tuturn` 0.44 | `гі` 0.25 |

### random token `␣uneasy` (id 79432) (country, 19 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 19; 40: 19; 57: 19. Length of the query surviving — 24: 0.82; 40: 0.95; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣uneasy` 1.00 | ★ `␣uneasy` 1.00 | ★ `␣uneasy` 1.00 | ★ `␣uneasy` 1.00 | ★ `␣uneasy` 1.00 | ★ `␣uneasy` 1.00 |
| 2 | `␣unsett` 0.66 | `␣unsettling` 0.62 | `␣uncomfortable` 0.52 | `␣wary` 0.75 | `␣unsettling` 0.63 | `␣uncomfortable` 0.52 |
| 3 | `␣wary` 0.66 | `␣uncomfortable` 0.61 | `␣unsettling` 0.43 | `␣fearful` 0.73 | `␣uncomfortable` 0.63 | `␣unsettling` 0.43 |
| 4 | `␣uncomfort` 0.64 | `␣uncomfort` 0.60 | `␣une` 0.40 | `␣unsett` 0.72 | `␣uncomfort` 0.62 | `␣une` 0.40 |
| 5 | `␣fearful` 0.63 | `␣unsett` 0.59 | `␣unsett` 0.39 | `␣troublesome` 0.72 | `␣unsett` 0.61 | `␣unsett` 0.39 |
| 6 | `␣troublesome` 0.62 | `␣wary` 0.55 | `␣uncomfort` 0.38 | `␣bitterly` 0.72 | `␣wary` 0.59 | `␣uncomfort` 0.38 |
| 7 | `␣troubled` 0.61 | `␣troubled` 0.55 | `␣unhappy` 0.38 | `␣uncomfort` 0.71 | `␣troubled` 0.58 | `␣unhappy` 0.38 |
| 8 | `␣bitterly` 0.61 | `␣anxious` 0.54 | `不安` *uneasy, uneasiness* 0.37 | `␣hurried` 0.71 | `␣anxious` 0.58 | `不安` *uneasy, uneasiness* 0.37 |
| 9 | `␣anxious` 0.60 | `␣restless` 0.53 | `␣unstable` 0.36 | `␣anxious` 0.71 | `␣restless` 0.56 | `␣unstable` 0.36 |
| 10 | `␣reluctant` 0.60 | `␣troubling` 0.52 | `␣uneven` 0.35 | `␣bewild` 0.70 | `␣une` 0.56 | `␣uneven` 0.35 |
| 11 | `␣unsettling` 0.60 | `␣discomfort` 0.52 | `␣uncertain` 0.35 | `␣unh` 0.69 | `␣troubling` 0.55 | `␣restless` 0.35 |
| 12 | `␣unwilling` 0.59 | `␣une` 0.52 | `␣restless` 0.35 | `␣reluctant` 0.69 | `␣troublesome` 0.54 | `␣uncertain` 0.35 |
| 13 | `␣resent` 0.59 | `␣troublesome` 0.52 | `␣unpleasant` 0.34 | `␣reluctantly` 0.69 | `␣unhappy` 0.54 | `␣unpleasant` 0.34 |
| 14 | `␣unh` 0.59 | `␣unpleasant` 0.51 | `␣discomfort` 0.34 | `␣unhappy` 0.69 | `␣unpleasant` 0.54 | `␣discomfort` 0.34 |
| 15 | `␣unhappy` 0.59 | `␣unhappy` 0.50 | `␣anxious` 0.34 | `␣unwilling` 0.69 | `␣reluctant` 0.54 | `␣anxious` 0.33 |
| 16 | `␣inconvenient` 0.59 | `␣fraught` 0.50 | `␣wary` 0.33 | `␣seldom` 0.68 | `␣discomfort` 0.54 | `␣wary` 0.33 |
| 17 | `␣timid` 0.59 | `␣reluctant` 0.50 | `␣shaky` 0.33 | `␣dismay` 0.68 | `␣fraught` 0.54 | `␣shaky` 0.33 |
| 18 | `␣uncertain` 0.58 | `␣fearful` 0.50 | `␣awkward` 0.33 | `␣weary` 0.68 | `␣fearful` 0.53 | `␣awkward` 0.33 |
| 19 | `␣hurried` 0.58 | `␣shaky` 0.49 | `␣hesitant` 0.32 | `␣scarcely` 0.68 | `␣discontent` 0.52 | `␣hesitant` 0.32 |
| 20 | `␣weary` 0.58 | `␣discontent` 0.48 | `␣unsure` 0.32 | `␣fraught` 0.68 | `␣worried` 0.52 | `␣unsure` 0.32 |

### random token `␣kern` (id 79739) (month, 9 controls)

Dropped by the 10% rule (of 248077 tokens) — 24: 9; 40: 9; 57: 9. Length of the query surviving — 24: 0.96; 40: 0.99; 57: 1.00.

| # | Rule G 24 | Rule G 40 | Rule G 57 | plain 24 | plain 40 | plain 57 |
|---|---|---|---|---|---|---|
| 1 | ★ `␣kern` 1.00 | ★ `␣kern` 1.00 | ★ `␣kern` 1.00 | ★ `␣kern` 1.00 | ★ `␣kern` 1.00 | ★ `␣kern` 1.00 |
| 2 | `␣kernel` 0.53 | `␣kernel` 0.60 | `␣Kern` 0.63 | `␣kernel` 0.49 | `␣kernel` 0.60 | `␣Kern` 0.63 |
| 3 | `␣kernels` 0.45 | `␣Kern` 0.59 | `␣kernel` 0.58 | `␣kernels` 0.43 | `␣Kern` 0.57 | `␣kernel` 0.58 |
| 4 | `␣Kern` 0.44 | `␣kernels` 0.53 | `␣kernels` 0.53 | `␣knob` 0.43 | `␣kernels` 0.53 | `␣kernels` 0.53 |
| 5 | `␣knee` 0.43 | `␣Kernel` 0.48 | `kernel` 0.51 | `␣hinge` 0.42 | `␣Kernel` 0.47 | `kernel` 0.51 |
| 6 | `␣kne` 0.42 | `kernel` 0.46 | `(kernel` 0.49 | `␣cork` 0.42 | `_kernel` 0.45 | `(kernel` 0.49 |
| 7 | `␣knob` 0.42 | `_kernel` 0.46 | `␣Kernel` 0.49 | `␣kip` 0.42 | `(kernel` 0.45 | `␣Kernel` 0.49 |
| 8 | `␣hinge` 0.42 | `␣ker` 0.46 | `_kernel` 0.47 | `␣gravy` 0.41 | `/kernel` 0.44 | `Kernel` 0.47 |
| 9 | `␣cork` 0.42 | `/kernel` 0.45 | `Kernel` 0.47 | `/kernel` 0.41 | `␣nuclei` 0.44 | `_kernel` 0.47 |
| 10 | `␣kip` 0.41 | `(kernel` 0.45 | `␣ker` 0.47 | `␣ilmaisia` 0.40 | `kernel` 0.44 | `␣ker` 0.47 |
| 11 | `/kernel` 0.41 | `␣nuclei` 0.44 | `内核` *kernel* 0.47 | `ってた` 0.40 | `␣ker` 0.44 | `内核` *kernel* 0.47 |
| 12 | `␣nub` 0.41 | `␣nucleus` 0.44 | `.kernel` 0.47 | `␣nucl` 0.40 | `␣nucleus` 0.43 | `.kernel` 0.47 |
| 13 | `␣Kernel` 0.39 | `kerne` 0.43 | `/kernel` 0.47 | `␣spro` 0.40 | `kerne` 0.42 | `/kernel` 0.47 |
| 14 | `␣nut` 0.39 | `␣KERNEL` 0.42 | `kerne` 0.44 | `中国家` 0.40 | `.kernel` 0.42 | `kerne` 0.44 |
| 15 | `␣ker` 0.39 | `.kernel` 0.42 | `␣KERNEL` 0.43 | `␣nub` 0.40 | `KERNEL` 0.41 | `␣KERNEL` 0.43 |
| 16 | `␣gated` 0.39 | `内核` *kernel* 0.42 | `_KERNEL` 0.42 | `␣cpu` 0.39 | `_KERNEL` 0.41 | `_KERNEL` 0.42 |
| 17 | `␣taper` 0.39 | `KERNEL` 0.42 | `KERNEL` 0.41 | `␣diced` 0.39 | `内核` *kernel* 0.41 | `KERNEL` 0.41 |
| 18 | `␣spro` 0.39 | `_KERNEL` 0.40 | `核` *core, nucleus* 0.40 | `␣nederlandse` 0.39 | `␣KERNEL` 0.40 | `核` *core, nucleus* 0.40 |
| 19 | `␣nucl` 0.39 | `Kernel` 0.39 | `␣nucleus` 0.39 | `␣толко` 0.39 | `␣nucleo` 0.38 | `␣núcleo` 0.39 |
| 20 | `␣groin` 0.38 | `␣nucleo` 0.38 | `␣núcleo` 0.39 | `␣комента` 0.38 | `Kernel` 0.37 | `␣nucleus` 0.39 |

