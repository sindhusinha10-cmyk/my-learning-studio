"""
tools/update_kilo_free_models.py

Takes the downloaded Kilo config template (~/Downloads/kilo (1).jsonc) exactly,
and appends RunCrate, OpenRouter, Coarena, Cloudflare, and Opencode providers.
Does NOT explicitly define or override 'kilo', keeping Kilo's built-in platform
provider active and unhindered.
Synchronizes strictly to:
  1. Workspace: .kilo/kilo.jsonc
  2. Global: ~/.config/kilo/kilo.jsonc
"""

import json
import os
import urllib.request
import subprocess

DOWNLOADS_DIR = os.path.join(os.environ.get("USERPROFILE", r"C:\Users\AkshatSinha"), "Downloads")
PAT_DIR = r"C:\Users\AkshatSinha\Documents\avd\pat avd"
WORKSPACE_DIR = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd"
USER_HOME = os.environ.get("USERPROFILE", r"C:\Users\AkshatSinha")

TARGET_PATHS = [
    os.path.join(WORKSPACE_DIR, ".kilo", "kilo.jsonc"),
    os.path.join(USER_HOME, ".config", "kilo", "kilo.jsonc"),
]

def read_key(filename):
    path = os.path.join(PAT_DIR, filename)
    if os.path.exists(path):
        lines = [l.strip() for l in open(path, encoding="utf-8").readlines() if l.strip()]
        for line in lines:
            if not line.startswith("#"):
                return line
    return None

def fetch_openrouter_free():
    models = {}
    try:
        req = urllib.request.Request("https://openrouter.ai/api/v1/models")
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            if m.get("pricing", {}).get("prompt") == "0" or mid.endswith(":free"):
                models[mid] = {"name": f"{mid} (Free)"}
    except Exception as e:
        print(f"OpenRouter discovery warning: {e}")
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

def fetch_runcrate_models(key):
    models = {}
    try:
        url = "https://api.runcrate.ai/v1/models"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            if mid:
                models[mid] = {"name": mid}
    except Exception as e:
        print(f"RunCrate discovery warning: {e}")
    return models

def get_opencode_free_models():
    return {
        "deepseek-v4.1-flash-free": {"name": "deepseek-v4.1-flash-free"},
        "qwen3.5-coder-free": {"name": "qwen3.5-coder-free"},
        "gpt-5o-mini-free": {"name": "gpt-5o-mini-free"},
        "flint-40b-free": {"name": "flint-40b-free"},
        "big-pickle": {"name": "big-pickle"},
        "beam-free": {"name": "beam-free"},
        "hy4-flash-free": {"name": "hy4-flash-free"},
        "iceman-free": {"name": "iceman-free"},
        "inkling-2-small-free": {"name": "inkling-2-small-free"},
        "jev-1.13-free": {"name": "jev-1.13-free"},
        "longcat-2.5-free": {"name": "longcat-2.5-free"},
        "mimo-v2.6-flash-free": {"name": "mimo-v2.6-flash-free"},
        "nemotron-3.5-lightning-free": {"name": "nemotron-3.5-lightning-free"},
        "nemotron-3.5-super-vl-free": {"name": "nemotron-3.5-super-vl-free"}
    }

def main():
    # 1. Load exact template from ~/Downloads/kilo (1).jsonc
    dl_template_path = os.path.join(DOWNLOADS_DIR, "kilo (1).jsonc")
    if not os.path.exists(dl_template_path):
        dl_template_path = os.path.join(DOWNLOADS_DIR, "kilo.jsonc")
    with open(dl_template_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    # 2. Prepare keys
    coarena_key = read_key("corena.txt")
    openrouter_key = read_key("openrouter.txt")
    runcrate_key = read_key("runcrate.txt")
    cf_account = "201d094215c32c2ea61a4269d09bd16a"
    cf_token = "cfat_sIbKINKlYsJ6LeaMFULy6txgpWygGLJLIYMo9759a608f09b"

    # 3. Fetch model catalogs
    openrouter_models = fetch_openrouter_free()
    coarena_models = fetch_coarena_free(coarena_key) if coarena_key else {}
    cf_models = fetch_cloudflare_models(cf_account, cf_token)
    runcrate_models = fetch_runcrate_models(runcrate_key) if runcrate_key else {}
    opencode_models = get_opencode_free_models()

    # 4. Append additional providers
    if runcrate_key:
        config["provider"]["runcrate"] = {
            "name": "runcrate",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": "https://api.runcrate.ai/v1",
                "headers": {
                    "Authorization": f"Bearer {runcrate_key}"
                }
            },
            "models": runcrate_models
        }

    config["provider"]["openrouter"] = {
        "name": "openrouter",
        "npm": "@ai-sdk/openai-compatible",
        "options": {
            "baseURL": "https://openrouter.ai/api/v1",
            "headers": {
                "Authorization": f"Bearer {openrouter_key}"
            } if openrouter_key else {}
        },
        "models": openrouter_models
    }

    if coarena_key:
        config["provider"]["coarena"] = {
            "name": "coarena",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": "https://coarena.ai/api/v1",
                "headers": {
                    "Authorization": f"Bearer {coarena_key}"
                }
            },
            "models": coarena_models
        }

    config["provider"]["cloudflare"] = {
        "name": "cloudflare",
        "npm": "@ai-sdk/openai-compatible",
        "options": {
            "baseURL": f"https://api.cloudflare.com/client/v4/accounts/{cf_account}/ai/v1",
            "headers": {
                "Authorization": f"Bearer {cf_token}"
            }
        },
        "models": cf_models
    }

    config["provider"]["opencode"] = {
        "name": "opencode",
        "npm": "@ai-sdk/openai-compatible",
        "options": {
            "baseURL": "https://opencode.ai/inference/openai/v1"
        },
        "models": opencode_models
    }

    # Clean empty headers
    for p in config["provider"]:
        if "headers" in config["provider"][p].get("options", {}) and not config["provider"][p]["options"]["headers"]:
            del config["provider"][p]["options"]["headers"]

    # 5. Write to target locations
    for target in TARGET_PATHS:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)
        print(f"Synced configuration to {target}")

    cli_exe = r"c:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe"
    if os.path.exists(cli_exe):
        res = subprocess.run([cli_exe, "config", "check"], capture_output=True, text=True)
        print("Kilo CLI config check:", res.stdout.strip() or res.stderr.strip())

if __name__ == "__main__":
    main()
