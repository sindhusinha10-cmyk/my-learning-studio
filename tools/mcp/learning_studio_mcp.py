"""Local Vendor-Neutral MCP Server & Tool Core (tools/mcp/learning_studio_mcp.py).

Exposes the canonical Universal Book Studio tools backed by FactoryDBStore + .studio/
for Kilo, Aniket, Qoder, Researcher 2, and any MCP-capable coding agent.
Mirrored 1-to-1 by tools/studio_cli.py.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
STEP0_DIR = REPO_ROOT / 'paper new nov' / 'step0'
HOOKS_DIR = REPO_ROOT / '.studio' / 'hooks'
if not HOOKS_DIR.is_dir():
    HOOKS_DIR = REPO_ROOT / 'studio' / 'hooks'
for d in (STEP0_DIR, HOOKS_DIR):
    if str(d) not in sys.path:
        sys.path.insert(0, str(d))

from db_store import FactoryDBStore, to_repo_relative_posix, validate_subject_slug  # noqa: E402
from pre_tool_use import inspect_write  # noqa: E402


class LearningStudioMCP:
    """Core tool implementation shared by MCP server and studio_cli."""

    def __init__(self, repo_root: Optional[Path] = None, sqlite_path: Optional[Path] = None) -> None:
        self.repo_root = Path(repo_root or REPO_ROOT).resolve()
        self.store = FactoryDBStore(repo_root=self.repo_root, sqlite_path=sqlite_path)
        self.studio_dir = self.repo_root / '.studio'

    def get_mission_brief(self, mode: str = 'webapp', subject: str = '', spec_id: str = '003') -> Dict[str, Any]:
        mode_clean = mode.strip().lower()
        if mode_clean not in ('book', 'webapp'):
            raise ValueError(f'Invalid mode: {mode!r} (expected book or webapp)')
        north_star = self.studio_dir / 'NORTH-STAR.md'
        skill_map = {
            'book': ['book-craft.md', 'visual-svg-composer.md', 'qa-and-judging.md'],
            'webapp': ['webapp-engineering.md', 'qa-and-judging.md'],
        }
        skills_loaded = [
            f'.studio/skills/{name}'
            for name in skill_map[mode_clean]
            if (self.studio_dir / 'skills' / name).exists()
        ]
        summary: Dict[str, Any] = {
            'mode': mode_clean,
            'spec_id': spec_id,
            'north_star_path': '.studio/NORTH-STAR.md',
            'north_star': north_star.read_text(encoding='utf-8') if north_star.exists() else '',
            'skills': skills_loaded,
            'active_locks': self.store.list_active_locks(subject_slug=subject or None),
        }
        if subject:
            slug = validate_subject_slug(subject)
            summary['subject_summary'] = self.store.get_subject_summary(slug)
            summary['open_suggestions'] = self.store.list_suggestions(subject_slug=slug, status='OPEN')
            summary['open_quarantine_tickets'] = self.store.list_quarantine_tickets(subject_slug=slug, status='OPEN')
        return summary

    def claim_lock(self, resource_id: str, agent_name: str, ttl_seconds: int = 900, subject: str = '', step: str = '') -> Dict[str, Any]:
        return self.store.claim_lock(
            resource_id=resource_id,
            owner_agent=agent_name,
            ttl_seconds=ttl_seconds,
            lock_kind='resource',
            subject_slug=subject,
            step=step,
        )

    def release_lock(self, resource_id: str, agent_name: str) -> Dict[str, Any]:
        return self.store.release_lock(resource_id=resource_id, owner_agent=agent_name)

    def open_live_job(self, agent_name: str, mode: str, subject: str, step: str, substep: str, total_items: int = 0) -> Dict[str, Any]:
        job = self.store.create_job(job_type=f'{mode}:{step}', subject_slug=subject, step=step, message=f'{agent_name} started {substep}')
        ev = self.store.emit_job_event(
            job_id=job['job_id'],
            subject_slug=subject,
            step=step,
            substep=substep,
            status='RUNNING',
            progress_pct=5,
            agent_name=agent_name,
            total_items=total_items,
            detail=f'Opened {mode} job by {agent_name}',
        )
        return {'job': job, 'opening_event': ev}

    def emit_live_event(
        self,
        job_id: str,
        subject: str,
        step: str,
        substep: str,
        status: str,
        progress_pct: int,
        message: str,
        agent_name: str = '',
        current_item: str = '',
        total_items: int = 0,
    ) -> Dict[str, Any]:
        return self.store.emit_job_event(
            job_id=job_id,
            subject_slug=subject,
            step=step,
            substep=substep,
            status=status,
            progress_pct=progress_pct,
            agent_name=agent_name,
            current_item=current_item,
            total_items=total_items,
            detail=message,
        )

    def save_artifact(self, subject: str, step: str, relative_path: str, content: str, agent_name: str) -> Dict[str, Any]:
        slug = validate_subject_slug(subject)
        clean_rel = to_repo_relative_posix(relative_path, self.repo_root)
        target = self.repo_root / 'work' / 'subjects' / slug / step / clean_rel
        guard = inspect_write(str(target), content, allow_owner_signature=False)
        if not guard['allowed']:
            raise ValueError(f"PreToolUse guardrail blocked write: {guard['violations']}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')
        sha = hashlib.sha256(content.encode('utf-8')).hexdigest()
        return {
            'saved': True,
            'path': to_repo_relative_posix(target, self.repo_root),
            'sha256': sha,
            'agent': agent_name,
        }

    def record_suggestion(self, subject: str, step: str, category: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return self.store.record_suggestion(validate_subject_slug(subject), step, category, payload)

    def resolve_suggestion(self, suggestion_id: str, action: str) -> Dict[str, Any]:
        return self.store.resolve_suggestion(suggestion_id, action)

    def create_quarantine_ticket(self, subject: str, file_path: str, reason_code: str, detail: str = '', assigned_to: str = 'owner') -> Dict[str, Any]:
        return self.store.create_quarantine_ticket(validate_subject_slug(subject), file_path, reason_code, detail, assigned_to)

    def save_checkpoint(self, subject: str, step: str, chapter_id: str, status: str = 'DONE', **kwargs: Any) -> Dict[str, Any]:
        return self.store.save_chapter_checkpoint(validate_subject_slug(subject), step, chapter_id, status=status, **kwargs)

    def record_handoff(self, from_agent: str, summary: str, to_agent: str = '', mode: str = 'webapp', subject: str = '', step: str = '', files_touched: Optional[Iterable[str]] = None, tests_passed: Optional[Iterable[str]] = None, open_blockers: Optional[Iterable[str]] = None, released_locks: Optional[Iterable[str]] = None) -> Dict[str, Any]:
        return self.store.record_handoff(
            from_agent=from_agent,
            summary=summary,
            to_agent=to_agent,
            mode=mode,
            subject_slug=subject,
            step=step,
            files_touched=files_touched,
            tests_passed=tests_passed,
            open_blockers=open_blockers,
            released_locks=released_locks,
        )

    def request_owner_gate(self, subject: str, gate_name: str, artifact_sha256: str = '', notes: str = '') -> Dict[str, Any]:
        # Strictly sets PENDING_M4_REVIEW; never auto-accepts.
        return self.store.set_owner_gate(
            subject_slug=validate_subject_slug(subject),
            gate_name=gate_name,
            status='PENDING_M4_REVIEW',
            accepted_by='',
            artifact_sha256=artifact_sha256,
            notes=notes or 'Awaiting manual Owner review',
        )

    # ------------------------------------------------------------------
    # Zero-Prompt Work Inbox & Live Presence (Migration 005)
    # ------------------------------------------------------------------
    def get_work_inbox(self, subject: str = '', status: str = 'OPEN') -> Dict[str, Any]:
        items = self.store.list_work_inbox(
            subject_slug=validate_subject_slug(subject) if subject else None,
            status=status or None,
        )
        return {'count': len(items), 'items': items}

    def claim_work_item(self, item_id: str, agent_name: str, ttl_seconds: int = 900) -> Dict[str, Any]:
        return self.store.claim_work_item(item_id, agent_name, ttl_seconds=ttl_seconds)

    def start_work_item(self, item_id: str, agent_name: str) -> Dict[str, Any]:
        return self.store.start_work_item(item_id, agent_name)

    def complete_work_item(
        self,
        item_id: str,
        agent_name: str,
        result_summary: str,
        changed_files: Optional[Iterable[str]] = None,
    ) -> Dict[str, Any]:
        return self.store.complete_work_item(
            item_id,
            agent_name,
            result_summary,
            changed_files=list(changed_files or []),
        )

    def heartbeat_presence(
        self,
        agent_name: str,
        machine_id: str,
        subject: str = '',
        chapter_id: str = '',
        step: str = '',
        current_action: str = '',
        status: str = 'ACTIVE',
    ) -> Dict[str, Any]:
        return self.store.heartbeat_presence(
            agent_name=agent_name,
            machine_id=machine_id,
            subject_slug=subject,
            chapter_id=chapter_id,
            step=step,
            current_action=current_action,
            status=status,
        )


def list_mcp_tools() -> List[str]:
    return [
        'get_mission_brief',
        'claim_lock',
        'release_lock',
        'open_live_job',
        'emit_live_event',
        'save_artifact',
        'record_suggestion',
        'resolve_suggestion',
        'create_quarantine_ticket',
        'save_checkpoint',
        'record_handoff',
        'request_owner_gate',
        'get_work_inbox',
        'claim_work_item',
        'start_work_item',
        'complete_work_item',
        'heartbeat_presence',
    ]
