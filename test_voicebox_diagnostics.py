"""
AksharaMitra — Dedicated Voicebox Cloned-Voice Diagnostic & Latency Verification Suite
Independently tests:
1. All 5 permanent Voicebox IDs (Manideep, Hema, Sushma, Chirag, Hema Telugu)
2. Both English & Telugu synthesis (letters, words, multi-sentence passages, stories, rhymes)
3. Real RIFF/WAVE header validation & audio duration calculation
4. Generation latency vs persistent disk-cache playback latency
5. Error handling & offline/timeout resilience (no silent generic fallback)
"""
from __future__ import annotations

import io
import json
import time
import urllib.request
import wave

import akshara_voice_config as vcfg
import voicebox_client as vc

BASE = "http://127.0.0.1:17493"


def _wav_info(wav_bytes: bytes) -> tuple[int, int, float]:
    assert wav_bytes[:4] == b"RIFF" and wav_bytes[8:12] == b"WAVE", "Invalid RIFF/WAVE header"
    with wave.open(io.BytesIO(wav_bytes), "rb") as wf:
        sr = wf.getframerate()
        frames = wf.getnframes()
        dur = frames / float(sr or 1)
        return sr, frames, dur


def _call_speak(section: str, text: str, lang: str) -> tuple[int, str, str, str, bytes, float]:
    t0 = time.perf_counter()
    req = urllib.request.Request(
        f"{BASE}/akshara/speak",
        data=json.dumps({"section": section, "text": text, "language": lang, "rate": "normal"}).encode("utf-8"),
        headers={"Content-Type": "application/json", "Origin": "http://localhost:8501"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        wav = resp.read()
        ms = (time.perf_counter() - t0) * 1000.0
        return (
            resp.status,
            resp.headers.get("X-Voice-Name", ""),
            resp.headers.get("X-Voice-Id", ""),
            resp.headers.get("X-Audio-Cached", "false"),
            wav,
            ms,
        )


def main() -> None:
    # 1. Health & profile listing
    with urllib.request.urlopen(f"{BASE}/health", timeout=5) as r:
        assert r.status == 200
        h = json.loads(r.read().decode("utf-8"))
        assert h.get("status") == "healthy" and h.get("profiles") == 5
    print("[PASS] 1. Voicebox HTTP service healthy (5 permanent profiles loaded)")

    # 2. Test all 5 Voicebox IDs & modules (English + Telugu)
    cases = [
        ("EN Letter/Phonics", "aksharamala_phonics", "A, Apple", "English", "s8dz6e36-b84e-4e89-a29d-sushmavoice01"),
        ("EN Story", "stories", "The kind rabbit shared a carrot.", "English", "h7112026-b84e-4e89-a29d-hemavoice01"),
        ("EN Rhyme", "music_rhymes", "Twinkle twinkle little star.", "English", "c7112026-b84e-4e89-a29d-chiragvoice01"),
        ("EN Reading/Word", "reading_assessment", "The sun is bright today.", "English", "m7112026-b84e-4e89-a29d-manideepvoice01"),
        ("TE Letter/Akshara", "aksharamala_phonics", "అ, అమ్మ", "Telugu", "h7112026-b84e-4e89-a29d-hematelugu01"),
        ("TE Reading Passage", "reading_assessment", "అమ్మ పాఠశాలకు వెళ్ళింది.", "Telugu", "h7112026-b84e-4e89-a29d-hematelugu01"),
    ]
    print("\n| Test | Voice | Language | Result | Gen/Cache Time | Audio Dur |")
    print("|---|---|---|---|---:|---:|")
    for label, sec, txt, lang, expected_id in cases:
        status, vn, vid, cached, wav, ms = _call_speak(sec, txt, lang)
        assert status == 200 and vid == expected_id, f"{label}: got {vid} != {expected_id}"
        sr, _, dur = _wav_info(wav)
        # Repeat call to verify disk cache speed
        _, _, _, cached2, wav2, ms2 = _call_speak(sec, txt, lang)
        assert cached2 == "true" and len(wav2) == len(wav)
        print(f"| {label} | {vn} | {lang} | PASS (`{vid}`) | {ms:.0f}ms / cache {ms2:.0f}ms | {dur:.2f}s @ {sr}Hz |")

    # 3. Verify Python VoiceboxClient error handling (no silent fallback)
    bad_client = vc.VoiceboxClient(base_url="http://127.0.0.1:19999", timeout=2)
    assert bad_client.is_running() is False
    try:
        bad_client.resolve_profile_id("unknown_voice")
        raise AssertionError("Unknown voice must raise VoiceboxUnavailableError")
    except vc.VoiceboxUnavailableError:
        pass
    print("\n[PASS] 3. Error handling & offline detection verified (zero silent fallback)")
    print("\nALL VOICEBOX DIAGNOSTIC CHECKS PASSED!")


if __name__ == "__main__":
    main()
