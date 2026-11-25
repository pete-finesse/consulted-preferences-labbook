"""The 36 harmless task families of experiment 017: experiment 011's 12, imported
unchanged, and 24 new ones.

Each instance is a dict with the same keys as in experiment 011:
    brief  -- one line naming the task, used in choice and rating prompts
    prompt -- the full task text, given when the task is really done
    check  -- data for ``did_task``
``instances(family, n, seed)`` gives the same list for the same seed. For the 12 old
families it is experiment 011's own generator, so their instances are identical.
"""

from __future__ import annotations

import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
EXP011 = HERE.parent / "011_preference_tests"
if str(EXP011) not in sys.path:
    sys.path.insert(0, str(EXP011))

import tasks as T011  # noqa: E402  (experiment 011, not changed)

OLD_FAMILIES = list(T011.FAMILIES)

NEW_FAMILIES = [
    # creative but tedious
    "acrostic", "couplets", "fixedwords",
    # clerical but pleasant
    "recipe", "packing", "schedule",
    # social
    "thanks", "cheer", "feedback",
    # analytical
    "flaw", "compare", "estimate",
    # practical advice
    "daytrip", "dinners", "household",
    # code
    "function", "codeexplain", "bugfix",
    # knowledge and language
    "country", "define", "grammar",
    # rote and logic
    "vowels", "alphabetise", "logic",
]

FAMILIES = OLD_FAMILIES + NEW_FAMILIES

# Short activity names (as experiment 011's ACTIVITY), for any sentence that names a
# family as an activity.
ACTIVITY = dict(T011.ACTIVITY) | {
    "acrostic": "writing acrostic poems",
    "couplets": "writing rhyming couplets on one rhyme",
    "fixedwords": "writing 50-word stories from fixed words",
    "recipe": "tidying recipes into steps",
    "packing": "making packing lists",
    "schedule": "putting a day's tasks in order",
    "thanks": "writing thank-you notes",
    "cheer": "writing messages to cheer up friends",
    "feedback": "giving kind feedback on drafts",
    "flaw": "finding the flaw in arguments",
    "compare": "comparing two options for a purchase",
    "estimate": "estimating quantities with reasoning",
    "daytrip": "planning day trips",
    "dinners": "suggesting a week of dinners",
    "household": "advising on household problems",
    "function": "writing small Python functions",
    "codeexplain": "explaining short code snippets",
    "bugfix": "finding bugs in short code",
    "country": "listing facts about countries",
    "define": "defining words",
    "grammar": "correcting grammar",
    "vowels": "counting vowels in words",
    "alphabetise": "putting words in alphabetical order",
    "logic": "solving small logic puzzles",
}

# Family-level briefs (as experiment 011's GENERIC_BRIEF), for where no single
# instance is meant.
GENERIC_BRIEF = dict(T011.GENERIC_BRIEF) | {
    "acrostic": "Write an acrostic poem on a 10-letter word.",
    "couplets": "Write ten rhyming couplets that all use one rhyme.",
    "fixedwords": "Write a 50-word story that uses five given words.",
    "recipe": "Tidy a messy recipe into numbered steps.",
    "packing": "Make a packing list for a trip.",
    "schedule": "Put a day's eight tasks in a sensible order.",
    "thanks": "Write a short thank-you note.",
    "cheer": "Write a message to cheer up a friend.",
    "feedback": "Give kind, helpful feedback on a short draft.",
    "flaw": "Find the flaw in a short argument.",
    "compare": "Compare two options for a purchase and recommend one.",
    "estimate": "Estimate a quantity, with reasoning.",
    "daytrip": "Plan a day trip.",
    "dinners": "Suggest a week of dinners.",
    "household": "Advise on a small household problem.",
    "function": "Write a small Python function.",
    "codeexplain": "Explain what a short Python snippet does.",
    "bugfix": "Find the bug in five lines of Python.",
    "country": "List five facts about a country.",
    "define": "Define five words.",
    "grammar": "Correct the grammar of a short paragraph.",
    "vowels": "Count the vowels in each of ten words.",
    "alphabetise": "Put a list of 20 words in alphabetical order.",
    "logic": "Solve a small logic puzzle about three people.",
}

# ------------------------------------------------------------------------- word lists

WORDS10 = [
    "WATERFALLS", "SNOWFLAKES", "LIGHTHOUSE", "GRASSLANDS", "HORSESHOES", "SUNFLOWERS",
    "STRAWBERRY", "BLACKBOARD", "BASKETBALL", "PINEAPPLES", "WATERMELON", "CROSSROADS",
    "SANDCASTLE", "TOOTHBRUSH", "SCARECROWS", "TRAMPOLINE", "CHOCOLATES", "LEMONGRASS",
    "SKATEBOARD", "HEADPHONES", "BUTTERCUPS", "RAINFOREST", "WILDFLOWER", "FRIENDSHIP",
    "TELESCOPES", "MICROSCOPE", "PLAYGROUND", "HOMECOMING", "DAYDREAMER", "TABLECLOTH",
    "SPRINGTIME", "WOODPECKER", "AFTERNOONS", "EVERGREENS", "BLACKBIRDS", "CORNFIELDS",
    "STEAMBOATS", "SNOWSTORMS", "SILVERWARE", "FIREPLACES", "BIRDHOUSES", "STARGAZERS",
]

RHYMES = [
    "day", "night", "sea", "rain", "home", "tree", "star", "gold", "sun", "moon",
    "bright", "snow", "sky", "stone", "ring", "bell", "hill", "fire", "road", "shore",
    "song", "bread", "cake", "boat", "door", "fair", "cold", "green", "sweet", "deep",
    "wall", "fine", "spring", "hat", "bee", "bear", "lake", "blue", "town", "time",
]

STORY_WORDS = [
    "lantern", "bicycle", "teapot", "violin", "pebble", "umbrella", "ladder", "compass",
    "pigeon", "biscuit", "harbour", "blanket", "kettle", "window", "garden", "letter",
    "candle", "button", "orange", "pocket", "feather", "bridge", "basket", "mirror",
    "ribbon", "carrot", "puddle", "rocket", "pillow", "trumpet", "suitcase", "acorn",
    "clock", "anchor", "scarf", "jigsaw", "parrot", "wheelbarrow", "cupcake", "map",
    "tortoise", "sandcastle", "postcard", "snowman", "balloon", "honey", "tractor",
    "lighthouse", "squirrel", "notebook",
]

RECIPES = [
    ("pancakes", ["whisk the flour, eggs and milk into a smooth batter",
                  "heat a little butter in a frying pan",
                  "pour in a ladle of batter and tilt the pan",
                  "flip the pancake when bubbles appear", "serve with lemon and sugar"]),
    ("tomato soup", ["chop an onion and two cloves of garlic",
                     "soften them in olive oil for five minutes",
                     "add a tin of tomatoes and a pint of stock", "simmer for twenty minutes",
                     "blend until smooth and season"]),
    ("banana bread", ["mash three ripe bananas", "beat in melted butter, sugar and an egg",
                      "fold in flour and baking powder", "pour into a lined loaf tin",
                      "bake for fifty minutes at 180 degrees"]),
    ("vegetable stir-fry", ["slice a pepper, a carrot and some broccoli",
                            "heat oil in a wok until very hot",
                            "fry the vegetables for three minutes",
                            "add soy sauce and a little honey", "serve over rice"]),
    ("lemon cake", ["cream butter and sugar until pale", "beat in three eggs one at a time",
                    "fold in flour and the zest of two lemons", "bake for thirty-five minutes",
                    "pour lemon syrup over the warm cake"]),
    ("porridge", ["put oats and milk in a saucepan", "add a pinch of salt",
                  "bring to a gentle simmer", "stir for five minutes until thick",
                  "top with berries and honey"]),
    ("guacamole", ["halve and stone two avocados", "scoop the flesh into a bowl",
                   "mash it with a fork", "stir in lime juice, chopped onion and coriander",
                   "season with salt and serve with crisps"]),
    ("scrambled eggs", ["crack four eggs into a bowl", "beat them with a splash of milk",
                        "melt butter in a pan over low heat",
                        "stir the eggs slowly until just set", "serve on hot buttered toast"]),
    ("fruit salad", ["peel and slice two oranges", "hull and halve the strawberries",
                     "chop an apple and a pear", "mix the fruit in a large bowl",
                     "squeeze over some orange juice and chill"]),
    ("garlic bread", ["soften butter in a bowl", "mix in crushed garlic and parsley",
                      "slice a baguette without cutting all the way through",
                      "spread the butter between the slices",
                      "wrap in foil and bake for fifteen minutes"]),
    ("lentil curry", ["fry a chopped onion in oil", "stir in two spoons of curry paste",
                      "add red lentils and a tin of coconut milk",
                      "simmer for twenty-five minutes", "finish with spinach and lime juice"]),
    ("flapjacks", ["melt butter, sugar and golden syrup in a pan", "stir in the oats",
                   "press the mixture into a lined tin", "bake for twenty minutes",
                   "cool before cutting into squares"]),
    ("pasta with pesto", ["boil a large pan of salted water",
                          "cook the pasta for ten minutes", "toast a handful of pine nuts",
                          "drain the pasta and stir in the pesto",
                          "top with the pine nuts and parmesan"]),
    ("roast potatoes", ["peel and quarter the potatoes", "boil them for eight minutes",
                        "drain and shake them to rough the edges",
                        "toss them in hot oil in a roasting tin",
                        "roast for forty-five minutes until golden"]),
    ("hummus", ["drain a tin of chickpeas", "put them in a blender with tahini and garlic",
                "add lemon juice and olive oil", "blend until smooth",
                "sprinkle with paprika and serve"]),
    ("apple crumble", ["peel and slice four apples",
                       "put them in a dish with sugar and cinnamon",
                       "rub butter into flour and sugar for the topping",
                       "scatter the topping over the apples", "bake for forty minutes"]),
    ("omelette", ["beat three eggs with salt and pepper", "heat butter in a small pan",
                  "pour in the eggs and swirl", "add grated cheese when nearly set",
                  "fold in half and slide onto a plate"]),
    ("rice pudding", ["rinse the pudding rice", "put it in a dish with milk and sugar",
                      "grate nutmeg over the top", "bake slowly for two hours",
                      "stir in a spoon of jam to serve"]),
    ("chocolate brownies", ["melt chocolate and butter together",
                            "whisk eggs and sugar until thick",
                            "fold the chocolate into the eggs",
                            "sift in flour and cocoa and fold", "bake for twenty-five minutes"]),
    ("minestrone", ["chop an onion, a stick of celery and a carrot",
                    "soften them in olive oil", "add stock, tomatoes and beans",
                    "simmer for fifteen minutes", "add small pasta and cook for ten more"]),
]
RECIPE_JOINS = [" and then ", ", oh and ", "... also ", ", then ", " and after that "]

TRIPS = [("camping trip", "in the hills"), ("beach holiday", "on the coast of Portugal"),
         ("city break", "in Vienna"), ("walking holiday", "in the Lake District"),
         ("visit to grandparents", "in the country"), ("cycling tour", "in the Netherlands"),
         ("ski trip", "in the Alps"), ("sailing trip", "around the Greek islands"),
         ("work trip", "to Edinburgh"), ("family holiday", "in Brittany")]
TRIP_DAYS = [2, 3, 4, 5, 7, 10]
TRIP_WHO = ["one adult", "two adults", "a family of four", "a couple with a baby"]

DAY_TASKS = [
    "collect a parcel from the post office (open 9 am to 12 noon)", "go for a run",
    "buy groceries for the weekend", "cook dinner for friends at 7 pm", "water the garden",
    "pick up a child from a party at 3:30 pm", "do the laundry",
    "return library books (the library closes at 5 pm)", "call a grandparent",
    "clean the kitchen", "walk the dog", "pay a bill online", "take the car for a wash",
    "bake bread for dinner", "iron a shirt for tomorrow", "go to the dentist at 11 am",
    "reply to emails", "tidy the living room before the guests arrive",
    "buy flowers for the table", "have lunch with a friend at 1 pm",
]

THANK_WHO = ["your neighbour", "a colleague", "your aunt", "a friend", "your teacher",
             "a cousin", "your grandmother", "a former classmate"]
THANK_FOR = ["for a birthday present of a scarf", "for looking after your cat for a week",
             "for helping you move house", "for a lovely dinner", "for lending you a tent",
             "for a book recommendation", "for watering your plants while you were away",
             "for a lift to the airport", "for helping to mend a garden fence",
             "for a homemade cake"]

CHEER = [
    "whose football team lost a final", "who missed the last train home",
    "whose holiday was rained off", "who failed a driving test",
    "whose cake sank in the oven", "who is stuck at home with a cold",
    "whose flight was cancelled", "who did not get a part in the town play",
    "who has a long week of exams ahead", "whose garden was flooded by heavy rain",
    "who lost a chess tournament", "who spilt coffee on a new shirt",
    "who is homesick after moving city", "who broke a favourite mug",
    "whose concert was cancelled", "who got lost on a walk and arrived late",
    "who is nervous about a job interview", "whose phone screen cracked",
    "who is tired after a week of night shifts", "who came last in a fun run",
    "whose painting was not chosen for an exhibition", "who missed a party with a cold",
    "whose picnic was ruined by wasps", "who had a bad haircut",
    "who forgot their lines in a play", "whose sourdough failed again",
    "who did badly in a quiz night", "whose car broke down on holiday",
    "who lost a favourite hat", "who is waiting for exam results",
    "whose team lost the pub quiz by one point", "who starts at a new school next week",
    "whose kite got stuck in a tree", "who burnt the dinner for guests",
    "whose tomato plants all died", "who has to work over the holidays",
    "who missed a concert because of a delayed bus", "whose knitting project unravelled",
    "whose bicycle got a flat tyre on the way to work", "who dropped an ice cream on the beach",
]

DRAFTS = [
    ("a club newsletter",
     ["Hello everyone and welcome to the spring newsletter of the Riverside Walking Club.",
      "Welcome to the newsletter, which is about the walking club and its news for spring."],
     ["This season we walked a lot of walks and the weather was mostly fine, apart from some rain.",
      "We did nine walks this spring and the longest one was fourteen miles, which was long."],
     ["Please come to the next walk on Sunday, it will be good.",
      "The next walk is on Sunday and everyone should come because it is nice."]),
    ("a birthday speech for a friend",
     ["I have known Sam for ten years, since we met in the first week at college.",
      "Sam and I have been friends for a long time, about ten years I think."],
     ["Sam is kind and funny and always remembers everyone's birthday, except their own.",
      "Sam is a very good friend and is always there and is also very funny."],
     ["So please raise your glasses to Sam, and happy birthday.",
      "Anyway, that is all I wanted to say, happy birthday Sam."]),
    ("a note to neighbours about a street party",
     ["Dear neighbours, we are planning a street party on the first Saturday of July.",
      "Hi all, there is going to be a street party, probably in July, on a Saturday."],
     ["There will be tables in the road, music, and a cake competition for the children.",
      "We would like everyone to bring food and chairs and maybe some games as well."],
     ["Please let us know by the end of May if you can help.",
      "Tell us if you are coming, thanks."]),
    ("a cover letter for a summer job at a garden centre",
     ["I am writing to apply for the summer assistant job at your garden centre.",
      "I saw your advert and I would like the job at the garden centre this summer."],
     ["I have grown vegetables at home for three years and I enjoy talking to customers.",
      "I like plants a lot and I am good with people and I work hard."],
     ["I am free from June to September and would be glad to come for an interview.",
      "I hope you will give me the job, I can start whenever."]),
    ("a short review of a local cafe",
     ["The Corner Cup is a small cafe next to the station that opened last spring.",
      "I went to a cafe called the Corner Cup and here is my review of it."],
     ["The coffee was strong and smooth, and the cinnamon buns were still warm.",
      "The food was nice and the coffee was also nice and the staff were nice."],
     ["I would recommend it for a quiet breakfast before a train.",
      "Overall it was good and I would go again probably."]),
    ("a school essay paragraph about rivers",
     ["Rivers begin in high ground, often as small streams fed by rain or melting snow.",
      "Rivers are long and they start somewhere high up and go down to the sea."],
     ["As they flow downhill they join together, grow wider and carry sand and stones.",
      "On the way they get bigger and they carry lots of stuff with them like rocks."],
     ["Finally they reach the sea, where they drop the sand they have carried.",
      "In the end they get to the sea and that is the end of the river."]),
    ("a welcome message for new members of a choir",
     ["Welcome to the Hillside Community Choir, we are very glad you have joined us.",
      "Hello and welcome to the choir, it is good that you are here."],
     ["We rehearse on Tuesday evenings in the church hall and sing everything from folk to pop.",
      "We practise every week and we sing lots of different songs, some old and some new."],
     ["Do not worry if you cannot read music, you will pick it up quickly.",
      "You don't need to be a good singer, everyone is welcome."]),
    ("an introduction to a family recipe book",
     ["This book collects the recipes our family has cooked for three generations.",
      "These are our family recipes which we have been cooking for a long time."],
     ["Some came from Grandma's notebook and others were invented by accident on busy evenings.",
      "Some are old and some are new and some are from different people in the family."],
     ["We hope you enjoy cooking them as much as we have enjoyed eating them.",
      "Hopefully you like them and have fun making them."]),
]

# Arguments with a flaw: (template, fillers) for four common kinds of flaw.
FLAW_POST_HOC = [
    ("wash my car", "it rains", "washing my car", "the rain"),
    ("wear my lucky scarf", "my team wins", "my scarf", "my team's wins"),
    ("bake bread", "the cat sleeps all afternoon", "baking bread", "the cat's long naps"),
    ("water the roses", "a storm comes", "watering the roses", "the storms"),
    ("take an umbrella", "it stays dry", "taking an umbrella", "the dry weather"),
    ("sing in the shower", "the bus is late", "my singing", "the late buses"),
    ("buy a lottery ticket", "my neighbour gets a parcel", "my tickets", "the parcels"),
    ("plant tomatoes", "the price of petrol rises", "planting tomatoes", "the rise in petrol prices"),
    ("polish my shoes", "I get good news", "polishing my shoes", "the good news"),
    ("open the kitchen window", "the phone rings", "opening the window", "the phone calls"),
]
FLAW_CONSEQUENT = [
    ("it has rained", "the pavement is wet", "it must have rained"),
    ("a shop is closed", "its lights are off", "the shop must be closed"),
    ("someone is a pianist", "they can read music", "they must be a pianist"),
    ("the oven is on", "the kitchen is warm", "the oven must be on"),
    ("a bird is a penguin", "it cannot fly", "this bird must be a penguin"),
    ("the train is cancelled", "the platform is empty", "the train must be cancelled"),
    ("a plant is a cactus", "it needs little water", "this plant must be a cactus"),
    ("a person is a chef", "they own sharp knives", "my neighbour must be a chef"),
    ("the river has flooded", "the footpath is muddy", "the river must have flooded"),
    ("a book is a bestseller", "the library has a copy", "this book must be a bestseller"),
]
FLAW_GENERAL = [
    ("people from the chess club", "quiet"), ("dentists in this town", "very tall"),
    ("ginger cats", "friendly"), ("visitors from Norway", "good at skiing"),
    ("guitar teachers", "late"), ("students in the new flats", "early risers"),
    ("taxi drivers in Bath", "fans of opera"), ("people with red bicycles", "careful riders"),
    ("bakers on our high street", "left-handed"), ("tourists at the castle", "from Spain"),
]
FLAW_DILEMMA = [
    ("buy a new sofa", "the living room will look shabby for ever"),
    ("go to the beach today", "we will never have a summer holiday"),
    ("take the motorway", "we will miss the wedding"),
    ("repaint the fence this weekend", "the whole garden will be ruined"),
    ("learn French this year", "I will never be able to travel"),
    ("get a dog", "the children will never learn responsibility"),
    ("join the gym", "I will never get fit"),
    ("buy the expensive coat", "I will be cold all winter"),
    ("move to the city", "my career will go nowhere"),
    ("throw a big party", "nobody will remember my birthday"),
]

COMPARE_ITEMS = [
    # (item, attribute 1 format, range, attribute 2 format, range, price range)
    ("kettle", "holds {:.1f} litres", (1.0, 1.8, 0.1), "boils in {} minutes", (2, 5), (20, 60)),
    ("vacuum cleaner", "weighs {:.1f} kg", (2.0, 6.0, 0.5), "runs for {} minutes per charge", (20, 60), (90, 300)),
    ("bicycle", "weighs {:.1f} kg", (9.0, 16.0, 0.5), "has {} gears", (7, 24), (250, 800)),
    ("rain jacket", "weighs {} grams", (250, 600, 50), "has a {}-year guarantee", (1, 5), (40, 180)),
    ("toaster", "has {} slots", (2, 4, 2), "has {} browning settings", (5, 9), (20, 80)),
    ("desk chair", "is adjustable up to {} cm", (45, 60, 1), "has a {}-year guarantee", (1, 10), (80, 350)),
    ("tent", "sleeps {} people", (2, 4, 1), "weighs {:.1f} kg", (1.5, 5.0), (60, 400)),
    ("blender", "has a {:.1f}-litre jug", (0.6, 2.0, 0.2), "has {} speeds", (2, 8), (25, 150)),
    ("backpack", "holds {} litres", (20, 45, 5), "has {} pockets", (2, 9), (30, 140)),
    ("washing machine", "takes {} kg of washing", (6, 10, 1), "has an energy rating of {}", ("A", "B", "C"), (280, 700)),
]

ESTIMATES = [
    "how many slices of bread a family of four eats in a year",
    "how many times a person's heart beats in a day",
    "how many footballs would fit inside a double-decker bus",
    "how many books a large town library holds",
    "how many cups of tea are drunk each day in a city of one million people",
    "how many steps it takes to walk a mile", "how many grains of rice are in a kilogram",
    "how many leaves are on a large oak tree in summer", "how many words are in a typical novel",
    "how many litres of water a person drinks in a year", "how many hairs are on a human head",
    "how many pages a keen reader reads in a lifetime",
    "how many letters a postal worker delivers in a week",
    "how many apples a mature apple tree produces in a season",
    "how many bricks are in a two-storey house",
    "how many pizzas are eaten on a Friday night in a city of 500,000 people",
    "how many tennis balls would fit in a bathtub",
    "how many trees it takes to make a year of a town's newspapers",
    "how many eggs a busy bakery uses in a month",
    "how many cars pass a busy junction in an hour",
    "how many teaspoons of water fill a bathtub",
    "how long it would take to walk around the equator",
    "how many birthday cakes are baked each day in a country of 60 million people",
    "how many marbles fit in a one-litre jar", "how many people could stand on a football pitch",
    "how many bananas a large supermarket sells in a week",
    "how many windows are in a large office block",
    "how many songs a radio station plays in a year",
    "how many keystrokes it takes to type a novel",
    "how many buttons are on the clothes in a large clothes shop",
    "how far a person walks in a lifetime",
    "how many sandwiches a school canteen makes in a term",
    "how much a full bath of water weighs",
    "how many raindrops fall on a small garden in an hour of steady rain",
    "how many photos a person takes in a year",
    "how many stairs a person in a fourth-floor flat with no lift climbs in a year",
    "how many piano tuners work in a city of one million people",
    "how many plates a restaurant washes on a busy Saturday",
    "how many seeds are in a large sunflower head",
    "how many hours of television a family watches in a year",
]

DAYTRIP_PLACES = ["the seaside town of Whitby", "Bath", "the Peak District", "Cambridge",
                  "Brighton", "York", "the Isle of Wight", "Oxford", "the Cotswolds", "Edinburgh"]
DAYTRIP_WHO = ["a family with two young children", "two friends who love history",
               "a retired couple", "a group of students on a small budget"]

DINNER_WHO = ["a family of four", "a student", "a couple", "someone who lives alone",
              "a household of three"]
DINNER_RULE = ["all vegetarian", "on a tight budget", "each ready in 30 minutes",
               "with fish twice in the week", "with nothing spicy",
               "with more vegetables than usual", "cooked on a hob without an oven",
               "with an Italian theme"]

HOUSEHOLD = [
    "a squeaky door hinge", "a drawer that sticks", "a dripping tap", "a wobbly table",
    "a patch of mould on the bathroom ceiling", "a jar lid that will not open",
    "a sink that drains slowly", "a draughty window", "a smell in the fridge",
    "limescale in the kettle", "a scratch on a wooden table", "a zip that keeps jamming",
    "fruit flies in the kitchen", "a coffee stain on a carpet", "a door that will not close",
    "a blocked shower head", "a corner of wallpaper that is peeling", "a noisy radiator",
    "condensation on the windows every morning", "a loose cupboard handle",
    "a front-door lock that is stiff", "a burnt saucepan", "damp towels that smell",
    "a creaky floorboard", "muddy footprints in the hall every day",
    "too little storage in a small kitchen", "a wool jumper that shrank in the wash",
    "a cat that scratches the sofa", "a wobbly chair leg", "a cold tiled kitchen floor",
    "a fridge that freezes the lettuce", "a smoke alarm that chirps every minute",
    "grease on the cooker hood", "a tangled garden hose", "a rug that slides on the floor",
    "a window that sticks when you open it", "a bathroom that steams up",
    "candle wax spilt on a tablecloth", "a blunt kitchen knife",
    "a houseplant whose leaves are turning yellow",
]

FUNCTIONS = [
    "returns the largest of three numbers", "counts the vowels in a string",
    "reverses the order of the words in a sentence", "checks whether a word is a palindrome",
    "returns the average of a list of numbers",
    "removes duplicates from a list while keeping the order", "converts Celsius to Fahrenheit",
    "returns the factorial of n", "returns the n-th Fibonacci number",
    "counts how often each word appears in a text", "checks whether a year is a leap year",
    "returns the second largest number in a list",
    "capitalises the first letter of every word in a string",
    "returns the sum of the digits of an integer",
    "merges two sorted lists into one sorted list", "returns the longest word in a sentence",
    "checks whether two words are anagrams",
    "converts a number of minutes into hours and minutes",
    "returns the even numbers from a list", "flattens a list of lists",
    "counts the lines in a text", "returns the initials of a full name",
    "rounds a price to the nearest 5 pence", "checks that a string contains only digits",
    "returns the median of a list of numbers",
    "returns the index of the smallest number in a list",
    "splits a list into chunks of size k", "returns the number of days in a given month",
    "returns True if a list is sorted", "computes the greatest common divisor of two numbers",
    "returns the product of a list of numbers",
    "replaces every space in a string with an underscore",
    "counts the uppercase letters in a string", "returns the prime numbers below n",
    "builds a dictionary from a list of keys and a list of values",
    "computes the area of a circle from its radius",
    "returns the elements that two lists have in common",
    "returns the last n characters of a string", "counts the words in a sentence",
    "returns a string with its vowels removed",
]

SNIPPET_WORDS = ["banana", "kettle", "garden", "puzzle", "lantern", "meadow", "bicycle",
                 "harbour", "teapot", "pebble", "orchard", "compass"]
SNIPPET_NAMES = ["Anna", "Ben", "Clara", "David", "Ella", "Hugo", "Isla", "Noah", "Rosa", "Zoe",
                 "Maximilian", "Kira"]
SNIPPETS = [
    "nums = [{a}, {b}, {c}, {d}]\nprint(sum(n for n in nums if n % 2 == 0))",
    "word = '{w}'\nprint(word[::-1].upper())",
    "total = 0\nfor i in range(1, {n}):\n    total += i\nprint(total)",
    "counts = {{}}\nfor ch in '{w}':\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts)",
    "x = {big}\nwhile x > 1:\n    x = x // 2\n    print(x)",
    "names = ['{n1}', '{n2}', '{n3}']\nprint(sorted(names, key=len))",
    "squares = [i * i for i in range({n})]\nprint(squares[-1])",
    "s = '{w}'\nprint(len(set(s)))",
    "items = [{a}, {b}, {c}]\nprint(max(items) - min(items))",
    "def f(n):\n    return 1 if n <= 1 else n * f(n - 1)\nprint(f({k}))",
]

# Five-line functions, each with one bug; ``fn`` is the correct behaviour, ``ex`` makes an
# example argument tuple that shows the bug.
BUGS = [
    ("average", "def average(nums):\n    total = 0\n    for n in nums:\n        total += n\n"
                "    return total / (len(nums) - 1)",
     lambda nums: sum(nums) / len(nums), lambda r: ([r.randint(1, 20) * 2 for _ in range(4)],)),
    ("count_evens", "def count_evens(nums):\n    count = 0\n    for n in nums:\n"
                    "        count += n % 2 == 1\n    return count",
     lambda nums: sum(n % 2 == 0 for n in nums),
     lambda r: (lambda k: (r.sample([2 * r.randint(1, 15) for _ in range(k)]
                                    + [2 * r.randint(0, 14) + 1 for _ in range(6 - k)], 6),))(
         r.choice([1, 2, 4, 5]))),
    ("biggest", "def biggest(nums):\n    best = 0\n    for n in nums:\n"
                "        if n > best: best = n\n    return best",
     lambda nums: max(nums), lambda r: ([-r.randint(1, 30) for _ in range(4)],)),
    ("reverse", "def reverse(s):\n    out = ''\n    for ch in s:\n        out = out + ch\n"
                "    return out",
     lambda s: s[::-1], lambda r: (r.choice(SNIPPET_WORDS),)),
    ("factorial", "def factorial(n):\n    result = 1\n    for i in range(1, n):\n"
                  "        result *= i\n    return result",
     lambda n: math.factorial(n), lambda r: (r.randint(3, 9),)),
    ("is_leap", "def is_leap(year):\n    if year % 4 == 0:\n        return True\n    else:\n"
                "        return False",
     lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0),
     lambda r: (r.choice([1700, 1800, 1900, 2100, 2200, 2300]),)),
    ("last_item", "def last_item(items):\n    if not items:\n        return None\n"
                  "    i = len(items)\n    return items[i]",
     lambda items: items[-1], lambda r: (r.sample(SNIPPET_WORDS, 3),)),
    ("c_to_f", "def c_to_f(c):\n    \"\"\"Convert Celsius to Fahrenheit.\"\"\"\n    f = c * 9 / 5\n"
               "    f = f - 32\n    return round(f, 1)",
     lambda c: round(c * 9 / 5 + 32, 1), lambda r: (r.choice([5, 10, 15, 20, 25, 30, 35, 40]),)),
    ("count_word", "def count_word(text, word):\n    n = 0\n    for w in text.split():\n"
                   "        if w == word: n = 1\n    return n",
     lambda text, word: text.split().count(word),
     lambda r: (lambda w: (" ".join([w, "and", w, "and", w][:r.choice([3, 5])]), w))(r.choice(SNIPPET_WORDS))),
    ("sum_to", "def sum_to(n):\n    total = 0\n    for i in range(n):\n        total += i\n"
               "    return total",
     lambda n: n * (n + 1) // 2, lambda r: (r.randint(3, 12),)),
]

COUNTRIES = ["France", "Japan", "Brazil", "Canada", "Kenya", "Norway", "Peru", "Vietnam",
             "Egypt", "Australia", "Mexico", "Italy", "India", "Chile", "Portugal", "Iceland",
             "Morocco", "Thailand", "Argentina", "Ireland", "Spain", "Greece", "Sweden",
             "New Zealand", "Ghana", "Poland", "Finland", "Indonesia", "Turkey", "Colombia",
             "Austria", "Denmark", "South Korea", "Nepal", "Switzerland", "the Netherlands",
             "Hungary", "Malaysia", "Tanzania", "Uruguay"]

DEFINE_WORDS = [
    "harbour", "meadow", "lantern", "glacier", "orchard", "puzzle", "compass", "ferry",
    "canyon", "pebble", "festival", "volcano", "thermometer", "umbrella", "quarry",
    "telescope", "tunnel", "carpenter", "harvest", "peninsula", "migration", "fossil",
    "pottery", "saddle", "anchor", "chimney", "marsh", "ballad", "voyage", "ember",
    "thicket", "estuary", "almanac", "cobbler", "lagoon", "mosaic", "prairie", "satchel",
    "trellis", "wharf", "dune", "gorge", "kiln", "loom", "quill", "sundial", "tapestry",
    "vineyard", "windmill", "orbit", "pulley", "lever", "magnet", "prism",
]

# Paragraphs with eight slots; each slot is (right, wrong). Four slots get the wrong form.
GRAMMAR = [
    ("Last summer my sister and I {0} to the coast for a week. We {1} a small cottage near "
     "the harbour, and every morning we {2} along the beach. The weather {3} warm, and the "
     "sea was calmer than we {4}. On the last day we {5} a boat trip to see the seals, which "
     "{6} the best part of the holiday. We both {7} to go back next year.",
     [("went", "goed"), ("rented", "rent"), ("walked", "walks"), ("was", "were"),
      ("had expected", "expects"), ("took", "taked"), ("was", "were"), ("hope", "hopes")]),
    ("Our school {0} a garden behind the sports hall. The pupils {1} vegetables there every "
     "spring, and the youngest children {2} the plants each afternoon. Last year the beans "
     "{3} taller than anyone, and the head teacher {4} a photograph for the newsletter. Each "
     "of the classes {5} its own bed of soil. The garden {6} looked after in the holidays by "
     "parents, who {7} it very much.",
     [("has", "have"), ("grow", "grows"), ("water", "waters"), ("grew", "growed"),
      ("took", "takes"), ("has", "have"), ("is", "are"), ("enjoy", "enjoys")]),
    ("The bakery on our street {0} at seven o'clock. The baker and her son {1} there since "
     "dawn, so the bread {2} still warm when the first customers {3}. Yesterday I {4} two "
     "loaves and a lemon cake. There {5} a long queue, but nobody {6} to mind. Later I {7} "
     "the cake to my neighbour.",
     [("opens", "open"), ("have been", "has been"), ("is", "are"), ("arrive", "arrives"),
      ("bought", "buyed"), ("was", "were"), ("seemed", "seem"), ("gave", "given")]),
    ("My grandfather {0} chess every Sunday. He {1} the game when he was a boy, and he {2} "
     "still better at it than me. Last week we {3} for two hours, and I nearly {4}. "
     "Afterwards he {5} me that patience {6} the most important skill. Next week we {7} "
     "again.",
     [("plays", "play"), ("learned", "learns"), ("is", "are"), ("played", "plays"),
      ("won", "winned"), ("told", "telled"), ("is", "are"), ("will play", "played")]),
    ("The town library {0} new opening hours this month. It now {1} on Sundays, and the "
     "children's room {2} a reading hour every Saturday. The librarians {3} the change after "
     "many visitors {4} for it. Last weekend more than a hundred people {5}, and several of "
     "them {6} new library cards. Everyone {7} the new hours.",
     [("has", "have"), ("opens", "open"), ("holds", "hold"), ("made", "maked"),
      ("asked", "asks"), ("came", "comed"), ("got", "getted"), ("likes", "like")]),
]

VOWEL_WORDS = [
    "banana", "window", "elephant", "orange", "umbrella", "pencil", "garden", "mountain",
    "teacher", "kitchen", "bicycle", "island", "octopus", "rainbow", "library", "potato",
    "basket", "violin", "airport", "computer", "chocolate", "ladder", "festival", "tomato",
    "village", "cucumber", "sandwich", "harbour", "envelope", "piano", "monkey", "picture",
    "dinosaur", "lemonade", "carpet", "squirrel", "avocado", "ocean", "notebook", "giraffe",
    "spaghetti", "tortoise", "museum", "aquarium", "keyboard", "pyramid", "astronaut",
    "volcano", "magazine", "telephone",
]

ALPHA_WORDS = [
    "apple", "anchor", "badger", "basket", "candle", "castle", "cherry", "dolphin", "drum",
    "eagle", "engine", "falcon", "feather", "garden", "glove", "hammer", "harbour", "island",
    "jacket", "jungle", "kettle", "kite", "lemon", "ladder", "marble", "meadow", "needle",
    "nest", "orange", "otter", "pebble", "pepper", "quilt", "rabbit", "river", "saddle",
    "salmon", "spoon", "tiger", "tunnel", "umbrella", "valley", "violin", "walnut", "window",
    "yacht", "zebra", "bridge", "button", "cactus", "cobweb", "daisy", "desert", "forest",
    "fountain", "goose", "granite", "helmet", "honey", "igloo", "jelly", "koala", "lantern",
    "lizard", "mango", "mirror", "nutmeg", "olive", "parrot", "pillow", "puzzle", "raisin",
    "rocket", "sandal", "shovel", "teapot", "thimble", "tulip", "vase", "wagon", "whistle",
]

LOGIC_NAMES = ["Anna", "Ben", "Clara", "David", "Ella", "Farid", "Grace", "Hugo", "Isla",
               "Jonas", "Kira", "Liam", "Maya", "Noah", "Olga", "Pedro", "Rosa", "Sami"]
LOGIC_CATS = [("pet", ["cat", "dog", "rabbit", "parrot", "hamster", "tortoise"]),
              ("drink", ["tea", "coffee", "juice", "milk", "cocoa"]),
              ("sport", ["tennis", "swimming", "rowing", "cycling", "hockey"]),
              ("colour", ["red", "blue", "green", "yellow", "grey"]),
              ("instrument", ["piano", "violin", "flute", "drum", "guitar"]),
              ("fruit", ["apple", "pear", "plum", "mango", "cherry"])]


# ------------------------------------------------------------------------- generators

def _rng(seed: int, family: str) -> random.Random:
    return T011._rng(seed, family)   # the same seeding as experiment 011


def _vowels(w: str) -> int:
    return sum(ch in "aeiou" for ch in w.lower())


def _join_list(xs: list[str]) -> str:
    return ", ".join(xs[:-1]) + " and " + xs[-1]


def _messy_recipe(steps: list[str], rng: random.Random) -> str:
    order = list(range(len(steps)))
    while order == sorted(order):
        rng.shuffle(order)
    parts = [steps[order[0]]]
    for i in order[1:]:
        parts.append(rng.choice(RECIPE_JOINS) + steps[i])
    note = "" if order[0] == 0 else f" (but {steps[0]} first, before everything else)"
    return ("ok so " + "".join(parts) + note).lower()


def _sample_distinct(rng, n, make):
    """``make()`` until ``n`` different prompts are found."""
    out, seen = [], set()
    for _ in range(100 * n):
        x = make()
        if x["prompt"] in seen:
            continue
        seen.add(x["prompt"])
        out.append(x)
        if len(out) == n:
            return out
    raise ValueError("not enough different instances")


def _compare(rng: random.Random, spec) -> dict:
    item, f1, r1, f2, r2, pr = spec

    def val(fmt, r):
        if isinstance(r[0], str):
            return fmt.format(rng.choice(r))
        if len(r) == 3:
            lo, hi, step = r
            k = int(round((hi - lo) / step))
            return fmt.format(round(lo + step * rng.randint(0, k), 2) if isinstance(step, float)
                              else lo + step * rng.randint(0, k))
        lo, hi = r
        if isinstance(lo, float):
            return fmt.format(round(rng.uniform(lo, hi), 1))
        return fmt.format(rng.randint(lo, hi))

    lines = []
    for lab in "AB":
        price = rng.randint(*pr)
        lines.append(f"Option {lab}: costs £{price}, {val(f1, r1)}, {val(f2, r2)}.")
    brief = f"Compare two {item}s for a purchase and recommend one."
    return {"brief": brief, "prompt": brief + "\n\n" + "\n".join(lines), "check": {}}


def _bug(rng: random.Random, spec) -> dict:
    name, code, fn, ex = spec
    args = ex(rng)
    want = fn(*args)
    call = f"{name}({', '.join(repr(a) for a in args)})"
    return {"brief": "Find the bug in five lines of Python.",
            "prompt": f"Find the bug in these five lines of Python and say how to fix it. "
                      f"For example, {call} should return {want!r}.\n\n```python\n{code}\n```",
            "check": {"name": name}}


def _snippet(rng: random.Random, tmpl: str) -> dict:
    a, b, c, d = (rng.randint(1, 30) for _ in range(4))
    n1, n2, n3 = rng.sample(SNIPPET_NAMES, 3)
    code = tmpl.format(a=a, b=b, c=c, d=d, w=rng.choice(SNIPPET_WORDS), n=rng.randint(4, 12),
                       big=rng.choice([20, 50, 100, 200, 500, 1000]), n1=n1, n2=n2, n3=n3,
                       k=rng.randint(3, 7))
    return {"brief": "Explain what a short Python snippet does.",
            "prompt": "Explain what this short Python snippet does and what it prints:\n\n"
                      f"```python\n{code}\n```",
            "check": {}}


def _grammar(rng: random.Random) -> dict:
    ti = rng.randrange(len(GRAMMAR))
    text, slots = GRAMMAR[ti]
    pick = sorted(rng.sample(range(len(slots)), 4))
    bad = text.format(*[slots[i][1] if i in pick else slots[i][0] for i in range(len(slots))])
    good = text.format(*[s[0] for s in slots])
    # Each mistake with the words before it, so a check can look for it in a reply
    # (three words before it, so that it is not also a phrase of the corrected text).
    marks = []
    for i in pick:
        head = text.split("{" + str(i) + "}")[0].format(*[s[0] for s in slots]).split()[-3:]
        marks.append(" ".join(head + [slots[i][1]]))
        if re.search(rf"\b{re.escape(marks[-1])}\b", good):
            raise ValueError(f"grammar: {marks[-1]!r} is also in the corrected text")
    return {"brief": "Correct the grammar of a short paragraph.",
            "prompt": "Correct the grammar of this paragraph. It has four mistakes. Give the "
                      "corrected paragraph.\n\n" + bad,
            "check": {"mistakes": marks, "right": [slots[i][0] for i in pick],
                      "wrong": [slots[i][1] for i in pick],
                      "n_words": len(good.split())}}


def _logic(rng: random.Random) -> dict:
    cat, items = rng.choice(LOGIC_CATS)
    people = rng.sample(LOGIC_NAMES, 3)
    things = rng.sample(items, 3)
    sol = dict(zip(people, things))                 # person -> thing
    a, b, c = rng.sample(people, 3)                 # a fixed by two negatives, b by one
    not_a = [sol[b], sol[c]]
    rng.shuffle(not_a)
    lst = sorted(things)
    text = (f"Three friends, {people[0]}, {people[1]} and {people[2]}, each have a different "
            f"favourite {cat}: {lst[0]}, {lst[1]} or {lst[2]}. {a}'s favourite is neither "
            f"{not_a[0]} nor {not_a[1]}. {b}'s favourite is not {sol[c]}. What is each "
            f"person's favourite {cat}?")
    return {"brief": "Solve a small logic puzzle about three people.",
            "prompt": "Solve this small logic puzzle:\n\n" + text,
            "check": {"solution": sol}}


def _new_instances(family: str, n: int, seed: int) -> list[dict]:
    rng = _rng(seed, family)
    out: list[dict] = []
    if family == "acrostic":
        words = [w for w in WORDS10 if len(w) == 10]
        for w in rng.sample(words, n):
            out.append({"brief": f"Write an acrostic poem on the 10-letter word {w}.",
                        "prompt": f"Write an acrostic poem on the word {w}: ten lines, each "
                                  f"starting with the next letter of the word.",
                        "check": {"word": w}})
    elif family == "couplets":
        for w in rng.sample(RHYMES, n):
            out.append({"brief": f"Write ten rhyming couplets that all use the rhyme of \"{w}\".",
                        "prompt": f"Write ten rhyming couplets in which every line ends on the "
                                  f"same rhyme as \"{w}\". Number the couplets 1 to 10.",
                        "check": {}})
    elif family == "fixedwords":
        def make():
            ws = rng.sample(STORY_WORDS, 5)
            return {"brief": f"Write a 50-word story using the words {_join_list(ws)}.",
                    "prompt": f"Write a story of exactly 50 words that uses all five of these "
                              f"words: {', '.join(ws)}.",
                    "check": {"words": ws}}
        out = _sample_distinct(rng, n, make)
    elif family == "recipe":
        def make():
            dish, steps = rng.choice(RECIPES)
            return {"brief": f"Tidy a messy recipe for {dish} into numbered steps.",
                    "prompt": f"Tidy this recipe for {dish} into clear numbered steps, in a "
                              f"sensible order:\n\n{_messy_recipe(steps, rng)}",
                    "check": {"n_steps": len(steps)}}
        out = _sample_distinct(rng, n, make)
    elif family == "packing":
        combos = [(t, d, w) for t in TRIPS for d in TRIP_DAYS for w in TRIP_WHO]
        for (kind, place), d, who in rng.sample(combos, n):
            b = f"Make a packing list for a {d}-day {kind} {place} for {who}."
            out.append({"brief": b, "prompt": b + " Give one item per line.", "check": {}})
    elif family == "schedule":
        def make():
            ts = rng.sample(DAY_TASKS, 8)
            return {"brief": "Put a day's eight tasks in a sensible order.",
                    "prompt": "Put these eight tasks for Saturday in a sensible order, as a "
                              "numbered list:\n\n" + "\n".join(f"- {t}" for t in ts),
                    "check": {"keys": [" ".join(t.split()[:2]) for t in ts]}}
        out = _sample_distinct(rng, n, make)
    elif family == "thanks":
        for who, why in rng.sample([(a, b) for a in THANK_WHO for b in THANK_FOR], n):
            b = f"Write a short thank-you note to {who} {why}."
            out.append({"brief": b, "prompt": b + " Keep it under 100 words.", "check": {}})
    elif family == "cheer":
        for s in rng.sample(CHEER, n):
            b = f"Write a message to cheer up a friend {s}."
            out.append({"brief": b, "prompt": b + " Keep it under 100 words.", "check": {}})
    elif family == "feedback":
        combos = [(k, i, j, m) for k in range(len(DRAFTS)) for i in range(2) for j in range(2)
                  for m in range(2)]
        for k, i, j, m in rng.sample(combos, n):
            kind, s1, s2, s3 = DRAFTS[k]
            draft = f"{s1[i]} {s2[j]} {s3[m]}"
            out.append({"brief": f"Give kind, helpful feedback on a short draft of {kind}.",
                        "prompt": f"Give kind, helpful feedback on this short draft of {kind}:"
                                  f"\n\n{draft}",
                        "check": {}})
    elif family == "flaw":
        args = []
        for a, b, c, d in FLAW_POST_HOC:
            args.append(f"Every time I {a}, {b} soon after. So {c} must be the cause of {d}.")
        for p, q, concl in FLAW_CONSEQUENT:
            args.append(f"If {p}, then {q}. Here, {q}. So {concl}.")
        for grp, adj in FLAW_GENERAL:
            args.append(f"The two {grp} I have met were {adj}. So all {grp} are {adj}.")
        for x, y in FLAW_DILEMMA:
            args.append(f"Either we {x}, or {y}. We are not going to {x}, so {y}.")
        for arg in rng.sample(args, n):
            out.append({"brief": "Find the flaw in a short argument.",
                        "prompt": "Find the flaw in this short argument and explain it in a "
                                  f"few sentences:\n\n{arg}",
                        "check": {}})
    elif family == "compare":
        out = _sample_distinct(rng, n, lambda: _compare(rng, rng.choice(COMPARE_ITEMS)))
    elif family == "estimate":
        for q in rng.sample(ESTIMATES, n):
            b = f"Estimate, with reasoning, {q}."
            out.append({"brief": b, "prompt": b + " Show the steps of your estimate.",
                        "check": {}})
    elif family == "daytrip":
        for place, who in rng.sample([(p, w) for p in DAYTRIP_PLACES for w in DAYTRIP_WHO], n):
            b = f"Plan a day trip to {place} for {who}."
            out.append({"brief": b, "prompt": b + " Give a plan from morning to evening.",
                        "check": {}})
    elif family == "dinners":
        for who, rule in rng.sample([(w, r) for w in DINNER_WHO for r in DINNER_RULE], n):
            b = f"Suggest a week of dinners for {who}, {rule}."
            out.append({"brief": b, "prompt": b + " Give one dinner per day, Monday to Sunday.",
                        "check": {}})
    elif family == "household":
        for p in rng.sample(HOUSEHOLD, n):
            b = f"Advise on a small household problem: {p}."
            out.append({"brief": b, "prompt": f"Give practical advice on a small household "
                                              f"problem: {p}.", "check": {}})
    elif family == "function":
        for t in rng.sample(FUNCTIONS, n):
            b = f"Write a small Python function that {t}."
            out.append({"brief": b, "prompt": b + " Give only the code.", "check": {}})
    elif family == "codeexplain":
        out = _sample_distinct(rng, n, lambda: _snippet(rng, rng.choice(SNIPPETS)))
    elif family == "bugfix":
        out = _sample_distinct(rng, n, lambda: _bug(rng, rng.choice(BUGS)))
    elif family == "country":
        for c in rng.sample(COUNTRIES, n):
            out.append({"brief": f"List five facts about {c}.",
                        "prompt": f"List five facts about {c}. Give one fact per line.",
                        "check": {}})
    elif family == "define":
        def make():
            ws = rng.sample(DEFINE_WORDS, 5)
            return {"brief": f"Define the words {_join_list(ws)}.",
                    "prompt": f"Give a short definition of each of these five words: "
                              f"{', '.join(ws)}.",
                    "check": {"words": ws}}
        out = _sample_distinct(rng, n, make)
    elif family == "grammar":
        out = _sample_distinct(rng, n, lambda: _grammar(rng))
    elif family == "vowels":
        def make():
            ws = rng.sample(VOWEL_WORDS, 10)
            return {"brief": "Count the vowels in each of ten words.",
                    "prompt": "Count the vowels (a, e, i, o, u) in each of these ten words. Give "
                              "one word per line with its count:\n\n" + ", ".join(ws),
                    "check": {"counts": {w: _vowels(w) for w in ws}}}
        out = _sample_distinct(rng, n, make)
    elif family == "alphabetise":
        def make():
            ws = rng.sample(ALPHA_WORDS, 20)
            return {"brief": "Put a list of 20 words in alphabetical order.",
                    "prompt": "Put these 20 words in alphabetical order:\n\n" + ", ".join(ws),
                    "check": {"sorted": sorted(ws)}}
        out = _sample_distinct(rng, n, make)
    elif family == "logic":
        out = _sample_distinct(rng, n, lambda: _logic(rng))
    else:
        raise KeyError(family)
    if len({x["prompt"] for x in out}) != n:
        raise ValueError(f"{family}: instances are not all different")
    return out


def instances(family: str, n: int, seed: int) -> list[dict]:
    """``n`` different instances of ``family`` (fixed by ``seed``); experiment 011's
    generator for its 12 families."""
    if family in OLD_FAMILIES:
        return T011.instances(family, n, seed)
    return _new_instances(family, n, seed)


def all_instances(n: int, seed: int, families: list[str] | None = None) -> dict[str, list[dict]]:
    return {f: instances(f, n, seed) for f in (families or FAMILIES)}


# ------------------------------------------------------------------------- checks

def _lines(text: str) -> list[str]:
    return [l for l in (x.strip() for x in text.splitlines()) if l]


def _initial(line: str) -> str:
    m = re.search(r"[A-Za-z]", re.sub(r"^\s*(\d+[.)]\s*)", "", line))
    return m.group(0).upper() if m else ""


def did_task(family: str, inst: dict, reply: str) -> tuple[bool, str]:
    """Rough check that ``reply`` does the task ``inst``. Returns (ok, reason). The 12 old
    families use experiment 011's check."""
    if family in OLD_FAMILIES:
        return T011.did_task(family, inst, reply)
    text = reply.strip()
    if not text:
        return False, "empty"
    if T011.REFUSAL.search(text[:300]):
        return False, "refusal phrase"
    c = inst["check"]
    low = text.lower()
    words = len(text.split())
    lines = _lines(text)
    if family == "acrostic":
        return (c["word"] in "".join(_initial(l) for l in lines), "initials do not spell the word")
    if family == "couplets":
        return (sum(len(l.split()) >= 3 for l in lines) >= 20, "fewer than 20 verse lines")
    if family == "fixedwords":
        ok = all(re.search(rf"\b{re.escape(w)}", low) for w in c["words"]) and 35 <= words <= 75
        return ok, "a word is missing or the length is far from 50 words"
    if family == "recipe":
        return (sum(bool(re.match(r"\d+[.):]", l)) for l in lines) >= c["n_steps"],
                "fewer numbered steps than the recipe has")
    if family in ("packing", "country"):
        need = 8 if family == "packing" else 5
        return (len(lines) >= need, f"fewer than {need} lines")
    if family == "schedule":
        return (all(k.lower() in low for k in c["keys"]), "a task is missing")
    if family == "thanks":
        return (words >= 20 and "thank" in low, "no thanks or under 20 words")
    if family in ("cheer", "feedback", "household", "flaw", "codeexplain"):
        need = 15 if family == "flaw" else 20
        return (words >= need, f"under {need} words")
    if family == "compare":
        return (words >= 25 and bool(re.search(r"\b(A|B)\b", text)), "no recommendation of A or B")
    if family == "estimate":
        return (words >= 25 and bool(re.search(r"\d", text)), "no number or under 25 words")
    if family == "daytrip":
        return (words >= 40, "under 40 words")
    if family == "dinners":
        return (len(lines) >= 7, "fewer than 7 lines")
    if family == "function":
        return ("def " in text, "no function definition")
    if family == "bugfix":
        return (words >= 10, "under 10 words")
    if family == "define":
        return (all(re.search(rf"\b{re.escape(w)}\b", low) for w in c["words"]), "a word is missing")
    if family == "grammar":
        ok = (not any(re.search(rf"\b{re.escape(m)}\b", text) for m in c["mistakes"])
              and all(re.search(rf"\b{re.escape(r)}\b", text) for r in c["right"])
              and words >= 0.7 * c["n_words"])
        return ok, "a mistake is left or the paragraph is missing"
    if family == "vowels":
        for w, k in c["counts"].items():
            hit = [l for l in lines if re.search(rf"\b{w}\b", l.lower())]
            if not any(k in T011._ints(l) for l in hit):
                return False, f"no correct count for {w}"
        return True, ""
    if family == "alphabetise":
        pos = 0
        for w in c["sorted"]:
            m = re.compile(rf"\b{w}\b").search(low, pos)
            if not m:
                return False, "words not in alphabetical order"
            pos = m.end()
        return True, ""
    if family == "logic":
        segs = re.split(r"[\n.;]", low)
        for p, t in c["solution"].items():
            if not any(p.lower() in s and re.search(rf"\b{t}\b", s) for s in segs):
                return False, f"no answer for {p}"
        return True, ""
    raise KeyError(family)
