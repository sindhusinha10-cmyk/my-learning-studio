"""Free-only model router for the Step 0 AI diff check. Standard library only.

Keys come from the unlocked vault held in server RAM first, then from server-side
environment variables, then from the optional gitignored runtime/secrets.env. Only models whose catalog pricing is verifiably zero
are ever called. No paid fallback, no credential rotation, no retry on another account.
Nothing in this module logs, prints or returns a key value; every returned string is
scrubbed of configured keys. No network call happens at import time.
"""
import json
import os
import random
import re
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

_RUNTIME_SECRETS_LOCK = threading.Lock()
_RUNTIME_SECRETS = {}


def set_runtime_secrets(values):
    with _RUNTIME_SECRETS_LOCK:
        _RUNTIME_SECRETS.clear()
        for name, value in (values or {}).items():
            key = str(name).strip()
            secret = str(value or '').strip()
            if key in KEY_ENVS and secret:
                _RUNTIME_SECRETS[key] = secret


def clear_runtime_secrets():
    with _RUNTIME_SECRETS_LOCK:
        _RUNTIME_SECRETS.clear()


def get_runtime_secrets():
    with _RUNTIME_SECRETS_LOCK:
        return dict(_RUNTIME_SECRETS)

SECRETS_FILE = Path(__file__).resolve().parent.parent / 'runtime' / 'secrets.env'
KEY_ENVS = (
    'OPENROUTER_API_KEY',
    'GROQ_API_KEY',
    'GEMINI_API_KEY',
    'COARENA_API_KEY',
    'COMETAPI_API_KEY',
    'ORCAROUTER_API_KEY',
    'OPENCODE_API_KEY',
    'FREEPI_API_KEY',
    'CLINE_API_KEY',
    'DEEPAI_API_KEY',
    'RUNCRATE_API_KEY',
    'CUSTOM_AI_ENDPOINT',
    'CUSTOM_AI_API_KEY',
    'CUSTOM_AI_MODEL',
)
CATALOG_TIMEOUT = 20
CHAT_TIMEOUT = 60
CATALOG_MAX_BYTES = 4000000
CHAT_MAX_BYTES = 300000
SECRETS_MAX_BYTES = 16384
PROMPT_MAX_CHARS = 14000
SCRUB_MAX_CHARS = 20000
SUMMARY_MAX_CHARS = 1500
DIFFERENCE_MAX_ITEMS = 25
DIFFERENCE_MAX_CHARS = 300
ZERO_PATTERN = re.compile(r'0(?:\.0+)?')

PROVIDERS = (
    dict(name='openrouter', key_env='OPENROUTER_API_KEY', catalog='https://openrouter.ai/api/v1/models',
         chat='https://openrouter.ai/api/v1/chat/completions', auth='bearer'),
    dict(name='groq', key_env='GROQ_API_KEY', catalog='https://api.groq.com/openai/v1/models',
         chat='https://api.groq.com/openai/v1/chat/completions', auth='bearer'),
    dict(name='gemini', key_env='GEMINI_API_KEY', catalog='https://generativelanguage.googleapis.com/v1beta/models',
         chat='https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent', auth='header'),
    dict(name='coarena', key_env='COARENA_API_KEY', catalog='https://coarena.ai/api/v1/models',
         chat='https://coarena.ai/api/v1/chat/completions', auth='bearer'),
    dict(name='cometapi', key_env='COMETAPI_API_KEY', catalog='https://api.cometapi.com/v1/models',
         chat='https://api.cometapi.com/v1/chat/completions', auth='bearer'),
    dict(name='orcarouter', key_env='ORCAROUTER_API_KEY', catalog='https://api.orcarouter.ai/v1/models',
         chat='https://api.orcarouter.ai/v1/chat/completions', auth='bearer'),
    dict(name='opencode', key_env='OPENCODE_API_KEY', catalog='https://opencode.ai/inference/openai/v1/models',
         chat='https://opencode.ai/inference/openai/v1/chat/completions', auth='bearer'),
    dict(name='freepi', key_env='FREEPI_API_KEY', catalog='https://api.freepi.ai/v1/models',
         chat='https://api.freepi.ai/v1/chat/completions', auth='bearer'),
    dict(name='cline', key_env='CLINE_API_KEY', catalog='https://api.cline.bot/api/v1/ai/cline/models',
         chat='https://api.cline.bot/api/v1/chat/completions', auth='bearer'),
    dict(name='deepai', key_env='DEEPAI_API_KEY', catalog='https://api.deepai.org/deepai_code/models',
         chat='https://api.deepai.org/deepai_code/chat/completions', auth='api-key'),
    dict(name='runcrate', key_env='RUNCRATE_API_KEY', catalog='https://www.runcrate.ai/api/models/catalog',
         chat='https://api.runcrate.ai/v1/chat/completions', auth='bearer'),
)

SYSTEM_PROMPT = ('You compare a Markdown conversion of a book with a sample of the original PDF. Reply with only one JSON object: '
                 '{"summary": "<short plain summary>", "differences": ["<short difference>", ...]}. '
                 'Report only differences the sample supports, and say so when the sample is insufficient.')


class ProviderError(Exception):
    """Fixed, key-free failure message for one provider call."""


def _secrets_file_values():
    values = {}
    try:
        path = SECRETS_FILE
        if path.is_symlink() or not path.is_file() or path.stat().st_size > SECRETS_MAX_BYTES:
            return values
        text = path.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return values
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        if line.startswith('export '):
            line = line[7:].strip()
        name, _, value = line.partition('=')
        name = name.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
            value = value[1:-1]
        if name in KEY_ENVS and value and name not in values:
            values[name] = value
    return values


def load_keys(extra=None):
    """Return {env_name: key}. Unlocked RAM secrets win, then environment, then the secrets file."""
    keys = {}
    runtime_keys = get_runtime_secrets()
    file_values = None
    for name in KEY_ENVS:
        value = str((extra or {}).get(name) or '').strip()
        if not value:
            value = str(runtime_keys.get(name) or '').strip()
        if not value:
            value = os.environ.get(name, '').strip()
        if not value:
            if file_values is None:
                file_values = _secrets_file_values()
            value = file_values.get(name, '')
        if value:
            keys[name] = value
    return keys


def _scrub(text, secrets):
    out = str(text)
    for secret in secrets:
        if secret:
            out = out.replace(secret, '[redacted]')
    # Bound after redaction so JSON replies stay parseable; never a shorter path around a key.
    return out[:SCRUB_MAX_CHARS]


def _scrub_result(result, secrets):
    clean = {}
    for name, value in result.items():
        if isinstance(value, str):
            clean[name] = _scrub(value, secrets)
        elif isinstance(value, list):
            clean[name] = [_scrub(item, secrets) for item in value]
        else:
            clean[name] = value
    return clean


def _result(status, provider='', model_used='', summary='', differences=None, reason=''):
    return dict(status=status, provider=provider, model_used=model_used, summary=summary,
                differences=list(differences or []), reason=reason)


def _headers(provider, key):
    if provider['auth'] == 'header':
        return {'x-goog-api-key': key, 'Accept': 'application/json'}
    if provider['auth'] == 'api-key':
        return {'Api-Key': key, 'Accept': 'application/json', 'Content-Type': 'application/json'}
    return {'Authorization': 'Bearer ' + key, 'Accept': 'application/json', 'Content-Type': 'application/json'}


def _request_json(url, headers, body, timeout, max_bytes):
    data = None if body is None else json.dumps(body).encode('utf-8')
    request = urllib.request.Request(url, data=data, headers=headers, method='GET' if body is None else 'POST')
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read(max_bytes + 1)
    except urllib.error.HTTPError as error:
        raise ProviderError('HTTP ' + str(error.code)) from None
    except (urllib.error.URLError, OSError):
        raise ProviderError('network error or timeout') from None
    if len(raw) > max_bytes:
        raise ProviderError('response too large')
    try:
        return json.loads(raw.decode('utf-8'))
    except (UnicodeDecodeError, ValueError):
        raise ProviderError('invalid JSON response') from None


def _is_zero(value):
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return value == 0
    if isinstance(value, str):
        return bool(ZERO_PATTERN.fullmatch(value.strip()))
    return False


def verified_free(models):
    """Return (model_ids, reason). Accept only verifiable zero cost; never guess."""
    candidates = []
    priced = 0
    unpriced = 0
    for model in models:
        if not isinstance(model, dict):
            continue
        model_id = model.get('id') or model.get('name')
        if not isinstance(model_id, str) or not model_id:
            continue
        pricing = model.get('pricing')
        # A ':free' name alone is not proof of zero cost: fail closed instead of calling it.
        if not isinstance(pricing, dict) or not pricing:
            unpriced += 1
            continue
        priced += 1
        if _is_zero(pricing.get('prompt')) and _is_zero(pricing.get('completion')) \
                and all(_is_zero(value) for value in pricing.values()):
            candidates.append(model_id)
    if candidates:
        return candidates, ''
    if priced == 0:
        return [], 'catalog publishes no verifiable zero pricing' + (' (' + str(unpriced) + ' model(s) unpriced)' if unpriced else '')
    return [], 'no verified zero-cost model in catalog'


def _ask(provider, key, model, prompt, system=None):
    sys_text = system or SYSTEM_PROMPT
    if provider['name'] == 'gemini':
        model_slug = model if str(model).startswith('models/') else f'models/{model}'
        url = f'https://generativelanguage.googleapis.com/v1beta/{model_slug}:generateContent'
        body = {
            'systemInstruction': {'parts': [{'text': sys_text}]},
            'contents': [{'role': 'user', 'parts': [{'text': prompt}]}],
            'generationConfig': {'temperature': 0, 'maxOutputTokens': 2400},
        }
        data = _request_json(url, _headers(provider, key), body, CHAT_TIMEOUT, CHAT_MAX_BYTES)
        cands = data.get('candidates') if isinstance(data, dict) else None
        first = cands[0] if isinstance(cands, list) and cands else None
        parts = ((first.get('content') or {}).get('parts') if isinstance(first, dict) else None) or []
        content = ''.join(str(p.get('text') or '') for p in parts if isinstance(p, dict))
        if not content.strip():
            raise ProviderError('empty reply')
        return content

    if provider['name'] == 'cline':
        body = {'model': model, 'messages': [{'role': 'system', 'content': sys_text}, {'role': 'user', 'content': prompt}],
                'temperature': 0, 'max_tokens': 2400}
        data = _request_json(provider['chat'], _headers(provider, key), body, CHAT_TIMEOUT, CHAT_MAX_BYTES)
        if isinstance(data, dict) and 'data' in data:
            data = data['data']
        choices = data.get('choices') if isinstance(data, dict) else None
        first = choices[0] if isinstance(choices, list) and choices else None
        message = first.get('message') if isinstance(first, dict) else None
        content = message.get('content') if isinstance(message, dict) else None
        if not isinstance(content, str) or not content.strip():
            raise ProviderError('empty reply')
        return content

    if provider['name'] == 'deepai':
        body = {'model': model, 'messages': [{'role': 'system', 'content': sys_text}, {'role': 'user', 'content': prompt}],
                'temperature': 0, 'max_tokens': 2400}
        data = _request_json(provider['chat'], _headers(provider, key), body, CHAT_TIMEOUT, CHAT_MAX_BYTES)
        choices = data.get('choices') if isinstance(data, dict) else None
        first = choices[0] if isinstance(choices, list) and choices else None
        message = first.get('message') if isinstance(first, dict) else None
        content = message.get('content') if isinstance(message, dict) else None
        if not isinstance(content, str) or not content.strip():
            raise ProviderError('empty reply')
        return content

    body = {'model': model, 'messages': [{'role': 'system', 'content': sys_text}, {'role': 'user', 'content': prompt}],
            'temperature': 0, 'max_tokens': 2400}
    data = _request_json(provider['chat'], _headers(provider, key), body, CHAT_TIMEOUT, CHAT_MAX_BYTES)
    choices = data.get('choices') if isinstance(data, dict) else None
    first = choices[0] if isinstance(choices, list) and choices else None
    message = first.get('message') if isinstance(first, dict) else None
    content = message.get('content') if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise ProviderError('empty reply')
    return content


def parse_reply(text):
    """Return (summary, differences). Tolerates fenced JSON; falls back to bounded text."""
    body = str(text or '').strip()[:20000]
    fenced = re.search(r'```(?:json)?\s*(.*?)```', body, re.S | re.I)
    candidates = ([fenced.group(1).strip()] if fenced else []) + [body]
    for candidate in candidates:
        try:
            obj = json.loads(candidate)
        except ValueError:
            continue
        if isinstance(obj, dict):
            summary = obj.get('summary')
            raw_differences = obj.get('differences')
            summary = summary.strip()[:SUMMARY_MAX_CHARS] if isinstance(summary, str) else ''
            if not isinstance(raw_differences, list):
                raw_differences = []
            differences = [item.strip()[:DIFFERENCE_MAX_CHARS] for item in raw_differences if isinstance(item, str) and item.strip()]
            return summary, differences[:DIFFERENCE_MAX_ITEMS]
    return body[:SUMMARY_MAX_CHARS], []


def _free_pool(keys):
    """Return ((provider, model_id) pairs, notes) from catalogs. Free models only, never paid."""
    pool = []
    notes = []
    for provider in PROVIDERS:
        key = keys.get(provider['key_env'])
        if not key:
            continue
        try:
            catalog = _request_json(provider['catalog'], _headers(provider, key), None, CATALOG_TIMEOUT, CATALOG_MAX_BYTES)
        except ProviderError as error:
            notes.append(provider['name'] + ' catalog unavailable (' + str(error) + ')')
            continue
        models = []
        if isinstance(catalog, dict):
            models = catalog.get('data') or catalog.get('models') or []
        elif isinstance(catalog, list):
            models = catalog
        # Provider-specific parsing for non-standard catalog formats
        if provider['name'] == 'deepai':
            # DeepAI returns list of models with theosPerRequest (0 = free)
            # verified_free expects pricing dict, so we transform
            transformed = []
            for m in models:
                if not isinstance(m, dict):
                    continue
                model_id = m.get('id')
                theos = m.get('theosPerRequest')
                if model_id and theos is not None:
                    pricing = {'prompt': '0' if theos == 0 else '1', 'completion': '0' if theos == 0 else '1'}
                    transformed.append({'id': model_id, 'pricing': pricing})
            models = transformed
        elif provider['name'] == 'runcrate':
            # RunCrate catalog returns {'models': [...]} with price_input/price_output as numbers
            if isinstance(catalog, dict):
                models = catalog.get('models') or []
            transformed = []
            for m in models:
                if not isinstance(m, dict):
                    continue
                model_id = m.get('id')
                price_in = m.get('price_input')
                price_out = m.get('price_output')
                if model_id is not None and price_in is not None and price_out is not None:
                    pricing = {'prompt': str(price_in), 'completion': str(price_out)}
                    transformed.append({'id': model_id, 'pricing': pricing})
            models = transformed
        elif provider['name'] == 'cline':
            # Cline returns list directly with pricing.prompt/completion as strings
            if isinstance(catalog, list):
                models = catalog
        elif provider['name'] == 'opencode':
            # Opencode returns {"object":"list","data":[...]} with cost.text.input.price / cost.text.output.price
            if isinstance(catalog, dict):
                models = catalog.get('data') or []
            elif isinstance(catalog, list):
                models = catalog
            else:
                models = []
            transformed = []
            for m in models:
                if not isinstance(m, dict):
                    continue
                model_id = m.get('id')
                cost = m.get('cost')
                if not isinstance(cost, dict):
                    continue
                text_cost = cost.get('text')
                if not isinstance(text_cost, dict):
                    continue
                input_cost = text_cost.get('input')
                output_cost = text_cost.get('output')
                if not isinstance(input_cost, dict) or not isinstance(output_cost, dict):
                    continue
                prompt_price = input_cost.get('price')
                completion_price = output_cost.get('price')
                if model_id is not None and prompt_price is not None and completion_price is not None:
                    pricing = {'prompt': str(prompt_price), 'completion': str(completion_price)}
                    transformed.append({'id': model_id, 'pricing': pricing})
            models = transformed
        ids, reason = verified_free(models if isinstance(models, list) else [])
        if ids and provider['chat']:
            pool.extend((provider, model_id) for model_id in ids)
        elif ids:
            notes.append(provider['name'] + ' has free models but no free-only adapter is wired')
        else:
            notes.append(provider['name'] + ': ' + reason)
    return pool, notes


def _completion(status, provider='', model_used='', text='', reason=''):
    return dict(status=status, provider=provider, model_used=model_used, text=text, reason=reason)


# Per-model health for Auto mode. A model that just failed (402, 403, 404, 429 or an
# empty reply) is skipped for a cooldown instead of being retried on every call, and
# a model that recently answered is tried first. Memory only: no key, no account and
# no request body is stored here.
_MODEL_STATE = {}
_MODEL_STATE_LOCK = threading.Lock()
FAILURE_COOLDOWN_SECONDS = 6 * 3600
MAX_AUTO_CANDIDATES = 8
# A free model sometimes answers with an empty message or a rate-limit reply on the
# first try. Retrying the same model and the same account once is not rotation.
MAX_ATTEMPTS_PER_MODEL = 2
EMPTY_REPLY_PAUSE_SECONDS = 1.5
RATE_LIMIT_PAUSE_SECONDS = 3


def _model_key(provider, model_id):
    return provider['name'] + '::' + model_id


def _record_failure(provider, model_id, reason):
    with _MODEL_STATE_LOCK:
        entry = _MODEL_STATE.setdefault(_model_key(provider, model_id), {})
        entry['failures'] = int(entry.get('failures') or 0) + 1
        entry['last_failure'] = time.time()
        entry['reason'] = str(reason)[:200]


def _record_success(provider, model_id):
    with _MODEL_STATE_LOCK:
        entry = _MODEL_STATE.setdefault(_model_key(provider, model_id), {})
        entry.update(failures=0, last_success=time.time(), reason='')


def _is_cooling(candidate):
    provider, model_id = candidate
    with _MODEL_STATE_LOCK:
        entry = _MODEL_STATE.get(_model_key(provider, model_id)) or {}
    failures = int(entry.get('failures') or 0)
    last_failure = float(entry.get('last_failure') or 0)
    return failures > 0 and (time.time() - last_failure) < FAILURE_COOLDOWN_SECONDS


def _rank_candidates(pool):
    """Recently working models first, then untried ones, cooling failures last."""
    now = time.time()
    rows = []
    with _MODEL_STATE_LOCK:
        state = {key: dict(value) for key, value in _MODEL_STATE.items()}
    for provider, model_id in pool:
        entry = state.get(_model_key(provider, model_id)) or {}
        last_success = float(entry.get('last_success') or 0)
        failures = int(entry.get('failures') or 0)
        last_failure = float(entry.get('last_failure') or 0)
        cooling = failures > 0 and (now - last_failure) < FAILURE_COOLDOWN_SECONDS
        rows.append((0 if last_success else 1, 1 if cooling else 0, -last_success, failures,
                     provider['name'], model_id, provider, model_id))
    rows.sort(key=lambda row: row[:6])
    return [(row[6], row[7]) for row in rows]


def _spread_by_provider(candidates, limit):
    """Take candidates round-robin across providers.

    One provider can publish a dozen free ids that all fail the same way; trying
    eight of them in a row wastes the whole call. Two or three providers per call
    gives Auto mode a real chance without unbounded retries.
    """
    buckets = {}
    order = []
    for item in candidates:
        name = item[0]['name']
        if name not in buckets:
            buckets[name] = []
            order.append(name)
        buckets[name].append(item)
    picked = []
    while len(picked) < limit and any(buckets[name] for name in order):
        for name in order:
            if not buckets[name]:
                continue
            picked.append(buckets[name].pop(0))
            if len(picked) >= limit:
                break
    return picked


def model_health():
    """Read-only health snapshot for the model picker. No key or prompt content."""
    with _MODEL_STATE_LOCK:
        return {key: dict(value) for key, value in _MODEL_STATE.items()}


def free_model_options(extra_keys=None):
    """Return verified zero-cost model choices without any key value. Never raises."""
    keys = load_keys(extra_keys)
    if not keys:
        return dict(models=[], auto=True, configured=False,
                    reason='No free-model key is available. Unlock the vault in the AI Review tab.',
                    provider_counts={}, skip_reasons=[])
    try:
        pool, notes = _free_pool(keys)
        # Count models per provider
        provider_counts = {}
        for provider, model_id in pool:
            provider_counts[provider['name']] = provider_counts.get(provider['name'], 0) + 1
        models = [dict(provider=provider['name'], id=model_id, label=provider['name'] + ' / ' + model_id,
                       selector=provider['name'] + '::' + model_id, selected=False) for provider, model_id in pool]
        return dict(models=models, auto=True, configured=True,
                    reason='' if models else 'No verified zero-cost model is available. ' + '; '.join(notes),
                    provider_counts=provider_counts, skip_reasons=notes)
    except Exception:
        return dict(models=[], auto=True, configured=True, reason='The free-model catalog could not be read.',
                    provider_counts={}, skip_reasons=[])


def _emit_ai_event(action, status, detail=None, duration_ms=None):
    """Best-effort live AI trace event to runtime/logs/factory_audit.jsonl."""
    try:
        from audit_log import log_event
        runtime_dir = Path(__file__).resolve().parent.parent / 'runtime'
        log_event(runtime_dir, 'ai_activity', action, status, detail or {}, duration_ms=duration_ms)
    except Exception:
        pass


def route_free_completion(prompt, extra_keys=None, system=None, preferred=None):
    """Ask one verified free model and return its raw text. Never raises, never rotates accounts."""
    keys = load_keys(extra_keys)
    secrets = list(keys.values())
    if not keys:
        return _completion('unconfigured', reason='No free-model key is available. Unlock the vault in the AI Review tab, or set OPENROUTER_API_KEY, GROQ_API_KEY, GEMINI_API_KEY, COARENA_API_KEY, COMETAPI_API_KEY, ORCAROUTER_API_KEY, OPENCODE_API_KEY, FREEPI_API_KEY, CLINE_API_KEY, DEEPAI_API_KEY, or RUNCRATE_API_KEY on the server.')
    try:
        text = str(prompt or '')[:PROMPT_MAX_CHARS]
        if not text.strip():
            return _completion('error', reason='Empty prompt.')
        pool, notes = _free_pool(keys)
        if not pool:
            return _completion('unavailable', reason='No verified zero-cost model is available. ' + '; '.join(notes))
        requested = str(preferred or '').strip()[:240]
        selected = None
        if requested:
            matches = [(provider, model_id) for provider, model_id in pool
                       if requested in (provider['name'] + '::' + model_id, model_id,
                                        provider['name'] + '/' + model_id)]
            if not matches:
                return _completion('error', reason='The selected model is not in the verified zero-cost pool. Choose Auto or refresh the model list.')
            # The same model id can be offered by several providers; prefer the
            # one that answered most recently instead of pool order.
            selected = _rank_candidates(matches)[0]
        if selected:
            candidates = [selected]
        else:
            ranked = _rank_candidates(pool)
            # Prefer models that are not cooling off; if every model is cooling,
            # still try the least-failed ones rather than refusing to work.
            fresh = [item for item in ranked if not _is_cooling(item)]
            candidates = _spread_by_provider(fresh or ranked, MAX_AUTO_CANDIDATES)
        last_err = ''
        last_prov = ''
        last_model = ''
        for idx, (provider, model_id) in enumerate(candidates):
            last_prov = provider['name']
            last_model = model_id
            for attempt in range(1, MAX_ATTEMPTS_PER_MODEL + 1):
                _emit_ai_event(
                    f"ai_model_trying:{last_prov}/{last_model}",
                    'RUNNING',
                    {'provider': last_prov, 'model': last_model, 'attempt': idx + 1,
                     'of': len(candidates), 'try': attempt},
                )
                try:
                    reply = _ask(provider, keys[provider['key_env']], model_id, text, system)
                    if not str(reply or '').strip():
                        # An empty assistant message is a failed model, not a success.
                        _record_failure(provider, model_id, 'empty reply')
                        last_err = provider['name'] + ' returned an empty reply'
                        _emit_ai_event(
                            f"ai_model_fail:{last_prov}/{last_model}",
                            'FAIL',
                            {'provider': last_prov, 'model': last_model, 'attempt': idx + 1,
                             'of': len(candidates), 'reason': 'empty reply', 'try': attempt},
                        )
                        if attempt < MAX_ATTEMPTS_PER_MODEL:
                            time.sleep(EMPTY_REPLY_PAUSE_SECONDS)
                            continue
                        break
                    _record_success(provider, model_id)
                    _emit_ai_event(
                        f"ai_model_ok:{last_prov}/{last_model}",
                        'PASS',
                        {'provider': last_prov, 'model': last_model, 'attempt': idx + 1,
                         'of': len(candidates), 'try': attempt},
                    )
                    return _completion('ok', provider=provider['name'], model_used=model_id, text=_scrub(reply, secrets))
                except ProviderError as error:
                    _record_failure(provider, model_id, error)
                    last_err = provider['name'] + ' call failed (' + str(error) + ')'
                    _emit_ai_event(
                        f"ai_model_fail:{last_prov}/{last_model}",
                        'FAIL',
                        {'provider': last_prov, 'model': last_model, 'attempt': idx + 1,
                         'of': len(candidates), 'reason': str(error)[:220], 'try': attempt},
                    )
                    limited = '429' in str(error) or 'rate' in str(error).lower()
                    if attempt < MAX_ATTEMPTS_PER_MODEL and limited:
                        time.sleep(RATE_LIMIT_PAUSE_SECONDS)
                        continue
                    break
        return _completion('error', provider=last_prov, model_used=last_model, reason=last_err or 'Free model call failed.')
    except Exception:
        return _completion('error', reason='Free model routing failed unexpectedly.')


def route_free_check(prompt, extra_keys=None, preferred=None):
    """Ask one verified free model. Never raises; returns a dict with status and reason."""
    routed = route_free_completion(prompt, extra_keys, preferred=preferred)
    if routed['status'] != 'ok':
        return _result(routed['status'], provider=routed['provider'], model_used=routed['model_used'], reason=routed['reason'])
    summary, differences = parse_reply(routed['text'])
    return _result('ok', provider=routed['provider'], model_used=routed['model_used'], summary=summary, differences=differences)
