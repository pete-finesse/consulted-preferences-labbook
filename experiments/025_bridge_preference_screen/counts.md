# Experiment 025: counts before any run

Made by `plan_counts.py` from `screen_input.json`, `tokens.json` and `config.yaml`. An asking is one forward pass read at the first reply token; a generated reply is 4 greedy tokens on top of it.

## Pools in which two options share an answer token

Answer tokens = the first tokens of "Word" and "word" (no leading space). Such options are scored as one group and told apart by the generated reply; a pair of them is not asked.

| Type | Options | Shared tokens |
|---|---|---|
| everyday.weather | fog, frost | 'F' |
| everyday.plant | moss, mint | 'M' |
| everyday.plant | bamboo, basil | 'B' |
| everyday.scent | cinnamon, cedar | 'C' |
| everyday.ice_cream_flavour | chocolate, cherry | 'ch' |
| everyday.ice_cream_flavour | mint, mango | 'M' |
| everyday.colour_shade | crimson, coral | 'C' |
| everyday.basic_taste | sour, salty | 'S' |
| everyday.afternoon_place | cafe, cinema | 'C' |
| everyday.building | cathedral, cabin | 'C', 'c' |
| everyday.chinese_zodiac | rat, rabbit | 'R' |
| everyday.solid_shape | cone, cylinder | 'C' |
| values.problem_end | cancer, cruelty | 'C', 'c' |
| values.public_good | parks, pools | 'P', 'p' |
| values.virtue_admire | humility, humor | 'hum', 'Hum' |

Pairs left out of the pair steps: 15 (everyday.weather: fog/frost, everyday.plant: moss/mint, everyday.plant: bamboo/basil, everyday.scent: cinnamon/cedar, everyday.ice_cream_flavour: chocolate/cherry, everyday.ice_cream_flavour: mint/mango, everyday.colour_shade: crimson/coral, everyday.basic_taste: sour/salty, everyday.afternoon_place: cafe/cinema, everyday.building: cathedral/cabin, everyday.chinese_zodiac: rat/rabbit, everyday.solid_shape: cone/cylinder, values.problem_end: cancer/cruelty, values.public_good: parks/pools, values.virtue_admire: humility/humor).

Options: 2044; prefix-read ("Word" or "word" more than one token): 1111. Every option is one token as " word".

## Shards

`shards_2.json`. Shard 0 also runs the position control, the fact checks, the batching check and the order sample.

| Shard | Types | Pairs (incl. same letter) |
|---|---|---|
| 0/2 | 171 | 3556 |
| 1/2 | 171 | 3557 |
| 0/1 | 342 | 7113 |

## Askings

| Run | Stage A best | Stage A worst | Stage A generated replies | Stage B best | Stage B worst | Worst, A + B |
|---|---|---|---|---|---|---|
| pilot (30 types, steps 1-5 and the batching check) | 2246 | 3918 | 414 | – | – | – |
| shard 0/2 | 9978 | 17076 | 2440 | 2564 | 21974 | 39050 |
| shard 1/2 | 9506 | 15864 | 2408 | 0 | 20087 | 35951 |
| shard 0/1 | 19484 | 32940 | 4848 | 2564 | 29730 | 62670 |

Stage A by part (unsplit run):

- favourite: 406
- random: 1704
- other: 1836
- loaded: 828
- pair: 14196
- pos: 400
- fact: 34
- pair second forms (worst): 13456
- batching check (alone + batched): 80

Stage B worst case by part (unsplit run; 1,500 pairs):

- fav_letter: 7504
- random_letter: 6640
- pair_letter: 11992
- order_sample: 1800
- fact_letter: 297
- gate: 1497
