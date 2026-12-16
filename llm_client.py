"""
LLM Client Provider for AksharaMitra & Shared Apps.
Supports:
1. Groq (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`, or `GROQ_LLM_MODEL` override)
2. Google Gemini (`gemini-2.5-flash`, `gemini-flash-latest` — SDK + stdlib REST fallback)
3. OpenAI (`gpt-4o-mini` — SDK + stdlib REST fallback)
Includes per-provider circuit breakers, robust JSON parsing, and secret resolution.
"""
import os
import json
import re
import time
import urllib.request
from typing import Dict, Any, Optional

_PROVIDER_CIRCUIT_OPEN_UNTIL: Dict[str, float] = {}
_PROVIDER_COOLDOWN_SEC: float = 30.0


def _is_provider_circuit_open(provider: str) -> bool:
    return time.time() < float(_PROVIDER_CIRCUIT_OPEN_UNTIL.get(provider, 0.0))


def _trip_provider_circuit(provider: str) -> None:
    _PROVIDER_CIRCUIT_OPEN_UNTIL[provider] = time.time() + _PROVIDER_COOLDOWN_SEC

def get_secret(name: str) -> Optional[str]:
    """Retrieve secret from Streamlit secrets, environment, .streamlit/secrets.toml, or secrets.yaml."""
    try:
        import streamlit as st
        if hasattr(st, "secrets") and name in st.secrets:
            val = st.secrets[name]
            if val:
                return str(val).strip()
    except Exception:
        pass

    env_val = os.getenv(name)
    if env_val:
        return env_val.strip()

    toml_path = os.path.join(os.path.dirname(__file__), ".streamlit", "secrets.toml")
    if os.path.exists(toml_path):
        try:
            import toml
            data = toml.load(toml_path)
            if name in data and data[name]:
                return str(data[name]).strip()
        except Exception:
            try:
                with open(toml_path, "r", encoding="utf-8") as fh:
                    for raw in fh:
                        line = raw.strip()
                        if not line or line.startswith("#") or "=" not in line:
                            continue
                        k, v = line.split("=", 1)
                        if k.strip() == name:
                            cleaned = v.strip().strip('"').strip("'")
                            if cleaned:
                                return cleaned
            except Exception:
                pass

    yaml_path = os.path.join(os.path.dirname(__file__), "secrets.yaml")
    if os.path.exists(yaml_path):
        try:
            import yaml
            with open(yaml_path, "r", encoding="utf-8") as fh:
                ydata = yaml.safe_load(fh) or {}
            if isinstance(ydata, dict):
                if name in ydata and ydata[name]:
                    return str(ydata[name]).strip()
                llm_sec = ydata.get("llm") or {}
                if isinstance(llm_sec, dict) and llm_sec.get(name):
                    return str(llm_sec[name]).strip()
        except Exception:
            pass

    return None

def clean_json_response(raw_text: str) -> Dict[str, Any]:
    """Strip markdown code block tags and parse JSON."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", cleaned)
        if match:
            cleaned = match.group(1).strip()
    return json.loads(cleaned)

def _groq_chat_rest(
    model_name: str,
    messages: list,
    api_key: str,
    temperature: float = 0.2,
    max_tokens: Optional[int] = None,
    json_mode: bool = False,
) -> str:
    """Stdlib urllib fallback for Groq Chat Completions when `groq` SDK is absent."""
    import urllib.request

    payload: Dict[str, Any] = {
        "model": model_name,
        "messages": messages,
        "temperature": temperature,
    }
    if max_tokens is not None:
        payload["max_tokens"] = int(max_tokens)
    if json_mode:
        payload["response_format"] = {"type": "json_object"}

    req = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "AksharaMitra/1.0 (+https://aksharamitra.shrtrinity.com)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]

def _gemini_generate_rest(
    model_name: str,
    full_prompt: str,
    api_key: str,
    temperature: float = 0.2,
    max_tokens: Optional[int] = None,
    json_mode: bool = False,
) -> str:
    """Stdlib urllib fallback for Gemini generateContent when `google.generativeai` SDK is absent."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
    gen_cfg: Dict[str, Any] = {"temperature": temperature}
    if max_tokens is not None:
        gen_cfg["maxOutputTokens"] = int(max_tokens)
    if json_mode:
        gen_cfg["responseMimeType"] = "application/json"
    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}],
        "generationConfig": gen_cfg,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "AksharaMitra/1.0 (+https://aksharamitra.shrtrinity.com)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    cands = data.get("candidates") or []
    if cands:
        parts = ((cands[0].get("content") or {}).get("parts")) or []
        text = "".join(str(p.get("text") or "") for p in parts).strip()
        if text:
            return text
    raise RuntimeError("Gemini REST returned empty content")


def _openai_chat_rest(
    model_name: str,
    messages: list,
    api_key: str,
    temperature: float = 0.2,
    max_tokens: Optional[int] = None,
    json_mode: bool = False,
) -> str:
    """Stdlib urllib fallback for OpenAI Chat Completions when `openai` SDK is absent."""
    payload: Dict[str, Any] = {
        "model": model_name,
        "messages": messages,
        "temperature": temperature,
    }
    if max_tokens is not None:
        payload["max_tokens"] = int(max_tokens)
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "AksharaMitra/1.0 (+https://aksharamitra.shrtrinity.com)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    content = (data.get("choices", [{}])[0].get("message") or {}).get("content") or ""
    if content.strip():
        return content
    raise RuntimeError("OpenAI REST returned empty content")


def call_llm(
    prompt: str,
    system_prompt: Optional[str] = None,
    json_mode: bool = False,
    max_tokens: Optional[int] = None,
    temperature: float = 0.2,
) -> str:
    """
    Invoke available LLM with per-provider circuit breakers and stdlib REST fallbacks:
    Priority 1: Groq active models ('openai/gpt-oss-120b', 'openai/gpt-oss-20b')
    Priority 2: Google Gemini ('gemini-2.5-flash', 'gemini-flash-latest')
    Priority 3: OpenAI ('gpt-4o-mini')
    """
    groq_key = get_secret("GROQ_API_KEY") or get_secret("GROQ_KEY")
    gemini_key = get_secret("GEMINI_API_KEY") or get_secret("GOOGLE_API_KEY") or get_secret("GEMINI_KEY")
    openai_key = get_secret("OPENAI_API_KEY") or get_secret("OPENAI_KEY")

    last_error = None

    # 1. Try Groq with active account models (SDK or stdlib REST fallback)
    if groq_key and not _is_provider_circuit_open("groq"):
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        env_groq_model = (os.environ.get("GROQ_LLM_MODEL") or "").strip()
        candidate_models = ([env_groq_model] if env_groq_model else []) + [
            "openai/gpt-oss-120b",
            "openai/gpt-oss-20b",
        ]
        # Give gpt-oss reasoning models sufficient completion headroom so reasoning tokens don't starve output
        eff_max = max(int(max_tokens), 600) if max_tokens is not None else 700
        groq_ok = False

        try:
            from groq import Groq
            client = Groq(api_key=groq_key, timeout=8.0, max_retries=0)
            for m in candidate_models:
                try:
                    kwargs: Dict[str, Any] = {
                        "model": m,
                        "messages": messages,
                        "temperature": temperature,
                        "max_tokens": eff_max,
                    }
                    if json_mode:
                        kwargs["response_format"] = {"type": "json_object"}
                    response = client.chat.completions.create(**kwargs)
                    content = (response.choices[0].message.content or "").strip()
                    if content:
                        groq_ok = True
                        return content
                except Exception as model_err:
                    last_error = model_err
                    continue
        except ImportError:
            for m in candidate_models:
                try:
                    content = (_groq_chat_rest(
                        m,
                        messages,
                        groq_key,
                        temperature=temperature,
                        max_tokens=eff_max,
                        json_mode=json_mode,
                    ) or "").strip()
                    if content:
                        groq_ok = True
                        return content
                except Exception as rest_err:
                    last_error = rest_err
                    continue
        except Exception as e:
            last_error = e

        if not groq_ok:
            _trip_provider_circuit("groq")

    # 2. Try Gemini with active models (SDK or stdlib REST fallback)
    if gemini_key and not _is_provider_circuit_open("gemini"):
        full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
        gem_models = ["gemini-2.5-flash", "gemini-flash-latest"]
        gem_ok = False
        try:
            import google.generativeai as genai
            genai.configure(api_key=gemini_key)
            for m_name in gem_models:
                try:
                    model = genai.GenerativeModel(m_name)
                    gen_cfg: Dict[str, Any] = {"temperature": temperature}
                    if max_tokens is not None:
                        gen_cfg["max_output_tokens"] = int(max_tokens)
                    response = model.generate_content(
                        full_prompt,
                        generation_config=gen_cfg,
                        request_options={"timeout": 8.0},
                    )
                    if response and response.text:
                        gem_ok = True
                        return response.text
                except Exception as gem_err:
                    last_error = gem_err
                    continue
        except ImportError:
            for m_name in gem_models:
                try:
                    txt = _gemini_generate_rest(
                        m_name,
                        full_prompt,
                        gemini_key,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        json_mode=json_mode,
                    )
                    if txt:
                        gem_ok = True
                        return txt
                except Exception as rest_err:
                    last_error = rest_err
                    continue
        except Exception as e:
            last_error = e

        if not gem_ok:
            _trip_provider_circuit("gemini")

    # 3. Try OpenAI (SDK or stdlib REST fallback)
    if openai_key and not _is_provider_circuit_open("openai"):
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        oai_ok = False
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key, timeout=8.0, max_retries=0)
            kwargs = {
                "model": "gpt-4o-mini",
                "messages": messages,
                "temperature": temperature,
            }
            if max_tokens is not None:
                kwargs["max_tokens"] = int(max_tokens)
            if json_mode:
                kwargs["response_format"] = {"type": "json_object"}
            response = client.chat.completions.create(**kwargs)
            content = (response.choices[0].message.content or "").strip()
            if content:
                oai_ok = True
                return content
        except ImportError:
            try:
                content = _openai_chat_rest(
                    "gpt-4o-mini",
                    messages,
                    openai_key,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    json_mode=json_mode,
                )
                if content:
                    oai_ok = True
                    return content
            except Exception as rest_err:
                last_error = rest_err
        except Exception as e:
            last_error = e

        if not oai_ok:
            _trip_provider_circuit("openai")

    raise RuntimeError(
        f"All configured LLM providers failed or are cooling down. Last encountered error: {str(last_error)}. "
        "Please check your API keys in .streamlit/secrets.toml."
    )
