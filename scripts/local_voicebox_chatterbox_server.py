"""
Local Voicebox Chatterbox HTTP REST Server (Port 17493)
Run with: E:\AI-ML\Downloads\SHR_AI_NEWS\.venv_voicebox\Scripts\python.exe scripts\local_voicebox_chatterbox_server.py

Serves all 5 permanent Voicebox Voice IDs 100% offline using cached checkpoints:
  - Hema Telugu (te / Tenglish): h7112026-b84e-4e89-a29d-hematelugu01 -> shankarpandala/chatterbox-telugu
  - Chirag (en):                 c7112026-b84e-4e89-a29d-chiragvoice01 -> ResembleAI/chatterbox
  - Manideep (en):               m7112026-b84e-4e89-a29d-manideepvoice01 -> ResembleAI/chatterbox
  - Hema (en):                   h7112026-b84e-4e89-a29d-hemavoice01 -> ResembleAI/chatterbox
  - Sushma (en):                 s8dz6e36-b84e-4e89-a29d-sushmavoice01 -> ResembleAI/chatterbox
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("PYTHONWARNINGS", "ignore")

SHR_NEWS_DIR = Path(r"E:\AI-ML\Downloads\SHR_AI_NEWS")
CHATTERBOX_PKG = SHR_NEWS_DIR / "chatterbox_pkg"
if str(SHR_NEWS_DIR) not in sys.path:
    sys.path.insert(0, str(SHR_NEWS_DIR))
if CHATTERBOX_PKG.exists() and str(CHATTERBOX_PKG) not in sys.path:
    sys.path.insert(0, str(CHATTERBOX_PKG))

sys.modules.setdefault("torchvision", None)

import soundfile as sf
import torch
import torchaudio


def _sf_load(fp, *a, **kw):
    data, sr = sf.read(str(fp))
    t = torch.from_numpy(data).float()
    return (t.unsqueeze(0) if t.ndim == 1 else t.transpose(0, 1)), sr


torchaudio.load = _sf_load

PROFILES: Dict[str, Dict[str, str]] = {
    "c7112026-b84e-4e89-a29d-chiragvoice01": {
        "id": "c7112026-b84e-4e89-a29d-chiragvoice01",
        "name": "Chirag",
        "language": "en",
        "wav": r"E:\AI-ML\Downloads\rag-main\voice_data\profiles\c7112026-b84e-4e89-a29d-chiragvoice01\s7112026-c10a-4298-b31c-chiragsample1.wav",
    },
    "m7112026-b84e-4e89-a29d-manideepvoice01": {
        "id": "m7112026-b84e-4e89-a29d-manideepvoice01",
        "name": "Manideep",
        "language": "en",
        "wav": r"E:\AI-ML\Downloads\rag-main\voice_data\profiles\m7112026-b84e-4e89-a29d-manideepvoice01\s7112026-c10a-4298-b31c-manideepsample1.wav",
    },
    "h7112026-b84e-4e89-a29d-hemavoice01": {
        "id": "h7112026-b84e-4e89-a29d-hemavoice01",
        "name": "Hema",
        "language": "en",
        "wav": r"E:\AI-ML\Downloads\rag-main\voice_data\profiles\h7112026-b84e-4e89-a29d-hemavoice01\s7112026-c10a-4298-b31c-hemasample1.wav",
    },
    "s8dz6e36-b84e-4e89-a29d-sushmavoice01": {
        "id": "s8dz6e36-b84e-4e89-a29d-sushmavoice01",
        "name": "Sushma",
        "language": "en",
        "wav": r"E:\AI-ML\Downloads\rag-main\voice_data\profiles\s8dz6e36-b84e-4e89-a29d-sushmavoice01\sample01-c51y-41aq-s831-sushmasample1.wav",
    },
    "h7112026-b84e-4e89-a29d-hematelugu01": {
        "id": "h7112026-b84e-4e89-a29d-hematelugu01",
        "name": "Hema Telugu",
        "language": "te",
        "wav": r"E:\AI-ML\Downloads\SHR_AI_NEWS\voice_profiles\Hema_Telugu\s7112026-c10a-4298-b31c-hematelugus1.wav",
    },
    "m7112026-b84e-4e89-a29d-manideeptelugu01": {
        "id": "m7112026-b84e-4e89-a29d-manideeptelugu01",
        "name": "Manideep Telugu",
        "language": "te",
        "wav": r"E:\AI-ML\Downloads\SHR_AI_NEWS\voice_profiles\Manideep_Telugu\s7112026-c10a-4298-b31c-manideeptelugus1.wav",
    },
}

EN_CKPT = Path(
    r"C:\Users\heman\.cache\huggingface\hub\models--ResembleAI--chatterbox\snapshots\5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"
)

SECTION_MAP: Dict[str, tuple[str, str]] = {
    "stories": ("Hema", "h7112026-b84e-4e89-a29d-hemavoice01"),
    "aksharamala_phonics": ("Sushma", "s8dz6e36-b84e-4e89-a29d-sushmavoice01"),
    "music_rhymes": ("Chirag", "c7112026-b84e-4e89-a29d-chiragvoice01"),
    "reading_assessment": ("Manideep", "m7112026-b84e-4e89-a29d-manideepvoice01"),
}

_MODEL_LOCK = threading.Lock()
_EN_MODEL = None
_TE_ENGINE = None
_AUDIO_STORE: Dict[str, bytes] = {}
_SPEAK_CACHE: Dict[str, bytes] = {}
_DISK_CACHE_DIR = Path(r"E:\AI-ML\AksharaMitra\kb_cache\voicebox_audio_cache\aksharamitra")
_DISK_CACHE_DIR.mkdir(parents=True, exist_ok=True)


def _disk_cache_path(ckey: str) -> Path:
    return _DISK_CACHE_DIR / f"speak_{ckey}.wav"


def _get_cached_wav(ckey: str) -> bytes | None:
    if ckey in _SPEAK_CACHE:
        return _SPEAK_CACHE[ckey]
    fp = _disk_cache_path(ckey)
    if fp.exists() and fp.stat().st_size > 800:
        wav = fp.read_bytes()
        _SPEAK_CACHE[ckey] = wav
        return wav
    return None


def _save_cached_wav(ckey: str, wav: bytes) -> None:
    _SPEAK_CACHE[ckey] = wav
    try:
        _disk_cache_path(ckey).write_bytes(wav)
    except Exception:
        pass


def _get_en_model():
    global _EN_MODEL
    if _EN_MODEL is None:
        from chatterbox.tts import ChatterboxTTS

        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"[VoiceboxLocal] Loading English ChatterboxTTS on {device}...", flush=True)
        _EN_MODEL = ChatterboxTTS.from_local(EN_CKPT, device=device)
        print("[VoiceboxLocal] English ChatterboxTTS loaded.", flush=True)
    return _EN_MODEL


def _get_te_engine():
    global _TE_ENGINE
    if _TE_ENGINE is None:
        from voicebox_telugu_engine import VoiceboxTeluguEngine

        print("[VoiceboxLocal] Loading Telugu VoiceboxTeluguEngine...", flush=True)
        _TE_ENGINE = VoiceboxTeluguEngine()
        print("[VoiceboxLocal] Telugu VoiceboxTeluguEngine loaded.", flush=True)
    return _TE_ENGINE


def _synthesize_wav(profile_id: str, text: str, language: str) -> bytes:
    with _MODEL_LOCK:
        has_telugu = any("\u0c00" <= c <= "\u0c7f" for c in text)
        use_te = (
            profile_id in ("h7112026-b84e-4e89-a29d-hematelugu01", "m7112026-b84e-4e89-a29d-manideeptelugu01")
            or has_telugu
            or str(language).lower().startswith("te")
        )
        if use_te:
            eng = _get_te_engine()
            te_vid = (
                profile_id
                if profile_id in ("h7112026-b84e-4e89-a29d-hematelugu01", "m7112026-b84e-4e89-a29d-manideeptelugu01")
                else "h7112026-b84e-4e89-a29d-hematelugu01"
            )
            return eng.synthesize_bytes(
                text=text,
                voice_id=te_vid,
                language="te",
                n_cfm_timesteps=15,
            )

        prof = PROFILES[profile_id]
        model = _get_en_model()
        model.prepare_conditionals(prof["wav"], exaggeration=0.5)
        wav = model.generate(text=text, audio_prompt_path=None)
        buf = io.BytesIO()
        sf.write(buf, wav.squeeze(0).detach().cpu().numpy(), model.sr, format="WAV", subtype="PCM_16")
        return buf.getvalue()


class VoiceboxHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def _send_cors_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Voicebox-Namespace")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Access-Control-Expose-Headers", "X-Voice-Id, X-Voice-Name, X-Audio-Cached")

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self._send_cors_headers()
        self.end_headers()

    def _send_json(self, code: int, data: Any) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self._send_cors_headers()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]
        if path == "/health":
            self._send_json(200, {"status": "healthy", "profiles": len(PROFILES)})
            return
        if path == "/profiles":
            self._send_json(200, {"profiles": list(PROFILES.values())})
            return
        if path.startswith("/profiles/"):
            pid = path.split("/profiles/", 1)[1].split("/", 1)[0]
            if pid in PROFILES:
                self._send_json(200, PROFILES[pid])
            else:
                self._send_json(404, {"error": f"Profile {pid} not found"})
            return
        if path.startswith("/audio/"):
            gid = path.split("/audio/", 1)[1]
            wav = _AUDIO_STORE.get(gid)
            if wav:
                self.send_response(200)
                self._send_cors_headers()
                self.send_header("Content-Type", "audio/wav")
                self.send_header("Content-Length", str(len(wav)))
                self.end_headers()
                self.wfile.write(wav)
            else:
                self._send_json(404, {"error": "Audio not found"})
            return
        self._send_json(404, {"error": "Not found"})

    def _resolve_speak_voice(self, section: str, text: str, language: str) -> tuple[str, str]:
        has_te = any("\u0c00" <= c <= "\u0c7f" for c in text)
        if has_te or str(language).lower().startswith("te"):
            if section == "reading_assessment":
                return ("Manideep Telugu", "m7112026-b84e-4e89-a29d-manideeptelugu01")
            return ("Hema Telugu", "h7112026-b84e-4e89-a29d-hematelugu01")
        return SECTION_MAP.get(section, ("Manideep", "m7112026-b84e-4e89-a29d-manideepvoice01"))

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        try:
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length) if length > 0 else b"{}"
            payload = json.loads(raw.decode("utf-8"))

            if path == "/akshara/speak":
                section = str(payload.get("section") or "reading_assessment").strip()
                text = str(payload.get("text") or "").strip()
                lang = str(payload.get("language") or "auto").strip()
                if not text:
                    self._send_json(400, {"detail": "Empty text"})
                    return
                v_name, v_id = self._resolve_speak_voice(section, text, lang)
                ckey = hashlib.sha256(f"{v_id}:{lang}:{text}".encode("utf-8")).hexdigest()[:20]
                cached_wav = _get_cached_wav(ckey)
                cached = cached_wav is not None
                if cached_wav is not None:
                    wav = cached_wav
                else:
                    wav = _synthesize_wav(v_id, text, lang)
                    _save_cached_wav(ckey, wav)
                self.send_response(200)
                self._send_cors_headers()
                self.send_header("Content-Type", "audio/wav")
                self.send_header("Content-Length", str(len(wav)))
                self.send_header("X-Voice-Id", v_id)
                self.send_header("X-Voice-Name", v_name)
                self.send_header("X-Audio-Cached", "true" if cached else "false")
                self.end_headers()
                self.wfile.write(wav)
                return

            if path == "/akshara/prefetch":
                if not torch.cuda.is_available():
                    self._send_json(200, {"status": "skipped_cpu"})
                    return
                section = str(payload.get("section") or "reading_assessment").strip()
                texts = payload.get("texts") or []
                lang = str(payload.get("language") or "auto").strip()
                def _bg() -> None:
                    for t in texts[:6]:
                        stxt = str(t or "").strip()
                        if not stxt:
                            continue
                        _, v_id = self._resolve_speak_voice(section, stxt, lang)
                        ckey = hashlib.sha256(f"{v_id}:{lang}:{stxt}".encode("utf-8")).hexdigest()[:20]
                        if _get_cached_wav(ckey) is None:
                            try:
                                _save_cached_wav(ckey, _synthesize_wav(v_id, stxt, lang))
                            except Exception:
                                pass
                threading.Thread(target=_bg, daemon=True).start()
                self._send_json(200, {"status": "queued", "count": len(texts[:6])})
                return

            if path != "/generate":
                self._send_json(404, {"error": "Not found"})
                return
            pid = payload.get("profile_id", "")
            text = (payload.get("text") or "").strip()
            lang = payload.get("language", "en")
            ns = payload.get("app_namespace") or self.headers.get("X-Voicebox-Namespace") or "aksharamitra"
            if pid not in PROFILES or not text:
                self._send_json(400, {"error": "Invalid profile_id or empty text"})
                return
            ckey = hashlib.sha256(f"{pid}:{lang}:{text}".encode("utf-8")).hexdigest()[:20]
            wav = _get_cached_wav(ckey)
            if wav is None:
                wav = _synthesize_wav(pid, text, lang)
                _save_cached_wav(ckey, wav)
            gid = hashlib.sha256(f"{pid}:{lang}:{text}".encode("utf-8")).hexdigest()[:16]
            _AUDIO_STORE[gid] = wav
            self._send_json(200, {"id": gid, "profile_id": pid, "app_namespace": ns, "status": "completed"})
        except (ConnectionAbortedError, BrokenPipeError):
            return
        except Exception as exc:
            import traceback
            traceback.print_exc()
            self._send_json(500, {"error": str(exc), "detail": str(exc)})


if __name__ == "__main__":
    # Preload models at startup so first user click has zero cold-start delay
    try:
        _get_en_model()
        _get_te_engine()
    except Exception as exc:
        print(f"[VoiceboxLocal] Preload warning: {exc}", flush=True)
    srv = ThreadingHTTPServer(("127.0.0.1", 17493), VoiceboxHandler)
    print("[VoiceboxLocal] Listening on http://127.0.0.1:17493 (5 permanent profiles ready, disk cache active)", flush=True)
    srv.serve_forever()
