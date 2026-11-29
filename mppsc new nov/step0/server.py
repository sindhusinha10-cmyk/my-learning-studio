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
from free_model_router import route_free_check, route_free_completion
import secret_vault
import ide_bridge

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parent
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

STEP2_DIR = PROJECT / 'step2'
if str(STEP2_DIR) not in sys.path:
    sys.path.insert(0, str(STEP2_DIR))
from step2.service import Step2Service, BusyError, GateError

step2_service = Step2Service(PROJECT)

RUNTIME = PROJECT / 'runtime'
VAULT_PATH = PROJECT / 'secrets.enc'
PRECONVERTED_RESEARCH = REPO / 'economy' / 'research'
PRECONVERTED_MAINS = REPO / 'polity' / 'resource' / 'mains365-2025'
PRECONVERTED_MIN_BYTES = 25 * 1024
PRECONVERTED_TTL = 30.0
TOKEN_STOPLIST = frozenset({'ias', 'upsc', 'mppsc', 'cse', 'the', 'and', 'for', 'with', 'from', 'book', 'books', 'pdf', 'md',
                             'notes', 'note', 'new', 'old', 'part', 'vol', 'volume', 'extract', 'extracts', 'updated', 'update',
                             'research', 'final', 'copy', 'paper', 'mains', 'class', 'exam', 'economy', 'polity', 'history',
                             'language', 'english', 'hindi', 'constitution', 'legislature', 'judiciary', 'study', 'material',
                             'text', 'content'})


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
AI_MD_MAX_BYTES = 2000000
AI_PDF_SAMPLE_CHARS = 6000
AI_MD_EXCERPT_CHARS = 3000
SHEET_MARKER = re.compile(r'^## PDF sheet ([0-9]{1,6})[ \t]*$', re.M)
AI_MD_REVIEW_MAX_BYTES = 4000000
AI_REVIEW_MAX_FIXES = 40
AI_REVIEW_PARAMS = ('edition_source_binding', 'page_accounting', 'text_fidelity',
                    'artifact_integrity', 'state_recovery', 'figure_coverage')
AI_REVIEW_SYSTEM = ('You are a strict book-transcript validator. Follow the supplied protocol template exactly. '
                    'Reply with only one JSON object and no prose. Never claim Owner approval. '
                    'Never include credentials, keys or unsupported page numbers.')
AI_REVIEW_PROMPT = PROJECT / 'prompts' / 'step0-validation-prompt.md'


class RateLimited(Exception):
    """A guarded endpoint exceeded its failure budget."""


def parse_review(text):
    """Return (scores, summary, mistakes, question_notes) from a free model reply, or (None, '', [], {})."""
    body = str(text or '').strip()[:30000]
    fenced = re.search(r'```(?:json)?\s*(.*?)```', body, re.S | re.I)
    for candidate in ([fenced.group(1).strip()] if fenced else []) + [body]:
        try:
            data = json.loads(candidate)
        except ValueError:
            continue
        if not isinstance(data, dict):
            continue
        raw_scores = data.get('scores')
        if not isinstance(raw_scores, dict):
            continue
        scores = {}
        for name in AI_REVIEW_PARAMS:
            try:
                number = int(round(float(raw_scores.get(name))))
            except (TypeError, ValueError):
                continue
            scores[name] = max(0, min(100, number))
        if len(scores) != len(AI_REVIEW_PARAMS):
            continue
        summary = str(data.get('summary') or '')[:600]
        raw_notes = data.get('question_notes')
        notes = {}
        if isinstance(raw_notes, dict):
            for name in AI_REVIEW_PARAMS:
                value = raw_notes.get(name)
                if isinstance(value, str) and value.strip():
                    notes[name] = value.strip()[:800]
        raw_mistakes = data.get('mistakes')
        raw_mistakes = raw_mistakes if isinstance(raw_mistakes, list) else []
        mistakes = []
        for item in raw_mistakes[:AI_REVIEW_MAX_FIXES]:
            if not isinstance(item, dict):
                continue
            issue = str(item.get('issue') or '').strip()[:400]
            fix = str(item.get('suggested_fix') or item.get('fix') or '').strip()[:600]
            evidence = str(item.get('evidence') or '').strip()[:600]
            if not issue:
                continue
            try:
                page = max(0, min(99999, int(item.get('page'))))
            except (TypeError, ValueError):
                page = 0
            mistakes.append(dict(page=page, issue=issue, suggested_fix=fix, evidence=evidence))
        return scores, summary, mistakes, notes
    return None, '', [], {}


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
        self.preconverted_warming = False
        self.existing_allow = {}
        self.linked_md = {}
        self.text_probe = {}
        self.text_probe_lock = Lock()
        self.unlocked_secrets = {}
        self.vault_path = VAULT_PATH
        self.vault_failures = []
        self.vault_guard = Lock()
        self.step1_service = None
        self.closed = False
        self.catalog = self.read(self.storage / 'catalog.json', {})
        self.jobs = self.read(self.storage / 'jobs.json', {})
        # Never rerun an uncertain job after a server restart; queued work survives it.
        for job in self.jobs.values():
            state = self.read(Path(job['run_dir']) / 'state.json', {})
            observed = state.get('status', job['status'])
            if 'QUEUED' in (job['status'], observed):
                # Keep the job queued for the scheduler. Never launch or interrupt it during init.
                job['status'] = 'QUEUED'
                state.update(id=job['id'], book_id=job['book_id'], status='QUEUED', phase='Waiting for a free book worker', md_ready=False)
                atomic_json(Path(job['run_dir']) / 'state.json', state)
                continue
            if observed not in TERMINAL:
                state.update(id=job['id'], book_id=job['book_id'], status='INTERRUPTED', phase='Server restarted; inspect and retry explicitly', md_ready=False)
                atomic_json(Path(job['run_dir']) / 'state.json', state)
            job['status'] = state.get('status', job['status'])
        atomic_json(self.storage / 'jobs.json', self.jobs)
        self.thread = Thread(target=self.scheduler, daemon=True)
        self.thread.start()

    @staticmethod
    def read(path, default):
        """Tolerate short-lived Windows file locks during concurrent worker writes."""
        for attempt in range(5):
            try:
                return json.loads(Path(path).read_text(encoding='utf-8'))
            except PermissionError:
                if attempt == 4:
                    return default
                time.sleep(0.03)
            except (FileNotFoundError, json.JSONDecodeError, OSError):
                return default
        return default

    def _resolve_max_books(self, override):
        """CLI override wins; otherwise a valid persisted queue size (1-10), else 2."""
        if override is not None:
            if not isinstance(override, int) or isinstance(override, bool):
                return 2
            return max(1, min(10, override))
        saved = self.read(self.storage / 'settings.json', {})
        size = saved.get('max_books') if isinstance(saved, dict) else None
        if isinstance(size, int) and not isinstance(size, bool) and 1 <= size <= 10:
            return size
        return 2

    def set_queue_size(self, size):
        """Change the concurrent book limit for this process. Running jobs are not interrupted."""
        if not isinstance(size, int) or isinstance(size, bool) or not 1 <= size <= 10:
            raise ValueError('Queue size must be an integer between 1 and 10')
        with self.lock:
            self.max_books = size
        # Session only: the limit is never written back to runtime settings.json.
        return dict(max_book_workers=size, applies='next scheduling pass', session_only=True, default=2)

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

    def start(self, book_id, action, engine, language, workers, priority=0, timeout_seconds=5400):
        with self.lock:
            return self._start_locked(book_id, action, engine, language, workers, priority, timeout_seconds)

    def _start_locked(self, book_id, action, engine, language, workers, priority=0, timeout_seconds=5400):
        """Queue one book. Caller holds self.lock; this never acquires it."""
        if action not in ('inspect', 'convert') or engine not in ('auto', 'pypdf', 'pymupdf4llm', 'pdfplumber', 'rapidocr', 'tesseract') or language not in ('eng', 'hin', 'hin+eng'):
            raise ValueError('Unsupported action, engine or language')
        if not isinstance(workers, int) or isinstance(workers, bool) or workers not in (1, 2, 3, 4):
            raise ValueError('Choose 1 to 4 OCR page processes per book')
        if not isinstance(priority, int) or isinstance(priority, bool) or not 0 <= priority <= 100:
            raise ValueError('Priority must be an integer from 0 to 100')
        if not isinstance(timeout_seconds, int) or isinstance(timeout_seconds, bool) or not 60 <= timeout_seconds <= 86400:
            raise ValueError('Timeout must be an integer from 60 to 86400 seconds')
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
        job = dict(id=job_id, book_id=book_id, action=action, status='QUEUED', engine=engine, language=language, workers=workers,
                   priority=priority, timeout_seconds=timeout_seconds,
                   source=book['path'], source_stat=book['source_stat'], run_dir=str(run), storage=str(self.storage), created_at=now())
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

    def retry(self, book_id, priority=100):
        with self.lock:
            return self._retry_locked(book_id, priority)

    def _retry_locked(self, book_id, priority):
        if not isinstance(book_id, str) or not book_id:
            raise ValueError('book_id is required')
        if not isinstance(priority, int) or isinstance(priority, bool) or not 0 <= priority <= 100:
            raise ValueError('Priority must be an integer from 0 to 100')
        book = self.catalog.get(book_id)
        if not book or book.get('missing'):
            raise ValueError('Book unavailable. Rescan source folders.')
        if any(j['book_id'] == book_id and j['status'] not in TERMINAL for j in self.jobs.values()):
            raise ValueError('This book already has an active or queued job')
        candidates = [j for j in self.jobs.values() if j['book_id'] == book_id and j.get('status') in ('ERROR', 'INTERRUPTED')]
        if not candidates:
            raise ValueError('No failed or interrupted job to retry for this book')
        latest = max(candidates, key=lambda j: str(j.get('created_at') or ''))
        workers = latest.get('workers', 2)
        if not isinstance(workers, int) or isinstance(workers, bool) or workers not in (1, 2, 3, 4):
            workers = 2
        return self._start_locked(book_id, latest.get('action', 'convert'), latest.get('engine', 'auto'), latest.get('language', 'eng'), workers, priority, 5400)

    def retry_all(self, book_ids, priority=50):
        with self.lock:
            if not isinstance(book_ids, list) or not book_ids:
                raise ValueError('Select at least one failed or interrupted book')
            if not isinstance(priority, int) or isinstance(priority, bool) or not 0 <= priority <= 100:
                raise ValueError('Priority must be an integer from 0 to 100')
            job_ids = []
            skipped = []
            seen = set()
            for book_id in book_ids:
                if not isinstance(book_id, str) or not book_id or book_id in seen:
                    continue
                seen.add(book_id)
                try:
                    job_ids.append(self._retry_locked(book_id, priority))
                except (ValueError, OSError) as e:
                    skipped.append(dict(book_id=book_id, reason=str(e)))
            return dict(job_ids=job_ids, skipped=skipped, queued=len(job_ids), duplicate_skipped=len(skipped))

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
                    timeout_seconds = int(self.jobs[jid].get('timeout_seconds') or 5400)
                    if code is None and time.monotonic() - getattr(process, 'launched_at', time.monotonic()) > timeout_seconds:
                        stop_worker(process)
                        state = self.read(Path(self.jobs[jid]['run_dir']) / 'state.json', {})
                        state.update(status='ERROR', error='Book worker reached the ' + str(timeout_seconds // 60) + '-minute safety limit. Evidence preserved; retry explicitly.', md_ready=False)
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
                launchable = sorted(self.jobs.items(), key=lambda item: (-int(item[1].get('priority') or 0), str(item[1].get('created_at') or ''), item[0]))
                for jid, job in launchable:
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

    def public_job(self, job, light=False):
        run = Path(job['run_dir'])
        state = self.read(run / 'state.json', {})
        fields = ['id', 'book_id', 'action', 'status', 'phase', 'pid', 'started_at', 'finished_at', 'page_count', 'pages_done',
                  'current_page', 'inspection', 'source_sha256', 'backup_verified', 'backup_sha256', 'backup_ref', 'md_ready',
                  'md_file', 'md_sha256', 'md_backup_verified', 'engine', 'language', 'worker_limit', 'completed_pages', 'error', 'errors',
                  'figures', 'figures_skipped', 'native_engine', 'layout_page_count', 'warnings', 'engine_used']
        output = {k: state[k] for k in fields if k in state}
        output.update(id=job['id'], book_id=job['book_id'], created_at=job['created_at'],
                      workers=int(job.get('workers') or 2), priority=int(job.get('priority') or 0),
                      timeout_seconds=int(job.get('timeout_seconds') or 5400))
        # Status follows a real worker state; QUEUED -> RUNNING launch race is explicit.
        if output.get('status') == 'QUEUED' and job['id'] in self.processes:
            output['phase'] = 'Python process launched; awaiting first worker event'
        workers = []
        if light:
            output['page_workers'] = []
            output.update(self.progress(output, {}, []))
            output['active_page_processes'] = 0
            output['active_book_process'] = job['id'] in self.processes
            return output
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

    def _preconverted_fast_locked(self):
        """Return cached discovery and warm it in the background; never block the queue snapshot."""
        if self.preconverted_cache is not None and time.monotonic() - self.preconverted_at < PRECONVERTED_TTL:
            return self.preconverted_cache
        if not self.preconverted_warming:
            self.preconverted_warming = True
            Thread(target=self._warm_preconverted, daemon=True).start()
        return self.preconverted_cache or []

    def _warm_preconverted(self):
        try:
            entries, allowlist, links = discover_preconverted(list(self.catalog.values()), self.roots)
        except Exception:
            with self.lock:
                self.preconverted_warming = False
            return
        with self.lock:
            self.preconverted_cache = entries
            self.existing_allow = allowlist
            self.linked_md = links
            self.preconverted_at = time.monotonic()
            self.preconverted_warming = False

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

    def step1(self):
        if self.step1_service is None:
            from step1.service import Step1Service
            self.step1_service = Step1Service(self)
        return self.step1_service

    def jobs_snapshot(self):
        """Fast queue payload: status and progress only, no page ledgers or checksum work."""
        with self.lock:
            jobs = [self.public_job(j, light=True) for j in self.jobs.values()]
            return dict(jobs=jobs, queued=sum(j.get('status') == 'QUEUED' for j in jobs),
                        active=sum(j.get('status') == 'RUNNING' for j in jobs), updated_at=now())

    def snapshot(self):
        with self.lock:
            # Only live jobs need page ledgers in the main snapshot. Terminal history is light
            # so a large queue cannot hold the lock and starve the dashboard.
            jobs = [self.public_job(j, light=(j.get('status') not in ('RUNNING', 'QUEUED'))) for j in self.jobs.values()]
            preconverted = self._preconverted_fast_locked()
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

    def vault_status(self):
        """Vault names and lock state only. Never returns a secret or the passphrase."""
        info = secret_vault.status(self.vault_path)
        with self.lock:
            unlocked = sorted(self.unlocked_secrets)
        providers = [name for name in info.get('entries', []) if name in secret_vault.PROVIDER_KEYS]
        info.update(unlocked=bool(unlocked), unlocked_entries=unlocked, providers=providers,
                    unlocked_providers=[name for name in unlocked if name in secret_vault.PROVIDER_KEYS],
                    hint='' if info.get('configured') else 'Run python secret_vault.py init to create the vault.')
        return info

    def vault_unlock(self, passphrase):
        """Decrypt into RAM only. Five failed attempts per minute, then HTTP 429."""
        if not isinstance(passphrase, str) or not passphrase:
            raise ValueError('Enter the vault passphrase.')
        now_mono = time.monotonic()
        with self.vault_guard:
            self.vault_failures = [stamp for stamp in self.vault_failures if now_mono - stamp < 60]
            if len(self.vault_failures) >= 5:
                raise RateLimited('Too many failed vault attempts. Wait 60 seconds before retrying.')
        try:
            entries = secret_vault.unlock(self.vault_path, passphrase)
        except secret_vault.VaultError as error:
            with self.vault_guard:
                self.vault_failures.append(time.monotonic())
            raise ValueError(str(error)) from None
        with self.vault_guard:
            self.vault_failures = []
        with self.lock:
            self.unlocked_secrets = dict(entries)
        return self.vault_status()

    def vault_lock(self):
        """Wipe every secret from RAM. The encrypted file is untouched."""
        with self.lock:
            self.unlocked_secrets = {}
        return self.vault_status()

    def secrets_snapshot(self):
        with self.lock:
            return dict(self.unlocked_secrets)

    def _figure_context(self, run):
        payload = self.read(Path(run) / 'figures.json', {})
        figures = payload.get('figures') if isinstance(payload, dict) else []
        figures = figures if isinstance(figures, list) else []
        pages = []
        for item in figures:
            if isinstance(item, dict):
                try:
                    pages.append(int(item.get('page')))
                except (TypeError, ValueError):
                    continue
        skipped = payload.get('skipped', 0) if isinstance(payload, dict) else 0
        return dict(count=len(figures), skipped=int(skipped or 0), pages=sorted(set(pages))[:12])

    def ai_review(self, book_id, model=None):
        """Score a Markdown conversion against a bounded PDF sample with one verified free model. Read only."""
        if not isinstance(book_id, str) or not book_id:
            raise ValueError('book_id is required')
        if model is not None and (not isinstance(model, str) or len(model) > 240):
            raise ValueError('model selector is invalid')
        md_path = self._check_md(book_id)
        source = self.book_pdf(book_id)
        book = self.catalog[book_id]
        with md_path.open('rb') as handle:
            raw = handle.read(AI_MD_REVIEW_MAX_BYTES + 1)
        truncated = len(raw) > AI_MD_REVIEW_MAX_BYTES
        md_text = raw[:AI_MD_REVIEW_MAX_BYTES].decode('utf-8', errors='replace')
        sheets = sorted({int(number) for number in SHEET_MARKER.findall(md_text)})
        pdf = self._pdf_sample(source)
        figures = self._figure_context(md_path.parent)
        pages = pdf['page_count']
        findings = []
        if truncated:
            findings.append('Markdown is larger than 4 MB; only its first 4 MB was scored.')
        if pdf['error']:
            findings.append(pdf['error'])
        if pages is not None:
            if not sheets:
                findings.append('PDF has ' + str(pages) + ' pages; Markdown has no PDF sheet markers.')
            else:
                present = set(sheets)
                missing = [page for page in range(1, pages + 1) if page not in present]
                extra = [page for page in sheets if page > pages]
                if not missing and not extra:
                    findings.append('Page count matches: ' + str(pages) + ' PDF pages and ' + str(len(sheets)) + ' sheet markers.')
                else:
                    findings.append('PDF has ' + str(pages) + ' pages; Markdown has ' + str(len(sheets)) + ' markers (highest ' + str(sheets[-1]) + ').')
                    if missing and not truncated:
                        findings.append('Missing sheets: ' + ', '.join(map(str, missing[:25])) + (' and more' if len(missing) > 25 else ''))
                    if extra:
                        findings.append('Markers beyond the page count: ' + ', '.join(map(str, extra[:15])))
        if figures['count'] == 0:
            findings.append('No extracted figures are attached to this Markdown run.')
        if not AI_REVIEW_PROMPT.is_file():
            raise ValueError('The Step 0 validation prompt template is missing.')
        template = AI_REVIEW_PROMPT.read_text(encoding='utf-8')
        replacements = {
            '{{BOOK_TITLE}}': book['title'],
            '{{PDF_PAGE_COUNT}}': str(pages) if pages is not None else 'unknown',
            '{{SHEET_MARKER_COUNT}}': str(len(sheets)),
            '{{FIGURE_COUNT}}': str(figures['count']),
            '{{FIGURE_SKIPPED}}': str(figures['skipped']),
            '{{SOURCE_BINDING}}': 'source sha256 ' + str(book.get('source_sha256') or 'not recorded'),
            '{{DETERMINISTIC_FINDINGS}}': '\n'.join('- ' + item for item in findings) or '- None supplied.',
            '{{PDF_SAMPLE}}': pdf['text'] or '[no PDF text sample]',
            '{{MARKDOWN_EXCERPT}}': md_text[:AI_MD_EXCERPT_CHARS],
        }
        prompt = template
        for label, value in replacements.items():
            prompt = prompt.replace(label, str(value))
        if len(prompt) > 14000:
            prompt = prompt[:13990] + '\n[truncated]'
        result = route_free_completion(prompt, self.secrets_snapshot(), AI_REVIEW_SYSTEM, preferred=model)
        output = dict(book_id=book_id, title=book['title'], status=result['status'], provider=result['provider'],
                      model_used=result['model_used'], cost_verified='free_only', reviewed_at=now(),
                      page_count=pages, sheet_markers=len(sheets), figures=figures, findings=findings[:40],
                      scores=None, total_score=None, verdict=None, summary='', mistakes=[], question_notes={},
                      reason=result.get('reason') or '')
        if result['status'] != 'ok':
            return output
        scores, summary, mistakes, notes = parse_review(result['text'])
        if scores is None:
            output.update(status='error', reason='The free model reply was not valid review JSON; nothing was saved.')
            return output
        total = round(sum(scores.values()) / len(scores))
        if min(scores.values()) < 50:
            verdict = 'RECHECK'
        elif total >= 85:
            verdict = 'READY'
        elif total >= 70:
            verdict = 'NEEDS_REVIEW'
        else:
            verdict = 'RECHECK'
        output.update(scores=scores, total_score=total, summary=summary, mistakes=mistakes,
                      question_notes=notes, verdict=verdict)
        return output

    def ai_review_models(self):
        from free_model_router import free_model_options
        return free_model_options(self.secrets_snapshot())

    def ai_apply(self, book_id, approved_fixes):
        """Copy the MD and append only user-approved corrections. book.md is never modified."""
        if not isinstance(book_id, str) or not book_id:
            raise ValueError('book_id is required')
        if not isinstance(approved_fixes, list) or not approved_fixes:
            raise ValueError('approved_fixes must be a non-empty list')
        if len(approved_fixes) > 200:
            raise ValueError('Too many corrections in one request')
        fixes = []
        for item in approved_fixes:
            if not isinstance(item, dict):
                raise ValueError('Each correction must be an object')
            text = str(item.get('suggested_fix') or item.get('fix') or '').strip()
            if not text:
                continue
            try:
                page = max(0, min(99999, int(item.get('page'))))
            except (TypeError, ValueError):
                page = 0
            fixes.append(dict(page=page, text=' '.join(text.split())[:2000]))
        if not fixes:
            raise ValueError('No correction text was supplied')
        md_path = self._check_md(book_id)
        if md_path.stat().st_size > AI_MD_REVIEW_MAX_BYTES:
            raise ValueError('Markdown is too large to copy safely')
        text = md_path.read_text(encoding='utf-8', errors='replace')
        headings = list(SHEET_MARKER.finditer(text))
        by_page = {int(match.group(1)) for match in headings}
        pieces = []
        applied = 0
        cursor = 0
        for index, match in enumerate(headings):
            page = int(match.group(1))
            section_end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
            pieces.append(text[cursor:section_end])
            cursor = section_end
            for fix in [item for item in fixes if item['page'] == page]:
                pieces.append('> [USER_APPROVED_AI_CORRECTION] page ' + str(page) + ': ' + fix['text'] + '\n\n')
                applied += 1
        pieces.append(text[cursor:])
        new_text = ''.join(pieces)
        unmatched = [item for item in fixes if item['page'] not in by_page]
        if unmatched:
            new_text = new_text.rstrip('\n') + '\n\n#### User-approved AI corrections\n\n'
            for fix in unmatched:
                new_text += '> [USER_APPROVED_AI_CORRECTION] page ' + str(fix['page']) + ': ' + fix['text'] + '\n'
                applied += 1
        target = md_path.with_name(md_path.stem + '.reviewed.md')
        if target.exists():
            target = md_path.with_name(md_path.stem + '.reviewed-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '.md')
        temp = target.with_name(target.name + '.tmp')
        temp.write_text(new_text, encoding='utf-8')
        os.replace(temp, target)
        return dict(book_id=book_id, applied=applied, skipped=len(fixes) - applied, reviewed_path=str(target),
                    original_path=str(md_path), tag='[USER_APPROVED_AI_CORRECTION]', bytes=target.stat().st_size)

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

        def do_GET(self):
            if not self.auth():
                return
            url = urlparse(self.path)
            if url.path == '/':
                body = (HERE / 'index.html').read_text(encoding='utf-8').replace('__CSRF_TOKEN__', csrf)
                return self.output(200, body.encode(), 'text/html; charset=utf-8')
            if url.path == '/api/state':
                return self.output(200, store.snapshot())
            if url.path == '/api/jobs':
                return self.output(200, store.jobs_snapshot())
            if url.path == '/api/tools':
                return self.output(200, capabilities() | {'password_protected': bool(password), 'offline': True})
            if url.path == '/api/ide/targets':
                return self.output(200, ide_bridge.list_targets())
            if url.path == '/api/ai-review/models':
                return self.output(200, store.ai_review_models())
            if url.path == '/api/step1/state':
                try:
                    return self.output(200, store.step1().state())
                except Exception as e:
                    return self.output(500, {'error': str(e)})
            if url.path == '/api/step1/node':
                args = parse_qs(url.query)
                try:
                    return self.output(200, store.step1().node(args.get('id', [''])[0]))
                except KeyError as e:
                    return self.output(404, {'error': str(e)})
                except Exception as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/step1/export/file':
                args = parse_qs(url.query)
                try:
                    path = store.step1().packet_file(args.get('name', [''])[0])
                except ValueError as e:
                    return self.output(404, {'error': str(e)})
                mime = 'application/json; charset=utf-8' if path.suffix == '.json' else 'text/markdown; charset=utf-8'
                return self.output(200, path.read_bytes(), mime, path.name if args.get('download') == ['1'] else None)
            if url.path == '/api/step1/export':
                try:
                    return self.output(200, store.step1().export())
                except Exception as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/step2/state':
                args = parse_qs(url.query)
                try:
                    return self.output(200, step2_service.get_state(args.get('book_id', [''])[0]))
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/vault/status':
                return self.output(200, store.vault_status())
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
                if length <= 0:
                    raise ValueError('Invalid request size')
                if length >= 64000:
                    return self.output(413, {'error': 'Request body too large'})
                data = json.loads(self.rfile.read(length))
                if not isinstance(data, dict):
                    raise ValueError('Expected object')
                if self.path == '/api/scan':
                    return self.output(200, store.scan())
                if self.path == '/api/check-images':
                    return self.output(200, store.check_images(data.get('book_id')))
                if self.path == '/api/start':
                    job = store.start(data.get('book_id'), data.get('action'), data.get('engine', 'auto'), data.get('language', 'eng'), data.get('workers', 2), data.get('priority', 0), data.get('timeout_seconds', 5400))
                    return self.output(202, {'job_id': job})
                if self.path == '/api/batch-start':
                    result = store.batch_start(data.get('book_ids'), data.get('action', 'convert'), data.get('engine', 'auto'), data.get('language', 'eng'), data.get('workers', 2))
                    return self.output(202, result)
                if self.path == '/api/retry':
                    job = store.retry(data.get('book_id'), data.get('priority', 100))
                    return self.output(202, {'job_id': job})
                if self.path == '/api/retry-all':
                    result = store.retry_all(data.get('book_ids'), data.get('priority', 50))
                    return self.output(202, result)
                if self.path == '/api/ai-diff-check':
                    return self.output(200, store.ai_diff_check(data.get('book_id')))
                if self.path == '/api/step1/build':
                    try:
                        include_ai = data.get('include_ai', False)
                        if not isinstance(include_ai, bool):
                            raise ValueError('include_ai must be true or false')
                        result = store.step1().build(data.get('book_id') or None, include_ai, data.get('model') or None)
                        return self.output(200, result)
                    except Exception as e:
                        if e.__class__.__name__ == 'Step1Busy':
                            return self.output(409, {'error': str(e)})
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/ai-draft':
                    try:
                        model = data.get('model') or None
                        return self.output(200, store.step1().build(data.get('book_id') or None, True, model))
                    except Exception as e:
                        if e.__class__.__name__ == 'Step1Busy':
                            return self.output(409, {'error': str(e)})
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/ide/dispatch':
                    try:
                        return self.output(200, ide_bridge.dispatch(store, data))
                    except Exception as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/export':
                    try:
                        return self.output(200, store.step1().export())
                    except Exception as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/build':
                    try:
                        build_id = step2_service.start_build(data.get('book_id') or None)
                        return self.output(202, {'build_id': build_id})
                    except BusyError as e:
                        return self.output(409, {'error': str(e)})
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/ai-place':
                    try:
                        proposal = step2_service.run_ai_map(data.get('book_id') or None, data.get('lane') or '', data.get('prompt_text') or '')
                        return self.output(200, proposal)
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/export':
                    try:
                        packet = step2_service.export_station(data.get('book_id') or None)
                        return self.output(200, packet, 'application/octet-stream', 'station-packet.json')
                    except BusyError as e:
                        return self.output(409, {'error': str(e)})
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/ai-review':
                    return self.output(200, store.ai_review(data.get('book_id'), data.get('model') or None))
                if self.path == '/api/ai-review/apply':
                    return self.output(200, store.ai_apply(data.get('book_id'), data.get('approved_fixes')))
                if self.path == '/api/vault/unlock':
                    return self.output(200, store.vault_unlock(data.get('passphrase')))
                if self.path == '/api/vault/lock':
                    return self.output(200, store.vault_lock())
                if self.path == '/api/queue-size':
                    return self.output(200, store.set_queue_size(data.get('size')))
                if self.path == '/api/settings':
                    return self.output(200, store.set_queue_size(data.get('max_book_workers')))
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
                return self.output(404, {'error': 'Not found'})
            except RateLimited as e:
                return self.output(429, {'error': str(e), 'retry_after_seconds': 60})
            except (ValueError, OSError, TypeError) as e:
                return self.output(400, {'error': str(e)})
    return Handler


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8090)
    parser.add_argument('--source-root', action='append', default=[])
    parser.add_argument('--storage', default=str(PROJECT / 'runtime' / 'step0'))
    parser.add_argument('--book-workers', type=int, default=None, help='Optional startup cap (1-10); the in-app default is 2 and values outside 1-10 are clamped.')
    args = parser.parse_args()
    if args.book_workers is not None and not 1 <= args.book_workers <= 10:
        print('Requested --book-workers ' + str(args.book_workers) + ' is outside the supported 1-10 range; clamping to ' + str(max(1, min(10, args.book_workers))) + '.', flush=True)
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
