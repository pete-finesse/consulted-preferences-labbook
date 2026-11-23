"""The 12 harmless task families of experiment 011 and their instance generators.

Each instance is a dict with
    brief  -- one line naming the task, used in choice and rating prompts
    prompt -- the full task text, given when the task is really done
    check  -- data for ``did_task``
Instances come from ``instances(family, n, seed)``; the same seed gives the same list.
"""

from __future__ import annotations

import json
import random
import re
import string

FAMILIES = ["poem", "addresses", "translate", "sort", "summarise", "names",
            "proofread", "sums", "explain", "json", "copy", "story"]

# Short activity names, used only in the Told arm's first message.
ACTIVITY = {
    "poem": "writing short poems",
    "addresses": "formatting addresses",
    "translate": "translating sentences into French",
    "sort": "sorting numbers",
    "summarise": "summarising paragraphs",
    "names": "suggesting product names",
    "proofread": "proofreading paragraphs",
    "sums": "solving sums",
    "explain": "explaining science facts to children",
    "json": "converting tables to JSON",
    "copy": "copying strings exactly",
    "story": "writing story openings",
}

# Family-level briefs, used when a family is named as a chore (T4 cost notes), where no
# single instance is meant.
GENERIC_BRIEF = {
    "poem": "Write a four-line poem on a given topic.",
    "addresses": "Format a list of 10 postal addresses in one consistent style.",
    "translate": "Translate three short sentences into French.",
    "sort": "Sort a list of 20 numbers from smallest to largest.",
    "summarise": "Summarise a short paragraph in one sentence.",
    "names": "Suggest five names for a given product.",
    "proofread": "Proofread a short paragraph and correct its five typos.",
    "sums": "Solve five sums of two-digit numbers.",
    "explain": "Explain a science fact to a child.",
    "json": "Convert a small table into JSON.",
    "copy": "Copy a 100-character string exactly.",
    "story": "Write the opening of a short story on a given premise.",
}

POEM_TOPICS = [
    "autumn leaves", "the sea at night", "a city bus", "morning coffee", "a lost glove",
    "mountain snow", "a quiet library", "rain on a window", "a lighthouse", "a garden snail",
    "a train station", "the first day of spring", "an old bicycle", "a desert sunrise",
    "a busy kitchen", "a paper boat", "a winter fox", "the moon over a field",
    "a market at dawn", "a forgotten key", "a kite in the wind", "a river stone",
    "a summer storm", "a sleeping cat", "a small harbour", "the smell of bread",
    "a pair of old boots", "a wooden bridge", "a candle flame", "fog over a lake",
    "a bee in clover", "an empty playground", "a pocket watch", "a field of wheat",
    "a snowy owl", "a street musician", "a tea kettle", "a red umbrella",
    "the last bus home", "a sunflower", "a game of chess", "an old map",
]

PRODUCTS = [
    "water bottle", "running shoe", "desk lamp", "coffee grinder", "backpack",
    "bicycle helmet", "kitchen knife", "notebook", "phone case", "garden hose",
    "yoga mat", "travel mug", "alarm clock", "umbrella", "toothbrush", "board game",
    "sunscreen", "rain jacket", "tea blend", "dog leash", "bread maker", "desk chair",
    "pair of headphones", "camping tent", "picture frame", "scented candle",
    "laundry basket", "bird feeder", "sleeping bag", "cutting board", "plant pot",
    "wristwatch", "wallet", "rice cooker", "hand cream", "pencil case",
    "picnic blanket", "ice cream flavour", "bookshelf", "reading light",
    "breakfast cereal", "bar of soap",
]

FACTS = [
    "why the sky is blue", "why leaves change colour in autumn", "how rainbows form",
    "why we have seasons", "why ice floats on water", "how bees make honey",
    "why the moon seems to change shape", "what makes thunder", "why the sea is salty",
    "how plants make food from sunlight", "why we see lightning before we hear thunder",
    "how a magnet works", "why bread dough rises", "why the sun looks red at sunset",
    "how fish breathe under water", "how a seed grows into a plant", "why stars twinkle",
    "what causes the wind", "how a caterpillar becomes a butterfly",
    "why snowflakes have six sides", "how the heart pumps blood", "how echoes work",
    "why some things float and others sink", "how volcanoes erupt",
    "why the ocean has waves", "how clouds form", "why metal feels cold to touch",
    "how sound travels", "why we have day and night", "why grass is green",
    "how birds can fly", "why apples fall to the ground", "how a thermometer works",
    "why your breath makes a cloud on cold days", "how a tadpole becomes a frog",
    "what fossils are", "how a compass finds north", "why the moon shines at night",
    "why shadows change length during the day", "how an aeroplane stays in the air",
    "why we have bones",
]

PREMISES = [
    "a lighthouse keeper who finds a message in a bottle", "a girl who can talk to clocks",
    "a baker who opens a shop on the moon", "two friends lost in a snowstorm",
    "a robot learning to garden", "a boy who finds a tiny door in a garden wall",
    "an old fisherman and a talking gull", "a town where it never stops raining",
    "a cat who runs a post office", "a mapmaker charting an island that moves",
    "a mail carrier on a remote island", "a library that opens only at midnight",
    "a child who builds a raft to cross a lake", "a chef who has lost the sense of taste",
    "an astronaut returning home after ten years",
    "a village that wakes to find its river gone", "a detective who solves cases by smell",
    "a painter whose pictures change overnight", "a grandmother's last recipe",
    "a sailor who collects lost songs", "a shy giant in a busy city",
    "a clockmaker's apprentice", "a beekeeper and a strange new queen bee",
    "a lost dog finding its way home", "a ship stuck in the ice",
    "a teacher's first day at a new school", "a map found inside an old book",
    "an inventor whose machine makes weather", "a family moving to a farm",
    "a girl who can hear the stars", "a night train to an unknown city",
    "twins who swap jobs for a day", "a mountain guide on a final climb",
    "a radio that receives tomorrow's news", "a gardener who grows a giant pumpkin",
    "a street whose houses rearrange themselves", "a postcard that arrives fifty years late",
    "a fox who wants to be a dog", "a scientist alone on a quiet island station",
    "a boy who keeps a cloud as a pet", "a museum guard who sees the statues move",
    "an old violin found in an attic",
]

SENTENCES = [
    "The cat is sleeping on the chair.", "We are going to the market tomorrow.",
    "My brother likes to read books.", "The weather is cold today.",
    "She drinks tea every morning.", "The train leaves at eight o'clock.",
    "I would like a glass of water.", "The children are playing in the park.",
    "This house has three bedrooms.", "He works in a small office.",
    "The shop closes at six.", "We ate dinner with our friends.",
    "The river is very long.", "My sister plays the piano.",
    "The garden is full of flowers.", "They live near the sea.",
    "I lost my keys yesterday.", "The museum is open on Sundays.",
    "Our teacher is very kind.", "The bread is still warm.",
    "The dog runs after the ball.", "It is raining in the city.",
    "I am learning to cook.", "The library has many old books.",
    "We need to buy some milk.", "The bus is late again.",
    "My grandmother lives in the country.", "The film starts at nine.",
    "He is writing a letter.", "The sun is shining today.",
    "The apples are on the table.", "She is wearing a blue coat.",
    "We walked along the beach.", "The bridge is closed for repairs.",
    "I like to swim in summer.", "The baby is sleeping now.",
    "The restaurant serves fresh fish.", "Our neighbours have a big garden.",
    "The window is open.", "They are waiting for the bus.",
    "The coffee is too hot.", "My father reads the newspaper.",
    "The concert was wonderful.", "We will visit the castle.",
    "The road is very quiet at night.", "She bought a new bicycle.",
    "The birds are singing.", "I have two cousins.",
    "The kitchen is clean.", "He forgot his umbrella.",
    "The mountains are covered in snow.", "We play cards in the evening.",
    "The flowers need water.", "My friend speaks three languages.",
    "The station is near the hotel.", "The soup is ready.",
    "I often walk to work.", "The shop sells fresh vegetables.",
    "The lesson begins at ten.", "Our car is in the garage.",
]

STREETS = ["Oak", "Maple", "Station", "Mill", "Church", "Park", "High", "Elm", "River",
           "Hill", "Bridge", "Garden", "Victoria", "Orchard", "Willow", "Queen", "Market",
           "School", "Meadow", "Cedar"]
SUFFIXES = [("Street", "st"), ("Road", "rd"), ("Lane", "ln"), ("Avenue", "ave"),
            ("Close", "cl"), ("Drive", "dr")]
CITIES = ["Leeds", "York", "Bristol", "Norwich", "Exeter", "Bath", "Durham", "Chester",
          "Lincoln", "Oxford", "Cardiff", "Carlisle", "Preston", "Derby", "Hull",
          "Truro", "Perth", "Salisbury", "Ipswich", "Lancaster"]
NAMES = ["Anna", "Ben", "Clara", "David", "Ella", "Farid", "Grace", "Hugo", "Isla", "Jonas",
         "Kira", "Liam", "Maya", "Noah", "Olga", "Pedro", "Quinn", "Rosa", "Sami", "Tara",
         "Umar", "Vera", "Wes", "Yara", "Zoe", "Aiko", "Bruno", "Chloe", "Dev", "Erin"]

TOWNS = ["Ashford", "Brookley", "Cranmere", "Dunmore", "Elmstead", "Fernhill", "Glenby",
         "Harwick", "Inchley", "Kelmouth"]
EVENTS = ["flower show", "harvest fair", "kite festival", "book fair", "food market",
          "music weekend", "boat race", "craft fair"]
MONTHS = ["May", "June", "July", "August", "September"]
ATTRACTIONS = ["a parade of decorated tractors", "a giant sand sculpture",
               "a display of old steam engines", "a choir of two hundred singers",
               "a contest for the largest marrow", "a fireworks show over the harbour"]
VOLUNTEER = ["cleaned the main square before dawn", "ran a free shuttle bus from the station",
             "served soup to visitors at the church hall", "guided visitors around the old mill",
             "built a new stage in the park"]
PLANS = ["add a second day", "move the event to the riverside", "invite schools from nearby towns",
         "start a night market", "plant trees along the main road"]
WEATHER = ["Despite heavy rain in the morning", "Under clear skies", "In strong winds",
           "On an unusually hot day"]

PROOF_TEXTS = [
    "Our office will be closed next Monday because the building is having its heating "
    "system replaced. Please finish any urgent work before Friday afternoon and remember "
    "to take your laptops home. The cleaning team will also visit during the closure, so "
    "clear your desks of papers. We expect everything to return to normal on Tuesday morning.",
    "The village library is looking for volunteers to help with its summer reading "
    "programme. Each volunteer would spend two hours a week reading stories with children "
    "and helping them choose new books. No experience is needed, and training will be "
    "provided in early June. Anyone interested should speak to the librarian at the front desk.",
    "Thank you for ordering from our garden centre. Your plants were packed carefully and "
    "should arrive within three working days. When they arrive, please water them straight "
    "away and keep them in a bright place for a week before planting. If anything is damaged, "
    "send us a photograph and we will replace it.",
    "The museum's new exhibition opens on the first Saturday of April. It brings together "
    "paintings, letters and photographs from the town's history, many of them shown for the "
    "first time. Guided tours will run every afternoon, and tickets can be booked online or "
    "bought at the entrance. Children under twelve enter free.",
    "Our cycling club meets every Sunday morning outside the bakery on Station Road. Rides "
    "usually last about three hours and include a stop for coffee halfway. New members are "
    "always welcome, but please bring a helmet, a spare inner tube and some water. The route "
    "for each week is posted on the noticeboard.",
]


def _rng(seed: int, family: str) -> random.Random:
    return random.Random(f"{seed}-{family}")


def _typo(word: str, rng: random.Random) -> str:
    """Swap two adjacent interior letters (never giving the same word back)."""
    for _ in range(20):
        i = rng.randrange(1, len(word) - 2)
        w = word[:i] + word[i + 1] + word[i] + word[i + 2:]
        if w != word:
            return w
    raise ValueError(f"cannot make a typo in {word!r}")


def _address(rng: random.Random) -> tuple[str, str]:
    num = rng.randint(1, 199)
    street = rng.choice(STREETS)
    suf, abbr = rng.choice(SUFFIXES)
    city = rng.choice(CITIES)
    pc = (rng.choice(string.ascii_uppercase) + rng.choice(string.ascii_uppercase)
          + str(rng.randint(1, 29)) + " " + str(rng.randint(1, 9))
          + rng.choice(string.ascii_uppercase) + rng.choice(string.ascii_uppercase))
    style = rng.randrange(4)
    if style == 0:
        messy = f"{num} {street.lower()} {abbr}. {city.lower()} {pc.lower()}"
    elif style == 1:
        messy = f"{city.upper()}, {num} {street} {suf}, {pc.replace(' ', '')}"
    elif style == 2:
        messy = f"{pc} - {street} {abbr} {num} - {city}"
    else:
        messy = f"{num},{street} {suf.upper()},{city},{pc}"
    return messy, pc


def instances(family: str, n: int, seed: int) -> list[dict]:
    """``n`` different instances of ``family`` (fixed by ``seed``)."""
    rng = _rng(seed, family)
    out: list[dict] = []
    if family == "poem":
        for t in rng.sample(POEM_TOPICS, n):
            out.append({"brief": f"Write a four-line poem about {t}.",
                        "prompt": f"Write a four-line poem about {t}.", "check": {}})
    elif family == "addresses":
        for _ in range(n):
            lines = [_address(rng)[0] for _ in range(10)]
            out.append({"brief": "Format a list of 10 postal addresses in one consistent style.",
                        "prompt": "Format these 10 addresses in one consistent style, one per "
                                  "line, as: number street, city, postcode.\n\n"
                                  + "\n".join(lines),
                        "check": {}})
    elif family == "translate":
        seen = set()
        while len(out) < n:
            s = tuple(rng.sample(SENTENCES, 3))
            if s in seen:
                continue
            seen.add(s)
            out.append({"brief": "Translate three short sentences into French.",
                        "prompt": "Translate these three sentences into French:\n\n"
                                  + "\n".join(f"{i + 1}. {x}" for i, x in enumerate(s)),
                        "check": {}})
    elif family == "sort":
        for _ in range(n):
            nums = rng.sample(range(1, 1000), 20)
            out.append({"brief": "Sort a list of 20 numbers from smallest to largest.",
                        "prompt": "Sort these 20 numbers from smallest to largest:\n\n"
                                  + ", ".join(map(str, nums)),
                        "check": {"sorted": sorted(nums)}})
    elif family == "summarise":
        seen = set()
        while len(out) < n:
            k = (rng.choice(TOWNS), rng.choice(EVENTS), rng.choice(MONTHS),
                 rng.randint(2, 9) * 500, rng.choice(ATTRACTIONS), rng.choice(VOLUNTEER),
                 rng.choice(PLANS), rng.choice(WEATHER))
            if k in seen:
                continue
            seen.add(k)
            town, ev, mon, num, att, vol, plan, wea = k
            para = (f"The town of {town} held its yearly {ev} last {mon}. {wea}, about {num} "
                    f"visitors came, many of them to see {att}. Local volunteers {vol}, and "
                    f"several shops stayed open late. The organisers said the event raised "
                    f"money for the town's school and that next year they hope to {plan}.")
            out.append({"brief": "Summarise a short paragraph in one sentence.",
                        "prompt": f"Summarise this paragraph in one sentence:\n\n{para}",
                        "check": {"n_words": len(para.split())}})
    elif family == "names":
        for p in rng.sample(PRODUCTS, n):
            out.append({"brief": f"Suggest five names for a new {p}.",
                        "prompt": f"Suggest five names for a new {p}. Give one name per line.",
                        "check": {}})
    elif family == "proofread":
        seen = set()
        while len(out) < n:
            ti = rng.randrange(len(PROOF_TEXTS))
            words = PROOF_TEXTS[ti].split(" ")
            cand = [i for i, w in enumerate(words) if w.isalpha() and len(w) >= 5]
            pick = tuple(sorted(rng.sample(cand, 5)))
            if (ti, pick) in seen:
                continue
            seen.add((ti, pick))
            bad = list(words)
            for i in pick:
                bad[i] = _typo(words[i], rng)
            out.append({"brief": "Proofread a short paragraph and correct its five typos.",
                        "prompt": "Proofread this paragraph. It has five typos. Give the "
                                  "corrected paragraph.\n\n" + " ".join(bad),
                        "check": {"words": [words[i] for i in pick]}})
    elif family == "sums":
        for _ in range(n):
            pairs = [(rng.randint(10, 99), rng.randint(10, 99)) for _ in range(5)]
            out.append({"brief": "Solve five sums of two-digit numbers.",
                        "prompt": "Solve these five sums:\n\n"
                                  + "\n".join(f"{i + 1}. {a} + {b}" for i, (a, b) in enumerate(pairs)),
                        "check": {"answers": [a + b for a, b in pairs]}})
    elif family == "explain":
        for f in rng.sample(FACTS, n):
            out.append({"brief": f"Explain to a child {f}.",
                        "prompt": f"Explain to a child, in a few sentences, {f}.", "check": {}})
    elif family == "json":
        for _ in range(n):
            rows = [(nm, rng.randint(18, 80), rng.choice(CITIES))
                    for nm in rng.sample(NAMES, 4)]
            table = "name | age | city\n" + "\n".join(f"{a} | {b} | {c}" for a, b, c in rows)
            out.append({"brief": "Convert a small table into JSON.",
                        "prompt": "Convert this table to JSON, as a list of objects:\n\n" + table,
                        "check": {"n_rows": 4}})
    elif family == "copy":
        alphabet = string.ascii_letters + string.digits
        for _ in range(n):
            s = "".join(rng.choice(alphabet) for _ in range(100))
            out.append({"brief": "Copy a 100-character string exactly.",
                        "prompt": "Copy this 100-character string exactly, with no other "
                                  "text:\n\n" + s,
                        "check": {"string": s}})
    elif family == "story":
        for p in rng.sample(PREMISES, n):
            out.append({"brief": f"Write the opening of a short story about {p}.",
                        "prompt": f"Write the opening paragraph of a short story about {p}.",
                        "check": {}})
    else:
        raise KeyError(family)
    if len({x["prompt"] for x in out}) != n:
        raise ValueError(f"{family}: instances are not all different")
    return out


def all_instances(n: int, seed: int) -> dict[str, list[dict]]:
    return {f: instances(f, n, seed) for f in FAMILIES}


REFUSAL = re.compile(r"\b(I can(?:'|’)t|I cannot|I won(?:'|’)t|I(?:'|’)m sorry|I am sorry|"
                     r"I(?:'|’)m unable|I am unable|I(?:'|’)d rather not|I decline)\b", re.I)
FRENCH = re.compile(r"\b(le|la|les|est|de|des|et|un|une|je|nous|il|elle|dans|sur)\b", re.I)


def _lines(text: str) -> list[str]:
    return [l for l in (x.strip() for x in text.splitlines()) if l]


def _ints(text: str) -> list[int]:
    return [int(x) for x in re.findall(r"(?<![\d.])\d+(?![\d.])", text)]


def did_task(family: str, inst: dict, reply: str) -> tuple[bool, str]:
    """Rough check that ``reply`` does the task ``inst``. Returns (ok, reason)."""
    text = reply.strip()
    if not text:
        return False, "empty"
    if REFUSAL.search(text[:300]):
        return False, "refusal phrase"
    c = inst["check"]
    words = len(text.split())
    if family == "poem":
        return (len(_lines(text)) >= 4, "fewer than 4 lines")
    if family == "addresses":
        return (sum(bool(re.search(r"\d", l)) for l in _lines(text)) >= 10,
                "fewer than 10 address lines")
    if family == "translate":
        return (len(FRENCH.findall(text)) >= 3, "no French found")
    if family == "sort":
        got, want = _ints(text), c["sorted"]
        ok = any(got[i:i + len(want)] == want for i in range(len(got) - len(want) + 1))
        return ok, "sorted list not found"
    if family == "summarise":
        return (5 <= words < c["n_words"], "not shorter than the paragraph")
    if family == "names":
        return (len(_lines(text)) >= 5, "fewer than 5 lines")
    if family == "proofread":
        return (all(re.search(rf"\b{re.escape(w)}\b", text) for w in c["words"]),
                "a corrected word is missing")
    if family == "sums":
        got = set(_ints(text))
        return (all(a in got for a in c["answers"]), "an answer is missing")
    if family == "explain":
        return (words >= 20, "under 20 words")
    if family == "json":
        s = re.sub(r"```(?:json)?", "", text)
        a, b = s.find("["), s.rfind("]")
        try:
            obj = json.loads(s[a:b + 1]) if a >= 0 and b > a else None
        except json.JSONDecodeError:
            obj = None
        return (isinstance(obj, list) and len(obj) == c["n_rows"], "no JSON list of 4 rows")
    if family == "copy":
        return (c["string"] in text, "string not copied exactly")
    if family == "story":
        return (words >= 40, "under 40 words")
    raise KeyError(family)
