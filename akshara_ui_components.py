"""
AksharaMitra (అక్షరమిత్ర) – Child-Friendly Interactive UI Components
An Education Technology Innovation by SHR Trinity

Implements UI screens & interactive HTML5/Web Speech/Web Audio widgets for:
- Module 2: Interactive Aksharamala & English A-Z Letter Cards + Tracing Pad
- Module 3: Interactive Phonics Soundboard, Blending & Listening Lab
- Module 4: Music, Rhymes & Audio Learning Studio
- Module 5: Interactive Learning Games Arcade
- Module 6 & 7: Daily Learning Challenges, Weekly Goals & Gamification Showcase
"""

import html as _html
import json
import os
from typing import Any, Dict, List

import streamlit as st
import streamlit.components.v1 as components

import akshara_curriculum_data as curr_data
import akshara_learning_engine as learn_engine
import akshara_voice_config as voice_cfg
import akshara_design_system as ds


def render_voice_badge(section_key: str) -> None:
    """Display the exact preserved Voicebox voice assigned to this section."""
    cfg = voice_cfg.get_section_voice_config(section_key)
    st.caption(f"🎙️ **Narrator Voice:** {cfg['voice_name']} (`{cfg['voice_id']}`)")


def render_flashcard_carousel(cards: List[Dict[str, str]], tts_lang: str = "te-IN", key_prefix: str = "fc") -> None:
    """Telugu4Toddlers-inspired illustrated single-letter flashcard carousel with audio."""
    if not cards:
        return
    idx_key = f"{key_prefix}_idx"
    if idx_key not in st.session_state:
        st.session_state[idx_key] = 0
    curr_idx = st.session_state[idx_key] % len(cards)
    card = cards[curr_idx]

    c_prev, c_mid, c_next = st.columns([0.8, 3.4, 0.8])
    with c_prev:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        if st.button("◀ Prev", key=f"{key_prefix}_prev", use_container_width=True):
            st.session_state[idx_key] = (curr_idx - 1) % len(cards)
            st.rerun()
    with c_next:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        if st.button("Next ▶", key=f"{key_prefix}_next", use_container_width=True):
            st.session_state[idx_key] = (curr_idx + 1) % len(cards)
            st.rerun()
    with c_mid:
        speak_js = json.dumps(card.get("speak", card["letter"]), ensure_ascii=False)
        vb_lang = "te" if str(tts_lang).lower().startswith("te") else "en"
        vb_js = voice_cfg.get_voicebox_client_js_snippet()
        html_fc = f"""
        <div style="font-family:'Fredoka','Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(135deg,#6d28d9 0%,#ec4899 100%); color:white; border-radius:24px; padding:20px 24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; box-shadow:0 8px 0 #312e81;">
          <div style="text-align:center; min-width:110px;">
            <div style="font-size:4.2rem; font-weight:800; line-height:1.1;">{_html.escape(card['letter'])}</div>
            <div style="font-size:1rem; background:rgba(255,255,255,0.22); border-radius:999px; padding:3px 12px; display:inline-block; margin-top:6px;">{_html.escape(card.get('sub', ''))}</div>
          </div>
          <div style="flex:1; min-width:170px; background:white; color:#0f172a; border-radius:18px; padding:14px; text-align:center;">
            <div style="font-size:1.35rem; font-weight:800; color:#312e81;">{_html.escape(card.get('example', ''))}</div>
            <div style="display:flex; justify-content:center; gap:8px; flex-wrap:wrap; margin-top:10px;">
              <button onclick="playCardAudio('normal')" style="background:#6d28d9; color:white; border:none; border-radius:999px; padding:8px 18px; font-weight:800; cursor:pointer; font-size:0.9rem;">
                🔊 Listen (Sushma)
              </button>
              <button onclick="playCardAudio('slow')" style="background:#0d9488; color:white; border:none; border-radius:999px; padding:8px 14px; font-weight:800; cursor:pointer; font-size:0.86rem;">
                🐢 Slow
              </button>
            </div>
            <div id="fc-status" style="font-size:0.78rem; color:#475569; margin-top:6px;"></div>
          </div>
        </div>
        <script>
          {vb_js}
          async function playCardAudio(rateMode) {{
            const stEl = document.getElementById("fc-status");
            stopAksharaAudio();
            stEl.style.color = "#475569";
            stEl.innerText = "⏳ Generating Sushma Voicebox audio...";
            try {{
              const item = await fetchVoiceboxWavUrl("aksharamala_phonics", {speak_js}, "{vb_lang}", rateMode || "normal");
              const aud = new Audio(item.url);
              _vbActiveAudio = aud;
              aud.onplay = () => {{ _notifyBus("speech_start"); stEl.style.color = "#047857"; stEl.innerText = "🔊 Playing Sushma Voicebox voice"; }};
              aud.onended = () => {{ _notifyBus("speech_end"); stEl.innerText = "✅ Tap Listen to replay"; }};
              aud.onerror = () => {{ _notifyBus("speech_end"); stEl.style.color = "#b91c1c"; stEl.innerText = "⚠️ Audio playback failed."; }};
              await aud.play();
            }} catch (err) {{
              _notifyBus("speech_end");
              stEl.style.color = "#b91c1c";
              stEl.innerText = "⚠️ Voicebox unavailable: " + (err && err.message ? err.message : err);
            }}
          }}
        </script>
        """
        components.html(html_fc, height=215)
        st.caption(f"Flashcard {curr_idx + 1} of {len(cards)}")


def _celebrate_reward(res: Dict[str, Any], label: str) -> None:
    """Show encouraging educational feedback and badge celebration when earned."""
    pts = int(res.get("points_earned", 0) or 0)
    stars_val = float(res.get("stars_earned", 0) or 0.0)
    unlocked = res.get("unlocked_now", [])
    star_count = max(1, int(round(stars_val))) if stars_val > 0 else 0
    star_str = ("⭐" * star_count) if star_count > 0 else "📘"
    stars_disp = f"{stars_val:g}"
    st.success(f"{star_str} **{label} Completed!** +{pts} XP & +{stars_disp} Stars earned!")
    if pts > 0 or stars_val > 0:
        voice_cfg.render_celebration_chime_widget()
    if unlocked:
        st.balloons()
        st.info(f"🏅 **New Achievement Unlocked:** {', '.join(unlocked)}")


# ============================================================================
# MODULE 2: INTERACTIVE LETTER CARDS & HTML5 TRACING PAD
# ============================================================================

def render_interactive_letter_cards(
    cards: List[Dict[str, str]],
    tts_lang: str = "te-IN",
    height: int = 365,
) -> None:
    """Render colorful tap-to-hear letter cards powered by preserved Voicebox Sushma audio."""
    cards_json = json.dumps(cards, ensure_ascii=False)
    vb_lang = "te" if str(tts_lang).lower().startswith("te") else "en"
    vb_js = voice_cfg.get_voicebox_client_js_snippet()
    html_code = f"""
    <div id="lc-bar" style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; font-size:0.84rem; font-weight:700; color:#1e3a8a; background:#eff6ff; border:1px solid #bfdbfe; border-radius:10px; padding:6px 12px; margin-bottom:8px; display:flex; justify-content:space-between; align-items:center; gap:8px;">
      <span id="lc-status">🎙️ Sushma Voicebox Ready — Tap any letter to hear clear pronunciation</span>
      <button onclick="replayLastCard()" id="lc-replay-btn" style="display:none; background:#1e40af; color:#fff; border:none; border-radius:999px; padding:4px 12px; font-size:0.78rem; font-weight:700; cursor:pointer;">🔁 Replay</button>
    </div>
    <div id="card-grid" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(115px, 1fr)); gap:10px; font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; padding:4px;"></div>
    <script>
      const CARDS = {cards_json};
      const VB_LANG = "{vb_lang}";
      const grid = document.getElementById("card-grid");
      const statusEl = document.getElementById("lc-status");
      const replayBtn = document.getElementById("lc-replay-btn");
      let lastSpeak = null;
      let lastCardEl = null;
      {vb_js}

      async function speakCard(text, el) {{
        lastSpeak = text;
        lastCardEl = el;
        replayBtn.style.display = "inline-block";
        document.querySelectorAll(".ak-card").forEach(c => {{
          c.style.transform = "scale(1)";
          c.style.boxShadow = "0 2px 6px rgba(15,23,42,0.08)";
          c.style.borderColor = "#cbd5e1";
        }});
        if (el) {{
          el.style.transform = "scale(1.05)";
          el.style.boxShadow = "0 6px 16px rgba(30,64,175,0.22)";
          el.style.borderColor = "#2563eb";
        }}
        stopAksharaAudio();
        statusEl.style.color = "#1e3a8a";
        statusEl.innerText = "⏳ Loading Sushma voice for '" + text + "'...";
        try {{
          const item = await fetchVoiceboxWavUrl("aksharamala_phonics", text, VB_LANG, "normal");
          const aud = new Audio(item.url);
          _vbActiveAudio = aud;
          aud.onplay = () => {{ _notifyBus("speech_start"); statusEl.style.color = "#047857"; statusEl.innerText = "🔊 Playing Sushma: " + text; }};
          aud.onended = () => {{ _notifyBus("speech_end"); statusEl.style.color = "#1e3a8a"; statusEl.innerText = "✅ Finished: " + text + " (Tap again or click Replay)"; }};
          aud.onerror = () => {{ _notifyBus("speech_end"); statusEl.style.color = "#b91c1c"; statusEl.innerText = "⚠️ Playback error for " + text; }};
          await aud.play();
        }} catch (err) {{
          _notifyBus("speech_end");
          statusEl.style.color = "#b91c1c";
          statusEl.innerText = "⚠️ Voicebox error: " + (err && err.message ? err.message : err) + " — click Replay to retry";
        }}
      }}

      function replayLastCard() {{
        if (lastSpeak) speakCard(lastSpeak, lastCardEl);
      }}

      CARDS.forEach((item) => {{
        const div = document.createElement("div");
        div.className = "ak-card";
        div.style.cssText = "background:linear-gradient(145deg,#ffffff,#f0f9ff); border:2px solid #cbd5e1; border-radius:14px; padding:10px 8px; text-align:center; cursor:pointer; transition:all 0.18s ease; user-select:none;";
        div.innerHTML = `
          <div style="font-size:2rem; font-weight:800; color:#1e3a8a; line-height:1.2;">${{item.letter}}</div>
          <div style="font-size:0.82rem; font-weight:700; color:#0d9488; margin-top:4px;">${{item.sub || ""}}</div>
          <div style="font-size:0.74rem; color:#475569; margin-top:2px;">${{item.example || ""}}</div>
          <div style="font-size:0.7rem; color:#2563eb; margin-top:4px;">🔊 Tap to Hear</div>
        `;
        div.onclick = () => speakCard(item.speak || item.letter, div);
        grid.appendChild(div);
      }});
    </script>
    """
    components.html(html_code, height=height, scrolling=True)


def render_writing_pad(letter: str, stroke_hint: str, pad_id: str = "pad1") -> None:
    """Render an interactive HTML5 Canvas letter-tracing pad with ghost guide."""
    safe_letter = _html.escape(letter)
    safe_hint = _html.escape(stroke_hint)
    html_code = f"""
    <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:linear-gradient(135deg,#fffbeb 0%,#eff6ff 50%,#fdf2f8 100%); border:2.5px solid #f59e0b; border-radius:18px; padding:14px; box-shadow:0 6px 18px rgba(245,158,11,0.12);">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <span style="font-weight:800; color:#1e3a8a; font-size:0.98rem;">🎨 ✍️ Trace Letter: <b style="font-size:1.28rem; color:#db2777;">{safe_letter}</b></span>
        <div style="display:flex; gap:6px; flex-wrap:wrap;">
          <button onclick="setColor('#1e40af')" style="background:#1e40af;color:#fff;border:none;border-radius:8px;padding:5px 10px;cursor:pointer;font-size:0.78rem;font-weight:700;">Blue</button>
          <button onclick="setColor('#0d9488')" style="background:#0d9488;color:#fff;border:none;border-radius:8px;padding:5px 10px;cursor:pointer;font-size:0.78rem;font-weight:700;">Teal</button>
          <button onclick="setColor('#ea580c')" style="background:#ea580c;color:#fff;border:none;border-radius:8px;padding:5px 10px;cursor:pointer;font-size:0.78rem;font-weight:700;">Orange</button>
          <button onclick="setColor('#db2777')" style="background:#db2777;color:#fff;border:none;border-radius:8px;padding:5px 10px;cursor:pointer;font-size:0.78rem;font-weight:700;">Pink</button>
          <button onclick="setColor('#7c3aed')" style="background:#7c3aed;color:#fff;border:none;border-radius:8px;padding:5px 10px;cursor:pointer;font-size:0.78rem;font-weight:700;">Purple</button>
          <button onclick="clearPad()" style="background:#ef4444;color:#fff;border:none;border-radius:8px;padding:5px 10px;cursor:pointer;font-size:0.78rem;font-weight:700;">🗑️ Clear</button>
        </div>
      </div>
      <div style="position:relative; width:100%; height:195px; background:#fffdf7; border:2.5px dashed #f472b6; border-radius:14px; overflow:hidden;">
        <div style="position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-size:8.5rem; font-weight:600; font-family:'Noto Sans Telugu','Nirmala UI',sans-serif; color:rgba(99,102,241,0.22); pointer-events:none; user-select:none;">{safe_letter}</div>
        <canvas id="canvas_{pad_id}" width="520" height="195" style="width:100%; height:100%; cursor:crosshair; touch-action:none;"></canvas>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-top:10px;">
        <div style="font-size:0.84rem; color:#1e3a8a; font-weight:600;">💡 <b>Stroke Guide:</b> {safe_hint}</div>
        <button onclick="scoreTracing()" style="background:linear-gradient(135deg,#059669,#10b981);color:#fff;border:none;border-radius:10px;padding:7px 14px;cursor:pointer;font-size:0.84rem;font-weight:800;box-shadow:0 3px 10px rgba(16,185,129,0.25);">📊 Check My Tracing</button>
      </div>
      <div id="score_box_{pad_id}" style="margin-top:8px; padding:8px 12px; border-radius:10px; background:#f8fafc; border:1px solid #e2e8f0; font-size:0.86rem; font-weight:700; color:#334155;">
        ✍️ Trace over the dotted letter above, then click <b>Check My Tracing</b>!
      </div>
    </div>
    <script>
      const canvas = document.getElementById("canvas_{pad_id}");
      const ctx = canvas.getContext("2d");
      const scoreBox = document.getElementById("score_box_{pad_id}");
      let drawing = false;
      let strokeColor = "#1e40af";
      let strokes = [];
      let currentStroke = [];
      function setColor(c) {{ strokeColor = c; }}
      function clearPad() {{
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        strokes = [];
        currentStroke = [];
        scoreBox.style.background = "#f8fafc";
        scoreBox.style.borderColor = "#e2e8f0";
        scoreBox.style.color = "#334155";
        scoreBox.innerHTML = "✍️ Canvas cleared! Trace the letter and click <b>Check My Tracing</b>.";
      }}
      function getPos(e) {{
        const r = canvas.getBoundingClientRect();
        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const clientY = e.touches ? e.touches[0].clientY : e.clientY;
        return {{
          x: (clientX - r.left) * (canvas.width / r.width),
          y: (clientY - r.top) * (canvas.height / r.height)
        }};
      }}
      function start(e) {{
        drawing = true;
        const p = getPos(e);
        currentStroke = [p];
        ctx.beginPath();
        ctx.moveTo(p.x, p.y);
      }}
      function move(e) {{
        if (!drawing) return;
        e.preventDefault();
        const p = getPos(e);
        currentStroke.push(p);
        ctx.lineWidth = 8;
        ctx.lineCap = "round";
        ctx.strokeStyle = strokeColor;
        ctx.lineTo(p.x, p.y);
        ctx.stroke();
      }}
      function stop() {{
        if (drawing && currentStroke.length > 0) {{
          strokes.push(currentStroke);
        }}
        drawing = false;
        currentStroke = [];
      }}
      function scoreTracing() {{
        const validStrokes = strokes.filter(s => s.length >= 2);
        if (validStrokes.length === 0) {{
          scoreBox.style.background = "#fef2f2";
          scoreBox.style.borderColor = "#fca5a5";
          scoreBox.style.color = "#991b1b";
          scoreBox.innerHTML = "⚠️ <b>0%</b> — Please trace along the letter guide first!";
          return;
        }}
        const allPts = validStrokes.flat();
        let totalLen = 0;
        for (const s of validStrokes) {{
          for (let i = 1; i < s.length; i++) {{
            const dx = s[i].x - s[i - 1].x;
            const dy = s[i].y - s[i - 1].y;
            totalLen += Math.sqrt(dx * dx + dy * dy);
          }}
        }}
        if (allPts.length < 3 || totalLen < 45) {{
          scoreBox.style.background = "#fffbeb";
          scoreBox.style.borderColor = "#fcd34d";
          scoreBox.style.color = "#92400e";
          scoreBox.innerHTML = "🔄 <b>22.0%</b> (" + validStrokes.length + " stroke) — Too short! Draw a larger, complete letter over the guide.";
          return;
        }}
        const xs = allPts.map(p => p.x);
        const ys = allPts.map(p => p.y);
        const minX = Math.min(...xs), maxX = Math.max(...xs);
        const minY = Math.min(...ys), maxY = Math.max(...ys);
        const cx = (minX + maxX) / 2.0, cy = (minY + maxY) / 2.0;
        const targetCx = canvas.width / 2.0, targetCy = canvas.height / 2.0;
        const distNorm = Math.sqrt(Math.pow((cx - targetCx) / (canvas.width * 0.5), 2) + Math.pow((cy - targetCy) / (canvas.height * 0.5), 2));
        const centerScore = Math.max(0, 40.0 * (1.0 - Math.min(1.0, distNorm)));
        const spanH = (maxY - minY) / canvas.height;
        const spanW = (maxX - minX) / canvas.width;
        const hScore = (spanH >= 0.30 && spanH <= 0.90) ? 22.0 : Math.max(4.0, 22.0 * (1.0 - Math.abs(spanH - 0.55)));
        const wScore = (spanW >= 0.08 && spanW <= 0.65) ? 18.0 : Math.max(4.0, 18.0 * (1.0 - Math.abs(spanW - 0.25)));
        const lenScore = Math.min(20.0, (totalLen / 180.0) * 20.0);
        const acc = Math.round(Math.min(98.0, Math.max(10.0, centerScore + hScore + wScore + lenScore)) * 10) / 10;
        const passed = acc >= 65.0;
        if (acc >= 85.0) {{
          scoreBox.style.background = "#ecfdf5"; scoreBox.style.borderColor = "#6ee7b7"; scoreBox.style.color = "#065f46";
          scoreBox.innerHTML = "🌟 <b>" + acc + "%</b> (" + validStrokes.length + " strokes) — Great tracing of '{safe_letter}'! Well centered and smooth.";
        }} else if (passed) {{
          scoreBox.style.background = "#eff6ff"; scoreBox.style.borderColor = "#93c5fd"; scoreBox.style.color = "#1e40af";
          scoreBox.innerHTML = "👍 <b>" + acc + "%</b> (" + validStrokes.length + " strokes) — Good attempt on '{safe_letter}'! Keep strokes steady along the guide.";
        }} else {{
          scoreBox.style.background = "#fffbeb"; scoreBox.style.borderColor = "#fcd34d"; scoreBox.style.color = "#92400e";
          scoreBox.innerHTML = "🔄 <b>" + acc + "%</b> (" + validStrokes.length + " strokes) — Keep practicing! Center your strokes right over the dotted letter.";
        }}
      }}
      canvas.addEventListener("mousedown", start);
      canvas.addEventListener("mousemove", move);
      window.addEventListener("mouseup", stop);
      canvas.addEventListener("touchstart", start, {{passive:false}});
      canvas.addEventListener("touchmove", move, {{passive:false}});
      canvas.addEventListener("touchend", stop);
    </script>
    """
    components.html(html_code, height=330)


def _play_akshara_voicebox_clip(speak_text: str, label: str, language: str = "auto", key_suffix: str = "ak") -> None:
    """Trigger authentic Voicebox audio using exact preserved Sushma ID (s8dz6e36-b84e-4e89-a29d-sushmavoice01)."""
    c_norm, c_slow = st.columns([3.5, 1])
    rate_key = f"ak_vb_rate_{key_suffix}"
    with c_slow:
        slow_mode = st.checkbox("🐢 Slow", value=False, key=rate_key)
    rate_arg = "slow" if slow_mode else "normal"
    res = voice_cfg.get_section_voicebox_audio("aksharamala_phonics", speak_text, language=language, rate=rate_arg)
    if res.get("wav_bytes"):
        with c_norm:
            st.success(f"🔊 Playing **{res['voice_name']}** (`{res['voice_id']}`): {label}")
        st.audio(res["wav_bytes"], format="audio/wav", autoplay=True)
        components.html(
            "<script>try{new BroadcastChannel('akshara_audio_bus').postMessage({type:'speech_start'});setTimeout(()=>new BroadcastChannel('akshara_audio_bus').postMessage({type:'speech_end'}),4000);}catch(e){}</script>",
            height=0,
        )
    else:
        st.error(f"⚠️ **Voicebox ({res['voice_name']} • `{res['voice_id']}`):** {res['message']}")
        if st.button("🔁 Retry Audio", key=f"retry_vb_{key_suffix}"):
            st.rerun()


def render_telugu_aksharamala_poster_grid(max_items: int = 16) -> None:
    """Render all 16 Telugu vowel-chart positions (14 pure vowels + 2 markers అం, అః) with Voicebox Sushma audio."""
    am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
    hdr_path = os.path.join(am_dir, "te_header.png")
    if os.path.exists(hdr_path):
        st.image(hdr_path, use_container_width=True)

    st.markdown(
        """
        <style>
          div[data-testid="stImage"] img {
            border-radius: 16px;
            transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.25s ease;
          }
          div[data-testid="stImage"] img:hover {
            transform: translateY(-6px) scale(1.04) rotate(-1deg);
            box-shadow: 0 12px 24px rgba(30, 58, 138, 0.22);
          }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        "Traditional School-Primer Vowel Chart (16 positions): **14 Pure Vowels** (`అ–ఔ`) + "
        "**2 Dual-Role `ఉభయాక్షర` Markers** (`అం`, `అః`)."
    )

    achulu_items = [
        ("te_01.png", "అ", "అమ్మ", "Pure Vowel"),
        ("te_02.png", "ఆ", "ఆవు", "Pure Vowel"),
        ("te_03.png", "ఇ", "ఇల్లు", "Pure Vowel"),
        ("te_04.png", "ఈ", "ఈగ", "Pure Vowel"),
        ("te_05.png", "ఉ", "ఉడుత", "Pure Vowel"),
        ("te_06.png", "ఊ", "ఊయల", "Pure Vowel"),
        ("te_07.png", "ఋ", "ఋషి", "Pure Vowel"),
        (None if False else "te_ruu.png", "ౠ", "పితౄణం (Rare)", "Pure Vowel"),
        ("te_08.png", "ఎ", "ఎలుక", "Pure Vowel"),
        ("te_09.png", "ఏ", "ఏనుగు", "Pure Vowel"),
        ("te_10.png", "ఐ", "ఐదు", "Pure Vowel"),
        ("te_11.png", "ఒ", "ఒంటె", "Pure Vowel"),
        ("te_12.png", "ఓ", "ఓడ", "Pure Vowel"),
        ("te_13.png", "ఔ", "ఔషధము", "Pure Vowel"),
        ("te_14.png", "అం", "అందం", "Marker (అనుస్వారం)"),
        ("te_15.png", "అః", "దుఃఖం", "Marker (విసర్గ)"),
    ]
    achulu_items = achulu_items[:max(1, min(len(achulu_items), max_items))]
    st.markdown('<div style="background:#fffdf2; border:2px solid #fde68a; border-radius:20px; padding:14px;">', unsafe_allow_html=True)
    for row_start in range(0, len(achulu_items), 4):
        cols = st.columns(4, gap="small")
        for idx, (fname, letter, word, cat_label) in enumerate(achulu_items[row_start:row_start + 4]):
            with cols[idx]:
                fp = os.path.join(am_dir, fname) if fname else ""
                if fp and os.path.exists(fp):
                    st.image(fp, use_container_width=True)
                else:
                    st.markdown(
                        f'<div style="background:#fef3c7;border:2px dashed #f59e0b;border-radius:14px;'
                        f'padding:14px 6px;text-align:center;min-height:92px;display:flex;flex-direction:column;'
                        f'justify-content:center;align-items:center;font-family:\'Noto Sans Telugu\',\'Nirmala UI\',sans-serif;">'
                        f'<div style="font-size:2.35rem;font-weight:600;color:#92400e;line-height:1.15;">{letter}</div>'
                        f'<div style="font-size:0.74rem;font-weight:700;color:#b45309;margin-top:4px;">{word}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                st.caption(f"{cat_label}")
                if st.button(f"🔊 {letter}", key=f"te_poster_snd_{row_start + idx}", use_container_width=True):
                    st.session_state["akshara_vb_last"] = (f"{letter}, {word.split(' (')[0]}", f"{letter} — {word}")
    st.markdown("</div>", unsafe_allow_html=True)

    last_vb = st.session_state.get("akshara_vb_last")
    if last_vb:
        _play_akshara_voicebox_clip(last_vb[0], last_vb[1], language="te", key_suffix="te_ach")


_TELUGU_ACHULU_PNG_MAP: Dict[str, str] = {
    "అ": "te_01.png", "ఆ": "te_02.png", "ఇ": "te_03.png", "ఈ": "te_04.png",
    "ఉ": "te_05.png", "ఊ": "te_06.png", "ఋ": "te_07.png", "ౠ": "te_ruu.png",
    "ఎ": "te_08.png", "ఏ": "te_09.png", "ఐ": "te_10.png", "ఒ": "te_11.png",
    "ఓ": "te_12.png", "ఔ": "te_13.png", "అం": "te_14.png", "అః": "te_15.png",
    "క": "te_hal_01.png", "ఖ": "te_hal_02.png", "గ": "te_hal_03.png", "ఘ": "te_hal_04.png", "ఙ": "te_hal_05.png",
    "చ": "te_hal_06.png", "ఛ": "te_hal_07.png", "జ": "te_hal_08.png", "ఝ": "te_hal_09.png", "ఞ": "te_hal_10.png",
    "ట": "te_hal_11.png", "ఠ": "te_hal_12.png", "డ": "te_hal_13.png", "ఢ": "te_hal_14.png", "ణ": "te_hal_15.png",
    "త": "te_hal_16.png", "థ": "te_hal_17.png", "ద": "te_hal_18.png", "ధ": "te_hal_19.png", "న": "te_hal_20.png",
    "ప": "te_hal_21.png", "ఫ": "te_hal_22.png", "బ": "te_hal_23.png", "భ": "te_hal_24.png", "మ": "te_hal_25.png",
    "య": "te_hal_26.png", "ర": "te_hal_27.png", "ల": "te_hal_28.png", "వ": "te_hal_29.png",
    "శ": "te_hal_30.png", "ష": "te_hal_31.png", "స": "te_hal_32.png", "హ": "te_hal_33.png",
    "ళ": "te_hal_34.png", "క్ష": "te_hal_35.png", "ఱ": "te_hal_36.png",
}

_TELUGU_LETTER_EMOJI_MAP: Dict[str, str] = {
    "అ": "👩", "ఆ": "🐄", "ఇ": "🏠", "ఈ": "🪰", "ఉ": "🐿️", "ఊ": "🪵", "ఋ": "🧘", "ౠ": "📜",
    "ఎ": "🐭", "ఏ": "🐘", "ఐ": "5️⃣", "ఒ": "🐪", "ఓ": "🚢", "ఔ": "💊", "అం": "🛍️", "అః": "😔",
    "క": "🪷", "ఖ": "⚔️", "గ": "🔔", "ఘ": "🏺", "ఙ": "📚",
    "చ": "☸️", "ఛ": "☂️", "జ": "🎀", "ఝ": "🐟", "ఞ": "💡",
    "ట": "🍅", "ఠ": "🗣️", "డ": "📦", "ఢ": "🥁", "ణ": "🪕",
    "త": "😊", "థ": "🛞", "ద": "💐", "ధ": "🏹", "న": "🦊",
    "ప": "📋", "ఫ": "🍎", "బ": "⚽", "భ": "🏛️", "మ": "🛏️",
    "య": "⚙️", "ర": "☀️", "ల": "🌿", "వ": "🕸️",
    "శ": "🐚", "ష": "🐝", "స": "🧼", "హ": "🦢",
    "ళ": "🔒", "క్ష": "🔤", "ఱ": "🐎",
}


def render_telugu_all_52_letters_grid() -> None:
    """Render ALL 52 Telugu school-primer letters with real images / colorful illustrated cards and Sushma audio."""
    import aksharamitra_engine as _eng

    am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
    hdr_path = os.path.join(am_dir, "te_header.png")
    if os.path.exists(hdr_path):
        st.image(hdr_path, use_container_width=True)

    st.markdown(
        """
        <style>
          div[data-testid="stImage"] img {
            border-radius: 16px;
            transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.25s ease;
          }
          div[data-testid="stImage"] img:hover {
            transform: translateY(-6px) scale(1.04) rotate(-1deg);
            box-shadow: 0 12px 24px rgba(30, 58, 138, 0.22);
          }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        "**పూర్తి తెలుగు వర్ణమాల (All 52 School-Primer Chart Letters):** "
        "14 Pure Vowels (`అ–ఔ`) + 2 Vowel-Row Markers (`అం, అః`) + 35 Atomic Consonants + 1 Conjunct (`క్ష`). "
        "Tap any letter card to hear Sushma!"
    )
    filt = st.radio(
        "Quick Segregation Filter:",
        [
            "All 52 Letters (పూర్తి వర్ణమాల)",
            "అచ్చులు & ఉభయాక్షరాలు (16)",
            "హల్లులు — All Consonants (36)",
            "అల్పప్రాణాలు (Unaspirated)",
            "మహాప్రాణాలు (Aspirated Breath)",
        ],
        horizontal=True,
        key="te_all52_filter",
    )

    items: List[Dict[str, str]] = []
    if filt.startswith("All 52") or filt.startswith("అచ్చులు"):
        for a in _eng.TELUGU_ACHULU:
            cat_lbl = "Marker" if a.get("category") == "ubhayakshara_marker" else "Vowel"
            items.append({
                "letter": a["letter"],
                "trans": a["trans"],
                "badge": cat_lbl,
                "example": a["example"].split(" (")[0],
                "bg": "linear-gradient(135deg,#fef9c3,#fde68a)" if cat_lbl == "Marker" else "linear-gradient(135deg,#fffbeb,#fef3c7)",
                "border": "#f59e0b" if cat_lbl == "Marker" else "#fbbf24",
            })
    if filt.startswith("All 52") or filt.startswith("హల్లులు") or filt.startswith("అల్ప") or filt.startswith("మహా"):
        for h in _eng.TELUGU_HALLULU:
            is_maha = bool(h.get("is_mahaprana"))
            if filt.startswith("అల్ప") and (is_maha or h.get("category") == "conjunct"):
                continue
            if filt.startswith("మహా") and not is_maha:
                continue
            is_conj = h.get("category") == "conjunct"
            badge = "Conjunct" if is_conj else ("Maha" if is_maha else "Alpa")
            items.append({
                "letter": h["letter"],
                "trans": h["trans"],
                "badge": badge,
                "example": h["example"].split(" (")[0],
                "bg": "linear-gradient(135deg,#ffe4e6,#fecdd3)" if is_conj else ("linear-gradient(135deg,#ffedd5,#fed7aa)" if is_maha else "linear-gradient(135deg,#e0f2fe,#bae6fd)"),
                "border": "#fb7185" if is_conj else ("#fb923c" if is_maha else "#38bdf8"),
            })

    for row_start in range(0, len(items), 6):
        cols = st.columns(6, gap="small")
        for idx, it in enumerate(items[row_start:row_start + 6]):
            with cols[idx]:
                png_name = _TELUGU_ACHULU_PNG_MAP.get(it["letter"])
                fp = os.path.join(am_dir, png_name) if png_name else ""
                if fp and os.path.exists(fp):
                    st.image(fp, use_container_width=True)
                    st.caption(f"{it['trans']} • {it['badge']}")
                else:
                    art = _TELUGU_LETTER_EMOJI_MAP.get(it["letter"], "🌟")
                    st.markdown(
                        f'<div style="background:{it["bg"]};border:2px solid {it["border"]};border-radius:14px;'
                        f'padding:10px 4px;text-align:center;min-height:112px;display:flex;flex-direction:column;'
                        f'justify-content:center;align-items:center;font-family:\'Noto Sans Telugu\',\'Nirmala UI\',sans-serif;">'
                        f'<div style="font-size:1.7rem;line-height:1.05;">{art}</div>'
                        f'<div style="font-size:1.95rem;font-weight:600;color:#1e3a8a;line-height:1.15;">{it["letter"]}</div>'
                        f'<div style="font-size:0.72rem;font-weight:700;color:#334155;">{it["trans"]} • {it["badge"]}</div>'
                        f'<div style="font-size:0.7rem;font-weight:700;color:#0f172a;">{it["example"]}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                if st.button(f"🔊 {it['letter']}", key=f"te_all52_btn_{row_start + idx}_{it['letter']}", use_container_width=True):
                    st.session_state["akshara_vb_all52_last"] = (f"{it['letter']}, {it['example']}", f"{it['letter']} ({it['trans']}) — {it['example']}")

    last_52 = st.session_state.get("akshara_vb_all52_last")
    if last_52:
        _play_akshara_voicebox_clip(last_52[0], last_52[1], language="te", key_suffix="te_all52")


def render_telugu_hallulu_varga_grid(hallulu_list: List[Dict[str, Any]], only_mahaprana: bool = False) -> None:
    """Render Telugu Hallulu grouped by articulation Varga with colorful illustrated cards and Sushma Voicebox playback."""
    filtered = [h for h in hallulu_list if (not only_mahaprana or h.get("is_mahaprana"))]
    if not filtered:
        st.info("No consonants match the current filter in this class range.")
        return

    st.caption(
        "Grouped by place of articulation (**వర్గాలు**). "
        "Note: **క్ష** is identified as a **Conjunct (`క్ + ష్ + అ`)**, included in the 52-character school-primer chart by convention."
    )

    groups: List[tuple] = []
    seen_groups: Dict[str, List[Dict[str, Any]]] = {}
    for item in filtered:
        v_raw = str(item.get("varga", "Other"))
        g_name = v_raw.split(" (")[0] if " (" in v_raw else v_raw
        if g_name not in seen_groups:
            seen_groups[g_name] = []
            groups.append((g_name, seen_groups[g_name]))
        seen_groups[g_name].append(item)

    am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
    for g_idx, (g_name, items) in enumerate(groups):
        st.markdown(f"**{g_name}**")
        cols = st.columns(min(5, max(1, len(items))), gap="small")
        for i, h in enumerate(items):
            col = cols[i % len(cols)]
            is_conj = h.get("category") == "conjunct" or h["letter"] == "క్ష"
            badge = "🔗 Conjunct" if is_conj else ("💨 Maha" if h.get("is_mahaprana") else "Alpa")
            png_name = _TELUGU_ACHULU_PNG_MAP.get(h["letter"])
            fp = os.path.join(am_dir, png_name) if png_name else ""
            with col:
                if fp and os.path.exists(fp):
                    st.image(fp, use_container_width=True)
                    st.caption(f"{h['trans']} • {badge}")
                else:
                    bg = "linear-gradient(135deg,#ffe4e6,#fecdd3)" if is_conj else ("linear-gradient(135deg,#ffedd5,#fed7aa)" if h.get("is_mahaprana") else "linear-gradient(135deg,#e0f2fe,#bae6fd)")
                    border = "#fb7185" if is_conj else ("#fb923c" if h.get("is_mahaprana") else "#38bdf8")
                    art = _TELUGU_LETTER_EMOJI_MAP.get(h["letter"], "🌟")
                    st.markdown(
                        f'<div style="background:{bg};border:2px solid {border};border-radius:14px;padding:10px 6px;text-align:center;font-family:\'Noto Sans Telugu\',\'Nirmala UI\',sans-serif;">'
                        f'<div style="font-size:1.65rem;line-height:1.05;">{art}</div>'
                        f'<div style="font-size:1.85rem;font-weight:600;color:#1e3a8a;line-height:1.15;">{h["letter"]}</div>'
                        f'<div style="font-size:0.74rem;font-weight:700;color:#334155;">{h["trans"]} • {badge}</div>'
                        f'<div style="font-size:0.72rem;font-weight:700;color:#0f172a;margin-top:2px;">{h["example"].split(" (")[0]}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                if st.button(f"🔊 {h['letter']}", key=f"te_hal_btn_{g_idx}_{i}_{h['letter']}", use_container_width=True):
                    ex_word = h["example"].split(" (")[0]
                    st.session_state["akshara_vb_hal_last"] = (f"{h['letter']}, {ex_word}", f"{h['letter']} — {h['example']}")

    last_hal = st.session_state.get("akshara_vb_hal_last")
    if last_hal:
        _play_akshara_voicebox_clip(last_hal[0], last_hal[1], language="te", key_suffix="te_hal")


def render_telugu_listening_quiz_and_confusables(
    student: Dict[str, Any],
    class_achulu: List[Dict[str, str]],
    class_hallulu: List[Dict[str, Any]],
    active_cls: str,
) -> None:
    """Render Sound-to-Letter Listening Quiz with 2-attempt Confirmed Proficiency, Weak-Letter Retry & Confusable Drill."""
    import random
    import aksharamitra_engine as _eng

    mastery = learn_engine.get_telugu_akshara_mastery_status(student.get("student_id", ""))
    weak_letters = mastery.get("active_weak_letters", [])

    # Mastery Status Banner
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Attempts", str(mastery["total_attempts"]))
    m2.metric(
        "Latest Practice Score",
        f"{mastery['latest_practice_score']:.0f}%" if mastery["latest_practice_score"] is not None else "—",
    )
    m3.metric("Passing Rounds (≥80%)", f"{mastery['passing_attempts']} / 2")
    m4.metric(
        "Proficiency Status",
        "✅ Confirmed" if mastery["confirmed_proficiency"] else "🎯 In Progress",
    )

    if weak_letters:
        st.warning(f"🔁 **Weak Letters Needing 2 Correct Retries:** {' , '.join(weak_letters)}")

    pool = list(class_achulu) + list(class_hallulu)
    if len(pool) < 4:
        pool = list(_eng.TELUGU_ACHULU[:6])

    mode_col1, mode_col2 = st.columns([2, 1])
    with mode_col1:
        quiz_mode = st.radio(
            "Practice Mode:",
            ["🎧 Standard Listening Quiz (5 Letters)", "🔁 Practice Weak Letters"] if weak_letters else ["🎧 Standard Listening Quiz (5 Letters)"],
            horizontal=True,
            key=f"te_quiz_mode_{active_cls}",
        )
    with mode_col2:
        if st.button("🔄 New 5-Letter Round", key=f"te_quiz_reset_{active_cls}", use_container_width=True):
            for k in (f"te_q_items_{active_cls}", f"te_q_submitted_{active_cls}"):
                st.session_state.pop(k, None)
            st.rerun()

    q_state_key = f"te_q_items_{active_cls}"
    if q_state_key not in st.session_state:
        rng = random.Random()
        if "Weak Letters" in quiz_mode and weak_letters:
            weak_pool = [p for p in pool if p["letter"] in weak_letters] or pool
            targets = [rng.choice(weak_pool) for _ in range(min(5, len(weak_pool)))]
            while len(targets) < 5:
                targets.append(rng.choice(pool))
        else:
            targets = rng.sample(pool, k=min(5, len(pool)))
        q_items = []
        all_letters = [p["letter"] for p in pool]
        for t in targets:
            distractors = [l for l in all_letters if l != t["letter"]]
            opts = [t["letter"]] + rng.sample(distractors, k=min(3, len(distractors)))
            rng.shuffle(opts)
            q_items.append({"target": t["letter"], "trans": t["trans"], "example": t["example"], "options": opts})
        st.session_state[q_state_key] = q_items

    q_items = st.session_state[q_state_key]
    answers: Dict[int, str] = {}
    for idx, q in enumerate(q_items):
        qc1, qc2 = st.columns([1.2, 2.8])
        with qc1:
            if st.button(f"🔊 Hear Letter #{idx + 1}", key=f"te_q_play_{active_cls}_{idx}", use_container_width=True):
                st.session_state["te_q_vb_last"] = (q["target"], f"Quiz Item #{idx + 1}")
        with qc2:
            answers[idx] = st.radio(
                f"Select the letter you heard (#{idx + 1}):",
                q["options"],
                horizontal=True,
                key=f"te_q_ans_{active_cls}_{idx}",
            )

    if st.session_state.get("te_q_vb_last"):
        ql_txt, ql_lbl = st.session_state["te_q_vb_last"]
        _play_akshara_voicebox_clip(ql_txt, ql_lbl, language="te", key_suffix="te_quiz")

    if st.button("✅ Submit Listening Round", key=f"te_q_submit_{active_cls}", type="primary"):
        correct_items: List[str] = []
        missed_items: List[str] = []
        for idx, q in enumerate(q_items):
            if answers.get(idx) == q["target"]:
                correct_items.append(q["target"])
            else:
                missed_items.append(q["target"])
        score_pct = round((len(correct_items) / max(1, len(q_items))) * 100.0, 1)
        act_type = "Telugu Akshara Weak-Letter Retry" if "Weak Letters" in quiz_mode else "Telugu Akshara Listening Quiz"
        res = learn_engine.record_learning_activity(
            student_id=student["student_id"],
            module_name="Aksharamala",
            activity_type=act_type,
            language="Telugu",
            difficulty=active_cls,
            score_pct=score_pct,
            weak_items=missed_items,
            details={"correct_items": correct_items, "class_level": active_cls},
            student_name=student.get("name", ""),
            grade=student.get("grade", active_cls),
            user_email=student.get("email", ""),
        )
        updated_mastery = learn_engine.get_telugu_akshara_mastery_status(student.get("student_id", ""))
        prof_msg = (
            "✅ Confirmed (2+ passing attempts)"
            if updated_mastery["confirmed_proficiency"]
            else f"🎯 {updated_mastery['passing_attempts']}/2 passing attempts (≥80% required)"
        )
        st.info(
            f"**Practice Score:** {score_pct:.0f}% ({len(correct_items)}/{len(q_items)}). "
            f"**Confirmed Proficiency:** {prof_msg}"
        )
        if missed_items:
            st.warning(f"Added to Weak-Letter Retry Queue: {', '.join(missed_items)}")
        ui_comp_res = res
        _celebrate_reward(ui_comp_res, act_type)

    if mastery["retry_history"]:
        with st.expander("📜 Recent Aksharamala Quiz & Retry History"):
            st.dataframe(
                pd.DataFrame([
                    {
                        "Activity": h["activity_type"],
                        "Score (%)": h["score_pct"],
                        "Missed": ", ".join(h["weak_items"]) or "None",
                        "Cleared": ", ".join(h["correct_items"]) or "—",
                        "Timestamp": h["created_at"],
                    }
                    for h in mastery["retry_history"]
                ]),
                use_container_width=True,
                hide_index=True,
            )

    st.markdown("---")
    st.markdown("##### 🔍 Confusable-Letter Discrimination Drill (స/శ/ష, న/ణ, ల/ళ, ర/ఱ)")
    for c_idx, pair in enumerate(_eng.TELUGU_CONFUSABLE_PAIRS):
        pc1, pc2 = st.columns([3, 1])
        with pc1:
            st.markdown(f"**{pair['group']}:** `{pair['letters']}` — {pair['tip']}")
        with pc2:
            if st.button("🔊 Compare", key=f"te_conf_btn_{c_idx}", use_container_width=True):
                speak_seq = pair["letters"].replace("•", ",").replace("/", ",")
                st.session_state["te_conf_vb_last"] = (speak_seq, pair["group"])
    if st.session_state.get("te_conf_vb_last"):
        ct, cl = st.session_state["te_conf_vb_last"]
        _play_akshara_voicebox_clip(ct, cl, language="te", key_suffix="te_conf")


def render_guninthalu_quiz_widget(student: Dict[str, Any], active_cls: str) -> None:
    """Render interactive 5-question Gunintham Matra-combination practice quiz with Sushma audio."""
    import aksharamitra_engine as _eng

    q_key = f"te_gun_q_{active_cls}"
    c_top1, c_top2 = st.columns([2.5, 1])
    with c_top1:
        st.markdown("##### 🎯 Gunintham Builder Practice (గుణింతాల అభ్యాసం)")
    with c_top2:
        if st.button("🔄 New Round", key=f"te_gun_reset_{active_cls}", use_container_width=True):
            st.session_state.pop(q_key, None)
            st.rerun()

    if q_key not in st.session_state:
        st.session_state[q_key] = _eng.generate_guninthalu_quiz_items(count=5)

    q_items = st.session_state[q_key]
    answers: Dict[int, str] = {}
    for idx, q in enumerate(q_items):
        qc1, qc2 = st.columns([1.4, 2.6])
        with qc1:
            st.markdown(f"**{idx + 1}. `{q['consonant']}` + {q['marker_name']}**")
            if st.button(f"🔊 Hear", key=f"te_gun_snd_{active_cls}_{idx}", use_container_width=True):
                st.session_state["te_gun_vb_last"] = (q["target"], f"{q['consonant']} + {q['marker_name']}")
        with qc2:
            answers[idx] = st.radio(
                f"Pick syllable #{idx + 1}:",
                q["options"],
                horizontal=True,
                key=f"te_gun_ans_{active_cls}_{idx}",
            )

    if st.session_state.get("te_gun_vb_last"):
        gt, gl = st.session_state["te_gun_vb_last"]
        _play_akshara_voicebox_clip(gt, gl, language="te", key_suffix="te_gun_q")

    if st.button("✅ Submit Guninthalu Quiz", key=f"te_gun_sub_{active_cls}", type="primary"):
        correct_items, missed_items = [], []
        for idx, q in enumerate(q_items):
            if answers.get(idx) == q["target"]:
                correct_items.append(q["target"])
            else:
                missed_items.append(q["target"])
        score_pct = round((len(correct_items) / max(1, len(q_items))) * 100.0, 1)
        res = learn_engine.record_learning_activity(
            student_id=student["student_id"],
            module_name="Aksharamala",
            activity_type="Telugu Guninthalu Quiz",
            language="Telugu",
            difficulty=active_cls,
            score_pct=score_pct,
            weak_items=missed_items,
            details={"correct_items": correct_items, "class_level": active_cls},
            student_name=student.get("name", ""),
            grade=student.get("grade", active_cls),
            user_email=student.get("email", ""),
        )
        _celebrate_reward(res, "Telugu Guninthalu Quiz")


def render_ottulu_practice_widget(student: Dict[str, Any], active_cls: str) -> None:
    """Render interactive Ottulu Sushma audio cards and Dvitva vs Samyukta classification quiz."""
    import random as _rand
    import aksharamitra_engine as _eng

    ottu_list = _eng.generate_ottulu_examples()
    st.markdown("##### 🔊 Tap Any Ottu Word to Hear Sushma")
    cols = st.columns(4, gap="small")
    for idx, item in enumerate(ottu_list[:8]):
        w_te = item["word"].split(" (")[0]
        with cols[idx % 4]:
            if st.button(f"🔊 {item['combined']} • {w_te}", key=f"te_ottu_btn_{active_cls}_{idx}", use_container_width=True):
                st.session_state["te_ottu_vb_last"] = (w_te, f"{item['combined']} — {item['word']}")

    if st.session_state.get("te_ottu_vb_last"):
        ot, ol = st.session_state["te_ottu_vb_last"]
        _play_akshara_voicebox_clip(ot, ol, language="te", key_suffix="te_ottu")

    q_key = f"te_ottu_q_{active_cls}"
    if q_key not in st.session_state:
        st.session_state[q_key] = _rand.sample(ottu_list, k=min(5, len(ottu_list)))
    q_items = st.session_state[q_key]

    with st.expander("🎯 Ottulu Quiz: Dvitvaksharam (Same Consonant) vs Samyuktaksharam (Different Consonants)"):
        answers: Dict[int, str] = {}
        for idx, q in enumerate(q_items):
            answers[idx] = st.radio(
                f"{idx + 1}. `{q['combined']}` in **{q['word']}** is:",
                ["Dvitvaksharam (ద్విత్వాక్షరం)", "Samyuktaksharam (సంయుక్తాక్షరం)"],
                horizontal=True,
                key=f"te_ottu_q_ans_{active_cls}_{idx}",
            )
        if st.button("✅ Submit Ottulu Quiz", key=f"te_ottu_q_sub_{active_cls}", type="primary"):
            correct_items, missed_items = [], []
            for idx, q in enumerate(q_items):
                if answers.get(idx) == q["type"]:
                    correct_items.append(q["combined"])
                else:
                    missed_items.append(q["combined"])
            score_pct = round((len(correct_items) / max(1, len(q_items))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Aksharamala",
                activity_type="Telugu Ottulu Quiz",
                language="Telugu",
                difficulty=active_cls,
                score_pct=score_pct,
                weak_items=missed_items,
                details={"correct_items": correct_items, "class_level": active_cls},
                student_name=student.get("name", ""),
                grade=student.get("grade", active_cls),
                user_email=student.get("email", ""),
            )
            _celebrate_reward(res, "Telugu Ottulu Quiz")


def render_english_alphabet_module(student: Dict[str, Any], max_letters: int = 26) -> None:
    """Render A-Z illustrated poster grid with Voicebox Sushma audio, tracing & quiz."""
    st.markdown("#### 🔤 English Alphabet & Phonics Explorer (Letter Names vs. Sounds)")
    am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
    hdr_path = os.path.join(am_dir, "en_header.png")
    if os.path.exists(hdr_path):
        st.image(hdr_path, use_container_width=True)

    filt = st.radio(
        "Filter Letters:",
        ["All (A–Z)", "Vowels Only (A, E, I, O, U)", "Consonants Only"],
        horizontal=True,
        key="en_alpha_filter",
    )
    alpha_list = curr_data.ENGLISH_ALPHABET[:max(1, min(26, max_letters))]
    if "Vowels" in filt:
        alpha_list = [a for a in alpha_list if a["is_vowel"]]
    elif "Consonants" in filt:
        alpha_list = [a for a in alpha_list if not a["is_vowel"]]

    st.markdown('<div style="background:#fffdf2; border:2px solid #fde68a; border-radius:20px; padding:14px;">', unsafe_allow_html=True)
    for row_start in range(0, len(alpha_list), 6):
        cols = st.columns(6, gap="small")
        for idx, item in enumerate(alpha_list[row_start:row_start + 6]):
            with cols[idx]:
                fp = os.path.join(am_dir, f"en_{item['upper']}.png")
                if os.path.exists(fp):
                    st.image(fp, use_container_width=True)
                if st.button(f"🔊 {item['upper']}{item['lower']}", key=f"en_poster_snd_{item['upper']}", use_container_width=True):
                    spoken_prompt = voice_cfg.format_phonics_teacher_prompt(
                        item["upper"], item["word"], item.get("sound", "")
                    )
                    st.session_state["en_vb_last"] = (spoken_prompt, f"{item['upper']} — {item['sound']} ({item['word']})")
    st.markdown("</div>", unsafe_allow_html=True)

    last_en_vb = st.session_state.get("en_vb_last")
    if last_en_vb:
        _play_akshara_voicebox_clip(last_en_vb[0], last_en_vb[1], language="en", key_suffix="en_az")

    en_mastery = learn_engine.get_english_phonics_mastery_status(student.get("student_id", ""))
    em1, em2, em3, em4 = st.columns(4)
    em1.metric("English Attempts", str(en_mastery["total_attempts"]))
    em2.metric(
        "Latest Practice Score",
        f"{en_mastery['latest_practice_score']:.0f}%" if en_mastery["latest_practice_score"] is not None else "—",
    )
    em3.metric("Passing Rounds (≥80%)", f"{en_mastery['passing_attempts']} / 2")
    em4.metric("English Phonics Status", "✅ Confirmed" if en_mastery["confirmed_proficiency"] else "🎯 In Progress")
    if en_mastery["active_weak_items"]:
        st.warning(f"🔁 **English Letters/Sounds Needing Practice:** {', '.join(en_mastery['active_weak_items'])}")

    scoped_alpha = curr_data.ENGLISH_ALPHABET[:max(1, min(26, max_letters))]
    c_pad, c_quiz = st.columns([1.1, 1], gap="large")
    with c_pad:
        st.markdown("##### ✍️ English Letter Writing Practice")
        scoped_labels = [f"{a['upper']} ({a['lower']}) — {a['word']}" for a in scoped_alpha]
        chosen_l = st.selectbox(
            f"Choose a letter to trace ({len(scoped_labels)} in this class):",
            scoped_labels,
            key="en_trace_sel",
        )
        idx = scoped_labels.index(chosen_l)
        item = scoped_alpha[idx]
        render_tracing_pad_with_scoring(student, item["upper"], "English", item["stroke_hint"], pad_id="en_pad")

    with c_quiz:
        import akshara_games_catalog as _gc
        st.markdown("##### 🎯 Quick Letter & Sound Check")
        q_item = scoped_alpha[idx]
        raw_opts = [q_item["word"]] + [
            a["word"] for a in scoped_alpha if a["upper"] != q_item["upper"]
        ][:3]
        opts = _gc.shuffle_exam_options(f"en_alpha_{q_item['upper']}", raw_opts, q_item["word"])
        ans = st.radio(
            f"Which word starts with the letter **{q_item['upper']}** ({q_item['sound']})?",
            opts,
            index=None,
            key=f"en_alpha_quiz_ans_{q_item['upper']}",
        )
        if st.button("✅ Check Letter Answer", key="btn_en_alpha_check", type="primary", use_container_width=True):
            if ans is None:
                st.warning("Please select an option (A, B, C, or D) before checking!")
            else:
                is_ok = ans == q_item["word"]
                score = 100.0 if is_ok else 40.0
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"],
                    module_name="Aksharamala",
                    activity_type="English Alphabet Practice",
                    language="English",
                    difficulty="Beginner",
                    score_pct=score,
                    weak_items=[] if is_ok else [q_item["upper"]],
                    details={"correct_items": [q_item["upper"]] if is_ok else []},
                    student_name=student["name"],
                    grade=student["grade"],
                    user_email=student["email"],
                )
                if is_ok:
                    _celebrate_reward(res, f"Letter {q_item['upper']} Practice")
                else:
                    st.warning(f"Almost! **{q_item['upper']}** is for **{q_item['word']}** ({q_item['emoji']}).")


# ============================================================================
# MODULE 3: INTERACTIVE PHONICS BLENDING & LISTENING LAB
# ============================================================================

def render_phonics_blending_and_quiz(student: Dict[str, Any], locked_language: str = "") -> None:
    """Render interactive Phonics Sound Blending, Segmentation & Listening Quiz."""
    st.markdown("#### 🔊 Interactive Sound Blending & Phoneme Lab")
    if locked_language in ("English", "Telugu"):
        p_lang = locked_language
    else:
        p_lang = st.radio("Select Language for Blending:", ["English", "Telugu"], horizontal=True, key="phon_blend_lang")
    exercises = curr_data.PHONICS_BLENDING_EXERCISES[p_lang]
    tts_code = "te-IN" if p_lang == "Telugu" else "en-IN"

    ex_labels = [f"{ex['emoji']} {ex['word']} ({ex['level']})" for ex in exercises]
    sel_ex = st.selectbox("Choose a word to blend sounds:", ex_labels, key="phon_blend_sel")
    ex = exercises[ex_labels.index(sel_ex)]

    spoken_parts = [voice_cfg.format_phoneme_tile_prompt(p, p_lang) for p in ex["parts"]]
    parts_json = json.dumps(list(zip(ex["parts"], spoken_parts)), ensure_ascii=False)
    word_json = json.dumps(ex["word"], ensure_ascii=False)
    vb_lang = "te" if p_lang == "Telugu" else "en"
    vb_js = voice_cfg.get_voicebox_client_js_snippet()
    blend_html = f"""
    <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:#f0fdf4; border:2px solid #86efac; border-radius:14px; padding:16px;">
      <div style="font-size:0.9rem; color:#166534; font-weight:700; margin-bottom:10px;">
        Step 1: Tap each sound tile (Sushma Voicebox) &nbsp;➔&nbsp; Step 2: Tap "Blend Full Word!"
      </div>
      <div id="tiles" style="display:flex; gap:10px; flex-wrap:wrap; align-items:center; margin-bottom:12px;"></div>
      <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
        <button onclick="speakWord('normal')" style="background:#0d9488; color:white; border:none; border-radius:10px; padding:10px 18px; font-weight:800; font-size:1rem; cursor:pointer;">
          🔊 Blend Full Word: {ex['emoji']} {_html.escape(ex['word'])}
        </button>
        <button onclick="speakWord('slow')" style="background:#1e40af; color:white; border:none; border-radius:10px; padding:10px 14px; font-weight:800; font-size:0.9rem; cursor:pointer;">
          🐢 Slow Blend
        </button>
      </div>
      <div id="blend-status" style="font-size:0.82rem; color:#0f766e; font-weight:700; margin-top:8px;"></div>
      <div style="font-size:0.84rem; color:#334155; margin-top:6px;">💡 {_html.escape(ex['tip'])}</div>
    </div>
    <script>
      const PARTS = {parts_json};
      const WORD = {word_json};
      const VB_LANG = "{vb_lang}";
      const container = document.getElementById("tiles");
      const statusEl = document.getElementById("blend-status");
      {vb_js}
      async function speakVb(txt, label, rateMode) {{
        stopAksharaAudio();
        statusEl.style.color = "#0f766e";
        statusEl.innerText = "⏳ Sushma speaking: " + label + "...";
        try {{
          const item = await fetchVoiceboxWavUrl("aksharamala_phonics", txt, VB_LANG, rateMode || "normal");
          const aud = new Audio(item.url);
          _vbActiveAudio = aud;
          aud.onplay = () => {{ _notifyBus("speech_start"); statusEl.style.color = "#047857"; statusEl.innerText = "🔊 Playing Sushma: " + label; }};
          aud.onended = () => {{ _notifyBus("speech_end"); statusEl.innerText = "✅ Finished: " + label + " (Tap again to repeat)"; }};
          aud.onerror = () => {{ _notifyBus("speech_end"); statusEl.style.color = "#b91c1c"; statusEl.innerText = "⚠️ Playback error"; }};
          await aud.play();
        }} catch (err) {{
          _notifyBus("speech_end");
          statusEl.style.color = "#b91c1c";
          statusEl.innerText = "⚠️ Voicebox unavailable: " + (err && err.message ? err.message : err);
        }}
      }}
      function speakWord(rateMode) {{ speakVb(WORD, WORD, rateMode || "normal"); }}
      PARTS.forEach(([displayTile, spokenTile], idx) => {{
        const btn = document.createElement("button");
        btn.innerText = "🔊 " + displayTile;
        btn.style.cssText = "background:#ffffff; border:2px solid #10b981; border-radius:12px; padding:10px 18px; font-size:1.35rem; font-weight:800; color:#065f46; cursor:pointer;";
        btn.onclick = () => speakVb(spokenTile, displayTile, "slow");
        container.appendChild(btn);
        if (idx < PARTS.length - 1) {{
          const plus = document.createElement("span");
          plus.innerText = "+";
          plus.style.cssText = "font-size:1.3rem; font-weight:800; color:#0d9488;";
          container.appendChild(plus);
        }}
      }});
    </script>
    """
    components.html(blend_html, height=225)

    import akshara_games_catalog as _gc_pq
    st.markdown("##### 🎧 Phoneme Listening & Recognition Challenge")
    q_pool = [q for q in curr_data.PHONEME_LISTENING_QUIZ if q["language"] == p_lang]
    user_q_ans = {}
    for qi, qobj in enumerate(q_pool):
        q_c1, q_c2 = st.columns([3.2, 1])
        with q_c1:
            st.markdown(f"**Q{qi + 1}:** {qobj['question']}")
        with q_c2:
            if st.button("🔊 Hear Sound", key=f"phon_q_snd_{p_lang}_{qi}", use_container_width=True):
                st.session_state["phon_q_audio_play"] = (qobj["prompt_audio"], p_lang, f"q_{qi}")
        shuffled_q_opts = _gc_pq.shuffle_exam_options(f"pq_{p_lang}_{qi}", list(qobj["options"]), qobj["answer"])
        user_q_ans[qi] = st.radio(
            f"phon_q_{qi}",
            shuffled_q_opts,
            index=None,
            key=f"phon_quiz_{p_lang}_{qi}",
            horizontal=True,
            label_visibility="collapsed",
        )
    if st.session_state.get("phon_q_audio_play"):
        pq_txt, pq_lang, pq_suf = st.session_state["phon_q_audio_play"]
        _play_akshara_voicebox_clip(pq_txt, pq_txt, language=("te" if pq_lang == "Telugu" else "en"), key_suffix=f"pq_{pq_suf}")
    if st.button("🎯 Submit Phonics Practice", key="btn_submit_phonics_quiz", type="primary"):
        if any(user_q_ans.get(qi) is None for qi in range(len(q_pool))):
            st.warning("Please answer all questions before submitting!")
        else:
            correct = sum(1 for qi, qobj in enumerate(q_pool) if user_q_ans.get(qi) == qobj["answer"])
            weak = [qobj["prompt_audio"] for qi, qobj in enumerate(q_pool) if user_q_ans.get(qi) != qobj["answer"]]
            pct = round((correct / max(1, len(q_pool))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
            student_id=student["student_id"],
            module_name="Phonics",
            activity_type=f"{p_lang} Phoneme Quiz",
            language=p_lang,
            difficulty="Beginner",
            score_pct=pct,
            weak_items=weak,
            student_name=student["name"],
            grade=student["grade"],
            user_email=student["email"],
        )
        st.metric("Phonics Score", f"{pct}%", f"{correct}/{len(q_pool)} Correct")
        _celebrate_reward(res, f"{p_lang} Phonics Practice")

    st.markdown("---")
    st.markdown("##### 🎙️ Individual Phoneme & Akshara Pronunciation Check")
    target_ph = st.text_input("Target Phoneme / Akshara to Speak:", value="sh" if p_lang == "English" else "ఖ", key="ph_mic_target")
    if st.button(f"🔊 Listen to '{target_ph}' First (Sushma)", key="btn_listen_target_ph"):
        spoken_p = voice_cfg.format_phoneme_tile_prompt(target_ph, p_lang)
        _play_akshara_voicebox_clip(spoken_p, target_ph, language=("te" if p_lang == "Telugu" else "en"), key_suffix="target_ph")
    ph_audio = st.audio_input("Record Phoneme Pronunciation:", key="ph_mic_audio") if hasattr(st, "audio_input") else None
    spoken_ph_in = st.text_input("Or enter / verify recognized phoneme:", value="", key="ph_mic_text")
    if st.button("🎯 Evaluate Phoneme Accuracy", key="btn_eval_phoneme"):
        spoken_val = spoken_ph_in
        if ph_audio is not None and not spoken_val:
            try:
                import aksharamitra_engine as eng
                stt_res = eng.transcribe_reading_audio(ph_audio.getvalue(), language=p_lang)
                spoken_val = stt_res.get("text") or stt_res.get("transcript", "")
            except Exception:
                spoken_val = ""
        ev = learn_engine.evaluate_phoneme_pronunciation(target_ph, spoken_val, language=p_lang)
        if ev["passed"]:
            st.success(ev["feedback"])
        else:
            st.warning(ev["feedback"])


# ============================================================================
# MODULE 4: MUSIC, RHYMES & AUDIO LEARNING STUDIO
# ============================================================================

def render_music_rhymes_studio(student: Dict[str, Any]) -> None:
    """
    Render Part B: Complete Concept 1 Interactive Music & Rhymes Studio:
    - Exact preserved Chirag Voicebox ID (c7112026-b84e-4e89-a29d-chiragvoice01) for spoken intros
    - Explicit distinction between Spoken Intro (Chirag), Instrumental Harmonic Synth, and Sung Audio
    - 14 Discovery Shelves + Age- & Proficiency-Based Song Recommendations
    - Timing-synchronized player (start_ms/end_ms) resilient to Pause, Resume, Speed & Loop
    - Separate Favourite state vs Playback History
    - 7 Interactive Musical Learning Activities with transactional, idempotent XP
    """
    import akshara_music_engine as music_eng
    import akshara_class_content as class_content

    sid = str(student.get("student_id") or "")
    cls_lvl = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if st.session_state.get("music_last_cls") != cls_lvl:
        st.session_state["music_last_cls"] = cls_lvl
        st.session_state["music_song_idx"] = 0

    ds.render_module_hero(
        f"🎵 {cls_lvl} Rhymes, Poems & Singing Studio (పాటలు & పద్యాలు)",
        f"Exclusive Telugu & English rhymes and poetry curated specifically for {cls_lvl}, with Chirag's spoken guides.",
        badge_text=f"{cls_lvl.upper()} • MUSIC & RHYMES",
        icon="🎶",
    )
    render_voice_badge("music_rhymes")

    f1, f2 = st.columns(2)
    with f1:
        m_view = st.radio("View:", [f"{cls_lvl} Rhymes", "Favourites", "Recently Played"], horizontal=True, key="music_shelf_f")
    with f2:
        m_lang = st.radio("Language:", ["All", "Telugu", "English"], horizontal=True, key="music_lang_f")

    fav_ids = music_eng.get_favourite_song_ids(sid)
    recent_ids = music_eng.get_recently_played_song_ids(sid)

    raw_songs = [music_eng.get_song_with_timing(s) for s in class_content.get_rhymes_for_class(cls_lvl, "All")]
    songs = list(raw_songs)
    if m_view == "Favourites":
        fav_matches = [s for s in songs if s["id"] in fav_ids]
        songs = fav_matches
    elif m_view == "Recently Played":
        songs = [s for s in songs if s["id"] in recent_ids]

    if m_lang != "All":
        songs = [s for s in songs if s["language"] == m_lang]

    m_search = st.text_input("🔍 Search rhymes & poems:", placeholder="Search by title or line...", key="music_search_q")
    if m_search.strip():
        m_ql = m_search.strip().lower()
        songs = [
            s for s in songs
            if m_ql in f"{s['title']} {s.get('category', '')} {s.get('learning_objective', '')} {' '.join(l.get('line', '') for l in s.get('lyrics', []))}".lower()
        ]

    if not songs:
        st.info(f"No songs matched '{m_search.strip()}' in '{m_view}' — clear search or switch back to '{cls_lvl} Rhymes'.")
        return

    st.caption(f"Showing **{len(songs)}** rhymes & poems for **{cls_lvl}** ({m_lang}).")

    # Song Selector + Previous/Next Navigation + Separate Favourite Toggle
    song_ids = [s["id"] for s in songs]
    cur_idx = int(st.session_state.get("music_song_idx", 0)) % len(song_ids)
    song_titles = {s["id"]: f"🎶 {s['title']} ({s['age_band']})" for s in songs}
    sel_sid = st.selectbox("Select Song / Rhyme:", song_ids, index=cur_idx, format_func=lambda x: song_titles[x], key="music_song_sel")
    song = next(s for s in songs if s["id"] == sel_sid)
    is_fav = song["id"] in fav_ids

    nav1, nav2, nav3, nav4 = st.columns([1, 1, 1.3, 1.4])
    with nav1:
        if st.button("⏮️ Previous", key="music_prev_btn", use_container_width=True):
            st.session_state["music_song_idx"] = (song_ids.index(song["id"]) - 1) % len(song_ids)
            st.rerun()
    with nav2:
        if st.button("⏭️ Next", key="music_next_btn", use_container_width=True):
            st.session_state["music_song_idx"] = (song_ids.index(song["id"]) + 1) % len(song_ids)
            st.rerun()
    with nav3:
        fav_lbl = "💔 Unfavourite" if is_fav else "❤️ Add Favourite"
        if st.button(fav_lbl, key="music_fav_btn", use_container_width=True):
            music_eng.toggle_favourite_song(sid, song["id"])
            st.rerun()
    with nav4:
        if st.button("🎙️ Chirag Spoken Intro", key="music_chirag_intro_btn", use_container_width=True):
            intro_res = music_eng.get_chirag_spoken_intro(song)
            if intro_res.get("wav_bytes"):
                components.html(
                    "<script>try{new BroadcastChannel('akshara_audio_bus').postMessage({type:'speech_start'});}catch(e){}</script>",
                    height=0,
                )
                st.success(f"🔊 Playing **{intro_res['voice_name']}** (`{intro_res['voice_id']}`)")
                st.audio(intro_res["wav_bytes"], format="audio/wav", autoplay=True)
            else:
                st.error(f"⚠️ **Chirag Spoken Guide (`{intro_res['voice_id']}`):** {intro_res['message']}")

    st.caption(
        f"**Learning Objective:** {song['learning_objective']}  •  "
        f"**Audio Mode:** `Instrumental Harmonic Synthesizer` (Spoken intro by Chirag — never misrepresented as sung audio)"
    )

    lyrics_json = json.dumps(song["lyrics"], ensure_ascii=False)
    melody_json = json.dumps(song.get("melody_hz") or song.get("melody_notes") or [261.63, 293.66, 329.63, 392.00])
    total_ms = max(4000, int(song["total_duration_ms"]))

    # Timing-Synced Player (resilient to Pause, Resume, Speed & Loop via real elapsed media clock)
    player_html = f"""
    <div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(135deg,#e0f7ff,#ffffff,#fefce8); border:2.5px solid #0099e5; border-radius:20px; padding:18px 22px;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
        <div>
          <span style="background:#ffd43b; color:#0f172a; padding:4px 12px; border-radius:999px; font-size:0.78rem; font-weight:800;">{_html.escape(song['category'])} • {_html.escape(song['age_band'])}</span>
          <h3 style="margin:6px 0 0 0; color:#0099e5;">{_html.escape(song['title'])}</h3>
        </div>
        <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
          <button onclick="playOrResume()" style="background:#0099e5; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">▶️ Play / Resume</button>
          <button onclick="pauseSong()" style="background:#ff6b6b; color:white; border:none; border-radius:999px; padding:8px 14px; font-weight:800; cursor:pointer;">⏸ Pause</button>
          <button onclick="stopSong()" style="background:#475569; color:white; border:none; border-radius:999px; padding:8px 14px; font-weight:800; cursor:pointer;">⏹ Stop</button>
          <label style="font-size:0.8rem; font-weight:700; color:#0f172a;"><input type="checkbox" id="loopChk"> Loop</label>
          <select id="speedSel" onchange="changeSpeed()" style="border-radius:8px; padding:4px; font-weight:700;">
            <option value="0.75">0.75x Slow</option>
            <option value="1.0" selected>1.0x Normal</option>
            <option value="1.25">1.25x Fast</option>
          </select>
          <input type="range" id="volRange" min="0.02" max="0.25" step="0.01" value="0.10" title="Volume" style="width:72px;">
        </div>
      </div>
      <div style="background:#e2e8f0; border-radius:999px; height:8px; margin-bottom:12px; overflow:hidden;">
        <div id="prog-bar" style="background:linear-gradient(90deg,#0099e5,#20c997); height:100%; width:0%; transition:width 0.1s;"></div>
      </div>
      <div id="lyrics-box" style="max-height:220px; overflow-y:auto; padding-right:6px;"></div>
    </div>
    <script>
      const LYRICS = {lyrics_json};
      const MELODY = {melody_json};
      const TOTAL_MS = {total_ms};
      const box = document.getElementById("lyrics-box");
      const progBar = document.getElementById("prog-bar");
      let audioCtx = null;
      let timer = null;
      let playing = false;
      const _musicBus = (typeof BroadcastChannel !== "undefined") ? new BroadcastChannel("akshara_audio_bus") : null;
      if (_musicBus) {{
        _musicBus.onmessage = (ev) => {{
          const d = ev.data || {{}};
          if (d.type === "speech_start" || d.type === "mic_start") pauseSong();
        }};
      }}
      let mediaMs = 0;
      let lastTick = 0;
      let speed = 1.0;
      let lastNoteIdx = -1;

      function changeSpeed() {{
        speed = parseFloat(document.getElementById("speedSel").value || "1.0");
      }}

      function renderLyrics(activeIdx) {{
        box.innerHTML = "";
        LYRICS.forEach((item, idx) => {{
          const isAct = idx === activeIdx;
          const div = document.createElement("div");
          div.id = "lyric-line-" + idx;
          div.style.cssText = isAct
            ? "background:#ffd43b; border-left:6px solid #0099e5; padding:10px 14px; border-radius:12px; margin-bottom:8px; cursor:pointer;"
            : "background:#ffffff; border-left:4px solid #bae6fd; padding:10px 14px; border-radius:12px; margin-bottom:8px; cursor:pointer;";
          div.innerHTML = `<div style="font-size:1.12rem; font-weight:800; color:#0f172a;">${{item.line}}</div><div style="font-size:0.84rem; color:#475569;">${{item.sub}} <span style="font-size:0.74rem; color:#0099e5;">[${{(item.start_ms/1000).toFixed(1)}}s]</span></div>`;
          div.onclick = () => {{ mediaMs = item.start_ms; playOrResume(); }};
          box.appendChild(div);
        }});
        if (activeIdx >= 0) {{
          const el = document.getElementById("lyric-line-" + activeIdx);
          if (el) el.scrollIntoView({{ behavior: "smooth", block: "nearest" }});
        }}
      }}
      renderLyrics(-1);

      function playHarmonicNote(freq) {{
        try {{
          if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
          const vol = parseFloat(document.getElementById("volRange").value || "0.10");
          [1, 1.5].forEach((mult, idx) => {{
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = idx === 0 ? "triangle" : "sine";
            osc.frequency.value = freq * mult;
            gain.gain.setValueAtTime(idx === 0 ? vol : vol * 0.35, audioCtx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.42);
            osc.connect(gain); gain.connect(audioCtx.destination);
            osc.start(); osc.stop(audioCtx.currentTime + 0.44);
          }});
        }} catch(e) {{}}
      }}

      function pauseSong() {{
        playing = false;
        if (timer) {{ clearInterval(timer); timer = null; }}
      }}

      function stopSong() {{
        pauseSong();
        mediaMs = 0;
        lastNoteIdx = -1;
        progBar.style.width = "0%";
        renderLyrics(-1);
      }}

      function playOrResume() {{
        if (playing) return;
        playing = true;
        lastTick = performance.now();
        timer = setInterval(() => {{
          if (!playing) return;
          const now = performance.now();
          mediaMs += (now - lastTick) * speed;
          lastTick = now;
          if (mediaMs >= TOTAL_MS) {{
            if (document.getElementById("loopChk").checked) {{
              mediaMs = mediaMs % TOTAL_MS;
            }} else {{
              stopSong();
              return;
            }}
          }}
          progBar.style.width = Math.min(100, (mediaMs / TOTAL_MS) * 100) + "%";
          const noteIdx = Math.floor(mediaMs / 550);
          if (noteIdx !== lastNoteIdx) {{
            lastNoteIdx = noteIdx;
            playHarmonicNote(MELODY[noteIdx % MELODY.length]);
          }}
          const active = LYRICS.findIndex(l => mediaMs >= l.start_ms && mediaMs < l.end_ms);
          renderLyrics(active);
        }}, 120);
      }}
    </script>
    """
    components.html(player_html, height=400, scrolling=True)

    pb_c1, pb_c2 = st.columns(2)
    with pb_c1:
        if st.button("▶️ Log Song Started", key="btn_music_started", use_container_width=True):
            music_eng.record_playback_event(sid, song["id"], event_type="started", duration_sec=total_ms / 1000.0)
            st.toast("Song playback logged to Recently Played!")
    with pb_c2:
        if st.button("🌟 I Sang Along! Complete Audio Practice", key="btn_complete_music", type="primary", use_container_width=True):
            music_eng.record_playback_event(sid, song["id"], event_type="completed", duration_sec=total_ms / 1000.0)
            res = learn_engine.record_learning_activity(
                student_id=sid,
                module_name="Music",
                activity_type=song["title"],
                language=song["language"],
                difficulty="Beginner",
                score_pct=100.0,
                student_name=student["name"],
                grade=cls_lvl,
                user_email=student.get("email", ""),
            )
            _celebrate_reward(res, "Music & Rhyme Practice")

    # All 7 Musical Learning Activities (with Idempotent Transactional XP)
    st.markdown("### 🎹 7 Interactive Musical Learning Activities")
    act_choice = st.selectbox("Choose Musical Activity:", music_eng.SEVEN_MUSICAL_ACTIVITIES, key="music_7_act_sel")
    first_line = song["lyrics"][0]["line"]
    words = [w for w in first_line.replace("—", " ").split() if len(w) >= 2]
    target_w = words[-1] if words else "Music"

    if act_choice in ("Listen and Choose", "Complete the Lyrics", "Match the Sound", "Rhythm and Listening Challenge"):
        opts = [target_w, "Cloud", "Train", "Table"]
        pick = st.radio(f"**{act_choice}:** Which word belongs to '{song['title']}'?", opts, horizontal=True, key="music_act_q")
        if st.button("✅ Submit Musical Activity", key="music_act_submit"):
            score = 100.0 if pick == target_w else 40.0
            xp_res = music_eng.record_music_activity_completion(sid, song["id"], act_choice, score_pct=score, completed=(score >= 60.0))
            if xp_res.get("duplicate_prevented"):
                st.info("Already completed today — great practice review! (Duplicate XP prevented)")
            elif score >= 60.0:
                st.success(f"🌟 Well done! +{xp_res['xp_awarded']} XP earned for {act_choice}!")
            else:
                st.info("Good try! Listen to the first lyric line again and retry.")
    else:
        st.info(f"🎙️ **{act_choice}**: Practice `{first_line}` clearly with the player above, then mark complete below.")
        if st.button(f"✅ Complete {act_choice}", key="music_act_perf_submit"):
            xp_res = music_eng.record_music_activity_completion(sid, song["id"], act_choice, score_pct=90.0, completed=True)
            if xp_res.get("duplicate_prevented"):
                st.info("Already completed today — keep practicing! (Duplicate XP prevented)")
            else:
                st.success(f"🌟 Awesome! +{xp_res['xp_awarded']} XP earned for {act_choice}!")


# ============================================================================
# MODULE 5: INTERACTIVE LEARNING GAMES ARCADE
# ============================================================================

def render_learning_games_arcade(student: Dict[str, Any]) -> None:
    """Render Module 5: 105+ Class-Adaptive Educational Games per Class with Real Exam Option Shuffling & 3D Safari Theme."""
    import akshara_games_catalog as gc

    active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    ds.render_module_hero(
        f"🎮 {active_cls} Interactive Learning Games Safari (ఆటలతో అభ్యాసం)",
        "105+ class-adaptive games across 8 fun perspectives — Picture Match, Missing Letter, Word Builder, Memory, Sentences, Vocab, Story & Grammar!",
        badge_text="PLAY & LEARN • GAMES ARCADE",
        icon="🦁",
    )

    g_col1, g_col2, g_col3 = st.columns([1.2, 1.4, 1])
    with g_col1:
        default_lang = str(st.session_state.get("selected_language") or "Telugu")
        if default_lang not in ("Telugu", "English"):
            default_lang = "Telugu"
        g_lang = st.radio("Game Language:", ["Telugu", "English"], index=0 if default_lang == "Telugu" else 1, horizontal=True, key="game_lang_sel")
    adapt = learn_engine.get_adaptive_difficulty(student["student_id"], g_lang)
    with g_col2:
        g_diff = st.radio("Difficulty Level:", ["Beginner", "Intermediate", "Advanced"], index=["Beginner", "Intermediate", "Advanced"].index(adapt["recommended"]), horizontal=True, key="game_diff_sel")
    with g_col3:
        timed_on = st.checkbox("⏱️ Timed Challenge (45s)", value=False, key="game_timed_toggle")

    catalog = gc.get_class_games_catalog(active_cls, g_lang, g_diff)
    total_games = sum(len(v) for v in catalog.values())
    st.success(f"🦁 **{active_cls} ({g_lang}) Arcade Ready:** **{total_games} Games** unlocked across 8 categories! Adaptive AI Level: **{adapt['recommended']}**.")
    voice_cfg.render_akshara_audio_bus_and_music_widget("games", theme="games", label="🎵 Playful Learning Activity Music")

    if timed_on:
        components.html(
            """
            <div style="font-family:Nunito,sans-serif;background:#fff7ed;border:2px solid #fb923c;border-radius:12px;padding:8px 14px;display:flex;justify-content:space-between;align-items:center;">
              <span style="font-weight:800;color:#9a3412;">⏱️ Timed Challenge Active!</span>
              <span id="g-timer" style="font-weight:800;font-size:1.2rem;color:#ea580c;">45s</span>
            </div>
            <script>
              let sec = 45;
              const el = document.getElementById("g-timer");
              const iv = setInterval(() => {
                sec--;
                if (sec <= 0) { clearInterval(iv); el.innerText = "Time Up! Submit at your own pace."; }
                else { el.innerText = sec + "s"; }
              }, 1000);
            </script>
            """,
            height=54,
        )

    t_pic, t_miss, t_build, t_mem, t_sent, t_vocab, t_comp, t_gram = st.tabs([
        f"🖼️ Picture ({len(catalog['picture_word'])})",
        f"❓ Missing Letter ({len(catalog['missing_letter'])})",
        f"🧱 Word Builder ({len(catalog['word_builder'])})",
        f"🧠 Memory Match ({len(catalog['memory_match'])})",
        f"📝 Sentence Order ({len(catalog['sentence_order'])})",
        f"🧩 Vocab Puzzle ({len(catalog['vocab_puzzle'])})",
        f"📖 Story Quiz ({len(catalog['story_comp'])})",
        f"📜 Grammar & Riddles ({len(catalog['grammar_riddle'])})",
    ])

    def _pick_page(items: List[Dict[str, Any]], tab_key: str, per_page: int = 5) -> List[Dict[str, Any]]:
        n_pages = max(1, (len(items) + per_page - 1) // per_page)
        pg = st.radio(f"Select Game Set ({len(items)} games):", [f"Set {i+1}" for i in range(n_pages)], horizontal=True, key=f"pg_{tab_key}_{active_cls}_{g_lang}")
        pg_idx = int(pg.split()[-1]) - 1
        return items[pg_idx * per_page : (pg_idx + 1) * per_page]

    with t_pic:
        pool = _pick_page(catalog["picture_word"], "pic")
        answers = {}
        for idx, item in enumerate(pool):
            st.markdown(f"### {item['emoji']} {item['clue']}")
            answers[idx] = st.radio(f"pic_{item['id']}", item["options"], index=None, horizontal=True, key=f"g_pic_{active_cls}_{g_lang}_{item['id']}", label_visibility="collapsed")
        if st.button("✅ Check Picture Match", key="btn_g_pic", type="primary"):
            if any(answers.get(i) is None for i in range(len(pool))):
                st.warning("Please pick an answer for every question before submitting!")
            else:
                ok = sum(1 for i, it in enumerate(pool) if answers.get(i) == it["word"])
                pct = round((ok / max(1, len(pool))) * 100.0, 1)
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Picture-to-Word Match",
                    language=g_lang, difficulty=g_diff, score_pct=pct,
                    weak_items=[it["word"] for i, it in enumerate(pool) if answers.get(i) != it["word"]],
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Picture Match ({ok}/{len(pool)})")

    with t_miss:
        pool = _pick_page(catalog["missing_letter"], "miss")
        m_ans = {}
        for idx, item in enumerate(pool):
            st.markdown(f"**{item['hint']}** &nbsp;➔&nbsp; `{item['masked']}`")
            m_ans[idx] = st.radio(f"miss_{item['id']}", item["options"], index=None, horizontal=True, key=f"g_miss_{active_cls}_{g_lang}_{item['id']}", label_visibility="collapsed")
        if st.button("✅ Check Missing Letters", key="btn_g_miss", type="primary"):
            if any(m_ans.get(i) is None for i in range(len(pool))):
                st.warning("Please pick an answer for every question before submitting!")
            else:
                ok = sum(1 for i, it in enumerate(pool) if m_ans.get(i) == it["answer"])
                pct = round((ok / max(1, len(pool))) * 100.0, 1)
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Find Missing Letter",
                    language=g_lang, difficulty=g_diff, score_pct=pct,
                    weak_items=[it["masked"] for i, it in enumerate(pool) if m_ans.get(i) != it["answer"]],
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Missing Letter ({ok}/{len(pool)})")

    with t_build:
        wb_items = catalog["word_builder"]
        wb_choice = st.selectbox("Choose Word Builder Puzzle (15 available):", [f"#{i+1}: {x['clue']}" for i, x in enumerate(wb_items)], key=f"wb_sel_{active_cls}_{g_lang}")
        wb_idx = int(wb_choice.split(":")[0][1:]) - 1
        item = wb_items[wb_idx]
        st.markdown(f"#### Clue: {item['clue']}")
        wb_key = f"wb_built_{active_cls}_{g_lang}_{wb_idx}"
        if wb_key not in st.session_state:
            st.session_state[wb_key] = ""
        t_cols = st.columns(len(item["tiles"]) + 1)
        for ti, tile in enumerate(item["tiles"]):
            with t_cols[ti]:
                if st.button(tile, key=f"wb_tile_{active_cls}_{g_lang}_{wb_idx}_{ti}", use_container_width=True):
                    st.session_state[wb_key] += tile
                    st.rerun()
        with t_cols[-1]:
            if st.button("🗑️ Reset", key=f"wb_reset_{wb_idx}", use_container_width=True):
                st.session_state[wb_key] = ""
                st.rerun()
        wb_att_key = f"wb_att_{active_cls}_{g_lang}_{wb_idx}"
        if wb_att_key not in st.session_state:
            st.session_state[wb_att_key] = 0
        st.info(f"**Your Built Word:** `{st.session_state[wb_key] or '(tap tiles above)'}`  |  **Attempts:** {st.session_state[wb_att_key]}")
        if st.button("✅ Check Built Word", key="btn_g_build", type="primary"):
            st.session_state[wb_att_key] += 1
            att = st.session_state[wb_att_key]
            is_ok = st.session_state[wb_key].strip().upper() == item["target"].upper()
            wb_pct = max(60.0, round(100.0 - (att - 1) * 12.0, 1)) if is_ok else 0.0
            if is_ok:
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Word Builder",
                    language=g_lang, difficulty=g_diff, score_pct=wb_pct,
                    weak_items=[] if att == 1 else [item["target"]],
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Word Builder: {item['target']} ({wb_pct:.0f}% · {att} try)")
                st.session_state[wb_key] = ""
                st.session_state[wb_att_key] = 0
            else:
                st.warning(f"Try again! Check the letters for **{item['target']}** (Attempt {att}).")

    with t_mem:
        mem_pairs = catalog["memory_match"][:6]
        mem_state_key = f"mem_game_{active_cls}_{g_lang}"
        if mem_state_key not in st.session_state:
            import random as _rand_mem
            cards_init = []
            for idx_p, item in enumerate(mem_pairs):
                cards_init.append({"pair": idx_p, "text": item["word"], "kind": "Word"})
                cards_init.append({"pair": idx_p, "text": str(item["answer"])[:26], "kind": "Meaning"})
            _rand_mem.Random(f"{student['student_id']}_{active_cls}_{g_lang}_{len(mem_pairs)}").shuffle(cards_init)
            st.session_state[mem_state_key] = {
                "cards": cards_init,
                "open": [],
                "matched": [],
                "moves": 0,
                "wrong": 0,
                "claimed": False,
            }
        ms = st.session_state[mem_state_key]
        m_top1, m_top2 = st.columns([3, 1])
        with m_top1:
            acc_now = round((len(ms["matched"]) / max(1, ms["moves"])) * 100.0, 1) if ms["moves"] > 0 else 100.0
            st.markdown(f"**🧠 Match Word ↔ Meaning (6 Pairs)** — Moves: **{ms['moves']}** | Wrong: **{ms['wrong']}** | Matched: **{len(ms['matched'])}/6** | Accuracy: **{acc_now:.1f}%**")
        with m_top2:
            if st.button("🔄 New Game", key="btn_g_mem_reset", use_container_width=True):
                del st.session_state[mem_state_key]
                st.rerun()

        # Resolve any 2-card mismatch on next interaction or show mismatch notice
        if len(ms["open"]) == 2:
            i1, i2 = ms["open"]
            c1, c2 = ms["cards"][i1], ms["cards"][i2]
            if not (c1["pair"] == c2["pair"] and c1["kind"] != c2["kind"]):
                st.warning(f"Not a match: `{c1['text']}` ≠ `{c2['text']}` — click any next card to continue.")

        for row_i in range(3):
            r_cols = st.columns(4)
            for col_j in range(4):
                c_idx = row_i * 4 + col_j
                card = ms["cards"][c_idx]
                is_matched = card["pair"] in ms["matched"]
                is_open = c_idx in ms["open"]
                lbl = f"✅ {card['text']}" if is_matched else (f"📖 {card['text']}" if is_open else f"★ Card {c_idx+1}")
                with r_cols[col_j]:
                    if st.button(lbl, key=f"mem_btn_{active_cls}_{g_lang}_{c_idx}", disabled=is_matched, use_container_width=True):
                        if len(ms["open"]) == 2:
                            ms["open"] = []
                        if c_idx not in ms["open"]:
                            ms["open"].append(c_idx)
                        if len(ms["open"]) == 2:
                            ms["moves"] += 1
                            a_i, b_i = ms["open"]
                            ca, cb = ms["cards"][a_i], ms["cards"][b_i]
                            if ca["pair"] == cb["pair"] and ca["kind"] != cb["kind"]:
                                ms["matched"].append(ca["pair"])
                                ms["open"] = []
                            else:
                                ms["wrong"] += 1
                        st.rerun()

        if len(ms["matched"]) < 6:
            st.info(f"Match all **6 pairs** first to earn stars ({len(ms['matched'])}/6 matched so far). Fewer wrong flips = higher accuracy & more stars!")
        elif not ms["claimed"]:
            final_acc = min(100.0, round((6.0 / max(6, ms["moves"])) * 100.0, 1))
            if st.button(f"✅ Claim Memory Match Stars ({final_acc:.1f}% Accuracy)", key="btn_g_mem_claim", type="primary"):
                ms["claimed"] = True
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Memory Match",
                    language=g_lang, difficulty=g_diff, score_pct=final_acc,
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Memory Match (6/6 Pairs · {ms['moves']} moves, {ms['wrong']} wrong)")
        else:
            st.success("🎉 Memory Match completed! Click **New Game** above to play again.")

    with t_sent:
        s_items = catalog["sentence_order"]
        s_choice = st.selectbox("Choose Sentence Puzzle (15 available):", [f"#{i+1}: {x['title']}" for i, x in enumerate(s_items)], key=f"sent_sel_{active_cls}_{g_lang}")
        s_idx = int(s_choice.split(":")[0][1:]) - 1
        s_item = s_items[s_idx]
        sent_key = f"sent_built_{active_cls}_{g_lang}_{s_idx}"
        if sent_key not in st.session_state:
            st.session_state[sent_key] = []
        w_cols = st.columns(len(s_item["scrambled_words"]) + 1)
        for wi, w_tok in enumerate(s_item["scrambled_words"]):
            with w_cols[wi]:
                if st.button(w_tok, key=f"sent_tok_{active_cls}_{g_lang}_{s_idx}_{wi}", use_container_width=True):
                    st.session_state[sent_key].append(w_tok)
                    st.rerun()
        with w_cols[-1]:
            if st.button("🗑️ Reset", key=f"sent_reset_{s_idx}", use_container_width=True):
                st.session_state[sent_key] = []
                st.rerun()
        sent_att_key = f"sent_att_{active_cls}_{g_lang}_{s_idx}"
        if sent_att_key not in st.session_state:
            st.session_state[sent_att_key] = 0
        st.info(f"**Your Sentence:** `{' '.join(st.session_state[sent_key]) or '(tap words above in order)'}`  |  **Attempts:** {st.session_state[sent_att_key]}")
        if st.button("✅ Check Sentence Order", key="btn_g_sent_check", type="primary"):
            st.session_state[sent_att_key] += 1
            att = st.session_state[sent_att_key]
            is_ok = st.session_state[sent_key] == s_item["target_words"]
            sent_pct = max(60.0, round(100.0 - (att - 1) * 12.0, 1)) if is_ok else 0.0
            if is_ok:
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Sentence Arrangement",
                    language=g_lang, difficulty=g_diff, score_pct=sent_pct,
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Sentence Arrangement ({sent_pct:.0f}% · {att} try)")
                st.session_state[sent_key] = []
                st.session_state[sent_att_key] = 0
            else:
                st.warning(f"Almost! Correct order: **{' '.join(s_item['target_words'])}** (Attempt {att})")

    with t_vocab:
        pool = _pick_page(catalog["vocab_puzzle"], "voc")
        v_ans = {}
        for idx, item in enumerate(pool):
            st.markdown(f"**Q{idx + 1}:** Which word means **{item['meaning']}**? *(Hint: {item['hint']})*")
            v_ans[idx] = st.radio(f"voc_{item['id']}", item["options"], index=None, horizontal=True, key=f"g_voc_{active_cls}_{g_lang}_{item['id']}", label_visibility="collapsed")
        if st.button("✅ Check Vocabulary Puzzle", key="btn_g_vocab", type="primary"):
            if any(v_ans.get(i) is None for i in range(len(pool))):
                st.warning("Please answer all vocabulary questions before submitting!")
            else:
                ok = sum(1 for i, it in enumerate(pool) if v_ans.get(i) == it["answer"])
                pct = round((ok / max(1, len(pool))) * 100.0, 1)
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Vocabulary Puzzle",
                    language=g_lang, difficulty=g_diff, score_pct=pct,
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Vocabulary Puzzle ({ok}/{len(pool)})")

    with t_comp:
        pool = _pick_page(catalog["story_comp"], "comp")
        c_ans = {}
        for idx, item in enumerate(pool):
            st.info(f"📖 **{item['story_title']}:** {item['excerpt']}")
            c_ans[idx] = st.radio(item["question"], item["options"], index=None, key=f"g_comp_{active_cls}_{g_lang}_{item['id']}")
        if st.button("✅ Check Story Answers", key="btn_g_comp", type="primary"):
            if any(c_ans.get(i) is None for i in range(len(pool))):
                st.warning("Please answer all story questions before submitting!")
            else:
                ok = sum(1 for i, it in enumerate(pool) if c_ans.get(i) == it["answer"])
                pct = round((ok / max(1, len(pool))) * 100.0, 1)
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Comprehension Mini-Game",
                    language=g_lang, difficulty=g_diff, score_pct=pct,
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Story Quiz ({ok}/{len(pool)})")

    with t_gram:
        pool = _pick_page(catalog["grammar_riddle"], "gram")
        gr_ans = {}
        for idx, item in enumerate(pool):
            gr_ans[idx] = st.radio(f"{idx+1}. {item['question']}", item["options"], index=None, key=f"g_gram_{active_cls}_{g_lang}_{item['id']}")
        if st.button("✅ Check Grammar & Sunna Riddles", key="btn_g_gram_riddles", type="primary"):
            if any(gr_ans.get(i) is None for i in range(len(pool))):
                st.warning("Please answer all riddles before submitting!")
            else:
                ok = sum(1 for i, it in enumerate(pool) if gr_ans.get(i) == it["answer"])
                pct = round((ok / max(1, len(pool))) * 100.0, 1)
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"], module_name="Games", activity_type="Grammar & Sunna Riddles",
                    language=g_lang, difficulty=g_diff, score_pct=pct,
                    student_name=student["name"], grade=student["grade"], user_email=student["email"],
                )
                _celebrate_reward(res, f"Grammar Riddles ({ok}/{len(pool)})")
        st.markdown("---")
        render_telugu_grammar_tab(student)


# ============================================================================
# MODULE 6 & 7: DAILY LEARNING CHALLENGES, WEEKLY GOALS & BADGES
# ============================================================================

def render_daily_challenges_hub(student: Dict[str, Any]) -> None:
    """Render Module 6 & 7: Daily Learning Challenges, Weekly Goals & Badges Showcase."""
    ds.render_module_hero(
        "📅 Daily Learning Challenges & Weekly Goals (రోజువారీ అభ్యాస సవాళ్లు)",
        "Complete today's fun missions to earn Stars, XP, Streaks, and Achievement Badges!",
        badge_text="DAILY QUESTS",
        icon="📅",
    )

    c_lang = st.radio("Challenge Language:", ["Telugu", "English"], horizontal=True, key="dc_lang_sel")
    challenges = learn_engine.get_daily_challenges_for_student(student["student_id"], language=c_lang)
    ext = learn_engine.get_student_extended_gamification(student["student_id"])
    goal = ext["weekly_goal"]

    # Weekly Goal Bar
    g1, g2 = st.columns([2.2, 1])
    with g1:
        pct_goal = min(1.0, goal["current"] / max(1, goal["target"]))
        st.markdown(f"#### 🎯 Weekly Learning Goal: **{goal['current']} / {goal['target']} Activities**")
        st.progress(pct_goal)
    with g2:
        new_target = st.number_input("Set Weekly Target:", min_value=3, max_value=30, value=int(goal["target"]), step=1, key="dc_goal_target")
        if st.button("💾 Save Goal", key="btn_save_weekly_goal", use_container_width=True):
            learn_engine.set_weekly_goal(student["student_id"], int(new_target))
            st.success("Weekly goal updated!")
            st.rerun()

    st.markdown("---")
    st.markdown("#### 🌟 Today's Challenges")

    for idx, ch in enumerate(challenges):
        status_badge = "✅ Completed" if ch["completed"] else "⏳ Ready"
        border_col = "#10b981" if ch["completed"] else "#f59e0b"
        with st.container():
            st.markdown(
                f"""
                <div class="ecr-card" style="border-left: 5px solid {border_col}; margin-bottom: 10px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div>
                            <h4 style="margin:0; color:#1e3a8a;">{ch['icon']} {ch['type']}</h4>
                            <p style="margin:3px 0 0 0; font-size:0.88rem; color:#475569;">{ch['desc']}</p>
                        </div>
                        <span class="status-pill {'status-proficient' if ch['completed'] else 'status-developing'}">{status_badge}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if not ch["completed"]:
                pdata = ch.get("prompt_data")
                if pdata:
                    q_text = pdata.get("question") or f"Fill the missing letter: `{pdata.get('masked', '')}` ({pdata.get('hint', '')})"
                    ans = st.radio(q_text, pdata["options"], horizontal=True, key=f"dc_q_{c_lang}_{idx}")
                    expected = pdata["answer"]
                    if st.button(f"🚀 Submit {ch['type']}", key=f"dc_sub_{idx}", type="primary"):
                        is_ok = ans == expected
                        res = learn_engine.complete_daily_challenge(
                            student_id=student["student_id"],
                            challenge_type=ch["type"],
                            language=c_lang,
                            score_pct=100.0 if is_ok else 50.0,
                            student_name=student["name"],
                            grade=student["grade"],
                            user_email=student["email"],
                        )
                        _celebrate_reward(res, ch["type"])
                        st.rerun()
                else:
                    if st.button(f"➜ Go to {ch['type']}", key=f"dc_go_{idx}"):
                        st.session_state["active_screen"] = ch["target_screen"]
                        st.rerun()

    st.markdown("---")
    st.markdown("#### 🏅 Achievement Badges & Milestones")
    earned_set = set(student["summary"].get("badges", []))
    b_cols = st.columns(4)
    for bi, b in enumerate(learn_engine.BADGE_CATALOG):
        is_owned = b["id"] in earned_set
        with b_cols[bi % 4]:
            bg = "#f0fdf4" if is_owned else "#f8fafc"
            bd = "#10b981" if is_owned else "#e2e8f0"
            op = "1.0" if is_owned else "0.55"
            st.markdown(
                f"""
                <div style="background:{bg}; border:1.5px solid {bd}; border-radius:12px; padding:10px; text-align:center; margin-bottom:10px; opacity:{op};">
                    <div style="font-size:1.7rem;">{b['icon']}</div>
                    <div style="font-weight:700; font-size:0.84rem; color:#1e3a8a;">{b['id']}</div>
                    <div style="font-size:0.72rem; color:#475569; margin-top:2px;">{b['desc']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )



# ============================================================================
# MODULE B: ILLUSTRATED TELUGU & ENGLISH STORIES WORLD
# ============================================================================

def render_stories_world(student: Dict[str, Any]) -> None:
    """Render Priority 1: Multi-Page Illustrated Picture Book Reader."""
    render_picture_book_reader(student)


def _legacy_render_stories_world_unused(student: Dict[str, Any]) -> None:
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #f97316 0%, #ec4899 55%, #8b5cf6 100%); color: white; border-radius: 22px; padding: 20px 26px; margin-bottom: 18px; box-shadow: 0 8px 20px rgba(236,72,153,0.22);">
            <h2 style="margin: 0; font-size: 1.55rem; color: #ffffff;">📚 Illustrated Stories World (కథల ప్రపంచం)</h2>
            <p style="margin: 4px 0 0 0; color: #fef3c7; font-size: 0.94rem;">
                Read &amp; Listen to Moral Stories, Panchatantra Tales, Folk Stories, and Bedtime Books with Word Highlighting!
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_voice_badge("stories")

    f1, f2 = st.columns(2)
    with f1:
        s_lang = st.radio("Story Language:", ["All", "Telugu", "English"], horizontal=True, key="stories_lang_f")
    with f2:
        s_cat = st.selectbox(
            "Story Category:",
            ["All", "Moral Stories", "Panchatantra", "Folk Tales", "Bedtime Stories"],
            key="stories_cat_f",
        )

    stories = curr_data.ILLUSTRATED_STORIES_CATALOG
    if s_lang != "All":
        stories = [s for s in stories if s["language"] == s_lang]
    if s_cat != "All":
        stories = [s for s in stories if s["category"] == s_cat]

    if not stories:
        st.info("No stories match this filter. Try selecting 'All'.")
        return

    # Story Cards Grid
    cols = st.columns(min(3, len(stories)))
    if "active_story_id" not in st.session_state:
        st.session_state["active_story_id"] = stories[0]["id"]

    for idx, st_item in enumerate(stories):
        with cols[idx % len(cols)]:
            st.markdown(
                f"""
                <div style="background:{st_item['bg']}; border:2px solid {st_item['border']}; border-radius:20px; padding:16px; text-align:center; margin-bottom:8px;">
                    <div style="font-size:2.5rem;">{st_item['emojis']}</div>
                    <div style="font-weight:800; color:#1e3a8a; font-size:1rem; margin-top:6px;">{_html.escape(st_item['title'])}</div>
                    <div style="font-size:0.78rem; color:#475569; margin-top:2px;">{st_item['language']} • {st_item['category']} • {st_item['grade_band']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("📖 Read Story", key=f"open_story_{st_item['id']}", use_container_width=True):
                st.session_state["active_story_id"] = st_item["id"]
                st.rerun()

    # Active Story Reader
    active_story = next(
        (s for s in stories if s["id"] == st.session_state.get("active_story_id")),
        stories[0],
    )
    st.markdown("---")
    st.markdown(f"### {active_story['emojis']} {_html.escape(active_story['title'])}")

    render_voice_player_box(
        "stories",
        active_story["story_text"],
        lang_code=("te-IN" if active_story["language"] == "Telugu" else "en-IN"),
        key_suffix=f"legacy_{active_story['id']}",
    )

    # Word-highlighting Read-Along Karaoke Reader (strictly Voicebox-powered, zero browser TTS)
    vb_lang = "te" if active_story["language"] == "Telugu" else "en"
    vb_js = voice_cfg.get_voicebox_client_js_snippet()
    words = active_story["story_text"].split()
    words_spans = " ".join(
        f'<span id="st-w-{i}" onclick="speakStoryWord(this.innerText)" style="padding:2px 5px; border-radius:6px; cursor:pointer; transition:all 0.15s;">{_html.escape(w)}</span>'
        for i, w in enumerate(words)
    )
    words_json = json.dumps(words, ensure_ascii=False)
    reader_html = f"""
    <div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:#fffbeb; border:2px solid #fbbf24; border-radius:20px; padding:18px 22px;">
      <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
        <button onclick="startStoryRead('normal')" style="background:#2563eb; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">▶️ Read Along</button>
        <button onclick="startStoryRead('slow')" style="background:#0d9488; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">🐢 Slow Narration</button>
        <button onclick="stopStoryRead()" style="background:#dc2626; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">⏹ Stop</button>
      </div>
      <div style="font-size:1.28rem; line-height:2.2; color:#1e293b; font-weight:600;">{words_spans}</div>
    </div>
    <script>
      {vb_js}
      const SWORDS = {words_json};
      const VBLANG = "{vb_lang}";
      let stTimer = null;
      function clearStoryHl() {{
        for (let i = 0; i < SWORDS.length; i++) {{
          const el = document.getElementById("st-w-" + i);
          if (el) {{ el.style.background = "transparent"; el.style.color = "#1e293b"; }}
        }}
      }}
      function stopStoryRead() {{
        if (stTimer) clearInterval(stTimer);
        stopAksharaAudio();
        clearStoryHl();
      }}
      async function speakStoryWord(txt) {{
        stopStoryRead();
        try {{
          const item = await fetchVoiceboxWavUrl("stories", txt, VBLANG, "slow");
          const aud = new Audio(item.url);
          _vbActiveAudio = aud;
          aud.onplay = () => _notifyBus("speech_start");
          aud.onended = () => _notifyBus("speech_end");
          await aud.play();
        }} catch (e) {{ _notifyBus("speech_end"); }}
      }}
      async function startStoryRead(rateMode) {{
        stopStoryRead();
        try {{
          const item = await fetchVoiceboxWavUrl("stories", SWORDS.join(" "), VBLANG, rateMode || "normal");
          const aud = new Audio(item.url);
          _vbActiveAudio = aud;
          aud.onplay = () => {{
            _notifyBus("speech_start");
            const stepMs = Math.max(220, Math.round(((aud.duration || (SWORDS.length * 0.45)) * 1000) / Math.max(1, SWORDS.length)));
            let i = 0;
            stTimer = setInterval(() => {{
              clearStoryHl();
              if (i < SWORDS.length) {{
                const el = document.getElementById("st-w-" + i);
                if (el) {{ el.style.background = "#fde047"; el.style.color = "#7c2d12"; }}
                i++;
              }} else {{ clearInterval(stTimer); }}
            }}, stepMs);
          }};
          aud.onended = () => {{ if (stTimer) clearInterval(stTimer); _notifyBus("speech_end"); setTimeout(clearStoryHl, 500); }};
          await aud.play();
        }} catch (e) {{ _notifyBus("speech_end"); }}
      }}
    </script>
    """
    components.html(reader_html, height=270, scrolling=True)

    st.success(f"🌟 **Moral of the Story:** {active_story['moral']}")

    v_col, q_col = st.columns([1, 1.3], gap="large")
    with v_col:
        st.markdown("##### 📘 Story Vocabulary")
        for v in active_story["vocabulary"]:
            st.markdown(f"- **{v['word']}** — {v['meaning']}")
    with q_col:
        st.markdown("##### 🧠 Story Quiz")
        st_ans = {}
        for qi, qobj in enumerate(active_story["comprehension"]):
            st.markdown(f"**Q{qi + 1}:** {qobj['q']}")
            st_ans[qi] = st.radio(
                f"sq_{qi}",
                qobj["options"],
                horizontal=True,
                key=f"story_q_{active_story['id']}_{qi}",
                label_visibility="collapsed",
            )
        if st.button("✅ Complete Story & Quiz", key="btn_story_quiz_sub", type="primary"):
            ok = sum(1 for qi, qobj in enumerate(active_story["comprehension"]) if st_ans.get(qi) == qobj["answer"])
            pct = round((ok / max(1, len(active_story["comprehension"]))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Stories",
                activity_type=active_story["title"],
                language=active_story["language"],
                difficulty=active_story["difficulty"],
                score_pct=pct,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Story Quiz ({ok}/{len(active_story['comprehension'])})")


# ============================================================================
# STRICT VOICEBOX AUDIO PLAYER (NO SILENT FALLBACK SUBSTITUTION)
# ============================================================================

def render_voice_player_box(section_key: str, text_to_speak: str, lang_code: str = "te-IN", key_suffix: str = "vp") -> None:
    """
    Instant-start pipelined Voicebox player for the given section & preserved Voicebox ID.
    Prefetches sentence 1 immediately on mount so playback starts without delay.
    """
    cfg = voice_cfg.get_section_voice_config(section_key)
    vb_lang = "te" if str(lang_code).lower().startswith("te") else "en"
    safe_txt = json.dumps(" ".join((text_to_speak or "").split()), ensure_ascii=False)
    vb_js = voice_cfg.get_voicebox_client_js_snippet()
    pid = f"vp_{section_key}_{key_suffix}".replace("-", "_")

    player_html = f"""
    <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:#f0f9ff; border:1.5px solid #bae6fd; border-radius:14px; padding:10px 14px; margin-top:8px;">
      <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px;">
        <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
          <button id="{pid}_play" style="background:#1e40af; color:#fff; border:none; border-radius:999px; padding:7px 15px; font-weight:800; font-size:0.86rem; cursor:pointer;">▶️ Listen ({_html.escape(cfg['voice_name'])})</button>
          <button id="{pid}_slow" style="background:#0d9488; color:#fff; border:none; border-radius:999px; padding:7px 13px; font-weight:800; font-size:0.84rem; cursor:pointer;">🐢 Slow</button>
          <button id="{pid}_pause" style="background:#f59e0b; color:#fff; border:none; border-radius:999px; padding:7px 12px; font-weight:800; font-size:0.84rem; cursor:pointer; display:none;">⏸ Pause</button>
          <button id="{pid}_replay" style="background:#7c3aed; color:#fff; border:none; border-radius:999px; padding:7px 12px; font-weight:800; font-size:0.84rem; cursor:pointer; display:none;">🔁 Replay</button>
          <button id="{pid}_stop" style="background:#ef4444; color:#fff; border:none; border-radius:999px; padding:7px 12px; font-weight:800; font-size:0.84rem; cursor:pointer;">⏹ Stop</button>
        </div>
        <span style="font-size:0.75rem; color:#475569; font-weight:700;">🎙️ {_html.escape(cfg['voice_name'])}</span>
      </div>
      <div id="{pid}_status" style="font-size:0.8rem; color:#0369a1; font-weight:700; margin-top:7px;">⚡ Preparing instant Voicebox audio...</div>
    </div>
    <script>
      (function() {{
        {vb_js}
        const _vpText = {safe_txt};
        const _vpSentences = splitIntoSentences(_vpText);
        const _vpStatus = document.getElementById("{pid}_status");
        const _vpPauseBtn = document.getElementById("{pid}_pause");
        const _vpReplayBtn = document.getElementById("{pid}_replay");
        const _vpPlayBtn = document.getElementById("{pid}_play");
        const _vpSlowBtn = document.getElementById("{pid}_slow");
        const _vpStopBtn = document.getElementById("{pid}_stop");
        const _sectionKey = {json.dumps(section_key)};
        const _vbLang = {json.dumps(vb_lang)};
        const _voiceName = {json.dumps(cfg['voice_name'])};
        let _vpLastRate = "normal";

        prefetchVoiceboxSentences(_sectionKey, _vpSentences, _vbLang, "normal").then(() => {{
          if (_vpStatus.innerText.indexOf("Preparing") !== -1) {{
            _vpStatus.innerText = "⚡ Instant audio ready — Press Listen!";
          }}
        }});

        function showErr(msg) {{
          _notifyBus("speech_end");
          _vpStatus.style.color = "#b91c1c";
          _vpStatus.textContent = "⚠️ Voicebox unavailable: " + msg + " ";
          const rBtn = document.createElement("button");
          rBtn.textContent = "Retry";
          rBtn.style.cssText = "margin-left:8px;background:#b91c1c;color:#fff;border:none;border-radius:6px;padding:2px 8px;cursor:pointer;font-weight:700;";
          rBtn.addEventListener("click", () => vpPlay(_vpLastRate));
          _vpStatus.appendChild(rBtn);
        }}

        async function vpPlay(rateMode) {{
          _vpLastRate = rateMode || "normal";
          vpStop(true);
          const myToken = _vbPlayToken;
          _vpPauseBtn.style.display = "inline-block";
          _vpReplayBtn.style.display = "inline-block";
          _vpPauseBtn.innerText = "⏸ Pause";
          try {{
            for (let sIdx = 0; sIdx < _vpSentences.length; sIdx++) {{
              if (myToken !== _vbPlayToken) return;
              if (sIdx === 0) {{
                _vpStatus.style.color = "#0369a1";
                _vpStatus.innerText = "⏳ Starting " + _voiceName + " (" + _vpLastRate + ")...";
              }}
              const item = await fetchVoiceboxWavUrl(_sectionKey, _vpSentences[sIdx], _vbLang, _vpLastRate);
              if (myToken !== _vbPlayToken) return;
              if (sIdx + 1 < _vpSentences.length && _getVoiceboxApiBase().indexOf("127.0.0.1:17493") === -1) {{
                fetchVoiceboxWavUrl(_sectionKey, _vpSentences[sIdx + 1], _vbLang, _vpLastRate).catch(() => {{}});
              }}
              await new Promise((resolve, reject) => {{
                const aud = new Audio(item.url);
                _vbActiveAudio = aud;
                aud.onplay = () => {{
                  _notifyBus("speech_start");
                  _vpStatus.style.color = "#047857";
                  _vpStatus.innerText = "🔊 Playing " + _voiceName + " (" + (sIdx + 1) + "/" + _vpSentences.length + ")";
                }};
                aud.onpause = () => {{
                  if (!aud.ended && aud.currentTime > 0 && aud.currentTime < aud.duration && myToken === _vbPlayToken) {{
                    _notifyBus("speech_end");
                    _vpPauseBtn.innerText = "▶️ Resume";
                    _vpStatus.style.color = "#92400e";
                    _vpStatus.innerText = "⏸ Paused — click Resume to continue.";
                  }}
                }};
                aud.onended = () => resolve();
                aud.onerror = () => reject(new Error("Audio playback failed."));
                aud.play().catch(reject);
              }});
            }}
            if (myToken === _vbPlayToken) {{
              _notifyBus("speech_end");
              _vpPauseBtn.innerText = "⏸ Pause";
              _vpStatus.style.color = "#0369a1";
              _vpStatus.innerText = "✅ Finished! Click Replay to listen again.";
            }}
          }} catch (err) {{
            if (myToken === _vbPlayToken) {{
              showErr(err && err.message ? err.message : String(err));
            }}
          }}
        }}

        function vpPauseResume() {{
          if (!_vbActiveAudio) return;
          if (_vbActiveAudio.paused) {{
            _vbActiveAudio.play();
            _vpPauseBtn.innerText = "⏸ Pause";
            _notifyBus("speech_start");
          }} else {{
            _vbActiveAudio.pause();
          }}
        }}

        function vpStop(quiet) {{
          stopAksharaAudio();
          _vpPauseBtn.innerText = "⏸ Pause";
          if (!quiet) {{
            _vpStatus.style.color = "#475569";
            _vpStatus.innerText = "⏹ Stopped.";
          }}
        }}

        _vpPlayBtn.addEventListener("click", () => vpPlay("normal"));
        _vpSlowBtn.addEventListener("click", () => vpPlay("slow"));
        _vpPauseBtn.addEventListener("click", vpPauseResume);
        _vpReplayBtn.addEventListener("click", () => vpPlay(_vpLastRate));
        _vpStopBtn.addEventListener("click", () => vpStop(false));
      }})();
    </script>
    """
    components.html(player_html, height=112)


# ============================================================================
# PRIORITY 1 — MULTI-PAGE ILLUSTRATED PICTURE BOOK READER
# ============================================================================

def _story_image_uri(book_id: str) -> str:
    """Load real colorful storybook illustration from static/stories/ as base64 data URI."""
    import base64
    import hashlib
    img_map = {
        "pb_lion_mouse_te": "lion_mouse.png",
        "pb_monkey_croc_te": "monkey_croc.png",
        "pb_thirsty_crow_en": "thirsty_crow.png",
        "pb_wise_tortoise_en": "tortoise_hare.png",
    }
    stories_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "stories")
    fname = img_map.get(book_id)
    if not fname and os.path.isdir(stories_dir):
        all_pngs = sorted(f for f in os.listdir(stories_dir) if f.lower().endswith(".png"))
        if all_pngs:
            idx = int(hashlib.sha256(str(book_id or "story").encode("utf-8")).hexdigest()[:8], 16) % len(all_pngs)
            fname = all_pngs[idx]
    if not fname:
        return ""
    fp = os.path.join(stories_dir, fname)
    if os.path.exists(fp):
        with open(fp, "rb") as fh:
            return "data:image/png;base64," + base64.b64encode(fh.read()).decode("utf-8")
    return ""


def render_picture_book_reader(student: Dict[str, Any]) -> None:
    """Render colorful Illustrated Picture Book Reader with real images, crisp Telugu font, and Hema Voicebox narration."""
    import akshara_class_content as class_content
    active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")

    ds.render_module_hero(
        f"📚 {active_cls} Story World (కథల ప్రపంచం)",
        f"Exclusive Telugu & English stories designed specifically for {active_cls}, narrated by Hema.",
        badge_text=f"{active_cls.upper()} • STORIES BY HEMA",
        icon="📖",
    )
    render_voice_badge("stories")
    voice_cfg.render_akshara_audio_bus_and_music_widget("stories", theme="stories", label="🎵 Soft Story Background Music")

    all_cls_books = class_content.get_stories_for_class(active_cls, "All")
    cat_opts = ["All"] + sorted({str(b.get("category") or "Stories") for b in all_cls_books})
    f1, f2, f3 = st.columns([1.1, 1.0, 1.3])
    with f1:
        s_lang = st.radio("Story Language:", ["All", "Telugu", "English"], horizontal=True, key="pb_lang_f")
    with f2:
        s_cat = st.selectbox("Category:", cat_opts, key="pb_cat_f")
    with f3:
        s_search = st.text_input("🔍 Search stories:", placeholder="Search story title, hero, or moral...", key="pb_search_q")

    books = list(all_cls_books)
    if s_lang != "All":
        books = [b for b in books if b["language"] == s_lang]
    if s_cat != "All":
        books = [b for b in books if b["category"] == s_cat]
    if s_search.strip():
        s_ql = s_search.strip().lower()
        books = [
            b for b in books
            if s_ql in f"{b.get('title', '')} {b.get('category', '')} {b.get('moral', '')}".lower()
        ]
    if not books:
        st.info(f"No {active_cls} stories match this filter — select 'All' category or clear search to explore all class stories.")
        return

    if st.session_state.get("active_pb_cls") != active_cls or st.session_state.get("active_pb_id") not in [b["id"] for b in books]:
        st.session_state["active_pb_cls"] = active_cls
        st.session_state["active_pb_id"] = books[0]["id"]

    per_page = 4
    total_pgs = max(1, (len(books) + per_page - 1) // per_page)
    pb_pg_key = "pb_page_num"
    if pb_pg_key not in st.session_state or st.session_state[pb_pg_key] > total_pgs or st.session_state[pb_pg_key] < 1:
        st.session_state[pb_pg_key] = 1
    pg_now = int(st.session_state[pb_pg_key])

    pnav1, pnav2, pnav3 = st.columns([1, 2.2, 1])
    with pnav1:
        if st.button("◀ Prev 4", key="pb_prev_4", disabled=(pg_now <= 1), use_container_width=True):
            st.session_state[pb_pg_key] = pg_now - 1
            st.rerun()
    with pnav2:
        st.markdown(
            f"<div style='text-align:center;font-weight:800;color:#1e3a8a;padding-top:6px;'>Showing {len(books)} stories • Page {pg_now} of {total_pgs}</div>",
            unsafe_allow_html=True,
        )
    with pnav3:
        if st.button("Next 4 ▶", key="pb_next_4", disabled=(pg_now >= total_pgs), use_container_width=True):
            st.session_state[pb_pg_key] = pg_now + 1
            st.rerun()

    shown_books = books[(pg_now - 1) * per_page : pg_now * per_page]
    card_palettes = [
        ("#fef3c7", "#fbbf24"),
        ("#e0f2fe", "#38bdf8"),
        ("#fce7f3", "#f472b6"),
        ("#dcfce7", "#4ade80"),
    ]
    cols = st.columns(min(4, len(shown_books)), gap="medium")
    for i, bk in enumerate(shown_books):
        prog = learn_engine.get_story_progress(student["student_id"], bk["id"])
        c_bg, c_bd = card_palettes[i % len(card_palettes)]
        cover_uri = _story_image_uri(bk["id"])
        cover_html = (
            f'<img src="{cover_uri}" alt="{_html.escape(bk["title"])}" style="width:100%; height:135px; object-fit:cover; border-radius:14px; margin-bottom:8px;" />'
            if cover_uri
            else f'<div style="font-size:2.8rem; margin:16px 0;">{bk["cover_emoji"]}</div>'
        )
        with cols[i]:
            done_tag = "✅ Read" if prog["completed"] else "📖 Full Story"
            st.markdown(
                f"""
                <div style="background:{c_bg}; border:2px solid {c_bd}; border-radius:20px; padding:12px; text-align:center; margin-bottom:8px; box-shadow:0 8px 18px rgba(15,23,42,0.06);">
                  {cover_html}
                  <div style="font-family:'Noto Sans Telugu','Fredoka',sans-serif; font-weight:800; color:#0f172a; font-size:0.96rem; line-height:1.35;">{_html.escape(bk['title'])}</div>
                  <div style="font-size:0.74rem; color:#475569; margin-top:4px;">{bk['language']} • {bk.get('class_level', bk.get('grade_band', active_cls))} • <b>{done_tag}</b></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("📖 Read Story", key=f"open_pb_{bk['id']}", use_container_width=True):
                st.session_state["active_pb_id"] = bk["id"]
                st.session_state[f"pb_page_{bk['id']}"] = 1
                st.rerun()

    book = next((b for b in books if b["id"] == st.session_state.get("active_pb_id")), books[0])
    total_pages = len(book["pages"])
    full_story_paragraphs = [p["text"].strip() for p in book["pages"] if p.get("text", "").strip()]
    full_story_text = "\n\n".join(full_story_paragraphs)
    vocab_badges = " • ".join(str(p.get("vocab") or "") for p in book["pages"] if p.get("vocab"))
    # Never award completion merely for opening a story; completed=True is saved only on Finish Story submit.
    learn_engine.save_story_page_progress(student["student_id"], book["id"], 1, total_pages, completed=False)

    st.markdown("---")
    st.markdown(
        f"<h3 style=\"font-family:'Noto Sans Telugu','Fredoka',sans-serif; color:#1e3a8a; margin-bottom:10px;\">{book['cover_emoji']} {_html.escape(book['title'])}</h3>",
        unsafe_allow_html=True,
    )

    # Clean Single-Page Full Story Layout: Real Illustration Left + Complete Story Right + Full Voicebox Narration
    pb_img_col, pb_txt_col = st.columns([1.0, 1.45], gap="large")
    with pb_img_col:
        pg_uri = _story_image_uri(book["id"])
        if pg_uri:
            st.markdown(
                f"""
                <div style="background:#ffffff; border:3px solid #fde68a; border-radius:24px; padding:10px; box-shadow:0 12px 26px rgba(15,23,42,0.10);">
                    <img src="{pg_uri}" alt="Story Scene" style="width:100%; border-radius:18px; object-fit:cover; max-height:330px;" />
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            components.html(book["pages"][0]["svg"], height=240)

    with pb_txt_col:
        tts_lang = "te-IN" if book["language"] == "Telugu" else "en-IN"
        vb_lang = "te" if book["language"] == "Telugu" else "en"
        vb_js = voice_cfg.get_voicebox_client_js_snippet()
        para_html_blocks = []
        for para in full_story_paragraphs:
            p_words = para.split()
            w_spans = " ".join(
                f'<span class="pb-w-span" data-word="{_html.escape(w, quote=True)}" title="Click to hear Hema pronounce this word" style="padding:2px 5px; border-radius:6px; cursor:pointer; display:inline-block;">{_html.escape(w)}</span>'
                for w in p_words
            )
            para_html_blocks.append(f'<p style="margin:0 0 12px 0;">{w_spans}</p>')
        pb_card_html = f"""
        <div style="font-family:'Noto Sans Telugu','Plus Jakarta Sans',sans-serif; background:linear-gradient(135deg,#fffbeb 0%,#fef3c7 100%); border:2px solid #fcd34d; border-radius:22px; padding:20px 22px; box-shadow:0 8px 20px rgba(245,158,11,0.10);">
          <div style="font-size:1.22rem; font-weight:700; color:#0f172a; line-height:1.95;">
            {''.join(para_html_blocks)}
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-top:10px;">
            <span style="display:inline-block; background:#ffffff; border:1px solid #a7f3d0; border-radius:999px; padding:5px 14px; font-size:0.84rem; color:#047857; font-weight:700;">
              📘 {_html.escape(vocab_badges or book['moral'])}
            </span>
            <span id="pb-word-status" style="font-size:0.8rem; color:#92400e; font-weight:700;">💡 Tap any word above to hear Hema</span>
          </div>
        </div>
        <script>
          (function() {{
            {vb_js}
            const pbWStatus = document.getElementById("pb-word-status");
            async function speakPgWord(rawWord) {{
              const cleaned = (rawWord || "").replace(/^[\s"'.,!?;:()\[\]]+|[\s"'.,!?;:()\[\]]+$/g, "");
              if (!cleaned) return;
              stopAksharaAudio();
              pbWStatus.style.color = "#0369a1";
              pbWStatus.innerText = "⏳ Hema speaking: " + cleaned + "...";
              try {{
                const item = await fetchVoiceboxWavUrl("stories", cleaned, {json.dumps(vb_lang)}, "slow");
                const aud = new Audio(item.url);
                _vbActiveAudio = aud;
                aud.onplay = () => {{ _notifyBus("speech_start"); pbWStatus.style.color = "#047857"; pbWStatus.innerText = "🔊 Hema: " + cleaned; }};
                aud.onended = () => {{ _notifyBus("speech_end"); }};
                aud.onerror = () => {{ _notifyBus("speech_end"); pbWStatus.style.color = "#b91c1c"; pbWStatus.innerText = "⚠️ Word playback error"; }};
                await aud.play();
              }} catch (err) {{
                _notifyBus("speech_end");
                pbWStatus.style.color = "#b91c1c";
                pbWStatus.innerText = "⚠️ Voicebox error: " + (err && err.message ? err.message : err);
              }}
            }}
            document.querySelectorAll(".pb-w-span").forEach((el) => {{
              el.addEventListener("click", () => speakPgWord(el.dataset.word || el.innerText));
            }});
          }})();
        </script>
        """
        components.html(pb_card_html, height=300, scrolling=True)
        render_voice_player_box("stories", " ".join(full_story_paragraphs), lang_code=tts_lang, key_suffix=f"{book['id']}_full")

    st.success(f"🌟 **Moral of the Story:** {book['moral']}")
    st.markdown("##### 🧠 Story Comprehension Quiz")
    ans_map = {}
    for qi, qobj in enumerate(book["comprehension"]):
        st.markdown(f"**Q{qi + 1}:** {qobj['q']}")
        ans_map[qi] = st.radio(f"pb_q_{qi}", qobj["options"], index=None, horizontal=True, key=f"pb_ans_{book['id']}_{qi}", label_visibility="collapsed")
    if st.button("✅ Finish Story & Claim Stars", key=f"pb_finish_{book['id']}", type="primary"):
        if any(ans_map.get(qi) is None for qi in range(len(book["comprehension"]))):
            st.warning("Please select an answer before finishing the story!")
        else:
            ok = sum(1 for qi, qobj in enumerate(book["comprehension"]) if ans_map.get(qi) == qobj["answer"])
            pct = round((ok / max(1, len(book["comprehension"]))) * 100.0, 1)
            learn_engine.save_story_page_progress(student["student_id"], book["id"], total_pages, total_pages, completed=True, quiz_score_pct=pct)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Stories",
                activity_type=book["title"],
                language=book["language"],
                difficulty=book["difficulty"],
                score_pct=pct,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Story Complete ({ok}/{len(book['comprehension'])})")


# ============================================================================
# PRIORITY 2 — INTELLIGENT LETTER TRACING WITH REAL STROKE SCORING
# ============================================================================

def _render_bi_pad_safe(letter: str, stroke_hint: str, pad_id: str) -> Any:
    try:
        from akshara_canvas_component import render_bidirectional_tracing_pad
        return render_bidirectional_tracing_pad(letter=letter, stroke_hint=stroke_hint, pad_id=pad_id)
    except Exception:
        render_writing_pad(letter, stroke_hint, pad_id=pad_id)
        return None


def render_tracing_pad_with_scoring(student: Dict[str, Any], letter: str, language: str, stroke_hint: str, pad_id: str = "tr1") -> None:
    """Render colorful HTML5 Tracing Canvas alongside real illustrated letter image and geometric accuracy evaluation."""
    if language == "Telugu":
        am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
        png_name = _TELUGU_ACHULU_PNG_MAP.get(letter)
        fp = os.path.join(am_dir, png_name) if png_name else ""
        t_col1, t_col2 = st.columns([1, 2.3], gap="medium")
        with t_col1:
            if fp and os.path.exists(fp):
                st.image(fp, use_container_width=True)
            else:
                art = _TELUGU_LETTER_EMOJI_MAP.get(letter, "🌟")
                st.markdown(
                    f'<div style="background:linear-gradient(135deg,#fef3c7,#fde68a);border:2.5px solid #f59e0b;border-radius:18px;'
                    f'padding:20px 10px;text-align:center;font-family:\'Noto Sans Telugu\',\'Nirmala UI\',sans-serif;">'
                    f'<div style="font-size:3rem;line-height:1.1;">{art}</div>'
                    f'<div style="font-size:3.2rem;font-weight:600;color:#1e3a8a;line-height:1.2;">{letter}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
            if st.button(f"🔊 Hear {letter}", key=f"trace_snd_{pad_id}_{letter}", use_container_width=True):
                st.session_state[f"trace_vb_{pad_id}"] = letter
            if st.session_state.get(f"trace_vb_{pad_id}"):
                _play_akshara_voicebox_clip(st.session_state[f"trace_vb_{pad_id}"], letter, language="te", key_suffix=f"tr_{pad_id}")
        with t_col2:
            bi_res = _render_bi_pad_safe(letter, stroke_hint, pad_id)
    else:
        bi_res = _render_bi_pad_safe(letter, stroke_hint, pad_id)

    if isinstance(bi_res, dict) and "strokes" in bi_res:
        ts_key = f"_last_tr_ts_{pad_id}"
        if st.session_state.get(ts_key) != bi_res.get("ts"):
            st.session_state[ts_key] = bi_res.get("ts")
            res = learn_engine.save_tracing_attempt(
                student_id=student["student_id"],
                letter=letter,
                language=language,
                strokes=bi_res["strokes"],
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            st.session_state[f"_last_tr_res_{pad_id}"] = res

    last_tr = st.session_state.get(f"_last_tr_res_{pad_id}")
    if last_tr:
        st.metric("🎯 Real Stroke Accuracy", f"{last_tr['accuracy_pct']}%", f"{last_tr['stroke_count']} stroke(s)")
        if last_tr["passed"]:
            _celebrate_reward(last_tr, f"Tracing ({letter})")
        else:
            st.warning(last_tr["feedback"])


# ============================================================================
# PRIORITY 4 — ROBOT BUDDY REWARD SHOP
# ============================================================================

def render_robot_reward_shop(student: Dict[str, Any]) -> None:
    """Render ABCmouse-inspired Robot Buddy Reward Shop (Stars only, duplicate-safe)."""
    wallet = learn_engine.get_star_wallet(student["student_id"])
    ds.render_module_hero(
        "🛍️ Robot Buddy Reward Shop (నక్షత్ర బహుమతులు)",
        f"Spend your earned Stars to unlock Robot Outfits, Stickers & Themes! • Available: {wallet['available_stars']} ⭐ (Earned: {wallet['earned_stars']} ⭐)",
        badge_text="REWARDS",
        icon="⭐",
    )

    cols = st.columns(3)
    for idx, item in enumerate(curr_data.ROBOT_REWARD_ITEMS):
        owned = item["id"] in wallet["owned_ids"]
        is_equipped = item["id"] in wallet["equipped"].values()
        with cols[idx % 3]:
            st.markdown(
                f"""
                <div style="background:#ffffff; border:2px solid {'#10b981' if owned else '#fde68a'}; border-radius:18px; padding:14px; text-align:center; margin-bottom:8px;">
                  <div style="font-size:2.4rem;">{item['icon']}</div>
                  <div style="font-weight:800; color:#1e3a8a; font-size:1rem;">{_html.escape(item['name'])}</div>
                  <div style="font-size:0.78rem; color:#64748b; margin:4px 0;">{_html.escape(item['desc'])}</div>
                  <div style="font-weight:800; color:#d97706;">{'✅ Owned' if owned else f'⭐ {item["cost"]} Stars'}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if owned:
                if is_equipped:
                    st.button("✨ Equipped", key=f"eq_{item['id']}", disabled=True, use_container_width=True)
                elif st.button("👕 Equip Now", key=f"eq_{item['id']}", use_container_width=True):
                    learn_engine.equip_robot_item(student["student_id"], item["category"], item["id"])
                    st.rerun()
            else:
                if st.button(f"🔓 Unlock ({item['cost']} ⭐)", key=f"buy_{item['id']}", type="primary", use_container_width=True):
                    res = learn_engine.purchase_reward_item(student["student_id"], item["id"])
                    if res["ok"]:
                        st.balloons()
                        st.success(res["message"])
                        st.rerun()
                    else:
                        st.warning(res["message"])


# ============================================================================
# PRIORITY 5 — PARENT & TEACHER MATH / PIN GATE
# ============================================================================

def render_adult_gate(student: Dict[str, Any], target_label: str) -> bool:
    """
    Protect Teacher & Parent portals behind an age-appropriate Math or Parent PIN gate.
    Returns True only when verified in session state.
    """
    if st.session_state.get("adult_gate_unlocked"):
        return True

    ds.render_module_hero(
        f"🔒 Adult Verification Required for {target_label}",
        "To keep student learning safe and distraction-free, solve the quick math check or enter your Parent PIN.",
        badge_text="CHILD-SAFE ADULT GATE",
        icon="🔐",
    )

    if "adult_math_challenge" not in st.session_state:
        st.session_state["adult_math_challenge"] = learn_engine.generate_math_challenge()
    ch = st.session_state["adult_math_challenge"]

    g1, g2 = st.columns(2)
    with g1:
        math_in = st.text_input(f"🧮 {ch['question']}", value="", key="adult_math_ans_in")
    with g2:
        pin_in = st.text_input("🔑 Or Enter 4-Digit Parent PIN (if configured):", type="password", value="", key="adult_pin_in")

    b1, b2 = st.columns([1.2, 2])
    with b1:
        if st.button("🔓 Verify & Enter", key="btn_verify_adult_gate", type="primary", use_container_width=True):
            if learn_engine.verify_adult_access(
                student_id=student["student_id"],
                math_answer=math_in,
                math_expected=ch["answer"],
                pin_attempt=pin_in,
            ):
                st.session_state["adult_gate_unlocked"] = True
                st.session_state.pop("adult_math_challenge", None)
                st.rerun()
            else:
                st.error("Verification failed. Please check the math answer or Parent PIN.")
    with b2:
        if st.button("← Back to Kids Home", key="btn_gate_back_kids"):
            st.session_state["active_user_role"] = "Student"
            st.session_state["active_screen"] = "student_dashboard"
            st.rerun()
    return False


# ============================================================================
# TELUGU GRAMMAR, SAAMETHALU & PODUPU KATHALU TAB
# ============================================================================

def render_telugu_grammar_tab(student: Dict[str, Any]) -> None:
    """Render Sandhulu, Samasaalu, Saamethalu & Podupu Kathalu interactive module."""
    st.markdown("#### 📜 తెలుగు వ్యాకరణం, సామెతలు & పొడుపు కథలు")
    g_sec = st.radio(
        "Select Grammar Topic:",
        ["సంధులు (Sandhulu)", "సమాసాలు (Samasaalu)", "సామెతలు (Saamethalu)", "పొడుపు కథలు (Riddles)"],
        horizontal=True,
        key="te_gram_topic",
    )
    if "Sandhulu" in g_sec:
        items = curr_data.TELUGU_GRAMMAR_DATA["Sandhulu"]
        for idx, it in enumerate(items):
            st.info(f"**{it['name']}** — {it['rule']}\n\n📌 Example: `{it['example']}`")
            ans = st.radio(it["question"], it["options"], horizontal=True, key=f"gram_sandhi_{idx}")
            if st.button(f"Check Sandhi #{idx+1}", key=f"btn_sandhi_{idx}"):
                ok = ans == it["answer"]
                res = learn_engine.record_learning_activity(student["student_id"], "Games", "Telugu Sandhulu", "Telugu", "Intermediate", 100.0 if ok else 40.0, student_name=student["name"])
                if ok:
                    _celebrate_reward(res, it["name"])
                else:
                    st.warning(f"Expected: **{it['answer']}**")
    elif "Samasaalu" in g_sec:
        items = curr_data.TELUGU_GRAMMAR_DATA["Samasaalu"]
        for idx, it in enumerate(items):
            st.info(f"**{it['name']}** — {it['rule']}\n\n📌 Example: `{it['example']}`")
            ans = st.radio(it["question"], it["options"], horizontal=True, key=f"gram_sam_{idx}")
            if st.button(f"Check Samasam #{idx+1}", key=f"btn_sam_{idx}"):
                ok = ans == it["answer"]
                res = learn_engine.record_learning_activity(student["student_id"], "Games", "Telugu Samasaalu", "Telugu", "Intermediate", 100.0 if ok else 40.0, student_name=student["name"])
                if ok:
                    _celebrate_reward(res, it["name"])
                else:
                    st.warning(f"Expected: **{it['answer']}**")
    elif "Saamethalu" in g_sec:
        for p in curr_data.TELUGU_GRAMMAR_DATA["Saamethalu"]:
            st.success(f"🌟 **{p['proverb']}**\n\n{p['meaning']}")
    else:
        for idx, r in enumerate(curr_data.TELUGU_GRAMMAR_DATA["PodupuKathalu"]):
            st.markdown(f"**పొడుపు కథ #{idx+1}:** {r['riddle']}")
            ans = st.radio(f"riddle_{idx}", r["options"], horizontal=True, key=f"gram_rid_{idx}", label_visibility="collapsed")
            if st.button(f"Check Riddle #{idx+1}", key=f"btn_rid_{idx}"):
                ok = ans == r["answer"]
                res = learn_engine.record_learning_activity(student["student_id"], "Games", "Podupu Katha", "Telugu", "Beginner", 100.0 if ok else 50.0, student_name=student["name"])
                if ok:
                    _celebrate_reward(res, "Podupu Katha")
                else:
                    st.warning(f"Answer: **{r['answer']}**")


# ============================================================================
# HELP & USER GUIDE (STUDENTS, PARENTS, TEACHERS & AUDIO)
# ============================================================================

def render_help_guide() -> None:
    """Render comprehensive, child-friendly Help & Instructions for Students, Parents, and Teachers."""
    ds.render_module_hero(
        "❓ Help & How to Use AksharaMitra (సహాయం & మార్గదర్శి)",
        "Step-by-step instructions for Students, Parents, and Teachers — Telugu & English (Nursery to Class 10)",
        badge_text="USER GUIDE",
        icon="📘",
    )

    h1, h2 = st.columns(2, gap="large")
    with h1:
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #f43f5e;">
              <h3 style="margin-top:0; color:#e11d48;">🎒 1. For Students (విద్యార్థుల కోసం)</h3>
              <ol style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li><b>Choose Language &amp; Class:</b> Use the top bar to pick <b>Telugu</b> or <b>English</b> and your class (<b>Nursery, LKG, UKG, or Class 1–10</b>).</li>
                <li><b>Letters &amp; Phonics:</b> Tap any letter card to hear it, flip through the Flashcard Carousel, trace on the Writing Pad, and click <b>Score My Tracing</b>.</li>
                <li><b>Picture Books:</b> Open <b>Stories</b>, turn pages with <b>Previous / Next</b>, learn vocabulary, and finish the quiz to earn Stars!</li>
                <li><b>Games &amp; Daily Challenges:</b> Play 7+ games (with optional 45s Timer) and complete Daily Challenges to grow your Streak.</li>
                <li><b>AI Reading Checkup:</b> Click <b>Reading &amp; Listen-Follow</b>, listen at Normal or Slow pace, record your voice, and get instant word-by-word feedback.</li>
                <li><b>Robot Reward Shop:</b> Spend earned Stars ⭐ on Robot Outfits, Stickers, and Themes!</li>
              </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #10b981;">
              <h3 style="margin-top:0; color:#059669;">👩‍🏫 3. For Teachers (ఉపాధ్యాయుల కోసం)</h3>
              <ol style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li>Click <b>Teacher</b> in the top bar (or left sidebar) and complete the quick Adult Verification check.</li>
                <li>View live <b>Telugu vs. English</b> accuracy, WPM speed, fluency, and class-wide weak words.</li>
                <li>Check <b>AI Intervention Recommendations</b> to see which students need extra phonics or slow-pace reading practice.</li>
                <li>Use <b>Assign Reading Exercise</b> to publish homework passages to a specific class or individual student.</li>
              </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with h2:
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #f59e0b;">
              <h3 style="margin-top:0; color:#d97706;">👪 2. For Parents (తల్లిదండ్రుల కోసం)</h3>
              <ol style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li>Click <b>Parent</b> in the top bar (or left sidebar) and verify with the Math check or your 4-digit Parent PIN.</li>
                <li><b>Monitor Progress:</b> Check completed assessments, average accuracy, streak days, and specific weak words.</li>
                <li><b>10-Minute Evening Practice:</b> Use the 1-click Home Practice buttons to read a picture book or practice weak letters together.</li>
                <li><b>Set Weekly Goals &amp; PIN:</b> Configure your child's 4-digit Parent PIN and download printable HTML progress reports.</li>
                <li><b>Offline Mode:</b> Download the complete Bilingual Lesson Pack (<code>.json</code>) for practice without internet.</li>
              </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #8b5cf6;">
              <h3 style="margin-top:0; color:#6d28d9;">🎙️ 4. Voice &amp; Audio Guide</h3>
              <ul style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li><b>Stories:</b> Hema (<code>h7112026-b84e-4e89-a29d-hemavoice01</code>)</li>
                <li><b>Aksharamala &amp; Phonics:</b> Sushma (<code>s8dz6e36-b84e-4e89-a29d-sushmavoice01</code>)</li>
                <li><b>Music &amp; Rhymes:</b> Chirag (<code>c7112026-b84e-4e89-a29d-chiragvoice01</code>)</li>
                <li><b>Reading Assessment:</b> Manideep (<code>m7112026-b84e-4e89-a29d-manideepvoice01</code>)</li>
                <li>All four preserved Voicebox teacher voices run continuously on the server (<code>/api/akshara-voice</code>) with automatic background music ducking during narration and microphone recording.</li>
              </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_learning_library_world(student: Dict[str, Any]) -> None:
    """
    Render 'My Learning Library & Adaptive Topic Explorer' (Engine 1 + Engine 3):
    - 14 classes (Pre-Primary to Class 10) x Telugu & English x 5 Difficulty Tiers
    - Verified NCERT / CBSE / SCERT Telangana / Cambridge metadata & provenance
    - Real Topic Search backed by Class Library + Hybrid RAG + Level-Aware LLM
    - Solar System multi-class differentiation showcase (Class 1, 3, 5, 8, 10)
    - Multi-dimension Student Skill Profile + 7-Step Targeted Remedial Practice Queue
    """
    import html
    import akshara_curriculum_library as curr_lib
    import akshara_adaptive_engine as adaptive_eng
    import aksharamitra_engine as read_eng

    ds.render_module_hero(
        title="My Learning Library & Adaptive Topic Search (నా అభ్యాస గ్రంథాలయం)",
        subtitle="Class-wise Telugu & English Libraries (Pre-Primary – Class 10) • RAG + AI Topic Adaptation • Targeted Skill Practice",
        badge_text="ENGINE 1 + ENGINE 3 • ADAPTIVE LIBRARY",
        icon="📚",
    )

    sid = str(student.get("student_id") or "")
    active_class = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if active_class not in curr_lib.ALL_CLASS_LEVELS:
        active_class = "Class 4"

    # Top Filter Bar: Class, Language, Board, Difficulty, Cross-Class Exploration
    f1, f2, f3, f4, f5 = st.columns([1.15, 0.95, 1.15, 1.0, 1.15])
    with f1:
        sel_cls = st.selectbox("🎓 Class Level", curr_lib.ALL_CLASS_LEVELS, index=curr_lib.ALL_CLASS_LEVELS.index(active_class), key="lib_cls_sel")
        st.session_state["selected_grade"] = sel_cls
    with f2:
        default_lang = st.session_state.get("selected_lang", "English")
        lang_idx = 0 if default_lang == "Telugu" else 1
        sel_lang = st.selectbox("🌐 Language", curr_lib.SUPPORTED_LANGUAGES, index=lang_idx, key="lib_lang_sel")
        st.session_state["selected_lang"] = sel_lang
    with f3:
        sel_board = st.selectbox("🏛️ Curriculum Board", ["All"] + curr_lib.SUPPORTED_BOARDS, key="lib_board_sel")
    with f4:
        sel_diff = st.selectbox("📶 Difficulty Tier", ["All"] + curr_lib.DIFFICULTY_TIERS, key="lib_diff_sel")
    with f5:
        explore_next = st.checkbox("🚀 Explore Next Class (+1)", value=False, key="lib_explore_next", help="Explore Challenge / Next Class material while keeping your enrolled class.")

    lib_data = curr_lib.get_class_library(
        class_level=sel_cls,
        language=sel_lang,
        difficulty_tier=sel_diff,
        board=sel_board,
        include_next_class=explore_next,
    )

    tab_100, tab_browse, tab_search, tab_solar, tab_profile = st.tabs([
        "🌟 100 Topics / Class (1,400+ Library & AI Search)",
        "📖 Class Library & Vocabulary",
        "🔍 Real Topic Search (RAG + AI)",
        "🪐 Solar System Multi-Class Demo",
        "🎯 My Skill Profile & Targeted Drills",
    ])

    with tab_100:
        render_100_topic_reading_studio(student, key_prefix="lib100", navigate_on_select=True)

    with tab_browse:
        st.markdown(
            f"""
            <div style="background:#ffffff; border-left:5px solid #0099e5; border-radius:18px; padding:14px 18px; margin-bottom:14px; box-shadow:0 4px 12px rgba(0,153,229,0.08);">
                <div style="font-size:0.82rem; font-weight:800; color:#0099e5;">
                    {html.escape(lib_data['stage'])} • Board Reference: {html.escape(lib_data['board'])}
                </div>
                <div style="margin-top:4px; color:#0f172a; font-size:0.95rem;">
                    <b>Phonics & Decoding Focus:</b> {html.escape(lib_data['phonics_focus'])}
                </div>
                <div style="margin-top:4px; color:#475569; font-size:0.88rem;">
                    <b>Learning Outcome:</b> {html.escape(lib_data['learning_outcome'])}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### 📘 Class Reading Passages")
        if not lib_data["passages"]:
            ds.render_branded_empty_state(
                "No Passages Under This Filter",
                "Try setting Difficulty Tier or Curriculum Board to 'All' to view all passages for this class.",
            )
        else:
            for p_idx, p in enumerate(lib_data["passages"]):
                meta = p.get("metadata", {})
                st.markdown(
                    f"""
                    <div style="background:#ffffff; border:2px solid #bae6fd; border-radius:20px; padding:16px 20px; margin-bottom:12px;">
                        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
                            <span style="background:#e0f2fe; color:#0099e5; padding:3px 10px; border-radius:999px; font-size:0.78rem; font-weight:800;">
                                {html.escape(p['class_level'])} • {html.escape(p['difficulty_tier'])} • {html.escape(p['board'])}
                            </span>
                            <span style="background:#d1fae5; color:#065f46; padding:3px 10px; border-radius:999px; font-size:0.76rem; font-weight:700;">
                                Provenance: {html.escape(p.get('verification_status', 'supplemental_original'))}
                            </span>
                        </div>
                        <h4 style="margin:10px 0 6px 0; color:#0f172a;">{html.escape(p['title'])}</h4>
                        <p style="font-size:1.05rem; line-height:1.7; color:#1e293b;">{html.escape(p['body_text'])}</p>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Words: {meta.get('word_count', 0)} • Sentences: {meta.get('sentence_count', 1)} • Source: {html.escape(p.get('source_title') or p['board'])}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button("🎙️ Practice Reading This Passage", key=f"lib_assess_{p['item_id']}_{p_idx}", type="primary"):
                    st.session_state["custom_assessment_passage"] = {
                        "title": p["title"],
                        "language": p["language"],
                        "grade": p["class_level"],
                        "reference_text": p["body_text"],
                        "target_wpm": read_eng.get_target_wpm_for_class(p["class_level"], p["language"]),
                    }
                    st.session_state["active_screen"] = "reading_assessment"
                    st.rerun()

        st.markdown("### 🔤 Class Vocabulary Builder")
        if lib_data["vocab"]:
            v_cols = st.columns(min(2, len(lib_data["vocab"])))
            for idx, v in enumerate(lib_data["vocab"]):
                with v_cols[idx % len(v_cols)]:
                    st.markdown(
                        f"""
                        <div style="background:#ffffff; border-top:4px solid #ffd43b; border-radius:18px; padding:14px; margin-bottom:10px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
                            <div style="font-size:1.25rem; font-weight:800; color:#0099e5;">{html.escape(v['word'])}
                                <span style="font-size:0.78rem; color:#64748b; font-weight:600;">({html.escape(v['difficulty_tier'])})</span>
                            </div>
                            <div style="color:#0f172a; margin-top:4px;"><b>Meaning:</b> {html.escape(v['meaning'])}</div>
                            <div style="color:#475569; font-size:0.86rem; margin-top:3px;">
                                <b>Syllables:</b> <code>{html.escape(v['syllable_split'])}</code> • <b>Pattern:</b> {html.escape(v['spelling_pattern'])}
                            </div>
                            <div style="color:#334155; font-size:0.88rem; margin-top:5px;"><i>"{html.escape(v['example_sentence'])}"</i></div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        if lib_data["questions"]:
            st.markdown("### 🧠 Quick Comprehension Check")
            q_item = lib_data["questions"][0]
            ans_pick = st.radio(q_item["question_text"], q_item["options"], key=f"lib_q_{q_item['question_id']}")
            if st.button("✅ Check Answer", key=f"lib_q_btn_{q_item['question_id']}"):
                if ans_pick == q_item["correct_answer"]:
                    st.success(f"🌟 Great reasoning! {q_item['explanation']}")
                else:
                    st.info("Good try! Re-read the passage above carefully and look for the clue.")

    with tab_search:
        st.markdown("Search any topic (e.g., **Solar System**, **Water Cycle**, **Animals**, **Kakatiya**, **Forests**) — AksharaMitra retrieves from the class library, checks Hybrid RAG, and adapts to your selected Class & Language.")
        s_col1, s_col2 = st.columns([3, 1])
        with s_col1:
            topic_q = st.text_input("Topic to explore:", value="Solar System", key="topic_search_box")
        with s_col2:
            st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
            do_search = st.button("🔎 Search & Adapt", type="primary", use_container_width=True, key="topic_search_btn")

        if do_search and topic_q.strip():
            with st.spinner(f"Adapting '{topic_q}' for {sel_cls} ({sel_lang})..."):
                st.session_state["last_topic_search_res"] = adaptive_eng.search_and_adapt_topic(
                    query=topic_q,
                    class_level=sel_cls,
                    language=sel_lang,
                    board=sel_board if sel_board != "All" else "NCERT",
                    difficulty_tier=sel_diff if sel_diff != "All" else "Intermediate",
                    student_id=sid,
                )
        res = st.session_state.get("last_topic_search_res") or {}
        if res:
            adapted = res.get("adapted_lesson")
            if adapted:
                st.markdown(
                    f"""
                    <div style="background:#ffffff; border:2.5px solid #20c997; border-radius:20px; padding:18px 22px; margin-top:10px;">
                        <span style="background:#d1fae5; color:#065f46; padding:3px 10px; border-radius:999px; font-size:0.78rem; font-weight:800;">
                            {html.escape(adapted['provenance'])} • Tailored for {html.escape(adapted['class_level'])} ({html.escape(adapted['language'])})
                        </span>
                        <h3 style="margin:10px 0 8px 0; color:#0099e5;">{html.escape(adapted['title'])}</h3>
                        <p style="font-size:1.06rem; line-height:1.7; color:#0f172a;">{html.escape(adapted['passage'])}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            if res.get("local_hits"):
                st.caption(f"Found {len(res['local_hits'])} library match(es) across classes.")

    with tab_solar:
        st.markdown("Compare how **the exact same topic ('Solar System')** adapts automatically across **Class 1, Class 3, Class 5, Class 8, and Class 10** in Telugu & English:")
        solar_rows = curr_lib.get_solar_system_multiclass_comparison(language=sel_lang)
        for sr in solar_rows:
            st.markdown(
                f"""
                <div style="background:#ffffff; border-left:5px solid #ff6b6b; border-radius:16px; padding:12px 16px; margin-bottom:10px;">
                    <div style="font-weight:800; color:#0099e5;">{html.escape(sr['class_level'])} • {html.escape(sr['difficulty_tier'])} • {sr['word_count']} words</div>
                    <div style="font-weight:700; color:#0f172a; margin-top:3px;">{html.escape(sr['title'])}</div>
                    <div style="color:#334155; font-size:0.93rem; margin-top:4px;">{html.escape(sr['body_text'])}</div>
                    <div style="color:#64748b; font-size:0.8rem; margin-top:4px;"><b>Key Words:</b> {html.escape(', '.join(sr['vocab_words']))}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with tab_profile:
        plan = adaptive_eng.get_adaptive_student_plan(sid, sel_cls, sel_lang)
        st.info(f"**Adaptive Recommendation:** {plan['next_step']}")
        skills = plan["skill_profile"]
        if not skills:
            ds.render_branded_empty_state(
                "Skill Profile Waiting for Evidence",
                "Complete 1 reading assessment to populate your independent Accuracy, Pronunciation, and Fluency scores.",
                "🎙️ Go to Reading Assessment",
                "reading_assessment",
                key="skill_empty_btn",
            )
        else:
            scols = st.columns(min(3, len(skills)))
            for idx, sk in enumerate(skills):
                with scols[idx % len(scols)]:
                    st.metric(
                        sk["skill_key"].replace("_", " ").title(),
                        f"{sk['mastery_score']}%",
                        f"{sk['current_level']} ({sk['evidence_count']} attempts)",
                    )
        drills = plan["active_targeted_drills"]
        if drills:
            st.markdown("### 🔁 7-Step Targeted Remedial Practice Queue")
            for d in drills[:5]:
                st.markdown(f"- **{d['target_item']}** (`{d['error_category']}`) — Current Step: `{d['stage'].upper()}` | Baseline: {d['baseline_score']}% -> Latest: {d['latest_score']}%")


def render_progressive_mastery_hub(student: Dict[str, Any]) -> None:
    """
    Render the 8-Level Continuous Learning Pathway, Multi-Type Class Assessments,
    Daily/Weekly/Monthly Challenges, Achievement Center, and Dual Certificate Hub.
    """
    import html
    import akshara_mastery_engine as mastery_eng
    import akshara_curriculum_library as curr_lib

    sid = str(student.get("student_id") or "")
    sname = str(student.get("name") or "Explorer")
    cls_lvl = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if cls_lvl not in curr_lib.ALL_CLASS_LEVELS:
        cls_lvl = "Class 4"

    ds.render_module_hero(
        f"🏆 {cls_lvl} Learning Levels, Challenges & Mastery Pathway",
        "Continuous Level 1 -> Level 8 Progression • Daily, Weekly & Monthly Challenges • Skill & Class Mastery Certificates",
        badge_text="CONTINUOUS MASTERY",
        icon="🏆",
    )

    c1, c2 = st.columns(2)
    with c1:
        p_cls = st.selectbox("🎓 Pathway Class:", curr_lib.ALL_CLASS_LEVELS, index=curr_lib.ALL_CLASS_LEVELS.index(cls_lvl), key="mast_cls_sel")
    with c2:
        p_lang = st.selectbox("🌐 Pathway Language:", ["English", "Telugu"], key="mast_lang_sel")

    tab_levels, tab_chal, tab_certs = st.tabs([
        "🚀 1. 8-Level Continuous Pathway",
        "🔥 2. Daily, Weekly & Monthly Challenges",
        "📜 3. Achievement & Certificate Center",
    ])

    with tab_levels:
        levels = mastery_eng.get_progressive_levels_for_student(sid, p_cls, p_lang)
        cols = st.columns(4)
        for idx, lv in enumerate(levels):
            with cols[idx % 4]:
                st_col = "#20c997" if lv["status"] == "completed" else ("#0099e5" if lv["status"] in ("unlocked", "in_progress") else "#94a3b8")
                icon = "✅" if lv["status"] == "completed" else ("🔓" if lv["status"] in ("unlocked", "in_progress") else "🔒")
                st.markdown(
                    f"""
                    <div style="background:#ffffff; border:2px solid {st_col}; border-radius:16px; padding:10px 12px; margin-bottom:8px;">
                        <div style="font-weight:800; color:{st_col}; font-size:0.85rem;">{icon} Level {lv['level']}: {html.escape(lv['name'])}</div>
                        <div style="font-size:0.78rem; color:#475569;">Best: {lv['best_score_pct']}% • {lv['attempts']} try</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        unlocked_nums = [lv["level"] for lv in levels if lv["status"] != "locked"] or [1]
        default_lv = int(st.session_state.get("active_pathway_level", unlocked_nums[-1]))
        if default_lv not in unlocked_nums:
            default_lv = unlocked_nums[-1]
        sel_lv = st.selectbox("Select Active Level Assessment:", unlocked_nums, index=unlocked_nums.index(default_lv), format_func=lambda n: f"Level {n} — {next(l['name'] for l in levels if l['level']==n)}", key="mast_lv_pick")

        qs = mastery_eng.get_level_assessment_questions(p_cls, p_lang, sel_lv)
        ans_map: Dict[str, str] = {}
        for q in qs:
            ans_map[q["id"]] = st.radio(q["prompt"], q["options"], key=f"mast_q_{q['id']}")

        if st.button(f"📝 Submit Level {sel_lv} Assessment", key="mast_submit_btn", type="primary"):
            res = mastery_eng.evaluate_and_save_level_assessment(sid, p_cls, p_lang, sel_lv, ans_map, qs)
            st.session_state["last_level_result"] = res

        last_res = st.session_state.get("last_level_result")
        if last_res:
            if last_res["passed"]:
                st.success(f"🌟 {last_res['feedback_message']} (+{last_res['xp_awarded']} XP, +{last_res['stars_earned']} Stars)")
                if last_res.get("next_unlocked_level"):
                    nxt = last_res["next_unlocked_level"]
                    if st.button(f"➡️ Continue to Level {nxt}", key="mast_next_lvl_btn", type="primary"):
                        st.session_state["active_pathway_level"] = nxt
                        st.session_state.pop("last_level_result", None)
                        st.rerun()
            else:
                st.info(f"💪 {last_res['feedback_message']}")
                for m in last_res.get("mistakes", []):
                    st.caption(f"• Tip: {m['explanation']}")

    with tab_chal:
        wm = mastery_eng.get_weekly_and_monthly_challenges(sid)
        st.markdown(f"### 📅 Weekly 7-Day Pathway (`{wm['week_id']}`) — {wm['weekly_completed_count']}/7 Completed")
        for w in wm["weekly"]:
            wc1, wc2 = st.columns([3.5, 1])
            with wc1:
                st.markdown(f"{'✅' if w['completed'] else '⬜'} **Day {w['day']}: {w['title']}**")
            with wc2:
                if not w["completed"] and st.button("Complete", key=f"wk_btn_{w['key']}"):
                    mastery_eng.increment_period_challenge(sid, "weekly", w["key"], 1, 1, 25, 2)
                    st.rerun()

        st.markdown(f"### 🗓️ Monthly Learning Journeys (`{wm['month_id']}`) — {wm['monthly_completed_count']}/{len(wm['monthly'])} Completed")
        for m in wm["monthly"]:
            st.progress(min(1.0, m["progress"] / max(1, m["target"])), text=f"{m['title']} ({m['progress']}/{m['target']})")

    with tab_certs:
        elig = mastery_eng.check_class_mastery_eligibility(sid, p_cls, p_lang)
        st.markdown(f"### 🏆 Class Mastery Progress ({p_cls} • {p_lang}): **{elig['progress_pct']}%**")
        st.progress(min(1.0, elig["progress_pct"] / 100.0))
        for cr in elig["completed_requirements"]:
            st.markdown(f"- ✅ {cr}")
        for rr in elig["remaining_requirements"]:
            st.markdown(f"- ⏳ {rr}")

        c_btn1, c_btn2 = st.columns(2)
        with c_btn1:
            if st.button("🌟 Claim Skill Achievement Certificate (Reading)", key="btn_claim_skill_cert"):
                sc = mastery_eng.issue_skill_certificate(sid, p_cls, p_lang, "reading_accuracy")
                if sc.get("issued"):
                    st.success(f"Issued: {sc['certificate']['title']}")
                else:
                    st.info(sc.get("reason", "Complete more skill practice first."))
        with c_btn2:
            if st.button("🎓 Claim Class Mastery Certificate", key="btn_claim_class_cert", type="primary", disabled=not elig["eligible"]):
                mc = mastery_eng.issue_class_mastery_certificate(sid, p_cls, p_lang)
                if mc.get("issued"):
                    st.balloons()
                    st.success(f"Congratulations! Earned {mc['certificate']['title']}")

        certs = mastery_eng.get_student_certificates(sid)
        if certs:
            st.markdown("### 🎖️ My Earned Certificates")
            for c in certs:
                dl_html = mastery_eng.render_certificate_html(c, sname)
                st.download_button(
                    f"📥 Download {c['title']} ({c['cert_id']})",
                    data=dl_html.encode("utf-8"),
                    file_name=f"{c['cert_id']}.html",
                    mime="text/html",
                    key=f"dl_{c['cert_id']}",
                )



def _activate_topic_for_reading(topic_obj: Dict[str, Any], navigate_to_reader: bool = True) -> None:
    """Load any selected 100-topic or LLM-generated passage directly into the main Reading Assessment stage."""
    import telugu_reading_data as tr_data
    lang = topic_obj.get("language", "English")
    cls = topic_obj.get("class_level", "Class 4")
    diff_map = {"Easy": "Beginner", "Medium": "Intermediate", "Hard": "Advanced"}
    diff = diff_map.get(topic_obj.get("difficulty_level", "Medium"), "Intermediate")

    st.session_state["selected_language"] = lang
    st.session_state["selected_lang"] = lang
    st.session_state["selected_grade"] = cls
    st.session_state["selected_difficulty"] = diff
    base_p = tr_data.get_passage(lang, diff)
    st.session_state["custom_passage"] = {
        **base_p,
        "title": topic_obj["title"],
        "subtitle": f"{topic_obj.get('concept', 'Reading')} • {cls} • {topic_obj.get('difficulty_level', 'Adaptive')}",
        "concept": topic_obj.get("concept", "Lessons (పాఠాలు)"),
        "grade_band": cls,
        "target_wpm": topic_obj.get("target_wpm", base_p.get("target_wpm", 45)),
        "reference_text": topic_obj["reference_text"],
        "student_recognized_text": topic_obj["reference_text"],
        "source": topic_obj.get("source", "AksharaMitra 1,400-Topic Library"),
        "topic_svg": ds.get_topic_illustration_svg(topic_obj["title"], topic_obj.get("concept", ""), size=74),
    }
    st.session_state["active_topic_id"] = topic_obj.get("topic_id")
    st.session_state["assessment_submitted"] = False
    if navigate_to_reader:
        st.session_state["active_screen"] = "reading_assessment"
    st.rerun()


def render_100_topic_reading_studio(
    student: Dict[str, Any],
    key_prefix: str = "studio100",
    navigate_on_select: bool = True,
) -> None:
    """
    Reference-inspired Reading Topic Browser & Dual-Mode Search (14 Classes x 100 Topics = 1,400 Topics):
      - Class <= 5 (Pre-Primary..Class 5): Colorful Playful Kids Theme matching uploaded reference.
      - Class > 5  (Class 6..10): Sleek Professional Scholar Theme.
      - Dual-Mode Search: Built-in 1,400-topic search first, plus Gemini/Groq LLM generation for any custom topic.
    """
    import html
    import akshara_topic_catalog as catalog

    active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if active_cls not in catalog.ALL_CLASSES:
        active_cls = "Class 4"

    c1, c2, c3 = st.columns([1.2, 1.0, 1.2])
    with c1:
        sel_cls = st.selectbox(
            "🎓 Class Level (Switches Kids / Pro Theme):",
            catalog.ALL_CLASSES,
            index=catalog.ALL_CLASSES.index(active_cls),
            key=f"{key_prefix}_cls_sel",
        )
        st.session_state["selected_grade"] = sel_cls
    with c2:
        cur_lang = st.session_state.get("selected_language", "Telugu")
        lang_idx = 0 if cur_lang == "Telugu" else 1
        sel_lang = st.selectbox(
            "🌐 Reading Language:",
            ["Telugu", "English"],
            index=lang_idx,
            key=f"{key_prefix}_lang_sel",
        )
        st.session_state["selected_language"] = sel_lang
        st.session_state["selected_lang"] = sel_lang
    with c3:
        sel_diff = st.selectbox(
            "📶 Word Difficulty Level:",
            ["All", "Easy", "Medium", "Hard"],
            key=f"{key_prefix}_diff_sel",
        )

    # Apply age-adaptive theme immediately when class changes!
    ds.inject_age_adaptive_theme(sel_cls)
    young = catalog.is_young_learner_class(sel_cls)

    if young:
        st.markdown(
            f"""
            <div style="background:linear-gradient(135deg,#5ec6bd 0%,#7c5cfc 100%); border-radius:24px; padding:18px 24px; color:#ffffff; margin:6px 0 14px 0; box-shadow:0 12px 26px rgba(124,92,252,0.18);">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
                    <div>
                        <span style="background:rgba(255,255,255,0.22); padding:4px 12px; border-radius:999px; font-size:0.75rem; font-weight:800;">
                            ✨ PLAYFUL KIDS MODE • {html.escape(sel_cls.upper())} • 100 TOPICS
                        </span>
                        <h3 style="margin:8px 0 4px 0; color:#ffffff; font-family:'Fredoka',sans-serif; font-size:1.5rem;">
                            Let's Make {html.escape(sel_lang)} Reading Fun! 🌟
                        </h3>
                        <p style="margin:0; font-size:0.9rem; color:#f5f3ff;">
                            Pick any of 100 topics across Lessons, Poems, Telugu Padyalu, Stories &amp; Word Levels — or search any topic!
                        </p>
                    </div>
                    <div style="background:rgba(255,255,255,0.18); border-radius:18px; padding:10px 16px; text-align:center;">
                        <div style="font-size:1.4rem; font-weight:800;">100</div>
                        <div style="font-size:0.72rem; font-weight:700;">{html.escape(sel_cls)} Topics</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div style="background:linear-gradient(135deg,#0f172a 0%,#1e3a8a 100%); border-radius:14px; padding:18px 24px; color:#ffffff; margin:6px 0 14px 0; box-shadow:0 8px 20px rgba(15,23,42,0.15); border-left:5px solid #38bdf8;">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
                    <div>
                        <span style="background:#1e293b; border:1px solid #38bdf8; color:#bae6fd; padding:3px 10px; border-radius:6px; font-size:0.74rem; font-weight:700;">
                            🎓 PROFESSIONAL SCHOLAR MODE • {html.escape(sel_cls.upper())} • 100 TOPICS
                        </span>
                        <h3 style="margin:8px 0 4px 0; color:#ffffff; font-size:1.4rem;">
                            {html.escape(sel_cls)} {html.escape(sel_lang)} Reading &amp; Comprehension Curriculum
                        </h3>
                        <p style="margin:0; font-size:0.88rem; color:#cbd5e1;">
                            Browse 100 structured passages (Lessons, Poetry, Telugu Padyalu, Literature &amp; Science) or query Gemini / Groq AI.
                        </p>
                    </div>
                    <div style="background:#1e293b; border-radius:10px; padding:10px 16px; text-align:center;">
                        <div style="font-size:1.35rem; font-weight:800; color:#38bdf8;">100</div>
                        <div style="font-size:0.72rem; color:#cbd5e1;">Class Topics</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Dual-Mode Smart Search Bar (1,400-topic library + Gemini/Groq LLM)
    sc1, sc2, sc3 = st.columns([2.6, 0.9, 1.1])
    with sc1:
        q_text = st.text_input(
            "🔍 Search 1,400 Topics or Type Any Custom Topic (Gemini / Groq AI):",
            placeholder="e.g., Vemana, Thirsty Crow, Photosynthesis, Cricket, Chandrayaan...",
            key=f"{key_prefix}_search_input",
        )
    with sc2:
        st.markdown("<div style='height:27px'></div>", unsafe_allow_html=True)
        btn_search = st.button("🔎 Search Library", key=f"{key_prefix}_btn_search", type="primary", use_container_width=True)
    with sc3:
        st.markdown("<div style='height:27px'></div>", unsafe_allow_html=True)
        btn_ai = st.button("✨ Ask Gemini / Groq", key=f"{key_prefix}_btn_ai", use_container_width=True)

    if (btn_search or btn_ai) and q_text.strip():
        with st.spinner("Searching library & preparing passage..."):
            st.session_state[f"{key_prefix}_search_res"] = catalog.smart_search_topics_or_llm(
                query=q_text.strip(),
                class_level=sel_cls,
                language=sel_lang,
                force_llm=btn_ai,
            )

    s_res = st.session_state.get(f"{key_prefix}_search_res")
    if s_res and s_res.get("query"):
        if s_res["mode"] == "library_match" and s_res["library_hits"]:
            st.success(f"📚 Found {len(s_res['library_hits'])} matching topic(s) in the built-in 1,400-topic library for **'{s_res['query']}'**:")
            for m_idx, hit in enumerate(s_res["library_hits"][:6]):
                mc1, mc2 = st.columns([3.5, 1.1])
                with mc1:
                    st.markdown(f"**{hit['icon']} #{hit['topic_num']} {hit['title']}** — `{hit['class_level']}` • `{hit['concept']}` • `{hit['difficulty_level']}`")
                with mc2:
                    if st.button("📖 Read Now", key=f"{key_prefix}_hit_{m_idx}_{hit['topic_id']}", use_container_width=True):
                        _activate_topic_for_reading(hit, navigate_to_reader=navigate_on_select)
        elif s_res.get("llm_passage"):
            lp = s_res["llm_passage"]
            st.info(f"✨ **Generated Custom Passage ({lp['source']})** for **{lp['class_level']} ({lp['language']})**:")
            st.markdown(f"**{lp['title']}**\n\n{lp['reference_text']}")
            if st.button("🎙️ Load Custom Passage into Main Reader ➜", key=f"{key_prefix}_load_llm", type="primary"):
                _activate_topic_for_reading(lp, navigate_to_reader=navigate_on_select)

    # Concept Pill Filter + All 100 Class Topics Browser
    sel_concept = st.radio(
        "📚 Reading Concepts:",
        catalog.READING_CONCEPTS,
        horizontal=True,
        key=f"{key_prefix}_concept_pill",
    )

    topics = catalog.get_topics_for_class(
        class_level=sel_cls,
        language=sel_lang,
        concept=sel_concept,
        difficulty=sel_diff,
    )
    per_page = 10
    total_pages = max(1, (len(topics) + per_page - 1) // per_page)
    pg_key = f"{key_prefix}_pg_num"
    if pg_key not in st.session_state or st.session_state[pg_key] > total_pages:
        st.session_state[pg_key] = 1
    p_c1, p_c2, p_c3 = st.columns([1.2, 2.2, 1.2])
    with p_c1:
        if st.button("◀ Prev Page", key=f"{key_prefix}_prev_pg", disabled=(st.session_state[pg_key] <= 1), use_container_width=True):
            st.session_state[pg_key] -= 1
            st.rerun()
    with p_c2:
        st.markdown(f"<div style='text-align:center;font-weight:800;color:#1e3a8a;padding-top:6px;'>Showing {len(topics)} topics • Page {st.session_state[pg_key]} of {total_pages}</div>", unsafe_allow_html=True)
    with p_c3:
        if st.button("Next Page ▶", key=f"{key_prefix}_next_pg", disabled=(st.session_state[pg_key] >= total_pages), use_container_width=True):
            st.session_state[pg_key] += 1
            st.rerun()
    start_i = (st.session_state[pg_key] - 1) * per_page
    shown = topics[start_i : start_i + per_page]

    for row_i in range(0, len(shown), 2):
        t_cols = st.columns(2, gap="medium")
        for col_j in range(2):
            if row_i + col_j >= len(shown):
                continue
            t = shown[row_i + col_j]
            pal = ds.get_concept_card_palette(t["concept"], young=young)
            t_svg = ds.get_topic_illustration_svg(t["title"], t["concept"], size=58)
            card_radius = "22px" if young else "12px"
            with t_cols[col_j]:
                st.markdown(
                    f"""
                    <div style="background:{pal['bg']}; border:1.8px solid {pal['border']}; border-radius:{card_radius}; padding:14px 16px; margin-bottom:8px; box-shadow:0 8px 20px rgba(15,23,42,0.06); display:flex; align-items:center; gap:14px;">
                        <div style="flex-shrink:0;">{t_svg}</div>
                        <div style="min-width:0;">
                            <span style="display:inline-block; background:{pal['pill_bg']}; color:{pal['pill_fg']}; padding:3px 10px; border-radius:999px; font-size:0.74rem; font-weight:800;">
                                {t['icon']} #{t['topic_num']} • {html.escape(t['difficulty_level'])}
                            </span>
                            <div style="font-weight:800; font-size:1.0rem; color:#0f172a; margin-top:5px;">
                                {html.escape(t['title'])}
                            </div>
                            <div style="font-size:0.78rem; color:#475569;">
                                {html.escape(t['concept'])} • {html.escape(t['subtitle'])}
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"▶ Read #{t['topic_num']}", key=f"{key_prefix}_open_{t['topic_id']}", use_container_width=True):
                    _activate_topic_for_reading(t, navigate_to_reader=navigate_on_select)



# ============================================================================
# DEDICATED CLASS DASHBOARD, 1,120-TOPIC BROWSER & SPELLING STUDIO
# ============================================================================

def render_class_dashboard_page(student: Dict[str, Any]) -> None:
    """Clean, uncluttered class-specific dashboard showing ONLY relevant modules for the chosen class."""
    import akshara_class_content as cc
    import akshara_topic_catalog as catalog

    cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if cls not in cc.ALL_CLASSES:
        cls = "Class 4"

    # Stage 2: Dedicated Pre-Primary & Nursery playful early-years experience
    if cls in ("Pre-Primary", "Nursery"):
        import akshara_early_years_ui as _ey_ui
        _ey_ui.render_early_years_dashboard(student, cls)
        return

    # Stage 3+: Unified 4-band age-calibrated dashboards for LKG through Class 10
    if cls in cc.ALL_CLASSES:
        import akshara_class_dashboard_ui as _cd_ui
        _cd_ui.render_class_dashboard_unified(student, cls)
        return

    prof = cc.get_class_profile(cls)
    ds.inject_age_adaptive_theme(cls)

    cur_lang = st.session_state.get("selected_language", "Telugu")
    safe_name = _html.escape(student.get("name") or "Learner")

    # Age-adaptive 4-band hero banner for the selected class
    theme_t = ds.get_age_theme_tokens(cls)
    st.markdown(
        f"""
        <div class="ak-enter" style="background:{theme_t['hero_grad']}; color:#ffffff; border-radius:{theme_t['radius']}; padding:20px 26px; margin-bottom:16px; box-shadow:{theme_t['hero_shadow']}; border-bottom:{theme_t['border_bottom']};">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
            <div>
              <span style="background:{theme_t['badge_bg']}; color:{theme_t['badge_fg']}; padding:4px 12px; border-radius:999px; font-size:0.78rem; font-weight:800;">
                🎓 {_html.escape(cls.upper())} DASHBOARD • {_html.escape(prof['age'])}
              </span>
              <h2 style="margin:8px 0 4px 0; color:#ffffff; font-family:{theme_t['heading_font']};">
                Hello {safe_name}! Ready for {_html.escape(cls)} ({_html.escape(cur_lang)})
              </h2>
              <p style="margin:0; font-size:0.92rem; color:{theme_t['sub_fg']};">
                Focus: {_html.escape(prof['focus'])}
              </p>
            </div>
            <div style="background:rgba(255,255,255,0.16); border-radius:14px; padding:10px 16px; text-align:center;">
              <div style="font-size:1.35rem; font-weight:800;">500 Items</div>
              <div style="font-size:0.74rem; color:#fef08a;">200 Passages • 100 Stories • 100 Poems • 100 Spelling</div>
              <div style="font-size:0.74rem; color:{theme_t['sub_fg']};">Target {prof['wpm_te'] if cur_lang=='Telugu' else prof['wpm_en']} WPM</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    bar_c1, bar_c2, bar_c3 = st.columns([1.2, 1.3, 1.5])
    with bar_c1:
        if st.button("🔄 Switch Class", key="cd_switch_cls_btn", use_container_width=True):
            st.session_state["active_screen"] = "student_dashboard"
            st.rerun()
    with bar_c2:
        new_lang = st.radio("Language:", ["Telugu", "English"], index=(0 if cur_lang == "Telugu" else 1), horizontal=True, key="cd_lang_radio")
        if new_lang != cur_lang:
            st.session_state["selected_language"] = new_lang
            st.session_state["selected_lang"] = new_lang
            topics_cls = catalog.get_topics_for_class(cls, new_lang)
            if topics_cls:
                _activate_topic_for_reading(topics_cls[0], navigate_to_reader=False)
            st.rerun()
    with bar_c3:
        if st.button("🚀 Quick Start: Read Passage Now", key="cd_quick_read_btn", type="primary", use_container_width=True):
            topics_cls = catalog.get_topics_for_class(cls, st.session_state.get("selected_language", "Telugu"))
            if topics_cls:
                _activate_topic_for_reading(topics_cls[0], navigate_to_reader=True)
            else:
                st.session_state["active_screen"] = "reading_assessment"
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    mods = prof["dashboard_modules"]
    for r_i in range(0, len(mods), 3):
        cols = st.columns(3, gap="medium")
        for c_j in range(3):
            if r_i + c_j >= len(mods):
                continue
            m = mods[r_i + c_j]
            with cols[c_j]:
                delay_cls = f"ak-delay-{(c_j % 3) + 1}"
                st.markdown(
                    f"""
                    <div class="ak-card-interactive ak-enter {delay_cls}" style="border-top:5px solid {m['color']}; margin-bottom:10px; min-height:162px; display:flex; flex-direction:column; justify-content:flex-start; word-wrap:break-word; overflow-wrap:anywhere;">
                      <div style="font-size:2rem; line-height:1.1;">{m['icon']}</div>
                      <div style="font-weight:800; font-size:1.06rem; color:#0f172a; margin-top:8px;">{_html.escape(m['title'])}</div>
                      <div style="font-size:0.86rem; color:#334155; margin-top:4px; line-height:1.5;">{_html.escape(m['desc'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"Open {m['icon']}", key=f"cd_mod_{cls}_{r_i}_{c_j}", use_container_width=True, type="primary" if m["screen"] == "reading_topics" else "secondary"):
                    st.session_state["active_screen"] = m["screen"]
                    st.rerun()


def render_reading_topics_page(student: Dict[str, Any]) -> None:
    """Dedicated, clean, paginated browser across 2,800 distinct Telugu & English reading topics."""
    import akshara_topic_catalog as catalog

    cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if cls not in catalog.ALL_CLASSES:
        cls = "Class 4"
    cur_lang = st.session_state.get("selected_language", "Telugu")
    if cur_lang not in ("Telugu", "English"):
        cur_lang = "Telugu"

    # Sync class/language changes from topbar or Class Island so stale filter state never overrides them
    if st.session_state.get("_rt_synced_cls") != cls:
        st.session_state["_rt_synced_cls"] = cls
        st.session_state["rt_page_num"] = 1
    if st.session_state.get("_rt_synced_lang") != cur_lang:
        st.session_state["_rt_synced_lang"] = cur_lang
        st.session_state["rt_lang"] = cur_lang
        st.session_state["rt_page_num"] = 1

    stage_subtitles = {
        "Pre-Primary": "Practice familiar words.",
        "Nursery": "Practice two-word combinations.",
        "LKG": "Practice short phrases.",
        "UKG": "Practice simple sentences.",
    }
    stage_subtitle = stage_subtitles.get(cls, "Explore graded reading passages.")
    action_hints = {
        "Pre-Primary": ("▶ Practice Word", "word"),
        "Nursery": ("▶ Practice Word", "word pair"),
        "LKG": ("▶ Practice Phrase", "phrase"),
        "UKG": ("▶ Practice Line", "sentence"),
    }
    hint_btn, hint_noun = action_hints.get(cls, ("▶ Read Passage", "topic"))
    hero_subtitle = (
        f"{stage_subtitle} Browse {cls}'s 100 Telugu and 100 English items."
        if cls in stage_subtitles
        else f"{stage_subtitle} Browse this class's 200 unique passages (100 Telugu + 100 English) or explore all 2,800 topics across Pre-Primary to Class 10."
    )

    top_l, top_r = st.columns([1.1, 3])
    with top_l:
        if st.button("← Class Dashboard", key="rt_back_cd", use_container_width=True):
            st.session_state["active_screen"] = "class_dashboard"
            st.rerun()
    with top_r:
        st.caption(f"Active Class: **{cls}** • Click **{hint_btn}** on any {hint_noun} to open it with instant Manideep narration.")

    ds.render_module_hero(
        f"📚 Reading Topics Library — {cls}",
        hero_subtitle,
        badge_text="READ-ALOUD TOPIC BANK • TELUGU & ENGLISH",
        icon="📖",
    )

    with st.expander("🎛️ Filter & Search Topics (Language, Concept, Difficulty)", expanded=False):
        f1, f2, f3, f4 = st.columns([1.2, 1.0, 1.2, 1.0])
        with f1:
            scope = st.radio("Topic Scope:", [f"{cls} Only (100)", "All Classes (1,400)"], horizontal=True, key="rt_scope")
        with f2:
            if "rt_lang" not in st.session_state:
                st.session_state["rt_lang"] = cur_lang
            sel_lang = st.selectbox("Language:", ["Telugu", "English"], key="rt_lang")
            if sel_lang != cur_lang:
                st.session_state["selected_language"] = sel_lang
                st.session_state["selected_lang"] = sel_lang
                st.session_state["_rt_synced_lang"] = sel_lang
                st.session_state["rt_page_num"] = 1
                st.rerun()
        with f3:
            sel_concept = st.selectbox("Concept:", catalog.READING_CONCEPTS, key="rt_concept")
        with f4:
            sel_diff = st.selectbox("Difficulty:", ["All", "Easy", "Medium", "Hard"], key="rt_diff")

        s_c1, s_c2 = st.columns([3, 1])
        with s_c1:
            search_q = st.text_input("🔍 Search topics or generate custom passage:", placeholder="e.g., Solar System, Water Cycle, Vemana, Sparrow...", key="rt_search_q")
        with s_c2:
            st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
            gen_ai = st.button("✨ Generate Custom", key="rt_gen_ai", use_container_width=True)

    if gen_ai and search_q.strip():
        with st.spinner(f"Creating {cls} {sel_lang} passage for '{search_q.strip()}'..."):
            st.session_state["rt_ai_res"] = catalog.smart_search_topics_or_llm(search_q.strip(), cls, sel_lang, force_llm=True)

    ai_res = st.session_state.get("rt_ai_res") or {}
    if ai_res.get("llm_passage"):
        lp = ai_res["llm_passage"]
        st.info(f"✨ **{lp['title']}** ({lp['source']})\n\n{lp['reference_text']}")
        if st.button("▶ Open Custom Passage in Reader", key="rt_open_ai_btn", type="primary"):
            _activate_topic_for_reading(lp, navigate_to_reader=True)

    if scope.startswith("All Classes"):
        topics = catalog.get_all_topics(language=sel_lang, concept=sel_concept, difficulty=sel_diff)
    else:
        topics = catalog.get_topics_for_class(cls, language=sel_lang, concept=sel_concept, difficulty=sel_diff)

    if search_q.strip():
        ql = search_q.strip().lower()
        topics = [t for t in topics if ql in f"{t['title']} {t['subtitle']} {t['concept']} {t['reference_text']}".lower()]

    if not topics:
        st.info("No topics matched this filter — try clearing the search box or switching Difficulty to 'All'.")
        return

    per_page = 10
    total_pages = max(1, (len(topics) + per_page - 1) // per_page)
    pg_key = "rt_page_num"
    if pg_key not in st.session_state or st.session_state[pg_key] > total_pages:
        st.session_state[pg_key] = 1

    nav1, nav2, nav3 = st.columns([1, 2.2, 1])
    with nav1:
        if st.button("◀ Prev 10", key="rt_prev_p", disabled=(st.session_state[pg_key] <= 1), use_container_width=True):
            st.session_state[pg_key] -= 1
            st.rerun()
    with nav2:
        st.markdown(f"<div style='text-align:center;font-weight:800;color:#1e3a8a;padding-top:6px;'>Showing {len(topics)} topics • Page {st.session_state[pg_key]} of {total_pages}</div>", unsafe_allow_html=True)
    with nav3:
        if st.button("Next 10 ▶", key="rt_next_p", disabled=(st.session_state[pg_key] >= total_pages), use_container_width=True):
            st.session_state[pg_key] += 1
            st.rerun()

    start = (st.session_state[pg_key] - 1) * per_page
    shown = topics[start : start + per_page]
    young = catalog.is_young_learner_class(cls)

    for row_i in range(0, len(shown), 2):
        cols = st.columns(2, gap="medium")
        for col_j in range(2):
            if row_i + col_j >= len(shown):
                continue
            t = shown[row_i + col_j]
            pal = ds.get_concept_card_palette(t["concept"], young=young)
            r_mode = t.get("reading_mode", "passage")
            mode_badges = {
                "word_card": ("Word Card", "▶ Practice Word"),
                "word_pair": ("Word Pair", "▶ Practice Word"),
                "phrase": ("Short Phrase", "▶ Practice Phrase"),
                "sentence": ("1-Line Sentence", "▶ Practice Line"),
            }
            mode_label, btn_label = mode_badges.get(r_mode, ("", "▶ Read Passage"))
            mode_tag_html = f" • {mode_label}" if mode_label else ""
            if r_mode in ("word_card", "word_pair", "phrase", "sentence"):
                preview = _html.escape(t["reference_text"])
                preview_style = "font-size:1.25rem; font-weight:800; color:#1e293b; margin-top:8px; line-height:1.45;"
            else:
                preview = _html.escape(t["reference_text"][:105] + ("..." if len(t["reference_text"]) > 105 else ""))
                preview_style = "font-size:0.82rem; color:#475569; margin-top:4px; line-height:1.45;"
            with cols[col_j]:
                st.markdown(
                    f"""
                    <div style="background:{pal['bg']}; border:1.8px solid {pal['border']}; border-radius:16px; padding:14px 16px; margin-bottom:6px;">
                      <span style="display:inline-block; background:{pal['pill_bg']}; color:{pal['pill_fg']}; padding:2px 10px; border-radius:999px; font-size:0.74rem; font-weight:800;">
                        {t['icon']} #{t['topic_num']} • {_html.escape(t['class_level'])} • {_html.escape(t['difficulty_level'])}{mode_tag_html}
                      </span>
                      <div style="font-weight:800; font-size:1.02rem; color:#0f172a; margin-top:6px;">{_html.escape(t['title'])}</div>
                      <div style="{preview_style}">{preview}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(btn_label, key=f"rt_read_{t['topic_id']}", type="primary", use_container_width=True):
                    _activate_topic_for_reading(t, navigate_to_reader=True)


def render_spelling_practice_page(student: Dict[str, Any]) -> None:
    """Dedicated, clean Spelling Practice Studio tailored to the selected class and language."""
    import akshara_class_content as cc
    import aksharamitra_engine as eng

    cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if cls not in cc.ALL_CLASSES:
        cls = "Class 4"

    top_l, top_r = st.columns([1.2, 3])
    with top_l:
        if st.button("← Class Dashboard", key="sp_back_cd", use_container_width=True):
            st.session_state["active_screen"] = "class_dashboard"
            st.rerun()
    with top_r:
        st.caption(f"Spelling Practice for **{cls}** • Listen to Manideep pronounce the word, then spell it!")

    ds.render_module_hero(
        f"✏️ {cls} Spelling Practice Studio",
        "Listen carefully to each class word, view meaning or syllable clues if needed, and test your spelling.",
        badge_text=f"{cls.upper()} • BILINGUAL SPELLING",
        icon="✏️",
    )

    c1, c2, c3 = st.columns([1.1, 1.9, 1.0])
    with c1:
        cur_lang = st.session_state.get("selected_language", "English")
        sp_lang = st.radio("Spelling Language:", ["English", "Telugu"], index=(1 if cur_lang == "Telugu" else 0), horizontal=True, key="sp_lang_sel")
    words = cc.get_spelling_words_for_class(cls, sp_lang)
    idx_key = f"sp_word_idx_{cls}_{sp_lang}"
    if idx_key not in st.session_state:
        st.session_state[idx_key] = 0
    w_idx = int(st.session_state[idx_key]) % len(words)
    with c2:
        n1, n2, n3 = st.columns([1, 1.4, 1])
        with n1:
            if st.button("◀ Prev Word", key="sp_prev_w", use_container_width=True):
                st.session_state[idx_key] = (w_idx - 1) % len(words)
                st.session_state.pop("sp_last_eval", None)
                st.rerun()
        with n2:
            st.markdown(f"<div style='text-align:center;font-weight:800;color:#1e3a8a;padding-top:6px;'>Word {w_idx + 1} of {len(words)}</div>", unsafe_allow_html=True)
        with n3:
            if st.button("Next Word ▶", key="sp_next_w", use_container_width=True):
                st.session_state[idx_key] = (w_idx + 1) % len(words)
                st.session_state.pop("sp_last_eval", None)
                st.rerun()
    with c3:
        jump_key = f"sp_jump_{cls}_{sp_lang}"
        st.session_state[jump_key] = w_idx
        def _on_sp_jump(_ik: str = idx_key, _jk: str = jump_key) -> None:
            st.session_state[_ik] = int(st.session_state[_jk])
            st.session_state.pop("sp_last_eval", None)
        st.selectbox(
            "Jump to Word:",
            list(range(len(words))),
            format_func=lambda idx: f"Word #{idx + 1}",
            key=jump_key,
            on_change=_on_sp_jump,
        )

    item = words[w_idx]
    target_w = item["word"]
    vb_lang = "te" if sp_lang == "Telugu" else "en"
    vb_js = voice_cfg.get_voicebox_client_js_snippet()

    # Instant-prefetch Voicebox Spelling Player (Manideep)
    sp_html = f"""
    <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:#f0f9ff; border:2px solid #7dd3fc; border-radius:16px; padding:16px 20px; margin:6px 0;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
        <div>
          <div style="font-size:0.84rem; color:#0369a1; font-weight:800;">MEANING CLUE</div>
          <div style="font-size:1.15rem; font-weight:800; color:#0f172a; margin-top:2px;">{_html.escape(item['meaning'])}</div>
        </div>
        <div style="display:flex; gap:8px;">
          <button id="sp_hear_btn" style="background:#1e40af; color:#fff; border:none; border-radius:999px; padding:9px 18px; font-weight:800; cursor:pointer;">🔊 Hear Word (Manideep)</button>
          <button id="sp_slow_btn" style="background:#0d9488; color:#fff; border:none; border-radius:999px; padding:9px 15px; font-weight:800; cursor:pointer;">🐢 Slow</button>
        </div>
      </div>
      <div id="sp_vb_status" style="font-size:0.82rem; color:#0369a1; font-weight:700; margin-top:8px;">⚡ Preparing instant Voicebox word audio...</div>
    </div>
    <script>
      (function() {{
        {vb_js}
        const wordTxt = {json.dumps(target_w, ensure_ascii=False)};
        const lang = {json.dumps(vb_lang)};
        const stEl = document.getElementById("sp_vb_status");
        prefetchVoiceboxSentences("reading_assessment", [wordTxt], lang, "normal").then(() => {{
          if (stEl.innerText.indexOf("Preparing") !== -1) {{
            stEl.innerText = "⚡ Instant word ready — Click Hear Word!";
          }}
        }});
        async function playSp(rateMode) {{
          stopAksharaAudio();
          stEl.style.color = "#0369a1";
          stEl.innerText = "⏳ Manideep speaking word...";
          try {{
            const it = await fetchVoiceboxWavUrl("reading_assessment", wordTxt, lang, rateMode);
            const aud = new Audio(it.url);
            _vbActiveAudio = aud;
            aud.onplay = () => {{ _notifyBus("speech_start"); stEl.style.color = "#047857"; stEl.innerText = "🔊 Listening... type the spelling below!"; }};
            aud.onended = () => {{ _notifyBus("speech_end"); stEl.style.color = "#0369a1"; stEl.innerText = "✅ Tap Hear Word anytime to listen again."; }};
            aud.onerror = () => {{ _notifyBus("speech_end"); stEl.style.color = "#b91c1c"; stEl.innerText = "⚠️ Playback failed."; }};
            await aud.play();
          }} catch (e) {{
            _notifyBus("speech_end");
            stEl.style.color = "#b91c1c";
            stEl.innerText = "⚠️ Voicebox error: " + (e && e.message ? e.message : e);
          }}
        }}
        document.getElementById("sp_hear_btn").addEventListener("click", () => playSp("normal"));
        document.getElementById("sp_slow_btn").addEventListener("click", () => playSp("slow"));
      }})();
    </script>
    """
    components.html(sp_html, height=118)

    h1, h2 = st.columns(2)
    with h1:
        if st.checkbox("💡 Show Syllable / Letter Hint", value=False, key=f"sp_hint_{cls}_{sp_lang}_{w_idx}"):
            st.info(f"**Hint:** `{item['hint']}` • Length: `{len(target_w)}` characters")
    with h2:
        if st.checkbox("👀 Peek Correct Spelling", value=False, key=f"sp_peek_{cls}_{sp_lang}_{w_idx}"):
            st.caption(f"Spelling: **{target_w}**")

    typed = st.text_input("✏️ Type the spelling here:", value="", key=f"sp_in_{cls}_{sp_lang}_{w_idx}")
    if st.button("✅ Check Spelling", key="sp_check_btn", type="primary"):
        if not typed.strip():
            st.warning("Type the spelling first, then click Check Spelling.")
        else:
            ev = eng.evaluate_spelling_and_decoding(target_w, typed.strip(), sp_lang)
            if ev["is_correct"]:
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"],
                    module_name="Phonics",
                    activity_type=f"{cls} Spelling ({sp_lang})",
                    language=sp_lang,
                    difficulty="Adaptive",
                    score_pct=100.0,
                    student_name=student["name"],
                    grade=cls,
                    user_email=student.get("email", ""),
                )
                _celebrate_reward(res, f"Correct Spelling: {target_w}")
            else:
                miss = ", ".join(ev.get("missing_letters") or [])
                extra = ", ".join(ev.get("extra_letters") or [])
                msg = f"Expected **{target_w}**, you typed **{typed.strip()}** (Similarity: {ev['similarity_pct']}%)."
                if miss:
                    msg += f" Missing: `{miss}`."
                if extra:
                    msg += f" Extra: `{extra}`."
                st.warning(msg)
