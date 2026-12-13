"""
AksharaMitra (అక్షరమిత్ర) – Distinct Class-Wise Content Across All 14 Classes
===============================================================================
Provides 100% distinct, non-overlapping content for every class:
  Pre-Primary, Nursery, LKG, UKG, Class 1 .. Class 10
Across:
  - Class Dashboards & Stage Profiles
  - Stories (2 Telugu + 2 English per class = 56 distinct multi-page stories)
  - Rhymes & Padyalu (2 Telugu + 2 English per class = 56 distinct tracks)
  - Letters, Aksharamala, Phonics & Grammar Focus per class
  - Spelling Studio Words (12 Telugu + 12 English per class = 336 distinct words)
"""
from __future__ import annotations

from typing import Any, Dict, List

ALL_CLASSES: List[str] = [
    "Pre-Primary",
    "Nursery",
    "LKG",
    "UKG",
    "Class 1",
    "Class 2",
    "Class 3",
    "Class 4",
    "Class 5",
    "Class 6",
    "Class 7",
    "Class 8",
    "Class 9",
    "Class 10",
]

CLASS_GROUPS = [
    {
        "group_key": "early_years",
        "title": "Early Years (Play & Foundations)",
        "subtitle": "Gentle letters, rhymes, picture stories, first words & basic reading",
        "accent": "#f59e0b",
        "bg": "#fefce8",
        "classes": ["Pre-Primary", "Nursery", "LKG", "UKG"],
    },
    {
        "group_key": "primary",
        "title": "Primary School (Classes 1 – 5)",
        "subtitle": "Guninthalu, phonics blending, 80+ reading passages per class & spelling",
        "accent": "#0099e5",
        "bg": "#f0f9ff",
        "classes": ["Class 1", "Class 2", "Class 3", "Class 4", "Class 5"],
    },
    {
        "group_key": "scholar",
        "title": "Middle & High School (Classes 6 – 10)",
        "subtitle": "Fluency mastery, Telugu Padyalu, academic spelling, prose & analysis",
        "accent": "#7c3aed",
        "bg": "#f5f3ff",
        "classes": ["Class 6", "Class 7", "Class 8", "Class 9", "Class 10"],
    },
]


def _dashboard_modules_for_stage(stage: str, cls: str) -> List[Dict[str, str]]:
    if stage == "early_years":
        return [
            {"screen": "akshara_phonics_lab", "icon": "🔤", "title": f"{cls} Letters & Sounds", "desc": "Tap & hear Telugu & English letters with Sushma", "color": "#ec4899"},
            {"screen": "stories_world", "icon": "📚", "title": f"{cls} Picture Stories", "desc": "4 exclusive visual stories narrated by Hema", "color": "#f59e0b"},
            {"screen": "music_rhymes", "icon": "🎵", "title": f"{cls} Fun Rhymes", "desc": "Class rhymes & songs with Chirag's spoken intro", "color": "#06b6d4"},
            {"screen": "spelling_practice", "icon": "✏️", "title": f"{cls} First Spelling", "desc": "Tap tiles or spell easy class words with audio", "color": "#10b981"},
            {"screen": "reading_topics", "icon": "📖", "title": f"{cls} Reading Topics", "desc": "Short, joyful class sentences to read aloud", "color": "#6366f1"},
            {"screen": "reading_assessment", "icon": "🎙️", "title": "Listen & Repeat", "desc": "Hear Manideep read and practice speaking aloud", "color": "#ef4444"},
        ]
    if stage == "primary":
        return [
            {"screen": "reading_topics", "icon": "📖", "title": f"{cls} Reading Topics", "desc": "80+ class reading passages ready in 1 click", "color": "#0099e5"},
            {"screen": "reading_assessment", "icon": "🎙️", "title": "Read & Speak Coach", "desc": "Instant Manideep narration + live mic check", "color": "#ef4444"},
            {"screen": "spelling_practice", "icon": "✏️", "title": f"{cls} Spelling Studio", "desc": "24 class Telugu & English words with hints", "color": "#10b981"},
            {"screen": "stories_world", "icon": "📚", "title": f"{cls} Story World", "desc": "Unique moral stories for your class (Hema)", "color": "#f59e0b"},
            {"screen": "music_rhymes", "icon": "🎵", "title": f"{cls} Rhymes & Songs", "desc": "Age-matched songs & poetry with Chirag", "color": "#8b5cf6"},
            {"screen": "akshara_phonics_lab", "icon": "🔤", "title": f"{cls} Letters & Phonics", "desc": "Guninthalu, Ottulu & phonics blending (Sushma)", "color": "#ec4899"},
        ]
    return [
        {"screen": "reading_topics", "icon": "📖", "title": f"{cls} Curriculum Topics", "desc": "80+ prose, science & literature topics", "color": "#1d4ed8"},
        {"screen": "reading_assessment", "icon": "🎙️", "title": "Fluency & Speech Lab", "desc": "Instant Manideep passage model & WPM check", "color": "#0d9488"},
        {"screen": "spelling_practice", "icon": "✏️", "title": f"{cls} Academic Spelling", "desc": "24 class vocabulary & spelling drills", "color": "#7c3aed"},
        {"screen": "stories_world", "icon": "📚", "title": f"{cls} Literary Stories", "desc": "4 thoughtful Telugu & English stories (Hema)", "color": "#d97706"},
        {"screen": "music_rhymes", "icon": "🪔", "title": f"{cls} Padyalu & Poetry", "desc": "Classical Telugu Padyalu & English verse (Chirag)", "color": "#0284c7"},
        {"screen": "akshara_phonics_lab", "icon": "🧩", "title": "Grammar & Pronunciation", "desc": "Sandhulu, Samasaalu & complex word speech", "color": "#db2777"},
    ]


_CLASS_META: Dict[str, Dict[str, Any]] = {
    "Pre-Primary": {"stage": "early_years", "age": "2.5 – 3.5 Years", "focus": "First Vowels (అ–ఎ), A–H Sounds & Baby Rhymes", "wpm_en": 15, "wpm_te": 10},
    "Nursery":     {"stage": "early_years", "age": "3.5 – 4.5 Years", "focus": "Full Achulu (అ–అః), A–M Letters & Short Picture Stories", "wpm_en": 18, "wpm_te": 12},
    "LKG":         {"stage": "early_years", "age": "4 – 5 Years",     "focus": "Achulu + Hallulu (క–న), Full A–Z & Action Rhymes", "wpm_en": 22, "wpm_te": 15},
    "UKG":         {"stage": "early_years", "age": "5 – 6 Years",     "focus": "Full Hallulu, Two-Letter Words & CVC Phonics Blending", "wpm_en": 28, "wpm_te": 18},
    "Class 1":     {"stage": "primary",     "age": "6 – 7 Years",     "focus": "Telugu Guninthalu, Digraphs & 2-Sentence Passages", "wpm_en": 35, "wpm_te": 22},
    "Class 2":     {"stage": "primary",     "age": "7 – 8 Years",     "focus": "Telugu Ottulu, Consonant Blends & Short Moral Stories", "wpm_en": 45, "wpm_te": 28},
    "Class 3":     {"stage": "primary",     "age": "8 – 9 Years",     "focus": "Prana Pairs, Multi-Syllable Words & Reading Expression", "wpm_en": 55, "wpm_te": 34},
    "Class 4":     {"stage": "primary",     "age": "9 – 10 Years",    "focus": "Samyuktaksharalu, Idioms & Bilingual Fluency", "wpm_en": 65, "wpm_te": 40},
    "Class 5":     {"stage": "primary",     "age": "10 – 11 Years",   "focus": "Sandhulu Basics, Academic Vocabulary & Paragraph Reading", "wpm_en": 75, "wpm_te": 46},
    "Class 6":     {"stage": "scholar",     "age": "11 – 12 Years",   "focus": "Telugu Sandhulu, Padyalu & Analytical Reading", "wpm_en": 85, "wpm_te": 52},
    "Class 7":     {"stage": "scholar",     "age": "12 – 13 Years",   "focus": "Samasaalu, Heritage Literature & Expressive Pace", "wpm_en": 95, "wpm_te": 58},
    "Class 8":     {"stage": "scholar",     "age": "13 – 14 Years",   "focus": "Scientific Prose, Alankaras & Critical Comprehension", "wpm_en": 105, "wpm_te": 64},
    "Class 9":     {"stage": "scholar",     "age": "14 – 15 Years",   "focus": "Advanced Rhetoric, Classical Poetry & Debate Reading", "wpm_en": 115, "wpm_te": 70},
    "Class 10":    {"stage": "scholar",     "age": "15 – 16 Years",   "focus": "Board-Level Telugu & English Fluency Mastery", "wpm_en": 125, "wpm_te": 76},
}


def get_class_profile(class_level: str) -> Dict[str, Any]:
    cls = class_level if class_level in _CLASS_META else "Class 4"
    m = dict(_CLASS_META[cls])
    m["class_level"] = cls
    m["is_young"] = m["stage"] != "scholar"
    m["dashboard_modules"] = _dashboard_modules_for_stage(m["stage"], cls)
    return m


# ==============================================================================
# LETTERS, PHONICS & GRAMMAR SYLLABUS BY CLASS
# ==============================================================================
def get_letters_config_for_class(class_level: str) -> Dict[str, Any]:
    cls = class_level if class_level in _CLASS_META else "Class 4"
    configs = {
        "Pre-Primary": {
            "title": "Pre-Primary Letter First Steps (అ–ఎ & A–H)",
            "subtitle": "Gentle introduction to the first 8 Telugu Achulu and English letters A to H with Sushma.",
            "achulu_slice": (0, 8), "hallulu_slice": (0, 0), "en_slice": (0, 8),
            "show_guninthalu": False, "show_ottulu": False, "show_blending": False, "show_grammar": False,
        },
        "Nursery": {
            "title": "Nursery Achulu & A–M Explorer (అ–అః & A–M)",
            "subtitle": "Learn all 16 Telugu Achulu vowels and English letters A through M with word pictures.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 6), "en_slice": (0, 13),
            "show_guninthalu": False, "show_ottulu": False, "show_blending": False, "show_grammar": False,
        },
        "LKG": {
            "title": "LKG Telugu Consonants & Full A–Z Studio",
            "subtitle": "Practice Telugu Achulu, Hallulu (క–న), and all 26 English Alphabet sounds.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 18), "en_slice": (0, 26),
            "show_guninthalu": False, "show_ottulu": False, "show_blending": True, "show_grammar": False,
        },
        "UKG": {
            "title": "UKG Complete Aksharamala & CVC Blending Lab",
            "subtitle": "Master all 36 Hallulu (క–క్ష), two-letter Telugu words, and English CVC word blending.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": False, "show_blending": True, "show_grammar": False,
        },
        "Class 1": {
            "title": "Class 1 Guninthalu & English Digraphs Studio",
            "subtitle": "Build 15-step Guninthalu charts and decode English digraph sounds (sh, ch, th, wh).",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": False, "show_blending": True, "show_grammar": False,
        },
        "Class 2": {
            "title": "Class 2 Ottulu & Word Decoding Studio",
            "subtitle": "Practice Telugu Vattulu/Ottulu, consonant clusters, and syllable segmentation.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": True, "show_blending": True, "show_grammar": False,
        },
    }
    if cls in configs:
        return configs[cls]
    if cls in ("Class 3", "Class 4", "Class 5"):
        return {
            "title": f"{cls} Samyuktaksharalu, Prana Pairs & Phonics Mastery",
            "subtitle": "Compare Alpaprana vs Mahaprana consonants, decode multi-syllable words, and coach pronunciation.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": True, "show_blending": True, "show_grammar": True,
        }
    return {
        "title": f"{cls} Sandhulu, Samasaalu & Pronunciation Lab",
        "subtitle": "Explore classical Telugu Sandhulu, Samasaalu, Proverbs, and complex academic English articulation.",
        "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
        "show_guninthalu": True, "show_ottulu": True, "show_blending": True, "show_grammar": True,
    }


# ==============================================================================
# 56 DISTINCT STORIES (14 CLASSES x 4 STORIES = 2 TELUGU + 2 ENGLISH EACH)
# Format per spec tuple: (te_title, te_pages[(txt, vocab)], te_moral, te_q,
#                        en_title, en_pages[(txt, vocab)], en_moral, en_q)
# ==============================================================================
def _make_story_svg(emoji: str, bg1: str, bg2: str, title: str) -> str:
    return (
        f'<div style="background:linear-gradient(135deg,{bg1},{bg2});border-radius:18px;padding:28px 18px;'
        f'text-align:center;border:3px solid #ffffff;box-shadow:0 8px 20px rgba(15,23,42,0.08);">'
        f'<div style="font-size:4.2rem;line-height:1.1;">{emoji}</div>'
        f'<div style="font-weight:800;color:#1e3a8a;font-size:1.05rem;margin-top:10px;">{title}</div>'
        f'</div>'
    )


_CLASS_STORY_SPECS: Dict[str, List[Dict[str, Any]]] = {
    "Pre-Primary": [
        {
            "lang": "Telugu", "title": "చిట్టి బాతు పిల్ల", "emoji": "🐥", "cat": "Folk Tales",
            "pages": [("పసుపు రంగు బాతు పిల్ల నీటిలో ఆడుతోంది.", "బాతు (Duck)"), ("అమ్మ బాతుతో కలిసి చిట్టి బాతు పాట పాడింది.", "అమ్మ (Mother)"), ("సాయంత్రం గూటికి చేరి హాయిగా నిద్రపోయింది.", "గూడు (Nest)")],
            "moral": "అమ్మతో కలిసి ఉంటే భయం ఉండదు.",
            "q": ("బాతు పిల్ల ఎక్కడ ఆడుతోంది?", ["నీటిలో", "అడవిలో", "బస్సులో"], "నీటిలో"),
        },
        {
            "lang": "Telugu", "title": "ఎర్రని ఆపిల్ పండు", "emoji": "🍎", "cat": "Moral Stories",
            "pages": [("చిన్నారి రవికి ఎర్రని ఆపిల్ పండు దొరికింది.", "ఎర్రని (Red)"), ("రవి తన చెల్లికి సగం పండు ప్రేమగా ఇచ్చాడు.", "పంచుకోవడం (Sharing)"), ("ఇద్దరూ ఆనందంగా నవ్వుతూ పండు తిన్నారు.", "ఆనందం (Joy)")],
            "moral": "మన దగ్గర ఉన్నది ఇతరులతో పంచుకోవాలి.",
            "q": ("రవి పండు ఎవరికి ఇచ్చాడు?", ["చెల్లికి", "కాకికి", "కోతికి"], "చెల్లికి"),
        },
        {
            "lang": "English", "title": "Pip the Tiny Puppy", "emoji": "🐶", "cat": "Moral Stories",
            "pages": [("Pip is a happy little brown puppy.", "Puppy: baby dog"), ("Pip wags his tail when he sees a red ball.", "Tail: wagging back part"), ("Pip drinks milk and naps in his warm bed.", "Nap: short sleep")],
            "moral": "Kind care keeps every little pet happy.",
            "q": ("What color ball does Pip see?", ["Red", "Blue", "Black"], "Red"),
        },
        {
            "lang": "English", "title": "The Yellow Sun Smiles", "emoji": "☀️", "cat": "Folk Tales",
            "pages": [("Good morning! The bright sun wakes up.", "Bright: full of light"), ("Little flowers open their petals to say hello.", "Petals: flower leaves"), ("Birds sing sweet songs in the green tree.", "Sweet: lovely")],
            "moral": "A cheerful morning brings energy all day.",
            "q": ("Who wakes up in the morning?", ["The sun", "The moon", "A star"], "The sun"),
        },
    ],
    "Nursery": [
        {
            "lang": "Telugu", "title": "కుందేలు మరియు క్యారెట్", "emoji": "🐰", "cat": "Folk Tales",
            "pages": [("తెల్లని కుందేలు తోటలో గంతులు వేసింది.", "కుందేలు (Rabbit)"), ("దానికి మట్టిలో తాజా క్యారెట్ కనిపించింది.", "తాజా (Fresh)"), ("నేస్తాలతో కలిసి తిని సంతోషించింది.", "నేస్తాలు (Friends)")],
            "moral": "స్నేహితులతో పంచుకుని తింటే రుచి పెరుగుతుంది.",
            "q": ("కుందేలు రంగు ఏమిటి?", ["తెలుపు", "నలుపు", "నీలం"], "తెలుపు"),
        },
        {
            "lang": "Telugu", "title": "రంగుల బెలూన్", "emoji": "🎈", "cat": "Moral Stories",
            "pages": [("సీత చేతిలో అందమైన నీలి బెలూన్ ఉంది.", "బెలూన్ (Balloon)"), ("గాలికి బెలూన్ ఆకాశంలో పైకి ఎగిరింది.", "ఆకాశం (Sky)"), ("తమ్ముడు కొత్త నక్షత్రం గీసి సీతకు ఇచ్చాడు.", "నక్షత్రం (Star)")],
            "moral": "ఒకరు బాధలో ఉన్నప్పుడు ఓదార్చాలి.",
            "q": ("బెలూన్ ఎక్కడికి ఎగిరింది?", ["ఆకాశంలోకి", "నీటిలోకి", "ఇంట్లోకి"], "ఆకాశంలోకి"),
        },
        {
            "lang": "English", "title": "Mimi Cat's Milk Bowl", "emoji": "🐱", "cat": "Moral Stories",
            "pages": [("Mimi the white cat walks softly on four paws.", "Paws: animal feet"), ("She hears a tiny mouse squeaking near the bowl.", "Squeak: small sound"), ("Mimi shares a crumb and becomes its friend.", "Crumb: tiny piece")],
            "moral": "Gentleness turns strangers into friends.",
            "q": ("Who does Mimi share with?", ["A tiny mouse", "A lion", "A bear"], "A tiny mouse"),
        },
        {
            "lang": "English", "title": "Blue Kite in the Breeze", "emoji": "🪁", "cat": "Folk Tales",
            "pages": [("Aarav holds his new blue kite on the grass.", "Breeze: soft wind"), ("The wind lifts the kite higher and higher!", "Lifts: raises up"), ("Aarav claps and laughs with his sister.", "Claps: hits hands together")],
            "moral": "Play outdoors with joy and safety.",
            "q": ("What lifts the kite high?", ["The wind", "The rain", "A car"], "The wind"),
        },
    ],
    "LKG": [
        {
            "lang": "Telugu", "title": "చిన్ని చీమ కష్టం", "emoji": "🐜", "cat": "Moral Stories",
            "pages": [("ఒక చిన్న చీమ చక్కెర రేణువును మోసుకెళ్తోంది.", "చీమ (Ant)"), ("దారిలో బరువు ఎక్కువై ఆగిపోయింది.", "బరువు (Weight)"), ("మిగిలిన చీమలు వచ్చి కలిసి మోసాయి.", "ఐకమత్యం (Unity)")],
            "moral": "కలిసి పనిచేస్తే ఎంత పెద్ద పనైనా సులభం అవుతుంది.",
            "q": ("చీమలకు సహాయం చేసింది ఎవరు?", ["మిగిలిన చీమలు", "పిల్లి", "కుక్క"], "మిగిలిన చీమలు"),
        },
        {
            "lang": "Telugu", "title": "వర్షపు చుక్క ప్రయాణం", "emoji": "🌧️", "cat": "Folk Tales",
            "pages": [("నల్లని మేఘం నుండి చిన్ని వాన చుక్క జారింది.", "మేఘం (Cloud)"), ("అది ఆకుపై పడి ముత్యంలా మెరిసింది.", "ముత్యం (Pearl)"), ("భూమి లోపలికి వెళ్లి మొక్కను పెంచింది.", "మొక్క (Plant)")],
            "moral": "ప్రతి చిన్ని నీటి చుక్క ప్రకృతికి ప్రాణం.",
            "q": ("వాన చుక్క దేనిపై మెరిసింది?", ["ఆకుపై", "రాతిపై", "ఇసుకపై"], "ఆకుపై"),
        },
        {
            "lang": "English", "title": "The Little Red Boat", "emoji": "⛵", "cat": "Folk Tales",
            "pages": [("Rani folds a crisp paper boat during rain.", "Fold: bend neatly"), ("She floats it gently in a clear puddle.", "Puddle: small pool of rain"), ("The little boat sails happily under the green leaf.", "Sail: move smoothly on water")],
            "moral": "Simple creativity brings wonderful happiness.",
            "q": ("What does Rani make her boat from?", ["Paper", "Wood", "Stone"], "Paper"),
        },
        {
            "lang": "English", "title": "Toby the Polite Teddy", "emoji": "🧸", "cat": "Moral Stories",
            "pages": [("Toby says 'Please' when he asks for crayons.", "Polite: kind and respectful"), ("He says 'Thank you' when friends share toys.", "Share: give a turn"), ("Everyone loves sitting beside kind Toby.", "Kind: caring")],
            "moral": "Magic words like Please and Thank you spread smiles.",
            "q": ("What does Toby say when friends share?", ["Thank you", "No", "Stop"], "Thank you"),
        },
    ],
    "UKG": [
        {
            "lang": "Telugu", "title": "తెలివైన కోడిపుంజు", "emoji": "🐓", "cat": "Panchatantra",
            "pages": [("ఉదయాన్నే కోడిపుంజు కూత వేసి అందరినీ లేపింది.", "కూత (Crow sound)"), ("నక్క దగ్గరకు వచ్చి మాయమాటలు చెప్పింది.", "మాయమాటలు (Tricky words)"), ("చెట్టుపైకి ఎగిరి కోడిపుంజు తనను కాపాడుకుంది.", "తెలివి (Cleverness)")],
            "moral": "తెలివిగా ఆలోచిస్తే ఆపద నుండి తప్పించుకోవచ్చు.",
            "q": ("కోడిపుంజు నక్క నుండి ఎలా తప్పించుకుంది?", ["చెట్టుపైకి ఎగిరి", "నిద్రపోయి", "గుహలోకి వెళ్లి"], "చెట్టుపైకి ఎగిరి"),
        },
        {
            "lang": "Telugu", "title": "రాజు గారి పూల తోట", "emoji": "🌺", "cat": "Moral Stories",
            "pages": [("చిన్నారి లత రోజూ తోటలో మొక్కలకు నీరు పోసేది.", "నీరు (Water)"), ("గులాబీ, మల్లె పువ్వులు తోటంతా వికసించాయి.", "వికసించు (Bloom)"), ("పూల సువాసన చూసి అందరూ లతను మెచ్చుకున్నారు.", "సువాసన (Fragrance)")],
            "moral": "ప్రతిరోజూ శ్రద్ధగా పని చేస్తే మంచి ఫలితం వస్తుంది.",
            "q": ("లత మొక్కలకు రోజూ ఏమి పోసేది?", ["నీరు", "పాలు", "రంగు"], "నీరు"),
        },
        {
            "lang": "English", "title": "Sam and the Five Seeds", "emoji": "🌱", "cat": "Moral Stories",
            "pages": [("Sam plants five tiny seeds inside damp brown soil.", "Soil: earth for plants"), ("Every morning he waters the pot and waits patiently.", "Patiently: waiting calmly"), ("One sunny day, five green sprouts peek out!", "Sprout: baby plant")],
            "moral": "Care and patience help small things grow big.",
            "q": ("What peeks out of the soil?", ["Green sprouts", "Rocks", "Stones"], "Green sprouts"),
        },
        {
            "lang": "English", "title": "Leo the Lost Cub", "emoji": "🦁", "cat": "Panchatantra",
            "pages": [("Leo the lion cub wanders near the berry bushes.", "Wanders: walks around"), ("A friendly parrot spots Leo from a tall branch.", "Branch: tree arm"), ("The parrot guides Leo safely back to Mother Lion.", "Guide: lead the way")],
            "moral": "Helping someone lost is a noble act.",
            "q": ("Who helps Leo find his mother?", ["A friendly parrot", "A shark", "A crocodile"], "A friendly parrot"),
        },
    ],
    "Class 1": [
        {
            "lang": "Telugu", "title": "సింహం మరియు ఎలుక", "emoji": "🦁", "cat": "Panchatantra",
            "pages": [("అడవిలో నిద్రపోతున్న సింహాన్ని చిన్ని ఎలుక నిద్రలేపింది.", "నిద్రలేపు (Wake up)"), ("సింహం ఎలుకపై జాలిపడి ప్రాణదానం చేసింది.", "జాలి (Mercy)"), ("వలలో చిక్కిన సింహాన్ని ఎలుక వల కొరికి కాపాడింది.", "సహాయం (Help)")],
            "moral": "చిన్నవారైనా సమయానికి పెద్ద సహాయం చేయగలరు.",
            "q": ("వల కొరికి సింహాన్ని రక్షించింది ఎవరు?", ["చిన్ని ఎలుక", "ఏనుగు", "జింక"], "చిన్ని ఎలుక"),
        },
        {
            "lang": "Telugu", "title": "బావిలో చందమామ", "emoji": "🌕", "cat": "Folk Tales",
            "pages": [("ఒకరోజు రాత్రి నీటి బావిలో చందమామ బింబం కనిపించింది.", "బింబం (Reflection)"), ("చందమామ బావిలో పడిందని కొందరు కంగారుపడ్డారు.", "కంగారు (Worry)"), ("బుద్ధిమంతుడైన రాము పైకి చూపించి సందేహం తీర్చాడు.", "సందేహం (Doubt)")],
            "moral": "కంగారుపడకుండా నిజాన్ని గమనించాలి.",
            "q": ("బావిలో కనిపించింది ఏమిటి?", ["చందమామ ప్రతిబింబం", "బంగారం", "చేప"], "చందమామ ప్రతిబింబం"),
        },
        {
            "lang": "English", "title": "The Thirsty Crow", "emoji": "🐦", "cat": "Moral Stories",
            "pages": [("On a hot afternoon, a crow finds a pot with little water.", "Pot: clay vessel"), ("The clever crow drops smooth pebbles into the pot one by one.", "Pebbles: small stones"), ("The water rises up! The crow drinks happily and flies away.", "Rises: comes higher")],
            "moral": "Smart thinking solves tough problems.",
            "q": ("How did the crow raise the water?", ["Dropped pebbles", "Tilted the pot", "Waited for rain"], "Dropped pebbles"),
        },
        {
            "lang": "English", "title": "The Blue Umbrella", "emoji": "☂️", "cat": "Moral Stories",
            "pages": [("Dark clouds gather while Maya walks home from school.", "Gather: come together"), ("She opens her bright blue umbrella over her friend.", "Umbrella: rain shelter"), ("Both friends stay dry and reach home smiling.", "Dry: not wet")],
            "moral": "Sharing shelter makes rainy days bright.",
            "q": ("Who stays dry under Maya's umbrella?", ["Maya and her friend", "Only a frog", "Nobody"], "Maya and her friend"),
        },
    ],
    "Class 2": [
        {
            "lang": "Telugu", "title": "కోతి – మొసలి స్నేహం", "emoji": "🐊", "cat": "Panchatantra",
            "pages": [("నేరేడు చెట్టుపై ఉండే కోతి మొసలికి తీయని పండ్లు ఇచ్చేది.", "స్నేహం (Friendship)"), ("మొసలి కోతిని మోసం చేయాలని నది మధ్యలోకి తీసుకెళ్లింది.", "మోసం (Trick)"), ("కోతి తన గుండె చెట్టుపై ఉందని చెప్పి తెలివిగా తప్పించుకుంది.", "సమయస్ఫూర్తి (Presence of mind)")],
            "moral": "ఆపదలో భయపడకుండా సమయస్ఫూర్తితో వ్యవహరించాలి.",
            "q": ("కోతి తన గుండె ఎక్కడ ఉందని చెప్పింది?", ["చెట్టుపై", "నీటిలో", "గుహలో"], "చెట్టుపై"),
        },
        {
            "lang": "Telugu", "title": "నిజాయితీ గల కట్టెలు కొట్టేవాడు", "emoji": "🪓", "cat": "Moral Stories",
            "pages": [("పేద కట్టెలు కొట్టేవాడి ఇనుప గొడ్డలి నదిలో పడిపోయింది.", "గొడ్డలి (Axe)"), ("జలదేవత బంగారు, వెండి గొడ్డళ్ళు చూపించినా అతడు వద్దు అన్నాడు.", "నిజాయితీ (Honesty)"), ("సత్యసంధతకు మెచ్చి దేవత మూడు గొడ్డళ్ళనూ బహుమతిగా ఇచ్చింది.", "సత్యసంధత (Truthfulness)")],
            "moral": "నిజాయితీ ఎప్పటికీ గొప్ప బహుమతిని తెస్తుంది.",
            "q": ("అతడు మొదటిగా కోరుకున్న గొడ్డలి ఏది?", ["తన ఇనుప గొడ్డలి", "బంగారు గొడ్డలి", "వెండి గొడ్డలి"], "తన ఇనుప గొడ్డలి"),
        },
        {
            "lang": "English", "title": "The Wise Tortoise & The Hare", "emoji": "🐢", "cat": "Moral Stories",
            "pages": [("A boastful hare laughs at a slow tortoise and challenges him.", "Boastful: overly proud"), ("The fast hare takes a nap mid-race under a shady tree.", "Shady: cool out of sun"), ("Steady and calm, the tortoise crosses the finish line first!", "Steady: regular and focused")],
            "moral": "Slow and steady effort always wins.",
            "q": ("Why did the tortoise win the race?", ["He kept going steadily", "He ran faster", "He rode a bicycle"], "He kept going steadily"),
        },
        {
            "lang": "English", "title": "The Bell on the Cat", "emoji": "🔔", "cat": "Panchatantra",
            "pages": [("The mice meet in a hall to plan safety from the house cat.", "Hall: big room"), ("A young mouse suggests tying a shiny bell around the cat.", "Suggests: gives an idea"), ("An elder asks quietly: 'Who will tie the bell?'", "Elder: wise older member")],
            "moral": "A practical plan matters more than easy talk.",
            "q": ("What did the young mouse suggest?", ["Tying a bell on the cat", "Moving to the roof", "Buying cheese"], "Tying a bell on the cat"),
        },
    ],
    "Class 3": [
        {
            "lang": "Telugu", "title": "రెండు మేకలు – ఇరుకు వంతెన", "emoji": "🐐", "cat": "Moral Stories",
            "pages": [("చిన్న కాలువపై ఉన్న ఇరుకు వంతెనపై రెండు మేకలు ఎదురుపడ్డాయి.", "ఇరుకు (Narrow)"), ("మొదటి రోజు పంతంతో రెండూ నీటిలో పడిపోయాయి.", "పంతం (Stubbornness)"), ("మరో రెండు మేకలు వంగి దారి ఇచ్చి సురక్షితంగా దాటాయి.", "వినయం (Politeness)")],
            "moral": "పంతం నష్టాన్ని, సహకారం విజయాన్ని తెస్తాయి.",
            "q": ("రెండో జత మేకలు వంతెన ఎలా దాటాయి?", ["ఒకదానికొకటి దారి ఇచ్చి", "పోట్లాడి", "నదిలో దూకి"], "ఒకదానికొకటి దారి ఇచ్చి"),
        },
        {
            "lang": "Telugu", "title": "కష్టపడే రైతు కొడుకులు", "emoji": "🌾", "cat": "Folk Tales",
            "pages": [("రైతు తన పొలంలో రహస్య నిధి ఉందని కొడుకులకు చెప్పాడు.", "నిధి (Treasure)"), ("సోమరి కొడుకులు నిధి కోసం పొలమంతా లోతుగా తవ్వారు.", "శ్రమ (Hard work)"), ("వారు వేసిన విత్తనాలు బంగారు పంటను పండించాయి.", "పంట (Harvest)")],
            "moral": "కష్టపడి పనిచేయడమే నిజమైన సంపద.",
            "q": ("పొలంలో దొరికిన నిజమైన నిధి ఏమిటి?", ["బంగారు పంట", "వజ్రాల పెట్టె", "రాగి నాణేలు"], "బంగారు పంట"),
        },
        {
            "lang": "English", "title": "The Boy Who Cried Wolf", "emoji": "🐺", "cat": "Moral Stories",
            "pages": [("A shepherd boy tricks the village twice by shouting 'Wolf!'", "Shepherd: sheep keeper"), ("Villagers run up the hill only to see him laughing.", "Tricks: fools others"), ("When a real wolf arrives, no one believes his cries.", "Believes: trusts")],
            "moral": "Always speak the truth so people trust you.",
            "q": ("Why did villagers ignore the third cry?", ["They stopped trusting false alarms", "They were asleep", "They moved away"], "They stopped trusting false alarms"),
        },
        {
            "lang": "English", "title": "The Bundle of Sticks", "emoji": "🪵", "cat": "Panchatantra",
            "pages": [("Three arguing brothers try to snap a tied bundle of sticks.", "Bundle: tied group"), ("None of them can bend or break the whole bundle.", "Break: snap apart"), ("When untied, each single stick breaks effortlessly.", "Effortlessly: easily")],
            "moral": "Unity gives strength; division brings weakness.",
            "q": ("When did the sticks break easily?", ["When untied one by one", "While tightly tied", "Never"], "When untied one by one"),
        },
    ],
    "Class 4": [
        {
            "lang": "Telugu", "title": "తెనాలి రామలింగడి పిల్లి", "emoji": "🐈", "cat": "Folk Tales",
            "pages": [("విజయనగరంలో రాజుగారు అందరికీ పాలు తాగే పిల్లులను ఇచ్చారు.", "విజయనగరం (Vijayanagara)"), ("రామలింగడు తన పిల్లికి మొదటి రోజు వేడి పాలు పెట్టి భయపెట్టాడు.", "జాగ్రత్త (Care)"), ("తన కష్టాన్ని, తెలివిని చూసి కృష్ణదేవరాయలు మెచ్చుకున్నారు.", "చమత్కారం (Wit)")],
            "moral": "సమస్యను లోతుగా పరిశీలిస్తే ఉపాయం దొరుకుతుంది.",
            "q": ("రామలింగడు ఏ రాజు సభలో కవి?", ["శ్రీకృష్ణదేవరాయలు", "అక్బర్", "చోళ రాజు"], "శ్రీకృష్ణదేవరాయలు"),
        },
        {
            "lang": "Telugu", "title": "బంగారు బాతు దురాశ", "emoji": "🦢", "cat": "Moral Stories",
            "pages": [("ఒక రైతు దగ్గర రోజూ బంగారు గుడ్డు పెట్టే అద్భుత బాతు ఉంది.", "అద్భుతం (Wonder)"), ("ఒకేసారి అన్ని గుడ్లు కావాలని రైతు దురాశపడ్డాడు.", "దురాశ (Greed)"), ("తన ఆలోచనా లోపంతో ఉన్న బంగారు గుడ్డునూ కోల్పోయాడు.", "తృప్తి (Contentment)")],
            "moral": "అత్యాశకు పోతే ఉన్నది కూడా కోల్పోతాము.",
            "q": ("బాతు రోజూ ఎన్ని బంగారు గుడ్లు పెట్టేది?", ["ఒక్కటి", "పది", "వంద"], "ఒక్కటి"),
        },
        {
            "lang": "English", "title": "The Sparrow's Silver Feather", "emoji": "🪶", "cat": "Folk Tales",
            "pages": [("Kind Meera bandages a sparrow's hurt wing with soft cloth.", "Bandages: wraps safely"), ("Weeks later, the healed sparrow returns with a glowing seed.", "Healed: became well"), ("The seed grows into a tree giving sweet shade to the village.", "Shade: shelter from sun")],
            "moral": "Compassion toward small creatures blooms into lasting blessings.",
            "q": ("What did the sparrow bring back to Meera?", ["A glowing seed", "A gold coin", "A pebble"], "A glowing seed"),
        },
        {
            "lang": "English", "title": "The Magic Paintbrush", "emoji": "🖌️", "cat": "Moral Stories",
            "pages": [("Young Liang paints food and farm tools for poor neighbors.", "Neighbors: nearby families"), ("A greedy ruler forces Liang to paint mountains of gold.", "Greedy: wanting too much"), ("Liang paints a vast sea and sails peacefully beyond reach.", "Vast: very wide")],
            "moral": "Talents should uplift others, never serve greed.",
            "q": ("How did Liang escape the greedy ruler?", ["Painted a sea and sailed away", "Hid in a cave", "Gave away his brush"], "Painted a sea and sailed away"),
        },
    ],
    "Class 5": [
        {
            "lang": "Telugu", "title": "మర్యాద రామన్న తీర్పు", "emoji": "⚖️", "cat": "Folk Tales",
            "pages": [("బంగారు నాణేల సంచి పోగొట్టుకున్న వ్యాపారి న్యాయం కోసం వచ్చాడు.", "వ్యాపారి (Merchant)"), ("దొరికినవాడు సగం బహుమతి అడిగి అసత్యం చెప్పాడు.", "అసత్యం (Falsehood)"), ("మర్యాద రామన్న తర్కంతో నిజాన్ని నిరూపించి న్యాయం చేశాడు.", "తర్కం (Logic)")],
            "moral": "సత్యం మరియు న్యాయం ఎల్లప్పుడూ గెలుస్తాయి.",
            "q": ("తీర్పు చెప్పిన న్యాయాధీశుడు ఎవరు?", ["మర్యాద రామన్న", "అక్బర్", "విక్రమార్కుడు"], "మర్యాద రామన్న"),
        },
        {
            "lang": "Telugu", "title": "నీటి పొదుపు పాఠం", "emoji": "💧", "cat": "Moral Stories",
            "pages": [("వేసవిలో చెరువు ఎండిపోవడంతో గ్రామస్తులు నీటి విలువ తెలుసుకున్నారు.", "పొదుపు (Conservation)"), ("బడి పిల్లలు ఇంకుడు గుంతలు తవ్వే ప్రచారం చేశారు.", "ఇంకుడు గుంత (Soak pit)"), ("వర్షాకాలంలో భూగర్భ జలాలు మళ్లీ నిండాయి.", "భూగర్భ జలం (Groundwater)")],
            "moral": "ప్రతి నీటి బొట్టును కాపాడటం మన అందరి బాధ్యత.",
            "q": ("పిల్లలు గ్రామంలో దేనిపై ప్రచారం చేశారు?", ["ఇంకుడు గుంతలు & నీటి పొదుపు", "పటాకులు", "వంటలు"], "ఇంకుడు గుంతలు & నీటి పొదుపు"),
        },
        {
            "lang": "English", "title": "The Banyan Tree's Promise", "emoji": "🌳", "cat": "Moral Stories",
            "pages": [("An ancient banyan tree shelters travelers, squirrels, and owls.", "Ancient: very old"), ("When builders propose cutting it down, children circle its trunk.", "Propose: suggest"), ("Seeing its ecological value, the town turns it into a heritage park.", "Heritage: treasured legacy")],
            "moral": "Young voices standing together can protect nature.",
            "q": ("How did the town honor the banyan tree?", ["Made it a heritage park", "Moved it away", "Painted it yellow"], "Made it a heritage park"),
        },
        {
            "lang": "English", "title": "The Weaver's Honest Lamp", "emoji": "🪔", "cat": "Folk Tales",
            "pages": [("Kabir weaves fine cotton shawls by a steady earthen lamp.", "Weaver: cloth maker"), ("He refuses silk shortcuts because honest craft endures.", "Endures: lasts long"), ("Travelers from afar seek his cloth for its unmatched quality.", "Unmatched: best of its kind")],
            "moral": "Integrity in small details builds enduring respect.",
            "q": ("Why did travelers seek Kabir's shawls?", ["Unmatched honest quality", "Lowest price", "Bright boxes"], "Unmatched honest quality"),
        },
    ],
    "Class 6": [
        {
            "lang": "Telugu", "title": "విక్రమార్కుడి సాహసం", "emoji": "👑", "cat": "Folk Tales",
            "pages": [("ఉజ్జయిని రాజు విక్రమార్కుడు ధైర్యానికి, న్యాయానికి ప్రసిద్ధి.", "సాహసం (Courage)"), ("కష్టాల్లో ఉన్న ప్రజలను ఆదుకోవడానికి రాత్రిపూట నగర సంచారం చేసేవాడు.", "సంచారం (Patrol)"), ("నిస్వార్థ సేవతో చరిత్రలో ఆదర్శ రాజుగా నిలిచాడు.", "నిస్వార్థం (Selflessness)")],
            "moral": "పదవి కంటే ప్రజాసేవయే గొప్ప కీర్తిని ఇస్తుంది.",
            "q": ("విక్రమార్కుడు ఏ నగరానికి రాజు?", ["ఉజ్జయిని", "మధుర", "వారణాసి"], "ఉజ్జయిని"),
        },
        {
            "lang": "Telugu", "title": "చిరుధాన్యాల విలువ", "emoji": "🌾", "cat": "Moral Stories",
            "pages": [("కొర్రలు, సజ్జలు, రాగులు శరీరానికి బలాన్ని ఇచ్చే చిరుధాన్యాలు.", "చిరుధాన్యాలు (Millets)"), ("తక్కువ నీటితో పండే ఈ పంటలు రైతులకు వరం లాంటివి.", "వరం (Blessing)"), ("ఆరోగ్యకరమైన ఆహారపు అలవాట్లు మనల్ని చురుకుగా ఉంచుతాయి.", "చురుకుదనం (Vitality)")],
            "moral": "సంప్రదాయ ఆహారం ప్రకృతికి, ఆరోగ్యానికి మేలు చేస్తుంది.",
            "q": ("చిరుధాన్యాలు పెరగడానికి ఏమి తక్కువ అవసరం?", ["నీరు", "సూర్యరశ్మి", "గాలి"], "నీరు"),
        },
        {
            "lang": "English", "title": "The Lighthouse Keeper's Daughter", "emoji": "🗼", "cat": "Moral Stories",
            "pages": [("During a fierce coastal storm, the lighthouse lamp flickers out.", "Fierce: strong and rough"), ("Young Clara climbs the spiral stairs with a spare lantern.", "Spiral: winding upward"), ("Guiding two fishing boats safely to harbor, she saves every sailor.", "Harbor: safe port")],
            "moral": "Quiet courage in a crisis protects entire communities.",
            "q": ("What did Clara carry up the stairs?", ["A spare lantern", "A compass", "A bell"], "A spare lantern"),
        },
        {
            "lang": "English", "title": "The Clockmaker of Jaipur", "emoji": "🕰️", "cat": "Folk Tales",
            "pages": [("Master Tariq designs brass gears that measure minutes without error.", "Gears: toothed wheels"), ("When a royal sundial crack puzzles scholars, he inspects the shadow angle.", "Inspects: checks closely"), ("Combining mathematics with craft, he restores the monument's precision.", "Precision: exactness")],
            "moral": "Observation and patience unite art with science.",
            "q": ("What did Tariq inspect to fix the sundial?", ["Shadow angle", "Paint color", "Marble frame"], "Shadow angle"),
        },
    ],
    "Class 7": [
        {
            "lang": "Telugu", "title": "కాకతీయ శిల్ప కళా వైభవం", "emoji": "🏛️", "cat": "Folk Tales",
            "pages": [("రామప్ప దేవాలయం తేలియాడే ఇటుకలతో నిర్మించబడిన అద్భుత కట్టడం.", "తేలియాడు (Float)"), ("రాతి స్తంభాలపై ఉన్న శిల్పాలు సజీవంగా ఉన్నట్లు కనిపిస్తాయి.", "శిల్పం (Sculpture)"), ("మన పూర్వీకుల ఇంజనీరింగ్ ప్రతిభ ప్రపంచాన్ని ఆశ్చర్యపరిచింది.", "ప్రతిభ (Genius)")],
            "moral": "భారతీయ సంస్కృతి మరియు కళా వారసత్వాన్ని గౌరవించాలి.",
            "q": ("రామప్ప దేవాలయ ఇటుకల ప్రత్యేకత ఏమిటి?", ["నీటిపై తేలతాయి", "బంగారంతో చేశాయి", "కాగితంతో చేశాయి"], "నీటిపై తేలతాయి"),
        },
        {
            "lang": "Telugu", "title": "పుస్తకాల నేస్తం", "emoji": "📖", "cat": "Moral Stories",
            "pages": [("గ్రామ గ్రంథాలయంలో రాధిక కొత్త విజ్ఞాన పుస్తకాలు చదవడం నేర్చుకుంది.", "గ్రంథాలయం (Library)"), ("ఒక్కో పుస్తకం ఆమెకు కొత్త దేశాలను, ఆలోచనలను పరిచయం చేసింది.", "పరిచయం (Introduction)"), ("తన స్నేహితులకూ చదువు పట్ల ఆసక్తిని కలిగించింది.", "ఆసక్తి (Interest)")],
            "moral": "మంచి పుస్తకం జీవితకాలానికి సరిపడే జ్ఞాన మిత్రుడు.",
            "q": ("రాధిక పుస్తకాలు ఎక్కడ చదివింది?", ["గ్రామ గ్రంథాలయంలో", "రైలులో", "మార్కెట్లో"], "గ్రామ గ్రంథాలయంలో"),
        },
        {
            "lang": "English", "title": "Archimedes and the Golden Crown", "emoji": "👑", "cat": "Moral Stories",
            "pages": [("A king suspects a goldsmith mixed silver into his ceremonial crown.", "Suspects: doubts"), ("While stepping into a full bath, Archimedes notices water overflowing.", "Overflowing: spilling over"), ("By comparing water displacement, he solves the puzzle without damaging the crown.", "Displacement: water pushed aside")],
            "moral": "Everyday observations often spark scientific breakthroughs.",
            "q": ("What principle helped Archimedes test the crown?", ["Water displacement", "Magnetism", "Friction"], "Water displacement"),
        },
        {
            "lang": "English", "title": "The Bridge Across the River", "emoji": "🌉", "cat": "Folk Tales",
            "pages": [("Two neighboring villages stay divided for decades over a stream border.", "Divided: separated"), ("Students from both sides sketch a shared wooden footbridge.", "Sketch: draw a plan"), ("Building it side by side turns old rivals into lifelong partners.", "Rivals: opponents")],
            "moral": "Shared purpose builds bridges stronger than walls.",
            "q": ("Who designed the shared footbridge?", ["Students from both villages", "Only the mayor", "A passing sailor"], "Students from both villages"),
        },
    ],
    "Class 8": [
        {
            "lang": "Telugu", "title": "సీవీ రామన్ ఆవిష్కరణ", "emoji": "🔬", "cat": "Moral Stories",
            "pages": [("సముద్రపు నీలి రంగు ఎందుకు ఉందనే ప్రశ్న రామన్ మదిలో మెదిలింది.", "ఆవిష్కరణ (Discovery)"), ("సాధారణ పరికరాలతోనే ఆయన కాంతి విక్షేపణ సిద్ధాంతాన్ని నిరూపించారు.", "సిద్ధాంతం (Theory)"), ("ఆయన కృషికి 1930లో నోబెల్ బహుమతి లభించింది.", "కృషి (Dedication)")],
            "moral": "ప్రశ్నించే తత్వమే గొప్ప శాస్త్రవేత్తలను తయారుచేస్తుంది.",
            "q": ("రామన్ ఏ విషయంపై పరిశోధన చేశారు?", ["కాంతి విక్షేపణం (Raman Effect)", "భూకంపాలు", "వాతావరణం"], "కాంతి విక్షేపణం (Raman Effect)"),
        },
        {
            "lang": "Telugu", "title": "తెలుగు భాషా మాధుర్యం", "emoji": "🪷", "cat": "Folk Tales",
            "pages": [("అజంత భాషగా తెలుగు తన మృదువైన ధ్వనులతో అందరినీ ఆకట్టుకుంటుంది.", "అజంతం (Vowel-ending)"), ("నన్నయ, తిక్కన, ఎర్రన వంటి కవులు సాహిత్యాన్ని సుసంపన్నం చేశారు.", "సాహిత్యం (Literature)"), ("మాతృభాషలో ఆలోచనలు స్పష్టంగా, సృజనాత్మకంగా వ్యక్తమవుతాయి.", "మాతృభాష (Mother tongue)")],
            "moral": "మాతృభాషను నేర్చుకుంటూనే ఇతర భాషల్లో రాణించాలి.",
            "q": ("తెలుగును ఏ భాష అని పిలుస్తారు?", ["అజంత భాష", "హలంత భాష", "విదేశీ భాష"], "అజంత భాష"),
        },
        {
            "lang": "English", "title": "The Curious Astronomer", "emoji": "🔭", "cat": "Moral Stories",
            "pages": [("Every clear night, Ananya charts shifting constellations from her rooftop.", "Constellations: star patterns"), ("Using a simple brass telescope, she records Jupiter's four bright moons.", "Telescope: sky viewing instrument"), ("Her careful logbook wins a scholarship at the national observatory.", "Observatory: sky research center")],
            "moral": "Disciplined curiosity turns evening wonder into real discovery.",
            "q": ("What moons did Ananya record in her logbook?", ["Jupiter's moons", "Mars's rings", "Venus's clouds"], "Jupiter's moons"),
        },
        {
            "lang": "English", "title": "The Mangrove Guardians", "emoji": "🌿", "cat": "Moral Stories",
            "pages": [("Coastal cyclones erode farmland along the delta shore.", "Erode: wear away"), ("Youth volunteers replant dense mangrove saplings in tidal mud.", "Mangrove: coastal salt tree"), ("Within five years, knotted roots calm storm waves and restore fish nurseries.", "Nurseries: safe breeding waters")],
            "moral": "Restoring nature's defenses protects both land and livelihoods.",
            "q": ("What did volunteers plant along the delta shore?", ["Mangrove saplings", "Pine cones", "Cactus"], "Mangrove saplings"),
        },
    ],
    "Class 9": [
        {
            "lang": "Telugu", "title": "పింగళి వెంకయ్య త్రివర్ణ పతాక కృషి", "emoji": "🇮🇳", "cat": "Moral Stories",
            "pages": [("స్వాతంత్ర్య సమరయోధుడు పింగళి వెంకయ్య వివిధ దేశాల జెండాలను అధ్యయనం చేశారు.", "అధ్యయనం (Research)"), ("భారతీయ సంస్కృతి, ఐక్యతను ప్రతిబింబించేలా జాతీయ జెండా రూపకల్పన చేశారు.", "ఐక్యత (Unity)"), ("నేడు మన త్రివర్ణ పతాకం దేశ గౌరవానికి ప్రతీకగా నిలుస్తోంది.", "ప్రతీక (Symbol)")],
            "moral": "నిరంతర అధ్యయనం దేశానికి శాశ్వత సేవ చేయగలదు.",
            "q": ("భారత జాతీయ పతాక రూపకర్త ఎవరు?", ["పింగళి వెంకయ్య", "పోట్టి శ్రీరాములు", "ప్రకాశం పంతులు"], "పింగళి వెంకయ్య"),
        },
        {
            "lang": "Telugu", "title": "డిజిటల్ యుగంలో వివేకం", "emoji": "💡", "cat": "Moral Stories",
            "pages": [("ఇంటర్నెట్ ద్వారా సమాచారం క్షణాల్లో అందుబాటులోకి వస్తోంది.", "సమాచారం (Information)"), ("కానీ నిజానిజాలు నిర్ధారించుకోకుండా ఏ వార్తనూ నమ్మకూడదు.", "నిర్ధారణ (Verification)"), ("విమర్శనాత్మక ఆలోచన మనల్ని తప్పుడు సమాచారం నుండి కాపాడుతుంది.", "వివేకం (Wisdom)")],
            "moral": "సాంకేతికతను బాధ్యతాయుతంగా, విజ్ఞానం కోసం వినియోగించాలి.",
            "q": ("ఏ వార్తనైనా షేర్ చేసే ముందు ఏమి చేయాలి?", ["నిజానిజాలు నిర్ధారించుకోవాలి", "వెంటనే పంపాలి", "వదిలేయాలి"], "నిజానిజాలు నిర్ధారించుకోవాలి"),
        },
        {
            "lang": "English", "title": "The Forgotten Manuscript", "emoji": "📜", "cat": "Folk Tales",
            "pages": [("While cataloging dusty shelves, Vikram discovers palm-leaf astronomy notes.", "Manuscript: handwritten text"), ("Working with language scholars, he translates ancient eclipse calculations.", "Translates: converts language"), ("The verified records prove remarkably accurate beside modern orbital tables.", "Orbital: planetary path")],
            "moral": "Preserving historical archives connects past wisdom with modern inquiry.",
            "q": ("What did the palm-leaf manuscript contain?", ["Eclipse calculations", "Cookbook recipes", "Trade invoices"], "Eclipse calculations"),
        },
        {
            "lang": "English", "title": "Clean Energy on the Hillside", "emoji": "⚡", "cat": "Moral Stories",
            "pages": [("Remote mountain classrooms lose electricity during winter blizzards.", "Blizzards: heavy snowstorms"), ("Engineers collaborate with students to install micro-hydro and solar grids.", "Collaborate: work together"), ("Uninterrupted lighting keeps evening libraries and computer labs open year-round.", "Uninterrupted: without breaks")],
            "moral": "Sustainable engineering expands equal learning for every child.",
            "q": ("Which two clean power sources lit the mountain school?", ["Micro-hydro and solar", "Coal and diesel", "Wood and wax"], "Micro-hydro and solar"),
        },
    ],
    "Class 10": [
        {
            "lang": "Telugu", "title": "మానవత్వం మరియు సేవా భావం", "emoji": "🕊️", "cat": "Moral Stories",
            "pages": [("నిజమైన విద్య కేవలం మార్కులకే పరిమితం కాకుండా వ్యక్తిత్వాన్ని తీర్చిదిద్దుతుంది.", "వ్యక్తిత్వం (Character)"), ("కష్టాల్లో ఉన్న తోటి మనిషికి అండగా నిలబడటమే ఉన్నత సంస్కారం.", "సంస్కారం (Culture)"), ("జ్ఞానం, కరుణ కలిసినప్పుడే సమాజం అభివృద్ధి పథంలో నడుస్తుంది.", "కరుణ (Compassion)")],
            "moral": "విద్యకు పరిపూర్ణత సేవా భావంతోనే లభిస్తుంది.",
            "q": ("నిజమైన విద్య ఏమి తీర్చిదిద్దుతుంది?", ["వ్యక్తిత్వం మరియు సేవా భావం", "కేవలం మార్కులు", "ధనమే"], "వ్యక్తిత్వం మరియు సేవా భావం"),
        },
        {
            "lang": "Telugu", "title": "పర్యావరణ సమతుల్యత", "emoji": "🌍", "cat": "Moral Stories",
            "pages": [("అడవుల నరికివేత, ప్లాస్టిక్ వినియోగం జీవవైవిధ్యానికి ముప్పుగా మారాయి.", "జీవవైవిధ్యం (Biodiversity)"), ("పునరుత్పాదక ఇంధనం మరియు హరిత రవాణా కాలుష్యాన్ని తగ్గిస్తాయి.", "పునరుత్పాదక (Renewable)"), ("భావి తరాలకు స్వచ్ఛమైన భూమిని అందించడం మన నైతిక బాధ్యత.", "నైతిక బాధ్యత (Ethical duty)")],
            "moral": "సుస్థిర అభివృద్ధి ద్వారానే మానవాళి భవిష్యత్తు సురక్షితం.",
            "q": ("కాలుష్యాన్ని తగ్గించడంలో సహాయపడేది ఏది?", ["పునరుత్పాదక ఇంధనం", "ప్లాస్టిక్ దహనం", "అడవుల నరికివేత"], "పునరుత్పాదక ఇంధనం"),
        },
        {
            "lang": "English", "title": "The Architect of Accessible Libraries", "emoji": "🏛️", "cat": "Moral Stories",
            "pages": [("Observing that rural students lacked science journals, Dr. Nair built mobile bookvans.", "Accessible: easy to reach"), ("Each van paired regional bilingual translations with hands-on laboratory kits.", "Bilingual: two languages"), ("Thousands of young learners gained confidence to pursue university research.", "Pursue: follow a goal")],
            "moral": "Democratizing knowledge unlocks hidden brilliance everywhere.",
            "q": ("What did Dr. Nair pair with the science books?", ["Hands-on laboratory kits", "Video games", "Postcards"], "Hands-on laboratory kits"),
        },
        {
            "lang": "English", "title": "Ethics in the Age of Artificial Intelligence", "emoji": "🤖", "cat": "Moral Stories",
            "pages": [("As intelligent algorithms assist doctors, teachers, and judges, transparency grows vital.", "Transparency: openness"), ("Scholars emphasize that technology must verify facts and protect human dignity.", "Dignity: inherent worth"), ("Wise citizens learn to question automated outputs rather than accept them blindly.", "Verify: check truth")],
            "moral": "Human judgment and empathy must always guide technological power.",
            "q": ("How should citizens treat automated outputs?", ["Verify facts thoughtfully", "Accept blindly", "Ignore science"], "Verify facts thoughtfully"),
        },
    ],
}


def get_stories_for_class(class_level: str, language: str = "All") -> List[Dict[str, Any]]:
    cls = class_level if class_level in _CLASS_META else "Class 4"
    palettes = [("#fef3c7", "#fbbf24"), ("#fce7f3", "#f472b6"), ("#e0f2fe", "#38bdf8"), ("#dcfce7", "#4ade80")]
    diff = "Beginner" if _CLASS_META[cls]["stage"] == "early_years" else ("Intermediate" if _CLASS_META[cls]["stage"] == "primary" else "Advanced")
    specs = _CLASS_STORY_SPECS[cls]
    out: List[Dict[str, Any]] = []
    for idx, sp in enumerate(specs):
        if language != "All" and sp["lang"] != language:
            continue
        bg, border = palettes[idx % len(palettes)]
        q_txt, q_opts, q_ans = sp["q"]
        out.append({
            "id": f"st_{cls.lower().replace(' ', '_')}_{idx+1}",
            "title": sp["title"],
            "language": sp["lang"],
            "category": sp["cat"],
            "difficulty": diff,
            "class_level": cls,
            "cover_emoji": sp["emoji"],
            "bg": bg,
            "border": border,
            "moral": sp["moral"],
            "pages": [
                {"text": pt, "vocab": pv, "svg": _make_story_svg(sp["emoji"], bg, "#ffffff", f"{sp['title']} • Page {pi+1}")}
                for pi, (pt, pv) in enumerate(sp["pages"])
            ],
            "comprehension": [{"q": q_txt, "options": q_opts, "answer": q_ans}],
        })
    return out


# ==============================================================================
# 56 DISTINCT RHYMES & PADYALU (14 CLASSES x 4 TRACKS = 2 TELUGU + 2 ENGLISH)
# ==============================================================================
_CLASS_RHYMES_SPECS: Dict[str, List[Dict[str, Any]]] = {
    "Pre-Primary": [
        {"title": "చిట్టి చిలకమ్మ (Chitti Chilakamma)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 96, "obj": "Rhythm & Telugu vowel sounds",
         "lines": [("చిట్టి చిలకమ్మా అమ్మ కొట్టిందా?", "Little parrot, gently fly!"), ("తోటకెళ్ళావా పండు తెచ్చావా?", "Bring a sweet fruit from the garden")]},
        {"title": "చందమామ రావే (Chandamama Raave)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 84, "obj": "Gentle bedtime rhythm",
         "lines": [("చందమామ రావే జాబిల్లి రావే", "Come dear moon shining bright"), ("కొండెక్కి రావే గోగుపూలు తేవే", "Climb the hill and bring white flowers")]},
        {"title": "Twinkle Tiny Starlight", "lang": "English", "cat": "English Rhyme", "bpm": 88, "obj": "Soft English beat",
         "lines": [("Twinkle twinkle tiny starlight bright", "Shine above us in the gentle night"), ("Up above the quiet trees so high", "Sparkle softly in the evening sky")]},
        {"title": "Clap Your Little Hands", "lang": "English", "cat": "Action Song", "bpm": 108, "obj": "Body action rhythm",
         "lines": [("Clap your little hands one two three", "Smile and wave happily at me"), ("Tap your knees and jump up high", "Touch the clouds up in the sky")]},
    ],
    "Nursery": [
        {"title": "వాన వాన వల్లప్ప (Vaana Vaana Vallappa)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 100, "obj": "Playful rain rhythm",
         "lines": [("వాన వాన వల్లప్ప వాకిలి తిరుగు చెల్లప్ప", "Raindrops dancing at the doorway"), ("తిరిగి తిరిగి కర్రప్ప చిటపట చినుకులు పడతాయప్ప", "Pitter patter raindrops fall")]},
        {"title": "ఏనుగమ్మ ఏనుగు (Enugamma Enugu)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 98, "obj": "Animal sound rhythm",
         "lines": [("ఏనుగమ్మ ఏనుగు నల్లనైన ఏనుగు", "Big gentle elephant walking slow"), ("ఏనుగు మీద రాముడు ఎంతో చక్కని దేవుడు", "Kind and calm everywhere we go")]},
        {"title": "Pat-a-Cake Bakery Beat", "lang": "English", "cat": "English Rhyme", "bpm": 104, "obj": "Short /p/ and /b/ sounds",
         "lines": [("Pat a cake, pat a cake baker man", "Bake me a muffin as fast as you can"), ("Roll it and mark it with letter B", "Put it in the oven for baby and me")]},
        {"title": "Baa Baa Woolly Lamb", "lang": "English", "cat": "English Rhyme", "bpm": 96, "obj": "Gentle counting rhyme",
         "lines": [("Baa baa little lamb soft and white", "Counting three bags of wool so light"), ("One for the shepherd and one for the loom", "One for the cozy sunny room")]},
    ],
    "LKG": [
        {"title": "తెలుగు అక్షరమాల పాట (Achulu Chant)", "lang": "Telugu", "cat": "Alphabet Song", "bpm": 102, "obj": "Recite అ–అః fluently",
         "lines": [("అ అమ్మ అ ఆవు ఇ ఇల్లు ఈ ఈగ", "Learn sweet Telugu Achulu"), ("ఉ ఉడుత ఊ ఊయల ఋ ఋషి ఎ ఎలుక", "Chant with clear bright voices")]},
        {"title": "దాగుడుమూతల పాట (Dagudumoothalu)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 105, "obj": "Playful traditional game song",
         "lines": [("దాగుడుమూత దండాకోర్", "Hide and seek joyful game"), ("పిల్లి వచ్చే ఎలుక భద్రం", "Be alert and play with friends")]},
        {"title": "Phonics Marching ABC", "lang": "English", "cat": "Alphabet Song", "bpm": 106, "obj": "Match A–Z letters to sounds",
         "lines": [("A says ah for Apple red", "B says buh for Ball instead"), ("C says kuh for happy Cat", "D says duh for Dog on mat")]},
        {"title": "Wheels of Our School Bus", "lang": "English", "cat": "Action Song", "bpm": 110, "obj": "Action verbs & rhythm",
         "lines": [("The wheels on the yellow bus roll around", "All through the happy sunny town"), ("Kids on the bus read books with cheer", "Good morning friends, school is near")]},
    ],
    "UKG": [
        {"title": "కోతి బావ మజా (Kothi Baava Song)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 102, "obj": "Hallulu fluency in rhyme",
         "lines": [("కోతి బావ కొబ్బరి చెట్టు ఎక్కాడు", "Monkey climbed the coconut tree"), ("తీయని కాయలు కిందకు దించాడు", "Shared sweet treats for you and me")]},
        {"title": "చిట్టి పాపాయి కలలు", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 90, "obj": "Soft nasal & vowel flow",
         "lines": [("చిట్టి పాపాయి చక్కగా నవ్వింది", "Little baby smiled so bright"), ("నక్షత్రాలతో కలిసి ఆడుకుంది", "Played with stars in silvery light")]},
        {"title": "Short Vowel Hopscotch", "lang": "English", "cat": "Phonics Song", "bpm": 108, "obj": "Distinguish a-e-i-o-u sounds",
         "lines": [("Short a in cat and bat and hat", "Short e in hen and ten on mat"), ("Short i in pig, short o in dog", "Short u in sunny jumping frog")]},
        {"title": "Rainbow Colors Parade", "lang": "English", "cat": "Colors & Shapes", "bpm": 100, "obj": "Color vocabulary in verse",
         "lines": [("Red orange yellow shining in the sky", "Green blue indigo floating by"), ("Violet completes the rainbow arc", "Lighting up the morning park")]},
    ],
    "Class 1": [
        {"title": "మంచి అలవాట్ల పాట (Good Habits Song)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 100, "obj": "Daily routine words",
         "lines": [("ఉదయమే లేచి దంతధావనం చేద్దాం", "Wake up early, brush teeth clean"), ("శుభ్రమైన బట్టలతో బడికి వెళ్దాం", "Go to school looking fresh and keen")]},
        {"title": "గుణింతాల గానం (Guninthalu Song)", "lang": "Telugu", "cat": "Alphabet Song", "bpm": 98, "obj": "Sing క కా కి కీ కు కూ",
         "lines": [("క కా కి కీ కు కూ కె కే కై", "Master Guninthalu matra sounds"), ("కొ కో కౌ కం కః చక్కగా పలకాలి", "Say every vowel sign clearly")]},
        {"title": "Digraph Sound Beat (Sh-Ch-Th)", "lang": "English", "cat": "Phonics Song", "bpm": 104, "obj": "Blend consonant digraphs",
         "lines": [("Sh says shhh in ship and shell", "Ch says chuh in chair and bell"), ("Th in thumb and wh in whale", "Blend the sounds and never fail")]},
        {"title": "Ten Busy Bees Counting", "lang": "English", "cat": "Numbers Song", "bpm": 106, "obj": "Count 1–10 with verbs",
         "lines": [("One two three bees sip flower dew", "Four five six fly in the blue"), ("Seven eight nine bring honey home", "Ten bees rest inside the comb")]},
    ],
    "Class 2": [
        {"title": "తెలుగు నెలల పాట (Telugu Months)", "lang": "Telugu", "cat": "Telugu Rhyme", "bpm": 96, "obj": "Cultural calendar fluency",
         "lines": [("చైత్రం వైశాఖం వేసవి కాలం", "Chaitra Vaishakha sunny days"), ("శ్రావణం భాద్రపదం వర్షపు జల్లు", "Shravana showers refresh our fields")]},
        {"title": "ఉడుతమ్మ పరుగు (Udutamma Song)", "lang": "Telugu", "cat": "Animals & Nature", "bpm": 104, "obj": "Ottulu pronunciation in song",
         "lines": [("చెట్టు కొమ్మలపై ఉడుతమ్మ పరుగు", "Squirrel dashes up the tree branch"), ("మూడు చారల వీపు ఎంతో అందము", "Three lovely stripes along its back")]},
        {"title": "Blends Builder Song (Bl-Cr-St)", "lang": "English", "cat": "Phonics Song", "bpm": 104, "obj": "Initial consonant blends",
         "lines": [("Bl makes blue and bright black block", "St makes star and ticking clock"), ("Cr makes crisp and crunchy crust", "Learn your blends with joy and trust")]},
        {"title": "Seasons Turn Around", "lang": "English", "cat": "Nature Song", "bpm": 98, "obj": "Seasons vocabulary",
         "lines": [("Spring brings blossoms fresh and green", "Summer shines a golden sheen"), ("Monsoon fills the river wide", "Winter brings cozy fireside")]},
    ],
    "Class 3": [
        {"title": "తెలుగు తల్లికి వందనం", "lang": "Telugu", "cat": "Patriotic Song", "bpm": 92, "obj": "Respectful diction & tone",
         "lines": [("మా తెలుగు తల్లికి మల్లెపూదండ", "A jasmine garland for Telugu Mother"), ("మా కన్న తల్లికి మంగళారతులు", "Loving greetings to our heritage")]},
        {"title": "ఉప్పు కప్పురంబు (Vemana Padyam)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 86, "obj": "First Vemana Padyam rhythm",
         "lines": [("ఉప్పు కప్పురంబు నొక్క పోలికనుండు", "Salt and camphor look alike at first"), ("చూడ చూడ రుచుల జాడ వేరు", "Taste shows true character within")]},
        {"title": "Prefix & Suffix Rhythm", "lang": "English", "cat": "Grammar Song", "bpm": 100, "obj": "Word parts (un-, re-, -ful)",
         "lines": [("Add re- to read, it means read again", "Add un- to lock, open doors for friends"), ("Add -ful to care and hope and joy", "Build big words for every girl and boy")]},
        {"title": "The Friendly Planets Chant", "lang": "English", "cat": "Science Song", "bpm": 102, "obj": "Solar system sequence",
         "lines": [("Mercury Venus Earth and Mars", "Orbit round our glowing star"), ("Jupiter Saturn Uranus Neptune blue", "Eight great planets circling true")]},
    ],
    "Class 4": [
        {"title": "తప్పులెన్నువారు (Vemana Padyam)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 84, "obj": "Self-reflection verse",
         "lines": [("తప్పులెన్నువారు తండోపతండము", "Many find faults in others easily"), ("ఉర్విజనుల కెల్ల నుండు తప్పు", "Every person holds flaws to mend")]},
        {"title": "దేశమును ప్రేమించుమన్నా (Gurajada)", "lang": "Telugu", "cat": "Patriotic Song", "bpm": 94, "obj": "Classic modern Telugu lyric",
         "lines": [("దేశమును ప్రేమించుమన్నా మంచి అన్నది పెంచుమన్నా", "Love the nation and grow goodness"), ("వట్టి మాటలు కట్టిపెట్టోయి గట్టి మేల్ తలపెట్టవోయి", "Replace empty talk with real deeds")]},
        {"title": "Parts of Speech Rap", "lang": "English", "cat": "Grammar Song", "bpm": 104, "obj": "Nouns, verbs & adjectives",
         "lines": [("Nouns name people places and things", "Verbs show action when a bluebird sings"), ("Adjectives paint every word so clear", "Adverbs tell us when and how right here")]},
        {"title": "Song of the Water Cycle", "lang": "English", "cat": "Science Song", "bpm": 96, "obj": "Evaporation & condensation",
         "lines": [("Sun warms ocean water into rising mist", "Cool sky clouds form high where winds persist"), ("Rain falls softly back to hill and stream", "Nature's water cycle is a living team")]},
    ],
    "Class 5": [
        {"title": "అప్పగింతల కంటే అక్షరం గొప్పది (Sumathi)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 84, "obj": "Sumathi Satakam meter",
         "lines": [("ఎప్పుడు సంపద కలిగిన అప్పుడు బంధువులు వత్తురు", "True character stands steady in all times"), ("అనువుగాని చోట అధికులం అనరాదు", "Wisdom values humility everywhere")]},
        {"title": "పల్లె సీమ అందాలు (Village Melody)", "lang": "Telugu", "cat": "Nature Song", "bpm": 94, "obj": "Descriptive Telugu vocabulary",
         "lines": [("పచ్చని పైరులు పారేటి ఏరులు", "Green fields beside flowing streams"), ("పక్షుల కిలకిల పల్లెల్లో వెలుగులు", "Birdsong fills the village morning")]},
        {"title": "Symphony of Courage", "lang": "English", "cat": "Inspirational Verse", "bpm": 94, "obj": "Expressive poetry pacing",
         "lines": [("Do not fear the mountain steep and high", "Every single step brings closer sky"), ("Steady effort lights a hidden spark", "Turning hesitation into mark")]},
        {"title": "River of Curiosity", "lang": "English", "cat": "Nature Poem", "bpm": 92, "obj": "Imagery and cadence",
         "lines": [("From silver spring through canyon deep and wide", "Questions flow just like a rising tide"), ("Seek the answer, test each thoughtful clue", "Knowledge opens worlds forever new")]},
    ],
    "Class 6": [
        {"title": "చదువని వాడజ్ఞుండగు (Bhaskara Satakam)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 82, "obj": "Classical moral padyam",
         "lines": [("చదువని వాడజ్ఞుండగు చదివిన సదసద్వివేక చతురత కలుగున్", "Learning awakens discernment and wisdom"), ("చదువగ వలయును జనులకు చదివించెద నాదరింపన్", "Education empowers every citizen")]},
        {"title": "నవభారత నిర్మితి గీతం", "lang": "Telugu", "cat": "Inspirational Verse", "bpm": 92, "obj": "Civic duty in verse",
         "lines": [("విజ్ఞాన దీపంతో చీకట్లు చీల్చుదాం", "Light the lamp of knowledge and clarity"), ("సమైక్య భావంతో నవభారతం నిర్మిద్దాం", "Build a united future together")]},
        {"title": "Builders of Tomorrow", "lang": "English", "cat": "Scholarly Poetry", "bpm": 90, "obj": "Balanced poetic meter",
         "lines": [("Not by chance are noble bridges wrought", "Brick by brick with discipline and thought"), ("Hands that labor with a truthful mind", "Leave a better world for all mankind")]},
        {"title": "Echoes of Ancient Stars", "lang": "English", "cat": "Science Verse", "bpm": 88, "obj": "Scientific imagination",
         "lines": [("Light travels years across the silent dark", "Carrying history in every spark"), ("Telescopes decode what galaxies say", "Mapping cosmos from yesterday to today")]},
    ],
    "Class 7": [
        {"title": "బలవంతుడ నాకేమని (Sumathi Satakam)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 82, "obj": "Humility & strategy padyam",
         "lines": [("బలవంతుడ నాకేమని పలువురతో నిగ్రహించి పలుకుట మేలా", "Strength should never invite arrogance"), ("బలవంతమైన సర్పము చలిచీమల చేత చిక్కి చావదె సుమతీ", "Even the mighty cobra falls to united ants")]},
        {"title": "గోదావరి గీతం (Godavari Ode)", "lang": "Telugu", "cat": "Nature Poem", "bpm": 90, "obj": "River heritage lyrics",
         "lines": [("సహ్యాద్రి శిఖరాన పుట్టిన గోదారి", "Born on Sahyadri's noble peaks"), ("కోటి పంటలకు జీవనాధారి", "Lifeline of countless golden harvests")]},
        {"title": "The Compass of Conscience", "lang": "English", "cat": "Scholarly Poetry", "bpm": 88, "obj": "Ethics in verse",
         "lines": [("When crowded voices urge an easy bend", "Hold the compass true unto the end"), ("Truth may walk a quiet rocky lane", "Yet brings peace no falsehood can attain")]},
        {"title": "Rhythm of the Monsoon Wind", "lang": "English", "cat": "Nature Poem", "bpm": 94, "obj": "Alliteration & mood",
         "lines": [("Thunder drums across the copper sky", "Petrichor ascends as swallows fly"), ("Parched earth drinks the silver symphony", "Waking seeds to green serenity")]},
    ],
    "Class 8": [
        {"title": "శ్రీకైవల్య పదంబు చేరుటకునై (Potana)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 80, "obj": "Potana Bhagavatam meter",
         "lines": [("కమలాక్షు నర్చించు కరములు కరములు", "Hands that serve with devotion shine true"), ("విమల మతి చదువుల వినయమే భూషణం", "Humility crowns every scholar's learning")]},
        {"title": "విజ్ఞాన వికాస గేయం", "lang": "Telugu", "cat": "Science Verse", "bpm": 92, "obj": "Scientific temper song",
         "lines": [("ప్రశ్నతో మొదలగును ప్రగతి యొక్క బాట", "Progress begins with an honest question"), ("పరిశోధనే తెచ్చు సమాజానికి వెలుగు", "Research brings light to society")]},
        {"title": "Ode to Perseverance", "lang": "English", "cat": "Scholarly Poetry", "bpm": 88, "obj": "Sonnet-style cadence",
         "lines": [("The marble yields not to a single blow", "Patient chisels shape the form below"), ("Fail not when the first draft seems unclear", "Mastery greets those who persevere")]},
        {"title": "Voices of the Forest Canopy", "emoji": "🌿", "lang": "English", "cat": "Ecology Verse", "bpm": 90, "obj": "Metaphor & rhythm",
         "lines": [("Roots exchange their whispers underground", "Canopies catch sunlight without sound"), ("Guard the wild weave of leaf and stream", "Balance keeps alive our planet's dream")]},
    ],
    "Class 9": [
        {"title": "చదువది యెంత గల్గిన (Bhaskara)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 80, "obj": "Respecting wise counsel",
         "lines": [("చదువది యెంత గల్గిన రసజ్ఞత ఇంచుక చాలకున్న నా", "Knowledge needs sensitivity and grace"), ("సుమధుర వాక్కులే సభకు అందము", "Thoughtful words grace every assembly")]},
        {"title": "సమతా స్ఫూర్తి గీతం", "lang": "Telugu", "cat": "Civic Verse", "bpm": 90, "obj": "Constitutional harmony",
         "lines": [("అందరం సమానమని చాటుదాము నేడు", "Proclaim equality and dignity today"), ("సౌభ్రాతృత్వమే మన జాతి బలం చూడు", "Brotherhood is our enduring strength")]},
        {"title": "The Candle and the Prism", "lang": "English", "cat": "Science & Philosophy", "bpm": 88, "obj": "Symbolism & enjambment",
         "lines": [("One clear flame meets crystal angled glass", "Seven hidden colors softly pass"), ("So does inquiry split a single fact", "Into truths no prejudice can tract")]},
        {"title": "Footsteps on Lunar Dust", "lang": "English", "cat": "Modern Verse", "bpm": 90, "obj": "Narrative poetry",
         "lines": [("Centuries of stargazers drew the silver sphere", "Now telemetry whispers orbits crystal clear"), ("Yet the finest voyage starts inside a book", "Where a young student takes a second look")]},
    ],
    "Class 10": [
        {"title": "దాశరథి శతక స్ఫూర్తి పద్యం", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 80, "obj": "Classical prosody mastery",
         "lines": [("ధీరుడు కష్టములన్ సహింపగలడు నిశ్చల మతిన్", "The resolute spirit endures trials calmly"), ("సత్య మార్గమున నడుచుటే పరమ ధర్మము", "Walking the path of truth is highest duty")]},
        {"title": "మానవతా సందేశ గీతం", "lang": "Telugu", "cat": "Philosophical Song", "bpm": 88, "obj": "Poetic articulation",
         "lines": [("అక్షరమే ఆయుధమై అజ్ఞానాన్ని గెలుద్దాం", "Let literacy conquer ignorance everywhere"), ("కరుణతో కూడిన విజ్ఞానం లోకానికి అందిద్దాం", "Offer compassionate wisdom to the world")]},
        {"title": "If Truth Be Your Anchor", "lang": "English", "cat": "Board-Level Poetry", "bpm": 86, "obj": "Oratorical cadence",
         "lines": [("When winds of haste demand a hollow praise", "Anchor your conviction through the haze"), ("Measure triumph not by loud applause", "But faithful service to a worthy cause")]},
        {"title": "Song of the Unwritten Page", "lang": "English", "cat": "Reflective Verse", "bpm": 88, "obj": "Reflective graduation verse",
         "lines": [("Behind you lie ten years of earnest climb", "Letters turned to wisdom shaped by time"), ("Step forward boldly, pen and voice aligned", "To author chapters worthy of mankind")]},
    ],
}


def get_rhymes_for_class(class_level: str, language: str = "All") -> List[Dict[str, Any]]:
    cls = class_level if class_level in _CLASS_META else "Class 4"
    stage = _CLASS_META[cls]["stage"]
    melody = [261.63, 293.66, 329.63, 392.00, 440.00, 392.00, 329.63]
    out: List[Dict[str, Any]] = []
    for idx, sp in enumerate(_CLASS_RHYMES_SPECS[cls]):
        if language != "All" and sp["lang"] != language:
            continue
        lyrics = [{"line": l1, "sub": l2} for l1, l2 in sp["lines"]]
        out.append({
            "id": f"rh_{cls.lower().replace(' ', '_')}_{idx+1}",
            "title": sp["title"],
            "language": sp["lang"],
            "category": sp["cat"],
            "class_level": cls,
            "age_band": f"{cls} ({_CLASS_META[cls]['age']})",
            "tempo_bpm": sp["bpm"],
            "melody_notes": melody,
            "melody_hz": melody,
            "lyrics": lyrics,
            "learning_objective": sp["obj"],
            "shelf_tags": [cls, f"{sp['lang']} Rhymes", sp["cat"], stage.title()],
        })
    return out


# ==============================================================================
# 336 DISTINCT SPELLING WORDS (14 CLASSES x 12 TELUGU + 12 ENGLISH)
# ==============================================================================
_ENGLISH_SPELLING: Dict[str, List[tuple]] = {
    "Pre-Primary": [
        ("cat", "k-a-t", "A furry pet that meows"), ("dog", "d-o-g", "A friendly pet that barks"),
        ("sun", "s-u-n", "Shines bright in the sky"), ("hat", "h-a-t", "Worn on the head"),
        ("cup", "c-u-p", "Used to drink milk"), ("bed", "b-e-d", "Where we sleep"),
        ("pen", "p-e-n", "Used to write"), ("bus", "b-u-s", "Takes kids to school"),
        ("fan", "f-a-n", "Gives cool air"), ("bag", "b-a-g", "Carries your books"),
        ("box", "b-o-x", "Holds toys neatly"), ("red", "r-e-d", "Color of an apple"),
    ],
    "Nursery": [
        ("ball", "b-a-l-l", "Round toy to bounce"), ("tree", "t-r-e-e", "Tall plant with leaves"),
        ("fish", "f-i-s-h", "Swims in water"), ("bird", "b-i-r-d", "Flies with wings"),
        ("milk", "m-i-l-k", "Healthy white drink"), ("star", "s-t-a-r", "Twinkles at night"),
        ("moon", "m-o-o-n", "Shines in night sky"), ("cake", "c-a-k-e", "Sweet birthday treat"),
        ("book", "b-o-o-k", "Has pages to read"), ("duck", "d-u-c-k", "Says quack in a pond"),
        ("frog", "f-r-o-g", "Green jumper near ponds"), ("kite", "k-i-t-e", "Flies high in wind"),
    ],
    "LKG": [
        ("apple", "ap-ple", "Crunchy red fruit"), ("mango", "man-go", "Sweet yellow king of fruits"),
        ("house", "hou-se", "Home where family lives"), ("water", "wa-ter", "We drink to stay fresh"),
        ("green", "gr-ee-n", "Color of fresh leaves"), ("smile", "smi-le", "Happy look on face"),
        ("cloud", "cl-ou-d", "Floats white in sky"), ("train", "tr-ai-n", "Runs on iron tracks"),
        ("clock", "cl-o-ck", "Tells us the time"), ("plant", "pl-a-nt", "Grows from a seed"),
        ("sheep", "sh-ee-p", "Gives us soft wool"), ("chair", "ch-ai-r", "Seat with four legs"),
    ],
    "UKG": [
        ("school", "sch-ool", "Place where we learn"), ("friend", "fri-end", "Someone who plays kindly"),
        ("garden", "gar-den", "Place full of flowers"), ("yellow", "yel-low", "Bright color of a sunflower"),
        ("rabbit", "rab-bit", "Hops with long ears"), ("monkey", "mon-key", "Loves climbing trees"),
        ("orange", "or-ange", "Juicy citrus fruit"), ("pencil", "pen-cil", "Writes and can erase"),
        ("basket", "bas-ket", "Carries fruits or flowers"), ("window", "win-dow", "Lets sunlight inside"),
        ("pocket", "pock-et", "Small pouch on clothes"), ("bright", "br-ight", "Shining with strong light"),
    ],
    "Class 1": [
        ("teacher", "tea-cher", "Guides students in class"), ("morning", "mor-ning", "Start of a fresh day"),
        ("rainbow", "rain-bow", "Seven colored arc in sky"), ("village", "vil-lage", "Peaceful rural town"),
        ("pebbles", "peb-bles", "Smooth little stones"), ("feather", "fea-ther", "Light cover on a bird"),
        ("kitchen", "kit-chen", "Room where food is cooked"), ("blanket", "blan-ket", "Keeps you warm at night"),
        ("dolphin", "dol-phin", "Smart ocean swimmer"), ("lantern", "lan-tern", "Portable light lamp"),
        ("pumpkin", "pump-kin", "Big round orange vegetable"), ("picture", "pic-ture", "Drawn or printed image"),
    ],
    "Class 2": [
        ("library", "li-bra-ry", "Quiet room full of books"), ("harvest", "har-vest", "Gathering ripe crops"),
        ("journey", "jour-ney", "Travel from place to place"), ("courage", "cou-rage", "Bravery to do what is right"),
        ("honesty", "hon-es-ty", "Speaking the truth always"), ("whisper", "whis-per", "Speak very softly"),
        ("coconut", "co-co-nut", "Hard shell with sweet water"), ("bicycle", "bi-cy-cle", "Two-wheeled pedal ride"),
        ("sparrow", "spar-row", "Small chirpy brown bird"), ("compass", "com-pass", "Shows north south east west"),
        ("treasure", "trea-sure", "Something very valuable"), ("thunder", "thun-der", "Loud sound during storm"),
    ],
    "Class 3": [
        ("beautiful", "beau-ti-ful", "Pleasing and lovely"), ("knowledge", "know-ledge", "Understanding gained by learning"),
        ("elephant", "el-e-phant", "Largest land animal"), ("mountain", "moun-tain", "Very high rocky landform"),
        ("umbrella", "um-brel-la", "Protects from rain or sun"), ("festival", "fes-ti-val", "Joyful celebration day"),
        ("grateful", "grate-ful", "Feeling thankful"), ("calendar", "cal-en-dar", "Shows days and months"),
        ("hospital", "hos-pi-tal", "Place where doctors treat"), ("squirrel", "squir-rel", "Bushy-tailed nut collector"),
        ("diamond", "di-a-mond", "Sparkling hard gemstone"), ("distance", "dis-tance", "Space between two places"),
    ],
    "Class 4": [
        ("adventure", "ad-ven-ture", "Exciting new experience"), ("celebrate", "cel-e-brate", "Enjoy a special occasion"),
        ("butterfly", "but-ter-fly", "Colorful winged insect"), ("volunteer", "vol-un-teer", "Helper who serves freely"),
        ("discipline", "dis-ci-pline", "Self-control and order"), ("tradition", "tra-di-tion", "Custom passed down"),
        ("curiosity", "cu-ri-os-i-ty", "Eagerness to learn"), ("character", "char-ac-ter", "Moral qualities of a person"),
        ("neighborhood", "neigh-bor-hood", "Community around your home"), ("orchestra", "or-ches-tra", "Group playing music together"),
        ("telescope", "tel-e-scope", "Instrument to view distant stars"), ("invention", "in-ven-tion", "New useful creation"),
    ],
    "Class 5": [
        ("environment", "en-vi-ron-ment", "Natural world around us"), ("electricity", "e-lec-tric-i-ty", "Power lighting homes"),
        ("temperature", "tem-per-a-ture", "Measure of heat or cold"), ("imagination", "i-mag-i-na-tion", "Forming new ideas in mind"),
        ("achievement", "a-chieve-ment", "Goal reached through effort"), ("generation", "gen-er-a-tion", "People born around same time"),
        ("protection", "pro-tec-tion", "Keeping safe from harm"), ("nutrition", "nu-tri-tion", "Healthy nourishment in food"),
        ("confidence", "con-fi-dence", "Calm belief in your ability"), ("literature", "lit-er-a-ture", "Written stories and poetry"),
        ("government", "gov-ern-ment", "System that leads a nation"), ("atmosphere", "at-mos-phere", "Layer of air around Earth"),
    ],
    "Class 6": [
        ("architecture", "ar-chi-tec-ture", "Art and science of buildings"), ("punctuation", "punc-tu-a-tion", "Marks like comma and period"),
        ("democracy", "de-moc-ra-cy", "Government by the people"), ("microscope", "mi-cro-scope", "Lens to see tiny cells"),
        ("conservation", "con-ser-va-tion", "Saving resources carefully"), ("agriculture", "ag-ri-cul-ture", "Farming crops and soil care"),
        ("translation", "trans-la-tion", "Turning text to another language"), ("sculpture", "sculp-ture", "Carved stone or clay art"),
        ("peninsula", "pen-in-su-la", "Land bordered by water on 3 sides"), ("symphony", "sym-pho-ny", "Long musical composition"),
        ("hemisphere", "hem-i-sphere", "Half of the Earth globe"), ("perseverance", "per-se-ver-ance", "Continuing despite difficulty"),
    ],
    "Class 7": [
        ("photosynthesis", "pho-to-syn-the-sis", "Plants making food with sunlight"), ("constitution", "con-sti-tu-tion", "Supreme law of a country"),
        ("evaporation", "e-vap-o-ra-tion", "Liquid turning into vapor"), ("archaeology", "ar-chae-ol-o-gy", "Study of ancient remains"),
        ("acceleration", "ac-cel-er-a-tion", "Rate of change of velocity"), ("responsibility", "re-spon-si-bil-i-ty", "Duty one is expected to fulfill"),
        ("civilization", "civ-i-li-za-tion", "Advanced human society"), ("perspective", "per-spec-tive", "Particular way of viewing"),
        ("biodegradable", "bi-o-de-grad-a-ble", "Breaks down naturally"), ("collaboration", "col-lab-o-ra-tion", "Working together toward a goal"),
        ("articulation", "ar-tic-u-la-tion", "Clear pronunciation of speech"), ("observatory", "ob-ser-va-to-ry", "Station equipped to study sky"),
    ],
    "Class 8": [
        ("biodiversity", "bi-o-di-ver-si-ty", "Variety of life in an ecosystem"), ("precipitation", "pre-cip-i-ta-tion", "Rain, snow, or hail falling"),
        ("thermometer", "ther-mom-e-ter", "Device measuring temperature"), ("metamorphosis", "met-a-mor-pho-sis", "Biological transformation"),
        ("infrastructure", "in-fra-struc-ture", "Roads, power, and public systems"), ("parliamentary", "par-lia-men-ta-ry", "Relating to elected legislature"),
        ("entrepreneur", "en-tre-pre-neur", "Founder starting an enterprise"), ("sustainability", "sus-tain-a-bil-i-ty", "Using resources without depletion"),
        ("chronological", "chron-o-log-i-cal", "Arranged in time order"), ("equilibrium", "e-qui-lib-ri-um", "State of balanced stability"),
        ("electromagnetic", "e-lec-tro-mag-net-ic", "Linked electric and magnetic waves"), ("interpretation", "in-ter-pre-ta-tion", "Explaining meaning clearly"),
    ],
    "Class 9": [
        ("thermodynamics", "ther-mo-dy-nam-ics", "Physics of heat and energy"), ("jurisprudence", "ju-ris-pru-dence", "Philosophy and science of law"),
        ("philosophical", "phil-o-soph-i-cal", "Seeking fundamental truth"), ("sovereignty", "sov-er-eign-ty", "Supreme self-governing authority"),
        ("spectroscopy", "spec-tros-co-py", "Analyzing light spectra"), ("globalization", "glob-al-i-za-tion", "Worldwide economic integration"),
        ("authenticity", "au-then-tic-i-ty", "Quality of being genuine"), ("conscientious", "con-sci-en-tious", "Thorough and guided by conscience"),
        ("anthropology", "an-thro-pol-o-gy", "Study of human cultures"), ("epistemology", "e-pis-te-mol-o-gy", "Theory of knowledge"),
        ("nanotechnology", "nan-o-tech-nol-o-gy", "Engineering at atomic scale"), ("reconciliation", "rec-on-cil-i-a-tion", "Restoring harmony and agreement"),
    ],
    "Class 10": [
        ("electrochemical", "e-lec-tro-chem-i-cal", "Linking electricity and chemistry"), ("constitutionalism", "con-sti-tu-tion-al-ism", "Governance bound by constitution"),
        ("environmentalism", "en-vi-ron-men-tal-ism", "Advocacy protecting ecosystems"), ("disproportionate", "dis-pro-por-tion-ate", "Out of proper balance or ratio"),
        ("interdisciplinary", "in-ter-dis-ci-pli-nar-y", "Combining multiple fields of study"), ("accountability", "ac-count-a-bil-i-ty", "Answerability for decisions"),
        ("historiography", "his-to-ri-og-ra-phy", "Methods of writing history"), ("semiconductor", "sem-i-con-duc-tor", "Material powering microchips"),
        ("authoritarianism", "au-thor-i-tar-i-an-ism", "Concentrated unaccountable power"), ("phenomenological", "phe-nom-e-no-log-i-cal", "Analyzing lived experience"),
        ("telecommunications", "tel-e-com-mu-ni-ca-tions", "Long-distance signal transmission"), ("internationalization", "in-ter-na-tion-al-i-za-tion", "Designing across cultures"),
    ],
}

_TELUGU_SPELLING: Dict[str, List[tuple]] = {
    "Pre-Primary": [
        ("అమ్మ", "అ + మ్మ", "Mother"), ("ఆవు", "ఆ + వు", "Cow"),
        ("ఇల్లు", "ఇ + ల్లు", "House"), ("ఈగ", "ఈ + గ", "Fly"),
        ("ఓడ", "ఓ + డ", "Ship"), ("కల", "క + ల", "Dream"),
        ("గద", "గ + ద", "Mace / Club"), ("జడ", "జ + డ", "Braid"),
        ("తల", "త + ల", "Head"), ("నగ", "న + గ", "Ornament"),
        ("పలక", "ప + ల + క", "Slate"), ("బంతి", "బం + తి", "Ball"),
    ],
    "Nursery": [
        ("ఉడుత", "ఉ + డు + త", "Squirrel"), ("ఊయల", "ఊ + య + ల", "Cradle / Swing"),
        ("ఎలుక", "ఎ + లు + క", "Mouse"), ("ఏనుగు", "ఏ + ను + గు", "Elephant"),
        ("ఒంటె", "ఒం + టె", "Camel"), ("అరటి", "అ + ర + టి", "Banana"),
        ("కమలం", "క + మ + లం", "Lotus"), ("పిల్లి", "పి + ల్లి", "Cat"),
        ("కుక్క", "కు + క్క", "Dog"), ("పాలు", "పా + లు", "Milk"),
        ("చేప", "చే + ప", "Fish"), ("పండు", "పం + డు", "Fruit"),
    ],
    "LKG": [
        ("ఋషి", "ఋ + షి", "Sage"), ("ఐదు", "ఐ + దు", "Five"),
        ("ఔషధం", "ఔ + ష + ధం", "Medicine"), ("అంగడి", "అం + గ + డి", "Shop"),
        ("గిలక", "గి + ల + క", "Rattle"), ("చెట్టు", "చె + ట్టు", "Tree"),
        ("పక్షి", "ప + క్షి", "Bird"), ("పూలు", "పూ + లు", "Flowers"),
        ("నది", "న + ది", "River"), ("కొండ", "కొం + డ", "Hill"),
        ("వెన్నెల", "వె + న్నె + ల", "Moonlight"), ("చందమామ", "చం + ద + మా + మ", "Moon"),
    ],
    "UKG": [
        ("సింహం", "సిం + హం", "Lion"), ("జింక", "జిం + క", "Deer"),
        ("నెమలి", "నె + మ + లి", "Peacock"), ("రామచిలుక", "రా + మ + చి + లు + క", "Parrot"),
        ("తాబేలు", "తా + బే + లు", "Tortoise"), ("కుందేలు", "కుం + దే + లు", "Rabbit"),
        ("మొక్క", "మొ + క్క", "Plant"), ("పుస్తకం", "పు + స్త + కం", "Book"),
        ("కలం", "క + లం", "Pen"), ("బడి", "బ + డి", "School"),
        ("తోట", "తో + ట", "Garden"), ("ఆకాశం", "ఆ + కా + శం", "Sky"),
    ],
    "Class 1": [
        ("సూర్యుడు", "సూ + ర్యు + డు", "Sun"), ("మేఘం", "మే + ఘం", "Cloud"),
        ("వర్షం", "వ + ర్షం", "Rain"), ("సముద్రం", "స + ము + ద్రం", "Ocean"),
        ("భూమి", "భూ + మి", "Earth"), ("మిత్రుడు", "మి + త్రు + డు", "Friend"),
        ("గురువు", "గు + రు + వు", "Teacher"), ("విద్యార్థి", "వి + ద్యా + ర్థి", "Student"),
        ("ఆహారం", "ఆ + హా + రం", "Food"), ("వస్త్రం", "వ + స్త్రం", "Cloth"),
        ("దీపం", "దీ + పం", "Lamp"), ("గంట", "గం + ట", "Bell"),
    ],
    "Class 2": [
        ("ఇంద్రధనుస్సు", "ఇం + ద్ర + ధ + ను + స్సు", "Rainbow"), ("సీతాకోకచిలుక", "సీ + తా + కో + క + చి + లు + క", "Butterfly"),
        ("నక్షత్రం", "న + క్ష + త్రం", "Star"), ("పండుగ", "పం + డు + గ", "Festival"),
        ("రైతు", "రై + తు", "Farmer"), ("పంట", "పం + ట", "Crop"),
        ("ధైర్యం", "ధై + ర్యం", "Courage"), ("సహాయం", "స + హా + యం", "Help"),
        ("నిజాయితీ", "ని + జా + యి + తీ", "Honesty"), ("గౌరవం", "గౌ + ర + వం", "Respect"),
        ("ఆనందం", "ఆ + నం + దం", "Happiness"), ("ప్రయాణం", "ప్ర + యా + ణం", "Journey"),
    ],
    "Class 3": [
        ("గ్రంథాలయం", "గ్రం + థా + ల + యం", "Library"), ("పాఠశాల", "పా + ఠ + శా + ల", "School"),
        ("తెలుగుతల్లి", "తె + లు + గు + త + ల్లి", "Telugu Mother"), ("వసంతకాలం", "వ + సం + త + కా + లం", "Spring season"),
        ("కృషి", "కృ + షి", "Hard work"), ("ప్రతిభ", "ప్ర + తి + భ", "Talent"),
        ("సువాసన", "సు + వా + స + న", "Fragrance"), ("బంగారం", "బం + గా + రం", "Gold"),
        ("జ్ఞానం", "జ్ఞా + నం", "Knowledge"), ("వినయం", "వి + న + యం", "Humility"),
        ("ఐకమత్యం", "ఐ + క + మ + త్యం", "Unity"), ("విజయం", "వి + జ + యం", "Victory"),
    ],
    "Class 4": [
        ("పరిశుభ్రత", "ప + రి + శు + భ్ర + త", "Cleanliness"), ("దేశభక్తి", "దే + శ + భ + క్తి", "Patriotism"),
        ("సమయస్ఫూర్తి", "స + మ + య + స్ఫూ + ర్తి", "Presence of mind"), ("ప్రోత్సాహం", "ప్రో + త్సా + హం", "Encouragement"),
        ("ఉద్యానవనం", "ఉ + ద్యా + న + వ + నం", "Park / Garden"), ("విద్యుత్తు", "వి + ద్యు + త్తు", "Electricity"),
        ("వాతావరణం", "వా + తా + వ + ర + ణం", "Weather"), ("సహనశీలత", "స + హ + న + శీ + ల + త", "Patience"),
        ("చిరుధాన్యాలు", "చి + రు + ధా + న్యా + లు", "Millets"), ("కుటుంబం", "కు + టും + బం", "Family"),
        ("సంగీతం", "సం + గీ + తం", "Music"), ("చిత్రలేఖనం", "చి + త్ర + లే + ఖ + నం", "Drawing"),
    ],
    "Class 5": [
        ("పర్యావరణం", "ప + ర్యా + వ + ర + ణం", "Environment"), ("భూగర్భజలం", "భూ + గ + ర్భ + జ + లం", "Groundwater"),
        ("సంస్కృతి", "సం + స్కృ + తి", "Culture"), ("సంప్రదాయం", "సం + ప్ర + దా + యం", "Tradition"),
        ("ఆరోగ్యకరం", "ఆ + రో + గ్య + క + రం", "Healthy"), ("కష్టజీవి", "క + ష్ట + జీ + వి", "Hard worker"),
        ("విజ్ఞానశాస్త్రం", "వి + జ్ఞా + న + శా + స్త్రం", "Science"), ("గణితశాస్త్రం", "గ + ణి + త + శా + స్త్రం", "Mathematics"),
        ("విశాలహృదయం", "వి + శా + ల + హృ + ద + యం", "Generosity"), ("స్వతంత్రం", "స్వ + తం + త్రం", "Freedom"),
        ("ప్రకాశవంతం", "ప్ర + కా + శ + వం + తం", "Radiant"), ("బాధ్యత", "బా + ధ్య + త", "Responsibility"),
    ],
    "Class 6": [
        ("శిల్పకళ", "శి + ల్ప + క + ళ", "Sculpture art"), ("నిస్వార్థం", "ని + స్వా + ర్థం", "Selflessness"),
        ("ప్రాచీనత", "ప్రా + చీ + న + త", "Antiquity"), ("అక్షరాస్యత", "అ + క్ష + రా + స్య + త", "Literacy"),
        ("సమగ్రత", "స + మ + గ్ర + త", "Integrity"), ("సుస్థిరత", "సు + స్థి + ర + త", "Sustainability"),
        ("మానవత్వం", "మా + న + వ + త్వం", "Humanity"), ("ఆతిథ్యం", "ఆ + తి + థ్యం", "Hospitality"),
        ("ధార్మికత", "ధా + ర్మి + క + త", "Righteousness"), ("పౌరుషం", "పౌ + రు + షం", "Valor"),
        ("ఉత్సాహం", "ఉ + త్సా + హం", "Enthusiasm"), ("చైతన్యం", "చై + త + న్య + ం", "Consciousness"),
    ],
    "Class 7": [
        ("చారిత్రాత్మకం", "చా + రి + త్రా + త్మ + కం", "Historical"), ("జీవనాధారం", "జీ + వ + నా + ధా + రం", "Livelihood"),
        ("వివేచన", "వి + వే + చ + న", "Discernment"), ("సృజనాత్మకత", "సృ + జ + నా + త్మ + క + త", "Creativity"),
        ("ఉపగ్రహం", "ఉ + ప + గ్ర + హం", "Satellite"), ("కిరణజన్య", "కి + ర + ణ + జ + న్య", "Photosynthetic"),
        ("వ్యాకరణం", "వ్యా + క + ర + ణం", "Grammar"), ("అలంకారం", "అ + లం + కా + రం", "Poetic ornament"),
        ("సమాసం", "స + మా + సం", "Compound word"), ("సంధి", "సం + ధి", "Phonetic junction"),
        ("కవిత్వం", "క + వి + త్వం", "Poetry"), ("సమాలోచన", "స + మా + లో + చ + న", "Deliberation"),
    ],
    "Class 8": [
        ("ఆవిష్కరణ", "ఆ + వి + ష్క + ర + ణ", "Invention"), ("విక్షేపణం", "వి + క్షే + ప + ణం", "Scattering / Dispersion"),
        ("సౌరశక్తి", "సౌ + ర + శ + క్తి", "Solar energy"), ("జీవవైవిధ్యం", "జీ + వ + వై + వి + ధ్యా + ం", "Biodiversity"),
        ("మాతృభాష", "మా + తృ + భా + ష", "Mother tongue"), ("సాహిత్యం", "సా + హి + త్యం", "Literature"),
        ("నిర్మాణం", "ని + ర్మా + ణం", "Construction"), ("పరిశోధన", "ప + రి + శో + ధ + న", "Research"),
        ("ప్రజాస్వామ్యం", "ప్ర + జా + స్వా + మ్యం", "Democracy"), ("రాజ్యాంగం", "రా + జ్యాం + గం", "Constitution"),
        ("సమతుల్యత", "స + మ + తు + ల్య + త", "Equilibrium"), ("సాంకేతికత", "సాం + కే + తి + క + త", "Technology"),
    ],
    "Class 9": [
        ("సౌభ్రాతృత్వం", "సౌ + భ్రా + తృ + త్వం", "Brotherhood"), ("పారిశ్రామికం", "పా + రి + శ్రా + మి + కం", "Industrial"),
        ("విమర్శనాత్మకం", "వి + మ + ర్శ + నా + త్మ + కం", "Critical / Analytical"), ("ధ్రువీకరణ", "ధ్రు + వీ + క + ర + ణ", "Verification"),
        ("పునరుత్పాదక", "పు + న + రు + త్పా + ద + క", "Renewable"), ("గగనయానం", "గ + గ + న + యా + నం", "Spaceflight"),
        ("న్యాయవ్యవస్థ", "న్యా + య + వ్య + వ + స్థ", "Judiciary"), ("ఆర్థికశాస్త్రం", "ఆ + ర్థి + క + శా + స్త్రం", "Economics"),
        ("స్వావలంబన", "స్వా + వ + లం + బ + న", "Self-reliance"), ("సార్వభౌమాధికారం", "సా + ర్వ + భౌ + మా + ధి + కా + రం", "Sovereignty"),
        ("సమైక్యత", "స + మై + క్య + త", "National integration"), ("తార్కికత", "తా + ర్కి + క + త", "Logical reasoning"),
    ],
    "Class 10": [
        ("విశ్వవిద్యాలయం", "వి + శ్వ + వి + ద్యా + ల + యం", "University"), ("అంతరిక్షయానం", "అం + త + రి + క్ష + యా + నం", "Space exploration"),
        ("సూక్ష్మజీవశాస్త్రం", "సూ + క్ష్మ + జీ + వ + శా + స్త్రం", "Microbiology"), ("పరిణామక్రమం", "ప + రి + ణా + మ + క్ర + మం", "Evolutionary order"),
        ("నైతికవిలువలు", "నై + తి + క + వి + లు + వ + లు", "Ethical values"), ("పారదర్శకత", "పా + ర + ద + ర్శ + క + త", "Transparency"),
        ("జవాబుదారీతనం", "జ + వా + బు + దా + రీ + త + నం", "Accountability"), ("సమగ్రదృష్టి", "స + మ + గ్ర + దృ + ష్టి", "Holistic vision"),
        ("సామాజికన్యాయం", "సా + మా + జి + క + న్యా + యం", "Social justice"), ("భావప్రకటన", "భా + వ + ప్ర + క + ట + న", "Freedom of expression"),
        ("మహాత్మాగాంధీ", "మ + హా + త్మా + గాం + ధీ", "Mahatma Gandhi"), ("పరిపూర్ణత", "ప + రి + పూ + ర్ణ + త", "Perfection / Wholeness"),
    ],
}


def get_spelling_words_for_class(class_level: str, language: str = "English") -> List[Dict[str, str]]:
    cls = class_level if class_level in _CLASS_META else "Class 4"
    lang = "Telugu" if str(language).lower().startswith("te") else "English"
    src = _TELUGU_SPELLING[cls] if lang == "Telugu" else _ENGLISH_SPELLING[cls]
    return [
        {"word": w, "hint": h, "meaning": m, "class_level": cls, "language": lang}
        for w, h, m in src
    ]
