"""Lane B desktop IDE bridge. Local only. Prompts are written to disk before any tool runs.

The chat tool contract is `python tools/chat_message.py list-targets` and
`python tools/chat_message.py <draft|send> --target ID --file PATH`. When that tool is
absent, targets are empty and dispatch still writes the prompt file.
"""
import json
import re
import secrets
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
PROMPTS = PROJECT / 'prompts'
RUNTIME = PROJECT / 'runtime' / 'ide_prompts'
CHAT_TOOL = (
    PROJECT.parent / 'tools' / 'chat_message.py'
    if (PROJECT.parent / 'tools' / 'chat_message.py').is_file()
    else PROJECT / 'tools' / 'chat_message.py'
)
TARGET_RE = re.compile(r'^[A-Za-z0-9_.:-]{1,120}$')
PROMPT_FILES = {
    'step0-validation': 'step0-validation-prompt.md',
    'step1-skeleton': 'step1-skeleton-prompt.md',
    'step2-placement': 'step2-placement-prompt.md',
}
MODES = ('file', 'draft', 'send')
TIMEOUT = 20
MAX_NOTE = 2000
MAX_PROMPT = 40000
DASHES = (chr(8211), chr(8212))


def _clean(value, limit):
    text = ' '.join(str(value or '').split())
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _tool_available():
    return CHAT_TOOL.is_file()


def list_targets():
    fallback = dict(tool_available=_tool_available(), targets=[], reason='')
    if not fallback['tool_available']:
        fallback['reason'] = 'tools/chat_message.py is not installed. Lane B has no desktop IDE targets.'
        return fallback
    try:
        proc = subprocess.run([sys.executable, str(CHAT_TOOL), 'list-targets'], capture_output=True,
                              text=True, timeout=TIMEOUT, shell=False)
        payload = json.loads(proc.stdout or '{}')
    except (OSError, subprocess.TimeoutExpired, ValueError):
        fallback['reason'] = 'The chat tool did not return a usable target list.'
        return fallback
    items = payload.get('targets', []) if isinstance(payload, dict) else []
    targets = []
    for item in items if isinstance(items, list) else []:
        if not isinstance(item, dict):
            continue
        target_id = str(item.get('id') or '')
        if not TARGET_RE.match(target_id):
            continue
        targets.append(dict(id=target_id, label=_clean(item.get('label') or target_id, 120)))
    fallback['targets'] = targets[:50]
    return fallback


def _context(store, book_id, node_id, note):
    values = {}
    if book_id:
        if store is not None:
            book = (getattr(store, 'catalog', None) or {}).get(book_id)
            if not book:
                raise ValueError('Unknown book id')
            values.update(BOOK_ID=book_id, BOOK_TITLE=_clean(book.get('title'), 300),
                          MD_FILE=_clean(book.get('relative_path'), 300), PAGE_COUNT=str(book.get('pages') or ''))
        else:
            values.update(BOOK_ID=book_id)
    if node_id:
        if store is not None and hasattr(store, 'step1'):
            node = store.step1().node(node_id)
            values['TOC_SEED'] = _clean(json.dumps(node, ensure_ascii=False, sort_keys=True), 4000)
        else:
            values['TOC_SEED'] = _clean(node_id, 200)
    if note:
        values['DETERMINISTIC_FINDINGS'] = _clean(note, MAX_NOTE)
    return values


def build_prompt(kind, store, book_id, node_id, note):
    if kind not in PROMPT_FILES:
        raise ValueError('Unknown prompt kind')
    template = (PROMPTS / PROMPT_FILES[kind]).read_text(encoding='utf-8')
    values = _context(store, book_id, node_id, note)
    text = re.sub(r'\{\{([A-Z_]+)\}\}', lambda m: values.get(m.group(1), '[not supplied in this dispatch]'), template)
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:MAX_PROMPT]


def dispatch(store, payload):
    kind = payload.get('prompt_kind') or ''
    mode = payload.get('mode') or 'file'
    target = payload.get('target') or ''
    if mode not in MODES:
        raise ValueError('mode must be file, draft, or send')
    if target and not TARGET_RE.match(str(target)):
        raise ValueError('Invalid target id')
    book_id = payload.get('book_id') or ''
    node_id = payload.get('node_id') or ''
    note = payload.get('note') or ''
    if not isinstance(note, str):
        raise ValueError('note must be text')
    text = build_prompt(kind, store, book_id, node_id, note)
    RUNTIME.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    prompt_id = 'ide-' + stamp + '-' + secrets.token_hex(4)
    path = RUNTIME / (prompt_id + '.txt')
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(text, encoding='utf-8')
    temp.replace(path)
    result = dict(prompt_id=prompt_id, prompt_file='runtime/ide_prompts/' + path.name, mode=mode,
                  target=target, status='prompt_written', tool_available=_tool_available())
    if mode == 'file':
        return result
    if not target:
        result['status'] = 'target_required'
        return result
    if not _tool_available():
        result['status'] = 'tool_unavailable'
        result['reason'] = 'tools/chat_message.py is not installed. The prompt file was written for manual use.'
        return result
    try:
        proc = subprocess.run([sys.executable, str(CHAT_TOOL), mode, '--target', target, '--file', str(path)],
                              capture_output=True, text=True, timeout=TIMEOUT, shell=False)
        result['status'] = 'ok' if proc.returncode == 0 else 'failed'
        result['exit_code'] = proc.returncode
    except (OSError, subprocess.TimeoutExpired):
        result['status'] = 'failed'
        result['reason'] = 'The chat tool could not be started or timed out.'
    return result
