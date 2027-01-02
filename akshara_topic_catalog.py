"""
AksharaMitra (అక్షరమిత్ర) – 2,800+ Distinct Class-Wise Reading Catalog
=========================================================================
Provides:
  - 100 unique English + 100 unique Telugu passages per class across all 14 classes (Pre-Primary to Class 10)
    = 200 reading passages per class = 2,800 completely distinct bilingual topics (0 duplicate titles).
  - Organized cleanly across the 6 AksharaMitra Reading Concepts:
      * Lessons (పాఠాలు)
      * Poems & Rhymes (గేయాలు)
      * Telugu Padyalu (తెలుగు పద్యాలు)
      * Moral Stories (నీతి కథలు)
      * Word Difficulty Levels (పద స్థాయిలు)
      * Science & Nature (విజ్ఞానం & ప్రకృతి)
  - Dual-Mode Search:
      1. Instant cached search across all 2,800 built-in topics.
      2. Gemini / Groq LLM fallback via `llm_client.call_llm` for custom topics.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Any, Dict, List, Optional, Tuple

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

YOUNG_CLASSES = {"Pre-Primary", "Nursery", "LKG", "UKG", "Class 1", "Class 2", "Class 3", "Class 4", "Class 5"}

READING_CONCEPTS: List[str] = [
    "All",
    "Lessons (పాఠాలు)",
    "Poems & Rhymes (గేయాలు)",
    "Telugu Padyalu (తెలుగు పద్యాలు)",
    "Moral Stories (నీతి కథలు)",
    "Word Difficulty Levels (పద స్థాయిలు)",
    "Science & Nature (విజ్ఞానం & ప్రకృతి)",
]

CONCEPT_ICONS: Dict[str, str] = {
    "Lessons (పాఠాలు)": "📘",
    "Poems & Rhymes (గేయాలు)": "🎵",
    "Telugu Padyalu (తెలుగు పద్యాలు)": "🪔",
    "Moral Stories (నీతి కథలు)": "🦁",
    "Word Difficulty Levels (పద స్థాయిలు)": "🔤",
    "Science & Nature (విజ్ఞానం & ప్రకృతి)": "🪐",
}

_REAL_TELUGU_PADYALU: Dict[str, str] = {
    "ఉప్పు కప్పురంబు": (
        "ఉప్పు కప్పురంబు నొక్కపోలిక నుండు, చూడ చూడ రుచుల జాడ వేరు, "
        "పురుషులందు పుణ్య పురుషులు వేరయా, విశ్వదాభిరామ వినురవేమ."
    ),
    "అనగననగ రాగ": (
        "అనగ ననగ రాగ మతిశయిల్లుచు నుండు, తినగ తినగ వేము తియ్యనుండు, "
        "సాధనమున పనులు సమకూరు ధరలోన, విశ్వదాభిరామ వినురవేమ."
    ),
    "తప్పులెన్నువారు": (
        "తప్పులెన్నువారు తండోపతండము, ఉర్విజనుల కెల్ల నుండు తప్పు, "
        "తప్పులెన్నువారు తమ తప్పులెరుగరు, విశ్వదాభిరామ వినురవేమ."
    ),
    "గంగిగోవు పాలు": (
        "గంగిగోవు పాలు గరిటెడైనను చాలు, కడివెడైన నేమి ఖరము పాలు, "
        "భక్తి కలుగు కూడు పట్టెడైనను చాలు, విశ్వదాభిరామ వినురవేమ."
    ),
    "అప్పిచ్చువాడు వైద్యుడు": (
        "అప్పిచ్చు వాడు వైద్యుడు, ఎప్పుడు నెడతెగక పారు ఏరును ద్విజుడున్, "
        "చొప్పడిన యూర నుండుము, చొప్పడకున్నట్టి యూరు చొరకుము సుమతీ."
    ),
    "తన కోపమె తన శత్రువు": (
        "తన కోపమె తన శత్రువు, తన శాంతమె తనకు రక్ష దయ చుట్టంబౌ, "
        "తన సంతోషమె స్వర్గము, తన దుఃఖమె నరకమండ్రు తథ్యము సుమతీ."
    ),
    "చదువని వాడజ్ఞుండగు": (
        "చదువని వాడజ్ఞుండగు చదివిన సదసద్వివేక చతురత కలుగున్, "
        "చదువగ వలయును జనులకు చదివించెద నార్యులొద్ద భాస్కర."
    ),
    "బలవంతుడ నాకేమని": (
        "బలవంతుడ నాకేమని పలువురతో నిగ్రహించి పలుకుట మేలా, "
        "బలవంతమైన సర్పము చలిచీమల చేత చిక్కి చావదె సుమతీ."
    ),
}

# 140 completely distinct bilingual theme pairs across the 6 concepts (20-25 per concept)
# Paired deterministically across 14 classes x 80 topics = 1,120 unique topics (no two classes share a title)
_THEME_BANK: List[Dict[str, Any]] = [
    # --- Lessons (పాఠాలు) [25] ---
    {"concept": "Lessons (పాఠాలు)", "en": "Morning Walk in the Park", "te": "ఉద్యానవనంలో ఉదయపు నడక", "en_act": "fresh air wakes up the mind and body", "te_act": "చల్లని గాలి మనసుకూ శరీరానికీ ఉత్సాహాన్ని ఇస్తుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Clean Hands & Healthy Habits", "te": "శుభ్రమైన చేతులు & ఆరోగ్య అలవాట్లు", "en_act": "washing hands before meals keeps germs away", "te_act": "భోజనానికి ముందు చేతులు కడుక్కోవడం ఆరోగ్యానికి రక్ష"},
    {"concept": "Lessons (పాఠాలు)", "en": "Packing My School Bag", "te": "పాఠశాల సంచి సర్దుకోవడం", "en_act": "neat books and sharp pencils save study time", "te_act": "పుస్తకాలు సర్దుకోవడం వల్ల చదువు క్రమశిక్షణ అలవడుతుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Helping Elders at Home", "te": "ఇంట్లో పెద్దలకు సహాయం", "en_act": "carrying small groceries brings warm smiles", "te_act": "తాతయ్య అమ్మమ్మలకు చిన్న పనుల్లో సాయం చేయడం సంతోషం"},
    {"concept": "Lessons (పాఠాలు)", "en": "Traffic Lights & Crosswalk", "te": "ట్రాఫిక్ దీపాలు & రహదారి భద్రత", "en_act": "looking both ways keeps pedestrians safe", "te_act": "రహదారి దాటేటప్పుడు ఎరుపు ఆకుపచ్చ సంకేతాలు పాటించాలి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Our Quiet School Library", "te": "మా నిశ్శబ్ద పాఠశాల గ్రంథాలయం", "en_act": "thousands of storybooks wait silently on wooden shelves", "te_act": "అల్మారాల్లో వందలాది కథల పుస్తకాలు జ్ఞానాన్ని పంచుతాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Growing Kitchen Vegetables", "te": "ఇంటి పెరట్లో కూరగాయల సాగు", "en_act": "tomatoes and spinach taste sweeter from home soil", "te_act": "పెరట్లో పెరిగిన తాజా ఆకుకూరలు ఎంతో బలాన్నిస్తాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Respecting Water Resources", "te": "మంచినీటి వనరుల సంరక్షణ", "en_act": "turning off dripping taps saves precious liters daily", "te_act": "కొళాయి చుక్కలు కట్టేస్తే వేల లీటర్ల నీరు ఆదా అవుతుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Market Day With Grandfather", "te": "తాతయ్యతో అంగడికి వెళ్ళడం", "en_act": "counting coins and choosing fresh fruits sharpens math", "te_act": "పండ్లు కూరగాయలు కొనేటప్పుడు గణిత లెక్కలు నేర్చుకోవచ్చు"},
    {"concept": "Lessons (పాఠాలు)", "en": "Postal Letters & Stamps", "te": "తపాలా ఉత్తరాలు & బిళ్ళలు", "en_act": "handwritten letters carry warmth across distant towns", "te_act": "చేతిరాత ఉత్తరాలు దూరంలో ఉన్న బంధువులకు ప్రేమను మోస్తాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Classroom Teamwork Project", "te": "తరగతి జట్టు ప్రాజెక్టు పని", "en_act": "listening to teammates makes posters brighter", "te_act": "మిత్రులందరూ కలిసి ఆలోచిస్తే చక్కని నమూనాలు రూపుదిద్దుతాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Saving Pocket Coins Wisely", "te": "చిన్న పొదుపు అలవాటు", "en_act": "a clay piggy bank teaches patience and planning", "te_act": "హుండీలో రోజూ ఒక నాణెం వేయడం భవిష్యత్తుకు బలం"},
    {"concept": "Lessons (పాఠాలు)", "en": "Festival Lights & Rangoli", "te": "పండుగ దీపాలు & ముగ్గుల శోభ", "en_act": "rice flour patterns welcome guests with joy", "te_act": "వాకిట్లో రంగురంగుల ముగ్గులు ఇంటికి శుభాన్ని తెస్తాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "The Village Pottery Wheel", "te": "కుమ్మరి చక్రం & మట్టి కుండలు", "en_act": "spinning wet clay shapes cooling water pots", "te_act": "తిరిగే చక్రంపై మట్టి చల్లని కుండలుగా మారడం అద్భుతం"},
    {"concept": "Lessons (పాఠాలు)", "en": "Handloom Cotton Weaving", "te": "చేనేత వస్త్రాల కళా వైభవం", "en_act": "patient weavers turn threads into colorful sarees", "te_act": "నేతన్నల శ్రమతో నూలు దారాలు అందమైన వస్త్రాలుగా మారతాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Train Journey Over Bridges", "te": "వంతెనలపై రైలు ప్రయాణం", "en_act": "green fields and sparkling rivers glide past the window", "te_act": "రైలు కిటికీ నుండి పచ్చని పొలాలు నదులు కనువిందు చేస్తాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Keeping Public Parks Clean", "te": "ఉద్యానవనాల శుభ్రత మన బాధ్యత", "en_act": "using litter bins protects flowers and birds", "te_act": "చెత్తను బుట్టలో వేస్తే పక్షులు మొక్కలు సురక్షితంగా ఉంటాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Morning Assembly & Pledge", "te": "పాఠశాల ఉదయ ప్రార్థన & ప్రతిజ్ఞ", "en_act": "standing together builds unity and focus for study", "te_act": "అందరూ కలిసి ప్రార్థన చేయడం క్రమశిక్షణను పెంచుతుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Map Reading & Compass Directions", "te": "పటాల పరిశీలన & దిక్కుల జ్ఞానం", "en_act": "north south east and west guide every explorer", "te_act": "తూర్పు పడమర ఉత్తర దక్షిణ దిక్కులు దారిని చూపుతాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "First Aid Box Readiness", "te": "ప్రథమ చికిత్స పెట్టె అవగాహన", "en_act": "clean bandages help treat tiny playground scrapes", "te_act": "చిన్న గాయాలకు తక్షణ శుభ్రమైన పట్టీ వేయడం అవసరం"},
    {"concept": "Lessons (పాఠాలు)", "en": "Sportsmanship on the Field", "te": "క్రీడా మైదానంలో క్రీడాస్ఫూర్తి", "en_act": "cheering both winners and runners shows true grace", "te_act": "గెలుపు ఓటములను సమానంగా స్వీకరించడమే నిజమైన క్రీడాస్ఫూర్తి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Digital Safety for Students", "te": "విద్యార్థుల డిజిటల్ భద్రత", "en_act": "protecting passwords and verifying facts keeps learning safe", "te_act": "రహస్య సంకేతాలను భద్రంగా ఉంచుతూ ఇంటర్నెట్‌ను వాడాలి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Community Helpers Appreciation", "te": "సమాజ సేవకుల పట్ల కృతజ్ఞత", "en_act": "farmers doctors drivers and sweepers keep towns running", "te_act": "రైతులు వైద్యులు పారిశుద్ధ్య కార్మికులకు మనం రుణపడి ఉన్నాం"},
    {"concept": "Lessons (పాఠాలు)", "en": "Preparing for Science Exhibition", "te": "విజ్ఞాన ప్రదర్శనకు సిద్ధత", "en_act": "testing models clearly builds public speaking poise", "te_act": "విజ్ఞాన నమూనాలను వివరించడం వల్ల ఆత్మవిశ్వాసం పెరుగుతుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Balanced Plate & Nutrition", "te": "సమతుల్య ఆహారం & పోషకాలు", "en_act": "grains pulses fruits and milk fuel growing minds", "te_act": "ధాన్యాలు పండ్లు పాలు ఆకుకూరలు సంపూర్ణ ఆరోగ్యాన్నిస్తాయి"},

    # --- Poems & Rhymes (గేయాలు) [22] ---
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Silver Raindrops on Leaves", "te": "ఆకులపై వెండి వాన చినుకులు", "en_act": "soft drops tap a cheerful rhythm on green roofs", "te_act": "చినుకులు చిటపట చప్పుడుతో పచ్చని ప్రకృతిని తడుపుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Little Sparrow's Morning Song", "te": "చిన్ని పిచుక ఉదయ గీతం", "en_act": "sweet chirps greet the orange sunrise gently", "te_act": "తెల్లవారుజామున పిచుకల కిలకిలరావాలు అందరినీ మేల్కొలుపుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Sailing Paper Boats", "te": "కాగితపు పడవల ప్రయాణం", "en_act": "bright folded boats race down rainwater streams", "te_act": "వాన నీటి కాలువల్లో రంగుల కాగితపు పడవలు కదులుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Dancing Peacock in Monsoon", "te": "వర్షాకాలంలో నెమలి నాట్యం", "en_act": "colorful feathers fan open under cool dark clouds", "te_act": "నల్లని మేఘాలను చూసి నెమలి పురి విప్పి ఆనందంగా ఆడుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Whispering Wind Through Pines", "te": "చెట్ల కొమ్మల్లో గాలి సవ్వడి", "en_act": "breezes hum a peaceful melody through tall branches", "te_act": "కొండ గాలి చెట్ల ఆకులతో మధురమైన పాట పాడుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Twinkling Constellations Song", "te": "మెరిసే నక్షత్రాల పాట", "en_act": "silver dots weave quiet patterns across midnight skies", "te_act": "రాత్రి ఆకాశంలో నక్షత్రాలు వెండి పూలలా వెలుగుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Butterfly Garden Waltz", "te": "సీతాకోకచిలుకల తోట పాట", "en_act": "painted wings flutter softly over marigold blooms", "te_act": "రంగురంగుల సీతాకోకచిలుకలు బంతిపూలపై ఎగురుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Clock Tick-Tock Cadence", "te": "గడియారం టిక్ టాక్ గీతం", "en_act": "steady hands remind us every minute has value", "te_act": "గడియారపు ముళ్ళు ప్రతి క్షణం విలువైనదని గుర్తుచేస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Harvest Festival Drumbeat", "te": "సంక్రాంతి పంట డప్పుల గీతం", "en_act": "golden rice sheaves bring songs to village courtyards", "te_act": "కొత్త పంటలు ఇంటికి వచ్చిన ఆనందంలో గ్రామం పాటలు పాడుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "River Winding to the Sea", "te": "కడలి వైపు కదిలే నది పాట", "en_act": "mountain streams join hands to become wide rivers", "te_act": "సెలయేరులన్నీ కలిసి పెద్ద నదిగా సముద్రాన్ని చేరుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Echo in the Green Valley", "te": "పచ్చని లోయలో ప్రతిధ్వని", "en_act": "kind words bounce back gently from distant hills", "te_act": "లోయలో మనం పలికిన మంచి మాటలే మళ్ళీ వినిపిస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Lantern Light in Dusk", "te": "సంధ్యా సమయంలో దీప కాంతి", "en_act": "one warm lamp chases shadows across the porch", "te_act": "చిన్ని ప్రమిద చీకటిని తరిమి ఇంటికి వెలుగునిస్తుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Busy Honeybee Choir", "te": "తేనెటీగల గుంపు గీతం", "en_act": "tiny wings hum joyfully while collecting nectar", "te_act": "తేనెటీగలు శ్రమతో పూల నుండి మధురమైన తేనెను సేకరిస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Song of the Banyan Shade", "te": "మర్రిచెట్టు నీడ గీతం", "en_act": "cool leaves welcome weary walkers at noon", "te_act": "మధ్యాహ్న ఎండలో మర్రిచెట్టు చల్లని నీడనిస్తుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Winter Frost & Warm Tea", "te": "చలికాలపు మంచు పొగ గేయం", "en_act": "white mist blankets fields before sunrise warms them", "te_act": "తెల్లని పొగమంచు సూర్యకిరణాలతో బంగారు రంగులోకి మారుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Footsteps of Determination", "te": "పట్టుదల అడుగుల గీతం", "en_act": "small steps taken daily climb steep mountain trails", "te_act": "రోజూ వేసే చిన్న అడుగులే పెద్ద శిఖరాలను అధిరోహిస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Cuckoo's Spring Melody", "te": "వసంత కోకిల గానం", "en_act": "mangoes blossom as sweet birds welcome spring", "te_act": "మామిడి పూతతో పాటే కోయిల తియ్యని రాగం వినిపిస్తుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Waves Along Coromandel", "te": "తీరపు అలల రాగం", "en_act": "foaming waves sing timeless songs along sandy shores", "te_act": "సముద్రపు అలలు ఇసుక తీరాన్ని తాకుతూ లయబద్ధంగా పాడతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Alphabet Rhythm Parade", "te": "అక్షరాల లయ విన్యాసం", "en_act": "every letter dances smoothly when spoken aloud", "te_act": "ప్రతి అక్షరాన్ని స్పష్టంగా పలికితే మాటలు మధురంగా ఉంటాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Library Window Sunrise", "te": "పుస్తక కిటికీలో ఉదయం", "en_act": "pages turn gently as curious eyes read new stories", "te_act": "పుస్తకాల పుటలు తిప్పుతుంటే కొత్త లోకాలు తెరుచుకుంటాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Candle of Compassion", "te": "కరుణా దీప గీతం", "en_act": "sharing a warm thought brightens another heart", "te_act": "ప్రేమతో కూడిన మాట ఎదుటివారికి గొప్ప ధైర్యాన్నిస్తుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Tomorrow's Young Scholars", "te": "రేపటి మేధావుల గేయం", "en_act": "reading widely today prepares leaders for tomorrow", "te_act": "నేటి శ్రద్ధాభక్తులు గల చదువు రేపటి సమాజాన్ని తీర్చిదిద్దుతుంది"},

    # --- Telugu Padyalu (తెలుగు పద్యాలు) [20] ---
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on True Quality", "te": "ఉప్పు కప్పురంబు", "en_act": "appearance can be similar while inner merit differs", "te_act": "బాహ్య రూపం ఒక్కటే అయినా లోపలి గుణమే అసలైన విలువ"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Practice", "te": "అనగననగ రాగ", "en_act": "consistent practice turns hard tasks into mastery", "te_act": "నిరంతర సాధన కష్టమైన పనిని సైతం సులభతరం చేస్తుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Self-Awareness", "te": "తప్పులెన్నువారు", "en_act": "improving ourselves matters more than judging others", "te_act": "ఇతరుల తప్పులు వెతికే ముందు మన లోపాలను సరిదిద్దుకోవాలి"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Devotion & Purity", "te": "గంగిగోవు పాలు", "en_act": "a small gift offered with sincerity outweighs abundance", "te_act": "నిర్మలమైన మనసుతో ఇచ్చే కొంచెం సహాయమే ఎంతో గొప్పది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi Verse on Wise Community", "te": "అప్పిచ్చువాడు వైద్యుడు", "en_act": "helpful neighbors doctors and clean rivers bless a town", "te_act": "వైద్యుడు నీటి వనరులు మంచి మిత్రులు ఉన్న ఊరు శుభకరం"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi Verse on Calmness", "te": "తన కోపమె తన శత్రువు", "en_act": "patience protects us while anger harms peace of mind", "te_act": "కోపం మన శత్రువు కాగా శాంతమే మనకు నిజమైన రక్ష"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Bhaskara Verse on Education", "te": "చదువని వాడజ్ఞుండగు", "en_act": "education gives discernment between right and wrong", "te_act": "చదువు మంచి చెడులను వివేచించే శక్తిని ప్రసాదిస్తుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi Verse on Humility", "te": "బలవంతుడ నాకేమని", "en_act": "united small beings can overcome proud strength", "te_act": "అహంకారం కంటే వినయం ఐకమత్యం ఎంతో శక్తివంతమైనవి"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Potana Verse on Gratitude", "te": "కమలాక్షు నర్చించు కరములు", "en_act": "hands engaged in service reflect true learning", "te_act": "సేవా భావం సత్కార్యాలు మనిషికి నిజమైన అలంకారం"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Niti Shatakam on Friendship", "te": "మంచి మిత్రుని లక్షణం", "en_act": "true friends guide us gently away from mistakes", "te_act": "నిజమైన మిత్రుడు చెడు దారి నుండి మంచి వైపుకు నడిపిస్తాడు"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Bhaskara Verse on Gentle Speech", "te": "మధుర వాక్కుల విలువ", "en_act": "kind words build lasting goodwill in every gathering", "te_act": "తియ్యని మర్యాదపూర్వక మాటలు అందరి హృదయాలను గెలుస్తాయి"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Dasarathi Verse on Courage", "te": "ధీరుని స్థిరత్వం", "en_act": "courageous hearts stay calm during passing storms", "te_act": "ధైర్యవంతులు కష్ట సమయంలోనూ నిశ్చలంగా నిలుస్తారు"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Knowledge", "te": "విద్య నిగూఢ గుప్తం", "en_act": "learning grows richer the more freely we share it", "te_act": "పంచుకునే కొద్దీ పెరిగే నిజమైన సంపద విద్య ఒక్కటే"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi Verse on Perseverance", "te": "కార్యసాధన పద్యం", "en_act": "finish what you begin with care and honesty", "te_act": "మొదలుపెట్టిన మంచి పనిని ఓర్పుతో పూర్తి చేయాలి"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Baddena Verse on Hospitality", "te": "అతిథి గౌరవ పద్యం", "en_act": "welcoming guests warmly honors family values", "te_act": "ఇంటికి వచ్చిన అతిథులను చిరునవ్వుతో ఆదరించడం మన సంస్కారం"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Tikkana Verse on Clarity", "te": "సరళ తెలుగు శైలి", "en_act": "simple musical Telugu speaks straight to the heart", "te_act": "తెలియని పదాల కంటే సరళమైన తెలుగు పాఠకులకు త్వరగా చేరుతుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Nannaya Verse on Harmony", "te": "నన్నయ కవితా మాధుర్యం", "en_act": "graceful meter gives poetry a flowing rhythm", "te_act": "అక్షర రమ్యత మరియు ప్రసన్న కథా కలితం కావ్యానికి శోభ"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Kumara Shatakam on Effort", "te": "కుమార శతక స్ఫూర్తి", "en_act": "young learners shine brightest through daily curiosity", "te_act": "చిన్నప్పటి నుండే మంచి అలవాట్లు శ్రమ నేర్చుకోవడం శ్రేయస్కరం"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Nature Balance", "te": "చెట్ల రక్షణ పద్యం", "en_act": "trees give shade fruit and rain without asking back", "te_act": "ప్రకృతి మనకు నిస్వార్థంగా గాలి నీరు ఫలాలను అందిస్తుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Shataka Verse on Truthfulness", "te": "సత్య వాక్కు విలువ", "en_act": "truth needs no disguise to stand tall anywhere", "te_act": "సత్యం మాట్లాడేవారికి ఎల్లప్పుడూ గౌరవం లభిస్తుంది"},

    # --- Moral Stories (నీతి కథలు) [25] ---
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Kind Ant & The Dove", "te": "దయగల చీమ & పావురం", "en_act": "saving a tiny life returns kindness when least expected", "te_act": "ఆపదలో చేసిన చిన్న సాయం సమయానికి మనల్ని కాపాడుతుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Farmer & Three Sons", "te": "రైతు & ముగ్గురు కుమారులు", "en_act": "honest toil turns bare soil into golden harvests", "te_act": "కష్టపడే తత్వమే నిజమైన బంగారు నిధిని అందిస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Two Pots on the Shoulder", "te": "కావిడిలోని రెండు కుండలు", "en_act": "even a cracked pot waters wildflowers along the path", "te_act": "ప్రతి ఒక్కరిలో ఏదో ఒక ప్రత్యేక ఉపయోగం తప్పక ఉంటుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Clever Fox & Stork", "te": "నక్క & కొంగ విందు", "en_act": "treating guests kindly teaches fairness in return", "te_act": "మనం ఇతరులకు ఇచ్చే గౌరవమే మనకూ తిరిగి వస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Golden Windows Across the Valley", "te": "లోయ అవతలి బంగారు కిటికీలు", "en_act": "home looks just as bright when viewed with gratitude", "te_act": "దూరపు కొండలు నునుపు కంటే మన ఇంటి విలువను తెలుసుకోవాలి"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Honest Milkman", "te": "నిజాయితీ గల పాలవాడు", "en_act": "pure milk earns lasting trust across the village", "te_act": "వ్యాపారంలో నిజాయితీ కస్టమర్ల నమ్మకాన్ని గెలుస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Flute Seller's Song", "te": "పిల్లనగ్రోవి వ్యాపారి కథ", "en_act": "cheerful music lifts tired travelers on long roads", "te_act": "మధురమైన సంగీతం అలసిన మనసులకు శాంతిని ఇస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The King's Seed Test", "te": "రాజుగారి విత్తన పరీక్ష", "en_act": "courage to show an empty pot proves pure honesty", "te_act": "సత్యం కోసం నిలబడే ధైర్యం నిజమైన నాయకత్వ లక్షణం"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Squirrel Saving for Winter", "te": "చలికాలం కోసం ఉడుత పొదుపు", "en_act": "planning ahead prevents trouble when storms arrive", "te_act": "ముందుచూపుతో పొదుపు చేస్తే కష్టకాలం సులభంగా గడుస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Broken Clay Pitcher", "te": "పగిలిన మట్టి కూజా కథ", "en_act": "patience helps mend mistakes instead of hiding them", "te_act": "తప్పును నిజాయితీగా ఒప్పుకోవడం మంచి గుణం"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "A Penny Shared Twice", "te": "పంచుకున్న చిన్న నాణెం", "en_act": "helping two neighbors brings double joy home", "te_act": "ఇతరుల కష్టంలో తోడుగా నిలబడటం మానవత్వం"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Crane & The Crab", "te": "కొంగ & ఎండ్రకాయ కథ", "en_act": "observing clues carefully protects against false promises", "te_act": "అప్రమత్తతతో పరిశీలిస్తే మోసాన్ని ముందే గుర్తించవచ్చు"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Tenali Rama's Missing Ring", "te": "రామలింగడి ఉంగరం చమత్కారం", "en_act": "calm cleverness solves puzzles without shouting", "te_act": "కోపం కంటే సమయస్ఫూర్తితో సమస్యలు త్వరగా తీరుతాయి"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Birbal's Shortened Line", "te": "బీర్బల్ గీత కథ", "en_act": "drawing a longer line proves wisdom without erasure", "te_act": "ఇతరులను తగ్గించకుండా మనం ఎదగడమే నిజమైన ప్రతిభ"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Shoemaker's Lantern", "te": "చెప్పులు కుట్టేవాడి దీపం", "en_act": "hard work by lamp-light brings proud peace", "te_act": "నిజాయితీగా చేసే ఏ వృత్తి అయినా గౌరవప్రదమే"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Owl Who Read Books", "te": "పుస్తకాలు చదివే గుడ్లగూబ", "en_act": "forest friends turn to wise notes during floods", "te_act": "విపత్తుల సమయంలో విజ్ఞానం ప్రాణాలను కాపాడుతుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Stone Soup in the Square", "te": "ఊరి మధ్యలో రాతి సూప్", "en_act": "everyone adding one vegetable creates a feast", "te_act": "అందరూ కొంచెం కొంచెం కలిస్తే గొప్ప విందు సిద్ధమవుతుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Carpenter's Final House", "te": "వడ్రంగి కట్టిన చివరి ఇల్లు", "en_act": "giving your best effort always rewards yourself", "te_act": "మనం చేసే ప్రతి పనిని హృదయపూర్వకంగా శ్రద్ధతో చేయాలి"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Two Frogs in a Milk Pail", "te": "పాల బిందెలోని రెండు కప్పలు", "en_act": "refusing to quit churns cream into solid butter", "te_act": "నిరాశపడకుండా ప్రయత్నిస్తూ ఉంటే అసాధ్యం కూడా సుసాధ్యమవుతుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Silver Bell Necklace", "te": "వెండి గంటల హారం", "en_act": "returning lost jewelry wins lifelong respect", "te_act": "దొరికిన వస్తువును యజమానికి తిరిగి ఇవ్వడం ఉత్తమ సంస్కారం"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Echoing Kind Words", "te": "మంచి మాటల ప్రతిధ్వని", "en_act": "soft respectful greetings invite warmth everywhere", "te_act": "వినయమైన పలకరింపు కొత్త మిత్రులను తెచ్చిపెడుతుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Weaver Bird's Craft", "te": "గిజిగాడు పక్షి గూడు నేర్పు", "en_act": "tiny blades woven carefully withstand strong winds", "te_act": "ఓర్పుతో కట్టిన గూడు వర్షం గాలి నుండి రక్షిస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Generous Mango Tree", "te": "ఉదారమైన మామిడి చెట్టు", "en_act": "ripe fruits cool breezes and sturdy shade serve all", "te_act": "ఫలాలనిచ్చే చెట్టు తన స్వార్థం లేకుండా అందరికీ మేలు చేస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Little Lamp in Storm", "te": "తుఫానులో చిన్న దీపం", "en_act": "steadiness matters more than size when guiding others", "te_act": "పరిమాణం చిన్నదైనా నిలకడైన ప్రయత్నం వెలుగునిస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Merchant's Salt Donkey", "te": "వ్యాపారి ఉప్పు గాడిద", "en_act": "tricks backfire when heavy sponges replace salt sacks", "te_act": "సోమరితనంతో మోసం చేయాలని చూస్తే చివరికి కష్టమే మిగులుతుంది"},

    # --- Word Difficulty Levels (పద స్థాయిలు) [24] ---
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Short Vowel CVC Words", "te": "హ్రస్వ అచ్చుల సరళ పదాలు", "en_act": "sounding out cat hat mat pin sun builds decoding speed", "te_act": "అ ఆ ఇ ఈ ఉ లతో కూడిన చిన్న పదాలు త్వరగా పలకవచ్చు"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Long Vowel & Silent-E Pairs", "te": "దీర్ఘ అచ్చుల జత పదాలు", "en_act": "silent e transforms tap into tape and cap into cape", "te_act": "దీర్ఘ అక్షరాలు పలకడంలో స్పష్టమైన భేదం గమనించాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Consonant Digraphs Practice", "te": "ద్విత్వాక్షర & సంయుక్త ధ్వనులు", "en_act": "ch sh th and wh blend into crisp single sounds", "te_act": "ఒత్తు అక్షరాలను కలిపి స్పష్టంగా పలకడం నేర్చుకోవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Everyday Sight Word Sprint", "te": "నిత్యజీవిత సాధారణ పదాలు", "en_act": "quick recognition of common words makes reading flow", "te_act": "తరచుగా వచ్చే పదాలను చూసిన వెంటనే తప్పుల్లేకుండా చదవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Action Verbs Vocabulary", "te": "క్రియా పదాల పఠన అభ్యాసం", "en_act": "verbs like run jump write speak bring sentences alive", "te_act": "నడవడం చదవడం రాయడం వంటి క్రియలు వాక్యాలకు ప్రాణం పోస్తాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Describing Words & Colors", "te": "విశేషణ పదాలు & రంగులు", "en_act": "bright soft tall sweet describe nouns vividly", "te_act": "అందమైన పెద్ద తియ్యని అనే విశేషణాలు వర్ణనను స్పష్టం చేస్తాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Compound Words Builder", "te": "సంయుక్త పదాల నిర్మాణం", "en_act": "sunflower rainbow playground join two simple words cleanly", "te_act": "రెండు చిన్న పదాలు కలిసి కొత్త అర్థవంతమైన పదాన్ని ఇస్తాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Opposite Word Pairs", "te": "వ్యతిరేక పదాల జతలు", "en_act": "pairing hot cold tall short bright dark sharpens meaning", "te_act": "వెలుగు చీకటి పెద్ద చిన్న వంటి జతలు భాషా పట్టును పెంచుతాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Rhyming Word Families", "te": "ప్రాస పదాల కుటుంబాలు", "en_act": "light bright night sight share clean ending sounds", "te_act": "అంత్యానుప్రాస పదాలు చదవడం వల్ల కంఠస్థం సులభం అవుతుంది"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Silent Letter Tricky Words", "te": "నిశ్శబ్ద అక్షరాల పదాలు", "en_act": "knee know write castle carry quiet unpronounced letters", "te_act": "కొన్ని ఆంగ్ల పదాల్లో కొన్ని అక్షరాలు పలకబడవు అని గుర్తించాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Telugu Guninthalu Fluency", "te": "గుణింత పదాల స్పష్టత", "en_act": "practicing kaa ki kee ku koo keeps vowel lengths distinct", "te_act": "దీర్ఘాలు గుడి కొమ్ముల భేదం స్పష్టంగా పలకడం ముఖ్యం"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Double Consonant Ottulu Words", "te": "ద్విత్వాక్షర ఒత్తు పదాలు", "en_act": "double sounds like amma akka anna need crisp pauses", "te_act": "అమ్మ అక్క చెల్లి అన్న పదాల్లో ఒత్తును స్పష్టంగా నొక్కి పలకాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Mahaprana Aspiration Drill", "te": "మహాప్రాణాక్షరాల ఉచ్చారణ", "en_act": "distinguishing ka vs kha and ga vs gha sharpens Telugu", "te_act": "క ఖ మరియు గ ఘ ధ్వనుల మధ్య గాలి ఉచ్చారణ భేదం గమనించాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Multi-Syllable Clapping", "te": "బహుళ అక్షర పద విభజన", "en_act": "breaking words into syllables makes long spelling easy", "te_act": "పెద్ద పదాలను చిన్న అక్షర భాగాలుగా విడదీసి చదవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Prefixes & Root Meanings", "te": "ఉపసర్గలు & మూల పదాలు", "en_act": "un- re- pre- and dis- shift meanings predictably", "te_act": "మూల పదానికి ముందు వచ్చే అక్షరాలు అర్థాన్ని మారుస్తాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Suffixes & Word Endings", "te": "ప్రత్యయాలు & పద అంత్యాలు", "en_act": "endings like -tion -ment -able -ful appear across essays", "te_act": "పద చివర వచ్చే ప్రత్యయాలు నామవాచక విశేషణాలను చూపుతాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Homophones & Context Clues", "te": "సమధ్వని పదాల భేదం", "en_act": "sea see hear here write right differ by spelling", "te_act": "ఒకే రకమైన ధ్వని ఉన్నా అర్థం సందర్భం బట్టి మారుతుంది"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Telugu Samasaalu Vocabulary", "te": "సమాస పదాల విగ్రహవాక్యాలు", "en_act": "classical Telugu compounds express rich ideas compactly", "te_act": "రెండు అర్థవంతమైన పదాలు ఏకపదంగా మారడాన్ని సమాసం అంటారు"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Telugu Sandhulu Articulation", "te": "సంధి పదాల విడదీత", "en_act": "splitting vowel junctions reveals smooth Telugu roots", "te_act": "పూర్వ పర స్వరాలు కలిసి కొత్త రూపాన్ని పొందడం సంధి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Science & Math Terminology", "te": "శాస్త్ర గణిత పరిభాషా పదాలు", "en_act": "accurate reading of perimeter molecule energy helps exams", "te_act": "విజ్ఞాన గణిత శాస్త్ర పదాలను తప్పుల్లేకుండా చదవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Academic Transition Words", "te": "వ్యాస అనుసంధాన పదాలు", "en_act": "however therefore furthermore connect paragraphs smoothly", "te_act": "అందువల్ల కాబట్టి తద్వారా అనే పదాలు వాక్యాలను కలుపుతాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Literary Idioms & Proverbs", "te": "సామెతలు & జాతీయాల పఠనం", "en_act": "traditional proverbs pack deep wisdom into short lines", "te_act": "తెలుగు సామెతలు అనుభవ సారాన్ని క్లుప్తంగా తెలియజేస్తాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Oratorical Cadence Practice", "te": "ఉపన్యాస వాక్చాతుర్య పదాలు", "en_act": "pausing smoothly at commas gives speech natural poise", "te_act": "విరామ చిహ్నాల వద్ద ఆగి స్పష్టంగా చదవడం చక్కని శైలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Precision Vocabulary Review", "te": "ఉన్నత స్థాయి పదజాల సమీక్ష", "en_act": "choosing exact words strengthens essays and discussions", "te_act": "సందర్భానికి తగిన ఖచ్చితమైన పదాలను ఎంచుకోవడం గొప్ప నైపుణ్యం"},

    # --- Science & Nature (విజ్ఞానం & ప్రకృతి) [24] ---
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Solar System & Eight Planets", "te": "సౌర కుటుంబం & ఎనిమిది గ్రహాలు", "en_act": "eight planets orbit calmly around our glowing sun", "te_act": "బుధుడు శుక్రుడు భూమి మొదలైన ఎనిమిది గ్రహాలు సూర్యుని చుట్టూ తిరుగుతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "The Water Cycle Journey", "te": "జలచక్రం సహజ ప్రయాణం", "en_act": "sunlight lifts ocean vapor into rain-bearing clouds", "te_act": "సూర్యవేడితో ఆవిరైన నీరు మేఘాలై తిరిగి వర్షంగా కురుస్తుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Photosynthesis in Green Leaves", "te": "ఆకులలో కిరణజన్య సంయోగక్రియ", "en_act": "chlorophyll uses sunlight water and carbon dioxide to make food", "te_act": "పచ్చని ఆకులు సూర్యరశ్మి సాయంతో ఆహారం మరియు ఆక్సిజన్ ఇస్తాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Seed Germination Wonders", "te": "విత్తన అంకురోత్పత్తి అద్భుతం", "en_act": "warm soil and gentle water awaken tiny sleeping roots", "te_act": "తడి మట్టి వెచ్చదనంతో చిన్న విత్తనం పచ్చని మొక్కగా మొలకెత్తుతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Honeybees & Pollination", "te": "తేనెటీగలు & పరాగసంపర్కం", "en_act": "visiting flowers helps fruits and crops grow bountifully", "te_act": "పూలపై వాలే తేనెటీగలు పంటల ఫలదీకరణకు ఎంతో సహాయపడతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Layers of Planet Earth", "te": "భూమి లోపలి పొరల నిర్మాణం", "en_act": "crust mantle and core form the rocky home beneath our feet", "te_act": "భూపటలం ప్రావారం భూకేంద్రం భూమి యొక్క ప్రధాన భాగాలు"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Rainbows & Light Dispersion", "te": "ఇంద్రధనుస్సు & కాంతి విక్షేపణం", "en_act": "sunbeams split through raindrops into seven vivid colors", "te_act": "వాన చినుకుల గుండా ప్రయాణించిన సూర్యకాంతి ఏడు రంగులుగా విడిపోతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Animal Homes & Habitats", "te": "జంతువుల సహజ నివాసాలు", "en_act": "forests burrows wetlands and reefs shelter distinct wildlife", "te_act": "అడవులు బొరియలు చిత్తడి నేలలు విభిన్న జీవరాశులకు ఆవాసాలు"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Magnets & Invisible Forces", "te": "అయస్కాంతాలు & ఆకర్షణ బలాలు", "en_act": "opposite poles attract while like poles gently push apart", "te_act": "అయస్కాంతానికి ఉత్తర దక్షిణ ధ్రువాలు ఇనుమును ఆకర్షిస్తాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Gravity Keeping Feet on Earth", "te": "భూమి గురుత్వాకర్షణ శక్తి", "en_act": "earth pulls thrown balls and falling leaves back gently", "te_act": "గురుత్వాకర్షణ శక్తి అన్ని వస్తువులను భూమి వైపుకు ఆకర్షిస్తుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Human Heart & Circulation", "te": "మానవ హృదయం & రక్త ప్రసరణ", "en_act": "a rhythmic muscle pumps oxygen-rich blood every second", "te_act": "గుండె విరామం లేకుండా శరీరమంతటా రక్తాన్ని ప్రసరింపజేస్తుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "States of Matter Around Us", "te": "పదార్థ స్థితులు: ఘన ద్రవ వాయు", "en_act": "ice liquid water and steam show three states cleanly", "te_act": "మంచు నీరు ఆవిరి అనేవి పదార్థం యొక్క మూడు రూపాలే"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Solar & Wind Clean Energy", "te": "సౌర & పవన పునరుత్పాదక శక్తి", "en_act": "panels and turbines capture clean power without smoke", "te_act": "సూర్యరశ్మి గాలి ద్వారా పొందే విద్యుత్ పర్యావరణానికి ఎంతో మేలు"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Composting & Soil Health", "te": "సేంద్రియ ఎరువు & నేల సారం", "en_act": "fallen leaves turn into rich humus feeding young saplings", "te_act": "ఎండు ఆకులు కుళ్ళి మొక్కలకు బలమైన సహజ ఎరువుగా మారతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Metamorphosis of Butterflies", "te": "సీతాకోకచిలుక జీవిత చక్రం", "en_act": "egg caterpillar chrysalis and winged butterfly unfold in order", "te_act": "గుడ్డు గొంగళిపురుగు కోశస్థ దశ దాటి అందమైన చిలుకగా ఎగురుతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "ISRO Space Missions & Rockets", "te": "ఇస్రో అంతరిక్ష నౌకలు & యాత్రలు", "en_act": "Indian scientists send satellites to study weather and moon", "te_act": "భారతీయ శాస్త్రవేత్తలు చంద్రయాన్ మంగళయాన్ ప్రయోగాలతో కీర్తి తెచ్చారు"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Sound Waves & Vibrations", "te": "ధ్వని తరంగాలు & కంపనాలు", "en_act": "plucked guitar strings vibrate air molecules to reach ears", "te_act": "వస్తువుల కంపనాల వల్లే ధ్వని పుట్టి మన చెవులకు చేరుతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Coral Reefs & Marine Life", "te": "పగడపు దిబ్బలు & సముద్ర జీవులు", "en_act": "underwater reefs shelter colorful fish and sea turtles", "te_act": "సముద్రపు అడుగున పగడపు దిబ్బలు వేలాది చేపలకు ఆశ్రయం ఇస్తాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Earth's Atmosphere Shield", "te": "వాతావరణ రక్షణ కవచం", "en_act": "ozone and air layers protect life from harsh rays", "te_act": "భూమి చుట్టూ ఉన్న వాయు పొరలు హానికర కిరణాల నుండి కాపాడతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Migratory Birds Navigation", "te": "వలస పక్షుల దిశా నిర్దేశం", "en_act": "seasonal birds cross oceans using stars and magnetic sense", "te_act": "శీతాకాలంలో వలస పక్షులు వేల కిలోమీటర్లు ప్రయాణించి సరస్సులకు వస్తాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Simple Machines & Levers", "te": "సరళ యంత్రాలు & కప్పీలు", "en_act": "ramps pulleys and levers make lifting heavy loads easy", "te_act": "వాలుతలం కప్పీ కత్తెర వంటి సరళ యంత్రాలు పనిని సులభం చేస్తాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Microscopes & Cell World", "te": "సూక్ష్మదర్శిని & కణ ప్రపంచం", "en_act": "glass lenses reveal living cells invisible to bare eyes", "te_act": "కంటికి కనిపించని సూక్ష్మ కణాలను సూక్ష్మదర్శిని స్పష్టంగా చూపుతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Wetlands & Groundwater Recharge", "te": "చెరువులు & భూగర్భ జల వృద్ధి", "en_act": "preserving village lakes keeps wells full through summer", "te_act": "చెరువులను రక్షించడం వల్ల వేసవిలోనూ బావులలో నీరు ఉంటుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Climate Stewardship Today", "te": "వాతావరణ సంరక్షణ బాధ్యత", "en_act": "planting trees and reducing waste cool our shared planet", "te_act": "మొక్కలు నాటడం ప్లాస్టిక్ తగ్గించడం భూమిని చల్లగా ఉంచుతాయి"},

    # --- Expanded Bilingual Seeds (+63 -> 203 total; coprime with 3 for clean 100-topic class slices) ---
    # +11 Lessons
    {"concept": "Lessons (పాఠాలు)", "en": "Morning Newspaper Reading Habit", "te": "ఉదయం వార్తాపత్రిక చదివే అలవాటు", "en_act": "reading news headlines builds general awareness daily", "te_act": "రోజూ వార్తలు చదవడం వల్ల ప్రపంచ విషయాలు తెలుస్తాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Bicycle Riding Safety Rules", "te": "సైకిల్ తొక్కేటప్పుడు భద్రతా నియమాలు", "en_act": "wearing helmets and hand signals keep riders safe", "te_act": "హెల్మెట్ ధరించి ఎడమవైపు నడపడం సైకిల్ ప్రయాణానికి రక్ష"},
    {"concept": "Lessons (పాఠాలు)", "en": "Listening Attentively in Class", "te": "తరగతి గదిలో శ్రద్ధగా వినడం", "en_act": "careful listening helps students ask thoughtful questions", "te_act": "గురువు చెప్పేది శ్రద్ధగా వింటే పాఠం సులభంగా అర్థమవుతుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Sharing Tiffin With Friends", "te": "స్నేహితులతో భోజనం పంచుకోవడం", "en_act": "sharing healthy snacks builds joyful school bonds", "te_act": "మిత్రులతో కలిసి పంచుకుని తినడం ప్రేమను పెంచుతుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Keeping Study Desk Organized", "te": "చదువుకునే బల్ల శుభ్రంగా ఉంచుకోవడం", "en_act": "neat notebooks help focus without distractions", "te_act": "పుస్తకాలు శుభ్రంగా సర్దుకుంటే చదువుపై ధ్యానం నిలుస్తుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Visiting a Botanical Garden", "te": "వృక్షశాస్త్ర ఉద్యానవన సందర్శన", "en_act": "labeled medicinal plants teach nature conservation", "te_act": "ఔషధ మొక్కలను చూడటం వల్ల ప్రకృతి విలువ తెలుస్తుంది"},
    {"concept": "Lessons (పాఠాలు)", "en": "Respecting Time With a Timetable", "te": "సమయపాలన & రోజువారీ ప్రణాళిక", "en_act": "balancing homework rest and play lowers stress", "te_act": "ఆటకు చదువుకు విడివిడి సమయం కేటాయించడం మంచి అలవాటు"},
    {"concept": "Lessons (పాఠాలు)", "en": "Flood Preparedness & Awareness", "te": "వరద జాగ్రత్తలు & విపత్తు అవగాహన", "en_act": "emergency kits and weather alerts protect families", "te_act": "వాతావరణ హెచ్చరికలు పాటించడం వల్ల ఆపద నుండి రక్షణ పొందవచ్చు"},
    {"concept": "Lessons (పాఠాలు)", "en": "Local Heritage Museum Tour", "te": "స్థానిక చారిత్రక మ్యూజియం యాత్ర", "en_act": "ancient coins and sculptures preserve living history", "te_act": "పురాతన శిల్పాలు నాణేలు మన పూర్వీకుల చరిత్రను చెబుతాయి"},
    {"concept": "Lessons (పాఠాలు)", "en": "Writing Thank-You Notes", "te": "కృతజ్ఞతా లేఖలు రాసే సంస్కారం", "en_act": "expressing gratitude brightens teachers and parents", "te_act": "సహాయం చేసినవారికి ధన్యవాదాలు చెప్పడం ఉత్తమ లక్షణం"},
    {"concept": "Lessons (పాఠాలు)", "en": "Speaking Politely in Every Situation", "te": "అందరితో మర్యాదగా మాట్లాడటం", "en_act": "gentle tone solves disagreements calmly anywhere", "te_act": "తియ్యని మర్యాదపూర్వక మాటలు ఎక్కడైనా గౌరవాన్నిస్తాయి"},

    # +11 Poems & Rhymes
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Golden Kite Above the Meadow", "te": "పచ్చిక బయలుపై బంగారు గాలిపటం", "en_act": "paper kites glide smoothly across crisp blue breezes", "te_act": "రంగుల గాలిపటం నీలి ఆకాశంలో హాయిగా ఎగురుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Tiny Dewdrops on Spiderwebs", "te": "సాలెగూడుపై చిన్ని మంచు బిందువులు", "en_act": "morning sunlight sparkles through silver dew pearls", "te_act": "ఉదయపు ఎండలో మంచు చుక్కలు ముత్యాల్లా మెరుస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Village Fair & Clay Toys", "te": "ఊరి జాతర & మట్టి బొమ్మలు", "en_act": "painted drums and whistles fill festive lanes with joy", "te_act": "జాతరలోని బొమ్మలు పిల్లల ముఖాల్లో నవ్వులు పూయిస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Moonlight on Quiet Pond", "te": "ప్రశాంత కొలనులో వెన్నెల", "en_act": "lotus petals rest calmly beneath silver moonbeams", "te_act": "తెల్లని వెన్నెల నీటి అలలపై అందంగా నాట్యం చేస్తుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Bells of the Temple Courtyard", "te": "ఆలయ ప్రాంగణంలోని గంటల నాదం", "en_act": "bronze chimes echo peace through dawn breezes", "te_act": "తెల్లవారుజామున గంటల ధ్వని మనసుకు ప్రశాంతతనిస్తుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Bamboo Grove Singing Rain", "te": "వెదురు తోటలో వాన పాట", "en_act": "slender green stalks sway gently to monsoon beats", "te_act": "పచ్చని వెదురు పొదలు వర్షపు చినుకులతో ఊగుతాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Little Squirrel on Mango Branch", "te": "మామిడి కొమ్మపై చిన్ని ఉడుత", "en_act": "bushy tail balances lightly between golden fruits", "te_act": "మూడు చారల ఉడుత కొమ్మలపై చురుకుగా పరుగెడుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Cloud Shapes Across Sunset", "te": "సూర్యాస్తమయ మేఘాల చిత్రాలు", "en_act": "pink and gold clouds turn into ships and castles", "te_act": "సాయంత్రపు మబ్బులు ఎర్రని బంగారు వర్ణాలతో మెరుస్తాయి"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Rhythm of the Potter's Clay", "te": "కుమ్మరి మట్టి గేయ లయ", "en_act": "patient hands shape soft earth into cooling vessels", "te_act": "చక్రం తిరిగేకొద్దీ మట్టి అందమైన రూపం దాల్చుతుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Steps Through Deccan Hills", "te": "దక్కన్ కొండల బాట గీతం", "en_act": "boulder trails overlook sunlit lakes and palms", "te_act": "పచ్చని కొండల మధ్య సూర్యోదయం ఎంతో రమణీయంగా ఉంటుంది"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Lantern Boats on Riverbank", "te": "నదీ తీరాన దీపాల పడవలు", "en_act": "glowing lamps float quietly like falling stars", "te_act": "నదిపై వెలిగే దీపాలు నక్షత్రాల్లా కనిపిస్తాయి"},

    # +10 Telugu Padyalu
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Peace of Mind", "te": "మనసులోని శాంతి పద్యం", "en_act": "contentment gives deeper joy than hoarded wealth", "te_act": "ఆశలకు అదుపు ఉన్నప్పుడే మనసుకు నిజమైన శాంతి దొరుకుతుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi Verse on Wise Guests", "te": "మంచివారి సాంగత్యం", "en_act": "keeping virtuous company elevates character naturally", "te_act": "సజ్జనుల సహవాసం మన ప్రవర్తనను ఉన్నతంగా తీర్చిదిద్దుతుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Bhaskara Verse on Humility", "te": "వినయ వివేక పద్యం", "en_act": "fruit-laden branches bow low while dry twigs stand stiff", "te_act": "పండ్లతో నిండిన చెట్టు కొమ్మలలా విద్యావంతులు వినయంగా వంగుతారు"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Dasarathi Verse on Gratitude", "te": "గురు భక్తి పద్యం", "en_act": "remembering teachers' lessons illuminates every path", "te_act": "విద్య నేర్పిన గురువులను గౌరవించడం మన సంప్రదాయం"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Kumara Verse on Gentle Help", "te": "పరోపకార పద్యం", "en_act": "trees clouds and rivers live wholly to help others", "te_act": "నదులు మేఘాలు చెట్లు పరోపకారం కోసమే జీవిస్తాయి"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Niti Verse on Truth & Trust", "te": "సత్య విశ్వాస పద్యం", "en_act": "keeping promises builds trust stronger than stone walls", "te_act": "ఇచ్చిన మాట నిలబెట్టుకోవడం మనిషికి గొప్ప కీర్తిని తెస్తుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana Verse on Steady Learning", "te": "సాధన శక్తి పద్యం", "en_act": "drops of rain slowly fill wide village ponds", "te_act": "చినుకు చినుకు కలిస్తేనే పెద్ద చెరువు నిండుతుంది"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Shataka Verse on Clean Habits", "te": "శుచి శుభ్రత పద్యం", "en_act": "pure thoughts and clean living nurture healthy families", "te_act": "శరీర శుభ్రతతో పాటు మనసు నిర్మలంగా ఉంచుకోవాలి"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Potana Verse on Compassion", "te": "భూతదయ పద్యం", "en_act": "showing kindness toward birds and beasts reflects wisdom", "te_act": "సమస్త జీవుల పట్ల దయ కలిగి ఉండటమే నిజమైన ధర్మం"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Telangana Verse on Courage", "te": "ధైర్య సాహస పద్యం", "en_act": "calm resolve turns obstacles into stepping stones", "te_act": "అడ్డంకులను చూసి భయపడకుండా ముందుకు సాగడమే విజయం"},

    # +10 Moral Stories
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Sparrow's Shared Grain", "te": "పిచుక పంచుకున్న ధాన్యం", "en_act": "sharing one handful during winter saved four nests", "te_act": "కష్టంలో ఉన్న తోటి పక్షులకు ఆహారం పంచడం వల్ల అందరూ బతికారు"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Bridge Built by Ants", "te": "చీమలు కట్టిన వంతెన", "en_act": "tiny ants linked together crossed a wide puddle safely", "te_act": "చిన్న చీమలన్నీ ఐకమత్యంతో కలిసి పెద్ద ప్రవాహాన్ని దాటాయి"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Boy Who Mended the Fence", "te": "కంచె బాగుచేసిన బాలుడు", "en_act": "fixing one loose plank early kept goats out of gardens", "te_act": "సమయానికి చేసిన చిన్న జాగ్రత్త పెద్ద నష్టాన్ని నివారించింది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Grateful Hedgehog", "te": "కృతజ్ఞత గల ముళ్ళపంది", "en_act": "removing a thorn earned a lifelong woodland helper", "te_act": "చేసిన ఉపకారాన్ని ఎప్పటికీ మరచిపోకుండా తిరిగి సహాయం చేసింది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Two Neighbors & The Well", "te": "ఇద్దరు పొరుగువారు & బావి", "en_act": "cleaning the shared well kept water pure for all", "te_act": "సమాజ వనరులను అందరూ కలిసి కాపాడుకుంటే ఎప్పటికీ లోటు ఉండదు"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Weaver's Golden Patience", "te": "నేతన్న ఓర్పు విజయం", "en_act": "untangling knotted silk patiently saved fine cloth", "te_act": "చిక్కుపడిన దారాన్ని కోపంతో తెంచకుండా ఓర్పుతో సరిచేశాడు"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Crane Who Learned to Wait", "te": "వేచి చూసిన కొంగ పాఠం", "en_act": "waiting calmly brought steadier rewards than rushing", "te_act": "తొందరపాటు కంటే నిదానమే ఎల్లప్పుడూ మేలు చేస్తుంది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Lost Compass in Pine Forest", "te": "అడవిలో దారి చూపిన దిక్సూచి", "en_act": "remembering north stars guided scouts smoothly home", "te_act": "సమయస్ఫూర్తి మరియు ప్రకృతి జ్ఞానం దారి తప్పకుండా కాపాడాయి"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Baker's Extra Loaf", "te": "రొట్టెల వ్యాపారి అదనపు రొట్టె", "en_act": "giving spare bread warmly inspired village generosity", "te_act": "దానం చేసే మంచి మనసు ఊరందరికీ ఆదర్శంగా నిలిచింది"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Silent Seed Beneath Snow", "te": "మంచు కింద నిద్రించిన విత్తనం", "en_act": "quiet patience through winter grows tall in spring", "te_act": "సరైన సమయం వచ్చేవరకు ఓర్పుతో శ్రమిస్తే తప్పక ఫలితం ఉంటుంది"},

    # +10 Word Difficulty Levels
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Blends: bl cl fl gl pl sl", "te": "సంయుక్త ధ్వనుల ప్రారంభ పదాలు", "en_act": "black clap flag glad plan slow blend crisp consonants", "te_act": "క్ల బ్ల ఫ్ల వంటి శబ్దాలను స్పష్టంగా విడివిడిగా పలకాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "R-Controlled Vowel Sounds", "te": "ఆర్-నియంత్రిత అచ్చు పదాలు", "en_act": "car bird star fern corn carry smooth r vowels", "te_act": "ఆంగ్ల పదాల్లో ఆర్ అక్షరంతో వచ్చే ధ్వని భేదాలను గుర్తించాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Synonyms & Rich Expressions", "te": "పర్యాయపదాలు & విస్తృత అర్థాలు", "en_act": "glad joyful cheerful happy add variety to writing", "te_act": "ఒకే అర్థాన్ని ఇచ్చే పలు తెలుగు పదాలను నేర్చుకోవడం మంచిది"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Telugu Pollu & Sunna Clarity", "te": "తెలుగు పొల్లు & సున్నా పదాలు", "en_act": "sunna sounds like andam chandam shape clear Telugu", "te_act": "నిండు సున్నా అరసున్నా పదాల్లో శబ్ద సౌందర్యం ఉంటుంది"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Plural & Singular Rules", "te": "ఏకవచనం & బహువచన రూపాలు", "en_act": "child children leaf leaves mouse mice follow patterns", "te_act": "పుస్తకం పుస్తకాలు చెట్టు చెట్లు వంటి రూపాలు గుర్తుంచుకోవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Punctuation Pause Markers", "te": "విరామ చిహ్నాల పఠన నియమాలు", "en_act": "commas question marks and exclamations guide expression", "te_act": "ప్రశ్నార్థకం ఆశ్చర్యార్థకం వద్ద స్వరాన్ని మార్చి చదవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Daily Idiomatic Phrases", "te": "రోజువారీ ఆంగ్ల జాతీయాలు", "en_act": "phrases like piece of cake brighten fluent speech", "te_act": "జాతీయాలను సందర్భోచితంగా వాడటం వల్ల భాష అందంగా ఉంటుంది"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Nature Descriptive Adjectives", "te": "ప్రకృతి వర్ణనాత్మక విశేషణాలు", "en_act": "crystal crisp verdant serene elevate descriptive prose", "te_act": "నిర్మలమైన పచ్చని సుందరమైన వంటి పదాలు వర్ణనకు బలం ఇస్తాయి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Historical & Civic Vocabulary", "te": "చారిత్రక & పౌర పరిభాషా పదాలు", "en_act": "constitution democracy heritage freedom build civic clarity", "te_act": "రాజ్యాంగం ప్రజాస్వామ్యం పౌర హక్కుల పదాలు స్పష్టంగా చదవాలి"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Root Stems & Antonym Pairs", "te": "మూల ధాతువులు & విలోమ పదాలు", "en_act": "visible invisible possible impossible shift smoothly with prefixes", "te_act": "న్యాయం అన్యాయం సత్యం అసత్యం వంటి విలోమ జతలు నేర్చుకోవాలి"},

    # +11 Science & Nature
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Cloud Types & Weather Forecasters", "te": "మేఘాల రకాలు & వాతావరణ అంచనా", "en_act": "cumulus cirrus and nimbus clouds signal changing skies", "te_act": "మేఘాల ఆకారాన్ని చూసి వర్షం గాలి మార్పులను అంచనా వేయవచ్చు"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Tides of Moon & Ocean", "te": "చంద్రుని ఆకర్షణ & సముద్రపు పోటుపాటులు", "en_act": "lunar gravity lifts coastal tides gently twice daily", "te_act": "చంద్రుని గురుత్వాకర్షణ వల్ల సముద్రపు నీరు పైకి కిందకు కదులుతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Rocks, Soil & Mineral Crystals", "te": "శిలలు, నేల రకాలు & ఖనిజాలు", "en_act": "granite basalt and red loam tell Earth's long history", "te_act": "ఎర్ర నేల నల్ల రేగడి భూమి వివిధ పంటలకు అనుకూలంగా ఉంటాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Medicinal Herbs of Kitchen", "te": "వంటింటి ఔషధ మొక్కలు: తులసి & అల్లం", "en_act": "tulsi ginger and turmeric naturally support wellness", "te_act": "తులసి పసుపు అల్లం మనకు ప్రకృతి ప్రసాదించిన సహజ ఔషధాలు"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Day, Night & Earth's Spin", "te": "భూభ్రమణం & రాత్రింబగళ్ళు", "en_act": "earth rotates smoothly on its axis every twenty-four hours", "te_act": "భూమి తన చుట్టూ తాను తిరగడం వల్లే పగలు రాత్రి ఏర్పడతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Seasonal Orbit & Monsoon Winds", "te": "భూపరిభ్రమణం & రుతుపవన గాలులు", "en_act": "tilted orbit gives India bright summers and welcome rains", "te_act": "సూర్యుని చుట్టూ భూమి తిరగడం వల్ల ఋతువులు మారుతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Static Electricity & Lightning", "te": "స్థిర విద్యుత్తు & మెరుపుల రహస్యం", "en_act": "cloud friction creates electric charges in storm skies", "te_act": "మేఘాల ఘర్షణ వల్ల ఆకాశంలో మెరుపులు ఉరుములు పుడతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Food Chains in Grasslands", "te": "గడ్డి మైదానాల ఆహార గొలుసు", "en_act": "plants herbivores and carnivores keep ecosystems balanced", "te_act": "ప్రకృతిలోని ప్రతి జీవి ఆహార గొలుసు ద్వారా సమతుల్యతను కాపాడుతుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Volcanoes & Hot Springs", "te": "అగ్నిపర్వతాలు & భూతాప శక్తి", "en_act": "deep underground heat warms water springs gently", "te_act": "భూమి లోపలి వేడి శక్తి సహజ వేడినీటి బుగ్గలను ఏర్పరుస్తుంది"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Rainwater Harvesting Pits", "te": "ఇంకుడు గుంతలు & వర్షపు నీటి నిల్వ", "en_act": "roof pipes recharge neighborhood wells cleanly every rain", "te_act": "వర్షపు నీటిని ఇంకుడు గుంతల్లోకి పంపితే భూగర్భ జలాలు పెరుగుతాయి"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Clean Air & Urban Trees", "te": "స్వచ్ఛమైన గాలి & నగర వృక్షాలు", "en_act": "roadside neem and peepal trees trap dust and cool streets", "te_act": "వేప రావి చెట్లు కాలుష్యాన్ని తగ్గించి స్వచ్ఛమైన ఆక్సిజన్ ఇస్తాయి"},
]

# 14 distinct per-class angle qualifiers so EVERY class's 80 topics are 100% uniquely named
_CLASS_ANGLE = {
    "Pre-Primary": ("First Steps:", "తొలి అడుగులు:"),
    "Nursery":     ("Little Explorer:", "చిన్నారి పాఠం:"),
    "LKG":         ("Picture Guide:", "బొమ్మల కథ:"),
    "UKG":         ("Word Builders:", "పద నిర్మాణం:"),
    "Class 1":     ("Starter Series:", "ప్రాథమిక పాఠం:"),
    "Class 2":     ("Junior Reader:", "సరళ పఠనం:"),
    "Class 3":     ("Skill Focus:", "నైపుణ్య పాఠం:"),
    "Class 4":     ("Discovery Lab:", "అన్వేషణ:"),
    "Class 5":     ("Fluency Track:", "ధారాళ పఠనం:"),
    "Class 6":     ("Foundation Module:", "పునాది పాఠం:"),
    "Class 7":     ("Heritage Series:", "వారసత్వ పాఠం:"),
    "Class 8":     ("Scholar Inquiry:", "విజ్ఞాన విశ్లేషణ:"),
    "Class 9":     ("Analytical Study:", "లోతైన అధ్యయనం:"),
    "Class 10":    ("Mastery Seminar:", "సంపూర్ణ నైపుణ్యం:"),
}


def is_young_learner_class(class_level: str) -> bool:
    return (class_level or "Class 4") in YOUNG_CLASSES


def _class_band(class_level: str) -> str:
    idx = ALL_CLASSES.index(class_level) if class_level in ALL_CLASSES else 7
    if idx <= 3:
        return "foundational"
    if idx <= 6:
        return "primary_early"
    if idx <= 8:
        return "primary_upper"
    if idx <= 11:
        return "middle"
    return "secondary"


def _target_wpm_for(class_level: str, language: str) -> int:
    idx = ALL_CLASSES.index(class_level) if class_level in ALL_CLASSES else 7
    return (12 + idx * 5) if language == "Telugu" else (18 + idx * 7)


def _difficulty_for_class_and_idx(band: str, idx: int) -> str:
    if band == "foundational":
        return "Easy" if idx < 80 else "Medium"
    if band == "primary_early":
        return "Easy" if idx < 45 else ("Medium" if idx < 85 else "Hard")
    if band == "primary_upper":
        return "Easy" if idx < 25 else ("Medium" if idx < 70 else "Hard")
    if band == "middle":
        return "Easy" if idx < 15 else ("Medium" if idx < 60 else "Hard")
    return "Medium" if idx < 40 else "Hard"


# =============================================================================
# NCF-FS 2022 EARLY YEARS READING BANKS (Pre-Primary, Nursery, LKG, UKG)
# Independent Telugu & English items (100 per language per class, 0 passages)
# =============================================================================

_PP_EN_WORDS = [
    ("Apple", "Fruit"), ("Ball", "Toy"), ("Cat", "Animal"), ("Dog", "Animal"), ("Egg", "Food"),
    ("Fish", "Animal"), ("Goat", "Animal"), ("Hat", "Wear"), ("Igloo", "Home"), ("Jug", "Object"),
    ("Kite", "Toy"), ("Lion", "Animal"), ("Moon", "Sky"), ("Nest", "Home"), ("Owl", "Bird"),
    ("Pen", "Study"), ("Queen", "Person"), ("Rose", "Flower"), ("Sun", "Sky"), ("Tree", "Nature"),
    ("Umbrella", "Object"), ("Van", "Travel"), ("Water", "Nature"), ("Xylophone", "Music"), ("Yak", "Animal"),
    ("Zebra", "Animal"), ("Ant", "Insect"), ("Bee", "Insect"), ("Cow", "Animal"), ("Duck", "Bird"),
    ("Ear", "Body"), ("Frog", "Animal"), ("Grapes", "Fruit"), ("Hand", "Body"), ("Ice", "Nature"),
    ("Jam", "Food"), ("Key", "Object"), ("Leaf", "Nature"), ("Milk", "Food"), ("Nose", "Body"),
    ("Orange", "Fruit"), ("Pig", "Animal"), ("Quilt", "Home"), ("Rain", "Weather"), ("Star", "Sky"),
    ("Tiger", "Animal"), ("Urn", "Object"), ("Vase", "Home"), ("Well", "Nature"), ("Box", "Object"),
    ("Boy", "Person"), ("Girl", "Person"), ("Mom", "Family"), ("Dad", "Family"), ("Baby", "Family"),
    ("Book", "Study"), ("Bag", "Study"), ("Bed", "Home"), ("Cup", "Home"), ("Door", "Home"),
    ("Eye", "Body"), ("Foot", "Body"), ("Grass", "Nature"), ("Hill", "Nature"), ("Ink", "Study"),
    ("Jar", "Home"), ("King", "Person"), ("Lamp", "Home"), ("Map", "Study"), ("Net", "Object"),
    ("Ox", "Animal"), ("Pot", "Home"), ("Rat", "Animal"), ("Ship", "Travel"), ("Tap", "Home"),
    ("Van", "Travel"), ("Web", "Nature"), ("Yam", "Food"), ("Zip", "Wear"), ("Bus", "Travel"),
    ("Car", "Travel"), ("Drum", "Music"), ("Fan", "Home"), ("Gate", "Home"), ("Hen", "Bird"),
    ("Jeep", "Travel"), ("Kangaroo", "Animal"), ("Lotus", "Flower"), ("Mango", "Fruit"), ("Nut", "Food"),
    ("Onion", "Food"), ("Pear", "Fruit"), ("Ring", "Wear"), ("Shoe", "Wear"), ("Top", "Toy"),
    ("Bell", "Object"), ("Cloud", "Sky"), ("Dew", "Nature"), ("Fire", "Nature"), ("Gold", "Color"),
]
# Ensure 100 unique English Pre-Primary words
_PP_EN_WORDS[75] = ("Train", "Travel")

_PP_TE_WORDS = [
    ("అమ్మ", "కుటుంబం"), ("నాన్న", "కుటుంబం"), ("ఆవు", "జంతువు"), ("ఇల్లు", "నివాసం"), ("ఈగ", "కీటకం"),
    ("ఉంగరం", "వస్తువు"), ("ఊయల", "ఆట"), ("ఎలుక", "జంతువు"), ("ఏనుగు", "జంతువు"), ("ఐస్", "ఆహారం"),
    ("ఒంటె", "జంతువు"), ("ఓడ", "ప్రయాణం"), ("ఔషధం", "ఆరోగ్యం"), ("కమలం", "పువ్వు"), ("ఖడ్గం", "వస్తువు"),
    ("గంట", "వస్తువు"), ("ఘటం", "వస్తువు"), ("చందమామ", "ఆకాశం"), ("ఛత్రి", "వస్తువు"), ("జడ", "రూపం"),
    ("ఝషం", "జలచరం"), ("టమాట", "కూరగాయ"), ("ఠాణా", "ప్రదేశం"), ("డబ్బా", "వస్తువు"), ("ఢంకా", "సంగీతం"),
    ("తబలా", "సంగీతం"), ("థైలి", "వస్తువు"), ("దండ", "పువ్వు"), ("ధనుస్సు", "వస్తువు"), ("నక్క", "జంతువు"),
    ("పలక", "చదువు"), ("ఫలం", "ఆహారం"), ("బంతి", "ఆట"), ("భవనం", "నివాసం"), ("మంచం", "ఇల్లు"),
    ("యంత్రం", "పరికరం"), ("రథం", "ప్రయాణం"), ("లడ్డు", "ఆహారం"), ("వంకాయ", "కూరగాయ"), ("శంఖం", "వస్తువు"),
    ("షట్కోణం", "ఆకారం"), ("సంచి", "చదువు"), ("హంస", "పక్షి"), ("తాళం", "వస్తువు"), ("క్షమ", "గుణం"),
    ("రంపం", "పనిముట్టు"), ("ఆకు", "ప్రకృతి"), ("పువ్వు", "ప్రకృతి"), ("చెట్టు", "ప్రకృతి"), ("నీరు", "ప్రకృతి"),
    ("గాలి", "ప్రకృతి"), ("సూర్యుడు", "ఆకాశం"), ("నక్షత్రం", "ఆకాశం"), ("మేఘం", "ఆకాశం"), ("వర్షం", "వాతావరణం"),
    ("పిల్లి", "జంతువు"), ("కుక్క", "జంతువు"), ("మేక", "జంతువు"), ("గుర్రం", "జంతువు"), ("సింహం", "జంతువు"),
    ("పులి", "జంతువు"), ("కోతి", "జంతువు"), ("నెమలి", "పక్షి"), ("చిలుక", "పక్షి"), ("కాకి", "పక్షి"),
    ("పిచుక", "పక్షి"), ("పావురం", "పక్షి"), ("కొంగ", "పక్షి"), ("చేప", "జలచరం"), ("కప్ప", "జలచరం"),
    ("మామిడి", "పండు"), ("అరటి", "పండు"), ("దానిమ్మ", "పండు"), ("జామ", "పండు"), ("ద్రాక్ష", "పండు"),
    ("పాలు", "ఆహారం"), ("అన్నం", "ఆహారం"), ("రొట్టె", "ఆహారం"), ("తేనె", "ఆహారం"), ("నేయి", "ఆహారం"),
    ("కన్ను", "శరీరం"), ("ముక్కు", "శరీరం"), ("చెవి", "శరీరం"), ("చేయి", "శరీరం"), ("కాలు", "శరీరం"),
    ("తల", "శరీరం"), ("నోరు", "శరీరం"), ("పుస్తకం", "చదువు"), ("కలం", "చదువు"), ("బడి", "చదువు"),
    ("బస్సు", "ప్రయాణం"), ("రైలు", "ప్రయాణం"), ("విమానం", "ప్రయాణం"), ("సైకిల్", "ప్రయాణం"), ("పడవ", "ప్రయాణం"),
    ("దీపం", "ఇల్లు"), ("తలుపు", "ఇల్లు"), ("కిటికీ", "ఇల్లు"), ("కుర్చీ", "ఇల్లు"), ("నవ్వు", "భావం"),
]

_NURSERY_EN = [
    "Red Ball", "Big Cat", "My Mother", "Blue Sky", "Warm Milk",
    "Green Tree", "Little Bird", "Sweet Mango", "Clean Hands", "Bright Sun",
    "Soft Pillow", "New Book", "Good Morning", "Happy Baby", "Tall Giraffe",
    "Small Ant", "White Duck", "Yellow Banana", "Fresh Water", "Cold Ice",
    "Round Moon", "Shiny Star", "Tiny Seed", "Cute Puppy", "Fast Train",
    "Red Apple", "Brown Bear", "Pink Flower", "Loud Drum", "Open Door",
    "My Father", "Dear Sister", "Kind Teacher", "School Bag", "Pencil Box",
    "Water Bottle", "Lunch Box", "School Swing", "Paper Boat", "Flying Kite",
    "Rainy Day", "Sunny Morning", "Cool Breeze", "Green Leaf", "Soft Grass",
    "Busy Bee", "Little Fish", "Baby Elephant", "Wise Owl", "Hopping Frog",
    "Sweet Honey", "Hot Soup", "Crisp Biscuit", "Ripe Orange", "Juicy Grapes",
    "Wooden Chair", "Clean Desk", "Sharp Pencil", "Blue Crayon", "Story Book",
    "Night Lamp", "Warm Blanket", "Bedtime Story", "Early Bird", "Morning Dew",
    "Blue Ocean", "High Hill", "Sandy Beach", "Mud Pot", "Clay Toy",
    "Silver Spoon", "Glass Cup", "Steel Plate", "Cotton Shirt", "Woolen Cap",
    "Brown Shoes", "White Socks", "School Bus", "Toy Car", "Red Bicycle",
    "Magic Wand", "Golden Bell", "Happy Smile", "Gentle Touch", "Helping Hand",
    "True Friend", "Quiet Room", "Neat Bed", "Fresh Air", "Clear Sky",
    "Spring Garden", "Lotus Pond", "Banyan Tree", "Coconut Palm", "Mango Grove",
    "Little Star", "Full Moon", "Soft Cloud", "Gentle Rain", "Rainbow Arch",
]

_NURSERY_TE = [
    "ఎర్ర బంతి", "పెద్ద ఇల్లు", "మంచి పండు", "తెల్ల ఆవు", "చిన్న పిల్లి",
    "పచ్చ ఆకు", "చల్లని నీరు", "కొత్త బడి", "నీలి ఆకాశం", "తీపి మామిడి",
    "అమ్మ ప్రేమ", "నాన్న చేయి", "తాతయ్య కథ", "అమ్మమ్మ పాట", "చిన్న పాప",
    "వేడి పాలు", "మెత్తని దిండు", "అందమైన పువ్వు", "పెద్ద ఏనుగు", "చిన్ని చేప",
    "ఎగిరే పక్షి", "పసుపు అరటి", "గుండ్రని చందమామ", "మెరిసే నక్షత్రం", "ఉదయపు సూర్యుడు",
    "చల్లని గాలి", "వాన చినుకు", "పచ్చని గడ్డి", "మర్రి చెట్టు", "కమలం పువ్వు",
    "కొత్త పుస్తకం", "నల్ల పలక", "బలపం ముక్క", "బడి సంచి", "నీళ్ళ సీసా",
    "రంగుల పెన్సిల్", "చిన్న గడియారం", "తెల్ల కాగితం", "కాగితపు పడవ", "గాలి పటం",
    "బంగారు గంట", "మట్టి కుండ", "వెండి గిన్నె", "పట్టు వస్త్రం", "కొత్త బట్టలు",
    "తియ్యని తేనె", "తాజా పెరుగు", "వేడి అన్నం", "మంచి నెయ్యి", "తాజా కాయ",
    "తెలివైన కాకి", "అందమైన నెమలి", "పచ్చని చిలుక", "చిన్న పిచుక", "తెల్ల పావురం",
    "పొడవైన నది", "ఎత్తైన కొండ", "విశాల సముద్రం", "పచ్చని తోట", "మామిడి తోట",
    "శుభ్రమైన చేతులు", "మంచి అలవాటు", "నిజాయితీ మాట", "నవ్వు ముఖం", "స్నేహ హస్తం",
    "ఉదయ ప్రార్థన", "రాత్రి వెన్నెల", "తెల్లని మేఘం", "ఇంద్రధనుస్సు రంగులు", "పండుగ దీపం",
    "రంగుల ముగ్గు", "పూల దండ", "తీపి లడ్డు", "కొబ్బరి కాయ", "తాజా దానిమ్మ",
    "అరటి ఆకు", "వేప చెట్టు", "తులసి మొక్క", "మల్లె పువ్వు", "గులాబీ మొగ్గ",
    "చిన్న కుందేలు", "వేగపు గుర్రం", "బలమైన సింహం", "అడవి జింక", "తేనె టీగ",
    "కంటి చూపు", "మధుర స్వరం", "సంగీత తబలా", "చిరు నవ్వు", "శుభోదయం మిత్రమా",
    "ఆట మైదానం", "ఊయల ఆట", "సరదా పాట", "కమ్మని కథ", "తెలుగు అక్షరం",
    "మంచి పాఠం", "గురువు మాట", "ఇంటి తోట", "వెలుగు దీపం", "పసుపు పూలు",
]

_LKG_EN = [
    "The red ball", "A big tree", "My little bag", "Two happy birds", "In the park",
    "A warm cup", "On the mat", "The bright sun", "A cute puppy", "My green book",
    "Under the tree", "A sweet mango", "Clean your hands", "Brush your teeth", "Drink pure water",
    "The blue sky", "A white duck", "Five yellow stars", "A tall giraffe", "My kind mother",
    "With my father", "At the school", "On a chair", "In a basket", "A paper boat",
    "The flying kite", "A gentle breeze", "Cool morning air", "Soft green grass", "A busy bee",
    "Little fish swim", "Birds build nests", "Frogs hop fast", "Cows eat grass", "Cats drink milk",
    "Open the door", "Close the window", "Read a book", "Sing a song", "Draw a flower",
    "A round moon", "In the night", "Rain on leaves", "A rainbow arch", "Bright morning light",
    "My red pencil", "A new eraser", "In my box", "On the table", "Near the gate",
    "A small ant", "The wise owl", "A brown bear", "Ten little fingers", "Two bright eyes",
    "Walk in line", "Share your toys", "Speak the truth", "Help your friend", "Love your family",
    "Fresh ripe fruits", "Hot rice bowl", "Sweet honey drop", "Cold ice cube", "Warm woolen cap",
    "My toy train", "A fast bus", "Red bicycle bell", "Blue ocean waves", "High green hill",
    "In the garden", "A pink rose", "White lotus bloom", "Tall coconut palm", "Shady banyan tree",
    "A clay pot", "The silver spoon", "Clean cotton shirt", "Pair of shoes", "A golden bell",
    "Before the meal", "After the game", "Every single day", "With a smile", "In the morning",
    "Look at stars", "Listen to music", "Count to ten", "Write your name", "Turn the page",
    "A happy child", "Safe at home", "Kind to animals", "Plant a seed", "Save clean water",
    "Play with friends", "Respect your elders", "Keep room neat", "Sleep on time", "Wake up early",
]

_LKG_TE = [
    "ఎర్ర బంతి ఆట", "పెద్ద మర్రి చెట్టు", "నా కొత్త పుస్తకం", "రెండు చిన్న పక్షులు", "తోటలో పూల చెట్లు",
    "వేడి పాల గిన్నె", "చాప మీద పాప", "ప్రకాశించే ఉదయ సూర్యుడు", "ముద్దుల కుక్క పిల్ల", "నా పచ్చని సంచి",
    "చెట్టు నీడ కింద", "తియ్యని మామిడి పండు", "శుభ్రంగా చేతులు కడుగు", "రోజూ పళ్ళు తోముకో", "స్వచ్ఛమైన నీరు తాగు",
    "నీలి రంగు ఆకాశం", "తెల్లని అందమైన బాతు", "మెరిసే ఐదు నక్షత్రాలు", "పొడవైన జిరాఫీ మెడ", "నా ప్రియమైన అమ్మ",
    "నాన్నతో కలిసి నడక", "మా అందమైన బడి", "కుర్చీ మీద కూర్చో", "బుట్టలో తాజా పండ్లు", "నీటిలో కాగితపు పడవ",
    "ఎగురుతున్న గాలి పటం", "చల్లని ఉదయపు గాలి", "మెత్తని పచ్చ గడ్డి", "పని చేసే తేనెటీగ", "చిన్న చేపల ఈత",
    "పక్షుల గూడు నిర్మాణం", "కప్పల గెంతుల ఆట", "ఆవు పచ్చని గడ్డి", "పిల్లి తాగే పాలు", "తలుపు మెల్లగా తీయి",
    "కిటికీ పక్కన కూర్చో", "మంచి కథ చదువు", "సరదా పాట పాడు", "అందమైన బొమ్మ గీయి", "రాత్రి వెన్నెల చందమామ",
    "ఆకులపై వాన చినుకులు", "ఏడు రంగుల ఇంద్రధనుస్సు", "ఉదయపు బంగారు కిరణాలు", "నా ఎర్రని పెన్సిల్", "కొత్త రబ్బరు ముక్క",
    "పెట్టెలో రంగు పెన్సిళ్ళు", "బల్ల మీద పుస్తకం", "ఇంటి ముందు గేటు", "చిన్న చీమల వరుస", "తెలివైన గుడ్లగూబ చూపు",
    "రెండు కళ్ళతో చూడు", "వరుసలో నిదానంగా నడువు", "మిత్రులతో ఆడుకో", "నిజం మాత్రమే చెప్పు", "పెద్దలకు సహాయం చేయి",
    "కుటుంబంతో సంతోషంగా ఉండు", "తాజా పండ్ల రసం", "వేడి అన్నం ముద్ద", "తియ్యని తేనె చుక్క", "చల్లని మట్టి కుండ",
    "నా ఆట రైలు", "వేగంగా వెళ్ళే బస్సు", "సైకిల్ గంట మోగింది", "సముద్రపు నీలి అలలు", "ఎత్తైన పచ్చని కొండ",
    "వాకిట్లో అందమైన ముగ్గు", "ఎర్రని గులాబీ పువ్వు", "తెల్లని కమలం విరిసింది", "పొడవైన కొబ్బరి చెట్టు", "తులసి మొక్క పూజ",
    "వెండి స్పూను గిన్నె", "శుభ్రమైన నూలు చొక్కా", "బంగారు గంట శబ్దం", "చేతులు శుభ్రంగా కడుగు", "ఆట తర్వాత విశ్రాంతి",
    "ప్రతి రోజు ఉదయం", "చిరునవ్వుతో పలుకరించు", "ఆకాశంలో తారలు చూడు", "మధురమైన సంగీతం విను", "పది వరకు లెక్కించు",
    "నీ పేరు రాయి", "పుస్తకం పేజీ తిప్పు", "సంతోషంగా ఉన్న పాప", "సురక్షితమైన మన ఇల్లు", "జంతువులపై దయ చూపు",
    "చిన్న విత్తనం నాటు", "నీటిని వృథా చేయకు", "స్నేహితులతో కలిసి ఉండు", "గురువులకు నమస్కారం చేయి", "గదిని శుభ్రంగా ఉంచు",
    "సమయానికి నిద్ర పో", "ఉదయాన్నే త్వరగా లే", "అమ్మ చేసిన లడ్డు", "తాతయ్య చెప్పిన నీతి", "తెలుగు పలక బలపం",
    "పాలు తాగే పాప", "ఆట పాటల బడి", "నీలి రంగు గొడుగు", "చల్లని మజ్జిగ గ్లాసు", "మంచి మిత్రుల స్నేహం",
]

_UKG_EN = [
    "The sun is bright.", "I play with my friends.", "My cat drinks warm milk.", "Birds fly in the sky.",
    "We go to school daily.", "This is my new book.", "The brown dog can run.", "I like sweet yellow mangoes.",
    "Look at the round moon.", "Rain falls on green leaves.", "She has a blue bag.", "He flies a paper kite.",
    "Little fish swim in water.", "A green frog hops fast.", "Trees give us cool shade.", "Wash your hands before meals.",
    "Brush your teeth every morning.", "Always speak kind words.", "Share your toys with friends.", "I read one page daily.",
    "My mother cooks healthy food.", "My father reads the newspaper.", "Grandmother tells a nice story.", "Grandfather walks in the park.",
    "The cow gives fresh milk.", "A hen lays white eggs.", "Bees make sweet golden honey.", "Ants walk in a line.",
    "We drink clean pure water.", "Plants need sunlight and water.", "The rose smells very sweet.", "Stars twinkle in the night.",
    "I pack my school bag.", "My teacher helps me learn.", "We sit neatly in class.", "I write with a pencil.",
    "The bell rings at nine.", "We sing our morning prayer.", "I love my small garden.", "Red tomatoes grow on plants.",
    "A rabbit has long ears.", "The elephant has a trunk.", "A duck swims in ponds.", "Owls stay awake at night.",
    "Peacocks dance in the rain.", "Clouds float across the sky.", "A rainbow has seven colors.", "We wear coats in winter.",
    "Cotton clothes keep us cool.", "Umbrellas protect us from rain.", "Look both ways before crossing.", "Red light says to stop.",
    "Green light says to go.", "Keep your room very clean.", "Put waste in the bin.", "Turn off the water tap.",
    "Save electricity every single day.", "I help elders at home.", "Say please and thank you.", "A smile makes everyone happy.",
    "We count from one to ten.", "Two plus two is four.", "A square has four sides.", "A triangle has three sides.",
    "Circles are round like wheels.", "Monday comes after Sunday.", "There are seven days weekly.", "January is the first month.",
    "We celebrate festivals with joy.", "Lights glow brightly on Diwali.", "Farmers grow food for us.", "Doctors care for sick people.",
    "Postmen bring letters to homes.", "Buses carry people across towns.", "Trains run on iron tracks.", "Boats sail on wide rivers.",
    "Airplanes fly high above clouds.", "I eat fresh fruits daily.", "Spinach keeps our body strong.", "Sleep early to wake fresh.",
    "Exercise keeps us fit daily.", "I draw pictures with crayons.", "Music makes our hearts glad.", "We listen quietly to stories.",
    "Books are our best friends.", "Learning new words is fun.", "I can spell my name.", "The little puppy wags tails.",
    "Butterflies sit on bright flowers.", "Squirrels climb up tall trees.", "A spider spins a web.", "Turtles carry shells on backs.",
    "The wind blows softly today.", "Snow falls on high mountains.", "Rivers flow down to seas.", "Every child can read well.",
    "Bees buzz near bright flowers.", "We keep our classroom tidy.", "The little bird sings sweetly.", "I love reading story books.",
]

_UKG_TE = [
    "సూర్యుడు ప్రకాశిస్తాడు.", "నేను బడికి వెళ్తాను.", "పిల్లి పాలు తాగుతుంది.", "పక్షులు ఆకాశంలో ఎగురుతాయి.",
    "రాము పుస్తకం చదువుతున్నాడు.", "ఆవు పచ్చని గడ్డి తింటుంది.", "చందమామ రాత్రి వెలుగుతుంది.", "చిలుక తియ్యని పండు తింటుంది.",
    "అమ్మ నాకు పాలు ఇచ్చింది.", "నాన్న కొత్త బంతి తెచ్చారు.", "తోటలో ఎర్రని గులాబీ పూసింది.", "పిల్లలు మైదానంలో ఆడుతున్నారు.",
    "వాన చినుకులు చల్లగా పడుతున్నాయి.", "చెట్లు మనకు చల్లని నీడనిస్తాయి.", "రోజూ శుభ్రంగా చేతులు కడుక్కోవాలి.", "పెద్దలకు ఎప్పుడూ గౌరవం ఇవ్వాలి.",
    "స్నేహితులతో కలిసి ఆడుకుందాం.", "మంచి మాటలు అందరికీ ఇష్టం.", "నదిలో నీరు స్వచ్ఛంగా ఉంది.", "పాప హాయిగా నవ్వుతోంది.",
    "మనం రోజూ తెలుగు చదువుదాం.", "ఉదయాన్నే పళ్ళు తోముకోవాలి.", "నా బడి సంచి నీలి రంగులో ఉంది.", "గురువుగారు మాకు పాఠం చెప్పారు.",
    "నెమలి వర్షంలో నాట్యం చేస్తుంది.", "తేనెటీగ పూల నుండి తేనె తెస్తుంది.", "చీమలు వరుసగా నడుస్తాయి.", "కప్ప నీటిలో ఈదుతుంది.",
    "కుందేలు వేగంగా గెంతుతుంది.", "ఏనుగుకు పొడవైన తొండం ఉంది.", "బాతు చెరువులో ఈదుతుంది.", "కాకి నల్లగా ఉంటుంది.",
    "మొక్కకు నీరు పోయాలి.", "సూర్యరశ్మి వల్ల మొక్కలు పెరుగుతాయి.", "విత్తనం నుండి మొక్క వస్తుంది.", "ఇంద్రధనుస్సులో ఏడు రంగులు ఉంటాయి.",
    "మేఘాలు ఆకాశంలో తేలుతాయి.", "రాత్రి వేళ నక్షత్రాలు మెరుస్తాయి.", "చల్లని గాలి హాయిగా వీస్తోంది.", "రహదారిపై జాగ్రత్తగా నడవాలి.",
    "ఎరుపు దీపం ఆగమని చెబుతుంది.", "ఆకుపచ్చ దీపం వెళ్ళమని చెబుతుంది.", "చెత్తను చెత్తబుట్టలో వేయాలి.", "నీటి కొళాయిని కట్టేయాలి.",
    "గదిని ఎప్పుడూ శుభ్రంగా ఉంచాలి.", "పుస్తకాలను జాగ్రత్తగా సర్దాలి.", "నేను పెన్సిల్‌తో రాస్తాను.", "పలక మీద అక్షరాలు దిద్దాను.",
    "అమ్మ చేసిన అన్నం రుచిగా ఉంది.", "తాజా పండ్లు ఆరోగ్యానికి మంచివి.", "రోజూ ఒక గ్లాసు పాలు తాగాలి.", "సమయానికి నిద్రపోవడం మంచి అలవాటు.",
    "ఉదయం త్వరగా నిద్ర లేవాలి.", "తాతయ్య రోజూ ఉదయం నడుస్తారు.", "అమ్మమ్మ మంచి నీతి కథ చెప్పింది.", "చెల్లి బొమ్మలతో ఆడుతోంది.",
    "అన్నయ్య సైకిల్ తొక్కుతున్నాడు.", "మా ఇంటి ముందు తులసి మొక్క ఉంది.", "పండుగ రోజు దీపాలు వెలిగిస్తాం.", "వాకిట్లో రంగురంగుల ముగ్గు వేశాము.",
    "రైతు పొలంలో పంట పండిస్తాడు.", "వైద్యుడు రోగులకు చికిత్స చేస్తాడు.", "బస్సులో ప్రయాణం సరదాగా ఉంటుంది.", "రైలు పట్టాలపై వేగంగా వెళ్తుంది.",
    "పడవ నదిపై తేలియాడుతుంది.", "విమానం మేఘాలపై ఎగురుతుంది.", "సముద్రపు అలలు ఒడ్డుకు వస్తాయి.", "కొండలపై నుండి జలపాతం దూకుతుంది.",
    "శీతాకాలంలో చలిగా ఉంటుంది.", "వేసవిలో ఎండ ఎక్కువగా ఉంటుంది.", "వర్షాకాలంలో గొడుగు వాడతాం.", "నూలు బట్టలు చల్లదనాన్ని ఇస్తాయి.",
    "ఆటలు ఆడటం వల్ల బలం వస్తుంది.", "సంగీతం వినడం మనసుకు హాయినిస్తుంది.", "బొమ్మలకు రంగులు వేయడం నాకు ఇష్టం.", "చిరునవ్వుతో అందరినీ పలకరించాలి.",
    "నిజం చెప్పడం గొప్ప గుణం.", "తోటివారికి సహాయం చేయాలి.", "జంతువులను ప్రేమతో చూడాలి.", "పక్షులకు గింజలు వేయాలి.",
    "వారానికి ఏడు రోజులు ఉంటాయి.", "ఆదివారం తర్వాత సోమవారం వస్తుంది.", "ఒక చేతికి ఐదు వేళ్ళు ఉంటాయి.", "త్రిభుజానికి మూడు భుజాలు ఉంటాయి.",
    "చతురస్రానికి నాలుగు భుజాలు ఉంటాయి.", "చక్రం గుండ్రంగా తిరుగుతుంది.", "నా పేరు స్పష్టంగా రాయగలను.", "కొత్త పదాలు నేర్చుకోవడం సరదాగా ఉంది.",
    "పుస్తకాలు మనకు మంచి మిత్రులు.", "రోజూ బిగ్గరగా చదవడం సాధన చేద్దాం.", "మంచి అలవాట్లు మనల్ని గొప్పవారిని చేస్తాయి.", "శుభ్రమైన పరిసరాలు ఆరోగ్యాన్ని ఇస్తాయి.",
    "చదువుతో పాటు ఆటలు కూడా ముఖ్యం.", "తెలుగు భాష ఎంతో మధురమైనది.", "అందరం కలిసి ఆనందంగా నేర్చుకుందాం.", "ప్రతి రోజూ కొత్త విషయం తెలుసుకుందాం.",
    "అమ్మ వండిన పాయసం చాలా రుచిగా ఉంది.", "చిన్న మొక్కలు పెద్ద చెట్లుగా పెరుగుతాయి.", "మంచి పుస్తకాలు మనకు విజ్ఞానాన్ని ఇస్తాయి.", "రోజూ సమయానికి బడికి వెళ్ళడం మంచిది.",
]


def _reading_mode_for(class_level: str) -> str:
    if class_level == "Pre-Primary":
        return "word_card"
    if class_level == "Nursery":
        return "word_pair"
    if class_level == "LKG":
        return "phrase"
    if class_level == "UKG":
        return "sentence"
    return "passage"


def _build_rich_passage(
    class_level: str,
    language: str,
    base_en: str,
    base_te: str,
    concept: str,
    en_act: str,
    te_act: str,
    topic_num: int = 0,
    diff_level: str = "",
) -> str:
    """
    Build class-appropriate reading text aligned to NCF-FS 2022 & SCERT progression:
      - Pre-Primary (word_card): 1-2 words
      - Nursery (word_pair): 2-word curated combinations
      - LKG (phrase): 2-4 word curated short phrases
      - UKG (sentence): curated simple 1-line sentences
      - Class 1-10: graded passages
    """
    idx_n = max(0, topic_num - 1)
    if class_level == "Pre-Primary":
        if language == "Telugu":
            return _PP_TE_WORDS[idx_n % len(_PP_TE_WORDS)][0]
        return _PP_EN_WORDS[idx_n % len(_PP_EN_WORDS)][0]

    if class_level == "Nursery":
        if language == "Telugu":
            return _NURSERY_TE[idx_n % len(_NURSERY_TE)]
        return _NURSERY_EN[idx_n % len(_NURSERY_EN)]

    if class_level == "LKG":
        if language == "Telugu":
            return _LKG_TE[idx_n % len(_LKG_TE)]
        return _LKG_EN[idx_n % len(_LKG_EN)]

    if class_level == "UKG":
        if language == "Telugu":
            return _UKG_TE[idx_n % len(_UKG_TE)]
        return _UKG_EN[idx_n % len(_UKG_EN)]

    cls_idx = ALL_CLASSES.index(class_level) if class_level in ALL_CLASSES else 4
    if language == "Telugu":
        _te_cls_map = {
            "Class 1": "1వ తరగతి", "Class 2": "2వ తరగతి", "Class 3": "3వ తరగతి",
            "Class 4": "4వ తరగతి", "Class 5": "5వ తరగతి", "Class 6": "6వ తరగతి",
            "Class 7": "7వ తరగతి", "Class 8": "8వ తరగతి", "Class 9": "9వ తరగతి", "Class 10": "10వ తరగతి",
        }
        te_cls = _te_cls_map.get(class_level, class_level)
        if base_te in _REAL_TELUGU_PADYALU and cls_idx >= 5:
            base_body = f"{_REAL_TELUGU_PADYALU[base_te]} తాత్పర్యం: {te_act}."
        else:
            base_body = f"{base_te}. {te_act}."

        if cls_idx == 4:  # Class 1 (~15-30 words)
            return f"{base_body} మనం ఈ చిన్న పాఠాన్ని స్పష్టంగా చదువుదాం. ప్రతి పదాన్ని నిదానంగా పలకండి."
        if cls_idx == 5:  # Class 2 (~30-55 words)
            return (
                f"{base_body} {te_cls} విద్యార్థులు దీనిని ఆసక్తిగా నేర్చుకుంటారు. "
                f"మన చుట్టూ ఉన్న ప్రకృతిని మరియు మంచి అలవాట్లను గమనించడం ద్వారా కొత్త పదాలు సులభంగా గుర్తుంటాయి. "
                f"రోజూ బిగ్గరగా చదివితే ఉచ్చారణ స్పష్టంగా వస్తుంది."
            )
        if cls_idx == 6:  # Class 3 (~55-95 words)
            return (
                f"{base_body} {te_cls} స్థాయిలో చదువుతున్న పిల్లలు ఈ అంశాన్ని రోజువారీ జీవితంతో పోల్చి చూడాలి. "
                f"సమాజంలో సాంప్రదాయ విలువలతో పాటు సౌరశక్తి, స్వచ్ఛమైన నీరు మరియు ఆధునిక విజ్ఞానం వంటి కొత్త విషయాలను కూడా తెలుసుకోవాలి. "
                f"ప్రతి వాక్యాన్ని అర్థం చేసుకుంటూ నిరంతరం సాధన చేయడం వల్ల పఠన వేగం మరియు ఆత్మవిశ్వాసం పెరుగుతాయి. "
                f"చిన్న ప్రశ్నలకు సమాధానాలు ఆలోచించి చెప్పడం మంచి అలవాటు."
            )
        if cls_idx in (7, 8):  # Classes 4-5 (~85-145 words)
            return (
                f"{te_cls} పాఠ్యాంశంలో '{base_te}' ఒక ముఖ్యమైన అంశం. {te_act}. "
                f"మన భారతీయ సంస్కృతిలోని మంచి కథలు, పద్యాలతో పాటు అంతరిక్ష పరిశోధన, పర్యావరణ పరిరక్షణ మరియు డిజిటల్ భద్రత గురించి అవగాహన పెంచుకోవాలి. "
                f"పుస్తకాలు చదివేటప్పుడు కొత్త పదాల అర్థాలను గమనించి, వాటిని సరైన సందర్భంలో ఉపయోగించడం నేర్చుకోవాలి. "
                f"విరామ చిహ్నాలైన కామా, పుల్‌స్టాప్ వద్ద తగినంత విరామం ఇస్తూ చదివితే వినేవారికి భావం స్పష్టంగా చేరుతుంది. "
                f"పాఠం పూర్తయిన తర్వాత ముఖ్యమైన సారాంశాన్ని మీ సొంత మాటల్లో చెప్పడానికి ప్రయత్నించండి. "
                f"నిరంతర అభ్యాసం ద్వారా మీరు మంచి పాఠకులుగా ఎదుగుతారు."
            )
        if cls_idx in (9, 10, 11):  # Classes 6-8 (~135-205 words)
            return (
                f"{te_cls} స్థాయిలో '{base_te}' అంశాన్ని లోతుగా అధ్యయనం చేయడం ద్వారా విద్యార్థుల ఆలోచనా శక్తి వికసిస్తుంది. {te_act}. "
                f"పాఠశాల విద్యలో ప్రాచీన తెలుగు సాహిత్యంలోని నీతి పద్యాలతో పాటు కృత్రిమ మేధస్సు, పునరుత్పాదక శక్తి మరియు ఆర్థిక క్రమశిక్షణ వంటి సమకాలీన అంశాలను సమన్వయం చేసుకోవాలి. "
                f"ఒక విషయాన్ని చదివేటప్పుడు కేవలం పదాలను పలకడమే కాకుండా, రచయిత ఉద్దేశాన్ని మరియు అందులోని తర్కాన్ని గుర్తించగలగాలి. "
                f"సందర్భానుసారంగా పర్యాయపదాలు, వ్యతిరేక పదాలను పరిశీలించడం వల్ల భాషా పటిమ బలపడుతుంది. "
                f"సమూహ చర్చల్లో పాల్గొనడం, ప్రశ్నలు అడగడం మరియు చదివిన సమాచారాన్ని సంక్షిప్తంగా రాయడం ద్వారా విశ్లేషణాత్మక నైపుణ్యాలు మెరుగుపడతాయి. "
                f"క్రమం తప్పని పఠనం వల్ల ఏ విషయాన్నైనా సులభంగా అర్థం చేసుకునే సామర్థ్యం లభిస్తుంది. "
                f"విద్యార్థులు రోజూ కనీసం ఇరవై నిమిషాలు నాణ్యమైన తెలుగు సాహిత్యాన్ని చదవాలి."
            )
        # Classes 9-10 (~195-285 words)
        return (
            f"'{base_te}' అనే అంశం {te_cls} విద్యార్థుల విశ్లేషణాత్మక మరియు విమర్శనాత్మక పఠన నైపుణ్యాలకు చక్కని పునాది. {te_act}. "
            f"బోర్డు పరీక్షల దృష్ట్యా అపరిచిత గద్యభాగాలను వేగంగా చదివి, వాటిలోని అంతరార్థాన్ని త్వరగా గ్రహించడం అత్యంత కీలకం. "
            f"సాంప్రదాయ విజ్ఞానంతో పాటు ఆధునిక శాస్త్ర సాంకేతిక పరిణామాలు, వాతావరణ మార్పులు మరియు పౌర బాధ్యతల గురించి లోతైన అవగాహన అవసరం. "
            f"ఒక గద్యంలో ఉన్న ప్రధాన ఆలోచనను, దానికి సహకరించే ఉదాహరణలను వేరు చేసి చూడగలగడం ఉన్నత స్థాయి పాఠకుడి లక్షణం. "
            f"పదజాలంలోని సూక్ష్మ భేదాలను, సంధి సమాసాల ప్రయోగాన్ని మరియు వాక్య నిర్మాణ శైలిని గమనించడం ద్వారా రచనా శైలి కూడా మెరుగుపడుతుంది. "
            f"పట్టికలు, గ్రాఫ్‌ల రూపంలో ఇచ్చిన సమాచారాన్ని మాటల్లోకి మార్చడం మరియు పెద్ద వ్యాసాలను సంగ్రహించడం వంటి అభ్యాసాలు పోటీ పరీక్షలలోనూ ఉపయోగపడతాయి. "
            f"ప్రతిరోజూ శ్రద్ధగా, స్పష్టమైన ఉచ్చారణతో మరియు స్వరభేదంతో చదవడం వల్ల ప్రసంగ నైపుణ్యం మరియు నాయకత్వ లక్షణాలు అలవడతాయి. "
            f"జ్ఞానార్జనకు పఠనమే అత్యుత్తమ మార్గమని గుర్తుంచుకోండి."
        )

    # English Classes 1-10
    if cls_idx == 4:  # Class 1 (~15-30 words)
        return (
            f"Today we read about {base_en}. In our daily life, {en_act}. "
            f"Read each short word slowly and clearly with your teacher."
        )
    if cls_idx == 5:  # Class 2 (~30-55 words)
        return (
            f"{base_en} is an interesting lesson for {class_level} readers. "
            f"When we observe carefully, we see that {en_act}. "
            f"Reading aloud every morning helps us pronounce new words smoothly, build a strong vocabulary, and answer simple questions about the story with confidence."
        )
    if cls_idx == 6:  # Class 3 (~55-95 words)
        return (
            f"Exploring {base_en} helps {class_level} students connect reading fluency with real-world curiosity. "
            f"In everyday life, {en_act}. Alongside traditional stories and values, young learners also discover modern themes like solar energy, clean water conservation, and space science. "
            f"Reading at a steady, natural pace—aiming for clear pronunciation and smooth phrasing—builds lifelong confidence. "
            f"After finishing this passage, try explaining the main idea in two simple sentences of your own."
        )
    if cls_idx in (7, 8):  # Classes 4-5 (~85-145 words)
        return (
            f"{base_en} is a meaningful topic for {class_level} learners building strong reading comprehension. "
            f"Specifically, {en_act}. Great readers do more than recognize letters; they notice how each sentence connects to the central theme. "
            f"By combining classic moral wisdom with modern topics such as ISRO space missions, wildlife protection, and safe digital habits, students expand both knowledge and vocabulary. "
            f"Pay attention to commas and full stops so your voice rises and pauses naturally. "
            f"Whenever you meet an unfamiliar word, read the surrounding words to infer its meaning before checking the glossary. "
            f"Consistent daily read-aloud practice transforms hesitant reading into fluent expression."
        )
    if cls_idx in (9, 10, 11):  # Classes 6-8 (~135-205 words)
        return (
            f"Studying {base_en} at the {class_level} level strengthens both analytical reading and structured communication. "
            f"Across daily life and science, {en_act}. At the upper-primary stage, learners transition from literal fact-finding to inferential thinking—asking why events happen and how evidence supports a claim. "
            f"Connecting timeless cultural heritage with contemporary developments like artificial intelligence basics, renewable energy, and financial literacy makes every reading session relevant for today's world. "
            f"Notice how topic sentences introduce an argument while supporting details provide concrete proof. "
            f"As you read aloud, maintain clear articulation around multi-syllable terms and vary your tone to match the author's purpose. "
            f"Summarizing paragraphs in your own words and comparing contrasting viewpoints prepares you for confident classroom discussions and academic writing."
        )
    # Classes 9-10 (~195-285 words)
    return (
        f"Examining {base_en} challenges {class_level} scholars to combine fluent oral delivery with rigorous critical comprehension. "
        f"In both foundational principles and modern society, {en_act}. At the secondary stage, students regularly encounter unseen prose, persuasive speeches, and cross-disciplinary texts where precision matters. "
        f"Effective readers identify the writer's central thesis, distinguish verified evidence from personal opinion, and interpret subtle shifts in tone or vocabulary. "
        f"Linking traditional ethical insights with global innovations—such as climate resilience, clean technology, and responsible computing—deepens critical perspective across subjects. "
        f"Pay close attention to transitional phrases, cause-and-effect clauses, and technical terminology, pausing deliberately at punctuation boundaries so complex ideas remain crystal clear to listeners. "
        f"Practising structured sight-reading on unfamiliar passages also sharpens information-transfer skills, enabling you to synthesize charts, reports, and long essays accurately under examination conditions. "
        f"Regular, disciplined reading builds the intellectual clarity and articulate voice needed for higher education and leadership."
    )


def _build_passage_text(class_level: str, language: str, title: str, concept: str, diff: str) -> str:
    """Backward-compatible helper for adaptive engine callers."""
    clean_t = title.split(": ", 1)[-1]
    for item in _THEME_BANK:
        if item["en"] == clean_t or item["te"] == clean_t:
            return _build_rich_passage(
                class_level, language, item["en"], item["te"], concept, item["en_act"], item["te_act"], topic_num=1
            )
    return _build_rich_passage(
        class_level,
        language,
        clean_t,
        clean_t,
        concept,
        f"careful reading of {clean_t.lower()} builds knowledge",
        f"{clean_t} గురించి చదవడం వల్ల మన జ్ఞానం వికసిస్తుంది",
        topic_num=1,
    )


@lru_cache(maxsize=32)
def _load_curated_class_json(cls: str, lang: str) -> Optional[List[Dict[str, Any]]]:
    """Load curated non-boilerplate passages from data/reading_topics_c1_c3/ when available."""
    import json
    import os
    fn_map = {
        ("Class 1", "English"): "c1_en_100.json",
        ("Class 1", "Telugu"): "c1_te_100.json",
        ("Class 2", "English"): "c2_en_100.json",
        ("Class 2", "Telugu"): "c2_te_100.json",
        ("Class 3", "English"): "c3_en_100.json",
        ("Class 3", "Telugu"): "c3_te_100.json",
    }
    fname = fn_map.get((cls, lang))
    if not fname:
        return None
    fpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "reading_topics_c1_c3", fname)
    if not os.path.exists(fpath):
        return None
    try:
        with open(fpath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) and len(data) == 100 else None
    except Exception:
        return None


@lru_cache(maxsize=32)
def _cached_class_topics(cls: str, lang: str) -> Tuple[Dict[str, Any], ...]:
    cls_idx = ALL_CLASSES.index(cls)
    wpm = _target_wpm_for(cls, lang)
    band = _class_band(cls)
    en_prefix, te_prefix = _CLASS_ANGLE[cls]
    rmode = _reading_mode_for(cls)

    curated_rows = _load_curated_class_json(cls, lang)
    if curated_rows is not None:
        out: List[Dict[str, Any]] = []
        for idx, row in enumerate(curated_rows):
            c_name = row.get("concept", "Lessons (పాఠాలు)")
            out.append(
                {
                    "topic_id": row.get("topic_id") or f"{cls.lower().replace(' ', '_')}_{lang.lower()}_{idx+1:03d}",
                    "topic_num": int(row.get("topic_num") or (idx + 1)),
                    "title": row.get("title", ""),
                    "subtitle": row.get("theme_category") or f"{cls} ({lang})",
                    "concept": c_name,
                    "icon": CONCEPT_ICONS.get(c_name, "📘"),
                    "difficulty_level": row.get("difficulty_level", _difficulty_for_class_and_idx(band, idx)),
                    "class_level": cls,
                    "language": lang,
                    "reading_mode": rmode,
                    "target_wpm": wpm,
                    "reference_text": row.get("reference_text", ""),
                    "comprehension_question": row.get("comprehension_question", ""),
                    "source": row.get("source_reference") or "AksharaMitra Curated Library",
                }
            )
        return tuple(out)

    items: List[Dict[str, Any]] = []
    n_bank = len(_THEME_BANK)
    start_offset = (cls_idx * 17) % n_bank

    for local_i in range(100):
        seed = _THEME_BANK[(start_offset + local_i * 3) % n_bank]
        c_name = seed["concept"]
        d_lvl = _difficulty_for_class_and_idx(band, local_i)

        if cls in ("Pre-Primary", "Nursery", "LKG", "UKG"):
            ref_txt = _build_rich_passage(
                cls, lang, seed["en"], seed["te"], c_name, seed["en_act"], seed["te_act"],
                topic_num=local_i + 1, diff_level=d_lvl,
            )
            if cls == "Pre-Primary":
                title = f"{te_prefix} {ref_txt}" if lang == "Telugu" else f"{en_prefix} {ref_txt}"
                alt_title = _PP_EN_WORDS[local_i % len(_PP_EN_WORDS)][1] if lang == "English" else _PP_TE_WORDS[local_i % len(_PP_TE_WORDS)][1]
            else:
                title = f"{te_prefix} #{local_i+1} {ref_txt}" if lang == "Telugu" else f"{en_prefix} #{local_i+1} {ref_txt}"
                alt_title = f"NCF-FS {cls} ({rmode.replace('_', ' ').title()})"
        else:
            en_unique = f"{en_prefix} {seed['en']}"
            te_unique = f"{te_prefix} {seed['te']}"
            title = te_unique if lang == "Telugu" else en_unique
            alt_title = en_unique if lang == "Telugu" else te_unique
            ref_txt = _build_rich_passage(
                cls, lang, seed["en"], seed["te"], c_name, seed["en_act"], seed["te_act"],
                topic_num=local_i + 1, diff_level=d_lvl,
            )

        items.append(
            {
                "topic_id": f"{cls.lower().replace(' ', '_').replace('-', '_')}_{lang.lower()}_{local_i+1:03d}",
                "topic_num": local_i + 1,
                "title": title,
                "subtitle": alt_title,
                "concept": c_name,
                "icon": CONCEPT_ICONS.get(c_name, "📘"),
                "difficulty_level": d_lvl,
                "class_level": cls,
                "language": lang,
                "reading_mode": rmode,
                "target_wpm": wpm,
                "reference_text": ref_txt,
                "source": "AksharaMitra NCF-FS & SCERT Graded Library",
            }
        )
    return tuple(items)


def get_topics_for_class(
    class_level: str = "Class 4",
    language: str = "English",
    concept: str = "All",
    difficulty: str = "All",
) -> List[Dict[str, Any]]:
    """
    Return 100 topics per language (200 bilingual items per class).
    14 classes x 100 topics x 2 languages = 2,800 items scaled by NCF-FS 2022 progression.
    """
    cls = class_level if class_level in ALL_CLASSES else "Class 4"
    lang = "Telugu" if language == "Telugu" else "English"
    base_list = _cached_class_topics(cls, lang)
    out: List[Dict[str, Any]] = []
    for item in base_list:
        if concept != "All" and item["concept"] != concept:
            continue
        if difficulty != "All" and item["difficulty_level"] != difficulty:
            continue
        out.append(dict(item))
    return out


def get_all_topics(
    language: str = "English",
    concept: str = "All",
    difficulty: str = "All",
) -> List[Dict[str, Any]]:
    """Return all 1,400 topics per language (2,800 bilingual total) across all 14 classes."""
    all_items: List[Dict[str, Any]] = []
    for cls in ALL_CLASSES:
        all_items.extend(get_topics_for_class(cls, language=language, concept=concept, difficulty=difficulty))
    return all_items


def smart_search_topics_or_llm(
    query: str,
    class_level: str = "Class 4",
    language: str = "English",
    force_llm: bool = False,
) -> Dict[str, Any]:
    """
    Dual-Mode Topic Search:
      1. Instant search across all 2,800 topics prioritizing the selected class.
      2. Gemini / Groq LLM generation via `llm_client.call_llm` when no match or `force_llm=True`.
    """
    q = (query or "").strip()
    if not q:
        return {"query": "", "mode": "empty", "library_hits": [], "llm_passage": None}

    q_low = q.lower()
    cls = class_level if class_level in ALL_CLASSES else "Class 4"
    lang = "Telugu" if language == "Telugu" else "English"

    all_hits: List[Dict[str, Any]] = []
    if not force_llm:
        for scan_cls in [cls] + [c for c in ALL_CLASSES if c != cls]:
            for item in get_topics_for_class(scan_cls, lang):
                hay = f"{item['title']} {item['subtitle']} {item['concept']} {item['reference_text']}".lower()
                if q_low in hay:
                    all_hits.append(item)
                    if len(all_hits) >= 40:
                        break
            if len(all_hits) >= 40:
                break

    if all_hits and not force_llm:
        return {
            "query": q,
            "mode": "library_match",
            "library_hits": all_hits,
            "llm_passage": None,
        }

    cls_idx = ALL_CLASSES.index(cls) if cls in ALL_CLASSES else 7
    sent_count = 1 if cls_idx <= 3 else (3 if cls_idx <= 5 else (4 if cls_idx <= 8 else 5))
    llm_text = ""
    llm_title = q.title()
    provider_label = "Adaptive Local Template"
    try:
        from llm_client import call_llm, clean_json_response
        prompt = (
            f"Write an age-appropriate {lang} reading item about '{q}' for {cls} students. "
            f"Use {sent_count} clear sentence(s) suitable for reading aloud. "
            f"Return JSON only: {{\"title\": \"...\", \"passage\": \"...\"}}"
        )
        raw = call_llm(
            prompt=prompt,
            system_prompt="You are a bilingual Telugu and English children's reading educator. Output valid JSON only.",
            max_tokens=450,
            temperature=0.4,
            json_mode=True,
        )
        parsed = clean_json_response(raw) if raw else {}
        llm_text = str(parsed.get("passage") or "").strip()
        llm_title = str(parsed.get("title") or q.title()).strip()
        if llm_text:
            provider_label = "AI Generated (LLM)"
    except Exception:
        pass

    if not llm_text:
        llm_text = _build_passage_text(cls, lang, llm_title, "Lessons (పాఠాలు)", "Medium")

    return {
        "query": q,
        "mode": "llm_generated",
        "library_hits": all_hits,
        "llm_passage": {
            "topic_id": f"llm_{cls.lower().replace(' ', '_')}_{abs(hash(q)) % 100000}",
            "topic_num": 0,
            "title": llm_title,
            "subtitle": f"Custom {cls} Item",
            "concept": "Lessons (పాఠాలు)",
            "icon": "✨",
            "difficulty_level": "Adaptive",
            "class_level": cls,
            "language": lang,
            "reading_mode": _reading_mode_for(cls),
            "target_wpm": _target_wpm_for(cls, lang),
            "reference_text": llm_text,
            "source": provider_label,
        },
    }
