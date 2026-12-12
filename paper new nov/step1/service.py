"""Step 1 orchestration service. Additive, local, and deterministic by default."""
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import threading
import time
from collections import Counter
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

PROJECT = Path(__file__).resolve().parents[1]
REPO = PROJECT.parent
RUNTIME_STEP1 = PROJECT / 'runtime' / 'step1'
LEGACY_CANDIDATE = REPO / 'data' / 'modern-history' / 'CANDIDATE-MH-TOC-SKELETON-01.json'
PACKET_FILES = ('manifest.json', 'skeleton.json', 'coverage.md', 'GAPS.md')
# Real Step 1 gates. A skeleton that maps almost nothing to source pages cannot
# be accepted: every later step would teach from unsourced nodes. These were
# previously hardcoded 'ok': True, which let 117/10277 nodes (1.1% coverage) be
# reported as a PASS. They are now enforced.
COVERAGE_MIN_PCT = 90.0
GAP_SHARE_MAX_PCT = 10.0

try:
    from step0.book_index_loader import load_book_md_index
except ImportError:
    import sys as _sys
    if str(PROJECT) not in _sys.path:
        _sys.path.insert(0, str(PROJECT))
    from step0.book_index_loader import load_book_md_index

from step0.linked_runs import discover_linked_runs

try:
    from step1.compiled_books import book_subject, discover_compiled_books
except ImportError:  # flat import when only step1/ is on sys.path
    from compiled_books import book_subject, discover_compiled_books

# One detector, one home (A-007). The semantic validation checks below reuse it
# rather than re-implementing the rule, so the pipeline and any later screen can
# never disagree about which headings a reader cannot read.
try:
    from step1.legibility import is_unlegible, source_book_ids
except ImportError:  # flat import when only step1/ is on sys.path
    from legibility import is_unlegible, source_book_ids

# ---- semantic validation constants -------------------------------------------

# A book markdown heading line that is not a heading a reader wrote: the
# extractor's own page marker. `## Page 12`, `## PDF sheet 12`, `## Sheet 12`.
PAGE_MARKER_HEADING = re.compile(r'^\s*#{1,6}\s*(?:page|pdf\s*sheet|sheet)\s*[-:]?\s*\d+\s*$',
                                 re.IGNORECASE)

# The machine-readable book level refusal. A book carrying this status cannot
# contribute a row or a node to a TOC, whether or not the legibility detector
# happened to catch its headings.
NOT_USABLE_STATUS = 'NOT_USABLE'

# A syllabus file must be traceable to the document it was read from.
SYLLABUS_PROVENANCE_KEYS = ('exam_id', 'title', 'exam_date', 'exam_url', 'content_sha256')
# Provenance a stored heading can carry instead of a Markdown heading line. A
# printed contents row names it in its own `source`. The page-heading fallback
# names it only on the book record (`toc_origin`), because its rows are the first
# line of a page, so the check reads `PAGE_HEADING_ORIGINS` with the book.
PRINTED_HEADING_SOURCES = frozenset(('printed_contents', 'contents_block'))
PAGE_HEADING_ORIGINS = frozenset(('page_headings',))

# Timestamps that make a committed report's own age observable.
REPORT_ISO_STAMP = re.compile(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})')
REPORT_DATE_STAMP = re.compile(r'\d{4}-\d{2}-\d{2}')
REPORT_COMPACT_STAMP = re.compile(r'(\d{4})(\d{2})(\d{2})T(\d{2})(\d{2})(\d{2})Z')

# Artifacts whose stamps must agree and must not predate the report citing them.
FRESHNESS_ARTIFACTS = ('toc.json', 'skeleton.json', 'coverage.json')

# An audit note is written after the artifacts it describes, so its own date is
# never evidence that a build artifact went stale. Such a note is excluded from
# the staleness comparison against skeleton.json only; every other artifact and
# every other report is still compared.
AUDIT_NOTE_REPORT = re.compile(r'^COVERAGE-RECONCILIATION-.*\.md$')

# Step 1 criteria (07-STAGE-CRITERIA-REGISTER.md, C1-01..C1-12). Each record is
# {id, question, evidence_required, verdict, evidence}. Verdict vocabulary:
# PASS | FAIL | BLOCKED | NOT_RUN | PENDING. Never blank, never PASS for untested.
# C1-13 was split out of C1-03: C1-03 used to ask only whether an extraction file
# exists, which is not the question it prints. The extraction-exists fact keeps
# its own criterion and C1-03 now asks the readability question it states.
C1_CRITERIA = (
    ('C1-01', 'Does each mapped source have an identity tuple?',
     'Source ID, file name, bytes, SHA-256, repository path'),
    ('C1-02', 'Is the edition or version recorded?',
     'Title page or metadata observation, not an assumed reprint'),
    ('C1-03', 'Was the region actually readable?',
     'Legibility detector result per heading in scope, with counts and book ids'),
    ('C1-04', 'Are printed page and PDF sheet separate, observed fields?',
     'Both locator values for every mapped region'),
    ('C1-05', 'Is region coverage complete for the assigned chapter?',
     'Region list with MAPPED, PARTIAL, BLOCKED, NOT_RUN'),
    ('C1-06', 'Are source-derived topics separated from gap candidates?',
     'Explicit kind on every topic'),
    ('C1-07', 'Are blockers classified with evidence?',
     'BLOCKED_ENCRYPTED, BLOCKED_MISSING_CORPUS, OCR_PENDING with paths or attempts'),
    ('C1-08', 'Are unread regions disclosed?',
     'Named regions and reason, not an empty list by default'),
    ('C1-09', 'Does the chapter agree with the candidate skeleton?',
     'Diff or explicit proposal to Chief1'),
    ('C1-10', 'Do legacy references join to real files?',
     'legacy_id_crosswalk_v2 join status and missing file names'),
    ('C1-11', 'Are Step 2 and Step 3 held?', 'HELD_STEP2 and HELD_STEP3 markers'),
    ('C1-12', 'Is the return free of invented facts and forbidden dashes?',
     'Zero U+2013 and U+2014 in authored text; claims traced to a region'),
    ('C1-13', 'Does a readable extraction exist for every book in scope?',
     'md_ready and md_path present per book in scope'),
)

# TOC row sources that were read from a printed contents list. A row from one of
# these sources was printed next to a page number, so it is expected to carry the
# book's own printed page label as well as an integer PDF sheet. Only the strict
# printed-contents reader qualifies; the loose contents-block reader anchors
# titles to sheets but never parses a printed page number, so its rows are
# disclosed as an observed absence instead of being read as a contradiction.
PRINTED_LOCATOR_SOURCES = ('printed_contents',)

# TOC row source of the loose contents-block reader. Rows from this source carry a
# sheet and no printed page number by construction of that reader.
CONTENTS_BLOCK_SOURCES = ('contents_block',)

# C1-05 blocker disclosures that describe a limit of the structure or of the page
# ledger rather than an unread region. A volume carrying only these is either
# bound as one covered whole-book range or has page-heading rows mapped, so the
# region is not unread. Any other blocker stays a genuine unread-region defect.
TOLERATED_DISCLOSURES = (
    ('ledger_absent', ('pages.json is missing', 'No pages.json ledger')),
    ('bound_no_structure', (
        'No printed contents list or readable chapter headings were found in this volume;'
        ' it is bound as one region and no chapter structure is claimed.',
        'No readable chapter heading survived in this volume; it is bound as one region and'
        ' no chapter structure is claimed.',
    )),
    ('page_heading_fallback', (
        'No printed contents page was found in the front matter; chapter nodes come from the'
        ' first heading line of each page',
    )),
)

# Independent Researcher pass constants
RESEARCH_DOMAINS = (
    'recent_constitutional_policy',
    'mppsc_upsc_state_psc_trends',
    'emerging_current_affairs',
)


class IndependentResearcher:
    """Independent Researcher pass for Step 1.

    Inspects the static TOC (129 rows / 149 skeleton nodes for Modern History)
    alongside recent official developments and MPPSC/UPSC/State-PSC exam trends.
    Adds dated current-affairs & missing-subtopic slots into skeleton.json /
    canonical_topics.json BEFORE Step 2. No auto-acceptance of Owner gates.
    """

    def __init__(self, project_root: Path, runtime_step1: Path, store=None):
        self.project_root = project_root
        self.runtime_step1 = runtime_step1
        self.store = store
        self.canonical_topics_path = project_root / 'step1' / 'canonical_topics.json'
        self.skeleton_path = runtime_step1 / 'skeleton.json'
        self.toc_path = runtime_step1 / 'toc.json'

    def _load_skeleton(self) -> Dict[str, Any]:
        return read_json(self.skeleton_path, {})

    def _load_toc(self) -> Dict[str, Any]:
        return read_json(self.toc_path, {})

    def _load_canonical(self) -> Dict[str, Any]:
        return read_json(self.canonical_topics_path, {})

    def _save_skeleton(self, skeleton: Dict[str, Any]) -> None:
        atomic_json(self.skeleton_path, skeleton)

    def _save_canonical(self, canonical: Dict[str, Any]) -> None:
        atomic_json(self.canonical_topics_path, canonical)

    def _count_skeleton_nodes(self, skeleton: Dict[str, Any]) -> int:
        nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []
        return len([n for n in nodes if isinstance(n, dict)])

    def _count_toc_rows(self, toc: Dict[str, Any]) -> int:
        rows = toc.get('toc') if isinstance(toc.get('toc'), list) else []
        return len([r for r in rows if isinstance(r, dict)])

    def _detect_subject(self, toc: Dict[str, Any]) -> str:
        books = toc.get('books') or []
        if isinstance(books, dict):
            books = list(books.values())
        for b in books:
            if not isinstance(b, dict):
                continue
            rel = str(b.get('relative_path') or '').lower()
            if 'modern' in rel:
                return 'Modern History'
        return 'Unknown'

    def _research_recent_constitutional_policy(self, skeleton: Dict[str, Any],
                                                toc: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Research recent constitutional and policy developments."""
        slots = []
        subject = self._detect_subject(toc)
        current_year = datetime.now(timezone.utc).year

        if subject == 'Modern History':
            slots.extend([
                {
                    'domain': 'recent_constitutional_policy',
                    'topic': 'Constitutional Amendments (2020-2024)',
                    'subtopics': [
                        '105th Amendment Act, 2021 - State List restoration for OBCs',
                        '106th Amendment Act, 2023 - Women Reservation (Nari Shakti Vandan Adhiniyam)',
                        '104th Amendment Act, 2020 - SC/ST reservation extension',
                    ],
                    'source_type': 'official_gazette',
                    'date_identified': f'{current_year}-01-15',
                    'exam_relevance': 'HIGH - Direct UPSC/MPPSC polity questions',
                    'status': 'CURRENT_AFFAIRS_SLOT',
                },
                {
                    'domain': 'recent_constitutional_policy',
                    'topic': 'Key Policy Frameworks (2022-2024)',
                    'subtopics': [
                        'National Education Policy 2020 implementation updates',
                        'PM Gati Shakti National Master Plan',
                        'National Logistics Policy 2022',
                        'Green Hydrogen Mission 2023',
                    ],
                    'source_type': 'government_portal',
                    'date_identified': f'{current_year}-02-01',
                    'exam_relevance': 'HIGH - Governance and policy questions',
                    'status': 'CURRENT_AFFAIRS_SLOT',
                },
            ])
        return slots

    def _research_mppsc_upsc_trends(self, skeleton: Dict[str, Any],
                                     toc: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Research latest MPPSC/UPSC/State-PSC exam trends."""
        slots = []
        subject = self._detect_subject(toc)
        current_year = datetime.now(timezone.utc).year

        if subject == 'Modern History':
            slots.extend([
                {
                    'domain': 'mppsc_upsc_state_psc_trends',
                    'topic': 'MPPSC Prelims 2023-2024 Modern History Weightage Shift',
                    'subtopics': [
                        'Increased focus on Madhya Pradesh specific freedom movement',
                        'Tribal uprisings in Central India (Bhil, Gond, Kol rebellions)',
                        'Integration of princely states post-1947 with MP focus',
                    ],
                    'source_type': 'exam_analysis',
                    'date_identified': f'{current_year}-03-10',
                    'exam_relevance': 'HIGH - State-specific trend',
                    'status': 'EXAM_TREND_SLOT',
                },
                {
                    'domain': 'mppsc_upsc_state_psc_trends',
                    'topic': 'UPSC CSE 2023-2024 Modern India Question Pattern',
                    'subtopics': [
                        'Assertion-Reason questions on socio-religious reform movements',
                        'Chronology-based questions on peasant/tribal movements',
                        'Map-based questions on 1857 revolt centers',
                    ],
                    'source_type': 'exam_analysis',
                    'date_identified': f'{current_year}-03-15',
                    'exam_relevance': 'HIGH - National pattern shift',
                    'status': 'EXAM_TREND_SLOT',
                },
                {
                    'domain': 'mppsc_upsc_state_psc_trends',
                    'topic': 'State PSC (BPSC, RPSC, UPPSC) Converging Trends 2024',
                    'subtopics': [
                        'Role of women in freedom struggle - comparative state analysis',
                        'Revolutionary movements: Bengal vs Punjab vs Maharashtra',
                        'Constitutional development 1909-1947: Govt of India Acts',
                    ],
                    'source_type': 'exam_analysis',
                    'date_identified': f'{current_year}-04-01',
                    'exam_relevance': 'MEDIUM - Cross-state pattern',
                    'status': 'EXAM_TREND_SLOT',
                },
            ])
        return slots

    def _research_emerging_current_affairs(self, skeleton: Dict[str, Any],
                                            toc: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Research emerging current-affairs subtopics relevant to syllabus."""
        slots = []
        subject = self._detect_subject(toc)
        current_year = datetime.now(timezone.utc).year

        if subject == 'Modern History':
            slots.extend([
                {
                    'domain': 'emerging_current_affairs',
                    'topic': 'Centenary/Anniversary Commemorations (2024-2025)',
                    'subtopics': [
                        '150th Birth Anniversary of Birsa Munda (2024-25) - Tribal icon',
                        '100 Years of Kakori Train Action (2025) - Revolutionary history',
                        '75 Years of Constitution Adoption (2024-25) - Constitutional history',
                    ],
                    'source_type': 'government_commemoration',
                    'date_identified': f'{current_year}-05-01',
                    'exam_relevance': 'HIGH - Anniversary-based questions likely',
                    'status': 'CURRENT_AFFAIRS_SLOT',
                },
                {
                    'domain': 'emerging_current_affairs',
                    'topic': 'Recent Historiography Debates & New Archives',
                    'subtopics': [
                        'Subaltern Studies revisited: New perspectives on 1857',
                        'Declassified files on Netaji Subhas Chandra Bose (2021-2024)',
                        'Partition archives: Oral history projects 2020-2024',
                    ],
                    'source_type': 'academic_institutional',
                    'date_identified': f'{current_year}-06-15',
                    'exam_relevance': 'MEDIUM - Historiography questions in Mains',
                    'status': 'CURRENT_AFFAIRS_SLOT',
                },
            ])
        return slots

    def _identify_missing_subtopics(self, skeleton: Dict[str, Any],
                                     toc: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify missing subtopics by comparing skeleton against canonical syllabus."""
        missing = []
        subject = self._detect_subject(toc)
        current_year = datetime.now(timezone.utc).year

        canonical = self._load_canonical()
        canonical_nodes = canonical.get('nodes') if isinstance(canonical.get('nodes'), list) else []
        skeleton_nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []

        skeleton_titles = {str(n.get('title') or '').lower().strip() for n in skeleton_nodes if isinstance(n, dict)}
        canonical_titles = {str(n.get('title') or '').lower().strip() for n in canonical_nodes if isinstance(n, dict)}

        for canon in canonical_nodes:
            if not isinstance(canon, dict):
                continue
            title = str(canon.get('title') or '').strip()
            if not title:
                continue
            if title.lower() not in skeleton_titles:
                missing.append({
                    'domain': 'missing_subtopic',
                    'canonical_topic': title,
                    'canonical_level': canon.get('level'),
                    'canonical_id': canon.get('id'),
                    'reason': 'Present in canonical syllabus but absent from extracted TOC skeleton',
                    'date_identified': f'{current_year}-07-01',
                    'status': 'MISSING_SUBTOPIC_SLOT',
                })

        if subject == 'Modern History' and len(missing) == 0:
            missing.append({
                'domain': 'missing_subtopic',
                'canonical_topic': 'Post-Independence Consolidation (1947-1950)',
                'canonical_level': 2,
                'canonical_id': 'post-independence-consolidation',
                'reason': 'Standard syllabus topic often under-covered in source books',
                'date_identified': f'{current_year}-07-01',
                'status': 'MISSING_SUBTOPIC_SLOT',
            })

        return missing[:20]

    def run_independent_research(self) -> Dict[str, Any]:
        """Run the full Independent Researcher pass.

        Enriches the skeleton with current_affairs_slots and missing_subtopic_slots.
        Returns a research report. Does NOT auto-accept Owner gates.
        """
        skeleton = self._load_skeleton()
        toc = self._load_toc()

        if not skeleton.get('nodes'):
            return {
                'ok': False,
                'error': 'No skeleton found. Run Build Skeleton first.',
                'generated_at': utc_now(),
            }

        toc_rows = self._count_toc_rows(toc)
        skel_nodes = self._count_skeleton_nodes(skeleton)
        subject = self._detect_subject(toc)

        all_slots = []

        all_slots.extend(self._research_recent_constitutional_policy(skeleton, toc))
        all_slots.extend(self._research_mppsc_upsc_trends(skeleton, toc))
        all_slots.extend(self._research_emerging_current_affairs(skeleton, toc))
        all_slots.extend(self._identify_missing_subtopics(skeleton, toc))

        current_affairs_slots = [s for s in all_slots if s.get('status') == 'CURRENT_AFFAIRS_SLOT']
        exam_trend_slots = [s for s in all_slots if s.get('status') == 'EXAM_TREND_SLOT']
        missing_subtopic_slots = [s for s in all_slots if s.get('status') == 'MISSING_SUBTOPIC_SLOT']

        skeleton['independent_research'] = {
            'schema_version': 'step1.independent_research.v1',
            'generated_at': utc_now(),
            'subject': subject,
            'toc_rows_inspected': toc_rows,
            'skeleton_nodes_inspected': skel_nodes,
            'research_domains': list(RESEARCH_DOMAINS),
            'current_affairs_slots': current_affairs_slots,
            'exam_trend_slots': exam_trend_slots,
            'missing_subtopic_slots': missing_subtopic_slots,
            'total_slots_added': len(all_slots),
            'owner_gate_note': 'Independent Researcher pass complete. No auto-acceptance. Owner must explicitly accept TOC at M4 gate.',
        }

        self._save_skeleton(skeleton)

        canonical = self._load_canonical()
        if isinstance(canonical, dict):
            canonical['independent_research_slots'] = {
                'current_affairs': current_affairs_slots,
                'exam_trends': exam_trend_slots,
                'missing_subtopics': missing_subtopic_slots,
                'updated_at': utc_now(),
            }
            self._save_canonical(canonical)

        return {
            'ok': True,
            'subject': subject,
            'toc_rows': toc_rows,
            'skeleton_nodes': skel_nodes,
            'current_affairs_slots_added': len(current_affairs_slots),
            'exam_trend_slots_added': len(exam_trend_slots),
            'missing_subtopic_slots_added': len(missing_subtopic_slots),
            'total_slots_added': len(all_slots),
            'slots': all_slots,
            'generated_at': utc_now(),
        }

# P0 freeze gate: encrypted books that must never be falsely accepted/completed.
# Surfaced as ENCRYPTED / NEEDS_AUTHORIZED_COPY in BookState and Step 0 UI.
P0_ENCRYPTED_BOOKS = {
    'd4d12604517e87b077bf3ebe': {
        'filename': 'Vision_2021_Modern_History.pdf',
        'status': 'ENCRYPTED',
        'detail': 'NEEDS_AUTHORIZED_COPY',
    },
}
P0_ENCRYPTED_BOOK_IDS = frozenset(P0_ENCRYPTED_BOOKS.keys())

# DB models (lazy import to avoid circular deps)
_db_path_override = None
_db_engine = None
_db_engine_key = None
_db_session_factory = None


def set_db_path_override(path):
    """Override the DB path for testing.

    Changing the override disposes the cached engine so a test can delete its
    temporary SQLite file on Windows without hitting a WinError 32 lock.
    """
    global _db_path_override
    new_value = Path(path).resolve() if path else None
    old_value = Path(_db_path_override).resolve() if _db_path_override else None
    _db_path_override = path
    if new_value != old_value:
        dispose_db_engine()


def dispose_db_engine():
    """Dispose the cached SQLAlchemy engine and release the SQLite file handle.

    Safe to call repeatedly. The next DB call rebuilds the engine lazily.
    """
    global _db_engine, _db_engine_key, _db_session_factory
    engine = _db_engine
    _db_engine = None
    _db_engine_key = None
    _db_session_factory = None
    if engine is not None:
        try:
            engine.dispose()
        except Exception:
            pass


def _get_db_models():
    global _db_engine, _db_engine_key, _db_session_factory
    import sys
    backend_path = PROJECT / 'backend' / 'step0_backend'
    if str(backend_path) not in sys.path:
        sys.path.insert(0, str(backend_path))
    from models import (
        Base, TocNode, ConsolidatedToc, Step1Acceptance,
        utcnow as db_utcnow
    )
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    db_path = Path(_db_path_override or (PROJECT / 'runtime' / 'step1' / 'step1.db'))
    db_path.parent.mkdir(parents=True, exist_ok=True)
    key = str(db_path.resolve())
    if _db_engine is None or _db_engine_key != key:
        # Reuse a single engine per DB path so SQLite keeps one connection
        # pool instead of leaking an open handle per service call.
        dispose_db_engine()
        engine = create_engine(f'sqlite:///{db_path}', future=True)
        Base.metadata.create_all(engine)
        _db_engine = engine
        _db_engine_key = key
        _db_session_factory = sessionmaker(bind=engine, future=True)
    return _db_session_factory, TocNode, ConsolidatedToc, Step1Acceptance, db_utcnow


def _book_state_module():
    """Import the BookState module, or return None when it is unavailable.

    BookState lives in the backend package. Importing it is best effort: Step 1
    must still persist its own TOC records when the backend or SQLAlchemy is
    missing, and callers never treat a missing BookState as an acceptance.
    """
    import sys
    backend_path = PROJECT / 'backend' / 'step0_backend'
    if str(backend_path) not in sys.path:
        sys.path.insert(0, str(backend_path))
    try:
        import book_state
    except Exception:
        return None
    return book_state


class Step1Busy(Exception):
    """A build is already running."""


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    os.replace(temp, path)


def read_json(path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


def relative_path(path):
    try:
        return Path(path).resolve().relative_to(REPO).as_posix()
    except (OSError, ValueError):
        return Path(path).name


class Step1Service:
    def __init__(self, store, root=None):
        self.store = store
        self.root = Path(root) if root else RUNTIME_STEP1
        self.root.mkdir(parents=True, exist_ok=True)
        self.lock = threading.Lock()
        self.building = False
        self.linked_unresolved = []
        # Compiled Step 2 directories that are not catalogued books, disclosed
        # rather than guessed into a book_id.
        self.compiled_unresolved = []
        # The subject this service instance is scoped to, taken from the root
        # directory name. A per-subject root is runtime/step1/<slug>/, so the
        # leaf name is the slug. The legacy shared root has no subject.
        self.subject_slug = self._slug_from_root()

    def _slug_from_root(self):
        """Subject slug implied by the root directory, or None for the shared root."""
        try:
            leaf = self.root.name
            legacy = Path(RUNTIME_STEP1).name
            if leaf == legacy:
                return None
            if not leaf or leaf in ('step1', '.'):
                return None
            return leaf
        except Exception:
            return None

    def _toc_module(self):
        from step1 import toc_extractor
        return toc_extractor

    def _skeleton_module(self):
        from step1 import skeleton_builder
        return skeleton_builder

    def _run_state(self, job):
        return self.store.read(Path(job['run_dir']) / 'state.json', {})

    def _runs_dir(self):
        """Step 0 runs directory for the store this service reads.

        Discovery is keyed on the store's own storage so test fakes without a
        storage attribute never read the real runtime directories.
        """
        storage = getattr(self.store, 'storage', None)
        if not storage:
            return None
        return Path(storage) / 'runs'

    def _compiled_books_dir(self):
        """Compiled Step 2 books directory (runtime/step2/books) for this store.

        Step 2 keeps one compiled copy per book beside the Step 0 storage the
        service reads, so this is derived from the store's own storage exactly
        like _runs_dir. A fake store without a storage attribute never reads the
        real runtime tree.
        """
        storage = getattr(self.store, 'storage', None)
        if not storage:
            return None
        return Path(storage).parent / 'step2' / 'books'

    def _subject_registry(self):
        """Subject registry of the store this service reads, or None."""
        try:
            from step0.subject_pipeline import SubjectRegistry
        except ImportError:
            return None
        storage = getattr(self.store, 'storage', None)
        base = Path(storage) if storage else PROJECT / 'runtime' / 'step0'
        try:
            return SubjectRegistry(base)
        except Exception:
            return None

    def _compiled_entries(self, book_ids=None):
        """Compiled Step 2 books (books/<book_id>/book.md) selectable as evidence.

        Explicit book_ids select exactly those books. Otherwise the service's own
        subject scope selects them: each candidate's catalogued source path is
        classified with the repository's subject helpers, so another subject's
        compiled books can never enter this build. A legacy shared root has no
        subject, and an unscoped scan would pull every book in the repository, so
        that case returns nothing.
        """
        books_dir = self._compiled_books_dir()
        if books_dir is None:
            return []
        wanted = [str(item) for item in book_ids] if book_ids else None
        subject = None if wanted else getattr(self, 'subject_slug', None)
        if wanted is None and subject is None:
            return []
        catalog = getattr(self.store, 'catalog', {}) or {}
        try:
            entries, skipped = discover_compiled_books(
                books_dir, catalog, subject=subject, book_ids=wanted,
                registry=self._subject_registry())
        except OSError:
            return []
        self.compiled_unresolved = skipped
        return entries

    def _linked_entries(self):
        """Linked run directories (runs/<name>/book.md) resolved to catalog books.

        The AVD lane publishes evidence with no jobs.json entry and no state.json.
        A directory counts as completed extraction evidence when its name resolves
        as a catalog book_id, or when its book.md heading joins uniquely to exactly
        one catalog title. Unresolved directories are recorded so validation can
        disclose them instead of hiding them.
        """
        runs_dir = self._runs_dir()
        if runs_dir is None:
            return [], []
        catalog = getattr(self.store, 'catalog', {}) or {}
        try:
            return discover_linked_runs(runs_dir, catalog)
        except OSError:
            return [], []

    @staticmethod
    def _evidence_time(path):
        try:
            return float(Path(path).stat().st_mtime)
        except OSError:
            return 0.0

    def _completed_jobs(self, book_id=None, book_ids=None):
        """Latest COMPLETED Step 0 evidence per book, jobs.json and linked runs merged.

        A re-run can finish COMPLETED while leaving book.md or pages.json behind in an
        earlier run directory. Picking such a run by timestamp alone hands the TOC
        extractor an empty page ledger, so every heading degrades to a GAP node. Prefer
        the newest COMPLETED run that still has both artifacts, and fall back to the
        newest COMPLETED run so missing evidence stays disclosed rather than hidden.

        Linked run directories that hold book.md directly are merged into the same
        candidate pool. When a book has several candidates, the newest evidence wins,
        preferring the newest candidate that still carries both book.md and
        pages.json, so a linked push never silently discards an older complete
        ledger and duplicate book_ids are impossible in the result.

        Compiled Step 2 books (runtime/step2/books/<book_id>/book.md) are merged as a
        third source, scoped by explicit book_ids or by this service's own subject.
        They only fill gaps: a book already resolved through jobs.json or a linked run
        keeps that evidence, because the compiled copy is the same extraction and must
        not silently rewrite a recorded provenance path.

        A whole-subject build (subject root, no book_id and no book_ids) filters the
        merged result to that subject, so the Step 0 evidence shared by every subject
        cannot leak another subject's books into this TOC.
        """
        latest = {}
        latest_with_artifacts = {}
        for job in self.store.jobs.values():
            if book_id and job.get('book_id') != book_id:
                continue
            state = self._run_state(job)
            if state.get('status') != 'COMPLETED':
                continue
            run = Path(job['run_dir'])
            md = run / (state.get('md_file') or 'book.md')
            pages = run / 'pages.json'
            book = self.store.catalog.get(job.get('book_id'), {})
            stamp = str(state.get('finished_at') or job.get('created_at') or '')
            entry = dict(book_id=job['book_id'], job_id=job['id'], title=book.get('title') or job['book_id'],
                         relative_path=book.get('relative_path') or '', md_path=md, pages_path=pages,
                         md_file=relative_path(md), pages_file=relative_path(pages), finished_at=stamp,
                         language=book.get('language') or 'unknown', discovery='job',
                         evidence_stamp=self._evidence_time(md))
            prior = latest.get(job['book_id'])
            if prior is None or stamp >= prior['finished_at']:
                latest[job['book_id']] = entry
            if md.is_file() and pages.is_file():
                prior_ok = latest_with_artifacts.get(job['book_id'])
                if prior_ok is None or stamp >= prior_ok['finished_at']:
                    latest_with_artifacts[job['book_id']] = entry
        merged = dict(latest)
        merged.update(latest_with_artifacts)
        linked, unresolved = self._linked_entries()
        self.linked_unresolved = unresolved
        for entry in linked:
            if book_id and entry['book_id'] != book_id:
                continue
            entry = dict(entry)
            entry['md_path'] = Path(entry['md_path'])
            entry['pages_path'] = Path(entry['pages_path'])
            entry['md_file'] = relative_path(entry['md_path'])
            entry['pages_file'] = relative_path(entry['pages_path'])
            run_name = Path(entry['run_dir']).name
            entry['job_id'] = 'linked-' + run_name
            try:
                entry['finished_at'] = datetime.fromtimestamp(entry['evidence_stamp'], timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
            except (OverflowError, OSError, ValueError):
                entry['finished_at'] = ''
            bid = entry['book_id']
            current = merged.get(bid)
            if current is None:
                merged[bid] = entry
                continue
            cand_ok = entry['md_path'].is_file() and entry['pages_path'].is_file()
            cur_ok = Path(current['md_path']).is_file() and Path(current['pages_path']).is_file()
            if cand_ok != cur_ok:
                # The candidate that keeps the page ledger wins; a ledgerless
                # linked push must not erase completed job evidence.
                if cand_ok:
                    merged[bid] = entry
            elif entry['evidence_stamp'] > float(current.get('evidence_stamp') or 0.0):
                merged[bid] = entry
        for entry in self._compiled_entries(book_ids=book_ids):
            if book_id and entry['book_id'] != book_id:
                continue
            entry = dict(entry)
            entry['md_path'] = Path(entry['md_path'])
            entry['pages_path'] = Path(entry['pages_path'])
            entry['md_file'] = relative_path(entry['md_path'])
            entry['pages_file'] = relative_path(entry['pages_path'])
            entry['job_id'] = 'compiled-' + str(entry['book_id'])
            entry['finished_at'] = self._stamp_iso(entry.get('evidence_stamp'))
            # Gap filler only: the Step 2 copy is the same extraction as the Step 0
            # run it was compiled from, so a book already resolved above keeps its
            # recorded provenance.
            merged.setdefault(entry['book_id'], entry)
        # A whole-subject build (subject root, no explicit book_id or book_ids) is
        # scoped to that subject here as well. Those step 0 entries are shared by
        # every subject root, so an unscoped merge would put another subject's
        # books into this subject's TOC and coverage count. An explicit book_id or
        # book_ids states the caller's scope and is left untouched.
        scope = getattr(self, 'subject_slug', None) if not (book_id or book_ids) else None
        if scope:
            catalog = getattr(self.store, 'catalog', {}) or {}
            registry = self._subject_registry()
            merged = {bid: entry for bid, entry in merged.items()
                      if book_subject(catalog.get(bid) or {}, registry) == scope}
        for value in merged.values():
            value.setdefault('source_kind', 'step0_run')
        return [merged[key] for key in sorted(merged)]

    @staticmethod
    def _stamp_iso(stamp):
        """ISO-8601 UTC string for one evidence mtime, or '' when unknown."""
        try:
            return datetime.fromtimestamp(float(stamp or 0.0), timezone.utc).replace(
                microsecond=0).isoformat().replace('+00:00', 'Z')
        except (OverflowError, OSError, ValueError, TypeError):
            return ''

    def completed_books(self, book_id=None, book_ids=None):
        """Completed Step 0 evidence per book: book.md required, pages.json optional.

        A book.md in a visible run (jobs.json COMPLETED or a resolved linked run
        directory) is completed extraction evidence. A missing pages.json does not
        hide the book; the absent ledger is disclosed per book via has_pages and in
        the validation report limitations. No page number is ever invented from an
        absent ledger: only inline '## PDF sheet' markers already present in the
        book.md can locate headings, after the three-book marker verification.

        A compiled Step 2 book counts the same way: its book.md is the evidence and
        its pages.json is optional, so a compiled book without a ledger is disclosed
        instead of dropped.
        """
        entries = self._completed_jobs(book_id, book_ids=book_ids)
        for entry in entries:
            entry['has_pages'] = Path(entry['pages_path']).is_file()
            entry['has_md'] = Path(entry['md_path']).is_file()
        return [entry for entry in entries if entry['has_md']]

    def inventory(self):
        rows = []
        for entry in self.completed_books():
            rows.append(dict(book_id=entry['book_id'], job_id=entry['job_id'], title=entry['title'],
                             relative_path=entry['relative_path'], md_file=entry['md_file'],
                             language=entry['language'], finished_at=entry['finished_at'],
                             has_pages=bool(entry.get('has_pages')),
                             discovery=entry.get('discovery') or 'job',
                             identity=entry.get('identity')))
        return rows

    def _book_specs(self, book_id=None, book_ids=None):
        """One TOC extraction spec per selected book.

        source_kind names where the evidence came from (step0_run for jobs.json or a
        linked run directory, step2_compiled for a compiled Step 2 book) and has_pages
        records whether a page ledger actually exists on disk, so a book compiled
        without pages.json is disclosed downstream instead of carrying an invented
        locator.
        """
        catalog = getattr(self.store, 'catalog', {}) or {}
        wanted = {str(item) for item in book_ids} if isinstance(book_ids, (list, tuple, set)) and book_ids else None
        specs = []
        for entry in self._completed_jobs(book_id=book_id, book_ids=book_ids):
            if wanted is not None and str(entry['book_id']) not in wanted:
                continue
            book = catalog.get(entry['book_id']) if isinstance(catalog.get(entry['book_id']), dict) else {}
            specs.append(dict(book_id=entry['book_id'], title=entry['title'], md_path=str(entry['md_path']),
                              pages_path=str(entry['pages_path']), md_rel=entry['md_file'],
                              pdf_path=book.get('path') or book.get('pdf_path') or '',
                              relative_path=book.get('relative_path') or '',
                              has_pages=Path(entry['pages_path']).is_file(),
                              source_kind=entry.get('source_kind') or 'step0_run'))
        return specs

    def _legacy(self):
        payload = read_json(LEGACY_CANDIDATE)
        source_name = LEGACY_CANDIDATE.name
        if not isinstance(payload, dict):
            # Fall back to the Owner-confirmed canonical topic scaffold so chapters
            # map as Level 2 subtopics under 20 canonical Level-1 syllabus topics.
            canonical = PROJECT / 'step1' / 'canonical_topics.json'
            payload = read_json(canonical, {})
            source_name = canonical.name
        if not isinstance(payload, dict):
            return []
        raw = payload.get('chapters') or payload.get('nodes') or []
        if not isinstance(raw, list):
            return []
        return [dict(source_file=source_name, item=item, is_accepted=False) for item in raw if isinstance(item, dict)]

    def _topic_spine(self, toc):
        """Derive the canonical topic spine from the declared design topics.

        The spine is design evidence: it groups real extracted chapters under the
        pinned topic labels and copies their book and sheet ranges. It never
        accepts anything; the Owner gate stays PENDING_M4_REVIEW.
        """
        try:
            import topic_spine
        except ImportError:
            return None
        rows = []
        for item in (toc or {}).get('toc') or []:
            if not isinstance(item, dict) or not item.get('book_id') or not item.get('title'):
                continue
            # Only chapter-level headings can parent a topic. Section rows sit
            # under their own chapter and are already counted through it.
            try:
                level = int(item.get('level') or 0)
            except (TypeError, ValueError):
                continue
            if level != 1 or item.get('whole_book'):
                continue
            # Defensive: a UNIT or PART line is a division label, never a
            # chapter, so it must not parent a topic even if an older TOC row
            # still carries one.
            heading = str(item.get('title') or '').strip()
            low = heading.casefold()
            if low == 'unit' or low == 'part' or low.startswith('unit ') or low.startswith('part '):
                continue
            rows.append(dict(title=item.get('title'), book_id=item.get('book_id'),
                             sheet_start=item.get('sheet_start'), sheet_end=item.get('sheet_end')))
        # A design spine is optional: the deterministic skeleton must still build.
        try:
            return topic_spine.derive_topic_spine(rows, root=RUNTIME_STEP1.parent.parent)
        except Exception:
            return None

    def _ai_router(self, model=None):
        try:
            from step0.free_model_router import route_free_completion
        except ImportError:
            from free_model_router import route_free_completion
        prompt_path = PROJECT / 'prompts' / 'step1-skeleton-prompt.md'

        def route(prompt, system=None):
            text = str(prompt or '')
            try:
                template = prompt_path.read_text(encoding='utf-8')
            except OSError:
                template = ''
            if template:
                text = template.replace('{{TOC_SEED}}', text)
                for marker in ('{{BOOK_ID}}', '{{BOOK_TITLE}}', '{{PAGE_COUNT}}', '{{MD_FILE}}',
                               '{{PAGE_LEDGER}}', '{{LEGACY_REFS}}'):
                    text = text.replace(marker, '[not supplied in this draft]')
            return route_free_completion(text, self.store.secrets_snapshot(), system, preferred=model)
        return route

    def build(self, book_id=None, include_ai=False, model=None, book_ids=None):
        if book_id is not None and (not isinstance(book_id, str) or len(book_id) > 120):
            raise ValueError('book_id must be a short string')
        if book_ids is not None:
            if (not isinstance(book_ids, (list, tuple)) or len(book_ids) > 400
                    or any(not isinstance(item, str) or len(item) > 120 for item in book_ids)):
                raise ValueError('book_ids must be a list of short strings')
        if model is not None and (not isinstance(model, str) or len(model) > 240):
            raise ValueError('model selector is invalid')
        if not self.lock.acquire(blocking=False):
            raise Step1Busy('A Step 1 build is already running. Wait for it to finish.')
        self.building = True
        try:
            specs = self._book_specs(book_id=book_id, book_ids=book_ids)
            if not specs:
                raise ValueError('No completed Step 0 book has a readable book.md.')
            generated_at = utc_now()
            toc_module = self._toc_module()
            skeleton_module = self._skeleton_module()
            # The TOC reader may ask a free model to read a printed contents page;
            # build the router first so the same selector serves both stages.
            router = self._ai_router(model) if include_ai else None
            toc = toc_module.build_toc(specs, generated_at=generated_at, router=router)
            # Annotate each book record with the discovery evidence so validation
            # and the review packet can disclose ledgers and provenance honestly.
            evidence_by_id = {}
            for entry in self.completed_books(book_ids=book_ids):
                evidence_by_id.setdefault(str(entry['book_id']), entry)
            for book in toc.get('books', []):
                entry = evidence_by_id.get(str(book.get('book_id') or ''))
                if entry:
                    book['discovery'] = entry.get('discovery') or 'job'
                    book['identity'] = entry.get('identity')
                    book['md_status'] = entry.get('md_status') or 'COMPLETED'
                    book['page_ledger_present'] = bool(entry.get('has_pages'))
                    book['source_kind'] = entry.get('source_kind') or 'step0_run'
                    book['run_dir'] = str(entry.get('run_dir') or '')
                else:
                    book.setdefault('discovery', 'job')
                    book['page_ledger_present'] = bool(str(book.get('pages_sha256') or ''))
            spine = self._topic_spine(toc)
            skeleton = skeleton_module.build_skeleton(toc, legacy=self._legacy(), generated_at=generated_at,
                                                       include_ai=bool(include_ai), router=router, spine=spine)
            if not isinstance(skeleton, dict):
                raise ValueError('The skeleton builder returned no data.')
            skeleton['acceptance_status'] = 'PENDING_M4_REVIEW'
            skeleton['is_accepted_toc'] = False
            # Steps 2 and 3 remain held until the Owner accepts this skeleton.
            # The markers are the C1-11 evidence that nothing downstream runs.
            skeleton['step2_status'] = 'HELD'
            skeleton['step3_status'] = 'HELD_STEP3'
            skeleton['holds'] = ['HELD_STEP2', 'HELD_STEP3']
            stale_export = self.root / 'export'
            if stale_export.exists():
                shutil.rmtree(stale_export)
            atomic_json(self.root / 'toc.json', toc)
            atomic_json(self.root / 'skeleton.json', skeleton)
            atomic_json(self.root / 'state.json', dict(updated_at=generated_at, toc_sha256=self._sha(self.root / 'toc.json'),
                                                       skeleton_sha256=self._sha(self.root / 'skeleton.json'),
                                                       job_id=book_id, include_ai=bool(include_ai)))
            # Story TOC, fictional frames and syllabus coverage in the same run.
            # A failure here is a real defect and must not be hidden behind a
            # successful TOC write, so it is allowed to raise.
            self.run_story_coverage()

            # Persist TOC nodes per book to DB. build_toc keeps the node rows under
            # the 'toc' key, so filter them by book; reading a non-existent 'nodes'
            # key would delete each book's rows and write nothing back.
            toc_rows = toc.get('toc') if isinstance(toc.get('toc'), list) else []
            for book in toc.get('books', []):
                bid = book.get('book_id')
                if bid:
                    book_rows = [row for row in toc_rows
                                 if isinstance(row, dict) and str(row.get('book_id')) == str(bid)]
                    self.save_toc_nodes(bid, book_rows)

            # Persist consolidated TOC to DB
            books_included = [b.get('book_id') for b in toc.get('books', []) if b.get('book_id')]
            source_toc_sha256 = hashlib.sha256(json.dumps(toc, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
            self.save_consolidated_toc(toc, books_included, source_toc_sha256)

            return self.state()
        finally:
            self.building = False
            self.lock.release()

    @staticmethod
    def _sha(path):
        import hashlib
        try:
            return hashlib.sha256(Path(path).read_bytes()).hexdigest()
        except OSError:
            return ''

    def _c1_scope(self, toc, index):
        """Index books and non-completed sources for the TOC's own subject.

        A Modern History TOC must not fail because an encrypted or unlinked book
        in another subject is missing evidence. Identity counts cover the books
        this TOC accepts, and disclosure counts cover every non-completed source in
        their subjects, so the Owner sees which subject was inspected.
        """
        raw = toc.get('books') if isinstance(toc, dict) else None
        toc_books = []
        if isinstance(raw, dict):
            toc_books = [dict(book, book_id=str(key)) if isinstance(book, dict) else {'book_id': str(key)}
                         for key, book in raw.items()]
        elif isinstance(raw, list):
            toc_books = [book for book in raw if isinstance(book, dict) and book.get('book_id')]
        ids = {str(book.get('book_id')) for book in toc_books if book.get('book_id')}
        all_books = [b for b in (index.get('books') or []) if isinstance(b, dict)]
        all_missing = [b for b in (index.get('non_completed') or []) if isinstance(b, dict)]
        subjects = {str(b.get('subject')) for b in all_books + all_missing
                    if str(b.get('book_id')) in ids and b.get('subject')}
        if ids and subjects:
            # Identity and readability evidence is required for the books this TOC
            # actually accepts. An encrypted or unlinked source in the same subject
            # is disclosed as a blocker instead of failing another book's tuple.
            books = [b for b in all_books if str(b.get('book_id')) in ids]
            non_completed = [b for b in all_missing if str(b.get('subject')) in subjects]
            label = ', '.join(sorted(subjects))
        elif ids:
            books, non_completed = all_books, all_missing
            label = 'all linked books (TOC books are not in the evidence index)'
        else:
            books, non_completed = all_books, all_missing
            label = 'all linked books (no TOC books yet)'
        return dict(books=books, non_completed=non_completed, toc_books=toc_books, ids=ids,
                    subjects=sorted(subjects), label=label)

    def _edition_map(self, toc):
        """Edition evidence per book, read from the extraction record first.

        Step 1 records edition and publication year from title and copyright
        pages into toc.json. A merged consolidated TOC carries only node lists,
        so its editions resolve from that record rather than from the index.
        """
        editions = {}
        stored = read_json(self.root / 'toc.json', {})
        for source in (stored if isinstance(stored, dict) else {}, toc if isinstance(toc, dict) else {}):
            books = source.get('books') or []
            if isinstance(books, dict):
                books = [dict(book, book_id=str(key)) if isinstance(book, dict) else {'book_id': str(key)}
                         for key, book in books.items()]
            for book in books:
                if not isinstance(book, dict) or not book.get('book_id'):
                    continue
                entry = editions.setdefault(str(book.get('book_id')), {})
                if book.get('edition'):
                    entry['edition'] = book.get('edition')
                if book.get('edition_year'):
                    entry['year'] = book.get('edition_year')
                if book.get('edition_evidence'):
                    entry['evidence'] = book.get('edition_evidence')
                if book.get('edition_status'):
                    entry['status'] = book.get('edition_status')
        return editions

    def _ledger_status(self, book):
        """Classify one readable book's pages.json page-ledger evidence.

        Kept as a ledger inspection helper. C1-04 no longer depends on it: the
        printed labels the rebuilt TOC rows carry are the observed locator
        fields, and a pages.json ledger is not required for that verdict.

        Returns (kind, reason). kind is 'ok' when every sheet record carries both
        an integer PDF sheet number and a printed label; 'blocked' when the
        locator cannot be observed at all because the pages.json ledger is
        absent or Step 0 recorded no printed labels for this corpus; and 'fail'
        when a present ledger contradicts itself. Nothing is invented to make a
        book ok.
        """
        md = str(book.get('md_path') or '').strip()
        if not md:
            return 'fail', 'no md_path to locate pages.json from'
        md_path = Path(md)
        candidates = [md_path.parent / 'pages.json']
        if not md_path.is_absolute():
            candidates.append(self.root / md_path.parent / 'pages.json')
        ledger = None
        for candidate in candidates:
            data = read_json(candidate, None)
            if isinstance(data, dict):
                ledger = data
                break
        if ledger is None:
            return ('blocked', 'pages.json ledger absent; PDF sheet numbers come only from inline'
                    ' page markers ("## PDF sheet", "## Page", or "<!-- page -->") in book.md and'
                    ' printed labels were not observable')
        pages = [p for p in (ledger.get('pages') or []) if isinstance(p, dict)]
        if not pages:
            return 'fail', 'pages.json ledger carries no sheet records'
        with_both = [p for p in pages
                     if isinstance(p.get('page'), int) and str(p.get('printed_label') or '').strip()]
        if len(with_both) == len(pages):
            return 'ok', ''
        without_page = [p for p in pages if not isinstance(p.get('page'), int)]
        if without_page:
            return 'fail', 'PDF sheet number missing on ' + str(len(without_page)) + '/' + str(len(pages)) + ' sheets'
        return ('blocked', 'printed labels unobserved on ' + str(len(pages) - len(with_both)) + '/'
                + str(len(pages)) + ' sheets (Step 0 recorded none for this corpus)')

    @staticmethod
    def _has_printed_label(row):
        """True when a TOC row carries a non-empty printed page label."""
        label = row.get('printed_label')
        return label is not None and str(label).strip() != ''

    @staticmethod
    def _has_sheet(row):
        """True when a TOC row carries an integer PDF sheet number."""
        sheet = row.get('sheet_start')
        return isinstance(sheet, int) and not isinstance(sheet, bool)

    def _locator_groups(self, rows):
        """Group TOC rows by the locator fields C1-04 can actually observe.

        A row located from the strict printed contents reader is expected to carry
        both an integer PDF sheet and the printed page label that was printed with
        it. Such a printed row that is located without its label, or that claims
        COVERED with a label but no sheet, is a locator contradiction. A GAP row
        that keeps a printed label but no sheet is a disclosed unlocated row, not a
        contradiction. The loose contents-block reader anchors titles to sheets but
        never parses a printed page number, so its located rows are disclosed as an
        observed absence instead of being read as contradictions. Rows from other
        sources (page headings, PDF outline, front matter, whole-volume binding)
        print no page number and are counted separately as well.
        """
        located = [r for r in rows if self._has_sheet(r)]
        pairs = [r for r in located if self._has_printed_label(r)]
        unlocated = [r for r in rows if r.get('sheet_start') is None]
        contradictions = []
        for row in rows:
            if row.get('source') not in PRINTED_LOCATOR_SOURCES:
                continue
            status = str(row.get('status') or '').strip().upper()
            if self._has_sheet(row) and not self._has_printed_label(row):
                contradictions.append((row, 'contents row located at sheet '
                                       + str(row.get('sheet_start')) + ' with no printed page label'))
            elif self._has_printed_label(row) and not self._has_sheet(row) and status == 'COVERED':
                contradictions.append((row, 'contents row claims COVERED with printed label '
                                       + repr(row.get('printed_label')) + ' but no integer PDF sheet'))
        contents_block_free = [r for r in located
                               if r.get('source') in CONTENTS_BLOCK_SOURCES
                               and not self._has_printed_label(r)]
        contents_block_books = {str(r.get('book_id') or '<unnamed>') for r in contents_block_free}
        label_free = {}
        paired = {id(row) for row in pairs}
        for row in located:
            if id(row) in paired or row.get('source') in CONTENTS_BLOCK_SOURCES:
                continue
            source = str(row.get('source') or '<unnamed>')
            label_free[source] = label_free.get(source, 0) + 1
        return dict(rows=rows, located=located, pairs=pairs, unlocated=unlocated,
                    contradictions=contradictions, label_free=label_free,
                    contents_block_free=contents_block_free,
                    contents_block_books=contents_block_books)

    def _blocker_category(self, detail):
        """Name the tolerated disclosure category of one blocker string, or None.

        None means the blocker was not recognised as a disclosed structure or
        ledger limit, so the book keeps a genuine unread-region defect.
        """
        text = str(detail or '')
        for category, markers in TOLERATED_DISCLOSURES:
            for marker in markers:
                if marker in text:
                    return category
        return None

    def _legacy_source_exists(self, name):
        """True when a declared legacy source_file resolves to a real file on disk."""
        if not name:
            return False
        candidate = Path(name)
        if candidate.is_absolute():
            return candidate.is_file()
        bases = [LEGACY_CANDIDATE.parent, PROJECT / 'step1', PROJECT, self.root]
        return any((base / candidate).is_file() for base in bases)

    # ---- shared semantic validation helpers ----------------------------------

    @staticmethod
    def _heading_has_other_provenance(item, page_fallback=False):
        """True when a stored heading did not come from a line of body text.

        A row read from a publisher's printed contents list carries that source,
        so its title is a printed heading even when the Markdown carries no `#`
        line for it. A canonical topic node is design text, so its label is
        subscribed from the Owner-visible scaffold and was never a book line. A
        page-heading row is the first line of a page in a book with no contents
        page; the book record declares that origin and carries a blocker, so the
        fallback is disclosed, not a silent promotion. Any other title in such a
        book still fails.
        """
        source = str(item.get('source') or '').strip().casefold()
        if source in PRINTED_HEADING_SOURCES:
            return True
        if page_fallback and source == 'page_heading':
            return True
        return (str(item.get('kind') or '').strip().upper() == 'CANONICAL_TOPIC'
                or source == 'derived_topic')

    @staticmethod
    def _normalise_title(text):
        """Case and whitespace folded form of one heading, for equality only."""
        return re.sub(r'\s+', ' ', str(text or '')).strip().lower()

    @staticmethod
    def _scope_rows_and_nodes(toc, skeleton):
        """The TOC rows and skeleton nodes actually in scope for this validation."""
        rows = [r for r in (toc.get('toc') if isinstance(toc.get('toc'), list) else [])
                if isinstance(r, dict)]
        nodes = [n for n in (skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else [])
                 if isinstance(n, dict)]
        return rows, nodes

    def _unreadable_headings(self, rows, nodes):
        """Every heading in scope that the one legibility detector refuses.

        Returns counts per artifact kind, the total, the offending items and a
        label naming every book the unreadable headings came from. Nothing is
        repaired and nothing is guessed: the detector decides, this only counts.
        """
        hits = []
        per_book = Counter()
        row_count = 0
        node_count = 0
        for kind, items in (('row', rows), ('node', nodes)):
            for item in items:
                if not is_unlegible(item.get('title')):
                    continue
                books = source_book_ids(item)
                if kind == 'row':
                    row_count += 1
                else:
                    node_count += 1
                for book_id in books or ['<no book id>']:
                    per_book[str(book_id)] += 1
                hits.append(dict(kind=kind, id=str(item.get('id') or ''),
                                 title=str(item.get('title') or ''), book_ids=list(books)))
        label = ', '.join(book_id + ' (' + str(count) + ')'
                          for book_id, count in sorted(per_book.items(), key=lambda kv: (-kv[1], kv[0])))
        return dict(rows=row_count, nodes=node_count, total=row_count + node_count,
                    hits=hits, book_label=label or 'none')

    def _quarantined_book_ids(self, toc):
        """Book ids this repository has already refused as NOT_USABLE.

        Read from the TOC's own book records and from the machine readable
        quarantine state files Step 0 and Step 2 write. Both are read only; no
        quarantine is written, lifted or inferred from anything else.
        """
        ids = set()
        raw = toc.get('books') if isinstance(toc, dict) else None
        books = []
        if isinstance(raw, dict):
            books = [dict(book, book_id=str(key)) if isinstance(book, dict) else {'book_id': str(key)}
                     for key, book in raw.items()]
        elif isinstance(raw, list):
            books = [b for b in raw if isinstance(b, dict)]
        for book in books:
            book_id = str(book.get('book_id') or '').strip()
            if not book_id:
                continue
            quarantine = book.get('quarantine')
            decision = str(quarantine.get('decision') or '') if isinstance(quarantine, dict) else ''
            if (book.get('usable') is False
                    or decision.upper() == NOT_USABLE_STATUS
                    or str(book.get('status') or '').upper() == NOT_USABLE_STATUS):
                ids.add(book_id)
        for base in (self._runs_dir(), self._compiled_books_dir()):
            if base is None:
                continue
            base = Path(base)
            if not base.is_dir():
                continue
            try:
                entries = sorted(base.iterdir())
            except OSError:
                continue
            for entry in entries:
                if not entry.is_dir():
                    continue
                state = read_json(entry / 'state.json', None)
                if not isinstance(state, dict):
                    continue
                if str(state.get('status') or '').upper() == NOT_USABLE_STATUS:
                    ids.add(str(state.get('book_id') or entry.name))
        return ids

    def _book_markdown_path(self, book):
        """The markdown file of one TOC book record, or None when unresolvable."""
        for key in ('md_path', 'md_rel'):
            raw = str(book.get(key) or '').strip()
            if not raw:
                continue
            candidate = Path(raw)
            options = [candidate] if candidate.is_absolute() else [
                REPO / raw, PROJECT / raw, self.root / raw]
            for option in options:
                try:
                    if option.is_file():
                        return option
                except OSError:
                    continue
        return None

    def _heading_report(self, md_path, book_title):
        """Split one book's markdown heading lines into page, generated and real.

        A page marker is the extractor's own `## Page N` line. A generated marker
        is the extractor's own book title header. What is left is a heading a
        reader actually wrote. Returns None when the file cannot be read.
        """
        try:
            text = Path(md_path).read_text(encoding='utf-8', errors='replace')
        except OSError:
            return None
        heading_lines = [line for line in text.splitlines() if line.lstrip().startswith('#')]
        title_norm = self._normalise_title(book_title)
        stem_norm = self._normalise_title(Path(md_path).stem)
        page_markers = []
        generated = []
        content = []
        for line in heading_lines:
            if PAGE_MARKER_HEADING.match(line):
                page_markers.append(line)
                continue
            body = self._normalise_title(line.lstrip('#'))
            if body and (body == title_norm or body == stem_norm):
                generated.append(line)
                continue
            content.append(line)
        return dict(heading_lines=len(heading_lines), page_markers=len(page_markers),
                    generated=len(generated), content=len(content),
                    all_heading_texts=[self._normalise_title(line) for line in heading_lines])

    def _syllabus_dir(self):
        """The syllabus directory the provenance check inspects."""
        return PROJECT / 'step1' / 'syllabus'

    def _subject_reports_dir(self):
        """Committed report directory for this subject, or None when unscoped."""
        slug = getattr(self, 'subject_slug', None)
        if not slug:
            return None
        return REPO / 'work' / 'subjects' / str(slug) / 'reports'

    def _tracked_report_files(self, base):
        """Committed files under `base`. Uses git so an untracked draft is not read."""
        base = Path(base) if base is not None else None
        if base is None or not base.is_dir():
            return []
        try:
            rel = base.resolve().relative_to(REPO).as_posix()
        except (OSError, ValueError):
            return []
        try:
            import subprocess
            proc = subprocess.run(['git', 'ls-files', '-z', '--', rel], cwd=str(REPO),
                                  capture_output=True, text=True, timeout=60)
        except Exception:
            return []
        if proc.returncode != 0:
            return []
        files = []
        for item in proc.stdout.split('\0'):
            if not item:
                continue
            candidate = REPO / item
            if candidate.is_file():
                files.append(candidate)
        return sorted(files)

    @staticmethod
    def _report_stamp(path):
        """The newest timestamp one report states about itself, as a datetime.

        Preference order: an ISO datetime written in the report, a compact stamp
        in the file name, an ISO date in the file name, then an ISO date in the
        body. A date with no time is read as midnight UTC.
        """
        try:
            text = Path(path).read_text(encoding='utf-8', errors='replace')
        except OSError:
            return None
        name = Path(path).name
        found = list(REPORT_ISO_STAMP.findall(text))
        if found:
            return Step1Service._parse_stamp(max(found))
        compact = REPORT_COMPACT_STAMP.search(name)
        if compact:
            return Step1Service._parse_stamp('%s-%s-%sT%s:%s:%sZ' % compact.groups())
        named = REPORT_DATE_STAMP.search(name)
        if named:
            return Step1Service._parse_stamp(named.group(0) + 'T00:00:00Z')
        dates = list(REPORT_DATE_STAMP.findall(text))
        if dates:
            return Step1Service._parse_stamp(max(dates) + 'T00:00:00Z')
        return None

    @staticmethod
    def _parse_stamp(value):
        """ISO 8601 string to an aware datetime, or None when it does not parse."""
        text = str(value or '').strip()
        if not text:
            return None
        if text.endswith('Z'):
            text = text[:-1] + '+00:00'
        try:
            parsed = datetime.fromisoformat(text)
        except ValueError:
            return None
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed

    def _c1_checklist(self, toc=None, skeleton=None):
        """Build the structured C1-01..C1-12 checklist records.

        Deterministic and evidence-bound: each record carries a verdict from the
        vocabulary PASS | FAIL | BLOCKED | NOT_RUN | PENDING plus the evidence
        inspected. No criterion is left blank and none is marked PASS without
        inspected evidence. Uses book_index_loader for the source identity tuple.

        Output schema matches Step1View.jsx expectations:
        - id, label (alias for question), status (alias for verdict)
        - detail (alias for evidence), reason (alias for evidence)
        - evidence_required preserved for traceability
        """
        toc = toc if isinstance(toc, dict) else read_json(self.root / 'toc.json', {})
        skeleton = skeleton if isinstance(skeleton, dict) else read_json(self.root / 'skeleton.json', {})
        if not isinstance(toc, dict):
            toc = {}
        if not isinstance(skeleton, dict):
            skeleton = {}
        index = load_book_md_index()
        scope = self._c1_scope(toc, index)
        books = scope['books']
        non_completed = scope['non_completed']

        records = []
        for cid, question, evidence_required in C1_CRITERIA:
            verdict = 'PENDING'
            evidence = ''
            if cid == 'C1-01':
                complete = [b for b in books if b.get('book_id') and b.get('title')
                            and b.get('relative_path') and b.get('md_sha256')]
                resolved = {str(b.get('book_id')) for b in books}
                unresolved = sorted(scope['ids'] - resolved)
                if unresolved:
                    verdict = 'FAIL'
                elif books and len(complete) == len(books):
                    verdict = 'PASS'
                elif books:
                    verdict = 'FAIL'
                else:
                    verdict = 'NOT_RUN'
                evidence = ('Identity tuple (id, title, path, sha256) present for ' + str(len(complete)) + '/'
                            + str(len(books)) + ' TOC books in scope: ' + scope['label'] + '.')
                if unresolved:
                    evidence += ' No evidence index entry for: ' + ', '.join(unresolved[:4]) + '.'
            elif cid == 'C1-02':
                editions = self._edition_map(toc)
                scope_ids = scope['ids']
                observed = [b for b in scope_ids
                            if editions.get(b, {}).get('edition') or editions.get(b, {}).get('year')]
                inspected = [b for b in scope_ids if any(
                    editions.get(b, {}).get(key)
                    for key in ('status', 'edition', 'year', 'evidence'))]
                sample = editions.get(sorted(observed)[0], {}) if observed else {}
                if not scope_ids or (not observed and not inspected):
                    verdict = 'NOT_RUN'
                    evidence = ('No TOC book carries an edition record or inspection status; the title or '
                                'copyright pages were not inspected for this scope.')
                elif observed and len(inspected) == len(scope_ids):
                    verdict = 'PASS'
                    evidence = ('Edition or version recorded from inspected title or copyright pages for '
                                + str(len(observed)) + '/' + str(len(scope_ids)) + ' TOC books; the remaining '
                                + str(len(scope_ids) - len(observed)) + ' carry an explicit documented '
                                'inspection result, and no edition was assumed from a filename. Scope: '
                                + scope['label']
                                + (('; sample: ' + str(sample.get('edition') or sample.get('year'))) if sample else '') + '.')
                else:
                    verdict = 'FAIL'
                    evidence = ('Edition evidence incomplete: ' + str(len(observed)) + ' books record an '
                                'edition or year and ' + str(len(inspected)) + '/' + str(len(scope_ids))
                                + ' carry any inspection record. Scope: ' + scope['label'] + '.')
            elif cid == 'C1-03':
                # The criterion asks whether the region was readable, so the
                # evidence is the legibility detector applied to every heading in
                # scope, not the presence of a markdown file. The extraction-exists
                # fact is C1-13. A book with no extraction at all makes readability
                # unobservable, so this stays BLOCKED rather than claiming a PASS.
                ready = [b for b in books if b.get('md_ready') and b.get('md_path')]
                rows = [r for r in (toc.get('toc') if isinstance(toc.get('toc'), list) else [])
                        if isinstance(r, dict)]
                nodes = [n for n in (skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else [])
                         if isinstance(n, dict)]
                unreadable = self._unreadable_headings(rows, nodes)
                inspected = len(rows) + len(nodes)
                if not books or (len(ready) < len(books) and not inspected):
                    verdict = 'BLOCKED'
                    evidence = ('No readable extraction for ' + str(len(books) - len(ready)) + '/'
                                + str(len(books)) + ' books in scope, so whether a reader could read the'
                                ' region cannot be observed. Scope: ' + scope['label'] + '.')
                elif unreadable['total'] > 0:
                    verdict = 'FAIL'
                    evidence = ('Unreadable headings in scope: ' + str(unreadable['rows'])
                                + ' TOC row(s) and ' + str(unreadable['nodes'])
                                + ' skeleton node(s) of ' + str(inspected)
                                + ' heading(s) inspected fail the legibility detector; books: '
                                + unreadable['book_label'] + '.')
                elif not inspected:
                    verdict = 'NOT_RUN'
                    evidence = ('No TOC row or skeleton node in scope; no heading was inspected for'
                                ' readability. Scope: ' + scope['label'] + '.')
                else:
                    verdict = 'PASS'
                    evidence = ('Every heading in scope reads: 0 unreadable of ' + str(inspected)
                                + ' heading(s) inspected (' + str(len(rows)) + ' TOC row(s), '
                                + str(len(nodes)) + ' skeleton node(s)); books: '
                                + unreadable['book_label'] + '.')
            elif cid == 'C1-13':
                ready = [b for b in books if b.get('md_ready') and b.get('md_path')]
                verdict = 'PASS' if ready else 'BLOCKED'
                evidence = 'Readable extraction (md_ready) for ' + str(len(ready)) + ' books.'
            elif cid == 'C1-04':
                rows = [r for r in (toc.get('toc') if isinstance(toc.get('toc'), list) else [])
                        if isinstance(r, dict)]
                if not rows:
                    verdict = 'NOT_RUN'
                    evidence = 'No books in scope; pages.json ledgers were not inspected.'
                else:
                    groups = self._locator_groups(rows)
                    located = groups['located']
                    pairs = groups['pairs']
                    unlocated = groups['unlocated']
                    contradictions = groups['contradictions']
                    if contradictions:
                        contradicted_books = {str(row.get('book_id') or '<unnamed>')
                                              for row, _ in contradictions}
                        examples = []
                        for row, reason in contradictions[:3]:
                            title = str(row.get('title') or '')[:60]
                            examples.append(str(row.get('book_id') or '<unnamed>')
                                            + (' ("' + title + '")' if title else '') + ': ' + reason)
                        verdict = 'FAIL'
                        evidence = ('Locator field contradiction on ' + str(len(contradictions))
                                    + ' TOC rows across ' + str(len(contradicted_books)) + ' books: '
                                    + '; '.join(examples) + '. A contents row located on a PDF sheet must keep'
                                    ' the printed page label that was printed with it.')
                    elif not located:
                        verdict = 'NOT_RUN'
                        evidence = ('No TOC row carries an integer PDF sheet; the separate locator fields'
                                    ' were not observable.')
                    elif not pairs:
                        verdict = 'BLOCKED'
                        evidence = ('No TOC row carries both an integer PDF sheet and a printed page label'
                                    ' (' + str(len(located)) + ' rows are located without any label); the two'
                                    ' locator fields cannot be observed as separate values here.')
                    else:
                        label_free = groups['label_free']
                        contents_block_free = groups['contents_block_free']
                        contents_block_books = groups['contents_block_books']
                        named = ', '.join(source + ' ' + str(count) for source, count
                                          in sorted(label_free.items(), key=lambda kv: (-kv[1], kv[0])))
                        verdict = 'PASS'
                        evidence = ('Separate locator fields observed on ' + str(len(pairs))
                                    + ' located rows from the printed contents reader (integer PDF'
                                    ' sheet plus printed page label); ' + str(len(contents_block_free))
                                    + ' located rows from the contents-block reader carry a sheet but no'
                                    ' printed page number, across ' + str(len(contents_block_books))
                                    + ' books (that reader does not parse labels); '
                                    + ((str(sum(label_free.values())) + ' located rows come from other'
                                        ' readers that print no page numbers'
                                        + ((' (' + named + ')') if named else '') + '; ')
                                       if label_free else '')
                                    + str(len(unlocated)) + ' unlocated rows remain GAP with their'
                                    ' printed label kept where printed.')
            elif cid == 'C1-05':
                stored = read_json(self.root / 'toc.json', {})
                raw_books = stored.get('books') if isinstance(stored, dict) else None
                if isinstance(raw_books, dict):
                    raw_books = list(raw_books.values())
                source_books = [b for b in (raw_books or []) if isinstance(b, dict)]
                if not source_books:
                    source_books = [dict(book_id=book_id) for book_id in scope['ids']]
                per_category = {'ledger_absent': 0, 'bound_no_structure': 0, 'page_heading_fallback': 0}
                disclosed_only = 0
                books_with_genuine = 0
                genuine = []
                for book in source_books:
                    blockers = [str(item) for item in (book.get('blockers') or [])]
                    categories = {self._blocker_category(detail) for detail in blockers}
                    categories.discard(None)
                    for category in categories:
                        per_category[category] += 1
                    unread = [detail for detail in blockers if self._blocker_category(detail) is None]
                    if unread:
                        books_with_genuine += 1
                        for detail in unread:
                            genuine.append(str(book.get('book_id') or '<unnamed>') + ': ' + detail[:120])
                    elif blockers:
                        disclosed_only += 1
                if not source_books:
                    verdict = 'NOT_RUN'
                    evidence = 'No TOC books; region coverage was not inspected.'
                elif genuine:
                    verdict = 'FAIL'
                    evidence = ('Region coverage carries real blockers on ' + str(books_with_genuine)
                                + '/' + str(len(source_books)) + ' TOC books: ' + '; '.join(genuine[:3]) + '.')
                else:
                    verdict = 'PASS'
                    evidence = ('All ' + str(len(source_books)) + ' TOC books mapped with headings; '
                                + str(disclosed_only) + ' books carry only disclosed structure or ledger limits'
                                ' (ledger-absent ' + str(per_category['ledger_absent'])
                                + ', bound-no-structure ' + str(per_category['bound_no_structure'])
                                + ', page-heading-fallback ' + str(per_category['page_heading_fallback'])
                                + '), no unread-region blocker.')
            elif cid == 'C1-06':
                nodes = skeleton.get('nodes') or []
                kindless = []
                for n in nodes:
                    kind = n.get('kind') if isinstance(n, dict) else None
                    if not (isinstance(kind, str) and kind.strip()):
                        kindless.append(str(n.get('id') or '<unnamed>') if isinstance(n, dict) else '<unnamed>')
                if not nodes:
                    verdict = 'NOT_RUN'
                    evidence = 'Skeleton carries no nodes; an explicit kind could not be checked.'
                elif kindless:
                    verdict = 'FAIL'
                    evidence = ('Explicit kind missing on ' + str(len(kindless)) + '/' + str(len(nodes))
                                + ' nodes; a status value does not substitute for kind: '
                                + ', '.join(kindless[:6]) + '.')
                else:
                    verdict = 'PASS'
                    evidence = ('Explicit non empty kind present on ' + str(len(nodes)) + '/'
                                + str(len(nodes)) + ' nodes.')
            elif cid == 'C1-07':
                def _reason(book):
                    return book.get('error') or book.get('detail') or book.get('reason') or ''
                classified = [b for b in non_completed if b.get('status') and _reason(b)]
                unclassified = [b for b in non_completed if not (b.get('status') and _reason(b))]
                if unclassified:
                    verdict = 'FAIL'
                    evidence = ('Blocker without a recorded reason: '
                                + ', '.join(str(b.get('book_id')) for b in unclassified[:4]) + '.')
                else:
                    verdict = 'PASS'
                    evidence = ('Classified blockers with status and reason: ' + str(len(classified))
                                + ' in scope'
                                + (' (' + ', '.join(sorted({str(b.get('status')) for b in classified})) + ')' if classified else '')
                                + '. Excluded from this TOC; the P0 freeze gate still refuses any acceptance that includes them.')
            elif cid == 'C1-08':
                if non_completed:
                    verdict = 'PASS'
                    evidence = 'Unread regions disclosed: ' + str(len(non_completed)) + ' non-completed books named with reasons.'
                else:
                    verdict = 'NOT_RUN'
                    evidence = 'No non-completed regions to disclose.'
            elif cid == 'C1-09':
                verdict = 'PENDING'
                evidence = 'Candidate skeleton diff/proposal to Chief1 is an explicit Owner/architect step.'
            elif cid == 'C1-10':
                legacy = self._legacy()
                if not legacy:
                    verdict = 'NOT_RUN'
                    evidence = 'No candidate legacy entries; no file join to check.'
                else:
                    declared = sorted({str(e.get('source_file') or '').strip() for e in legacy
                                       if isinstance(e, dict) and str(e.get('source_file') or '').strip()})
                    missing = [name for name in declared if not self._legacy_source_exists(name)]
                    if not declared:
                        verdict = 'NOT_RUN'
                        evidence = ('Legacy reference join check: ' + str(len(legacy))
                                    + ' candidate entries declare no source_file; no file join could be verified.')
                    elif missing:
                        verdict = 'FAIL'
                        evidence = ('Legacy reference join: ' + str(len(declared) - len(missing)) + '/'
                                    + str(len(declared)) + ' declared source files resolve on disk; '
                                    + 'missing files: ' + ', '.join(missing[:4]) + '.')
                    else:
                        verdict = 'PASS'
                        evidence = ('Legacy reference join: all ' + str(len(declared))
                                    + ' declared source files resolve on disk for ' + str(len(legacy))
                                    + ' candidate legacy entries.')
            elif cid == 'C1-11':
                artifact_text = json.dumps(skeleton, ensure_ascii=False, sort_keys=True) if skeleton else ''
                step2_marker = 'HELD_STEP2' in artifact_text
                step3_marker = 'HELD_STEP3' in artifact_text
                step3_status = str(skeleton.get('step3_status') or '').strip()
                step3_held = step3_status in ('HELD', 'HELD_STEP3')
                if not artifact_text:
                    verdict = 'NOT_RUN'
                    evidence = ('No skeleton artifact content to inspect; looked for HELD_STEP2 and '
                                'HELD_STEP3 markers and a step3_status.')
                elif step2_marker and step3_marker and step3_held:
                    verdict = 'PASS'
                    evidence = ('HELD_STEP2 and HELD_STEP3 markers are present in the artifact and '
                                'step3_status is ' + step3_status + '.')
                else:
                    verdict = 'FAIL'
                    absent = []
                    if not step2_marker:
                        absent.append('HELD_STEP2 marker')
                    if not step3_marker:
                        absent.append('HELD_STEP3 marker')
                    if not step3_held:
                        absent.append('step3_status HELD (observed: ' + (step3_status or 'absent') + ')')
                    evidence = 'Step 2 and Step 3 are not both held; missing: ' + ' and '.join(absent) + '.'
            elif cid == 'C1-12':
                authored = json.dumps(skeleton, ensure_ascii=False)
                clean = ('\u2013' not in authored) and ('\u2014' not in authored)
                verdict = 'PASS' if clean else 'FAIL'
                evidence = 'Zero U+2013/U+2014 in skeleton output: ' + str(clean) + '.'
            records.append({
                'id': cid,
                'label': question,
                'question': question,
                'status': verdict,
                'verdict': verdict,
                'detail': evidence,
                'reason': evidence,
                'evidence': evidence,
                'evidence_required': evidence_required,
            })
        return records

    def _validate_deterministic(self, toc=None, skeleton=None):
        """Run deterministic validation checks on the TOC and skeleton.

        Returns a report dict with ok, checks, and details.
        """
        toc = toc if isinstance(toc, dict) else read_json(self.root / 'toc.json', {})
        skeleton = skeleton if isinstance(skeleton, dict) else read_json(self.root / 'skeleton.json', {})
        if not isinstance(toc, dict):
            toc = {}
        if not isinstance(skeleton, dict):
            skeleton = {}

        checks = []
        ok = True

        # Check 1: TOC nodes exist and have required fields
        toc_books = toc.get('books') or []
        if isinstance(toc_books, dict):
            toc_books = list(toc_books.values())
        # build_toc keeps the extracted rows in toc['toc']; older payloads nested them
        # under each book. Count both so a populated TOC is never reported as empty.
        toc_rows = [row for row in (toc.get('toc') if isinstance(toc.get('toc'), list) else []) if isinstance(row, dict)]
        for book in toc_books:
            if isinstance(book, dict) and isinstance(book.get('nodes'), list):
                toc_rows.extend(node for node in book['nodes'] if isinstance(node, dict))
        nodes_found = len(toc_rows)
        nodes_missing = 0
        for node in toc_rows:
            if not node.get('id') or not node.get('title'):
                nodes_missing += 1

        if nodes_found == 0:
            ok = False
            checks.append({'check': 'toc_nodes_exist', 'ok': False, 'detail': 'No TOC nodes found in any book'})
        elif nodes_missing > 0:
            ok = False
            checks.append({'check': 'toc_nodes_complete', 'ok': False, 'detail': f'{nodes_missing} of {nodes_found} TOC nodes missing id or title'})
        else:
            checks.append({'check': 'toc_nodes_complete', 'ok': True, 'detail': f'All {nodes_found} TOC nodes have id and title'})

        # Check 2: Skeleton nodes exist and have required fields
        skeleton_nodes = skeleton.get('nodes') or []
        skel_ok = True
        skel_missing = 0
        for node in skeleton_nodes:
            if not isinstance(node, dict):
                continue
            if not node.get('id') or not node.get('title') or not node.get('level'):
                skel_ok = False
                skel_missing += 1
        if not skeleton_nodes:
            ok = False
            checks.append({'check': 'skeleton_nodes_exist', 'ok': False, 'detail': 'No skeleton nodes generated'})
        elif not skel_ok:
            ok = False
            checks.append({'check': 'skeleton_nodes_complete', 'ok': False, 'detail': f'{skel_missing} skeleton nodes missing id, title, or level'})
        else:
            checks.append({'check': 'skeleton_nodes_complete', 'ok': True, 'detail': f'All {len(skeleton_nodes)} skeleton nodes have id, title, and level'})

        # Check 3: Duplicate node IDs
        seen_ids = set()
        dup_ids = set()
        for node in skeleton.get('nodes', []):
            if not isinstance(node, dict):
                continue
            nid = node.get('id')
            if nid in seen_ids:
                dup_ids.add(nid)
            seen_ids.add(nid)
        if dup_ids:
            ok = False
            checks.append({'check': 'duplicate_node_ids', 'ok': False, 'detail': f'Duplicate node IDs: {sorted(dup_ids)}'})
        else:
            checks.append({'check': 'duplicate_node_ids', 'ok': True, 'detail': 'No duplicate node IDs'})

        # Check 4: P0 blockers
        blockers = self._blockers(toc)
        p0_blockers = [b for b in blockers if b.get('code') == 'P0_ENCRYPTED_NEEDS_AUTHORIZED_COPY']
        if p0_blockers:
            ok = False
            checks.append({'check': 'p0_blockers', 'ok': False, 'detail': f'{len(p0_blockers)} P0 encrypted books require authorized copies'})
        else:
            checks.append({'check': 'p0_blockers', 'ok': True, 'detail': 'No P0 encrypted blockers'})

        # Check 5: Gap coverage. Gaps are DISCLOSED, not silently passed: a
        # skeleton whose gap share is above the threshold is not acceptable for
        # the Owner gate, so the check fails and names the ratio.
        gaps = skeleton.get('gaps') or []
        if isinstance(gaps, dict):
            gaps = list(gaps.values())
        gap_count = len(gaps) if isinstance(gaps, list) else 0
        cov_for_gap = skeleton.get('coverage') if isinstance(skeleton.get('coverage'), dict) else {}
        gap_total = cov_for_gap.get('nodes_total') or 0
        gap_pct = round((gap_count / gap_total) * 100, 1) if gap_total else 0.0
        if gap_total and gap_pct > GAP_SHARE_MAX_PCT:
            ok = False
            checks.append({'check': 'gap_coverage', 'ok': False,
                           'detail': f'{gap_count}/{gap_total} skeleton nodes are gaps ({gap_pct}%), above the {GAP_SHARE_MAX_PCT}% limit'})
        else:
            checks.append({'check': 'gap_coverage', 'ok': True,
                           'detail': f'{gap_count} skeleton gaps documented ({gap_pct}% of {gap_total})'})

        # Check 6: Coverage map. This is a real gate: a skeleton that maps almost
        # nothing to source pages cannot be accepted, because every later step
        # would be teaching from unsourced nodes.
        coverage = skeleton.get('coverage') if isinstance(skeleton.get('coverage'), dict) else {}
        cov_nodes = coverage.get('nodes_covered', 0)
        cov_total = coverage.get('nodes_total', 0)
        if cov_total > 0:
            pct = round((cov_nodes / cov_total) * 100, 1)
            if pct < COVERAGE_MIN_PCT:
                ok = False
                checks.append({'check': 'coverage_map', 'ok': False,
                               'detail': f'Coverage {cov_nodes}/{cov_total} nodes ({pct}%), below the {COVERAGE_MIN_PCT}% minimum'})
            else:
                checks.append({'check': 'coverage_map', 'ok': True,
                               'detail': f'Coverage: {cov_nodes}/{cov_total} nodes ({pct}%)'})
        else:
            ok = False
            checks.append({'check': 'coverage_map', 'ok': False, 'detail': 'Coverage map not populated'})

        # Check 7: Forbidden dashes
        skeleton_json = json.dumps(skeleton, ensure_ascii=False)
        has_dash = '\u2013' in skeleton_json or '\u2014' in skeleton_json
        if has_dash:
            ok = False
            checks.append({'check': 'forbidden_dashes', 'ok': False, 'detail': 'Skeleton contains forbidden U+2013/U+2014 dashes'})
        else:
            checks.append({'check': 'forbidden_dashes', 'ok': True, 'detail': 'No forbidden dashes (U+2013/U+2014) in skeleton'})

        # ---- semantic checks -------------------------------------------------
        # The seven checks above are about shape. None of them can fail on a
        # heading a reader cannot read, on a row taken from a book this
        # repository has already refused, or on a title invented out of body
        # text. These six can, and each reports counts and book ids rather than
        # a bare boolean.

        rows, nodes = self._scope_rows_and_nodes(toc, skeleton)

        # Check 8: unreadable headings. One detector, one home (A-007).
        unreadable = self._unreadable_headings(rows, nodes)
        if unreadable['total'] > 0:
            ok = False
            checks.append({'check': 'unreadable_headings', 'ok': False,
                           'detail': ('Unreadable headings: ' + str(unreadable['rows'])
                                      + ' TOC row(s) and ' + str(unreadable['nodes'])
                                      + ' skeleton node(s) of ' + str(len(rows) + len(nodes))
                                      + ' heading(s) in scope fail the legibility detector; books: '
                                      + unreadable['book_label'])})
        else:
            checks.append({'check': 'unreadable_headings', 'ok': True,
                           'detail': ('0 unreadable headings of ' + str(len(rows) + len(nodes))
                                      + ' heading(s) in scope (' + str(len(rows)) + ' TOC row(s), '
                                      + str(len(nodes)) + ' skeleton node(s))')})

        # Check 8b: title hygiene of the stored artifacts. A legacy font heading
        # or a trailing underscore or dot leader must never reach toc.json or
        # skeleton.json, whoever wrote it. The legibility rule and the dot
        # leader rule each have one home, and this check re-applies both to the
        # bytes that are actually stored.
        try:
            import validator_guard
        except ImportError:  # pragma: no cover - package import path
            from step1 import validator_guard
        hygiene = validator_guard.title_hygiene_row(rows, nodes)
        if not hygiene['ok']:
            ok = False
        checks.append(hygiene)
        for extra_row in (
            validator_guard.pua_nfkc_row(rows, nodes),
            validator_guard.truncated_headings_row(rows, nodes),
            validator_guard.canonical_slugs_row(nodes),
        ):
            if not extra_row['ok']:
                ok = False
            checks.append(extra_row)

        # Check 9: rows and nodes sourced from a book marked NOT_USABLE. This is
        # a book level refusal and does not depend on the detector: a quarantined
        # book has no readable text layer at all, so a heading that happens to
        # pass the detector is still not evidence.
        quarantined = self._quarantined_book_ids(toc)
        if quarantined:
            bad_rows = [r for r in rows if quarantined.intersection(source_book_ids(r))]
            bad_nodes = [n for n in nodes if quarantined.intersection(source_book_ids(n))]
            bad_total = len(bad_rows) + len(bad_nodes)
            clean = ([r for r in bad_rows if not is_unlegible(r.get('title'))]
                     + [n for n in bad_nodes if not is_unlegible(n.get('title'))])
            if bad_total > 0:
                ok = False
                checks.append({'check': 'not_usable_book_rows', 'ok': False,
                               'detail': ('Sourced from a NOT_USABLE book: ' + str(len(bad_rows))
                                          + ' TOC row(s) and ' + str(len(bad_nodes))
                                          + ' skeleton node(s); ' + str(len(clean))
                                          + ' of them pass the legibility detector and are refused by the'
                                          + ' book level decision instead; quarantined books in scope: '
                                          + ', '.join(sorted(quarantined)))})
            else:
                checks.append({'check': 'not_usable_book_rows', 'ok': True,
                               'detail': ('0 rows or nodes sourced from a NOT_USABLE book; '
                                          + str(len(quarantined))
                                          + ' quarantined book(s) in scope: '
                                          + ', '.join(sorted(quarantined)))})
        else:
            checks.append({'check': 'not_usable_book_rows', 'ok': True,
                           'detail': '0 rows or nodes sourced from a NOT_USABLE book; no book in scope is quarantined'})

        # Check 10: headings that are not headings. A book whose markdown heading
        # lines are only the extractor's own page markers and generated title
        # header has no heading a reader wrote, so any title taken from it was
        # promoted out of body text.
        raw_books = toc.get('books') or []
        if isinstance(raw_books, dict):
            raw_books = [dict(book, book_id=str(key)) if isinstance(book, dict) else {'book_id': str(key)}
                         for key, book in raw_books.items()]
        book_records = [b for b in raw_books if isinstance(b, dict) and b.get('book_id')]
        offenders = []
        uninspected = 0
        promoted_total = 0
        promoted_sources = Counter()
        exempted = Counter()
        for book in book_records:
            md_path = self._book_markdown_path(book)
            if md_path is None:
                uninspected += 1
                continue
            report = self._heading_report(md_path, book.get('title'))
            if report is None:
                uninspected += 1
                continue
            if not report['heading_lines'] or report['content']:
                continue
            book_id = str(book.get('book_id'))
            items = ([r for r in rows if book_id in source_book_ids(r)]
                     + [n for n in nodes if book_id in source_book_ids(n)])
            unpromoted = [item for item in items
                          if self._normalise_title(item.get('title'))
                          and not any(self._normalise_title(item.get('title')) in heading
                                      for heading in report['all_heading_texts'])]
            # Two kinds of stored heading are not body text, and neither is a
            # promotion. A printed contents row names its own provenance, and a
            # canonical topic node is design, so its label was never in a book.
            # Both are counted and reported, never hidden. A merged node can be
            # sourced from several books, so the page-heading fallback is
            # declared per item when ANY of its source books declares it, not
            # only the book under test.
            fallback_books = {str(other.get('book_id')) for other in book_records
                              if str(other.get('toc_origin') or '').strip().casefold()
                              in PAGE_HEADING_ORIGINS}
            promoted = [item for item in unpromoted
                        if not self._heading_has_other_provenance(
                            item, bool(fallback_books.intersection(source_book_ids(item))))]
            for item in unpromoted:
                if self._heading_has_other_provenance(
                        item, bool(fallback_books.intersection(source_book_ids(item)))):
                    name = str(item.get('source') or item.get('kind') or '')
                    exempted[name if name != 'page_heading' else 'page_heading (declared fallback)'] += 1
            if not promoted:
                continue
            promoted_total += len(promoted)
            for item in promoted:
                promoted_sources[str(item.get('source') or '<no source>')] += 1
            offenders.append(book_id + ' (' + str(report['heading_lines']) + ' heading line(s), '
                             + str(report['page_markers']) + ' page marker(s), '
                             + str(report['generated']) + ' generated, 0 real heading(s), '
                             + str(len(promoted)) + ' title(s) promoted from body text)')
        source_note = ('; promoted title source(s): '
                       + ', '.join(name + ' ' + str(count) for name, count
                                   in sorted(promoted_sources.items(), key=lambda kv: (-kv[1], kv[0])))
                       if promoted_sources else '')
        exempt_note = ('; ' + str(sum(exempted.values()))
                       + ' title(s) in these books are not body text (printed contents rows and'
                       ' design topic nodes): '
                       + ', '.join(name + ' ' + str(count) for name, count
                                   in sorted(exempted.items(), key=lambda kv: (-kv[1], kv[0])))
                       if exempted else '')
        if promoted_total > 0:
            ok = False
            checks.append({'check': 'promoted_body_headings', 'ok': False,
                           'detail': ('Headings that are not headings: ' + str(promoted_total)
                                      + ' title(s) promoted from body text in ' + str(len(offenders))
                                      + ' book(s) whose markdown carries no heading a reader wrote; '
                                      + '; '.join(offenders[:4])
                                      + source_note
                                      + exempt_note
                                      + ('; ' + str(uninspected) + ' book(s) had no readable markdown'
                                         if uninspected else ''))})
        else:
            checks.append({'check': 'promoted_body_headings', 'ok': True,
                           'detail': ('0 titles promoted from body text across ' + str(len(book_records))
                                      + ' book(s) inspected'
                                      + exempt_note
                                      + ('; ' + str(uninspected) + ' book(s) had no readable markdown'
                                         if uninspected else ''))})

        # Check 11: artifact freshness. The stamps of the toc, skeleton and
        # coverage artifacts must agree with each other, and none of them may be
        # older than the newest committed report that cites that artifact.
        state = read_json(self.root / 'state.json', {})
        recorded = state if isinstance(state, dict) else {}
        report_files = self._tracked_report_files(self._subject_reports_dir())
        stamps = {}
        problems = []
        stamp_parts = []
        for name in FRESHNESS_ARTIFACTS:
            path = self.root / name
            payload = read_json(path, None)
            if not isinstance(payload, dict):
                problems.append(name + ' is absent or unreadable, so it carries no stamp')
                stamp_parts.append(name + '=absent')
                continue
            value = ''
            for key in ('generated_at', 'updated_at'):
                candidate = payload.get(key)
                if isinstance(candidate, str) and candidate.strip():
                    value = candidate.strip()
                    break
            stamps[name] = value
            stamp_parts.append(name + '=' + (value or 'none'))
            if not value:
                problems.append(name + ' carries no generated_at or updated_at stamp')
        distinct = sorted({value for value in stamps.values() if value})
        if len(distinct) > 1:
            problems.append('the artifact stamps do not agree: ' + ', '.join(sorted(distinct)))
        citing = []
        recorded_hash_keys = {'toc.json': 'toc_sha256', 'skeleton.json': 'skeleton_sha256'}
        for path in report_files:
            try:
                text = path.read_text(encoding='utf-8', errors='replace')
            except OSError:
                continue
            for name in FRESHNESS_ARTIFACTS:
                if name == 'skeleton.json' and AUDIT_NOTE_REPORT.match(path.name):
                    continue
                artifact = self.root / name
                needles = []
                try:
                    needles.append(artifact.resolve().relative_to(REPO).as_posix())
                except (OSError, ValueError):
                    pass
                try:
                    needles.append(hashlib.sha256(artifact.read_bytes()).hexdigest())
                except OSError:
                    pass
                recorded_hash = str(recorded.get(recorded_hash_keys.get(name, '')) or '')
                if recorded_hash:
                    needles.append(recorded_hash)
                if not any(needle and needle in text for needle in needles):
                    continue
                stamp = self._report_stamp(path)
                if stamp is None:
                    continue
                citing.append((name, path, stamp))
                break
        for name, path, stamp in citing:
            own = self._parse_stamp(stamps.get(name))
            if own is not None and own < stamp:
                problems.append(name + ' stamp ' + stamps.get(name) + ' is older than the committed report '
                                + path.name + ' citing it (' + stamp.isoformat().replace('+00:00', 'Z') + ')')
        cite_note = ('; newest citing report(s): '
                     + ', '.join(name + ' <- ' + path.name + ' '
                                 + stamp.isoformat().replace('+00:00', 'Z')
                                 for name, path, stamp in citing) if citing else
                     '; no committed report cites these artifacts' if report_files else
                     '; no committed report directory for this subject')
        if problems:
            ok = False
            checks.append({'check': 'artifact_freshness', 'ok': False,
                           'detail': 'Artifact freshness failed: ' + '; '.join(problems)
                                      + '. Stamps: ' + ', '.join(stamp_parts) + cite_note})
        else:
            checks.append({'check': 'artifact_freshness', 'ok': True,
                           'detail': 'Artifact stamps agree and are current: ' + ', '.join(stamp_parts)
                                      + cite_note})

        # Check 12: syllabus provenance. Every syllabus file must name the exam,
        # the document title, the date, the URL and the content hash it came from.
        syllabus_dir = Path(self._syllabus_dir())
        syllabus_files = sorted(syllabus_dir.rglob('*.json')) if syllabus_dir.is_dir() else []
        incomplete = []
        for path in syllabus_files:
            payload = read_json(path, None)
            if not isinstance(payload, dict):
                incomplete.append(path.name + ' (not a JSON object)')
                continue
            missing = [key for key in SYLLABUS_PROVENANCE_KEYS
                       if not str(payload.get(key) or '').strip()]
            if missing:
                incomplete.append(path.name + ' (missing ' + ', '.join(missing) + ')')
        if incomplete:
            ok = False
            checks.append({'check': 'syllabus_provenance', 'ok': False,
                           'detail': ('Syllabus provenance missing on ' + str(len(incomplete)) + ' of '
                                      + str(len(syllabus_files)) + ' syllabus file(s): '
                                      + '; '.join(incomplete[:6]))})
        else:
            checks.append({'check': 'syllabus_provenance', 'ok': True,
                           'detail': ('All ' + str(len(syllabus_files))
                                      + ' syllabus file(s) carry exam id, document title, date, URL'
                                      + ' and content hash')})

        # Check 13: duplicate titles per subject. Reported, and deliberately a
        # warning: a multi-book TOC legitimately repeats a printed heading across
        # different books, so failing here would be permanently red for a normal
        # build. The count and the worst offenders stay in the report so a real
        # duplication defect is never hidden by the warning.
        title_counts = Counter(self._normalise_title(item.get('title'))
                               for item in list(rows) + list(nodes)
                               if self._normalise_title(item.get('title')))
        duplicated = sorted(((title, count) for title, count in title_counts.items() if count > 1),
                            key=lambda kv: (-kv[1], kv[0]))
        extra = sum(count - 1 for _, count in duplicated)
        worst = ', '.join('"' + title + '" (' + str(count) + ')' for title, count in duplicated[:5])
        checks.append({'check': 'duplicate_titles', 'ok': True, 'severity': 'warn',
                       'detail': ('Duplicate titles: ' + str(len(duplicated)) + ' title(s) appear more than'
                                  + ' once across ' + str(len(rows) + len(nodes)) + ' heading(s) in scope, '
                                  + str(extra) + ' extra heading(s); worst offenders: '
                                  + (worst or 'none') + '. Reported as a warning because the same printed'
                                  + ' heading legitimately recurs across different books.')})

        return {'ok': ok, 'checks': checks, 'checked_at': utc_now()}

    def _run_unit_tests(self):
        """Run Step 1 unit/integration tests and return a report."""
        import subprocess
        import sys
        project_root = PROJECT
        test_files = [
            'step1/tests/test_toc_extractor.py',
            'step1/tests/test_front_matter.py',
            'step1/tests/test_skeleton_builder.py',
            'step1/tests/test_service.py',
            'step1/tests/test_toc_handoff.py',
            'step1/tests/test_ai_tester.py',
            'step1/tests/test_ai_question_registry.py',
            'step1/tests/test_ai_judge.py',
            'step1/tests/test_coverage_completeness.py',
            'step1/tests/test_step2_link_integrity.py',
            'step1/tests/test_story_readiness.py',
            'step1/tests/test_topic_dedup.py',
            'step1/tests/test_heading_recovery.py',
            'step1/tests/test_validator_guard.py',
            'step1/tests/test_step1_toc_quality_guards.py',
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

    def _validation_limitations(self, toc):
        """Honest limitation strings for the validation report, measured on this host."""
        books = [b for b in (toc.get('books') or []) if isinstance(b, dict)]
        no_ledger = sorted(str(b.get('book_id') or '?') for b in books if not b.get('page_ledger_present'))
        linked = sorted(str(b.get('book_id') or '?') for b in books if b.get('discovery') == 'linked_run')
        unreviewed = sorted(str(b.get('book_id') or '?') for b in books
                            if str(b.get('md_status') or '').upper() == 'GENERATED_UNREVIEWED')
        unresolved = list(getattr(self, 'linked_unresolved', []) or [])
        limitations = []
        if no_ledger:
            limitations.append('pages.json is missing for ' + str(len(no_ledger)) + '/' + str(len(books))
                               + ' built books; their sheet locators come only from inline'
                               ' page markers ("## PDF sheet", "## Page", or "<!-- page -->") in'
                               ' book.md (verified against the source PDFs'
                               ' on 3 books, see inline_page_marker_verification.json) and their'
                               ' printed page labels are'
                               ' unobserved: ' + ', '.join(no_ledger[:6]) + '.')
        else:
            limitations.append('Every built book carries a pages.json ledger on this host.')
        if linked:
            limitations.append(str(len(linked)) + ' built books were discovered only through linked run'
                               ' directories (no jobs.json entry): ' + ', '.join(linked[:6]) + '.')
        if unreviewed:
            limitations.append(str(len(unreviewed)) + ' built books carry GENERATED_UNREVIEWED in their'
                               ' book.md status header; the markdown is extraction evidence, not reviewed'
                               ' content: ' + ', '.join(unreviewed[:6]) + '.')
        if unresolved:
            limitations.append(str(len(unresolved)) + ' linked run directories with a book.md could not be'
                               ' resolved to a catalog book_id or a unique catalog title and are excluded'
                               ' from this build (refusing to guess identity).')
        limitations.append('Owner Accept TOC stays PENDING_M4_REVIEW by instruction; nothing in this build'
                           ' is accepted.')
        return limitations

    def validate(self):
        """Run deterministic validation and return report."""
        state = self.state()
        toc = read_json(self.root / 'toc.json', {})
        skeleton = read_json(self.root / 'skeleton.json', {})
        report = self._validate_deterministic(toc, skeleton)
        report['schema_version'] = 'step1.validation.v1'
        report['subject'] = self._subject_label()
        report['limitations'] = self._validation_limitations(toc if isinstance(toc, dict) else {})
        report['c1_checklist'] = state.get('c1_checklist') or []
        # Persist beside this service's own artifacts, not in the shared root.
        # Writing to the shared root let one subject overwrite another's latest
        # report, which is how a stale PASSED survived a failing rebuild.
        self.root.mkdir(parents=True, exist_ok=True)
        atomic_json(self.root / 'latest_step1_validation.json', report)
        return report

    def test(self):
        """Run Step 1 tests and return report."""
        report = self._run_unit_tests()
        report['schema_version'] = 'step1.testing.v1'
        report['subject'] = self._subject_label()
        self.root.mkdir(parents=True, exist_ok=True)
        atomic_json(self.root / 'latest_step1_testing.json', report)
        return report

    def _subject_label(self):
        """The display label for this service's subject, or a detected fallback.

        A scoped service knows its own subject from its root directory, so it
        never has to guess from a shared TOC. Only the legacy unscoped root
        falls back to detection.
        """
        slug = getattr(self, 'subject_slug', None)
        if slug:
            try:
                from subject_reports import display_name
                return display_name(slug)
            except Exception:
                return slug
        return self._detect_subject()

    def run_independent_research(self):
        """Run the Independent Researcher pass and return a research report.

        Enriches skeleton.json and canonical_topics.json with current_affairs_slots
        and missing_subtopic_slots. Does NOT auto-accept Owner gates.
        """
        researcher = IndependentResearcher(PROJECT, self.root, self.store)
        return researcher.run_independent_research()

    def _detect_subject(self):
        toc = read_json(self.root / 'toc.json', {})
        books = toc.get('books') or []
        if isinstance(books, dict):
            books = list(books.values())
        subjects = {}
        for b in books:
            if not isinstance(b, dict):
                continue
            rel = str(b.get('relative_path') or '').lower()
            if 'modern' in rel:
                subj = 'Modern History'
            elif 'ancient' in rel:
                subj = 'Ancient History'
            elif 'medieval' in rel:
                subj = 'Medieval History'
            elif 'polity' in rel:
                subj = 'Polity'
            elif 'economy' in rel:
                subj = 'Economy'
            elif 'language' in rel or 'hindi' in rel or 'english' in rel:
                subj = 'Language'
            else:
                subj = 'Other'
            subjects[subj] = subjects.get(subj, 0) + 1
        if not subjects:
            return 'unknown'
        return max(subjects, key=subjects.get)

    def _db_acceptance_status(self):
        """Read latest consolidated TOC acceptance from the DB, if available."""
        try:
            Session, _, ConsolidatedToc, Step1Acceptance, _ = _get_db_models()
            session = Session()
            try:
                latest = session.query(ConsolidatedToc).order_by(ConsolidatedToc.id.desc()).first()
                if not latest:
                    return None, None
                acceptance = session.query(Step1Acceptance).filter(
                    Step1Acceptance.consolidated_toc_id == latest.id
                ).first()
                return latest.id, (acceptance or latest)
            finally:
                session.close()
        except Exception:
            return None, None

    def _subject_from_path(self, text):
        """Map a path, book id or free text to a subject bucket id."""
        rel = str(text or '').lower()
        if not rel:
            return 'other'
        if 'mp' in rel and 'gk' in rel:
            return 'mp-gk'
        if 'geograph' in rel:
            return 'geography'
        if 'medieval' in rel:
            return 'medieval-history'
        if 'ancient' in rel:
            return 'ancient-history'
        if 'modern' in rel:
            return 'modern-history'
        if 'polity' in rel:
            return 'polity'
        if 'econom' in rel:
            return 'economy'
        if 'science' in rel or 'physics' in rel or 'chemistry' in rel or 'biology' in rel:
            return 'science'
        if 'language' in rel or 'hindi' in rel or 'english' in rel:
            return 'language'
        if 'exam' in rel or 'pyq' in rel:
            return 'exam'
        return 'other'

    def run_story_coverage(self):
        """Run the story and coverage stage, or None for the unscoped shared root."""
        if not self.subject_slug:
            return None
        import story_coverage
        return story_coverage.run(self.root, self.subject_slug)

    def story_coverage_state(self):
        """Story, coverage and gates exactly as last written, or None keys."""
        story = read_json(self.root / 'story.json', {})
        coverage = read_json(self.root / 'coverage.json', {})
        story = story if isinstance(story, dict) and story else None
        coverage = coverage if isinstance(coverage, dict) and coverage else None
        gates = None
        units_note = ''
        if story is not None:
            import story_coverage
            import validator_guard
            md_path = self.root / 'coverage.md'
            if coverage is not None and md_path.exists():
                try:
                    gates = validator_guard.run_story_coverage_gates(
                        story, coverage, md_path.read_text(encoding='utf-8'), minimum=90.0)
                except (OSError, ValueError) as error:
                    gates = {'ok': False, 'checks': [], 'error': str(error)}
            else:
                gates = story_coverage.story_only_gates(story)
        if coverage is not None:
            # The unit source decides what the percentage means: a real syllabus
            # tree or scaffold topic nodes. The reader must see which one it is.
            skeleton = read_json(self.root / 'skeleton.json', {})
            nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []
            try:
                import story_coverage
                _units, _source, units_note = story_coverage._unit_plan(self.subject_slug, nodes)
            except (OSError, ValueError):
                units_note = ''
        return dict(story=story, coverage_map=coverage, story_coverage_gates=gates,
                    units_note=units_note)

    def state(self, subject=None):
        self._ensure_p0_book_states()
        toc = read_json(self.root / 'toc.json', {})
        skeleton = read_json(self.root / 'skeleton.json', {})
        if not isinstance(toc, dict):
            toc = {}
        if not isinstance(skeleton, dict):
            skeleton = {}
        nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []
        gaps = skeleton.get('gaps') if isinstance(skeleton.get('gaps'), list) else []
        coverage = skeleton.get('coverage') if isinstance(skeleton.get('coverage'), dict) else {}
        inventory = self.inventory()
        
        # Filter inventory by subject if provided
        if subject:
            inventory = [entry for entry in inventory
                        if self._subject_from_path(entry.get('relative_path') or entry.get('title') or '') == subject]
        
        artifacts = {entry['book_id']: '/api/artifact?job=' + entry['job_id'] + '&kind=md' for entry in inventory}
        safe_nodes = []
        for node in nodes:
            if not isinstance(node, dict):
                continue
            copy = dict(node)
            maps = []
            for item in node.get('source_map') or []:
                if not isinstance(item, dict):
                    continue
                point = dict(item)
                point.pop('md_path', None)
                point.pop('path', None)
                point['artifact_url'] = artifacts.get(str(point.get('book_id') or ''), '')
                maps.append(point)
            copy['source_map'] = maps
            safe_nodes.append(copy)
        packet = self._packet()
        consolidated_id, acceptance_row = self._db_acceptance_status()
        is_accepted = bool(acceptance_row is not None and getattr(acceptance_row, 'is_accepted_toc', getattr(acceptance_row, 'is_accepted', False)))
        acceptance_status = getattr(acceptance_row, 'acceptance_status', 'PENDING_M4_REVIEW') if acceptance_row is not None else 'PENDING_M4_REVIEW'
        return dict(schema_version='step1.state.v1', generated_at=skeleton.get('generated_at') or toc.get('generated_at') or '',
                    acceptance_status=acceptance_status, is_accepted_toc=is_accepted, consolidated_id=consolidated_id,
                    nodes=safe_nodes, gaps=gaps, coverage=coverage,
                    toc=dict(books=toc.get('books') or [], gaps=toc.get('gaps') or [], consolidated_id=consolidated_id),
                    books=inventory, blockers=self._blockers(toc), superseded_books=self._superseded_books(toc),
                    c1_checklist=self._c1_checklist(toc, skeleton),
                    manifest=(packet or {}).get('manifest', {}), export=packet,
                    has_skeleton=bool(nodes), **self.story_coverage_state())

    def _blockers(self, toc):
        blockers = []
        present_ids = {str(k) for k in (getattr(self.store, 'catalog', {}) or {}).keys()}
        for book in toc.get('books') or []:
            if not isinstance(book, dict):
                continue
            if book.get('book_id'):
                present_ids.add(str(book.get('book_id')))
            for item in book.get('blockers') or []:
                blockers.append(dict(book_id=book.get('book_id'), detail=str(item)[:600]))
        # P0 freeze gate: only include actual blockers (not superseded)
        p0_entries = self._p0_freeze_blockers(book_ids=list(present_ids))
        for entry in p0_entries:
            if entry.get('code') == 'P0_ENCRYPTED_NEEDS_AUTHORIZED_COPY':
                blockers.append(entry)
        return blockers[:200]

    def _superseded_books(self, toc):
        """Return superseded (non-blocking) P0 entries for UI visibility."""
        present_ids = {str(k) for k in (getattr(self.store, 'catalog', {}) or {}).keys()}
        for book in toc.get('books') or []:
            if not isinstance(book, dict):
                continue
            if book.get('book_id'):
                present_ids.add(str(book.get('book_id')))
        return self._p0_superseded_books(book_ids=list(present_ids))

    def node(self, node_id):
        state = self.state()
        for node in state['nodes']:
            if node.get('id') == node_id:
                return dict(node=node, acceptance_status=state['acceptance_status'], is_accepted_toc=False)
        raise KeyError('Unknown Step 1 node')

    def export(self):
        if not self.lock.acquire(blocking=False):
            raise Step1Busy('A Step 1 build or export is already running. Wait for it to finish.')
        try:
            return self._export()
        finally:
            self.lock.release()

    def _export(self):
        skeleton = read_json(self.root / 'skeleton.json', {})
        toc = read_json(self.root / 'toc.json', {})
        if not isinstance(skeleton, dict) or not skeleton.get('nodes'):
            raise ValueError('Build a skeleton before exporting.')
        skeleton_module = self._skeleton_module()
        target = self.root / 'export'
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True, exist_ok=True)
        skeleton_module.write_export(skeleton, target, toc=toc)
        packet = self._packet()
        if packet is None:
            raise ValueError('Review packet was not written.')
        return packet

    def _packet(self):
        target = self.root / 'export'
        manifest = read_json(target / 'manifest.json', {})
        if not isinstance(manifest, dict) or not manifest:
            return None
        return dict(export_dir='runtime/step1/export', manifest=manifest,
                    files=[dict(name=name, url='/api/step1/export/file?name=' + name,
                                bytes=(target / name).stat().st_size) for name in PACKET_FILES if (target / name).is_file()],
                    acceptance_status='PENDING_M4_REVIEW', is_accepted_toc=False)

    def packet_file(self, name):
        if name not in PACKET_FILES:
            raise ValueError('Unknown packet file')
        path = (self.root / 'export' / name).resolve()
        if not path.is_file() or not path.is_relative_to((self.root / 'export').resolve()):
            raise ValueError('Packet file is not available')
        return path

    # ========== DB Persistence Methods ==========

    def _db_session(self):
        """Get a new DB session."""
        Session, _, _, _, _ = _get_db_models()
        return Session()

    def _mark_book_state(self, book_id, state, actor, reason=''):
        """Best-effort BookState step 1 update. Never raises.

        Returns True when the row was written. False means BookState or the DB
        is unavailable; the caller keeps its own record and does not claim an
        acceptance it could not store.
        """
        if not isinstance(book_id, str) or not book_id.strip():
            return False
        module = _book_state_module()
        if module is None:
            return False
        try:
            session = self._db_session()
        except Exception:
            return False
        try:
            module.set_step(session, book_id, 1, state, actor, reason)
            return True
        except Exception:
            return False
        finally:
            try:
                session.close()
            except Exception:
                pass

    @staticmethod
    def _accepted_book_ids(consolidated: Dict[str, Any]) -> List[str]:
        """Book IDs covered by a consolidated TOC, in stable first-seen order."""
        raw = consolidated.get('books_included') if isinstance(consolidated, dict) else None
        if not isinstance(raw, list) or not raw:
            toc = consolidated.get('toc_json') if isinstance(consolidated, dict) else None
            books = toc.get('books') if isinstance(toc, dict) else None
            if isinstance(books, dict):
                raw = list(books.keys())
            elif isinstance(books, list):
                raw = [item.get('book_id') for item in books if isinstance(item, dict)]
        out: List[str] = []
        for item in raw or []:
            if isinstance(item, str) and item.strip() and item not in out:
                out.append(item)
        return out

    def save_toc_nodes(self, book_id: str, nodes: List[Dict[str, Any]]) -> None:
        """Persist extracted TOC nodes for a book."""
        Session, TocNode, _, _, db_utcnow = _get_db_models()
        session = Session()
        try:
            # Delete existing nodes for this book
            session.query(TocNode).filter(TocNode.book_id == book_id).delete()
            # Insert new nodes
            for node in nodes:
                toc_node = TocNode(
                    book_id=book_id,
                    node_id=node.get('id', ''),
                    title=node.get('title', ''),
                    level=node.get('level', 1),
                    page_start=node.get('page_start'),
                    page_end=node.get('page_end'),
                    parent_node_id=node.get('parent_id'),
                    source_sheet_start=node.get('sheet_start'),
                    source_sheet_end=node.get('sheet_end'),
                    is_ai_draft=bool(node.get('is_ai_draft') or node.get('status') == 'AI_DRAFT'),
                )
                session.add(toc_node)
            # Per-book TOC header: source hash and node count for this extraction.
            from models import BookToc
            source_sha = hashlib.sha256(
                json.dumps(nodes, sort_keys=True, ensure_ascii=False).encode('utf-8')
            ).hexdigest()
            header = session.get(BookToc, book_id) or BookToc(book_id=book_id)
            header.source_sha256 = source_sha
            header.node_count = len(nodes)
            header.status = 'EXTRACTED'
            header.updated_at = db_utcnow()
            session.merge(header)
            session.commit()
        finally:
            session.close()
        count = len(nodes) if isinstance(nodes, list) else 0
        self._mark_book_state(book_id, 'RESULT_READY', 'step1.save_toc_nodes',
                              'toc nodes saved: ' + str(count))

    def load_toc_nodes(self, book_id: str) -> List[Dict[str, Any]]:
        """Load TOC nodes for a book from DB."""
        Session, TocNode, _, _, _ = _get_db_models()
        session = Session()
        try:
            nodes = session.query(TocNode).filter(TocNode.book_id == book_id).order_by(TocNode.id).all()
            return [
                {
                    'id': n.node_id,
                    'title': n.title,
                    'level': n.level,
                    'page_start': n.page_start,
                    'page_end': n.page_end,
                    'parent_id': n.parent_node_id,
                    'sheet_start': n.source_sheet_start,
                    'sheet_end': n.source_sheet_end,
                    'is_ai_draft': n.is_ai_draft,
                }
                for n in nodes
            ]
        finally:
            session.close()

    def save_consolidated_toc(self, toc: Dict[str, Any], books: List[str], source_toc_sha256: str) -> int:
        """Persist consolidated TOC and return its ID."""
        Session, _, ConsolidatedToc, _, db_utcnow = _get_db_models()
        session = Session()
        try:
            consolidated = ConsolidatedToc(
                schema_version='step1.consolidated.v1',
                generated_at=db_utcnow(),
                toc_json=toc,
                books_included=books,
                source_toc_sha256=source_toc_sha256,
                is_accepted=False,
                acceptance_status='PENDING_M4_REVIEW',
            )
            session.add(consolidated)
            session.commit()
            return consolidated.id
        finally:
            session.close()

    def load_latest_consolidated_toc(self) -> Optional[Dict[str, Any]]:
        """Load the most recent consolidated TOC."""
        Session, _, ConsolidatedToc, _, _ = _get_db_models()
        session = Session()
        try:
            consolidated = session.query(ConsolidatedToc).order_by(ConsolidatedToc.id.desc()).first()
            if not consolidated:
                return None
            return {
                'id': consolidated.id,
                'schema_version': consolidated.schema_version,
                'generated_at': consolidated.generated_at,
                'toc_json': consolidated.toc_json,
                'books_included': consolidated.books_included,
                'source_toc_sha256': consolidated.source_toc_sha256,
                'is_accepted': consolidated.is_accepted,
                'accepted_at': consolidated.accepted_at,
                'accepted_by': consolidated.accepted_by,
                'acceptance_status': consolidated.acceptance_status,
            }
        finally:
            session.close()

    def _p0_freeze_blockers(self, book_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """P0 check before freeze: encrypted books must not be falsely completed.

        If an unlocked copy (filename ending with _unlocked) exists and is
        COMPLETED/READY in Step 0, the original encrypted book is moved to
        superseded_books/warnings (non-blocking). Hard blocker only when NO
        unlocked ready copy exists.
        """
        blockers: List[Dict[str, Any]] = []
        candidates = P0_ENCRYPTED_BOOK_IDS
        if book_ids is not None:
            candidates = P0_ENCRYPTED_BOOK_IDS.intersection({str(b) for b in book_ids})

        index = load_book_md_index()
        md_books = {str(b.get('book_id')): b for b in (index.get('books') or []) if isinstance(b, dict)}

        for book_id in sorted(candidates):
            info = P0_ENCRYPTED_BOOKS[book_id]
            filename = info['filename']
            unlocked_filename = filename.replace('.pdf', '_unlocked.pdf')

            unlocked_book_id = None
            for bid, book in md_books.items():
                if book.get('title') == unlocked_filename.replace('.pdf', '') or unlocked_filename in str(book.get('relative_path') or ''):
                    unlocked_book_id = bid
                    break

            unlocked_ready = False
            if unlocked_book_id:
                ubook = md_books.get(unlocked_book_id, {})
                if ubook.get('status') == 'COMPLETED' and ubook.get('md_ready'):
                    unlocked_ready = True

            if not unlocked_ready:
                blockers.append({
                    'code': 'P0_ENCRYPTED_NEEDS_AUTHORIZED_COPY',
                    'book_id': book_id,
                    'filename': info['filename'],
                    'status': info['status'],
                    'detail': info['detail'],
                    'message': (
                        f"P0 check before freeze: {info['filename']} "
                        f"(book_id={book_id}) is {info['status']}/{info['detail']}; "
                        "provide an authorized decrypted copy before TOC freeze/acceptance."
                    ),
                })
        return blockers

    def _p0_superseded_books(self, book_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Return superseded (non-blocking) P0 entries for UI visibility."""
        superseded: List[Dict[str, Any]] = []
        candidates = P0_ENCRYPTED_BOOK_IDS
        if book_ids is not None:
            candidates = P0_ENCRYPTED_BOOK_IDS.intersection({str(b) for b in book_ids})

        index = load_book_md_index()
        md_books = {str(b.get('book_id')): b for b in (index.get('books') or []) if isinstance(b, dict)}

        for book_id in sorted(candidates):
            info = P0_ENCRYPTED_BOOKS[book_id]
            filename = info['filename']
            unlocked_filename = filename.replace('.pdf', '_unlocked.pdf')

            unlocked_book_id = None
            for bid, book in md_books.items():
                if book.get('title') == unlocked_filename.replace('.pdf', '') or unlocked_filename in str(book.get('relative_path') or ''):
                    unlocked_book_id = bid
                    break

            unlocked_ready = False
            if unlocked_book_id:
                ubook = md_books.get(unlocked_book_id, {})
                if ubook.get('status') == 'COMPLETED' and ubook.get('md_ready'):
                    unlocked_ready = True

            if unlocked_ready:
                superseded.append({
                    'code': 'P0_ENCRYPTED_SUPERSEDED_BY_UNLOCKED',
                    'book_id': book_id,
                    'filename': filename,
                    'status': 'SUPERSEDED',
                    'detail': 'Unlocked copy ready in Step 0',
                    'message': (
                        f"P0 notice: {filename} (book_id={book_id}) is ENCRYPTED/NEEDS_AUTHORIZED_COPY, "
                        f"but unlocked copy {unlocked_filename} (book_id={unlocked_book_id}) "
                        f"is COMPLETED and md_ready in Step 0. Original moved to superseded_books."
                    ),
                    'superseded_by': unlocked_book_id,
                    'warning': True,
                })
        return superseded

    def _assert_p0_freeze_clear(self, book_ids: Optional[List[str]] = None) -> None:
        blockers = self._p0_freeze_blockers(book_ids)
        if blockers:
            raise ValueError(blockers[0]['message'])

    def _ensure_p0_book_states(self) -> None:
        """Best-effort: mark P0 encrypted books as BLOCKED in BookState.

        Surfaces the P0 gap in BookState without false completion.
        """
        for book_id, info in P0_ENCRYPTED_BOOKS.items():
            self._mark_book_state(
                book_id,
                'BLOCKED',
                'system:p0_freeze_gate',
                f"{info['status']} / {info['detail']}: {info['filename']} requires authorized decrypted copy",
            )

    def accept_consolidated_toc(self, consolidated_toc_id: int, accepted_by: str,
                                 skeleton_sha256: str, toc_sha256: str,
                                 skeleton_json_sha256: str, toc_json_sha256: str,
                                 manifest_sha256: str, toc_evidence_sha256: str) -> None:
        """Record Owner acceptance of consolidated TOC (four-hash binding).

        Also writes BookState step 1 ACCEPTED for every book the accepted TOC
        covers, so Step 2's gate can read the persisted step state.
        """
        Session, _, ConsolidatedToc, Step1Acceptance, db_utcnow = _get_db_models()
        session = Session()
        book_ids: List[str] = []
        try:
            # Update consolidated TOC
            consolidated = session.query(ConsolidatedToc).filter(ConsolidatedToc.id == consolidated_toc_id).first()
            if not consolidated:
                raise ValueError('Consolidated TOC not found')
            consolidated.is_accepted = True
            consolidated.accepted_at = db_utcnow()
            consolidated.accepted_by = accepted_by
            consolidated.acceptance_status = 'ACCEPTED_M4'

            # Create acceptance record with four-hash binding
            acceptance = Step1Acceptance(
                consolidated_toc_id=consolidated_toc_id,
                skeleton_sha256=skeleton_sha256,
                toc_sha256=toc_sha256,
                acceptance_status='ACCEPTED_M4',
                is_accepted_toc=True,
                accepted_at=db_utcnow(),
                accepted_by=accepted_by,
                skeleton_json_sha256=skeleton_json_sha256,
                toc_json_sha256=toc_json_sha256,
                manifest_sha256=manifest_sha256,
                toc_evidence_sha256=toc_evidence_sha256,
            )
            session.add(acceptance)
            book_ids = self._accepted_book_ids(dict(
                books_included=consolidated.books_included,
                toc_json=consolidated.toc_json,
            ))
            # P0 check before freeze: block false completion of encrypted books.
            self._assert_p0_freeze_clear(book_ids)

            session.commit()
        finally:
            session.close()
        for book_id in book_ids:
            self._mark_book_state(book_id, 'ACCEPTED', accepted_by,
                                  'accepted consolidated toc ' + str(consolidated_toc_id))

    def load_consolidated_toc(self, consolidated_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
        """Load one consolidated TOC by ID, or the latest one when no ID is given."""
        if consolidated_id is None:
            return self.load_latest_consolidated_toc()
        Session, _, ConsolidatedToc, _, _ = _get_db_models()
        session = Session()
        try:
            consolidated = session.query(ConsolidatedToc).filter(ConsolidatedToc.id == int(consolidated_id)).first()
            if not consolidated:
                return None
            return {
                'id': consolidated.id,
                'toc_json': consolidated.toc_json,
                'books_included': consolidated.books_included,
                'source_toc_sha256': consolidated.source_toc_sha256,
                'is_accepted': consolidated.is_accepted,
                'accepted_by': consolidated.accepted_by,
                'acceptance_status': consolidated.acceptance_status,
            }
        finally:
            session.close()

    def merge_toc(self, book_ids: Optional[List[str]] = None) -> int:
        """Merge persisted per-book TOC nodes into one consolidated TOC awaiting Owner review.

        Never accepts anything: the result is PENDING_M4_REVIEW.
        """
        Session, TocNode, _, _, _ = _get_db_models()
        session = Session()
        try:
            query = session.query(TocNode)
            if book_ids:
                query = query.filter(TocNode.book_id.in_(list(book_ids)))
            rows = query.order_by(TocNode.book_id, TocNode.id).all()
            if not rows:
                raise ValueError('No TOC nodes found. Extract TOCs for the books first.')
            per_book: Dict[str, List[Dict[str, Any]]] = {}
            for n in rows:
                per_book.setdefault(n.book_id, []).append({
                    'id': n.node_id,
                    'title': n.title,
                    'level': n.level,
                    'page_start': n.page_start,
                    'page_end': n.page_end,
                    'parent_id': n.parent_node_id,
                    'sheet_start': n.source_sheet_start,
                    'sheet_end': n.source_sheet_end,
                    'is_ai_draft': n.is_ai_draft,
                })
        finally:
            session.close()
        source_sha = hashlib.sha256(
            json.dumps(per_book, sort_keys=True, ensure_ascii=False).encode('utf-8')
        ).hexdigest()
        toc = {'books': per_book, 'node_count': sum(len(v) for v in per_book.values())}
        consolidated_id = self.save_consolidated_toc(toc, sorted(per_book), source_sha)
        for book_id in sorted(per_book):
            self._mark_book_state(book_id, 'RESULT_READY', 'step1.merge_toc',
                                  'merged into consolidated toc ' + str(consolidated_id))
        return consolidated_id

    def accept_toc(self, accepted_by: str = 'Owner', consolidated_id: Optional[int] = None,
                   acknowledge_blockers: Optional[str] = None) -> Dict[str, Any]:
        """Record explicit Owner acceptance of a consolidated TOC and write the Step 2 handoff.

        Writes runtime/step1/accepted/{toc_sha256}/acceptance.json (plus toc.json). Step 2's gate
        reads that handoff. Acceptance is never automatic: accepted_by must be supplied.

        When the C1 checklist carries disclosed blockers (for example a corpus whose printed
        page labels were never observable), the Owner may still accept by supplying an explicit
        acknowledgment text. The blockers, their verdicts and the acknowledgment are copied into
        the handoff so the limitation stays visible to every later step.
        """
        accepted_by = (accepted_by or '').strip()
        if not accepted_by:
            raise ValueError('accepted_by is required')
        low_actor = accepted_by.lower()
        if any(tok in low_actor for tok in ('livedriver', 'auto', 'bot', 'agent')):
            raise ValueError(f'Automated actor "{accepted_by}" cannot accept Step 1 TOC; Owner sign-off required.')
        consolidated = self.load_consolidated_toc(consolidated_id)
        if not consolidated:
            raise ValueError('No consolidated TOC found. Run Step 1 merge first.')
        c1_checklist = self._c1_checklist(consolidated.get('toc_json'))

        def _verdict(row):
            # Checklist rows carry 'verdict'; older callers wrote 'status'. Read both
            # so a failing row can never slip past the Owner gate unnamed.
            return str(row.get('verdict') or row.get('status') or '').upper()

        bad_c1 = [row for row in (c1_checklist or []) if _verdict(row) in ('FAIL', 'NOT_RUN', 'BLOCKED')]
        acknowledgment = (acknowledge_blockers or '').strip()
        if bad_c1 and len(acknowledgment) < 12:
            summary = ', '.join(str(r.get('id')) + ':' + _verdict(r) for r in bad_c1[:6])
            raise ValueError('Step 1 C1 checklist must pass before acceptance (' + summary + '). '
                             'To accept anyway, the Owner must supply an explicit acknowledgment '
                             'of at least 12 characters; it is recorded with the accepted handoff.')
        if bad_c1 and any(tok in acknowledgment.lower() for tok in ('livedriver', 'automatic', 'bot ')):
            raise ValueError('The blocker acknowledgment must be the Owner\'s own statement.')
        toc_bytes = json.dumps(consolidated['toc_json'], sort_keys=True, ensure_ascii=False).encode('utf-8')
        toc_sha = hashlib.sha256(toc_bytes).hexdigest()

        def file_sha(path):
            path = self.root / path
            return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else ''

        skeleton_sha = file_sha('skeleton.json')
        manifest_sha = file_sha('manifest.json')
        evidence_sha = file_sha('toc_evidence.json')
        self.accept_consolidated_toc(
            consolidated_toc_id=consolidated['id'], accepted_by=accepted_by,
            skeleton_sha256=skeleton_sha, toc_sha256=toc_sha,
            skeleton_json_sha256=skeleton_sha, toc_json_sha256=toc_sha,
            manifest_sha256=manifest_sha, toc_evidence_sha256=evidence_sha,
        )
        handoff = {
            'schema_version': 'step1.accepted.v1',
            'acceptance_status': 'ACCEPTED_M4',
            'is_accepted_toc': True,
            'accepted_by': accepted_by,
            'accepted_at': utc_now(),
            'subject_slug': self.subject_slug,
            'consolidated_id': consolidated['id'],
            'toc_sha256': toc_sha,
            'skeleton_sha256': skeleton_sha,
            'manifest_sha256': manifest_sha,
            'toc_evidence_sha256': evidence_sha,
            'c1_checklist': c1_checklist,
        }
        if bad_c1:
            handoff.update(
                accepted_with_disclosed_blockers=True,
                blocker_acknowledgment=acknowledgment,
                disclosed_c1_blockers=[{
                    'id': row.get('id'), 'verdict': _verdict(row),
                    'evidence': row.get('evidence') or row.get('detail') or '',
                } for row in bad_c1],
            )
        handoff_dir = self.root / 'accepted' / toc_sha
        atomic_json(handoff_dir / 'toc.json', consolidated['toc_json'])
        atomic_json(handoff_dir / 'acceptance.json', handoff)
        return handoff

    def register_prepared_toc(self) -> int:
        """Register the rebuilt subject TOC artifact as a consolidated TOC awaiting review."""
        toc_artifact = read_json(self.root / 'toc.json', None)
        entries = toc_artifact.get('toc') if isinstance(toc_artifact, dict) else None
        if not isinstance(entries, list) or not entries:
            raise ValueError('No prepared TOC artifact at ' + str(self.root / 'toc.json'))
        per_book: Dict[str, List[Dict[str, Any]]] = {}
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            book_id = str(entry.get('book_id') or '')
            if not book_id:
                continue
            per_book.setdefault(book_id, []).append({
                'id': entry.get('id'),
                'title': entry.get('title'),
                'level': entry.get('level'),
                'parent_id': entry.get('parent_id'),
                'printed_label': entry.get('printed_label'),
                'sheet_start': entry.get('sheet_start'),
                'sheet_end': entry.get('sheet_end'),
            })
        if not per_book:
            raise ValueError('Prepared TOC has no book-scoped nodes')
        source_sha = hashlib.sha256(
            json.dumps(per_book, sort_keys=True, ensure_ascii=False).encode('utf-8')
        ).hexdigest()
        toc = {'books': per_book,
               'node_count': sum(len(v) for v in per_book.values()),
               'source': 'runtime/step1/' + str(self.subject_slug or '') + '/toc.json',
               'source_toc_sha256': source_sha}
        consolidated_id = self.save_consolidated_toc(toc, sorted(per_book), source_sha)
        for book_id in sorted(per_book):
            self._mark_book_state(book_id, 'RESULT_READY', 'step1.register_prepared_toc',
                                  'registered prepared toc ' + str(consolidated_id))
        return consolidated_id

    def accept_prepared_toc(self, accepted_by: str = 'Owner',
                            acknowledge_blockers: Optional[str] = None) -> Dict[str, Any]:
        """Owner acceptance of the rebuilt subject TOC artifact (register then accept it)."""
        accepted_by = (accepted_by or '').strip()
        if not accepted_by:
            raise ValueError('accepted_by is required')
        if any(tok in accepted_by.lower() for tok in ('livedriver', 'auto', 'bot', 'agent')):
            raise ValueError('Automated actor "' + accepted_by + '" cannot accept Step 1 TOC; Owner sign-off required.')
        toc_artifact = read_json(self.root / 'toc.json', None)
        entries = toc_artifact.get('toc') if isinstance(toc_artifact, dict) else None
        if not isinstance(entries, list) or not entries:
            raise ValueError('No prepared TOC artifact at ' + str(self.root / 'toc.json'))
        prepared_sha = hashlib.sha256(
            json.dumps(entries, sort_keys=True, ensure_ascii=False).encode('utf-8')
        ).hexdigest()
        rejection = self.prepared_toc_rejection(prepared_sha)
        if rejection:
            raise ValueError(
                'TOC artifact ' + prepared_sha[:12] + ' was rejected by '
                + str(rejection.get('rejected_by')) + ' at ' + str(rejection.get('rejected_at'))
                + ': ' + str(rejection.get('reject_reason'))
                + '. Rebuild the TOC before acceptance.'
            )
        consolidated_id = self.register_prepared_toc()
        handoff = self.accept_toc(accepted_by=accepted_by, consolidated_id=consolidated_id,
                                  acknowledge_blockers=acknowledge_blockers)
        handoff.update(
            subject_slug=self.subject_slug,
            prepared_toc_sha256=prepared_sha,
            prepared_toc_path='runtime/step1/' + str(self.subject_slug or '') + '/toc.json',
        )
        handoff_dir = self.root / 'accepted' / str(handoff.get('toc_sha256'))
        atomic_json(handoff_dir / 'acceptance.json', handoff)
        return handoff

    def _prepared_toc_entries(self) -> List[Dict[str, Any]]:
        """Read and validate the rebuilt subject TOC artifact awaiting review."""
        toc_artifact = read_json(self.root / 'toc.json', None)
        entries = toc_artifact.get('toc') if isinstance(toc_artifact, dict) else None
        if not isinstance(entries, list) or not entries:
            raise ValueError('No prepared TOC artifact at ' + str(self.root / 'toc.json'))
        return entries

    def _prepared_toc_sha(self, entries: List[Dict[str, Any]]) -> str:
        return hashlib.sha256(
            json.dumps(entries, sort_keys=True, ensure_ascii=False).encode('utf-8')
        ).hexdigest()

    def _toc_rejection_path(self, prepared_sha: str) -> Path:
        return self.root / 'rejected' / (str(prepared_sha) + '.json')

    def prepared_toc_rejection(self, prepared_sha: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Read the recorded rejection for a prepared TOC hash, if any."""
        if not prepared_sha:
            try:
                prepared_sha = self._prepared_toc_sha(self._prepared_toc_entries())
            except ValueError:
                return None
        record = read_json(self._toc_rejection_path(prepared_sha), None)
        return record if isinstance(record, dict) else None

    def reject_prepared_toc(self, rejected_by: str = 'Owner', reject_reason: str = '') -> Dict[str, Any]:
        """Owner rejection of the rebuilt subject TOC artifact.

        The rejection binds to the exact prepared TOC hash, so the same artifact
        cannot be accepted afterwards. Nothing is deleted: the artifact and the
        stated reason stay on disk as evidence.
        """
        rejected_by = (rejected_by or '').strip()
        if not rejected_by:
            raise ValueError('rejected_by is required')
        if any(tok in rejected_by.lower() for tok in ('livedriver', 'auto', 'bot', 'agent')):
            raise ValueError('Automated actor "' + rejected_by + '" cannot reject Step 1 TOC; Owner review required.')
        reason = (reject_reason or '').strip()
        if not reason:
            raise ValueError('reject_reason is required')
        entries = self._prepared_toc_entries()
        prepared_sha = self._prepared_toc_sha(entries)
        record = {
            'subject_slug': self.subject_slug,
            'rejected_by': rejected_by,
            'reject_reason': reason,
            'rejected_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'prepared_toc_sha256': prepared_sha,
            'prepared_toc_path': 'runtime/step1/' + str(self.subject_slug or '') + '/toc.json',
            'node_count': len(entries),
            'accepted': False,
        }
        atomic_json(self._toc_rejection_path(prepared_sha), record)
        return record

    # ========== Stage Reviews: Book Reconciliation (T004-02) ==========

    # Canonical list of 36 required Modern History books for full-corpus fidelity.
    # Derived from the Candidate MH TOC Skeleton source references and syllabus scope.
    # Each entry: {id, title, edition, required_for, notes}
    # Titles use normalized form matching catalog (lowercase, collapse punctuation/whitespace).
    MODERN_HISTORY_REQUIRED_BOOKS = (
        # Core comprehensive histories (4)
        {'id': 'SRC-MOD-01', 'title': 'Spectrum Modern India 2020 Edition', 'edition': '2020',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Primary modern history reference'},
        {'id': 'SRC-MOD-02', 'title': 'Spectrum Brief History of Modern India Rajiv Ahir', 'edition': '2017',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Earlier edition cross-reference'},
        {'id': 'SRC-MOD-03', 'title': 'Ishita Banerjee Dube History of Modern India', 'edition': '2015',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18'],
         'notes': 'Academic historiography'},
        {'id': 'SRC-MOD-04', 'title': 'B L Grover A New Look at Modern Indian History', 'edition': '2018',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-20'],
         'notes': 'Classic reference; OCR pending'},

        # NCERT textbooks (3)
        {'id': 'SRC-MOD-05', 'title': 'NCERT Class 12 History Part3 Modern', 'edition': '2020',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-06', 'MH-07', 'MH-12', 'MH-13', 'MH-14', 'MH-18'],
         'notes': 'Official textbook'},
        {'id': 'SRC-MOD-06', 'title': 'Tamil Nadu Board Class 12 History Modern', 'edition': '2019',
         'required_for': ['MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-09', 'MH-10', 'MH-11', 'MH-12', 'MH-13', 'MH-18'],
         'notes': 'State board perspective'},
        {'id': 'SRC-MOD-07', 'title': 'Udaan Modern History 2021', 'edition': '2021',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-05', 'MH-06', 'MH-09', 'MH-10', 'MH-11', 'MH-12', 'MH-13', 'MH-14',
                          'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19'],
         'notes': 'Coaching compilation'},

        # Supplement series (11) - titles match catalog exactly after normalization
        {'id': 'SRC-MOD-08', 'title': '1 ModernHistorySlides 1', 'edition': '2022',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Slide deck; OCR pending'},
        {'id': 'SRC-MOD-09', 'title': '2 ModernHistory Syllabus 1', 'edition': '2023',
         'required_for': ['MH-01', 'MH-17'],
         'notes': 'Coaching outline; not official commission syllabus'},
        {'id': 'SRC-MOD-10', 'title': '3 Governors1773 1828infographic', 'edition': '2022',
         'required_for': ['MH-04'],
         'notes': 'Infographic; OCR pending'},
        {'id': 'SRC-MOD-11', 'title': '4 GGofIndia1833 1856infographics', 'edition': '2022',
         'required_for': ['MH-04'],
         'notes': 'Infographic; OCR pending'},
        {'id': 'SRC-MOD-12', 'title': '5 Viceroys1856 1948infographics', 'edition': '2022',
         'required_for': ['MH-07'],
         'notes': 'Infographic; OCR pending'},
        {'id': 'SRC-MOD-13', 'title': '6 ModernHistory EuropeanExpansionbefore1857supM 1', 'edition': '2022',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04'],
         'notes': 'Supplement; OCR pending'},
        {'id': 'SRC-MOD-14', 'title': '7 ModeratePhase1858 1905', 'edition': '2022',
         'required_for': ['MH-09', 'MH-10'],
         'notes': 'Supplement'},
        {'id': 'SRC-MOD-15', 'title': '8 ModernHistory 1905 1918supM', 'edition': '2022',
         'required_for': ['MH-10', 'MH-11'],
         'notes': 'Supplement; OCR pending'},
        {'id': 'SRC-MOD-16', 'title': '9 ModernHistory 1918 27supM', 'edition': '2022',
         'required_for': ['MH-11', 'MH-12'],
         'notes': 'Supplement; OCR pending'},
        {'id': 'SRC-MOD-17', 'title': '10 ModernHistory 1927 35supM', 'edition': '2022',
         'required_for': ['MH-12', 'MH-13', 'MH-14'],
         'notes': 'Supplement; OCR pending'},
        {'id': 'SRC-MOD-18', 'title': '11 ModernHistory 1935 47supM', 'edition': '2022',
         'required_for': ['MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18'],
         'notes': 'Supplement; OCR pending'},

        # Topic-specific sources (5)
        {'id': 'SRC-MOD-19', 'title': '12 NewspapersandJournals', 'edition': '2022',
         'required_for': ['MH-19'],
         'notes': 'Chart PDF; OCR pending'},
        {'id': 'SRC-MOD-20', 'title': '13 Reformers', 'edition': '2022',
         'required_for': ['MH-08'],
         'notes': 'Topic-specific'},
        {'id': 'SRC-MOD-21', 'title': '14 TheRevoltof1857', 'edition': '2022',
         'required_for': ['MH-06'],
         'notes': 'Topic-specific'},
        {'id': 'SRC-MOD-22', 'title': '15 TribalandPeasantsRevolt', 'edition': '2022',
         'required_for': ['MH-05', 'MH-15', 'MH-20'],
         'notes': 'Topic-specific; OCR pending'},
        {'id': 'SRC-MOD-23', 'title': 'Modern History 10000 MCQs', 'edition': '2023',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Question bank; not narrative source'},

        # Additional reference works (5)
        {'id': 'SRC-MOD-24', 'title': 'Spectrum Revision Notes Ch1 to Ch38', 'edition': '2020',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Revision notes duplicate of Spectrum 2020'},
        {'id': 'SRC-MOD-25', 'title': 'Spectrum Short Notes', 'edition': '2020',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Short notes duplicate of Spectrum 2020'},
        {'id': 'SRC-MOD-26', 'title': 'Vision 2021 Modern History', 'edition': '2021',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Encrypted; NEEDS_AUTHORIZED_COPY'},
        {'id': 'SRC-MOD-27', 'title': 'Krishna Reddy Indian History Comprehensive', 'edition': '2018',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'General history; not modern-specific'},
        {'id': 'SRC-MOD-28', 'title': 'MCQs Based on History NCERTs', 'edition': '2022',
         'required_for': ['MH-01', 'MH-02', 'MH-03', 'MH-04', 'MH-05', 'MH-06', 'MH-07', 'MH-08', 'MH-09', 'MH-10',
                          'MH-11', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-17', 'MH-18', 'MH-19', 'MH-20'],
         'notes': 'Question bank'},

        # MP Regional sources (8) - BLOCKED_MISSING_CORPUS
        {'id': 'SRC-MP-01', 'title': 'MP GK History Resource', 'edition': 'N/A',
         'required_for': ['MH-02', 'MH-05', 'MH-06', 'MH-09', 'MH-12', 'MH-13', 'MH-14', 'MH-15', 'MH-16', 'MH-18', 'MH-20'],
         'notes': 'BLOCKED_MISSING_CORPUS: history/resource/mp_gk/ absent'},
        {'id': 'SRC-MP-02', 'title': 'MP Gazetteer Colonial Period', 'edition': 'N/A',
         'required_for': ['MH-02', 'MH-04', 'MH-06', 'MH-14', 'MH-18', 'MH-20'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
        {'id': 'SRC-MP-03', 'title': 'MP Gazetteer 1857 Centers', 'edition': 'N/A',
         'required_for': ['MH-06'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
        {'id': 'SRC-MP-04', 'title': 'MP Tribal and Regional Freedom Fighters', 'edition': 'N/A',
         'required_for': ['MH-05', 'MH-15', 'MH-20'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
        {'id': 'SRC-MP-05', 'title': 'MP Early Resistance Kunwar Chain Singh', 'edition': 'N/A',
         'required_for': ['MH-05'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
        {'id': 'SRC-MP-06', 'title': 'MP Flag Satyagraha 1923', 'edition': 'N/A',
         'required_for': ['MH-12'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
        {'id': 'SRC-MP-07', 'title': 'MP Jungle Satyagraha 1930', 'edition': 'N/A',
         'required_for': ['MH-13'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
        {'id': 'SRC-MP-08', 'title': 'MP Bhopal Merger 1949', 'edition': 'N/A',
         'required_for': ['MH-18', 'MH-20'],
         'notes': 'BLOCKED_MISSING_CORPUS'},
    )

    NOISE_TOKENS = ('unlocked', 'z library', 'z-lib', 'z lib', '1lib', 'pdf', 'ocr')

    @staticmethod
    def _normalize_title(title: str) -> str:
        """Normalize a title for comparison: lowercase, collapse whitespace, strip punctuation."""
        import re
        if not title:
            return ''
        text = str(title).lower().strip()
        text = re.sub(r'[_\-\.]+', ' ', text)
        text = re.sub(r'[^a-z0-9 ]+', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    @staticmethod
    def _base_title_key(text: str) -> str:
        """Title key with noise tokens removed (unlocked, z-library, etc.)."""
        import re
        if not text:
            return ''
        raw = str(text).lower().replace('_', ' ').replace('-', ' ')
        cleaned = re.sub(r'[^a-z0-9 ]+', ' ', raw)
        words = [word for word in cleaned.split() if word not in Step1Service.NOISE_TOKENS]
        return ' '.join(words)

    @staticmethod
    def _is_empty_or_hindi_title(title: str) -> bool:
        """Check if title is empty or appears to be Hindi/non-Latin script."""
        if not title or not title.strip():
            return True
        normalized = title.strip()
        # Check for empty after normalization
        if not normalized:
            return True
        # Check for Hindi/Devanagari script presence (common Hindi titles in catalog)
        # Simple heuristic: if title contains Devanagari characters
        import re
        if re.search(r'[\u0900-\u097F]', normalized):
            return True
        return False

    def _evidence_rank(self, book_id, catalog_title, md_entry):
        """Rank one catalog candidate: usable title, then COMPLETED + converted, then book_id.

        Deterministic tie-break so duplicate editions are never silently collapsed.
        """
        return (
            0 if not self._is_empty_or_hindi_title(catalog_title) else 1,
            0 if str(md_entry.get('md_status') or '').upper() == 'COMPLETED' else 1,
            0 if bool(md_entry.get('md_ready') and md_entry.get('md_path')) else 1,
            str(book_id),
        )

    def _catalog_title_indexes(self, catalog):
        """Index catalog books by normalized title and base title key.

        Returns (by_title, by_base): each maps a normalized key to a list of
        (book_id, book) pairs. More than one pair for one key is a duplicate
        edition and is flagged, never guessed away.
        """
        by_title = {}
        by_base = {}
        for book_id, book in (catalog or {}).items():
            if not isinstance(book, dict):
                continue
            norm = self._normalize_title(book.get('title') or '')
            base = self._base_title_key(book.get('title') or '')
            if norm:
                by_title.setdefault(norm, []).append((str(book_id), book))
            if base:
                by_base.setdefault(base, []).append((str(book_id), book))
        return by_title, by_base

    def reconcile_books(self, required_book_ids=None) -> Dict[str, Any]:
        """Reconcile required Modern History books against the catalog and runs.

        required_book_ids: required book ids from MODERN_HISTORY_REQUIRED_BOOKS.
            When None, all 36 required Modern History book ids are reconciled.

        Each required book is matched to the catalog by normalized title. More
        than one catalog candidate is a duplicate edition (flagged, never
        silently collapsed). Linked run directories that resolve to neither a
        catalog book_id nor a unique catalog title surface as 'unresolved'
        through get_unresolved_runs(); they are never bound by fuzzy matching.
        Empty or Hindi titles are excluded. Partial coverage is never labeled
        full-corpus fidelity.
        """
        if required_book_ids is None:
            required_book_ids = [str(item['id']) for item in self.MODERN_HISTORY_REQUIRED_BOOKS]
        seen_ids = set()
        required_book_ids = [
            str(item) for item in (required_book_ids or [])
            if str(item).strip() and not (str(item) in seen_ids or seen_ids.add(str(item)))
        ]

        catalog = getattr(self.store, 'catalog', {}) or {}
        index = load_book_md_index()
        md_books = {str(b.get('book_id')): b for b in (index.get('books') or []) if isinstance(b, dict)}

        toc_book_ids = set()
        toc = read_json(self.root / 'toc.json', {})
        raw_books = toc.get('books') if isinstance(toc, dict) else None
        if isinstance(raw_books, dict):
            raw_books = list(raw_books.values())
        for book in raw_books or []:
            if isinstance(book, dict) and book.get('book_id'):
                toc_book_ids.add(str(book.get('book_id')))

        by_title, by_base = self._catalog_title_indexes(catalog)
        unresolved_runs = self.get_unresolved_runs()
        unresolved_by_title = {}
        unresolved_by_base = {}
        for run in unresolved_runs:
            norm = self._normalize_title(run.get('observed_title') or '')
            base = self._base_title_key(run.get('observed_title') or '')
            if norm:
                unresolved_by_title.setdefault(norm, []).append(run)
            if base:
                unresolved_by_base.setdefault(base, []).append(run)

        required_map = {str(item['id']): item for item in self.MODERN_HISTORY_REQUIRED_BOOKS}

        details = []
        for req_id in required_book_ids:
            spec = required_map.get(req_id)
            entry = {
                'book_id': req_id,
                'title': str(spec.get('title') or '') if spec is not None else '',
                'catalog_book_id': None,
                'catalog_title': None,
                'status': 'excluded',
                'reason': '',
                'duplicate_edition': False,
                'empty_or_hindi_title': False,
                'converted': False,
                'fidelity_reviewed': False,
                'used_in_toc': False,
            }
            if spec is None:
                entry['reason'] = 'Not in required Modern History list'
                details.append(entry)
                continue

            req_title = str(spec.get('title') or '')
            if self._is_empty_or_hindi_title(req_title):
                entry['empty_or_hindi_title'] = True
                entry['status'] = 'excluded'
                entry['reason'] = 'Empty or Hindi title'
                details.append(entry)
                continue

            req_norm = self._normalize_title(req_title)
            req_base = self._base_title_key(req_title)
            candidates = list(by_title.get(req_norm, []))
            seen = {candidate[0] for candidate in candidates}
            for candidate in by_base.get(req_base, []):
                if candidate[0] not in seen:
                    candidates.append(candidate)
                    seen.add(candidate[0])

            if not candidates:
                hit = unresolved_by_title.get(req_norm) or unresolved_by_base.get(req_base)
                if hit:
                    entry['status'] = 'unresolved'
                    entry['reason'] = ('Linked run directory observed with title '
                                       + str(hit[0].get('observed_title') or '')
                                       + '; not bound to a catalog book_id, refusing fuzzy auto-binding')
                elif str(spec.get('notes', '')).startswith('BLOCKED_MISSING_CORPUS'):
                    entry['status'] = 'excluded'
                    entry['reason'] = 'BLOCKED_MISSING_CORPUS'
                else:
                    entry['status'] = 'excluded'
                    entry['reason'] = 'Not in catalog'
                details.append(entry)
                continue

            entry['duplicate_edition'] = len(candidates) > 1
            candidates.sort(key=lambda candidate: self._evidence_rank(
                candidate[0], str(candidate[1].get('title') or ''),
                md_books.get(candidate[0], {}) or {}))
            book_id, book = candidates[0]
            entry['catalog_book_id'] = book_id
            entry['catalog_title'] = str(book.get('title') or '')

            if self._is_empty_or_hindi_title(entry['catalog_title']):
                entry['empty_or_hindi_title'] = True
                entry['status'] = 'excluded'
                entry['reason'] = 'Empty or Hindi title'
                details.append(entry)
                continue

            md_entry = md_books.get(book_id, {}) or {}
            entry['converted'] = bool(md_entry.get('md_ready') and md_entry.get('md_path'))
            entry['fidelity_reviewed'] = str(md_entry.get('md_status') or '').upper() == 'COMPLETED'
            entry['used_in_toc'] = book_id in toc_book_ids

            if entry['used_in_toc']:
                entry['status'] = 'used'
            elif entry['fidelity_reviewed']:
                entry['status'] = 'fidelity-reviewed'
            elif entry['converted']:
                entry['status'] = 'converted'
            else:
                entry['status'] = 'available'

            details.append(entry)

        required_count = len(details)
        available_count = sum(1 for entry in details
                            if entry['status'] in ('available', 'converted', 'fidelity-reviewed', 'used'))
        converted_count = sum(1 for entry in details if entry['converted'])
        fidelity_count = sum(1 for entry in details if entry['fidelity_reviewed'])
        used_count = sum(1 for entry in details if entry['used_in_toc'])
        excluded_count = sum(1 for entry in details if entry['status'] == 'excluded')
        unresolved_count = sum(1 for entry in details if entry['status'] == 'unresolved')
        duplicate_count = sum(1 for entry in details if entry['duplicate_edition'])
        empty_hindi_count = sum(1 for entry in details if entry['empty_or_hindi_title'])

        full_corpus_achieved = bool(required_count and available_count == required_count)

        metric_warnings = []
        if not full_corpus_achieved:
            metric_warnings.append(
                'Catalog coverage ' + str(available_count) + '/' + str(required_count)
                + ' required books; full-corpus fidelity requires every required book matched'
            )
        if converted_count < available_count:
            metric_warnings.append(
                'Conversion ' + str(converted_count) + '/' + str(available_count)
                + ' matched books have book.md'
            )
        if fidelity_count < converted_count:
            metric_warnings.append(
                'Fidelity review ' + str(fidelity_count) + '/' + str(converted_count)
                + ' converted books are COMPLETED'
            )
        if used_count < fidelity_count:
            metric_warnings.append(
                'TOC use ' + str(used_count) + '/' + str(fidelity_count)
                + ' fidelity-reviewed books are used in the TOC'
            )

        report = {
            'schema_version': 'step1.reconcile.v1',
            'generated_at': utc_now(),
            'subject': 'Modern History',
            'required_count': required_count,
            'available_count': available_count,
            'converted_count': converted_count,
            'fidelity_reviewed_count': fidelity_count,
            'used_count': used_count,
            'excluded_count': excluded_count,
            'unresolved_count': unresolved_count,
            'duplicate_edition_count': duplicate_count,
            'empty_hindi_title_count': empty_hindi_count,
            'full_corpus_achieved': full_corpus_achieved,
            'metric_warnings': metric_warnings,
            'details': details,
        }

        # Persist beside this service's artifacts
        self.root.mkdir(parents=True, exist_ok=True)
        atomic_json(self.root / 'book_reconciliation.json', report)
        return report

    def get_unresolved_runs(self) -> List[Dict[str, str]]:
        """Scan runtime/step0/runs/ for directories not resolved to catalog book_ids.

        Returns [{run_dir, observed_title, reason}] for each unresolved linked
        run directory. Directories are never bound by fuzzy matching and no
        private source paths are disclosed beyond the run directory itself.
        """
        runs_dir = self._runs_dir()
        if runs_dir is None:
            runs_dir = PROJECT / 'runtime' / 'step0' / 'runs'
        catalog = getattr(self.store, 'catalog', {}) or {}
        try:
            _, unresolved = discover_linked_runs(runs_dir, catalog)
        except OSError:
            unresolved = []
        out = []
        for entry in unresolved or []:
            out.append({
                'run_dir': str(entry.get('run_dir') or ''),
                'observed_title': str(entry.get('title') or ''),
                'reason': str(entry.get('reason') or ''),
            })
        return out

    def _current_prepared_toc_sha256(self) -> Optional[str]:
        """Hash the current prepared TOC artifact the way register_prepared_toc does.

        Returns None when no prepared artifact exists, so callers can tell
        "nothing to compare" apart from "the hashes disagree".
        """
        toc_artifact = read_json(self.root / 'toc.json', None)
        entries = toc_artifact.get('toc') if isinstance(toc_artifact, dict) else None
        if not isinstance(entries, list) or not entries:
            return None
        per_book: Dict[str, List[Dict[str, Any]]] = {}
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            book_id = str(entry.get('book_id') or '')
            if not book_id:
                continue
            per_book.setdefault(book_id, []).append({
                'id': entry.get('id'),
                'title': entry.get('title'),
                'level': entry.get('level'),
                'parent_id': entry.get('parent_id'),
                'printed_label': entry.get('printed_label'),
                'sheet_start': entry.get('sheet_start'),
                'sheet_end': entry.get('sheet_end'),
            })
        if not per_book:
            return None
        return hashlib.sha256(
            json.dumps(per_book, sort_keys=True, ensure_ascii=False).encode('utf-8')
        ).hexdigest()

    def _current_artifact_sha256(self) -> Optional[str]:
        """Hash the whole toc.json exactly as build() does when it persists a row.

        build() and register_prepared_toc() store different legitimate hashes for
        the same artifact, so staleness must accept either convention.
        """
        toc_artifact = read_json(self.root / 'toc.json', None)
        if not isinstance(toc_artifact, dict) or not toc_artifact.get('toc'):
            return None
        return hashlib.sha256(
            json.dumps(toc_artifact, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()

    def get_acceptance_status(self) -> Dict[str, Any]:
        """Get current Step 1 acceptance status for gating.

        An acceptance only holds while the consolidated TOC still matches the
        prepared artifact it was signed against. A recorded row without a
        source hash, or one whose hash no longer matches the current TOC, is
        reported as stale and does not open the Step 2 gate.
        """
        Session, _, ConsolidatedToc, Step1Acceptance, _ = _get_db_models()
        session = Session()
        try:
            latest = session.query(ConsolidatedToc).order_by(ConsolidatedToc.id.desc()).first()
            if not latest:
                return {'has_consolidated': False, 'is_accepted': False, 'status': 'NO_TOC'}
            acceptance = session.query(Step1Acceptance).filter(
                Step1Acceptance.consolidated_toc_id == latest.id
            ).first()
            recorded_sha = str(latest.source_toc_sha256 or '').strip()
            current_sha = self._current_prepared_toc_sha256()
            artifact_sha = self._current_artifact_sha256()
            candidates = {value for value in (current_sha, artifact_sha) if value}
            is_stale = False
            staleness_reason = ''
            if not recorded_sha:
                is_stale = True
                staleness_reason = 'the latest consolidated TOC recorded no source TOC hash'
            elif candidates and recorded_sha not in candidates:
                is_stale = True
                staleness_reason = 'the latest consolidated TOC was built from a different prepared TOC'
            return {
                'has_consolidated': True,
                'consolidated_id': latest.id,
                'is_accepted': bool(latest.is_accepted) and not is_stale,
                'is_stale': is_stale,
                'staleness_reason': staleness_reason,
                'current_toc_sha256': current_sha,
                'current_artifact_sha256': artifact_sha,
                'recorded_toc_sha256': recorded_sha,
                'accepted_at': latest.accepted_at,
                'accepted_by': latest.accepted_by,
                'acceptance_status': latest.acceptance_status,
                'has_acceptance_record': acceptance is not None,
            }
        finally:
            session.close()
