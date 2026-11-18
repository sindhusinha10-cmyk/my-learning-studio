"""
tools/update_kilo_free_models.py

Auto-discovers live $0.00 free models across all available providers and
updates kilo.json dynamically so that no manual model renaming is required
when providers rotate or release new free models.
"""

import json
import os
import re
import urllib.request

PAT_DIR = r"C:\Users\AkshatSinha\Documents\avd\pat avd"
TARGET_PATHS = [
    r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\kilo.json",
    r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\.kilo\kilo.jsonc",
    r"C:\Users\AkshatSinha\.config\kilo\kilo.jsonc",
    r"C:\Users\AkshatSinha\.config\kilo\kilo.json",
    r"C:\Users\AkshatSinha\.kilo\kilo.jsonc",
    r"C:\Users\AkshatSinha\.kilo\kilo.json",
]

def read_key(filename):
    path = os.path.join(PAT_DIR, filename)
    if os.path.exists(path):
        lines = [l.strip() for l in open(path, encoding="utf-8").readlines() if l.strip()]
        for line in lines:
            if not line.startswith("#"):
                return line
    return None

def fetch_openrouter_free(key):
    models = {}
    try:
        req = urllib.request.Request("https://openrouter.ai/api/v1/models")
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            # Check for free pricing or explicit free slug
            if m.get("pricing", {}).get("prompt") == "0" or mid.endswith(":free"):
                models[mid] = {"name": f"{mid} (Free)"}
    except Exception as e:
        print(f"OpenRouter discovery warning: {e}")
    # Always guarantee openrouter/free meta-router
    if "openrouter/free" not in models:
        models["openrouter/free"] = {"name": "OpenRouter Auto-Free Router"}
    return models

def fetch_coarena_free(key):
    models = {}
    try:
        req = urllib.request.Request("https://coarena.ai/api/v1/models", headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            models[mid] = {"name": f"{mid} (Free Tier $1/day)"}
    except Exception as e:
        print(f"Coarena discovery warning: {e}")
    return models

def fetch_cloudflare_models(account_id, token):
    models = {}
    try:
        url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/models/search"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get("result", [])
        for m in data:
            mid = m.get("name", "")
            if mid:
                models[mid] = {"name": f"{mid} (Free 10k Neurons/day)"}
    except Exception as e:
        print(f"Cloudflare discovery warning: {e}")
    return models

def main():
    print("Starting automated free model discovery for Kilo...")
    
    coarena_key = read_key("corena.txt")
    openrouter_key = read_key("openrouter.txt")
    cf_account = "201d094215c32c2ea61a4269d09bd16a"
    cf_token = "cfat_sIbKINKlYsJ6LeaMFULy6txgpWygGLJLIYMo9759a608f09b"
    
    openrouter_models = fetch_openrouter_free(openrouter_key)
    coarena_models = fetch_coarena_free(coarena_key)
    cf_models = fetch_cloudflare_models(cf_account, cf_token)
    
    print(f"Discovered: {len(openrouter_models)} OpenRouter free models, {len(coarena_models)} Coarena models, {len(cf_models)} Cloudflare models.")
    
    kilo_config = {
        "$schema": "https://app.kilo.ai/config.json",
        "provider": {
            "openrouter": {
                "type": "openai",
                "options": {
                    "apiKey": openrouter_key or "",
                    "baseURL": "https://openrouter.ai/api/v1"
                },
                "models": openrouter_models
            },
            "coarena": {
                "type": "openai",
                "options": {
                    "apiKey": coarena_key or "",
                    "baseURL": "https://coarena.ai/api/v1"
                },
                "models": coarena_models
            },
            "cloudflare": {
                "type": "openai",
                "options": {
                    "apiKey": cf_token,
                    "baseURL": f"https://api.cloudflare.com/client/v4/accounts/{cf_account}/ai/v1"
                },
                "models": cf_models
            },
            "opencode": {
                "type": "openai",
                "options": {
                    "baseURL": "https://opencode.ai/inference/openai/v1"
                },
                "models": {
                    "deepseek-v4.1-flash-free": {"name": "deepseek-v4.1-flash-free"},
                    "qwen3.5-coder-free": {"name": "qwen3.5-coder-free"},
                    "gpt-5o-mini-free": {"name": "gpt-5o-mini-free"},
                    "flint-40b-free": {"name": "flint-40b-free"},
                    "big-pickle": {"name": "big-pickle"}
                }
            }
        },
        "enabled_providers": ["openrouter", "coarena", "cloudflare", "opencode"],
        # Meta-router automatically selects whichever free model is currently active:
        "model": "openrouter/openrouter/free",
        "small_model": "coarena/deepseek-v4-1-flash-1017"
    }
    
    for target in TARGET_PATHS:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            json.dump(kilo_config, f, indent=2)
        print(f"Synced configuration to {target}")

if __name__ == "__main__":
    main()
