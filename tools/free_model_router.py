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
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

DEFAULT_PAT_DIR = pathlib.Path(r"C:\Users\AkshatSinha\Documents\avd\pat avd")

# Strict zero-cost allowlists (no paid spillover)
COARENA_FREE_MODELS = {
    "deepseek-v4-1-flash-1017",
    "gemini-3-8-flash",
    "gpt-6-luna",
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
}


def mask_key(k: str) -> str:
    if not k or len(k) < 10:
        return "***"
    return f"{k[:6]}...{k[-4:]}"


class FreeModelRouter:
    def __init__(self, pat_dir: pathlib.Path | None = None):
        env_dir = os.environ.get("PAT_AVD_DIR")
        self.pat_dir = pathlib.Path(pat_dir or env_dir or DEFAULT_PAT_DIR)
        self.coarena_keys: list[str] = []
        self.cf_pairs: list[tuple[str, str]] = []
        self.openrouter_keys: list[str] = []
        self.opencode_keys: list[str] = []
        self.cline_token: str | None = None
        self._load_credentials()

    def _read_text(self, filename: str) -> str:
        p = self.pat_dir / filename
        if p.exists():
            return p.read_text(encoding="utf-8", errors="ignore")
        return ""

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
        cline_cfg = pathlib.Path.home() / ".cline" / "data" / "settings" / "providers.json"
        if cline_cfg.exists():
            try:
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
        if ":free" not in model and model != "openrouter/free":
            raise ValueError(
                f"Blocked non-free OpenRouter model '{model}'. Must include ':free' suffix."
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

    def call_by_provider(
        self,
        provider: str,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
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
        raise ValueError(f"Unknown or disallowed provider: {provider}")

    def call_role(
        self,
        role: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 1024,
    ) -> dict:
        if role not in ROLE_ROUTES:
            raise ValueError(f"Unknown role '{role}'. Choose from: {sorted(ROLE_ROUTES)}")
        errors = []
        for provider, model in ROLE_ROUTES[role]:
            try:
                return self.call_by_provider(provider, model, prompt, system, max_tokens)
            except Exception as e:
                errors.append(f"{provider}/{model}: {e}")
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
            "loaded_counts": {
                "coarena_keys": len(self.coarena_keys),
                "cloudflare_accounts": len(self.cf_pairs),
                "openrouter_keys": len(self.openrouter_keys),
                "opencode_keys": len(self.opencode_keys),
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
        choices=["coarena", "cloudflare", "openrouter", "cline", "opencode"],
        help="Explicit provider.",
    )
    p_chat.add_argument("--model", help="Explicit model ID (requires --provider).")
    p_chat.add_argument("--system", help="Optional system prompt.")
    p_chat.add_argument("--prompt", help="Prompt text.")
    p_chat.add_argument("--prompt-file", help="Path to UTF-8 text file containing prompt.")
    p_chat.add_argument("--max-tokens", type=int, default=2048)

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
                args.provider, args.model, prompt_text, args.system, args.max_tokens
            )
        elif args.role:
            res = router.call_role(args.role, prompt_text, args.system, args.max_tokens)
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
