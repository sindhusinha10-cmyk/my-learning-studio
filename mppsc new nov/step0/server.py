"""Private deterministic book intake console. Standard-library web server, local workers."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import signal
import subprocess
import sys
from threading import Lock, Thread
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from worker import atomic_json, capabilities, now
from free_model_router import route_free_check, free_model_options
from secret_vault import seal, status as vault_status, unlock, VaultError
from ide_bridge import list_targets, dispatch

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parent

RUNTIME = PROJECT / 'runtime'
PRECONVERTED_RESEARCH = REPO / 'economy' / 'research'
PRECONVERTED_MAINS = REPO / 'polity' / 'resource' / 'mains365-2025'
PRECONVERTED_MIN_BYTES = 25 * 1024
PRECONVERTED_TTL = 30.0
TOKEN_STOPLIST = frozenset({'ias', 'upsc', 'mppsc', 'cse', 'the', 'and', 'for', 'with', 'from', 'book', 'books', 'pdf', 'md',
                              'notes', 'note', 'new', 'old', 'part', 'vol', 'volume', 'extract', 'extracts', 'updated', 'update',
                              'research', 'final', 'copy', 'paper', 'mains', 'class', 'exam', 'economy', 'polity', 'history',
                              'language', 'english', 'hindi', 'constitution', 'legislature', 'judiciary', 'study', 'material',
                              'text', 'content'})

AI_REVIEW_PARAMS = (
    'edition_source_binding',
    'page_accounting',
    'text_fidelity',
    'artifact_integrity',
    'state_recovery',
    'figure_coverage',
)

AI_REVIEW_PROMPT = PROJECT / 'prompts' / 'step0-validation-prompt.md'


def parse_review(text):
    """Parse AI review response into structured components.
    Returns (scores, summary, mistakes, notes) or (None, '', [], {}) on failure.
    """
    if not isinstance(text, str):
        return None, '', [], {}
    text = text.strip()
    if text.startswith('```'):
        lines = text.split('\n')
        if len(lines) >= 3:
            text = '\n'.join(lines[1:-1])
    try:
        payload = json.loads(text)
    except ValueError:
        return None, '', [], {}
    if not isinstance(payload, dict):
        return None, '', [], {}
    scores = payload.get('scores')
    if not isinstance(scores, dict):
        return None, '', [], {}
    for key in AI_REVIEW_PARAMS:
        if key not in scores or not isinstance(scores[key], int):
            return None, '', [], {}
    summary = str(payload.get('summary', ''))
    mistakes = payload.get('mistakes', [])
    if not isinstance(mistakes, list):
        mistakes = []
    notes = payload.get('question_notes', {})
    if not isinstance(notes, dict):
        notes = {}
    return scores, summary, mistakes, notes


def _get_step2_service():
    """Lazy import of Step 2 service to avoid import cycles and missing module errors."""
    try:
        STEP2_DIR = PROJECT / 'step2'
        if str(STEP2_DIR) not in sys.path:
            sys.path.insert(0, str(STEP2_DIR))
        from step2.service import Step2Service, BusyError, GateError
        return Step2Service(PROJECT), BusyError, GateError
    except ImportError:
        return None, None, None


def _get_step1_service():
    """Lazy import of Step 1 service to avoid import cycles and missing module errors."""
    try:
        STEP1_DIR = PROJECT / 'step1'
        if str(STEP1_DIR) not in sys.path:
            sys.path.insert(0, str(STEP1_DIR))
        from step1.service import Step1Service, Step1Busy
        return Step1Service, Step1Busy
    except ImportError:
        return None, None


def tokenize(text):
    return {t for t in re.split(r'[^a-z0-9]+', str(text).lower()) if len(t) >= 3 and t not in TOKEN_STOPLIST}


def safe_markdown(path):
    """Resolve a candidate MD path or return None. Symlinks, non-files and runtime storage are refused."""
    try:
        if path.is_symlink() or not path.is_file():
            return None
        real = path.resolve()
    except OSError:
        return None
    if real.suffix.lower() != '.md' or not real.is_relative_to(REPO) or real.is_relative_to(RUNTIME):
        return None
    return real


def discover_preconverted(books, roots=()):
    """Pure discovery: returns (entries, allowlist, links) for repository Markdown."""
    entries = {}
    owners = {}
    for book in books:
        if not isinstance(book, dict) or not book.get('id') or not book.get('path'):
            continue
        try:
            owners[str(Path(book['path']).resolve()).lower()] = book
        except (OSError, RuntimeError):
            continue

    def add(path, kind):
        real = safe_markdown(path)
        if real is None:
            return
        relative = real.relative_to(REPO).as_posix()
        if relative in entries:
            return
        try:
            size = real.stat().st_size
        except OSError:
            return
        book = owners.get(str(real.with_suffix('.pdf')).lower()) if kind == 'same-stem' else None
        entries[relative] = dict(relative_path=relative, path=str(real), bytes=size, kind=kind,
                                 book_id=book['id'] if book else None, title=book['title'] if book else real.stem)

    pdfs = {}
    for book in owners.values():
        pdfs[str(Path(book['path']).resolve()).lower()] = Path(book['path'])
    for root in roots:
        try:
            if not Path(root).is_dir():
                continue
            for path in Path(root).rglob('*'):
                if path.suffix.lower() == '.pdf' and not path.is_symlink():
                    pdfs[str(path.resolve()).lower()] = path
        except OSError:
            continue
    for pdf in pdfs.values():
        add(pdf.with_suffix('.md'), 'same-stem')
    if PRECONVERTED_RESEARCH.is_dir():
        for path in sorted(PRECONVERTED_RESEARCH.glob('*.md')):
            name = path.name.lower()
            if name == 'readme.md' or 'request' in name or 'research-result' in name:
                continue
            try:
                if path.stat().st_size <= PRECONVERTED_MIN_BYTES:
                    continue
            except OSError:
                continue
            add(path, 'preconverted')
    if PRECONVERTED_MAINS.is_dir():
        for path in sorted(PRECONVERTED_MAINS.glob('*.md')):
            add(path, 'preconverted')
    ordered = [entries[relative] for relative in sorted(entries)]
    allowlist = {entry['relative_path']: Path(entry['path']) for entry in ordered}
    return ordered, allowlist, link_preconverted(books, ordered)


def link_preconverted(books, entries):
    """Attach at most one MD per book and one book per MD. Exact same stem wins."""
    catalog = {}
    for book in books:
        if isinstance(book, dict) and book.get('id'):
            catalog[book['id']] = book
    links = {}
    used = set()
    by_stem = {}
    by_path = {entry['relative_path']: entry for entry in entries}
    for entry in entries:
        if entry.get('kind') == 'same-stem':
            by_stem[Path(entry['relative_path']).with_suffix('').as_posix()] = entry
    for book in catalog.values():
        relative = book.get('relative_path')
        if not isinstance(relative, str):
            continue
        entry = by_stem.get(Path(relative).with_suffix('').as_posix())
        if entry and entry['relative_path'] not in used:
            used.add(entry['relative_path'])
            entry['book_id'] = book['id']
            links[book['id']] = dict(relative_path=entry['relative_path'], bytes=entry['bytes'], kind=entry['kind'])
    pool = {relative: tokenize(Path(relative).stem) for relative in by_path if relative not in used}
    candidates = []
    for book_id, book in catalog.items():
        if book_id in links:
            continue
        relative = book.get('relative_path') if isinstance(book.get('relative_path'), str) else ''
        title_text = str(book.get('title') or '')
        space = tokenize(title_text + ' ' + Path(relative).stem)
        for md_relative, md_tokens in pool.items():
            shared = space & md_tokens
            if not shared:
                continue
            score = sum(len(token) for token in shared)
            # Short acronyms such as AKS only count when they appear upper-cased in the title.
            acronym = any(token.isalpha() and re.search(r'\b' + re.escape(token.upper()) + r'\b', title_text) for token in shared)
            if not score or (max(len(token) for token in shared) < 5 and len(shared) < 2 and not acronym):
                continue
            candidates.append((-score, md_relative, relative, book_id))
    for _, md_relative, _, book_id in sorted(candidates):
        if book_id in links or md_relative in used:
            continue
        entry = by_path[md_relative]
        used.add(md_relative)
        entry['book_id'] = book_id
        links[book_id] = dict(relative_path=md_relative, bytes=entry['bytes'], kind=entry['kind'])
    return links


def probe_text_only(path):
    """Cheap sample check: extractable text and no raster image XObject on sampled pages."""
    try:
        import logging
        logging.getLogger('pypdf').setLevel(logging.ERROR)
        from pypdf import PdfReader
        reader = PdfReader(path)
        total = len(reader.pages)
        if not total:
            return False
        for index in sorted({0, 1, total // 2, total - 2, total - 1}):
            if index < 0 or index >= total:
                continue
            page = reader.pages[index]
            if len((page.extract_text() or '').strip()) < 40:
                return False
            resources = page.get('/Resources')
            xobjects = resources.get('/XObject') if resources else None
            if not xobjects:
                continue
            for name in xobjects:
                obj = xobjects[name].get_object()
                if obj.get('/Subtype') == '/Image':
                    return False
        return True
    except Exception:
        return False


def stop_worker(process):
    if process.poll() is None:
        if os.name == 'posix':
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        else:
            process.terminate()


TERMINAL = {'COMPLETED', 'ERROR', 'INSPECTED', 'INTERRUPTED'}


def book_timeout_seconds():
    """Per-book safety limit from STEP0_BOOK_TIMEOUT_SECONDS. Default 0 disables the kill so
    large PDFs (hundreds of pages, mostly OCR) complete cleanly; the Owner can still cancel."""
    raw = os.environ.get('STEP0_BOOK_TIMEOUT_SECONDS') or ''
    try:
        value = int(raw)
    except ValueError:
        return 0
    return max(0, value)


BOOK_TIMEOUT_SECONDS = book_timeout_seconds()


def job_state(job_id, book_id, **values):
    """Build a persisted job state record used during restart recovery."""
    state = dict(id=job_id, book_id=book_id, status='RUNNING', md_ready=False)
    state.update(values)
    return state
AI_MD_MAX_BYTES = 2000000
AI_PDF_SAMPLE_CHARS = 6000
AI_MD_EXCERPT_CHARS = 3000
SHEET_MARKER = re.compile(r'^## PDF sheet ([0-9]{1,6})[ \t]*$', re.M)


def _get_step2_service_instance():
    """Get or create the Step2Service instance lazily."""
    global _step2_service_instance
    if _step2_service_instance is None:
        service_cls, _, _ = _get_step2_service()
        if service_cls is not None:
            _step2_service_instance = service_cls(PROJECT)
    return _step2_service_instance


_step2_service_instance = None


class Store:
    def __init__(self, roots, storage, max_books=None):
        self.roots = [p.resolve() for p in roots if p.is_dir()]
        self.storage = storage.resolve()
        self.storage.mkdir(parents=True, exist_ok=True)
        self.lock = Lock()
        self.max_books = self._resolve_max_books(max_books)
        self.processes = {}
        self.verified_outputs = {}
        self.preconverted_cache = None
        self.preconverted_at = 0.0
        self.existing_allow = {}
        self.linked_md = {}
        self.text_probe = {}
        self.text_probe_lock = Lock()
        self.closed = False
        self.catalog = self.read(self.storage / 'catalog.json', {})
        self.jobs = self.read(self.storage / 'jobs.json', {})
        # Never rerun an uncertain job after a server restart.
        self._md_ready_books = set()
        self._preconverted_cache = {'at': 0.0, 'entries': [], 'roots': (), 'count': 0}
        for job in self.jobs.values():
            state = self.read(Path(job['run_dir']) / 'state.json', {})
            if state.get('md_ready') or (Path(job['run_dir']) / 'book.md').is_file():
                bid = str(job.get('book_id') or '')
                if bid:
                    self._md_ready_books.add(bid)
            if job.get('status') not in TERMINAL:
                state = job_state(job['id'], job['book_id'], status='INTERRUPTED', phase='Server restarted; inspect and retry explicitly', md_ready=False)
                atomic_json(Path(job['run_dir']) / 'state.json', state)
            job['status'] = state.get('status', job['status'])
        atomic_json(self.storage / 'jobs.json', self.jobs)
        self.thread = Thread(target=self.scheduler, daemon=True)
        self.thread.start()

    @staticmethod
    def read(path, default):
        # Workers replace state.json atomically. A reader on Windows can still
        # catch the file while it is being replaced, so retry briefly instead
        # of surfacing a transient sharing violation as a job failure.
        for attempt in range(5):
            try:
                return json.loads(Path(path).read_text(encoding='utf-8'))
            except (FileNotFoundError, json.JSONDecodeError):
                return default
            except PermissionError:
                if attempt == 4:
                    return default
                time.sleep(0.05)

    def _resolve_max_books(self, override):
        """CLI override wins; otherwise a valid persisted queue size, else 2."""
        if override is not None:
            return override
        saved = self.read(self.storage / 'settings.json', {})
        size = saved.get('max_books') if isinstance(saved, dict) else None
        if isinstance(size, int) and not isinstance(size, bool) and 1 <= size <= 4:
            return size
        return 2

    def set_queue_size(self, size):
        """Change the concurrent book limit. Running jobs are not interrupted."""
        if not isinstance(size, int) or isinstance(size, bool) or not 1 <= size <= 4:
            raise ValueError('Queue size must be an integer between 1 and 4')
        with self.lock:
            self.max_books = size
            atomic_json(self.storage / 'settings.json', {'max_books': size})
        return dict(max_book_workers=size, applies='next scheduling pass')

    def scan(self):
        found = {}
        skipped = 0
        for root in self.roots:
            for path in sorted(root.rglob('*')):
                if not path.is_file() or path.suffix.lower() != '.pdf':
                    continue
                if path.is_symlink() or not path.resolve().is_relative_to(root):
                    skipped += 1
                    continue
                real = path.resolve()
                if real.is_relative_to(self.storage):
                    continue
                key = hashlib.sha256(str(real).encode()).hexdigest()[:24]
                if key in found:
                    continue
                stat = real.stat()
                old = self.catalog.get(key, {})
                entry = dict(id=key, title=real.stem, path=str(real), relative_path=real.relative_to(REPO).as_posix() if real.is_relative_to(REPO) else root.name + '/' + real.relative_to(root).as_posix(),
                             root=str(root), bytes=stat.st_size, source_stat=[stat.st_size, stat.st_mtime_ns],
                             language=old.get('language', 'eng'), missing=False)
                found[key] = entry
        for key, old in self.catalog.items():
            if key not in found:
                found[key] = {**old, 'missing': True}
        with self.lock:
            self.catalog = found
            atomic_json(self.storage / 'catalog.json', found)
        return dict(books_found=sum(not b['missing'] for b in found.values()), missing=sum(b['missing'] for b in found.values()), skipped_symlinks=skipped)

    def start(self, book_id, action, engine, language, workers):
        with self.lock:
            return self._start_locked(book_id, action, engine, language, workers)

    def _start_locked(self, book_id, action, engine, language, workers):
        """Queue one book. Caller holds self.lock; this never acquires it."""
        if action not in ('inspect', 'convert') or engine not in ('auto', 'pypdf', 'pymupdf4llm', 'pdfplumber', 'rapidocr', 'tesseract') or language not in ('eng', 'hin', 'hin+eng'):
            raise ValueError('Unsupported action, engine or language')
        if not isinstance(workers, int) or isinstance(workers, bool) or workers not in (1, 2, 3, 4):
            raise ValueError('Choose 1 to 4 OCR page processes per book')
        book = self.catalog.get(book_id)
        if not book or book.get('missing'):
            raise ValueError('Book unavailable. Rescan source folders.')
        for j in self.jobs.values():
            if j['book_id'] == book_id and 'run_dir' in j:
                observed = self.read(Path(j['run_dir']) / 'state.json', {}).get('status')
                if observed in TERMINAL:
                    j['status'] = observed
        if any(j['book_id'] == book_id and j['status'] not in TERMINAL for j in self.jobs.values()):
            raise ValueError('This book already has an active or queued job')
        source = Path(book['path']).resolve()
        if not any(source.is_relative_to(root) for root in self.roots):
            raise ValueError('Source outside authorized roots')
        stat = source.stat()
        if [stat.st_size, stat.st_mtime_ns] != book['source_stat']:
            raise ValueError('Source changed. Rescan before starting.')
        job_id = secrets.token_hex(12)
        run = self.storage / 'runs' / book_id / job_id
        run.mkdir(parents=True)
        # Prior runs of the same book carry verified OCR page evidence the new pass can reuse.
        runs_root = self.storage / 'runs' / book_id
        prior_runs = []
        if runs_root.is_dir():
            candidates = [p for p in runs_root.iterdir() if p.is_dir() and p != run]
            candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
            prior_runs = [str(p) for p in candidates[:8]]
        job = dict(id=job_id, book_id=book_id, action=action, status='QUEUED', engine=engine, language=language, workers=workers,
                   source=book['path'], source_stat=book['source_stat'], run_dir=str(run), storage=str(self.storage), created_at=now(),
                   reuse_ocr_runs=prior_runs)
        atomic_json(run / 'config.json', job)
        atomic_json(run / 'state.json', {**job, 'phase': 'Waiting for a free book worker', 'md_ready': False})
        self.jobs[job_id] = job
        book['language'] = language
        atomic_json(self.storage / 'jobs.json', self.jobs)
        atomic_json(self.storage / 'catalog.json', self.catalog)
        return job_id

    def batch_start(self, book_ids, action, engine, language, workers):
        with self.lock:
            if action not in ('inspect', 'convert') or engine not in ('auto', 'pypdf', 'pymupdf4llm', 'pdfplumber', 'rapidocr', 'tesseract') or language not in ('eng', 'hin', 'hin+eng'):
                raise ValueError('Unsupported action, engine or language')
            if not isinstance(workers, int) or isinstance(workers, bool) or workers not in (1, 2, 3, 4):
                raise ValueError('Choose 1 to 4 OCR page processes per book')
            if not isinstance(book_ids, list) or not book_ids:
                raise ValueError('Select at least one book')
            job_ids = []
            skipped = []
            seen = set()
            for book_id in book_ids:
                if not isinstance(book_id, str) or book_id in seen:
                    continue
                seen.add(book_id)
                book = self.catalog.get(book_id)
                if not book or book.get('missing'):
                    skipped.append(dict(book_id=book_id, reason='Book unavailable. Rescan source folders.'))
                    continue
                try:
                    job_ids.append(self._start_locked(book_id, action, engine, language, workers))
                except (ValueError, OSError) as e:
                    skipped.append(dict(book_id=book_id, reason=str(e)))
            if not job_ids:
                reason = skipped[0]['reason'] if skipped else 'No valid book ids'
                raise ValueError('No valid books to queue: ' + reason)
            return dict(job_ids=job_ids, skipped=skipped, queued=len(job_ids))

    def cancel(self, job_id):
        with self.lock:
            job = self.jobs.get(job_id)
            if not job:
                raise KeyError('Unknown job')
            run = Path(job['run_dir'])
            state = self.read(run / 'state.json', {})
            status = state.get('status', job['status'])
            if status in TERMINAL:
                return dict(job_id=job_id, status=status, cancelled=False, removed=False)
            if job_id in self.processes:
                stop_worker(self.processes.pop(job_id))
                state.update(id=job_id, book_id=job['book_id'], status='INTERRUPTED', phase='Cancelled by owner', md_ready=False, finished_at=now())
                atomic_json(run / 'state.json', state)
                job['status'] = 'INTERRUPTED'
                atomic_json(self.storage / 'jobs.json', self.jobs)
                return dict(job_id=job_id, status='INTERRUPTED', cancelled=True, removed=False)
            phase = 'Cancelled by owner before launch' if status == 'QUEUED' else 'Cancelled by owner'
            state.update(id=job_id, book_id=job['book_id'], status='INTERRUPTED', phase=phase, md_ready=False, finished_at=now())
            atomic_json(run / 'state.json', state)
            del self.jobs[job_id]
            atomic_json(self.storage / 'jobs.json', self.jobs)
            return dict(job_id=job_id, status='INTERRUPTED', cancelled=True, removed=True)

    def text_only_books(self):
        """Return ids of books with no MD and sampled native text only. Cached by source signature."""
        with self.text_probe_lock:
            with self.lock:
                md_ids = set()
                busy_ids = set()
                for job in self.jobs.values():
                    status = job.get('status')
                    if status in ('QUEUED', 'RUNNING'):
                        busy_ids.add(job['book_id'])
                        continue
                    if self.read(Path(job['run_dir']) / 'state.json', {}).get('md_ready'):
                        md_ids.add(job['book_id'])
                books = [dict(book, id=book_id) for book_id, book in self.catalog.items()
                         if book_id not in md_ids and book_id not in busy_ids and not book.get('missing')]
            found = []
            for book in books:
                signature = tuple(book.get('source_stat') or ())
                cached = self.text_probe.get(book['id'])
                if cached is not None and cached[0] == signature:
                    if cached[1]:
                        found.append(book['id'])
                    continue
                result = probe_text_only(book['path'])
                self.text_probe[book['id']] = (signature, result)
                if result:
                    found.append(book['id'])
            return found

    def warm_text_probe(self):
        try:
            self.text_only_books()
        except Exception:
            pass

    def convert_text_only(self, dry_run=False):
        """Queue every un-converted native-text book. Scanning is done outside the main lock."""
        candidates = self.text_only_books()
        if dry_run:
            return dict(queued=0, job_ids=[], skipped=[], scanned=len(candidates), candidates=len(candidates), book_ids=list(candidates))
        job_ids = []
        skipped = []
        with self.lock:
            for book_id in candidates:
                try:
                    job_ids.append(self._start_locked(book_id, 'convert', 'auto', 'eng', 2))
                except (ValueError, OSError) as error:
                    skipped.append(dict(book_id=book_id, reason=str(error)))
        return dict(queued=len(job_ids), job_ids=job_ids, skipped=skipped, scanned=len(candidates), candidates=len(candidates))

    def scheduler(self):
        while not self.closed:
            with self.lock:
                for jid, process in list(self.processes.items()):
                    code = process.poll()
                    if code is None and BOOK_TIMEOUT_SECONDS and time.monotonic() - getattr(process, 'launched_at', time.monotonic()) > BOOK_TIMEOUT_SECONDS:
                        stop_worker(process)
                        state = self.read(Path(self.jobs[jid]['run_dir']) / 'state.json', {})
                        state.update(status='ERROR', error='Book worker exceeded the ' + str(BOOK_TIMEOUT_SECONDS // 60) + '-minute configured safety limit (STEP0_BOOK_TIMEOUT_SECONDS). Evidence preserved; retry explicitly.', md_ready=False)
                        atomic_json(Path(self.jobs[jid]['run_dir']) / 'state.json', state)
                    if code is not None:
                        job = self.jobs[jid]
                        state = self.read(Path(job['run_dir']) / 'state.json', {})
                        if state.get('status') not in TERMINAL:
                            state.update(status='ERROR', phase='Worker exited unexpectedly', error='Python exit code ' + str(code), md_ready=False)
                            atomic_json(Path(job['run_dir']) / 'state.json', state)
                        job['status'] = state['status']
                        del self.processes[jid]
                        atomic_json(self.storage / 'jobs.json', self.jobs)
                for jid, job in self.jobs.items():
                    if len(self.processes) >= self.max_books:
                        break
                    if job['status'] != 'QUEUED':
                        continue
                    run = Path(job['run_dir'])
                    try:
                        with (run / 'worker.log').open('a', encoding='utf-8') as log:
                            proc = subprocess.Popen([sys.executable, str(HERE / 'worker.py'), '--config', str(run / 'config.json')],
                                                    stdout=log, stderr=subprocess.STDOUT, cwd=str(HERE), env=os.environ.copy(), start_new_session=(os.name == 'posix'))
                        proc.launched_at = time.monotonic()
                        self.processes[jid] = proc
                        job['status'] = 'RUNNING'
                    except OSError as e:
                        job['status'] = 'ERROR'
                        atomic_json(run / 'state.json', dict(id=jid, book_id=job['book_id'], status='ERROR', error=str(e), md_ready=False))
                    atomic_json(self.storage / 'jobs.json', self.jobs)
            time.sleep(.3)

    def public_job(self, job):
        run = Path(job['run_dir'])
        state = self.read(run / 'state.json', {})
        fields = ['id', 'book_id', 'action', 'status', 'phase', 'pid', 'started_at', 'finished_at', 'page_count', 'pages_done',
                  'current_page', 'inspection', 'source_sha256', 'backup_verified', 'backup_sha256', 'backup_ref', 'md_ready',
                  'md_file', 'md_sha256', 'md_backup_verified', 'engine', 'language', 'worker_limit', 'completed_pages', 'error', 'errors',
                  'figures', 'figures_skipped', 'native_engine', 'layout_page_count', 'warnings', 'engine_used']
        output = {k: state[k] for k in fields if k in state}
        output.update(id=job['id'], book_id=job['book_id'], created_at=job['created_at'])
        # Status follows a real worker state; QUEUED -> RUNNING launch race is explicit.
        if output.get('status') == 'QUEUED' and job['id'] in self.processes:
            output['phase'] = 'Python process launched; awaiting first worker event'
        workers = []
        for p in sorted((run / 'ocr').glob('*.json')):
            ps = self.read(p, {})
            if output.get('status') in TERMINAL and ps.get('status') == 'RUNNING':
                ps = {**ps, 'status': 'UNKNOWN', 'error': 'Supervisor ended before this page returned; process is not assumed live.'}
            workers.append(ps)
        if output.get('md_ready') and state.get('md_file'):
            md_path = run / state['md_file']
            try:
                stat = md_path.stat()
                marker = (str(md_path), stat.st_size, stat.st_mtime_ns)
                if marker not in self.verified_outputs:
                    from worker import sha
                    self.verified_outputs[marker] = sha(md_path) == state.get('md_sha256')
                valid = self.verified_outputs[marker]
            except OSError:
                valid = False
            if not valid:
                output.update(md_ready=False, status='ERROR', error='Generated MD is missing or its checksum changed. Inspect storage; regenerate a new version.')
        routes = {}
        for page in state.get('pages', []) or []:
            if isinstance(page, dict) and page.get('page') is not None and page.get('route'):
                routes[page['page']] = page['route']
        for worker in workers:
            route = routes.get(worker.get('page'))
            if route:
                worker['route'] = route
        output['page_workers'] = workers
        output.update(self.progress(output, routes, workers))
        output['active_page_processes'] = len({w.get('pid') for w in workers if w.get('status') == 'RUNNING'})
        output['active_book_process'] = job['id'] in self.processes
        return output

    @staticmethod
    def progress(output, routes, workers):
        """Live progress from state and worker ledgers. Terminal jobs never report working pages."""
        def as_int(value):
            try:
                return max(0, int(value))
            except (TypeError, ValueError):
                return 0
        page_count = as_int(output.get('page_count'))
        done = min(as_int(output.get('pages_done')), page_count)
        terminal = output.get('status') in TERMINAL
        working = [] if terminal else sorted({w.get('page') for w in workers if w.get('status') == 'RUNNING' and isinstance(w.get('page'), int)})
        if terminal and output.get('status') == 'COMPLETED':
            percent = 100
        elif page_count:
            percent = min(100, int(100 * done / page_count))
        else:
            percent = 0
        return dict(percent=percent, done_pages=done, working_pages=working,
                    remaining_pages=max(0, page_count - done - len(working)),
                    page_routes={str(page): route for page, route in sorted(routes.items())})

    def _preconverted_locked(self):
        if self.preconverted_cache is not None and time.monotonic() - self.preconverted_at < PRECONVERTED_TTL:
            return self.preconverted_cache
        entries, allowlist, links = discover_preconverted(list(self.catalog.values()), self.roots)
        self.preconverted_cache = entries
        self.existing_allow = allowlist
        self.linked_md = links
        self.preconverted_at = time.monotonic()
        return entries

    def preconverted(self):
        with self.lock:
            return [dict(entry) for entry in self._preconverted_locked()]

    def existing_md(self, relative_path):
        """Return an allowlisted repository MD path, or raise ValueError."""
        if not isinstance(relative_path, str) or not relative_path:
            raise ValueError('Unknown pre-converted MD')
        with self.lock:
            self._preconverted_locked()
            path = self.existing_allow.get(relative_path)
        if path is None or path.is_symlink() or path.suffix.lower() != '.md':
            raise ValueError('Unknown pre-converted MD')
        try:
            real = path.resolve()
        except OSError:
            raise ValueError('Unknown pre-converted MD')
        if not real.is_relative_to(REPO) or real.is_relative_to(RUNTIME) or not real.is_file():
            raise ValueError('Unknown pre-converted MD')
        return real

    def summary(self):
        """Fast in-memory summary for /api/state. No preconverted discovery, no per-book stat scan, no OCR reads."""
        with self.lock:
            jobs = list(self.jobs.values())
            by_book = {}
            for j in jobs:
                by_book.setdefault(str(j.get('book_id') or ''), []).append(j)
            for arr in by_book.values():
                arr.sort(key=lambda x: x.get('created_at', ''), reverse=True)
            for bid, arr in by_book.items():
                if not bid or bid in self._md_ready_books:
                    continue
                latest = arr[0]
                run_dir = latest.get('run_dir', '')
                if run_dir:
                    state = self.read(Path(run_dir) / 'state.json', {})
                    if state.get('md_ready') or (Path(run_dir) / 'book.md').is_file():
                        self._md_ready_books.add(bid)
            queued = sum(1 for j in jobs if j.get('status') == 'QUEUED')
            running = sum(1 for j in jobs if j.get('status') == 'RUNNING')
            books_with_md = sum(1 for b in self.catalog if b in self._md_ready_books)
            recent_jobs = []
            for j in sorted(jobs, key=lambda x: x.get('created_at', ''), reverse=True)[:20]:
                recent_jobs.append({
                    'id': j.get('id'),
                    'book_id': j.get('book_id'),
                    'action': j.get('action'),
                    'status': j.get('status'),
                    'created_at': j.get('created_at'),
                })
            preconverted_count = len(self._preconverted_cache.get('entries') or [])
            active_page_processes = 0
            for j in jobs:
                try:
                    active_page_processes += int(j.get('active_page_processes') or 0)
                except (TypeError, ValueError):
                    pass
            return {
                'roots': [str(r) for r in self.roots],
                'total_books': len(self.catalog),
                'books_with_md_count': books_with_md,
                'queued_count': queued,
                'running_count': running,
                'max_book_workers': self.max_books,
                'preconverted_cached_count': preconverted_count,
                'queued': queued,
                'active_book_processes': len(self.processes),
                'active_page_processes': active_page_processes,
                'preconverted_mds_count': preconverted_count,
                'updated_at': now(),
                'jobs': recent_jobs,
                'summary': True,
            }

    def snapshot(self):
        with self.lock:
            jobs = [self.public_job(j) for j in self.jobs.values()]
            preconverted = self._preconverted_locked()
            linked = self.linked_md
            books = []
            for book in self.catalog.values():
                try:
                    st = Path(book['path']).stat()
                    source_changed = [st.st_size, st.st_mtime_ns] != book['source_stat']
                    source_missing = False
                except OSError:
                    source_changed, source_missing = True, True
                bj = [j for j in jobs if j['book_id'] == book['id']]
                matching = [j for j in self.jobs.values() if j['book_id'] == book['id'] and j['source_stat'] == book['source_stat']]
                valid_ids = {j['id'] for j in matching}
                md = next((j for j in reversed(bj) if j.get('md_ready') and j['id'] in valid_ids and (Path(self.jobs[j['id']]['run_dir']) / 'book.md').is_file()), None)
                if source_changed:
                    md = None
                latest = bj[-1] if bj else None
                inspected = next((j for j in reversed(bj) if j.get('inspection') and j['id'] in valid_ids), None)
                books.append({k: book[k] for k in ['id', 'title', 'relative_path', 'bytes', 'language', 'missing']} |
                             dict(latest=latest, md=md, inspected=inspected if not source_changed else None, missing=source_missing or book['missing'], source_changed=source_changed,
                                  prior_md_stale=any(j.get('md_ready') for j in bj) and not md, linked_md=linked.get(book['id'])))
            return dict(books=books, jobs=jobs, roots=[str(r) for r in self.roots], max_book_workers=self.max_books,
                        active_book_processes=len(self.processes), active_page_processes=sum(j['active_page_processes'] for j in jobs),
                        queued=sum(j.get('status') == 'QUEUED' for j in jobs), updated_at=now(), external_ai=False,
                        total_books=len(books), books_with_md_count=sum(1 for b in books if b.get('md')),
                        linked_md_count=sum(1 for b in books if b.get('linked_md')),
                        preconverted_mds=[{k: v for k, v in entry.items() if k != 'path'} for entry in preconverted])

    def _check_md(self, book_id):
        """MD for the AI diff check: latest completed generated MD, else the linked pre-existing MD."""
        with self.lock:
            book = self.catalog.get(book_id)
            if not book or book.get('missing'):
                raise ValueError('Book unavailable. Rescan source folders.')
            self._preconverted_locked()
            linked = self.linked_md.get(book_id)
            generated = None
            for job in reversed(list(self.jobs.values())):
                if job['book_id'] != book_id or job.get('source_stat') != book.get('source_stat'):
                    continue
                state = self.read(Path(job['run_dir']) / 'state.json', {})
                if state.get('status') == 'COMPLETED' and state.get('md_ready') and state.get('md_file'):
                    generated = (Path(job['run_dir']), state)
                    break
        if generated:
            run, state = generated
            path = run / state['md_file']
            if path.is_symlink() or not path.is_file():
                raise ValueError('Generated MD is unavailable. Regenerate before checking.')
            from worker import sha
            if sha(path) != state.get('md_sha256'):
                raise ValueError('Generated MD checksum changed. Regenerate before checking.')
            return path.resolve()
        if linked:
            return self.existing_md(linked['relative_path'])
        raise ValueError('No Markdown is available for this book. Generate or link an MD first.')

    @staticmethod
    def _pdf_sample(source):
        """Page count plus text from the first 3 and last 2 pages, bounded. Never raises."""
        try:
            import logging
            from pypdf import PdfReader
            logging.getLogger('pypdf').setLevel(logging.ERROR)
            reader = PdfReader(str(source))
            if reader.is_encrypted and not reader.decrypt(''):
                return dict(page_count=None, text='', error='PDF is encrypted; page count and text were not checked.')
            total = len(reader.pages)
            parts = []
            used = 0
            for index in sorted({0, 1, 2, total - 2, total - 1} & set(range(total))):
                try:
                    text = (reader.pages[index].extract_text() or '').strip()
                except Exception:
                    text = '[text extraction failed for this page]'
                chunk = '[PDF page ' + str(index + 1) + ']\n' + text[:1500]
                room = AI_PDF_SAMPLE_CHARS - used
                if room <= 0:
                    break
                chunk = chunk[:room]
                parts.append(chunk)
                used += len(chunk)
            return dict(page_count=total, text='\n\n'.join(parts), error=None)
        except Exception:
            return dict(page_count=None, text='', error='PDF could not be read for sampling.')

    def ai_diff_check(self, book_id):
        """Read-only comparison of a PDF sample with the MD through one verified free model. Never writes files."""
        if not isinstance(book_id, str) or not book_id:
            raise ValueError('book_id is required')
        md_path = self._check_md(book_id)
        source = self.book_pdf(book_id)
        title = self.catalog[book_id]['title']
        with md_path.open('rb') as handle:
            raw = handle.read(AI_MD_MAX_BYTES + 1)
        truncated = len(raw) > AI_MD_MAX_BYTES
        md_text = raw[:AI_MD_MAX_BYTES].decode('utf-8', errors='replace')
        sheets = sorted({int(n) for n in SHEET_MARKER.findall(md_text)})
        pdf = self._pdf_sample(source)
        pages = pdf['page_count']
        findings = []
        if truncated:
            findings.append('Markdown is larger than 2 MB; only its first 2 MB was checked.')
        if pdf['error']:
            findings.append(pdf['error'])
        if pages is not None:
            if not sheets:
                findings.append('PDF has ' + str(pages) + ' pages; Markdown has no PDF sheet markers to compare.')
            else:
                present = set(sheets)
                missing = [p for p in range(1, pages + 1) if p not in present]
                extra = [p for p in sheets if p > pages]
                if not missing and not extra and len(sheets) == pages:
                    findings.append('Page count matches: ' + str(pages) + ' PDF pages and ' + str(len(sheets)) + ' Markdown sheet markers.')
                else:
                    findings.append('PDF has ' + str(pages) + ' pages; Markdown has ' + str(len(sheets)) + ' sheet markers (highest sheet ' + str(sheets[-1]) + ').')
                    if missing and not truncated:
                        findings.append('Missing PDF sheets in Markdown: ' + ', '.join(map(str, missing[:30])) + (' and more' if len(missing) > 30 else ''))
                    if extra:
                        findings.append('Markdown sheets beyond the PDF page count: ' + ', '.join(map(str, extra[:30])))
        page_text = str(pages) if pages is not None else 'unknown'
        prompt = '\n'.join([
            'Task: decide whether the Markdown excerpt matches the PDF sample. List concrete differences only.',
            'Book title: ' + title,
            'PDF page count: ' + page_text,
            'Markdown sheet markers found: ' + str(len(sheets)),
            'Deterministic findings:',
            *['- ' + item for item in findings],
            '',
            'PDF sample (bounded):',
            pdf['text'] or '[no PDF text sample]',
            '',
            'Markdown excerpt (first ' + str(AI_MD_EXCERPT_CHARS) + ' characters):',
            md_text[:AI_MD_EXCERPT_CHARS],
        ])
        result = route_free_check(prompt)
        output = dict(status=result['status'], provider=result['provider'], model_used=result['model_used'], cost_verified='free_only',
                      label='AI_DIFF_CHECK_UNVERIFIED', summary=result['summary'],
                      differences=(findings + list(result.get('differences') or []))[:40])
        if result['status'] != 'ok':
            output['reason'] = result.get('reason') or ''
        return output

    def artifact(self, job_id, kind):
        job = self.jobs.get(job_id)
        if not job:
            raise ValueError('Unknown job')
        run = Path(job['run_dir'])
        state = self.read(run / 'state.json', {})
        filenames = {'md': state.get('md_file'), 'md-backup': state.get('md_backup_file'), 'pages': 'pages.json', 'log': 'worker.log'}
        if kind not in filenames or not filenames[kind]:
            raise ValueError('Artifact is not available')
        path = (run / filenames[kind]).resolve()
        if not path.is_relative_to(run.resolve()) or not path.is_file():
            raise ValueError('Artifact unavailable')
        if kind in ('md', 'md-backup') and state.get('md_sha256'):
            from worker import sha
            if sha(path) != state['md_sha256']:
                raise ValueError('Output checksum mismatch. Do not use this artifact; inspect storage and retry.')
        return path

    def figures(self, job_id):
        job = self.jobs.get(job_id)
        if not job:
            raise ValueError('Unknown job')
        run = Path(job['run_dir']).resolve()
        manifest = self.read(run / 'figures.json', {})
        figures = []
        for item in manifest.get('figures', [])[:500]:
            name = str(item.get('file', ''))
            path = (run / name).resolve()
            if not re.fullmatch(r'figures/page_\d{3,5}\.png', name) or not path.is_relative_to(run / 'figures') or path.is_symlink() or not path.is_file():
                continue
            figures.append(dict(page=item.get('page'), file=name, bytes=path.stat().st_size))
        return dict(job=job_id, figures=figures, skipped=manifest.get('skipped', 0), stage=manifest.get('stage'),
                    ai_explanation=manifest.get('ai_explanation'), ai_image_tag=manifest.get('ai_image_tag'), note=manifest.get('note'))

    def figure_path(self, job_id, name):
        if not re.fullmatch(r'page_\d{3,5}\.png', name or ''):
            raise ValueError('Unknown figure')
        job = self.jobs.get(job_id)
        if not job:
            raise ValueError('Unknown job')
        run = Path(job['run_dir']).resolve()
        path = (run / 'figures' / name).resolve()
        if not path.is_relative_to(run / 'figures') or path.is_symlink() or not path.is_file():
            raise ValueError('Artifact unavailable')
        return path

    def book_pdf(self, book_id):
        with self.lock:
            book = self.catalog.get(book_id)
            if not book or book.get('missing'):
                raise ValueError('Book unavailable')
            source = Path(book['path']).resolve()
            if not any(source.is_relative_to(root) for root in self.roots) or not source.is_file():
                raise ValueError('Original PDF outside authorized roots')
            return source

    def check_images(self, book_id):
        import importlib.util
        import shutil
        from pypdf import PdfReader
        from worker import image_count, tesseract_binary, text_quality
        source = self.book_pdf(book_id)
        book = self.catalog[book_id]
        caps = capabilities()
        frameworks = [
            {'name': 'pypdf', 'installed': caps['pypdf'], 'role': 'Native text extraction and image detection'},
            {'name': 'pypdfium2', 'installed': caps['pdfium'], 'role': 'Fallback text and page rendering'},
            {'name': 'pymupdf', 'installed': caps['pymupdf'], 'role': 'Page rendering and PDF parsing base for layout frameworks'},
            {'name': 'rapidocr_onnxruntime', 'installed': caps['rapidocr'], 'role': 'Local English OCR for scanned/image pages'},
            {'name': 'tesseract', 'installed': caps['tesseract'], 'role': 'Local OCR (English/Hindi/Mixed where language packs installed)', 'path': caps['tesseract_path']},
            {'name': 'pymupdf4llm', 'installed': caps['pymupdf4llm'], 'role': 'Layout-aware PDF to Markdown framework'},
            {'name': 'pdfplumber', 'installed': caps['pdfplumber'], 'role': 'Table and layout extraction framework'},
        ]
        reader = PdfReader(str(source))
        if reader.is_encrypted and not reader.decrypt(''):
            return {
                'book_id': book_id, 'title': book['title'], 'status': 'ENCRYPTED',
                'page_count': len(reader.pages), 'images_found': 0, 'pages_with_images': 0,
                'native_pages': 0, 'low_text_pages': len(reader.pages), 'has_images': False,
                'recommended_framework': 'none (encrypted)',
                'suggestion': 'PDF is encrypted. Provide an authorized decrypted copy before inspecting or converting.',
                'frameworks': frameworks,
            }
        total = len(reader.pages)
        images_found = 0
        pages_with_images = 0
        native_pages = 0
        low_text_pages = 0
        for page in reader.pages:
            cnt = image_count(page)
            if cnt > 0:
                images_found += cnt
                pages_with_images += 1
            text = page.extract_text() or ''
            useful, bad = text_quality(text)
            if useful >= 40 and bad <= 0.02:
                native_pages += 1
            else:
                low_text_pages += 1
        has_images = images_found > 0 or low_text_pages > 0
        if not has_images:
            status = 'TEXT_ONLY'
            rec = 'pypdf'
            suggestion = f'No images detected across {total} pages ({native_pages} native text pages). Ready to convert directly to Markdown with pypdf (installed).'
        else:
            status = 'IMAGES_DETECTED'
            installed_ocr = [f['name'] for f in frameworks if f['name'] in ('tesseract', 'rapidocr_onnxruntime') and f['installed']]
            rec = ' + '.join(['pypdf'] + (installed_ocr or ['rapidocr_onnxruntime / tesseract / docling']))
            suggestion = (
                f'Detected {images_found} image(s) on {pages_with_images} page(s) and {low_text_pages} low-text/scanned page(s) out of {total}. '
                f'Use pypdf (installed) for native text pages, and OCR/layout frameworks (RapidOCR, Tesseract, Docling, or Marker) for image/scanned pages.'
            )
        return {
            'book_id': book_id, 'title': book['title'], 'status': status,
            'page_count': total, 'images_found': images_found, 'pages_with_images': pages_with_images,
            'native_pages': native_pages, 'low_text_pages': low_text_pages, 'has_images': has_images,
            'recommended_framework': rec, 'suggestion': suggestion, 'frameworks': frameworks,
        }


def build_handler(store):
    csrf = secrets.token_hex(24)
    password = os.environ.get('STEP0_PASSWORD')
    class Handler(BaseHTTPRequestHandler):
        def auth(self):
            if not password:
                return True
            want = 'Basic ' + base64.b64encode(('owner:' + password).encode()).decode()
            if secrets.compare_digest(self.headers.get('Authorization', ''), want):
                return True
            self.send_response(401)
            self.send_header('WWW-Authenticate', 'Basic realm="Private book intake"')
            self.end_headers()
            return False

        def output(self, code, body, mime='application/json; charset=utf-8', attachment=None):
            if not isinstance(body, bytes):
                body = json.dumps(body).encode()
            self.send_response(code)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; frame-src 'self'; object-src 'self'; base-uri 'none'")
            if attachment:
                self.send_header('Content-Disposition', 'attachment; filename="' + attachment + '"')
            self.end_headers()
            self.wfile.write(body)

        def _frontend_dist(self):
            dist = HERE.parent / 'frontend' / 'dist'
            return dist if dist.is_dir() else None

        def _serve_frontend(self, url_path):
            dist = self._frontend_dist()
            if dist is None:
                return False
            rel = url_path.lstrip('/')
            if not rel:
                rel = 'index.html'
            target = (dist / rel).resolve()
            try:
                dist_resolved = dist.resolve()
            except OSError:
                return False
            if not str(target).startswith(str(dist_resolved)):
                return False
            if target.is_file():
                ext = target.suffix.lower()
                mime = {
                    '.html': 'text/html; charset=utf-8',
                    '.js': 'application/javascript; charset=utf-8',
                    '.css': 'text/css; charset=utf-8',
                    '.json': 'application/json; charset=utf-8',
                    '.svg': 'image/svg+xml',
                    '.png': 'image/png',
                    '.jpg': 'image/jpeg',
                    '.jpeg': 'image/jpeg',
                    '.woff': 'font/woff',
                    '.woff2': 'font/woff2',
                    '.ico': 'image/x-icon',
                }.get(ext, 'application/octet-stream')
                def _inject_csrf(data):
                    token = csrf.encode()
                    data = data.replace(b'__CSRF_TOKEN__', token)
                    if token not in data:
                        tag = b'<meta name="csrf-token" content="' + token + b'">'
                        if b'</head>' in data:
                            data = data.replace(b'</head>', tag + b'</head>', 1)
                        elif b'<body' in data:
                            data = data.replace(b'<body', tag + b'<body', 1)
                    return data

                data = target.read_bytes()
                if ext == '.html':
                    data = _inject_csrf(data)
                self.output(200, data, mime)
                return True
            if not url_path.startswith('/api/'):
                index = dist / 'index.html'
                if index.is_file():
                    data = _inject_csrf(index.read_bytes())
                    self.output(200, data, 'text/html; charset=utf-8')
                    return True
            return False

        def do_GET(self):
            if not self.auth():
                return
            url = urlparse(self.path)
            if url.path == '/' or (not url.path.startswith('/api/') and self._frontend_dist() is not None):
                served = self._serve_frontend(url.path)
                if served is True:
                    return
                if url.path == '/':
                    body = (HERE / 'index.html').read_text(encoding='utf-8').replace('__CSRF_TOKEN__', csrf)
                    return self.output(200, body.encode(), 'text/html; charset=utf-8')
            if url.path == '/api/state':
                return self.output(200, store.summary())
            if url.path == '/api/catalog':
                return self.output(200, store.snapshot())
            if url.path == '/api/tools':
                return self.output(200, capabilities() | {'password_protected': bool(password), 'offline': True})
            if url.path == '/api/book-pdf':
                args = parse_qs(url.query)
                try:
                    path = store.book_pdf(args.get('book_id', [''])[0])
                    return self.output(200, path.read_bytes(), 'application/pdf')
                except ValueError as e:
                    return self.output(404, {'error': str(e)})
            if url.path == '/api/artifact':
                args = parse_qs(url.query)
                job_id = args.get('job', [''])[0]
                try:
                    kind = args.get('kind', ['md'])[0]
                    if kind == 'figures':
                        return self.output(200, store.figures(job_id))
                    if kind == 'figure':
                        path = store.figure_path(job_id, args.get('name', [''])[0])
                        attachment = path.name if args.get('download') == ['1'] else None
                        return self.output(200, path.read_bytes(), 'image/png', attachment)
                    path = store.artifact(job_id, kind)
                    if args.get('download') == ['1']:
                        return self.output(200, path.read_bytes(), 'application/octet-stream', path.name)
                    # Preview is bounded, full download is explicit. Never render transcript as HTML.
                    with path.open('rb') as f:
                        data = f.read(750000)
                        truncated = bool(f.read(1))
                    return self.output(200, dict(text=data.decode('utf-8', errors='replace'), truncated=truncated, bytes=path.stat().st_size, path=str(path)))
                except ValueError as e:
                    return self.output(404, {'error': str(e)})
            if url.path == '/api/existing-md':
                args = parse_qs(url.query)
                try:
                    # Allowlist only. Never resolve an arbitrary caller supplied path.
                    path = store.existing_md(args.get('path', [''])[0])
                except ValueError as e:
                    return self.output(404, {'error': str(e)})
                if args.get('download') == ['1']:
                    return self.output(200, path.read_bytes(), 'application/octet-stream', path.name)
                # Preview is bounded, full download is explicit. Never render transcript as HTML.
                with path.open('rb') as f:
                    data = f.read(750000)
                    truncated = bool(f.read(1))
                try:
                    size = path.stat().st_size
                except OSError:
                    return self.output(404, {'error': 'Unknown pre-converted MD'})
                return self.output(200, dict(text=data.decode('utf-8', errors='replace'), truncated=truncated, bytes=size, path=str(path)))
            if url.path == '/api/step1/state':
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                try:
                    return self.output(200, svc.state())
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/step1/export/file':
                args = parse_qs(url.query)
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                try:
                    name = args.get('name', [''])[0]
                    path = svc.packet_file(name)
                    return self.output(200, path.read_bytes(), 'application/octet-stream', path.name)
                except ValueError as e:
                    msg = str(e)
                    if 'Unknown packet file' in msg or 'Packet file is not available' in msg:
                        return self.output(404, {'error': msg})
                    return self.output(400, {'error': msg})
            if url.path.startswith('/api/step1/toc/'):
                # GET /api/step1/toc/{book_id} - Get TOC nodes for a specific book
                book_id = url.path.split('/api/step1/toc/')[-1]
                if not book_id:
                    return self.output(400, {'error': 'book_id required'})
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                try:
                    nodes = svc.load_toc_nodes(book_id)
                    return self.output(200, {'book_id': book_id, 'nodes': nodes})
                except Exception as e:
                    return self.output(500, {'error': str(e)})
            if url.path == '/api/step1/consolidated':
                # GET /api/step1/consolidated - Get the merged TOC across all books
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                try:
                    consolidated = svc.load_latest_consolidated_toc()
                    if not consolidated:
                        return self.output(404, {'error': 'No consolidated TOC found. Run Step 1 build first.'})
                    return self.output(200, consolidated)
                except Exception as e:
                    return self.output(500, {'error': str(e)})
            if url.path == '/api/step1/acceptance-status':
                # GET /api/step1/acceptance-status - Check if Step 1 is accepted (gate for Step 2)
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                try:
                    status = svc.get_acceptance_status()
                    return self.output(200, status)
                except Exception as e:
                    return self.output(500, {'error': str(e)})
            if url.path == '/api/step2/state':
                args = parse_qs(url.query)
                try:
                    svc = _get_step2_service_instance()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    return self.output(200, svc.get_state(args.get('book_id', [''])[0]))
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
            if url.path in ('/api/step2/tree', '/api/step2/model-options', '/api/step2/file') or url.path.startswith('/api/step2/node'):
                # Step 2 read-only routes. Gate failures map to 400 STEP1_NOT_ACCEPTED.
                args = parse_qs(url.query)
                svc = _get_step2_service_instance()
                if svc is None:
                    return self.output(503, {'error': 'Step 2 service unavailable'})
                _, _, GateError = _get_step2_service()
                book_id = args.get('book_id', [''])[0]
                try:
                    if url.path == '/api/step2/tree':
                        return self.output(200, svc.get_tree(book_id))
                    if url.path == '/api/step2/model-options':
                        return self.output(200, svc.get_model_options())
                    if url.path == '/api/step2/file':
                        name = args.get('name', [''])[0]
                        content = svc.get_file(book_id, name)
                        if content is None:
                            return self.output(404, {'error': 'File not found'})
                        return self.output(200, content, 'application/octet-stream', name)
                    node_id = url.path[len('/api/step2/node/'):] if url.path.startswith('/api/step2/node/') else args.get('node_id', [''])[0]
                    limit = int(args.get('limit', ['50'])[0])
                    offset = int(args.get('offset', ['0'])[0])
                    return self.output(200, svc.get_node(book_id, node_id, limit=limit, offset=offset))
                except GateError as e:
                    return self.output(400, {'error': str(e)})
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/ai/status':
                # Return AI service status: models available, free/paid status, vault status
                vault_info = vault_status()
                model_options = free_model_options()
                return self.output(200, dict(
                    vault=vault_info,
                    models=model_options,
                    external_ai=False,
                    acceptance=False,
                    step3_status='HELD'
                ))
            if url.path == '/api/ai-review/models':
                # Return available models for AI review (free only)
                model_options = free_model_options()
                return self.output(200, dict(
                    models=model_options.get('models', []),
                    configured=model_options.get('configured', False),
                    reason=model_options.get('reason', ''),
                    acceptance=False,
                    step3_status='HELD'
                ))
            if url.path.startswith('/api/reports/validation/'):
                # GET /api/reports/validation/<id> - Get validation report by ID
                report_id = url.path.split('/api/reports/validation/')[-1]
                if not report_id:
                    return self.output(400, {'error': 'Validation report ID is required'})
                report_path = RUNTIME / 'validation_reports' / (report_id + '.json')
                if not report_path.is_file() or report_path.is_symlink():
                    return self.output(404, {'error': 'Validation report not found'})
                try:
                    report = json.loads(report_path.read_text(encoding='utf-8'))
                except (OSError, json.JSONDecodeError):
                    return self.output(500, {'error': 'Validation report could not be read'})
                return self.output(200, report)
            if url.path == '/api/tests/report':
                # GET /api/tests/report - Get test report with JUnit XML / Allure-compatible output
                report_path = RUNTIME / 'test_reports' / 'latest.xml'
                if not report_path.is_file() or report_path.is_symlink():
                    return self.output(404, {'error': 'Test report not found. Run tests first.'})
                try:
                    xml_content = report_path.read_text(encoding='utf-8')
                except OSError:
                    return self.output(500, {'error': 'Test report could not be read'})
                return self.output(200, xml_content, 'application/xml; charset=utf-8')
            if url.path == '/api/ide/targets':
                # GET /api/ide/targets - List available IDE targets (for validation prompt dispatch)
                return self.output(200, list_targets())
            return self.output(404, {'error': 'Not found'})

        def do_POST(self):
            if not self.auth():
                return
            # Same-origin token is required even when no Origin header is supplied.
            origin = self.headers.get('Origin')
            if (origin and urlparse(origin).netloc != self.headers.get('Host')) or not secrets.compare_digest(self.headers.get('X-Step0-Token', ''), csrf):
                return self.output(403, {'error': 'Invalid same-origin request token'})
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length < 12000:
                    return self.output(413, {'error': 'Request body too large'})
                data = json.loads(self.rfile.read(length))
                if not isinstance(data, dict):
                    raise ValueError('Expected object')
                if self.path == '/api/scan':
                    return self.output(200, store.scan())
                if self.path == '/api/check-images':
                    return self.output(200, store.check_images(data.get('book_id')))
                if self.path == '/api/start':
                    job = store.start(data.get('book_id'), data.get('action'), data.get('engine', 'auto'), data.get('language', 'eng'), data.get('workers', 2))
                    return self.output(202, {'job_id': job})
                if self.path == '/api/batch-start':
                    result = store.batch_start(data.get('book_ids'), data.get('action', 'convert'), data.get('engine', 'auto'), data.get('language', 'eng'), data.get('workers', 2))
                    return self.output(202, result)
                if self.path == '/api/ai-diff-check':
                    return self.output(200, store.ai_diff_check(data.get('book_id')))
                if self.path == '/api/queue-size':
                    return self.output(200, store.set_queue_size(data.get('size')))
                if self.path == '/api/settings':
                    val = data.get('max_book_workers')
                    if not isinstance(val, int) or isinstance(val, bool) or not 1 <= val <= 16:
                        raise ValueError('max_book_workers must be an integer between 1 and 16')
                    with store.lock:
                        store.max_books = val
                    return self.output(200, {'max_book_workers': store.max_books})
                if self.path == '/api/convert-text-only':
                    return self.output(202, store.convert_text_only(bool(data.get('dry_run'))))
                if self.path == '/api/cancel':
                    job_id = data.get('job_id')
                    if not isinstance(job_id, str) or not job_id:
                        return self.output(400, {'error': 'job_id is required'})
                    try:
                        return self.output(200, store.cancel(job_id))
                    except KeyError:
                        return self.output(404, {'error': 'Unknown job'})
                if self.path == '/api/step1/build':
                    Step1Service, Step1Busy = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                    try:
                        state = svc.build(data.get('book_id'), data.get('include_ai', False), data.get('model'))
                        return self.output(200, state)
                    except Step1Busy as e:
                        return self.output(409, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/export':
                    Step1Service, Step1Busy = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                    try:
                        packet = svc.export()
                        return self.output(200, packet)
                    except Step1Busy as e:
                        return self.output(409, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/toc/merge':
                    # POST /api/step1/toc/merge - merge per-book TOC nodes into a consolidated TOC (never accepts)
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                    book_ids = data.get('book_ids') if isinstance(data.get('book_ids'), list) else None
                    try:
                        consolidated_id = svc.merge_toc(book_ids)
                        return self.output(200, {'status': 'merged', 'consolidated_id': consolidated_id,
                                                 'acceptance_status': 'PENDING_M4_REVIEW'})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/toc/accept':
                    # POST /api/step1/toc/accept - explicit Owner acceptance; writes the Step 2 handoff file
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                    consolidated_id = data.get('consolidated_id')
                    try:
                        handoff = svc.accept_toc(accepted_by=data.get('accepted_by', 'Owner'),
                                                 consolidated_id=int(consolidated_id) if consolidated_id is not None else None)
                        return self.output(200, {'status': 'accepted', 'acceptance': handoff})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/accept':
                    # POST /api/step1/accept - Owner acceptance of consolidated TOC (four-hash binding)
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
                    try:
                        # Required fields for four-hash binding
                        required = ['consolidated_id', 'accepted_by', 'skeleton_sha256', 'toc_sha256',
                                    'skeleton_json_sha256', 'toc_json_sha256', 'manifest_sha256', 'toc_evidence_sha256']
                        for field in required:
                            if field not in data or not data[field]:
                                return self.output(400, {'error': f'Missing required field: {field}'})
                        svc.accept_consolidated_toc(
                            consolidated_toc_id=int(data['consolidated_id']),
                            accepted_by=data['accepted_by'],
                            skeleton_sha256=data['skeleton_sha256'],
                            toc_sha256=data['toc_sha256'],
                            skeleton_json_sha256=data['skeleton_json_sha256'],
                            toc_json_sha256=data['toc_json_sha256'],
                            manifest_sha256=data['manifest_sha256'],
                            toc_evidence_sha256=data['toc_evidence_sha256'],
                        )
                        return self.output(200, {'status': 'accepted', 'consolidated_id': data['consolidated_id']})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    except Exception as e:
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step2/build':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    try:
                        build_id = svc.start_build(data.get('book_id'))
                        return self.output(202, {'build_id': build_id, 'acceptance': False, 'step3_status': 'HELD'})
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except BusyError:
                        return self.output(409, {'error': 'build or export already running'})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/ai-place':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    try:
                        proposal = svc.run_ai_map(data.get('book_id'), data.get('lane'), data.get('prompt', ''))
                        return self.output(200, proposal)
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/export':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    try:
                        packet = svc.export_station(data.get('book_id'))
                        return self.output(200, packet, attachment='station-packet.json')
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except BusyError:
                        return self.output(409, {'error': 'build or export already running'})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/vault/init':
                    # POST /api/vault/init - Initialize vault (403 if secrets.enc exists and locked)
                    vault_path = PROJECT / 'secrets.enc'
                    if vault_path.is_file() and not vault_path.is_symlink():
                        # Check if vault is already configured (locked)
                        info = vault_status(vault_path)
                        if info.get('configured'):
                            return self.output(403, {'error': 'Vault already exists and is locked. Unlock it first or delete secrets.enc to reinitialize.'})
                    # Expect: passphrase, values (dict of secret names to values), optional questions (list of slot configs)
                    passphrase = data.get('passphrase')
                    values = data.get('values', {})
                    questions = data.get('questions')
                    if not isinstance(passphrase, str) or not passphrase:
                        return self.output(400, {'error': 'Passphrase is required'})
                    if not isinstance(values, dict) or not values:
                        return self.output(400, {'error': 'At least one secret value is required'})
                    try:
                        result = seal(vault_path, passphrase, values, questions)
                        return self.output(200, dict(configured=True, entries=result['entries'], questions=result['questions'], acceptance=False, step3_status='HELD'))
                    except VaultError as e:
                        return self.output(400, {'error': str(e)})
                    except Exception as e:
                        return self.output(500, {'error': 'Vault initialization failed'})
                if self.path == '/api/ai/config':
                    # POST /api/ai/config - Configure AI provider/model settings
                    # Store configuration in runtime/ai_config.json
                    config_path = RUNTIME / 'ai_config.json'
                    RUNTIME.mkdir(parents=True, exist_ok=True)
                    # Validate and store config
                    provider = data.get('provider')
                    model = data.get('model')
                    auto = data.get('auto', True)
                    config = dict(provider=provider, model=model, auto=bool(auto), updated_at=now())
                    try:
                        atomic_json(config_path, config)
                        return self.output(200, dict(configured=True, config=config, acceptance=False, step3_status='HELD'))
                    except Exception as e:
                        return self.output(500, {'error': 'Failed to save AI configuration'})
                if self.path == '/api/tests/run':
                    # POST /api/tests/run - Run tests with JUnit XML / Allure-compatible output
                    import subprocess
                    import sys
                    report_dir = RUNTIME / 'test_reports'
                    report_dir.mkdir(parents=True, exist_ok=True)
                    report_file = report_dir / 'latest.xml'
                    temp_file = report_file.with_name('latest.xml.tmp')
                    # Run pytest with JUnit XML output
                    try:
                        # Use the project root for test discovery
                        proc = subprocess.run([
                            sys.executable, '-m', 'pytest',
                            '--junitxml', str(temp_file),
                            '-q',
                            '--tb=short'
                        ], capture_output=True, text=True, timeout=300, cwd=str(REPO))
                        # Move temp to final location atomically
                        try:
                            temp_file.replace(report_file)
                        except OSError:
                            pass
                        return self.output(200, dict(
                            exit_code=proc.returncode,
                            stdout=proc.stdout[-5000:],
                            stderr=proc.stderr[-5000:],
                            report_path='runtime/test_reports/latest.xml',
                            acceptance=False,
                            step3_status='HELD'
                        ))
                    except subprocess.TimeoutExpired:
                        return self.output(500, {'error': 'Test run timed out after 5 minutes', 'acceptance': False, 'step3_status': 'HELD'})
                    except Exception as e:
                        return self.output(500, {'error': 'Test run failed: ' + str(e), 'acceptance': False, 'step3_status': 'HELD'})
                if self.path == '/api/ide/master-prompt':
                    # POST /api/ide/master-prompt - Accept master prompt for IDE
                    # Expects: prompt_kind, book_id, node_id, note, mode, target
                    kind = data.get('prompt_kind')
                    mode = data.get('mode', 'file')
                    target = data.get('target', '')
                    book_id = data.get('book_id', '')
                    node_id = data.get('node_id', '')
                    note = data.get('note', '')
                    if not isinstance(kind, str) or not kind:
                        return self.output(400, {'error': 'prompt_kind is required'})
                    if mode not in ('file', 'draft', 'send'):
                        return self.output(400, {'error': 'mode must be file, draft, or send'})
                    if target and not re.fullmatch(r'^[A-Za-z0-9_.:-]{1,120}$', str(target)):
                        return self.output(400, {'error': 'Invalid target id'})
                    if not isinstance(note, str):
                        return self.output(400, {'error': 'note must be text'})
                    try:
                        result = dispatch(store, dict(
                            prompt_kind=kind,
                            mode=mode,
                            target=target,
                            book_id=book_id,
                            node_id=node_id,
                            note=note
                        ))
                        return self.output(200, dict(result, acceptance=False, step3_status='HELD'))
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    except Exception as e:
                        return self.output(500, {'error': 'IDE dispatch failed: ' + str(e)})
                return self.output(404, {'error': 'Not found'})
            except (ValueError, OSError, TypeError) as e:
                return self.output(400, {'error': str(e)})
    return Handler


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8090)
    parser.add_argument('--source-root', action='append', default=[])
    parser.add_argument('--storage', default=str(PROJECT / 'runtime' / 'step0'))
    parser.add_argument('--book-workers', type=int, choices=[1, 2, 3, 4], default=None)
    args = parser.parse_args()
    roots = [Path(s) for s in args.source_root] or [PROJECT / 'sources' / 'pdfs']
    lock_path = Path(args.storage).resolve() / 'server.lock'
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        lock_fd = os.open(lock_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.write(lock_fd, str(os.getpid()).encode())
        os.close(lock_fd)
    except FileExistsError:
        raise SystemExit('Storage already locked. Verify prior server/workers are stopped before removing a stale server.lock.')
    store = Store(roots, Path(args.storage), args.book_workers)
    if not store.catalog:
        store.scan()
    Thread(target=store.warm_text_probe, daemon=True).start()
    print('Step 0 on 127.0.0.1:' + str(args.port) + '. Local deterministic extraction; no AI. Private preview only.', flush=True)
    try:
        server = ThreadingHTTPServer(('127.0.0.1', args.port), build_handler(store))
    except OSError:
        # Do not leave a lock behind when the port is unavailable.
        lock_path.unlink(missing_ok=True)
        raise
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        store.closed = True
        # Child work is not silently treated as complete. Reconcile after shutdown.
        for process in list(store.processes.values()):
            stop_worker(process)
        server.server_close()
        lock_path.unlink(missing_ok=True)