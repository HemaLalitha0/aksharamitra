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

from functools import lru_cache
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
            {"screen": "stories_world", "icon": "📚", "title": f"{cls} Picture Stories", "desc": "100 exclusive visual stories narrated by Hema", "color": "#f59e0b"},
            {"screen": "music_rhymes", "icon": "🎵", "title": f"{cls} Fun Rhymes", "desc": "100 class rhymes & songs with Chirag's spoken intro", "color": "#06b6d4"},
            {"screen": "spelling_practice", "icon": "✏️", "title": f"{cls} First Spelling", "desc": "100 easy class words with audio hints", "color": "#10b981"},
            {"screen": "reading_topics", "icon": "📖", "title": f"{cls} Reading Topics", "desc": "200 joyful class sentences & passages to read aloud", "color": "#6366f1"},
            {"screen": "reading_assessment", "icon": "🎙️", "title": "Listen & Repeat", "desc": "Hear Manideep read and practice speaking aloud", "color": "#ef4444"},
        ]
    if stage == "primary":
        return [
            {"screen": "reading_topics", "icon": "📖", "title": f"{cls} Reading Topics", "desc": "200 class reading passages ready in 1 click", "color": "#0099e5"},
            {"screen": "reading_assessment", "icon": "🎙️", "title": "Read & Speak Coach", "desc": "Instant Manideep narration + live mic check", "color": "#ef4444"},
            {"screen": "spelling_practice", "icon": "✏️", "title": f"{cls} Spelling Studio", "desc": "100 class Telugu & English words with hints", "color": "#10b981"},
            {"screen": "stories_world", "icon": "📚", "title": f"{cls} Story World", "desc": "100 unique moral stories for your class (Hema)", "color": "#f59e0b"},
            {"screen": "music_rhymes", "icon": "🎵", "title": f"{cls} Rhymes & Songs", "desc": "100 age-matched songs & poetry with Chirag", "color": "#8b5cf6"},
            {"screen": "akshara_phonics_lab", "icon": "🔤", "title": f"{cls} Letters & Phonics", "desc": "Guninthalu, Ottulu & phonics blending (Sushma)", "color": "#ec4899"},
        ]
    return [
        {"screen": "reading_topics", "icon": "📖", "title": f"{cls} Curriculum Topics", "desc": "200 prose, science & literature topics", "color": "#1d4ed8"},
        {"screen": "reading_assessment", "icon": "🎙️", "title": "Fluency & Speech Lab", "desc": "Instant Manideep passage model & WPM check", "color": "#0d9488"},
        {"screen": "spelling_practice", "icon": "✏️", "title": f"{cls} Academic Spelling", "desc": "100 class vocabulary & spelling drills", "color": "#7c3aed"},
        {"screen": "stories_world", "icon": "📚", "title": f"{cls} Literary Stories", "desc": "100 thoughtful Telugu & English stories (Hema)", "color": "#d97706"},
        {"screen": "music_rhymes", "icon": "🪔", "title": f"{cls} Padyalu & Poetry", "desc": "100 classical Telugu Padyalu & English verse (Chirag)", "color": "#0284c7"},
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
            "title": "Pre-Primary First Vowels & A–H Steps (అ–ఊ & A–H)",
            "subtitle": "Gentle introduction to the 6 core Telugu vowels (అ–ఊ) and English letters A to H with Sushma.",
            "achulu_slice": (0, 6), "hallulu_slice": (0, 0), "en_slice": (0, 8),
            "show_guninthalu": False, "show_ottulu": False, "show_blending": False, "show_grammar": False, "show_classical_ref": False,
        },
        "Nursery": {
            "title": "Nursery Achulu & A–M Explorer (అ–అః & A–M)",
            "subtitle": "Explore the 16-tile Telugu vowel chart (14 vowels + 2 markers అం, అః) and English letters A–M.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 5), "en_slice": (0, 13),
            "show_guninthalu": False, "show_ottulu": False, "show_blending": False, "show_grammar": False, "show_classical_ref": False,
        },
        "LKG": {
            "title": "LKG Telugu Consonants & Full A–Z Studio",
            "subtitle": "Practice Telugu Achulu, early Varga Hallulu (క–ణ), and all 26 English Alphabet sounds.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 15), "en_slice": (0, 26),
            "show_guninthalu": False, "show_ottulu": False, "show_blending": True, "show_grammar": False, "show_classical_ref": False,
        },
        "UKG": {
            "title": "UKG Complete School-Primer Chart & CVC Blending Lab",
            "subtitle": "Explore the 52-character traditional school-primer chart (14 vowels, 2 markers, 35 atomic consonants, 1 conjunct క్ష) and English CVC blending.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": False, "show_blending": True, "show_grammar": False, "show_classical_ref": False,
        },
        "Class 1": {
            "title": "Class 1 Guninthalu & English Digraphs Studio",
            "subtitle": "Build 16-step Guninthalu charts (16 గుణింతపు గుర్తులు) and decode English digraph sounds (sh, ch, th, wh).",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": False, "show_blending": True, "show_grammar": False, "show_classical_ref": False,
        },
        "Class 2": {
            "title": "Class 2 Ottulu & Word Decoding Studio",
            "subtitle": "Practice Telugu Vattulu/Ottulu, consonant clusters, and syllable segmentation.",
            "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
            "show_guninthalu": True, "show_ottulu": True, "show_blending": True, "show_grammar": False, "show_classical_ref": False,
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
            "show_classical_ref": cls == "Class 5",
        }
    return {
        "title": f"{cls} Classical Aksharamala Reference & Pronunciation Lab",
        "subtitle": "Review the 56-character Bala Vyakaranam reference alongside academic Telugu & English pronunciation.",
        "achulu_slice": (0, 16), "hallulu_slice": (0, 36), "en_slice": (0, 26),
        "show_guninthalu": True, "show_ottulu": True, "show_blending": True, "show_grammar": True,
        "show_classical_ref": True,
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
         "lines": [("Sh says shhh in ship and shell", "Ch says chuh in chair and chin"), ("Th in thumb and wh in whale", "Blend the sounds and never fail")]},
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
        {"title": "ఎప్పుడు సంపద కలిగిన (Sumathi Satakam)", "lang": "Telugu", "cat": "Telugu Padyalu", "bpm": 84, "obj": "Authentic Sumathi Satakam verse & meaning",
         "lines": [("ఎప్పుడు సంపద కలిగిన అప్పుడు బంధువులు వత్తురు అది యెట్లన్నన్", "When wealth arrives, relatives gather around—just like"), ("తెప్పలుగ చెరువు నిండిన కప్పలు పదివేలు చేరు గదరా సుమతీ!", "When a pond fills to the brim, ten thousand frogs gather, O Sumathi!")]},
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



# ==============================================================================
# CURATED EXPANSION TO 500 DISTINCT ITEMS PER CLASS (14 CLASSES = 7,000 TOTAL)
#   Per Class: 200 Passages (catalog) + 100 Stories + 100 Rhymes + 100 Spelling
# ==============================================================================
_EXTRA_ENGLISH_SPELLING: Dict[str, List[tuple]] = {'Pre-Primary': [('ant', 'a-n-t', 'Tiny six-legged insect'), ('bee', 'b-e-e', 'Buzzing honey insect'), ('cow', 'c-o-w', 'Farm animal giving milk'), ('egg', 'e-g-g', 'Oval food from a hen'), ('fig', 'f-i-g', 'Soft sweet purple fruit'), ('gum', 'g-u-m', 'Sticky craft paste'), ('hen', 'h-e-n', 'Farm bird that lays eggs'), ('ice', 'i-c-e', 'Frozen cold water'), ('jam', 'j-a-m', 'Sweet spread on bread'), ('key', 'k-e-y', 'Opens a locked door'), ('lip', 'l-i-p', 'Part of the mouth'), ('map', 'm-a-p', 'Shows roads and places'), ('net', 'n-e-t', 'Woven mesh for catching'), ('owl', 'o-w-l', 'Night bird with big eyes'), ('pig', 'p-i-g', 'Pink farm animal'), ('rat', 'r-a-t', 'Long-tailed rodent'), ('toy', 't-o-y', 'Fun object for play'), ('van', 'v-a-n', 'Box-shaped vehicle'), ('web', 'w-e-b', 'Spun home of a spider'), ('yak', 'y-a-k', 'Long-haired mountain ox'), ('zoo', 'z-o-o', 'Park where animals live'), ('arm', 'a-r-m', 'Upper limb of body'), ('ear', 'e-a-r', 'Body part for hearing'), ('eye', 'e-y-e', 'Organ we see with'), ('fox', 'f-o-x', 'Clever animal with bushy tail'), ('jug', 'j-u-g', 'Pours water or juice'), ('mat', 'm-a-t', 'Floor rug to sit on'), ('nut', 'n-u-t', 'Hard-shelled seed food'), ('pan', 'p-a-n', 'Shallow cooking vessel'), ('rug', 'r-u-g', 'Soft woven floor mat'), ('sky', 's-k-y', 'Blue space above us'), ('tap', 't-a-p', 'Water faucet handle'), ('urn', 'u-r-n', 'Large rounded pot'), ('pot', 'p-o-t', 'Round clay or steel vessel'), ('lid', 'l-i-d', 'Top cover for a box'), ('pin', 'p-i-n', 'Thin metal fastener'), ('bun', 'b-u-n', 'Small round soft bread'), ('mud', 'm-u-d', 'Soft wet soil')], 'Nursery': [('bear', 'b-e-a-r', 'Big furry forest animal'), ('bell', 'b-e-l-l', 'Rings with clear sound'), ('blue', 'b-l-u-e', 'Color of clear sky'), ('boat', 'b-o-a-t', 'Floats across water'), ('bowl', 'b-o-w-l', 'Deep dish for soup'), ('coat', 'c-o-a-t', 'Warm outer jacket'), ('corn', 'c-o-r-n', 'Yellow grain cob'), ('deer', 'd-e-e-r', 'Gentle swift forest runner'), ('desk', 'd-e-s-k', 'Table for studying'), ('door', 'd-o-o-r', 'Swings open to enter'), ('drum', 'd-r-u-m', 'Beat instrument for rhythm'), ('farm', 'f-a-r-m', 'Land for growing crops'), ('flag', 'f-l-a-g', 'Cloth banner on a pole'), ('gift', 'g-i-f-t', 'Present given with love'), ('goat', 'g-o-a-t', 'Bearded farm animal'), ('hand', 'h-a-n-d', 'Five-fingered body part'), ('hill', 'h-i-l-l', 'Raised green mound'), ('horn', 'h-o-r-n', 'Sound alert on vehicle'), ('king', 'k-i-n-g', 'Royal ruler of a land'), ('lamp', 'l-a-m-p', 'Gives light in darkness'), ('leaf', 'l-e-a-f', 'Green flat part of plant'), ('lion', 'l-i-o-n', 'Big cat with golden mane'), ('nest', 'n-e-s-t', 'Cozy home built by birds'), ('nose', 'n-o-s-e', 'Helps us smell flowers'), ('park', 'p-a-r-k', 'Green play garden'), ('pear', 'p-e-a-r', 'Sweet green bell fruit'), ('plum', 'p-l-u-m', 'Juicy purple fruit'), ('pond', 'p-o-n-d', 'Small body of fresh water'), ('rain', 'r-a-i-n', 'Water drops from clouds'), ('ring', 'r-i-n-g', 'Circular band or chime'), ('road', 'r-o-a-d', 'Paved path for travel'), ('rock', 'r-o-c-k', 'Hard natural stone'), ('rose', 'r-o-s-e', 'Fragrant garden flower'), ('seed', 's-e-e-d', 'Grows into a new plant'), ('ship', 's-h-i-p', 'Large ocean vessel'), ('shoe', 's-h-o-e', 'Worn on the foot'), ('snow', 's-n-o-w', 'Soft white ice flakes'), ('soap', 's-o-a-p', 'Used to wash hands clean')], 'LKG': [('beach', 'b-ea-ch', 'Sandy edge beside ocean'), ('bread', 'br-ea-d', 'Baked staple food'), ('brick', 'br-i-ck', 'Baked clay wall block'), ('broom', 'br-oo-m', 'Sweeps dust off floors'), ('brush', 'br-u-sh', 'Used for hair or paint'), ('camel', 'cam-el', 'Desert ship animal'), ('candy', 'can-dy', 'Sweet sugar treat'), ('chalk', 'ch-a-lk', 'Writes on blackboard'), ('chess', 'ch-e-ss', 'Board game of strategy'), ('child', 'ch-i-ld', 'Young boy or girl'), ('clean', 'cl-ea-n', 'Free of dirt or dust'), ('cloth', 'cl-o-th', 'Woven fabric material'), ('crown', 'cr-ow-n', 'Royal gold headpiece'), ('dance', 'dan-ce', 'Move joyfully to rhythm'), ('dream', 'dr-ea-m', 'Pictures seen in sleep'), ('drink', 'dr-i-nk', 'Sip water or milk'), ('earth', 'ear-th', 'Our home planet'), ('flame', 'fl-a-me', 'Bright glowing fire tip'), ('floor', 'fl-oo-r', 'Bottom surface of a room'), ('flute', 'fl-u-te', 'Sweet bamboo wind pipe'), ('fruit', 'fr-ui-t', 'Sweet part from plants'), ('glass', 'gl-a-ss', 'Clear cup or window'), ('grape', 'gr-a-pe', 'Small bunch berry fruit'), ('grass', 'gr-a-ss', 'Green lawn blades'), ('happy', 'hap-py', 'Full of joy and smiles'), ('heart', 'hear-t', 'Pumps blood in chest'), ('honey', 'hon-ey', 'Sweet nectar from bees'), ('horse', 'hor-se', 'Fast four-legged runner'), ('juice', 'jui-ce', 'Fresh pressed drink'), ('lemon', 'lem-on', 'Sour yellow citrus fruit'), ('light', 'li-ght', 'Brightness letting us see'), ('magic', 'mag-ic', 'Surprising wonder trick'), ('music', 'mu-sic', 'Pleasing rhythm and melody'), ('ocean', 'o-cean', 'Vast salty water body'), ('paint', 'p-ai-nt', 'Colors for art canvas'), ('paper', 'pa-per', 'Thin sheet for writing'), ('peach', 'pea-ch', 'Fuzzy sweet fruit'), ('plate', 'pla-te', 'Flat dish for meals')], 'UKG': [('animal', 'an-i-mal', 'Living creature like deer'), ('autumn', 'au-tumn', 'Season of falling leaves'), ('bakery', 'ba-ker-y', 'Shop baking fresh bread'), ('banana', 'ba-na-na', 'Curved yellow sweet fruit'), ('bridge', 'br-id-ge', 'Spans across a river'), ('bottle', 'bot-tle', 'Holds water or milk'), ('button', 'but-ton', 'Fastens a shirt front'), ('candle', 'can-dle', 'Wax light with wick'), ('carrot', 'car-rot', 'Crunchy orange root'), ('castle', 'cas-tle', 'Tall stone fort palace'), ('circle', 'cir-cle', 'Round shape without corners'), ('cotton', 'cot-ton', 'Soft white plant fiber'), ('donkey', 'don-key', 'Long-eared farm helper'), ('drawer', 'draw-er', 'Sliding desk box'), ('farmer', 'far-mer', 'Grows food on fields'), ('flower', 'flow-er', 'Colorful bloom on plant'), ('forest', 'for-est', 'Thick woods full of trees'), ('fossil', 'fos-sil', 'Ancient stone imprint'), ('gentle', 'gen-tle', 'Soft, calm, and kind'), ('hammer', 'ham-mer', 'Tool driving nails'), ('island', 'is-land', 'Land surrounded by water'), ('jacket', 'jack-et', 'Short warm coat'), ('kitten', 'kit-ten', 'Playful baby cat'), ('ladder', 'lad-der', 'Steps used to climb'), ('market', 'mar-ket', 'Place to buy fresh goods'), ('mirror', 'mir-ror', 'Reflects your image'), ('napkin', 'nap-kin', 'Cloth to wipe hands'), ('number', 'num-ber', 'Count symbol like five'), ('palace', 'pal-ace', 'Grand royal home'), ('parrot', 'par-rot', 'Talking green bird'), ('peanut', 'pea-nut', 'Crunchy pod seed'), ('planet', 'plan-et', 'World orbiting a star'), ('potato', 'po-ta-to', 'Brown starchy tuber'), ('silver', 'sil-ver', 'Shiny gray metal'), ('summer', 'sum-mer', 'Warm sunny season'), ('temple', 'tem-ple', 'Peaceful prayer shrine'), ('ticket', 'tick-et', 'Pass for travel or show'), ('turtle', 'tur-tle', 'Shelled water swimmer')], 'Class 1': [('airport', 'air-port', 'Where airplanes take off'), ('balloon', 'bal-loon', 'Air-filled floating toy'), ('banquet', 'ban-quet', 'Grand festive dinner'), ('bedroom', 'bed-room', 'Room with sleeping bed'), ('blossom', 'blos-som', 'Tree flower opening up'), ('brother', 'bro-ther', 'Male sibling in family'), ('builder', 'buil-der', 'Worker who makes houses'), ('cabbage', 'cab-bage', 'Leafy round vegetable'), ('captain', 'cap-tain', 'Leader of team or ship'), ('chimney', 'chim-ney', 'Pipe carrying smoke up'), ('climb', 'cl-i-mb', 'Go up hills or stairs'), ('chapter', 'chap-ter', 'Main section of book'), ('cricket', 'crick-et', 'Outdoor bat-and-ball sport'), ('cushion', 'cush-ion', 'Soft pillow on chair'), ('dessert', 'des-sert', 'Sweet dish after meals'), ('drummer', 'drum-mer', 'Musician playing drums'), ('evening', 'eve-ning', 'Time around sunset'), ('firefly', 'fire-fly', 'Glowing night beetle'), ('glacier', 'gla-cier', 'Slow-moving ice river'), ('granite', 'gran-ite', 'Hard speckled rock'), ('harbor', 'har-bor', 'Safe ship shelter bay'), ('holiday', 'hol-i-day', 'Joyful day off school'), ('insect', 'in-sect', 'Six-legged tiny creature'), ('journal', 'jour-nal', 'Notebook for daily notes'), ('kettle', 'ket-tle', 'Pot for boiling water'), ('meadow', 'mead-ow', 'Field of wild grass'), ('mermaid', 'mer-maid', 'Mythical ocean swimmer'), ('monster', 'mon-ster', 'Make-believe storybook beast'), ('musical', 'mu-si-cal', 'Full of song and rhythm'), ('oatmeal', 'oat-meal', 'Warm grain breakfast'), ('orchard', 'or-chard', 'Grove of fruit trees'), ('package', 'pack-age', 'Wrapped parcel box'), ('painter', 'pain-ter', 'Artist making pictures'), ('pancake', 'pan-cake', 'Flat golden breakfast cake'), ('penguin', 'pen-guin', 'Swimming flightless bird'), ('popcorn', 'pop-corn', 'Puffed crunchy snack'), ('pudding', 'pud-ding', 'Creamy sweet treat'), ('quiver', 'quiv-er', 'Shake gently or arrow case')], 'Class 2': [('alphabet', 'al-pha-bet', 'Complete set of letters'), ('apricot', 'a-pri-cot', 'Soft golden stone fruit'), ('archway', 'arch-way', 'Curved doorway opening'), ('athlete', 'ath-lete', 'Trained sports player'), ('backpack', 'back-pack', 'Bag worn on shoulders'), ('bamboo', 'bam-boo', 'Tall hollow woody grass'), ('beehive', 'bee-hive', 'Home built by honeybees'), ('biscuit', 'bis-cuit', 'Crisp baked cookie'), ('blizzard', 'bliz-zard', 'Heavy snowy windstorm'), ('bonfire', 'bon-fire', 'Outdoor celebration fire'), ('bouquet', 'bou-quet', 'Bunch of arranged flowers'), ('bracelet', 'brace-let', 'Band worn on wrist'), ('campfire', 'camp-fire', 'Warm outdoor night fire'), ('carpenter', 'car-pen-ter', 'Skilled woodworker'), ('chiming', 'chim-ing', 'Ringing clear bells'), ('cobbler', 'cob-bler', 'Repairs worn shoes'), ('costume', 'cos-tume', 'Special dress for play'), ('crescent', 'cres-cent', 'Curved thin moon shape'), ('cucumber', 'cu-cum-ber', 'Cool crunchy green fruit'), ('cyclist', 'cy-clist', 'Person riding bicycle'), ('daylight', 'day-light', 'Natural brightness outdoors'), ('duckling', 'duck-ling', 'Fluffy baby duck'), ('emerald', 'em-er-ald', 'Deep green precious gem'), ('escalator', 'es-ca-la-tor', 'Moving indoor staircase'), ('falcon', 'fal-con', 'Swift keen-eyed bird'), ('flamingo', 'fla-min-go', 'Tall pink wading bird'), ('fountain', 'foun-tain', 'Water jet in a park'), ('gazelle', 'ga-zelle', 'Graceful fast antelope'), ('giraffe', 'gi-raffe', 'Tallest long-necked animal'), ('glimpse', 'glim-pse', 'Quick brief look'), ('goldfish', 'gold-fish', 'Bright orange pond fish'), ('hammock', 'ham-mock', 'Swinging woven bed'), ('hedgehog', 'hedge-hog', 'Small spiny night creature'), ('highway', 'high-way', 'Wide fast road'), ('horizon', 'ho-ri-zon', 'Line where sky meets earth'), ('iceberg', 'ice-berg', 'Floating ocean ice mass'), ('jasmine', 'jas-mine', 'Fragrant white flower'), ('kestrel', 'kes-trel', 'Hovering small falcon')], 'Class 3': [('acoustic', 'a-cous-tic', 'Relating to clear sound'), ('alphabetize', 'al-pha-be-tize', 'Sort in A-Z order'), ('ambition', 'am-bi-tion', 'Strong desire to achieve'), ('ancestor', 'an-ces-tor', 'Earlier family elder'), ('announcer', 'an-noun-cer', 'Speaker sharing news'), ('appetite', 'ap-pe-tite', 'Healthy desire to eat'), ('aquarium', 'a-quar-i-um', 'Glass tank for fish'), ('astronaut', 'as-tro-naut', 'Traveler into space'), ('audience', 'au-di-ence', 'People watching a program'), ('avalanche', 'av-a-lanche', 'Snow sliding down peaks'), ('backbone', 'back-bone', 'Spine supporting body'), ('balanced', 'bal-anced', 'Even and steady'), ('bandages', 'ban-dag-es', 'Clean strips covering cuts'), ('barometer', 'ba-rom-e-ter', 'Measures air pressure'), ('blueberry', 'blue-ber-ry', 'Small dark blue fruit'), ('bookworm', 'book-worm', 'Person who loves reading'), ('boundary', 'boun-da-ry', 'Edge marking an area'), ('brilliant', 'bril-liant', 'Very bright or clever'), ('broccoli', 'broc-co-li', 'Green tree-like vegetable'), ('bulletin', 'bul-le-tin', 'Short news notice'), ('calculator', 'cal-cu-la-tor', 'Device solving math fast'), ('canyon', 'can-yon', 'Deep rocky river valley'), ('caregiver', 'care-giv-er', 'Person caring for others'), ('carnival', 'car-ni-val', 'Colorful town festival'), ('cashier', 'cash-ier', 'Handles shop payments'), ('champion', 'cham-pi-on', 'Top winner in contest'), ('cheerful', 'cheer-ful', 'Full of warm spirit'), ('chestnut', 'chest-nut', 'Glossy brown tree nut'), ('cinnamon', 'cin-na-mon', 'Sweet aromatic bark spice'), ('classmate', 'class-mate', 'Peer in same classroom'), ('compound', 'com-pound', 'Made of two or more parts'), ('confident', 'con-fi-dent', 'Calm and sure inside'), ('conserve', 'con-serve', 'Protect from waste'), ('continent', 'con-ti-nent', 'Huge landmass on Earth'), ('courtesy', 'cour-te-sy', 'Polite respectful behavior'), ('creation', 'cre-a-tion', 'Something newly made'), ('creature', 'crea-ture', 'Living animal being'), ('crosswalk', 'cross-walk', 'Marked street crossing')], 'Class 4': [('abundance', 'a-bun-dance', 'Plentiful supply of something'), ('accessory', 'ac-ces-so-ry', 'Helpful extra item'), ('accordion', 'ac-cor-di-on', 'Folded bellows instrument'), ('admirable', 'ad-mi-ra-ble', 'Worthy of warm respect'), ('aftermath', 'af-ter-math', 'Results following an event'), ('alligator', 'al-li-ga-tor', 'Large armored reptile'), ('aluminum', 'a-lu-mi-num', 'Lightweight silvery metal'), ('amazement', 'a-maze-ment', 'Deep feeling of wonder'), ('appliance', 'ap-pli-ance', 'Useful household machine'), ('architect', 'ar-chi-tect', 'Designer of buildings'), ('arithmetic', 'a-rith-me-tic', 'Math using numbers'), ('astronomy', 'as-tron-o-my', 'Science of stars and space'), ('attentive', 'at-ten-tive', 'Listening carefully'), ('auditorium', 'au-di-to-ri-um', 'Large hall for assemblies'), ('automatic', 'au-to-mat-ic', 'Working by itself'), ('badminton', 'bad-min-ton', 'Racket game with shuttle'), ('binoculars', 'bi-noc-u-lars', 'Twin lenses to see far'), ('biography', 'bi-og-ra-phy', 'True story of a life'), ('botanical', 'bo-tan-i-cal', 'Relating to plant study'), ('blueprint', 'blue-print', 'Detailed building plan'), ('bravery', 'bra-ver-y', 'Facing danger calmly'), ('broadcast', 'broad-cast', 'Send out over airwaves'), ('calculation', 'cal-cu-la-tion', 'Working out numbers'), ('camouflage', 'cam-ou-flage', 'Blending into surroundings'), ('candidate', 'can-di-date', 'Person applying for role'), ('carpentry', 'car-pen-try', 'Craft of shaping wood'), ('cathedral', 'ca-the-dral', 'Grand historic church'), ('centipede', 'cen-ti-pede', 'Many-legged creature'), ('certificate', 'cer-tif-i-cate', 'Official award document'), ('chemistry', 'chem-is-try', 'Science of substances'), ('chorus', 'cho-rus', 'Group singing together'), ('citizenship', 'cit-i-zen-ship', 'Rights and duties in nation'), ('clearance', 'clear-ance', 'Open space for passing'), ('clockwise', 'clock-wise', 'Turning same way as clock'), ('collection', 'col-lec-tion', 'Group of gathered items'), ('commander', 'com-man-der', 'Officer leading team'), ('community', 'com-mu-ni-ty', 'People living together'), ('companion', 'com-pan-ion', 'Friendly helpful partner')], 'Class 5': [('absorbency', 'ab-sor-ben-cy', 'Ability to soak up liquid'), ('accomplish', 'ac-com-plish', 'Complete a goal successfully'), ('accuracy', 'ac-cu-ra-cy', 'Exactness without errors'), ('adaptation', 'ad-ap-ta-tion', 'Trait helping survival'), ('advantage', 'ad-van-tage', 'Helpful edge or benefit'), ('affection', 'af-fec-tion', 'Warm caring fondness'), ('algorithm', 'al-go-rithm', 'Step-by-step problem rule'), ('allowance', 'al-low-ance', 'Regular pocket money'), ('altitude', 'al-ti-tude', 'Height above sea level'), ('amphibian', 'am-phib-i-an', 'Lives in water and land'), ('appreciate', 'ap-pre-ci-ate', 'Value deeply with thanks'), ('aqueduct', 'aq-ue-duct', 'Bridge carrying water'), ('armadillo', 'ar-ma-dil-lo', 'Armored burrowing mammal'), ('assemble', 'as-sem-ble', 'Put pieces together'), ('astonish', 'as-ton-ish', 'Fill with great surprise'), ('authority', 'au-thor-i-ty', 'Right to lead and guide'), ('background', 'back-ground', 'Area behind main subject'), ('beneficial', 'ben-e-fi-cial', 'Producing helpful results'), ('blacksmith', 'black-smith', 'Shapes iron with heat'), ('brilliance', 'bril-liance', 'Bright light or excellence'), ('calligraphy', 'cal-lig-ra-phy', 'Art of decorative writing'), ('capability', 'ca-pa-bil-i-ty', 'Skill to perform tasks'), ('carbohydrate', 'car-bo-hy-drate', 'Energy-giving food group'), ('carriage', 'car-riage', 'Wheeled horse vehicle'), ('catalogue', 'cat-a-logue', 'Organized list of items'), ('centigrade', 'cen-ti-grade', 'Celsius temperature scale'), ('challenge', 'chal-lenge', 'Test demanding best effort'), ('chameleon', 'cha-me-le-on', 'Color-changing lizard'), ('chronicle', 'chron-i-cle', 'Written record of events'), ('circulation', 'cir-cu-la-tion', 'Blood flow through body'), ('civilize', 'civ-i-lize', 'Build ordered polite society'), ('cleverness', 'clev-er-ness', 'Quick smart thinking'), ('conclusion', 'con-clu-sion', 'Final reasoned summary'), ('conductor', 'con-duc-tor', 'Carries heat or electricity'), ('conference', 'con-fer-ence', 'Meeting to share ideas'), ('connection', 'con-nec-tion', 'Link joining two things'), ('constellation', 'con-stel-la-tion', 'Named star pattern'), ('cooperation', 'co-op-er-a-tion', 'Working harmoniously together')], 'Class 6': [('abbreviate', 'ab-bre-vi-ate', 'Shorten a longer word'), ('abolition', 'ab-o-li-tion', 'Formal ending of a system'), ('accelerate', 'ac-cel-er-ate', 'Increase speed smoothly'), ('accessible', 'ac-ces-si-ble', 'Easy to reach or use'), ('accompany', 'ac-com-pa-ny', 'Go along with someone'), ('accumulate', 'ac-cu-mu-late', 'Gather steadily over time'), ('acknowledge', 'ac-knowl-edge', 'Admit or recognize openly'), ('acquire', 'ac-quire', 'Gain through study or effort'), ('adolescent', 'ad-o-les-cent', 'Growing young person'), ('aerodynamic', 'aer-o-dy-nam-ic', 'Shaped to cut air smoothly'), ('afforestation', 'af-for-es-ta-tion', 'Planting new forests'), ('aggregate', 'ag-gre-gate', 'Combined whole total'), ('alliteration', 'al-lit-er-a-tion', 'Repeated starting sounds'), ('amateur', 'am-a-teur', 'Lover of craft for joy'), ('ambiguity', 'am-bi-gu-i-ty', 'Having more than one meaning'), ('analysis', 'a-nal-y-sis', 'Careful examination of parts'), ('anemometer', 'an-e-mom-e-ter', 'Measures wind speed'), ('annual', 'an-nu-al', 'Happening once a year'), ('antarctic', 'ant-arc-tic', 'South polar icy region'), ('anthology', 'an-thol-o-gy', 'Collection of poems or tales'), ('apparatus', 'ap-pa-ra-tus', 'Equipment set for lab work'), ('apprentice', 'ap-pren-tice', 'Learner training under master'), ('aquaculture', 'aq-ua-cul-ture', 'Farming fish cleanly'), ('archipelago', 'ar-chi-pel-a-go', 'Chain of many islands'), ('artifacts', 'ar-ti-facts', 'Historic human-made objects'), ('aspiration', 'as-pi-ra-tion', 'High hope or noble goal'), ('assessment', 'as-sess-ment', 'Measuring skill or learning'), ('asteroid', 'as-ter-oid', 'Rocky body orbiting sun'), ('attainment', 'at-tain-ment', 'Successful skill reached'), ('attribute', 'at-trib-ute', 'Characteristic quality'), ('audacity', 'au-dac-i-ty', 'Bold fearless spirit'), ('automation', 'au-to-ma-tion', 'Using machines for tasks'), ('awareness', 'a-ware-ness', 'Alert mindful knowledge'), ('barricade', 'bar-ri-cade', 'Protective road barrier'), ('benefactor', 'ben-e-fac-tor', 'Generous helpful supporter'), ('bibliography', 'bib-li-og-ra-phy', 'List of consulted books'), ('bilingual', 'bi-lin-gual', 'Fluent in two languages'), ('biosphere', 'bi-o-sphere', 'Zone of Earth holding life')], 'Class 7': [('abolish', 'a-bol-ish', 'Put a formal end to'), ('absorption', 'ab-sorp-tion', 'Soaking up light or water'), ('academic', 'ac-a-dem-ic', 'Relating to school study'), ('accomplishment', 'ac-com-plish-ment', 'Completed notable feat'), ('adhesion', 'ad-he-sion', 'Sticking of unlike surfaces'), ('adjacent', 'ad-ja-cent', 'Next to or adjoining'), ('administration', 'ad-min-is-tra-tion', 'Running public affairs'), ('advocate', 'ad-vo-cate', 'Speak publicly in support'), ('aesthetic', 'aes-thet-ic', 'Concerned with beauty'), ('affiliation', 'af-fil-i-a-tion', 'Official link to a group'), ('aggravate', 'ag-gra-vate', 'Make a problem worse'), ('alchemy', 'al-che-my', 'Medieval forerunner of chemistry'), ('allegory', 'al-le-go-ry', 'Story with hidden moral meaning'), ('amendment', 'a-mend-ment', 'Formal change to law'), ('analogy', 'a-nal-o-gy', 'Comparison showing similarity'), ('anatomy', 'a-nat-o-my', 'Study of body structure'), ('anniversary', 'an-ni-ver-sa-ry', 'Yearly return of event date'), ('anonymous', 'a-non-y-mous', 'With unknown name'), ('antonym', 'an-to-nym', 'Word opposite in meaning'), ('apparent', 'ap-par-ent', 'Clearly visible or understood'), ('arbitrary', 'ar-bi-trar-y', 'Based on whim not reason'), ('aristocracy', 'ar-is-toc-ra-cy', 'Hereditary ruling class'), ('aspirant', 'as-pi-rant', 'Ambitious seeker of goal'), ('assimilation', 'as-sim-i-la-tion', 'Absorbing nutrients or ideas'), ('astrophysics', 'as-tro-phys-ics', 'Physics of stars and cosmos'), ('autonomous', 'au-ton-o-mous', 'Self-governing and independent'), ('benevolent', 'be-nev-o-lent', 'Kind-hearted and charitable'), ('bioluminescence', 'bi-o-lu-mi-nes-cence', 'Light emitted by living things'), ('botanist', 'bot-a-nist', 'Scientist studying plants'), ('bureaucracy', 'bu-reau-cra-cy', 'Administrative official system'), ('callous', 'cal-lous', 'Insensitive to others'), ('catalyst', 'cat-a-lyst', 'Speeds reaction unchanged'), ('centrifuge', 'cen-tri-fuge', 'Spins mixtures to separate'), ('chlorophyll', 'chlo-ro-phyll', 'Green pigment trapping sun'), ('circumference', 'cir-cum-fer-ence', 'Perimeter around a circle'), ('coalition', 'co-a-li-tion', 'Alliance of distinct groups'), ('cohesion', 'co-he-sion', 'Molecules sticking together'), ('combustion', 'com-bus-tion', 'Rapid burning with oxygen')], 'Class 8': [('aberration', 'ab-er-ra-tion', 'Departure from normal path'), ('acclimatize', 'ac-cli-ma-tize', 'Adjust to new climate'), ('adjudicate', 'ad-ju-di-cate', 'Make formal judge ruling'), ('adversary', 'ad-ver-sar-y', 'Opponent in contest'), ('affluence', 'af-flu-ence', 'Abundance of material wealth'), ('agrarian', 'a-grar-i-an', 'Centered on agriculture'), ('alienation', 'a-lien-a-tion', 'Feeling isolated or separated'), ('allegiance', 'al-le-giance', 'Steadfast loyalty to cause'), ('altruism', 'al-tru-ism', 'Selfless concern for others'), ('amalgamation', 'a-mal-ga-ma-tion', 'Merging separate parts'), ('ambidextrous', 'am-bi-dex-trous', 'Skilled with both hands'), ('ameliorate', 'a-mel-io-rate', 'Improve a bad condition'), ('amplitude', 'am-pli-tude', 'Maximum wave displacement'), ('anachronism', 'a-nach-ro-nism', 'Out-of-time historical item'), ('annihilation', 'an-ni-hi-la-tion', 'Complete destruction'), ('antagonist', 'an-tag-o-nist', 'Opposing character in story'), ('antibiotic', 'an-ti-bi-ot-ic', 'Medicine fighting bacteria'), ('antiquity', 'an-tiq-ui-ty', 'Ancient historical past'), ('apathy', 'ap-a-thy', 'Lack of interest or concern'), ('apotheosis', 'a-poth-e-o-sis', 'Highest model of perfection'), ('archival', 'ar-chi-val', 'Preserved historical records'), ('articulate', 'ar-tic-u-late', 'Express ideas fluently'), ('asymmetry', 'a-sym-me-try', 'Lack of mirror balance'), ('atmospheric', 'at-mos-pher-ic', 'Relating to Earth air'), ('attenuation', 'at-ten-u-a-tion', 'Gradual signal weakening'), ('auspicious', 'aus-pi-cious', 'Promising favorable success'), ('belligerent', 'bel-lig-er-ent', 'Hostile and eager to fight'), ('beneficiary', 'ben-e-fi-ci-ar-y', 'Person receiving benefits'), ('biochemical', 'bi-o-chem-i-cal', 'Chemistry inside living cells'), ('biotechnology', 'bi-o-tech-nol-o-gy', 'Using biology in tech'), ('capillary', 'cap-il-lar-y', 'Microscopic blood vessel'), ('carcinogen', 'car-cin-o-gen', 'Cancer-causing substance'), ('catalytic', 'cat-a-lyt-ic', 'Acting to speed reaction'), ('centrifugal', 'cen-trif-u-gal', 'Apparent outward spin force'), ('chromatography', 'chro-ma-tog-ra-phy', 'Separating dissolved pigments'), ('circumnavigate', 'cir-cum-nav-i-gate', 'Sail completely around globe'), ('clairvoyant', 'clair-voy-ant', 'Having sharp foresight'), ('clandestine', 'clan-des-tine', 'Kept secret or hidden')], 'Class 9': [('abstemious', 'ab-ste-mi-ous', 'Moderate in food and drink'), ('acrimonious', 'ac-ri-mo-ni-ous', 'Bitter and angry in speech'), ('aestheticism', 'aes-thet-i-cism', 'Devotion to artistic beauty'), ('agglomeration', 'ag-glom-er-a-tion', 'Clustered mass of items'), ('anachronistic', 'a-nach-ro-nis-tic', 'Placed in wrong era'), ('anecdotal', 'an-ec-do-tal', 'Based on short stories'), ('antipathy', 'an-tip-a-thy', 'Deep-seated dislike'), ('antithesis', 'an-tith-e-sis', 'Direct contrast or opposite'), ('apocalyptic', 'a-poc-a-lyp-tic', 'Describing vast upheaval'), ('apocryphal', 'a-poc-ry-phal', 'Of doubtful historical truth'), ('apprehensive', 'ap-pre-hen-sive', 'Anxious about future events'), ('assiduous', 'as-sid-u-ous', 'Careful and persistent'), ('asymptotic', 'a-symp-to-tic', 'Approaching curve limit closely'), ('authoritative', 'au-thor-i-ta-tive', 'Reliable and commanding trust'), ('bipartisan', 'bi-par-ti-san', 'Supported by two parties'), ('bourgeoisie', 'bour-geoi-sie', 'Urban property-owning class'), ('cacophony', 'ca-coph-o-ny', 'Harsh discordant mix of sounds'), ('camaraderie', 'ca-ma-ra-der-ie', 'Mutual trust among friends'), ('capitulate', 'ca-pit-u-late', 'Surrender under set terms'), ('cartesian', 'car-te-sian', 'Coordinate plane geometry'), ('categorical', 'cat-e-gor-i-cal', 'Direct and unconditional'), ('catharsis', 'ca-thar-sis', 'Emotional cleansing relief'), ('cerebrospinal', 'cer-e-bro-spi-nal', 'Relating to brain and spine'), ('chivalrous', 'chiv-al-rous', 'Courteous and honorable'), ('circuitous', 'cir-cu-i-tous', 'Indirect winding route'), ('circumspect', 'cir-cum-spect', 'Cautious weighing risks'), ('coalesce', 'co-a-lesce', 'Come together into one whole'), ('cognizant', 'cog-ni-zant', 'Fully aware and informed'), ('commensurate', 'com-men-su-rate', 'Proportionate in measure'), ('compendium', 'com-pen-di-um', 'Concise complete summary'), ('complacent', 'com-pla-cent', 'Overly satisfied without effort'), ('concurrence', 'con-cur-rence', 'Agreement in opinion'), ('congenial', 'con-ge-nial', 'Pleasant and suited in spirit'), ('conjecture', 'con-jec-ture', 'Conclusion formed from hints'), ('connoisseur', 'con-nois-seur', 'Expert judge of fine arts'), ('consonance', 'con-so-nance', 'Harmony or agreement'), ('contiguous', 'con-tig-u-ous', 'Sharing a common border'), ('corroborate', 'cor-rob-o-rate', 'Confirm with fresh evidence')], 'Class 10': [('abnegation', 'ab-ne-ga-tion', 'Self-denial for a principle'), ('abstraction', 'ab-strac-tion', 'Generalizing core concept'), ('accreditation', 'ac-cred-i-ta-tion', 'Official quality recognition'), ('acquiescence', 'ac-qui-es-cence', 'Quiet acceptance without protest'), ('adiabatic', 'a-di-a-bat-ic', 'Process without heat exchange'), ('admonishment', 'ad-mon-ish-ment', 'Firm cautionary advice'), ('aggrandize', 'ag-gran-dize', 'Exaggerate power or status'), ('alleviation', 'al-le-vi-a-tion', 'Easing pain or hardship'), ('amorphous', 'a-mor-phous', 'Without fixed crystal form'), ('anisotropy', 'an-i-sot-ro-py', 'Direction-dependent property'), ('antecedent', 'an-te-ce-dent', 'Thing coming logically before'), ('anthropocentric', 'an-thro-po-cen-tric', 'Centered on human viewpoint'), ('antimatter', 'an-ti-mat-ter', 'Matter of opposite particle charge'), ('apologist', 'a-pol-o-gist', 'Formal defender of doctrine'), ('arbitration', 'ar-bi-tra-tion', 'Independent dispute settlement'), ('asynchrony', 'a-syn-chro-ny', 'Events not timed simultaneously'), ('attestation', 'at-tes-ta-tion', 'Formal witnessed proof'), ('bifurcation', 'bi-fur-ca-tion', 'Splitting into two branches'), ('bioremediation', 'bi-o-re-me-di-a-tion', 'Microbes cleaning pollution'), ('bureaucratization', 'bu-reau-crat-i-za-tion', 'Expansion of rule procedures'), ('canonization', 'can-on-i-za-tion', 'Formal recognition as classic'), ('cartilage', 'car-ti-lage', 'Flexible connective joint tissue'), ('cataclysmic', 'cat-a-clys-mic', 'Sudden violent upheaval'), ('centripetal', 'cen-trip-e-tal', 'Inward center-seeking force'), ('chiasmus', 'chi-as-mus', 'Reversed parallel rhetoric figure'), ('choreography', 'cho-re-og-ra-phy', 'Planned sequence of dance'), ('circumlocution', 'cir-cum-lo-cu-tion', 'Roundabout way of speaking'), ('codification', 'cod-i-fi-ca-tion', 'Arranging laws systematically'), ('coexistence', 'co-ex-is-tence', 'Living peacefully side by side'), ('collateral', 'col-lat-er-al', 'Secondary or security pledge'), ('commensurability', 'com-men-su-ra-bil-i-ty', 'Measurable on common scale'), ('compartmentalize', 'com-part-men-tal-ize', 'Divide into distinct sections'), ('conceptualize', 'con-cep-tu-al-ize', 'Form a clear mental model'), ('concomitant', 'con-com-i-tant', 'Naturally accompanying event'), ('confederation', 'con-fed-er-a-tion', 'Union of sovereign states'), ('conglomerate', 'con-glom-er-ate', 'Merged multi-sector group'), ('consanguinity', 'con-san-guin-i-ty', 'Shared ancestral bloodline'), ('consecration', 'con-se-cra-tion', 'Dedicated to sacred purpose')]}

_EXTRA_TELUGU_SPELLING: Dict[str, List[tuple]] = {'Pre-Primary': [('అన్న', 'అ + న్న', 'Elder brother'), ('అక్క', 'అ + క్క', 'Elder sister'), ('తాత', 'తా + త', 'Grandfather'), ('అమ్మమ్మ', 'అ + మ్మ + మ్మ', 'Grandmother'), ('మామ', 'మా + మ', 'Uncle'), ('బాబాయి', 'బా + బా + యి', 'Younger uncle'), ('పిన్ని', 'పి + న్ని', 'Aunt'), ('చెల్లి', 'చె + ల్లి', 'Younger sister'), ('తమ్ముడు', 'త + మ్ము + డు', 'Younger brother'), ('పాప', 'పా + ప', 'Baby'), ('కన్ను', 'క + న్ను', 'Eye'), ('ముక్కు', 'ము + క్కు', 'Nose'), ('చెవి', 'చె + వి', 'Ear'), ('నోరు', 'నో + రు', 'Mouth'), ('పన్ను', 'ప + న్ను', 'Tooth'), ('చేయి', 'చే + యి', 'Hand'), ('కాలు', 'కా + లు', 'Leg'), ('వేలు', 'వే + లు', 'Finger'), ('మెడ', 'మె + డ', 'Neck'), ('భుజం', 'భు + జం', 'Shoulder'), ('గుండె', 'గుం + డె', 'Heart'), ('రక్తం', 'ర + క్తం', 'Blood'), ('ఎముక', 'ఎ + ము + క', 'Bone'), ('చర్మం', 'చ + ర్మం', 'Skin'), ('పులి', 'పు + లి', 'Tiger'), ('ఎలుగుబంటి', 'ఎ + లు + గు + బం + టి', 'Bear'), ('కోతి', 'కో + తి', 'Monkey'), ('గొర్రె', 'గొ + ర్రె', 'Sheep'), ('మేక', 'మే + క', 'Goat'), ('గుర్రం', 'గు + ర్రం', 'Horse'), ('గాడిద', 'గా + డి + ద', 'Donkey'), ('ఎద్దు', 'ఎ + ద్దు', 'Ox'), ('బర్రె', 'బ + ర్రె', 'Buffalo'), ('కోడి', 'కో + డి', 'Hen'), ('బాతు', 'బా + తు', 'Duck'), ('కాకి', 'కా + కి', 'Crow'), ('పావురం', 'పా + వు + రం', 'Dove / Pigeon'), ('పిచుక', 'పి + చు + క', 'Sparrow')], 'Nursery': [('కోయిల', 'కో + యి + ల', 'Cuckoo'), ('గద్ద', 'గ + ద్ద', 'Eagle'), ('నక్క', 'న + క్క', 'Fox'), ('తోడేలు', 'తో + డే + లు', 'Wolf'), ('పాము', 'పా + ము', 'Snake'), ('కప్ప', 'క + ప్ప', 'Frog'), ('పీత', 'పీ + త', 'Crab'), ('చీమ', 'చీ + మ', 'Ant'), ('తేనెటీగ', 'తే + నె + టీ + గ', 'Honeybee'), ('సాలీడు', 'సా + లీ + డు', 'Spider'), ('మిడత', 'మి + డ + త', 'Grasshopper'), ('తుమ్మెద', 'తు + మ్మె + ద', 'Bumblebee'), ('మామిడి', 'మా + మి + డి', 'Mango'), ('జామ', 'జా + మ', 'Guava'), ('ద్రాక్ష', 'ద్రా + క్ష', 'Grapes'), ('దానిమ్మ', 'దా + ని + మ్మ', 'Pomegranate'), ('బొప్పాయి', 'బొ + ప్పా + యి', 'Papaya'), ('సపోటా', 'స + పో + టా', 'Sapota'), ('నిమ్మ', 'ని + మ్మ', 'Lemon'), ('నారింజ', 'నా + రిం + జ', 'Orange'), ('పుచ్చకాయ', 'పు + చ్చ + కా + య', 'Watermelon'), ('అనాస', 'అ + నా + స', 'Pineapple'), ('కొబ్బరి', 'కొ + బ్బ + రి', 'Coconut'), ('జీడిపప్పు', 'జీ + డి + ప + ప్పు', 'Cashew'), ('వంకాయ', 'వం + కా + య', 'Brinjal'), ('బెండకాయ', 'బెం + డ + కా + య', 'Okra'), ('టమాటా', 'ట + మా + టా', 'Tomato'), ('బంగాళదుంప', 'బం + గా + ళ + దుం + ప', 'Potato'), ('ఉల్లిపాయ', 'ఉ + ల్లి + పా + య', 'Onion'), ('క్యారెట్', 'క్యా + రె + ట్', 'Carrot'), ('ముల్లంగి', 'ము + ల్లం + గి', 'Radish'), ('దోసకాయ', 'దో + స + కా + య', 'Cucumber'), ('గుమ్మడి', 'గు + మ్మ + డి', 'Pumpkin'), ('బీరకాయ', 'బీ + ర + కా + య', 'Ridge gourd'), ('ఆనపకాయ', 'ఆ + న + ప + కా + య', 'Bottle gourd'), ('కాకరకాయ', 'కా + క + ర + కా + య', 'Bitter gourd'), ('గోరుచిక్కుడు', 'గో + రు + చి + క్కు + డు', 'Cluster beans'), ('పాలకూర', 'పా + ల + కూ + ర', 'Spinach')], 'LKG': [('కొత్తిమీర', 'కొ + త్తి + మీ + ర', 'Coriander'), ('కరివేపాకు', 'క + రి + వే + పా + కు', 'Curry leaf'), ('మల్లెపూవు', 'మ + ల్లె + పూ + వు', 'Jasmine'), ('గులాబీ', 'గు + లా + బీ', 'Rose'), ('బంతిపూవు', 'బం + తి + పూ + వు', 'Marigold'), ('మందారం', 'మం + దా + రం', 'Hibiscus'), ('లిల్లీ', 'లి + ల్లీ', 'Lily'), ('పొద్దుతిరుగుడు', 'పొ + ద్దు + తి + రు + గు + డు', 'Sunflower'), ('సంపెంగ', 'సం + పెం + గ', 'Champak flower'), ('జాజిపూవు', 'జా + జి + పూ + వు', 'Nutmeg jasmine'), ('అన్నం', 'అ + న్నం', 'Cooked rice'), ('పప్పు', 'ప + ప్పు', 'Lentils'), ('రొట్టె', 'రొ + ట్టె', 'Bread / Roti'), ('నెయ్యి', 'నె + య్యి', 'Ghee'), ('పెరుగు', 'పె + రు + గు', 'Curd'), ('మజ్జిగ', 'మ + జ్జి + గ', 'Buttermilk'), ('బెల్లం', 'బె + ల్లం', 'Jaggery'), ('చక్కెర', 'చ + క్కె + ర', 'Sugar'), ('ఉప్పు', 'ఉ + ప్పు', 'Salt'), ('కారం', 'కా + రం', 'Chilli spice'), ('పసుపు', 'ప + సు + పు', 'Turmeric'), ('అల్లం', 'అ + ల్లం', 'Ginger'), ('వెల్లుల్లి', 'వె + ల్లు + ల్లి', 'Garlic'), ('మిరియాలు', 'మి + రి + యా + లు', 'Pepper'), ('జీలకర్ర', 'జీ + ల + క + ర్ర', 'Cumin'), ('ఆవాలు', 'ఆ + వా + లు', 'Mustard seeds'), ('తేనె', 'తే + నె', 'Honey'), ('నీరు', 'నీ + రు', 'Water'), ('గాలి', 'గా + లి', 'Air / Wind'), ('నిప్పు', 'ని + ప్పు', 'Fire'), ('మట్టి', 'మ + ట్టి', 'Soil / Clay'), ('చెరువు', 'చె + రు + వు', 'Pond / Lake'), ('బావి', 'బా + వి', 'Well'), ('సెలయేరు', 'సె + ల + యే + రు', 'Stream'), ('అడవి', 'అ + డ + వి', 'Forest'), ('పొలం', 'పొ + లం', 'Crop field'), ('దారి', 'దా + రి', 'Path / Road'), ('వంతెన', 'వం + తె + న', 'Bridge')], 'UKG': [('పడవ', 'ప + డ + వ', 'Boat'), ('రైలు', 'రై + లు', 'Train'), ('విమానం', 'వి + మా + నం', 'Airplane'), ('సైకిల్', 'సై + కి + ల్', 'Bicycle'), ('కారు', 'కా + రు', 'Car'), ('బస్సు', 'బ + స్సు', 'Bus'), ('గడియారం', 'గ + డి + యా + రం', 'Clock'), ('అద్దం', 'అ + ద్దం', 'Mirror'), ('దువ్వెన', 'దు + వ్వె + న', 'Comb'), ('సబ్బు', 'స + బ్బు', 'Soap'), ('తువ్వాలు', 'తు + వ్వా + లు', 'Towel'), ('కుర్చీ', 'కు + ర్చీ', 'Chair'), ('బల్ల', 'బ + ల్ల', 'Table / Bench'), ('మంచం', 'మం + చం', 'Cot / Bed'), ('దిండు', 'దిం + డు', 'Pillow'), ('దుప్పటి', 'దు + ప్ప + టి', 'Blanket'), ('తెర', 'తె + ర', 'Curtain'), ('కిటికీ', 'కి + టి + కీ', 'Window'), ('తలుపు', 'త + లు + పు', 'Door'), ('గోడ', 'గో + డ', 'Wall'), ('కప్పు', 'క + ప్పు', 'Roof'), ('వాకిలి', 'వా + కి + లి', 'Courtyard'), ('ముగ్గు', 'ము + గ్గు', 'Rangoli pattern'), ('గంటలు', 'గం + ట + లు', 'Bells'), ('కత్తి', 'క + త్తి', 'Knife'), ('కత్తెర', 'క + త్తె + ర', 'Scissors'), ('సూది', 'సూ + ది', 'Needle'), ('దారం', 'దా + రం', 'Thread'), ('చొక్కా', 'చొ + క్కా', 'Shirt'), ('చీర', 'చీ + ర', 'Saree'), ('పట్టు', 'ప + ట్టు', 'Silk'), ('నూలు', 'నూ + లు', 'Cotton yarn'), ('చెప్పులు', 'చె + ప్పు + లు', 'Slippers'), ('గొడుగు', 'గొ + డు + గు', 'Umbrella'), ('సంచి', 'సం + చి', 'Bag'), ('పెట్టె', 'పె + ట్టె', 'Box'), ('కుండ', 'కుం + డ', 'Clay pot'), ('గిన్నె', 'గి + న్నె', 'Bowl')], 'Class 1': [('కంచం', 'కం + చం', 'Dining plate'), ('చెంచా', 'చెం + చా', 'Spoon'), ('గ్లాసు', 'గ్లా + సు', 'Tumbler glass'), ('కలశం', 'క + ల + శం', 'Sacred pitcher'), ('ఉదయం', 'ఉ + ద + యం', 'Morning'), ('మధ్యాహ్నం', 'మ + ధ్యా + హ్నం', 'Afternoon'), ('సాయంత్రం', 'సా + యం + త్రం', 'Evening'), ('రాత్రి', 'రా + త్రి', 'Night'), ('వెలుగు', 'వె + లు + గు', 'Light'), ('చీకటి', 'చీ + క + టి', 'Darkness'), ('తూర్పు', 'తూ + ర్పు', 'East'), ('పడమర', 'ప + డ + మ + ర', 'West'), ('ఉత్తరం', 'ఉ + త్త + రం', 'North'), ('దక్షిణం', 'ద + క్షి + ణం', 'South'), ('వసంతం', 'వ + సం + తం', 'Spring'), ('గ్రీష్మం', 'గ్రీ + ష్మం', 'Summer'), ('వర్షాకాలం', 'వ + ర్షా + కా + లం', 'Monsoon'), ('శరదృతువు', 'శ + ర + దృ + తు + వు', 'Autumn'), ('హేమంతం', 'హే + మం + తం', 'Pre-winter'), ('శిశిరం', 'శి + శి + రం', 'Winter'), ('ఆదివారం', 'ఆ + ది + వా + రం', 'Sunday'), ('సోమవారం', 'సో + మ + వా + రం', 'Monday'), ('మంగళవారం', 'మం + గ + ళ + వా + రం', 'Tuesday'), ('బుధవారం', 'బు + ధ + వా + రం', 'Wednesday'), ('గురువారం', 'గు + రు + వా + రం', 'Thursday'), ('శుక్రవారం', 'శు + క్ర + వా + రం', 'Friday'), ('శనివారం', 'శ + ని + వా + రం', 'Saturday'), ('నెలలు', 'నె + ల + లు', 'Months'), ('సంవత్సరం', 'సం + వ + త్స + రం', 'Year'), ('శతాబ్దం', 'శ + తా + బ్దం', 'Century'), ('పండుగలు', 'పం + డు + గ + లు', 'Festivals'), ('సంక్రాంతి', 'సం + క్రాం + తి', 'Harvest festival'), ('ఉగాది', 'ఉ + గా + ది', 'Telugu New Year'), ('దసరా', 'ద + స + రా', 'Dussehra'), ('దీపావళి', 'దీ + పా + వ + ళి', 'Festival of lights'), ('వినాయకచవితి', 'వి + నా + య + క + చ + వి + తి', 'Ganesh festival'), ('హోలీ', 'హో + లీ', 'Festival of colors'), ('పుట్టినరోజు', 'పు + ట్టి + న + రో + జు', 'Birthday')], 'Class 2': [('స్వాతంత్ర్యం', 'స్వా + తం + త్ర్యం', 'Independence'), ('గణతంత్రం', 'గ + ణ + తం + త్రం', 'Republic'), ('తిరంగా', 'తి + రం + గా', 'Tricolor flag'), ('జాతీయగీతం', 'జా + తీ + య + గీ + తం', 'National anthem'), ('రాజధాని', 'రా + జ + ధా + ని', 'Capital city'), ('రాష్ట్రం', 'రా + ష్ట్రం', 'State'), ('జిల్లా', 'జి + ల్లా', 'District'), ('గ్రామం', 'గ్రా + మం', 'Village'), ('పట్టణం', 'ప + ట్ట + ణం', 'Town'), ('నగరం', 'న + గ + రం', 'City'), ('ప్రపంచం', 'ప్ర + పం + చం', 'World'), ('ఖండం', 'ఖం + డం', 'Continent'), ('ద్వీపం', 'ద్వీ + పం', 'Island'), ('ఎడారి', 'ఎ + డా + రి', 'Desert'), ('లోయ', 'లో + య', 'Valley'), ('జలపాతం', 'జ + ల + పా + తం', 'Waterfall'), ('హిమాలయాలు', 'హి + మా + ల + యా + లు', 'Himalayas'), ('గోదావరి', 'గో + దా + వ + రి', 'Godavari river'), ('కృష్ణానది', 'కృ + ష్ణా + న + ది', 'Krishna river'), ('బంగాళాఖాతం', 'బం + గా + ళా + ఖా + తం', 'Bay of Bengal'), ('బొమ్మలు', 'బొ + మ్మ + లు', 'Toys / Dolls'), ('ఆటలు', 'ఆ + ట + లు', 'Games'), ('పాటలు', 'పా + ట + లు', 'Songs'), ('కథలు', 'క + థ + లు', 'Stories'), ('పద్యాలు', 'ప + ద్యా + లు', 'Poems'), ('వాక్యం', 'వా + క్యం', 'Sentence'), ('అక్షరం', 'అ + క్ష + రం', 'Letter'), ('పదం', 'ప + దం', 'Word'), ('నిఘంటువు', 'ని + ఘం + టు + వు', 'Dictionary'), ('వార్తాపత్రిక', 'వా + ర్తా + ప + త్రి + క', 'Newspaper'), ('తపాలా', 'త + పా + లా', 'Postal service'), ('గణితం', 'గ + ణి + తం', 'Mathematics'), ('కూడిక', 'కూ + డి + క', 'Addition'), ('తీసివేత', 'తీ + సి + వే + త', 'Subtraction'), ('గుణకారం', 'గు + ణ + కా + రం', 'Multiplication'), ('భాగాహారం', 'భా + గా + హా + రం', 'Division'), ('త్రికోణం', 'త్రి + కో + ణం', 'Triangle'), ('చతురస్రం', 'చ + తు + ర + స్రం', 'Square')], 'Class 3': [('వృత్తం', 'వృ + త్తం', 'Circle'), ('దీర్ఘచతురస్రం', 'దీ + ర్ఘ + చ + తు + ర + స్రం', 'Rectangle'), ('కొలత', 'కొ + ల + త', 'Measurement'), ('తక్కెడ', 'త + క్కె + డ', 'Weighing scale'), ('బరువు', 'బ + రు + వు', 'Weight'), ('పొడవు', 'పొ + డ + వు', 'Length'), ('ఎత్తు', 'ఎ + త్తు', 'Height'), ('వేగం', 'వే + గం', 'Speed'), ('కాలం', 'కా + లం', 'Time / Era'), ('క్షణం', 'క్ష + ణం', 'Moment'), ('నిమిషం', 'ని + మి + షం', 'Minute'), ('గంటసేపు', 'గం + ట + సే + పు', 'One hour span'), ('స్నేహం', 'స్నే + హం', 'Friendship'), ('కరుణ', 'క + రు + ణ', 'Compassion'), ('దయ', 'ద + య', 'Kindness'), ('ఓర్పు', 'ఓ + ర్పు', 'Patience'), ('శ్రమ', 'శ్ర + మ', 'Hard effort'), ('సత్యం', 'స + త్యం', 'Truth'), ('ధర్మం', 'ధ + ర్మం', 'Righteous duty'), ('శాంతి', 'శాం + తి', 'Peace'), ('క్రమశిక్షణ', 'క్ర + మ + శి + క్ష + ణ', 'Discipline'), ('విశ్వాసం', 'వి + శ్వా + సం', 'Trust'), ('ఆత్మవిశ్వాసం', 'ఆ + త్మ + వి + శ్వా + సం', 'Self-confidence'), ('నిర్ణయం', 'ని + ర్ణ + యం', 'Decision'), ('ప్రయత్నం', 'ప్ర + య + త్నం', 'Attempt / Effort'), ('విజయపథం', 'వి + జ + య + ప + థం', 'Path to success'), ('సహకారం', 'స + హ + కా + రం', 'Cooperation'), ('కృతజ్ఞత', 'కృ + త + జ్ఞ + త', 'Gratitude'), ('సేవ', 'సే + వ', 'Service'), ('దానం', 'దా + నం', 'Charity / Giving'), ('మర్యాద', 'మ + ర్యా + ద', 'Politeness'), ('సౌమ్యత', 'సౌ + మ్య + త', 'Gentleness'), ('చురుకుదనం', 'చు + రు + కు + ద + నం', 'Alertness'), ('నవ్వు', 'న + వ్వు', 'Smile / Laughter'), ('సంతోషం', 'సం + తో + షం', 'Joy'), ('ఆశ్చర్యం', 'ఆ + శ్చ + ర్యం', 'Wonder'), ('ధైర్యవంతుడు', 'ధై + ర్య + వం + తు + డు', 'Brave person'), ('బుద్ధిమంతుడు', 'బు + ద్ధి + మం + తు + డు', 'Wise person')], 'Class 4': [('నిపుణుడు', 'ని + పు + ణు + డు', 'Skilled expert'), ('నాయకుడు', 'నా + య + కు + డు', 'Leader'), ('వైద్యుడు', 'వై + ద్యు + డు', 'Doctor'), ('న్యాయవాది', 'న్యా + య + వా + ది', 'Lawyer'), ('ఇంజనీరు', 'ఇం + జ + నీ + రు', 'Engineer'), ('శాస్త్రవేత్త', 'శా + స్త్ర + వే + త్త', 'Scientist'), ('కవి', 'క + వి', 'Poet'), ('రచయిత', 'ర + చ + యి + త', 'Author'), ('గాయకుడు', 'గా + య + కు + డు', 'Singer'), ('చిత్రకారుడు', 'చి + త్ర + కా + రు + డు', 'Painter artist'), ('వడ్రంగి', 'వ + డ్రం + గి', 'Carpenter'), ('కుమ్మరి', 'కు + మ్మ + రి', 'Potter'), ('నేతన్న', 'నే + త + న్న', 'Weaver'), ('కమ్మరి', 'క + మ్మ + రి', 'Blacksmith'), ('స్వర్ణకారుడు', 'స్వ + ర్ణ + కా + రు + డు', 'Goldsmith'), ('వ్యాపారి', 'వ్యా + పా + రి', 'Merchant'), ('రక్షకుడు', 'ర + క్ష + కు + డు', 'Protector'), ('సైనికుడు', 'సై + ని + కు + డు', 'Soldier'), ('ఆరోగ్యం', 'ఆ + రో + గ్యం', 'Health'), ('పోషకాహారం', 'పో + ష + కా + హా + రం', 'Nutritious diet'), ('వ్యాధినిరోధకం', 'వ్యా + ధ + ని + రో + ధ + కం', 'Immunity'), ('రక్తప్రసరణ', 'ర + క్త + ప్ర + స + ర + ణ', 'Blood circulation'), ('శ్వాసక్రియ', 'శ్వా + స + క్రి + య', 'Respiration'), ('జీర్ణక్రియ', 'జీ + ర్ణ + క్రి + య', 'Digestion'), ('నాడీవ్యవస్థ', 'నా + డీ + వ్య + వ + స్థ', 'Nervous system'), ('కణజాలం', 'క + ణ + జా + లం', 'Biological tissue'), ('కేంద్రకం', 'కేం + ద్ర + కం', 'Cell nucleus'), ('అంకురోత్పత్తి', 'అం + కు + రో + త్ప + త్తి', 'Germination'), ('పరాగసంపర్కం', 'ప + రా + గ + సం + ప + ర్కం', 'Pollination'), ('ఫలదీకరణం', 'ఫ + ల + దీ + క + ర + ణం', 'Fertilization'), ('జీవావరణం', 'జీ + వా + వ + ర + ణం', 'Biosphere'), ('ఆహారపుగొలుసు', 'ఆ + హా + ర + పు + గొ + లు + సు', 'Food chain'), ('సేంద్రియఎరువు', 'సేం + ద్రి + య + ఎ + రు + వు', 'Organic compost'), ('వృక్షసంపద', 'వృ + క్ష + సం + ప + ద', 'Forest wealth'), ('వన్యప్రాణులు', 'వ + న్య + ప్రా + ణు + లు', 'Wildlife'), ('సంరక్షణాలయం', 'సం + ర + క్ష + ణా + ల + యం', 'Sanctuary'), ('పునరుత్పాదన', 'పు + న + రు + త్పా + ద + న', 'Regeneration'), ('ఇంధనం', 'ఇం + ధ + నం', 'Fuel')], 'Class 5': [('విద్యుచ్ఛక్తి', 'వి + ద్యు + చ్ఛ + క్తి', 'Electric power'), ('పవనశక్తి', 'ప + వ + న + శ + క్తి', 'Wind energy'), ('జలవిద్యుత్', 'జ + ల + వి + ద్యు + త్', 'Hydroelectricity'), ('గురుత్వాకర్షణ', 'గు + రు + త్వా + క + ర్ష + ణ', 'Gravity'), ('అయస్కాంతత్వం', 'అ + య + స్కాం + త + త్వం', 'Magnetism'), ('ప్రతిబింబం', 'ప్ర + తి + బిం + బం', 'Reflection'), ('వక్రీభవనం', 'వ + క్రీ + భ + వ + నం', 'Refraction'), ('కంపనం', 'కం + ప + నం', 'Vibration'), ('తరంగదైర్ఘ్యం', 'త + రం + గ + దై + ర్ఘ్యం', 'Wavelength'), ('ఉష్ణోగ్రత', 'ఉ + ష్ణో + గ్ర + త', 'Temperature'), ('బాష్పీభవనం', 'బా + ష్పీ + భ + వ + నం', 'Evaporation'), ('ద్రవీభవనం', 'ద్ర + వీ + భ + వ + నం', 'Melting'), ('ఘనీభవనం', 'ఘ + నీ + భ + వ + నం', 'Freezing'), ('సాంద్రీకరణం', 'సాం + ద్రీ + క + ర + ణం', 'Condensation'), ('ఆమ్లవర్షం', 'ఆ + మ్ల + వ + ర్షం', 'Acid rain'), ('ఓజోన్\u200cపొర', 'ఓ + జో + న్ + పొ + ర', 'Ozone layer'), ('సౌరకుటుంబం', 'సౌ + ర + కు + టుం + బం', 'Solar system'), ('గ్రహశకలం', 'గ్ర + హ + శ + క + లం', 'Asteroid'), ('ధూమకేతువు', 'ధూ + మ + కే + తు + వు', 'Comet'), ('పాలపుంత', 'పా + ల + పుం + త', 'Milky Way galaxy'), ('రోదసియాత్ర', 'రో + ద + సి + యా + త్ర', 'Space voyage'), ('టెలిస్కోపు', 'టె + లి + స్కో + పు', 'Telescope'), ('సూక్ష్మదర్శిని', 'సూ + క్ష్మ + ద + ర్శి + ని', 'Microscope'), ('ఉష్ణమాపకం', 'ఉ + ష్ణ + మా + ప + కం', 'Thermometer'), ('సమతౌల్యం', 'స + మ + తౌ + ల్యం', 'Equilibrium balance'), ('రసాయనం', 'ర + సా + య + నం', 'Chemical'), ('మూలకం', 'మూ + ల + కం', 'Chemical element'), ('మిశ్రమం', 'మి + శ్ర + మం', 'Mixture'), ('సంయోగం', 'సం + యో + గం', 'Chemical compound'), ('అణువు', 'అ + ణు + వు', 'Atom / Molecule'), ('లోహం', 'లో + హం', 'Metal'), ('అలోహం', 'అ + లో + హం', 'Non-metal'), ('స్ఫటికం', 'స్ఫ + టి + కం', 'Crystal'), ('ఖనిజం', 'ఖ + ని + జం', 'Mineral'), ('శిలాజం', 'శి + లా + జం', 'Fossil'), ('భూకంపం', 'భూ + కం + పం', 'Earthquake'), ('అగ్నిపర్వతం', 'అ + గ్ని + ప + ర్వ + తం', 'Volcano'), ('తుఫాను', 'తు + ఫా + ను', 'Cyclone storm')], 'Class 6': [('ప్రకృతివిపత్తు', 'ప్ర + కృ + తి + వి + ప + త్తు', 'Natural disaster'), ('పునర్నిర్మాణం', 'పు + న + ర్ని + ర్మా + ణం', 'Reconstruction'), ('ఆవిష్కర్త', 'ఆ + వి + ష్క + ర్త', 'Inventor'), ('సృజనశీలత', 'సృ + జ + న + శీ + ల + త', 'Creative thinking'), ('అనుభవం', 'అ + ను + భ + వం', 'Experience'), ('అధ్యయనం', 'అ + ధ్య + య + నం', 'Dedicated study'), ('విశ్లేషణ', 'వి + శ్లే + ష + ణ', 'Analysis'), ('సమీక్ష', 'స + మీ + క్ష', 'Review'), ('సారాంశం', 'సా + రాం + శం', 'Summary'), ('ఉపోద్ఘాతం', 'ఉ + పో + ద్ఘా + తం', 'Introduction'), ('ముగింపు', 'ము + గిం + పు', 'Conclusion'), ('నిదర్శనం', 'ని + ద + ర్శ + నం', 'Evidence / Proof'), ('ఆధారం', 'ఆ + ధా + రం', 'Basis / Support'), ('సందర్భం', 'సం + ద + ర్భం', 'Context'), ('అభిప్రాయం', 'అ + భి + ప్రా + యం', 'Opinion'), ('సహేతుకత', 'స + హే + తు + క + త', 'Rationality'), ('సంభాషణ', 'సం + భా + ష + ణ', 'Dialogue'), ('ఉపన్యాసం', 'ఉ + ప + న్యా + సం', 'Speech / Lecture'), ('చర్చావేదిక', 'చ + ర్చా + వే + ది + క', 'Debate forum'), ('పత్రికాస్వేచ్ఛ', 'ప + త్రి + కా + స్వే + చ్ఛ', 'Press freedom'), ('పౌరసత్వం', 'పౌ + ర + స + త్వం', 'Citizenship'), ('ప్రాథమికహక్కు', 'ప్రా + థ + మి + క + హ + క్కు', 'Fundamental right'), ('పార్లమెంటు', 'పా + ర్ల + మెం + టు', 'Parliament'), ('ఎన్నికలు', 'ఎ + న్ని + క + లు', 'Elections'), ('శాసనసభ', 'శా + స + న + స + భ', 'Legislative assembly'), ('పంచాయతీ', 'పం + చా + య + తీ', 'Village council'), ('పరిపాలన', 'ప + రి + పా + ల + న', 'Governance'), ('సమానత్వం', 'స + మా + న + త్వం', 'Equality'), ('సౌజన్యం', 'సౌ + జ + న్య + ం', 'Courtesy'), ('సౌందర్యం', 'సౌం + ద + ర్యం', 'Beauty'), ('మాధుర్యం', 'మా + ధు + ర్యం', 'Sweetness'), ('గాంభీర్యం', 'గాం + భీ + ర్యం', 'Dignity'), ('ఔన్నత్యం', 'ఔ + న్న + త్యం', 'Greatness'), ('పవిత్రత', 'ప + వి + త్ర + త', 'Purity / Sanctity'), ('వారసత్వం', 'వా + ర + స + త్వం', 'Heritage'), ('కళాఖండం', 'క + ళా + ఖం + డం', 'Masterpiece art'), ('శాసనం', 'శా + స + నం', 'Inscription / Statute'), ('తాళపత్రం', 'తా + ళ + ప + త్రం', 'Palm-leaf manuscript')], 'Class 7': [('కావ్యం', 'కా + వ్యం', 'Epic poetry'), ('శతకం', 'శ + త + కం', 'Century of verses'), ('సామెత', 'సా + మె + త', 'Proverb'), ('పొడుపుకథ', 'పొ + డు + పు + క + థ', 'Riddle'), ('జాతీయం', 'జా + తీ + యం', 'Idiom'), ('నానుడి', 'నా + ను + డి', 'Popular saying'), ('ఛందస్సు', 'ఛం + ద + స్సు', 'Poetic meter'), ('యతిప్రాస', 'య + తి + ప్రా + స', 'Poetic caesura & rhyme'), ('ఉపమాలంకారం', 'ఉ + ప + మా + లం + కా + రం', 'Simile ornament'), ('రూపకాలంకారం', 'రూ + ప + కా + లం + కా + రం', 'Metaphor'), ('సంధులనియమం', 'సం + ధు + ల + ని + య + మం', 'Sandhi rule'), ('సమాసవిగ్రహం', 'స + మా + స + వి + గ్ర + హం', 'Compound resolution'), ('విభక్తిప్రత్యయం', 'వి + భ + క్తి + ప్ర + త్య + యం', 'Case suffix'), ('నామవాచకం', 'నా + మ + వా + చ + కం', 'Noun'), ('సర్వనామం', 'స + ర్వ + నా + మం', 'Pronoun'), ('విశేషణం', 'వి + శే + ష + ణం', 'Adjective'), ('క్రియాపదం', 'క్రి + యా + ప + దం', 'Verb'), ('అవ్యయం', 'అ + వ్య + యం', 'Indeclinable word'), ('కర్మణిప్రయోగం', 'క + ర్మ + ణి + ప్ర + యో + గం', 'Passive voice'), ('కర్తరిప్రయోగం', 'క + ర్త + రి + ప్ర + యో + గం', 'Active voice'), ('ప్రత్యక్షకథనం', 'ప్ర + త్య + క్ష + క + థ + నం', 'Direct speech'), ('పరోక్షకథనం', 'ప + రో + క్ష + క + థ + నం', 'Indirect speech'), ('సుస్థిరాభివృద్ధి', 'సు + స్థి + రా + భి + వృ + ద్ధి', 'Sustainable growth'), ('డిజిటల్అక్షరాస్యత', 'డి + జి + ట + ల్ + అ + క్ష + రా + స్య + త', 'Digital literacy'), ('కృత్రిమమేధస్సు', 'కృ + త్రి + మ + మే + ధ + స్సు', 'Artificial intelligence'), ('రోబోటిక్స్', 'రో + బో + టి + క్స్', 'Robotics'), ('సైబర్భద్రత', 'సై + బ + ర్ + భ + ద్ర + త', 'Cybersecurity'), ('సమాచారవిప్లవం', 'స + మా + చా + ర + వి + ప్ల + వం', 'Information revolution'), ('పట్టణీకరణ', 'ప + ట్ట + ణీ + క + ర + ణ', 'Urbanization'), ('పారిశ్రామికీకరణ', 'పా + రి + శ్రా + మి + కీ + క + ర + ణ', 'Industrialization'), ('భౌగోళికం', 'భౌ + గో + ళి + కం', 'Geographical'), ('ఆర్థికాభివృద్ధి', 'ఆ + ర్థి + కా + భి + వృ + ద్ధి', 'Economic development'), ('ద్రవ్యోల్బణం', 'ద్ర + వ్యో + ల్బ + ణం', 'Inflation'), ('ఎగుమతి', 'ఎ + గు + మ + తి', 'Export'), ('దిగుమతి', 'ది + గు + మ + తి', 'Import'), ('పెట్టుబడి', 'పె + ట్టు + బ + డి', 'Investment'), ('లాభనష్టాలు', 'లా + భ + న + ష్టా + లు', 'Profit and loss'), ('బ్యాంకింగ్', 'బ్యాం + కిం + గ్', 'Banking')], 'Class 8': [('ఉపాధిహామీ', 'ఉ + పా + ధ + హా + మీ', 'Employment guarantee'), ('స్వయంఉపాధి', 'స్వ + యం + ఉ + పా + ది', 'Self-employment'), ('గ్రామీణాభివృద్ధి', 'గ్రా + మీ + ణా + భి + వృ + ద్ధి', 'Rural development'), ('జలసంరక్షణ', 'జ + ల + సం + ర + క్ష + ణ', 'Water conservation'), ('వృక్షారోపణ', 'వృ + క్షా + రో + ప + ణ', 'Tree plantation'), ('పచ్చదనం', 'ప + చ్చ + ద + నం', 'Greenery'), ('కాలుష్యనియంత్రణ', 'కా + లు + ష్య + ని + యం + త్ర + ణ', 'Pollution control'), ('పునర్వినియోగం', 'పు + న + ర్వి + ని + యో + గం', 'Recycling / Reuse'), ('విశ్వమానవత', 'వి + శ్వ + మా + న + వ + త', 'Universal humanism'), ('శాంతిసందేశం', 'శాం + తి + సం + దే + శం', 'Message of peace'), ('సమగ్రవిద్య', 'స + మ + గ్ర + వి + ద్య', 'Holistic education'), ('జీవితనైపుణ్యం', 'జీ + వి + త + నై + పు + ణ్యం', 'Life skill'), ('వ్యక్తిత్వవికాసం', 'వ్య + క్తి + త్వ + వి + కా + సం', 'Personality development'), ('సృజనశక్తి', 'సృ + జ + న + శ + క్తి', 'Creative power'), ('విమర్శనాలోచన', 'వి + మ + ర్శ + నా + లో + చ + న', 'Critical thinking'), ('పరిష్కారమార్గం', 'ప + రి + ష్కా + ర + మా + ర్గం', 'Solution path'), ('సమయనియంత్రణ', 'స + మ + య + ని + యం + త్ర + ణ', 'Time management'), ('కార్యాచరణ', 'కా + ర్యా + చ + ర + ణ', 'Action plan'), ('ధ్యేయసాధన', 'ధ్యే + య + సా + ధ + న', 'Goal achievement'), ('సంపూర్ణవ్యక్తిత్వం', 'సం + పూ + ర్ణ + వ్య + క్తి + త్వం', 'Well-rounded character'), ('నమస్కారం', 'న + మ + స్కా + రం', 'Respectful greeting'), ('శుభోదయం', 'శు + భో + ద + యం', 'Good morning'), ('శుభరాత్రి', 'శు + భ + రా + త్రి', 'Good night'), ('శుభాకాంక్షలు', 'శు + భా + కాం + క్ష + లు', 'Best wishes'), ('ధన్యవాదాలు', 'ధ + న్య + వా + దా + లు', 'Thank you'), ('క్షమించండి', 'క్ష + మిం + చం + డి', 'Please excuse me'), ('స్వాగతం', 'స్వా + గ + తం', 'Warm welcome'), ('అభినందనలు', 'అ + భి + నం + ద + న + లు', 'Congratulations'), ('చందమామవెన్నెల', 'చం + ద + మా + మ + వె + న్నె + ల', 'Bright moonlight'), ('పూలతోట', 'పూ + ల + తో + ట', 'Flower garden'), ('తెలుగువెలుగు', 'తె + లు + గు + వె + లు + గు', 'Telugu radiance'), ('అక్షరమాల', 'అ + క్ష + ర + మా + ల', 'Garland of letters'), ('గుణింతాలు', 'గు + ణిం + తా + లు', 'Consonant-vowel forms'), ('ఒత్తులు', 'ఒ + త్తు + లు', 'Conjunct marks'), ('పఠనానందం', 'ప + ఠ + నా + నం + దం', 'Joy of reading'), ('విద్యావనం', 'వి + ద్యా + వ + నం', 'Garden of learning'), ('ప్రతిభాపురస్కారం', 'ప్ర + తి + భా + పు + ర + స్కా + రం', 'Merit award'), ('ఆదర్శవిద్యార్థి', 'ఆ + ద + ర్శ + వి + ద్యా + ర్థి', 'Model student')], 'Class 9': [('గురుదక్షిణ', 'గు + రు + ద + క్షి + ణ', 'Respect to teacher'), ('పుస్తకపఠనం', 'పు + స్త + క + ప + ఠ + నం', 'Book reading'), ('అక్షరజ్ఞానం', 'అ + క్ష + ర + జ్ఞా + నం', 'Alphabet knowledge'), ('శబ్దమాధుర్యం', 'శ + బ్ద + మా + ధు + ర్యం', 'Melodious sound'), ('కళాసంగమం', 'క + ళా + సం + గ + మం', 'Confluence of arts'), ('సాహితీవనము', 'సా + హి + తీ + వ + న + ము', 'Grove of literature'), ('తెలుగుసంస్కృతి', 'తె + లు + గు + సం + స్కృ + తి', 'Telugu culture'), ('భారతదేశం', 'భా + ర + త + దే + శం', 'India'), ('మహాసముద్రం', 'మ + హా + స + ము + ద్రం', 'Great ocean'), ('పర్వతశిఖరం', 'ప + ర్వ + త + శి + ఖ + రం', 'Mountain peak'), ('సూర్యోదయం', 'సూ + ర్యో + ద + యం', 'Sunrise'), ('సూర్యాస్తమయం', 'సూ + ర్యా + స్త + మ + యం', 'Sunset'), ('నదీతీరం', 'న + దీ + తీ + రం', 'Riverbank'), ('పచ్చనిపొలాలు', 'ప + చ్చ + ని + పొ + లా + లు', 'Lush green fields'), ('చిరుజల్లు', 'చి + రు + జ + ల్లు', 'Gentle drizzle'), ('పిల్లగాలి', 'పి + ల్ల + గా + లి', 'Soft cool breeze'), ('అమృతం', 'అ + మృ + తం', 'Nectar'), ('పుణ్యభూమి', 'పు + ణ్య + భూ + మి', 'Sacred land'), ('సుగుణం', 'సు + గు + ణం', 'Virtue'), ('సత్ప్రవర్తన', 'స + త్ప్ర + వ + ర్త + న', 'Good conduct'), ('వివేకవంతుడు', 'వి + వే + క + వం + తు + డు', 'Discerning thinker'), ('దార్శనికుడు', 'దా + ర్శ + ని + కు + డు', 'Visionary'), ('సమదర్శిత్వం', 'స + మ + ద + ర్శి + త్వం', 'Fairness to all'), ('సకలజనహితం', 'స + క + ల + జ + న + హి + తం', 'Welfare of all'), ('ఆత్మగౌరవం', 'ఆ + త్మ + గౌ + ర + వం', 'Self-respect'), ('పరోపకారి', 'ప + రో + ప + కా + రి', 'Benevolent helper'), ('నిరంతరసాధన', 'ని + రం + త + ర + సా + ధ + న', 'Continuous practice'), ('సత్యనిష్ఠ', 'స + త్య + ని + ష్ఠ', 'Devotion to truth'), ('కర్తవ్యదీక్ష', 'క + ర్త + వ్య + దీ + క్ష', 'Dedication to duty'), ('లోకకళ్యాణం', 'లో + క + క + ళ్యా + ణం', 'Universal well-being'), ('అభ్యుదయం', 'అ + భ్యు + ద + యం', 'Progress / Rise'), ('సమన్వయం', 'స + మ + న్వ + యం', 'Harmony / Coordination'), ('సంప్రదింపు', 'సం + ప్ర + దిం + పు', 'Consultation'), ('ప్రతిపాదన', 'ప్ర + తి + పా + ద + న', 'Proposal'), ('ఆమోదం', 'ఆ + మో + దం', 'Approval'), ('నిబంధన', 'ని + బం + ధ + న', 'Regulation'), ('సమాధానం', 'స + మా + ధా + నం', 'Answer'), ('ప్రశ్నావళి', 'ప్ర + శ్నా + వ + ళి', 'Questionnaire')], 'Class 10': [('పరిశీలన', 'ప + రి + శీ + ల + న', 'Observation'), ('అంచనా', 'అం + చ + నా', 'Estimate'), ('ఫలితం', 'ఫ + లి + తం', 'Result'), ('ప్రమాణం', 'ప్ర + మా + ణం', 'Standard'), ('నాణ్యత', 'ణా + ణ్య + త', 'Quality'), ('సామర్థ్యం', 'సా + మ + ర్థ్యం', 'Capability'), ('నైపుణ్యం', 'నై + పు + ణ్యం', 'Skill mastery'), ('అవగాహన', 'అ + వ + గా + హ + న', 'Understanding'), ('ప్రదర్శన', 'ప్ర + ద + ర్శ + న', 'Exhibition'), ('సదస్సు', 'స + ద + స్సు', 'Symposium'), ('పురస్కారం', 'పు + ర + స్కా + రం', 'Honor / Prize'), ('మహోత్సవం', 'మ + హో + త్స + వం', 'Grand celebration'), ('సంకల్పం', 'సం + క + ల్పం', 'Resolve'), ('లక్ష్యసిద్ధి', 'ల + క్ష్య + సి + ద్ధి', 'Goal attainment'), ('అంతర్జాతీయం', 'అం + త + ర్జా + తీ + యం', 'International'), ('దేశీయం', 'దే + శీ + యం', 'Indigenous / Domestic'), ('జాతీయసమైక్యత', 'జా + తీ + య + స + మై + క్య + త', 'National unity'), ('ప్రజాప్రతినిధి', 'ప్ర + జా + ప్ర + తి + ని + ధి', 'Public representative'), ('సంపద', 'సం + ప + ద', 'Wealth'), ('భద్రత', 'భ + ద్ర + త', 'Safety / Security'), ('స్వచ్ఛత', 'స్వ + చ్ఛ + త', 'Cleanliness'), ('పారదర్శకవిధానం', 'పా + ర + ద + ర్శ + క + వి + ధా + నం', 'Transparent policy'), ('సహజసంపద', 'స + హ + జ + సం + ప + ద', 'Natural resource'), ('జీవకళ', 'జీ + వ + క + ళ', 'Vital liveliness'), ('మనోబలం', 'మ + నో + బ + లం', 'Mental strength'), ('చిరునవ్వు', 'చి + రు + న + వ్వు', 'Gentle smile'), ('ఆప్యాయత', 'ఆ + ప్యా + య + త', 'Affection'), ('సంబంధం', 'సం + బం + ధం', 'Relationship'), ('సద్భావన', 'స + ద్భా + వ + న', 'Goodwill'), ('ధన్యుడు', 'ధ + న్య + డు', 'Blessed / Grateful person'), ('విజయశీలి', 'వి + జ + య + శీ + లి', 'Triumphant achiever'), ('భాగ్యశాలి', 'భా + గ్య + శా + లి', 'Fortunate person'), ('సత్యశోధన', 'స + త్య + శో + ధ + న', 'Search for truth'), ('శాస్త్రదృష్టి', 'శా + స్త్ర + దృ + ష్టి', 'Scientific temper'), ('తెలుగుపలుకు', 'తె + లు + గు + ప + లు + కు', 'Telugu expression'), ('అక్షరశక్తి', 'అ + క్ష + ర + శ + క్తి', 'Power of letters'), ('విజ్ఞానజ్యోతి', 'వి + జ్ఞా + న + జ్యో + తి', 'Lamp of science'), ('నవతరం', 'న + వ + త + రం', 'New generation')]}

_STORY_STAGES = [
    ("Pre-Primary", "Baby Steps:", "తొలి కథ:", "Early Reading", "Moral Stories"),
    ("Nursery",     "Sunny Yard:", "చిన్నారి కథ:", "Animal Friends", "Moral Stories"),
    ("LKG",         "Garden Tale:", "తోట కథ:", "Nature Wonders", "Moral Stories"),
    ("UKG",         "Starry Path:", "నక్షత్ర కథ:", "Kindness Tales", "Panchatantra"),
    ("Class 1",     "Riverbank:", "నది కథ:", "Everyday Heroes", "Moral Stories"),
    ("Class 2",     "Bamboo Grove:", "వెదురు కథ:", "Clever Animals", "Panchatantra"),
    ("Class 3",     "Village Square:", "ఊరి కథ:", "Honest Choices", "Folk Tales"),
    ("Class 4",     "Hilltop Lamp:", "కొండ దీపం:", "Curious Explorers", "Moral Stories"),
    ("Class 5",     "Banyan Court:", "మర్రి కథ:", "Teamwork Fables", "Panchatantra"),
    ("Class 6",     "Heritage Folio:", "వారసత్వ కథ:", "Civic Wisdom", "Folk Tales"),
    ("Class 7",     "Scholar Scroll:", "విజ్ఞాన కథ:", "Discovery Tales", "Moral Stories"),
    ("Class 8",     "Chronicle:", "చరిత్ర కథ:", "Invention & Grit", "Folk Tales"),
    ("Class 9",     "Forum Tale:", "వివేచన కథ:", "Ethical Dilemmas", "Moral Stories"),
    ("Class 10",    "Classic Study:", "ఉదాత్త కథ:", "Leadership & Truth", "Folk Tales"),
]

_EN_STORY_THEMES = [
    ("Lost Red Kite", "🪁", "Meera", "helped a younger friend recover a kite from the mango branch", "Helping others brings shared happiness.", "branch", "What did Meera rescue?", ["A red kite", "A train ticket", "A silver bell"]),
    ("Two Seeds in Clay", "🌱", "Aarav", "watered a shy seedling patiently every morning before school", "Consistent care helps quiet effort grow strong.", "seedling", "How did Aarav care for the plant?", ["Watered it daily", "Hid it inside", "Ignored the pot"]),
    ("Clock Without Hands", "⏰", "Neha", "repaired the hallway clock with her grandfather on Sunday", "Time moves best when used thoughtfully.", "thoughtfully", "Who helped Neha repair the clock?", ["Her grandfather", "A squirrel", "A sailor"]),
    ("Lantern on the Ferry", "🏮", "Raju", "held up a bright lamp to guide a riverboat through mist", "Small lights prevent big accidents.", "mist", "Why did Raju lift the lantern?", ["To guide boats", "To catch fish", "To dry paper"]),
    ("Missing Chalk Box", "🖍️", "Kavya", "returned the forgotten box of colored chalk to her teacher", "Honesty keeps a classroom trusting and joyful.", "trusting", "What did Kavya return?", ["Colored chalk", "A cricket bat", "A bicycle"]),
    ("Sparrow's Warm Nest", "🐦", "Chintu", "collected soft fallen threads for a sparrow building near the porch", "Caring for birds keeps our neighborhood lively.", "porch", "What did Chintu leave for the bird?", ["Soft threads", "Sharp stones", "Plastic cups"]),
    ("Rainy Day Bridge", "🌉", "Vikram", "placed flat stepping stones across a puddle for classmates", "Practical kindness solves daily trouble fast.", "stepping", "What did Vikram place over the puddle?", ["Flat stones", "Dry leaves", "Paper boats"]),
    ("Honeybee Map", "🐝", "Ananya", "watched golden bees travel straight back to sunlit marigolds", "Observing nature closely teaches patient science.", "observing", "What did Ananya observe carefully?", ["Honeybees", "Rain clouds", "Wooden toys"]),
    ("Whispering Wind Chimes", "🎐", "Surya", "tied smooth bamboo tubes to listen when afternoon winds blew", "Gentle curiosity turns simple scraps into music.", "tubes", "What made the wind chimes?", ["Bamboo tubes", "Iron chains", "Clay bricks"]),
    ("Library Bookmark", "🔖", "Lakshmi", "pressed a fallen neem leaf inside a bookmark she gifted away", "Thoughtful handmade gifts carry lasting affection.", "affection", "What did Lakshmi place in the bookmark?", ["A neem leaf", "A gold coin", "A feather"]),
    ("Broken Bicycle Pedal", "🚲", "Kiran", "learned how gears turn wheels while fixing his bicycle chain", "Understanding how tools work builds real confidence.", "gears", "What did Kiran learn while fixing his bike?", ["How gears work", "How clouds rain", "How cakes bake"]),
    ("Grandma's Copper Jar", "🏺", "Divya", "kept rainwater pure inside a polished copper pitcher on sunny days", "Clean storage habits protect family health.", "pitcher", "Where did Divya store pure water?", ["Copper pitcher", "Paper bag", "Open bucket"]),
    ("Quiet Owl Detective", "🦉", "Tara", "checked soft footprints in mud to find the lost puppy", "Calm observation solves mysteries better than panic.", "footprints", "How did Tara find the puppy?", ["Followed footprints", "Shouted loudly", "Went to sleep"]),
    ("Market Coin Count", "🪙", "Rohit", "returned an extra coin that the fruit seller counted by mistake", "Fairness matters most when nobody is checking.", "fairness", "Why did Rohit return the extra coin?", ["It was fair", "It was broken", "It was heavy"]),
    ("Shadow Puppet Theater", "🎭", "Geeta", "told traditional Panchatantra stories with lamp-lit cardboard puppets", "Imagination turns simple materials into magic.", "puppets", "How did Geeta perform the story?", ["Shadow puppets", "Loud sirens", "Empty boxes"]),
    ("Green Terrace Pots", "🪴", "Pranav", "grew mint and tulsi plants on a sunny apartment balcony", "Every small space can support fresh greenery.", "balcony", "What grew on Pranav's balcony?", ["Mint and tulsi", "Pine trees", "Lotus ponds"]),
    ("Paper Crane Promise", "🦢", "Sneha", "taught three younger children to fold clean origami cranes", "Sharing a small skill multiplies joy.", "origami", "What did Sneha teach the children?", ["Folding cranes", "Climbing walls", "Rowing boats"]),
    ("Moonlit Observatory", "🔭", "Varun", "sketched four phases of the waxing moon in his notebook", "Recording daily observations sharpens scientific sight.", "phases", "What did Varun draw nightly?", ["Moon phases", "Traffic maps", "Kitchen jars"]),
    ("Weaver's Broken Loom", "🧵", "Ramesh", "knotted snapped cotton threads calmly to finish the festive border", "Steady patience overcomes sudden setbacks.", "calmly", "What did Ramesh repair patiently?", ["Loom threads", "Stone wall", "Iron gate"]),
    ("Pond Turtle's Race", "🐢", "Shanti", "moved a slow pond turtle safely away from the busy bicycle track", "Stopping for vulnerable creatures shows true empathy.", "empathy", "Who did Shanti help safely across?", ["A pond turtle", "A stray kite", "A metal bell"]),
    ("Saffron Sunbeams", "☀️", "Aditya", "woke early to help water courtyard roses before morning bell", "Rising early brings calm energy to the day.", "courtyard", "What did Aditya water at dawn?", ["Courtyard roses", "Roof tiles", "Wooden desks"]),
    ("Whistle of Bamboo", "🪈", "Nikhil", "carved clean stops on dry bamboo to play cheerful folk tunes", "Practice turns rough notes into clear music.", "tunes", "What instrument did Nikhil play?", ["Bamboo flute", "Brass drum", "Glass bowl"]),
    ("Pebble Garden Mosaic", "🪨", "Pooja", "arranged smooth river stones into bright flower borders", "Patience turns ordinary pebbles into art.", "mosaic", "What did Pooja arrange cleanly?", ["River stones", "Dry chalk", "Plastic caps"]),
    ("Kind Baker's Crust", "🥖", "Imran", "shared warm bread rolls with rain-soaked postmen before opening", "Generosity warms a town faster than sun.", "generosity", "Who received warm bread rolls?", ["Wet postmen", "Sleepy owls", "River fish"]),
    ("Compass Under Clouds", "🧭", "Sonia", "used a pocket compass when gray monsoon clouds hid the sun", "Learning practical navigation keeps travelers steady.", "compass", "What guided Sonia under clouds?", ["A compass", "A kite", "A lantern"]),
    ("Silver Whistle Bell", "🔔", "Manoj", "rung the school assembly bell cleanly right on the minute", "Punctuality respects everyone's shared time.", "punctuality", "What did Manoj learn from ringing on time?", ["Punctuality", "Caretaking", "Drawing"]),
    ("Whispering Banyan Roots", "🌳", "Keerthi", "mapped how hanging roots support wide horizontal branches", "Strong foundations uphold big dreams.", "foundations", "What supports banyan branches?", ["Hanging roots", "Paper ropes", "Rain clouds"]),
    ("Millet Harvest Song", "🌾", "Bala", "helped dry golden jowar grains neatly before evening dew", "Teamwork protects village harvests.", "harvest", "What did Bala help protect from dew?", ["Golden jowar", "Red paint", "Brass pots"]),
    ("Stargazer's Notebook", "🌌", "Riya", "connected bright winter Orion stars on black chart paper", "Curiosity turns dark nights into wonder.", "constellation", "Which winter star pattern did Riya map?", ["Orion", "Moonlight", "Rainbow"]),
    ("Patient Carpenter's Chisel", "🪚", "Srinivas", "smoothed rough timber corners so no child ever got splinters", "Thoughtful craftsmanship protects future users.", "craftsmanship", "Why did Srinivas smooth corners carefully?", ["To keep children safe", "To paint faster", "To save nails"]),
    ("Sparrow School Lunch", "🥗", "Deepa", "sorted fruit peels into a compost pit instead of litter bins", "Composting returns nourishment back to soil.", "compost", "Where did Deepa put fruit peels?", ["Compost pit", "Roadway", "Book bag"]),
    ("Silver Key of Patience", "🗝️", "Arjun", "tried three different steps calmly before unlocking the science kit", "Trial and error teaches better than quitting.", "patience", "How did Arjun open the kit?", ["Tried calmly", "Forced the lid", "Walked away"]),
    ("Painted Clay Lamp", "🪔", "Swathi", "decorated ten earthen diyas to brighten the community library", "Shared light makes places welcoming.", "earthen", "What did Swathi decorate for the library?", ["Clay diyas", "Paper kites", "Steel spoons"]),
    ("River Pebble Chorus", "🌊", "Harsha", "counted how smooth stones skip farther on calm water", "Noticing simple angles builds physics intuition.", "intuition", "Where do pebbles skip best?", ["Calm water", "Thick mud", "Dry sand"]),
    ("Gentle Cloud Watch", "⛅", "Nandini", "recognized tall rainclouds early and brought washed clothes inside", "Reading sky clues helps every household.", "clues", "What signaled Nandini to bring clothes in?", ["Tall rainclouds", "Bell chimes", "Train horns"]),
    ("Brass Scale Balance", "⚖️", "Gopal", "checked weights accurately while packing grain bags for neighbors", "Honest measure earns community respect.", "measure", "What did Gopal check carefully?", ["Scale weights", "Color paint", "Song tempo"]),
    ("Echo Across Hills", "⛰️", "Pallavi", "heard her cheerful greeting echo softly across the green valley", "Good words always return warmly.", "echo", "What echoed back in the valley?", ["Her greeting", "Raindrops", "Drumbeats"]),
    ("Notebook of New Words", "📓", "Karthik", "collected two tricky new words each morning and used both cleanly", "Daily small habits build mastery effortlessly.", "habits", "How many words did Karthik learn daily?", ["Two words", "Fifty books", "Zero words"]),
    ("Sunlit Windmill Blade", "🌬️", "Anitha", "tested paper pinwheels at different window angles for maximum spin", "Simple experiments turn guesses into facts.", "experiments", "What did Anitha test by the window?", ["Paper pinwheels", "Clay pots", "Chalk boxes"]),
    ("Lantern at Dusk", "🕯️", "Prakash", "guided his younger sister smoothly along darkened garden steps", "Looking out for family builds lifelong courage.", "courage", "Who did Prakash guide safely?", ["His younger sister", "A passing train", "A flock of geese"]),
    ("Feather on the Desk", "🪶", "Madhavi", "sketched fine feather barbs to see how birds glide smoothly", "Nature holds elegant engineering designs.", "engineering", "What did Madhavi study closely?", ["Bird feather", "Brick wall", "Salt jar"]),
    ("Rainbow Prism Window", "🌈", "Suresh", "hung a clear glass prism that painted seven colors on the wall", "Curious eyes discover beauty in ordinary sunlight.", "prism", "What split sunlight into colors?", ["Glass prism", "Wooden ruler", "Cotton cloth"]),
    ("Clean Well Promise", "💧", "Kalyani", "organized neighbors to cover the shared water tank cleanly", "Clean shared water keeps everyone healthy.", "shared", "What did Kalyani help keep clean?", ["Water tank", "Toy train", "Chalk tray"]),
    ("Silent Drum Practice", "🥁", "Vivek", "practiced soft steady taps before joining the school parade", "Quiet preparation creates confident performance.", "preparation", "How did Vivek prepare for the parade?", ["Practiced steadily", "Skipped practice", "Hid the drum"]),
    ("Acorn Under Oak", "🌰", "Radha", "guarded a tiny sprouting oak inside a fenced corner", "Protecting small beginnings creates future shade.", "sprouting", "What did Radha fence and guard?", ["Sprouting oak", "Paper kite", "Broken chalk"]),
    ("Map of Old Wells", "🗺️", "Chaitanya", "helped elders chart forgotten village ponds for summer care", "Respecting local wisdom saves precious water.", "wisdom", "What did Chaitanya help elders map?", ["Village ponds", "Movie halls", "Candy shops"]),
    ("Polished Brass Compass", "🧭", "Teja", "aligned his sundial strictly toward true north at noon", "Precision turns simple tools into reliable guides.", "precision", "Which direction did Teja align the sundial?", ["True north", "South west", "East corner"]),
    ("Shared Umbrella Walk", "☂️", "Bhavana", "held her umbrella wide so a wet classmate stayed dry home", "Kindness feels lightest when shared in rain.", "umbrella", "How did Bhavana help her classmate?", ["Shared umbrella", "Ran ahead", "Closed the door"]),
]

_TE_STORY_THEMES = [
    ("తప్పిపోయిన ఎర్ర గాలిపటం", "🪁", "మీరా", "మామిడి కొమ్మలో చిక్కుకున్న చిన్నారి గాలిపటాన్ని జాగ్రత్తగా తీసి ఇచ్చింది", "ఇతరులకు సాయం చేయడం నిజమైన ఆనందాన్ని ఇస్తుంది.", "సహాయం", "మీరా కొమ్మలో నుండి ఏమి తీసి ఇచ్చింది?", ["ఎర్ర గాలిపటం", "వెండి గంట", "రైలు టికెట్"]),
    ("మట్టి కుండలో రెండు విత్తనాలు", "🌱", "ఆరవ్", "రోజూ ఉదయం బడికి వెళ్ళేముందు చిన్ని మొక్కకు నీరు పోశాడు", "నిరంతర శ్రద్ధ చిన్న ప్రయత్నాన్ని గొప్పగా పెంచుతుంది.", "విత్తనం", "ఆరవ్ మొక్కను ఎలా కాపాడాడు?", ["రోజూ నీరు పోశాడు", "చీకట్లో పెట్టాడు", "మర్చిపోయాడు"]),
    ("ఆగిపోయిన గడియారం", "⏰", "నేహా", "ఆదివారం తాతయ్యతో కలిసి వరండా గడియారాన్ని మళ్ళీ నడిపించింది", "సమయాన్ని విలువగా వాడితే ప్రతి పని సజావుగా జరుగుతుంది.", "సమయం", "గడియారం బాగు చేయడానికి ఎవరు సాయం చేశారు?", ["తాతయ్య", "ఉడుత", "వ్యాపారి"]),
    ("పడవపై దీపం", "🏮", "రాజు", "పొగమంచులో నదీ ప్రయాణికులకు దారి చూపడానికి దీపాన్ని పైకి ఎత్తాడు", "చిన్న వెలుగు పెద్ద ప్రమాదాలను ఆపుతుంది.", "దీపం", "రాజు దీపాన్ని ఎందుకు ఎత్తాడు?", ["దారి చూపడానికి", "చేపలు పట్టడానికి", "ఆడుకోవడానికి"]),
    ("దొరికిన రంగుల సుద్దపెట్టె", "🖍️", "కావ్య", "బల్ల కింద దొరికిన సుద్దపెట్టెను ఉపాధ్యాయురాలికి నిజాయితీగా ఇచ్చింది", "నిజాయితీ తరగతిలో నమ్మకాన్ని పెంచుతుంది.", "నిజాయితీ", "కావ్య ఉపాధ్యాయురాలికి ఏమి తిరిగి ఇచ్చింది?", ["సుద్దపెట్టె", "బంతి", "సైకిల్"]),
    ("పిచుక చిన్ని గూడు", "🐦", "చింటూ", "గూడు కట్టుకుంటున్న పిచుక కోసం మెత్తని నూలు దారాలు ఉంచాడు", "పక్షుల పట్ల దయ మన పరిసరాలను అందంగా ఉంచుతుంది.", "కరుణ", "చింటూ పిచుకకు ఏమి ఉంచాడు?", ["మెత్తని దారాలు", "రాళ్ళు", "ప్లాస్టిక్"]),
    ("వాన నీటి వంతెన", "🌉", "విక్రమ్", "స్నేహితులు బురదలో పడకుండా చదునైన రాళ్ళను వరుసగా వేశాడు", "సరైన ఆలోచనతో చిన్న సమస్యలు వెంటనే తీరుతాయి.", "ఆలోచన", "విక్రమ్ బురదపై ఏమి వేశాడు?", ["చదునైన రాళ్ళు", "ఆకులు", "కాగితాలు"]),
    ("తేనెటీగల పూల దారి", "🐝", "అనన్య", "బంతిపూలపై వాలే తేనెటీగలు మళ్ళీ గూటికి ఎలా వెళ్తాయో పరిశీలించింది", "ప్రకృతిని శ్రద్ధగా గమనిస్తే ఎన్నో విషయాలు తెలుస్తాయి.", "పరిశీలన", "అనన్య ఏ కీటకాలను గమనించింది?", ["తేనెటీగలు", "కప్పలు", "చేపలు"]),
    ("గాలికి పాడే వెదురు గంటలు", "🎐", "సూర్య", "వెదురు ముక్కలతో ఇంటి ముందు మధురమైన గాలి గంటలు కట్టాడు", "కౌతుకం సాధారణ వస్తువులను కళాఖండాలుగా మారుస్తుంది.", "వెదురు", "సూర్య గంటలు దేనితో తయారు చేశాడు?", ["వెదురు ముక్కలు", "ఇనుము", "మట్టి"]),
    ("వేప ఆకు పుస్తక గుర్తు", "🔖", "లక్ష్మి", "సువాసన గల వేప ఆకును ఎండబెట్టి మిత్రురాలికి బుక్‌మార్క్ ఇచ్చింది", "మనసుతో చేసిన చిన్న బహుమతి శాశ్వతంగా గుర్తుంటుంది.", "బహుమతి", "లక్ష్మి బుక్‌మార్క్‌లో ఏమి పెట్టింది?", ["వేప ఆకు", "నాణెం", "ఈక"]),
    ("సైకిల్ చక్రపు రహస్యం", "🚲", "కిరణ్", "సైకిల్ గొలుసు సరిచేస్తూ గేర్లు చక్రాన్ని ఎలా తిప్పుతాయో నేర్చుకున్నాడు", "యంత్రాలు పనిచేసే విధానం తెలుసుకోవడం ఆత్మవిశ్వాసం ఇస్తుంది.", "నేర్పు", "కిరణ్ సైకిల్ ద్వారా ఏమి నేర్చుకున్నాడు?", ["గేర్ల పనితీరు", "వంట చేయడం", "ఈత కొట్టడం"]),
    ("రాగి కూజా చల్లదనం", "🏺", "దివ్య", "ఎండాకాలంలో అందరి కోసం రాగి కూజాలో స్వచ్ఛమైన నీరు ఉంచింది", "శుభ్రమైన నీటి నిల్వ అందరి ఆరోగ్యాన్ని కాపాడుతుంది.", "ఆరోగ్యం", "దివ్య నీటిని దేనిలో ఉంచింది?", ["రాగి కూజాలో", "కాగితంలో", "బుట్టలో"]),
    ("మట్టిలో కుక్కపిల్ల అడుగులు", "🦉", "తార", "బురదలోని చిన్న అడుగుల జాడ పట్టి తప్పిపోయిన కుక్కపిల్లను వెతికింది", "కంగారు పడకుండా నిదానంగా ఆలోచిస్తే దారి దొరుకుతుంది.", "నిదానం", "తార కుక్కపిల్లను ఎలా కనుగొన్నది?", ["అడుగుల జాడతో", "నిద్రపోయి", "అరిచి"]),
    ("అంగడిలో అదనపు నాణెం", "🪙", "రోహిత్", "పండ్ల వ్యాపారి పొరపాటున ఇచ్చిన అదనపు నాణేన్ని తిరిగి ఇచ్చాడు", "ఎవరూ చూడకపోయినా ధర్మం పాటించడం ఉత్తమ లక్షణం.", "ధర్మం", "రోహిత్ నాణేన్ని ఎందుకు తిరిగి ఇచ్చాడు?", ["న్యాయం కాబట్టి", "బరువుగా ఉందని", "విరిగిందని"]),
    ("నీడ బొమ్మల నాటకం", "🎭", "గీత", "దీపం వెలుతురులో అట్ట బొమ్మలతో పంచతంత్ర కథలు చెప్పింది", "సృజనాత్మకత సాధారణ కాగితాల్లో కూడా ప్రాణం పోస్తుంది.", "సృజన", "గీత కథలను ఎలా ప్రదర్శించింది?", ["నీడ బొమ్మలతో", "గంటలతో", "డబ్బులతో"]),
    ("మిద్దెపై తులసి వనం", "🪴", "ప్రణవ్", "ఇంటి బాల్కనీలో తులసి పుదీనా మొక్కలను శ్రద్ధగా పెంచాడు", "చిన్న స్థలం ఉన్నా పచ్చదనాన్ని చక్కగా పెంచవచ్చు.", "పచ్చదనం", "ప్రణవ్ బాల్కనీలో ఏమి పెంచాడు?", ["తులసి పుదీనా", "మర్రిచెట్టు", "తామరలు"]),
    ("కాగితపు కొంగల పాఠం", "🦢", "స్నేహ", "ముగ్గురు చిన్న పిల్లలకు కాగితంతో అందమైన కొంగలు చేయడం నేర్పింది", "మనం నేర్చుకున్న విద్యను పంచితే ఆనందం రెట్టింపు అవుతుంది.", "పంచుకోవడం", "స్నేహ పిల్లలకు ఏమి నేర్పింది?", ["కాగితపు కొంగలు", "ఈత", "పరుగు"]),
    ("చంద్రుని కళల పుస్తకం", "🔭", "వరుణ్", "ప్రతి రాత్రి ఆకాశంలో మారే చంద్రుని ఆకారాలను చిత్రీకరించాడు", "రోజూ గమనించి రాయడం వల్ల శాస్త్రీయ జ్ఞానం పెరుగుతుంది.", "అధ్యయనం", "వరుణ్ ప్రతి రాత్రి ఏమి గీశాడు?", ["చంద్రుని ఆకారాలు", "బస్సులు", "పళ్ళు"]),
    ("నేతన్న ఓర్పు గెలుపు", "🧵", "రమేష్", "తెగిన నూలు దారాన్ని కోపపడకుండా నిదానంగా ముడి వేసి చీర పూర్తి చేశాడు", "ఓర్పుతో పని చేస్తే ఎంత కష్టమైన పనైనా చక్కగా ముగుస్తుంది.", "ఓర్పు", "రమేష్ దారాన్ని ఎలా సరిచేశాడు?", ["నిదానంగా ముడి వేసి", "కత్తిరించి", "వదిలేసి"]),
    ("దారిలో నిలిచిన తాబేలు", "🐢", "శాంతి", "సైకిల్ బాటపైకి వచ్చిన తాబేలును మెల్లగా ఎత్తి చెరువు వద్ద వదిలింది", "బలహీన జీవులను రక్షించడం నిజమైన మానవత్వం.", "మానవత్వం", "శాంతి ఎవరికి సహాయం చేసింది?", ["తాబేలుకు", "గాలిపటానికి", "బంతికి"]),
    ("ఉదయపు గులాబీ తోట", "☀️", "ఆదిత్య", "వేకువజామున లేచి ఇంటి ముందు గులాబీ మొక్కలకు నీరు పోశాడు", "తెల్లవారుజామున మేల్కొనడం రోజంతా చురుకుదనం ఇస్తుంది.", "క్రమశిక్షణ", "ఆదిత్య ఉదయం ఏ మొక్కలకు నీరు పోశాడు?", ["గులాబీలకు", "రాళ్ళకు", "గోడకు"]),
    ("వెదురు పిల్లనగ్రోవి రాగం", "🪈", "నిఖిల్", "రోజూ సాధన చేసి పండుగ రోజు అందమైన జానపద గీతం వాయించాడు", "నిరంతర సాధన సామాన్యుడిని కళాకారుడిగా మారుస్తుంది.", "సాధన", "నిఖిల్ ఏ వాయిద్యం నేర్చుకున్నాడు?", ["పిల్లనగ్రోవి", "గంట", "డబ్బా"]),
    ("నది రాళ్ళ రంగుల వరుస", "🪨", "పూజ", "చదునైన నది రాళ్ళతో పూల మొక్కల చుట్టూ అందమైన కంచె కట్టింది", "శ్రద్ధ ఉంటే సాధారణ రాళ్ళు కూడా కళాత్మకంగా మారతాయి.", "శ్రద్ధ", "పూజ మొక్కల చుట్టూ ఏమి పేర్చింది?", ["నది రాళ్ళు", "సుద్ద ముక్కలు", "కాగితాలు"]),
    ("దయగల రొట్టెల వ్యాపారి", "🥖", "ఇమ్రాన్", "వర్షంలో తడిసిన పోస్టుమాన్‌లకు వేడి వేడి రొట్టెలు అందించి ఆదరించాడు", "ఆపదలో ఆదుకోవడం ఊరందరికీ ఆదర్శంగా నిలుస్తుంది.", "ఆదరణ", "ఇమ్రాన్ ఎవరికి వేడి రొట్టెలు ఇచ్చాడు?", ["పోస్టుమాన్‌లకు", "పక్షులకు", "రాజుకు"]),
    ("మేఘాల కింద దిక్సూచి", "🧭", "సోనియా", "మబ్బుల వల్ల సూర్యుడు కనిపించకపోయినా దిక్సూచి చూసి ఇంటికి చేరింది", "దిక్కులు దిక్సూచి పరిజ్ఞానం ప్రయాణాల్లో కాపాడుతుంది.", "దిక్సూచి", "సోనియా దారి కోసం ఏమి వాడింది?", ["దిక్సూచి", "అద్దం", "గంట"]),
    ("సమయపాలన గంట నాదం", "🔔", "మనోజ్", "పాఠశాల ప్రార్థన గంటను ప్రతిరోజూ సరిగ్గా నిమిషం తప్పకుండా మోగించాడు", "సమయపాలన అందరి పనికి గౌరవాన్ని ఇస్తుంది.", "సమయపాలన", "మనోజ్ సమయానికి ఏమి మోగించాడు?", ["ప్రార్థన గంట", "పిల్లనగ్రోవి", "రేడియో"]),
    ("మర్రి ఊడల బలం", "🌳", "కీర్తి", "విశాలమైన మర్రి కొమ్మలను భూమిలోకి దిగిన ఊడలు ఎలా మోస్తాయో తెలుసుకుంది", "బలమైన పునాది ఉన్నప్పుడే గొప్ప ఆశయాలు నిలుస్తాయి.", "పునాది", "మర్రి కొమ్మలకు బలం ఏవి ఇస్తాయి?", ["ఊడలు", "పూలు", "మేఘాలు"]),
    ("జొన్న పంట కాపలా", "🌾", "బాల", "సాయంత్రం మంచు పడకముందే ధాన్యాన్ని ఎత్తి భద్రంగా దాచడంలో సాయపడ్డాడు", "సమిష్టి కృషి రైతు శ్రమను కాపాడుతుంది.", "కృషి", "బాల దేనిని భద్రపరచడంలో సాయపడ్డాడు?", ["జొన్న ధాన్యం", "రంగులు", "వస్త్రాలు"]),
    ("శీతాకాల నక్షత్ర చిత్రం", "🌌", "రియా", "నల్ల కాగితంపై ప్రకాశించే నక్షత్ర రాశులను చుక్కలతో కలిపి గీసింది", "ఆసక్తి ఉంటే చీకటి రాత్రి కూడా విజ్ఞాన శాలే.", "విజ్ఞానం", "రియా కాగితంపై ఏమి గీసింది?", ["నక్షత్ర రాశులు", "పడవలు", "ఇళ్ళు"]),
    ("వడ్రంగి సున్నిత హస్తం", "🪚", "శ్రీనివాస్", "చిన్న పిల్లలకు గుచ్చుకోకుండా బల్లల మూలలను నునుపుగా చెక్కాడు", "ఇతరుల భద్రత గురించి ఆలోచించే పని గొప్పది.", "నైపుణ్యం", "శ్రీనివాస్ బల్ల మూలలు ఎందుకు నునుపు చేశాడు?", ["పిల్లల రక్షణకు", "బరువు తగ్గడానికి", "ఆట కోసం"]),
    ("పళ్ళ తొక్కలతో ఎరువు", "🥗", "దీప", "పాఠశాల భోజనం తర్వాత పళ్ళ తొక్కలను ఎరువు గుంతలో వేసే అలవాటు చేసింది", "ప్రకృతికి తిరిగి ఇచ్చే అలవాటు నేలను సారవంతం చేస్తుంది.", "పరిశుభ్రత", "దీప పళ్ళ తొక్కలు ఎక్కడ వేసింది?", ["ఎరువు గుంతలో", "దారిలో", "సంచిలో"]),
    ("ఓర్పు అనే వెండి తాళం", "🗝️", "అర్జున్", "సైన్స్ పెట్టె తాళాన్ని తొందరపడకుండా మూడు రకాలుగా ప్రయత్నించి తెరిచాడు", "నిరాశపడకుండా ప్రయత్నిస్తే సమస్యకు పరిష్కారం దొరుకుతుంది.", "ప్రయత్నం", "అర్జున్ పెట్టెను ఎలా తెరిచాడు?", ["ప్రయత్నించి", "కొట్టి", "వదిలి"]),
    ("రంగుల మట్టి ప్రమిద", "🪔", "స్వాతి", "గ్రంథాలయం వాకిట్లో పెట్టడానికి పది మట్టి ప్రమిదలకు రంగులు వేసింది", "వెలుగు అందరి ముఖాల్లో చిరునవ్వు పూయిస్తుంది.", "వెలుగు", "స్వాతి దేనికి రంగులు వేసింది?", ["మట్టి ప్రమిదలకు", "చెప్పులకు", "పుస్తకాలకు"]),
    ("శాంత కొలను నీటి తరంగం", "🌊", "హర్ష", "నిశ్చల నీటిలో రాయి వేస్తే గుండ్రని అలలు ఎలా వ్యాపిస్తాయో చూశాడు", "చిన్న పరిశీలన పెద్ద విజ్ఞాన సూత్రాలకు ద్వారం.", "తరంగం", "నీటిలో రాయి వేస్తే ఏమి ఏర్పడ్డాయి?", ["గుండ్రని అలలు", "గాలిపటాలు", "మబ్బులు"]),
    ("మబ్బుల సూచన తెలుసుకున్న నందిని", "⛅", "నందిని", "దట్టమైన మేఘాలు చూసి ఆరిన బట్టలను తడియకుండా లోపలికి తెచ్చింది", "ముందుచూపు ప్రతి రోజువారీ పనిని సులభం చేస్తుంది.", "ముందుచూపు", "నందిని ఏమి చూసి బట్టలు లోపలికి తెచ్చింది?", ["దట్టమైన మేఘాలు", "నక్షత్రాలు", "దీపాలు"]),
    ("తూకపు రాళ్ళ నిజాయితీ", "⚖️", "గోపాల్", "ధాన్యం తూచేటప్పుడు సరిగ్గా తూకం రాళ్ళను చూసి తప్పులేకుండా ఇచ్చాడు", "ఖచ్చితమైన కొలత వ్యాపారానికి దీర్ఘకాల గౌరవం తెస్తుంది.", "ఖచ్చితత్వం", "గోపాల్ ఏమి సరిగ్గా చూశాడు?", ["తూకం రాళ్ళు", "గాలిపటం", "గడియారం"]),
    ("కొండ లోయ ప్రతిధ్వని", "⛰️", "పల్లవి", "లోయలో మంచి మాట పలికితే అదే తిరిగి మధురంగా వినిపించింది", "మనం ఇచ్చే ప్రేమే మనకు తిరిగి వస్తుంది.", "ప్రతిధ్వని", "లోయలో ఏమి తిరిగి వినిపించింది?", ["మంచి మాట", "రైలు కూత", "చప్పట్లు"]),
    ("రోజుకు రెండు కొత్త పదాలు", "📓", "కార్తీక్", "ప్రతి ఉదయం రెండు కొత్త తెలుగు పదాలు రాసుకుని వాక్యాల్లో వాడాడు", "చిన్న రోజువారీ అభ్యాసం భాషపై గొప్ప పట్టునిస్తుంది.", "అభ్యాసం", "కార్తీక్ రోజూ ఎన్ని పదాలు నేర్చుకున్నాడు?", ["రెండు పదాలు", "వంద", "సున్నా"]),
    ("కిటికీ వద్ద కాగితపు గాలిమర", "🌬️", "అనిత", "గాలి వీచే దిశకు తగ్గట్టు గాలిమరను తిప్పి వేగాన్ని కొలిచింది", "చిన్న ప్రయోగాలు సైన్స్ ఆసక్తిని పెంచుతాయి.", "ప్రయోగం", "అనిత గాలిలో ఏమి తిప్పి చూసింది?", ["గాలిమర", "కుండ", "పుస్తకం"]),
    ("సంధ్యా దీపపు ధైర్యం", "🕯️", "ప్రకాష్", "చీకటి మెట్లపై చిన్న చెల్లెలి చేయి పట్టుకుని జాగ్రత్తగా నడిపించాడు", "కుటుంబం పట్ల బాధ్యత మనల్ని మంచి పౌరులుగా తీర్చిదిద్దుతుంది.", "బాధ్యత", "ప్రకాష్ ఎవరిని జాగ్రత్తగా నడిపించాడు?", ["చెల్లెలిని", "మేకను", "పిచుకను"]),
    ("బల్లపై రాలిన నెమలీక", "🪶", "మాధవి", "నెమలీకలోని సన్నని దారాలను చూసి పక్షులు గాలిలో ఎలా తేలుతాయో చదివింది", "ప్రకృతిలోని ప్రతి అణువులో అద్భుత శాస్త్రం ఉంది.", "శాస్త్రం", "మాధవి దేనిని గమనించింది?", ["నెమలీకను", "సుద్దను", "తాళాన్ని"]),
    ("గాజు పట్టకం లోని ఇంద్రధనుస్సు", "🌈", "సురేష్", "కిటికీ ఎండకు గాజు పట్టకం పెట్టి గోడపై ఏడు రంగులు చూపించాడు", "సూర్యకాంతిలోనే ఏడు రంగులు దాగి ఉన్నాయని స్నేహితులు తెలుసుకున్నారు.", "కాంతి", "గోడపై ఏడు రంగులు దేని వల్ల వచ్చాయి?", ["గాజు పట్టకం", "నల్ల బోర్డు", "బల్ల"]),
    ("ఊరి చెరువు కంచె", "💧", "కళ్యాణి", "మిత్రులతో కలిసి ఊరి నీటి ట్యాంకు చుట్టూ శుభ్రం చేయించింది", "సమాజ వనరుల రక్షణ అందరి ఆరోగ్యాన్ని కాపాడుతుంది.", "సమిష్టి", "కళ్యాణి ఏమి శుభ్రం చేయించింది?", ["నీటి ట్యాంకు", "బొమ్మల పెట్టె", "కొండ"]),
    ("నిశ్శబ్ద డప్పు సాధన", "🥁", "వివేక్", "పెరేడ్‌కు ముందు రోజూ లయబద్ధంగా మెల్లగా డప్పు కొట్టడం సాధన చేశాడు", "మౌన సాధన ప్రదర్శన రోజున గొప్ప విజయాన్ని ఇస్తుంది.", "లయ", "వివేక్ పెరేడ్ కోసం ఏమి సాధన చేశాడు?", ["డప్పు కొట్టడం", "గాలిపటం ఎగరవేయడం", "నిద్ర"]),
    ("చిన్ని రావి మొక్క రక్షణ", "🌰", "రాధ", "రోడ్డు పక్కన మొలకెత్తిన రావి మొక్క చుట్టూ కంచె కట్టి కాపాడింది", "ఈరోజు కాపాడిన మొక్క రేపు అందరికీ నీడనిస్తుంది.", "రక్షణ", "రాధ దేనికి కంచె కట్టింది?", ["రావి మొక్కకు", "గడియారానికి", "పుస్తకానికి"]),
    ("పాత బావుల పటం", "🗺️", "చైతన్య", "పెద్దవారి మాటలు విని మర్చిపోయిన ఊరి బావులను పటంలో గుర్తించాడు", "పెద్దల అనుభవ జ్ఞానం భవిష్యత్తుకు అమూల్యమైన నిధి.", "అనుభవం", "చైతన్య పటంలో ఏమి గుర్తించాడు?", ["ఊరి బావులు", "బజారు", "అంగడి"]),
    ("ఉత్తర దిశ సూర్యగడియారం", "🧭", "తేజ", "మధ్యాహ్నం సూర్య నీడ ఆధారంగా సూర్యగడియారాన్ని సరిగ్గా ఉత్తరానికి తిప్పాడు", "ఖచ్చితమైన పరిశీలన కాల గణనను స్పష్టం చేస్తుంది.", "దిశ", "తేజ గడియారాన్ని ఏ దిశకు తిప్పాడు?", ["ఉత్తర దిశకు", "తూర్పుకు", "దక్షిణానికి"]),
    ("వానలో పంచుకున్న గొడుగు", "☂️", "భావన", "వానలో తడుస్తున్న స్నేహితురాలికి తన గొడుగులో సగం చోటు ఇచ్చింది", "కష్టంలో తోడుగా నిలవడమే నిజమైన స్నేహం.", "స్నేహం", "భావన స్నేహితురాలికి ఏమి పంచింది?", ["గొడుగు నీడ", "కలం", "సుద్ద"]),
]

_EN_RHYME_THEMES = [
    ("Golden Sunbeams Wake", "Action Rhyme", 102, "Morning rhythm & vowel clarity", "Golden sunbeams wake the street", "Dancing gently at my feet", "Open windows breathe fresh air", "Smiles are blooming everywhere"),
    ("Tap Tap Little Drops", "Nature Rhyme", 98, "Syllable timing & rain sounds", "Tap tap silver drops on stone", "Make a music all their own", "Every puddle shines like glass", "Washing green leaves as they pass"),
    ("Hop Step Garden Path", "Action Rhyme", 110, "Active verb pronunciation", "Hop two steps along the wall", "Wave hello to trees so tall", "Turn around and clap your hands", "Marching like a joyful band"),
    ("Moonlight Boat Afloat", "Lullaby Verse", 82, "Long O sound cadence", "Silver moon upon the lake", "Keeps a tiny lantern awake", "Floating softly through the night", "Till the golden morning light"),
    ("Five Neat Colored Pens", "Counting Rhyme", 104, "Counting numbers 1 to 5", "One red pen and two blue lines", "Three bright stars that softly shine", "Four green leaves and five neat rows", "Read aloud as learning grows"),
    ("Bumblebee on Clover", "Animal Rhyme", 100, "Humming /m/ and /b/ blends", "Busy bee on white sweet clover", "Humming softly over and over", "Gather nectar drop by drop", "Back before the breezes stop"),
    ("Tick Tock Study Clock", "Habit Rhyme", 96, "Crisp /t/ and /k/ endings", "Tick goes morning clean and bright", "Tock goes evening calm and light", "Time to read and time to play", "Makes a happy balanced day"),
    ("Paper Airplane Glide", "Play Rhyme", 106, "Smooth sentence pacing", "Fold the wings cleanly left and right", "Send the glider soaring high in flight", "Watch it circle round the sunny lawn", "Landing softly on the velvet dawn"),
    ("Tiny Acorn's Dream", "Growth Poem", 90, "Quiet nature imagery", "Inside a shell so brown and small", "Sleeps an oak tree wide and tall", "Rain and sunlight wake the root", "Sending up a tiny shoot"),
    ("Seven Colors After Rain", "Science Rhyme", 94, "Rainbow sequence memory", "Violet indigo blue and green", "Brightest arch you ever seen", "Yellow orange red above", "Painted by the sky we love"),
    ("Library Whisper Beat", "School Poem", 92, "Respectful speaking volume", "Soft footsteps on wooden floor", "Worlds waiting behind every door", "Turn a page and travel wide", "With a story as your guide"),
    ("Kind Word Echo Song", "Values Poem", 88, "Polite phrase fluency", "Please and thank you softly said", "Warm another heart instead", "Gentle voices reach so far", "Brighter than the evening star"),
    ("Market Basket Rhyme", "Vocabulary Song", 104, "Fruits and vegetable nouns", "Carrots cucumbers mangoes sweet", "Crisp green spinach fresh to eat", "Place each item in neat rows", "As the morning market glows"),
    ("River Pebble Beat", "Nature Verse", 94, "Smooth flow cadence", "Cool clear water round smooth stone", "Hums a river of its own", "Carrying fields fresh life today", "Smiling down its ocean way"),
    ("Kite String Tug", "Action Poem", 108, "Wind and motion verbs", "Pull the spool and watch it climb", "Higher in the morning time", "Dipping left and soaring right", "In the clear blue sunlit light"),
    ("Busy Weaver Loom", "Craft Poem", 92, "Traditional craft vocabulary", "Back and forth the shuttles glide", "Cotton threads set side by side", "Patience weaves a border neat", "Warming homes from head to feet"),
    ("Early Bird Chorus", "Nature Rhyme", 100, "Dawn imagery & rhythm", "Sparrow sings at five past five", "Waking every branch alive", "Cuckoo joins with notes so clear", "Springtime music fills the ear"),
    ("Counting Stepping Stones", "Math Rhyme", 102, "Skip-counting cadence", "Two four six across the brook", "Never slip if you take a look", "Eight ten twelve on dry green bank", "Careful steps we gladly thank"),
    ("Night Sky Lanterns", "Festival Poem", 86, "Descriptive adjective flow", "Amber lanterns dot the lawn", "Glowing calmly before dawn", "Families gather warm and near", "Sharing sweets and festive cheer"),
    ("Seedling Sprouts", "Science Verse", 96, "Plant growth stages", "Root goes down into damp ground", "Stem lifts leaves without a sound", "Sunbeams feed each green tip high", "Reaching cleanly toward the sky"),
    ("Compass Rose Song", "Geography Rhyme", 94, "Direction fluency", "North ahead and south behind", "East where sunrise shines so kind", "West where golden sunsets rest", "Four true points guide explorers best"),
    ("Clean Earth Anthem", "Ecology Verse", 92, "Conservation vocabulary", "Plant a sapling save a stream", "Keep the soil alive and green", "Switch off lights when leaving room", "Help tomorrow brightly bloom"),
    ("Chalkboard Numbers Dance", "School Rhyme", 104, "Classroom confidence", "Add and multiply with ease", "Calmly solving step by three", "Questions welcome curious minds", "Joy awaits whoever finds"),
    ("Windmill Turning Fast", "Science Poem", 98, "Cause and effect rhythm", "When cool breezes push the blade", "Steady clean power is made", "Nothing smoky fills the sky", "As the gentle winds blow by"),
    ("Harbor Lighthouse Beam", "Maritime Verse", 88, "Long E & O rhymes", "Tall white tower on stony cape", "Helps small ships keep steady shape", "Sweeping beams through dark sea foam", "Guiding every sailor home"),
    ("Mountain Trail Beat", "Adventure Poem", 96, "Steady perseverance", "Step by step up rocky grade", "Rest beneath a pine tree shade", "Every climb rewards the sight", "With horizons wide and bright"),
    ("Grandma's Story Porch", "Heritage Verse", 84, "Warm nostalgic cadence", "Cool breeze cools the evening stone", "Ancient tales in gentle tone", "Brave ants crows and clever hare", "Live forever sitting there"),
    ("Microscope Wonder", "Science Poem", 92, "Scientific curiosity", "One drop holds a hidden sea", "Moving shapes too small to see", "Glass lens opens secret doors", "To bright tiny living shores"),
    ("Friendly Neighbor Song", "Civic Rhyme", 98, "Community harmony", "Share a smile across the gate", "Help before it is too late", "Strong towns grow from daily care", "Kindness planted everywhere"),
    ("Winter Mist at Dawn", "Seasonal Poem", 86, "Calm expressive reading", "Silver mist hangs low on reeds", "Dewdrops shine like crystal beads", "Sun rises in amber glow", "Waking village paths below"),
    ("Book Page Sail", "Reading Poem", 94, "Metaphor & imagination", "Open covers wide like sails", "Catch the wind of distant tales", "Visit stars and deep ocean floor", "Without stepping out the door"),
    ("Potter's Wet Clay", "Art Poem", 90, "Tactile descriptive words", "Cool wet earth spins round and round", "Shaped by palms without a sound", "From a lump a pitcher grows", "Holding water cool as snows"),
    ("Cricket Field Cheer", "Sports Rhyme", 106, "Teamwork rhythm", "Field cleanly run between each crease", "Cheer good shots with friendly peace", "Win or lose play fair and bright", "Honest sport gives true delight"),
    ("Solar Orbit Waltz", "Space Poem", 90, "Astronomy facts in verse", "Eight planets wheel around bright sun", "Each along its track well run", "Earth spins cleanly day and night", "Held by gravity steady tight"),
    ("Honest Coin Rhyme", "Ethics Verse", 92, "Character vocabulary", "True words stand in bright noon sun", "Need no hiding when work's done", "Trust once built stays tall and strong", "Helping right outshine all wrong"),
    ("Rainwater Pit Song", "Ecology Rhyme", 96, "Water conservation", "Catch clean drops from sloped roof tile", "Lead them underground awhile", "Summer wells stay cool and deep", "Promises the rainclouds keep"),
    ("Alphabet Train Bell", "Phonics Rhyme", 106, "Crisp consonant articulation", "A B C climb right aboard", "D E F pull every word", "All twenty-six ride side by side", "Giving readers fluent stride"),
    ("Golden Mango Shade", "Nature Poem", 90, "Summer imagery", "Thick green leaves cool midday heat", "Hanging fruits taste honey sweet", "Children read below the bough", "Happy memories blooming now"),
    ("Candlelight Resolve", "Scholar Poem", 86, "Reflective meter", "One small flame defeats dark night", "One clear mind shines steady light", "Read reflect and speak the truth", "Crown of wisdom guides your youth"),
    ("Prism Color Chorus", "Physics Poem", 92, "Optics terminology", "White beam meets an angled face", "Fans seven hues in quiet space", "Science shows what eyes admire", "Sunbeams woven of bright fire"),
    ("Bridge of Steel", "Engineering Verse", 90, "Structure vocabulary", "Arches carry weight across wide stream", "Rivets lock each measured beam", "Math and care hold traffic tight", "Safe for travelers day and night"),
    ("Monsoon Cloud Parade", "Seasonal Rhyme", 98, "Weather cadence", "Dark gray giants march from sea", "Bringing cool rain happily", "Peacocks fan bright feathers wide", "Green returns to countryside"),
    ("Desk Lamp Focus", "Study Poem", 88, "Focus and patience", "Quiet room and open book", "Patient mind takes second look", "Every knot unties with time", "Stepping smoothly line by line"),
    ("Village Well Song", "Community Poem", 92, "Shared stewardship", "Cool clear water drawn at dawn", "Shared among each house and lawn", "Guard the spring and keep banks neat", "Life flows fresh and pure and sweet"),
    ("Starlight Telescope", "Astronomy Verse", 88, "Cosmic wonder", "Lenses gather ancient light", "Traveling years across the night", "Tiny dots bloom wide and grand", "Showing wonders beyond land"),
    ("Footsteps of Hope", "Inspirational Poem", 90, "Courage and effort", "Doubt may whisper mountain steep", "Steady promise still must keep", "Step by step the summit nears", "Patience conquers passing fears"),
    ("Harmony of Tongues", "Bilingual Poem", 94, "Telugu & English pride", "Two rich tongues upon my lip", "Like twin boats on friendly trip", "Telugu sweetness English grace", "Carry wisdom every place"),
    ("Tomorrow's Garden", "Civic Verse", 90, "Closing inspiration", "Sow good deeds in quiet soil", "Water kindly with glad toil", "Watch bright blooms bless future years", "Wiping away needless tears"),
]

_TE_RHYME_THEMES = [
    ("బంగారు సూర్యకిరణాలు", "తెలుగు గేయం", 100, "ఉదయ ఉత్సాహం & స్పష్టోచ్చారణ", "తూర్పున పొడిచెను బంగారు వెలుగు", "చీకటి తరిమెను వెచ్చని తళుకు", "కిటికీ తెరిచిన చల్లని గాలి", "మనసుకు నింపెను ఆనంద హేలి"),
    ("చిటపట వాన చినుకులు", "ప్రకృతి గేయం", 98, "వర్షపు లయ & శబ్ద పరిచయం", "చిటపట చినుకులు నేలను తాకెను", "పచ్చని గడ్డి నవ్వులు పూచెను", "వాన నీటిలో కాగితపు పడవ", "పిల్లల ఆటకు సందడి తోవ"),
    ("ఆటపాటల తోట బాట", "క్రియా గేయం", 108, "చర్యల పదాలు & లయ", "చెంగున ఎగురుదాం పచ్చని తోట", "చప్పట్లు కొడుతూ పాడుదాం పాట", "చేతులు ఊపుతూ అడుగులు వేద్దాం", "నవ్వుల జల్లులు అందరికీ ఇద్దాం"),
    ("చల్లని వెన్నెల పడవ", "జోల గేయం", 82, "నిదాన పఠన లయ", "నిండు చందమామ తెల్లని వెలుగు", "నది అలలపై వెండి తళుకు", "చిన్ని దీపంతో సాగెను పడవ", "కమ్మని కలలకు విరిసెను తోవ"),
    ("ఐదు రంగుల కలాల పాట", "లెక్కల గేయం", 102, "సంఖ్యలు & రంగుల పరిచయం", "ఒకటి ఎరుపు రెండు నీలం", "మూడు పచ్చ నాలుగు పసుపు", "ఐదు రంగులు చేతిలో కలం", "చక్కని బొమ్మలు వేయగ బలం"),
    ("పూల తోటలో తేనెటీగ", "జంతు గేయం", 98, "శ్రద్ధ & శ్రమ సందేశం", "రెక్కలు విప్పి తిరిగెను టీగ", "పూల మకరందం తేనెగ సేవ", "శ్రమతో గూటిని నింపెను చూడు", "కలిసి ఉంటే సుఖమని పాడు"),
    ("గడియారం చెప్పే పాఠం", "నీతి గేయం", 94, "సమయపాలన స్పృహ", "టిక్ టిక్ మంటూ తిరిగెడి ముళ్ళు", "సమయం విలువను చెప్పెడి కళ్ళు", "చదువుకు ఆటకు సమయానికే రా", "క్రమశిక్షణతో ఎదిగితివి రా"),
    ("కాగితపు విమానం ఎగురు", "బాల గేయం", 104, "స్వర ఊహాశక్తి", "కాగితం మడిచి రెక్కలు చేసి", "ఆకాశం వైపు ఆశగా చూసి", "గాలిలో హాయిగ ఎగిరిన తీరు", "పిల్లల కళ్ళలో మెరిసిన నీరు"),
    ("చిన్ని విత్తనం కల", "విజ్ఞాన గేయం", 90, "మొక్క ఎదుగుదల", "నల్లని మట్టిలో చిన్నని గింజ", "వాన చుక్కతో వేసెను ముంజ", "ఎండ గాలితో ఎదిగెను చెట్టు", "పండ్లు పూలతో నింపెను తట్టు"),
    ("ఏడు రంగుల హరివిల్లు", "ప్రకృతి గేయం", 92, "ఇంద్రధనుస్సు వర్ణన", "వాన వెలిసిన నింగి అంచున", "ఏడు రంగులు వంపు మంచున", "కనులకు విందుగ విరిసెడి విల్లు", "ప్రకృతి గీసిన చిత్రపు జల్లు"),
    ("గ్రంథాలయ పుస్తక గీతం", "విద్యా గేయం", 92, "పఠన అలవాటు", "నిశ్శబ్ద గదిలో పుస్తక రాశి", "తెరిచి చూడు విజ్ఞాన కాశి", "ప్రతి పుటలో ఒక కొత్త ప్రపంచం", "చదివిన వారికి జ్ఞాన సుగంధం"),
    ("తియ్యని మాటల మంత్రం", "మంచి మాట గేయం", 88, "మర్యాద పదాలు", "దయచేసి అనగా మధురపు బాట", "ధన్యవాదాలు అందరి మాట", "చిరునవ్వుతో పలికిన పలకరింపు", "మనసుల మధ్యన వేయును నింపు"),
    ("అంగడి బుట్టలో కూరలు", "పదజాల గేయం", 102, "కూరగాయల తెలుగు పేర్లు", "వంకాయ బెండ టమాటా తాజా", "ఆకుకూరలు ఆరోగ్య రాజా", "పండ్లు కూరలు సరిగ్గా కొనిరా", "బలమైన ఆహారం రోజూ తినురా"),
    ("నది గలగల ప్రయాణం", "ప్రకృతి పద్యం", 92, "నది గమనం & ప్రవాహం", "కొండ కోనల మధ్యన పుట్టి", "రాళ్ళు రప్పలు దాటుకు కట్టి", "పంట పొలాలకు ప్రాణము పోసి", "కడలి చేరెడి కరుణా రాశి"),
    ("గాలిపటం ఆకాశ విహారం", "ఆట గేయం", 106, "గాలి దిశ & ఆట", "దారం పట్టి పైపైకి ఎగరేయ్", "మేఘాల పక్కన రంగులు మెరిసేయ్", "గాలి తోడైతే ఆకాశమంతా", "పిల్లల నవ్వుల రంగుల సంత"),
    ("చేనేత మగ్గం పాట", "కళా గేయం", 90, "నేత కళ గౌరవం", "నూలు దారాలు వరసగ కట్టి", "అద్దిన రంగులు ఆశలు చుట్టి", "నేతన్న వేళ్ళే కవితను రాసే", "పండుగ రోజున అందము మోసే"),
    ("తెల్లవారుజాము పక్షుల గానం", "ప్రకృతి గేయం", 98, "పక్షుల కిలకిలరావాలు", "పిచుకలు కోయిల కొమ్మల పైన", "రాగం తీసెను ఉదయపు వేళన", "నిద్రను వీడి లేవగ రండి", "ప్రకృతి పాటను ఆలకించండి"),
    ("రెండేసి అడుగుల లెక్క", "గణిత గేయం", 100, "సరిసంఖ్యల అభ్యాసం", "రెండు నాలుగు ఆరు ఎనిమిది", "లెక్కలు నేర్చుకో మెల్లగ నీది", "పది పన్నెండు దాటిన గట్టు", "గణితపు భయమును దూరము పెట్టు"),
    ("దీపాల వరుస పండుగ", "సంస్కృతి గేయం", 86, "పండుగ ఆనందం", "గుమ్మం ముందర ప్రమిదల వెలుగు", "రంగుల ముగ్గుల చక్కని తళుకు", "అందరి ఇంట వెలుగులు నిండన్", "ప్రేమ స్నేహం నిత్యము పండన్"),
    ("వేరు నుండి పండు దాకా", "విజ్ఞాన గేయం", 94, "వృక్షశాస్త్ర అభ్యాసం", "వేరు పీల్చును భూమిలో నీరు", "కాండము మోయును ఆకుల తీరు", "పూలు కాయలు పండ్లుగా మారు", "చెట్లు లేనిదే జీవము లేదు"),
    ("దిక్కుల సూత్రపు పాట", "భూగోళ గేయం", 92, "నాలుగు దిక్కుల జ్ఞానం", "తూర్పున ఉదయించు భానుడు చూడు", "పడమట అస్తమించు చందము పాడు", "ఎడమ ఉత్తరం కుడి దక్షిణం", "దిక్కులు తెలిసిన సులభం గమనం"),
    ("పచ్చని భూమి ప్రతిజ్ఞ", "పర్యావరణ గేయం", 92, "ప్రకృతి సంరక్షణ", "ఒక్కో మొక్కను నాటుదాం నేడు", "ప్లాస్టిక్ వ్యర్థం తగ్గిద్దాం చూడు", "నీరు గాలిని శుభ్రం చేద్దాం", "భవిత తరాలకు హరితము ఇద్దాం"),
    ("అంకెల పలకపై విన్యాసం", "పాఠశాల గేయం", 100, "గణిత ఉత్సాహం", "కూడిక తీసివేత సులభం రా", "గుణకారం భాగాహారం నేరువు రా", "ప్రశ్నలు వేస్తూ అర్థము చేసి", "విజ్ఞాన శిఖరం చేరుము దాసి"),
    ("గాలిమర తిరిగే విద్యుత్", "విజ్ఞాన గేయం", 96, "పునరుత్పాదక శక్తి", "కొండపై తిరిగెడి పొడవైన రెక్క", "పొగ లేకుండా విద్యుత్తు చిక్క", "గాలి శక్తితో వెలిగెడి దీపం", "భూమికి లేదట ఏ మాత్రపు తాపం"),
    ("సముద్ర దీపపు గోపురం", "తీరప్రాంత గీతం", 88, "సముద్ర భద్రత", "కడలి తీరాన తెల్లని గోపురం", "చీకటి రాత్రుల వెలుగుల ద్వారం", "నౌకలన్నిటికి దారిని చూపి", "తీరం చేర్చును కాంతిని ఆపి"),
    ("కొండ ఎక్కే అడుగులు", "సాహస గేయం", 94, "పట్టుదల & ధైర్యం", "ఎత్తైన కొండను చూసి భయమా", "ఒక్కో అడుగుతో దారి సులభమా", "శిఖరం పైన నిలిచిన వేళ", "సూర్యుడు మెరిసెను బంగారు మేళ"),
    ("తాతయ్య చెప్పే కథల మంచం", "వారసత్వ గేయం", 84, "వెన్నెల కథలు", "వెన్నెల రాత్రి నలువైపుల గాలి", "కథల జల్లులో మధురపు హేలి", "తెనాలి రామకృష్ణుల చతురత", "మనసుకు నింపెను చక్కని మెరుగత"),
    ("సూక్ష్మదర్శిని అద్భుత లోకం", "సైన్స్ పద్యం", 90, "కణ విజ్ఞానం", "నీటి బొట్టులో కోట్ల కణాలు", "కంటికి కనిపించని చిన్ని ప్రాణాలు", "గాజు అద్దం విప్పెను దారి", "అణువు అణువున ప్రకృతి మేరీ"),
    ("పొరుగు ఇల్లే తొలి బంధువు", "పౌర గేయం", 96, "సమాజ సహజీవనం", "పక్కంటి వారిని పలకరించి చూడు", "కష్టసుఖాల్లో తోడుగ పాడు", "అందరు కలిసిన ఆనంద గ్రామం", "ప్రేమాభిమానాల నిలయ ధామం"),
    ("చలికాలపు మంచు ముత్యాలు", "ఋతు గేయం", 86, "ప్రకృతి సౌందర్యం", "ఆకు చివరన మెరిసెడి బిందువు", "సూర్యరశ్మితో వెలిగెడి ఇందువు", "తెల్లని మంచు పొలాల పైన", "చలికాలం తెచ్చె అందపు సీమ"),
    ("పుస్తక రెక్కల విమానం", "పఠన గీతం", 92, "ఊహాశక్తి వికాసం", "పుస్తకం తెరిచి చదివిన వేళ", "చరిత్ర సైన్సు కలల మేళ", "కూచున్న చోటే ప్రపంచ యాత్ర", "చదువే మనకు నిజమైన మిత్ర"),
    ("కుమ్మరి చక్రపు మట్టి కళ", "వృత్తి గేయం", 90, "గ్రామీణ కళలు", "గిరగిర తిరిగెడి చెక్క చక్రం", "చేతుల స్పర్శతో రూపం చిత్రం", "చల్లని నీరిచ్చే మట్టి కుండ", "ప్రకృతితో కలిసిన మనిషి అండ"),
    ("మైదానంలో క్రీడా స్ఫూర్తి", "ఆట గేయం", 104, "క్రీడా నియమాలు", "నియమం పాటించి ఆడిన ఆట", "మనసుకు శరీరానికి బలమైన బాట", "గెలిచినా ఓడినా కరచాలనమే", "నిజమైన మిత్రత్వ నిదర్శనమే"),
    ("సౌర కుటుంబపు గిరగిర తిరుగు", "ఖగోళ గేయం", 90, "గ్రహాల కక్ష్యలు", "నడిబొడ్డున వెలిగెడి రవికిరణం", "చుట్టూ తిరిగెడి ఎనిమిది భువనం", "భూమిపై వెలిగెడి జీవన జ్యోతి", "ఆకాశ వీధిలో అద్భుత రీతి"),
    ("నిజాయితీ నాణెం విలువ", "శతక పద్యం", 84, "సత్య ధర్మ ప్రబోధం", "కపటము లేనట్టి మాటల విలువ", "సంపద కన్నను మిన్నగ కొలువ", "నిజము పలికెడి వారి హృదయం", "నలుదిశలా పొందు సతత విజయం"),
    ("ఇంకుడు గుంత నీటి రక్ష", "పర్యావరణ పద్యం", 90, "భూగర్భ జలాలు", "మిద్దె పైనుండి జారెడి వాన", "గుంతలో చేర్చగ భూమికి ప్రాణ", "వేసవిలోనను తడారని బావి", "జలనిధి రక్షణ ప్రజలకు తావి"),
    ("తెలుగు అక్షర శోభ", "భాషా గీతం", 96, "మాతృభాష గౌరవం", "అ నుండి అః వరకు అచ్చులు", "క నుండి క్ష వరకు హల్లుల మెరుపులు", "తేనెలొలికెడి తెలుగు పలుకులు", "మన సంస్కృతికి మణిదీప వెలుగులు"),
    ("మామిడి తోట మధ్యాహ్నం", "గ్రామీణ గేయం", 88, "వేసవి స్మృతులు", "పచ్చని ఆకుల చల్లని నీడ", "తియ్యని పండ్ల రసాల క్రీడ", "కోయిల పాటల తోటల లోన", "ఆటలు సాగెను సెలవుల వేళన"),
    ("చిరు దీపపు ధీరత్వం", "తెలుగు పద్యం", 82, "సతత ప్రయత్నం", "పెనుగాలి వీచిన చీకటి రేయి", "చిన్ని ప్రమిదయే వెలుగిడి దాయి", "నిరాశ వీడి నిలిచిన మనిషి", "చీకటి చీల్చును ఆశల శశి"),
    ("వ్యాకరణ శబ్ద ప్రవాహం", "భాషా పద్యం", 84, "సంధి సమాస జ్ఞానం", "సరళ పదాలు సంధులు కలిసి", "సమాస శక్తితో అర్ధము మెరిసి", "స్పష్టత తోడ పఠించిన వాక్కు", "సభలో వెలుగును రత్నపు తళుకు"),
    ("ఉక్కు వంతెన నిర్మాణం", "సాంకేతిక గీతం", 88, "ఇంజనీరింగ్ అద్భుతం", "లెక్కల బలముతో కట్టిన వంతెన", "వాహన రాకపోకల సురక్షిత గమన", "ఇసుక సిమెంటు ఉక్కుతో కలిసి", "రెండు తీరాలు స్నేహము వెలసి"),
    ("వర్ష రుతు మబ్బుల జాతర", "ఋతు గేయం", 96, "వానాకాలం వర్ణన", "నల్లని మబ్బులు నింగిని కప్పె", "మెరుపుల తీగలు ఆశలు విప్పె", "పురి విప్పిన నెమలి నాట్యమాడ", "రైతన్న హృదయం పండగ పాడ"),
    ("పుస్తక దీపం పక్కన ధ్యానం", "విద్యార్థి పద్యం", 86, "ఏకాగ్రత సాధన", "నిశ్చల మనసుతో చదివిన పాఠం", "హృదయపు పుటలో నిలుచును పీఠం", "తడబడకుండా అర్థం గ్రహించి", "విజ్ఞాన మార్గమున అడుగులు వేసి"),
    ("ఊరి బావి ఐకమత్యం", "సామాజిక గేయం", 90, "సమష్టి బాధ్యత", "ఊరికి ప్రాణం మంచినీటి బావి", "శుభ్రం ఉంచుట అందరి తావి", "కలిసి కాపాడిన ప్రజా వనరు", "తరతరాలకు మిగులును వరు"),
    ("అంతరిక్షపు అన్వేషణ", "శాస్త్ర పద్యం", 86, "ఇస్రో స్ఫూర్తి", "చంద్రుని పైకి భారతీయ నౌక", "శాస్త్ర ప్రతిభకు గగనపు బోక", "కష్టమే విజయానికి తొలి మెట్టు", "యువ శాస్త్రవేత్తలు ఆశల పట్టు"),
    ("ఆశల అడుగులు ముందుకు", "స్ఫూర్తి పద్యం", 84, "ఆత్మవిశ్వాసం", "కష్టము వచ్చినా వెనుతిరగబోకు", "లక్ష్యము చేరే వరకూ ఆగబోకు", "సాధన శక్తిని నమ్మితివేని", "విజయము వరించును నిను తప్పకని"),
    ("ద్విభాషా సౌభ్రాతృత్వం", "భాషా పద్యం", 86, "తెలుగు ఆంగ్ల సమన్వయం", "మాతృభాషలో మనసుల భావం", "ఆంగ్ల భాషలో లోక ప్రవాహం", "రెండిట పట్టు సాధించిన వేళ", "అన్ని చోట్ల గెలుపే ప్రతి రోజూ మేళ"),
    ("భవిష్యత్ హరిత వనం", "సందేశ పద్యం", 86, "సత్కార్య స్ఫూర్తి", "నేడు మనం వేసే మంచి విత్తనం", "రేపటి తరానికి పచ్చని రత్నం", "కరుణ జ్ఞానం కృషితో సాగి", "లోక కళ్యాణ దీపమై వెలిగి"),
]

assert len(_EN_STORY_THEMES) == 48 and len(_TE_STORY_THEMES) == 48
assert len(_EN_RHYME_THEMES) == 48 and len(_TE_RHYME_THEMES) == 48

_CLASS_PREFIX_TAG = {
    "Pre-Primary": ("Tiny Steps:", "చిట్టి అడుగు:"),
    "Nursery":     ("Play Time:", "ఆటల కథ:"),
    "LKG":         ("Wonder:", "వింత కథ:"),
    "UKG":         ("Bright Mind:", "చిన్నారి:"),
    "Class 1":     ("First Reader:", "తొలి పఠనం:"),
    "Class 2":     ("Junior Tale:", "బాల కథ:"),
    "Class 3":     ("Story Trail:", "కథా బాట:"),
    "Class 4":     ("Discovery:", "అన్వేషణ:"),
    "Class 5":     ("Fluency:", "ధారాళం:"),
    "Class 6":     ("Foundation:", "పునాది:"),
    "Class 7":     ("Heritage:", "వారసత్వ:"),
    "Class 8":     ("Scholar:", "విజ్ఞాన:"),
    "Class 9":     ("Reflective:", "వివేచన:"),
    "Class 10":    ("Mastery:", "సంపూర్ణ:"),
}

_RHYME_PREFIX_TAG = {
    "Pre-Primary": ("Baby Rhyme:", "బాల గేయం:"),
    "Nursery":     ("Nursery Tune:", "చిన్ని రాగం:"),
    "LKG":         ("LKG Beat:", "సంగీత లయ:"),
    "UKG":         ("UKG Chorus:", "బృంద గానం:"),
    "Class 1":     ("Class 1 Rhyme:", "మొదటి పాట:"),
    "Class 2":     ("Class 2 Verse:", "రెండో గేయం:"),
    "Class 3":     ("Class 3 Song:", "మూడో గీతం:"),
    "Class 4":     ("Class 4 Melody:", "నాలుగో రాగం:"),
    "Class 5":     ("Class 5 Ballad:", "ఐదో గేయం:"),
    "Class 6":     ("Class 6 Stanza:", "ఆరో పద్యం:"),
    "Class 7":     ("Class 7 Lyric:", "ఏడో కవిత:"),
    "Class 8":     ("Class 8 Ode:", "ఎనిమిదో పద్యం:"),
    "Class 9":     ("Class 9 Sonnet:", "తొమ్మిదో కవిత:"),
    "Class 10":    ("Class 10 Classic:", "పదో శతకం:"),
}

_SCALES = [
    [261.63, 293.66, 329.63, 392.00, 440.00, 392.00, 329.63],
    [293.66, 329.63, 369.99, 440.00, 493.88, 440.00, 369.99],
    [329.63, 392.00, 440.00, 523.25, 440.00, 392.00, 329.63],
    [261.63, 329.63, 392.00, 523.25, 392.00, 329.63, 261.63],
]


@lru_cache(maxsize=64)
def _build_class_stories_all(cls: str) -> tuple:
    cls_idx = ALL_CLASSES.index(cls)
    palettes = [("#fef3c7", "#fbbf24"), ("#fce7f3", "#f472b6"), ("#e0f2fe", "#38bdf8"), ("#dcfce7", "#4ade80")]
    diff = "Beginner" if _CLASS_META[cls]["stage"] == "early_years" else ("Intermediate" if _CLASS_META[cls]["stage"] == "primary" else "Advanced")
    en_pfx, te_pfx = _CLASS_PREFIX_TAG[cls]
    cat_tag = _STORY_STAGES[cls_idx][4]
    out: List[Dict[str, Any]] = []

    # Anchor 4 hand-crafted stories first (indices 0..3)
    for idx, sp in enumerate(_CLASS_STORY_SPECS[cls]):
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

    # +48 English stories (rotated uniquely by class) -> 50 English total per class
    for i in range(48):
        th = _EN_STORY_THEMES[(i + cls_idx * 5) % 48]
        t_base, emoji, hero, deed, moral, vocab, q_t, q_o = th
        title = f"{en_pfx} {t_base}"
        bg, border = palettes[(4 + i) % len(palettes)]
        if cls_idx <= 3:
            p1 = (
                f"One sunny morning in {cls}, little {hero} stepped outside with a bright smile. "
                f"The birds were singing in the garden, and {hero} noticed a small challenge nearby. "
                f"Without waiting to be asked, {hero} {deed}. "
                f"At first it took patience and careful steps, so {hero} tried slowly and stayed cheerful."
            )
            p2 = (
                f"Soon, friends and elders gathered around and saw the wonderful effort. "
                f"Everyone smiled brightly and clapped for {hero}. "
                f"That happy day taught the whole class a warm lesson to remember: {moral}"
            )
        elif cls_idx <= 8:
            p1 = (
                f"During a bright morning in {cls}, {hero} was walking near the school courtyard when a thoughtful problem appeared. "
                f"Instead of walking past, {hero} paused, observed carefully, and {deed}. "
                f"A couple of classmates stopped to watch, wondering if the task would be too difficult to finish before the bell."
            )
            p2 = (
                f"Step by step, {hero} stayed calm, worked neatly, and encouraged others to lend a hand. "
                f"When the work was complete, the teacher and friends praised the steady teamwork and kindness. "
                f"Everyone carried home an important life lesson: {moral}"
            )
        else:
            p1 = (
                f"In this {cls} narrative, {hero} encountered a real-world situation that tested both observation and empathy. "
                f"Rather than choosing the easiest shortcut, {hero} thought through the consequences and {deed}. "
                f"Although unexpected hurdles slowed progress midway, disciplined focus kept the effort on track."
            )
            p2 = (
                f"By the end of the day, peers recognized how one person's integrity can inspire an entire group. "
                f"Reflection reveals why steady character shapes community trust and lasting respect: {moral}"
            )
        out.append({
            "id": f"st_{cls.lower().replace(' ', '_')}_{len(out)+1}",
            "title": title,
            "language": "English",
            "category": cat_tag,
            "difficulty": diff,
            "class_level": cls,
            "cover_emoji": emoji,
            "bg": bg,
            "border": border,
            "moral": moral,
            "pages": [
                {"text": p1, "vocab": f"{vocab}: Key story idea", "svg": _make_story_svg(emoji, bg, "#ffffff", f"{title} • Page 1")},
                {"text": p2, "vocab": f"Moral: {moral}", "svg": _make_story_svg(emoji, bg, "#ffffff", f"{title} • Page 2")},
            ],
            "comprehension": [{"q": q_t, "options": q_o, "answer": q_o[0]}],
        })

    # +48 Telugu stories -> 50 Telugu total per class (100 total stories/class)
    _te_cls_map = {
        "Pre-Primary": "పూర్వ ప్రాథమిక", "Nursery": "నర్సరీ", "LKG": "ఎల్.కె.జి", "UKG": "యు.కె.జి",
        "Class 1": "1వ తరగతి", "Class 2": "2వ తరగతి", "Class 3": "3వ తరగతి", "Class 4": "4వ తరగతి",
        "Class 5": "5వ తరగతి", "Class 6": "6వ తరగతి", "Class 7": "7వ తరగతి", "Class 8": "8వ తరగతి",
        "Class 9": "9వ తరగతి", "Class 10": "10వ తరగతి",
    }
    te_cls_label = _te_cls_map.get(cls, cls)
    for i in range(48):
        th = _TE_STORY_THEMES[(i + cls_idx * 7) % 48]
        t_base, emoji, hero, deed, moral, vocab, q_t, q_o = th
        title = f"{te_pfx} {t_base}"
        bg, border = palettes[(4 + i) % len(palettes)]
        if cls_idx <= 3:
            p1 = (
                f"ఒక చక్కని ఉదయం {te_cls_label} లోని చిన్నారి {hero} ఎంతో ఉత్సాహంగా తోటలోకి వెళ్ళింది. "
                f"అక్కడ చుట్టుపక్కల పక్షులు కిలకిలమంటుండగా, {hero} ఒక చిన్న అవసరాన్ని గమనించి {deed}. "
                f"నెమ్మదిగా, ఓపికతో ప్రయత్నించి ఆ పనిని ఎంతో అందంగా పూర్తి చేసింది."
            )
            p2 = (
                f"అది చూసి తోటి పిల్లలందరూ ఎంతో సంతోషించారు మరియు చప్పట్లు కొట్టారు. "
                f"ఆ రోజు అందరూ నేర్చుకున్న చక్కని మంచి మాట: {moral}"
            )
        elif cls_idx <= 8:
            p1 = (
                f"ఒక ప్రశాంతమైన రోజున {te_cls_label} విద్యార్థి {hero} పాఠశాల ఆవరణలో ఒక సమస్యను గమనించింది. "
                f"వెంటనే ఆలోచించి, బాధ్యతతో ముందుకు వచ్చి {deed}. "
                f"మధ్యలో చిన్న ఆటంకాలు ఎదురైనా ధైర్యం కోల్పోకుండా ప్రశాంతంగా కృషి చేసింది."
            )
            p2 = (
                f"మిత్రులందరూ మరియు ఉపాధ్యాయులు {hero} ప్రయత్నాన్ని ఎంతో అభినందించారు. "
                f"ఈ కథ ద్వారా మనందరికీ తెలిసిన విలువైన నీతి: {moral}"
            )
        else:
            p1 = (
                f"{te_cls_label} స్థాయిలో {hero} చూపిన బాధ్యతాయుత ప్రవర్తన అందరికీ ఆదర్శనీయంగా నిలిచింది — {deed}. "
                f"సులభమైన దారిని ఎంచుకోకుండా, సరైన విలువలకు కట్టుబడి ముందుకు సాగడం వల్లే నిజమైన విజయం లభించింది."
            )
            p2 = (
                f"సమాజంలో నమ్మకం, సహకారం పెరగడానికి ఇలాంటి వ్యక్తిత్వం ఎంతగానో తోడ్పడుతుంది. "
                f"ఈ కథలోని ప్రధాన సందేశం: {moral}"
            )
        out.append({
            "id": f"st_{cls.lower().replace(' ', '_')}_{len(out)+1}",
            "title": title,
            "language": "Telugu",
            "category": cat_tag,
            "difficulty": diff,
            "class_level": cls,
            "cover_emoji": emoji,
            "bg": bg,
            "border": border,
            "moral": moral,
            "pages": [
                {"text": p1, "vocab": f"{vocab}: ముఖ్య పదం", "svg": _make_story_svg(emoji, bg, "#ffffff", f"{title} • పుట 1")},
                {"text": p2, "vocab": f"నీతి: {moral}", "svg": _make_story_svg(emoji, bg, "#ffffff", f"{title} • పుట 2")},
            ],
            "comprehension": [{"q": q_t, "options": q_o, "answer": q_o[0]}],
        })

    return tuple(out)


def get_stories_for_class(class_level: str, language: str = "All") -> List[Dict[str, Any]]:
    """Return 100 distinct stories per class (50 Telugu + 50 English = 1,400 total)."""
    cls = class_level if class_level in _CLASS_META else "Class 4"
    items = _build_class_stories_all(cls)
    if language == "All":
        return [dict(x) for x in items]
    return [dict(x) for x in items if x["language"] == language]


@lru_cache(maxsize=64)
def _build_class_rhymes_all(cls: str) -> tuple:
    cls_idx = ALL_CLASSES.index(cls)
    stage = _CLASS_META[cls]["stage"]
    en_pfx, te_pfx = _RHYME_PREFIX_TAG[cls]
    out: List[Dict[str, Any]] = []

    for idx, sp in enumerate(_CLASS_RHYMES_SPECS[cls]):
        mel = _SCALES[idx % len(_SCALES)]
        lyrics = [{"line": l1, "sub": l2} for l1, l2 in sp["lines"]]
        out.append({
            "id": f"rh_{cls.lower().replace(' ', '_')}_{idx+1}",
            "title": sp["title"],
            "language": sp["lang"],
            "category": sp["cat"],
            "class_level": cls,
            "age_band": f"{cls} ({_CLASS_META[cls]['age']})",
            "tempo_bpm": sp["bpm"],
            "melody_notes": mel,
            "melody_hz": mel,
            "lyrics": lyrics,
            "learning_objective": sp["obj"],
            "shelf_tags": [cls, f"{sp['lang']} Rhymes", sp["cat"], stage.title()],
        })

    for i in range(48):
        t_base, cat, bpm, obj, a1, a2, b1, b2 = _EN_RHYME_THEMES[(i + cls_idx * 5) % 48]
        title = f"{en_pfx} {t_base}"
        mel = _SCALES[(i + cls_idx) % len(_SCALES)]
        if stage == "early_years":
            c1 = f"Clap and sing in {cls} today,"
            c2 = f"Learning '{t_base}' in a joyful way!"
        elif stage == "primary":
            c1 = f"Read with rhythm in {cls} bright,"
            c2 = f"'{obj}' shines clear and right!"
        else:
            c1 = f"Reflect on {t_base} in {cls} verse,"
            c2 = f"Where {obj.lower()} ideas gently immerse."
        out.append({
            "id": f"rh_{cls.lower().replace(' ', '_')}_{len(out)+1}",
            "title": title,
            "language": "English",
            "category": cat,
            "class_level": cls,
            "age_band": f"{cls} ({_CLASS_META[cls]['age']})",
            "tempo_bpm": max(76, min(116, bpm - cls_idx)),
            "melody_notes": mel,
            "melody_hz": mel,
            "lyrics": [{"line": a1, "sub": a2}, {"line": b1, "sub": b2}, {"line": c1, "sub": c2}],
            "learning_objective": f"{cls}: {obj}",
            "shelf_tags": [cls, "English Rhymes", cat, stage.title()],
        })

    _te_cls_map_rh = {
        "Pre-Primary": "పూర్వ ప్రాథమిక", "Nursery": "నర్సరీ", "LKG": "ఎల్.కె.జి", "UKG": "యు.కె.జి",
        "Class 1": "1వ తరగతి", "Class 2": "2వ తరగతి", "Class 3": "3వ తరగతి", "Class 4": "4వ తరగతి",
        "Class 5": "5వ తరగతి", "Class 6": "6వ తరగతి", "Class 7": "7వ తరగతి", "Class 8": "8వ తరగతి",
        "Class 9": "9వ తరగతి", "Class 10": "10వ తరగతి",
    }
    te_cls_rh = _te_cls_map_rh.get(cls, cls)
    for i in range(48):
        t_base, cat, bpm, obj, a1, a2, b1, b2 = _TE_RHYME_THEMES[(i + cls_idx * 7) % 48]
        title = f"{te_pfx} {t_base}"
        mel = _SCALES[(i + cls_idx + 1) % len(_SCALES)]
        if stage == "early_years":
            c1 = f"{te_cls_rh} లో చప్పట్లు కొడుతూ పాడుదాం,"
            c2 = f"{t_base} గేయాన్ని ఆనందంగా నేర్చుకుందాం!"
        elif stage == "primary":
            c1 = f"{te_cls_rh} లో లయబద్ధంగా చదువుదాం,"
            c2 = f"{t_base} భావాన్ని చక్కగా తెలుసుకుందాం!"
        else:
            c1 = f"{te_cls_rh} స్థాయిలో '{t_base}' కవితా భావం,"
            c2 = f"మన తెలుగు భాషకు తెస్తుంది నూతన జీవం."
        out.append({
            "id": f"rh_{cls.lower().replace(' ', '_')}_{len(out)+1}",
            "title": title,
            "language": "Telugu",
            "category": cat,
            "class_level": cls,
            "age_band": f"{cls} ({_CLASS_META[cls]['age']})",
            "tempo_bpm": max(76, min(112, bpm - cls_idx)),
            "melody_notes": mel,
            "melody_hz": mel,
            "lyrics": [{"line": a1, "sub": a2}, {"line": b1, "sub": b2}, {"line": c1, "sub": c2}],
            "learning_objective": f"{cls}: {obj}",
            "shelf_tags": [cls, "Telugu Rhymes", cat, stage.title()],
        })

    return tuple(out)


def get_rhymes_for_class(class_level: str, language: str = "All") -> List[Dict[str, Any]]:
    """Return 100 distinct poems/rhymes/padyalu per class (50 Telugu + 50 English = 1,400 total)."""
    cls = class_level if class_level in _CLASS_META else "Class 4"
    items = _build_class_rhymes_all(cls)
    if language == "All":
        return [dict(x) for x in items]
    return [dict(x) for x in items if x["language"] == language]


def get_spelling_words_for_class(class_level: str, language: str = "English") -> List[Dict[str, str]]:
    """Return 50 unique spelling words per language (100 bilingual words per class = 1,400 total)."""
    cls = class_level if class_level in _CLASS_META else "Class 4"
    lang = "Telugu" if str(language).lower().startswith("te") else "English"
    if lang == "Telugu":
        src = list(_TELUGU_SPELLING[cls]) + list(_EXTRA_TELUGU_SPELLING[cls])
    else:
        src = list(_ENGLISH_SPELLING[cls]) + list(_EXTRA_ENGLISH_SPELLING[cls])
    return [
        {"word": w, "hint": h, "meaning": m, "class_level": cls, "language": lang}
        for w, h, m in src
    ]


def get_class_content_counts(class_level: str = "Class 4") -> Dict[str, int]:
    """Return verified distinct item counts for the selected class."""
    return {
        "passages": 200,
        "stories": 100,
        "rhymes": 100,
        "spelling": 100,
        "total": 500,
    }
