"""1-to-1 CLI Mirror for learning-studio-mcp (tools/studio_cli.py).

Allows Kilo, Aniket, Qoder, Researcher 2, or any CLI/IDE agent to invoke the exact same
studio control-plane operations without requiring an MCP transport.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List, Optional

REPO_ROOT = Path(__file__).resolve().parents[1]
MCP_DIR = REPO_ROOT / 'tools' / 'mcp'
if str(MCP_DIR) not in sys.path:
    sys.path.insert(0, str(MCP_DIR))

from learning_studio_mcp import LearningStudioMCP  # noqa: E402
from db_store import load_secrets_env  # noqa: E402


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description='Universal Book Studio CLI (1-to-1 MCP mirror)')
    parser.add_argument('--repo-root', default=str(REPO_ROOT))
    parser.add_argument('--sqlite-path', default='')
    sub = parser.add_subparsers(dest='cmd', required=True)

    p_brief = sub.add_parser('brief')
    p_brief.add_argument('--mode', choices=['book', 'webapp'], default='webapp')
    p_brief.add_argument('--subject', default='')

    p_claim = sub.add_parser('claim-lock')
    p_claim.add_argument('--resource-id', required=True)
    p_claim.add_argument('--agent', required=True)
    p_claim.add_argument('--ttl', type=int, default=900)
    p_claim.add_argument('--subject', default='')
    p_claim.add_argument('--step', default='')

    p_rel = sub.add_parser('release-lock')
    p_rel.add_argument('--resource-id', required=True)
    p_rel.add_argument('--agent', required=True)

    p_sug = sub.add_parser('record-suggestion')
    p_sug.add_argument('--subject', required=True)
    p_sug.add_argument('--step', required=True)
    p_sug.add_argument('--category', required=True)
    p_sug.add_argument('--payload-json', default='{}')

    p_res = sub.add_parser('resolve-suggestion')
    p_res.add_argument('--id', required=True)
    p_res.add_argument('--action', choices=['apply', 'dismiss'], required=True)

    p_qt = sub.add_parser('create-quarantine')
    p_qt.add_argument('--subject', required=True)
    p_qt.add_argument('--file-path', required=True)
    p_qt.add_argument('--reason', required=True)
    p_qt.add_argument('--detail', default='')

    p_ho = sub.add_parser('record-handoff')
    p_ho.add_argument('--from-agent', required=True)
    p_ho.add_argument('--to-agent', default='')
    p_ho.add_argument('--summary', required=True)
    p_ho.add_argument('--mode', default='webapp')
    p_ho.add_argument('--subject', default='')

    p_gate = sub.add_parser('request-owner-gate')
    p_gate.add_argument('--subject', required=True)
    p_gate.add_argument('--gate', required=True)
    p_gate.add_argument('--notes', default='')

    p_inbox = sub.add_parser('get-work-inbox')
    p_inbox.add_argument('--subject', default='')
    p_inbox.add_argument('--status', default='OPEN')

    p_claim_w = sub.add_parser('claim-work-item')
    p_claim_w.add_argument('--id', required=True)
    p_claim_w.add_argument('--agent', required=True)
    p_claim_w.add_argument('--ttl', type=int, default=900)

    p_start_w = sub.add_parser('start-work-item')
    p_start_w.add_argument('--id', required=True)
    p_start_w.add_argument('--agent', required=True)

    p_done_w = sub.add_parser('complete-work-item')
    p_done_w.add_argument('--id', required=True)
    p_done_w.add_argument('--agent', required=True)
    p_done_w.add_argument('--summary', required=True)
    p_done_w.add_argument('--changed-files', nargs='*', default=[])

    p_beat = sub.add_parser('heartbeat-presence')
    p_beat.add_argument('--agent', required=True)
    p_beat.add_argument('--machine', default=os.environ.get('MACHINE_ID', 'local'))
    p_beat.add_argument('--subject', default='')
    p_beat.add_argument('--chapter-id', default='')
    p_beat.add_argument('--step', default='')
    p_beat.add_argument('--action', default='')
    p_beat.add_argument('--status', default='ACTIVE')

    p_prune = sub.add_parser('prune')
    p_prune.add_argument('--days', type=int, default=30)
    p_prune.add_argument('--dry-run', action='store_true')

    args = parser.parse_args(argv)
    load_secrets_env(Path(args.repo_root))
    mcp = LearningStudioMCP(
        repo_root=Path(args.repo_root),
        sqlite_path=Path(args.sqlite_path) if args.sqlite_path else None,
    )

    if args.cmd == 'brief':
        out = mcp.get_mission_brief(mode=args.mode, subject=args.subject)
    elif args.cmd == 'claim-lock':
        out = mcp.claim_lock(args.resource_id, args.agent, ttl_seconds=args.ttl, subject=args.subject, step=args.step)
    elif args.cmd == 'release-lock':
        out = mcp.release_lock(args.resource_id, args.agent)
    elif args.cmd == 'record-suggestion':
        out = mcp.record_suggestion(args.subject, args.step, args.category, json.loads(args.payload_json))
    elif args.cmd == 'resolve-suggestion':
        out = mcp.resolve_suggestion(args.id, args.action)
    elif args.cmd == 'create-quarantine':
        out = mcp.create_quarantine_ticket(args.subject, args.file_path, args.reason, args.detail)
    elif args.cmd == 'record-handoff':
        out = mcp.record_handoff(args.from_agent, args.summary, to_agent=args.to_agent, mode=args.mode, subject=args.subject)
    elif args.cmd == 'request-owner-gate':
        out = mcp.request_owner_gate(args.subject, args.gate, notes=args.notes)
    elif args.cmd == 'get-work-inbox':
        out = mcp.get_work_inbox(args.subject, args.status)
    elif args.cmd == 'claim-work-item':
        out = mcp.claim_work_item(args.id, args.agent, ttl_seconds=args.ttl)
    elif args.cmd == 'start-work-item':
        out = mcp.start_work_item(args.id, args.agent)
    elif args.cmd == 'complete-work-item':
        out = mcp.complete_work_item(args.id, args.agent, args.summary, changed_files=args.changed_files)
    elif args.cmd == 'heartbeat-presence':
        out = mcp.heartbeat_presence(
            args.agent, args.machine,
            subject=args.subject, chapter_id=args.chapter_id, step=args.step,
            current_action=args.action, status=args.status,
        )
    elif args.cmd == 'prune':
        out = mcp.store.prune_expired_data(retention_days=args.days, dry_run=args.dry_run)
    else:
        raise ValueError(f'Unknown command: {args.cmd}')

    print(json.dumps(out, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
