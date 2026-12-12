"""Deterministic PreToolUse & Pre-Commit Guardrail Hook (.studio/hooks/pre_tool_use.py).

Enforces studio invariants by code (never relying on LLM memory):
1. Blocks U+2013 (en-dash) and U+2014 (em-dash).
2. Blocks legacy banned .phase-* template tokens in book/HTML artifacts.
3. Blocks writes to legacy global non-<slug> artifact paths.
4. Blocks programmatic auto-approval of Owner gates (is_accepted_toc / owner_signed).
5. Blocks accidental secret leaks (NEON_DATABASE_URL, Postgres DSNs, API keys, .env files).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

BANNED_PHASE_TOKENS = (
    'phase-trigger',
    'phase-mech',
    'phase-mechanism',
    'phase-outcome',
    'phase-trap',
)

LEGACY_GLOBAL_PATHS = (
    'runtime/step2/subject/our_data.json',
    'runtime/step3/chapters/',
    'runtime/step4/book.html',
    'runtime/step4/book_proof.pdf',
)

SECRET_PATTERNS = (
    re.compile(r'postgres(?:ql)?://[^\s"\'\)]+', re.IGNORECASE),
    re.compile(r'AIza[0-9A-Za-z\-_]{20,}'),
    re.compile(r'sk-[A-Za-z0-9]{20,}'),
    re.compile(r'NEON_DATABASE_URL\s*=\s*["\']?postgres', re.IGNORECASE),
)

OWNER_AUTO_APPROVE_RE = re.compile(
    r'["\']?(?:is_accepted_toc|owner_signed|auto_signed)["\']?\s*[:=]\s*(?:true|True|1)\b'
)


def inspect_write(target_path: str, content: str, allow_owner_signature: bool = False) -> Dict[str, Any]:
    violations: List[Dict[str, str]] = []
    norm_path = str(target_path or '').replace('\\', '/')
    lower_path = norm_path.lower()

    if Path(norm_path).name == '.env' or lower_path.endswith('/.env'):
        violations.append({'code': 'SECRET_ENV_FILE', 'message': f'Refusing to write or commit .env file: {norm_path}'})
    if Path(norm_path).name == 'secrets.env' or lower_path.endswith('/secrets.env'):
        violations.append({
            'code': 'SECRETS_ENV_PROTECTED',
            'message': f'secrets.env is per-PC only: never write, stage, commit, or sync it to Drive (use secrets.env.example): {norm_path}',
        })

    for legacy in LEGACY_GLOBAL_PATHS:
        if legacy in lower_path:
            violations.append({'code': 'LEGACY_GLOBAL_PATH', 'message': f'Per-<slug> isolation violated by path: {norm_path}'})

    if '\u2013' in content or '\u2014' in content:
        n_en = content.count('\u2013')
        n_em = content.count('\u2014')
        violations.append({'code': 'FORBIDDEN_DASH', 'message': f'Found forbidden dashes (U+2013={n_en}, U+2014={n_em}) in {norm_path}'})

    if lower_path.endswith(('.html', '.htm')) and 'testing/' not in lower_path:
        for tok in BANNED_PHASE_TOKENS:
            if tok in content:
                violations.append({'code': 'BANNED_PHASE_TEMPLATE', 'message': f'Banned template token {tok!r} in {norm_path}'})

    if not allow_owner_signature and lower_path.endswith('.json') and 'testing/' not in lower_path:
        if OWNER_AUTO_APPROVE_RE.search(content):
            violations.append({'code': 'OWNER_GATE_TAMPER', 'message': f'Programmatic Owner gate approval blocked in {norm_path}'})

    for pat in SECRET_PATTERNS:
        if pat.search(content):
            violations.append({'code': 'SECRET_LEAK', 'message': f'Potential credential/secret detected in {norm_path}'})
            break

    return {
        'allowed': len(violations) == 0,
        'path': norm_path,
        'violations': violations,
    }


def inspect_command(command: str) -> Dict[str, Any]:
    """Block staging/committing/pushing or Drive-syncing a real secrets.env."""
    violations: List[Dict[str, str]] = []
    cmd = str(command or '')
    protected = re.search(r'secrets\.env(?!\.example)', cmd)
    risky = re.search(r'\bgit\s+(add|commit|push|checkout|rm|mv)\b|\bgcloud\b|\brclone\b|\bgsutil\b', cmd)
    if protected and risky:
        violations.append({
            'code': 'SECRETS_ENV_PROTECTED',
            'message': 'secrets.env must never be staged, committed, pushed, or synced to Drive: ' + cmd[:200],
        })
    return {'allowed': not violations, 'command': cmd, 'violations': violations}


def main() -> int:
    if len(sys.argv) < 2:
        print(json.dumps({'allowed': False, 'error': 'Usage: pre_tool_use.py <file_path>'}))
        return 2
    p = Path(sys.argv[1])
    text = p.read_text(encoding='utf-8', errors='ignore') if p.exists() else ''
    res = inspect_write(str(p), text)
    print(json.dumps(res, indent=2))
    return 0 if res['allowed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
