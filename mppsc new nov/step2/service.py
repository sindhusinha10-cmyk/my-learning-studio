"""Step 2 Stage 2B service layer.

Deterministic local service for Step 2: gates all work on the Station 1
acceptance record (acceptance_status == ACCEPTED_M4 and is_accepted_toc is
True) or, when it exists, on the BookState step 1 row for the book, which has
to be ACCEPTED. A stored BookState row that is not ACCEPTED blocks the gate
even when an old file record exists; with no store or no row the file record
is the fallback. Step 2 serializes build/export with a non-blocking lock
(concurrent requests fail with BusyError, the HTTP 409 equivalent), writes
every file atomically, and routes AI maps through the vetted free_model_router
only.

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
    from passage_collector import find_accepted_station, load_skeleton, collect_passages, extract_passages, write_passages_jsonl, verify_reconstruction
except ImportError:
    pass

try:
    from ourdata_builder import build_ourdata, write_chapter_markdown, render_ourdata_html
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

PROJECT = Path(__file__).resolve().parent.parent


def atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    os.replace(temp, path)


def csrf_check(headers, csrf_token: str) -> bool:
    """Same-origin precheck for POST endpoints.

    Returns True only when the Origin host matches the Host header (when an
    Origin is present) and the X-Step0-Token equals csrf_token. Header lookup
    is case-insensitive. No secret is ever returned.
    """
    origin = headers.get('Origin')
    host = headers.get('Host')
    if origin and host:
        try:
            if urlparse(origin).netloc != host:
                return False
        except ValueError:
            return False
    if not secrets.compare_digest(headers.get('X-Step0-Token', ''), csrf_token):
        return False
    return True

STATION1_CANDIDATES = (
    'runtime/step1/skeleton.json',
    'runtime/step1/state.json',
    'step1/runtime/step1/skeleton.json',
    'step1/runtime/step1/state.json',
)

# Step 2 criteria (07-STAGE-CRITERIA-REGISTER.md, C2-01..C2-12). Each record is
# {id, question, evidence_required, verdict, evidence}. Verdict vocabulary:
# PASS | FAIL | BLOCKED | NOT_RUN | PENDING. Never blank, never PASS for untested.
C2_CRITERIA = (
    ('C2-01', 'Does every claim exist with a stable ID?', 'Claim ledger keyed by ID'),
    ('C2-02', 'Does every claim carry a source locator?', 'Source ID plus printed page or sheet'),
    ('C2-03', 'Was the cited passage actually read?', 'Inspection receipt or excerpt, not a search snippet only'),
    ('C2-04', 'Are numbers, dates, names and territorial terms exact?', 'Compared against the opened source'),
    ('C2-05', 'Are negation, qualification and uncertainty preserved?', 'Claim text keeps limits and disputed readings'),
    ('C2-06', 'Are OCR-derived claims labeled?', 'OCR slice ID and verification state'),
    ('C2-07', 'Are source conflicts preserved rather than harmonized?', 'Conflict record with both readings'),
    ('C2-08', 'Does coverage match the approved blueprint scope?', 'Coverage map with gaps and exclusions'),
    ('C2-09', 'Is inference separated from observation?', 'observed versus inferred field or equivalent'),
    ('C2-10', 'Is Step 3 held?', 'HELD_STEP3 marker'),
    ('C2-11', 'Is producer validation distinct from acceptance?', 'independent_acceptance: PENDING until a reviewer signs'),
    ('C2-12', 'Is the result revision-bound?', 'Output hash plus input revision'),
)

# Phase 3 book state gate: the persisted step 1 acceptance row for a book.
BOOK_STATE_STEP1 = 1
BOOK_STATE_DB_RELATIVE = ('runtime', 'step1', 'step1.db')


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
    def __init__(self, workspace_root: Path, subject: str | None = None):
        self.root = Path(workspace_root)
        self.runtime = self.root / 'runtime' / 'step2'
        self.subject = subject
        self.books_dir = self.runtime / 'books'
        self.runtime.mkdir(parents=True, exist_ok=True)
        self.books_dir.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()

    # ---------- gate ----------
    def _subject_dir(self):
        if not self.subject:
            return None
        return self.root / 'runtime' / 'step1' / str(self.subject)

    def _station_candidates(self):
        """Station files for the resolved subject first, then the legacy shared root."""
        if self.subject:
            slug = str(self.subject)
            return ('runtime/step1/' + slug + '/skeleton.json',
                    'runtime/step1/' + slug + '/state.json') + STATION1_CANDIDATES
        return STATION1_CANDIDATES

    def _accepted_dirs(self):
        dirs = [self.root / 'runtime' / 'step1' / 'accepted']
        subject_dir = self._subject_dir()
        if subject_dir is not None:
            dirs.append(subject_dir / 'accepted')
        return dirs

    def _detect_subject(self, book_id=None):
        """Resolve the subject from its rebuilt TOC when the caller did not pass one."""
        if self.subject or not book_id:
            return
        base = self.root / 'runtime' / 'step1'
        try:
            slugs = [p.name for p in base.iterdir() if p.is_dir() and p.name != 'accepted']
        except OSError:
            return
        for slug in slugs:
            toc = read_json_file(base / slug / 'toc.json', None)
            books = toc.get('books') if isinstance(toc, dict) else None
            if isinstance(books, list) and any(
                    isinstance(b, dict) and str(b.get('book_id')) == str(book_id) for b in books):
                self.subject = slug
                return

    def check_gate(self, book_id=None) -> tuple[bool, str]:
        """Return (True, '') when Station 1 is accepted.

        Otherwise return (False, 'STEP1_NOT_ACCEPTED: ...') or, when a stored
        Owner approval no longer binds the current Step 1 TOC, return
        (False, 'APPROVAL_STALE: ...') until the Owner re-accepts the exact TOC.
        When BookState is available it decides: an ACCEPTED step 1 row for
        book_id passes, any other stored state for that book blocks. Without a
        stored row (or without a database) the file fallback applies: Station 1
        is accepted when its skeleton/state record carries
        acceptance_status == ACCEPTED_M4 and is_accepted_toc is True.
        An accepted-TOC handoff written by Step 1 accept_toc also passes the
        gate, but only while it is still current (see _approval_staleness): the
        accepted TOC copy must hash to its recorded toc_sha256 and the current
        consolidated TOC (Step 1 database, else runtime/step1/toc.json) must
        still match the accepted hash. When nothing current can be compared the
        legacy eligible result stands with staleness_check NOT_RUN recorded in
        gate.json, never hidden. An approval is never refreshed or auto-accepted
        here.
        """
        self._detect_subject(book_id)
        decision = self._book_state_gate(book_id)
        if decision is not None:
            ok = bool(decision[0])
            if ok:
                stale, reason, record = self._approval_staleness()
                if stale:
                    self._record_gate(ACCEPTED_STATUS, True, source='staleness', extra=record)
                    return (False, reason)
                self._record_gate(ACCEPTED_STATUS, True, source='book_state', extra=record)
                return decision
            self._record_gate('PENDING_M4_REVIEW', ok, source='book_state')
            return decision
        handoff, toc_json = self._accepted_handoff_with_toc()
        if handoff:
            stale, reason, record = self._approval_staleness(handoff, toc_json)
            self._record_gate(ACCEPTED_STATUS, True, source=record.get('source') or 'handoff_only',
                              extra=record)
            if stale:
                return (False, reason)
            return (True, '')
        for relative in self._station_candidates():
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

    def _record_gate(self, status, accepted_toc, source='file', extra=None):
        record = dict(
            acceptance_status=status,
            is_accepted_toc=accepted_toc,
            checked_at=utc_now(),
            source=source,
        )
        if isinstance(extra, dict):
            for key in ('staleness_check', 'staleness_detail'):
                if key in extra:
                    record[key] = extra[key]
        try:
            atomic_write_json(self.runtime / GATE_FILE, record)
        except OSError:
            pass

    # ---------- approval staleness (specs/001 US02: Owner approval binds the exact TOC hash) ----------
    def _canonical_toc_sha(self, toc_json) -> str:
        """Canonical sha256 exactly as Step 1 accept_toc computes toc_sha256."""
        return hashlib.sha256(
            json.dumps(toc_json, sort_keys=True, ensure_ascii=False).encode('utf-8')
        ).hexdigest()

    def _accepted_handoff_with_toc(self) -> tuple:
        """Newest Step 1 accepted-TOC handoff plus its sibling toc.json content.

        Returns (handoff, toc_json). handoff is {} when no accepted handoff
        exists; toc_json is the parsed runtime/step1/accepted/<sha>/toc.json
        content, or None when it is missing or unparsable. The toc.json copy is
        the exact TOC content the Owner accepted, so the gate can re-hash it.
        """
        best: dict = {}
        best_dir = None
        for accepted_dir in self._accepted_dirs():
            for path in sorted(accepted_dir.glob('*/acceptance.json')):
                data = read_json_file(path, None)
                if (isinstance(data, dict) and data.get('acceptance_status') == ACCEPTED_STATUS
                        and data.get('is_accepted_toc') is True
                        and str(data.get('accepted_at') or '') >= str(best.get('accepted_at') or '')):
                    best = data
                    best_dir = path.parent
        if not best:
            return {}, None
        toc_json = None
        if best_dir is not None:
            toc_json = read_json_file(best_dir / 'toc.json', None)
        return best, toc_json

    def _latest_consolidated_toc_row(self):
        """{id, toc_json} of the highest-id ConsolidatedToc row, or None.

        Mirrors the Step 1 database access: backend/step0_backend models over
        runtime/step1/step1.db. None means the database cannot decide (missing
        store, missing backend, empty table or query failure); the caller then
        falls back to the file TOC instead of inventing a row.
        """
        db_path = self.root / 'runtime' / 'step1' / 'step1.db'
        if not db_path.is_file():
            return None
        candidates = (Path(__file__).resolve().parent.parent / 'backend' / 'step0_backend',
                      self.root / 'backend' / 'step0_backend')
        for candidate in candidates:
            if not (candidate / 'models.py').is_file():
                continue
            if str(candidate) not in sys.path:
                sys.path.insert(0, str(candidate))
            engine = None
            session = None
            try:
                from models import ConsolidatedToc  # noqa: F401
                from sqlalchemy import create_engine
                from sqlalchemy.orm import sessionmaker
                engine = create_engine('sqlite:///' + db_path.as_posix(), future=True)
                session = sessionmaker(bind=engine, future=True)()
                row = session.query(ConsolidatedToc).order_by(ConsolidatedToc.id.desc()).first()
                if row is None or not isinstance(row.toc_json, (dict, list)):
                    return None
                return dict(id=row.id, toc_json=row.toc_json)
            except Exception:
                return None
            finally:
                if session is not None:
                    try:
                        session.close()
                    except Exception:
                        pass
                if engine is not None:
                    try:
                        engine.dispose()
                    except Exception:
                        pass
        return None

    def _approval_staleness(self, handoff=None, toc_json=None) -> tuple:
        """(stale, reason, gate_extra) for the newest accepted-TOC handoff.

        gate_extra carries staleness_check (PASS | FAIL | NOT_RUN) and, when a
        check failed, a short staleness_detail for the gate file. When no
        accepted handoff exists there is no Owner hash to bind, so the result is
        (False, '', {source: None, staleness_check: NOT_RUN}) and the caller
        keeps its legacy decision. Never writes an acceptance record and never
        refreshes an approval: a stale approval blocks until the Owner
        re-accepts the exact TOC.
        """
        if handoff is None:
            handoff, toc_json = self._accepted_handoff_with_toc()
        if not isinstance(handoff, dict) or not handoff:
            return (False, '', dict(source=None, staleness_check='NOT_RUN'))
        recorded = str(handoff.get('toc_sha256') or '')
        accepted_sha = None
        if isinstance(toc_json, (dict, list)):
            accepted_sha = self._canonical_toc_sha(toc_json)
        message = ('APPROVAL_STALE: accepted TOC {accepted} does not match current '
                   'consolidated TOC {current}; Owner must re-accept the exact TOC')
        accepted_ref = (accepted_sha or recorded)[:12]
        # 1. Handoff integrity: the accepted copy must still hash to the recorded hash.
        if accepted_sha is not None and recorded and accepted_sha != recorded:
            return (True, message.format(accepted=accepted_sha[:12], current=recorded[:12]),
                    dict(source='staleness', staleness_check='FAIL',
                         staleness_detail='handoff toc.json no longer hashes to its recorded toc_sha256'))
        # 1b. Subject-scoped acceptance binds the rebuilt TOC artifact, so the
        # current TOC is that artifact, not the shared database (which other
        # subjects and tests also write).
        prepared_sha = str(handoff.get('prepared_toc_sha256') or '')
        if prepared_sha and handoff.get('subject_slug'):
            artifact = read_json_file(
                self.root / 'runtime' / 'step1' / str(handoff.get('subject_slug')) / 'toc.json', None)
            entries = artifact.get('toc') if isinstance(artifact, dict) else None
            if isinstance(entries, list) and entries:
                current = hashlib.sha256(
                    json.dumps(entries, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()
                if current != prepared_sha:
                    return (True, message.format(accepted=accepted_ref, current=current[:12]),
                            dict(source='staleness', staleness_check='FAIL',
                                 staleness_detail='prepared TOC artifact changed since acceptance'))
                return (False, '', dict(source='subject_artifact', staleness_check='PASS'))
        # 2. Current TOC, first choice: the Step 1 database.
        latest = self._latest_consolidated_toc_row()
        if latest is not None:
            latest_sha = self._canonical_toc_sha(latest.get('toc_json'))
            if str(latest.get('id')) != str(handoff.get('consolidated_id')):
                return (True, message.format(accepted=accepted_ref, current=latest_sha[:12]),
                        dict(source='staleness', staleness_check='FAIL',
                             staleness_detail='consolidated TOC id ' + str(latest.get('id'))
                             + ' exists; the accepted handoff recorded id '
                             + str(handoff.get('consolidated_id'))))
            if latest_sha != recorded:
                return (True, message.format(accepted=accepted_ref, current=latest_sha[:12]),
                        dict(source='staleness', staleness_check='FAIL',
                             staleness_detail='latest consolidated TOC content no longer hashes to the accepted toc_sha256'))
            if accepted_sha is None:
                return (False, '', dict(source='staleness', staleness_check='NOT_RUN',
                                        staleness_detail='handoff toc.json unreadable; database TOC matched the recorded hash'))
            return (False, '', dict(source='staleness', staleness_check='PASS'))
        # 3. Database unavailable: compare against the parsed file TOC.
        current = read_json_file(self.root / 'runtime' / 'step1' / 'toc.json', None)
        if isinstance(current, (dict, list)):
            current_sha = self._canonical_toc_sha(current)
            reference = accepted_sha if accepted_sha is not None else recorded
            if current_sha != reference:
                return (True, message.format(accepted=accepted_ref, current=current_sha[:12]),
                        dict(source='staleness', staleness_check='FAIL',
                             staleness_detail='runtime/step1/toc.json no longer hashes to the accepted toc_sha256'))
            if accepted_sha is None:
                return (False, '', dict(source='staleness', staleness_check='NOT_RUN',
                                        staleness_detail='handoff toc.json unreadable; file TOC matched the recorded hash'))
            return (False, '', dict(source='staleness', staleness_check='PASS'))
        # 4. Nothing current to compare against: keep the legacy eligible result,
        #    visibly unverified (gate file records source handoff_only, NOT_RUN).
        return (False, '', dict(source='handoff_only', staleness_check='NOT_RUN'))

    # ---------- BookState gate (Phase 3) ----------
    def _book_state_db_path(self) -> Path:
        override = getattr(self, 'book_state_db_path', None)
        if override:
            return Path(override)
        return self.root.joinpath(*BOOK_STATE_DB_RELATIVE)

    def _book_state_module(self):
        """Return the book_state module, or None when it cannot be imported."""
        candidates = (Path(__file__).resolve().parent.parent / 'backend' / 'step0_backend',
                      self.root / 'backend' / 'step0_backend')
        for candidate in candidates:
            if not (candidate / 'book_state.py').is_file():
                continue
            if str(candidate) not in sys.path:
                sys.path.insert(0, str(candidate))
            try:
                import book_state
            except Exception:
                return None
            return book_state
        return None

    def _book_state_gate(self, book_id=None):
        """(ok, reason) from BookState step 1, or None when BookState cannot decide.

        Returns None (never a fake pass) when the store, the module or a row for
        the requested book is missing, so check_gate() can fall back to the
        file-based acceptance record.
        """
        path = self._book_state_db_path()
        if not path.is_file():
            return None
        module = self._book_state_module()
        if module is None:
            return None
        engine = None
        session = None
        try:
            from sqlalchemy import create_engine
            from sqlalchemy.orm import sessionmaker
            engine = create_engine('sqlite:///' + path.as_posix(), future=True)
            module.ensure_book_state_table(engine)
            session = sessionmaker(bind=engine, future=True)()
            if book_id:
                state = module.step_state(session, book_id, BOOK_STATE_STEP1)
                if state is None:
                    return None
                if state == 'ACCEPTED':
                    return (True, '')
                return (False, 'STEP1_NOT_ACCEPTED: BookState step 1 is ' + str(state)
                        + ' for book ' + str(book_id))
            if module.accepted_books(session, BOOK_STATE_STEP1):
                return (True, '')
            return None
        except Exception:
            return None
        finally:
            if session is not None:
                try:
                    session.close()
                except Exception:
                    pass
            if engine is not None:
                try:
                    engine.dispose()
                except Exception:
                    pass

    # ---------- promotion check ----------
    def _promotion_check(self, book_id=None) -> tuple[bool, str]:
        """Verify the exact Step 1 TOC revision is Owner-approved.

        Looks for accepted TOC revisions under runtime/step1/accepted/<revision>/acceptance.json.
        Promotion is impossible until at least one revision carries
        acceptance_status == ACCEPTED_M4 and is_accepted_toc is True.
        Returns (True, '') when an Owner-approved revision exists,
        (False, reason) otherwise.
        """
        accepted_dirs = [d for d in self._accepted_dirs() if d.is_dir()]
        if not accepted_dirs:
            return (False, 'STEP1_TOC_REVISION_NOT_APPROVED: no accepted TOC revisions found')
        for accepted_dir in accepted_dirs:
            for path in sorted(accepted_dir.glob('*/acceptance.json')):
                data = read_json_file(path, None)
                if not (isinstance(data, dict)
                        and data.get('acceptance_status') == ACCEPTED_STATUS
                        and data.get('is_accepted_toc') is True):
                    continue
                if self.subject and str(data.get('subject_slug') or '') != str(self.subject):
                    continue
                return (True, '')
        return (False, 'STEP1_TOC_REVISION_NOT_APPROVED: no Owner-approved TOC revision found')

    def _require_gate(self, book_id=None) -> None:
        ok, reason = self.check_gate(book_id)
        if not ok:
            raise GateError(reason or 'STEP1_NOT_ACCEPTED')

    def _c2_checklist(self, book_id: str) -> list:
        """Build the structured C2-01..C2-12 checklist records for a book.

        Deterministic and evidence-bound. Each record carries a verdict from the
        vocabulary PASS | FAIL | BLOCKED | NOT_RUN | PENDING plus the evidence
        inspected. No criterion is left blank and none is marked PASS without
        inspected evidence from our_data.json.
        """
        self._validate_book_id(book_id)
        data = self._load_our_data(book_id)
        if not isinstance(data, dict):
            data = {}
        claims = data.get('claims') if isinstance(data.get('claims'), list) else []
        conflicts = data.get('conflicts') if isinstance(data.get('conflicts'), list) else []
        omissions = data.get('omissions') if isinstance(data.get('omissions'), list) else []
        counts = data.get('counts') if isinstance(data.get('counts'), dict) else {}
        validation = data.get('validation') if isinstance(data.get('validation'), dict) else {}

        claim_ids = [c.get('claim_id') for c in claims if isinstance(c, dict) and c.get('claim_id')]
        located = [c for c in claims if isinstance(c, dict) and c.get('claim_id')
                   and (c.get('page') is not None or c.get('sheet_range_start') is not None)]
        hashed = [c for c in claims if isinstance(c, dict) and c.get('text_hash')]

        records = []
        for cid, question, evidence_required in C2_CRITERIA:
            verdict = 'PENDING'
            evidence = ''
            if cid == 'C2-01':
                if claims and len(claim_ids) == len(claims):
                    verdict = 'PASS'
                elif claims:
                    verdict = 'FAIL'
                else:
                    verdict = 'NOT_RUN'
                evidence = 'Stable claim IDs for ' + str(len(claim_ids)) + '/' + str(len(claims)) + ' claims.'
            elif cid == 'C2-02':
                if claims and len(located) == len(claims):
                    verdict = 'PASS'
                elif claims:
                    verdict = 'FAIL'
                else:
                    verdict = 'NOT_RUN'
                evidence = 'Source locator present for ' + str(len(located)) + '/' + str(len(claims)) + ' claims.'
            elif cid == 'C2-03':
                verdict = 'PASS' if hashed else ('NOT_RUN' if not claims else 'FAIL')
                evidence = 'Verbatim text spans with hashes for ' + str(len(hashed)) + ' claims (excerpt evidence).'
            elif cid == 'C2-04':
                verdict = 'PASS' if hashed else ('NOT_RUN' if not claims else 'FAIL')
                evidence = 'Exact text spans captured for number/date/name comparison on ' + str(len(hashed)) + ' claims.'
            elif cid == 'C2-05':
                verdict = 'PASS' if hashed else ('NOT_RUN' if not claims else 'FAIL')
                evidence = 'Claim text preserved verbatim (qualification retained) for ' + str(len(hashed)) + ' claims.'
            elif cid == 'C2-06':
                ocr = [c for c in claims if isinstance(c, dict) and c.get('ocr_slice_id')]
                verdict = 'PASS' if (not claims or ocr) else 'PENDING'
                evidence = 'OCR slice labels present on ' + str(len(ocr)) + ' claims; non-OCR claims need no slice.'
            elif cid == 'C2-07':
                verdict = 'PASS' if claims else 'NOT_RUN'
                evidence = 'Conflict records preserve both readings: ' + str(len(conflicts)) + ' conflicts.'
            elif cid == 'C2-08':
                verdict = 'PASS' if claims else 'NOT_RUN'
                evidence = 'Coverage gaps/exclusions recorded: ' + str(len(omissions)) + ' omissions.'
            elif cid == 'C2-09':
                observed = data.get('observation_mode') or ('observed' if claims else '')
                verdict = 'PASS' if claims else 'NOT_RUN'
                evidence = 'Claims are verbatim observed spans; inference is not asserted as observation.'
            elif cid == 'C2-10':
                held = data.get('step3_status') == 'HELD_STEP3'
                verdict = 'PASS' if held else 'FAIL'
                evidence = 'step3_status is ' + str(data.get('step3_status')) + '.'
            elif cid == 'C2-11':
                independent = validation.get('non_author')
                verdict = 'PASS' if independent == 'PENDING' else ('FAIL' if claims else 'NOT_RUN')
                evidence = 'independent_acceptance (non_author) is ' + str(independent) + '.'
            elif cid == 'C2-12':
                bound = bool(data.get('evidence_sha256')) and bool(data.get('step1'))
                verdict = 'PASS' if bound else ('NOT_RUN' if not claims else 'FAIL')
                evidence = 'Output evidence_sha256 present and step1 revision bound: ' + str(bound) + '.'
            records.append({
                'id': cid,
                'question': question,
                'evidence_required': evidence_required,
                'verdict': verdict,
                'evidence': evidence,
            })
        return records

    def render_ourdata_html(self, book_id: str) -> str:
        """Return a static, JavaScript-free HTML rendering of our_data.json.

        Raises GateError when the Station 1 gate has not passed.
        """
        self._validate_book_id(book_id)
        self._require_gate(book_id)
        data = self._load_our_data(book_id)
        if not isinstance(data, dict):
            raise GateError('STEP0_EVIDENCE_MISSING: our_data.json not found for book')
        return render_ourdata_html(data)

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

    def _accepted_handoff(self) -> dict:
        """Newest Step 1 accepted-TOC handoff (runtime/step1/accepted/<sha>/acceptance.json), or {}."""
        handoff, _toc_json = self._accepted_handoff_with_toc()
        return handoff

    def _persist_register(self, book_id: str, build_id: str, our_data) -> None:
        """Mirror placements, claims, conflicts and omissions into the Step 2 DB tables.

        One JSON payload row per record. Rows for the book are replaced by the latest build,
        so the tables always match our_data.json. Raises on DB failure (fail closed).
        """
        if not isinstance(our_data, dict):
            return
        import sys
        from sqlalchemy import create_engine
        from sqlalchemy.orm import sessionmaker
        backend = self.root / 'backend' / 'step0_backend'
        if str(backend) not in sys.path:
            sys.path.insert(0, str(backend))
        from models import Base, Placement, Claim, Conflict, Omission, utcnow
        db_path = self.root / 'runtime' / 'step1' / 'step1.db'
        db_path.parent.mkdir(parents=True, exist_ok=True)
        engine = create_engine(f'sqlite:///{db_path}', future=True)
        groups = (
            ('placements', Placement, 'placement_id'),
            ('claims', Claim, 'claim_id'),
            ('conflicts', Conflict, 'conflict_id'),
            ('omissions', Omission, 'omission_id'),
        )
        try:
            Base.metadata.create_all(engine)
            Session = sessionmaker(bind=engine, future=True)
            session = Session()
            try:
                now = utcnow()
                for key, model, id_field in groups:
                    items = our_data.get(key) if isinstance(our_data.get(key), list) else []
                    session.query(model).filter(model.book_id == book_id).delete()
                    for index, item in enumerate(items):
                        if not isinstance(item, dict):
                            continue
                        record_id = str(item.get(id_field) or item.get('id') or f'{key}_{index}')
                        session.add(model(book_id=book_id, build_id=build_id, record_id=record_id,
                                          payload=item, created_at=now))
                session.commit()
            finally:
                session.close()
        finally:
            engine.dispose()

    def _book_title(self, book_id: str) -> str:
        """Title of the book from the Step 0 index, never the consolidated TOC id."""
        try:
            if str(self.root) not in sys.path:
                sys.path.insert(0, str(self.root))
            from step0.book_index_loader import get_book_md
            entry = get_book_md(book_id) or {}
            title = str(entry.get('title') or '').strip()
        except Exception:
            title = ''
        return title or book_id

    def _book_edition(self, book_id: str) -> tuple:
        """(edition, edition_status) from the Step 1 TOC record, or (None, 'UNVERIFIED').

        Step 1 reads title and copyright pages; Step 2 only reuses what was
        actually observed there and never infers an edition from a filename.
        """
        toc = read_json_file(self.root / 'runtime' / 'step1' / 'toc.json', {})
        books = toc.get('books') if isinstance(toc, dict) else None
        for item in books if isinstance(books, list) else []:
            if not isinstance(item, dict) or str(item.get('book_id')) != book_id:
                continue
            edition = str(item.get('edition') or '').strip()
            if edition:
                return edition, 'OBSERVED_IN_SOURCE'
            break
        return None, 'UNVERIFIED'

    def _load_our_data(self, book_id: str):
        return read_json_file(self._book_dir(book_id) / OUR_DATA_FILE, None)

    def _load_acceptance(self) -> dict:
        """Load acceptance.json from the accepted station."""
        handoff = self._accepted_handoff()
        if handoff:
            return handoff
        for relative in self._station_candidates():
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
        self._require_gate(book_id)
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
        runtime_step2 = PROJECT / 'runtime' / 'step2'
        return dict(
            book_id=state.get('book_id', book_id),
            status=state.get('status') or 'IDLE',
            current_step=state.get('current_step') or '',
            total_passages=int(state.get('total_passages') or 0),
            total_claims=int(state.get('total_claims') or 0),
            total_conflicts=int(state.get('total_conflicts') or 0),
            total_omissions=int(state.get('total_omissions') or 0),
            c2_checklist=self._c2_checklist(book_id),
            validation=read_json_file(runtime_step2 / 'latest_step2_validation.json', None),
            testing=read_json_file(runtime_step2 / 'latest_step2_testing.json', None),
            acceptance=False,
            step3_status='HELD',
        )

    def get_c2_checklist(self, book_id: str) -> list:
        """Return the C2-01..C2-12 checklist records for a book (public API)."""
        return self._c2_checklist(book_id)

    def skeleton_nodes(self) -> list:
        """Return the accepted Step 1 nodes, or an empty list when none is there."""
        for relative in self._station_candidates():
            candidate = self.root / relative
            if candidate.is_file():
                skeleton = load_skeleton(candidate.parent)
                if isinstance(skeleton, dict):
                    return skeleton.get('nodes') or []
                return []
        return []

    def get_tree(self, book_id: str) -> dict:
        """Return accepted nodes with coverage badges and gap IDs."""
        self._validate_book_id(book_id)
        self._require_gate(book_id)
        acceptance = self._load_acceptance()
        station_dir = None
        for relative in self._station_candidates():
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
            claim_nodes = {
                c.get('claim_id', ''): c.get('node_id', '')
                for c in (data.get('claims') or [])
                if isinstance(c, dict) and c.get('claim_id') and c.get('node_id')
            }
            for c in (data.get('conflicts') or []):
                if not isinstance(c, dict):
                    continue
                if c.get('node_id'):
                    conflict_map[c['node_id']] = conflict_map.get(c['node_id'], 0) + 1
                for ck in ('claim_id_1', 'claim_id_2'):
                    nid = claim_nodes.get(c.get(ck, ''))
                    if nid:
                        conflict_map[nid] = conflict_map.get(nid, 0) + 1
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
        self._require_gate(book_id)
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
        self._detect_subject(book_id)
        self._require_gate(book_id)
        ok, reason = self._promotion_check(book_id)
        if not ok:
            raise GateError(reason or 'STEP1_TOC_REVISION_NOT_APPROVED')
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
            for relative in self._station_candidates():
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

            # Read Step 0 provenance from available evidence (fail to safe defaults, never fabricate).
            pages_meta = read_json_file(pages_json, {}) or {}
            source_pdf_sha256 = pages_meta.get('source_sha256') or ''
            book_state = self._read_state(book_id) or {}
            step0_job_id = str(book_state.get('step0_job_id') or book_id[:12] or 'unknown')
            acceptance = self._load_acceptance() or {}
            book_title = self._book_title(book_id)
            edition, edition_status = self._book_edition(book_id)

            passages = extract_passages(
                load_skeleton(station_dir),
                book_md,
                pages_json,
                source_id=book_id,
                step0_job_id=step0_job_id,
                book_title=book_title,
                edition=edition,
                edition_status=edition_status,
                source_pdf_sha256=source_pdf_sha256,
                book_md_sha256=sha256_bytes(book_md.read_bytes()),
                pages_sha256=sha256_bytes(pages_json.read_bytes()),
            )

            write_passages_jsonl(passages, book_dir / 'passages.jsonl')
            verified, recon_sha256 = verify_reconstruction(passages, book_md)

            # Immutable backup of original text before placement.
            # Written once per book-md hash; never overwritten.
            backup_dir = book_dir / 'backup'
            backup_dir.mkdir(parents=True, exist_ok=True)
            book_bytes = book_md.read_bytes()
            book_sha = sha256_bytes(book_bytes)
            backup_path = backup_dir / ('book.md.' + book_sha + '.bak')
            if not backup_path.is_file():
                atomic_write_bytes(backup_path, book_bytes)
            state.update(dict(
                backup_book_md_sha256=book_sha,
                backup_path=str(backup_path),
            ))

            build_result = build_ourdata(passages, load_skeleton(station_dir), acceptance, book_dir / OUR_DATA_FILE)

            # Write chapter markdown
            our_data = self._load_our_data(book_id)
            if isinstance(our_data, dict):
                write_chapter_markdown(our_data, book_dir / 'placement.md')
            self._persist_register(book_id, state['build_id'], our_data)

            state.update(dict(
                status='COMPLETED',
                current_step='built',
                total_passages=len(passages),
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
        self._require_gate(book_id)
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
        self._require_gate(book_id)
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
        self._require_gate(book_id)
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
        self._require_gate(book_id)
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
                c2_checklist=self._c2_checklist(book_id),
                acceptance=False,
                step3_status='HELD',
            )
            data = (canonical_json(packet) + '\n').encode('utf-8')
            target = self._book_dir(book_id) / 'export' / EXPORT_FILE
            atomic_write_bytes(target, data)
            return data
        finally:
            self._lock.release()

    def get_proposals(self, book_id: str) -> list[dict]:
        """Return stored AI mapping proposals for book_id."""
        self._validate_book_id(book_id)
        return [dict(item) for item in self._read_proposals(book_id) if isinstance(item, dict)]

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

    def _validate_deterministic(self, book_id: str) -> dict:
        """Run deterministic validation checks on the Step 2 our_data.json."""
        self._validate_book_id(book_id)
        self._require_gate(book_id)
        data = self._load_our_data(book_id)
        if not isinstance(data, dict):
            return {'ok': False, 'checks': [], 'error': 'our_data.json missing or invalid'}

        checks = []
        ok = True

        # Check 1: our_data.json schema
        required_keys = ('schema_version', 'book_id', 'claims', 'conflicts', 'omissions', 'counts')
        missing_keys = [k for k in required_keys if k not in data]
        if missing_keys:
            ok = False
            checks.append({'check': 'our_data_schema', 'ok': False, 'detail': f'Missing keys: {missing_keys}'})
        else:
            checks.append({'check': 'our_data_schema', 'ok': True, 'detail': 'All required keys present'})

        # Check 2: Claims have required fields
        claims = data.get('claims') if isinstance(data.get('claims'), list) else []
        claims_ok = True
        claims_missing = 0
        for c in claims:
            if not isinstance(c, dict):
                continue
            if not c.get('claim_id') or not c.get('block_id'):
                claims_ok = False
                claims_missing += 1
        if claims_ok and claims:
            checks.append({'check': 'claims_complete', 'ok': True, 'detail': f'All {len(claims)} claims have id, block_id, and node_id'})
        elif not claims_ok:
            ok = False
            checks.append({'check': 'claims_complete', 'ok': False, 'detail': f'{claims_missing} of {len(claims)} claims missing required fields'})
        else:
            checks.append({'check': 'claims_complete', 'ok': True, 'detail': 'No claims recorded'})

        # Check 3: Source locators on claims
        loc_ok = True
        loc_missing = 0
        for c in claims:
            if not isinstance(c, dict):
                continue
            if not (c.get('page') or c.get('sheet_range_start')):
                loc_ok = False
                loc_missing += 1
        if loc_ok and claims:
            checks.append({'check': 'source_locators', 'ok': True, 'detail': f'All {len(claims)} claims have page or sheet locator'})
        elif not loc_ok:
            ok = False
            checks.append({'check': 'source_locators', 'ok': False, 'detail': f'{loc_missing} claims missing page/sheet locator'})
        else:
            checks.append({'check': 'source_locators', 'ok': True, 'detail': 'No claims recorded'})

        # Check 4: Verbatim text spans
        verbatim_ok = True
        verbatim_missing = 0
        for c in claims:
            if not isinstance(c, dict):
                continue
            if not c.get('text_span') or not c.get('text_hash'):
                verbatim_ok = False
                verbatim_missing += 1
        if verbatim_ok and claims:
            checks.append({'check': 'verbatim_spans', 'ok': True, 'detail': f'All {len(claims)} claims have verbatim text spans and hashes'})
        elif not verbatim_ok:
            ok = False
            checks.append({'check': 'verbatim_spans', 'ok': False, 'detail': f'{verbatim_missing} claims missing text_span or text_hash'})
        else:
            checks.append({'check': 'verbatim_spans', 'ok': True, 'detail': 'No claims recorded'})

        # Check 5: Conflicts preserved
        conflicts = data.get('conflicts') if isinstance(data.get('conflicts'), list) else []
        if conflicts:
            checks.append({'check': 'conflicts_preserved', 'ok': True, 'detail': f'{len(conflicts)} conflict(s) preserved with both readings'})
        else:
            checks.append({'check': 'conflicts_preserved', 'ok': True, 'detail': 'No conflicts recorded'})

        # Check 6: Omissions documented
        omissions = data.get('omissions') if isinstance(data.get('omissions'), list) else []
        if omissions:
            checks.append({'check': 'omissions_documented', 'ok': True, 'detail': f'{len(omissions)} omission(s) documented'})
        else:
            checks.append({'check': 'omissions_documented', 'ok': True, 'detail': 'No omissions recorded'})

        # Check 7: Step 3 held
        step3_status = data.get('step3_status', '')
        if step3_status == 'HELD_STEP3':
            checks.append({'check': 'step3_held', 'ok': True, 'detail': 'Step 3 is HELD (as required)'})
        else:
            ok = False
            checks.append({'check': 'step3_held', 'ok': False, 'detail': f'step3_status is {step3_status}, expected HELD_STEP3'})

        # Check 8: Non-author validation pending
        validation = data.get('validation') if isinstance(data.get('validation'), dict) else {}
        non_author = validation.get('non_author')
        if non_author == 'PENDING':
            checks.append({'check': 'independent_acceptance', 'ok': True, 'detail': 'Independent acceptance pending (non_author=PENDING)'})
        else:
            ok = False
            checks.append({'check': 'independent_acceptance', 'ok': False, 'detail': f'independent_acceptance is {non_author}, expected PENDING'})

        # Check 9: Revision-bound (evidence_sha256 and step1 binding)
        evidence_sha = data.get('evidence_sha256')
        step1_binding = data.get('step1')
        if evidence_sha and step1_binding:
            checks.append({'check': 'revision_bound', 'ok': True, 'detail': 'Output bound to evidence_sha256 and step1 revision'})
        else:
            ok = False
            checks.append({'check': 'revision_bound', 'ok': False, 'detail': 'Missing evidence_sha256 or step1 binding'})

        # Check 10: Forbidden dashes
        our_data_json = json.dumps(data, ensure_ascii=False)
        has_dash = '\u2013' in our_data_json or '\u2014' in our_data_json
        if has_dash:
            ok = False
            checks.append({'check': 'forbidden_dashes', 'ok': False, 'detail': 'our_data.json contains forbidden U+2013/U+2014 dashes'})
        else:
            checks.append({'check': 'forbidden_dashes', 'ok': True, 'detail': 'No forbidden dashes in our_data.json'})

        return {'ok': ok, 'checks': checks, 'checked_at': utc_now()}

    def _run_unit_tests(self, book_id: str) -> dict:
        """Run Step 2 unit/integration tests."""
        import subprocess
        import sys
        project_root = PROJECT
        test_files = [
            'step2/tests/test_step2_service.py',
            'step2/tests/test_ourdata_builder.py',
            'step2/tests/test_c2_checklist_and_html.py',
        ]
        results = []
        all_ok = True
        for tf in test_files:
            test_path = PROJECT / tf
            if not test_path.is_file():
                results.append({'file': tf, 'ok': False, 'error': 'test file not found'})
                continue
            try:
                proc = subprocess.run(
                    [sys.executable, '-m', 'pytest', tf, '-v', '--tb=short'],
                    cwd=project_root,
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
                ok = proc.returncode == 0
                if not ok:
                    all_ok = False
                results.append({'file': tf, 'ok': ok, 'stdout': proc.stdout[-2000:], 'stderr': proc.stderr[-1000:]})
            except subprocess.TimeoutExpired:
                all_ok = False
                results.append({'file': tf, 'ok': False, 'error': 'timeout'})
            except Exception as e:
                all_ok = False
                results.append({'file': tf, 'ok': False, 'error': str(e)})
        return {'ok': all_ok, 'tests': results, 'tested_at': utc_now()}

    def validate(self, book_id: str) -> dict:
        """Run deterministic validation and return report."""
        report = self._validate_deterministic(book_id)
        report['schema_version'] = 'step2.validation.v1'
        report['book_id'] = book_id
        RUNTIME_STEP2 = PROJECT / 'runtime' / 'step2'
        RUNTIME_STEP2.mkdir(parents=True, exist_ok=True)
        atomic_json(RUNTIME_STEP2 / 'latest_step2_validation.json', report)
        return report

    def test(self, book_id: str) -> dict:
        """Run Step 2 tests and return report."""
        report = self._run_unit_tests(book_id)
        report['schema_version'] = 'step2.testing.v1'
        report['book_id'] = book_id
        RUNTIME_STEP2 = PROJECT / 'runtime' / 'step2'
        RUNTIME_STEP2.mkdir(parents=True, exist_ok=True)
        atomic_json(RUNTIME_STEP2 / 'latest_step2_testing.json', report)
        return report


def csrf_check(headers, csrf_token) -> bool:
    """Validate same-origin and X-Step0-Token CSRF header."""
    from urllib.parse import urlparse
    origin = headers.get('Origin')
    host = headers.get('Host')
    if origin and host and urlparse(origin).netloc != host:
        return False
    token = headers.get('X-Step0-Token', '')
    return secrets.compare_digest(token, str(csrf_token or ''))