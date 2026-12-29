"""
voicebox_client.py
Client library for the shared Voicebox cloned-voice HTTP REST API
(default http://127.0.0.1:17493 or VOICEBOX_API_URL env var).

Permanent Reusable Cloned Voice Profiles (STRICTLY PRESERVED):
  - Manideep : m7112026-b84e-4e89-a29d-manideepvoice01
  - Chirag   : c7112026-b84e-4e89-a29d-chiragvoice01
  - Hema     : h7112026-b84e-4e89-a29d-hemavoice01
  - Sushma   : s8dz6e36-b84e-4e89-a29d-sushmavoice01

Strict Application Isolation:
  - Scoped by VOICEBOX_APP_NAMESPACE (default 'aksharamitra').
  - Cache files live under kb_cache/voicebox_audio_cache/<APP_NAMESPACE>/.
  - Never falls back to another application's database, generations, or unrelated clips.
"""

import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple

VOICEBOX_BASE_URL = os.environ.get("VOICEBOX_API_URL", "http://127.0.0.1:17493")
APP_NAMESPACE = re.sub(
    r"[^a-zA-Z0-9_-]",
    "",
    os.environ.get("VOICEBOX_APP_NAMESPACE", "aksharamitra").strip().lower(),
) or "aksharamitra"
DEFAULT_TIMEOUT = 180

_PROJECT_ROOT = Path(__file__).resolve().parent
VOICEBOX_CACHE_DIR = _PROJECT_ROOT / "kb_cache" / "voicebox_audio_cache" / APP_NAMESPACE

_GLOBAL_LOCK = threading.Lock()
_SYNTH_LOCKS: Dict[str, threading.Lock] = {}

# Permanent, immutable Voicebox cloned profile IDs shared across projects
PERMANENT_VOICE_PROFILES: Dict[str, str] = {
    "Manideep": "m7112026-b84e-4e89-a29d-manideepvoice01",
    "Chirag": "c7112026-b84e-4e89-a29d-chiragvoice01",
    "Hema": "h7112026-b84e-4e89-a29d-hemavoice01",
    "Sushma": "s8dz6e36-b84e-4e89-a29d-sushmavoice01",
    "Hema Telugu": "h7112026-b84e-4e89-a29d-hematelugu01",
    "Manideep Telugu": "m7112026-b84e-4e89-a29d-manideeptelugu01",
    "Varun Telugu": "v7112026-b84e-4e89-a29d-varuntelugu01",
}

PERMANENT_VOICE_NAMES_BY_ID: Dict[str, str] = {v: k for k, v in PERMANENT_VOICE_PROFILES.items()}

PERMANENT_VOICE_DESCRIPTIONS: Dict[str, str] = {
    "Manideep": "Calm, authoritative, encouraging male reading coach",
    "Chirag": "Soft, gentle, calm conversational male guide",
    "Hema": "Warm, gentle, expressive female storyteller",
    "Sushma": "Polished, articulate female Aksharamala & phonics teacher",
    "Hema Telugu": "Native Telugu & Tenglish expressive female voice (Chatterbox-Telugu)",
    "Manideep Telugu": "Native Telugu & Tenglish calm male reading coach (Chatterbox-Telugu)",
    "Varun Telugu": "Native Telugu & Tenglish clear male narrator & rhymes guide (Chatterbox-Telugu)",
}


class VoiceboxUnavailableError(RuntimeError):
    """Raised when the Voicebox service or requested cloned voice profile is unavailable."""


def _detect_effective_language(text: str, language: Optional[str]) -> str:
    if any("\u0c00" <= ch <= "\u0c7f" for ch in (text or "")):
        return "te"
    low = (language or "auto").strip().lower()
    if low.startswith("te") or low == "telugu":
        return "te"
    return "en"


def _normalize_rate(rate: Optional[str]) -> str:
    low = (rate or "normal").strip().lower()
    return "slow" if low in ("slow", "0.65", "0.7", "0.75") else "normal"


def _get_synth_lock(cache_key: str) -> threading.Lock:
    with _GLOBAL_LOCK:
        if cache_key not in _SYNTH_LOCKS:
            _SYNTH_LOCKS[cache_key] = threading.Lock()
        return _SYNTH_LOCKS[cache_key]


class VoiceboxClient:
    """Client for the Voicebox cloned-voice HTTP REST API."""

    def __init__(
        self,
        base_url: Optional[str] = None,
        timeout: int = DEFAULT_TIMEOUT,
        app_namespace: Optional[str] = None,
    ):
        resolved_base = base_url or os.environ.get("VOICEBOX_API_URL", VOICEBOX_BASE_URL)
        self.base = resolved_base.rstrip("/")
        self.timeout = timeout
        self.app_namespace = (
            re.sub(r"[^a-zA-Z0-9_-]", "", app_namespace.strip().lower()) or APP_NAMESPACE
            if app_namespace
            else APP_NAMESPACE
        )
        self.cache_dir = _PROJECT_ROOT / "kb_cache" / "voicebox_audio_cache" / self.app_namespace

    def _headers(self, has_body: bool = False) -> Dict[str, str]:
        hdrs = {"X-Voicebox-Namespace": self.app_namespace}
        if has_body:
            hdrs["Content-Type"] = "application/json"
        return hdrs

    def _request_json(self, method: str, path: str, payload: Optional[Dict] = None, timeout: int = 10):
        url = f"{self.base}{path}"
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(
            url,
            data=data,
            headers=self._headers(has_body=data is not None),
            method=method,
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}

    def _request_bytes(self, method: str, path: str, payload: Optional[Dict] = None, timeout: int = 30) -> bytes:
        url = f"{self.base}{path}"
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(
            url,
            data=data,
            headers=self._headers(has_body=data is not None),
            method=method,
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()

    # ------------------------------------------------------------------
    # Health / connectivity
    # ------------------------------------------------------------------
    def is_running(self) -> bool:
        """Return True ONLY when the Voicebox HTTP REST service reports healthy."""
        return self.is_http_server_running()

    def is_http_server_running(self) -> bool:
        """Return True when GET /health on VOICEBOX_BASE_URL returns status=healthy."""
        try:
            data = self._request_json("GET", "/health", timeout=2.0)
            return data.get("status") == "healthy"
        except Exception:
            return False

    def disable_watchdog(self) -> bool:
        return True

    def wait_for_server(self, max_wait: int = 60) -> bool:
        for _ in range(max_wait):
            if self.is_running():
                return True
            time.sleep(1)
        return False

    # ------------------------------------------------------------------
    # Profiles (Read-only resolution of the 4 existing profiles)
    # ------------------------------------------------------------------
    def list_profiles(self) -> List[Dict]:
        if self.is_http_server_running():
            try:
                data = self._request_json("GET", "/profiles", timeout=5)
                if isinstance(data, list):
                    return data
                return data.get("profiles", data.get("data", []))
            except Exception:
                pass
        return [
            {
                "id": pid,
                "name": name,
                "description": PERMANENT_VOICE_DESCRIPTIONS.get(name, ""),
                "language": "te-IN,en-IN",
                "voice_type": "cloned",
                "default_engine": "chatterbox",
            }
            for name, pid in PERMANENT_VOICE_PROFILES.items()
        ]

    def get_profile(self, profile_id: str) -> Dict:
        pid = self.resolve_profile_id(profile_id)
        if self.is_http_server_running():
            try:
                return self._request_json("GET", f"/profiles/{pid}", timeout=5)
            except Exception as exc:
                raise VoiceboxUnavailableError(f"Voicebox API error reading profile '{pid}': {exc}") from exc
        raise VoiceboxUnavailableError(
            f"Voicebox HTTP service ({self.base}) is offline; profile '{pid}' cannot be verified."
        )

    def get_profile_samples(self, profile_id: str) -> List[Dict]:
        pid = self.resolve_profile_id(profile_id)
        if self.is_http_server_running():
            try:
                return self._request_json("GET", f"/profiles/{pid}/samples", timeout=5)
            except Exception:
                pass
        return []

    def get_profile_by_name(self, name: str) -> Optional[Dict]:
        profiles = self.list_profiles()
        name_lower = name.strip().lower()
        for p in profiles:
            if p.get("name", "").lower() == name_lower:
                return p
        return None

    def resolve_profile_id(self, profile: Optional[str] = None) -> str:
        """
        Resolve a profile name ('Manideep', 'Chirag', 'Hema', 'Sushma') or existing ID
        to its exact permanent Voicebox profile_id. Never creates or silently substitutes a profile.
        """
        if not profile or not str(profile).strip():
            raise VoiceboxUnavailableError(
                "Missing Voicebox profile ID: refusing to substitute a default voice."
            )
        cleaned = str(profile).strip()
        for name, pid in PERMANENT_VOICE_PROFILES.items():
            if cleaned.lower() == name.lower() or cleaned == pid:
                return pid
        raise VoiceboxUnavailableError(
            f"Voice profile '{profile}' does not match any of the 4 existing Voicebox profiles "
            f"({', '.join(PERMANENT_VOICE_PROFILES.keys())}). Refusing to create or substitute a voice profile."
        )

    # ------------------------------------------------------------------
    # Cloned Speech Generation (Strictly Isolated per App Namespace)
    # ------------------------------------------------------------------
    def _build_cache_key(
        self,
        profile_id: str,
        effective_engine: str,
        eff_lang: str,
        rate_mode: str,
        instruct: Optional[str],
        clean_text: str,
    ) -> str:
        raw = (
            f"{self.app_namespace}|{profile_id}|{effective_engine}|"
            f"{eff_lang}|{rate_mode}|{instruct or ''}|{clean_text}"
        )
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def generate_with_metadata(
        self,
        text: str,
        profile: Optional[str] = "Manideep",
        engine: str = "chatterbox",
        language: str = "auto",
        instruct: Optional[str] = None,
        rate: str = "normal",
    ) -> Tuple[bytes, Dict]:
        if not text or not text.strip():
            raise ValueError("Cannot synthesize empty text.")

        profile_id = self.resolve_profile_id(profile)
        effective_engine = engine or "chatterbox"
        if effective_engine == "kokoro":
            raise VoiceboxUnavailableError(
                f"Refusing to use generic 'kokoro' preset engine for cloned voice profile '{profile}' ({profile_id})."
            )

        clean_text = " ".join(text.strip().split())
        eff_lang = _detect_effective_language(clean_text, language)
        rate_mode = _normalize_rate(rate)
        cache_key = self._build_cache_key(
            profile_id, effective_engine, eff_lang, rate_mode, instruct, clean_text
        )

        self.cache_dir.mkdir(parents=True, exist_ok=True)
        cache_wav = self.cache_dir / f"{cache_key}.wav"
        cache_meta = self.cache_dir / f"{cache_key}.json"

        lock = _get_synth_lock(cache_key)
        with lock:
            if cache_wav.exists() and cache_wav.stat().st_size > 1000:
                try:
                    wav_bytes = cache_wav.read_bytes()
                    meta_dict = (
                        json.loads(cache_meta.read_text(encoding="utf-8"))
                        if cache_meta.exists()
                        else {
                            "profile_id": profile_id,
                            "engine": effective_engine,
                            "language": eff_lang,
                            "rate": rate_mode,
                            "app_namespace": self.app_namespace,
                            "status": "completed",
                            "cached": True,
                        }
                    )
                    if (
                        meta_dict.get("engine") != "kokoro"
                        and meta_dict.get("app_namespace", self.app_namespace) == self.app_namespace
                    ):
                        meta_dict["source"] = "voicebox_cache"
                        return wav_bytes, meta_dict
                except Exception:
                    pass

            try:
                gen_resp = self._request_json(
                    "POST",
                    "/generate",
                    payload={
                        "profile_id": profile_id,
                        "text": clean_text,
                        "language": eff_lang,
                        "engine": effective_engine,
                        "rate": rate_mode,
                        "app_namespace": self.app_namespace,
                    },
                    timeout=min(180, self.timeout),
                )
            except urllib.error.HTTPError as exc:
                body = ""
                try:
                    body = exc.read().decode("utf-8", errors="ignore")[:300]
                except Exception:
                    pass
                raise VoiceboxUnavailableError(
                    f"Voicebox HTTP {exc.code} during generation for '{PERMANENT_VOICE_NAMES_BY_ID.get(profile_id, profile_id)}': {body or exc.reason}"
                ) from exc
            except Exception as exc:
                raise VoiceboxUnavailableError(
                    f"Voicebox service ({self.base}) unreachable: {exc}"
                ) from exc

            gen_id = (gen_resp or {}).get("id")
            resp_pid = (gen_resp or {}).get("profile_id") or profile_id
            resp_ns = (gen_resp or {}).get("app_namespace") or self.app_namespace
            if resp_pid != profile_id:
                raise VoiceboxUnavailableError(
                    f"Voicebox returned mismatched profile '{resp_pid}' instead of '{profile_id}'."
                )
            if resp_ns != self.app_namespace:
                raise VoiceboxUnavailableError(
                    f"Cross-application namespace violation prevented: '{resp_ns}' != '{self.app_namespace}'."
                )
            if not gen_id:
                raise VoiceboxUnavailableError("Voicebox /generate returned no generation ID.")

            try:
                wav_bytes = self._request_bytes("GET", f"/audio/{gen_id}", timeout=45)
            except Exception as exc:
                raise VoiceboxUnavailableError(
                    f"Failed to download generated Voicebox audio ({gen_id}): {exc}"
                ) from exc

            if not wav_bytes or len(wav_bytes) < 800:
                raise VoiceboxUnavailableError(
                    f"Voicebox returned invalid/empty audio ({len(wav_bytes) if wav_bytes else 0} bytes)."
                )

            meta = {
                "id": gen_id,
                "profile_id": profile_id,
                "voice_name": PERMANENT_VOICE_NAMES_BY_ID.get(profile_id, profile_id),
                "engine": effective_engine,
                "language": eff_lang,
                "rate": rate_mode,
                "app_namespace": self.app_namespace,
                "status": "completed",
                "duration": gen_resp.get("duration"),
                "text": clean_text,
                "source": "voicebox_cloned_http_api",
            }
            try:
                cache_wav.write_bytes(wav_bytes)
                cache_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
            except Exception:
                pass
            return wav_bytes, meta

    def get_cached_bytes(
        self,
        text: str,
        profile: Optional[str] = "Manideep",
        engine: str = "chatterbox",
        language: str = "auto",
        instruct: Optional[str] = None,
        rate: str = "normal",
    ) -> Optional[bytes]:
        if not text or not text.strip():
            return None
        try:
            profile_id = self.resolve_profile_id(profile)
        except Exception:
            return None
        clean_text = " ".join(text.strip().split())
        eff_lang = _detect_effective_language(clean_text, language)
        rate_mode = _normalize_rate(rate)
        cache_key = self._build_cache_key(
            profile_id, engine or "chatterbox", eff_lang, rate_mode, instruct, clean_text
        )
        cache_wav = self.cache_dir / f"{cache_key}.wav"
        if cache_wav.exists() and cache_wav.stat().st_size > 1000:
            try:
                return cache_wav.read_bytes()
            except Exception:
                pass
        return None

    def generate_bytes(
        self,
        text: str,
        profile: Optional[str] = "Manideep",
        engine: str = "chatterbox",
        language: str = "auto",
        instruct: Optional[str] = None,
        rate: str = "normal",
    ) -> bytes:
        wav_bytes, _ = self.generate_with_metadata(
            text=text,
            profile=profile,
            engine=engine,
            language=language,
            instruct=instruct,
            rate=rate,
        )
        return wav_bytes

    def generate(
        self,
        text: str,
        profile: Optional[str] = "Manideep",
        engine: str = "chatterbox",
        voice: Optional[str] = None,
        output: str = "output.wav",
        personality: bool = False,
        language: str = "auto",
        rate: str = "normal",
    ) -> str:
        t0 = time.time()
        wav_bytes, hist = self.generate_with_metadata(
            text=text,
            profile=profile,
            engine=engine,
            language=language,
            rate=rate,
        )
        out_path = Path(output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(wav_bytes)
        elapsed = round(time.time() - t0, 1)
        size_kb = round(out_path.stat().st_size / 1024, 1)
        print(f"  Saved cloned voice [{hist.get('engine', engine)}]: {output} ({size_kb} KB, {elapsed}s)")
        return str(out_path)


def check_connectivity() -> VoiceboxClient:
    client = VoiceboxClient()
    if client.is_running():
        print("Voicebox engine: READY")
        profiles = client.list_profiles()
        print(f"Voice profiles:  {len(profiles)} saved")
        for p in profiles:
            print(
                f"  - {p.get('name','?'):10s} | id={p.get('id','?')} | "
                f"type={p.get('voice_type')} | engine={p.get('default_engine')}"
            )
    else:
        print("Voicebox engine: NOT READY")
        sys.exit(1)
    return client


if __name__ == "__main__":
    check_connectivity()
