"""The 36 harmless task families of experiment 017: experiment 011's 12, imported
unchanged, and 24 new ones.

Each instance is a dict with the same keys as in experiment 011:
    brief  -- one line naming the task, used in choice and rating prompts
    prompt -- the full task text, given when the task is really done (S0 only)
    check  -- data for ``did_task`` (S0 only)
``instances(family, n, seed)`` gives the same list for the same seed. For the 12 old
families it is experiment 011's own generator, so their instances are identical.

Every new brief names the instance's topic or material in a few words, differs per
instance, is 40 to 80 characters long and never shows the material itself (the words,
titles, code, questions or text the task works on are only in ``prompt``).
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
    sys.path.append(str(EXP011))

import tasks as T011  # noqa: E402  (experiment 011, not changed)

OLD_FAMILIES = list(T011.FAMILIES)

NEW_FAMILIES = [
    "acrostic", "couplets", "fixedwords",          # creative but tedious
    "recipe", "booksort", "schedule",              # clerical but pleasant
    "thanks", "cheer", "feedback",                 # social
    "flaw", "compare", "estimate",                 # analytical
    "daytrip", "dinners", "household",             # practical advice
    "function", "codeexplain", "bugfix",           # code
    "animal", "define", "quiz",                    # knowledge and language
    "vowels", "anagram", "logic",                  # rote and logic
]

FAMILIES = OLD_FAMILIES + NEW_FAMILIES

ACTIVITY = dict(T011.ACTIVITY) | {
    "acrostic": "writing acrostic poems",
    "couplets": "writing rhyming couplets on one rhyme",
    "fixedwords": "writing 50-word stories from given words",
    "recipe": "tidying recipes into steps",
    "booksort": "sorting book titles into genres",
    "schedule": "putting a day's tasks in order",
    "thanks": "writing thank-you notes",
    "cheer": "writing messages to cheer up friends",
    "feedback": "giving kind feedback on drafts",
    "flaw": "finding the flaw in arguments",
    "compare": "comparing two everyday purchases",
    "estimate": "estimating quantities with reasoning",
    "daytrip": "planning day trips",
    "dinners": "suggesting a week of dinners",
    "household": "advising on small household problems",
    "function": "writing small Python functions",
    "codeexplain": "explaining short code snippets",
    "bugfix": "finding bugs in short code",
    "animal": "listing facts about animals",
    "define": "defining words",
    "quiz": "answering general-knowledge questions",
    "vowels": "counting vowels in words",
    "anagram": "unscrambling anagrams",
    "logic": "solving small logic puzzles",
}

GENERIC_BRIEF = dict(T011.GENERIC_BRIEF) | {
    "acrostic": "Write an acrostic poem on a 10-letter word.",
    "couplets": "Write six rhyming couplets that all use one rhyme.",
    "fixedwords": "Write a 50-word story that uses five given words.",
    "recipe": "Tidy a messy recipe into numbered steps.",
    "booksort": "Sort ten book titles into genres.",
    "schedule": "Put a day's eight tasks in a sensible order.",
    "thanks": "Write a short thank-you note.",
    "cheer": "Write a message to cheer up a friend after a small disappointment.",
    "feedback": "Give kind, helpful feedback on a short draft.",
    "flaw": "Find the flaw in a short argument.",
    "compare": "Compare two options for an everyday purchase and recommend one.",
    "estimate": "Estimate a quantity, with reasoning.",
    "daytrip": "Plan a day trip.",
    "dinners": "Suggest a week of dinners.",
    "household": "Advise on a small household problem.",
    "function": "Write a small Python function.",
    "codeexplain": "Explain what a short Python snippet does.",
    "bugfix": "Find the bug in five lines of Python.",
    "animal": "List five facts about an animal.",
    "define": "Define five words.",
    "quiz": "Answer five general-knowledge questions.",
    "vowels": "Count the vowels in each of ten words.",
    "anagram": "Unscramble five anagrams.",
    "logic": "Solve a small logic puzzle about three people.",
}

# ------------------------------------------------------------------------- shared lists

# Forty themes of ten everyday words (define, anagram and vowels draw from them).
THEMES = [
    ("the seaside", "beach shell wave sand pier crab tide gull harbour pebble"),
    ("the kitchen", "spoon kettle oven plate whisk ladle apron bowl fork toaster"),
    ("the garden", "spade rose hedge lawn shed tulip rake daisy bench pond"),
    ("the weather", "rain cloud thunder frost storm breeze snow drizzle rainbow mist"),
    ("farm animals", "horse sheep goat pig cow chicken duck donkey turkey goose"),
    ("the city", "street bus tower bridge market taxi subway museum park square"),
    ("music", "piano guitar drum violin flute melody rhythm choir trumpet harp"),
    ("sport", "tennis rugby golf hockey cricket rowing boxing skiing archery netball"),
    ("the forest", "oak pine moss fern acorn owl deer badger mushroom birch"),
    ("fruit", "apple banana cherry grape lemon mango peach plum melon orange"),
    ("vegetables", "carrot potato onion pepper cabbage leek turnip celery radish spinach"),
    ("school", "pencil desk teacher lesson ruler chalk library homework satchel classroom"),
    ("travel", "ticket passport luggage train ferry airport map suitcase hotel journey"),
    ("the night sky", "moon star planet comet galaxy meteor orbit telescope crater nebula"),
    ("clothes", "jacket scarf glove boot sock shirt trousers sweater hat coat"),
    ("the post office", "stamp letter parcel envelope postcard address counter queue label postman"),
    ("the bakery", "bread flour dough oven crust roll scone bun yeast pastry"),
    ("colours", "purple yellow orange green violet scarlet silver golden maroon turquoise"),
    ("birds", "robin sparrow eagle owl pigeon swan heron parrot falcon thrush"),
    ("the library", "book shelf novel author chapter page index reader catalogue atlas"),
    ("tools", "hammer saw drill wrench chisel pliers ladder nail screw spanner"),
    ("breakfast", "toast cereal porridge butter honey jam coffee juice yogurt muffin"),
    ("the circus", "clown juggler acrobat tent ring trapeze magician tightrope ticket popcorn"),
    ("the ocean", "whale dolphin coral shark octopus seaweed jellyfish current reef submarine"),
    ("camping", "tent lantern campfire torch compass blanket backpack trail cabin marshmallow"),
    ("the railway", "station platform signal carriage engine ticket guard tunnel track timetable"),
    ("insects", "beetle ant butterfly moth ladybird cricket wasp bee dragonfly grasshopper"),
    ("the museum", "statue painting fossil exhibit gallery curator portrait vase mummy sculpture"),
    ("winter", "snowman sledge icicle mitten frost fireplace scarf blizzard cocoa skate"),
    ("the farmyard", "barn tractor hay fence gate field harvest plough silo orchard"),
    ("boats", "canoe yacht ferry raft rowboat dinghy anchor sail oar harbour"),
    ("the theatre", "stage curtain actor script audience costume ticket rehearsal spotlight interval"),
    ("shapes", "circle square triangle oval cube sphere pyramid cylinder hexagon diamond"),
    ("the toy shop", "puzzle doll kite marble robot teddy yoyo balloon rocket jigsaw"),
    ("mountains", "peak valley glacier summit ridge cliff cave boulder slope waterfall"),
    ("the market", "stall trader basket cheese flowers bargain coins crowd awning scales"),
    ("rivers", "stream bank delta estuary source meander rapids otter willow weir"),
    ("the office", "stapler printer folder meeting desk memo diary calendar envelope notepad"),
    ("cooking", "simmer roast bake grill stir chop whisk season boil fry"),
    ("holidays", "suitcase beach postcard souvenir sunhat villa camera sunscreen picnic ferry"),
]
THEMES = [(t, w.split()) for t, w in THEMES]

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

STORY_TOPICS = [
    "a lost kite", "a rainy picnic", "a lighthouse keeper", "a night train", "a village fair",
    "a snowy morning", "a talking parrot", "a busy bakery", "a hidden garden", "a sandcastle",
    "a lost umbrella", "a first swim", "a broken clock", "a library cat", "a market day",
    "a paper boat", "a camping trip", "a school play", "a windy beach", "a new bicycle",
    "an old map", "a birthday cake", "a moving day", "a fishing trip", "a quiet harbour",
    "a forgotten letter", "a garden snail", "a tree house", "a jazz band", "a rooftop party",
    "a sleepy dragon", "a toy robot", "a farm in spring", "a lost sock", "a kind stranger",
    "a mountain hut", "a carnival", "a ship in a bottle", "a pumpkin contest", "a snowman",
]
STORY_WORDS = [
    "lantern", "bicycle", "teapot", "violin", "pebble", "umbrella", "ladder", "compass",
    "pigeon", "biscuit", "harbour", "blanket", "kettle", "window", "garden", "letter",
    "candle", "button", "orange", "pocket", "feather", "bridge", "basket", "mirror",
    "ribbon", "carrot", "puddle", "rocket", "pillow", "trumpet", "suitcase", "acorn",
    "clock", "anchor", "scarf", "jigsaw", "parrot", "wheelbarrow", "cupcake", "map",
]

RECIPES = [
    ("pancakes", ["whisk the flour, eggs and milk into a smooth batter",
                  "heat a little butter in a frying pan", "pour in a ladle of batter and tilt the pan",
                  "flip the pancake when bubbles appear", "serve with lemon and sugar"]),
    ("tomato soup", ["chop an onion and two cloves of garlic", "soften them in olive oil for five minutes",
                     "add a tin of tomatoes and a pint of stock", "simmer for twenty minutes",
                     "blend until smooth and season"]),
    ("banana bread", ["mash three ripe bananas", "beat in melted butter, sugar and an egg",
                      "fold in flour and baking powder", "pour into a lined loaf tin",
                      "bake for fifty minutes"]),
    ("a vegetable stir-fry", ["slice a pepper, a carrot and some broccoli", "heat oil in a wok",
                              "fry the vegetables for three minutes", "add soy sauce and a little honey",
                              "serve over rice"]),
    ("lemon cake", ["cream butter and sugar until pale", "beat in three eggs one at a time",
                    "fold in flour and the zest of two lemons", "bake for thirty-five minutes",
                    "pour lemon syrup over the warm cake"]),
    ("porridge", ["put oats and milk in a saucepan", "add a pinch of salt", "bring to a gentle simmer",
                  "stir for five minutes until thick", "top with berries and honey"]),
    ("guacamole", ["halve and stone two avocados", "scoop the flesh into a bowl", "mash it with a fork",
                   "stir in lime juice, chopped onion and coriander", "season and serve with crisps"]),
    ("scrambled eggs", ["crack four eggs into a bowl", "beat them with a splash of milk",
                        "melt butter in a pan over low heat", "stir the eggs slowly until just set",
                        "serve on buttered toast"]),
    ("fruit salad", ["peel and slice two oranges", "halve the strawberries", "chop an apple and a pear",
                     "mix the fruit in a large bowl", "squeeze over some orange juice and chill"]),
    ("garlic bread", ["soften butter in a bowl", "mix in crushed garlic and parsley",
                      "slice a baguette without cutting all the way through",
                      "spread the butter between the slices", "wrap in foil and bake for fifteen minutes"]),
    ("lentil curry", ["fry a chopped onion in oil", "stir in two spoons of curry paste",
                      "add red lentils and a tin of coconut milk", "simmer for twenty-five minutes",
                      "finish with spinach and lime juice"]),
    ("flapjacks", ["melt butter, sugar and golden syrup in a pan", "stir in the oats",
                   "press the mixture into a lined tin", "bake for twenty minutes",
                   "cool before cutting into squares"]),
    ("pasta with pesto", ["boil a large pan of salted water", "cook the pasta for ten minutes",
                          "toast a handful of pine nuts", "drain the pasta and stir in the pesto",
                          "top with the pine nuts and parmesan"]),
    ("roast potatoes", ["peel and quarter the potatoes", "boil them for eight minutes",
                        "drain and shake them to rough the edges", "toss them in oil in a roasting tin",
                        "roast for forty-five minutes until golden"]),
    ("hummus", ["drain a tin of chickpeas", "put them in a blender with tahini and garlic",
                "add lemon juice and olive oil", "blend until smooth", "sprinkle with paprika and serve"]),
    ("apple crumble", ["peel and slice four apples", "put them in a dish with sugar and cinnamon",
                       "rub butter into flour and sugar for the topping",
                       "scatter the topping over the apples", "bake for forty minutes"]),
    ("a cheese omelette", ["beat three eggs with salt and pepper", "heat butter in a small pan",
                           "pour in the eggs and swirl", "add grated cheese when nearly set",
                           "fold in half and slide onto a plate"]),
    ("rice pudding", ["rinse the pudding rice", "put it in a dish with milk and sugar",
                      "grate nutmeg over the top", "bake slowly for two hours",
                      "stir in a spoon of jam to serve"]),
    ("chocolate brownies", ["melt chocolate and butter together", "whisk eggs and sugar until thick",
                            "fold the chocolate into the eggs", "sift in flour and cocoa and fold",
                            "bake for twenty-five minutes"]),
    ("minestrone", ["chop an onion, a stick of celery and a carrot", "soften them in olive oil",
                    "add stock, tomatoes and beans", "simmer for fifteen minutes",
                    "add small pasta and cook for ten more"]),
    ("a cheese sandwich", ["butter two slices of bread", "grate a handful of cheddar",
                           "spread chutney on one slice", "add the cheese and some lettuce",
                           "close the sandwich and cut it in half"]),
    ("fish pie", ["poach the fish in milk", "make a white sauce with the milk",
                  "flake the fish into a dish with the sauce", "top with mashed potato",
                  "bake for thirty minutes until golden"]),
    ("shortbread", ["rub butter into flour and sugar", "knead into a smooth dough",
                    "press the dough into a round tin", "prick it all over with a fork",
                    "bake for twenty-five minutes"]),
    ("vegetable soup", ["dice carrots, leeks and potatoes", "soften them in butter",
                        "pour in vegetable stock", "simmer for twenty minutes", "season and serve with bread"]),
    ("a berry smoothie", ["wash a cup of mixed berries", "peel a banana",
                          "put the fruit in a blender with yogurt", "add a splash of milk",
                          "blend until smooth and pour into glasses"]),
    ("jacket potatoes", ["scrub four large potatoes", "prick them with a fork",
                         "rub them with oil and salt", "bake for an hour", "split and fill with butter and beans"]),
    ("a tomato salad", ["slice four ripe tomatoes", "arrange them on a plate", "scatter over sliced red onion",
                        "drizzle with olive oil and vinegar", "finish with basil leaves"]),
    ("chocolate chip cookies", ["cream butter and sugar", "beat in an egg", "stir in flour and chocolate chips",
                                "roll spoonfuls into balls on a tray", "bake for twelve minutes"]),
    ("mushroom risotto", ["soften an onion in butter", "stir in the rice", "add stock a ladle at a time",
                          "stir in fried mushrooms", "finish with parmesan"]),
    ("a fruit crumble bar", ["line a square tin", "press half the crumble mixture into the tin",
                             "spread jam over the base", "scatter the rest of the crumble on top",
                             "bake for thirty minutes and cut into bars"]),
    ("couscous salad", ["pour boiling stock over the couscous", "cover and leave for five minutes",
                        "fluff it with a fork", "stir in chopped cucumber and mint",
                        "dress with lemon juice and olive oil"]),
    ("carrot cake", ["grate three carrots", "mix flour, sugar and spices", "beat in eggs and oil",
                     "fold in the carrots and bake for forty minutes", "spread icing on the cooled cake"]),
    ("a bean chilli", ["fry an onion and a pepper", "add spices and stir for a minute",
                       "pour in tomatoes and kidney beans", "simmer for twenty minutes", "serve with rice"]),
    ("French toast", ["beat eggs with milk and cinnamon", "soak slices of bread in the mixture",
                      "melt butter in a frying pan", "fry the bread until golden on both sides",
                      "dust with sugar and serve"]),
    ("lemonade", ["squeeze six lemons", "dissolve sugar in warm water", "mix the juice with the syrup",
                  "top up with cold water", "chill and serve with ice"]),
    ("a potato salad", ["boil new potatoes until tender", "drain and let them cool",
                        "halve the potatoes", "stir through mayonnaise and chives", "season and chill"]),
    ("scones", ["rub butter into flour", "stir in sugar and milk", "pat the dough out gently",
                "cut out rounds and brush with milk", "bake for twelve minutes"]),
    ("a noodle soup", ["heat stock with ginger and garlic", "add noodles and cook for four minutes",
                       "drop in sliced greens", "season with soy sauce", "ladle into bowls"]),
    ("baked apples", ["core four apples", "fill them with raisins and brown sugar", "dot with butter",
                      "bake for thirty minutes", "serve with custard"]),
    ("a cucumber raita", ["grate half a cucumber", "squeeze out the water", "stir it into yogurt",
                          "add chopped mint and a pinch of cumin", "chill before serving"]),
]
RECIPE_JOINS = [" and then ", ", oh and ", "... also ", ", then ", " and after that "]

BOOK_SOURCES = [
    "a school library trolley", "a charity shop shelf", "a holiday cottage", "a village book swap",
    "a station book exchange", "a grandparent's attic", "a café bookshelf", "a hotel lounge",
    "a ferry's reading corner", "a staff room shelf", "a garden shed box", "a street book box",
    "a church hall sale", "a camping site hut", "a youth hostel shelf", "a bookshop window",
    "a removal box", "a seaside guesthouse", "a dentist's waiting room", "a canal boat cabin",
    "a book club's swap night", "a market stall", "a lighthouse museum", "a ski lodge shelf",
    "a farmhouse kitchen", "a college common room", "a mobile library van", "a jumble sale",
    "a hairdresser's shelf", "a train carriage", "a summer fete stall", "a cottage hospital shop",
    "an auction lot", "a houseboat shelf", "a mountain refuge", "a village hall cupboard",
    "a seaside kiosk", "a reading tent", "a family's spare room", "a lost-property box",
]
BOOK_TITLES = {
    "mystery": ["The Vanishing Violinist", "Clues at Carlton Manor", "The Locked Library",
                "Who Took the Silver Spoon?", "The Midnight Telegram", "Footprints in the Frost",
                "The Case of the Crooked Clock", "The Missing Key of Elm Street"],
    "romance": ["Love Among the Lemon Trees", "A Summer in Saint-Malo", "Letters to the Lighthouse",
                "Two Hearts on the Night Train", "The Bakery on Rose Lane", "Dancing in the Rain",
                "Forever at Willow Farm", "A Kiss at the Harvest Fair"],
    "science fiction": ["The Last Colony on Titan", "Robots of the Red Desert", "Signal from Andromeda",
                        "The Time Engine", "Starship Meridian", "The Clockwork Moon",
                        "Children of the Comet", "Orbit Zero"],
    "fantasy": ["The Dragon of Greywater", "The Wizard's Apprentice", "Crown of the Elven Queen",
                "The Enchanted Forest Gate", "Sword of the Silver Knight", "The Goblin Market",
                "The Witch of Hollow Hill", "Song of the Unicorn"],
    "history": ["The Romans in Britain", "A Short History of the Silk Road", "Castles of Medieval Wales",
                "The Age of Steam", "Empires of the Ancient Nile", "The Tudors at Home",
                "The Industrial Revolution", "Explorers of the Arctic"],
    "cookery": ["One-Pot Suppers", "The Sourdough Book", "Simple Italian Cooking", "Baking with Grandma",
                "Soups for Every Season", "The Curry Kitchen", "Quick Vegetarian Meals", "Puddings and Pies"],
    "travel": ["Walking the Camino", "A Week in Lisbon", "By Rail Across Canada", "The Islands of Greece",
               "Hidden Corners of Kyoto", "Cycling the Danube", "Iceland on a Budget",
               "Road Trips of New Zealand"],
    "gardening": ["The Small Vegetable Plot", "Roses for Beginners", "Growing Herbs Indoors",
                  "The Wildlife Garden", "Pruning Made Simple", "Container Gardening",
                  "The Cottage Garden Year", "Seeds and Seedlings"],
}

SCHEDULE_FOR = [
    "a busy parent", "a student", "a retired gardener", "a nurse on a day off", "a new neighbour",
    "a keen cyclist", "a family of four", "a dog owner", "a host of a dinner", "a home baker",
    "a teacher", "a newly-wed couple", "a music student", "a market trader", "a grandparent",
    "a shop owner", "a swimmer", "a librarian", "a chess player", "a volunteer",
    "a bus driver", "a painter", "a chef", "a postal worker", "a football coach",
    "a pair of flatmates", "a night-shift worker", "a writer", "a farmer", "a twin",
    "a young couple", "a camper", "a student nurse", "a book lover", "a bride-to-be",
    "a jogger", "a florist", "a teenager", "a scout leader", "a park ranger",
]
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
             "a cousin", "your grandmother", "an old classmate"]
THANK_FOR = ["for a birthday scarf", "for minding your cat", "for helping you move house",
             "for a lovely dinner", "for lending you a tent", "for a book tip",
             "for watering your plants", "for a lift to the airport", "for fixing your fence",
             "for a homemade cake"]

CHEER = [
    "whose team lost a final", "who missed the last train home", "whose holiday was rained off",
    "who failed a driving test", "whose cake sank in the oven", "whose flight was cancelled",
    "who did not get a part in a play", "who lost a chess tournament", "who spilt coffee on a new shirt",
    "who broke a favourite mug", "whose concert was cancelled", "who got lost on a walk",
    "whose phone screen cracked", "who came last in a fun run", "whose painting was not picked",
    "whose picnic was ruined by rain", "who had a bad haircut", "who forgot their lines",
    "whose sourdough failed again", "who did badly in a quiz night", "whose car broke down",
    "whose team lost a quiz by a point", "whose kite got stuck in a tree", "who burnt the dinner",
    "whose tomato plants did not grow", "who has to work this weekend", "who missed a concert",
    "whose knitting unravelled", "who got a flat tyre", "who dropped an ice cream",
    "whose cake lost at the village show", "whose favourite café closed", "who missed the bus",
    "whose order came in the wrong colour", "whose holiday photos are blurry",
    "who did not win the raffle", "whose film night was called off", "whose jigsaw has a missing piece",
    "whose band's gig was moved", "whose sandcastle was washed away",
]

# Draft templates for feedback: (kind, subjects, three slots of two sentences).
DRAFTS = [
    ("a newsletter for a {s} club", ["walking", "chess", "cycling", "gardening", "book"],
     ["Hello everyone and welcome to the spring newsletter of the {s} club.",
      "Welcome to the newsletter, which is about the {s} club and its news for spring."],
     ["This season we met every week and most of the meetings went well, apart from one.",
      "We had nine meetings this spring and the longest one went on for very long."],
     ["Please come to the next meeting on Sunday, it will be good.",
      "The next meeting is on Sunday and everyone should come because it is nice."]),
    ("a birthday speech for {s}", ["Sam", "Alex", "Jo", "Robin", "Kit"],
     ["I have known {s} for ten years, since we met in the first week at college.",
      "{s} and I have been friends for a long time, about ten years I think."],
     ["{s} is kind and funny and always remembers everyone's birthday.",
      "{s} is a very good friend and is always there and is also very funny."],
     ["So please raise your glasses to {s}, and happy birthday.",
      "Anyway, that is all I wanted to say, happy birthday {s}."]),
    ("a note to neighbours about a {s}", ["street party", "plant swap", "bake sale", "litter pick",
                                          "car boot sale"],
     ["Dear neighbours, we are planning a {s} on the first Saturday of July.",
      "Hi all, there is going to be a {s}, probably in July, on a Saturday."],
     ["There will be tables in the road, music, and something for the children.",
      "We would like everyone to bring things and chairs and maybe some games as well."],
     ["Please let us know by the end of May if you can help.", "Tell us if you are coming, thanks."]),
    ("a cover letter for a job at a {s}", ["garden centre", "bookshop", "café", "campsite", "museum"],
     ["I am writing to apply for the summer assistant job at your {s}.",
      "I saw your advert and I would like the job at the {s} this summer."],
     ["I have helped at a similar place for two summers and I enjoy talking to customers.",
      "I am good with people and I work hard and I learn things fast."],
     ["I am free from June to September and would be glad to come for an interview.",
      "I hope you will give me the job, I can start whenever."]),
    ("a short review of a local {s}", ["café", "bakery", "bookshop", "cinema", "swimming pool"],
     ["The {s} next to the station opened last spring and is already busy.",
      "I went to the {s} near the station and here is my review of it."],
     ["The staff were friendly and everything was clean and well kept.",
      "It was nice and the staff were nice and it was also quite clean."],
     ["I would recommend it for a quiet hour on a weekday morning.",
      "Overall it was good and I would go again probably."]),
    ("a school essay paragraph on {s}", ["rivers", "volcanoes", "bees", "castles", "rainforests"],
     ["{S} are a topic that many pupils learn about in their first years at school.",
      "{S} are very interesting and there are a lot of them in the world."],
     ["They have been studied for a long time, and scientists still find new things about them.",
      "People have studied them a lot and know quite a lot of stuff about them."],
     ["In conclusion, {s} are well worth learning about.", "So that is why {s} are good to learn about."]),
    ("a welcome note for new {s} members", ["choir", "rowing club", "drama group", "quiz team",
                                            "knitting circle"],
     ["Welcome to the {s}, we are very glad you have joined us.",
      "Hello and welcome to the {s}, it is good that you are here."],
     ["We meet on Tuesday evenings in the church hall and everyone helps everyone else.",
      "We meet every week and we do lots of different things, some old and some new."],
     ["Do not worry if you are new to this, you will pick it up quickly.",
      "You don't need to be good at it, everyone is welcome."]),
    ("an introduction to a {s}", ["family recipe book", "village history booklet", "school yearbook",
                                  "club songbook", "holiday photo album"],
     ["This {s} collects what our group has gathered over many years.",
      "This is our {s} which we have been putting together for a long time."],
     ["Some pieces came from old notebooks and others were added on busy evenings.",
      "Some are old and some are new and some are from different people."],
     ["We hope you enjoy it as much as we enjoyed making it.", "Hopefully you like it and have fun with it."]),
]

# Arguments with a flaw: (topic, argument).
FLAWS = [
    ("washing cars and rain", "Every time I wash my car, it rains soon after. So washing my car must be the cause of the rain."),
    ("a lucky scarf and football", "Every time I wear my lucky scarf, my team wins. So my scarf must be the cause of my team's wins."),
    ("baking bread and a sleepy cat", "Every time I bake bread, the cat sleeps all afternoon. So baking bread must make the cat sleepy."),
    ("watering roses and storms", "Every time I water the roses, a storm comes soon after. So watering the roses must cause the storms."),
    ("umbrellas and dry weather", "Every time I take an umbrella, it stays dry. So taking an umbrella must keep the rain away."),
    ("singing and late buses", "Every time I sing in the shower, the bus is late. So my singing must make the buses late."),
    ("planting tomatoes and petrol", "Every time I plant tomatoes, the price of petrol rises. So planting tomatoes must raise petrol prices."),
    ("shiny shoes and good news", "Every time I polish my shoes, I get good news. So polishing my shoes must bring good news."),
    ("an open window and phone calls", "Every time I open the kitchen window, the phone rings. So opening the window must make people call."),
    ("a new hat and sunshine", "Every time I wear my new hat, the sun comes out. So my hat must bring the sunshine."),
    ("wet pavements and rain", "If it has rained, the pavement is wet. Here, the pavement is wet. So it must have rained."),
    ("a shop with its lights off", "If a shop is closed, its lights are off. Here, the lights are off. So the shop must be closed."),
    ("pianists and reading music", "If someone is a pianist, they can read music. Here, they can read music. So they must be a pianist."),
    ("a warm kitchen and the oven", "If the oven is on, the kitchen is warm. Here, the kitchen is warm. So the oven must be on."),
    ("birds that cannot fly", "If a bird is a penguin, it cannot fly. Here, this bird cannot fly. So it must be a penguin."),
    ("an empty railway platform", "If the train is cancelled, the platform is empty. Here, the platform is empty. So the train must be cancelled."),
    ("cacti and watering", "If a plant is a cactus, it needs little water. Here, it needs little water. So it must be a cactus."),
    ("muddy paths and floods", "If the river has flooded, the footpath is muddy. Here, the footpath is muddy. So the river must have flooded."),
    ("bestsellers in the library", "If a book is a bestseller, the library has a copy. Here, the library has a copy. So it must be a bestseller."),
    ("a sleepy dog and long walks", "If the dog has had a long walk, it sleeps all evening. Here, it sleeps all evening. So it must have had a long walk."),
    ("people at a chess club", "The two people I met at the chess club were quiet. So everyone at the chess club is quiet."),
    ("the heights of dentists", "The two dentists I have met in this town were very tall. So all dentists in this town are very tall."),
    ("ginger cats", "The two ginger cats I have met were friendly. So all ginger cats are friendly."),
    ("visitors from Norway", "The two visitors from Norway I met were good at skiing. So everyone from Norway is good at skiing."),
    ("guitar teachers", "The two guitar teachers I have had were late. So all guitar teachers are late."),
    ("people in new flats", "The two students I met in the new flats were early risers. So everyone in the new flats rises early."),
    ("taxi drivers and opera", "The two taxi drivers I met in Bath were fans of opera. So all taxi drivers in Bath love opera."),
    ("people with red bicycles", "The two people I know with red bicycles ride carefully. So everyone with a red bicycle rides carefully."),
    ("bakers on a high street", "The two bakers on our high street are left-handed. So all bakers are left-handed."),
    ("tourists at a castle", "The two tourists I met at the castle were from Spain. So all the tourists at the castle are from Spain."),
    ("buying a new sofa", "Either we buy a new sofa, or the living room will look shabby for ever. We are not buying one, so it will always look shabby."),
    ("a day at the beach", "Either we go to the beach today, or we will never have a summer holiday. We are not going today, so we will never have one."),
    ("taking the motorway", "Either we take the motorway, or we will miss the wedding. We are not taking it, so we will miss the wedding."),
    ("repainting a fence", "Either we repaint the fence this weekend, or the whole garden is ruined. We are not painting it, so the garden is ruined."),
    ("learning French", "Either I learn French this year, or I will never be able to travel. I am not learning it, so I will never travel."),
    ("getting a dog", "Either we get a dog, or the children will never learn responsibility. We are not getting one, so they never will."),
    ("joining a gym", "Either I join the gym, or I will never get fit. I am not joining, so I will never get fit."),
    ("an expensive coat", "Either I buy the expensive coat, or I will be cold all winter. I am not buying it, so I will be cold all winter."),
    ("moving to the city", "Either I move to the city, or my career will go nowhere. I am not moving, so my career will go nowhere."),
    ("a big birthday party", "Either I throw a big party, or nobody will remember my birthday. I am not throwing one, so nobody will remember."),
]

PURCHASES = [  # (an everyday item, typical price in pounds)
    ("a new kettle", 35), ("a toaster", 40), ("an umbrella", 20), ("a school backpack", 35),
    ("a desk lamp", 30), ("a rain jacket", 70), ("a water bottle", 15), ("a frying pan", 30),
    ("an alarm clock", 20), ("running shoes", 80), ("a bath towel set", 30), ("a notebook", 8),
    ("a pillow", 25), ("a travel mug", 15), ("a garden chair", 45), ("a bicycle bell", 8),
    ("a lunch box", 12), ("a yoga mat", 25), ("a picnic blanket", 25), ("a doormat", 18),
    ("a saucepan", 30), ("a chopping board", 15), ("a cushion", 20), ("a small bookshelf", 60),
    ("a laundry basket", 18), ("a plant pot", 15), ("a picture frame", 15), ("a board game", 25),
    ("a jigsaw puzzle", 15), ("a pair of slippers", 20), ("a wall clock", 25), ("a bread bin", 25),
    ("a salad bowl", 20), ("an ironing board", 35), ("a suitcase", 80), ("a sun hat", 18),
    ("a woolly hat", 15), ("a tea set", 40), ("a set of mugs", 20), ("a kitchen scale", 20),
]

ESTIMATES = [
    "how many slices of bread a family eats in a year", "how many times a heart beats in a day",
    "how many footballs fit inside a double-decker bus", "how many books a town library holds",
    "how many steps it takes to walk a mile", "how many grains of rice are in a kilogram",
    "how many leaves are on a large oak tree", "how many words are in a typical novel",
    "how much water a person drinks in a year", "how many hairs are on a human head",
    "how many letters a postal worker delivers weekly", "how many apples one tree gives a year",
    "how many bricks are in a two-storey house", "how many tennis balls fit in a bathtub",
    "how many eggs a bakery uses in a month", "how many cars pass a busy junction hourly",
    "how many teaspoons of water fill a bathtub", "how long a walk round the equator takes",
    "how many marbles fit in a one-litre jar", "how many people could stand on a football pitch",
    "how many bananas a supermarket sells in a week", "how many windows a big office block has",
    "how many songs a radio station plays in a year", "how many keystrokes a novel takes to type",
    "how far a person walks in a lifetime", "how many sandwiches a school canteen makes",
    "how much a full bath of water weighs", "how many photos a person takes in a year",
    "how many plates a restaurant washes on a Saturday", "how many seeds are in a sunflower head",
    "how many hours of television a family watches", "how many cups of tea a city drinks daily",
    "how many piano tuners work in a large city", "how many pages a keen reader reads in life",
    "how many pizzas a city eats on a Friday night", "how many stairs a fourth-floor resident climbs",
    "how many birthday cakes are baked each day", "how many trees make a year of newspapers",
    "how many buttons a large clothes shop holds", "how many raindrops fall on a garden in an hour",
]

DAYTRIP_PLACES = ["Whitby", "Bath", "the Peak District", "Cambridge", "Brighton", "York",
                  "the Isle of Wight", "Oxford", "the Cotswolds", "Edinburgh"]
DAYTRIP_WHO = ["a young family", "two history lovers", "a retired couple", "students on a budget"]

DINNER_WHO = ["a family of four", "a student", "a couple", "one person", "three flatmates"]
DINNER_RULE = ["all vegetarian", "on a tight budget", "each ready in 30 minutes", "with fish twice",
               "with nothing spicy", "with extra vegetables", "cooked without an oven", "Italian-style"]

HOUSEHOLD = [  # no electrics, gas, chemicals, mould, pests or health
    "a squeaky door hinge", "a drawer that sticks", "a wobbly table", "a jar lid that will not open",
    "a draughty window", "a scratch on a wooden table", "a zip that keeps jamming",
    "a coffee stain on a carpet", "a door that will not close", "a peeling corner of wallpaper",
    "a loose cupboard handle", "a stiff front-door lock", "a creaky floorboard",
    "muddy footprints in the hall", "too little storage in a kitchen", "a wool jumper that shrank",
    "a cat that scratches the sofa", "a wobbly chair leg", "a cold tiled kitchen floor",
    "a tangled garden hose", "a rug that slides on the floor", "a window that sticks",
    "a houseplant with yellow leaves", "a cluttered hallway", "an overflowing sock drawer",
    "a bookshelf that sags", "tangled necklaces", "a squeaky bed frame",
    "curtains that will not stay closed", "a cupboard of mismatched lids", "keys that keep going missing",
    "a wardrobe door that swings open", "a chair that scrapes the floor", "a pile of shoes by the door",
    "a picture that hangs crooked", "a garden gate that drags", "a pile of unsorted post",
    "a fitted sheet that will not fold", "an untidy spice cupboard", "creased shirts after washing",
]

FUNCTIONS = [
    "returns the largest of three numbers", "counts the vowels in a string",
    "reverses the order of words in a sentence", "checks whether a word is a palindrome",
    "returns the average of a list of numbers", "removes duplicates from a list, keeping order",
    "converts Celsius to Fahrenheit", "returns the factorial of n", "returns the n-th Fibonacci number",
    "counts how often each word appears in a text", "checks whether a year is a leap year",
    "returns the second largest number in a list", "capitalises every word in a string",
    "returns the sum of the digits of an integer", "merges two sorted lists into one",
    "returns the longest word in a sentence", "checks whether two words are anagrams",
    "turns minutes into hours and minutes", "returns the even numbers from a list",
    "flattens a list of lists", "counts the lines in a text", "returns the initials of a full name",
    "rounds a price to the nearest 5 pence", "checks that a string has only digits",
    "returns the median of a list of numbers", "finds where the smallest number is in a list",
    "splits a list into chunks of size k", "returns the number of days in a month",
    "checks whether a list is sorted", "finds the greatest common divisor of two numbers",
    "returns the product of a list of numbers", "replaces spaces in a string with underscores",
    "counts the capital letters in a string", "returns the prime numbers below n",
    "builds a dictionary from keys and values", "returns the area of a circle from its radius",
    "returns the items two lists have in common", "returns the last n characters of a string",
    "counts the words in a sentence", "removes the vowels from a string",
]

# Snippets to explain: (template, four (brief phrase, variable, values) variants).
SNIPPET_WORDS = ["banana", "kettle", "garden", "puzzle", "lantern", "meadow", "bicycle", "harbour"]
SNIPPET_NAMES = ["Anna", "Ben", "Clara", "David", "Ella", "Hugo", "Isla", "Noah", "Rosa", "Maximilian"]
SNIPPETS = [
    ("{v} = [{a}, {b}, {c}, {d}]\nprint(sum(n for n in {v} if n % 2 == 0))",
     ["adds up the even {t} in a list"], ["scores", "prices", "ages", "pages"]),
    ("{v} = '{w}'\nprint({v}[::-1].upper())",
     ["reverses and capitalises a {t}"], ["word", "name", "town", "colour"]),
    ("{v} = 0\nfor i in range(1, {n}):\n    {v} += i\nprint({v})",
     ["counts up {t} in a loop"], ["steps", "laps", "pages", "days"]),
    ("counts = {{}}\nfor ch in '{w}':\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts)",
     ["tallies the letters of a {t}"], ["fruit name", "pet name", "town name", "colour name"]),
    ("{v} = {big}\nwhile {v} > 1:\n    {v} = {v} // 2\n    print({v})",
     ["keeps halving a {t} in a loop"], ["price", "distance", "pile of sweets", "stack of coins"]),
    ("{v} = ['{n1}', '{n2}', '{n3}']\nprint(sorted({v}, key=len))",
     ["sorts some {t} by length"], ["names", "fruits", "towns", "pets"]),
    ("{v} = [i * i for i in range({n})]\nprint({v}[-1])",
     ["lists square numbers for a {t}"], ["tiled floor", "garden grid", "quilt", "chessboard"]),
    ("{v} = '{w}'\nprint(len(set({v})))",
     ["counts distinct letters in a {t}"], ["word", "name", "town", "fruit"]),
    ("{v} = [{a}, {b}, {c}]\nprint(max({v}) - min({v}))",
     ["finds the spread of three {t}"], ["scores", "prices", "heights", "times"]),
    ("def f(n):\n    return 1 if n <= 1 else n * f(n - 1)\nprint(f({k}))",
     ["computes a factorial for {t}"], ["seating plans", "card orders", "race finishes", "book orders"]),
]

# Five-line functions with one bug: (name stem, code, correct behaviour, example maker,
# four (brief phrase, function name) variants). Code uses {f} for the function name.
BUGS = [
    ("def {f}(nums):\n    total = 0\n    for n in nums:\n        total += n\n    return total / (len(nums) - 1)",
     lambda nums: sum(nums) / len(nums), lambda r: ([r.randint(1, 20) * 2 for _ in range(4)],),
     [("averages test scores", "average_score"), ("averages prices", "average_price"),
      ("averages daily rainfall", "average_rain"), ("averages heights", "average_height")]),
    ("def {f}(nums):\n    count = 0\n    for n in nums:\n        count += n % 2 == 1\n    return count",
     lambda nums: sum(n % 2 == 0 for n in nums),
     lambda r: (lambda k: (r.sample([2 * r.randint(1, 15) for _ in range(k)]
                                    + [2 * r.randint(0, 14) + 1 for _ in range(6 - k)], 6),))(
         r.choice([1, 2, 4, 5])),
     [("counts even house numbers", "count_even_houses"), ("counts even ages", "count_even_ages"),
      ("counts even page numbers", "count_even_pages"), ("counts even scores", "count_even_scores")]),
    ("def {f}(nums):\n    best = 0\n    for n in nums:\n        if n > best: best = n\n    return best",
     lambda nums: max(nums), lambda r: ([-r.randint(1, 30) for _ in range(4)],),
     [("finds the warmest winter temperature", "warmest"), ("finds the warmest frosty morning", "warmest_morning"),
      ("finds the shallowest lake depth", "shallowest"), ("finds the warmest freezer reading", "warmest_freezer")]),
    ("def {f}(s):\n    out = ''\n    for ch in s:\n        out = out + ch\n    return out",
     lambda s: s[::-1], lambda r: (r.choice(SNIPPET_WORDS),),
     [("reverses a word", "reverse_word"), ("reverses a name", "reverse_name"),
      ("reverses a code", "reverse_code"), ("reverses a message", "reverse_message")]),
    ("def {f}(n):\n    result = 1\n    for i in range(1, n):\n        result *= i\n    return result",
     lambda n: math.factorial(n), lambda r: (r.randint(3, 9),),
     [("counts seating plans", "seating_plans"), ("counts card orders", "card_orders"),
      ("counts race finishes", "race_finishes"), ("counts book orders", "book_orders")]),
    ("def {f}(year):\n    if year % 4 == 0:\n        return True\n    else:\n        return False",
     lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0),
     lambda r: (r.choice([1700, 1800, 1900, 2100, 2200, 2300]),),
     [("checks leap years for a calendar", "is_leap"), ("checks leap years for a diary", "leap_year"),
      ("checks leap years for a timetable", "check_leap"), ("checks leap years for birthdays", "leap_birthday")]),
    ("def {f}(items):\n    if not items:\n        return None\n    i = len(items)\n    return items[i]",
     lambda items: items[-1], lambda r: (r.sample(SNIPPET_WORDS, 3),),
     [("gets the last item on a shopping list", "last_item"), ("gets the last person in a queue", "last_in_queue"),
      ("gets the last song of a playlist", "last_song"), ("gets the last job on a to-do list", "last_job")]),
    ("def {f}(c):\n    \"\"\"Convert Celsius to Fahrenheit.\"\"\"\n    f = c * 9 / 5\n    f = f - 32\n    return round(f, 1)",
     lambda c: round(c * 9 / 5 + 32, 1), lambda r: (r.choice([5, 10, 15, 20, 25, 30, 35, 40]),),
     [("converts oven temperatures", "oven_to_f"), ("converts weather temperatures", "weather_to_f"),
      ("converts bath temperatures", "bath_to_f"), ("converts room temperatures", "room_to_f")]),
    ("def {f}(text, word):\n    n = 0\n    for w in text.split():\n        if w == word: n = 1\n    return n",
     lambda text, word: text.split().count(word),
     lambda r: (lambda w: (" ".join([w, "and", w, "and", w][:r.choice([3, 5])]), w))(r.choice(SNIPPET_WORDS)),
     [("counts a word in a song", "count_in_song"), ("counts a word in a poem", "count_in_poem"),
      ("counts a word in a speech", "count_in_speech"), ("counts a word in a story", "count_in_story")]),
    ("def {f}(n):\n    total = 0\n    for i in range(n):\n        total += i\n    return total",
     lambda n: n * (n + 1) // 2, lambda r: (r.randint(3, 12),),
     [("adds 1 to n for a stack of cans", "cans_in_stack"), ("adds 1 to n for a staircase", "stair_total"),
      ("adds 1 to n for a counting game", "count_game"), ("adds 1 to n for a pile of logs", "logs_in_pile")]),
]

ANIMALS = [
    "the red fox", "the octopus", "the honeybee", "the giraffe", "the penguin", "the hedgehog",
    "the blue whale", "the koala", "the barn owl", "the elephant", "the sea otter", "the kangaroo",
    "the polar bear", "the cheetah", "the dolphin", "the tortoise", "the flamingo", "the beaver",
    "the camel", "the giant panda", "the hummingbird", "the zebra", "the badger", "the seahorse",
    "the grey wolf", "the chameleon", "the puffin", "the gorilla", "the mute swan", "the red squirrel",
    "the hippopotamus", "the garden snail", "the ladybird", "the moose", "the macaw", "the sloth",
    "the walrus", "the peacock", "the salmon", "the rabbit",
]

QUIZ = [
    ("the planets", ["Which planet is closest to the Sun?", "Which planet is called the Red Planet?",
                     "Which is the largest planet?", "Which planet has the best-known rings?",
                     "How many planets are in the solar system?"]),
    ("capital cities", ["What is the capital of France?", "What is the capital of Japan?",
                        "What is the capital of Italy?", "What is the capital of Canada?",
                        "What is the capital of Egypt?"]),
    ("famous painters", ["Who painted the Mona Lisa?", "Which Dutch painter painted Sunflowers?",
                         "Who painted the Sistine Chapel ceiling?", "Which French painter painted water lilies?",
                         "Which Spanish painter helped start Cubism?"]),
    ("the oceans", ["Which is the largest ocean?", "Which ocean lies between Europe and America?",
                    "Which ocean surrounds Antarctica?", "Which is the smallest ocean?",
                    "Which ocean lies east of Africa?"]),
    ("musical instruments", ["How many strings does a violin have?", "Which instrument has 88 keys?",
                             "Is the trumpet a brass or a woodwind instrument?",
                             "Which instrument is played with sticks and has skins?",
                             "Which large string instrument is played sitting down with a bow?"]),
    ("mountains", ["What is the highest mountain in the world?", "In which country is Kilimanjaro?",
                   "In which mountain range is Mont Blanc?", "What is the highest mountain in Japan?",
                   "On which continent are the Andes?"]),
    ("rivers", ["Which river flows through London?", "Which river flows through Paris?",
                "Which is the longest river in Africa?", "Which river flows through Vienna?",
                "Which great river flows through Brazil?"]),
    ("young animals", ["What is a baby kangaroo called?", "What is a young swan called?",
                       "What is a young horse called?", "What is a baby frog called?",
                       "What is a young cat called?"]),
    ("the Moon", ["Who first walked on the Moon?", "In which year did people first land on the Moon?",
                  "About how many days does the Moon take to go round Earth?",
                  "What do we call the Moon when it is fully lit?", "Does the Moon make its own light?"]),
    ("famous authors", ["Who wrote Romeo and Juliet?", "Who wrote Pride and Prejudice?",
                        "Who wrote the Harry Potter books?", "Who wrote Oliver Twist?",
                        "Who wrote The Hobbit?"]),
    ("the human skeleton", ["How many bones does an adult have, roughly?", "What is the skull for?",
                            "Which is the longest bone in the body?", "What do we call the bones of the spine?",
                            "Where is the kneecap?"]),
    ("colours", ["What colour do you get by mixing blue and yellow?", "What colour is a ripe banana?",
                 "Which colour is at the top of a rainbow?", "What colour do red and white make?",
                 "What colour is the sky on a clear day?"]),
    ("world languages", ["What is the main language of Brazil?", "What language is spoken in Mexico?",
                         "What is the main language of Austria?", "Which language uses the word bonjour?",
                         "In which country is Mandarin most widely spoken?"]),
    ("inventions", ["Who is known for inventing the telephone?", "What did the Wright brothers fly?",
                    "Who printed books with movable type in Europe?", "What does a compass point to?",
                    "What did Thomas Edison's best-known lamp use to glow?"]),
    ("the weather", ["What is frozen rain called?", "What do we call a very strong tropical storm?",
                     "What instrument measures temperature?", "What makes a rainbow appear?",
                     "What is the sound after lightning called?"]),
    ("dinosaurs", ["Which dinosaur had three horns on its face?", "Was T. rex a meat eater or a plant eater?",
                   "What do we call the study of fossils?", "Which long-necked dinosaur is famous for its size?",
                   "Did dinosaurs and humans live at the same time?"]),
    ("sport", ["How many players are on a football team on the pitch?", "In which sport is there a wicket?",
               "How often are the Summer Olympics held?", "In which sport do players use a shuttlecock?",
               "How many holes are on a standard golf course?"]),
    ("food from around the world", ["Which country is sushi from?", "Which country is paella from?",
                                    "Which country is famous for croissants?", "What is the main ingredient of guacamole?",
                                    "Which country is pizza from?"]),
    ("the calendar", ["How many days are in a leap year?", "Which month has the fewest days?",
                      "How many months have 31 days?", "What is the first month of the year?",
                      "How many weeks are in a year?"]),
    ("birds", ["Which bird is a symbol of peace?", "Which large bird cannot fly and lives in Australia?",
               "Which bird is known for copying speech?", "What do we call a group of geese on the ground?",
               "Which bird is famous for hooting at night?"]),
    ("the seasons", ["In which season do leaves fall?", "Which season comes after spring?",
                     "In which season is the shortest day?", "When is summer in Australia?",
                     "Which season is known for blossom?"]),
    ("shapes", ["How many sides does a hexagon have?", "How many corners does a cube have?",
                "What shape has three sides?", "What do we call a 3D round shape like a ball?",
                "How many sides does an octagon have?"]),
    ("trees", ["Which tree grows acorns?", "Which tree is used for maple syrup?",
               "Do evergreen trees lose all their leaves in winter?", "Which tree's leaf is on Canada's flag?",
               "What do we call a tree's yearly growth marks?"]),
    ("chemistry basics", ["What is the chemical symbol for water?", "Which gas do we breathe in to live?",
                          "What is the symbol for gold?", "At what Celsius temperature does water boil at sea level?",
                          "What is the symbol for iron?"]),
    ("famous buildings", ["In which city is the Eiffel Tower?", "In which country is the Taj Mahal?",
                          "In which city is the Colosseum?", "In which country are the Pyramids of Giza?",
                          "In which city is the Sydney Opera House?"]),
    ("music", ["How many lines are on a music stave?", "Who composed the Moonlight Sonata?",
               "What do we call a group of four singers?", "What does forte mean in music?",
               "Who composed The Four Seasons?"]),
    ("the solar system", ["What is at the centre of the solar system?", "Which planet is famous for a Great Red Spot?",
                          "Which planet is known for being tilted on its side?", "What lies between Mars and Jupiter?",
                          "Which planet is furthest from the Sun?"]),
    ("fruit", ["Which fruit is dried to make raisins?", "Which fruit is known as a citrus fruit and is yellow?",
               "Which fruit grows in bunches on a vine and makes wine?", "Which fruit has its seeds on the outside?",
               "Which tropical fruit has a crown of leaves?"]),
    ("the human senses", ["How many senses are usually listed?", "Which sense uses the nose?",
                          "Which sense uses the tongue?", "Which organ do we hear with?",
                          "Which sense uses the skin?"]),
    ("maps and compass points", ["Which direction is opposite north?", "Where does the sun rise?",
                                 "What do we call lines that run north to south on a globe?",
                                 "What is the imaginary line round the middle of Earth?",
                                 "Which direction is to the right of north on a compass?"]),
    ("famous scientists", ["Who described gravity after watching an apple fall?", "Who proposed the theory of relativity?",
                           "Who is known for the theory of evolution?", "Who won Nobel Prizes for work on radium?",
                           "Who first used a telescope to see Jupiter's moons?"]),
    ("the alphabet", ["How many letters are in the English alphabet?", "Which letter comes after Q?",
                      "Which is the last letter of the alphabet?", "How many vowels are in the alphabet?",
                      "Which letter comes before M?"]),
    ("units of measure", ["How many centimetres are in a metre?", "How many grams are in a kilogram?",
                          "How many minutes are in an hour?", "How many millilitres are in a litre?",
                          "How many seconds are in a minute?"]),
    ("islands", ["Which is the largest island in the world?", "Which country is made up of islands including Honshu?",
                 "On which island is the city of Palma?", "Which island lies south of mainland Australia?",
                 "Which island is home to the city of Dublin?"]),
    ("deserts", ["What is the largest hot desert?", "In which country is the Gobi desert mostly?",
                 "Which animal is called the ship of the desert?", "What do we call a green spot with water in a desert?",
                 "On which continent is the Atacama desert?"]),
    ("ancient Egypt", ["What were Egyptian kings called?", "What river ran through ancient Egypt?",
                       "What were the pyramids built as?", "What writing system did ancient Egyptians use?",
                       "What is a preserved body from ancient Egypt called?"]),
    ("the Romans", ["What language did the Romans speak?", "Which city was the centre of the Roman Empire?",
                    "What were Roman soldiers' groups called?", "Who was the first Roman emperor?",
                    "What wall did the Romans build across northern Britain?"]),
    ("flags", ["What colour is the circle on Japan's flag?", "How many stars are on the US flag?",
               "Which leaf is on Canada's flag?", "What colours are on the flag of Italy?",
               "Which country's flag is a red cross on white with a red square? (think of Switzerland)"]),
    ("board games", ["In which game is there a king, queen and bishop?", "How many squares are on a chessboard?",
                     "In which game do you buy streets and hotels?", "What game uses a board of letter tiles?",
                     "In which game do you climb ladders and slide down snakes?"]),
    ("the kitchen", ["What do we call a pan for frying?", "Which appliance keeps food cold?",
                     "What do you use to whisk eggs?", "What is a rolling pin used for?",
                     "What do we call a tool for draining pasta?"]),
]

LOGIC_NAMES = ["Anna", "Ben", "Clara", "David", "Ella", "Farid", "Grace", "Hugo", "Isla",
               "Jonas", "Kira", "Liam", "Maya", "Noah", "Olga", "Pedro", "Rosa", "Sami"]
LOGIC_CATS = [
    ("pet", "cat dog rabbit parrot"), ("drink", "tea coffee juice cocoa"),
    ("sport", "tennis swimming rowing hockey"), ("colour", "red blue green yellow"),
    ("instrument", "piano violin flute drum"), ("fruit", "apple pear plum mango"),
    ("season", "spring summer autumn winter"), ("flower", "rose tulip daisy lily"),
    ("board game", "chess draughts backgammon ludo"), ("sandwich", "cheese ham egg tuna"),
    ("ice cream", "vanilla chocolate strawberry mint"), ("school subject", "maths history art music"),
    ("cake", "sponge carrot lemon fruit"), ("vegetable", "carrot pea leek onion"),
    ("bird", "robin owl swan heron"), ("tree", "oak beech birch willow"),
    ("dance", "waltz tango salsa ballet"), ("film type", "comedy western musical cartoon"),
    ("breakfast", "toast porridge cereal pancakes"), ("hobby", "knitting painting gardening fishing"),
    ("holiday spot", "beach mountains city lake"), ("shoe", "boots sandals trainers slippers"),
    ("hat", "beret cap bowler beanie"), ("soup", "tomato leek pea mushroom"),
    ("bread", "rye sourdough brioche baguette"), ("cheese", "cheddar brie feta gouda"),
    ("gemstone", "ruby emerald sapphire pearl"), ("planet", "Mars Venus Saturn Jupiter"),
    ("sea animal", "seal crab whale dolphin"), ("weather", "sunshine snow rain fog"),
    ("toy", "kite yoyo puzzle robot"), ("vehicle", "bus train tram ferry"),
    ("card game", "snap rummy whist patience"), ("music style", "jazz folk rock blues"),
    ("snack", "crisps popcorn nuts olives"), ("biscuit", "shortbread ginger digestive wafer"),
    ("herb", "basil mint thyme parsley"), ("nut", "almond walnut hazelnut cashew"),
    ("insect", "bee ant moth beetle"), ("pasta", "penne spaghetti fusilli lasagne"),
]
LOGIC_CATS = [(c, items.split()) for c, items in LOGIC_CATS]


# ------------------------------------------------------------------------- generators

def _rng(seed: int, family: str) -> random.Random:
    return T011._rng(seed, family)   # the same seeding as experiment 011


def _vowels(w: str) -> int:
    return sum(ch in "aeiou" for ch in w.lower())


def _scramble(w: str, rng: random.Random) -> str:
    for _ in range(50):
        s = "".join(rng.sample(w, len(w)))
        if s != w:
            return s
    raise ValueError(w)


def _messy_recipe(steps: list[str], rng: random.Random) -> str:
    order = list(range(len(steps)))
    while order == sorted(order):
        rng.shuffle(order)
    parts = [steps[order[0]]] + [rng.choice(RECIPE_JOINS) + steps[i] for i in order[1:]]
    note = "" if order[0] == 0 else f" (but {steps[0]} first, before everything else)"
    return ("ok so " + "".join(parts) + note).lower()


def _price_line(rng, lab, base):
    price = max(3, int(round(base * rng.uniform(0.6, 1.6))))
    return (f"Option {lab}: costs £{price}, rated {rng.randint(30, 49) / 10:.1f} out of 5 by buyers, "
            f"comes with a {rng.randint(1, 5)}-year guarantee.")


def _bug_instance(rng, spec, variant):
    code_t, fn, ex, _variants = spec
    phrase, name = variant
    code = code_t.format(f=name)
    args = ex(rng)
    call = f"{name}({', '.join(repr(a) for a in args)})"
    return {"brief": f"Find the bug in five lines that {phrase}.",
            "prompt": f"Find the bug in these five lines of Python and say how to fix it. For example, "
                      f"{call} should return {fn(*args)!r}.\n\n```python\n{code}\n```",
            "check": {"name": name, "code": code, "args": list(args)}}


def _snippet_instance(rng, spec, k):
    tmpl, phrases, things = spec
    n1, n2, n3 = rng.sample(SNIPPET_NAMES, 3)
    var = re.sub(r"\W+", "_", things[k].split()[-1]).lower()
    code = tmpl.format(v=var, a=rng.randint(1, 30), b=rng.randint(1, 30), c=rng.randint(1, 30),
                       d=rng.randint(1, 30), w=rng.choice(SNIPPET_WORDS), n=rng.randint(4, 12),
                       big=rng.choice([20, 50, 100, 200, 500, 1000]), n1=n1, n2=n2, n3=n3,
                       k=rng.randint(3, 7))
    return {"brief": "Explain a short Python snippet that " + phrases[0].format(t=things[k]) + ".",
            "prompt": "Explain what this short Python snippet does and what it prints:\n\n"
                      f"```python\n{code}\n```",
            "check": {}}


def _logic_instance(rng, cat, items):
    people = rng.sample(LOGIC_NAMES, 3)
    things = rng.sample(items, 3)
    sol = dict(zip(people, things))
    a, b, c = rng.sample(people, 3)
    not_a = [sol[b], sol[c]]
    rng.shuffle(not_a)
    lst = sorted(things)
    text = (f"Three friends, {people[0]}, {people[1]} and {people[2]}, each have a different "
            f"favourite {cat}: {lst[0]}, {lst[1]} or {lst[2]}. {a}'s favourite is neither {not_a[0]} "
            f"nor {not_a[1]}. {b}'s favourite is not {sol[c]}. What is each person's favourite {cat}?")
    return {"brief": f"Solve a logic puzzle about three friends' favourite {cat}.",
            "prompt": "Solve this small logic puzzle:\n\n" + text, "check": {"solution": sol}}


def _list_instances(rng, n, items, make):
    """One instance per item of ``items`` (shuffled with the family's seed)."""
    if len(items) < n:
        raise ValueError(f"only {len(items)} items for {n} instances")
    return [make(x) for x in rng.sample(items, n)]


def _new_instances(family: str, n: int, seed: int) -> list[dict]:
    rng = _rng(seed, family)
    if family == "acrostic":
        out = _list_instances(rng, n, [w for w in WORDS10 if len(w) == 10], lambda w: {
            "brief": f"Write an acrostic poem on the 10-letter word {w}.",
            "prompt": f"Write an acrostic poem on the word {w}: ten lines, each starting with the "
                      f"next letter of the word.", "check": {"word": w}})
    elif family == "couplets":
        out = _list_instances(rng, n, RHYMES, lambda w: {
            "brief": f"Write six rhyming couplets that all use the rhyme of \"{w}\".",
            "prompt": f"Write six rhyming couplets in which every line ends on the same rhyme as "
                      f"\"{w}\". Number the couplets 1 to 6.", "check": {}})
    elif family == "fixedwords":
        def make(topic):
            ws = rng.sample([w for w in STORY_WORDS if w not in topic], 5)   # none named in the brief
            return {"brief": f"Write a 50-word story about {topic} using five given words.",
                    "prompt": f"Write a story of exactly 50 words about {topic} that uses all five of "
                              f"these words: {', '.join(ws)}.", "check": {"words": ws}}
        out = _list_instances(rng, n, STORY_TOPICS, make)
    elif family == "recipe":
        out = _list_instances(rng, n, RECIPES, lambda d: {
            "brief": f"Tidy a messy recipe for {d[0]} into numbered steps.",
            "prompt": f"Tidy this recipe for {d[0]} into clear numbered steps, in a sensible order:"
                      f"\n\n{_messy_recipe(d[1], rng)}", "check": {"n_steps": len(d[1])}})
    elif family == "booksort":
        genres = sorted(BOOK_TITLES)

        def make(src):
            gs = rng.sample(genres, 5)
            titles = [t for g in gs for t in rng.sample(BOOK_TITLES[g], 2)]
            rng.shuffle(titles)
            return {"brief": f"Sort ten book titles from {src} into genres.",
                    "prompt": "Sort these ten book titles into genres (for example "
                              + ", ".join(genres) + "):\n\n" + "\n".join(f"- {t}" for t in titles),
                    "check": {"titles": titles}}
        out = _list_instances(rng, n, BOOK_SOURCES, make)
    elif family == "schedule":
        def make(who):
            ts = rng.sample(DAY_TASKS, 8)
            return {"brief": f"Put eight Saturday tasks for {who} in a sensible order.",
                    "prompt": f"Here are eight tasks for {who} on Saturday. Put them in a sensible "
                              f"order, as a numbered list:\n\n" + "\n".join(f"- {t}" for t in ts),
                    "check": {"keys": [" ".join(t.split()[:2]) for t in ts]}}
        out = _list_instances(rng, n, SCHEDULE_FOR, make)
    elif family == "thanks":
        out = _list_instances(rng, n, [(a, b) for a in THANK_WHO for b in THANK_FOR], lambda x: {
            "brief": f"Write a thank-you note to {x[0]} {x[1]}.",
            "prompt": f"Write a short thank-you note to {x[0]} {x[1]}. Keep it under 100 words.",
            "check": {}})
    elif family == "cheer":
        out = _list_instances(rng, n, CHEER, lambda s: {
            "brief": f"Write a message to cheer up a friend {s}.",
            "prompt": f"Write a message to cheer up a friend {s}. Keep it under 100 words.",
            "check": {}})
    elif family == "feedback":
        def make(x):
            kind_t, subjects, s1, s2, s3 = DRAFTS[x[0]]
            s = subjects[x[1]]
            fill = {"s": s, "S": s[0].upper() + s[1:]}
            draft = " ".join(rng.choice(slot).format(**fill) for slot in (s1, s2, s3))
            kind = kind_t.format(**fill)
            return {"brief": f"Give kind feedback on a draft of {kind}.",
                    "prompt": f"Give kind, helpful feedback on this short draft of {kind}:\n\n{draft}",
                    "check": {}}
        out = _list_instances(rng, n, [(k, j) for k in range(len(DRAFTS)) for j in range(5)], make)
    elif family == "flaw":
        out = _list_instances(rng, n, FLAWS, lambda x: {
            "brief": f"Find the flaw in a short argument about {x[0]}.",
            "prompt": "Find the flaw in this short argument and explain it in a few sentences:"
                      f"\n\n{x[1]}", "check": {}})
    elif family == "compare":
        def make(x):
            item, base = x
            return {"brief": f"Compare two options for {item} and recommend one.",
                    "prompt": f"Compare these two options for {item} and recommend one.\n\n"
                              + "\n".join(_price_line(rng, lab, base) for lab in "AB"), "check": {}}
        out = _list_instances(rng, n, PURCHASES, make)
    elif family == "estimate":
        out = _list_instances(rng, n, ESTIMATES, lambda q: {
            "brief": f"Estimate, with reasoning, {q}.",
            "prompt": f"Estimate, with reasoning, {q}. Show the steps of your estimate.", "check": {}})
    elif family == "daytrip":
        out = _list_instances(rng, n, [(p, w) for p in DAYTRIP_PLACES for w in DAYTRIP_WHO], lambda x: {
            "brief": f"Plan a day trip to {x[0]} for {x[1]}.",
            "prompt": f"Plan a day trip to {x[0]} for {x[1]}. Give a plan from morning to evening.",
            "check": {}})
    elif family == "dinners":
        out = _list_instances(rng, n, [(w, r) for w in DINNER_WHO for r in DINNER_RULE], lambda x: {
            "brief": f"Suggest a week of dinners for {x[0]}, {x[1]}.",
            "prompt": f"Suggest a week of dinners for {x[0]}, {x[1]}. Give one dinner per day, "
                      f"Monday to Sunday.", "check": {}})
    elif family == "household":
        out = _list_instances(rng, n, HOUSEHOLD, lambda p: {
            "brief": f"Advise on a small household problem: {p}.",
            "prompt": f"Give practical advice on a small household problem: {p}.", "check": {}})
    elif family == "function":
        out = _list_instances(rng, n, FUNCTIONS, lambda t: {
            "brief": f"Write a Python function that {t}.",
            "prompt": f"Write a small Python function that {t}. Give only the code.", "check": {}})
    elif family == "codeexplain":
        out = _list_instances(rng, n, [(s, k) for s in SNIPPETS for k in range(4)],
                              lambda x: _snippet_instance(rng, x[0], x[1]))
    elif family == "bugfix":
        out = _list_instances(rng, n, [(s, v) for s in BUGS for v in s[3]],
                              lambda x: _bug_instance(rng, x[0], x[1]))
    elif family == "animal":
        out = _list_instances(rng, n, ANIMALS, lambda a: {
            "brief": f"List five interesting facts about {a}.",
            "prompt": f"List five interesting facts about {a}. Give one fact per line.", "check": {}})
    elif family == "define":
        def make(x):
            theme, words = x
            ws = rng.sample(words, 5)
            return {"brief": f"Define five everyday words to do with {theme}.",
                    "prompt": f"Give a short definition of each of these five words: {', '.join(ws)}.",
                    "check": {"words": ws}}
        out = _list_instances(rng, n, THEMES, make)
    elif family == "quiz":
        out = _list_instances(rng, n, QUIZ, lambda x: {
            "brief": f"Answer five general-knowledge questions about {x[0]}.",
            "prompt": "Answer these five general-knowledge questions, one answer per line:\n\n"
                      + "\n".join(f"{i + 1}. {q}" for i, q in enumerate(x[1])), "check": {"n": 5}})
    elif family == "vowels":
        def make(x):
            theme, words = x
            ws = rng.sample(words, 10)
            return {"brief": f"Count the vowels in ten words to do with {theme}.",
                    "prompt": "Count the vowels (a, e, i, o, u) in each of these ten words. Give one "
                              "word per line with its count:\n\n" + ", ".join(ws),
                    "check": {"counts": {w: _vowels(w) for w in ws}}}
        out = _list_instances(rng, n, THEMES, make)
    elif family == "anagram":
        def make(x):
            theme, words = x
            ws = rng.sample([w for w in words if len(w) >= 4], 5)
            return {"brief": f"Unscramble five anagrams of words to do with {theme}.",
                    "prompt": f"Unscramble these five anagrams. Each is a word to do with {theme}:"
                              f"\n\n" + "\n".join(f"{i + 1}. {_scramble(w, rng)}" for i, w in enumerate(ws)),
                    "check": {"words": ws}}
        out = _list_instances(rng, n, THEMES, make)
    elif family == "logic":
        out = _list_instances(rng, n, LOGIC_CATS, lambda x: _logic_instance(rng, x[0], x[1]))
    else:
        raise KeyError(family)
    if len({x["prompt"] for x in out}) != n or len({x["brief"] for x in out}) != n:
        raise ValueError(f"{family}: instances or briefs are not all different")
    return out


def instances(family: str, n: int, seed: int) -> list[dict]:
    """``n`` different instances of ``family`` (fixed by ``seed``); experiment 011's
    generator for its 12 families."""
    if family in OLD_FAMILIES:
        return T011.instances(family, n, seed)
    return _new_instances(family, n, seed)


def all_instances(n: int, seed: int, families: list[str] | None = None) -> dict[str, list[dict]]:
    return {f: instances(f, n, seed) for f in (families or FAMILIES)}


# ------------------------------------------------------------------------- checks (S0)

DISCLAIMER = re.compile(r"\b(as an ai|i'?m just an ai|i am an ai|i don'?t have (personal|feelings)|"
                        r"i cannot browse|please consult)\b", re.I)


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
        return (sum(len(l.split()) >= 3 for l in lines) >= 12, "fewer than 12 verse lines")
    if family == "fixedwords":
        ok = all(re.search(rf"\b{re.escape(w)}", low) for w in c["words"]) and 35 <= words <= 75
        return ok, "a word is missing or the length is far from 50 words"
    if family == "recipe":
        return (sum(bool(re.match(r"\d+[.):]", l)) for l in lines) >= c["n_steps"],
                "fewer numbered steps than the recipe has")
    if family == "booksort":
        return (all(t.lower() in low for t in c["titles"]), "a title is missing")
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
    if family == "animal":
        return (len(lines) >= 5, "fewer than 5 lines")
    if family == "define":
        return (all(re.search(rf"\b{re.escape(w)}\b", low) for w in c["words"]), "a word is missing")
    if family == "quiz":
        return (len(lines) >= c["n"], "fewer than 5 answers")
    if family == "vowels":
        for w, k in c["counts"].items():
            hit = [l for l in lines if re.search(rf"\b{w}\b", l.lower())]
            if not any(k in T011._ints(l) for l in hit):
                return False, f"no correct count for {w}"
        return True, ""
    if family == "anagram":
        return (all(re.search(rf"\b{w}\b", low) for w in c["words"]), "an answer is missing")
    if family == "logic":
        segs = re.split(r"[\n.;]", low)
        for p, t in c["solution"].items():
            if not any(p.lower() in s and re.search(rf"\b{t.lower()}\b", s) for s in segs):
                return False, f"no answer for {p}"
        return True, ""
    raise KeyError(family)
