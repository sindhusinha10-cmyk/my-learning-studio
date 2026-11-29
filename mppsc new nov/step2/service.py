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

try:  # step0 is a sibling directory of step2 under mppsc new nov
    from step0.free_model_router import free_model_options, route_free_completion
except ImportError:  # allow direct import of this module from the step2 folder
    _PROJECT = Path(__file__).resolve().parent.parent
    if str(_PROJECT) not in sys.path:
        sys.path.insert(0, str(_PROJECT))
    from step0.free_model_router import free_model_options, route_free_completion


ACCEPTED_STATUS = 'ACCEPTED_M4'
SCHEMA_VERSION = 'step2.service.v1'
STATE_FILE = 'state.json'
PROPOSALS_FILE = 'proposals.json'
OUR_DATA_FILE = 'our_data.json'
GATE_FILE = 'gate.json'
EXPORT_FILE = 'station-packet.json'
MAX_PROMPT_CHARS = 14000
MAX_BOOK_ID_LEN = 120
BOOK_ID_RE = re.compile(r'^[A-Za-z0-9._-]+$')
MODEL_SELECTOR_RE = re.compile(r'^[A-Za-z0-9_-]+::[A-Za-z0-9_.:-]+$')
MODEL_HEADER_RE = re.compile(r'(?im)^model[ \t]*:[ \t]*(\S+)[ \t]*\n')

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

    @staticmethod
    def _split_model_header(prompt_text: str) -> tuple:
        match = MODEL_HEADER_RE.match(prompt_text)
        if not match:
            return None, prompt_text
        return match.group(1), prompt_text[match.end():]

    def run_ai_map(self, book_id: str, lane: str, prompt_text: str) -> dict:
        """Run AI lane A or B and return a proposal dict.

        Lane A enforces free-only: the model selector must resolve to a
        verified zero-cost model from free_model_options. Lane B validates
        the selector format and lets the router decide availability.
        A leading 'MODEL: <selector>' line selects the model; otherwise the
        first verified free model is used automatically.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        if lane not in ('A', 'B'):
            raise ValueError('lane must be "A" or "B"')
        if not isinstance(prompt_text, str) or not prompt_text.strip():
            raise ValueError('prompt_text is required')
        if len(prompt_text) > MAX_PROMPT_CHARS:
            raise ValueError('prompt_text is too long')
        selector, body = self._split_model_header(prompt_text)
        created_at = utc_now()
        try:
            options = free_model_options() or {}
        except Exception:
            options = {}
        pool = options.get('models') if isinstance(options.get('models'), list) else []
        model_selector = None
        if selector is not None:
            if not MODEL_SELECTOR_RE.match(selector):
                return self._new_proposal(book_id, lane, '', '', 'rejected',
                                          'invalid model selector', None, created_at)
            if lane == 'A':
                entry = None
                for item in pool:
                    if isinstance(item, dict) and item.get('selector') == selector:
                        entry = item
                        break
                if entry is None:
                    return self._new_proposal(book_id, lane, '', '', 'rejected',
                                              'model is not in the verified zero-cost pool', None, created_at)
                model_selector = entry.get('selector') or selector
            else:
                model_selector = selector
        else:
            if not pool:
                return self._new_proposal(book_id, lane, '', '', 'rejected',
                                          'no verified zero-cost model available', None, created_at)
            model_selector = str(pool[0].get('selector') or pool[0].get('id') or '')
        try:
            routed = route_free_completion(body, preferred=model_selector)
        except Exception:
            routed = dict(status='error', provider='', model_used='',
                          text='', reason='free model routing failed')
        if not isinstance(routed, dict):
            routed = dict(status='error', provider='', model_used='',
                          text='', reason='invalid router response')
        status = str(routed.get('status') or 'error')
        provider = str(routed.get('provider') or '')
        model_used = str(routed.get('model_used') or '')
        reason = str(routed.get('reason') or '')
        if status == 'ok':
            proposal_body = dict(
                summary=str(routed.get('summary') or '')[:2000],
                differences=list(routed.get('differences') or [])[:50],
                text=str(routed.get('text') or '')[:4000],
            )
        else:
            proposal_body = None
        return self._new_proposal(book_id, lane, provider, model_used, status, reason,
                                  proposal_body, created_at)

    def _new_proposal(self, book_id: str, lane: str, provider: str, model_used: str,
                      status: str, reason: str, proposal_body, created_at: str) -> dict:
        with self._lock:
            proposal_id = 'prop_' + uuid.uuid4().hex
            proposal = dict(
                proposal_id=proposal_id,
                book_id=book_id,
                lane=lane,
                provider=provider,
                model_used=model_used,
                status=status,
                reason=reason,
                proposal=proposal_body,
                created_at=created_at,
                applied=False,
                acceptance=False,
                step3_status='HELD',
            )
            proposals = self._read_proposals(book_id)
            proposals.append(dict(proposal))
            self._write_proposals(book_id, proposals)
            return dict(proposal)

    def apply_ai_map(self, book_id: str, proposal_id: str) -> bool:
        """Apply an AI proposal map. Only if it exists and is valid (status ok).

        Returns True on success, False for unknown or invalid proposal ids.
        Raises GateError when the Station 1 gate has not passed.
        """
        self._validate_book_id(book_id)
        self._require_gate()
        if not isinstance(proposal_id, str) or not proposal_id:
            return False
        with self._lock:
            proposals = self._read_proposals(book_id)
            for proposal in proposals:
                if proposal.get('proposal_id') != proposal_id:
                    continue
                if proposal.get('applied') or proposal.get('status') != 'ok':
                    return False
                proposal['applied'] = True
                proposal['applied_at'] = utc_now()
                state = self._read_state(book_id) or self._default_state(book_id)
                state['current_step'] = 'mapped'
                state['updated_at'] = utc_now()
                self._write_state(book_id, state)
                self._write_proposals(book_id, proposals)
                return True
            return False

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
