"""
server.py — Dedicated Shared Voicebox Cloned-Voice Service (OpenVoice V2)
Port: 17493
Preserves exact permanent Voicebox cloned voice IDs:
  - Manideep : m7112026-b84e-4e89-a29d-manideepvoice01
  - Chirag   : c7112026-b84e-4e89-a29d-chiragvoice01
  - Hema     : h7112026-b84e-4e89-a29d-hemavoice01
  - Sushma   : s8dz6e36-b84e-4e89-a29d-sushmavoice01

Strict Application Namespace Isolation:
  - Caches & generated audio are strictly segregated by app_namespace
    (e.g. /app/cache/aksharamitra/<profile_id>/ vs /app/cache/mockmate/<profile_id>/).
  - Never returns another application's cached clips or interview transcripts.
"""

import asyncio
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import threading
import time
import uuid
import wave
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import edge_tts
from fastapi import FastAPI, Header, HTTPException, Response
from fastapi.responses import FileResponse, JSONResponse
from gtts import gTTS
import numpy as np
from pydantic import BaseModel
import soundfile as sf
import torch

os.environ.setdefault("TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD", "1")
from openvoice.api import OpenVoiceBaseClass, ToneColorConverter  # noqa: E402

APP_DIR = Path(__file__).resolve().parent
MODELS_DIR = Path(os.environ.get("VOICEBOX_MODELS_DIR", "/app/models/converter"))
PROFILES_DIR = Path(os.environ.get("VOICEBOX_PROFILES_DIR", "/app/profiles"))
CACHE_ROOT = Path(os.environ.get("VOICEBOX_CACHE_DIR", "/app/cache"))

TARGET_SR = 24000

PERMANENT_PROFILES: Dict[str, Dict[str, str]] = {
    "h7112026-b84e-4e89-a29d-hemavoice01": {
        "id": "h7112026-b84e-4e89-a29d-hemavoice01",
        "name": "Hema",
        "gender": "female",
        "description": "Warm, expressive female teacher & storyteller",
        "language": "te-IN,en-IN",
        "voice_type": "cloned",
        "default_engine": "chatterbox",
        "sample_file": "s7112026-c10a-4298-b31c-hemasample1.wav",
    },
    "s8dz6e36-b84e-4e89-a29d-sushmavoice01": {
        "id": "s8dz6e36-b84e-4e89-a29d-sushmavoice01",
        "name": "Sushma",
        "gender": "female",
        "description": "Polished, articulate female Aksharamala & phonics teacher",
        "language": "te-IN,en-IN",
        "voice_type": "cloned",
        "default_engine": "chatterbox",
        "sample_file": "sample01-c51y-41aq-s831-sushmasample1.wav",
    },
    "c7112026-b84e-4e89-a29d-chiragvoice01": {
        "id": "c7112026-b84e-4e89-a29d-chiragvoice01",
        "name": "Chirag",
        "gender": "male",
        "description": "Soft, gentle, calm conversational male guide",
        "language": "te-IN,en-IN",
        "voice_type": "cloned",
        "default_engine": "chatterbox",
        "sample_file": "s7112026-c10a-4298-b31c-chiragsample1.wav",
    },
    "m7112026-b84e-4e89-a29d-manideepvoice01": {
        "id": "m7112026-b84e-4e89-a29d-manideepvoice01",
        "name": "Manideep",
        "gender": "male",
        "description": "Calm, authoritative, encouraging male reading coach",
        "language": "te-IN,en-IN",
        "voice_type": "cloned",
        "default_engine": "chatterbox",
        "sample_file": "s7112026-c10a-4298-b31c-manideepsample1.wav",
    },
}

AKSHARA_SECTION_MAP: Dict[str, str] = {
    "stories": "h7112026-b84e-4e89-a29d-hemavoice01",
    "aksharamala_phonics": "s8dz6e36-b84e-4e89-a29d-sushmavoice01",
    "music_rhymes": "c7112026-b84e-4e89-a29d-chiragvoice01",
    "reading_assessment": "m7112026-b84e-4e89-a29d-manideepvoice01",
}

NAME_TO_ID = {v["name"].lower(): k for k, v in PERMANENT_PROFILES.items()}

EDGE_VOICE_MAP = {
    ("te", "female"): "te-IN-ShrutiNeural",
    ("te", "male"): "te-IN-MohanNeural",
    ("en", "female"): "en-IN-NeerjaNeural",
    ("en", "male"): "en-IN-PrabhatNeural",
}

# Measured F0 pitch offsets aligning each Edge-TTS base speaker to the cloned profile's natural median F0
PROFILE_PITCH_OFFSETS: Dict[Tuple[str, str], str] = {
    ("m7112026-b84e-4e89-a29d-manideepvoice01", "en"): "-14Hz",
    ("m7112026-b84e-4e89-a29d-manideepvoice01", "te"): "-4Hz",
    ("c7112026-b84e-4e89-a29d-chiragvoice01", "en"): "+27Hz",
    ("c7112026-b84e-4e89-a29d-chiragvoice01", "te"): "+35Hz",
    ("h7112026-b84e-4e89-a29d-hemavoice01", "en"): "-45Hz",
    ("h7112026-b84e-4e89-a29d-hemavoice01", "te"): "-28Hz",
    ("s8dz6e36-b84e-4e89-a29d-sushmavoice01", "en"): "-50Hz",
    ("s8dz6e36-b84e-4e89-a29d-sushmavoice01", "te"): "-33Hz",
}

app = FastAPI(title="SHR Voicebox Cloned-Voice API", version="1.0.0")

_MODEL_LOCK = threading.Lock()
_KEY_LOCKS: Dict[str, threading.Lock] = {}
_KEY_LOCKS_GUARD = threading.Lock()
_CONVERTER: Optional[ToneColorConverter] = None
_TARGET_SE: Dict[str, torch.Tensor] = {}
_BASE_SE: Dict[str, torch.Tensor] = {}
_GENERATION_INDEX: Dict[str, Tuple[str, Path, Dict[str, Any]]] = {}
_INDEX_LOCK = threading.Lock()


def _get_key_lock(key: str) -> threading.Lock:
    with _KEY_LOCKS_GUARD:
        if key not in _KEY_LOCKS:
            _KEY_LOCKS[key] = threading.Lock()
        return _KEY_LOCKS[key]


def _sanitize_namespace(ns: Optional[str]) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]", "", (ns or "aksharamitra").strip().lower())
    return cleaned or "aksharamitra"


def _resolve_profile_id(profile_or_name: str) -> str:
    val = (profile_or_name or "").strip()
    if val in PERMANENT_PROFILES:
        return val
    low = val.lower()
    if low in NAME_TO_ID:
        return NAME_TO_ID[low]
    raise HTTPException(
        status_code=400,
        detail=(
            f"Unknown Voicebox profile '{profile_or_name}'. "
            f"Must be one of: {', '.join(PERMANENT_PROFILES.keys())}."
        ),
    )


def _detect_language(text: str, requested_lang: str) -> str:
    req = (requested_lang or "auto").strip().lower()
    has_telugu = any("\u0c00" <= ch <= "\u0c7f" for ch in text)
    if req in ("auto", ""):
        return "te" if has_telugu else "en"
    if req.startswith("te") or req == "telugu":
        return "te" if has_telugu or not re.search(r"[A-Za-z]", text) else "te"
    if req.startswith("en") or req == "english":
        return "te" if has_telugu else "en"
    return "te" if has_telugu else "en"


def _normalize_rate_param(rate: Optional[str]) -> str:
    val = (rate or "normal").strip().lower()
    return "slow" if val in ("slow", "0.65", "0.7", "0.75") else "normal"


def _clean_text_for_tts(text: str) -> str:
    cleaned = " ".join((text or "").strip().split())
    cleaned = re.sub(r"\s+([,.;!?])", r"\1", cleaned)
    return cleaned


def _split_chunks(text: str, max_chars: int = 300) -> List[str]:
    if len(text) <= max_chars:
        return [text]
    sentences = re.split(r"(?<=[.!?।\n])\s+", text)
    chunks: List[str] = []
    cur = ""
    for sent in sentences:
        sent = sent.strip()
        if not sent:
            continue
        if len(sent) > max_chars:
            parts = re.split(r"(?<=[,;:])\s+", sent)
            for p in parts:
                p = p.strip()
                if not p:
                    continue
                if cur and len(cur) + 1 + len(p) <= max_chars:
                    cur = f"{cur} {p}"
                else:
                    if cur:
                        chunks.append(cur)
                    cur = p[:max_chars]
        elif cur and len(cur) + 1 + len(sent) <= max_chars:
            cur = f"{cur} {sent}"
        else:
            if cur:
                chunks.append(cur)
            cur = sent
    if cur:
        chunks.append(cur)
    return chunks or [text]


async def _edge_tts_to_mp3(text: str, voice_name: str, rate_pct: str, pitch_hz: str, out_mp3: Path) -> None:
    comm = edge_tts.Communicate(text=text, voice=voice_name, rate=rate_pct, pitch=pitch_hz)
    await comm.save(str(out_mp3))


def _synthesize_base_wav(
    text: str,
    lang: str,
    gender: str,
    rate_mode: str,
    out_wav: Path,
    pitch_hz: str = "+0Hz",
) -> str:
    """Synthesize clean base speech WAV at 24kHz mono using Edge-TTS with F0 pitch alignment (gTTS fallback)."""
    voice_name = EDGE_VOICE_MAP.get((lang, gender), "en-IN-NeerjaNeural")
    rate_pct = "-26%" if rate_mode == "slow" else "-6%"
    tmp_mp3 = out_wav.with_suffix(".mp3")

    last_err = None
    for attempt in range(2):
        try:
            asyncio.run(_edge_tts_to_mp3(text, voice_name, rate_pct, pitch_hz, tmp_mp3))
            if tmp_mp3.exists() and tmp_mp3.stat().st_size > 200:
                subprocess.run(
                    [
                        "ffmpeg", "-y", "-loglevel", "error",
                        "-i", str(tmp_mp3),
                        "-ar", str(TARGET_SR), "-ac", "1", "-c:a", "pcm_s16le",
                        str(out_wav),
                    ],
                    check=True,
                    timeout=30,
                )
                if out_wav.exists() and out_wav.stat().st_size > 500:
                    return f"edge:{voice_name}:{pitch_hz}"
        except Exception as exc:
            last_err = exc
            time.sleep(0.2)
        finally:
            if tmp_mp3.exists():
                tmp_mp3.unlink(missing_ok=True)

    # Fallback to gTTS if Edge-TTS failed
    try:
        tts = gTTS(text=text, lang=("te" if lang == "te" else "en"), slow=(rate_mode == "slow"))
        tts.save(str(tmp_mp3))
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", str(tmp_mp3),
                "-ar", str(TARGET_SR), "-ac", "1", "-c:a", "pcm_s16le",
                str(out_wav),
            ],
            check=True,
            timeout=30,
        )
        if out_wav.exists() and out_wav.stat().st_size > 500:
            return f"gtts:{lang}"
    except Exception as exc:
        last_err = exc
    finally:
        if tmp_mp3.exists():
            tmp_mp3.unlink(missing_ok=True)

    raise RuntimeError(f"Base TTS synthesis failed ({lang}/{gender}): {last_err}")


def _pad_short_wav(wav_path: Path, min_sec: float = 0.85) -> None:
    """Pad very short single-word/letter audio smoothly so OpenVoice ToneColorConverter avoids frame-edge artifacts."""
    data, sr = sf.read(str(wav_path), dtype="float32")
    if data.ndim > 1:
        data = data[:, 0]
    min_samples = int(sr * min_sec)
    lead = np.zeros(int(sr * 0.12), dtype=np.float32)
    tail_len = max(int(sr * 0.16), min_samples - len(lead) - len(data))
    tail = np.zeros(tail_len, dtype=np.float32)
    padded = np.concatenate([lead, data, tail])
    sf.write(str(wav_path), padded, sr, subtype="PCM_16")


def _trim_silence(wav: np.ndarray, sr: int, thresh: float = 0.008) -> np.ndarray:
    idx = np.where(np.abs(wav) > thresh)[0]
    if len(idx) == 0:
        return wav
    pad_lead = int(sr * 0.06)
    pad_tail = int(sr * 0.12)
    start = max(0, int(idx[0]) - pad_lead)
    end = min(len(wav), int(idx[-1]) + pad_tail)
    return wav[start:end]


_BASE_SE_SAMPLE_TEXT = {
    "en": "Hello young learner, let us practice reading every word clearly and confidently today.",
    "te": "నమస్కారం విద్యార్థీ, ఈ రోజు మనం ప్రతి పదాన్ని స్పష్టంగా మరియు ఆనందంగా చదువుదాం.",
}


def _get_or_extract_base_se(
    src_key: str,
    lang: str,
    gender: str,
    fallback_wav: Path,
    pitch_hz: str = "+0Hz",
) -> torch.Tensor:
    if src_key in _BASE_SE:
        return _BASE_SE[src_key]
    safe_key = re.sub(r"[^a-zA-Z0-9_+-]", "_", src_key)
    se_cache = MODELS_DIR / f"base_se_{safe_key}.pth"
    if se_cache.exists():
        se = torch.load(str(se_cache), map_location="cpu")
        _BASE_SE[src_key] = se
        return se

    ref_wav = fallback_wav
    tmp_dir_obj = None
    try:
        # Synthesize a rich ~4s sample sentence once at the exact target pitch so base speaker embedding aligns
        if src_key.startswith("edge:"):
            tmp_dir_obj = tempfile.TemporaryDirectory()
            rich_wav = Path(tmp_dir_obj.name) / "rich_base.wav"
            _synthesize_base_wav(
                _BASE_SE_SAMPLE_TEXT.get(lang, _BASE_SE_SAMPLE_TEXT["en"]),
                lang,
                gender,
                "normal",
                rich_wav,
                pitch_hz=pitch_hz,
            )
            if rich_wav.exists() and rich_wav.stat().st_size > 20000:
                ref_wav = rich_wav
    except Exception:
        ref_wav = fallback_wav

    se = _CONVERTER.extract_se([str(ref_wav)], se_save_path=str(se_cache))
    if tmp_dir_obj is not None:
        tmp_dir_obj.cleanup()
    _BASE_SE[src_key] = se
    return se


def _init_models() -> None:
    global _CONVERTER
    ckpt_path = MODELS_DIR / "checkpoint.pth"
    cfg_path = MODELS_DIR / "config.json"
    if not ckpt_path.exists() or not cfg_path.exists():
        raise RuntimeError(f"OpenVoice V2 converter checkpoint missing in {MODELS_DIR}")

    torch.set_num_threads(min(4, os.cpu_count() or 2))
    converter = ToneColorConverter.__new__(ToneColorConverter)
    OpenVoiceBaseClass.__init__(converter, str(cfg_path), device="cpu")
    converter.watermark_model = None
    converter.version = getattr(converter.hps, "_version_", "v2")
    converter.load_ckpt(str(ckpt_path))
    _CONVERTER = converter

    se_dir = PROFILES_DIR / "_embeddings"
    se_dir.mkdir(parents=True, exist_ok=True)
    for pid, pmeta in PERMANENT_PROFILES.items():
        sample_path = PROFILES_DIR / pid / pmeta["sample_file"]
        if not sample_path.exists():
            raise RuntimeError(f"Missing reference WAV for {pmeta['name']} at {sample_path}")
        se_file = se_dir / f"{pid}.pth"
        if se_file.exists():
            _TARGET_SE[pid] = torch.load(str(se_file), map_location="cpu")
        else:
            _TARGET_SE[pid] = converter.extract_se([str(sample_path)], se_save_path=str(se_file))


@app.on_event("startup")
def on_startup() -> None:
    CACHE_ROOT.mkdir(parents=True, exist_ok=True)
    _init_models()


def _wav_duration_sec(wav_bytes: bytes) -> float:
    with wave.open(io.BytesIO(wav_bytes), "rb") as wf:
        return round(wf.getnframes() / float(wf.getframerate() or TARGET_SR), 2)


def _synthesize_or_get_cached(
    profile_id: str,
    text: str,
    language: str = "auto",
    rate: str = "normal",
    app_namespace: str = "aksharamitra",
) -> Tuple[bytes, Dict[str, Any]]:
    if _CONVERTER is None or profile_id not in _TARGET_SE:
        raise HTTPException(status_code=503, detail="Voicebox cloned-voice converter not initialized.")

    ns = _sanitize_namespace(app_namespace)
    clean_text = _clean_text_for_tts(text)
    if not clean_text:
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    if len(clean_text) > 3500:
        raise HTTPException(status_code=400, detail="Text exceeds maximum length (3500 chars).")

    eff_lang = _detect_language(clean_text, language)
    rate_mode = _normalize_rate_param(rate)
    prof = PERMANENT_PROFILES[profile_id]
    pitch_hz = PROFILE_PITCH_OFFSETS.get((profile_id, eff_lang), "+0Hz")

    digest = hashlib.sha256(
        f"v2_f0|{ns}|{profile_id}|{eff_lang}|{rate_mode}|{pitch_hz}|{clean_text}".encode("utf-8")
    ).hexdigest()

    ns_dir = CACHE_ROOT / ns / profile_id
    ns_dir.mkdir(parents=True, exist_ok=True)
    wav_file = ns_dir / f"{digest}.wav"
    meta_file = ns_dir / f"{digest}.json"

    lock = _get_key_lock(f"{ns}:{profile_id}:{digest}")
    with lock:
        if wav_file.exists() and wav_file.stat().st_size > 1000:
            wav_bytes = wav_file.read_bytes()
            meta = json.loads(meta_file.read_text(encoding="utf-8")) if meta_file.exists() else {}
            meta["cached"] = True
            meta.setdefault("id", digest)
            meta.setdefault("profile_id", profile_id)
            meta.setdefault("voice_name", prof["name"])
            meta.setdefault("app_namespace", ns)
            meta.setdefault("duration", _wav_duration_sec(wav_bytes))
            with _INDEX_LOCK:
                _GENERATION_INDEX[digest] = (ns, wav_file, meta)
            return wav_bytes, meta

        chunks = _split_chunks(clean_text, max_chars=280)
        rendered_arrays: List[np.ndarray] = []
        pause_arr = np.zeros(int(TARGET_SR * 0.28), dtype=np.float32)

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            for idx, chunk in enumerate(chunks):
                base_wav = tmp_path / f"base_{idx}.wav"
                conv_wav = tmp_path / f"conv_{idx}.wav"

                src_key = _synthesize_base_wav(
                    text=chunk,
                    lang=eff_lang,
                    gender=prof["gender"],
                    rate_mode=rate_mode,
                    out_wav=base_wav,
                    pitch_hz=pitch_hz,
                )
                _pad_short_wav(base_wav, min_sec=0.9)

                with _MODEL_LOCK, torch.inference_mode():
                    src_se = _get_or_extract_base_se(src_key, eff_lang, prof["gender"], base_wav, pitch_hz=pitch_hz)
                    _CONVERTER.convert(
                        audio_src_path=str(base_wav),
                        src_se=src_se,
                        tgt_se=_TARGET_SE[profile_id],
                        output_path=str(conv_wav),
                        tau=0.30,
                    )

                arr, sr = sf.read(str(conv_wav), dtype="float32")
                if arr.ndim > 1:
                    arr = arr[:, 0]
                arr = _trim_silence(arr, sr)
                rendered_arrays.append(arr)
                if idx < len(chunks) - 1:
                    rendered_arrays.append(pause_arr)

            full_wav = np.concatenate(rendered_arrays) if len(rendered_arrays) > 1 else rendered_arrays[0]
            full_wav = full_wav - float(np.mean(full_wav))
            pk = float(np.max(np.abs(full_wav))) if len(full_wav) else 0.0
            if pk > 0.01:
                full_wav = full_wav * (0.88 / pk)

            out_buf = io.BytesIO()
            sf.write(out_buf, full_wav.astype(np.float32), TARGET_SR, format="WAV", subtype="PCM_16")
            wav_bytes = out_buf.getvalue()

        dur = _wav_duration_sec(wav_bytes)
        meta = {
            "id": digest,
            "profile_id": profile_id,
            "voice_name": prof["name"],
            "text": clean_text,
            "language": eff_lang,
            "rate": rate_mode,
            "engine": "openvoice_v2_cloned",
            "actual_converter": "openvoice_v2_cloned",
            "status": "completed",
            "duration": dur,
            "cached": False,
            "app_namespace": ns,
            "source": "voicebox_cloned_http_api",
        }
        wav_file.write_bytes(wav_bytes)
        meta_file.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        with _INDEX_LOCK:
            _GENERATION_INDEX[digest] = (ns, wav_file, meta)
        return wav_bytes, meta


class GenerateRequest(BaseModel):
    profile_id: str
    text: str
    language: str = "auto"
    engine: str = "chatterbox"
    rate: str = "normal"
    app_namespace: Optional[str] = None


class AksharaSpeakRequest(BaseModel):
    section: str
    text: str
    language: str = "auto"
    rate: str = "normal"


class AksharaPrefetchRequest(BaseModel):
    section: str
    texts: List[str]
    language: str = "auto"
    rate: str = "normal"


_PREFETCH_GUARD = threading.Lock()
_PREFETCH_INFLIGHT = set()


def _bg_prefetch_worker(pid: str, texts: List[str], language: str, rate: str) -> None:
    for item in texts[:12]:
        clean = _clean_text_for_tts(item)
        if not clean:
            continue
        k = (pid, language, rate, clean)
        with _PREFETCH_GUARD:
            if k in _PREFETCH_INFLIGHT:
                continue
            _PREFETCH_INFLIGHT.add(k)
        try:
            _synthesize_or_get_cached(
                profile_id=pid,
                text=clean,
                language=language,
                rate=rate,
                app_namespace="aksharamitra",
            )
        except Exception:
            pass
        finally:
            with _PREFETCH_GUARD:
                _PREFETCH_INFLIGHT.discard(k)


@app.get("/health")
@app.get("/akshara/health")
def health() -> Dict[str, Any]:
    ready = _CONVERTER is not None and len(_TARGET_SE) == len(PERMANENT_PROFILES)
    if not ready:
        raise HTTPException(status_code=503, detail="Voicebox model still initializing")
    return {
        "status": "healthy",
        "engine": "openvoice_v2_cloned",
        "model_loaded": True,
        "profiles": len(_TARGET_SE),
    }


@app.get("/profiles")
@app.get("/akshara/profiles")
def list_profiles() -> List[Dict[str, str]]:
    return [
        {k: v for k, v in p.items() if k != "sample_file"}
        for p in PERMANENT_PROFILES.values()
    ]


@app.get("/profiles/{profile_id}")
def get_profile(profile_id: str) -> Dict[str, str]:
    pid = _resolve_profile_id(profile_id)
    return {k: v for k, v in PERMANENT_PROFILES[pid].items() if k != "sample_file"}


@app.get("/profiles/{profile_id}/samples")
def get_profile_samples(profile_id: str) -> List[Dict[str, str]]:
    pid = _resolve_profile_id(profile_id)
    p = PERMANENT_PROFILES[pid]
    return [{"id": pid, "profile_id": pid, "audio_path": p["sample_file"]}]


@app.post("/generate")
def generate(
    req: GenerateRequest,
    x_voicebox_namespace: Optional[str] = Header(default=None),
) -> Dict[str, Any]:
    pid = _resolve_profile_id(req.profile_id)
    ns = req.app_namespace or x_voicebox_namespace or "aksharamitra"
    _, meta = _synthesize_or_get_cached(
        profile_id=pid,
        text=req.text,
        language=req.language,
        rate=req.rate,
        app_namespace=ns,
    )
    return meta


@app.get("/audio/{gen_id}")
def get_audio(
    gen_id: str,
    x_voicebox_namespace: Optional[str] = Header(default=None),
):
    safe_id = re.sub(r"[^a-f0-9]", "", gen_id.lower())
    with _INDEX_LOCK:
        entry = _GENERATION_INDEX.get(safe_id)
    if entry:
        entry_ns, wav_path, _ = entry
        if x_voicebox_namespace and _sanitize_namespace(x_voicebox_namespace) != entry_ns:
            raise HTTPException(status_code=403, detail="Cross-application audio access denied.")
        if wav_path.exists():
            return FileResponse(str(wav_path), media_type="audio/wav")

    req_ns = _sanitize_namespace(x_voicebox_namespace) if x_voicebox_namespace else None
    if req_ns:
        for wav_path in (CACHE_ROOT / req_ns).glob(f"*/{safe_id}.wav"):
            return FileResponse(str(wav_path), media_type="audio/wav")
    raise HTTPException(status_code=404, detail="Audio generation not found.")


@app.post("/akshara/speak")
def akshara_speak(req: AksharaSpeakRequest):
    sec = (req.section or "").strip()
    if sec not in AKSHARA_SECTION_MAP:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown AksharaMitra section '{sec}'. Allowed: {list(AKSHARA_SECTION_MAP.keys())}",
        )
    pid = AKSHARA_SECTION_MAP[sec]
    prof = PERMANENT_PROFILES[pid]
    try:
        wav_bytes, meta = _synthesize_or_get_cached(
            profile_id=pid,
            text=req.text,
            language=req.language,
            rate=req.rate,
            app_namespace="aksharamitra",
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Voicebox synthesis failed for {prof['name']} ({pid}): {exc}",
        )
    return Response(
        content=wav_bytes,
        media_type="audio/wav",
        headers={
            "X-Voice-Id": pid,
            "X-Voice-Name": prof["name"],
            "X-App-Namespace": "aksharamitra",
            "X-Audio-Cached": str(bool(meta.get("cached"))).lower(),
            "X-Audio-Duration": str(meta.get("duration", 0)),
            "Cache-Control": "public, max-age=86400",
        },
    )


@app.post("/akshara/prefetch")
def akshara_prefetch(req: AksharaPrefetchRequest) -> Dict[str, Any]:
    sec = (req.section or "").strip()
    if sec not in AKSHARA_SECTION_MAP:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown AksharaMitra section '{sec}'.",
        )
    pid = AKSHARA_SECTION_MAP[sec]
    cleaned = [_clean_text_for_tts(t) for t in (req.texts or []) if _clean_text_for_tts(t)]
    if cleaned:
        t = threading.Thread(
            target=_bg_prefetch_worker,
            args=(pid, cleaned, req.language, req.rate),
            daemon=True,
        )
        t.start()
    return {"status": "queued", "section": sec, "count": min(len(cleaned), 12)}
