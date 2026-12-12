"""PostToolUse Heartbeat & Event Hook (.studio/hooks/post_tool_use.py).

Emits structured heartbeat and tool-completion events conforming to
.studio/contracts/ui_and_event_schema.json to:
1. POST /api/v2/jobs/events (when STUDIO_API_URL is reachable), OR
2. Local db_store fallback (if importable / configured), OR
3. Structured JSON on stdout for offline / CLI agents (Kilo, Aniket, Qoder, Researcher 2).
"""

from __future__ import annotations

import argparse
import importlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_API_BASE = os.environ.get('STUDIO_API_URL', 'http://127.0.0.1:8089')
EVENTS_PATH = '/api/v2/jobs/events'


def build_event_payload(
    *,
    event_type: str = 'tool.post_use',
    agent_id: str = 'agent',
    mode: str = 'webapp',
    severity: str = 'info',
    slug: Optional[str] = None,
    workspace_id: Optional[str] = None,
    job_id: Optional[str] = None,
    tool_name: str = '',
    target_path: str = '',
    duration_ms: float = 0.0,
    status: str = 'ok',
    summary: str = '',
    extra_payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        'tool_name': tool_name,
        'target_path': str(target_path or '').replace('\\', '/'),
        'duration_ms': max(0.0, float(duration_ms)),
        'status': status,
        'summary': summary,
    }
    if extra_payload:
        payload.update(extra_payload)

    return {
        'event_id': f'evt_{uuid.uuid4().hex[:16]}',
        'event_type': event_type,
        'timestamp': datetime.now(timezone.utc).isoformat(),
        'agent_id': agent_id,
        'mode': mode if mode in ('book', 'webapp') else 'webapp',
        'slug': slug or None,
        'workspace_id': workspace_id or None,
        'severity': severity if severity in ('info', 'warn', 'error') else 'info',
        'job_id': job_id or None,
        'payload': payload,
    }


def _post_to_api(event: Dict[str, Any], api_base: str, timeout: float = 2.0) -> Dict[str, Any]:
    url = api_base.rstrip('/') + EVENTS_PATH
    body = json.dumps(event).encode('utf-8')
    req = urllib.request.Request(
        url,
        data=body,
        headers={'Content-Type': 'application/json', 'Accept': 'application/json'},
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {'delivered': True, 'transport': 'http', 'url': url, 'status_code': resp.status}
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {'delivered': False, 'transport': 'http', 'url': url, 'error': str(exc)}


def _write_to_db_store(event: Dict[str, Any], repo_root: Optional[Path] = None) -> Dict[str, Any]:
    root = repo_root or Path(__file__).resolve().parents[2]
    for candidate in (root, root / 'tools', root / 'tools' / 'mcp'):
        c_str = str(candidate)
        if c_str not in sys.path:
            sys.path.insert(0, c_str)

    for mod_name in ('db_store', 'tools.db_store', 'backend.db_store'):
        try:
            mod = importlib.import_module(mod_name)
        except ImportError:
            continue
        for fn_name in ('record_job_event', 'append_job_event', 'emit_event', 'log_event'):
            fn = getattr(mod, fn_name, None)
            if callable(fn):
                try:
                    fn(event)
                    return {'delivered': True, 'transport': f'db_store:{mod_name}.{fn_name}'}
                except Exception as exc:  # noqa: BLE001
                    return {'delivered': False, 'transport': f'db_store:{mod_name}.{fn_name}', 'error': str(exc)}
    return {'delivered': False, 'transport': 'db_store', 'error': 'db_store module not available'}


def emit_event(
    event: Dict[str, Any],
    *,
    api_base: str = DEFAULT_API_BASE,
    skip_http: bool = False,
    try_db_store: bool = True,
    timeout: float = 2.0,
) -> Dict[str, Any]:
    attempts: List[Dict[str, Any]] = []
    if not skip_http and api_base:
        http_res = _post_to_api(event, api_base, timeout=timeout)
        attempts.append(http_res)
        if http_res.get('delivered'):
            return {'ok': True, 'event': event, 'delivery': http_res, 'attempts': attempts}

    if try_db_store:
        db_res = _write_to_db_store(event)
        attempts.append(db_res)
        if db_res.get('delivered'):
            return {'ok': True, 'event': event, 'delivery': db_res, 'attempts': attempts}

    return {
        'ok': False,
        'event': event,
        'delivery': {'delivered': False, 'transport': 'stdout_only'},
        'attempts': attempts,
    }


def _presence_defaults() -> Dict[str, str]:
    return {
        'agent_name': os.environ.get('AGENT_NAME', '') or os.environ.get('STUDIO_AGENT_ID', '') or 'agent',
        'machine_id': os.environ.get('MACHINE_ID', '') or 'local',
    }


def _api_token(repo_root: Path) -> str:
    """Resolve the local server CSRF token (X-Step0-Token) for hook POSTs.

    Precedence: STUDIO_API_TOKEN env, then STUDIO_API_TOKEN_FILE, then the
    token the server persists at runtime/step0/api_token. Returns '' when no
    token is available (the server refuses token-less POSTs on its own).
    """
    token = os.environ.get('STUDIO_API_TOKEN', '').strip()
    if token:
        return token
    candidates = []
    override = os.environ.get('STUDIO_API_TOKEN_FILE', '').strip()
    if override:
        candidates.append(Path(override))
    candidates.append(repo_root / 'paper new nov' / 'runtime' / 'step0' / 'api_token')
    for path in candidates:
        try:
            text = path.read_text(encoding='utf-8').strip()
        except OSError:
            continue
        if text:
            return text
    return ''


def _post_json(url: str, body: Dict[str, Any], timeout: float = 1.5, repo_root: Optional[Path] = None) -> Dict[str, Any]:
    headers = {'Content-Type': 'application/json', 'Accept': 'application/json'}
    token = _api_token(repo_root or Path(__file__).resolve().parents[2])
    if token:
        headers['X-Step0-Token'] = token
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode('utf-8'),
        headers=headers,
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {'delivered': True, 'status_code': resp.status, 'body': json.loads(resp.read().decode('utf-8') or '{}')}
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return {'delivered': False, 'error': str(exc)}


def _get_json(url: str, timeout: float = 1.5, repo_root: Optional[Path] = None) -> Dict[str, Any]:
    headers = {'Accept': 'application/json'}
    token = _api_token(repo_root or Path(__file__).resolve().parents[2])
    if token:
        headers['X-Step0-Token'] = token
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as resp:
            return {'delivered': True, 'status_code': resp.status, 'body': json.loads(resp.read().decode('utf-8') or '{}')}
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return {'delivered': False, 'error': str(exc)}


def _local_store(repo_root: Path):
    """Import FactoryDBStore from the step0 tree when available (offline agents)."""
    step0 = repo_root / 'paper new nov' / 'step0'
    if str(step0) not in sys.path:
        sys.path.insert(0, str(step0))
    try:
        from db_store import FactoryDBStore  # noqa: PLC0415
        return FactoryDBStore(repo_root=repo_root)
    except Exception:
        return None


def send_presence_heartbeat(
    *,
    api_base: str = DEFAULT_API_BASE,
    skip_http: bool = False,
    subject: str = '',
    step: str = '',
    current_action: str = '',
    status: str = 'ACTIVE',
    repo_root: Optional[Path] = None,
) -> Dict[str, Any]:
    """Non-blocking best-effort heartbeat; never raises into the tool flow."""
    ident = _presence_defaults()
    body = {
        'agent_name': ident['agent_name'],
        'machine_id': ident['machine_id'],
        'subject': subject,
        'step': step,
        'current_action': current_action,
        'status': status,
    }
    if not skip_http and api_base:
        res = _post_json(api_base.rstrip('/') + '/api/v2/presence/heartbeat', body, repo_root=repo_root)
        if res.get('delivered'):
            return {'ok': True, 'transport': 'http', 'presence': body}
    store = _local_store(repo_root or Path(__file__).resolve().parents[2])
    if store is not None:
        try:
            store.heartbeat_presence(
                agent_name=body['agent_name'],
                machine_id=body['machine_id'],
                subject_slug=subject,
                step=step,
                current_action=current_action,
                status=status,
            )
            return {'ok': True, 'transport': 'db_store', 'presence': body}
        except Exception as exc:  # noqa: BLE001
            return {'ok': False, 'transport': 'db_store', 'error': str(exc)}
    return {'ok': False, 'transport': 'none', 'presence': body}


def fetch_open_work_items(
    *,
    api_base: str = DEFAULT_API_BASE,
    skip_http: bool = False,
    subject: str = '',
    repo_root: Optional[Path] = None,
) -> List[Dict[str, Any]]:
    """Return OPEN work_inbox items for the active subject (never raises)."""
    query = '/api/v2/work-inbox?status=OPEN'
    if subject:
        query += '&subject=' + urllib.parse.quote(subject)
    if not skip_http and api_base:
        res = _get_json(api_base.rstrip('/') + query, repo_root=repo_root)
        if res.get('delivered'):
            return list((res.get('body') or {}).get('items') or [])
    store = _local_store(repo_root or Path(__file__).resolve().parents[2])
    if store is not None:
        try:
            return store.list_work_inbox(subject_slug=subject or None, status='OPEN')
        except Exception:
            return []
    return []


def format_work_inbox_notice(items: List[Dict[str, Any]]) -> str:
    if not items:
        return ''
    lines = [f'[WORK INBOX] {len(items)} OPEN item(s) for you:']
    for it in items:
        lines.append(
            f"- {it.get('id')} {it.get('task_type')} on {it.get('target_type')}:{it.get('target_id') or '-'}"
            f" :: {str(it.get('owner_note') or '')[:140]}"
        )
    lines.append('Run /work-inbox (or get_work_inbox) to claim and execute them.')
    return '\n'.join(lines)


def _read_stdin_payload() -> Dict[str, Any]:
    """Read a Claude Code hook JSON payload from stdin, or {} when absent."""
    try:
        if sys.stdin is None or sys.stdin.isatty():
            return {}
        raw = sys.stdin.read()
    except (OSError, ValueError):
        return {}
    if not str(raw or '').strip():
        return {}
    try:
        payload = json.loads(raw)
    except ValueError:
        return {}
    return payload if isinstance(payload, dict) else {}


def main(argv: Optional[List[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    # Hook mode (no CLI args): enrich defaults from the stdin JSON payload.
    if not argv:
        try:
            payload = _read_stdin_payload()
            if payload:
                tool_input = payload.get('tool_input') or {}
                if not isinstance(tool_input, dict):
                    tool_input = {}
                slug = str(tool_input.get('slug') or payload.get('slug') or '')
                argv = [
                    '--tool-name', str(payload.get('tool_name') or ''),
                    '--target-path', str(tool_input.get('file_path') or tool_input.get('notebook_path') or ''),
                    '--slug', slug,
                ]
        except Exception:  # noqa: BLE001
            argv = []
    parser = argparse.ArgumentParser(description='Emit Universal Book Studio PostToolUse heartbeat/event')
    parser.add_argument('--event-type', default='tool.post_use')
    parser.add_argument('--agent-id', default=os.environ.get('STUDIO_AGENT_ID', 'agent'))
    parser.add_argument('--mode', choices=['book', 'webapp'], default='webapp')
    parser.add_argument('--severity', choices=['info', 'warn', 'error'], default='info')
    parser.add_argument('--slug', default='')
    parser.add_argument('--workspace-id', default='')
    parser.add_argument('--job-id', default='')
    parser.add_argument('--tool-name', default='')
    parser.add_argument('--target-path', default='')
    parser.add_argument('--duration-ms', type=float, default=0.0)
    parser.add_argument('--status', default='ok')
    parser.add_argument('--summary', default='')
    parser.add_argument('--payload-json', default='{}')
    parser.add_argument('--api-url', default=DEFAULT_API_BASE)
    parser.add_argument('--skip-http', action='store_true')
    parser.add_argument('--skip-db', action='store_true')
    args = parser.parse_args(argv)

    extra = json.loads(args.payload_json) if args.payload_json else {}
    event = build_event_payload(
        event_type=args.event_type,
        agent_id=args.agent_id,
        mode=args.mode,
        severity=args.severity,
        slug=args.slug or None,
        workspace_id=args.workspace_id or None,
        job_id=args.job_id or None,
        tool_name=args.tool_name,
        target_path=args.target_path,
        duration_ms=args.duration_ms,
        status=args.status,
        summary=args.summary,
        extra_payload=extra,
    )
    result = emit_event(
        event,
        api_base=args.api_url,
        skip_http=args.skip_http,
        try_db_store=not args.skip_db,
    )
    # (a) Non-blocking presence heartbeat for this agent/machine.
    heartbeat = send_presence_heartbeat(
        api_base=args.api_url,
        skip_http=args.skip_http,
        subject=args.slug,
        step='',
        current_action=(args.tool_name or args.event_type),
        repo_root=Path(__file__).resolve().parents[2],
    )
    # (b) Surface any NEW OPEN Work Inbox items straight into the agent's output.
    inbox_items = fetch_open_work_items(
        api_base=args.api_url,
        skip_http=args.skip_http,
        subject=args.slug,
        repo_root=Path(__file__).resolve().parents[2],
    )
    notice = format_work_inbox_notice(inbox_items)
    out = {'ok': result.get('ok', False), 'event_delivery': result.get('delivery'), 'presence': heartbeat, 'work_inbox_open': len(inbox_items)}
    if notice:
        out['work_inbox_notice'] = notice
    print(json.dumps(out, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
