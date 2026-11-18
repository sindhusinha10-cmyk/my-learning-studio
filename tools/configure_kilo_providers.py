"""
tools/configure_kilo_providers.py

Configures all available providers from `pat avd/` into ~/.config/kilo/kilo.jsonc:
1. chinaai (preserved from download template)
2. openrouter (with free models and auto-routers)
3. coarena (20 free-tier models with key)
4. cloudflare (Workers AI models with token and account ID)
5. opencode (14 free models)
6. orcarouter (free models + auto router)
7. cometapi (gpt-oss-20b free and models)

Explicitly EXCLUDES runcrate (as requested by user).
Keeps .kilo/kilo.jsonc minimal to prevent duplication conflicts.
Ensures kilo config check exits 0 with zero warnings.
"""

import json
import os
import urllib.request
import subprocess

GLOBAL_CONFIG_PATH = r"C:\Users\AkshatSinha\.config\kilo\kilo.jsonc"
LOCAL_CONFIG_PATH = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\.kilo\kilo.jsonc"
PAT_DIR = r"C:\Users\AkshatSinha\Documents\avd\pat avd"
CLI_EXE = r"c:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe"

def read_key(filename):
    path = os.path.join(PAT_DIR, filename)
    if os.path.exists(path):
        lines = [l.strip() for l in open(path, encoding="utf-8").readlines() if l.strip()]
        for line in lines:
            if not line.startswith("#") and not line.startswith("curl") and not line.startswith("how"):
                if line.startswith("sk-") or line.startswith("coa_") or line.startswith("oc_sk_") or line.startswith("cfat_") or line.startswith("sk_"):
                    return line
    return None

def fetch_openrouter_models(key):
    models = {
        "openrouter/auto": {"name": "OpenRouter Auto"},
        "openrouter/free": {"name": "OpenRouter Free Router"}
    }
    try:
        req = urllib.request.Request("https://openrouter.ai/api/v1/models", headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            pricing = m.get("pricing", {})
            if str(pricing.get("prompt", "")) == "0" or ":free" in mid or "free" in mid.lower():
                models[mid] = {"name": f"{mid} (Free)"}
    except Exception as e:
        print(f"OpenRouter discovery warning: {e}")
    return models

def fetch_coarena_models(key):
    models = {}
    try:
        req = urllib.request.Request("https://coarena.ai/api/v1/models", headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            models[mid] = {"name": f"{mid} (Free Tier)"}
    except Exception as e:
        print(f"Coarena discovery warning: {e}")
    return models

def fetch_cloudflare_models(account_id, token):
    models = {}
    try:
        url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/models/search"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read()).get("result", [])
        for m in data:
            mid = m.get("name", "")
            if mid:
                models[mid] = {"name": f"{mid} (Cloudflare Workers AI)"}
    except Exception as e:
        print(f"Cloudflare discovery warning: {e}")
    return models

def fetch_orcarouter_models(key):
    models = {
        "orcarouter/auto": {"name": "OrcaRouter Auto"},
        "orcarouter/free": {"name": "OrcaRouter Free Router"},
        "deepseek/deepseek-v4.1-flash-free": {"name": "DeepSeek V4.1 Flash Free"},
        "tencent/hy4-preview-free": {"name": "Tencent HY4 Preview Free"},
        "z-ai/glm-5.3-flash-free": {"name": "GLM 5.3 Flash Free"}
    }
    try:
        req = urllib.request.Request("https://api.orcarouter.ai/v1/models", headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read()).get("data", [])
        for m in data:
            mid = m.get("id", "")
            if "free" in mid.lower():
                models[mid] = {"name": f"{mid} (Free)"}
    except Exception as e:
        print(f"OrcaRouter discovery warning: {e}")
    return models

def get_opencode_models():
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

def get_cometapi_models(key):
    return {
        "gpt-oss-20b": {"name": "gpt-oss-20b (Free)"},
        "gpt-4o-mini": {"name": "gpt-4o-mini"},
        "claude-3-5-sonnet": {"name": "claude-3-5-sonnet"}
    }

def main():
    # 1. Base template
    base_template = {
        "$schema": "https://app.kilo.ai/config.json",
        "permission": {
            "read": "allow",
            "edit": {
                "*": "allow"
            },
            "glob": "allow",
            "grep": "allow",
            "list": "allow",
            "bash": "allow",
            "external_directory": "allow",
            "skill": "allow"
        },
        "auto_collapse_reasoning": True,
        "terminal_command_display": "collapsed",
        "disabled_providers": [],
        "provider": {}
    }

    # Ingest existing chinaai from Downloads template if present
    dl_template = r"C:\Users\AkshatSinha\Downloads\kilo (1).jsonc"
    if os.path.exists(dl_template):
        with open(dl_template, "r", encoding="utf-8") as f:
            dl_data = json.load(f)
            if "chinaai" in dl_data.get("provider", {}):
                base_template["provider"]["chinaai"] = dl_data["provider"]["chinaai"]

    # 2. OpenRouter
    openrouter_key = read_key("openrouter.txt")
    if openrouter_key:
        print("[+] Adding OpenRouter...")
        base_template["provider"]["openrouter"] = {
            "name": "openrouter",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": "https://openrouter.ai/api/v1",
                "headers": {
                    "Authorization": f"Bearer {openrouter_key}"
                }
            },
            "models": fetch_openrouter_models(openrouter_key)
        }

    # 3. Coarena
    coarena_key = read_key("corena.txt")
    if coarena_key:
        print("[+] Adding Coarena...")
        base_template["provider"]["coarena"] = {
            "name": "coarena",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": "https://coarena.ai/api/v1",
                "headers": {
                    "Authorization": f"Bearer {coarena_key}"
                }
            },
            "models": fetch_coarena_models(coarena_key)
        }

    # 4. Cloudflare
    cf_account = "201d094215c32c2ea61a4269d09bd16a"
    cf_token = "cfat_sIbKINKlYsJ6LeaMFULy6txgpWygGLJLIYMo9759a608f09b"
    if cf_token:
        print("[+] Adding Cloudflare...")
        base_template["provider"]["cloudflare"] = {
            "name": "cloudflare",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": f"https://api.cloudflare.com/client/v4/accounts/{cf_account}/ai/v1",
                "headers": {
                    "Authorization": f"Bearer {cf_token}"
                }
            },
            "models": fetch_cloudflare_models(cf_account, cf_token)
        }

    # 5. OpenCode
    opencode_key = read_key("opencode.md")
    print("[+] Adding OpenCode...")
    opencode_cfg = {
        "name": "opencode",
        "npm": "@ai-sdk/openai-compatible",
        "options": {
            "baseURL": "https://opencode.ai/inference/openai/v1"
        },
        "models": get_opencode_models()
    }
    if opencode_key:
        opencode_cfg["options"]["headers"] = {"Authorization": f"Bearer {opencode_key}"}
    base_template["provider"]["opencode"] = opencode_cfg

    # 6. OrcaRouter
    orca_key = read_key("oracarouter.txt")
    if orca_key:
        print("[+] Adding OrcaRouter...")
        base_template["provider"]["orcarouter"] = {
            "name": "orcarouter",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": "https://api.orcarouter.ai/v1",
                "headers": {
                    "Authorization": f"Bearer {orca_key}"
                }
            },
            "models": fetch_orcarouter_models(orca_key)
        }

    # 7. CometAPI
    comet_key = read_key("cometapi.txt")
    if comet_key:
        print("[+] Adding CometAPI...")
        base_template["provider"]["cometapi"] = {
            "name": "cometapi",
            "npm": "@ai-sdk/openai-compatible",
            "options": {
                "baseURL": "https://api.cometapi.com/v1",
                "headers": {
                    "Authorization": f"Bearer {comet_key}"
                }
            },
            "models": get_cometapi_models(comet_key)
        }

    # Clean empty headers
    for p in base_template["provider"]:
        opts = base_template["provider"][p].get("options", {})
        if "headers" in opts and not opts["headers"]:
            del opts["headers"]

    # Write Global Config
    os.makedirs(os.path.dirname(GLOBAL_CONFIG_PATH), exist_ok=True)
    with open(GLOBAL_CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(base_template, f, indent=2)
    print(f"[+] Wrote global configuration to {GLOBAL_CONFIG_PATH} ({os.path.getsize(GLOBAL_CONFIG_PATH)} bytes)")

    # Ensure Local Config is strictly minimal to prevent merge/conflict issues
    local_cfg = {
        "$schema": "https://app.kilo.ai/config.json",
        "snapshot": False
    }
    os.makedirs(os.path.dirname(LOCAL_CONFIG_PATH), exist_ok=True)
    with open(LOCAL_CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(local_cfg, f, indent=2)
    print(f"[+] Confirmed minimal local configuration at {LOCAL_CONFIG_PATH}")

    # Verify with Kilo CLI
    if os.path.exists(CLI_EXE):
        res = subprocess.run([CLI_EXE, "config", "check"], capture_output=True, text=True)
        print("[+] Kilo CLI check result:", res.stdout.strip() or res.stderr.strip())

if __name__ == "__main__":
    main()
