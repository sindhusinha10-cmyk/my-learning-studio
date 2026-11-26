#!/usr/bin/env python3
"""
Zero-Cost Multi-Provider Free Model Router for MPPSC Book Factory Sub-Agents.

Reads local API credentials at runtime from PAT_AVD_DIR (default:
C:\\Users\\AkshatSinha\\Documents\\avd\\pat avd) or environment variables.
Never stores, logs, or prints raw secrets.
Enforces strict zero-paid-spillover allowlists across Coarena, Cloudflare
Workers AI, OpenRouter, Cline, and OpenCode. CometAPI is excluded (metered).
"""

import argparse
import base64
import hashlib
import json
import os
import pathlib
import random
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
DEFAULT_PAT_DIR = pathlib.Path(r"C:\Users\AkshatSinha\Documents\avd\pat avd")
DEFAULT_ENV_KEYS = REPO_ROOT / ".env.keys"
DEFAULT_LOG_FILE = REPO_ROOT / "work" / "factory" / "logs" / "api_router_runs.jsonl"
DEFAULT_CHECKPOINT_DIR = REPO_ROOT / "work" / "factory" / "logs" / "checkpoints"

# Strict zero-cost allowlists (no paid spillover)
COARENA_FREE_MODELS = {
    "deepseek-v4-1-flash-1017",
    "gemini-3-8-flash",
    "gpt-6-luna",
}

GEMINI_FREE_MODELS = {
    "gemini-3.8-flash",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
    "gemini-1.5-flash",
}

NVIDIA_FREE_MODELS = {
    "nvidia/llama-3.1-nemotron-70b-instruct",
    "meta/llama-3.3-70b-instruct",
    "qwen/qwen2.5-coder-32b-instruct",
    "deepseek-ai/deepseek-r1",
}

KILO_FREE_MODELS = {
    "kilo-auto/free",
}

# Data-class provider permissions: restricted_source cannot fail over to unpermitted providers
DATA_CLASS_ALLOWED_PROVIDERS = {
    "public": {"gemini", "openrouter", "nvidia", "cloudflare", "coarena", "cline", "opencode", "kilo"},
    "internal": {"gemini", "openrouter", "nvidia", "cloudflare", "coarena", "cline", "opencode", "kilo"},
    "restricted_source": {"cloudflare"},  # Only explicitly permitted zero-retention/internal routes
}

CLOUDFLARE_FREE_TEXT_MODELS = {
    "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
    "@cf/qwen/qwq-32b",
    "@cf/qwen/qwen2.5-coder-32b-instruct",
    "@cf/qwen/qwen3.8-27b",
    "@cf/meta/llama-3.1-8b-instruct",
    "@cf/meta/llama-3.2-3b-instruct",
    "@cf/meta/llama-3.2-1b-instruct",
    "@cf/mistralai/mistral-small-3.1-24b-instruct",
    "@cf/google/gemma-4-26b-a4b-it",
    "@cf/nvidia/nemotron-3-120b-a12b",
    "@cf/openai/gpt-oss-120b",
    "@cf/openai/gpt-oss-20b",
    "@cf/zai-org/glm-4.7-flash",
}

CLOUDFLARE_FREE_SPECIALIST_MODELS = {
    "translate": "@cf/ai4bharat/indictrans2-en-indic-1B",
    "embed": "@cf/baai/bge-m3",
    "image": "@cf/black-forest-labs/flux-1-schnell",
    "vision": "@cf/moondream/moondream3.1-9B-A2B",
    "asr": "@cf/openai/whisper",
}

# Sub-agent role routing chains: (provider, model_id)
ROLE_ROUTES = {
    "author": [
        ("coarena", "deepseek-v4-1-flash-1017"),
        ("cloudflare", "@cf/meta/llama-3.3-70b-instruct-fp8-fast"),
        ("openrouter", "baidu/ernie-5.5-flash-preview:free"),
        ("cline", "cline-free/solar-mini4"),
    ],
    "source-audit": [
        ("coarena", "gemini-3-8-flash"),
        ("openrouter", "baidu/ernie-5.5-flash-preview:free"),
        ("openrouter", "inclusionai/ling-3.2-flash:free"),
        ("cloudflare", "@cf/meta/llama-3.3-70b-instruct-fp8-fast"),
    ],
    "pedagogy-audit": [
        ("coarena", "gpt-6-luna"),
        ("openrouter", "nvidia/nemotron-3-ultra-550b-a55b:free"),
        ("openrouter", "google/gemma-4-31b-it:free"),
        ("cloudflare", "@cf/mistralai/mistral-small-3.1-24b-instruct"),
    ],
    "reasoning": [
        ("cloudflare", "@cf/qwen/qwq-32b"),
        ("coarena", "gpt-6-luna"),
        ("openrouter", "nvidia/nemotron-3.5-lightning:free"),
    ],
    "coder": [
        ("cloudflare", "@cf/qwen/qwen2.5-coder-32b-instruct"),
        ("openrouter", "cohere/north-mini-code:free"),
        ("openrouter", "recursive/flint-v1.0:free"),
    ],
    "fast": [
        ("cline", "cline-free/solar-mini4"),
        ("cloudflare", "@cf/meta/llama-3.1-8b-instruct"),
        ("coarena", "deepseek-v4-1-flash-1017"),
        ("opencode", "deepseek-v4.1-flash-free"),
    ],
    "research": [
        ("gemini", "gemini-3.8-flash"),
        ("openrouter", "nvidia/nemotron-3-ultra-550b-a55b:free"),
        ("openrouter", "baidu/ernie-5.5-flash-preview:free"),
        ("openrouter", "google/gemma-4-31b-it:free"),
        ("cloudflare", "@cf/meta/llama-3.3-70b-instruct-fp8-fast"),
    ],
    "extraction": [
        ("gemini", "gemini-3.8-flash"),
        ("openrouter", "baidu/ernie-5.5-flash-preview:free"),
        ("openrouter", "google/gemma-4-26b-a4b-it:free"),
        ("cloudflare", "@cf/qwen/qwen2.5-coder-32b-instruct"),
    ],
}


def mask_key(k: str) -> str:
    if not k or len(k) < 10:
        return "***"
    return f"{k[:6]}...{k[-4:]}"


def redact_secrets(text: str) -> str:
    """Remove any accidental API key/token patterns from error strings or logs."""
    if not text:
        return ""
    text = re.sub(r"key=[A-Za-z0-9_\-]+", "key=***", text)
    text = re.sub(r"Bearer\s+[A-Za-z0-9_\-\.]+", "Bearer ***", text)
    text = re.sub(r"(AIza[A-Za-z0-9_\-]{10,}|sk-[A-Za-z0-9_\-]{10,}|nvapi-[A-Za-z0-9_\-]{10,}|cfat_[A-Za-z0-9]+|coa_[A-Za-z0-9]+)", "***", text)
    return text


class FreeModelRouter:
    def __init__(
        self,
        pat_dir: pathlib.Path | None = None,
        env_keys_path: pathlib.Path | None = None,
        log_file: pathlib.Path | None = None,
        checkpoint_dir: pathlib.Path | None = None,
        max_retries: int = 2,
    ):
        env_dir = os.environ.get("PAT_AVD_DIR")
        self.pat_dir = pathlib.Path(pat_dir or env_dir or DEFAULT_PAT_DIR)
        self.env_keys_path = pathlib.Path(env_keys_path or DEFAULT_ENV_KEYS)
        self.log_file = pathlib.Path(log_file or DEFAULT_LOG_FILE)
        self.checkpoint_dir = pathlib.Path(checkpoint_dir or DEFAULT_CHECKPOINT_DIR)
        self.max_retries = max_retries
        self.coarena_keys: list[str] = []
        self.cf_pairs: list[tuple[str, str]] = []
        self.openrouter_keys: list[str] = []
        self.opencode_keys: list[str] = []
        self.gemini_keys: list[str] = []
        self.nvidia_keys: list[str] = []
        self.kilo_tokens: list[str] = []
        self.cline_token: str | None = None
        self.auth_failed_routes: set[str] = set()
        self._load_credentials()

    def _read_text(self, filename: str) -> str:
        p = self.pat_dir / filename
        if p.exists():
            return p.read_text(encoding="utf-8", errors="ignore")
        return ""

    def _load_env_file(self) -> dict[str, str]:
        env_map: dict[str, str] = {}
        if not self.env_keys_path.exists():
            return env_map
        for line in self.env_keys_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and v:
                env_map[k] = v
        return env_map

    def _load_credentials(self) -> None:
        # 1. Coarena
        if os.environ.get("COARENA_API_KEY"):
            self.coarena_keys.append(os.environ["COARENA_API_KEY"].strip())
        c_txt = self._read_text("corena.txt")
        for k in re.findall(r"coa_[a-zA-Z0-9]+", c_txt):
            if k not in self.coarena_keys:
                self.coarena_keys.append(k)

        # 2. Cloudflare Workers AI (prefer Workers AI enabled accounts)
        if os.environ.get("CF_ACCOUNT_ID") and os.environ.get("CF_API_TOKEN"):
            self.cf_pairs.append(
                (os.environ["CF_ACCOUNT_ID"].strip(), os.environ["CF_API_TOKEN"].strip())
            )
        cf_txt = self._read_text("cloudfare.txt")
        cf_tokens = []
        for t in re.findall(r"cfat_[a-zA-Z0-9]+", cf_txt):
            if t not in cf_tokens:
                cf_tokens.append(t)
        cf_accs = []
        for a in re.findall(r"\b[a-f0-9]{32}\b", cf_txt):
            if a not in cf_accs:
                cf_accs.append(a)
        # Put known Workers AI account (201d0942...) first if present
        pairs = list(zip(cf_accs, cf_tokens))
        pairs.sort(key=lambda pair: 0 if pair[0].startswith("201d0942") else 1)
        for pair in pairs:
            if pair not in self.cf_pairs:
                self.cf_pairs.append(pair)

        # 3. OpenRouter
        if os.environ.get("OPENROUTER_API_KEY"):
            self.openrouter_keys.append(os.environ["OPENROUTER_API_KEY"].strip())
        or_txt = self._read_text("openrouter.txt")
        for line in or_txt.splitlines():
            s = line.strip()
            if s.startswith("sk-or-v1-") and s not in self.openrouter_keys:
                self.openrouter_keys.append(s)

        # 4. OpenCode
        if os.environ.get("OPENCODE_API_KEY"):
            self.opencode_keys.append(os.environ["OPENCODE_API_KEY"].strip())
        oc_txt = self._read_text("opencode.md")
        for line in oc_txt.splitlines():
            s = line.strip()
            if s.startswith("oc_sk_") and s not in self.opencode_keys:
                self.opencode_keys.append(s)

        # 5. Cline (WorkOS token from ~/.cline/data/settings/providers.json)
        try:
            cline_cfg = pathlib.Path.home() / ".cline" / "data" / "settings" / "providers.json"
            if cline_cfg.exists():
                data = json.loads(cline_cfg.read_text(encoding="utf-8"))
                tok = (
                    data.get("providers", {})
                    .get("cline", {})
                    .get("settings", {})
                    .get("auth", {})
                    .get("accessToken")
                )
                if tok:
                    self.cline_token = tok
        except Exception:
            pass

        # 6. Load approved secret references from .env.keys and environment
        env_map = self._load_env_file()
        for kname in ("GEMINI_API_KEY_1", "GEMINI_API_KEY_2", "GEMINI_API_KEY_3", "GEMINI_API_KEY", "GOOGLE_API_KEY"):
            val = env_map.get(kname) or os.environ.get(kname, "").strip()
            if val and val not in self.gemini_keys:
                self.gemini_keys.append(val)

        nv_val = env_map.get("NVIDIA_API_KEY") or os.environ.get("NVIDIA_API_KEY", "").strip()
        if nv_val and nv_val not in self.nvidia_keys:
            self.nvidia_keys.append(nv_val)

        or_val = env_map.get("OPENROUTER_API_KEY")
        if or_val and or_val not in self.openrouter_keys:
            self.openrouter_keys.append(or_val)

        kilo_val = env_map.get("KILO_TOKEN") or os.environ.get("KILO_TOKEN", "").strip()
        if kilo_val and kilo_val not in self.kilo_tokens:
            self.kilo_tokens.append(kilo_val)

        oc_val = env_map.get("OPENCODE_TOKEN")
        if oc_val and oc_val not in self.opencode_keys:
            self.opencode_keys.append(oc_val)

        cf_tok = env_map.get("CLOUDFLARE_API_TOKEN")
        cf_acc = env_map.get("CLOUDFLARE_ACCOUNT_ID") or os.environ.get("CF_ACCOUNT_ID", "").strip()
        if cf_tok and cf_acc and (cf_acc, cf_tok) not in self.cf_pairs:
            self.cf_pairs.append((cf_acc, cf_tok))

    def _http_json(
        self,
        url: str,
        headers: dict[str, str],
        payload: dict | None = None,
        timeout: int = 30,
    ) -> tuple[dict, dict[str, str]]:
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(url, headers=headers, data=data)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return body, resp_headers

    def _request_with_retries(
        self,
        url: str,
        headers: dict[str, str],
        payload: dict | None = None,
        timeout: int = 30,
    ) -> tuple[dict, dict[str, str], int]:
        """Execute HTTP JSON request with bounded retries/backoff and Retry-After support."""
        attempts = 0
        last_err: Exception | None = None
        while attempts <= self.max_retries:
            attempts += 1
            try:
                body, resp_headers = self._http_json(url, headers, payload, timeout=timeout)
                return body, resp_headers, attempts
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    raise
                if e.code in (429, 502, 503, 504) and attempts <= self.max_retries:
                    retry_after = e.headers.get("Retry-After") if e.headers else None
                    delay = float(retry_after) if (retry_after and retry_after.isdigit()) else (0.5 * (2 ** (attempts - 1)) + random.uniform(0, 0.25))
                    time.sleep(min(delay, 10.0))
                    last_err = e
                    continue
                raise
            except (urllib.error.URLError, TimeoutError) as e:
                if attempts <= self.max_retries:
                    time.sleep(0.5 * (2 ** (attempts - 1)))
                    last_err = e
                    continue
                raise
        if last_err:
            raise last_err
        raise RuntimeError("Request failed after retries")

    def _log_run(
        self,
        *,
        job_id: str | None,
        task: str,
        provider: str,
        model: str,
        attempt: int,
        status: str,
        prompt: str,
        output: str = "",
        cost_usd: float | str = 0.0,
        error: str = "",
    ) -> None:
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "job_id": job_id,
            "task": task,
            "provider": provider,
            "model": model,
            "attempt": attempt,
            "status": status,
            "input_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16],
            "output_sha256": hashlib.sha256(output.encode("utf-8")).hexdigest()[:16] if output else None,
            "cost_usd": cost_usd,
            "error": redact_secrets(error)[:300] if error else "",
        }
        with self.log_file.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    def call_coarena(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if model not in COARENA_FREE_MODELS:
            raise ValueError(
                f"Blocked non-free Coarena model '{model}'. Allowed: {sorted(COARENA_FREE_MODELS)}"
            )
        if not self.coarena_keys:
            raise RuntimeError("No Coarena keys found in pat avd/corena.txt or COARENA_API_KEY")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        last_err = None
        for idx, key in enumerate(self.coarena_keys):
            try:
                body, headers = self._http_json(
                    "https://coarena.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {key}",
                        "Content-Type": "application/json",
                        "User-Agent": "Mozilla/5.0",
                    },
                    payload={
                        "model": model,
                        "messages": messages,
                        "max_tokens": max_tokens,
                    },
                )
                msg = body["choices"][0]["message"]
                content = msg.get("content")
                if not content:
                    content = msg.get("reasoning_content") or msg.get("reasoning") or ""
                return {
                    "provider": "coarena",
                    "model": model,
                    "key_slot": idx + 1,
                    "content": content,
                    "remaining_rpm": headers.get("x-ratelimit-remaining-requests"),
                }
            except urllib.error.HTTPError as e:
                last_err = f"HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')[:160]}"
                if e.code in (429, 401):
                    continue
                raise RuntimeError(last_err)
        raise RuntimeError(f"All Coarena keys failed: {last_err}")

    def call_cloudflare_text(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if model not in CLOUDFLARE_FREE_TEXT_MODELS:
            raise ValueError(f"Blocked unverified Cloudflare model '{model}'.")
        if not self.cf_pairs:
            raise RuntimeError("No Cloudflare credentials found in pat avd/cloudfare.txt")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        last_err = None
        for idx, (acc, tok) in enumerate(self.cf_pairs):
            url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{model}"
            try:
                body, headers = self._http_json(
                    url,
                    headers={
                        "Authorization": f"Bearer {tok}",
                        "Content-Type": "application/json",
                    },
                    payload={"messages": messages, "max_tokens": max_tokens},
                )
                result = body.get("result", {})
                text = result.get("response")
                if text is None and "choices" in result:
                    text = result["choices"][0]["message"]["content"]
                return {
                    "provider": "cloudflare",
                    "model": model,
                    "account_slot": idx + 1,
                    "content": text or "",
                    "neurons_used": headers.get("cf-ai-neurons"),
                }
            except urllib.error.HTTPError as e:
                last_err = f"HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')[:160]}"
                if e.code in (401, 403, 429):
                    continue
                raise RuntimeError(last_err)
        raise RuntimeError(f"All Cloudflare accounts failed: {last_err}")

    def call_openrouter(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if not (model.endswith(":free") or model == "openrouter/free"):
            raise ValueError(
                f"BLOCKED_UNKNOWN_OR_PAID_COST: OpenRouter model '{model}' must end with ':free' or be 'openrouter/free'."
            )
        if not self.openrouter_keys:
            raise RuntimeError("No OpenRouter keys found in pat avd/openrouter.txt")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        last_err = None
        for idx, key in enumerate(self.openrouter_keys):
            try:
                body, _ = self._http_json(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {key}",
                        "Content-Type": "application/json",
                        "HTTP-Referer": "https://github.com/sindhusinha10-cmyk/mp",
                        "X-Title": "MPPSC Book Factory",
                    },
                    payload={
                        "model": model,
                        "messages": messages,
                        "max_tokens": max_tokens,
                    },
                )
                return {
                    "provider": "openrouter",
                    "model": model,
                    "key_slot": idx + 1,
                    "content": body["choices"][0]["message"]["content"],
                }
            except urllib.error.HTTPError as e:
                last_err = f"HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')[:160]}"
                if e.code in (429, 401):
                    continue
                raise RuntimeError(last_err)
        raise RuntimeError(f"All OpenRouter keys failed: {last_err}")

    def call_cline(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if not (model.startswith("cline-free/") or model.endswith("-free")):
            raise ValueError(f"Blocked non-free Cline model '{model}'.")
        if not self.cline_token:
            raise RuntimeError("No active Cline WorkOS token found in ~/.cline/data/settings/providers.json")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        body, _ = self._http_json(
            "https://api.cline.bot/api/v1/chat/completions",
            headers={
                "User-Agent": "Cline/3.0.74",
                "X-CLIENT-TYPE": "cli",
                "X-CLIENT-VERSION": "3.0.74",
                "Authorization": f"Bearer {self.cline_token}",
                "Content-Type": "application/json",
            },
            payload={
                "model": model,
                "messages": messages,
                "max_tokens": max_tokens,
            },
        )
        data = body.get("data", body)
        return {
            "provider": "cline",
            "model": model,
            "content": data["choices"][0]["message"]["content"],
            "cost": data.get("usage", {}).get("cost", 0),
        }

    def call_opencode(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if not (model.endswith("-free") or model == "big-pickle"):
            raise ValueError(f"Blocked non-free OpenCode model '{model}'.")
        if not self.opencode_keys:
            raise RuntimeError("No OpenCode keys found in pat avd/opencode.md")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        last_err = None
        for idx, key in enumerate(self.opencode_keys):
            try:
                body, _ = self._http_json(
                    "https://opencode.ai/inference/openai/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {key}",
                        "Content-Type": "application/json",
                        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                    },
                    payload={
                        "model": model,
                        "messages": messages,
                        "max_tokens": max_tokens,
                    },
                )
                return {
                    "provider": "opencode",
                    "model": model,
                    "key_slot": idx + 1,
                    "content": body["choices"][0]["message"]["content"],
                }
            except urllib.error.HTTPError as e:
                last_err = f"HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')[:160]}"
                if e.code in (429, 401):
                    continue
                raise RuntimeError(last_err)
        raise RuntimeError(f"All OpenCode keys failed: {last_err}")

    def call_gemini(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if model not in GEMINI_FREE_MODELS:
            raise ValueError(f"BLOCKED_UNKNOWN_OR_PAID_COST: Gemini model '{model}' not in free allowlist.")
        if "gemini" in self.auth_failed_routes:
            raise RuntimeError("AUTH_FAILED: Gemini route disabled after auth failure.")
        if not self.gemini_keys:
            raise RuntimeError("No Gemini API keys found in .env.keys or environment")

        payload: dict = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": max_tokens},
        }
        if system:
            payload["systemInstruction"] = {"parts": [{"text": system}]}

        last_err = None
        for idx, key in enumerate(self.gemini_keys):
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
            try:
                body, _, attempts = self._request_with_retries(
                    url,
                    headers={"Content-Type": "application/json"},
                    payload=payload,
                )
                candidates = body.get("candidates", [])
                parts = candidates[0].get("content", {}).get("parts", []) if candidates else []
                text = "".join(p.get("text", "") for p in parts)
                return {
                    "provider": "gemini",
                    "model": model,
                    "key_slot": idx + 1,
                    "attempts": attempts,
                    "content": text,
                    "cost_usd": 0.0,
                }
            except urllib.error.HTTPError as e:
                err_txt = redact_secrets(e.read().decode("utf-8", errors="ignore")[:180])
                last_err = f"HTTP {e.code}: {err_txt}"
                if e.code in (401, 403):
                    continue
                if e.code == 429:
                    continue
                raise RuntimeError(last_err)
        if last_err and ("401" in last_err or "403" in last_err):
            self.auth_failed_routes.add("gemini")
        raise RuntimeError(f"All Gemini keys failed: {last_err}")

    def call_nvidia(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if model not in NVIDIA_FREE_MODELS:
            raise ValueError(f"BLOCKED_UNKNOWN_OR_PAID_COST: NVIDIA model '{model}' not in free allowlist.")
        if "nvidia" in self.auth_failed_routes:
            raise RuntimeError("AUTH_FAILED: NVIDIA route disabled after auth failure.")
        if not self.nvidia_keys:
            raise RuntimeError("No NVIDIA_API_KEY found in .env.keys or environment")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        last_err = None
        for idx, key in enumerate(self.nvidia_keys):
            try:
                body, _, attempts = self._request_with_retries(
                    "https://integrate.api.nvidia.com/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {key}",
                        "Content-Type": "application/json",
                    },
                    payload={"model": model, "messages": messages, "max_tokens": max_tokens},
                )
                msg = body["choices"][0]["message"]
                content = msg.get("content") or msg.get("reasoning_content") or ""
                return {
                    "provider": "nvidia",
                    "model": model,
                    "key_slot": idx + 1,
                    "attempts": attempts,
                    "content": content,
                    "cost_usd": 0.0,
                }
            except urllib.error.HTTPError as e:
                err_txt = redact_secrets(e.read().decode("utf-8", errors="ignore")[:180])
                last_err = f"HTTP {e.code}: {err_txt}"
                if e.code in (401, 403):
                    self.auth_failed_routes.add("nvidia")
                    raise RuntimeError(f"AUTH_FAILED: {last_err}")
                if e.code == 429:
                    continue
                raise RuntimeError(last_err)
        raise RuntimeError(f"All NVIDIA keys failed: {last_err}")

    def call_kilo(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if model not in KILO_FREE_MODELS and not model.endswith(":free"):
            raise ValueError(f"BLOCKED_UNKNOWN_OR_PAID_COST: Kilo model '{model}' not in free allowlist.")
        if "kilo" in self.auth_failed_routes:
            raise RuntimeError("AUTH_FAILED: Kilo route disabled after auth failure.")
        if not self.kilo_tokens:
            raise RuntimeError("No KILO_TOKEN found in .env.keys or environment")

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        last_err = None
        for idx, tok in enumerate(self.kilo_tokens):
            try:
                body, _, attempts = self._request_with_retries(
                    "https://api.kilo.ai/api/gateway/chat/completions",
                    headers={
                        "Authorization": f"Bearer {tok}",
                        "Content-Type": "application/json",
                    },
                    payload={"model": model, "messages": messages, "max_tokens": max_tokens},
                )
                msg = body["choices"][0]["message"]
                content = msg.get("content") or msg.get("reasoning_content") or msg.get("reasoning") or ""
                return {
                    "provider": "kilo",
                    "model": model,
                    "key_slot": idx + 1,
                    "attempts": attempts,
                    "content": content,
                    "cost_usd": 0.0,
                }
            except urllib.error.HTTPError as e:
                err_txt = redact_secrets(e.read().decode("utf-8", errors="ignore")[:180])
                last_err = f"HTTP {e.code}: {err_txt}"
                if e.code in (401, 403):
                    self.auth_failed_routes.add("kilo")
                    raise RuntimeError(f"AUTH_FAILED: {last_err}")
                raise RuntimeError(last_err)
        raise RuntimeError(f"All Kilo tokens failed: {last_err}")

    def validate_structured_output(
        self,
        content: str,
        expect_json: bool = False,
        required_keys: list[str] | None = None,
    ) -> dict | None:
        if not expect_json and not required_keys:
            return None
        text = content.strip()
        if text.startswith("```"):
            text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.DOTALL).strip()
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as e:
            raise ValueError(f"STRUCTURED_OUTPUT_INVALID_JSON: {e}")
        if required_keys:
            if not isinstance(parsed, dict):
                raise ValueError("STRUCTURED_OUTPUT_NOT_OBJECT: expected JSON object")
            missing = [k for k in required_keys if k not in parsed or parsed[k] in (None, "", [])]
            if missing:
                raise ValueError(f"STRUCTURED_OUTPUT_MISSING_KEYS: {missing}")
        return parsed

    def call_by_provider(
        self,
        provider: str,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
        data_class: str = "internal",
    ) -> dict:
        allowed = DATA_CLASS_ALLOWED_PROVIDERS.get(data_class, set())
        if provider not in allowed:
            raise PermissionError(
                f"DATA_RESTRICTION_BLOCKED: provider '{provider}' is not permitted for data_class='{data_class}'"
            )
        if provider == "coarena":
            return self.call_coarena(model, prompt, system, max_tokens)
        if provider == "cloudflare":
            return self.call_cloudflare_text(model, prompt, system, max_tokens)
        if provider == "openrouter":
            return self.call_openrouter(model, prompt, system, max_tokens)
        if provider == "cline":
            return self.call_cline(model, prompt, system, max_tokens)
        if provider == "opencode":
            return self.call_opencode(model, prompt, system, max_tokens)
        if provider == "gemini":
            return self.call_gemini(model, prompt, system, max_tokens)
        if provider == "nvidia":
            return self.call_nvidia(model, prompt, system, max_tokens)
        if provider == "kilo":
            return self.call_kilo(model, prompt, system, max_tokens)
        raise ValueError(f"Unknown or disallowed provider: {provider}")

    def _resolve_checkpoint_path(self, job_id: str) -> pathlib.Path:
        if not re.fullmatch(r"[A-Za-z0-9._-]+", job_id) or ".." in job_id:
            raise ValueError(f"INVALID_JOB_ID: '{job_id}' contains disallowed characters or path traversal.")
        ckpt_dir = self.checkpoint_dir.resolve()
        target = (ckpt_dir / f"{job_id}.json").resolve()
        if not target.is_relative_to(ckpt_dir):
            raise ValueError(f"INVALID_JOB_ID: '{job_id}' escapes checkpoint directory.")
        return target

    def _request_fingerprint(
        self,
        role: str,
        prompt: str,
        system: str | None,
        data_class: str,
        expect_json: bool,
        required_keys: list[str] | None,
    ) -> str:
        payload = json.dumps(
            {
                "role": role,
                "prompt": prompt,
                "system": system or "",
                "data_class": data_class,
                "expect_json": expect_json,
                "required_keys": required_keys or [],
            },
            sort_keys=True,
            ensure_ascii=False,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def call_role(
        self,
        role: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
        data_class: str = "internal",
        job_id: str | None = None,
        force: bool = False,
        expect_json: bool = False,
        required_keys: list[str] | None = None,
    ) -> dict:
        if role not in ROLE_ROUTES:
            raise ValueError(f"Unknown role '{role}'. Choose from: {sorted(ROLE_ROUTES)}")
        allowed = DATA_CLASS_ALLOWED_PROVIDERS.get(data_class, set())
        req_fp = self._request_fingerprint(role, prompt, system, data_class, expect_json, required_keys)
        ckpt_path = self._resolve_checkpoint_path(job_id) if job_id else None

        if ckpt_path and not force and ckpt_path.exists():
            cached = json.loads(ckpt_path.read_text(encoding="utf-8"))
            if cached.get("request_fingerprint") == req_fp and cached.get("provider") in allowed:
                content_str = str(cached.get("content", "")).strip()
                if content_str:
                    self.validate_structured_output(
                        content_str, expect_json=expect_json, required_keys=required_keys
                    )
                    cached["deduplicated"] = True
                    return cached

        errors = []
        for provider, model in ROLE_ROUTES[role]:
            if provider not in allowed:
                errors.append(f"{provider}/{model}: skipped by data_class={data_class}")
                continue
            if provider in self.auth_failed_routes:
                errors.append(f"{provider}/{model}: skipped (AUTH_FAILED)")
                continue
            try:
                res = self.call_by_provider(
                    provider, model, prompt, system, max_tokens, data_class=data_class
                )
                content_str = str(res.get("content", "")).strip()
                if not content_str:
                    raise ValueError("EMPTY_MODEL_OUTPUT: provider returned empty content")
                parsed = self.validate_structured_output(
                    content_str, expect_json=expect_json, required_keys=required_keys
                )
                if parsed is not None:
                    res["parsed_json"] = parsed
                res["request_fingerprint"] = req_fp
                self._log_run(
                    job_id=job_id,
                    task=role,
                    provider=provider,
                    model=model,
                    attempt=res.get("attempts", 1),
                    status="OK",
                    prompt=prompt,
                    output=content_str,
                    cost_usd=res.get("cost_usd", 0.0),
                )
                if ckpt_path:
                    self.checkpoint_dir.mkdir(parents=True, exist_ok=True)
                    ckpt_path.write_text(
                        json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8"
                    )
                return res
            except Exception as e:
                err_msg = redact_secrets(str(e))
                self._log_run(
                    job_id=job_id,
                    task=role,
                    provider=provider,
                    model=model,
                    attempt=1,
                    status="FAILED",
                    prompt=prompt,
                    cost_usd=0.0,
                    error=err_msg,
                )
                errors.append(f"{provider}/{model}: {err_msg}")
        raise RuntimeError("FREE_CAPACITY_UNAVAILABLE: " + " | ".join(errors))

    def translate_hindi(
        self, text: str, src: str = "eng_Latn", tgt: str = "hin_Deva"
    ) -> dict:
        model = CLOUDFLARE_FREE_SPECIALIST_MODELS["translate"]
        for acc, tok in self.cf_pairs:
            url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{model}"
            try:
                body, headers = self._http_json(
                    url,
                    headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                    payload={"text": text, "source_lang": src, "target_lang": tgt},
                )
                return {
                    "provider": "cloudflare",
                    "model": model,
                    "translation": body["result"]["translations"][0],
                    "neurons_used": headers.get("cf-ai-neurons"),
                }
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    continue
                raise
        raise RuntimeError("No Cloudflare Workers AI account available for translation.")

    def embed(self, text: str) -> dict:
        model = CLOUDFLARE_FREE_SPECIALIST_MODELS["embed"]
        for acc, tok in self.cf_pairs:
            url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{model}"
            try:
                body, headers = self._http_json(
                    url,
                    headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                    payload={"text": text},
                )
                vec = body["result"]["data"][0]
                return {
                    "provider": "cloudflare",
                    "model": model,
                    "dimensions": len(vec),
                    "vector": vec,
                    "neurons_used": headers.get("cf-ai-neurons"),
                }
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    continue
                raise
        raise RuntimeError("No Cloudflare Workers AI account available for embeddings.")

    def generate_image(self, prompt: str, out_path: pathlib.Path) -> dict:
        model = CLOUDFLARE_FREE_SPECIALIST_MODELS["image"]
        for acc, tok in self.cf_pairs:
            url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{model}"
            try:
                body, headers = self._http_json(
                    url,
                    headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                    payload={"prompt": prompt},
                    timeout=60,
                )
                img_b64 = body["result"]["image"]
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(base64.b64decode(img_b64))
                return {
                    "provider": "cloudflare",
                    "model": model,
                    "saved_to": str(out_path),
                    "bytes": out_path.stat().st_size,
                    "neurons_used": headers.get("cf-ai-neurons"),
                }
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    continue
                raise
        raise RuntimeError("No Cloudflare Workers AI account available for image generation.")

    def check_limits(self) -> dict:
        report: dict = {
            "pat_dir": str(self.pat_dir),
            "env_keys_present": self.env_keys_path.exists(),
            "loaded_counts": {
                "coarena_keys": len(self.coarena_keys),
                "cloudflare_accounts": len(self.cf_pairs),
                "openrouter_keys": len(self.openrouter_keys),
                "opencode_keys": len(self.opencode_keys),
                "gemini_keys": len(self.gemini_keys),
                "nvidia_keys": len(self.nvidia_keys),
                "kilo_tokens": len(self.kilo_tokens),
                "cline_session": bool(self.cline_token),
            },
            "coarena_limits": [],
            "openrouter_keys": [],
        }
        for i, key in enumerate(self.coarena_keys):
            try:
                body, _ = self._http_json(
                    "https://coarena.ai/api/v1/limits",
                    headers={"Authorization": f"Bearer {key}", "User-Agent": "Mozilla/5.0"},
                )
                d = body.get("data", {})
                t = d.get("today", {})
                report["coarena_limits"].append(
                    {
                        "slot": i + 1,
                        "key_masked": mask_key(key),
                        "plan": d.get("plan"),
                        "usd_per_day": d.get("usd_per_day"),
                        "used_usd": t.get("used_usd"),
                        "left_usd": t.get("left_usd"),
                        "rpm": d.get("requests_per_minute_key"),
                    }
                )
            except Exception as e:
                report["coarena_limits"].append({"slot": i + 1, "error": str(e)})

        for i, key in enumerate(self.openrouter_keys):
            try:
                body, _ = self._http_json(
                    "https://openrouter.ai/api/v1/auth/key",
                    headers={"Authorization": f"Bearer {key}"},
                )
                d = body.get("data", {})
                report["openrouter_keys"].append(
                    {
                        "slot": i + 1,
                        "key_masked": mask_key(key),
                        "limit": d.get("limit"),
                        "usage": d.get("usage"),
                    }
                )
            except Exception as e:
                report["openrouter_keys"].append({"slot": i + 1, "error": str(e)})

        return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Zero-cost multi-provider model router for MPPSC Book Factory sub-agents."
    )
    parser.add_argument("--pat-dir", help="Path to local pat avd folder (outside git).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("limits", help="Check live Coarena/OpenRouter quotas without exposing secrets.")

    p_chat = sub.add_parser("chat", help="Run a text/code/audit prompt on a free route.")
    p_chat.add_argument("--role", choices=sorted(ROLE_ROUTES.keys()), help="Sub-agent role chain.")
    p_chat.add_argument(
        "--provider",
        choices=["coarena", "cloudflare", "openrouter", "cline", "opencode", "gemini", "nvidia", "kilo"],
        help="Explicit provider.",
    )
    p_chat.add_argument("--model", help="Explicit model ID (requires --provider).")
    p_chat.add_argument("--system", help="Optional system prompt.")
    p_chat.add_argument("--prompt", help="Prompt text.")
    p_chat.add_argument("--prompt-file", help="Path to UTF-8 text file containing prompt.")
    p_chat.add_argument("--max-tokens", type=int, default=2048)
    p_chat.add_argument("--data-class", choices=["public", "internal", "restricted_source"], default="internal")
    p_chat.add_argument("--job-id", help="Optional idempotent job ID for checkpointing.")
    p_chat.add_argument("--force", action="store_true", help="Bypass checkpoint cache for job-id.")
    p_chat.add_argument("--expect-json", action="store_true", help="Validate response as JSON.")
    p_chat.add_argument("--required-keys", nargs="*", help="Required JSON keys.")

    p_tr = sub.add_parser("translate", help="Translate between English and Hindi via Cloudflare IndicTrans2.")
    p_tr.add_argument("--text", required=True)
    p_tr.add_argument("--src", default="eng_Latn")
    p_tr.add_argument("--tgt", default="hin_Deva")

    p_em = sub.add_parser("embed", help="Generate 1024-dim BGE-M3 RAG embeddings via Cloudflare.")
    p_em.add_argument("--text", required=True)
    p_em.add_argument("--preview-only", action="store_true", help="Print dimension only, not full vector.")

    p_img = sub.add_parser("image", help="Generate zero-text scene plate via Cloudflare Flux 1 Schnell.")
    p_img.add_argument("--prompt", required=True)
    p_img.add_argument("--out", required=True)

    args = parser.parse_args()
    router = FreeModelRouter(pathlib.Path(args.pat_dir) if args.pat_dir else None)

    if args.cmd == "limits":
        print(json.dumps(router.check_limits(), indent=2))
        return 0

    if args.cmd == "chat":
        prompt_text = args.prompt
        if args.prompt_file:
            prompt_text = pathlib.Path(args.prompt_file).read_text(encoding="utf-8")
        if not prompt_text:
            raise SystemExit("Provide --prompt or --prompt-file")
        if args.provider:
            if not args.model:
                raise SystemExit("--model is required when --provider is specified")
            res = router.call_by_provider(
                args.provider,
                args.model,
                prompt_text,
                args.system,
                args.max_tokens,
                data_class=args.data_class,
            )
            parsed = router.validate_structured_output(
                res.get("content", ""),
                expect_json=args.expect_json,
                required_keys=args.required_keys,
            )
            if parsed is not None:
                res["parsed_json"] = parsed
        elif args.role:
            res = router.call_role(
                args.role,
                prompt_text,
                args.system,
                args.max_tokens,
                data_class=args.data_class,
                job_id=args.job_id,
                force=args.force,
                expect_json=args.expect_json,
                required_keys=args.required_keys,
            )
        else:
            raise SystemExit("Provide either --role or (--provider and --model)")
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "translate":
        res = router.translate_hindi(args.text, args.src, args.tgt)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "embed":
        res = router.embed(args.text)
        if args.preview_only:
            res = {k: v for k, v in res.items() if k != "vector"}
        print(json.dumps(res, indent=2))
        return 0

    if args.cmd == "image":
        res = router.generate_image(args.prompt, pathlib.Path(args.out))
        print(json.dumps(res, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
