"""
akshara_games_catalog.py
Class-adaptive 100+ educational games catalog per class (14 classes x 105 games = 1,470+ games)
across 8 distinct game perspectives, with deterministic non-index-0 exam option shuffling.
"""
from __future__ import annotations

import hashlib
import random
from typing import Any, Dict, List

import akshara_class_content as cc
import aksharamitra_engine as eng


def shuffle_exam_options(seed_key: str, options: List[str], correct_answer: str = "") -> List[str]:
    """Deterministically shuffle options across A/B/C/D so the correct answer is never stuck at index 0."""
    deduped: List[str] = []
    seen = set()
    for opt in options:
        if opt not in seen:
            seen.add(opt)
            deduped.append(opt)
    if len(deduped) <= 1:
        return deduped
    digest = hashlib.sha256(seed_key.encode("utf-8")).hexdigest()
    rng = random.Random(int(digest[:12], 16))
    shuffled = list(deduped)
    rng.shuffle(shuffled)
    # If after deterministic shuffle correct_answer still landed at index 0 on every odd seed, rotate once
    if correct_answer and shuffled[0] == correct_answer and len(shuffled) > 1:
        shift = (int(digest[12:14], 16) % (len(shuffled) - 1)) + 1
        shuffled = shuffled[shift:] + shuffled[:shift]
    return shuffled


def _word_mask(word: str) -> tuple:
    """Create a masked missing-letter challenge from a Telugu or English word."""
    w = (word or "").strip()
    if len(w) <= 2:
        return (w[0] + "_" if w else "_", w[-1] if w else "")
    mid = len(w) // 2
    ch = w[mid]
    # Avoid splitting a Telugu combining sign blindly by picking a base char when possible
    if 0x0C3E <= ord(ch) <= 0x0C56 or ch == "్":
        for idx in range(len(w)):
            if 0x0C05 <= ord(w[idx]) <= 0x0C39:
                mid = idx
                ch = w[idx]
                break
    masked = w[:mid] + " _ " + w[mid + 1 :]
    return (masked, ch)


def get_class_games_catalog(class_level: str, language: str = "Telugu", difficulty: str = "Beginner") -> Dict[str, List[Dict[str, Any]]]:
    """
    Return >= 105 distinct educational games for the given class and language across 8 categories:
    1. picture_word (15)
    2. missing_letter (15)
    3. word_builder (15)
    4. memory_match (10)
    5. sentence_order (15)
    6. vocab_puzzle (15)
    7. story_comp (10)
    8. grammar_riddle (10)
    Total = 105 games per class.
    """
    cls = class_level if class_level in cc.ALL_CLASSES else "Class 4"
    lang = "Telugu" if str(language).lower().startswith("te") else "English"

    spelling = cc.get_spelling_words_for_class(cls, lang)  # 50 items
    stories = cc.get_stories_for_class(cls, lang)          # 50 items
    rhymes = cc.get_rhymes_for_class(cls, lang)            # 50 items

    # 1. Picture-to-Word (15) with word-matched emojis
    def _word_to_emoji(word_str: str, clue_str: str, fallback_idx: int) -> str:
        blob = f"{word_str} {clue_str}".lower()
        kw_map = [
            ("sun", "🌞"), ("సూర్య", "🌞"), ("రవి", "🌞"), ("moon", "🌙"), ("చంద", "🌙"),
            ("star", "⭐"), ("నక్షత్ర", "⭐"), ("tree", "🌳"), ("చెట్టు", "🌳"), ("forest", "🌲"),
            ("flower", "🌸"), ("పువ్వు", "🌸"), ("lotus", "🪷"), ("కమలం", "🪷"),
            ("water", "💧"), ("నీరు", "💧"), ("river", "🏞️"), ("నది", "🏞️"), ("rain", "🌧️"),
            ("bird", "🐦"), ("పక్షి", "🐦"), ("crow", "🐦‍⬛"), ("కాకి", "🐦‍⬛"), ("swan", "🦢"), ("హంస", "🦢"),
            ("lion", "🦁"), ("సింహం", "🦁"), ("elephant", "🐘"), ("ఏనుగు", "🐘"), ("fox", "🦊"), ("నక్క", "🦊"),
            ("horse", "🐴"), ("గుఱ్ఱం", "🐴"), ("cow", "🐄"), ("ఆవు", "🐄"), ("fish", "🐟"), ("చేప", "🐟"),
            ("apple", "🍎"), ("fruit", "🍎"), ("ఫలం", "🍎"), ("mango", "🥭"), ("మామిడి", "🥭"),
            ("book", "📚"), ("పుస్తక", "📚"), ("pen", "✏️"), ("slate", "📝"), ("పలక", "📝"),
            ("ball", "⚽"), ("బంతి", "⚽"), ("drum", "🥁"), ("bell", "🔔"), ("గంట", "🔔"),
            ("home", "🏠"), ("ఇల్లు", "🏠"), ("school", "🏫"), ("పాఠశాల", "🏫"), ("train", "🚂"), ("boat", "⛵"),
            ("mother", "👩"), ("అమ్మ", "👩"), ("lamp", "🪔"), ("దీపం", "🪔"), ("rainbow", "🌈"),
        ]
        for kw, em in kw_map:
            if kw in blob:
                return em
        return ["🌟", "🎯", "📘", "✨", "🎨"][fallback_idx % 5]

    picture_word: List[Dict[str, Any]] = []
    all_words = [s["word"] for s in spelling]
    for i in range(15):
        sp = spelling[i % len(spelling)]
        distractors = [w for w in all_words if w != sp["word"]]
        opts = shuffle_exam_options(f"pic_{cls}_{lang}_{i}", [sp["word"]] + distractors[i % 10 : i % 10 + 3], sp["word"])
        clue_txt = sp.get("meaning") or sp.get("hint") or sp["word"]
        picture_word.append({
            "id": f"pic_{i}",
            "emoji": _word_to_emoji(sp["word"], clue_txt, i),
            "clue": clue_txt,
            "word": sp["word"],
            "options": opts,
            "difficulty": difficulty,
        })

    # 2. Missing Letter (15)
    missing_letter: List[Dict[str, Any]] = []
    te_pool_chars = [a["letter"] for a in eng.TELUGU_ACHULU[:14]] + [h["letter"] for h in eng.TELUGU_HALLULU[:20]]
    en_pool_chars = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    char_pool = te_pool_chars if lang == "Telugu" else en_pool_chars
    for i in range(15):
        sp = spelling[(15 + i) % len(spelling)]
        masked, ans_ch = _word_mask(sp["word"])
        distractors = [c for c in char_pool if c.lower() != ans_ch.lower()]
        opts = shuffle_exam_options(f"miss_{cls}_{lang}_{i}", [ans_ch] + distractors[i % 12 : i % 12 + 3], ans_ch)
        missing_letter.append({
            "id": f"miss_{i}",
            "hint": sp.get("meaning") or sp.get("hint") or sp["word"],
            "masked": masked,
            "answer": ans_ch,
            "options": opts,
            "difficulty": difficulty,
        })

    # 3. Word Builder (15)
    word_builder: List[Dict[str, Any]] = []
    for i in range(15):
        sp = spelling[(30 + i) % len(spelling)]
        w = sp["word"]
        if lang == "Telugu":
            tiles = [s["akshara"] for s in eng.segment_telugu_aksharas(w)]
        else:
            tiles = list(w)
        scrambled = shuffle_exam_options(f"wb_{cls}_{lang}_{i}", tiles, "")
        if scrambled == tiles and len(tiles) > 1:
            scrambled = tiles[1:] + tiles[:1]
        word_builder.append({
            "id": f"wb_{i}",
            "clue": f"{sp.get('meaning', '')} ({sp.get('hint', '')})",
            "target": w,
            "tiles": scrambled,
            "difficulty": difficulty,
        })

    # 4. Memory Match (10)
    memory_match: List[Dict[str, Any]] = []
    for i in range(10):
        sp = spelling[(5 + i * 3) % len(spelling)]
        distractors = [s.get("meaning") or s.get("hint") for s in spelling if s["word"] != sp["word"]]
        ans_m = sp.get("meaning") or sp.get("hint")
        opts = shuffle_exam_options(f"mem_{cls}_{lang}_{i}", [ans_m] + distractors[i : i + 3], ans_m)
        memory_match.append({
            "id": f"mem_{i}",
            "word": sp["word"],
            "answer": ans_m,
            "options": opts,
        })

    # 5. Sentence Order (15)
    sentence_order: List[Dict[str, Any]] = []
    for i in range(15):
        rh = rhymes[i % len(rhymes)]
        line = rh["lyrics"][0]["line"] if rh.get("lyrics") else rh["title"]
        words = [w for w in line.split() if w][:6]
        if len(words) < 3:
            words = ["మనం", "రోజూ", "చదువుదాం"] if lang == "Telugu" else ["We", "read", "every", "day"]
        scrambled = shuffle_exam_options(f"sent_{cls}_{lang}_{i}", words, "")
        if scrambled == words and len(words) > 1:
            scrambled = words[1:] + words[:1]
        sentence_order.append({
            "id": f"sent_{i}",
            "title": rh["title"],
            "target_words": words,
            "scrambled_words": scrambled,
        })

    # 6. Vocabulary Puzzle (15)
    vocab_puzzle: List[Dict[str, Any]] = []
    for i in range(15):
        sp = spelling[(2 + i * 3) % len(spelling)]
        distractors = [s["word"] for s in spelling if s["word"] != sp["word"]]
        opts = shuffle_exam_options(f"voc_{cls}_{lang}_{i}", [sp["word"]] + distractors[i : i + 3], sp["word"])
        vocab_puzzle.append({
            "id": f"voc_{i}",
            "meaning": sp.get("meaning") or sp.get("hint"),
            "hint": sp.get("hint", ""),
            "answer": sp["word"],
            "options": opts,
        })

    # 7. Story Comprehension (10)
    story_comp: List[Dict[str, Any]] = []
    for i in range(10):
        st_obj = stories[i % len(stories)]
        comp = (st_obj.get("comprehension") or [{}])[0]
        q_txt = comp.get("q") or f"What is the moral of '{st_obj['title']}'?"
        q_ans = comp.get("answer") or st_obj.get("moral", "")
        raw_opts = comp.get("options") or [q_ans, "Skip reading", "Never share", "Give up"]
        opts = shuffle_exam_options(f"comp_{cls}_{lang}_{i}", list(raw_opts), q_ans)
        story_comp.append({
            "id": f"comp_{i}",
            "story_title": st_obj["title"],
            "excerpt": st_obj["pages"][0]["text"] if st_obj.get("pages") else "",
            "question": q_txt,
            "answer": q_ans,
            "options": opts,
        })

    # 8. Stage-Appropriate Language Logic, Sunna & Grammar Riddles (10)
    grammar_riddle: List[Dict[str, Any]] = []
    cls_stage = cc.get_class_profile(cls)["stage"]
    if cls_stage == "early_years":
        te_riddles = [
            ("`అమ్మ` పదంలో మొదటి అక్షరం ఏది?", "అ", ["అ", "ఆ", "ఇ", "ఉ"]),
            ("`కమలం` పదంలో మొదటి అక్షరం ఏది?", "క", ["క", "గ", "చ", "త"]),
            ("`ఆవు` పదం ఏ అచ్చుతో మొదలవుతుంది?", "ఆ", ["ఆ", "అ", "ఈ", "ఊ"]),
            ("`బంతి` పదంలో మొదటి అక్షరం ఏది?", "బ", ["బ", "ప", "మ", "న"]),
            ("`ఇల్లు` పదం ఏ అక్షరంతో మొదలవుతుంది?", "ఇ", ["ఇ", "ఈ", "ఉ", "ఎ"]),
        ]
        en_riddles = [
            ("Which letter makes the /b/ sound as in 'ball'?", "B", ["B", "D", "P", "M"]),
            ("Which word starts with the letter 'A'?", "Apple", ["Apple", "Ball", "Cat", "Dog"]),
            ("Which letter makes the /s/ sound as in 'sun'?", "S", ["S", "T", "R", "N"]),
            ("Which word rhymes with 'cat'?", "Hat", ["Hat", "Dog", "Sun", "Pen"]),
            ("Which letter comes right after 'C'?", "D", ["D", "B", "E", "F"]),
        ]
    elif cls_stage == "primary":
        te_riddles = [
            ("`గంప` లో సున్నా (ం) శబ్దం ఏది?", "మ్ (gum-pa — lips close)", ["మ్ (gum-pa — lips close)", "ణ్ (gun-ta — tongue curls)", "న్ (ban-ti — teeth)", "ఙ్ (ang-ke — throat)"]),
            ("`గంట` లో సున్నా (ం) శబ్దం ఏది?", "ణ్ (gun-ta — tongue curls)", ["ణ్ (gun-ta — tongue curls)", "మ్ (gum-pa — lips close)", "న్ (ban-ti — teeth)", "ఞ్ (man-cham — palatal)"]),
            ("`అమ్మ` లో `మ్మ` ఏ అక్షర రకం?", "ద్విత్వాక్షరం (Dvitvaksharam)", ["ద్విత్వాక్షరం (Dvitvaksharam)", "సంయుక్తాక్షరం (Samyuktaksharam)", "అచ్చు (Vowel)", "విసర్గ (Visarga)"]),
            ("`మహాప్రాణ` అక్షరం ఏది?", "ఖ (ఎక్కువ ఊపిరితో పలుకుతుంది)", ["ఖ (ఎక్కువ ఊపిరితో పలుకుతుంది)", "క", "గ", "చ"]),
            ("`పుస్తకం` లో `స్త` ఏ అక్షర రకం?", "సంయుక్తాక్షరం (Samyuktaksharam)", ["సంయుక్తాక్షరం (Samyuktaksharam)", "ద్విత్వాక్షరం (Dvitvaksharam)", "అచ్చు", "సున్నా"]),
        ]
        en_riddles = [
            ("In 'cape', what does the silent 'e' at the end do?", "Makes the 'a' say its long name (/eɪ/)", ["Makes the 'a' say its long name (/eɪ/)", "Makes the word plural", "Removes the 'c' sound", "Adds a syllable"]),
            ("Which word has a consonant digraph 'sh'?", "shine", ["shine", "cat", "star", "coin"]),
            ("Which word has an R-controlled vowel ('ar')?", "star", ["star", "cake", "ship", "boat"]),
            ("How many syllables are in 'butterfly'?", "3", ["3", "1", "2", "5"]),
            ("Which pair shows a diphthong ('oi / oy')?", "coin & joy", ["coin & joy", "cat & mat", "pin & pen", "sun & run"]),
        ]
    else:
        te_riddles = [
            ("`రామ + ఆలయం = రామాలయం` — ఇది ఏ సంధి?", "సవర్ణదీర్ఘ సంధి", ["సవర్ణదీర్ఘ సంధి", "గుణ సంధి", "యణాదేశ సంధి", "వృద్ధి సంధి"]),
            ("`సూర్య + ఉదయం = సూర్యోదయం` — ఇది ఏ సంధి?", "గుణ సంధి", ["గుణ సంధి", "సవర్ణదీర్ఘ సంధి", "అత్వ సంధి", "ఇత్వ సంధి"]),
            ("`క్ష` అనేది ఏ రెండు హల్లుల కలయిక?", "క్ + ష (క + ్ + ష)", ["క్ + ష (క + ్ + ష)", "క్ + స", "చ + ష", "గ + ష"]),
            ("`తల్లిదండ్రులు` ఏ సమాసానికి ఉదాహరణ?", "ద్వంద్వ సమాసం", ["ద్వంద్వ సమాసం", "తత్పురుష సమాసం", "ద్విగు సమాసం", "బహువ్రీహి సమాసం"]),
            ("`గంప` vs `గంట` — సున్నా ఉచ్చారణలో తేడా దేనిపై ఆధారపడుతుంది?", "తర్వాత వచ్చే హల్లు వర్గం", ["తర్వాత వచ్చే హల్లు వర్గం", "పదం పొడవు", "మొదటి అచ్చు", "వాక్యం చివర"]),
        ]
        en_riddles = [
            ("Which word uses the prefix 'un-' to mean 'not'?", "unfair", ["unfair", "under", "uncle", "unit"]),
            ("Identify the metaphor:", "Time is a thief", ["Time is a thief", "He ran fast", "The sky is blue", "She read a book"]),
            ("Which sentence is in passive voice?", "The poem was written by her.", ["The poem was written by her.", "She wrote the poem.", "They are reading now.", "He will sing tomorrow."]),
            ("What does the idiom 'break the ice' mean?", "Start a friendly conversation", ["Start a friendly conversation", "Drop something cold", "Stop talking", "Win a race"]),
            ("How many syllables are in 'responsibility'?", "6", ["6", "3", "4", "8"]),
        ]
    base_riddles = te_riddles if lang == "Telugu" else en_riddles
    for i in range(10):
        q_txt, q_ans, raw_opts = base_riddles[i % len(base_riddles)]
        opts = shuffle_exam_options(f"gram_{cls}_{lang}_{i}", list(raw_opts), q_ans)
        grammar_riddle.append({
            "id": f"gram_{i}",
            "question": q_txt,
            "answer": q_ans,
            "options": opts,
        })

    return {
        "picture_word": picture_word,
        "missing_letter": missing_letter,
        "word_builder": word_builder,
        "memory_match": memory_match,
        "sentence_order": sentence_order,
        "vocab_puzzle": vocab_puzzle,
        "story_comp": story_comp,
        "grammar_riddle": grammar_riddle,
    }
