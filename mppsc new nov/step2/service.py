"""Step 2 Stage 2B service layer.

Deterministic local service for Step 2: gates all work on the Station 1
acceptance record (acceptance_status == ACCEPTED_M4 and is_accepted_toc is
True), serializes build/export with a non-blocking lock (concurrent requests
fail with BusyError, the HTTP 409 equivalent), writes every file atomically,
and routes AI maps through the vetted free_model_router only.

Post endpoints that expose this service over HTTP must enforce auth() plus
the X-Step0-Token / Origin same-origin check before calling mutating
methods; csrf_check() below is the token/origin precheck. No keys, secrets,
or credentials are stored, logged, or returned. Absolute paths and full
source text never appear in responses.

Every API response keeps acceptance false and step3_status 'HELD'.

Only ASCII hyphens are used in this file; no en-dash (U+2013) or em-dash
(U+2014) characters appear anywhere.
"""

import hashlib
import json
import os
import re
import secrets
import sys
import threading
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

try:
    from step0.free_model_router import free_model_options, route_free_completion
except ImportError:
    _PROJECT = Path(__file__).resolve().parent.parent
    if str(_PROJECT) not in sys.path:
        sys.path.insert(0, str(_PROJECT))
    from step0.free_model_router import free_model_options, route_free_completion

try:
    import ai_lane
except ImportError:
    _PROJECT = Path(__file__).resolve().parent
    if str(_PROJECT) not in sys.path:
        sys.path.insert(0, str(_PROJECT))
    import ai_lane

try:
    from step0.ide_bridge import dispatch as ide_dispatch
except ImportError:
    _PROJECT = Path(__file__).resolve().parent.parent
    if str(_PROJECT) not in sys.path:
        sys.path.insert(0, str(_PROJECT))
    from step0.ide_bridge import dispatch as ide_dispatch

try:
    from passage_collector import find_accepted_station, load_skeleton, collect_passages, extract_passages, verify_reconstruction
except ImportError:
    pass

try:
    from ourdata_builder import build_ourdata, write_chapter_markdown
except ImportError:
    pass

ACCEPTED_STATUS = 'ACCEPTED_M4'
SCHEMA_VERSION = 'step2.service.v1'
STATE_FILE = 'state.json'
PROPOSALS_FILE = 'proposals.json'
OUR_DATA_FILE = 'our_data.json'
GATE_FILE = 'gate.json'
EXPORT_FILE = 'station-packet.json'
MAX_PROMPT_CHARS = 40000
MAX_BOOK_ID_LEN = 120
BOOK_ID_RE = re.compile(r'^[A-Za-z0-9._-]+$')
MODEL_SELECTOR_RE = re.compile(r'^[A-Za-z0-9_-]+::[A-Za-z0-9_.:-]+$')

STATION1_CANDIDATES = (
    'runtime/step1/skeleton.json',
    'runtime/step1/state.json',
    'step1/runtime/step1/skeleton.json',
    'step1/runtime/step1/state.json',
)


class BusyError(Exception):
    """A build or export is already running; the concurrent request must not block."""


class GateError(Exception):
    """Step 2 is blocked until the Station 1 acceptance gate passes."""


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(payload) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    temp.write_bytes(data)
    os.replace(temp, path)


def atomic_write_json(path: Path, payload) -> None:
    atomic_write_bytes(path, (canonical_json(payload) + '\n').encode('utf-8'))


def read_json_file(path: Path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


@dataclass
class StationState:
    book_id: str
    status: str = 'IDLE'
    current_step: str = ''
    total_passages: int = 0
    total_claims: int = 0
    total_conflicts: int = 0
    total_omissions: int = 0
    acceptance: bool = False
    step3_status: str = 'HELD'


class Step2Service:
    def __init__(self, workspace_root: Path):
        self.root = Path(workspace_root)
        self.runtime = self.root / 'runtime' / 'step2'
        self.books_dir = self.runtime / 'books'
        self.runtime.mkdir(parents=True, exist_ok=True)
        self.books_dir.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()

    # ---------- gate ----------
    def check_gate(self) -> tuple[bool, str]:
        """Return (True, '') when Station 1 is accepted.

        Otherwise return (False, 'STEP1_NOT_ACCEPTED: ...').
        Station 1 is accepted when its skeleton/state record carries
        acceptance_status == ACCEPTED_M4 and is_accepted_toc is True.
        """
        for relative in STATION1_CANDIDATES:
            data = read_json_file(self.root / relative, None)
            if not isinstance(data, dict):
                continue
            if 'acceptance_status' not in data or 'is_accepted_toc' not in data:
                continue
            status = data.get('acceptance_status')
            accepted_toc = data.get('is_accepted_toc')
            if status == ACCEPTED_STATUS and accepted_toc is True:
                self._record_gate(status, accepted_toc)
                return (True, '')
            reason = 'Station 1 acceptance_status is ' + str(status) + \
                '; is_accepted_toc is ' + str(accepted_toc)
            self._record_gate(status, accepted_toc)
            return (False, 'STEP1_NOT_ACCEPTED: ' + reason)
        self._record_gate(None, None)
        return (False, 'STEP1_NOT_ACCEPTED: no Station 1 acceptance record found')

    def _record_gate(self, status, accepted_toc):
        try:
            atomic_write_json(self.runtime / GATE_FILE, dict(
                acceptance_status=status,
                is_accepted_toc=accepted_toc,
                checked_at=utc_now(),
            ))
        except OSError:
            pass

    def _require_gate(self) -> None:
        ok, reason = self.check_gate()
        if not ok:
            raise GateError(reason or 'STEP1_NOT_ACCEPTED')

    # ---------- book helpers ----------
    def _validate_book_id(self, book_id: str) -> None:
        if not isinstance(book_id, str) or not book_id:
            raise ValueError('book_id is required')
        if len(book_id) > MAX_BOOK_ID_LEN or not BOOK_ID_RE.match(book_id):
            raise ValueError('book_id is invalid')

    def _book_dir(self, book_id: str) -> Path:
        return self.books_dir / book_id

    def _default_state(self, book_id: str) -> dict:
        return dict(book_id=book_id, status='IDLE', current_step='', build_id='',
                    total_passages=0, total_claims=0, total_conflicts=0,
                    total_omissions=0, updated_at=utc_now())

    def _read_state(self, book_id: str):
        return read_json_file(self._book_dir(book_id) / STATE_FILE, None)

    def _write_state(self, book_id: str, state: dict) -> None:
        atomic_write_json(self._book_dir(book_id) / STATE_FILE, state)

    def _read_proposals(self, book_id: str) -> list:
        data = read_json_file(self._book_dir(book_id) / PROPOSALS_FILE, None)
        return data if isinstance(data, list) else []

    def _write_proposals(self, book_id: str, proposals: list) -> None:
        atomic_write_json(self._book_dir(book_id) / PROPOSALS_FILE, proposals)

    def _load_our_data(self, book_id: str):
        return read_json_file(self._book_dir(book_id) / OUR_DATA_FILE, None)

    def _load_acceptance(self) -> dict:
        """Load acceptance.json from the accepted station."""
        for relative in STATION1_CANDIDATES:
            data = read_json_file(self.root / relative, None)
            if isinstance(data, dict) and 'acceptance_status' in data:
                if data.get('acceptance_status') == ACCEPTED_STATUS and data.get('is_accepted_toc') is True:
                    return data
        return {}

    # ---------- public API ----------
    def start_build(self, book_id: str) -> str:
        """Start a build for book_id and return its build_id.

        Raises BusyError when a build or export is already running (HTTP 409
        equivalent). Raises GateError when the Station 1 gate has not passed.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        if not self._lock.acquire(blocking=False):
            raise BusyError('A build or export is already running. Wait for it to finish.')
        try:
            state = self._read_state(book_id) or self._default_state(book_id)
            build_id = 'build_' + uuid.uuid4().hex
            state.update(dict(
                book_id=book_id,
                status='RUNNING',
                current_step='build',
                build_id=build_id,
                updated_at=utc_now(),
            ))
            self._write_state(book_id, state)
            return build_id
        finally:
            self._lock.release()

    def get_state(self, book_id: str) -> dict:
        """Return station state without exposing paths or secrets."""
        self._validate_book_id(book_id)
        state = self._read_state(book_id)
        data = self._load_our_data(book_id)
        if isinstance(data, dict):
            counts = data.get('counts') if isinstance(data.get('counts'), dict) else {}
            passage_map = data.get('passage_map') if isinstance(data.get('passage_map'), dict) else {}
            if state is None:
                state = self._default_state(book_id)
            state['total_passages'] = sum(len(item) for item in passage_map.values()
                                          if isinstance(item, list))
            for key in ('total_claims', 'total_conflicts', 'total_omissions'):
                value = counts.get(key)
                if isinstance(value, int) and not isinstance(value, bool):
                    state[key] = value
        else:
            state = state or self._default_state(book_id)
        return dict(
            book_id=state.get('book_id', book_id),
            status=state.get('status') or 'IDLE',
            current_step=state.get('current_step') or '',
            total_passages=int(state.get('total_passages') or 0),
            total_claims=int(state.get('total_claims') or 0),
            total_conflicts=int(state.get('total_conflicts') or 0),
            total_omissions=int(state.get('total_omissions') or 0),
            acceptance=False,
            step3_status='HELD',
        )

    def get_tree(self, book_id: str) -> dict:
        """Return accepted nodes with coverage badges and gap IDs."""
        self._validate_book_id(book_id)
        self._require_gate()
        acceptance = self._load_acceptance()
        station_dir = None
        for relative in STATION1_CANDIDATES:
            candidate = self.root / relative
            if candidate.is_file():
                station_dir = candidate.parent
                break
        if not station_dir:
            raise GateError('STEP1_NOT_ACCEPTED: no accepted station found')
        skeleton = load_skeleton(station_dir)
        nodes = skeleton.get('nodes', []) if isinstance(skeleton, dict) else []
        data = self._load_our_data(book_id)
        placement_map = {}
        if isinstance(data, dict):
            for pl in data.get('placements', []):
                placement_map.setdefault(pl.get('node_id', ''), []).append(pl.get('placement_id', ''))
        conflict_map = {}
        if isinstance(data, dict):
            for c in data.get('conflicts', []):
                # would need to trace through claims to node
                pass
        result_nodes = []
        for node in nodes:
            if not isinstance(node, dict):
                continue
            node_id = node.get('id', '')
            status = node.get('status', '')
            result_nodes.append({
                'node_id': node_id,
                'title': node.get('title', ''),
                'level': node.get('level', 0),
                'status': status,
                'placement_count': len(placement_map.get(node_id, [])),
                'has_conflicts': node_id in conflict_map,
                'gap': status != 'COVERED',
            })
        return dict(nodes=result_nodes)

    def get_node(self, book_id: str, node_id: str, limit: int = 50, offset: int = 0) -> dict:
        """Return paginated placements, claims, mentions, tables, figures for one node."""
        self._validate_book_id(book_id)
        self._require_gate()
        if not isinstance(node_id, str) or not node_id:
            raise ValueError('node_id is required')
        if limit > 200:
            limit = 200
        data = self._load_our_data(book_id)
        if not isinstance(data, dict):
            return dict(node_id=node_id, placements=[], claims=[], mentions={'date': [], 'name': [], 'number': []},
                        tables=[], figures=[], total=0)
        placements = [p for p in data.get('placements', []) if p.get('node_id') == node_id]
        claims = [c for c in data.get('claims', []) if c.get('node_id') == node_id]
        tables = [t for t in data.get('tables', []) if any(p.get('block_id') == t.get('block_id') for p in placements)]
        figures = [f for f in data.get('figures', []) if any(p.get('block_id') == f.get('block_id') for p in placements)]
        mentions = data.get('mention_index', {'date': [], 'name': [], 'number': []})
        total = len(placements)
        return dict(
            node_id=node_id,
            placements=placements[offset:offset+limit],
            claims=claims[offset:offset+limit],
            mentions=mentions,
            tables=tables[offset:offset+limit],
            figures=figures[offset:offset+limit],
            total=total,
            limit=limit,
            offset=offset,
        )

    def run_build(self, book_id: str, node_ids: list[str] | None = None, book_ids: list[str] | None = None) -> dict:
        """Run deterministic build for selected accepted nodes or books.

        Raises BusyError if lock held, GateError if gate not passed.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        if not self._lock.acquire(blocking=False):
            raise BusyError('A build or export is already running. Wait for it to finish.')
        try:
            state = self._read_state(book_id) or self._default_state(book_id)
            state.update(dict(
                book_id=book_id,
                status='RUNNING',
                current_step='build',
                build_id='build_' + uuid.uuid4().hex,
                updated_at=utc_now(),
            ))
            self._write_state(book_id, state)

            # Find accepted station
            station_dir = None
            for relative in STATION1_CANDIDATES:
                candidate = self.root / relative
                if candidate.is_file():
                    station_dir = candidate.parent
                    break
            if not station_dir:
                raise GateError('STEP1_NOT_ACCEPTED: no accepted station found')

            acceptance = self._load_acceptance()

            # For now, use the first book's paths (simplified)
            book_dir = self._book_dir(book_id)
            book_md = book_dir / 'book.md'
            pages_json = book_dir / 'pages.json'

            if not book_md.is_file() or not pages_json.is_file():
                raise GateError('STEP0_EVIDENCE_MISSING: book.md or pages.json not found for book')

            passages = extract_passages(
                load_skeleton(station_dir),
                book_md,
                pages_json,
                source_id=book_id,
                step0_job_id='unknown',
                book_title='Unknown',
                edition=None,
                edition_status='UNVERIFIED',
                source_pdf_sha256='',
                book_md_sha256=sha256_bytes(book_md.read_bytes()),
                pages_sha256=sha256_bytes(pages_json.read_bytes()),
            )

            write_passages_jsonl(passages, book_dir / 'passages.jsonl')
            verified, recon_sha256 = verify_reconstruction(passages, book_md)

            build_result = build_ourdata(passages, load_skeleton(station_dir), acceptance, book_dir / OUR_DATA_FILE)

            # Write chapter markdown
            our_data = self._load_our_data(book_id)
            if isinstance(our_data, dict):
                write_chapter_markdown(our_data, book_dir / 'placement.md')

            state.update(dict(
                status='COMPLETED',
                current_step='built',
                total_passages=build_result.get('total_passages', 0),
                total_claims=build_result.get('total_claims', 0),
                total_conflicts=build_result.get('total_conflicts', 0),
                total_omissions=build_result.get('total_omissions', 0),
                updated_at=utc_now(),
            ))
            self._write_state(book_id, state)

            return dict(
                build_id=state['build_id'],
                book_id=book_id,
                verified=verified,
                reconstruction_sha256=recon_sha256,
                **build_result,
            )
        finally:
            self._lock.release()

    def run_ai_map(self, book_id: str, lane: str, prompt_text: str,
                   node_excerpts: list[dict] | None = None,
                   disclosure_approved: bool = False,
                   preferred_model: str | None = None,
                   node_id: str = '',
                   mode: str = 'file',
                   target: str = '',
                   prompt_kind: str = 'step2-placement',
                   note: str = '') -> dict:
        """Run AI lane A or B and return a proposal dict.

        Lane A: free API mapping with disclosure consent.
        Lane B: desktop IDE dispatch.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        book_dir = self._book_dir(book_id)

        if lane == 'A':
            proposals = ai_lane.run_lane_a(
                book_id=book_id,
                prompt_text=prompt_text,
                node_excerpts=node_excerpts or [],
                disclosure_approved=disclosure_approved,
                preferred_model=preferred_model,
            )
        elif lane == 'B':
            proposals = ai_lane.run_lane_b(
                book_id=book_id,
                node_id=node_id,
                prompt_kind=prompt_kind,
                mode=mode,
                target=target,
                note=note,
            )
        else:
            raise ValueError('lane must be "A" or "B"')

        ai_lane.store_proposal(book_dir, proposals)
        return proposals

    def apply_ai_maps(self, book_id: str, proposal_ids: list[str]) -> dict:
        """Apply selected AI proposals. Returns count of applied and skipped."""
        self._validate_book_id(book_id)
        self._require_gate()
        book_dir = self._book_dir(book_id)
        try:
            return ai_lane.apply_ai_maps(book_dir, proposal_ids)
        except FileNotFoundError:
            return dict(applied=0, skipped=0)

    # Alias for backward compatibility with tests
    def apply_ai_map(self, book_id: str, proposal_id: str) -> bool:
        """Apply a single AI proposal. Returns True if applied, False otherwise."""
        result = self.apply_ai_maps(book_id, [proposal_id])
        return result.get('applied', 0) > 0

    def get_model_options(self) -> dict:
        """Return verified free models for Lane A."""
        return free_model_options()

    def get_ide_targets(self) -> dict:
        """Return Lane B target list (read only)."""
        return ai_lane.list_ide_targets()

    def ide_dispatch(self, book_id: str, node_id: str, prompt_kind: str,
                     mode: str, target: str, note: str = '') -> dict:
        """Dispatch a prompt to a desktop IDE target (Lane B direct dispatch).

        Does not create or store a proposal. Returns the raw dispatch result.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        if mode not in ('file', 'draft', 'send'):
            raise ValueError('mode must be file, draft, or send')
        if target and not re.match(r'^[A-Za-z0-9_.:-]{1,120}$', target):
            raise ValueError('Invalid target id')
        payload = dict(
            prompt_kind=prompt_kind,
            mode=mode,
            target=target,
            book_id=book_id,
            node_id=node_id,
            note=note,
        )
        return ide_dispatch(None, payload)

    def export_station(self, book_id: str) -> bytes:
        """Export the station packet as bytes. Intended for POST-only endpoints.

        Raises BusyError when a build or export is already running (HTTP 409
        equivalent). Raises GateError when the Station 1 gate has not passed.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        if not self._lock.acquire(blocking=False):
            raise BusyError('A build or export is already running. Wait for it to finish.')
        try:
            packet = dict(
                schema_version=SCHEMA_VERSION,
                book_id=book_id,
                exported_at=utc_now(),
                state=self.get_state(book_id),
                conflicts=self.get_conflicts(book_id),
                omissions=self.get_omissions(book_id),
                acceptance=False,
                step3_status='HELD',
            )
            data = (canonical_json(packet) + '\n').encode('utf-8')
            target = self._book_dir(book_id) / 'export' / EXPORT_FILE
            atomic_write_bytes(target, data)
            return data
        finally:
            self._lock.release()

    def get_conflicts(self, book_id: str) -> list[dict]:
        """Return the conflict register for book_id."""
        self._validate_book_id(book_id)
        data = self._load_our_data(book_id)
        if isinstance(data, dict) and isinstance(data.get('conflicts'), list):
            return [dict(item) for item in data['conflicts'] if isinstance(item, dict)]
        state = self._read_state(book_id) or {}
        return [dict(item) for item in (state.get('conflicts') or []) if isinstance(item, dict)]

    def get_omissions(self, book_id: str) -> list[dict]:
        """Return the omission register for book_id."""
        self._validate_book_id(book_id)
        data = self._load_our_data(book_id)
        if isinstance(data, dict) and isinstance(data.get('omissions'), list):
            return [dict(item) for item in data['omissions'] if isinstance(item, dict)]
        state = self._read_state(book_id) or {}
        return [dict(item) for item in (state.get('omissions') or []) if isinstance(item, dict)]

    def get_file(self, book_id: str, name: str) -> bytes | None:
        """Return allowlisted packet file content as bytes."""
        self._validate_book_id(book_id)
        allowed = {
            'our_data.json': self._book_dir(book_id) / OUR_DATA_FILE,
            'placement.md': self._book_dir(book_id) / 'placement.md',
            'passages.jsonl': self._book_dir(book_id) / 'passages.jsonl',
            'station-packet.json': self._book_dir(book_id) / 'export' / EXPORT_FILE,
        }
        if name not in allowed:
            return None
        path = allowed[name]
        if not path.is_file():
            return None
        try:
            return path.read_bytes()
        except OSError:
            return None


def csrf_check(headers, csrf_token: str) -> bool:
    """Same-origin precheck for POST endpoints.

    Returns True only when the Origin host matches the Host header (when an
    Origin is present) and the X-Step0-Token equals csrf_token. Header lookup
    is case-insensitive. No secret is ever returned.
    """
    origin = headers.get('Origin')
    host = headers.get('Host')
    if origin and host and urlparse(origin).netloc != host:
        return False
    token = headers.get('X-Step0-Token', '')
    return secrets.compare_digest(token, str(csrf_token or ''))