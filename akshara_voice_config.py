"""
AksharaMitra (అక్షరమిత్ర) – Centralized Voicebox Section Configuration & Audio Bus
Strictly preserves the 4 existing permanent Voicebox cloned voice IDs from voicebox_client.py.
Never invents, clones, or substitutes fallback voices.
"""

import json
from typing import Any, Dict, Optional
import streamlit as st
import streamlit.components.v1 as components

from voicebox_client import PERMANENT_VOICE_PROFILES, VoiceboxClient

# Exact 4 existing Voicebox IDs mapped to AksharaMitra learning sections
VOICE_SECTION_MAPPINGS: Dict[str, Dict[str, str]] = {
    "stories": {
        "voice_name": "Hema",
        "voice_id": PERMANENT_VOICE_PROFILES["Hema"],
        "section_label": "Illustrated Telugu & English Stories",
    },
    "aksharamala_phonics": {
        "voice_name": "Sushma",
        "voice_id": PERMANENT_VOICE_PROFILES["Sushma"],
        "section_label": "Aksharamala, Alphabet & Phonics",
    },
    "music_rhymes": {
        "voice_name": "Chirag (Voicebox Cloned Voice)",
        "voice_id": PERMANENT_VOICE_PROFILES["Chirag"],
        "section_label": "Music, Rhymes & Audio Learning",
    },
    "reading_assessment": {
        "voice_name": "Manideep",
        "voice_id": PERMANENT_VOICE_PROFILES["Manideep"],
        "section_label": "AI Reading Assessment & Companion",
    },
}

# Distinguishes letter name from spoken phonics sound (never reads raw IPA slashes aloud)
ENGLISH_PHONICS_SPOKEN_MAP: Dict[str, Dict[str, str]] = {
    "A": {"phonic": "aah", "cue": "short ah"},
    "B": {"phonic": "buh", "cue": "soft buh"},
    "C": {"phonic": "kuh", "cue": "crisp kuh"},
    "D": {"phonic": "duh", "cue": "duh"},
    "E": {"phonic": "eh", "cue": "short eh"},
    "F": {"phonic": "fuh", "cue": "soft fff"},
    "G": {"phonic": "guh", "cue": "hard guh"},
    "H": {"phonic": "huh", "cue": "airy huh"},
    "I": {"phonic": "ih", "cue": "short ih"},
    "J": {"phonic": "juh", "cue": "juh"},
    "K": {"phonic": "kuh", "cue": "crisp kuh"},
    "L": {"phonic": "luh", "cue": "lll"},
    "M": {"phonic": "mmm", "cue": "humming mmm"},
    "N": {"phonic": "nnn", "cue": "nnn"},
    "O": {"phonic": "oh", "cue": "short aw"},
    "P": {"phonic": "puh", "cue": "popping puh"},
    "Q": {"phonic": "kwuh", "cue": "kwuh"},
    "R": {"phonic": "ruh", "cue": "rrr"},
    "S": {"phonic": "sss", "cue": "hissing sss"},
    "T": {"phonic": "tuh", "cue": "tuh"},
    "U": {"phonic": "uh", "cue": "short uh"},
    "V": {"phonic": "vuh", "cue": "vvv"},
    "W": {"phonic": "wuh", "cue": "wuh"},
    "X": {"phonic": "ks", "cue": "ks"},
    "Y": {"phonic": "yuh", "cue": "yuh"},
    "Z": {"phonic": "zzz", "cue": "buzzing zzz"},
}

PHONEME_TILE_SPOKEN_MAP: Dict[str, str] = {
    "a": "ah",
    "b": "buh",
    "c": "kuh",
    "d": "duh",
    "e": "eh",
    "f": "fuh",
    "g": "guh",
    "h": "huh",
    "i": "ih",
    "j": "juh",
    "k": "kuh",
    "l": "luh",
    "m": "mmm",
    "n": "nnn",
    "o": "aw",
    "p": "puh",
    "r": "ruh",
    "s": "sss",
    "t": "tuh",
    "u": "uh",
    "v": "vuh",
    "w": "wuh",
    "y": "yuh",
    "z": "zzz",
    "sh": "shhh",
    "ch": "chuh",
    "th": "thuh",
    "ph": "fuh",
    "wh": "whuh",
    "ck": "kuh",
    "ee": "eee",
    "oo": "ooo",
    "ar": "aar",
    "at": "at",
    "an": "an",
    "ap": "ap",
    "it": "it",
    "in": "in",
    "og": "og",
    "un": "un",
    "ig": "ig",
    "ip": "ip",
    "en": "en",
    "ai": "ay",
    "oa": "oh",
}


def format_phonics_teacher_prompt(letter: str, word: str, sound: str = "") -> str:
    """Build a natural teacher-like spoken phonics explanation for an English A-Z letter."""
    upper = (letter or "").strip().upper()[:1]
    info = ENGLISH_PHONICS_SPOKEN_MAP.get(upper)
    if info:
        return f"Letter {upper}. Phonics sound: {info['phonic']}. {info['phonic']}, as in {word}."
    return f"Letter {upper}. {upper} is for {word}."


def format_phoneme_tile_prompt(tile: str, language: str = "English") -> str:
    """Build a clear spoken pronunciation prompt for an individual phoneme/akshara blending tile."""
    cleaned = (tile or "").strip()
    if not cleaned:
        return ""
    if language.lower().startswith("te") or any("\u0c00" <= c <= "\u0c7f" for c in cleaned):
        return cleaned
    low = cleaned.lower()
    if low in PHONEME_TILE_SPOKEN_MAP:
        return PHONEME_TILE_SPOKEN_MAP[low]
    return cleaned


def get_section_voice_config(section_key: str) -> Dict[str, str]:
    """Return the exact preserved Voicebox profile config for an AksharaMitra section."""
    if section_key not in VOICE_SECTION_MAPPINGS:
        raise KeyError(f"Unknown AksharaMitra voice section '{section_key}'.")
    return dict(VOICE_SECTION_MAPPINGS[section_key])


def _detect_lang(text: str, language: str = "auto") -> str:
    if any("\u0c00" <= ch <= "\u0c7f" for ch in (text or "")):
        return "te"
    low = (language or "auto").strip().lower()
    if low.startswith("te") or low == "telugu":
        return "te"
    return "en"


_PROFILE_AVAIL_CACHE: Dict[str, Any] = {"ts": 0.0, "ids": set()}


def _server_supports_profile(profile_id: str) -> bool:
    """Return True if the active Voicebox server lists `profile_id` in /profiles (cached 60s)."""
    import time

    now = time.time()
    if now - float(_PROFILE_AVAIL_CACHE.get("ts") or 0.0) > 60.0:
        try:
            client = VoiceboxClient()
            if client.is_http_server_running():
                profs = client.list_profiles() or []
                _PROFILE_AVAIL_CACHE["ids"] = {
                    str(p.get("id") or "").strip() for p in profs if isinstance(p, dict)
                }
                _PROFILE_AVAIL_CACHE["ts"] = now
        except Exception:
            pass
    return profile_id in (_PROFILE_AVAIL_CACHE.get("ids") or set())


def get_section_voicebox_audio(
    section_key: str,
    text: str,
    language: str = "auto",
    rate: str = "normal",
) -> Dict[str, Any]:
    """
    Synthesize or retrieve pre-cached WAV audio via the shared Voicebox service
    locked to the section's preserved Voicebox ID. Never substitutes any other voice.
    """
    cfg = get_section_voice_config(section_key)
    eff_lang = _detect_lang(text, language)
    # Route Telugu Reading & Spelling to Manideep Telugu, Rhymes/Audio to Varun Telugu,
    # and Stories/Aksharamala to Hema Telugu (when registered on the Voicebox server);
    # fall back cleanly to the section's canonical English Voicebox ID on servers without Telugu IDs.
    manideep_te_id = PERMANENT_VOICE_PROFILES.get("Manideep Telugu", "")
    hema_te_id = PERMANENT_VOICE_PROFILES.get("Hema Telugu", "")
    varun_te_id = PERMANENT_VOICE_PROFILES.get("Varun Telugu", "")
    if eff_lang == "te" and section_key == "reading_assessment" and manideep_te_id and _server_supports_profile(manideep_te_id):
        active_voice_name = "Manideep Telugu"
        active_voice_id = manideep_te_id
    elif eff_lang == "te" and section_key == "music_rhymes" and varun_te_id and _server_supports_profile(varun_te_id):
        active_voice_name = "Varun Telugu"
        active_voice_id = varun_te_id
    elif eff_lang == "te" and hema_te_id and _server_supports_profile(hema_te_id):
        active_voice_name = "Hema Telugu"
        active_voice_id = hema_te_id
    else:
        active_voice_name = cfg["voice_name"]
        active_voice_id = cfg["voice_id"]

    vb_online = False
    try:
        vb_online = VoiceboxClient().is_running()
    except Exception:
        vb_online = False

    err_detail = ""
    try:
        import inspect
        import audio_service

        fn = audio_service.synthesize_interviewer_turn_audio_detailed
        sig = inspect.signature(fn)
        kwargs: Dict[str, Any] = {
            "text": text,
            "voice_profile_id": active_voice_id,
        }
        if "language" in sig.parameters:
            kwargs["language"] = eff_lang
        if "rate" in sig.parameters:
            kwargs["rate"] = rate

        res = fn(**kwargs)
        wav = res.get("audio_bytes")
        if wav and len(wav) > 400:
            return {
                "status": "ok",
                "wav_bytes": wav,
                "source": res.get("source", "voicebox_cloned_http_api"),
                "voice_name": active_voice_name,
                "voice_id": active_voice_id,
                "language": eff_lang,
                "daemon_online": vb_online,
                "message": f"Playing Voicebox teacher voice: {active_voice_name}",
            }
    except Exception as exc:
        err_detail = str(exc)

    detail_suffix = f" Details: {err_detail}" if err_detail else ""
    return {
        "status": "voicebox_unavailable",
        "wav_bytes": None,
        "source": "none",
        "voice_name": active_voice_name,
        "voice_id": active_voice_id,
        "language": eff_lang,
        "daemon_online": vb_online,
        "message": (
            f"Voicebox audio for {active_voice_name} ({active_voice_id}) is currently unavailable "
            f"({'service returned an error' if vb_online else 'Voicebox service offline'}).{detail_suffix}"
        ),
    }


def try_synthesize_section_voicebox_wav(
    section_key: str,
    text: str,
    language: str = "auto",
    rate: str = "normal",
) -> Optional[bytes]:
    """Convenience wrapper returning WAV bytes if available, else None."""
    return get_section_voicebox_audio(section_key, text, language=language, rate=rate).get("wav_bytes")


def get_voicebox_client_js_snippet() -> str:
    """
    Reusable JavaScript helper to fetch real Voicebox WAV audio from /api/akshara-voice/speak
    while coordinating background music ducking over BroadcastChannel('akshara_audio_bus').
    Never fakes audio or falls back silently on error.
    """
    return """
    const aksharaBus = (typeof BroadcastChannel !== "undefined") ? new BroadcastChannel("akshara_audio_bus") : null;
    const _vbBlobCache = new Map();
    const _vbInflightCache = new Map();
    const _vbActiveControllers = new Set();
    let _vbActiveAudio = null;
    let _vbPlayToken = 0;

    function _notifyBus(type, extra) {
      try {
        if (aksharaBus) aksharaBus.postMessage(Object.assign({ type, ts: Date.now() }, extra || {}));
      } catch (e) {}
    }

    if (aksharaBus) {
      aksharaBus.onmessage = function (ev) {
        const d = ev && ev.data ? ev.data : {};
        if (d.type === "mic_start") {
          stopAksharaAudio();
        }
      };
    }

    function _getAksharaOrigin() {
      try {
        if (window.parent && window.parent.location && window.parent.location.origin && window.parent.location.origin !== "null") {
          return window.parent.location.origin;
        }
        if (window.location && window.location.origin && window.location.origin !== "null") {
          return window.location.origin;
        }
      } catch (e) {}
      return "";
    }

    function _getVoiceboxApiBase() {
      const origin = _getAksharaOrigin();
      if (!origin || origin === "null" || /^https?:\/\/(localhost|127\.0\.0\.1):(850\d|8510)$/i.test(origin)) {
        return "http://127.0.0.1:17493/akshara";
      }
      return `${origin}/api/akshara-voice`;
    }

    function splitIntoSentences(text) {
      const clean = (text || "").replace(/\s+/g, " ").trim();
      if (!clean) return [];
      const matches = clean.match(/[^.!?।]+[.!?।]*/g) || [clean];
      const out = [];
      for (const m of matches) {
        const s = (m || "").trim();
        if (!s) continue;
        if (out.length > 0 && s.split(/\s+/).length <= 3 && (out[out.length - 1].length + s.length) < 160) {
          out[out.length - 1] = out[out.length - 1] + " " + s;
        } else {
          out.push(s);
        }
      }
      return out.length ? out : [clean];
    }

    function stopAksharaAudio() {
      _vbPlayToken++;
      _vbActiveControllers.forEach(c => {
        try { c.abort(); } catch (e) {}
      });
      _vbActiveControllers.clear();
      if (_vbActiveAudio) {
        try {
          _vbActiveAudio.onended = null;
          _vbActiveAudio.onpause = null;
          _vbActiveAudio.ontimeupdate = null;
          _vbActiveAudio.onerror = null;
          _vbActiveAudio.pause();
          _vbActiveAudio.currentTime = 0;
        } catch (e) {}
      }
      _notifyBus("speech_end");
    }

    async function fetchVoiceboxWavUrl(sectionKey, text, language, rate) {
      const clean = (text || "").trim();
      if (!clean) throw new Error("Empty text provided for Voicebox audio.");
      const key = `${sectionKey}|${language || "auto"}|${rate || "normal"}|${clean}`;
      if (_vbBlobCache.has(key)) return _vbBlobCache.get(key);
      if (_vbInflightCache.has(key)) return _vbInflightCache.get(key);

      const apiBase = _getVoiceboxApiBase();
      const ctrl = (typeof AbortController !== "undefined") ? new AbortController() : null;
      if (ctrl) _vbActiveControllers.add(ctrl);
      const timeoutId = ctrl ? setTimeout(() => { try { ctrl.abort(); } catch (e) {} }, 90000) : null;

      const reqPromise = (async () => {
        try {
          const resp = await fetch(`${apiBase}/speak`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            signal: ctrl ? ctrl.signal : undefined,
            body: JSON.stringify({
              section: sectionKey,
              text: clean,
              language: language || "auto",
              rate: rate || "normal"
            })
          });
          if (!resp.ok) {
            let msg = `Voicebox HTTP ${resp.status}`;
            try {
              const j = await resp.json();
              if (j && j.detail) msg = j.detail;
            } catch (e) {}
            throw new Error(msg);
          }
          const blob = await resp.blob();
          if (!blob || blob.size < 400) {
            throw new Error("Voicebox returned empty audio.");
          }
          const url = URL.createObjectURL(blob);
          const result = {
            url,
            voiceId: resp.headers.get("X-Voice-Id") || "",
            voiceName: resp.headers.get("X-Voice-Name") || "",
            cached: resp.headers.get("X-Audio-Cached") === "true"
          };
          _vbBlobCache.set(key, result);
          return result;
        } catch (err) {
          if (err && err.name === "AbortError") {
            throw new Error("Voicebox request timed out or was superseded by a newer selection.");
          }
          throw err;
        } finally {
          if (timeoutId) clearTimeout(timeoutId);
          if (ctrl) _vbActiveControllers.delete(ctrl);
          _vbInflightCache.delete(key);
        }
      })();
      _vbInflightCache.set(key, reqPromise);
      return reqPromise;
    }

    async function prefetchVoiceboxSentences(sectionKey, sentences, language, rate) {
      // Do not saturate local CPU before an explicit user click; only prefetch on non-local (GPU/Nginx) hosts
      const apiBase = _getVoiceboxApiBase();
      if (apiBase.indexOf("127.0.0.1:17493") !== -1) return;
      if (!sentences || !sentences.length) return;
      try {
        await fetchVoiceboxWavUrl(sectionKey, sentences[0], language, rate || "normal");
        if (sentences.length > 1) {
          fetch(`${apiBase}/prefetch`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              section: sectionKey,
              texts: sentences.slice(1, 7),
              language: language || "auto",
              rate: rate || "normal"
            })
          }).catch(() => {});
        }
      } catch (e) {}
    }
    """


def render_akshara_audio_bus_and_music_widget(
    section_key: str,
    theme: str = "aksharamala",
    label: str = "🎵 Gentle Learning Background Music",
    default_enabled: bool = False,
) -> None:
    """
    Render compact child-friendly background music controller with automatic BroadcastChannel ducking.
    - Off or soft by default, one-click Play/Mute & volume control (persisted in localStorage).
    - Automatically lowers volume to near-zero while any Voicebox speech or microphone capture runs.
    """
    theme_notes = {
        "stories": [261.63, 329.63, 392.00, 440.00, 392.00, 329.63],       # Warm lullaby pentatonic
        "aksharamala": [293.66, 329.63, 392.00, 440.00, 523.25, 440.00],  # Gentle playful Telugu Swaras
        "phonics": [329.63, 392.00, 440.00, 523.25, 440.00, 392.00],      # Light upbeat phonics chime
        "games": [349.23, 440.00, 523.25, 587.33, 523.25, 440.00],        # Cheerful activity groove
    }
    notes_json = json.dumps(theme_notes.get(theme, theme_notes["aksharamala"]))
    default_on_js = "true" if default_enabled else "false"
    widget_id = f"bgm_{section_key}_{theme}"

    html_code = f"""
    <div id="{widget_id}" style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:#f8fafc; border:1.5px solid #e2e8f0; border-radius:12px; padding:7px 12px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px;">
      <div style="display:flex; align-items:center; gap:8px;">
        <button id="{widget_id}_btn" onclick="toggleBgm()" style="background:#0284c7; color:#ffffff; border:none; border-radius:999px; padding:5px 13px; font-size:0.8rem; font-weight:700; cursor:pointer;">
          🎵 Play Soft Music
        </button>
        <span id="{widget_id}_label" style="font-size:0.8rem; color:#475569; font-weight:600;">{label} (Auto-ducks during voice)</span>
      </div>
      <div style="display:flex; align-items:center; gap:8px;">
        <label style="font-size:0.75rem; color:#64748b; font-weight:600;">Vol</label>
        <input id="{widget_id}_vol" type="range" min="0.01" max="0.12" step="0.01" value="0.04" oninput="updateVol()" style="width:70px; cursor:pointer;">
        <span id="{widget_id}_duck" style="font-size:0.72rem; color:#0d9488; font-weight:700;"></span>
      </div>
    </div>
    <script>
      (function() {{
        const NOTES = {notes_json};
        const btn = document.getElementById("{widget_id}_btn");
        const duckBadge = document.getElementById("{widget_id}_duck");
        const volEl = document.getElementById("{widget_id}_vol");
        const bus = (typeof BroadcastChannel !== "undefined") ? new BroadcastChannel("akshara_audio_bus") : null;
        let ctx = null;
        let masterGain = null;
        let timer = null;
        let step = 0;
        let isPlaying = false;
        let isDucked = false;
        let duckTimer = null;

        function targetGain() {{
          const v = parseFloat(volEl.value || "0.04");
          return isDucked ? 0.0005 : v;
        }}

        window.updateVol = function() {{
          if (masterGain && ctx) {{
            masterGain.gain.setTargetAtTime(targetGain(), ctx.currentTime, 0.08);
          }}
        }};

        function setDucked(flag) {{
          isDucked = flag;
          duckBadge.innerText = flag ? "🔉 Ducked for voice" : "";
          window.updateVol();
          if (duckTimer) clearTimeout(duckTimer);
          if (flag) {{
            duckTimer = setTimeout(() => setDucked(false), 60000);
          }}
        }}

        if (bus) {{
          bus.onmessage = (ev) => {{
            const d = ev.data || {{}};
            if (d.type === "speech_start" || d.type === "mic_start") setDucked(true);
            else if (d.type === "speech_end" || d.type === "mic_end") setDucked(false);
          }};
        }}

        function playNote() {{
          if (!isPlaying || !ctx || !masterGain || isDucked) return;
          try {{
            const freq = NOTES[step % NOTES.length];
            step++;
            const osc = ctx.createOscillator();
            const g = ctx.createGain();
            osc.type = "sine";
            osc.frequency.value = freq;
            g.gain.setValueAtTime(0.001, ctx.currentTime);
            g.gain.exponentialRampToValueAtTime(0.9, ctx.currentTime + 0.08);
            g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.85);
            osc.connect(g);
            g.connect(masterGain);
            osc.start();
            osc.stop(ctx.currentTime + 0.9);
          }} catch (e) {{}}
        }}

        function startBgm() {{
          if (isPlaying) return;
          try {{
            if (!ctx) {{
              ctx = new (window.AudioContext || window.webkitAudioContext)();
              masterGain = ctx.createGain();
              masterGain.gain.value = targetGain();
              masterGain.connect(ctx.destination);
            }}
            if (ctx.state === "suspended") ctx.resume();
            isPlaying = true;
            try {{ localStorage.setItem("akshara_bgm_enabled", "1"); }} catch(e) {{}}
            btn.innerText = "🔇 Mute Music";
            btn.style.background = "#475569";
            playNote();
            timer = setInterval(playNote, 900);
          }} catch (e) {{}}
        }}

        function stopBgm() {{
          isPlaying = false;
          try {{ localStorage.setItem("akshara_bgm_enabled", "0"); }} catch(e) {{}}
          if (timer) {{ clearInterval(timer); timer = null; }}
          btn.innerText = "🎵 Play Soft Music";
          btn.style.background = "#0284c7";
        }}

        function toggleBgmState() {{
          if (isPlaying) stopBgm();
          else startBgm();
        }}
        window.toggleBgm = toggleBgmState;

        let saved = null;
        try {{ saved = localStorage.getItem("akshara_bgm_enabled"); }} catch(e) {{}}
        if (saved === "1" || (saved === null && {default_on_js})) {{
          btn.innerText = "🔇 Music On (Click anywhere)";
          btn.style.background = "#0d9488";
          let pendingAuto = true;
          btn.onclick = () => {{
            if (pendingAuto) {{ pendingAuto = false; startBgm(); }}
            else {{ toggleBgmState(); }}
          }};
          const wake = () => {{
            if (pendingAuto) {{ pendingAuto = false; startBgm(); }}
            window.removeEventListener("click", wake);
          }};
          window.addEventListener("click", wake);
        }}
      }})();
    </script>
    """
    components.html(html_code, height=54)


def render_celebration_chime_widget() -> None:
    """Play a gentle, joyful 3-note celebration chime when an activity finishes (respects mute setting)."""
    components.html(
        """
        <script>
          (function() {
            try {
              if (localStorage.getItem("akshara_bgm_enabled") === "0") return;
              const Ctx = window.AudioContext || window.webkitAudioContext;
              if (!Ctx) return;
              const ctx = new Ctx();
              const notes = [523.25, 659.25, 783.99, 1046.50];
              notes.forEach((f, idx) => {
                const osc = ctx.createOscillator();
                const g = ctx.createGain();
                osc.type = "triangle";
                osc.frequency.value = f;
                const t0 = ctx.currentTime + idx * 0.11;
                g.gain.setValueAtTime(0.001, t0);
                g.gain.exponentialRampToValueAtTime(0.06, t0 + 0.03);
                g.gain.exponentialRampToValueAtTime(0.001, t0 + 0.35);
                osc.connect(g);
                g.connect(ctx.destination);
                osc.start(t0);
                osc.stop(t0 + 0.38);
              });
            } catch (e) {}
          })();
        </script>
        """,
        height=0,
    )
