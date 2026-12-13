"""
AksharaMitra (అక్షరమిత్ర) – 1,120+ Distinct Class-Wise Reading Catalog
=========================================================================
Provides:
  - 80 unique named topics per class across all 14 classes (Pre-Primary to Class 10)
    = 1,120 completely distinct topics (0 duplicate titles across classes) in BOTH Telugu and English.
  - Organized cleanly across the 6 AksharaMitra Reading Concepts:
      * Lessons (పాఠాలు)
      * Poems & Rhymes (గేయాలు)
      * Telugu Padyalu (తెలుగు పద్యాలు)
      * Moral Stories (నీతి కథలు)
      * Word Difficulty Levels (పద స్థాయిలు)
      * Science & Nature (విజ్ఞానం & ప్రకృతి)
  - Dual-Mode Search:
      1. Instant search across all 1,120 built-in topics.
      2. Gemini / Groq LLM fallback via `llm_client.call_llm` for custom topics.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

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
        return "Easy" if idx < 64 else "Medium"
    if band == "primary_early":
        return "Easy" if idx < 35 else ("Medium" if idx < 70 else "Hard")
    if band == "primary_upper":
        return "Easy" if idx < 20 else ("Medium" if idx < 60 else "Hard")
    if band == "middle":
        return "Easy" if idx < 12 else ("Medium" if idx < 50 else "Hard")
    return "Medium" if idx < 35 else "Hard"


def _build_rich_passage(
    class_level: str,
    language: str,
    base_en: str,
    base_te: str,
    concept: str,
    en_act: str,
    te_act: str,
) -> str:
    band = _class_band(class_level)
    if language == "Telugu":
        if base_te in _REAL_TELUGU_PADYALU:
            verse = _REAL_TELUGU_PADYALU[base_te]
            if band in ("foundational", "primary_early"):
                return f"{verse} భావం: {te_act}. ప్రతిరోజూ స్పష్టంగా చదువుదాం."
            return f"{verse} తాత్పర్యం ({class_level}): {te_act}. ఈ పద్యంలోని విలువలు మన జీవితానికి దారిదీపం."
        if band == "foundational":
            return f"{base_te}. {te_act}. చిన్న పదాలు స్పష్టంగా పలుకుదాం."
        if band == "primary_early":
            return (
                f"{base_te} గురించి నేర్చుకుందాం. {te_act}. "
                f"రోజూ చదవడం వల్ల మన తెలుగు పఠనం అందంగా మెరుగుపడుతుంది."
            )
        if band == "primary_upper":
            return (
                f"{base_te} అనే అంశం {class_level} విద్యార్థులకు ఎంతో ఉపయుక్తమైనది. "
                f"ప్రధానంగా {te_act}. "
                f"సరైన ఉచ్చారణతో వాక్యాలను కలిపి చదివితే భావం త్వరగా అర్థమవుతుంది."
            )
        if band == "middle":
            return (
                f"{class_level} స్థాయిలో '{base_te}' అంశాన్ని పరిశీలిస్తే ముఖ్యమైన విషయం స్పష్టమవుతుంది. "
                f"{te_act}. "
                f"విరామ చిహ్నాలను గమనిస్తూ ధారాళంగా పఠించడం ద్వారా భాషా నైపుణ్యం బలపడుతుంది."
            )
        return (
            f"'{base_te}' అనే పాఠ్యాంశం {class_level} విద్యార్థుల విశ్లేషణాత్మక పఠనానికి చక్కని ఉదాహరణ. "
            f"{te_act}. "
            f"పదజాలంలోని సూక్ష్మ అర్థాలను గ్రహిస్తూ స్పష్టమైన శైలితో పఠించడం ఉత్తమ అభ్యాసం."
        )

    # English
    if band == "foundational":
        return f"{base_en}. Remember that {en_act}. Let us read every word clearly!"
    if band == "primary_early":
        return (
            f"Today we explore {base_en}. In everyday life, {en_act}. "
            f"Reading aloud calmly helps us remember every new word."
        )
    if band == "primary_upper":
        return (
            f"{base_en} is a thoughtful {concept.split(' (')[0].lower()} topic for {class_level}. "
            f"We notice that {en_act}. "
            f"Speaking each phrase at a steady pace improves fluency and comprehension."
        )
    if band == "middle":
        return (
            f"Studying {base_en} at the {class_level} level connects reading fluency with real understanding. "
            f"Specifically, {en_act}. "
            f"Notice how clear pauses around key terms keep listeners engaged from start to finish."
        )
    return (
        f"Examining {base_en} challenges {class_level} readers to articulate complex ideas with precision. "
        f"Across science and daily society, {en_act}. "
        f"Consistent practice with structured vocabulary prepares scholars for fluent analytical speaking."
    )


def _build_passage_text(class_level: str, language: str, title: str, concept: str, diff: str) -> str:
    """Backward-compatible helper for adaptive engine callers."""
    clean_t = title.split(": ", 1)[-1]
    for item in _THEME_BANK:
        if item["en"] == clean_t or item["te"] == clean_t:
            return _build_rich_passage(
                class_level, language, item["en"], item["te"], concept, item["en_act"], item["te_act"]
            )
    return _build_rich_passage(
        class_level,
        language,
        clean_t,
        clean_t,
        concept,
        f"careful reading of {clean_t.lower()} builds knowledge",
        f"{clean_t} గురించి చదవడం వల్ల మన జ్ఞానం వికసిస్తుంది",
    )


def get_topics_for_class(
    class_level: str = "Class 4",
    language: str = "English",
    concept: str = "All",
    difficulty: str = "All",
) -> List[Dict[str, Any]]:
    """
    Return 80 unique, non-overlapping topics for the selected class & language.
    14 classes x 80 topics = 1,120 distinct topics across AksharaMitra!
    """
    cls = class_level if class_level in ALL_CLASSES else "Class 4"
    cls_idx = ALL_CLASSES.index(cls)
    lang = "Telugu" if language == "Telugu" else "English"
    wpm = _target_wpm_for(cls, lang)
    band = _class_band(cls)
    en_prefix, te_prefix = _CLASS_ANGLE[cls]

    items: List[Dict[str, Any]] = []
    # Rotate deterministically across the 140-item _THEME_BANK so each class highlights varied order
    n_bank = len(_THEME_BANK)
    start_offset = (cls_idx * 17) % n_bank

    for local_i in range(80):
        seed = _THEME_BANK[(start_offset + local_i * 3) % n_bank]
        c_name = seed["concept"]
        d_lvl = _difficulty_for_class_and_idx(band, local_i)
        if concept != "All" and c_name != concept:
            continue
        if difficulty != "All" and d_lvl != difficulty:
            continue

        # Ensure 100% globally unique titles in both languages across all 1,120 topics
        en_unique = f"{en_prefix} {seed['en']}"
        te_unique = f"{te_prefix} {seed['te']}"
        title = te_unique if lang == "Telugu" else en_unique
        alt_title = en_unique if lang == "Telugu" else te_unique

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
                "target_wpm": wpm,
                "reference_text": _build_rich_passage(
                    cls, lang, seed["en"], seed["te"], c_name, seed["en_act"], seed["te_act"]
                ),
                "source": "AksharaMitra 1,120-Topic Library",
            }
        )
    return items


def get_all_topics(
    language: str = "English",
    concept: str = "All",
    difficulty: str = "All",
) -> List[Dict[str, Any]]:
    """Return all 1,120 topics across all 14 classes cleanly numbered."""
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
      1. Instant search across all 1,120 topics (14 classes x 80 topics) prioritizing the selected class.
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
    sent_count = 3 if cls_idx <= 4 else (4 if cls_idx <= 8 else 5)
    llm_text = ""
    llm_title = q.title()
    provider_label = "Adaptive Local Template"
    try:
        from llm_client import call_llm, clean_json_response
        prompt = (
            f"Write an age-appropriate {lang} reading passage about '{q}' for {cls} students. "
            f"Use exactly {sent_count} clear sentences suitable for reading aloud. "
            f"Return JSON only: {{\"title\": \"...\", \"passage\": \"...\"}}"
        )
        raw, meta = call_llm(
            messages=[
                {"role": "system", "content": "You are a bilingual Telugu and English children's reading educator. Output valid JSON only."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
            json_mode=True,
        )
        parsed = clean_json_response(raw)
        llm_text = str(parsed.get("passage") or "").strip()
        llm_title = str(parsed.get("title") or q.title()).strip()
        provider_label = f"AI Generated ({(meta or {}).get('provider', 'Gemini / Groq LLM')})"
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
            "subtitle": f"Custom {cls} Passage",
            "concept": "Lessons (పాఠాలు)",
            "icon": "✨",
            "difficulty_level": "Adaptive",
            "class_level": cls,
            "language": lang,
            "target_wpm": _target_wpm_for(cls, lang),
            "reference_text": llm_text,
            "source": provider_label,
        },
    }
