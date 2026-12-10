"""
Free Model Availability Tester v3
Reads API keys from pat avd folder and tests against live endpoints.
"""

import json
import os
import re
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

PAT_DIR = Path("C:/Users/AkshatSinha/Documents/avd/pat avd")
RESULTS_FILE = Path("C:/Users/AkshatSinha/Documents/avd/mppsc avd/mppsc new nov/runtime/free_model_test_results.json")

KEY_FILES = {
    'cline': 'cline.txt',
    'cloudflare': 'cloudfare.txt',
    'cometapi': 'cometapi.txt',
    'coarena': 'corena.txt',
    'deepai': 'deepai.txt',
    'groq': 'others.txt',
    'openrouter': 'openrouter.txt',
    'opencode': 'opencode.md',
    'freeai': 'others.txt',
    'muapi': 'muapi.txt',
    'zai': 'others.txt',
    'orcarouter': 'oracarouter.txt',
    'runcrate': 'runcrate.txt',
    'token_harbor': 'token harbor api.txt',
}

CLOUDFLARE_ACCOUNT_ID = None
CLOUDFLARE_TOKEN = None


def extract_key_from_file(filepath):
    try:
        text = Path(filepath).read_text(encoding='utf-8', errors='replace')
    except Exception:
        return None
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('#') or line.startswith('---'):
            continue
        m = re.search(r'sk-[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'coa_[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'cfat_[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'oc_sk_[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'sk-or-v1-[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'sk-orca-[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'rc_live_[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'thk_live_p_[A-Za-z0-9]{20,}', line)
        if m:
            return m.group(0)
        m = re.search(r'[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}', line)
        if m:
            return m.group(0)
        if len(line) > 30 and not any(w in line.lower() for w in ['http', 'token', 'created', 'copy', 'use', 'explore', 'your api']):
            return line
    return None


def extract_cloudflare_info():
    try:
        text = Path(PAT_DIR / 'cloudfare.txt').read_text(encoding='utf-8', errors='replace')
    except Exception:
        return None, None
    lines = text.splitlines()
    account_id = None
    token = None
    for i, line in enumerate(lines):
        line = line.strip()
        if 'Account ID' in line or 'account_id' in line.lower():
            if i + 1 < len(lines):
                m = re.search(r'[a-f0-9]{32}', lines[i + 1])
                if m:
                    account_id = m.group(0)
        if line.startswith('cfat_'):
            m = re.search(r'cfat_[A-Za-z0-9]{20,}', line)
            if m:
                token = m.group(0)
    return account_id, token


def test_connector(provider, key, model, test_prompt="Hello"):
    result = {
        'provider': provider,
        'model': model,
        'available': False,
        'error': None,
        'latency_ms': 0,
        'response_preview': ''
    }
    start = time.time()
    try:
        if provider == 'openrouter':
            url = 'https://openrouter.ai/api/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'groq':
            url = 'https://api.groq.com/openai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'coarena':
            url = 'https://coarena.ai/api/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'cloudflare':
            cf_account = CLOUDFLARE_ACCOUNT_ID
            if not cf_account:
                result['error'] = 'No Cloudflare account ID found'
                return result
            url = f'https://api.cloudflare.com/client/v4/accounts/{cf_account}/ai/run/{model}'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'messages': [{'role': 'user', 'content': test_prompt}]}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('result'):
                    result['available'] = True
                    result['response_preview'] = str(data.get('result', ''))[:100]
        elif provider == 'deepai':
            url = 'https://api.deepai.org/deepai_code/chat/completions'
            headers = {'Api-Key': key, 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'opencode':
            url = 'https://opencode.ai/inference/openai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'freepi':
            url = 'https://api.freepi.ai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'cline':
            url = 'https://api.cline.bot/api/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'orcarouter':
            url = 'https://api.orcarouter.ai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'muapi':
            url = 'https://api.muapi.ai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'runcrate':
            url = 'https://api.runcrate.ai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
        elif provider == 'token_harbor':
            url = 'https://api.tokenharbor.ai/v1/chat/completions'
            headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
            body = {'model': model, 'messages': [{'role': 'user', 'content': test_prompt}], 'max_tokens': 10, 'temperature': 0}
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                if data.get('choices'):
                    result['available'] = True
                    result['response_preview'] = data['choices'][0]['message'].get('content', '')[:100]
    except urllib.error.HTTPError as e:
        result['error'] = f'HTTP {e.code}: {e.reason}'
    except urllib.error.URLError as e:
        result['error'] = f'URL error: {str(e)}'
    except Exception as e:
        result['error'] = str(e)
    result['latency_ms'] = round((time.time() - start) * 1000, 1)
    return result


def test_all_models():
    results = []
    keys = {}
    for provider, filename in KEY_FILES.items():
        fpath = PAT_DIR / filename
        key = extract_key_from_file(fpath)
        if key:
            keys[provider] = key
    print(f"Found {len(keys)} API keys from pat avd folder:")
    for p, k in keys.items():
        masked = k[:8] + '...' + k[-4:] if len(k) > 12 else '***'
        print(f"  {provider}: {masked}")
    cf_account, cf_token = extract_cloudflare_info()
    if cf_token:
        keys['cloudflare'] = cf_token
        print(f"  cloudflare: {cf_token[:8]}...{cf_token[-4:]} (Account: {cf_account})")
    print()
    test_cases = [
        ('openrouter', 'deepseek/deepseek-v4.1-flash-1017', keys.get('openrouter')),
        ('openrouter', 'google/gemma-4-31b-it:free', keys.get('openrouter')),
        ('openrouter', 'cohere/north-mini-code:free', keys.get('openrouter')),
        ('groq', 'gemma2-9b-it', keys.get('groq')),
        ('groq', 'llama3-8b-8192', keys.get('groq')),
        ('groq', 'llama-3.1-8b-instant', keys.get('groq')),
        ('coarena', 'deepseek-v4.1-flash-1017', keys.get('coarena')),
        ('coarena', 'gemini-3-8-flash', keys.get('coarena')),
        ('cometapi', 'gpt-oss-20b', keys.get('cometapi')),
        ('deepai', 'deepseek-v4.1-flash-1017', keys.get('deepai')),
        ('opencode', 'deepseek-v4.1-flash-free', keys.get('opencode')),
        ('opencode', 'flint-40b-free', keys.get('opencode')),
        ('opencode', 'nimotron-3.5-lightning-free', keys.get('opencode')),
        ('freepi', 'deepseek-v4.1-flash', keys.get('freepi')),
        ('cline', 'deepseek-v4.1-flash', keys.get('cline')),
        ('orcarouter', 'deepseek-v4.1-flash-1017', keys.get('orcarouter')),
        ('runcrate', 'deepseek-v4.1-flash', keys.get('runcrate')),
        ('token_harbor', 'deepseek-v4.1-flash', keys.get('token_harbor')),
    ]
    for provider, model, key in test_cases:
        if not key:
            results.append({
                'provider': provider,
                'model': model,
                'available': False,
                'error': 'No API key found',
                'latency_ms': 0,
                'response_preview': ''
            })
            continue
        result = test_connector(provider, key, model)
        results.append(result)
        status = 'OK' if result['available'] else 'FAIL'
        error_or_preview = result.get('error') or result.get('response_preview', '')
        print(f'[{status}] {provider}/{model} ({result["latency_ms"]}ms) {str(error_or_preview)[:80]}')
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_FILE.write_text(json.dumps(results, indent=2), encoding='utf-8')
    available = [r for r in results if r['available']]
    print(f'\n=== Summary: {len(available)}/{len(results)} models available ===')
    for r in available:
        print(f'  {r["provider"]}/{r["model"]} ({r["latency_ms"]}ms)')
    return results


if __name__ == '__main__':
    test_all_models()
