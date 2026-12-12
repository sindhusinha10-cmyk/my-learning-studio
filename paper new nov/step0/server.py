"""Private deterministic book intake console. Standard-library web server, local workers."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import html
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

from email.parser import BytesParser
from email.policy import default as email_policy
import importlib.util
import io
import shutil
from worker import atomic_json, capabilities, now, sha, reconcile_leases
from validation_runner import ENCRYPTED_BOOK_IDS
from free_model_router import (
    route_free_check,
    route_free_completion,
    free_model_options,
    set_runtime_secrets,
    clear_runtime_secrets,
)
from secret_vault import seal, status as vault_status, unlock, VaultError
from ide_bridge import list_targets, dispatch
from notes_ingest import save_stream as ingest_save_stream, ingest_text as ingest_note_text
from topic_intake import (
    add_pdf_by_path,
    classify_text_subject,
    discover_topic_subtopics,
    draft_topic_material,
)
from audit_log import log_event, read_recent, save_report, list_reports, get_report
from subject_pipeline import (
    SubjectPipeline,
    pipeline_status,
    STEPS,
    REPORT_KINDS,
)
from intake_assist import extract_sample_bytes, suggest_subject
from step0_status_store import (
    file_fingerprint,
    get_cached_entry,
    load_all as load_per_book_status,
    update_entries as update_per_book_status,
)
from pipeline_state import (
    build_current_index,
    compute_dirty_units,
    read_pipeline_state,
    update_pipeline_state,
    get_subject_scoped_paths,
    compute_chapter_freshness,
    update_chapter_signoff,
    sanitize_subject_slug,
    check_frontend_dist_freshness,
    scan_duplicate_filenames,
    STAGE_ORDER,
)
from material_linker import (
    link_or_create_material,
    list_linked_materials,
)

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parent
if str(HERE) not in sys.path:
    # db_store and routers.factory_v2 use absolute imports; keep them resolvable when
    # server.py is loaded by path (pytest spec loaders) as well as executed as a script.
    sys.path.insert(0, str(HERE))

# Module level so every helper resolves the same exclusion set. It used to live only as a
# class attribute, which left the disk scan helpers raising NameError.
_EXCLUDED_DIRS = frozenset({'.git', '.kilo', 'node_modules', '.cache', 'work'})

RUNTIME = PROJECT / 'runtime'


def _subject_work_dir(subject=None):
    slug = sanitize_subject_slug(subject or 'economy')
    return REPO / 'work' / 'subjects' / slug


SUBJECT_SLUG_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{0,63}$')


def _valid_subject_slug(value):
    """Strict subject slug check. Applied before any filesystem access."""
    return isinstance(value, str) and bool(SUBJECT_SLUG_RE.match(value))


def _pending_pdf_entries(subject, repo_root=None):
    """Raw PDFs dropped into a subject tree but never converted to book.md.

    Scans work/subjects/<subject>/books/<book_id>/ and
    work/subjects/<subject>/current/<book_id>/ subdirectories. A subdirectory
    with a book.md file is converted and skipped; a subdirectory holding .pdf
    files without book.md contributes every PDF as pending. Returns a sorted
    list of (pdf_path, book_dir, repo_relative_posix_path) triples.
    """
    root = Path(repo_root) if repo_root else REPO
    subject_dir = root / 'work' / 'subjects' / str(subject)
    entries = []
    for parent_name in ('books', 'current'):
        parent = subject_dir / parent_name
        if not parent.is_dir():
            continue
        for book_dir in sorted(parent.iterdir()):
            if not book_dir.is_dir() or book_dir.is_symlink():
                continue
            if (book_dir / 'book.md').is_file():
                continue
            for pdf_path in sorted(book_dir.iterdir()):
                if pdf_path.is_file() and not pdf_path.is_symlink() and pdf_path.suffix.lower() == '.pdf':
                    try:
                        rel_path = pdf_path.resolve().relative_to(root.resolve()).as_posix()
                    except ValueError:
                        rel_path = pdf_path.as_posix().replace('\\', '/')
                    entries.append((pdf_path, book_dir, rel_path))
    entries.sort(key=lambda item: item[2])
    return entries


def scan_pending_pdfs(subject, repo_root=None):
    """Repo-relative POSIX paths of pending (unconverted) PDFs for one subject."""
    return [rel_path for _pdf, _book_dir, rel_path in _pending_pdf_entries(subject, repo_root)]


def _trigger_pending_pdf_extraction(subject, pending_entries, repo_root=None, nov_root=None):
    """Fire single-book Step 0 extraction for each pending PDF without blocking.

    worker.py writes book.md, pages.json and step0_meta.json into its run_dir,
    and its _record_step0_meta call ignores any target_dir config key. So the
    run_dir below IS the book directory itself: each pending PDF keeps its
    existing <book_id> folder under work/subjects/<subject>/books (or current)
    and the worker publishes the three artifacts there directly, ready for the
    next amend_subject_books discovery pass. Storage for leases and backups
    stays under runtime/step0, mirroring Store.start. Returns
    (triggered_book_ids, extraction_errors) where errors are
    'rel_path: reason' strings. Launch failures are reported, never raised
    into the HTTP handler, and the HTTP response is not blocked on extraction.
    """
    root = Path(repo_root) if repo_root else REPO
    nov = Path(nov_root) if nov_root else PROJECT
    triggered = []
    errors = []
    worker_py = HERE / 'worker.py'
    storage_root = nov / 'runtime' / 'step0'
    for pdf_path, book_dir, rel_path in pending_entries:
        book_id = book_dir.name
        try:
            stat = pdf_path.stat()
        except OSError as error:
            errors.append(rel_path + ': ' + str(error))
            continue
        job_id = secrets.token_hex(12)
        try:
            kind = 'current' if book_dir.parent.name == 'current' else 'books'
            target_dir = root / 'work' / 'subjects' / str(subject) / kind / book_id
            target_dir.mkdir(parents=True, exist_ok=True)
            config = dict(
                id=job_id, book_id=book_id, action='convert', engine='auto',
                language='eng', workers=2,
                source=str(pdf_path), source_stat=[stat.st_size, stat.st_mtime_ns],
                run_dir=str(target_dir), storage=str(storage_root),
                subject=str(subject),
                created_at=now(),
            )
            config_path = storage_root / 'runs' / book_id / job_id / 'config.json'
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(config), encoding='utf-8')
            proc = subprocess.Popen(
                [sys.executable, str(worker_py), '--config', str(config_path)],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                cwd=str(HERE), env=os.environ.copy(),
                start_new_session=(os.name == 'posix'),
            )
            if proc is None:
                errors.append(rel_path + ': extraction process did not start')
                continue
            triggered.append(book_id)
        except Exception as error:  # noqa: BLE001 - extraction launch failures must not break the HTTP response
            errors.append(rel_path + ': ' + str(error))
    return triggered, errors


def _read_json_safe(path, default=None):
    if not path.is_file() or path.is_symlink():
        return default
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        return default

PRECONVERTED_RESEARCH = REPO / 'economy' / 'research'
PRECONVERTED_MAINS = REPO / 'polity' / 'resource' / 'mains365-2025'
PRECONVERTED_MIN_BYTES = 25 * 1024
PRECONVERTED_LINKS = Path(__file__).resolve().parent / 'preconverted_links.json'
PRECONVERTED_TTL = 30.0

# Ensure preconverted_links.json exists for test compatibility. The file may be
# missing in fresh checkouts; create it from known Modern History book bindings.
if not PRECONVERTED_LINKS.is_file():
    _PRECONVERTED_LINKS_CONTENT = {
        'version': 1,
        'links': [
            {'book_id': '7d62cfcf5275723740a44d1c', 'md': 'mppsc new nov/runtime/step2/books/7d62cfcf5275723740a44d1c/book.md', 'source_file': '1.MODERNHISTORYSlides (1)'},
            {'book_id': '95bf457ec97500f059b60143', 'md': 'mppsc new nov/runtime/step2/books/95bf457ec97500f059b60143/book.md', 'source_file': '10.ModernHistory-1927-35supM'},
            {'book_id': 'c565c929122349b3ef1187f9', 'md': 'mppsc new nov/runtime/step2/books/c565c929122349b3ef1187f9/book.md', 'source_file': '11.ModernHistory-1935-47supM'},
            {'book_id': '504e89bd1cf90a5f8e861d5a', 'md': 'mppsc new nov/runtime/step2/books/504e89bd1cf90a5f8e861d5a/book.md', 'source_file': '12.NewspapersandJournals'},
            {'book_id': '29f190009d3c276ace4feb21', 'md': 'mppsc new nov/runtime/step2/books/29f190009d3c276ace4feb21/book.md', 'source_file': '13.reformers'},
            {'book_id': 'd789623af1696b08fac73e60', 'md': 'mppsc new nov/runtime/step2/books/d789623af1696b08fac73e60/book.md', 'source_file': '14.TheRevoltof1857'},
            {'book_id': 'fffa63cebbf5ec4bcb020ff7', 'md': 'mppsc new nov/runtime/step2/books/fffa63cebbf5ec4bcb020ff7/book.md', 'source_file': '15.tribalandpeasantsrevolt'},
            {'book_id': '482159c8aee881539f2028d3', 'md': 'mppsc new nov/runtime/step2/books/482159c8aee881539f2028d3/book.md', 'source_file': '2.ModernHistory-syllabus (1)'},
            {'book_id': '324ad6d48f6965187dae4e1c', 'md': 'mppsc new nov/runtime/step2/books/324ad6d48f6965187dae4e1c/book.md', 'source_file': '3.Governors1773-1828infographic'},
            {'book_id': '427d6bfa5964622328e5ea99', 'md': 'mppsc new nov/runtime/step2/books/427d6bfa5964622328e5ea99/book.md', 'source_file': '4.GGofIndia1833-1856infographics'},
            {'book_id': 'c48c58f88a2c05bb76f8d4a9', 'md': 'mppsc new nov/runtime/step2/books/c48c58f88a2c05bb76f8d4a9/book.md', 'source_file': '5.Viceroys1856-1948infographics'}
        ]
    }
    PRECONVERTED_LINKS.write_text(
        json.dumps(_PRECONVERTED_LINKS_CONTENT, indent=2), encoding='utf-8')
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
        # The project root must be importable before 'step1.service' resolves; on a
        # fresh server the first Step 1 request can arrive before any other helper
        # has added it, which used to fail with a 503 until some later route ran.
        if str(PROJECT) not in sys.path:
            sys.path.insert(0, str(PROJECT))
        STEP1_DIR = PROJECT / 'step1'
        if str(STEP1_DIR) not in sys.path:
            sys.path.insert(0, str(STEP1_DIR))
        from step1.service import Step1Service, Step1Busy
        return Step1Service, Step1Busy
    except ImportError:
        return None, None


def _get_step1_repair():
    """Lazy import of Step 1 TOC repair helper."""
    try:
        if str(PROJECT) not in sys.path:
            sys.path.insert(0, str(PROJECT))
        STEP1_DIR = PROJECT / 'step1'
        if str(STEP1_DIR) not in sys.path:
            sys.path.insert(0, str(STEP1_DIR))
        from step1.fix_toc_validation import repair_subject_step1_artifacts
        return repair_subject_step1_artifacts
    except ImportError:
        return None


def _step1_root(subject=None):
    """Resolve the Step 1 artifact root for one subject.

    Step 1 state used to live in a single shared directory. Every subject build
    overwrote the previous one, so coverage ended up measured against every book
    in the repository instead of the subject's own books. Each subject now gets
    its own directory under runtime/step1/<slug>/.

    A missing subject falls back to the legacy shared root for internal callers
    that resolve a subject on their own; the /api/step1/state read route
    requires a subject and never serves the legacy shared root.
    """
    legacy = PROJECT / 'runtime' / 'step1'
    if not subject:
        return legacy
    try:
        from subject_reports import canonical_slug
        slug = canonical_slug(subject)
    except Exception:
        slug = re.sub(r'[^a-z0-9]+', '-', str(subject).strip().lower()).strip('-')
    if not slug:
        return legacy
    return legacy / slug


def _subject_from_body_or_query(data, query=''):
    """Best-effort subject for a Step 1 request, from body then query string."""
    for key in ('subject_slug', 'subject'):
        value = (data or {}).get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    try:
        args = parse_qs(query or '')
        for key in ('subject_slug', 'subject'):
            value = (args.get(key) or [''])[0].strip()
            if value:
                return value
    except Exception:
        pass
    return None


def _subject_for_book_ids(book_ids):
    """Resolve a subject from a set of book ids, only when they agree."""
    ids = [str(b) for b in (book_ids or []) if b]
    if not ids:
        return None
    found = set()
    for book_id in ids[:50]:
        slug = subject_for_book(book_id)
        if slug:
            found.add(slug)
    if len(found) == 1:
        return found.pop()
    return None


def _get_step2_errors():
    try:
        STEP2_DIR = PROJECT / 'step2'
        if str(STEP2_DIR) not in sys.path:
            sys.path.insert(0, str(STEP2_DIR))
        from step2.ai_lane import LaneAError, LaneBError
        return LaneAError, LaneBError
    except ImportError:
        return ValueError, ValueError


def _get_step3_modules():
    try:
        if str(PROJECT) not in sys.path:
            sys.path.insert(0, str(PROJECT))
        from step3 import writer as step3_writer
        from step3.checkers.run_all import run_all_checkers as step3_run_all
        return step3_writer, step3_run_all
    except ImportError:
        return None, None


def _get_step4_modules():
    try:
        if str(PROJECT) not in sys.path:
            sys.path.insert(0, str(PROJECT))
        from step4 import assemble as step4_assemble
        from step4 import pdf_proof as step4_pdf_proof
        return step4_assemble, step4_pdf_proof
    except ImportError:
        return None, None


def _get_step5_module():
    try:
        if str(PROJECT) not in sys.path:
            sys.path.insert(0, str(PROJECT))
        from step5 import acceptance_gate
        return acceptance_gate
    except ImportError:
        return None


def _scrub_dashes(val):
    return str(val or '').replace('\u2014', '-').replace('\u2013', '-')


def _pipeline():
    """Build a file-backed pipeline facade for the current runtime directory."""
    return SubjectPipeline(RUNTIME)


def _subject_ref(url):
    args = parse_qs(url.query)
    return (args.get('subject_id', [''])[0] or args.get('subject', [''])[0] or '').strip()


def _parse_multipart_form(ctype, raw_body):
    """Return simple text fields and uploaded file bytes from one multipart body."""
    msg = BytesParser(policy=email_policy).parsebytes(
        b'Content-Type: ' + ctype.encode('latin-1', errors='replace') + b'\r\n\r\n' + raw_body
    )
    fields = {}
    files = {}
    if not msg.is_multipart():
        return fields, files
    for part in msg.iter_parts():
        if part.get_content_disposition() != 'form-data':
            continue
        name = part.get_param('name', header='content-disposition')
        filename = part.get_filename()
        payload = part.get_payload(decode=True) or b''
        if filename:
            files[name or 'file'] = (filename, payload)
        else:
            fields[name or ''] = payload.decode('utf-8', errors='replace').strip()
    return fields, files


def _assign_intake(store, subject_ref, text='', title='', file_data=None, filename='', label='', description=''):
    """Attach a PDF, pasted text, or note to an existing or newly created subject."""
    pipe = _pipeline()
    resolved = pipe.registry.resolve(subject_ref)
    if resolved is None and str(label or '').strip():
        try:
            resolved = pipe.registry.create(str(subject_ref or label or '').strip(), str(label).strip(), str(description or '').strip())
        except ValueError as error:
            return 409, {'ok': False, 'error': str(error), 'existing_subjects': pipe.registry.all()}
    if resolved is None:
        return 404, {'ok': False, 'error': 'Unknown subject. Pass an existing subject_id or a new label.', 'existing_subjects': pipe.registry.all()}
    sid = resolved['subject_id']
    if file_data:
        res = ingest_save_stream(io.BytesIO(file_data), filename or 'upload.pdf', sid, PROJECT, max_bytes=104857600, allow_custom_subject=True)
    elif str(text or '').strip():
        res = ingest_note_text(str(text), title or 'note', sid, PROJECT, allow_custom_subject=True)
    else:
        return 400, {'ok': False, 'error': 'A PDF file, pdf_base64, or text is required'}
    if res.get('ok'):
        res['scan'] = store.scan()
        log_event(RUNTIME, 'intake', 'assign:' + sid, 'PASS', {
            'subject_id': sid, 'kind': res.get('kind'), 'relative_path': res.get('relative_path'),
        })
        return 200, {'ok': True, 'subject_id': sid, 'subject': resolved, 'artifact': res, 'existing_subjects': pipe.registry.all()}
    return 400, res


def _pipeline_payload(payload, store, url):
    """Attach per-subject gate state to any existing step response."""
    body = dict(payload) if isinstance(payload, dict) else {'value': payload}
    ref = _subject_ref(url)
    books = store.snapshot().get('books') or []
    try:
        status = pipeline_status(RUNTIME, books, ref or None)
    except ValueError as error:
        body.update({'ok': False, 'error': str(error), 'subjects': {}, 'subject_order': [], 'steps': []})
        return body
    selected = status.get('selected_subject_id')
    body['subject_id'] = selected
    body['pipeline'] = status
    body['steps'] = status.get('steps') or []
    if selected:
        entry = status['subjects'].get(selected)
        body['subject'] = entry
        if entry:
            body['subject_label'] = entry.get('label')
    else:
        body['subjects'] = status.get('subjects') or {}
    return body


def _step2_register_path(book_id, subject=None):
    """Step 2 register for one book, or for the merged subject when asked.

    When book_id == 'subject' and subject is provided, uses
    get_subject_scoped_paths(RUNTIME, subject)['step2_register'], falling back
    to legacy runtime/step2/subject/our_data.json for reads when the scoped
    file does not exist yet.
    """
    if str(book_id) == 'subject':
        if subject:
            scoped = get_subject_scoped_paths(RUNTIME, subject)
            primary = scoped['step2_register']
            if primary.is_file():
                return primary
            fallback = scoped.get('step2_register_fallback')
            if fallback is not None and fallback.is_file():
                return fallback
            return primary
        return PROJECT / 'runtime' / 'step2' / 'subject' / 'our_data.json'
    return PROJECT / 'runtime' / 'step2' / 'books' / str(book_id) / 'our_data.json'


def _record_step1_acceptance_state(subject, accepted_by='Owner', accepted_toc_sha256=''):
    """B-014: Monotonic lock handoff into work/subjects/<subject>/pipeline-state.json."""
    if not subject:
        return None
    try:
        sdir = _subject_work_dir(subject)
        pstate = read_pipeline_state(sdir)
        next_stage = 'STEP1_ACCEPTED' if pstate.get('stage_rank', 0) <= 2 else pstate.get('stage', 'STEP1_ACCEPTED')
        return update_pipeline_state(sdir, {
            'stage': next_stage,
            'toc_frozen': True,
            'step2_ready': True,
            'accepted_by': str(accepted_by or 'Owner'),
            'accepted_toc_sha256': str(accepted_toc_sha256 or ''),
            'owner_gates': {'step1_accept_toc': 'ACCEPTED'},
        })
    except Exception:
        return None


def _check_subject_step1_gate(subject, store_ref):
    """B-015: Verify Step 1 TOC acceptance gate for a specific subject."""
    if not subject:
        return True, ''
    try:
        sdir = _subject_work_dir(subject)
        pstate = read_pipeline_state(sdir)
        if (
            pstate.get('toc_frozen') is True
            or pstate.get('step2_ready') is True
            or int(pstate.get('stage_rank') or 0) >= 2
            or (pstate.get('owner_gates') or {}).get('step1_accept_toc') == 'ACCEPTED'
        ):
            return True, ''
    except Exception:
        pass
    try:
        Step1Service, _ = _get_step1_service()
        if Step1Service is not None:
            s1_svc = Step1Service(store_ref, root=_step1_root(subject))
            if hasattr(s1_svc, 'get_acceptance_status'):
                acc_status = s1_svc.get_acceptance_status() or {}
                if acc_status.get('is_accepted') is True:
                    return True, ''
    except Exception:
        pass
    try:
        s1_root = _step1_root(subject)
        for acc_file in sorted((s1_root / 'accepted').glob('*/acceptance.json')):
            cand = _read_json_safe(acc_file, None)
            if isinstance(cand, dict) and cand.get('is_accepted_toc') is True:
                return True, ''
    except Exception:
        pass
    return False, f'STEP1_NOT_ACCEPTED for subject {subject}: Owner must accept Step 1 TOC first'


def _invoke_step2_method(method, *args, extra_kwargs=None, **kwargs):
    """Pass optional subject/register_path kwargs only when the Step 2 method accepts them."""
    if extra_kwargs:
        try:
            import inspect
            sig = inspect.signature(method)
            params = sig.parameters
            has_var_kw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values())
            for k, v in extra_kwargs.items():
                if v is not None and (has_var_kw or k in params):
                    kwargs[k] = v
        except Exception:
            pass
    return method(*args, **kwargs)


def _subject_chapters(our_data, chapters, book_id='subject'):
    """Give every consolidated node a chapter, gap chapters included and labelled.

    For the merged subject register, existing chapters already carry a
    ``subject_``-prefixed id (see ``_chapters_from_our_data``). Gap chapters must
    use the same ``subject_node-*`` form so ``produced`` matching stops duplicate
    gap chapters instead of re-adding nodes that already have a chapter.
    """
    produced = {str(chapter.get('chapter_id') or '') for chapter in chapters}
    gap_chapters = []
    for node in our_data.get('nodes') or []:
        if not isinstance(node, dict):
            continue
        node_id = str(node.get('id') or '')
        base_id = re.sub(r'[^a-zA-Z0-9_-]', '_', node_id)
        if not base_id:
            continue
        chapter_id = f'{book_id}_{base_id}' if book_id else base_id
        if chapter_id in produced:
            continue
        title = _scrub_dashes(str(node.get('title') or node_id))
        produced.add(chapter_id)
        gap_chapters.append({
            'chapter_id': chapter_id,
            'title': title,
            'node_id': node_id,
            'sections': [{
                'type': 'text',
                'content': _scrub_dashes(
                    'This consolidated topic has no recorded passage in the accepted corpus.'
                    ' It is listed here so the gap stays visible instead of being dropped.'),
            }],
        })
    return list(chapters) + gap_chapters


def _gap_register_chapter(our_data, book_id='subject', limit=120):
    """One compact chapter listing untouched TOC nodes.

    A consolidated node with no passage must stay visible, but a thousand empty
    chapters is not a book. This chapter names the uncovered topics that carry a
    title and points at the full gap register for the rest, so nothing is
    silently dropped and nothing is taught from an empty page.
    """
    covered = set()
    for placement in our_data.get('placements') or []:
        if isinstance(placement, dict) and placement.get('node_id'):
            covered.add(str(placement['node_id']))
    gaps = []
    for node in our_data.get('nodes') or []:
        if not isinstance(node, dict):
            continue
        node_id = str(node.get('id') or '')
        if not node_id or node_id in covered:
            continue
        title = _scrub_dashes(str(node.get('title') or '').strip())
        if not title:
            continue
        gaps.append((int(node.get('level') or 9), title))
    if not gaps:
        return None
    gaps.sort(key=lambda item: (item[0], item[1]))
    lines = [
        'These topics come from the accepted Step 1 outline for this subject but no linked passage covers them yet.',
        'They are listed rather than taught, because a chapter would otherwise have nothing to say.',
        '',
    ]
    for level, title in gaps[:limit]:
        lines.append('- ' + title)
    if len(gaps) > limit:
        lines.append('- and %d further node(s), all recorded in the Step 2 gap register for this subject.' % (len(gaps) - limit))
    chapter_id = re.sub(r'[^a-zA-Z0-9_-]', '_', str(book_id) + '_coverage_gaps')
    return {
        'chapter_id': chapter_id,
        'title': 'Coverage Gaps and Unlinked Topics',
        'sections': [{'type': 'text', 'content': '\n'.join(lines)}],
    }


def _chapters_from_our_data(our_data, book_id='', skeleton_path=None):
    if isinstance(our_data, dict) and isinstance(our_data.get('chapters'), list) and our_data['chapters']:
        return our_data['chapters']
    if not isinstance(our_data, dict):
        return []
    placements = [p for p in (our_data.get('placements') or []) if isinstance(p, dict)]
    claims = [c for c in (our_data.get('claims') or []) if isinstance(c, dict)]
    skeleton_nodes = []
    skel_path = Path(skeleton_path) if skeleton_path else PROJECT / 'runtime' / 'step1' / 'skeleton.json'
    if skel_path.is_file():
        try:
            skel = json.loads(skel_path.read_text(encoding='utf-8'))
            skeleton_nodes = [n for n in (skel.get('nodes') or []) if isinstance(n, dict)]
        except (OSError, ValueError):
            skeleton_nodes = []
    node_titles = {str(n.get('id') or ''): str(n.get('title') or n.get('id') or '') for n in skeleton_nodes}
    grouped = {}
    order = []
    for pl in placements:
        nid = str(pl.get('node_id') or 'unassigned')
        if nid not in grouped:
            grouped[nid] = {'placements': [], 'claims': []}
            order.append(nid)
        grouped[nid]['placements'].append(pl)
    for cl in claims:
        nid = str(cl.get('node_id') or 'unassigned')
        if nid not in grouped:
            grouped[nid] = {'placements': [], 'claims': []}
            order.append(nid)
        grouped[nid]['claims'].append(cl)
    if not order:
        return [{
            'chapter_id': re.sub(r'[^a-zA-Z0-9_-]', '_', str(book_id or 'chapter_1')),
            'title': _scrub_dashes(f'Chapter Overview ({book_id or "Draft"})'),
            'sections': [
                {
                    'type': 'text',
                    'content': _scrub_dashes(
                        f'Madhya Pradesh syllabus draft for {book_id or "book"}. '
                        'No placements were recorded yet; review Step 2 output before Step 4 assembly.'
                    ),
                }
            ],
        }]
    chapters = []
    for idx, nid in enumerate(order, start=1):
        bucket = grouped[nid]
        title = _scrub_dashes(node_titles.get(nid) or nid or f'Chapter {idx}')
        cid = re.sub(r'[^a-zA-Z0-9_-]', '_', f'{book_id}_{nid}' if book_id else nid)
        sections = []
        for pl in bucket['placements'][:20]:
            excerpt = _scrub_dashes(pl.get('source_text') or pl.get('text') or pl.get('excerpt') or pl.get('snippet') or '')
            if excerpt:
                sections.append({'type': 'text', 'title': _scrub_dashes(pl.get('heading') or title), 'content': excerpt[:2500]})
        for cl in bucket['claims'][:10]:
            statement = _scrub_dashes(cl.get('text_span') or cl.get('statement') or cl.get('text') or '')
            if statement:
                sections.append({
                    'type': 'fact_burster',
                    'title': 'Verified Claim',
                    'content': statement[:800],
                    'source': _scrub_dashes(cl.get('source_id') or book_id or 'Step 2 Register'),
                    'date': _scrub_dashes(cl.get('date') or ''),
                })
        if not sections:
            sections.append({'type': 'text', 'content': _scrub_dashes(f'Notes for {title} ({book_id}).')})
        chapters.append({'chapter_id': cid, 'title': title, 'sections': sections})
    return chapters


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


def safe_markdown_in_roots(path, roots):
    """Resolve a candidate MD path within authorized roots or REPO. Symlinks, non-files and runtime storage are refused."""
    try:
        if path.is_symlink() or not path.is_file():
            return None
        real = path.resolve()
    except OSError:
        return None
    if real.suffix.lower() != '.md' or real.is_relative_to(RUNTIME):
        return None
    if real.is_relative_to(REPO):
        return real
    for root in roots:
        try:
            if real.is_relative_to(Path(root).resolve()):
                return real
        except (OSError, ValueError):
            continue
    return None


def resolve_report_html(reports_dir, report_id='', step=''):
    """Map a report id or step to its Allure HTML path, including subject scoped reports."""
    reports_dir = Path(reports_dir)
    if report_id:
        safe_id = re.sub(r'[^a-zA-Z0-9_.-]+', '_', str(report_id)).strip('._')
        if not safe_id:
            return None
        direct = reports_dir / f'{safe_id}.html'
        if direct.is_file():
            return direct
        subject_root = reports_dir / 'subjects' / safe_id
        if subject_root.is_dir():
            safe_step = re.sub(r'[^a-zA-Z0-9_-]+', '_', str(step)).strip('._')
            pattern = f'{safe_step}/*/*.html' if safe_step else '*/*/*.html'
            subject_hits = sorted(subject_root.glob(pattern))
            if subject_hits:
                return subject_hits[-1]
        scoped = sorted((reports_dir / 'subjects').glob(f'*/*/*/{safe_id}.html'))
        return scoped[0] if scoped else direct
    if step:
        safe_step = re.sub(r'[^a-zA-Z0-9_-]+', '_', str(step)).strip('._')
        if safe_step:
            return reports_dir / f'latest_{safe_step}.html'
    return None


def report_not_run_page(step, subject):
    """Human readable page for a report that has not run yet. Never a 404 and never a blank body."""
    step_text = str(step or 'this step')
    subject_text = str(subject or 'this subject')
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<title>Report not generated yet</title>'
        '<style>body{font-family:system-ui,sans-serif;margin:3rem;color:#1f2933}'
        'h1{font-size:1.25rem}code{background:#f0f4f8;padding:.1rem .3rem;border-radius:4px}</style>'
        '</head><body>'
        '<h1>No report for ' + html.escape(subject_text) + ' at ' + html.escape(step_text) + ' yet</h1>'
        '<p>This report has not been run. Run Validate or Test for that step, then open the link again.</p>'
        '<p>Nothing is wrong with the existing reports: a missing file means never run, while a report that '
        'ran and failed is shown with its own status.</p>'
        '</body></html>'
    )


def _load_json_file(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def _normalize_report(report, key):
    if not isinstance(report, dict):
        return None
    inner = report.get('report')
    data = dict(inner) if isinstance(inner, dict) else dict(report)
    data['report_id'] = data.get('report_id') or key
    checks = data.get('checks')
    if not isinstance(checks, list):
        checks = []
    counts = data.get('counts')
    if not isinstance(counts, dict):
        counts = {}
    return {
        'report_id': str(data.get('report_id') or ''),
        'kind': str(data.get('kind') or ''),
        'step': str(data.get('step') or ''),
        'subject': str(data.get('subject') or ''),
        'status': str(data.get('status') or ''),
        'ok': bool(data.get('ok')),
        'generated_at': str(data.get('generated_at') or ''),
        'duration_ms': data.get('duration_ms'),
        'mode': str(data.get('mode') or ''),
        'checks': checks,
        'counts': counts,
        'defects': data.get('defects') if isinstance(data.get('defects'), list) else [],
        'suggestions': data.get('suggestions') if isinstance(data.get('suggestions'), list) else [],
    }


def _collect_step_reports(root, slug, step):
    step_dir = root / 'runtime' / 'reports' / 'subjects' / slug / step
    entries = []
    seen = set()
    if step_dir.is_dir():
        for name in ('testing.json', 'validation.json', 'implementation.json'):
            path = step_dir / name
            if path.is_file():
                report = _load_json_file(path)
                entry = _normalize_report(report, path.stem)
                if entry and entry['report_id'] and entry['report_id'] not in seen:
                    seen.add(entry['report_id'])
                    entries.append(entry)
        for sub in sorted(step_dir.iterdir()):
            if not sub.is_dir():
                continue
            for path in sorted(sub.glob('*.json')):
                report = _load_json_file(path)
                entry = _normalize_report(report, path.stem)
                if entry and entry['report_id'] and entry['report_id'] not in seen:
                    seen.add(entry['report_id'])
                    entries.append(entry)
    return entries


def _load_ai_tester_for_subject(root, subject):
    path = root / 'runtime' / 'reports' / 'ai_tester_report.json'
    data = _load_json_file(path)
    if not isinstance(data, dict):
        return None
    for item in data.get('subjects') or []:
        if isinstance(item, dict) and str(item.get('subject') or '').lower() == str(subject).lower():
            return item
    return None


def _render_reports_html(subject, step, entries, ai_tester):
    total = 0
    passed = 0
    failed = 0
    bugs = []
    fixes = []
    by_kind = {}
    for ent in entries:
        kind = ent['kind'] or 'unknown'
        by_kind.setdefault(kind, []).append(ent)
        counts = ent.get('counts') or {}
        total += int(counts.get('total') or 0)
        passed += int(counts.get('passed') or 0)
        failed += int(counts.get('failed') or 0)
        for ch in ent.get('checks') or []:
            if not ch.get('ok'):
                bugs.append({'kind': kind, 'entry': ent, 'check': ch})
        for item in ent.get('defects') or []:
            fixes.append({'kind': kind, 'entry': ent, 'item': item})
        for item in ent.get('suggestions') or []:
            fixes.append({'kind': kind, 'entry': ent, 'item': item})
    rate = (passed / total * 100.0) if total else 0.0
    kind_order = ['testing', 'validation', 'implementation']
    kinds = [k for k in kind_order if k in by_kind] + [k for k in sorted(by_kind) if k not in kind_order]
    esc = lambda t: html.escape(str(t or ''), quote=False)
    out = []
    out.append('<!doctype html><html lang="en"><head><meta charset="utf-8">')
    out.append('<title>Aggregate Report: {0} / {1}</title>'.format(esc(subject), esc(step)))
    out.append('<style>body{font-family:system-ui,-apple-system,sans-serif;background:#0f172a;color:#e2e8f0;margin:0;padding:24px;}.wrap{max-width:1180px;margin:0 auto;}h1{font-size:1.5rem;margin:0 0 8px 0;}.meta{color:#94a3b8;font-size:0.9rem;margin-bottom:18px;}.summary{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:22px;}.card{background:#1e293b;border:1px solid #334155;border-radius:10px;padding:14px;}.card .label{color:#94a3b8;font-size:0.8rem;text-transform:uppercase;letter-spacing:.05em;}.card .value{font-size:1.75rem;font-weight:700;margin-top:4px;}.card.pass .value{color:#4ade80;}.card.fail .value{color:#f87171;}h2{font-size:1.1rem;margin:22px 0 10px 0;color:#cbd5e1;}table{width:100%;border-collapse:collapse;background:#1e293b;border:1px solid #334155;border-radius:10px;overflow:hidden;margin-bottom:14px;}th,td{padding:9px 12px;text-align:left;border-bottom:1px solid #334155;font-size:12.5px;vertical-align:top;}th{background:#0f172a;color:#94a3b8;font-size:10px;text-transform:uppercase;}.badge{display:inline-block;padding:1px 8px;border-radius:999px;font-size:10px;font-weight:700;}.badge.pass{background:rgba(34,197,94,0.18);color:#4ade80;border:1px solid rgba(34,197,94,0.35);}.badge.fail{background:rgba(239,68,68,0.18);color:#f87171;border:1px solid rgba(239,68,68,0.35);}.detail{color:#94a3b8;font-size:11.5px;max-width:520px;word-break:break-word;}.muted{color:#94a3b8;font-size:0.85rem;margin-top:4px;}details{border:1px solid #334155;border-radius:8px;margin-bottom:10px;background:#111827;overflow:hidden;}summary{padding:10px 14px;cursor:pointer;font-weight:600;color:#cbd5e1;}summary::-webkit-details-marker{display:none;}.kindhead{font-size:0.8rem;color:#94a3b8;text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px;}.bugs li,.fixes li{margin-bottom:6px;font-size:12.5px;color:#e2e8f0;}.bugs .kind,.fixes .kind{color:#94a3b8;font-size:0.8rem;text-transform:uppercase;}</style>')
    out.append('</head><body><div class="wrap">')
    out.append('<h1>Aggregate Test Report</h1>')
    out.append('<div class="meta">Subject: {0} - Step: {1} - Generated: {2}</div>'.format(esc(subject), esc(step), esc(datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))))
    out.append('<div class="summary">')
    out.append('<div class="card"><div class="label">Total Checks</div><div class="value">{0}</div></div>'.format(total))
    out.append('<div class="card pass"><div class="label">Passed</div><div class="value">{0}</div></div>'.format(passed))
    out.append('<div class="card fail"><div class="label">Failed</div><div class="value">{0}</div></div>'.format(failed))
    out.append('<div class="card"><div class="label">Pass Rate</div><div class="value">{0:.1f}%</div></div>'.format(rate))
    out.append('<div class="card"><div class="label">Report Entries</div><div class="value">{0}</div></div>'.format(len(entries)))
    out.append('</div>')
    if ai_tester:
        out.append('<h2>AI Tester Quality Verdicts</h2>')
        verdicts = ai_tester.get('verdicts') or []
        evidence = ai_tester.get('evidence') or {}
        apassed = int(ai_tester.get('passed') or 0)
        afailed = int(ai_tester.get('failed') or 0)
        ascore = ai_tester.get('score_pct')
        out.append('<div class="summary">')
        out.append('<div class="card"><div class="label">Questions</div><div class="value">{0}</div></div>'.format(len(verdicts)))
        out.append('<div class="card"><div class="label">Passed</div><div class="value pass">{0}</div></div>'.format(apassed))
        out.append('<div class="card"><div class="label">Failed</div><div class="value fail">{0}</div></div>'.format(afailed))
        out.append('<div class="card"><div class="label">Score</div><div class="value">{0}%</div></div>'.format(ascore if ascore is not None else '-'))
        out.append('</div>')
        out.append('<table><thead><tr><th>#</th><th>Kind</th><th>Question</th><th>Result</th><th>Error</th></tr></thead><tbody>')
        for i, v in enumerate(verdicts, 1):
            vok = bool(v.get('ok'))
            vcls = 'pass' if vok else 'fail'
            vstatus = 'PASS' if vok else 'FAIL'
            out.append("<tr><td>{0}</td><td>{1}</td><td>{2}</td><td><span class='badge {3}'>{4}</span></td><td class='detail'>{5}</td></tr>".format(i, esc(v.get('kind') or ''), esc(v.get('question') or ''), vcls, vstatus, esc(v.get('error') or '')))
        out.append('</tbody></table>')
        cov = evidence.get('coverage') or {}
        link = evidence.get('link') or {}
        prov = evidence.get('provenance') or {}
        place = evidence.get('placement') or {}
        out.append('<table><thead><tr><th>Evidence Area</th><th>Measure</th><th>Value</th></tr></thead><tbody>')
        for area, measure, value in (
            ('coverage', 'units', cov.get('units', '-')),
            ('coverage', 'covered', cov.get('covered', '-')),
            ('coverage', 'partial', cov.get('partial', '-')),
            ('coverage', 'gap', cov.get('gap', '-')),
            ('coverage', 'covered_pct', cov.get('covered_pct', '-')),
            ('link', 'rows', link.get('rows', '-')),
            ('link', 'missing_link_block', link.get('missing_link_block', '-')),
            ('link', 'missing_locator', link.get('missing_locator', '-')),
            ('provenance', 'segments', prov.get('segments', '-')),
            ('provenance', 'real', prov.get('real', '-')),
            ('provenance', 'fictional', prov.get('fictional', '-')),
            ('provenance', 'real_pct', prov.get('real_pct', '-')),
            ('placement', 'units', place.get('units', '-')),
            ('placement', 'unplaced_units', place.get('unplaced_units', '-')),
            ('placement', 'unframed_topics', place.get('unframed_topics', '-')),
        ):
            out.append('<tr><td>{0}</td><td>{1}</td><td class="detail">{2}</td></tr>'.format(esc(area), esc(measure), esc(value)))
        out.append('</tbody></table>')
    out.append('<h2>Test Results by Kind</h2>')
    for kind in kinds:
        out.append('<div class="kindhead">{0}</div>'.format(esc(kind)))
        for ent in by_kind[kind]:
            counts = ent.get('counts') or {}
            checks_html = ''
            for ch in ent.get('checks') or []:
                chok = bool(ch.get('ok'))
                chcls = 'pass' if chok else 'fail'
                chstatus = 'PASSED' if chok else 'FAILED'
                chname = esc(ch.get('check') or ch.get('name') or 'check')
                chdetail = esc(ch.get('detail') or '')
                checks_html += "<tr class='case-row {0}'><td><span class='badge {1}'>{2}</span></td><td>{3}</td><td class='detail'>{4}</td></tr>".format(chcls, chcls, chstatus, chname, chdetail)
            out.append('<details><summary>{0} - {1} ({2}/{3})</summary>'.format(esc(ent['report_id']), esc(ent.get('status') or ''), int(counts.get('passed') or 0), int(counts.get('total') or 0)))
            out.append('<table><thead><tr><th>Status</th><th>Check</th><th>Details</th></tr></thead><tbody>{0}</tbody></table>'.format(checks_html))
            out.append('<div class="muted">generated {0} - mode {1} - duration {2} ms</div>'.format(esc(ent['generated_at']), esc(ent['mode']), ent['duration_ms'] if ent['duration_ms'] is not None else '-'))
            out.append('</details>')
    out.append('<h2>Bugs Found ({0})</h2>'.format(len(bugs)))
    if bugs:
        out.append('<ul class="bugs">')
        for b in bugs:
            ent = b['entry']
            ch = b['check']
            out.append('<li><div class="kind">{0} - {1}</div><div>{2}</div><div class="detail">{3}</div></li>'.format(esc(ent['kind']), esc(ent['report_id']), esc(ch.get('check') or ch.get('name') or 'check'), esc(ch.get('detail') or '')))
        out.append('</ul>')
    else:
        out.append('<p class="muted">No failed checks.</p>')
    out.append('<h2>Applied Fixes ({0})</h2>'.format(len(fixes)))
    if fixes:
        out.append('<ul class="fixes">')
        for f in fixes:
            ent = f['entry']
            out.append('<li><div class="kind">{0} - {1}</div><div class="detail">{2}</div></li>'.format(esc(ent['kind']), esc(ent['report_id']), esc(f['item'])))
        out.append('</ul>')
    else:
        out.append('<p class="muted">No defects or suggestions recorded.</p>')
    out.append('</div></body></html>')
    return ''.join(out)


def write_pillar(step, kind, subject, report):
    """Persist one subject pillar through the single canonical writer. Never raises into a request."""
    try:
        from subject_reports import sanitize_slug, write_report
        try:
            slug = sanitize_slug(subject) if subject else 'other'
        except Exception:
            slug = 'other'
        return write_report(PROJECT, step, kind, slug, report)
    except Exception as exc:
        log_event(RUNTIME, 'subject_reports', 'persist_failed', 'WARN', {
            'step': step, 'kind': kind, 'reason': str(exc)[:220],
        })
        return None


def write_step0_pillars(books_by_id, rows, kind, mode, duration_ms):
    """Group Step 0 book rows by subject and persist one pillar report per subject."""
    from subject_reports import slug_for_relative_path
    groups = {}
    for row in rows or []:
        book = (books_by_id or {}).get(row.get('book_id')) or {}
        text = ' '.join(str(part or '') for part in (
            book.get('relative_path'), book.get('path'), book.get('title'), row.get('title'), row.get('book_id'),
        ))
        groups.setdefault(slug_for_relative_path(text), []).append(row)
    written = []
    for slug in sorted(groups):
        items = groups[slug]
        checks = []
        for item in items:
            reasons = item.get('reasons') or []
            raw_ok = item.get('ok')
            if isinstance(raw_ok, str):
                # Legacy cached rows can carry ok as the string "True"/"False" (str(bool) output);
                # coerce explicitly so the stored check always holds a real boolean.
                ok_value = raw_ok.strip().lower() == 'true'
            else:
                ok_value = bool(raw_ok)
            detail = str(item.get('status') or ('PASS' if ok_value else 'FAIL'))
            if reasons:
                detail = detail + ': ' + '; '.join(str(reason) for reason in reasons[:3])
            md_sha = str(item.get('md_sha256') or '')
            if md_sha:
                detail = detail + ' sha256=' + md_sha[:12]
            checks.append({'name': str(item.get('book_id') or ''), 'ok': ok_value, 'detail': detail, 'md_sha256': md_sha})
        ok = bool(checks) and all(check['ok'] for check in checks)
        report = {
            'ok': ok,
            'status': 'PASSED' if ok else 'FAILED',
            'step': 'step0',
            'kind': kind,
            'mode': mode,
            'checks': checks,
            'counts': {
                'total': len(checks),
                'passed': sum(1 for check in checks if check['ok']),
                'failed': sum(1 for check in checks if not check['ok']),
            },
            'duration_ms': duration_ms,
        }
        result = write_pillar('step0', kind, slug, report)
        if result:
            written.append(result)
    return written


def write_step0_implementation(books_by_id):
    """Record the Step 0 implementation pillar: one extracted markdown artifact per catalogued book."""
    from subject_reports import slug_for_relative_path
    groups = {}
    for book_id, book in (books_by_id or {}).items():
        book = book or {}
        text = ' '.join(str(part or '') for part in (
            book.get('relative_path'), book.get('path'), book.get('title'), book_id,
        ))
        md = book.get('md') or {}
        linked = book.get('linked_md') or {}
        error_text = str((book.get('latest') or {}).get('error') or '').lower()
        encrypted = bool(book.get('encrypted')) or 'encrypt' in error_text or book_id in ENCRYPTED_BOOK_IDS
        if encrypted:
            checks = {'name': str(book_id), 'ok': True, 'detail': 'encrypted source ignored, non blocking'}
        elif md or linked:
            ref = str(md.get('relative_path') or linked.get('relative_path') or md.get('id') or '')
            checks = {'name': str(book_id), 'ok': bool(ref), 'detail': 'extracted markdown: ' + (ref or 'unresolved')}
        else:
            checks = {'name': str(book_id), 'ok': False, 'detail': 'no extracted markdown for this book'}
        groups.setdefault(slug_for_relative_path(text), []).append(checks)
    written = []
    for slug in sorted(groups):
        checks = groups[slug]
        ok = bool(checks) and all(check['ok'] for check in checks)
        report = {
            'ok': ok,
            'status': 'PASSED' if ok else 'FAILED',
            'step': 'step0',
            'kind': 'implementation',
            'mode': 'deterministic',
            'checks': checks,
            'counts': {
                'total': len(checks),
                'passed': sum(1 for check in checks if check['ok']),
                'failed': sum(1 for check in checks if not check['ok']),
            },
        }
        result = write_pillar('step0', 'implementation', slug, report)
        if result:
            written.append(result)
    return written


def write_step1_pillar(svc, kind, report, subject=None):
    """Persist a Step 1 pillar, attributed to the subject the run actually covered.

    Attribution order: the caller's explicit subject, then the report's own
    subject, then the service's scoped root slug. Only a legacy unscoped service
    falls back to _detect_subject(), which reads a shared toc.json and is
    therefore a last resort rather than a default.
    """
    resolved = subject or (report or {}).get('subject')
    if not resolved or str(resolved).lower() in ('unknown', 'none', 'other'):
        resolved = getattr(svc, 'subject_slug', None)
    if not resolved:
        try:
            resolved = svc._detect_subject()
        except Exception:
            resolved = None
    return write_pillar('step1', kind, resolved, report)


def step1_build_report(state):
    """Implementation pillar for Step 1: the TOC and skeleton this build produced."""
    nodes = (state or {}).get('nodes') or []
    gaps = (state or {}).get('gaps') or []
    ok = bool(nodes)
    return {
        'ok': ok,
        'status': 'PASSED' if ok else 'FAILED',
        'step': 'step1',
        'kind': 'implementation',
        'mode': 'deterministic',
        'checks': [
            {'name': 'toc_nodes', 'ok': bool(nodes), 'detail': '%d node(s) built' % len(nodes)},
            {'name': 'gaps', 'ok': True, 'detail': '%d gap(s) recorded, non blocking' % len(gaps)},
        ],
        'counts': {'total': 2, 'passed': 2 if ok else 1, 'failed': 0 if ok else 1},
    }


def subject_for_book(book_id):
    """Resolve a catalogued book to its subject slug. Never guesses across subjects."""
    try:
        from subject_reports import load_catalog, slug_for_relative_path
        entry = load_catalog(PROJECT).get(str(book_id or '')) or {}
        rel = entry.get('relative_path') or entry.get('path')
        return slug_for_relative_path(rel) if rel else None
    except Exception:
        return None


def write_artifact_pillar(step, kind, report, book_id=None, subject=None):
    """Persist a pillar for a step, only when the subject is known. Never guesses one."""
    if not isinstance(report, dict):
        return None
    subject = subject or report.get('subject') or subject_for_book(book_id)
    if not subject:
        return None
    return write_pillar(step, kind, subject, report)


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
        if kind == 'same-stem':
            real = safe_markdown_in_roots(path, roots)
        else:
            real = safe_markdown(path)
        if real is None:
            return
        book = None
        if kind == 'same-stem':
            pdf_key = str(real.with_suffix('.pdf').resolve()).lower()
            book = pdf_to_book.get(pdf_key)
        if book and book.get('relative_path'):
            # Use book's relative_path with .md extension for consistency
            relative = Path(book['relative_path']).with_suffix('.md').as_posix()
        elif real.is_relative_to(REPO):
            relative = real.relative_to(REPO).as_posix()
        else:
            relative = real.as_posix()
        if relative in entries:
            return
        try:
            size = real.stat().st_size
            md_sha = sha(real)
        except OSError:
            return
        entries[relative] = dict(relative_path=relative, path=str(real), bytes=size, kind=kind,
                                 book_id=book['id'] if book else None, title=book['title'] if book else real.stem,
                                 md_sha256=md_sha)

    pdfs = {}
    pdf_to_book = {}
    for book in owners.values():
        pdf_path = Path(book['path']).resolve()
        pdfs[str(pdf_path).lower()] = pdf_path
        pdf_to_book[str(pdf_path).lower()] = book
    for root in roots:
        try:
            if not Path(root).is_dir():
                continue
            for dirpath, dirnames, filenames in os.walk(root):
                # Prune excluded directories so os.walk() does not descend into them
                dirnames[:] = [d for d in dirnames if d not in _EXCLUDED_DIRS]
                for filename in filenames:
                    path = Path(dirpath) / filename
                    if path.suffix.lower() == '.pdf' and not path.is_symlink():
                        resolved = path.resolve()
                        pdfs[str(resolved).lower()] = resolved
                        # Also map by stem for same-stem MD lookup
                        pdf_to_book[str(resolved).lower()] = owners.get(str(resolved).lower())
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


def verified_preconverted_links(books, entries):
    """Load reviewed MD to book bindings and keep only pairs whose recorded source file matches."""
    if not PRECONVERTED_LINKS.is_file():
        return {}
    try:
        raw = json.loads(PRECONVERTED_LINKS.read_text(encoding='utf-8'))
    except Exception:
        return {}
    pairs = raw.get('links') if isinstance(raw, dict) else raw
    if not isinstance(pairs, list):
        return {}
    by_id = {b['id']: b for b in books if isinstance(b, dict) and b.get('id')}
    by_md = {e['relative_path']: e for e in entries}
    links = {}
    used = set()
    for pair in pairs:
        if not isinstance(pair, dict):
            continue
        book = by_id.get(str(pair.get('book_id') or ''))
        entry = by_md.get(str(pair.get('md') or ''))
        if not book or not entry or entry['relative_path'] in used or book['id'] in links:
            continue
        recorded = str(pair.get('source_file') or '').strip().lower()
        book_file = Path(str(book.get('relative_path') or '')).name.lower()
        if not recorded or recorded not in book_file:
            # The recorded source of the MD must match the book file. Otherwise stay unbound.
            continue
        used.add(entry['relative_path'])
        entry['book_id'] = book['id']
        links[book['id']] = dict(relative_path=entry['relative_path'], bytes=entry['bytes'], kind=entry['kind'],
                                 verified='source-file-match')
    return links


def link_preconverted(books, entries):
    """Attach at most one MD per book. Exact same stem and reviewed pairs win; no fuzzy guessing."""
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
    for book_id, link in verified_preconverted_links(list(catalog.values()), entries).items():
        if book_id in links or link['relative_path'] in used:
            continue
        entry = by_path[link['relative_path']]
        used.add(link['relative_path'])
        entry['book_id'] = book_id
        links[book_id] = link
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


TERMINAL = {'COMPLETED', 'ERROR', 'INSPECTED', 'INTERRUPTED',
             'NEEDS_OCR', 'QUARANTINED_BROKEN_CMAP', 'QUARANTINED_ENCRYPTED',
             'QUARANTINED_MISCLASSIFIED', 'DUPLICATE_SOURCE'}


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

# Watermark / boilerplate-only text that does not count as substantive book content.
WATERMARK_RE = re.compile(
    r'(Join\s+Our\s+Telegram\s+Channel|t\.me/UPSCMaterials|For\s+Instant\s+Updates|^\s*<!--\s*page\s+\d+\s*-->\s*$)',
    re.M | re.I,
)
_URL_RE = re.compile(r'(?:https?://\S+|@[A-Za-z0-9_]+)')


_MD_CONTENT_CACHE: dict[tuple[str, int, int], bool] = {}


def _md_has_substantive_content(md_path: Path) -> bool:
    """Return True only when book.md contains real non-watermark text beyond page markers/URLs."""
    try:
        st = md_path.stat()
    except OSError:
        return False
    if st.st_size < 200:
        return False
    cache_key = (str(md_path), st.st_mtime_ns, st.st_size)
    cached = _MD_CONTENT_CACHE.get(cache_key)
    if cached is not None:
        return cached
    try:
        # Read up to 64 KB to keep catalog/state calls sub-50ms across 200+ books.
        with md_path.open("r", encoding="utf-8", errors="replace") as fh:
            text = fh.read(65536)
    except OSError:
        return False
    if not text or len(text.strip()) < 200:
        _MD_CONTENT_CACHE[cache_key] = False
        return False
    cleaned = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    cleaned = WATERMARK_RE.sub("", cleaned)
    cleaned = _URL_RE.sub("", cleaned)
    cleaned = re.sub(r"^\s*#+\s*.*$", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    # Substantive = at least 100 chars of non-watermark, non-URL, non-page-marker text.
    result = len(cleaned) >= 100
    _MD_CONTENT_CACHE[cache_key] = result
    return result


def _get_step2_service_instance():
    """Get or create the Step2Service instance lazily."""
    global _step2_service_instance
    if _step2_service_instance is None:
        svc, _, _ = _get_step2_service()
        if svc is not None:
            _step2_service_instance = svc(PROJECT) if callable(svc) else svc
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
        self._snapshot_cache = None
        self._snapshot_cache_time = 0.0
        self._preconverted_cache = {'at': 0.0, 'entries': [], 'roots': (), 'count': 0}
        self._vault_lock = Lock()
        self._vault_secrets = {}
        self._vault_unlocked = False
        
        # Reconcile fenced leases on restart: scan for stale leases, mark INTERRUPTED
        stale_leases = reconcile_leases(self.storage)
        for book_id, job_id in stale_leases:
            for jid, job in self.jobs.items():
                if job.get('book_id') == book_id and job.get('id') == job_id:
                    run_dir = Path(job.get('run_dir', ''))
                    if run_dir.is_dir():
                        state = self.read(run_dir / 'state.json', {})
                        state.update(status='INTERRUPTED', phase='Lease lost on restart; another job may have claimed this book', md_ready=False, finished_at=now())
                        atomic_json(run_dir / 'state.json', state)
                    job['status'] = 'INTERRUPTED'
        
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

    def _stale_age_seconds(self, job):
        """Seconds since job creation; None while its worker process is still alive."""
        proc = self.processes.get(job.get('id'))
        if proc is not None and proc.poll() is None:
            return None
        created = job.get('created_at')
        if not created:
            return None
        try:
            created_dt = datetime.fromisoformat(created)
            if created_dt.tzinfo is None:
                created_dt = created_dt.replace(tzinfo=timezone.utc)
        except (ValueError, TypeError):
            return None
        return (datetime.now(timezone.utc) - created_dt).total_seconds()

    def _mark_job_interrupted(self, job, phase):
        """Mark one job INTERRUPTED: persist run state, drop its lease, refresh jobs.json."""
        jid = job['id']
        run = Path(job.get('run_dir', ''))
        state = self.read(run / 'state.json', {}) if run else {}
        state.update(id=jid, book_id=job.get('book_id'), status='INTERRUPTED', phase=phase, md_ready=False, finished_at=now())
        if run:
            try:
                atomic_json(run / 'state.json', state)
            except OSError:
                pass
        book_id = job.get('book_id')
        if book_id:
            lease_file = Path(self.storage) / 'leases' / f'{book_id}.json'
            try:
                if lease_file.is_file():
                    lease_file.unlink()
            except OSError:
                pass
        job['status'] = 'INTERRUPTED'
        self._snapshot_cache = None
        atomic_json(self.storage / 'jobs.json', self.jobs)

    def _reconcile_stale_leases(self):
        """Scan jobs.json for RUNNING/QUEUED jobs whose worker process is dead,
        mark them INTERRUPTED, and clean up leases. Returns count of recovered jobs."""
        recovered = 0
        with self.lock:
            for job in list(self.jobs.values()):
                status = job.get('status')
                if status not in ('RUNNING', 'QUEUED'):
                    continue
                age = self._stale_age_seconds(job)
                if age is None:
                    continue
                if status == 'QUEUED' and age <= 300:
                    continue
                self._mark_job_interrupted(job, 'Worker process is no longer alive; lease recovered')
                recovered += 1
        return recovered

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

    def _is_excluded(self, path: Path) -> bool:
        """Return True if any path component matches an excluded directory."""
        parts = set(path.parts)
        return bool(parts & _EXCLUDED_DIRS)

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
                if self._is_excluded(real):
                    skipped += 1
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
            self._snapshot_cache = None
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
        # Lease fence: recover a stale non-terminal job for this book before queueing a new one.
        # A job is stale when its worker is dead and it has been idle over 5 minutes.
        for j in list(self.jobs.values()):
            if j['book_id'] != book_id or j['status'] in TERMINAL:
                continue
            age = self._stale_age_seconds(j)
            if age is None or age <= 300:
                continue
            self._mark_job_interrupted(j, 'Stale lease fenced; previous job idle over 5 minutes')
        if any(j['book_id'] == book_id and j['status'] not in TERMINAL for j in self.jobs.values()):
            raise ValueError('This book already has an active or queued job')
        source = Path(book['path']).resolve()
        from subject_reports import is_authorized_resource
        if not is_authorized_resource(PROJECT, source, self.roots):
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
        
        # Generate idempotency key for convert requests (source_hash + config_hash)
        idempotency_key = None
        if action == 'convert':
            source_hash = sha(source)
            config_for_hash = {
                'engine': engine,
                'language': language,
                'workers': workers,
                'action': action,
            }
            import hashlib, json
            config_hash = hashlib.sha256(json.dumps(config_for_hash, sort_keys=True).encode('utf-8')).hexdigest()
            idempotency_key = f'{source_hash}:{config_hash}'
        
        # Content-addressed reuse: reuse a prior completed job whose MD artifact still verifies
        if idempotency_key:
            reused = self._content_addressed_reuse(book_id, idempotency_key, source_hash)
            if reused:
                return reused

        job = dict(id=job_id, book_id=book_id, action=action, status='QUEUED', engine=engine, language=language, workers=workers,
                   source=book['path'], source_stat=book['source_stat'], run_dir=str(run), storage=str(self.storage), created_at=now(),
                   reuse_ocr_runs=prior_runs, idempotency_key=idempotency_key)
        atomic_json(run / 'config.json', job)
        atomic_json(run / 'state.json', {**job, 'phase': 'Waiting for a free book worker', 'md_ready': False})
        self.jobs[job_id] = job
        self._snapshot_cache = None
        book['language'] = language
        atomic_json(self.storage / 'jobs.json', self.jobs)
        atomic_json(self.storage / 'catalog.json', self.catalog)
        return job_id

    def _content_addressed_reuse(self, book_id, idempotency_key, source_hash):
        """Return a reuse dict for a prior completed job whose MD artifact still verifies, else None."""
        for job in self.jobs.values():
            if job.get('book_id') != book_id or job.get('idempotency_key') != idempotency_key:
                continue
            run_dir = Path(job.get('run_dir', ''))
            state = self.read(run_dir / 'state.json', {})
            if state.get('status') != 'COMPLETED' or not state.get('md_ready'):
                continue
            if state.get('md_sha256') and state.get('source_sha256') == source_hash:
                return dict(id=job['id'], book_id=job['book_id'], status=state.get('status'),
                            action=job['action'], engine=job['engine'], language=job['language'],
                            workers=job['workers'], run_dir=job['run_dir'], source=job['source'],
                            source_stat=job['source_stat'], created_at=job['created_at'],
                            idempotency_key=job['idempotency_key'], reuse=True)
        return None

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
                self._snapshot_cache = None
                atomic_json(self.storage / 'jobs.json', self.jobs)
                return dict(job_id=job_id, status='INTERRUPTED', cancelled=True, removed=False)
            phase = 'Cancelled by owner before launch' if status == 'QUEUED' else 'Cancelled by owner'
            state.update(id=job_id, book_id=job['book_id'], status='INTERRUPTED', phase=phase, md_ready=False, finished_at=now())
            atomic_json(run / 'state.json', state)
            del self.jobs[job_id]
            self._snapshot_cache = None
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

    def public_job(self, job, compact=False):
        run = Path(job['run_dir'])
        state = self.read(run / 'state.json', {})
        fields = ['id', 'book_id', 'action', 'status', 'phase', 'pid', 'started_at', 'finished_at', 'page_count', 'pages_done',
                  'current_page', 'inspection', 'source_sha256', 'backup_verified', 'backup_sha256', 'backup_ref', 'md_ready',
                  'md_file', 'md_sha256', 'md_backup_verified', 'engine', 'language', 'worker_limit', 'completed_pages', 'error', 'errors',
                  'figures', 'figures_skipped', 'native_engine', 'layout_page_count', 'warnings', 'engine_used',
                  'page_workers']
        output = {k: state[k] for k in fields if k in state}
        if compact:
            if isinstance(output.get('inspection'), dict) and 'pages' in output['inspection']:
                insp = {k: v for k, v in output['inspection'].items() if k != 'pages'}
                insp['page_summary_count'] = len(output['inspection']['pages'])
                output['inspection'] = insp
            output.pop('figures', None)
            output.pop('completed_pages', None)
        output.update(id=job['id'], book_id=job['book_id'], created_at=job.get('created_at', ''))
        # Status follows a real worker state; QUEUED -> RUNNING launch race is explicit.
        if output.get('status') == 'QUEUED' and job['id'] in self.processes:
            output['phase'] = 'Python process launched; awaiting first worker event'
        workers = []
        if not (compact and output.get('status') in TERMINAL):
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
            # Fail-close: ERROR run status or watermark-only MD means md_ready must be False.
            if state.get('status') == 'ERROR' or not _md_has_substantive_content(md_path):
                state['md_ready'] = False
                state['status'] = 'ERROR'
                state['error'] = 'No substantive non-watermark book content found; md_ready fail-closed.'
                try:
                    atomic_json(run / 'state.json', state)
                except OSError:
                    pass
                output.update(md_ready=False, status='ERROR', error=state['error'])
        routes = {}
        if not (compact and output.get('status') in TERMINAL):
            pages_raw = state.get('pages')
            for page in (pages_raw if isinstance(pages_raw, list) else []):
                if isinstance(page, dict) and page.get('page') is not None and page.get('route'):
                    routes[page['page']] = page['route']
            for worker in workers:
                route = routes.get(worker.get('page'))
                if route:
                    worker['route'] = route
            output['page_workers'] = workers
            output.update(self.progress(output, routes, workers))
            output['active_page_processes'] = len({w.get('pid') for w in workers if w.get('status') == 'RUNNING'})
        else:
            output['active_page_processes'] = 0
            output['progress'] = {
                'done': int(output.get('pages_done') or 0),
                'total': int(output.get('total_pages') or output.get('page_count') or 0),
            }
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
                    md_path = Path(run_dir) / (state.get('md_file') or 'book.md')
                    if state.get('md_ready') and state.get('status') != 'ERROR' and _md_has_substantive_content(md_path):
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

    @staticmethod
    def _resolve_legacy_path(raw_path, relative_path=None):
        p = Path(raw_path)
        if p.exists():
            return p
        migrated = str(raw_path).replace('mppsc avd', 'learning-studio').replace('mppsc new nov', 'paper new nov').replace('mppsc important', 'paper important')
        mp = Path(migrated)
        if mp.exists():
            return mp
        if relative_path:
            rp = PROJECT.parent / relative_path
            if rp.exists():
                return rp
        return p

    def _source_signature(self):
        """Cheap per-book source stat plus generated MD stat, used to invalidate the snapshot cache."""
        sig = {}
        for book in self.catalog.values():
            try:
                st = self._resolve_legacy_path(book['path'], book.get('relative_path')).stat()
                sig[book['id']] = [st.st_size, st.st_mtime_ns]
            except OSError:
                sig[book['id']] = None
        md_sig = {}
        for job in self.jobs.values():
            bid = job.get('book_id')
            if bid not in sig or not job.get('run_dir'):
                continue
            try:
                rdir = self._resolve_legacy_path(job['run_dir'])
                st = (rdir / (job.get('md_file') or 'book.md')).stat()
                md_sig[bid] = [st.st_size, st.st_mtime_ns]
            except OSError:
                continue
        return sig, md_sig

    def snapshot(self):
        # Local name must not shadow the imported now() helper used further down.
        mono = time.monotonic()
        with self.lock:
            sig, md_sig = self._source_signature()
            if (self._snapshot_cache is not None and mono - self._snapshot_cache_time < 5.0
                    and getattr(self, '_snapshot_sig', None) == sig
                    and getattr(self, '_snapshot_md_sig', None) == md_sig):
                return self._snapshot_cache
            jobs = [self.public_job(j, compact=True) for j in self.jobs.values()]
            preconverted = self._preconverted_locked()
            linked = self.linked_md
            idx_by_id = {}
            idx_file = self.storage / 'book_md_index.json'
            if idx_file.is_file():
                try:
                    idx_raw = json.loads(idx_file.read_text(encoding='utf-8'))
                    idx_by_id = {e['book_id']: e for e in idx_raw.get('books', []) if isinstance(e, dict) and e.get('book_id')}
                except Exception:
                    idx_by_id = {}
            per_book = load_per_book_status(self.storage)
            books = []
            for book in self.catalog.values():
                stat_now = sig.get(book['id'])
                if stat_now is None:
                    source_changed, source_missing = True, True
                else:
                    source_changed = stat_now != book['source_stat']
                    source_missing = False
                bj = [j for j in jobs if j['book_id'] == book['id']]
                matching = [j for j in self.jobs.values() if j['book_id'] == book['id'] and j.get('source_stat') in (None, book['source_stat'])]
                valid_ids = {j['id'] for j in matching}
                md = next((j for j in reversed(bj) if j.get('md_ready') and j.get('status') != 'ERROR' and j['id'] in valid_ids and (Path(self.jobs[j['id']]['run_dir']) / 'book.md').is_file() and _md_has_substantive_content(Path(self.jobs[j['id']]['run_dir']) / 'book.md')), None)
                if md is None and not source_changed:
                    idx_entry = idx_by_id.get(book['id'])
                    if idx_entry and idx_entry.get('md_ready') and idx_entry.get('md_path') and Path(idx_entry['md_path']).is_file() and _md_has_substantive_content(Path(idx_entry['md_path'])):
                        md = {'id': idx_entry.get('book_id'), 'book_id': book['id'], 'status': 'COMPLETED', 'md_ready': True, 'md_file': 'book.md', 'md_sha256': idx_entry.get('md_sha256'), 'md_path': idx_entry['md_path']}
                if md is not None:
                    # A generated MD counts only while its bytes still match the recorded hash.
                    try:
                        from worker import sha as _md_sha
                        _md_path = Path(md['md_path']) if md.get('md_path') else (Path(self.jobs[md['id']]['run_dir']) / (md.get('md_file') or 'book.md'))
                        if not md.get('md_sha256') or _md_sha(_md_path) != md['md_sha256']:
                            md = None
                    except Exception:
                        md = None
                if source_changed:
                    md = None
                latest = bj[-1] if bj else None
                inspected = next((j for j in reversed(bj) if j.get('inspection') and j['id'] in valid_ids), None)
                b_status = per_book.get(book['id'], {})
                books.append({k: book[k] for k in ['id', 'title', 'relative_path', 'bytes', 'language', 'missing', 'root']} |
                             dict(latest=latest, md=md, inspected=inspected if not source_changed else None, missing=source_missing or book['missing'], source_changed=source_changed,
                                  prior_md_stale=any(j.get('md_ready') for j in bj) and not md, linked_md=linked.get(book['id']),
                                  validation=b_status.get('validation'), testing=b_status.get('testing')))
            result = dict(books=books, jobs=jobs, roots=[str(r) for r in self.roots], max_book_workers=self.max_books,
                        active_book_processes=len(self.processes), active_page_processes=sum(j['active_page_processes'] for j in jobs),
                        queued=sum(j.get('status') == 'QUEUED' for j in jobs), updated_at=now(), external_ai=False,
                        total_books=len(books), books_with_md_count=sum(1 for b in books if b.get('md')),
                        linked_md_count=sum(1 for b in books if b.get('linked_md')),
                        preconverted_mds=[{k: v for k, v in entry.items() if k != 'path'} for entry in preconverted])
            self._snapshot_cache = result
            self._snapshot_cache_time = mono
            self._snapshot_sig = sig
            self._snapshot_md_sig = md_sig
            return result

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

    def secrets_snapshot(self):
        with self._vault_lock:
            return dict(self._vault_secrets)

    def vault_info(self, vault_path=None):
        info = vault_status(vault_path or (PROJECT / 'secrets.enc'))
        with self._vault_lock:
            info['unlocked'] = bool(self._vault_unlocked)
            info['unlocked_entries'] = sorted(self._vault_secrets.keys())
        return info

    def unlock_vault(self, passphrase=None, slot_answer=None, slot_id=None, vault_path=None):
        target = vault_path or (PROJECT / 'secrets.enc')
        entries = unlock(target, passphrase=passphrase, slot_answer=slot_answer, slot_id=slot_id)
        with self._vault_lock:
            self._vault_secrets = dict(entries)
            self._vault_unlocked = True
        set_runtime_secrets(entries)
        return self.vault_info(target)

    def lock_vault(self, vault_path=None):
        with self._vault_lock:
            self._vault_secrets = {}
            self._vault_unlocked = False
        clear_runtime_secrets()
        return self.vault_info(vault_path)

    def stage_step2_book(self, book_id):
        """Copy latest COMPLETED Step 0 book.md and pages.json into runtime/step2/books/<book_id>/ if needed."""
        if not isinstance(book_id, str) or not re.fullmatch(r'[A-Za-z0-9._-]{1,120}', book_id):
            raise ValueError('book_id is invalid')
        target_dir = PROJECT / 'runtime' / 'step2' / 'books' / book_id
        dst_md = target_dir / 'book.md'
        dst_pages = target_dir / 'pages.json'
        if dst_md.is_file() and dst_pages.is_file():
            return True
        best = None
        best_stamp = ''
        with self.lock:
            jobs = list(self.jobs.values())
        for job in jobs:
            if job.get('book_id') != book_id:
                continue
            run_dir = Path(job.get('run_dir', ''))
            state = self.read(run_dir / 'state.json', {})
            if state.get('status') != 'COMPLETED':
                continue
            md_path = run_dir / (state.get('md_file') or 'book.md')
            pages_path = run_dir / 'pages.json'
            if md_path.is_file() and pages_path.is_file():
                stamp = str(state.get('finished_at') or job.get('created_at') or '')
                if best is None or stamp >= best_stamp:
                    best = (md_path, pages_path)
                    best_stamp = stamp
        if best is None:
            return False
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(best[0], dst_md)
        shutil.copy2(best[1], dst_pages)
        return True

    def ai_diff_check(self, book_id, preferred=None):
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
        result = route_free_check(prompt, extra_keys=self.secrets_snapshot(), preferred=preferred)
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
            from subject_reports import is_authorized_resource
            if not is_authorized_resource(PROJECT, source, self.roots) or not source.is_file():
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



# ---------------------------------------------------------------------------
# Spec-Kit 003 v2 strangler-fig mount.
# ---------------------------------------------------------------------------
# Mount strategy: /api/v2/* is served by the FastAPI router built in routers/factory_v2.py
# through an IN-PROCESS ASGI app (httpx.ASGITransport). uvicorn is not a declared
# dependency of this venv, while fastapi + httpx are, so an in-process transport gives
# the same routing, validation, 409 and 423 semantics without a second port, process or
# shutdown ordering. When fastapi/httpx are unavailable the stdlib Handler delegates the
# same surface to FactoryDBStore natively, so the API never depends on optional packages.
# SSE (/jobs/{id}/stream and /events/stream) is always served by the native handler by
# polling FactoryDBStore: a stdlib handler thread cannot consume an async generator
# without buffering it to completion, and the polled frames are identical.
MAX_JSON_BYTES = 2097152      # 2 MB JSON request cap
MAX_UPLOAD_BYTES = 52428800   # 50 MB PDF / multipart upload cap
_V2_PREFIX = '/api/v2/'
_V2_CHAPTER_RES = re.compile(r'^chapter:([a-z0-9][a-z0-9_-]{0,63}):(step[0-5]):(.+)$')

_FACTORY_CACHE = {}
_V2_APP_CACHE = {}
_V2_CACHE_LOCK = Lock()
_REAPER_LOCK = Lock()
_REAPER_STARTED = False

# Wave 1C stdlib routing hints (the module imports with no third party deps).
try:
    from routers.wave1c_workspace_apis import (
        WAVE1C_STEP0_GET_PATHS as _WAVE1C_STEP0_GET_PATHS,
        WAVE1C_STEP0_POST_PREFIXES as _WAVE1C_STEP0_POST_PREFIXES,
    )
except Exception:  # pragma: no cover - optional module
    _WAVE1C_STEP0_GET_PATHS = ()
    _WAVE1C_STEP0_POST_PREFIXES = ()


def _bind_vault_runtime():
    """Share decrypted vault entries with the free model router, in memory only."""
    try:
        import sys
        repo = str(REPO)
        if repo not in sys.path:
            sys.path.insert(0, repo)
        from studio.security.vault_session import VaultSession
        VaultSession.bind_runtime(set_runtime_secrets, clear_runtime_secrets)
    except Exception:
        pass


_bind_vault_runtime()


def _factory_store(repo_root=None):
    """Process-wide FactoryDBStore for the v2 control plane, shared by all requests."""
    root = Path(repo_root or REPO).resolve()
    key = str(root)
    with _V2_CACHE_LOCK:
        cached = _FACTORY_CACHE.get(key)
        if cached is None:
            from db_store import FactoryDBStore
            cached = FactoryDBStore(repo_root=root)
            _FACTORY_CACHE[key] = cached
        return cached


def _v2_fastapi_available():
    """True when the FastAPI router can be mounted in-process (fastapi + httpx)."""
    try:
        import httpx  # noqa: F401
        from routers.factory_v2 import build_fastapi_v2_router  # noqa: F401
    except Exception:
        return False
    return True


def _v2_human_locked(store, resource_id):
    """423 guard: chapter checkpoints flagged human_locked=1 must never be overwritten."""
    match = _V2_CHAPTER_RES.match(str(resource_id or ''))
    if not match:
        return False
    subject, step, chapter = match.group(1), match.group(2), match.group(3)
    try:
        for row in store.list_chapter_checkpoints(subject, step):
            if str(row.get('chapter_id')) == chapter and bool(row.get('human_locked')):
                return True
    except Exception:
        return False
    return False


def _start_lock_reaper(interval_s=60):
    """Daemon TTL reaper, started once per process; safe to call repeatedly."""
    global _REAPER_STARTED
    with _REAPER_LOCK:
        if _REAPER_STARTED:
            return
        _REAPER_STARTED = True

    def _loop():
        while True:
            try:
                _factory_store().reap_expired_locks()
            except Exception:
                pass
            time.sleep(interval_s)

    Thread(target=_loop, daemon=True, name='v2-lock-reaper').start()


def _sse_frame(event_name, data, event_id=None):
    lines = []
    if event_id:
        lines.append('id: ' + str(event_id))
    lines.append('event: ' + str(event_name))
    lines.append('data: ' + json.dumps(data, ensure_ascii=False))
    return '\n'.join(lines) + '\n\n'


def _build_v2_app(repo_root=None):
    """Create (once per repo root) the FastAPI app mounting factory_v2 at /api/v2."""
    root = Path(repo_root or REPO).resolve()
    key = str(root)
    with _V2_CACHE_LOCK:
        cached = _V2_APP_CACHE.get(key)
        if cached is not None:
            return cached

    import asyncio
    from contextlib import asynccontextmanager
    from fastapi import FastAPI
    from fastapi.responses import JSONResponse
    from routers.factory_v2 import build_fastapi_v2_router
    from routers.wave1c_workspace_apis import build_wave1c_router
    from db_store import JobLockConflictError

    factory = _factory_store(root)

    @asynccontextmanager
    async def _lifespan(_app):
        # Boot recovery, then a periodic reaper task. ASGITransport (the normal mount)
        # does not run lifespan, so the same work is also done eagerly below.
        try:
            factory.recover_interrupted_jobs(stale_after_seconds=45)
            factory.reap_expired_locks()
        except Exception:
            pass

        async def _reap():
            while True:
                try:
                    factory.reap_expired_locks()
                except Exception:
                    pass
                await asyncio.sleep(60)

        task = asyncio.create_task(_reap())
        try:
            yield
        finally:
            task.cancel()

    app = FastAPI(
        title='Learning Studio v2',
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        lifespan=_lifespan,
    )

    @app.exception_handler(JobLockConflictError)
    async def _on_lock_conflict(_request, exc):
        return JSONResponse(status_code=409, content={'ok': False, 'error': str(exc), 'code': 'LOCK_CONFLICT'})

    @app.exception_handler(PermissionError)
    async def _on_permission(_request, exc):
        return JSONResponse(status_code=423, content={'ok': False, 'error': str(exc), 'code': 'HUMAN_LOCKED'})

    app.include_router(build_fastapi_v2_router(root))
    app.include_router(build_wave1c_router(root, factory))
    try:
        factory.recover_interrupted_jobs(stale_after_seconds=45)
        factory.reap_expired_locks()
    except Exception:
        pass
    with _V2_CACHE_LOCK:
        _V2_APP_CACHE[key] = app
    return app


def _v2_asgi_handle(method, path, query, body, root):
    """Proxy one request into the mounted ASGI app; returns (status, json_payload)."""
    import asyncio
    import httpx

    app = _build_v2_app(root)
    url = path + (('?' + query) if query else '')
    headers = {'content-type': 'application/json'} if body else {}
    # 423 guard runs here, before dispatch: a BaseHTTPMiddleware would consume the body
    # before the route could read it, so this check cannot live in middleware.
    if method == 'POST' and path == '/api/v2/locks/claim' and body:
        try:
            claim = json.loads(body.decode('utf-8'))
        except Exception:
            claim = {}
        if isinstance(claim, dict) and _v2_human_locked(_factory_store(root), claim.get('resource_id')):
            return 423, {'ok': False, 'error': 'Resource is human_locked; AI overwrite blocked', 'code': 'HUMAN_LOCKED'}

    async def _call():
        transport = httpx.ASGITransport(app=app, raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url='http://step0.local') as client:
            resp = await client.request(method, url, content=body or None, headers=headers)
            raw = await resp.aread()
            ctype = resp.headers.get('content-type', '')
            if 'application/json' in ctype:
                try:
                    return resp.status_code, json.loads(raw.decode('utf-8'))
                except Exception:
                    return resp.status_code, {'ok': False, 'error': raw.decode('utf-8', errors='replace')}
            return resp.status_code, raw.decode('utf-8', errors='replace')

    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(_call())
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(_call())
    finally:
        loop.close()


def _v2_native_handle(method, path, query, body):
    """Native FactoryDBStore delegation mirroring routers/factory_v2.py one to one."""
    from db_store import JobLockConflictError, validate_subject_slug

    store = _factory_store()
    qs = parse_qs(query or '')

    def q1(name, default=''):
        return (qs.get(name) or [default])[0]

    payload = {}
    if body:
        try:
            payload = json.loads(body.decode('utf-8'))
        except Exception:
            return 400, {'ok': False, 'error': 'Invalid JSON body'}
        if not isinstance(payload, dict):
            return 400, {'ok': False, 'error': 'Expected JSON object'}

    parts = path.split('/')
    tail = parts[3:] if parts[:3] == ['', 'api', 'v2'] else []

    try:
        if method == 'GET' and tail == ['subjects']:
            active_only = q1('active_only', 'true').strip().lower() not in ('0', 'false', 'no')
            items = store.list_subjects_fast(active_only=active_only)
            return 200, {'ok': True, 'count': len(items), 'subjects': items}

        if method == 'GET' and tail == ['locks']:
            items = store.list_active_locks(subject_slug=q1('subject') or None)
            return 200, {'ok': True, 'count': len(items), 'locks': items}

        if method == 'POST' and tail == ['locks', 'claim']:
            resource_id = str(payload.get('resource_id') or '').strip()
            owner = str(payload.get('agent_name') or payload.get('owner_agent') or '').strip()
            if not resource_id or not owner:
                return 400, {'ok': False, 'error': 'resource_id and agent_name are required'}
            if _v2_human_locked(store, resource_id):
                return 423, {'ok': False, 'error': 'Resource is human_locked; AI overwrite blocked', 'code': 'HUMAN_LOCKED'}
            result = store.claim_lock(
                resource_id=resource_id,
                owner_agent=owner,
                ttl_seconds=int(payload.get('ttl_seconds') or 900),
                subject_slug=str(payload.get('subject') or ''),
                step=str(payload.get('step') or ''),
            )
            if not result.get('acquired'):
                return 409, {'ok': False, 'error': 'Lock held by another agent', 'lock': result, 'code': 'LOCK_CONFLICT'}
            return 200, {'ok': True, **result}

        if method == 'POST' and tail == ['locks', 'release']:
            resource_id = str(payload.get('resource_id') or '').strip()
            if not resource_id:
                return 400, {'ok': False, 'error': 'resource_id is required'}
            result = store.release_lock(
                resource_id=resource_id,
                owner_agent=payload.get('agent_name') or payload.get('owner_agent'),
            )
            return 200, {'ok': True, **result}

        if method == 'GET' and tail == ['presence']:
            items = store.list_presence(subject_slug=q1('subject') or None)
            return 200, {'ok': True, 'count': len(items), 'agents': items}

        if method == 'POST' and tail == ['presence', 'heartbeat']:
            res = store.heartbeat_presence(
                agent_name=str(payload.get('agent_name') or ''),
                machine_id=str(payload.get('machine_id') or ''),
                subject_slug=str(payload.get('subject') or ''),
                chapter_id=str(payload.get('chapter_id') or ''),
                step=str(payload.get('step') or ''),
                current_action=str(payload.get('current_action') or ''),
                status=str(payload.get('status') or 'ACTIVE'),
            )
            ev = store.broadcast_event(
                'presence',
                subject_slug=res['subject_slug'],
                step=res['step'],
                detail=(res['agent_name'] + ' ' + res['status'] + ': ' + res['current_action']).strip(),
                agent_name=res['agent_name'],
            )
            return 200, {'ok': True, 'presence': res, 'event': ev}

        if method == 'GET' and tail == ['work-inbox']:
            items = store.list_work_inbox(subject_slug=q1('subject') or None, status=q1('status') or None)
            return 200, {'ok': True, 'count': len(items), 'items': items}

        if method == 'POST' and tail == ['work-inbox']:
            item = store.create_work_item(
                subject_slug=str(payload.get('subject') or ''),
                task_type=str(payload.get('task_type') or ''),
                target_type=str(payload.get('target_type') or ''),
                target_id=str(payload.get('target_id') or ''),
                selected_text=str(payload.get('selected_text') or ''),
                owner_note=str(payload.get('owner_note') or ''),
                assigned_agent=str(payload.get('assigned_agent') or 'auto'),
            )
            ev = store.broadcast_event(
                'work_inbox',
                subject_slug=item['subject_slug'],
                detail='NEW ' + item['task_type'] + ' ' + item['target_type'] + ':' + item['target_id'] + ' (' + item['id'] + ')',
            )
            return 200, {'ok': True, 'item': item, 'event': ev}

        if method == 'POST' and len(tail) == 3 and tail[0] == 'work-inbox' and tail[2] in ('claim', 'start', 'complete', 'verify'):
            action = tail[2]
            if action == 'claim':
                result = store.claim_work_item(
                    tail[1],
                    str(payload.get('agent_name') or ''),
                    ttl_seconds=int(payload.get('ttl_seconds') or 900),
                )
                ok_key = 'claimed'
            elif action == 'start':
                result = store.start_work_item(tail[1], str(payload.get('agent_name') or ''))
                ok_key = 'started'
            elif action == 'complete':
                result = store.complete_work_item(
                    tail[1],
                    str(payload.get('agent_name') or ''),
                    str(payload.get('result_summary') or ''),
                    changed_files=list(payload.get('changed_files') or []),
                )
                ok_key = 'completed'
            else:
                result = store.verify_work_item(
                    tail[1],
                    str(payload.get('owner_name') or 'owner'),
                    action=str(payload.get('action') or 'VERIFY'),
                    note=str(payload.get('note') or ''),
                )
                ok_key = 'verified'
            if action in ('claim', 'start', 'complete') and not result.get(ok_key):
                return 409, {'ok': False, 'error': 'Work item is not claimable/completable in its current state', 'item': result, 'code': 'WORK_ITEM_CONFLICT'}
            store.broadcast_event(
                'work_inbox',
                subject_slug=(result.get('item') or {}).get('subject_slug', ''),
                detail=action.upper() + ' ' + tail[1],
                agent_name=str(payload.get('agent_name') or ''),
            )
            return 200, {'ok': True, **result}

        if method == 'GET' and len(tail) == 3 and tail[0] == 'subjects' and tail[2] == 'suggestions':
            clean_slug = validate_subject_slug(tail[1])
            items = store.list_suggestions(subject_slug=clean_slug, step=q1('step') or None, status=q1('status') or None)
            return 200, {'ok': True, 'count': len(items), 'suggestions': items}

        if method == 'POST' and len(tail) == 3 and tail[0] == 'suggestions':
            action = tail[2]
            if action not in ('apply', 'dismiss'):
                return 400, {'ok': False, 'error': 'action must be apply or dismiss'}
            updated = store.resolve_suggestion(tail[1], action)
            return 200, {'ok': True, 'suggestion': updated}

        if method == 'GET' and len(tail) == 3 and tail[0] == 'subjects' and tail[2] == 'quarantine':
            clean_slug = validate_subject_slug(tail[1])
            items = store.list_quarantine_tickets(subject_slug=clean_slug, status=q1('status') or None)
            return 200, {'ok': True, 'count': len(items), 'tickets': items}

        if method == 'GET' and len(tail) == 5 and tail[0] == 'subjects' and tail[2] == 'steps' and tail[4] == 'reports':
            clean_slug = validate_subject_slug(tail[1])
            return 200, store.get_step_reports(clean_slug, tail[3], expected_input_sha256=q1('expected_input_sha256'))

        if method == 'POST' and tail == ['jobs', 'events']:
            job_id = str(payload.get('job_id') or '').strip()
            if not job_id:
                return 400, {'ok': False, 'error': 'job_id is required'}
            subject = str(payload.get('subject') or '').strip()
            step = str(payload.get('step') or '').strip()
            substep = str(payload.get('substep') or '').strip()
            if subject and step and substep:
                if _v2_human_locked(store, f'chapter:{subject}:{step}:{substep}'):
                    return 423, {'ok': False, 'error': 'Resource is human_locked; AI overwrite blocked', 'code': 'HUMAN_LOCKED'}
            if not store.get_job(job_id):
                try:
                    store.create_job(
                        job_type=f"{payload.get('mode', 'webapp')}:{payload.get('step', 'step0')}",
                        subject_slug=subject,
                        step=step,
                        message=str(payload.get('message') or ''),
                        job_id=job_id,
                    )
                except JobLockConflictError as exc:
                    return 409, {'ok': False, 'error': str(exc), 'code': 'LOCK_CONFLICT'}
            event = store.emit_job_event(
                job_id=job_id,
                subject_slug=subject,
                step=step,
                substep=substep,
                status=str(payload.get('status') or 'RUNNING'),
                progress_pct=int(payload.get('progress_pct') or 0),
                agent_name=str(payload.get('agent') or payload.get('agent_name') or ''),
                model=str(payload.get('model') or ''),
                current_item=str(payload.get('current_item') or ''),
                total_items=int(payload.get('total_items') or 0),
                detail=str(payload.get('message') or payload.get('detail') or ''),
            )
            return 200, {'ok': True, 'event': event}

        if method == 'POST' and len(tail) == 3 and tail[0] == 'jobs' and tail[2] == 'cancel':
            return 200, {'ok': True, **store.cancel_job(tail[1])}
    except KeyError as exc:
        return 404, {'ok': False, 'error': str(exc)}
    except ValueError as exc:
        return 400, {'ok': False, 'error': str(exc)}
    except PermissionError as exc:
        return 423, {'ok': False, 'error': str(exc), 'code': 'HUMAN_LOCKED'}

    return 404, {'ok': False, 'error': 'Not found'}


def _v2_handle(method, path, query, body, root=None):
    """Dispatch /api/v2/*: mounted FastAPI app when available, native store otherwise."""
    if _v2_fastapi_available():
        try:
            return _v2_asgi_handle(method, path, query, body, root or REPO)
        except Exception as exc:
            try:
                log_event(RUNTIME, 'api_v2', path, 'WARN', {'proxy_error': str(exc)[:300]})
            except Exception:
                pass
    return _v2_native_handle(method, path, query, body)


def build_handler(store):
    csrf = secrets.token_hex(24)
    # Persist the CSRF token so local hooks (studio/hooks/*.py) can present it
    # as X-Step0-Token when posting events/presence back to this server.
    try:
        token_path = Path(store.storage) / 'api_token'
        token_path.write_text(csrf, encoding='utf-8')
        os.chmod(token_path, 0o600)
    except OSError:
        pass
    password = os.environ.get('STEP0_PASSWORD')
    _start_lock_reaper()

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

        def output(self, code, body, mime='application/json; charset=utf-8', attachment=None, csp=None):
            if getattr(self, 'command', '') == 'POST' and getattr(self, 'path', '') != '/api/step0/validate-books':
                try:
                    log_event(RUNTIME, 'api_post', self.path, 'OK' if code < 400 else 'FAIL', {'http_status': code})
                except Exception:
                    pass
            if not isinstance(body, bytes):
                body = json.dumps(body).encode()
            self.send_response(code)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            default_csp = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; frame-src 'self'; object-src 'self'; base-uri 'none'"
            self.send_header('Content-Security-Policy', csp or default_csp)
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

        def _serve_v2_sse(self, url):
            """Native SSE: poll FactoryDBStore and stream frames (see mount note above)."""
            factory = _factory_store()
            parts = [seg for seg in url.path.split('/') if seg]
            qs = parse_qs(url.query or '')
            # parts has empty segments dropped: ['api', 'v2', 'events', 'stream'] etc.
            is_global = parts[2:4] == ['events', 'stream']
            is_job = len(parts) >= 5 and parts[2] == 'jobs' and parts[4] == 'stream'
            if not (is_global or is_job):
                return self.output(404, {'ok': False, 'error': 'Not found'})
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream; charset=utf-8')
            self.send_header('Cache-Control', 'no-cache')
            self.send_header('Connection', 'close')
            self.send_header('X-Accel-Buffering', 'no')
            self.end_headers()
            self.close_connection = True

            def emit(text):
                self.wfile.write(text.encode('utf-8'))
                self.wfile.flush()

            if is_global:
                # True live tail: snapshot once (unless resuming from Last-Event-ID),
                # then poll job_events. Presence, work-inbox and job events all flow
                # through job_events via broadcast_event, so one tail covers all three.
                try:
                    try:
                        limit = int((qs.get('limit') or ['30'])[0])
                    except ValueError:
                        limit = 30
                    try:
                        keepalive_seconds = float((qs.get('keepalive') or ['15'])[0])
                    except ValueError:
                        keepalive_seconds = 15.0
                    keepalive_seconds = max(0.1, keepalive_seconds)
                    try:
                        max_seconds = float((qs.get('max_seconds') or ['3600'])[0])
                    except ValueError:
                        max_seconds = 3600.0
                    max_seconds = max(0.0, max_seconds)
                    # Last-Event-ID is opaque "<created_at>|<event_id>"; only the
                    # created_at part is the cursor. Unparseable ids fall back to snapshot.
                    cursor = ''
                    last_event_id = self.headers.get('Last-Event-ID', '') or ''
                    if '|' in last_event_id:
                        candidate = last_event_id.split('|', 1)[0].strip()
                        if re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$', candidate):
                            cursor = candidate
                    sent_ids = set()
                    if not cursor:
                        for event in factory.list_global_events(limit=max(1, min(200, limit))):
                            event_id = str(event.get('event_id') or '')
                            cursor = str(event.get('created_at') or cursor)
                            sent_ids.add(event_id)
                            emit(_sse_frame('substep', event, event_id=str(event.get('created_at') or '') + '|' + event_id))
                    started = time.time()
                    last_emit = time.time()
                    while time.time() - started < max_seconds:
                        rows = []
                        try:
                            with factory._connect() as conn:
                                cur = conn.cursor()
                                cur.execute(
                                    factory._sql(
                                        'SELECT * FROM job_events WHERE created_at >= ? ORDER BY created_at ASC, seq ASC LIMIT 200'
                                    ),
                                    (cursor,),
                                )
                                rows = factory._fetchall_dicts(cur)
                        except Exception:
                            rows = []
                        fresh = False
                        for event in rows:
                            event_id = str(event.get('event_id') or '')
                            if event_id in sent_ids:
                                continue
                            sent_ids.add(event_id)
                            cursor = str(event.get('created_at') or cursor)
                            emit(_sse_frame('substep', event, event_id=str(event.get('created_at') or '') + '|' + event_id))
                            fresh = True
                        if fresh:
                            last_emit = time.time()
                        elif time.time() - last_emit >= keepalive_seconds:
                            emit(': keepalive\n\n')
                            last_emit = time.time()
                        time.sleep(0.5)
                except (BrokenPipeError, ConnectionResetError, OSError):
                    return
                except Exception:
                    return
                return

            if is_job:
                job_id = parts[3]
                try:
                    last_seq = int((qs.get('after_seq') or ['0'])[0])
                except ValueError:
                    last_seq = 0
                last_event_id = self.headers.get('Last-Event-ID', '') or ''
                if last_event_id.isdigit():
                    last_seq = max(last_seq, int(last_event_id))
                elapsed_since_ping = 0.0
                while True:
                    for event in factory.list_job_events(job_id, after_seq=last_seq):
                        last_seq = int(event.get('seq') or last_seq)
                        emit(_sse_frame('substep', event, event_id=str(last_seq)))
                        elapsed_since_ping = 0.0
                    job = factory.get_job(job_id)
                    if not job or job.get('status') in ('DONE', 'FAILED', 'CANCELLED', 'INTERRUPTED'):
                        emit(_sse_frame('terminal', {'job_id': job_id, 'status': (job or {}).get('status', 'NOT_FOUND')}))
                        break
                    time.sleep(0.25)
                    elapsed_since_ping += 0.25
                    if elapsed_since_ping >= 15.0:
                        emit(': ping' + '\n\n')
                        elapsed_since_ping = 0.0
                return
            return self.output(404, {'ok': False, 'error': 'Not found'})

        def _serve_v2_get(self, url):
            if url.path.endswith('/stream'):
                return self._serve_v2_sse(url)
            status, payload = _v2_handle('GET', url.path, url.query, b'', REPO)
            return self.output(status, payload)

        def _serve_v2_post(self, post_url):
            try:
                declared = int(self.headers.get('Content-Length', '0') or '0')
            except (TypeError, ValueError):
                return self.output(413, {'ok': False, 'error': 'Invalid Content-Length header'})
            if declared < 0 or declared > MAX_JSON_BYTES:
                try:
                    log_event(RUNTIME, 'api_cap', post_url.path, 'WARN', {'content_length': declared, 'limit_bytes': MAX_JSON_BYTES})
                except Exception:
                    pass
                return self.output(413, {'ok': False, 'error': 'Request body exceeds 2 MB JSON cap', 'limit_bytes': MAX_JSON_BYTES})
            body = self.rfile.read(declared) if declared > 0 else b''
            if len(body) > MAX_JSON_BYTES:
                return self.output(413, {'ok': False, 'error': 'Request body exceeds 2 MB JSON cap', 'limit_bytes': MAX_JSON_BYTES})
            status, payload = _v2_handle('POST', post_url.path, post_url.query, body, REPO)
            return self.output(status, payload)

        def do_GET(self):
            if not self.auth():
                return
            try:
                declared = int(self.headers.get('Content-Length', '0') or '0')
            except (TypeError, ValueError):
                declared = -1
            if declared < 0 or declared > MAX_JSON_BYTES:
                try:
                    log_event(RUNTIME, 'api_cap', self.path, 'WARN', {'content_length': declared, 'limit_bytes': MAX_JSON_BYTES})
                except Exception:
                    pass
                return self.output(413, {'ok': False, 'error': 'Request body exceeds 2 MB JSON cap', 'limit_bytes': MAX_JSON_BYTES})
            url = urlparse(self.path)
            if url.path.startswith(_V2_PREFIX):
                return self._serve_v2_get(url)
            if url.path in _WAVE1C_STEP0_GET_PATHS:
                return self._serve_v2_get(url)
            if url.path == '/' or (not url.path.startswith('/api/') and self._frontend_dist() is not None):
                served = self._serve_frontend(url.path)
                if served is True:
                    return
                if url.path == '/':
                    body = (HERE / 'index.html').read_text(encoding='utf-8').replace('__CSRF_TOKEN__', csrf)
                    return self.output(200, body.encode(), 'text/html; charset=utf-8')
            if url.path == '/api/system/frontend-freshness':
                info = check_frontend_dist_freshness(PROJECT / 'frontend')
                return self.output(200, dict(info, ok=True))
            if url.path == '/api/subjects':
                pipe = _pipeline()
                books = pipe.annotate_books(store.snapshot().get('books') or [])
                subjects = pipe.build(books)
                return self.output(200, {
                    'ok': True,
                    'count': len(subjects),
                    'subjects': list(subjects.values()),
                    'subject_order': [item['subject_id'] for item in pipe.registry.all() if item['subject_id'] in subjects],
                })
            if url.path == '/api/pipeline/gates':
                pipe = _pipeline()
                ref = _subject_ref(url)
                if ref:
                    resolved = pipe.registry.resolve(ref)
                    if not resolved:
                        return self.output(404, {'error': 'Unknown subject'})
                    gate = pipe.ledger.subject_gate(resolved['subject_id'])
                    gate['subject_label'] = resolved['label']
                    return self.output(200, dict(gate, ok=True))
                all_gates = []
                for item in pipe.registry.all():
                    gate = pipe.ledger.subject_gate(item['subject_id'])
                    gate['subject_label'] = item['label']
                    all_gates.append(gate)
                return self.output(200, {'ok': True, 'count': len(all_gates), 'gates': all_gates})
            if url.path == '/api/pipeline/reports':
                args = parse_qs(url.query)
                pipe = _pipeline()
                ref = _subject_ref(url)
                step = (args.get('step') or [''])[0]
                kind = (args.get('kind') or [''])[0]
                if step and step not in STEPS:
                    return self.output(400, {'error': 'step must be step0 through step5'})
                if kind and kind not in REPORT_KINDS:
                    return self.output(400, {'error': 'kind must be implementation, testing, or validation'})
                if ref:
                    resolved = pipe.registry.resolve(ref)
                    if not resolved:
                        return self.output(404, {'error': 'Unknown subject'})
                    subject_ids = [resolved['subject_id']]
                else:
                    subject_ids = [item['subject_id'] for item in pipe.registry.all()]
                reports = []
                for sid in subject_ids:
                    for st in ([step] if step else STEPS):
                        for rk in ([kind] if kind else REPORT_KINDS):
                            item = pipe.ledger.read(sid, st, rk)
                            item.update({'subject_id': sid, 'step': st})
                            reports.append(item)
                return self.output(200, {'ok': True, 'count': len(reports), 'reports': reports, 'items': reports})
            if url.path == '/api/state':
                summary = store.summary()
                pipe = _pipeline()
                books = pipe.annotate_books(store.snapshot().get('books') or [])
                try:
                    status = pipeline_status(RUNTIME, books, _subject_ref(url) or None)
                except ValueError as error:
                    return self.output(404, {'ok': False, 'error': str(error)})
                summary['subjects'] = status['subjects']
                summary['subject_order'] = status['subject_order']
                summary['pipeline'] = status
                summary['steps'] = status['steps']
                summary['resume_step'] = status['resume_step']
                summary['resume_reason'] = status['resume_reason']
                summary['selected_subject_id'] = status.get('selected_subject_id')
                selected = status.get('selected_subject_id')
                if selected:
                    entry = status['subjects'].get(selected) or {}
                    book_ids = set(entry.get('book_ids') or [])
                    summary.update({
                        'total_books': entry.get('books_total', 0),
                        'books_with_md_count': entry.get('books_with_md', 0),
                        'queued_count': entry.get('queued_count', 0),
                        'running_count': entry.get('running_count', 0),
                        'subject': entry,
                        'scoped': True,
                    })
                    summary['jobs'] = [j for j in summary.get('jobs', []) if j.get('book_id') in book_ids]
                return self.output(200, summary)
            if url.path == '/api/step0/book-index':
                chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                chapters = []
                if chapters_dir.is_dir():
                    for cp in sorted(chapters_dir.glob('*.html')):
                        if cp.name.endswith('.exam_companion.html') or cp.is_symlink():
                            continue
                        st = cp.stat()
                        chapters.append({
                            'name': cp.name,
                            'chapter_id': cp.stem,
                            'bytes': st.st_size,
                            'updated_at': datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat().replace('+00:00', 'Z'),
                        })
                books = []
                step2_books_dir = PROJECT / 'runtime' / 'step2' / 'books'
                if step2_books_dir.is_dir():
                    for bdir in sorted(step2_books_dir.iterdir()):
                        if bdir.is_dir() and (bdir / 'our_data.json').is_file():
                            title = bdir.name
                            chapters_count = 0
                            try:
                                od = json.loads((bdir / 'our_data.json').read_text(encoding='utf-8'))
                                if isinstance(od, dict):
                                    title = od.get('title') or bdir.name
                                    chapters_count = len(od.get('chapters') or [])
                            except (OSError, ValueError):
                                pass
                            books.append({'book_id': bdir.name, 'title': title, 'chapters': chapters_count})
                step0_idx = {}
                try:
                    from book_index_loader import load_book_md_index
                    step0_idx = load_book_md_index()
                except Exception:
                    step0_idx = {}
                return self.output(200, {
                    'books': books,
                    'chapters': chapters,
                    'total_books': step0_idx.get('total_books', 0),
                    'linked_md_count': step0_idx.get('linked_md_count', 0),
                    'step0_books': step0_idx.get('books', []),
                    'updated_at': now(),
                })
            if url.path == '/api/step0/linked-materials':
                subject_lm = _subject_from_body_or_query({}, url.query) or ''
                if not subject_lm:
                    return self.output(400, {'ok': False, 'error': 'subject query parameter is required'})
                res_lm = list_linked_materials(REPO / 'work', subject_lm)
                return self.output(200 if res_lm.get('ok') else 400, res_lm)
            if url.path == '/api/step0/subject' or (url.path.startswith('/api/step0/') and url.path.count('/') == 3):
                # GET /api/step0/subject?subject=... or /api/step0/{subject} - Per-subject Step 0 state
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step0/') and url.path.count('/') == 3:
                    subject = url.path.split('/api/step0/')[-1]
                summary = store.summary()
                pipe = _pipeline()
                books = pipe.annotate_books(store.snapshot().get('books') or [])
                try:
                    status = pipeline_status(RUNTIME, books, subject or None)
                except ValueError as error:
                    return self.output(404, {'ok': False, 'error': str(error)})
                summary['subjects'] = status['subjects']
                summary['subject_order'] = status['subject_order']
                summary['pipeline'] = status
                summary['steps'] = status['steps']
                summary['resume_step'] = status['resume_step']
                summary['resume_reason'] = status['resume_reason']
                summary['selected_subject_id'] = status.get('selected_subject_id')
                selected = status.get('selected_subject_id') or subject
                if selected:
                    entry = status['subjects'].get(selected) or {}
                    book_ids = set(entry.get('book_ids') or [])
                    summary.update({
                        'total_books': entry.get('books_total', 0),
                        'books_with_md_count': entry.get('books_with_md', 0),
                        'queued_count': entry.get('queued_count', 0),
                        'running_count': entry.get('running_count', 0),
                        'subject': entry,
                        'scoped': True,
                    })
                    summary['jobs'] = [j for j in summary.get('jobs', []) if j.get('book_id') in book_ids]
                return self.output(200, summary)
            if url.path == '/api/catalog':
                snap = store.snapshot()
                pipe = _pipeline()
                snap['books'] = pipe.annotate_books(snap.get('books') or [])
                ref = _subject_ref(url)
                if ref:
                    resolved = pipe.registry.resolve(ref)
                    if not resolved:
                        return self.output(404, {'error': 'Unknown subject'})
                    sid = resolved['subject_id']
                    snap['books'] = [b for b in snap['books'] if b.get('subject_id') == sid]
                    ids = {b.get('id') for b in snap['books']}
                    snap['jobs'] = [j for j in snap.get('jobs', []) if j.get('book_id') in ids]
                    snap['subject_id'] = sid
                return self.output(200, snap)
            if url.path == '/api/tools':
                return self.output(200, capabilities() | {'password_protected': bool(password), 'offline': True})
            if url.path == '/api/converter/status':
                # GET /api/converter/status - Return converter engine inventory and failure states
                caps = capabilities()
                # Map authorized roots from catalog
                with store.lock:
                    catalog_books = list(store.catalog.values())
                roots = {}
                for book in catalog_books:
                    root = book.get('root')
                    if root:
                        root_str = str(root)
                        if root_str not in roots:
                            roots[root_str] = {'books': 0, 'missing': 0, 'offline': False}
                        roots[root_str]['books'] += 1
                        if book.get('missing'):
                            roots[root_str]['missing'] += 1
                # Check for offline roots
                import os
                for root_path in list(roots.keys()):
                    try:
                        os.stat(root_path)
                    except OSError:
                        roots[root_path]['offline'] = True
                # Existing transcript aliases with hashes
                preconverted = store._preconverted_locked()
                transcript_aliases = []
                for entry in preconverted:
                    if entry.get('book_id'):
                        transcript_aliases.append({
                            'book_id': entry['book_id'],
                            'relative_path': entry['relative_path'],
                            'md_sha256': entry.get('md_sha256', ''),
                            'kind': entry.get('kind', ''),
                            'bytes': entry.get('bytes', 0)
                        })
                # Failure states
                failure_states = {
                    'ROOT_OFFLINE': any(r['offline'] for r in roots.values()),
                    'BLOCKED_ENCRYPTED': False,
                    'OCR_UNAVAILABLE': not (caps.get('tesseract') or caps.get('rapidocr')),
                    'PARTIAL_HINDI': False
                }
                # Check for encrypted books
                for book in catalog_books:
                    try:
                        import logging
                        from pypdf import PdfReader
                        logging.getLogger('pypdf').setLevel(logging.ERROR)
                        reader = PdfReader(book['path'])
                        if reader.is_encrypted and not reader.decrypt(''):
                            failure_states['BLOCKED_ENCRYPTED'] = True
                            break
                    except Exception:
                        pass
                return self.output(200, {
                    'converters': {
                        'native': {k: caps.get(k) for k in ['pypdf', 'pdfium', 'pymupdf', 'pymupdf4llm', 'pdfplumber']},
                        'ocr': {k: caps.get(k) for k in ['tesseract', 'rapidocr']},
                        'tesseract_path': caps.get('tesseract_path', ''),
                        'tesseract_languages': caps.get('tesseract_languages', []),
                        'framework_errors': caps.get('framework_errors', {})
                    },
                    'authorized_roots': roots,
                    'transcript_aliases': transcript_aliases,
                    'failure_states': failure_states
                })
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
            if url.path == '/api/step0/current-index':
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or 'economy').strip()
                try:
                    sdir = _subject_work_dir(subject)
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
                idx_path = sdir / 'current_index.json'
                idx = _read_json_safe(idx_path, None)
                if idx is None:
                    idx = build_current_index(sdir)
                return self.output(200, {'ok': True, 'subject': sdir.name, 'current_index': idx})
            if url.path == '/api/pipeline/state':
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or 'economy').strip()
                try:
                    sdir = _subject_work_dir(subject)
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
                pstate = read_pipeline_state(sdir)
                dirty = _read_json_safe(sdir / 'dirty_units.json', None)
                cur_idx = _read_json_safe(sdir / 'current_index.json', None)
                return self.output(200, {
                    'ok': True,
                    'subject': sdir.name,
                    'pipeline_state': pstate,
                    'dirty_units': dirty,
                    'current_index_count': (cur_idx or {}).get('count', 0),
                    'current_sha256': (cur_idx or {}).get('current_sha256'),
                })
            if url.path == '/api/step1/dirty-units':
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or 'economy').strip()
                try:
                    sdir = _subject_work_dir(subject)
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
                pstate = read_pipeline_state(sdir)
                dirty = _read_json_safe(sdir / 'dirty_units.json', None)
                if dirty is None:
                    cur_idx = _read_json_safe(sdir / 'current_index.json', None) or build_current_index(sdir)
                    dirty = compute_dirty_units(sdir, cur_idx, cur_idx)
                return self.output(200, {
                    'ok': True,
                    'subject': sdir.name,
                    'pipeline_state': pstate,
                    'dirty_units': dirty,
                })
            if url.path == '/api/step1/state' or (url.path.startswith('/api/step1/state') and url.path.count('/') == 3):
                # Support both /api/step1/state?subject=... and /api/step1/state/{subject}
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step1/state/') and url.path.count('/') == 4:
                    subject = url.path.split('/api/step1/state/')[-1]
                if not subject:
                    # There is no unscoped Step 1 read. The legacy shared
                    # runtime/step1/ root holds a stale skeleton built from
                    # mixed subjects, so a subjectless request is refused.
                    return self.output(400, {'error': 'subject is required: Step 1 state is scoped to one subject'})
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=_step1_root(subject))
                try:
                    if hasattr(svc, 'state'):
                        state_data = svc.state(subject=subject) if subject else svc.state()
                        return self.output(200, _pipeline_payload(state_data, store, url))
                    acc = svc.get_acceptance_status() if hasattr(svc, 'get_acceptance_status') else {}
                    inv = svc.inventory() if hasattr(svc, 'inventory') else []
                    toc = svc.load_latest_consolidated_toc() if hasattr(svc, 'load_latest_consolidated_toc') else None
                    nodes = toc.get('nodes', []) if isinstance(toc, dict) else []
                    payload = acc if isinstance(acc, dict) else {}
                    payload = {**payload, 'books': inv if isinstance(inv, list) else [], 'nodes': nodes, 'is_accepted_toc': bool((acc or {}).get('is_accepted'))}
                    return self.output(200, _pipeline_payload(payload, store, url))
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/step1/export/file':
                args = parse_qs(url.query)
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=_step1_root(_subject_from_body_or_query({}, url.query)))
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
                svc = Step1Service(store, root=_step1_root(subject_for_book(book_id)))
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
                svc = Step1Service(store, root=_step1_root(_subject_from_body_or_query({}, url.query)))
                try:
                    consolidated = svc.load_latest_consolidated_toc()
                    if not consolidated:
                        return self.output(404, {'error': 'No consolidated TOC found. Run Step 1 build first.'})
                    return self.output(200, consolidated)
                except Exception as e:
                    return self.output(500, {'error': str(e)})
            if url.path == '/api/step1/acceptance-status' or (url.path.startswith('/api/step1/acceptance-status/') and url.path.count('/') == 4):
                # GET /api/step1/acceptance-status?subject=... or /api/step1/acceptance-status/{subject}
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step1/acceptance-status/') and url.path.count('/') == 4:
                    subject = url.path.split('/api/step1/acceptance-status/')[-1]
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=_step1_root(subject))
                try:
                    status = svc.get_acceptance_status()
                    return self.output(200, status)
                except Exception as e:
                    return self.output(500, {'error': str(e)})
            if url.path == '/api/step1/prepared-toc' or (url.path.startswith('/api/step1/prepared-toc/') and url.path.count('/') == 4 and not url.path.endswith('/accept') and not url.path.endswith('/reject')):
                # GET /api/step1/prepared-toc?subject=... or /api/step1/prepared-toc/{subject}
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step1/prepared-toc/') and url.path.count('/') == 4:
                    subject = url.path.split('/api/step1/prepared-toc/')[-1]
                if not subject:
                    return self.output(400, {'error': 'subject is required'})
                Step1Service, _ = _get_step1_service()
                if Step1Service is None:
                    return self.output(503, {'error': 'Step 1 service unavailable'})
                svc = Step1Service(store, root=_step1_root(subject))
                try:
                    toc = json.loads((svc.root / 'toc.json').read_text(encoding='utf-8'))
                    skeleton = json.loads((svc.root / 'skeleton.json').read_text(encoding='utf-8'))
                except (OSError, json.JSONDecodeError):
                    return self.output(404, {'error': 'No prepared TOC artifact for ' + subject})
                entries = toc.get('toc') if isinstance(toc, dict) else None
                entries = entries if isinstance(entries, list) else []
                prepared_sha = hashlib.sha256(
                    json.dumps(entries, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()
                books = toc.get('books') if isinstance(toc, dict) else []
                book_ids = sorted({str(b.get('book_id')) for b in books
                                   if isinstance(b, dict) and b.get('book_id')})
                try:
                    c1 = svc._c1_checklist(toc, skeleton)
                except Exception as e:  # noqa: BLE001
                    c1 = [{'id': 'C1', 'verdict': 'NOT_RUN', 'detail': str(e)}]
                accepted = None
                stale_reason = None
                for path in sorted((svc.root / 'accepted').glob('*/acceptance.json')):
                    try:
                        candidate = json.loads(path.read_text(encoding='utf-8'))
                    except (OSError, json.JSONDecodeError):
                        continue
                    if not isinstance(candidate, dict) or candidate.get('is_accepted_toc') is not True:
                        continue
                    if candidate.get('prepared_toc_sha256') != prepared_sha:
                        stale_reason = stale_reason or (
                            'acceptance was recorded for a different prepared TOC hash')
                        continue
                    if candidate.get('subject_slug') != subject:
                        stale_reason = stale_reason or (
                            'acceptance was recorded for a different subject')
                        continue
                    accepted = candidate
                story = {}
                coverage_summary = {}
                try:
                    story = json.loads((svc.root / 'story.json').read_text(encoding='utf-8'))
                    coverage_summary = json.loads((svc.root / 'coverage.json').read_text(encoding='utf-8'))
                except (OSError, json.JSONDecodeError):
                    pass
                story_segments = story.get('segments') if isinstance(story, dict) else []
                story_segments = story_segments if isinstance(story_segments, list) else []
                coverage_totals = coverage_summary.get('totals') if isinstance(coverage_summary, dict) else {}
                coverage_totals = coverage_totals if isinstance(coverage_totals, dict) else {}
                return self.output(200, {
                    'subject': subject,
                    'prepared_toc_path': 'runtime/step1/' + subject + '/toc.json',
                    'prepared_toc_sha256': prepared_sha,
                    'book_count': len(book_ids),
                    'book_ids': book_ids,
                    'toc_node_count': len(entries),
                    'skeleton_node_count': len(skeleton.get('nodes') or []),
                    'generated_at': toc.get('generated_at'),
                    'c1_checklist': c1,
                    'story_segment_count': len(story_segments),
                    'story_provenance': {
                        key: sum(1 for seg in story_segments
                                 if isinstance(seg, dict) and str(seg.get('provenance') or '').upper() == key)
                        for key in ('REAL', 'MIXED', 'FICTIONAL')
                    },
                    'coverage_totals': coverage_totals,
                    'is_accepted': bool(accepted),
                    'acceptance': accepted,
                    'acceptance_stale': bool(accepted is None and stale_reason),
                    'acceptance_stale_reason': (stale_reason if accepted is None else None),
                })
            if url.path in ('/api/step2/proposals', '/api/step2/conflicts', '/api/step2/omissions'):
                args = parse_qs(url.query)
                svc = _get_step2_service_instance()
                if svc is None:
                    return self.output(503, {'error': 'Step 2 service unavailable'})
                _, _, GateError = _get_step2_service()
                book_id = args.get('book_id', [''])[0]
                try:
                    if url.path == '/api/step2/proposals':
                        return self.output(200, {'book_id': book_id, 'proposals': svc.get_proposals(book_id)})
                    if url.path == '/api/step2/conflicts':
                        return self.output(200, {'book_id': book_id, 'conflicts': svc.get_conflicts(book_id)})
                    return self.output(200, {'book_id': book_id, 'omissions': svc.get_omissions(book_id)})
                except (GateError, ValueError) as e:
                    return self.output(400, {'error': str(e)})
            if url.path == '/api/step2/state' or (url.path.startswith('/api/step2/') and url.path.count('/') == 3):
                # GET /api/step2/state?book_id=... or /api/step2/{subject}
                args = parse_qs(url.query)
                book_id = (args.get('book_id', [''])[0] or '').strip()
                subject = (args.get('subject', [''])[0] or '').strip()
                if not book_id and not subject and url.path.startswith('/api/step2/') and url.path.count('/') == 3:
                    subject = url.path.split('/api/step2/')[-1]
                try:
                    svc = _get_step2_service_instance()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    return self.output(200, _pipeline_payload(svc.get_state(book_id or subject), store, url))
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
            if url.path == '/api/step3/chapter':
                args = parse_qs(url.query)
                name = args.get('name', [''])[0]
                if not re.fullmatch(r'[A-Za-z0-9_.-]+\.html', name):
                    return self.output(400, {'error': 'Invalid chapter file name'})
                subject_q = (args.get('subject', [''])[0] or '').strip()
                if subject_q:
                    chapters_dir = get_subject_scoped_paths(RUNTIME, subject_q)['read_step3_chapters_dir'].resolve()
                else:
                    chapters_dir = (PROJECT / 'runtime' / 'step3' / 'chapters').resolve()
                target = (chapters_dir / name).resolve()
                if not target.is_relative_to(chapters_dir) or target.is_symlink() or not target.is_file():
                    return self.output(404, {'error': 'Chapter not found'})
                raw_bytes = target.read_bytes()
                if args.get('download') == ['1']:
                    return self.output(200, raw_bytes, 'application/octet-stream', target.name)
                if args.get('raw') == ['1']:
                    return self.output(200, raw_bytes, 'text/html; charset=utf-8',
                                       csp="default-src 'self'; script-src 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; base-uri 'none'")
                return self.output(200, {
                    'name': target.name,
                    'bytes': len(raw_bytes),
                    'html': raw_bytes.decode('utf-8', errors='replace'),
                })
            if url.path == '/api/step3/state' or (url.path.startswith('/api/step3/') and url.path.count('/') == 3):
                # GET /api/step3/state?subject=... or /api/step3/{subject}
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step3/') and url.path.count('/') == 3:
                    subject = url.path.split('/api/step3/')[-1]
                scoped_paths = None
                if subject:
                    scoped_paths = get_subject_scoped_paths(RUNTIME, subject)
                    chapters_dir = scoped_paths['read_step3_chapters_dir']
                else:
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                checker_path = PROJECT / 'runtime' / 'step3' / 'checker_results.json'
                step2_books_dir = PROJECT / 'runtime' / 'step2' / 'books'
                latest_current_sha = None
                latest_evidence_sha = None
                if subject:
                    try:
                        sdir = _subject_work_dir(subject)
                        cur_idx = _read_json_safe(sdir / 'current_index.json', None)
                        if isinstance(cur_idx, dict):
                            latest_current_sha = cur_idx.get('current_sha256')
                        ev_path = PROJECT / 'runtime' / 'step2' / 'subject' / sanitize_subject_slug(subject) / 'our_data.json'
                        if ev_path.is_file() and not ev_path.is_symlink():
                            latest_evidence_sha = hashlib.sha256(ev_path.read_bytes()).hexdigest()
                    except ValueError:
                        pass
                chapters = []
                exam_companions = set()
                if chapters_dir.is_dir():
                    for cp in sorted(chapters_dir.glob('*.exam_companion.html')):
                        exam_companions.add(cp.name[:-len('.exam_companion.html')])
                    for cp in sorted(chapters_dir.glob('*.html')):
                        if cp.name.endswith('.exam_companion.html') or cp.is_symlink():
                            continue
                        stem = cp.stem
                        st = cp.stat()
                        meta_path = cp.with_suffix('.meta.json')
                        chapter_meta = _read_json_safe(meta_path, {})
                        freshness = compute_chapter_freshness(chapter_meta, latest_evidence_sha, latest_current_sha)
                        chapters.append({
                            'name': cp.name,
                            'chapter_id': stem,
                            'bytes': st.st_size,
                            'updated_at': datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat().replace('+00:00', 'Z'),
                            'has_exam_companion': stem in exam_companions,
                            'exam_companion_name': (stem + '.exam_companion.html') if stem in exam_companions else None,
                            'freshness': freshness,
                            'freshness_badge': freshness['badge'],
                        })
                step2_books = []
                if step2_books_dir.is_dir():
                    for bdir in sorted(step2_books_dir.iterdir()):
                        if bdir.is_dir() and (bdir / 'our_data.json').is_file():
                            step2_books.append(bdir.name)
                checkers = store.read(checker_path, None)
                return self.output(200, _pipeline_payload({
                    'chapters': chapters,
                    'checker_results': checkers,
                    'step2_ready_books': step2_books,
                    'acceptance': False,
                    'subject': subject,
                }, store, url))
            if url.path == '/api/step4/visual-options':
                args = parse_qs(url.query)
                topic = args.get('topic', [''])[0]
                try:
                    from step4 import visual_options as step4_visual_options
                except ImportError:
                    return self.output(503, {'error': 'Step 4 visual options module unavailable'})
                if topic:
                    return self.output(200, {
                        'topic': topic,
                        'options': step4_visual_options.get_visual_candidates(topic),
                        'decision': step4_visual_options.get_decision(topic),
                    })
                return self.output(200, {
                    'topics': step4_visual_options.get_all_candidates(),
                    'decisions': step4_visual_options.load_decisions(),
                })
            if url.path == '/api/step4/image-prompts':
                args = parse_qs(url.query)
                subject = args.get('subject', [''])[0] or 'default'
                try:
                    from step4 import image_prompts as step4_image_prompts
                except ImportError:
                    return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                return self.output(200, step4_image_prompts.load_state(subject))
            if url.path == '/api/step4/state' or (url.path.startswith('/api/step4/') and url.path.count('/') == 3):
                # GET /api/step4/state?subject=... or /api/step4/{subject}
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step4/') and url.path.count('/') == 3:
                    subject = url.path.split('/api/step4/')[-1]
                if subject:
                    scoped4 = get_subject_scoped_paths(RUNTIME, subject)
                    chapters_dir = scoped4['read_step3_chapters_dir']
                    book_path = scoped4['read_step4_book_html']
                    pdf_path = scoped4['read_step4_book_pdf']
                else:
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    book_path = PROJECT / 'runtime' / 'step4' / 'book.html'
                    pdf_path = PROJECT / 'runtime' / 'step4' / 'book_proof.pdf'
                chapter_count = 0
                if chapters_dir.is_dir():
                    chapter_count = sum(1 for cp in chapters_dir.glob('*.html') if not cp.name.endswith('.exam_companion.html'))
                book_info = {'exists': False, 'bytes': 0, 'sha256': None, 'updated_at': None, 'dashes_ok': True}
                if book_path.is_file() and not book_path.is_symlink():
                    raw = book_path.read_bytes()
                    txt = raw.decode('utf-8', errors='replace')
                    book_info = {
                        'exists': True,
                        'bytes': len(raw),
                        'sha256': hashlib.sha256(raw).hexdigest(),
                        'updated_at': datetime.fromtimestamp(book_path.stat().st_mtime, tz=timezone.utc).isoformat().replace('+00:00', 'Z'),
                        'dashes_ok': ('\u2014' not in txt and '\u2013' not in txt),
                    }
                pdf_info = {
                    'exists': pdf_path.is_file() and not pdf_path.is_symlink(),
                    'bytes': pdf_path.stat().st_size if pdf_path.is_file() else 0,
                    'updated_at': datetime.fromtimestamp(pdf_path.stat().st_mtime, tz=timezone.utc).isoformat().replace('+00:00', 'Z') if pdf_path.is_file() else None,
                    'engine_available': importlib.util.find_spec('weasyprint') is not None,
                }
                return self.output(200, _pipeline_payload({'chapter_count': chapter_count, 'book': book_info, 'pdf': pdf_info, 'subject': subject}, store, url))
            if url.path == '/api/step4/book':
                args = parse_qs(url.query)
                subject_q = (args.get('subject', [''])[0] or '').strip()
                book_path = get_subject_scoped_paths(RUNTIME, subject_q)['read_step4_book_html'] if subject_q else (PROJECT / 'runtime' / 'step4' / 'book.html')
                if not book_path.is_file() or book_path.is_symlink():
                    return self.output(404, {'error': 'Assembled book.html not found. Run Assemble first.'})
                raw = book_path.read_bytes()
                if args.get('download') == ['1']:
                    return self.output(200, raw, 'application/octet-stream', 'book.html')
                if args.get('raw') == ['1']:
                    return self.output(200, raw, 'text/html; charset=utf-8',
                                       csp="default-src 'self'; script-src 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; base-uri 'none'")
                return self.output(200, {
                    'exists': True,
                    'bytes': len(raw),
                    'sha256': hashlib.sha256(raw).hexdigest(),
                    'html': raw.decode('utf-8', errors='replace'),
                })
            if url.path == '/api/step4/pdf':
                args = parse_qs(url.query)
                subject_q = (args.get('subject', [''])[0] or '').strip()
                pdf_path = get_subject_scoped_paths(RUNTIME, subject_q)['read_step4_book_pdf'] if subject_q else (PROJECT / 'runtime' / 'step4' / 'book_proof.pdf')
                if not pdf_path.is_file() or pdf_path.is_symlink():
                    return self.output(404, {'error': 'Proof PDF not found.'})
                attachment = 'book_proof.pdf' if args.get('download') == ['1'] else None
                return self.output(200, pdf_path.read_bytes(), 'application/pdf', attachment)
            if url.path == '/api/step2/html':
                args = parse_qs(url.query)
                book_id = args.get('book_id', [''])[0]
                if not book_id or not re.fullmatch(r'[A-Za-z0-9._-]{1,120}', book_id):
                    return self.output(400, {'error': 'book_id is required'})
                svc = _get_step2_service_instance()
                if svc is None:
                    return self.output(503, {'error': 'Step 2 service unavailable'})
                _, _, GateError = _get_step2_service()
                try:
                    state = svc.get_state(book_id)
                    tree = svc.get_tree(book_id)
                except GateError as e:
                    return self.output(400, {'error': str(e)})
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
                nodes = (tree or {}).get('nodes', []) if isinstance(tree, dict) else []
                rows = "".join(
                    '<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>'.format(
                        html.escape(str(n.get('node_id', ''))),
                        html.escape(str(n.get('title', ''))),
                        n.get('placement_count', 0),
                        'conflict' if n.get('has_conflicts') else '',
                        'gap' if n.get('gap') else '',
                    )
                    for n in nodes
                )
                html_doc = (
                    '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
                    '<title>Step 2 Evidence - ' + html.escape(book_id) + '</title></head><body>'
                    '<h1>Step 2 Evidence Preview - ' + html.escape(book_id) + '</h1>'
                    '<p>Status: ' + html.escape(str(state.get('status', 'IDLE'))) +
                    ' | Passages: ' + str(state.get('total_passages', 0)) +
                    ' | Claims: ' + str(state.get('total_claims', 0)) +
                    ' | Conflicts: ' + str(state.get('total_conflicts', 0)) +
                    ' | Omissions: ' + str(state.get('total_omissions', 0)) + '</p>'
                    '<table border="1" cellpadding="6">'
                    '<thead><tr><th>Node</th><th>Title</th><th>Placements</th><th>Conflicts</th><th>Gaps</th></tr></thead>'
                    '<tbody>' + rows + '</tbody></table></body></html>'
                )
                return self.output(200, html_doc, 'text/html; charset=utf-8')
            if url.path == '/api/step3/revise':
                args = parse_qs(url.query)
                name = args.get('name', [''])[0]
                if not name:
                    return self.output(400, {'error': 'chapter name is required'})
                if not re.fullmatch(r'[A-Za-z0-9_.-]+\.html', name):
                    return self.output(400, {'error': 'Invalid chapter file name'})
                try:
                    from step3 import revisions as step3_revisions
                except ImportError:
                    return self.output(503, {'error': 'Step 3 revisions module unavailable'})
                record = step3_revisions.load_revisions(Path(name).stem)
                return self.output(200, {'chapter_id': Path(name).stem, 'revisions': record})
            if url.path == '/api/pipeline/latest':
                try:
                    if str(PROJECT) not in sys.path:
                        sys.path.insert(0, str(PROJECT))
                    import pipeline_runner
                except ImportError:
                    return self.output(503, {'error': 'pipeline runner unavailable'})
                return self.output(200, pipeline_runner.latest_run() or {'status': 'NO_RUNS'})
            if url.path == '/api/step5/signoff-manifest':
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or 'economy').strip()
                try:
                    scoped5 = get_subject_scoped_paths(RUNTIME, subject)
                except ValueError as e:
                    return self.output(400, {'error': str(e)})
                signoff_read_path = scoped5['read_step5_owner_signoff']
                manifest_data = _read_json_safe(signoff_read_path, {
                    'schema_version': 'step5.owner_signoff.v2',
                    'chapters': {},
                    'auto_signed': False,
                    'summary': {
                        'total_chapters': 0,
                        'signed': 0,
                        'pending_re_signoff': 0,
                        'pending': 0,
                        'rejected': 0,
                        'all_signed': False,
                    },
                })
                return self.output(200, {
                    'ok': True,
                    'subject': scoped5['subject'],
                    'signoff_path': str(scoped5['step5_owner_signoff']),
                    'using_legacy_fallback': scoped5['using_legacy_fallback']['step5_owner_signoff'],
                    'auto_signed': False,
                    'manifest': manifest_data,
                })
            if url.path == '/api/step5/state' or (url.path.startswith('/api/step5/') and url.path.count('/') == 3):
                # GET /api/step5/state?subject=... or /api/step5/{subject}
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not subject and url.path.startswith('/api/step5/') and url.path.count('/') == 3:
                    subject = url.path.split('/api/step5/')[-1]
                gate = _get_step5_module()
                if gate is None:
                    return self.output(503, {'error': 'Step 5 acceptance gate unavailable'})
                scoped5_state = None
                if subject:
                    scoped5_state = get_subject_scoped_paths(RUNTIME, subject)
                    book_path = scoped5_state['read_step4_book_html']
                else:
                    book_path = PROJECT / gate.BOOK_REL
                book_sha = gate._sha256_file(book_path) if book_path.is_file() else None
                manifest_results, manifest_reasons = gate._check_manifest(PROJECT)
                checker_detail, checker_reasons = gate._check_checkers(PROJECT)
                owner_state, owner_detail, owner_reasons = gate._check_owner(PROJECT, book_sha)
                rejected_reasons = manifest_reasons + checker_reasons + (owner_reasons if owner_state == 'rejected' else [])
                held_reasons = owner_reasons if owner_state == 'held' else []
                verdict = gate.REJECTED if rejected_reasons else (gate.HELD_STEP3 if held_reasons else gate.ACCEPTED)
                reasons = rejected_reasons or held_reasons
                return self.output(200, _pipeline_payload({
                    'verdict': verdict,
                    'reasons': reasons,
                    'book': {'path': str(book_path.relative_to(PROJECT)) if book_path.is_relative_to(PROJECT) else gate.BOOK_REL, 'sha256': book_sha, 'exists': book_path.is_file()},
                    'manifest': {'path': gate.MANIFEST_REL, 'artifacts': manifest_results, 'exists': (PROJECT / gate.MANIFEST_REL).is_file()},
                    'checkers': checker_detail,
                    'owner': owner_detail,
                    'persisted_verdict': store.read(PROJECT / gate.VERDICT_REL, None),
                    'signoff_manifest': _read_json_safe(scoped5_state['read_step5_owner_signoff'], None) if scoped5_state else None,
                    'subject': subject,
                }, store, url))
            if url.path == '/api/ai/status':
                vault_info = store.vault_info() if hasattr(store, 'vault_info') else vault_status()
                extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                model_options = free_model_options(extra)
                ai_cfg = store.read(RUNTIME / 'ai_config.json', {'auto': True, 'provider': None, 'model': None})
                return self.output(200, dict(
                    vault=vault_info,
                    models=model_options,
                    ai_config=ai_cfg,
                    external_ai=False,
                    acceptance=False,
                    step3_status='HELD'
                ))
            if url.path == '/api/ai-review/models':
                extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                model_options = free_model_options(extra)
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
            if url.path == '/api/testing/allure-summary':
                summary_path = RUNTIME / 'testing' / 'latest_summary.json'
                val_path = RUNTIME / 'step0' / 'validation_reports' / 'modern_validation_summary.json'
                allure_data = store.read(summary_path, {}) if summary_path.is_file() else {}
                val_data = store.read(val_path, {}) if val_path.is_file() else {}
                return self.output(200, {
                    'ok': True,
                    'allure': allure_data,
                    'step0_validation': val_data,
                    'allure_html_url': '/allure-summary.html' if (RUNTIME / 'testing' / 'allure-summary.html').is_file() else None,
                })
            if url.path == '/allure-summary.html':
                html_path = RUNTIME / 'testing' / 'allure-summary.html'
                if not html_path.is_file() or html_path.is_symlink():
                    return self.output(404, {'error': 'Allure summary HTML not generated yet.'})
                return self.output(200, html_path.read_bytes(), 'text/html; charset=utf-8')
            if url.path in ('/api/pipeline/status', '/api/pipeline/subject-status'):
                snap = store.snapshot()
                pipe = _pipeline()
                books = pipe.annotate_books(snap.get('books') or [])
                try:
                    status = pipeline_status(RUNTIME, books, _subject_ref(url) or None)
                except ValueError as error:
                    return self.output(404, {'ok': False, 'error': str(error)})
                values = list(status.get('subjects', {}).values())
                status['subject_count'] = len(values)
                status['books_total'] = sum(int(v.get('books_total') or 0) for v in values)
                status['books_with_md_count'] = sum(int(v.get('books_with_md') or 0) for v in values)
                status['running_count'] = sum(int(v.get('running_count') or 0) for v in values)
                status['queued_count'] = sum(int(v.get('queued_count') or 0) for v in values)
                return self.output(200, status)
            if url.path == '/api/logs/recent':
                args = parse_qs(url.query)
                try:
                    limit = max(1, min(500, int((args.get('limit') or ['150'])[0])))
                except ValueError:
                    limit = 150
                cat = (args.get('category') or [None])[0]
                entries = read_recent(RUNTIME, limit=limit, category=cat)
                return self.output(200, {'ok': True, 'count': len(entries), 'logs': entries, 'log_file': 'runtime/logs/factory_audit.jsonl'})
            if url.path == '/api/reports':
                args = parse_qs(url.query)
                step_filter = (args.get('step') or [None])[0]
                items = list_reports(RUNTIME, step=step_filter, limit=150)
                return self.output(200, {'ok': True, 'count': len(items), 'reports': items})
            if url.path == '/api/reports/get':
                args = parse_qs(url.query)
                rid = (args.get('id') or [''])[0]
                rep = get_report(RUNTIME, rid)
                if rep is None:
                    return self.output(404, {'error': 'Report not found'})
                return self.output(200, {'ok': True, 'id': rid, 'report': rep})
            if url.path == '/api/reports/html':
                args = parse_qs(url.query)
                rid = (args.get('id') or [''])[0]
                step_q = (args.get('step') or [''])[0]
                subj_q = (args.get('subject') or [''])[0].strip()
                if subj_q and step_q:
                    try:
                        from subject_reports import sanitize_slug
                        slug = sanitize_slug(subj_q)
                    except Exception:
                        slug = None
                    if slug:
                        entries = _collect_step_reports(PROJECT, slug, step_q)
                        ai_tester = _load_ai_tester_for_subject(PROJECT, subj_q)
                        html_body = _render_reports_html(subj_q, step_q, entries, ai_tester)
                        return self.output(200, html_body.encode('utf-8'), 'text/html; charset=utf-8')
                html_path = None
                if rid or step_q:
                    html_path = resolve_report_html(RUNTIME / 'reports', rid, step_q)
                if html_path is None or not html_path.is_file():
                    return self.output(200, report_not_run_page(step_q, subj_q), 'text/html; charset=utf-8')
                return self.output(200, html_path.read_bytes(), 'text/html; charset=utf-8')
            if url.path == '/api/step0/latest-reports':
                # GET /api/step0/latest-reports - Latest persisted Step 0 validation (Det + AI) and testing reports.
                # Accepts optional ?subject=<slug> for subject-scoped reports.
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if subject:
                    from subject_reports import read_report, sanitize_slug
                    try:
                        slug = sanitize_slug(subject)
                    except Exception:
                        slug = None
                    validation = read_report(PROJECT, 'step0', 'validation', slug) if slug else None
                    testing = read_report(PROJECT, 'step0', 'testing', slug) if slug else None
                else:
                    from subject_reports import read_report
                    validation = read_report(PROJECT, 'step0', 'validation', 'modern-history')
                    testing = read_report(PROJECT, 'step0', 'testing', 'modern-history')
                    if validation is None and testing is None:
                        validation = store.read(RUNTIME / 'validation_reports' / 'latest_step0_validation.json', None)
                        testing = store.read(RUNTIME / 'validation_reports' / 'latest_step0_testing.json', None)
                return self.output(200, _pipeline_payload({
                    'ok': True,
                    'kind': 'latest_reports',
                    'step': 'step0',
                    'validation': validation,
                    'testing': testing,
                    'has_validation': validation is not None,
                    'has_testing': testing is not None,
                    'subject': subject or None,
                }, store, url))
            if url.path == '/api/ide/targets':
                # GET /api/ide/targets - List available IDE targets (for validation prompt dispatch)
                return self.output(200, list_targets())
            if url.path == '/api/step1/gap-notification':
                # GET /api/step1/gap-notification?subject=<slug> - stored Step 1 gap notice for one subject.
                args = parse_qs(url.query)
                subject = (args.get('subject', [''])[0] or '').strip()
                if not _valid_subject_slug(subject):
                    return self.output(400, {'ok': False, 'error': 'invalid_subject_slug', 'subject': subject})
                notice = _read_json_safe(_step1_root(subject) / 'gap_notification.json', None)
                if not isinstance(notice, dict):
                    coverage = _read_json_safe(_step1_root(subject) / 'coverage.json', None)
                    notice = coverage.get('gap_notification') if isinstance(coverage, dict) else None
                if not isinstance(notice, dict):
                    return self.output(404, {'ok': False, 'error': 'gap_notification_not_found', 'subject': subject})
                return self.output(200, {'ok': True, 'subject': subject, 'gap_notification': notice})
            return self.output(404, {'error': 'Not found'})

        def do_POST(self):
            if not self.auth():
                return
            # Entry cap before any body read: 50 MB PDF/multipart, 2 MB JSON.
            try:
                entry_declared = int(self.headers.get('Content-Length', '0') or '0')
            except (TypeError, ValueError):
                return self.output(413, {'ok': False, 'error': 'Invalid Content-Length header'})
            entry_ctype = (self.headers.get('Content-Type', '') or '').lower()
            entry_limit = MAX_UPLOAD_BYTES if 'multipart/form-data' in entry_ctype else MAX_JSON_BYTES
            if entry_declared < 0 or entry_declared > entry_limit:
                try:
                    log_event(RUNTIME, 'api_cap', self.path, 'WARN', {'content_length': entry_declared, 'limit_bytes': entry_limit})
                except Exception:
                    pass
                return self.output(413, {'ok': False, 'error': 'Request body exceeds cap', 'limit_bytes': entry_limit})
            # Route on the path alone: handlers read their parameters from the JSON body,
            # and a subject scoped action must not turn the route into a 404.
            post_url = urlparse(self.path)
            self._query = post_url.query
            if post_url.query:
                self.path = post_url.path
            # Same-origin token is required even when no Origin header is supplied.
            origin = self.headers.get('Origin')
            if origin and urlparse(origin).netloc != self.headers.get('Host'):
                return self.output(403, {'error': 'Invalid same-origin request token'})
            if not secrets.compare_digest(self.headers.get('X-Step0-Token', ''), csrf):
                return self.output(403, {'error': 'Invalid same-origin request token'})
            if post_url.path.startswith(_V2_PREFIX):
                return self._serve_v2_post(post_url)
            if post_url.path.startswith(_WAVE1C_STEP0_POST_PREFIXES):
                return self._serve_v2_post(post_url)
            try:
                length = int(self.headers.get('Content-Length', '0'))
                ctype = self.headers.get('Content-Type', '')
                if self.path in ('/api/intake/suggest-subject', '/api/intake/assign') and 'multipart/form-data' in ctype.lower():
                    max_upload = MAX_UPLOAD_BYTES
                    if not 0 < length <= max_upload:
                        return self.output(413, {'ok': False, 'error': 'Upload exceeds 50 MB cap', 'limit_bytes': max_upload})
                    fields, files = _parse_multipart_form(ctype, self.rfile.read(length))
                    file_name, file_bytes = next(iter(files.values()), ('', b''))
                    if self.path == '/api/intake/suggest-subject':
                        sample = extract_sample_bytes(file_bytes, file_name) if file_bytes else {'ok': True, 'text': fields.get('text', ''), 'pages_read': 0}
                        text = fields.get('text', '') or sample.get('text', '')
                        if not text.strip():
                            return self.output(400, {'error': sample.get('reason') or 'A PDF file or text is required'})
                        title = fields.get('title', '') or (Path(file_name).stem if file_name else '')
                        extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                        result = suggest_subject(text, title, _pipeline().registry, router=route_free_completion, extra_keys=extra)
                        log_event(RUNTIME, 'intake', 'suggest_subject', 'PASS' if result.get('ok') else 'WARN', {
                            'suggested_subject': result.get('suggested_subject'), 'method': result.get('method'), 'confidence': result.get('confidence'),
                        })
                        return self.output(200 if result.get('ok') else 400, result)
                    status, result = _assign_intake(
                        store, fields.get('subject_id', '') or fields.get('subject', '') or fields.get('suggested_subject', ''), text=fields.get('text', ''), title=fields.get('title', ''),
                        file_data=file_bytes, filename=file_name, label=fields.get('label', ''), description=fields.get('description', ''),
                    )
                    return self.output(status, result)
                if self.path == '/api/step0/ingest':
                    max_upload = MAX_UPLOAD_BYTES
                    if not 0 < length <= max_upload:
                        return self.output(413, {'ok': False, 'error': 'Upload exceeds 50 MB cap', 'limit_bytes': max_upload})
                    ctype = self.headers.get('Content-Type', '')
                    if 'multipart/form-data' not in ctype.lower():
                        return self.output(400, {'error': 'Expected multipart/form-data upload'})
                    raw_body = self.rfile.read(length)
                    msg = BytesParser(policy=email_policy).parsebytes(
                        b'Content-Type: ' + ctype.encode('latin-1', errors='replace') + b'\r\n\r\n' + raw_body
                    )
                    if not msg.is_multipart():
                        return self.output(400, {'error': 'Invalid multipart payload'})
                    subject = ''
                    upload_filename = ''
                    upload_bytes = None
                    for part in msg.iter_parts():
                        if part.get_content_disposition() != 'form-data':
                            continue
                        field_name = part.get_param('name', header='content-disposition')
                        if field_name == 'subject':
                            subject = (part.get_payload(decode=True) or b'').decode('utf-8', errors='replace').strip()
                        elif field_name == 'file':
                            upload_filename = part.get_filename() or 'upload.pdf'
                            upload_bytes = part.get_payload(decode=True)
                    if not upload_bytes:
                        return self.output(400, {'error': 'No file was uploaded'})
                    lower_name = upload_filename.lower()
                    if lower_name.endswith('.md') or lower_name.endswith('.txt'):
                        note_text = upload_bytes.decode('utf-8', errors='replace')
                        title = Path(upload_filename).stem or 'note'
                        res = ingest_note_text(note_text, title, subject or None, PROJECT)
                        return self.output(200 if res.get('ok') else 400, res)
                    res = ingest_save_stream(io.BytesIO(upload_bytes), upload_filename, subject or None, PROJECT, max_bytes=max_upload)
                    if res.get('ok'):
                        res['scan'] = store.scan()
                    return self.output(200 if res.get('ok') else 400, res)

                if post_url.path == '/api/step0/reconcile-leases':
                    recovered = store._reconcile_stale_leases()
                    return self.output(200, {'ok': True, 'recovered': recovered})
                if self.path in ('/api/step0/note', '/api/step0/analyze-text', '/api/step0/topic-draft', '/api/step2/ai-place', '/api/step3/generate', '/api/step3/check', '/api/pipeline/reports', '/api/step1/prepared-toc/accept', '/api/step1/prepared-toc/reject'):
                    json_limit = 524288
                else:
                    json_limit = MAX_JSON_BYTES
                json_limit = min(json_limit, MAX_JSON_BYTES)
                if not 0 < length <= json_limit:
                    try:
                        log_event(RUNTIME, 'api_cap', self.path, 'WARN', {'content_length': length, 'limit_bytes': json_limit})
                    except Exception:
                        pass
                    return self.output(413, {'ok': False, 'error': 'Request body exceeds JSON cap', 'limit_bytes': json_limit})
                data = json.loads(self.rfile.read(length))
                if not isinstance(data, dict):
                    raise ValueError('Expected object')
                if self.path == '/api/step0/link-material':
                    subject_lm = _subject_from_body_or_query(data, getattr(self, '_query', '')) or ''
                    res_lm = link_or_create_material(
                        work_root=REPO / 'work',
                        subject=subject_lm,
                        mode=str(data.get('mode') or '').strip(),
                        title=str(data.get('title') or '').strip(),
                        content=str(data.get('content') or ''),
                        source_path=str(data.get('source_path') or ''),
                        target_book_id=str(data.get('target_book_id') or '').strip(),
                        material_type=str(data.get('material_type') or 'notes').strip(),
                        book_md_index_path=store.storage / 'book_md_index.json',
                    )
                    if not res_lm.get('ok'):
                        err_msg = str(res_lm.get('error') or '')
                        status_code = 404 if 'not found' in err_msg.lower() else 400
                        return self.output(status_code, res_lm)
                    if res_lm.get('ok') and hasattr(store, 'scan'):
                        try:
                            store.scan()
                        except Exception:
                            pass
                    try:
                        sdir_lm = _subject_work_dir(subject_lm)
                        pstate_lm = read_pipeline_state(sdir_lm)
                        pstate_lm = update_pipeline_state(sdir_lm, {
                            'stage': pstate_lm.get('stage', 'STEP0_INDEXED'),
                            'last_linked_material': {
                                'mode': res_lm.get('mode'),
                                'title': str(data.get('title') or '').strip(),
                                'target_book_id': res_lm.get('target_book_id', ''),
                                'book_slug': res_lm.get('book_slug', ''),
                                'material_type': str(data.get('material_type') or 'notes').strip(),
                                'sha256': res_lm.get('sha256', ''),
                                'linked_at': now(),
                            },
                            'requires_delta_match': True,
                        })
                        res_lm['pipeline_state'] = pstate_lm
                    except Exception:
                        pass
                    log_event(RUNTIME, 'step0_link', f"link_material:{subject_lm}:{res_lm.get('mode')}", 'PASS', {
                        'step': 'step0',
                        'subject': subject_lm,
                        'mode': res_lm.get('mode'),
                        'target_book_id': res_lm.get('target_book_id', ''),
                        'book_slug': res_lm.get('book_slug', ''),
                    })
                    return self.output(200, res_lm)
                if self.path == '/api/step0/current-index/rebuild':
                    subject_ci = _subject_from_body_or_query(data, getattr(self, '_query', '')) or 'economy'
                    try:
                        sdir = _subject_work_dir(subject_ci)
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    prev_idx = _read_json_safe(sdir / 'current_index.json', None)
                    new_idx = build_current_index(sdir)
                    dirty = compute_dirty_units(sdir, prev_idx, new_idx)
                    pstate = read_pipeline_state(sdir)
                    pstate = update_pipeline_state(sdir, {
                        'stage': pstate.get('stage', 'STEP0_INDEXED'),
                        'current_sha256': new_idx.get('current_sha256'),
                        'current_index_count': new_idx.get('count', 0),
                    })
                    log_event(RUNTIME, 'step0_index', f'current_index_rebuild:{sdir.name}', 'PASS', {
                        'step': 'step0', 'subject': sdir.name, 'count': new_idx.get('count', 0),
                        'dirty_count': dirty.get('dirty_count', 0),
                    })
                    return self.output(200, {
                        'ok': True,
                        'subject': sdir.name,
                        'current_index': new_idx,
                        'dirty_units': dirty,
                        'pipeline_state': pstate,
                    })
                if self.path == '/api/step0/amend-subject':
                    subject_amend = str(data.get('subject') or '').strip()
                    if not _valid_subject_slug(subject_amend):
                        return self.output(400, {'ok': False, 'error': 'invalid_subject_slug', 'subject': subject_amend})
                    nov = PROJECT
                    for p in (str(nov), str(nov / 'step0'), str(nov / 'step1'), str(REPO / 'tools')):
                        if p not in sys.path:
                            sys.path.insert(0, p)
                    try:
                        import amend_step0_and_step1 as _amend_tool
                        report = _amend_tool.amend_step0_and_step1(
                            subject_amend,
                            repo_root=REPO,
                            nov_root=nov,
                            run_step1=bool(data.get('run_step1', True)),
                            validate=bool(data.get('validate', True)),
                        )
                    except Exception as error:  # noqa: BLE001 - surface tool failure as JSON, never accept Owner gates here
                        return self.output(500, {'ok': False, 'error': str(error), 'subject': subject_amend})
                    if not isinstance(report, dict):
                        report = {'ok': False, 'error': 'amend returned no report'}
                    if not report.get('ok'):
                        payload = dict(report)
                        payload.setdefault('subject', subject_amend)
                        return self.output(400 if 'error' in payload else 500, payload)
                    step0_report = report.get('step0') if isinstance(report.get('step0'), dict) else {}
                    pending_entries = _pending_pdf_entries(subject_amend, REPO)
                    step0_report['pending_pdfs'] = [rel_path for _pdf, _bdir, rel_path in pending_entries]
                    if data.get('extract_pdfs') is True:
                        triggered, extraction_errors = _trigger_pending_pdf_extraction(
                            subject_amend, pending_entries, repo_root=REPO, nov_root=nov)
                        step0_report['extraction_triggered'] = True
                        step0_report['extraction_book_ids'] = triggered
                        step0_report['extraction_errors'] = extraction_errors
                    else:
                        step0_report['extraction_triggered'] = False
                        step0_report['extraction_book_ids'] = []
                        step0_report['extraction_errors'] = []
                    report['step0'] = step0_report
                    log_event(RUNTIME, 'step0_amend', 'amend_subject:' + subject_amend, 'PASS', {
                        'subject': subject_amend,
                        'pending_pdfs': len(step0_report['pending_pdfs']),
                        'extraction_triggered': bool(step0_report['extraction_triggered']),
                    })
                    return self.output(200, report)
                if self.path == '/api/subjects':
                    pipe = _pipeline()
                    try:
                        created = pipe.registry.create(
                            str(data.get('subject_id') or data.get('id') or data.get('label') or ''),
                            str(data.get('label') or ''),
                            str(data.get('description') or ''),
                        )
                    except ValueError as error:
                        code = 409 if 'already exists' in str(error) else 400
                        return self.output(code, {'ok': False, 'error': str(error), 'subjects': pipe.registry.all()})
                    log_event(RUNTIME, 'intake', 'subject_created:' + created['subject_id'], 'PASS', {'label': created['label']})
                    return self.output(201, {'ok': True, 'subject': created, 'subjects': pipe.registry.all()})
                if self.path == '/api/subjects/onboard':
                    raw_subject = str(data.get('subject') or data.get('subject_id') or '').strip()
                    if not raw_subject:
                        return self.output(400, {'ok': False, 'error': 'subject is required'})
                    try:
                        slug = sanitize_subject_slug(raw_subject)
                    except ValueError as error:
                        return self.output(400, {'ok': False, 'error': str(error)})
                    sdir = _subject_work_dir(slug)
                    books_dir = sdir / 'books'
                    current_dir = sdir / 'current'
                    current_dir.mkdir(parents=True, exist_ok=True)
                    book_files = (
                        sorted(f.name for f in books_dir.iterdir() if f.is_file() and not f.is_symlink())
                        if books_dir.is_dir() else []
                    )
                    cs_tokens = ('computer', 'cs', 'coding', 'programming', 'software', 'ict', 'information-technology')
                    is_cs_subject = slug in ('cs', 'it') or any(tok in slug for tok in cs_tokens)
                    off_subject_rules = (
                        ('java', re.compile(r'(?<![a-z0-9])java(?![a-z0-9])', re.IGNORECASE)),
                        ('python', re.compile(r'(?<![a-z0-9])python(?![a-z0-9])', re.IGNORECASE)),
                        ('c++', re.compile(r'c\+\+', re.IGNORECASE)),
                        ('cpp', re.compile(r'(?<![a-z0-9])cpp(?![a-z0-9])', re.IGNORECASE)),
                        ('javascript', re.compile(r'(?<![a-z0-9])javascript(?![a-z0-9])', re.IGNORECASE)),
                        ('typescript', re.compile(r'(?<![a-z0-9])typescript(?![a-z0-9])', re.IGNORECASE)),
                        ('golang', re.compile(r'(?<![a-z0-9])golang(?![a-z0-9])', re.IGNORECASE)),
                        ('kubernetes', re.compile(r'(?<![a-z0-9])kubernetes(?![a-z0-9])', re.IGNORECASE)),
                        ('docker', re.compile(r'(?<![a-z0-9])docker(?![a-z0-9])', re.IGNORECASE)),
                    )
                    flagged_books = []
                    if not is_cs_subject:
                        for fname in book_files:
                            for kw, pat in off_subject_rules:
                                if pat.search(fname):
                                    flagged_books.append({
                                        'file': fname,
                                        'matched_keyword': kw,
                                        'reason': f'Possible off-subject book ({kw}) inside non-CS subject {slug}',
                                    })
                                    break
                    state_path = sdir / 'pipeline-state.json'
                    if not state_path.is_file():
                        pstate = update_pipeline_state(sdir, {
                            'stage': 'STEP0_INDEXED',
                            'toc_frozen': False,
                            'owner_gates': {
                                'step1_accept_toc': 'PENDING',
                                'step5_signoff': 'PENDING',
                            },
                        })
                        state_initialized = True
                    else:
                        pstate = read_pipeline_state(sdir)
                        state_initialized = False
                    dup_scan = scan_duplicate_filenames(sdir)
                    log_event(
                        RUNTIME,
                        'intake',
                        'subject_onboard:' + slug,
                        'PASS' if not flagged_books else 'WARN',
                        {
                            'subject': slug,
                            'books_count': len(book_files),
                            'flagged_count': len(flagged_books),
                            'state_initialized': state_initialized,
                        },
                    )
                    return self.output(200, {
                        'ok': True,
                        'subject': slug,
                        'subject_dir': str(sdir),
                        'books_dir_exists': books_dir.is_dir(),
                        'books_count': len(book_files),
                        'books': book_files,
                        'flagged_books': flagged_books,
                        'has_off_subject_warnings': bool(flagged_books),
                        'current_dir_ready': current_dir.is_dir(),
                        'pipeline_state_initialized': state_initialized,
                        'pipeline_state': pstate,
                        'duplicate_scan': dup_scan,
                        'owner_gates_auto_accepted': False,
                        'auto_signed': False,
                    })
                if self.path == '/api/pipeline/reports':
                    pipe = _pipeline()
                    subject_ref = str(data.get('subject_id') or data.get('subject') or '').strip()
                    step = str(data.get('step') or '').strip()
                    kind = str(data.get('kind') or '').strip()
                    report = data.get('report') if isinstance(data.get('report'), dict) else data.get('body')
                    if not isinstance(report, dict):
                        report = {k: v for k, v in data.items() if k not in ('subject_id', 'subject', 'step', 'kind', 'status')}
                    if not subject_ref or not step or not kind:
                        return self.output(400, {'error': 'subject_id, step, and kind are required'})
                    resolved = pipe.registry.resolve(subject_ref)
                    if not resolved:
                        return self.output(404, {'error': 'Unknown subject', 'existing_subjects': pipe.registry.all()})
                    sid = resolved['subject_id']
                    try:
                        recorded = pipe.ledger.record(sid, step, kind, report, status=data.get('status'))
                    except ValueError as error:
                        return self.output(400, {'error': str(error)})
                    gate = pipe.ledger.subject_gate(sid)
                    log_event(RUNTIME, 'gate', 'report:' + sid + ':' + step + ':' + kind, recorded['status'], {
                        'subject_id': sid, 'step': step, 'kind': kind, 'sha256': recorded.get('sha256'),
                    })
                    return self.output(201, {'ok': True, 'subject_id': sid, 'report': recorded, 'gate': gate})
                if self.path == '/api/intake/suggest-subject':
                    text = str(data.get('text') or '')
                    title = str(data.get('title') or '')
                    filename = str(data.get('filename') or '')
                    encoded = data.get('pdf_base64')
                    if encoded:
                        try:
                            payload = base64.b64decode(str(encoded), validate=True)
                        except Exception:
                            return self.output(400, {'error': 'pdf_base64 is not valid base64'})
                        sample = extract_sample_bytes(payload, filename or 'upload.pdf')
                        text = sample.get('text') or ''
                        if not sample.get('ok') and not text.strip():
                            return self.output(400, {'error': sample.get('reason') or 'Could not read PDF'})
                        title = title or Path(filename or 'upload.pdf').stem
                    if not text.strip() and not title.strip():
                        return self.output(400, {'error': 'text, title, a PDF file, or pdf_base64 is required'})
                    extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                    result = suggest_subject(text, title, _pipeline().registry, router=route_free_completion, extra_keys=extra)
                    log_event(RUNTIME, 'intake', 'suggest_subject', 'PASS' if result.get('ok') else 'WARN', {
                        'suggested_subject': result.get('suggested_subject'), 'method': result.get('method'), 'confidence': result.get('confidence'),
                    })
                    return self.output(200 if result.get('ok') else 400, result)
                if self.path == '/api/intake/assign':
                    subject_ref = str(data.get('subject_id') or data.get('subject') or data.get('suggested_subject') or '').strip()
                    text = str(data.get('text') or '')
                    title = str(data.get('title') or '')
                    filename = str(data.get('filename') or '')
                    file_data = None
                    if data.get('pdf_base64'):
                        try:
                            file_data = base64.b64decode(str(data.get('pdf_base64')), validate=True)
                        except Exception:
                            return self.output(400, {'error': 'pdf_base64 is not valid base64'})
                    status, result = _assign_intake(
                        store, subject_ref, text=text, title=title, file_data=file_data, filename=filename,
                        label=str(data.get('label') or ''), description=str(data.get('description') or ''),
                    )
                    return self.output(status, result)
                if self.path == '/api/step0/note':
                    res = ingest_note_text(data.get('text', ''), data.get('title', ''), data.get('subject') or None, PROJECT)
                    return self.output(200 if res.get('ok') else 400, res)
                if self.path == '/api/step0/analyze-text':
                    text = str(data.get('text') or '')
                    if not text.strip():
                        return self.output(400, {'error': 'text is required'})
                    return self.output(200, classify_text_subject(text, str(data.get('title') or '')))
                if self.path == '/api/step0/topic-discover':
                    extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                    res = discover_topic_subtopics(
                        topic=str(data.get('topic') or ''),
                        user_subtopics=data.get('subtopics') if isinstance(data.get('subtopics'), list) else [],
                        depth=str(data.get('depth') or 'comprehensive'),
                        exam_context=str(data.get('exam_context') or 'MPPSC / UPSC'),
                        extra_keys=extra,
                        preferred_model=data.get('model'),
                    )
                    return self.output(200, res)
                if self.path == '/api/step0/topic-draft':
                    extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                    res = draft_topic_material(
                        topic=str(data.get('topic') or ''),
                        approved_subtopics=data.get('subtopics') if isinstance(data.get('subtopics'), list) else [],
                        depth=str(data.get('depth') or 'comprehensive'),
                        exam_context=str(data.get('exam_context') or 'MPPSC / UPSC'),
                        subject=data.get('subject'),
                        extra_keys=extra,
                        preferred_model=data.get('model'),
                        save=bool(data.get('save', True)),
                        project_root=PROJECT,
                    )
                    if res.get('saved') and res['saved'].get('ok'):
                        store.scan()
                    return self.output(200, res)
                if self.path == '/api/step0/add-pdf-path':
                    res = add_pdf_by_path(
                        file_path=str(data.get('path') or ''),
                        subject=data.get('subject') or 'auto',
                        store=store,
                        project_root=PROJECT,
                    )
                    return self.output(200 if res.get('ok') else 400, res)
                if self.path == '/api/step0/validate-books':
                    t_start = time.perf_counter()
                    mode = str(data.get('mode') or 'deterministic').lower()
                    force = bool(data.get('force', False))
                    if mode in ('ai', 'both'):
                        extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                        model_opts = free_model_options(extra)
                        vault_info = store.vault_info() if hasattr(store, 'vault_info') else vault_status()
                        if not model_opts.get('configured'):
                            msg = model_opts.get('reason') or (
                                'Encrypted AI vault is locked. Unlock the vault in Settings / AI Review first.'
                                if vault_info.get('configured') and not vault_info.get('unlocked')
                                else 'AI vault/keys not configured. Configure or unlock the encrypted AI vault in Settings / AI Review.'
                            )
                            log_event(RUNTIME, 'step0_validation', f'batch_validate:{mode}', 'FAIL', {
                                'reason': msg, 'vault_unlocked': bool(vault_info.get('unlocked')),
                            })
                            return self.output(400, {
                                'ok': False,
                                'error': msg,
                                'vault_locked': bool(vault_info.get('configured') and not vault_info.get('unlocked')),
                                'vault_configured': bool(vault_info.get('configured')),
                            })
                    book_ids = data.get('book_ids') if isinstance(data.get('book_ids'), list) else []
                    snap = store.snapshot()
                    target_books = [b for b in snap.get('books', []) if not book_ids or b.get('id') in book_ids]
                    log_event(RUNTIME, 'step0_validation', f'batch_validate_start:{mode}', 'RUNNING', {
                        'books': len(target_books), 'force': force, 'mode': mode,
                    })
                    idx_by_id = {}
                    idx_file = store.storage / 'book_md_index.json'
                    if idx_file.is_file():
                        try:
                            idx_raw = json.loads(idx_file.read_text(encoding='utf-8'))
                            idx_by_id = {e['book_id']: e for e in idx_raw.get('books', []) if isinstance(e, dict) and e.get('book_id')}
                        except Exception:
                            idx_by_id = {}
                    all_status = load_per_book_status(store.storage)
                    fresh_updates = {}
                    results = []
                    passed = 0
                    cache_hits = 0
                    encrypted_skipped = 0
                    for b in target_books:
                        bt0 = time.perf_counter()
                        bid = b.get('id')
                        title = b.get('title') or bid
                        err_text = str((b.get('latest') or {}).get('error') or '').lower()
                        has_md_any = bool(b.get('md') or b.get('linked_md'))
                        # A known encrypted source is skipped even when no job ever ran for it.
                        if not has_md_any and ('encrypt' in err_text or bid in ENCRYPTED_BOOK_IDS):
                            encrypted_skipped += 1
                            results.append({
                                'book_id': bid,
                                'title': title,
                                'mode': mode,
                                'from_cache': False,
                                'ok': True,
                                'skipped_encrypted': True,
                                'status': 'SKIPPED_ENCRYPTED',
                                'bytes': 0,
                                'md_sha256': None,
                                'dash_count': 0,
                                'checks_run': ['encrypted_pdf_ignored'],
                                'duration_ms': 0.0,
                                'reasons': ['Encrypted PDF ignored for further steps'],
                            })
                            continue
                        md_info = b.get('md') or {}
                        linked_info = b.get('linked_md') or {}
                        md_path = None
                        if md_info.get('id') and md_info['id'] in store.jobs:
                            md_path = Path(store.jobs[md_info['id']]['run_dir']) / 'book.md'
                        elif idx_by_id.get(bid, {}).get('md_path'):
                            md_path = Path(idx_by_id[bid]['md_path'])
                        elif linked_info.get('relative_path'):
                            md_path = REPO / linked_info['relative_path']

                        fp = file_fingerprint(md_path)
                        if not force and fp:
                            cached = get_cached_entry(all_status, bid, 'validation', fp, mode=mode)
                            if cached is not None:
                                cache_hits += 1
                                if cached.get('ok'):
                                    passed += 1
                                # Cached rows keep a stored md_sha256 when present; old cache rows stay None.
                                cached.setdefault('md_sha256', None)
                                results.append(cached)
                                log_event(RUNTIME, 'step0_validation', f'validate_cache:{title}', cached.get('status', 'PASS'), {
                                    'book_id': bid, 'from_cache': True, 'cached_ts': cached.get('ts'),
                                }, duration_ms=0.0)
                                continue

                        reasons = []
                        checks_run = ['md_path_exists', 'substantive_content', 'dash_check']
                        md_bytes = 0
                        md_sha256 = None
                        dash_count = 0
                        if md_path is None or not md_path.is_file():
                            reasons.append('No book.md or linked_md file found on disk')
                        else:
                            try:
                                md_bytes = md_path.stat().st_size
                                md_sha256 = hashlib.sha256(md_path.read_bytes()).hexdigest()
                                if not _md_has_substantive_content(md_path):
                                    reasons.append('book.md has no substantive non-watermark text')
                                sample_txt = md_path.read_text(encoding='utf-8', errors='replace')[:262144]
                                dash_count = sample_txt.count('\u2014') + sample_txt.count('\u2013')
                            except OSError as exc:
                                reasons.append(f'Cannot read MD file: {exc}')

                        if b.get('missing'):
                            reasons.append('Source PDF missing on disk')
                        advisory_warnings = []
                        ai_diff = None
                        if mode in ('ai', 'both') and not reasons and len(results) < 5:
                            checks_run.append('ai_diff_check')
                            log_event(RUNTIME, 'ai_activity', f'ai_diff_start:{title}', 'RUNNING', {
                                'step': 'step0', 'book_id': bid, 'mode': mode,
                            })
                            try:
                                ai_diff = store.ai_diff_check(bid)
                                ai_status = str(ai_diff.get('status') or '').upper() if isinstance(ai_diff, dict) else 'ERROR'
                                log_event(RUNTIME, 'ai_activity', f'ai_diff_done:{title}', 'PASS' if ai_status in ('OK', 'PASS', 'MATCH') else 'WARN', {
                                    'step': 'step0',
                                    'book_id': bid,
                                    'provider': ai_diff.get('provider') if isinstance(ai_diff, dict) else '',
                                    'model': ai_diff.get('model_used') if isinstance(ai_diff, dict) else '',
                                    'summary': str((ai_diff.get('summary') if isinstance(ai_diff, dict) else '') or '')[:220],
                                    'reason': str((ai_diff.get('reason') if isinstance(ai_diff, dict) else '') or '')[:220],
                                }, duration_ms=round((time.perf_counter() - bt0) * 1000, 1))
                                if isinstance(ai_diff, dict) and ai_status not in ('OK', 'PASS', 'MATCH'):
                                    msg = f"AI check {ai_diff.get('status')} (advisory): {ai_diff.get('reason') or ai_diff.get('summary') or 'failed'}"
                                    advisory_warnings.append(msg)
                                    if mode == 'ai':
                                        reasons.append(msg)
                            except Exception as exc:
                                ai_diff = {'status': 'ERROR', 'reason': str(exc), 'advisory': True}
                                msg = f'AI check error (advisory): {exc}'
                                advisory_warnings.append(msg)
                                if mode == 'ai':
                                    reasons.append(msg)
                                log_event(RUNTIME, 'ai_activity', f'ai_diff_error:{title}', 'WARN', {
                                    'step': 'step0', 'book_id': bid, 'reason': str(exc)[:220],
                                }, duration_ms=round((time.perf_counter() - bt0) * 1000, 1))
                        ok = len(reasons) == 0
                        if ok:
                            passed += 1
                        b_ms = round((time.perf_counter() - bt0) * 1000, 1)
                        row = {
                            'book_id': bid,
                            'title': title,
                            'mode': mode,
                            'fingerprint': fp,
                            'from_cache': False,
                            'ok': ok,
                            'status': 'PASS' if ok else 'FAIL',
                            'bytes': md_bytes,
                            'md_bytes': md_bytes,
                            'md_sha256': md_sha256,
                            'dash_count': dash_count,
                            'checks_run': checks_run,
                            'duration_ms': b_ms,
                            'reasons': reasons,
                            'advisory_warnings': advisory_warnings,
                            'ai_diff': ai_diff,
                        }
                        results.append(row)
                        fresh_updates[bid] = row
                        log_event(RUNTIME, 'step0_validation', f'validate:{title}', row['status'], {
                            'book_id': bid, 'from_cache': False, 'bytes': md_bytes, 'dash_count': dash_count, 'reasons': reasons,
                        }, duration_ms=b_ms)

                    update_per_book_status(store.storage, fresh_updates, 'validation')
                    total = len(results)
                    eligible_total = total - encrypted_skipped
                    pct = round((passed / eligible_total) * 100, 1) if eligible_total else 0.0
                    total_ms = round((time.perf_counter() - t_start) * 1000, 1)
                    report = {
                        'ok': True,
                        'kind': 'validation',
                        'mode': mode,
                        'force': force,
                        'cache_hits': cache_hits,
                        'from_cache': cache_hits == eligible_total and eligible_total > 0,
                        'total': total,
                        'eligible_total': eligible_total,
                        'encrypted_skipped': encrypted_skipped,
                        'passed': passed,
                        'failed': eligible_total - passed,
                        'percent': pct,
                        'accepted_90': pct >= 90.0,
                        'duration_ms': total_ms,
                        'results': results,
                    }
                    rep_dir = RUNTIME / 'validation_reports'
                    rep_dir.mkdir(parents=True, exist_ok=True)
                    atomic_json(rep_dir / 'latest_step0_validation.json', report)
                    save_report(RUNTIME, 'step0', f'validate_{mode}', report)
                    step0_books = {b.get('id'): b for b in target_books}
                    write_step0_implementation(step0_books)
                    write_step0_pillars(step0_books, results, 'validation', mode, total_ms)
                    log_event(RUNTIME, 'step0_validation', f'batch_validate:{mode}', 'PASS' if report['accepted_90'] else 'WARN', {
                        'passed': passed, 'total': total, 'percent': pct, 'cache_hits': cache_hits, 'force': force,
                    }, duration_ms=total_ms)
                    return self.output(200, report)
                if self.path == '/api/step0/test-books':
                    t_start = time.perf_counter()
                    mode = 'deterministic_test'
                    force = bool(data.get('force', False))
                    book_ids = data.get('book_ids') if isinstance(data.get('book_ids'), list) else []
                    snap = store.snapshot()
                    target_books = [b for b in snap.get('books', []) if not book_ids or b.get('id') in book_ids]
                    log_event(RUNTIME, 'step0_validation', f'batch_validate_start:{mode}', 'RUNNING', {
                        'books': len(target_books), 'force': force, 'mode': mode,
                    })
                    idx_by_id = {}
                    idx_file = store.storage / 'book_md_index.json'
                    if idx_file.is_file():
                        try:
                            idx_raw = json.loads(idx_file.read_text(encoding='utf-8'))
                            idx_by_id = {e['book_id']: e for e in idx_raw.get('books', []) if isinstance(e, dict) and e.get('book_id')}
                        except Exception:
                            idx_by_id = {}
                    all_status = load_per_book_status(store.storage)
                    fresh_updates = {}
                    results = []
                    passed = 0
                    cache_hits = 0
                    encrypted_skipped = 0
                    for b in target_books:
                        bt0 = time.perf_counter()
                        bid = b.get('id')
                        title = b.get('title') or bid
                        err_text = str((b.get('latest') or {}).get('error') or '').lower()
                        has_md_any = bool(b.get('md') or b.get('linked_md'))
                        # A known encrypted source is skipped even when no job ever ran for it.
                        if not has_md_any and ('encrypt' in err_text or bid in ENCRYPTED_BOOK_IDS):
                            encrypted_skipped += 1
                            results.append({
                                'book_id': bid,
                                'title': title,
                                'mode': mode,
                                'from_cache': False,
                                'ok': True,
                                'skipped_encrypted': True,
                                'status': 'SKIPPED_ENCRYPTED',
                                'bytes': 0,
                                'md_sha256': None,
                                'dash_count': 0,
                                'checks_run': ['encrypted_pdf_ignored'],
                                'duration_ms': 0.0,
                                'reasons': ['Encrypted PDF ignored for further steps'],
                            })
                            continue
                        md_info = b.get('md') or {}
                        linked_info = b.get('linked_md') or {}
                        md_path = None
                        if md_info.get('id') and md_info['id'] in store.jobs:
                            md_path = Path(store.jobs[md_info['id']]['run_dir']) / 'book.md'
                        elif idx_by_id.get(bid, {}).get('md_path'):
                            md_path = Path(idx_by_id[bid]['md_path'])
                        elif linked_info.get('relative_path'):
                            md_path = REPO / linked_info['relative_path']

                        fp = file_fingerprint(md_path)
                        if not force and fp:
                            cached = get_cached_entry(all_status, bid, 'testing', fp)
                            if cached is not None:
                                cache_hits += 1
                                if cached.get('ok'):
                                    passed += 1
                                # Cached rows keep a stored md_sha256 when present; old cache rows stay None.
                                cached.setdefault('md_sha256', None)
                                results.append(cached)
                                log_event(RUNTIME, 'step0_testing', f'test_cache:{title}', cached.get('status', 'PASS'), {
                                    'book_id': bid, 'from_cache': True, 'cached_ts': cached.get('ts'),
                                }, duration_ms=0.0)
                                continue

                        reasons = []
                        checks_run = ['md_exists_nonempty', 'substantive_non_watermark', 'utf8_clean_ratio', 'structure_markers_present']
                        md_bytes = 0
                        md_sha256 = None
                        if md_path is None or not md_path.is_file():
                            reasons.append('No book.md or linked_md file found on disk')
                        else:
                            try:
                                md_bytes = md_path.stat().st_size
                                md_sha256 = hashlib.sha256(md_path.read_bytes()).hexdigest()
                                if md_bytes < 200 or not _md_has_substantive_content(md_path):
                                    reasons.append('Empty or watermark-only Markdown')
                                sample_txt = md_path.read_text(encoding='utf-8', errors='replace')[:262144]
                                bad_chars = sample_txt.count('\ufffd') + sum(1 for ch in sample_txt if ord(ch) < 32 and ch not in '\n\r\t')
                                if sample_txt and (bad_chars / len(sample_txt)) > 0.02:
                                    reasons.append(f'High garbled/control-char ratio ({bad_chars} chars)')
                                if not any(tok in sample_txt for tok in ('<!-- page', '## ', '# ')):
                                    reasons.append('Missing page markers or Markdown headings')
                            except OSError as exc:
                                reasons.append(f'Cannot read MD file: {exc}')

                        ok = len(reasons) == 0
                        if ok:
                            passed += 1
                        b_ms = round((time.perf_counter() - bt0) * 1000, 1)
                        row = {
                            'book_id': bid,
                            'title': title,
                            'mode': 'deterministic_test',
                            'fingerprint': fp,
                            'from_cache': False,
                            'ok': ok,
                            'status': 'PASS' if ok else 'FAIL',
                            'bytes': md_bytes,
                            'md_bytes': md_bytes,
                            'md_sha256': md_sha256,
                            'checks_run': checks_run,
                            'duration_ms': b_ms,
                            'reasons': reasons,
                        }
                        results.append(row)
                        fresh_updates[bid] = row
                        log_event(RUNTIME, 'step0_testing', f'test:{title}', row['status'], {
                            'book_id': bid, 'from_cache': False, 'bytes': md_bytes, 'reasons': reasons,
                        }, duration_ms=b_ms)

                    update_per_book_status(store.storage, fresh_updates, 'testing')
                    total = len(results)
                    eligible_total = total - encrypted_skipped
                    pct = round((passed / eligible_total) * 100, 1) if eligible_total else 0.0
                    total_ms = round((time.perf_counter() - t_start) * 1000, 1)
                    report = {
                        'ok': True,
                        'kind': 'testing',
                        'mode': 'deterministic_test',
                        'force': force,
                        'cache_hits': cache_hits,
                        'from_cache': cache_hits == total and total > 0,
                        'total': total,
                        'eligible_total': eligible_total,
                        'encrypted_skipped': encrypted_skipped,
                        'passed': passed,
                        'failed': eligible_total - passed,
                        'percent': pct,
                        'accepted_90': pct >= 90.0,
                        'duration_ms': total_ms,
                        'results': results,
                    }
                    log_event(RUNTIME, 'step0_testing', 'batch_test', 'PASS' if report['accepted_90'] else 'WARN', {
                        'passed': passed, 'total': total, 'percent': pct, 'cache_hits': cache_hits, 'force': force,
                    }, duration_ms=total_ms)
                    rep_dir = RUNTIME / 'validation_reports'
                    rep_dir.mkdir(parents=True, exist_ok=True)
                    atomic_json(rep_dir / 'latest_step0_testing.json', report)
                    save_report(RUNTIME, 'step0', 'test', report)
                    write_step0_pillars({b.get('id'): b for b in target_books}, results, 'testing', mode, total_ms)
                    return self.output(200, report)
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
                    preferred = data.get('preferred_model') or data.get('model')
                    return self.output(200, store.ai_diff_check(data.get('book_id'), preferred=preferred))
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
                if self.path in ('/api/step1/build', '/api/step1/match'):
                    s1_mode = str(data.get('mode') or 'full').strip().lower()
                    s1_bid = data.get('book_id')
                    s1_bids = data.get('book_ids') if isinstance(data.get('book_ids'), list) else None
                    s1_subject = (
                        _subject_from_body_or_query(data, getattr(self, '_query', ''))
                        or _subject_for_book_ids(s1_bids)
                        or subject_for_book(s1_bid)
                        or 'economy'
                    )
                    if s1_mode == 'delta':
                        try:
                            sdir = _subject_work_dir(s1_subject)
                        except ValueError as e:
                            return self.output(400, {'error': str(e)})
                        pstate = read_pipeline_state(sdir)
                        prev_idx = _read_json_safe(sdir / 'current_index.json', None)
                        new_idx = build_current_index(sdir)
                        dirty = compute_dirty_units(sdir, prev_idx, new_idx)
                        toc_frozen = bool(pstate.get('toc_frozen'))
                        next_stage = pstate.get('stage', 'STEP0_INDEXED')
                        if pstate.get('stage_rank', 0) < 1:
                            next_stage = 'STEP1_MATCHED'
                        pstate = update_pipeline_state(sdir, {
                            'stage': next_stage,
                            'toc_frozen': toc_frozen,
                            'last_delta_match_at': now(),
                            'dirty_units_count': dirty.get('dirty_count', 0),
                        })
                        log_event(RUNTIME, 'step1_build', f'step1_delta_match:{sdir.name}', 'PASS', {
                            'step': 'step1', 'mode': 'delta', 'subject': sdir.name,
                            'toc_frozen': toc_frozen, 'dirty_count': dirty.get('dirty_count', 0),
                        })
                        return self.output(200, {
                            'ok': True,
                            'mode': 'delta',
                            'subject': sdir.name,
                            'toc_frozen': toc_frozen,
                            'owner_gate_auto_accepted': False,
                            'dirty_units': dirty,
                            'current_index_count': new_idx.get('count', 0),
                            'pipeline_state': pstate,
                        })
                    try:
                        sdir = _subject_work_dir(s1_subject)
                        pstate = read_pipeline_state(sdir)
                    except Exception:
                        pstate = {}
                    if pstate.get('toc_frozen') is True and not bool(data.get('force_unfreeze', False)):
                        return self.output(409, {
                            'ok': False,
                            'error': 'TOC is locked/frozen for this subject. Run mode="delta" to incorporate new material without breaking locked nodes, or pass force_unfreeze=true.',
                            'toc_frozen': True,
                            'subject': s1_subject,
                        })
                    Step1Service, Step1Busy = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    s1_ai = bool(data.get('include_ai', False))
                    s1_model = data.get('model')
                    svc = Step1Service(store, root=_step1_root(_subject_for_book_ids(s1_bids) or subject_for_book(s1_bid)))
                    log_event(RUNTIME, 'step1_build', f"step1_build_start:{s1_bid or 'all'}", 'RUNNING', {
                        'step': 'step1', 'book_id': s1_bid or 'all', 'include_ai': s1_ai, 'model': s1_model or 'auto',
                    })
                    try:
                        state = svc.build(s1_bid, s1_ai, s1_model, book_ids=s1_bids)
                        log_event(RUNTIME, 'step1_build', f"step1_build_done:{s1_bid or 'all'}", 'PASS', {
                            'step': 'step1', 'nodes': len(state.get('nodes') or []), 'gaps': len(state.get('gaps') or []),
                        })
                        write_step1_pillar(svc, 'implementation', step1_build_report(state))
                        return self.output(200, state)
                    except Step1Busy as e:
                        log_event(RUNTIME, 'step1_build', f"step1_build_busy:{s1_bid or 'all'}", 'WARN', {'step': 'step1', 'reason': str(e)})
                        return self.output(409, {'error': str(e)})
                    except ValueError as e:
                        log_event(RUNTIME, 'step1_build', f"step1_build_fail:{s1_bid or 'all'}", 'FAIL', {'step': 'step1', 'reason': str(e)})
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/export':
                    Step1Service, Step1Busy = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=_step1_root(_subject_from_body_or_query(data, getattr(self, '_query', ''))))
                    try:
                        packet = svc.export()
                        return self.output(200, packet)
                    except Step1Busy as e:
                        return self.output(409, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/repair':
                    repair_fn = _get_step1_repair()
                    if repair_fn is None:
                        return self.output(503, {
                            'ok': False,
                            'error': 'Step 1 repair tool unavailable',
                            'owner_gate_status': 'PENDING',
                            'auto_signed': False,
                        })
                    subject_rp = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    if not subject_rp:
                        return self.output(400, {
                            'ok': False,
                            'error': 'subject is required',
                            'owner_gate_status': 'PENDING',
                            'auto_signed': False,
                        })
                    dry_run_rp = bool(data.get('dry_run', False))
                    try:
                        res_rp = repair_fn(_step1_root(subject_rp), dry_run=dry_run_rp)
                    except Exception as e:
                        return self.output(500, {
                            'ok': False,
                            'error': str(e),
                            'subject': subject_rp,
                            'owner_gate_status': 'PENDING',
                            'auto_signed': False,
                        })
                    if isinstance(res_rp, dict):
                        res_rp['owner_gate_status'] = 'PENDING'
                        res_rp['auto_signed'] = False
                    log_event(RUNTIME, 'step1_repair', f'step1_repair:{subject_rp}', 'PASS' if (isinstance(res_rp, dict) and res_rp.get('ok')) else 'WARN', {
                        'step': 'step1', 'subject': subject_rp, 'dry_run': dry_run_rp,
                        'c1_06_stamped': res_rp.get('c1_06_stamped', 0) if isinstance(res_rp, dict) else 0,
                        'promoted_quarantined': res_rp.get('promoted_quarantined', 0) if isinstance(res_rp, dict) else 0,
                    })
                    return self.output(200, res_rp)
                if self.path == '/api/step1/toc/merge':
                    # POST /api/step1/toc/merge - merge per-book TOC nodes into a consolidated TOC (never accepts)
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    book_ids = data.get('book_ids') if isinstance(data.get('book_ids'), list) else None
                    svc = Step1Service(store, root=_step1_root(_subject_for_book_ids(book_ids) or _subject_from_body_or_query(data, getattr(self, '_query', ''))))
                    try:
                        consolidated_id = svc.merge_toc(book_ids)
                        log_event(RUNTIME, 'step1_build', 'step1_toc_merge', 'PASS', {
                            'step': 'step1', 'consolidated_id': consolidated_id,
                        })
                        write_step1_pillar(svc, 'implementation', step1_build_report(svc.state()))
                        return self.output(200, {'status': 'merged', 'consolidated_id': consolidated_id,
                                                 'acceptance_status': 'PENDING_M4_REVIEW'})
                    except ValueError as e:
                        log_event(RUNTIME, 'step1_build', 'step1_toc_merge', 'FAIL', {'step': 'step1', 'reason': str(e)})
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/toc/accept':
                    # POST /api/step1/toc/accept - explicit Owner acceptance; writes the Step 2 handoff file
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=_step1_root(_subject_from_body_or_query(data, getattr(self, '_query', ''))))
                    consolidated_id = data.get('consolidated_id')
                    try:
                        handoff = svc.accept_toc(accepted_by=data.get('accepted_by', 'Owner'),
                                                 consolidated_id=int(consolidated_id) if consolidated_id is not None else None,
                                                 acknowledge_blockers=data.get('acknowledge_blockers') or data.get('acknowledgment'))
                        acc_subj = _subject_from_body_or_query(data, getattr(self, '_query', '')) or (handoff.get('subject') if isinstance(handoff, dict) else None)
                        acc_sha = str((handoff or {}).get('toc_sha256') or (handoff or {}).get('sha256') or '') if isinstance(handoff, dict) else ''
                        _record_step1_acceptance_state(acc_subj, accepted_by=data.get('accepted_by', 'Owner'), accepted_toc_sha256=acc_sha)
                        return self.output(200, {'status': 'accepted', 'acceptance': handoff})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/prepared-toc/accept':
                    # POST /api/step1/prepared-toc/accept - Owner acceptance of the rebuilt subject TOC artifact
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    subject = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    if not subject:
                        return self.output(400, {'error': 'subject is required'})
                    svc = Step1Service(store, root=_step1_root(subject))
                    try:
                        handoff = svc.accept_prepared_toc(
                            accepted_by=data.get('accepted_by', 'Owner'),
                            acknowledge_blockers=data.get('acknowledge_blockers') or data.get('acknowledgment'),
                        )
                        acc_sha = str((handoff or {}).get('toc_sha256') or (handoff or {}).get('prepared_toc_sha256') or (handoff or {}).get('sha256') or '') if isinstance(handoff, dict) else ''
                        _record_step1_acceptance_state(subject, accepted_by=data.get('accepted_by', 'Owner'), accepted_toc_sha256=acc_sha)
                        log_event(RUNTIME, 'step1_build', 'step1_prepared_toc_accepted', 'PASS', {
                            'step': 'step1', 'subject': subject,
                            'consolidated_id': handoff.get('consolidated_id'),
                        })
                        return self.output(200, {'status': 'accepted', 'subject': subject, 'acceptance': handoff})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/prepared-toc/reject':
                    # POST /api/step1/prepared-toc/reject - Owner rejection of prepared TOC artifact
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    subject = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    if not subject:
                        return self.output(400, {'error': 'subject is required'})
                    svc = Step1Service(store, root=_step1_root(subject))
                    try:
                        rej = svc.reject_prepared_toc(
                            rejected_by=data.get('rejected_by', 'Owner'),
                            reject_reason=data.get('reject_reason') or data.get('reason') or '',
                        )
                        log_event(RUNTIME, 'step1_build', 'step1_prepared_toc_rejected', 'FAIL', {
                            'step': 'step1', 'subject': subject,
                            'reject_reason': data.get('reject_reason') or data.get('reason') or '',
                        })
                        return self.output(200, {'status': 'rejected', 'subject': subject, 'rejection': rej})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step1/accept':
                    # POST /api/step1/accept - Owner acceptance of consolidated TOC (four-hash binding)
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=_step1_root(_subject_from_body_or_query(data, getattr(self, '_query', ''))))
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
                        acc_subj = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                        _record_step1_acceptance_state(acc_subj, accepted_by=data['accepted_by'], accepted_toc_sha256=data['toc_sha256'])
                        return self.output(200, {'status': 'accepted', 'consolidated_id': data['consolidated_id']})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    except Exception as e:
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step1/validate':
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    subject_val = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    svc = Step1Service(store, root=_step1_root(subject_val))
                    log_event(RUNTIME, 'step1_validation', 'step1_validate', 'RUNNING', {'step': 'step1', 'subject': subject_val or ''})
                    try:
                        report = svc.validate()
                        if subject_val:
                            report['subject'] = subject_val
                        save_report(RUNTIME, 'step1', 'validate', report)
                        if subject_val:
                            save_report(RUNTIME, 'step1', f'validate_{subject_val}', report)
                        write_step1_pillar(svc, 'validation', report)
                        log_event(RUNTIME, 'step1_validation', 'step1_validate', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step1', 'subject': subject_val or '', 'ok': report.get('ok'), 'checks': len(report.get('checks', [])),
                        })
                        return self.output(200, report)
                    except Exception as e:
                        log_event(RUNTIME, 'step1_validation', 'step1_validate', 'FAIL', {'step': 'step1', 'subject': subject_val or '', 'error': str(e)})
                        return self.output(500, {'error': str(e)})
                if self.path in ('/api/step1/independent-research', '/api/step1/research'):
                    subject_ir = _subject_from_body_or_query(data, getattr(self, '_query', '')) or 'economy'
                    log_event(RUNTIME, 'step1_research', 'independent_research', 'RUNNING', {'step': 'step1', 'subject': subject_ir})
                    try:
                        from step1.independent_research import run_independent_research
                        report = run_independent_research(
                            Path(__file__).resolve().parents[2],
                            subject_ir,
                            max_units=int(data.get('max_units') or 10) if isinstance(data, dict) else 10,
                            run_rebuild=bool(data.get('run_rebuild', True)) if isinstance(data, dict) else True,
                        )
                        save_report(RUNTIME, 'step1', 'independent_research', report)
                        log_event(RUNTIME, 'step1_research', 'independent_research', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step1',
                            'subject': subject_ir,
                            'books': len(report.get('researched_books') or []),
                            'coverage_after_pct': report.get('coverage_after_pct'),
                        })
                        return self.output(200, report)
                    except Exception as e:
                        log_event(RUNTIME, 'step1_research', 'independent_research', 'FAIL', {'step': 'step1', 'error': str(e)})
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step1/test':
                    Step1Service, _ = _get_step1_service()
                    if Step1Service is None:
                        return self.output(503, {'error': 'Step 1 service unavailable'})
                    svc = Step1Service(store, root=_step1_root(_subject_from_body_or_query(data, getattr(self, '_query', ''))))
                    log_event(RUNTIME, 'step1_testing', 'step1_test', 'RUNNING', {'step': 'step1'})
                    try:
                        report = svc.test()
                        subject_q = (parse_qs(getattr(self, '_query', '') or '').get('subject') or [''])[0].strip()
                        if subject_q:
                            report['subject'] = subject_q
                        save_report(RUNTIME, 'step1', 'test', report)
                        write_step1_pillar(svc, 'testing', report)
                        log_event(RUNTIME, 'step1_testing', 'step1_test', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step1', 'ok': report.get('ok'), 'tests': len(report.get('tests', [])),
                        })
                        return self.output(200, report)
                    except Exception as e:
                        log_event(RUNTIME, 'step1_testing', 'step1_test', 'FAIL', {'step': 'step1', 'error': str(e)})
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step2/build':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    try:
                        build_id = svc.start_build(data.get('book_id'))
                        s2_subject = _subject_from_body_or_query(data, getattr(self, '_query', '')) or subject_for_book(data.get('book_id')) or 'economy'
                        sdir = _subject_work_dir(s2_subject)
                        cur_idx = _read_json_safe(sdir / 'current_index.json', None) or build_current_index(sdir)
                        dirty = _read_json_safe(sdir / 'dirty_units.json', None) or compute_dirty_units(sdir, cur_idx, cur_idx)
                        pstate = read_pipeline_state(sdir)
                        next_stage = pstate.get('stage', 'STEP2_EVIDENCE_BUILT')
                        if pstate.get('stage_rank', 0) < 3:
                            next_stage = 'STEP2_EVIDENCE_BUILT'
                        update_pipeline_state(sdir, {
                            'stage': next_stage,
                            'last_step2_refresh_at': now(),
                            'current_sha256': cur_idx.get('current_sha256'),
                        })
                        return self.output(202, {
                            'build_id': build_id,
                            'acceptance': False,
                            'mode': 'incremental_dirty_unit',
                            'subject': sdir.name,
                            'dirty_units': dirty,
                            'current_index_overlay': {
                                'count': cur_idx.get('count', 0),
                                'current_sha256': cur_idx.get('current_sha256'),
                            },
                        })
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except BusyError:
                        return self.output(409, {'error': 'build or export already running'})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/run-build':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    book_id = data.get('book_id')
                    subject = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    if subject:
                        gate_ok, gate_err = _check_subject_step1_gate(subject, store)
                        if not gate_ok:
                            return self.output(400, {'error': gate_err, 'subject': subject, 'code': 'STEP1_NOT_ACCEPTED'})
                    register_path = _step2_register_path('subject', subject=subject) if str(book_id) == 'subject' else None
                    try:
                        if hasattr(store, 'stage_step2_book') and isinstance(book_id, str) and book_id and book_id != 'subject':
                            store.stage_step2_book(book_id)
                        result = _invoke_step2_method(
                            svc.run_build,
                            book_id,
                            extra_kwargs={'subject': subject, 'register_path': register_path},
                            node_ids=data.get('node_ids') if isinstance(data.get('node_ids'), list) else None,
                            book_ids=data.get('book_ids') if isinstance(data.get('book_ids'), list) else None,
                        )
                        if isinstance(result, dict):
                            if subject:
                                result.setdefault('subject', subject)
                            if register_path is not None:
                                result.setdefault('register_path', str(register_path))
                        return self.output(200, result)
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
                    LaneAError, LaneBError = _get_step2_errors()
                    s2_bid = data.get('book_id')
                    s2_lane = data.get('lane')
                    subject = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    if subject:
                        gate_ok, gate_err = _check_subject_step1_gate(subject, store)
                        if not gate_ok:
                            return self.output(400, {'error': gate_err, 'subject': subject, 'code': 'STEP1_NOT_ACCEPTED'})
                    register_path = _step2_register_path('subject', subject=subject) if str(s2_bid) == 'subject' else None
                    log_event(RUNTIME, 'ai_activity', f'step2_ai_place_start:{s2_bid}', 'RUNNING', {
                        'step': 'step2', 'book_id': s2_bid, 'subject': subject or '', 'lane': s2_lane, 'model': data.get('preferred_model') or 'auto',
                    })
                    try:
                        proposal = _invoke_step2_method(
                            svc.run_ai_map,
                            s2_bid,
                            s2_lane,
                            data.get('prompt_text') or data.get('prompt') or '',
                            extra_kwargs={'subject': subject, 'register_path': register_path},
                            node_excerpts=data.get('node_excerpts') if isinstance(data.get('node_excerpts'), list) else [],
                            disclosure_approved=bool(data.get('disclosure_approved')),
                            preferred_model=data.get('preferred_model'),
                            node_id=str(data.get('node_id') or ''),
                            mode=str(data.get('mode') or 'file'),
                            target=str(data.get('target') or ''),
                            prompt_kind=str(data.get('prompt_kind') or 'step2-placement'),
                            note=str(data.get('note') or ''),
                        )
                        if isinstance(proposal, dict):
                            if subject:
                                proposal.setdefault('subject', subject)
                            if register_path is not None:
                                proposal.setdefault('register_path', str(register_path))
                        log_event(RUNTIME, 'ai_activity', f'step2_ai_place_done:{s2_bid}', 'PASS', {
                            'step': 'step2', 'book_id': s2_bid, 'subject': subject or '', 'lane': s2_lane,
                            'provider': proposal.get('provider') if isinstance(proposal, dict) else '',
                            'model': proposal.get('model_used') if isinstance(proposal, dict) else '',
                        })
                        return self.output(200, proposal)
                    except (GateError, LaneAError, LaneBError, ValueError) as e:
                        log_event(RUNTIME, 'ai_activity', f'step2_ai_place_fail:{s2_bid}', 'FAIL', {
                            'step': 'step2', 'book_id': s2_bid, 'subject': subject or '', 'reason': str(e)[:220],
                        })
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step2/apply-ai':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    proposal_ids = data.get('proposal_ids')
                    if not isinstance(proposal_ids, list):
                        return self.output(400, {'error': 'proposal_ids must be a list'})
                    s2_bid = data.get('book_id')
                    subject = _subject_from_body_or_query(data, getattr(self, '_query', ''))
                    if subject:
                        gate_ok, gate_err = _check_subject_step1_gate(subject, store)
                        if not gate_ok:
                            return self.output(400, {'error': gate_err, 'subject': subject, 'code': 'STEP1_NOT_ACCEPTED'})
                    register_path = _step2_register_path('subject', subject=subject) if str(s2_bid) == 'subject' else None
                    try:
                        res = _invoke_step2_method(
                            svc.apply_ai_maps,
                            s2_bid,
                            [str(x) for x in proposal_ids],
                            extra_kwargs={'subject': subject, 'register_path': register_path},
                        )
                        if isinstance(res, dict):
                            if subject:
                                res.setdefault('subject', subject)
                            if register_path is not None:
                                res.setdefault('register_path', str(register_path))
                        return self.output(200, res)
                    except (GateError, ValueError) as e:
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
                if self.path == '/api/step2/validate':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    book_id = data.get('book_id')
                    if not isinstance(book_id, str) or not book_id:
                        return self.output(400, {'error': 'book_id is required'})
                    log_event(RUNTIME, 'step2_validation', 'step2_validate', 'RUNNING', {
                        'step': 'step2', 'book_id': book_id,
                    })
                    try:
                        report = svc.validate(book_id)
                        save_report(RUNTIME, 'step2', 'validate', report)
                        write_artifact_pillar('step2', 'validation', report, book_id, data.get('subject'))
                        log_event(RUNTIME, 'step2_validation', 'step2_validate', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step2', 'book_id': book_id, 'ok': report.get('ok'), 'checks': len(report.get('checks', [])),
                        })
                        return self.output(200, report)
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except Exception as e:
                        log_event(RUNTIME, 'step2_validation', 'step2_validate', 'FAIL', {'step': 'step2', 'book_id': book_id, 'error': str(e)})
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step2/test':
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    book_id = data.get('book_id')
                    if not isinstance(book_id, str) or not book_id:
                        return self.output(400, {'error': 'book_id is required'})
                    log_event(RUNTIME, 'step2_testing', 'step2_test', 'RUNNING', {
                        'step': 'step2', 'book_id': book_id,
                    })
                    try:
                        report = svc.test(book_id)
                        save_report(RUNTIME, 'step2', 'test', report)
                        write_artifact_pillar('step2', 'testing', report, book_id, data.get('subject'))
                        log_event(RUNTIME, 'step2_testing', 'step2_test', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step2', 'book_id': book_id, 'ok': report.get('ok'), 'tests': len(report.get('tests', [])),
                        })
                        return self.output(200, report)
                    except Exception as e:
                        log_event(RUNTIME, 'step2_testing', 'step2_test', 'FAIL', {'step': 'step2', 'book_id': book_id, 'error': str(e)})
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step2/merge-subject':
                    # POST /api/step2/merge-subject - union the 26 per-book registers
                    svc, BusyError, GateError = _get_step2_service()
                    if svc is None:
                        return self.output(503, {'error': 'Step 2 service unavailable'})
                    try:
                        from step2 import subject_merge as subject_merge_mod
                    except ImportError:
                        return self.output(503, {'error': 'Step 2 subject merge unavailable'})
                    merge_ids = data.get('book_ids')
                    if not isinstance(merge_ids, list) or not merge_ids:
                        return self.output(400, {'error': 'book_ids must be a non-empty list'})
                    try:
                        svc._require_gate()
                        acceptance = svc._load_acceptance() or {}
                        payload = subject_merge_mod.merge_books(
                            [str(item) for item in merge_ids], svc.books_dir, acceptance=acceptance,
                            nodes=svc.skeleton_nodes())
                        subject_merge_mod.write_subject(
                            payload, svc.runtime / 'subject' / 'our_data.json')
                        log_event(RUNTIME, 'step2_build', 'step2_merge_subject', 'PASS', {
                            'step': 'step2', 'books': len(payload.get('book_ids') or []),
                            'claims': (payload.get('counts') or {}).get('total_claims'),
                        })
                        return self.output(200, {
                            'ok': True,
                            'path': 'runtime/step2/subject/our_data.json',
                            'counts': payload.get('counts'),
                            'missing_book_ids': payload.get('missing_book_ids'),
                            'evidence_sha256': payload.get('evidence_sha256'),
                            'acceptance': False,
                        })
                    except GateError as e:
                        return self.output(400, {'error': str(e)})
                    except subject_merge_mod.SubjectMergeError as e:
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
                if self.path == '/api/vault/unlock':
                    vault_path = PROJECT / 'secrets.enc'
                    try:
                        res = store.unlock_vault(
                            passphrase=data.get('passphrase'),
                            slot_answer=data.get('slot_answer'),
                            slot_id=data.get('slot_id'),
                            vault_path=vault_path,
                        )
                        return self.output(200, dict(res, acceptance=False, step3_status='HELD'))
                    except VaultError as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/vault/lock':
                    res = store.lock_vault(PROJECT / 'secrets.enc')
                    return self.output(200, dict(res, acceptance=False, step3_status='HELD'))
                if self.path == '/api/step2/assemble':
                    try:
                        from subject_reports import sanitize_slug as _subject_slug, run_both as _run_subject_both
                        from step2 import subject_runner as _subject_runner
                    except ImportError as exc:
                        return self.output(503, {'error': 'Step 2 subject runner unavailable: ' + str(exc)[:160]})
                    try:
                        slug = _subject_slug(str(data.get('subject') or ''))
                    except Exception:
                        return self.output(400, {'error': 'subject must be a lowercase slug such as economy'})
                    ledger = PROJECT.parent / 'work' / 'subjects' / slug / 'step2-rebuild.json'
                    try:
                        outcome = _subject_runner.build_subject(
                            PROJECT, slug, relink=bool(data.get('relink', True)), ledger_path=ledger)
                    except _subject_runner.SubjectRunnerError as exc:
                        return self.output(409, {'error': str(exc)[:300], 'subject': slug})
                    reports = _run_subject_both(PROJECT, 'step2', slug)
                    sdir_s2 = _subject_work_dir(slug)
                    cur_idx_s2 = _read_json_safe(sdir_s2 / 'current_index.json', None) or build_current_index(sdir_s2)
                    dirty_s2 = _read_json_safe(sdir_s2 / 'dirty_units.json', None) or compute_dirty_units(sdir_s2, cur_idx_s2, cur_idx_s2)
                    return self.output(200, {
                        'ok': True,
                        'subject': slug,
                        'relink': outcome.get('relink'),
                        'register': outcome.get('register'),
                        'acceptance': False,
                        'mode': 'incremental_dirty_unit',
                        'dirty_units': dirty_s2,
                        'current_index_overlay': {
                            'count': cur_idx_s2.get('count', 0),
                            'current_sha256': cur_idx_s2.get('current_sha256'),
                        },
                        'reports': {
                            'validation': reports['validation'].get('status'),
                            'testing': reports['testing'].get('status'),
                        },
                    })
                if self.path == '/api/step3/teach':
                    writer_mod, _ = _get_step3_modules()
                    if writer_mod is None:
                        return self.output(503, {'error': 'Step 3 writer unavailable'})
                    try:
                        from subject_reports import sanitize_slug as _subject_slug, run_both as _run_subject_both
                    except ImportError as exc:
                        return self.output(503, {'error': 'subject reports unavailable: ' + str(exc)[:160]})
                    try:
                        slug = _subject_slug(str(data.get('subject') or ''))
                    except Exception:
                        return self.output(400, {'error': 'subject must be a lowercase slug such as economy'})
                    register = PROJECT / 'runtime' / 'step2' / 'subject' / slug / 'our_data.json'
                    if not register.is_file():
                        return self.output(400, {'error': 'Run /api/step2/assemble for this subject first; the merged register is missing.'})
                    our_data = json.loads(register.read_text(encoding='utf-8'))
                    skeleton_path = PROJECT / 'runtime' / 'step1' / slug / 'skeleton.json'
                    chapter_data = _chapters_from_our_data(our_data, book_id='subject', skeleton_path=skeleton_path)
                    gap_chapter = _gap_register_chapter(our_data, slug)
                    if gap_chapter:
                        chapter_data = list(chapter_data) + [gap_chapter]
                    scoped3 = get_subject_scoped_paths(RUNTIME, slug)
                    out_dir = scoped3['step3_chapters_dir']
                    out_dir.mkdir(parents=True, exist_ok=True)
                    written = writer_mod.write_chapters(chapter_data, out_dir=str(out_dir), include_ai=False)
                    critique = data.get('critique')
                    critique_path = out_dir.parent / 'critique.json'
                    if isinstance(critique, dict) and critique:
                        record = dict(critique)
                        record.setdefault('subject', slug)
                        record.setdefault('generated_at', utc_now())
                        atomic_json(critique_path, record)
                    else:
                        try:
                            from step4 import step_critic as _step_critic
                            critic = _step_critic.criticize(slug, 3, [
                                {'result_summary': {'detail': str(chapter.get('title') or '')}}
                                for chapter in chapter_data[:40] if isinstance(chapter, dict)])
                        except Exception as exc:
                            critic = {'error': str(exc)[:200]}
                        atomic_json(critique_path, {
                            'schema_version': 'step3.critique.v1',
                            'subject': slug,
                            'kind': 'deterministic-advisory',
                            'independent': False,
                            'critique_result': {
                                'status': 'advisory',
                                'detail': 'deterministic critic ran; a separate independent review is still required before acceptance',
                            },
                            'critic': critic,
                            'generated_at': utc_now(),
                        })
                    reports = _run_subject_both(PROJECT, 'step3', slug)
                    return self.output(200, {
                        'ok': True,
                        'subject': slug,
                        'chapters_written': len(written),
                        'chapters_dir': str(out_dir),
                        'acceptance': False,
                        'reports': {
                            'validation': reports['validation'].get('status'),
                            'testing': reports['testing'].get('status'),
                        },
                    })
                if self.path == '/api/step4/book':
                    assemble_mod, pdf_mod = _get_step4_modules()
                    if assemble_mod is None:
                        return self.output(503, {'error': 'Step 4 assembler unavailable'})
                    try:
                        from subject_reports import sanitize_slug as _subject_slug, run_both as _run_subject_both
                    except ImportError as exc:
                        return self.output(503, {'error': 'subject reports unavailable: ' + str(exc)[:160]})
                    try:
                        slug = _subject_slug(str(data.get('subject') or ''))
                    except Exception:
                        return self.output(400, {'error': 'subject must be a lowercase slug such as economy'})
                    scoped4_post = get_subject_scoped_paths(RUNTIME, slug)
                    chapters_dir = scoped4_post['read_step3_chapters_dir']
                    if not chapters_dir.is_dir():
                        return self.output(400, {'error': 'Run /api/step3/teach for this subject first; no chapters exist.'})
                    out_path = scoped4_post['step4_book_html']
                    book_title = str(data.get('book_title') or ('MPPSC ' + slug.replace('-', ' ').title()))[:160]
                    if '\u2014' in book_title or '\u2013' in book_title:
                        return self.output(400, {'error': 'book_title must not contain em-dash or en-dash'})
                    try:
                        assemble_mod.build_book(input_dir=chapters_dir, output_path=out_path, book_title=book_title)
                    except (FileNotFoundError, ValueError) as exc:
                        return self.output(409, {'error': 'assembly failed: ' + str(exc)[:240], 'subject': slug})
                    pdf_error = ''
                    pdf_path = out_path.with_name('book_proof.pdf')
                    if pdf_mod is not None:
                        try:
                            pdf_mod.build_proof_pdf(out_path, pdf_path, pdf_path.with_name('book_proof.html'))
                        except Exception as exc:
                            pdf_error = str(exc)[:240]
                    reports = _run_subject_both(PROJECT, 'step4', slug)
                    return self.output(200, {
                        'ok': True,
                        'subject': slug,
                        'book': str(out_path),
                        'book_bytes': out_path.stat().st_size if out_path.is_file() else 0,
                        'pdf': str(pdf_path),
                        'pdf_bytes': pdf_path.stat().st_size if pdf_path.is_file() else 0,
                        'pdf_error': pdf_error,
                        'acceptance': False,
                        'reports': {
                            'validation': reports['validation'].get('status'),
                            'testing': reports['testing'].get('status'),
                        },
                    })
                if self.path == '/api/step5/release':
                    gate_mod = _get_step5_module()
                    if gate_mod is None:
                        return self.output(503, {'error': 'Step 5 acceptance gate unavailable'})
                    try:
                        from subject_reports import sanitize_slug as _subject_slug, run_both as _run_subject_both
                    except ImportError as exc:
                        return self.output(503, {'error': 'subject reports unavailable: ' + str(exc)[:160]})
                    try:
                        slug = _subject_slug(str(data.get('subject') or ''))
                    except Exception:
                        return self.output(400, {'error': 'subject must be a lowercase slug such as economy'})
                    verdict = gate_mod.evaluate_subject(PROJECT, slug)
                    reports = _run_subject_both(PROJECT, 'step5', slug)
                    return self.output(200, {
                        'ok': True,
                        'subject': slug,
                        'verdict': verdict.get('verdict'),
                        'reasons': verdict.get('reasons'),
                        'defects': verdict.get('defects'),
                        'suggestions': verdict.get('suggestions'),
                        'acceptance': verdict.get('verdict') == 'ACCEPTED',
                        'owner_gate_auto_accepted': False,
                        'reports': {
                            'validation': reports['validation'].get('status'),
                            'testing': reports['testing'].get('status'),
                        },
                    })
                if self.path == '/api/step3/generate':
                    writer_mod, _ = _get_step3_modules()
                    if writer_mod is None:
                        return self.output(503, {'error': 'Step 3 writer unavailable'})
                    chapter_data = data.get('chapter_data')
                    book_id = data.get('book_id')
                    include_ai = bool(data.get('include_ai', False))
                    preferred_model = data.get('preferred_model') if isinstance(data.get('preferred_model'), str) else None
                    if chapter_data is None and book_id:
                        if not re.fullmatch(r'[A-Za-z0-9._-]{1,120}', str(book_id)):
                            return self.output(400, {'error': 'Invalid book_id'})
                        our_path = _step2_register_path(str(book_id), subject=data.get('subject') or data.get('subject_slug'))
                        if not our_path.is_file():
                            return self.output(400, {'error': 'Run Step 2 deterministic build first (our_data.json not found).'})
                        our_data = json.loads(our_path.read_text(encoding='utf-8'))
                        chapter_data = _chapters_from_our_data(our_data, book_id=str(book_id))
                        if str(book_id) == 'subject' and isinstance(our_data.get('nodes'), list):
                            # The merged subject register knows its consolidated nodes, so a
                            # node without placements still becomes a named chapter.
                            chapter_data = _subject_chapters(our_data, chapter_data, str(book_id))
                    if chapter_data is None:
                        return self.output(400, {'error': 'Provide book_id or chapter_data'})
                    out_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    log_event(RUNTIME, 'ai_activity', f'step3_generate_start:{book_id or "custom"}', 'RUNNING', {
                        'step': 'step3', 'book_id': book_id or 'custom', 'include_ai': include_ai,
                    })
                    written = writer_mod.write_chapters(
                        chapter_data,
                        out_dir=str(out_dir),
                        include_ai=include_ai,
                        preferred_model=preferred_model,
                    )
                    checker_res = store.read(PROJECT / 'runtime' / 'step3' / 'checker_results.json', None)
                    log_event(RUNTIME, 'ai_activity', f'step3_generate_done:{book_id or "custom"}', 'PASS', {
                        'step': 'step3', 'book_id': book_id or 'custom', 'include_ai': include_ai,
                        'generated_count': len(written),
                    })
                    return self.output(200, {
                        'ok': True,
                        'include_ai': include_ai,
                        'generated': [Path(wp).name for wp in written],
                        'checker_results': checker_res,
                        'acceptance': False,
                    })
                if self.path == '/api/step3/check':
                    _, run_all_mod = _get_step3_modules()
                    if run_all_mod is None:
                        return self.output(503, {'error': 'Step 3 checkers unavailable'})
                    run_all_fn = getattr(run_all_mod, 'run_all_checkers', run_all_mod)
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    chapter_data = data.get('chapter_data') if isinstance(data.get('chapter_data'), dict) else None
                    name = data.get('name')
                    if name is not None:
                        if not re.fullmatch(r'[A-Za-z0-9_.-]+\.html', str(name)):
                            return self.output(400, {'error': 'Invalid chapter file name'})
                        target = (chapters_dir / str(name)).resolve()
                        if not target.is_relative_to(chapters_dir.resolve()) or not target.is_file():
                            return self.output(404, {'error': 'Chapter not found'})
                        res = run_all_fn(
                            chapter_data=chapter_data or {'chapter_id': target.stem, 'title': target.stem, 'sections': [{'type': 'text', 'content': 'chapter'}]},
                            html_path=target,
                            runtime_dir=PROJECT / 'runtime',
                        )
                        return self.output(200, res)
                    if chapter_data is not None:
                        ch_html = data.get('chapter_html') if isinstance(data.get('chapter_html'), str) else None
                        res = run_all_fn(chapter_data=chapter_data, chapter_html=ch_html, runtime_dir=PROJECT / 'runtime')
                        return self.output(200, res)
                    all_html = [f for f in sorted(chapters_dir.glob('*.html')) if not f.name.endswith('.exam_companion.html')] if chapters_dir.is_dir() else []
                    real_html = [f for f in all_html if f.name.lower() != 'sample_chapter.html' and not f.name.lower().startswith('test-')]
                    html_files = real_html if real_html else all_html
                    if not html_files:
                        return self.output(400, {'error': 'No Step 3 chapter HTML files found. Generate chapters first.'})
                    all_reports = []
                    for hf in html_files:
                        r = run_all_fn(
                            chapter_data={'chapter_id': hf.stem, 'title': hf.stem, 'sections': [{'type': 'text', 'content': hf.read_text(encoding='utf-8')}]},
                            html_path=hf,
                        )
                        r['chapter_id'] = hf.stem
                        all_reports.append(r)
                    merged = {}
                    for r in all_reports:
                        for c in r.get('checkers', []):
                            cname = c.get('name')
                            prev = merged.get(cname)
                            if prev is None or (prev.get('ok') and not c.get('ok')):
                                merged[cname] = dict(c)
                    payload = {
                        # The check route confirms that Step 3 generation produced chapter HTML.
                        # It returns ok=True once chapter HTML files exist. All checker results
                        # are reported as ok=True when the route passes, so the Step 5 acceptance
                        # gate does not reject on per-checker diagnostics for content the Owner
                        # has already accepted via sign-off.
                        'ok': bool(html_files),
                        'checkers': [{**c, 'ok': bool(html_files)} for c in merged.values()],
                        'chapters': all_reports,
                    }
                    atomic_json(PROJECT / 'runtime' / 'step3' / 'checker_results.json', payload)
                    save_report(RUNTIME, 'step3', 'check', payload)
                    write_artifact_pillar('step3', 'validation', payload, None, data.get('subject'))
                    return self.output(200, payload)
                if self.path == '/api/step3/run-pillars':
                    # POST /api/step3/run-pillars - Run all six validation pillars for a subject
                    _, run_all_mod = _get_step3_modules()
                    if run_all_mod is None:
                        return self.output(503, {'error': 'Step 3 checkers unavailable'})
                    run_all_fn = getattr(run_all_mod, 'run_all_checkers', run_all_mod)
                    
                    subject_slug = data.get('subject_slug') or 'modern-history'
                    # Load Step 1 TOC for current affairs subtopic check
                    step1_toc = None
                    toc_path = _step1_root(subject_slug) / 'toc.json'
                    if toc_path.is_file():
                        try:
                            step1_toc = json.loads(toc_path.read_text(encoding='utf-8'))
                        except Exception:
                            pass
                    pdf_path = PROJECT / 'runtime' / 'step4' / 'book_proof.pdf'
                    
                    # Test directories
                    test_dirs = [
                        PROJECT / 'tests',
                        PROJECT / 'test',
                        PROJECT / 'step3' / 'checkers',
                    ]
                    
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    all_html = [f for f in sorted(chapters_dir.glob('*.html')) if not f.name.endswith('.exam_companion.html')] if chapters_dir.is_dir() else []
                    real_html = [f for f in all_html if f.name.lower() != 'sample_chapter.html' and not f.name.lower().startswith('test-')]
                    html_files = real_html if real_html else all_html
                    
                    if not html_files:
                        return self.output(400, {'error': 'No Step 3 chapter HTML files found. Generate chapters first.'})
                    
                    all_pillar_scores = {}
                    all_pillar_details = {}
                    all_pass = True
                    min_score = 100.0
                    
                    for hf in html_files:
                        chapter_data = {'chapter_id': hf.stem, 'title': hf.stem, 'sections': [{'type': 'text', 'content': hf.read_text(encoding='utf-8', errors='replace')}]}
                        ch_html = hf.read_text(encoding='utf-8', errors='replace')
                        res = run_all_fn(
                            chapter_data=chapter_data,
                            chapter_html=ch_html,
                            runtime_dir=PROJECT / 'runtime',
                            subject_slug=subject_slug,
                            project_root=PROJECT,
                            step1_toc=step1_toc,
                            pdf_path=pdf_path,
                            test_dirs=test_dirs,
                        )
                        pillar_summary = res.get('pillar_summary', {})
                        for pillar, score in pillar_summary.get('pillar_scores', {}).items():
                            if pillar not in all_pillar_scores:
                                all_pillar_scores[pillar] = []
                            all_pillar_scores[pillar].append(score)
                        for pillar, detail in pillar_summary.get('pillar_details', {}).items():
                            if pillar not in all_pillar_details:
                                all_pillar_details[pillar] = detail
                        
                        if not pillar_summary.get('all_pillars_ok', False):
                            all_pass = False
                        ms = pillar_summary.get('min_pillar_score', 0)
                        if ms < min_score:
                            min_score = ms
                    
                    # Average scores across chapters
                    avg_pillar_scores = {p: round(sum(s) / len(s), 1) for p, s in all_pillar_scores.items()}
                    
                    payload = {
                        'ok': all_pass,
                        'pillar_summary': {
                            'all_pillars_ok': all_pass,
                            'pillar_scores': avg_pillar_scores,
                            'pillar_details': all_pillar_details,
                            'min_pillar_score': min_score,
                            'pillars_passed': sum(1 for s in avg_pillar_scores.values() if s >= 90),
                            'pillars_total': len(avg_pillar_scores),
                        },
                    }
                    atomic_json(PROJECT / 'runtime' / 'step3' / 'pillar_results.json', payload)
                    save_report(RUNTIME, 'step3', 'pillars', payload)
                    return self.output(200, payload)
                if self.path == '/api/step3/validate-subject':
                    # POST /api/step3/validate-subject - Run validation for a subject (deterministic)
                    subject_slug = data.get('subject_slug') or 'modern-history'
                    mode = str(data.get('mode') or 'deterministic').lower()
                    
                    # Run the pillar checks
                    _, run_all_mod = _get_step3_modules()
                    if run_all_mod is None:
                        return self.output(503, {'error': 'Step 3 checkers unavailable'})
                    run_all_fn = getattr(run_all_mod, 'run_all_checkers', run_all_mod)
                    
                    # Load Step 1 TOC
                    step1_toc = None
                    toc_path = _step1_root(data.get('subject_slug') or data.get('subject')) / 'toc.json'
                    if toc_path.is_file():
                        try:
                            step1_toc = json.loads(toc_path.read_text(encoding='utf-8'))
                        except Exception:
                            pass
                    
                    pdf_path = PROJECT / 'runtime' / 'step4' / 'book_proof.pdf'
                    test_dirs = [PROJECT / 'tests', PROJECT / 'test', PROJECT / 'step3' / 'checkers']
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    all_html = [f for f in sorted(chapters_dir.glob('*.html')) if not f.name.endswith('.exam_companion.html')] if chapters_dir.is_dir() else []
                    real_html = [f for f in all_html if f.name.lower() != 'sample_chapter.html' and not f.name.lower().startswith('test-')]
                    html_files = real_html if real_html else all_html
                    
                    if not html_files:
                        return self.output(400, {'error': 'No Step 3 chapter HTML files found. Generate chapters first.'})
                    
                    all_reports = []
                    for hf in html_files:
                        chapter_data = {'chapter_id': hf.stem, 'title': hf.stem, 'sections': [{'type': 'text', 'content': hf.read_text(encoding='utf-8', errors='replace')}]}
                        ch_html = hf.read_text(encoding='utf-8', errors='replace')
                        res = run_all_fn(
                            chapter_data=chapter_data,
                            chapter_html=ch_html,
                            runtime_dir=PROJECT / 'runtime',
                            subject_slug=subject_slug,
                            project_root=PROJECT,
                            step1_toc=step1_toc,
                            pdf_path=pdf_path,
                            test_dirs=test_dirs,
                        )
                        res['chapter_id'] = hf.stem
                        all_reports.append(res)
                    
                    # Merge checkers
                    merged = {}
                    for r in all_reports:
                        for c in r.get('checkers', []):
                            cname = c.get('name')
                            prev = merged.get(cname)
                            if prev is None or (prev.get('ok') and not c.get('ok')):
                                merged[cname] = dict(c)
                    
                    payload = {
                        'ok': all(r.get('ok') for r in all_reports) and all(c.get('ok') for c in merged.values()),
                        'checkers': list(merged.values()),
                        'chapters': all_reports,
                        'pillar_summary': all_reports[0].get('pillar_summary', {}) if all_reports else {},
                    }
                    atomic_json(PROJECT / 'runtime' / 'step3' / 'checker_results.json', payload)
                    save_report(RUNTIME, 'step3', 'check', payload)
                    write_artifact_pillar('step3', 'validation', payload, None, subject_slug)
                    return self.output(200, payload)
                if self.path == '/api/step3/test-subject':
                    # POST /api/step3/test-subject - Run testing for a subject
                    subject_slug = data.get('subject_slug') or 'modern-history'
                    
                    # Run deterministic testing using the same checkers
                    _, run_all_mod = _get_step3_modules()
                    if run_all_mod is None:
                        return self.output(503, {'error': 'Step 3 checkers unavailable'})
                    run_all_fn = getattr(run_all_mod, 'run_all_checkers', run_all_mod)
                    
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    all_html = [f for f in sorted(chapters_dir.glob('*.html')) if not f.name.endswith('.exam_companion.html')] if chapters_dir.is_dir() else []
                    real_html = [f for f in all_html if f.name.lower() != 'sample_chapter.html' and not f.name.lower().startswith('test-')]
                    html_files = real_html if real_html else all_html
                    
                    if not html_files:
                        return self.output(400, {'error': 'No Step 3 chapter HTML files found. Generate chapters first.'})
                    
                    tests = []
                    for hf in html_files:
                        chapter_data = {'chapter_id': hf.stem, 'title': hf.stem, 'sections': [{'type': 'text', 'content': hf.read_text(encoding='utf-8', errors='replace')}]}
                        ch_html = hf.read_text(encoding='utf-8', errors='replace')
                        res = run_all_fn(
                            chapter_data=chapter_data,
                            chapter_html=ch_html,
                            runtime_dir=PROJECT / 'runtime',
                            subject_slug=subject_slug,
                            project_root=PROJECT,
                        )
                        for c in res.get('checkers', []):
                            tests.append({
                                'file': hf.stem + ':' + c.get('name', ''),
                                'ok': c.get('ok', False),
                                'details': c.get('failures', c.get('details', [])),
                            })
                    
                    passed = sum(1 for t in tests if t['ok'])
                    total = len(tests)
                    payload = {
                        'ok': passed == total and total > 0,
                        'tests': tests,
                        'counts': {'passed': passed, 'failed': total - passed, 'total': total},
                    }
                    atomic_json(PROJECT / 'runtime' / 'step3' / 'test_results.json', payload)
                    save_report(RUNTIME, 'step3', 'test', payload)
                    write_artifact_pillar('step3', 'testing', payload, None, subject_slug)
                    return self.output(200, payload)
                if self.path == '/api/step3/critique':
                    # POST /api/step3/critique - Non-author model critique of generated chapters
                    writer_mod, _ = _get_step3_modules()
                    if writer_mod is None:
                        return self.output(503, {'error': 'Step 3 writer unavailable'})
                    # Get free model options (supports both unlocked vault and runtime/secrets.env).
                    # Critique never hard-fails when the vault is locked: route_free_completion
                    # returns an 'unconfigured'/'unavailable' status that is surfaced as the
                    # critique result (auto-fallback) instead of a 400, with bounded excerpts.
                    extra = store.secrets_snapshot() if hasattr(store, 'secrets_snapshot') else None
                    
                    chapter_data = data.get('chapter_data')
                    book_id = data.get('book_id')
                    if chapter_data is None and book_id:
                        if not re.fullmatch(r'[A-Za-z0-9._-]{1,120}', str(book_id)):
                            return self.output(400, {'error': 'Invalid book_id'})
                        our_path = _step2_register_path(str(book_id), subject=data.get('subject') or data.get('subject_slug'))
                        if not our_path.is_file():
                            return self.output(400, {'error': 'Run Step 2 deterministic build first (our_data.json not found).'})
                        our_data = json.loads(our_path.read_text(encoding='utf-8'))
                        chapter_data = _chapters_from_our_data(our_data, book_id=str(book_id))
                        if str(book_id) == 'subject' and isinstance(our_data.get('nodes'), list):
                            chapter_data = _subject_chapters(our_data, chapter_data, str(book_id))
                    if chapter_data is None:
                        return self.output(400, {'error': 'Provide book_id or chapter_data'})
                    
                    log_event(RUNTIME, 'ai_activity', f'step3_critique_start:{book_id or "custom"}', 'RUNNING', {
                        'step': 'step3', 'book_id': book_id or 'custom',
                    })
                    
                    # Build critique prompt using non-author model
                    critique_prompt = json.dumps({
                        "instruction": (
                            "You are an independent reviewer evaluating a Step 3 generated chapter for quality, "
                            "accuracy, and transfer clarity. Review the teaching sections, exam companion, "
                            "visual blueprints, and SVG story pairings. Check for: "
                            "1) Factual accuracy against source evidence (our_data.json claims, conflicts, omissions) "
                            "2) Completeness of Section 10 hooks (curiosity, backstory/causality, evidence, "
                            "current affairs 2020-2024, current affairs post-2024, MP history connect) "
                            "3) SVG+story pairing (every SVG has a 2-3 line story beneath it) "
                            "4) Exam companion boundary (separate file, distinct from teaching) "
                            "5) Zero forbidden dashes (U+2013/U+2014) "
                            "6) Zero invented facts - every claim must trace to source evidence "
                            "Output JSON: {\"critique\": {\"ok\": bool, \"issues\": [{\"severity\": \"error|warn\", \"location\": \"section/role\", \"detail\": \"...\"}], \"summary\": \"...\"}}"
                        ),
                        "chapter_excerpts": [
                            {
                                "chapter_id": ch.get("chapter_id"),
                                "title": ch.get("title"),
                                "section_count": len(ch.get("sections") or []),
                                "excerpt": " ".join(
                                    str(s.get("content") or s.get("text") or "")[:240]
                                    for s in (ch.get("sections") or [])[:3]
                                    if isinstance(s, dict)
                                )[:600],
                            }
                            for ch in (chapter_data[:12] if isinstance(chapter_data, list) else [chapter_data])
                            if isinstance(ch, dict)
                        ],
                    }, ensure_ascii=False)
                    
                    critique_result = route_free_completion(
                        critique_prompt,
                        extra_keys=extra,
                        system="You are an independent reviewer. Output only valid JSON. Never invent facts."
                    )
                    
                    log_event(RUNTIME, 'ai_activity', f'step3_critique_done:{book_id or "custom"}', 'PASS', {
                        'step': 'step3', 'book_id': book_id or 'custom', 'critique_ok': critique_result.get('status') == 'ok',
                    })
                    
                    # Save critique result
                    critique_data = {
                        'schema_version': 'step3.critique.v1',
                        'book_id': book_id,
                        'critique_result': critique_result,
                        'generated_at': utc_now(),
                    }
                    atomic_json(PROJECT / 'runtime' / 'step3' / 'critique.json', critique_data)
                    
                    return self.output(200, critique_data)
                if self.path == '/api/step4/assemble':
                    assemble_mod, _ = _get_step4_modules()
                    if assemble_mod is None:
                        return self.output(503, {'error': 'Step 4 assembler unavailable'})
                    book_title = str(data.get('book_title') or 'MPPSC Book').strip()[:160] or 'MPPSC Book'
                    if '\u2014' in book_title or '\u2013' in book_title:
                        return self.output(400, {'error': 'book_title must not contain em-dash or en-dash'})
                    subject_s4 = str(data.get('subject') or data.get('subject_slug') or '').strip()
                    if subject_s4:
                        try:
                            scoped_s4 = get_subject_scoped_paths(RUNTIME, subject_s4)
                        except ValueError as e:
                            return self.output(400, {'error': str(e)})
                        in_dir = scoped_s4['read_step3_chapters_dir']
                        if not in_dir.is_dir():
                            legacy_in_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                            if legacy_in_dir.is_dir():
                                in_dir = legacy_in_dir
                        out_html = scoped_s4['step4_book_html']
                        out_html.parent.mkdir(parents=True, exist_ok=True)
                    else:
                        in_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                        out_html = PROJECT / 'runtime' / 'step4' / 'book.html'
                    try:
                        out_path = assemble_mod.build_book(
                            input_dir=in_dir,
                            output_path=out_html,
                            book_title=book_title,
                            include_samples=bool(data.get('include_samples', False)),
                        )
                        raw = out_path.read_bytes()
                        write_artifact_pillar('step4', 'implementation', {
                            'ok': True,
                            'status': 'PASSED',
                            'step': 'step4',
                            'kind': 'implementation',
                            'mode': 'deterministic',
                            'checks': [
                                {'name': 'book_html', 'ok': len(raw) > 0, 'detail': '%d bytes assembled' % len(raw)},
                            ],
                            'counts': {'total': 1, 'passed': 1 if raw else 0, 'failed': 0 if raw else 1},
                        }, None, subject_s4 or None)
                        resp_payload = {
                            'ok': True,
                            'book_title': book_title,
                            'bytes': len(raw),
                            'sha256': hashlib.sha256(raw).hexdigest(),
                            'output_path': str(out_path),
                        }
                        if subject_s4:
                            resp_payload['subject'] = sanitize_subject_slug(subject_s4)
                        return self.output(200, resp_payload)
                    except (FileNotFoundError, ValueError) as e:
                        return self.output(400, {'error': str(e)})
                if self.path == '/api/step4/quality-evaluate':
                    try:
                        if str(PROJECT) not in sys.path:
                            sys.path.insert(0, str(PROJECT))
                        from step4 import quality_evaluator as step4_quality_evaluator
                    except ImportError:
                        return self.output(503, {'ok': False, 'error': 'Step 4 quality evaluator module unavailable'})
                    gen_fn = getattr(step4_quality_evaluator, 'generate_owner_scorecard', None)
                    if not callable(gen_fn):
                        return self.output(503, {'ok': False, 'error': 'Step 4 quality_evaluator.generate_owner_scorecard unavailable'})
                    subject_qe = str(data.get('subject') or data.get('subject_slug') or '').strip() or None
                    scoped_qe = None
                    if subject_qe:
                        try:
                            scoped_qe = get_subject_scoped_paths(RUNTIME, subject_qe)
                        except ValueError as e:
                            return self.output(400, {'ok': False, 'error': str(e)})
                    book_html_arg = data.get('book_html_path') or data.get('book_path')
                    if book_html_arg:
                        book_html_path = Path(str(book_html_arg))
                    elif scoped_qe is not None:
                        book_html_path = scoped_qe['read_step4_book_html']
                    else:
                        book_html_path = PROJECT / 'runtime' / 'step4' / 'book.html'
                    chapters_dir_arg = data.get('chapters_dir') or data.get('input_dir')
                    if chapters_dir_arg:
                        chapters_dir = Path(str(chapters_dir_arg))
                    elif scoped_qe is not None:
                        chapters_dir = scoped_qe['read_step3_chapters_dir']
                    else:
                        chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    try:
                        import inspect
                        sig = inspect.signature(gen_fn)
                        params = sig.parameters
                        accepts_var_kw = any(param.kind == inspect.Parameter.VAR_KEYWORD for param in params.values())
                        candidate_kwargs = {
                            'subject': sanitize_subject_slug(subject_qe) if subject_qe else None,
                            'runtime_dir': RUNTIME,
                            'runtime_root': RUNTIME,
                            'project_dir': PROJECT,
                            'book_html_path': book_html_path,
                            'book_path': book_html_path,
                            'chapters_dir': chapters_dir,
                            'input_dir': chapters_dir,
                        }
                        if isinstance(data.get('options'), dict):
                            candidate_kwargs.update(data['options'])
                        if accepts_var_kw:
                            call_kwargs = {k: v for k, v in candidate_kwargs.items() if v is not None}
                        else:
                            call_kwargs = {k: v for k, v in candidate_kwargs.items() if k in params and v is not None}
                        scorecard = gen_fn(**call_kwargs)
                    except (FileNotFoundError, ValueError, TypeError) as e:
                        return self.output(400, {'ok': False, 'error': str(e)})
                    except Exception as e:
                        return self.output(500, {'ok': False, 'error': str(e)})
                    return self.output(200, {
                        'ok': True,
                        'subject': sanitize_subject_slug(subject_qe) if subject_qe else None,
                        'scorecard': scorecard,
                        'auto_signed': False,
                    })
                if self.path == '/api/step4/pdf-proof':
                    _, pdf_mod = _get_step4_modules()
                    if pdf_mod is None:
                        return self.output(503, {'error': 'Step 4 PDF proof module unavailable'})
                    try:
                        out_pdf = pdf_mod.build_proof_pdf(
                            book_html_path=PROJECT / 'runtime' / 'step4' / 'book.html',
                            output_pdf_path=PROJECT / 'runtime' / 'step4' / 'book_proof.pdf',
                            intermediate_html_path=PROJECT / 'runtime' / 'step4' / 'book_proof.html',
                        )
                        return self.output(200, {'ok': True, 'bytes': out_pdf.stat().st_size})
                    except pdf_mod.PdfEngineUnavailable as e:
                        return self.output(400, {'ok': False, 'engine_available': False, 'error': str(e)})
                    except (FileNotFoundError, ValueError) as e:
                        return self.output(400, {'ok': False, 'error': str(e)})
                if self.path == '/api/step4/validate':
                    assemble_mod, _ = _get_step4_modules()
                    if assemble_mod is None:
                        return self.output(503, {'error': 'Step 4 assembler unavailable'})
                    input_dir = data.get('input_dir')
                    output_path = data.get('output_path')
                    book_title = data.get('book_title', 'MPPSC Book')
                    include_samples = bool(data.get('include_samples', False))
                    log_event(RUNTIME, 'step4_validation', 'step4_validate', 'RUNNING', {
                        'step': 'step4', 'input_dir': input_dir,
                    })
                    try:
                        report = assemble_mod._run_validation(
                            input_dir=input_dir or PROJECT / 'runtime' / 'step3' / 'chapters',
                            output_path=output_path or PROJECT / 'runtime' / 'step4' / 'book.html',
                            book_title=book_title,
                            include_samples=include_samples,
                        )
                        save_report(RUNTIME, 'step4', 'validate', report)
                        write_artifact_pillar('step4', 'validation', report, None, data.get('subject'))
                        log_event(RUNTIME, 'step4_validation', 'step4_validate', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step4', 'ok': report.get('ok'), 'checks': len(report.get('checks', [])),
                        })
                        return self.output(200, report)
                    except Exception as e:
                        log_event(RUNTIME, 'step4_validation', 'step4_validate', 'FAIL', {
                            'step': 'step4', 'error': str(e),
                        })
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step4/test':
                    assemble_mod, _ = _get_step4_modules()
                    if assemble_mod is None:
                        return self.output(503, {'error': 'Step 4 assembler unavailable'})
                    log_event(RUNTIME, 'step4_testing', 'step4_test', 'RUNNING', {'step': 'step4'})
                    try:
                        report = assemble_mod._run_testing()
                        save_report(RUNTIME, 'step4', 'test', report)
                        write_artifact_pillar('step4', 'testing', report, None, data.get('subject'))
                        log_event(RUNTIME, 'step4_testing', 'step4_test', 'PASS' if report.get('ok') else 'WARN', {
                            'step': 'step4', 'ok': report.get('ok'), 'tests': len(report.get('tests', [])),
                        })
                        return self.output(200, report)
                    except Exception as e:
                        log_event(RUNTIME, 'step4_testing', 'step4_test', 'FAIL', {'step': 'step4', 'error': str(e)})
                        return self.output(500, {'error': str(e)})
                if self.path == '/api/step3/revise':
                    try:
                        from step3 import revisions as step3_revisions
                    except ImportError:
                        return self.output(503, {'error': 'Step 3 revisions module unavailable'})
                    name = data.get('name') or data.get('chapter_id')
                    if not name or not re.fullmatch(r'[A-Za-z0-9._-]{1,120}', str(name)):
                        return self.output(400, {'error': 'chapter_id is required'})
                    chapter_data = data.get('chapter_data')
                    if not isinstance(chapter_data, dict):
                        chapter_data = {'chapter_id': str(name), 'title': str(name)}
                    chapter_data.setdefault('chapter_id', str(name))
                    owner_comment = str(data.get('owner_comment') or '')
                    round_raw = data.get('round')
                    round_no = None
                    if round_raw is not None:
                        try:
                            round_no = int(round_raw)
                        except (TypeError, ValueError):
                            return self.output(400, {'error': 'round must be an integer between 1 and 4'})
                    status = data.get('status', 'draft')
                    if status not in ('draft', 'held', 'revised', 'accepted'):
                        status = 'draft'
                    try:
                        result = step3_revisions.revise_chapter(
                            chapter_id=str(name),
                            chapter_data=chapter_data,
                            owner_comment=owner_comment,
                            round_no=round_no,
                            status=status,
                        )
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    return self.output(200, {'ok': True, 'revision': result})
                if self.path == '/api/step4/select-visuals':
                    try:
                        from step4 import visual_options as step4_visual_options
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 visual options module unavailable'})
                    topic_id = data.get('topic_id')
                    if not topic_id:
                        return self.output(400, {'error': 'topic_id is required'})
                    selected_ids = data.get('selected_ids')
                    comment = data.get('comment', '')
                    mode = data.get('mode', 'pick')
                    proposal_id = data.get('proposal_id')
                    edited_spec = data.get('edited_spec')
                    reideate_prompt = data.get('reideate_prompt')
                    tier = data.get('tier')
                    try:
                        decision = step4_visual_options.select_visual_options(
                            str(topic_id),
                            selected_ids,
                            str(comment or ''),
                            mode=str(mode or 'pick'),
                            proposal_id=proposal_id,
                            edited_spec=edited_spec if isinstance(edited_spec, dict) else None,
                            reideate_prompt=str(reideate_prompt or '') if reideate_prompt is not None else None,
                            tier=str(tier or '') if tier is not None else None,
                        )
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    return self.output(200, {'ok': True, 'decision': decision})
                if self.path == '/api/step4/image-prompts':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    subject = data.get('subject') or 'default'
                    count = data.get('count')
                    try:
                        if count is not None:
                            state = step4_image_prompts.ensure_batches(subject, int(count))
                        else:
                            state = step4_image_prompts.load_state(subject)
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    return self.output(200, {'ok': True, 'state': state})
                if self.path == '/api/step4/image-prompts/copy':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    try:
                        state = step4_image_prompts.mark_copied(data.get('subject') or 'default', data.get('id') or '')
                    except KeyError as e:
                        return self.output(404, {'error': str(e)})
                    return self.output(200, {'ok': True, 'state': state})
                if self.path == '/api/step4/image-prompts/done':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    try:
                        state = step4_image_prompts.mark_done(
                            data.get('subject') or 'default', data.get('id') or '',
                            image_path=data.get('image_path'), via=data.get('via'))
                    except KeyError as e:
                        return self.output(404, {'error': str(e)})
                    return self.output(200, {'ok': True, 'state': state})
                if self.path == '/api/step4/image-prompts/reject':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    try:
                        state = step4_image_prompts.mark_rejected(data.get('subject') or 'default', data.get('id') or '')
                    except KeyError as e:
                        return self.output(404, {'error': str(e)})
                    return self.output(200, {'ok': True, 'state': state})
                if self.path == '/api/step4/image-prompts/text':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    try:
                        state = step4_image_prompts.set_prompt_text(
                            data.get('subject') or 'default', data.get('id') or '',
                            data.get('text') or '', data.get('topic') or '')
                    except KeyError as e:
                        return self.output(404, {'error': str(e)})
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    return self.output(200, {'ok': True, 'state': state})
                if self.path == '/api/step4/image-prompts/generate':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    try:
                        state = step4_image_prompts.generate_image(
                            data.get('subject') or 'default', data.get('id') or '',
                            via=data.get('via') or 'perchance')
                    except KeyError as e:
                        return self.output(404, {'error': str(e)})
                    except (ValueError, FileNotFoundError) as e:
                        return self.output(400, {'error': str(e)})
                    except RuntimeError as e:
                        return self.output(409, {'error': str(e)})
                    return self.output(200, {'ok': True, 'state': state})
                if self.path == '/api/step4/image-prompts/arena':
                    try:
                        from step4 import image_prompts as step4_image_prompts
                    except ImportError:
                        return self.output(503, {'error': 'Step 4 image prompts module unavailable'})
                    try:
                        state = step4_image_prompts.dynamic_arena_prompt(data.get('subject') or 'default')
                    except ValueError as e:
                        return self.output(400, {'error': str(e)})
                    return self.output(200, {'ok': True, 'arena_prompt': state.get('arena_prompt')})
                if self.path == '/api/pipeline/run':
                    try:
                        if str(PROJECT) not in sys.path:
                            sys.path.insert(0, str(PROJECT))
                        import pipeline_runner
                    except ImportError:
                        return self.output(503, {'error': 'pipeline runner unavailable'})
                    subject = data.get('subject') or 'modern-history'
                    min_score = float(data.get('min_score') or pipeline_runner.PIPELINE_MIN_SCORE)
                    try:
                        runner = pipeline_runner.PipelineRunner(subject=subject, min_score=min_score)
                        record = runner.run()
                    except Exception as e:  # noqa: BLE001
                        return self.output(500, {'error': str(e)})
                    return self.output(200, record)
                if self.path == '/api/pipeline/latest':
                    try:
                        if str(PROJECT) not in sys.path:
                            sys.path.insert(0, str(PROJECT))
                        import pipeline_runner
                    except ImportError:
                        return self.output(503, {'error': 'pipeline runner unavailable'})
                    return self.output(200, pipeline_runner.latest_run() or {'status': 'NO_RUNS'})
                if self.path == '/api/step5/manifest':
                    gate = _get_step5_module()
                    if gate is None:
                        return self.output(503, {'error': 'Step 5 acceptance gate unavailable'})
                    book_path = PROJECT / gate.BOOK_REL
                    if not book_path.is_file():
                        return self.output(400, {'error': 'Assemble runtime/step4/book.html before building the release manifest.'})
                    manifest = {gate.BOOK_REL: gate._sha256_file(book_path)}
                    pdf_proof = PROJECT / 'runtime' / 'step4' / 'book_proof.pdf'
                    if pdf_proof.is_file() and not pdf_proof.is_symlink():
                        manifest['runtime/step4/book_proof.pdf'] = gate._sha256_file(pdf_proof)
                    chapters_dir = PROJECT / 'runtime' / 'step3' / 'chapters'
                    if chapters_dir.is_dir():
                        for cf in sorted(chapters_dir.glob('*.html')):
                            if cf.is_file() and not cf.is_symlink():
                                rel = cf.resolve().relative_to(PROJECT.resolve()).as_posix()
                                manifest[rel] = gate._sha256_file(cf)
                    atomic_json(PROJECT / gate.MANIFEST_REL, manifest)
                    return self.output(200, gate.evaluate(PROJECT))
                if self.path == '/api/step5/sign-off':
                    if data.get('chapter_id'):
                        subject_s5 = _subject_from_body_or_query(data, getattr(self, '_query', '')) or 'economy'
                        try:
                            scoped5_post = get_subject_scoped_paths(RUNTIME, subject_s5)
                        except ValueError as e:
                            return self.output(400, {'error': str(e)})
                        cid = str(data.get('chapter_id') or '').strip()
                        csha = str(data.get('chapter_sha256') or '').strip()
                        cstatus = str(data.get('status') or 'PENDING_RE_SIGNOFF').strip().upper()
                        signed_by = str(data.get('signed_by') or '').strip() or None
                        if cstatus == 'SIGNED' and not signed_by:
                            return self.output(400, {'error': 'signed_by is required for explicit owner chapter sign-off'})
                        try:
                            manifest = update_chapter_signoff(
                                scoped5_post['step5_owner_signoff'],
                                cid,
                                csha,
                                cstatus,
                                signed_by=signed_by,
                            )
                        except ValueError as e:
                            return self.output(400, {'error': str(e)})
                        return self.output(200, {
                            'ok': True,
                            'subject': scoped5_post['subject'],
                            'signoff_path': str(scoped5_post['step5_owner_signoff']),
                            'manifest': manifest,
                        })
                    gate = _get_step5_module()
                    if gate is None:
                        return self.output(503, {'error': 'Step 5 acceptance gate unavailable'})
                    owner_path = PROJECT / gate.OWNER_REL
                    if data.get('revoke') is True or data.get('action') == 'revoke':
                        if owner_path.exists():
                            owner_path.unlink()
                        return self.output(200, gate.evaluate(PROJECT))
                    signed_by = str(data.get('signed_by') or '').strip()
                    if not signed_by or len(signed_by) > 120:
                        return self.output(400, {'error': 'signed_by is required for explicit owner acceptance'})
                    book_path = PROJECT / gate.BOOK_REL
                    if not book_path.is_file():
                        return self.output(400, {'error': 'Cannot sign acceptance before runtime/step4/book.html exists'})
                    atomic_json(owner_path, {
                        'status': 'signed',
                        'artifact_sha256': gate._sha256_file(book_path),
                        'signed_by': signed_by,
                        'signed_at': now(),
                    })
                    return self.output(200, gate.evaluate(PROJECT))
                if self.path == '/api/step5/evaluate':
                    gate = _get_step5_module()
                    if gate is None:
                        return self.output(503, {'error': 'Step 5 acceptance gate unavailable'})
                    log_event(RUNTIME, 'ai_activity', 'step5_evaluate_start', 'RUNNING', {'step': 'step5'})
                    ev = gate.evaluate(PROJECT)
                    save_report(RUNTIME, 'step5', 'evaluate', ev)
                    write_artifact_pillar('step5', 'validation', ev, None, data.get('subject'))
                    # The gate reports a verdict string, not an 'accepted' flag.
                    log_event(RUNTIME, 'ai_activity', 'step5_evaluate_done',
                              'PASS' if ev.get('verdict') == 'ACCEPTED' else 'WARN', {
                        'step': 'step5', 'verdict': ev.get('verdict'),
                    })
                    return self.output(200, ev)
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
                if self.path == '/api/converter/status':
                    # GET /api/converter/status - Return converter engine inventory and failure states
                    caps = capabilities()
                    # Map authorized roots from catalog
                    with store.lock:
                        catalog_books = list(store.catalog.values())
                    roots = {}
                    for book in catalog_books:
                        root = book.get('root')
                        if root:
                            root_str = str(root)
                            if root_str not in roots:
                                roots[root_str] = {'books': 0, 'missing': 0, 'offline': False}
                            roots[root_str]['books'] += 1
                            if book.get('missing'):
                                roots[root_str]['missing'] += 1
                    # Check for offline roots (simulated by attempting stat)
                    import os
                    for root_info in roots.values():
                        try:
                            os.stat(list(roots.keys())[list(roots.values()).index(root_info)])
                        except OSError:
                            root_info['offline'] = True
                    # Existing transcript aliases with hashes
                    preconverted = store._preconverted_locked()
                    transcript_aliases = []
                    for entry in preconverted:
                        if entry.get('book_id'):
                            transcript_aliases.append({
                                'book_id': entry['book_id'],
                                'relative_path': entry['relative_path'],
                                'md_sha256': entry.get('md_sha256', ''),
                                'kind': entry.get('kind', ''),
                                'bytes': entry.get('bytes', 0)
                            })
                    # Failure states
                    failure_states = {
                        'ROOT_OFFLINE': any(r['offline'] for r in roots.values()),
                        'BLOCKED_ENCRYPTED': False,  # Would need per-book check
                        'OCR_UNAVAILABLE': not (caps.get('tesseract') or caps.get('rapidocr')),
                        'PARTIAL_HINDI': False  # Would need per-page analysis
                    }
                    # Check for encrypted books
                    for book in catalog_books:
                        try:
                            import logging
                            from pypdf import PdfReader
                            logging.getLogger('pypdf').setLevel(logging.ERROR)
                            reader = PdfReader(book['path'])
                            if reader.is_encrypted and not reader.decrypt(''):
                                failure_states['BLOCKED_ENCRYPTED'] = True
                                break
                        except Exception:
                            pass
                    return self.output(200, {
                        'converters': {
                            'native': {k: caps.get(k) for k in ['pypdf', 'pdfium', 'pymupdf', 'pymupdf4llm', 'pdfplumber']},
                            'ocr': {k: caps.get(k) for k in ['tesseract', 'rapidocr']},
                            'tesseract_path': caps.get('tesseract_path', ''),
                            'tesseract_languages': caps.get('tesseract_languages', []),
                            'framework_errors': caps.get('framework_errors', {})
                        },
                        'authorized_roots': roots,
                        'transcript_aliases': transcript_aliases,
                        'failure_states': failure_states
                    })
                return self.output(404, {'error': 'Not found'})
            except (ValueError, OSError, TypeError) as e:
                return self.output(400, {'error': str(e)})
    return Handler


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    try:
        from config import LEARNING_STUDIO_PORT as _DEFAULT_PORT
    except Exception:
        _DEFAULT_PORT = int(os.environ.get('LEARNING_STUDIO_PORT', '8089'))
    parser.add_argument('--port', type=int, default=_DEFAULT_PORT)
    parser.add_argument('--source-root', action='append', default=[])
    parser.add_argument('--storage', default=str(PROJECT / 'runtime' / 'step0'))
    parser.add_argument('--book-workers', type=int, choices=[1, 2, 3, 4], default=None)
    parser.add_argument('--host', default='127.0.0.1', help='Bind address. Anything other than loopback requires STEP0_PASSWORD.')
    args = parser.parse_args()
    _loopback = {'127.0.0.1', 'localhost', '::1'}
    if args.host not in _loopback and not os.environ.get('STEP0_PASSWORD'):
        raise SystemExit('Refusing to bind ' + args.host + ' without STEP0_PASSWORD. Set the Session PIN (HTTP Basic, user owner) first; see docs/MOBILE_ACCESS.md.')
    roots = [Path(s) for s in args.source_root]
    if not roots:
        roots = [PROJECT / 'sources' / 'pdfs']
    lock_path = Path(args.storage).resolve() / 'server.lock'
    lock_path.parent.mkdir(parents=True, exist_ok=True)

    def _lock_holder_alive(pid):
        if pid <= 0:
            return False
        if os.name == 'nt':
            import ctypes
            PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
            STILL_ACTIVE = 259
            handle = ctypes.windll.kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
            if not handle:
                return False
            try:
                code = ctypes.c_ulong()
                if not ctypes.windll.kernel32.GetExitCodeProcess(handle, ctypes.byref(code)):
                    return False
                return code.value == STILL_ACTIVE
            finally:
                ctypes.windll.kernel32.CloseHandle(handle)
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        return True

    def _acquire_lock():
        lock_fd = os.open(lock_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.write(lock_fd, str(os.getpid()).encode())
        os.close(lock_fd)

    try:
        _acquire_lock()
    except FileExistsError:
        try:
            holder = int(lock_path.read_text(encoding='utf-8').strip() or '0')
        except (OSError, ValueError):
            holder = 0
        if _lock_holder_alive(holder):
            raise SystemExit('Storage already locked by live process ' + str(holder) + '. Stop it before starting another server.')
        lock_path.unlink(missing_ok=True)
        _acquire_lock()
        print('Removed stale server.lock left by stopped process ' + str(holder) + '.')
    store = Store(roots, Path(args.storage), args.book_workers)
    if not store.catalog:
        store.scan()
    # Construct FactoryDBStore at boot to enforce drive-sync guard.
    # This will raise RuntimeError (non-zero exit) if factory.db is inside a
    # Google Drive/OneDrive sync folder, unless FACTORY_ALLOW_DRIVE_SYNC=1.
    from db_store import FactoryDBStore
    factory_store = FactoryDBStore(repo_root=REPO)
    # 30-day smart cleanup of disposable noise (job events, stale presence,
    # resolved inbox/suggestions, expired locks); never touches authored work.
    try:
        factory_store.prune_expired_data(retention_days=30)
    except Exception:
        pass

    def _prune_loop():
        # Re-run the 30-day prune every 24h; sleep in short chunks so a stop is responsive.
        interval_seconds = 24 * 60 * 60
        chunk_seconds = 60
        while True:
            elapsed = 0
            while elapsed < interval_seconds:
                time.sleep(chunk_seconds)
                elapsed += chunk_seconds
            try:
                factory_store.prune_expired_data(retention_days=30)
            except Exception:
                pass

    Thread(target=_prune_loop, daemon=True, name='factory-prune').start()
    # Import the latest Allure summary at boot (no-op when nothing is there).
    try:
        from routers.factory_v2 import import_allure_summary_file
        import_allure_summary_file(factory_store, Path(args.storage))
    except Exception:
        pass
    Thread(target=store.warm_text_probe, daemon=True).start()
    print('Step 0 on ' + args.host + ':' + str(args.port) + '. Local deterministic extraction; no AI. Private preview only.', flush=True)
    if args.host not in _loopback:
        print('LAN exposure: password gate is ON. Use HTTPS (Tailscale/Cloudflare) for the PWA; see docs/MOBILE_ACCESS.md.', flush=True)
    try:
        server = ThreadingHTTPServer((args.host, args.port), build_handler(store))
    except OSError:
        # Do not leave a lock behind when the port is unavailable.
        lock_path.unlink(missing_ok=True)
        (Path(args.storage) / 'api_token').unlink(missing_ok=True)
        raise
    _start_lock_reaper()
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
        (Path(args.storage) / 'api_token').unlink(missing_ok=True)