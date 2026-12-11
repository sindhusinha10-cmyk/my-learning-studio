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
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_API_BASE = os.environ.get('STUDIO_API_URL', 'http://127.0.0.1:8000')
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


def main(argv: Optional[List[str]] = None) -> int:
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
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
