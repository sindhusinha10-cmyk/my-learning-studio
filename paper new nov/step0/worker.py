"""Deterministic local PDF inspection/conversion worker. No model/API calls.

Extraction is two explicit passes. Pass 1 is fast multi-worker pypdf (with a
pdfium text fallback) for every PDF sheet. Pass 2 is a separate OCR pass only
for the pages pass 1 flags as empty, near-empty or mixed. Both passes publish
their own job state (native_pass and ocr_pass), and verified OCR evidence from
earlier runs of the same book is reused instead of repeated.

The worker has no wall clock kill. The server owns the optional per-book limit
STEP0_BOOK_TIMEOUT_SECONDS, whose default 0 disables killing so a large book is
not stopped mid-run; per-page ledgers and owner cancel remain the controls.

reconcile_book_state() records a COMPLETED book status only from existing,
checksum verified evidence (a completed run state plus book.md, or an explicit
Markdown artifact). It preserves the historical status of failed jobs and
never claims a fresh worker run for an external artifact.

Fenced leases: one active attempt per book. Lease file at
<storage>/leases/<book_id>.json contains {pid, job_id, started_at, hostname}.
Kill injection: STEP0_KILL_AT env var controls simulated failure at boundaries
(temp_write, rename, db_commit, response). Idempotency keys for convert requests.
"""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
import platform
import socket
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import traceback
import uuid

# Step 0 silent-poisoning guards
try:
    import step0_guards as _guards
except ImportError:  # pragma: no cover
    _guards = None

# book_index_loader for duplicate source lookup
try:
    import book_index_loader as _loader
except ImportError:  # pragma: no cover
    _loader = None


def _configure_local_dlls():
    """Use a locally provisioned MSVC runtime when the machine lacks the redistributable."""
    if os.name != 'nt':
        return
    candidates = []
    configured = os.environ.get('STEP0_MSVC_DIR')
    if configured:
        candidates.append(Path(configured))
    candidates.append(Path(sys.prefix) / 'Lib' / 'site-packages' / 'step0_msvc')
    candidates.append(Path(__file__).resolve().parent / 'vendor' / 'msvc')
    # Add onnxruntime capi directory for RapidOCR DLL dependencies
    onnxruntime_capi = Path(sys.prefix) / 'Lib' / 'site-packages' / 'onnxruntime' / 'capi'
    if onnxruntime_capi.is_dir():
        candidates.append(onnxruntime_capi)
    # Also add the venv site-packages root for other native modules
    venv_site_packages = Path(sys.prefix) / 'Lib' / 'site-packages'
    if venv_site_packages.is_dir():
        candidates.append(venv_site_packages)
    for candidate in candidates:
        if candidate.is_dir():
            try:
                os.add_dll_directory(str(candidate))
            except OSError:
                continue


_configure_local_dlls()


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=True, indent=2), encoding='utf-8')
    for attempt in range(5):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if attempt == 4:
                raise
            time.sleep(0.03)


def _kill_injection_point(label):
    """Simulate a kill at a publication boundary for testing.
    Controlled by STEP0_KILL_AT env var: temp_write, rename, db_commit, response.
    """
    kill_at = os.environ.get('STEP0_KILL_AT', '').strip().lower()
    if kill_at and kill_at == label:
        raise RuntimeError(f'KILL_INJECTION at {label}')


def _lease_path(storage, book_id):
    return Path(storage) / 'leases' / f'{book_id}.json'


def create_lease(storage, book_id, job_id):
    """Create a fenced lease for one book. Returns True if acquired, False if held by another active job."""
    lease_file = _lease_path(storage, book_id)
    lease_file.parent.mkdir(parents=True, exist_ok=True)
    if lease_file.is_file():
        try:
            existing = json.loads(lease_file.read_text(encoding='utf-8'))
            existing_pid = existing.get('pid')
            if existing_pid and _pid_is_alive(existing_pid):
                return False
        except (OSError, json.JSONDecodeError):
            pass
    lease_data = dict(
        book_id=book_id,
        job_id=job_id,
        pid=os.getpid(),
        started_at=now(),
        hostname=socket.gethostname(),
    )
    atomic_json(lease_file, lease_data)
    return True


def check_lease(storage, book_id, job_id):
    """Verify this job still holds the lease. Returns True if valid, False if stolen/expired."""
    lease_file = _lease_path(storage, book_id)
    if not lease_file.is_file():
        return False
    try:
        existing = json.loads(lease_file.read_text(encoding='utf-8'))
        return existing.get('job_id') == job_id and existing.get('pid') == os.getpid()
    except (OSError, json.JSONDecodeError):
        return False


def release_lease(storage, book_id, job_id):
    """Release the lease if we own it."""
    lease_file = _lease_path(storage, book_id)
    if not lease_file.is_file():
        return
    try:
        existing = json.loads(lease_file.read_text(encoding='utf-8'))
        if existing.get('job_id') == job_id and existing.get('pid') == os.getpid():
            lease_file.unlink()
    except (OSError, json.JSONDecodeError):
        pass


def _pid_is_alive(pid):
    """Check if a PID is still running. Cross-platform best effort."""
    try:
        if os.name == 'posix':
            os.kill(pid, 0)
            return True
        else:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            handle = kernel32.OpenProcess(0x100000, False, pid)  # SYNCHRONIZE
            if handle:
                kernel32.CloseHandle(handle)
                return True
            return False
    except (OSError, ProcessLookupError, AttributeError):
        return False


def reconcile_leases(storage):
    """Scan for stale leases on restart. Returns list of (book_id, job_id) for leases to interrupt."""
    lease_dir = Path(storage) / 'leases'
    if not lease_dir.is_dir():
        return []
    stale = []
    for lease_file in lease_dir.glob('*.json'):
        try:
            data = json.loads(lease_file.read_text(encoding='utf-8'))
            book_id = data.get('book_id')
            job_id = data.get('job_id')
            pid = data.get('pid')
            if book_id and job_id and pid and not _pid_is_alive(pid):
                stale.append((book_id, job_id))
                lease_file.unlink()
        except (OSError, json.JSONDecodeError):
            continue
    return stale


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def content_addressed_store(storage, md_bytes, source_hash, config_hash):
    """Store MD artifact content-addressed by SHA-256.
    
    Returns (stored_path, md_sha256, reused, conflict).
    - stored_path: Path where the artifact was stored (or already exists)
    - md_sha256: SHA-256 of the MD content
    - reused: True if identical content already existed
    - conflict: True if same size but different content (new version created)
    """
    storage = Path(storage)
    content_hash = hashlib.sha256(md_bytes).hexdigest()
    content_dir = storage / 'content' / content_hash[:2] / content_hash[2:4]
    content_dir.mkdir(parents=True, exist_ok=True)
    content_file = content_dir / f'{content_hash}.md'
    
    if content_file.is_file():
        existing_bytes = content_file.read_bytes()
        if len(existing_bytes) == len(md_bytes):
            if existing_bytes == md_bytes:
                return str(content_file), content_hash, True, False
            else:
                # Same size, different content - conflict, create new version
                version = 1
                while True:
                    versioned_file = content_dir / f'{content_hash}.v{version}.md'
                    if not versioned_file.is_file():
                        break
                    version += 1
                temp = versioned_file.with_name(versioned_file.name + '.tmp')
                temp.write_bytes(md_bytes)
                os.replace(temp, versioned_file)
                return str(versioned_file), content_hash, False, True
        else:
            # Different size - normal new content
            temp = content_file.with_name(content_file.name + '.tmp')
            temp.write_bytes(md_bytes)
            os.replace(temp, content_file)
            return str(content_file), content_hash, False, False
    else:
        # New content
        temp = content_file.with_name(content_file.name + '.tmp')
        temp.write_bytes(md_bytes)
        os.replace(temp, content_file)
        return str(content_file), content_hash, False, False


def page_ledger(pages, source_hash, printed_labels=None):
    """Build page ledger from inspection pages data.
    
    Returns dict with ledger array and metadata for pages.json.
    Each ledger entry: {sheet, status, printed_label, char_count, word_count, issues[]}
    """
    if printed_labels is None:
        printed_labels = {}
    
    ledger = []
    for p in pages:
        sheet = p.get('page')
        route = p.get('route', 'UNKNOWN')
        native_chars = p.get('native_chars', 0) or 0
        text = ''
        if route in ('NATIVE', 'MIXED', 'OCR', 'BLANK_CANDIDATE'):
            # Text would be in the native/ocr directories; we only have char count here
            text = 'x' * native_chars  # placeholder for word count estimation
        word_count = len(text.split()) if text else 0
        
        issues = []
        if route == 'ERROR':
            issues.append('PAGE_INSPECTION_FAILED')
        if route == 'MIXED':
            issues.append('MIXED_PAGE_REVIEW')
        if route == 'BLANK_CANDIDATE':
            issues.append('BLANK_CANDIDATE_REVIEW')
        if p.get('flags'):
            issues.extend(p['flags'])
        
        status_map = {
            'NATIVE': 'NATIVE_TEXT',
            'MIXED': 'MIXED_NATIVE_OCR',
            'OCR': 'OCR_ONLY',
            'BLANK_CANDIDATE': 'BLANK_CANDIDATE',
            'ERROR': 'ERROR',
        }
        status = status_map.get(route, 'UNKNOWN')
        
        ledger.append({
            'sheet': sheet,
            'status': status,
            'printed_label': printed_labels.get(sheet),
            'char_count': native_chars,
            'word_count': word_count,
            'issues': issues,
        })
    
    return {
        'source_sha256': source_hash,
        'ledger': ledger,
        'total_sheets': len(ledger),
        'printed_labels_known': sum(1 for v in printed_labels.values() if v is not None),
    }


def reuse_check(storage, source_hash, config_hash):
    """Check if an existing MD artifact can be reused.
    
    Returns (can_reuse, existing_md_path, existing_md_sha256, existing_run_dir) or (False, None, None, None).
    Matches on source_hash + config_hash combination.
    """
    storage = Path(storage)
    reuse_index = storage / 'reuse_index.json'
    
    if not reuse_index.is_file():
        return False, None, None, None
    
    try:
        index = json.loads(reuse_index.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        return False, None, None, None
    
    key = f'{source_hash}:{config_hash}'
    if key in index:
        entry = index[key]
        md_path = entry.get('md_path')
        md_sha256 = entry.get('md_sha256')
        run_dir = entry.get('run_dir')
        if md_path and Path(md_path).is_file():
            # Verify the stored MD still matches
            if sha(Path(md_path)) == md_sha256:
                return True, md_path, md_sha256, run_dir
    
    return False, None, None, None


def update_reuse_index(storage, source_hash, config_hash, md_path, md_sha256, run_dir=None):
    """Update the reuse index with a new source_hash:config_hash -> MD mapping."""
    storage = Path(storage)
    reuse_index = storage / 'reuse_index.json'
    
    if reuse_index.is_file():
        try:
            index = json.loads(reuse_index.read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            index = {}
    else:
        index = {}
    
    key = f'{source_hash}:{config_hash}'
    entry = {
        'md_path': str(md_path),
        'md_sha256': md_sha256,
        'source_sha256': source_hash,
        'config_hash': config_hash,
        'indexed_at': now(),
    }
    if run_dir:
        entry['run_dir'] = str(run_dir)
    index[key] = entry
    
    atomic_json(reuse_index, index)


def tesseract_binary():
    """PATH first, then the standard Windows install. Never assume it exists."""
    found = shutil.which('tesseract')
    if found:
        return found
    candidate = Path(r'C:\Program Files\Tesseract-OCR\tesseract.exe')
    if candidate.is_file():
        return str(candidate)
    return None


_CAPABILITIES = None


def module_status(name):
    try:
        importlib.import_module(name)
        return True, ''
    except Exception as error:
        return False, str(error)[:240]


def capabilities():
    global _CAPABILITIES
    if _CAPABILITIES is not None:
        return dict(_CAPABILITIES)
    exe = tesseract_binary()
    langs = []
    if exe:
        try:
            p = subprocess.run([exe, '--list-langs'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=15)
            skip = {'list', 'of', 'available', 'languages', 'in'}
            langs = sorted({s.strip() for s in p.stdout.splitlines() if re.fullmatch(r'[a-z_]+', s.strip()) and s.strip() not in skip})
        except (OSError, subprocess.TimeoutExpired):
            pass
    checks = {name: module_status(module) for name, module in {
        'pypdf': 'pypdf', 'pdfium': 'pypdfium2', 'pymupdf': 'pymupdf', 'pymupdf4llm': 'pymupdf4llm',
        'pdfplumber': 'pdfplumber', 'pillow': 'PIL', 'rapidocr': 'rapidocr_onnxruntime',
    }.items()}
    result = {name: checks[name][0] for name in checks}
    result.update({'tesseract': bool(exe), 'tesseract_path': exe or '', 'tesseract_languages': langs,
                   'python': sys.version.split()[0], 'external_ai': False,
                   'framework_errors': {name: value[1] for name, value in checks.items() if value[1]}})
    _CAPABILITIES = result
    return dict(result)


def layout_pages(source, engine):
    """Layout-aware native text as {1-based page: markdown}. Explicit engine only."""
    pages = {}
    if engine == 'pymupdf4llm':
        import pymupdf4llm
        chunks = pymupdf4llm.to_markdown(str(source), page_chunks=True)
        for index, chunk in enumerate(chunks):
            text = chunk.get('text') if isinstance(chunk, dict) else str(chunk)
            if text and text.strip():
                pages[index + 1] = text.strip()
        return pages
    if engine == 'pdfplumber':
        import pdfplumber
        with pdfplumber.open(str(source)) as pdf:
            for index, page in enumerate(pdf.pages):
                try:
                    text = page.extract_text(layout=True) or page.extract_text() or ''
                except Exception:
                    text = ''
                tables = []
                try:
                    for table in page.extract_tables():
                        rows = [[(cell or '').replace('\n', ' ').strip() for cell in row] for row in table if any(row)]
                        if len(rows) < 2:
                            continue
                        lines = ['| ' + ' | '.join(rows[0]) + ' |', '| ' + ' | '.join('---' for _ in rows[0]) + ' |']
                        lines += ['| ' + ' | '.join(row) + ' |' for row in rows[1:]]
                        tables.append('\n'.join(lines))
                except Exception:
                    pass
                if tables:
                    text = (text + '\n\n' if text.strip() else '') + '\n\n'.join(tables)
                if text.strip():
                    pages[index + 1] = text.strip()
        return pages
    return pages


def image_count(page):
    """Count reachable raster objects, including forms; no image decoding."""
    seen = set()
    def walk(resources, depth=0):
        if depth > 12 or not resources:
            return 0
        resources = resources.get_object()
        xobjects = resources.get('/XObject', {}).get_object() if hasattr(resources.get('/XObject', {}), 'get_object') else {}
        count = 0
        for obj in xobjects.values():
            tag = (getattr(obj, 'idnum', None), getattr(obj, 'generation', None))
            if tag[0] is not None:
                if tag in seen:
                    continue
                seen.add(tag)
            obj = obj.get_object()
            if obj.get('/Subtype') == '/Image':
                count += 1
            elif obj.get('/Subtype') == '/Form':
                count += walk(obj.get('/Resources'), depth + 1)
        return count
    return walk(page.get('/Resources'))


def text_quality(text):
    useful = sum(c.isalnum() for c in text)
    bad = sum(c == '\ufffd' or (ord(c) < 32 and c not in '\n\t\r') for c in text)
    return useful, bad / max(1, len(text))


def blank_render(doc, index):
    """Near-white rendered page is only a heuristic; retain flag for review."""
    from PIL import ImageStat
    page = doc[index]
    bitmap = page.render(scale=0.55)
    image = bitmap.to_pil().convert('L')
    nonwhite = sum(image.histogram()[:245]) / max(1, image.width * image.height)
    bitmap.close()
    page.close()
    return nonwhite < 0.0001


def _inspect_slice(source, first, last, native_dir):
    """Pass 1 page process: fast pypdf native text (with pdfium fallback) for a contiguous slice."""
    from pypdf import PdfReader
    try:
        import pypdfium2 as pdfium
    except ImportError:
        pdfium = None
    reader = PdfReader(str(source))
    doc = pdfium.PdfDocument(str(source)) if pdfium else None
    native_dir = Path(native_dir)
    native_dir.mkdir(exist_ok=True)
    items = []
    for i in range(first, last):
        try:
            page = reader.pages[i]
            text = page.extract_text() or ''
            method = 'pypdf'
            useful, bad = text_quality(text)
            if doc is not None and (useful < 40 or bad > 0.02):
                pp = doc[i]
                tp = pp.get_textpage()
                alt = tp.get_text_range()
                tp.close()
                pp.close()
                au, ab = text_quality(alt)
                if au > useful and ab <= bad:
                    text, method = alt, 'pdfium-text'
                    useful, bad = au, ab
            raster = image_count(page)
            route = 'NATIVE' if useful >= 40 and bad <= 0.02 else 'OCR'
            reason = 'Readable native text candidate; fidelity still needs review.' if route == 'NATIVE' else 'Little or suspect native text, including possible vector/scanned content.'
            if doc is not None and route == 'OCR' and not text.strip() and blank_render(doc, i):
                route, reason = 'BLANK_CANDIDATE', 'Near-white render and no native text; inspect page ledger before acceptance.'
            if route == 'NATIVE' and raster:
                route, reason = 'MIXED', 'Native text plus raster objects. Keep native text and inspect OCR additions separately.'
            item = dict(page=i + 1, printed_label=None, native_chars=len(text), image_objects=raster,
                        route=route, reason=reason, text_method=method,
                        flags=['MIXED_PAGE_REVIEW'] if route == 'MIXED' else [])
            (native_dir / f'{i+1:05}.txt').write_text(text, encoding='utf-8')
        except Exception as e:
            item = dict(page=i + 1, printed_label=None, native_chars=0, image_objects=None,
                        route='ERROR', reason=str(e), flags=['PAGE_INSPECTION_FAILED'])
        items.append(item)
    if doc is not None:
        doc.close()
    return items


NEAR_EMPTY_NATIVE_CHARS = 40
OCR_ROUTES = ('OCR', 'MIXED')


def two_pass_summary(pages):
    """Split pass 1 inspection into explicit native and OCR pass records.

    empty_pages are sheets whose native text is below the near-empty threshold,
    including blank candidates. flagged_pages are the sheets pass 2 must OCR:
    the OCR and MIXED routes. MIXED pages keep native text first and merge only
    OCR additions. Blank candidates are not OCRed; they stay in the page ledger
    for review. The summary is plain state data and never invents OCR results.
    """
    empty = [p['page'] for p in pages
             if p.get('route') != 'ERROR' and int(p.get('native_chars') or 0) < NEAR_EMPTY_NATIVE_CHARS]
    flagged = [p['page'] for p in pages if p.get('route') in OCR_ROUTES]
    return dict(
        native_pass=dict(done=True, pages=len(pages), empty_pages=empty, empty_page_count=len(empty),
                         flagged_pages=flagged, flagged_page_count=len(flagged),
                         method='pypdf text with pdfium text fallback',
                         note='Pass 1 reads native text only; it does not OCR.'),
        ocr_pass=dict(required=flagged, required_count=len(flagged), done=[], done_count=0,
                      reused_count=0, fresh_count=0, failed_pages=[],
                      skipped_reason=None if flagged else 'No page was flagged by the native pass; OCR not required.'),
    )


def inspect_pdf(source, run, update, workers=2):
    """Pass 1: text-selectable pages are extracted in parallel slices. OCR is a separate
    pass only for pages flagged empty or image-only, so text pages never wait on OCR."""
    from pypdf import PdfReader
    update(status='RUNNING', phase='Inspecting pages', pages_done=0, page_count=0, current_page=0)
    reader = PdfReader(str(source))
    if reader.is_encrypted and not reader.decrypt(''):
        raise RuntimeError('Encrypted PDF requires an authorized readable copy. No password guessing or bypass attempted.')
    total = len(reader.pages)
    workers = max(1, int(workers or 1))
    update(page_count=total)
    slices = [(start, min(start + 32, total)) for start in range(0, total, 32)]
    results = {}
    with ProcessPoolExecutor(max_workers=workers if total > 32 else 1) as pool:
        futures = {pool.submit(_inspect_slice, str(source), first, last, str(run / 'native')): (first, last)
                   for first, last in slices}
        for future in as_completed(futures):
            first, last = futures[future]
            try:
                items = future.result()
            except Exception as error:
                items = [dict(page=p, printed_label=None, native_chars=0, image_objects=None,
                              route='ERROR', reason='Inspection slice failed: ' + str(error),
                              flags=['PAGE_INSPECTION_FAILED']) for p in range(first + 1, last + 1)]
            for item in items:
                results[item['page']] = item
            update(phase='Inspecting pages', pages_done=len(results), page_count=total, current_page=last,
                   pages=[results[p] for p in range(1, total + 1) if p in results])
    pages = []
    for p in range(1, total + 1):
        item = results.get(p)
        if item is None:
            item = dict(page=p, printed_label=None, native_chars=0, image_objects=None,
                        route='ERROR', reason='Inspection slice did not return this page.',
                        flags=['PAGE_INSPECTION_FAILED'])
        pages.append(item)
        update(pages=pages)
    # Repeating watermark-only text is not meaningful body extraction.
    fingerprints = []
    for p in pages:
        f = run / 'native' / f'{p["page"]:05}.txt'
        fingerprints.append(re.sub(r'\s+', ' ', f.read_text(encoding='utf-8') if f.exists() else '').strip())
    counts = Counter(t for t in fingerprints if t)
    for item, text in zip(pages, fingerprints):
        if len(pages) >= 3 and text and len(text) < 500 and counts[text] >= max(3, len(pages) * 0.6):
            item.update(route='OCR', reason='Repeated short native text may be watermark/header only.')
            item['flags'].append('REPEATED_TEXT')
    return pages


def source_backup(source, storage, expected):
    dest = storage / 'backups' / expected / 'original.pdf'
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        if sha(dest) != expected:
            raise RuntimeError('Existing backup checksum mismatch. Original left untouched; repair storage before retry.')
        return dest
    temp = dest.with_name(uuid.uuid4().hex + '.part')
    try:
        shutil.copyfile(source, temp)
        if sha(temp) != expected:
            raise RuntimeError('Source changed during backup or copy failed checksum verification.')
        os.replace(temp, dest)
    finally:
        if temp.exists():
            temp.unlink()
    return dest


_RAPID = None


def ocr_page(source, index, engine, language, page_dir, save_figure=False):
    """Independent page process, with real PID and persistent attempt/error evidence."""
    import pypdfium2 as pdfium
    import numpy as np
    global _RAPID
    page_dir = Path(page_dir)
    status_file = page_dir / f'{index:05}.json'
    state = dict(page=index, pid=os.getpid(), status='RUNNING', engine=engine, language=language, started_at=now())
    atomic_json(status_file, state)
    start = time.monotonic()
    image_path = page_dir / f'{index:05}.png'
    figure_file = None
    work_path = image_path
    try:
        doc = pdfium.PdfDocument(source)
        page = doc[index - 1]
        # Bound raster dimensions without dropping a page from the ledger.
        width, height = page.get_size()
        scale = min(2.5, 3600 / max(width, height))
        bitmap = page.render(scale=scale)
        image = bitmap.to_pil().convert('RGB')
        bitmap.close()
        page.close()
        doc.close()
        if save_figure:
            figures_dir = page_dir.parent / 'figures'
            figures_dir.mkdir(parents=True, exist_ok=True)
            target = figures_dir / f'page_{index:03d}.png'
            image.save(target)
            figure_file = 'figures/' + target.name
            work_path = target
            state.update(figure_file=figure_file)
        else:
            image.save(image_path)
        scores = []
        if engine == 'tesseract':
            # Tesseract can emit bytes that are not cp1252 decodable. Without an explicit
            # encoding the reader thread dies, stdout comes back None, and the page fails
            # with a misleading attribute error.
            result = subprocess.run([tesseract_binary() or 'tesseract', str(work_path), 'stdout', '-l', language, '--psm', '3'],
                                    capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
            if result.returncode:
                raise RuntimeError((result.stderr or '')[-1500:] or 'Tesseract failed')
            text = result.stdout or ''
        else:
            if language != 'eng':
                raise RuntimeError('Bundled RapidOCR route is not qualified for Hindi. Install/qualify local Tesseract hin+eng or another approved Hindi engine.')
            if _RAPID is None:
                from rapidocr_onnxruntime import RapidOCR
                _RAPID = RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1)
            results, _ = _RAPID(np.array(image))
            text = '\n'.join(str(r[1]) for r in (results or []))
            scores = [float(r[2]) for r in (results or [])]
        if not text.strip():
            if not figure_file:
                figures_dir = page_dir.parent / 'figures'
                figures_dir.mkdir(parents=True, exist_ok=True)
                target = figures_dir / f'page_{index:03d}.png'
                image.save(target)
                figure_file = 'figures/' + target.name
                state.update(figure_file=figure_file)
            text = f'[NO_OCR_TEXT_DETECTED: {figure_file}]'
        text_file = page_dir / f'{index:05}.txt'
        text_file.write_text(text, encoding='utf-8')
        state.update(status='COMPLETED', chars=len(text), text_file=text_file.name, figure_file=figure_file,
                     confidence_min=min(scores) if scores else None,
                     confidence_mean=sum(scores)/len(scores) if scores else None,
                     flags=['OCR_TEXT_REQUIRES_REVIEW'] + (['LOW_OCR_CONFIDENCE'] if scores and min(scores) < .75 else []))
    except Exception as e:
        state.update(status='ERROR', error=str(e))
    finally:
        state.update(finished_at=now(), seconds=round(time.monotonic() - start, 2))
        atomic_json(status_file, state)
        if image_path.exists():
            image_path.unlink()
    return state


def reuse_ocr_page(prior_runs, index, engine, language, run):
    """Pass 2 shortcut: reuse verified completed OCR evidence from a prior run of the same
    book when the engine and language match. Evidence is copied into this run's ledger with
    an explicit reuse flag; missing or mismatched evidence falls through to fresh OCR."""
    for prior in prior_runs:
        prior = Path(prior)
        try:
            prior_state = json.loads((prior / 'ocr' / f'{index:05}.json').read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if not isinstance(prior_state, dict) or prior_state.get('status') != 'COMPLETED':
            continue
        if prior_state.get('engine') != engine or prior_state.get('language', 'eng') != language:
            continue
        source_text = prior / 'ocr' / str(prior_state.get('text_file') or '')
        if not source_text.is_file():
            continue
        text = source_text.read_text(encoding='utf-8')
        page_dir = run / 'ocr'
        page_dir.mkdir(exist_ok=True)
        (page_dir / f'{index:05}.txt').write_text(text, encoding='utf-8')
        figure_file = None
        referenced = prior_state.get('figure_file')
        if referenced:
            source_figure = prior / referenced
            if source_figure.is_file():
                target = run / 'figures' / Path(referenced).name
                target.parent.mkdir(exist_ok=True)
                if not target.exists():
                    shutil.copyfile(source_figure, target)
                figure_file = 'figures/' + target.name
        flags = list(dict.fromkeys((prior_state.get('flags') or []) + ['OCR_TEXT_REQUIRES_REVIEW', 'OCR_REUSE_PRIOR_RUN']))
        state = dict(page=index, pid=os.getpid(), status='COMPLETED', engine=engine, language=language,
                     chars=len(text), text_file=f'{index:05}.txt', figure_file=figure_file,
                     confidence_min=prior_state.get('confidence_min'), confidence_mean=prior_state.get('confidence_mean'),
                     reused_from=prior.name, flags=flags, started_at=now(), finished_at=now(), seconds=0)
        atomic_json(page_dir / f'{index:05}.json', state)
        return state
    return None



def _read_json_file(path, default):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return default


def _write_json_if_changed(path, data):
    """Atomic write only when the serialized document actually changed."""
    path = Path(path)
    text = json.dumps(data, ensure_ascii=True, indent=2)
    try:
        if path.read_text(encoding='utf-8') == text:
            return False
    except OSError:
        pass
    atomic_json(path, data)
    return True


SHEET_MARKER_PATTERN = re.compile(r'^## PDF sheet ([0-9]{1,6})[ \t]*$', re.M)
HEADER_SOURCE_SHA_PATTERN = re.compile(r'^Source SHA-256: ([0-9a-f]{64})[ \t]*$', re.M)
HEADER_PDF_SHEETS_PATTERN = re.compile(r'^PDF sheets: ([0-9]{1,6})[ \t]*$', re.M)


def _markdown_evidence(path):
    """Read one Markdown artifact and return its hash, size and sheet coverage."""
    path = Path(path)
    data = path.read_bytes()
    text = data.decode('utf-8', errors='replace').replace('\r\n', '\n').replace('\r', '\n')
    sheets = [int(value) for value in SHEET_MARKER_PATTERN.findall(text)]
    header_sha = HEADER_SOURCE_SHA_PATTERN.search(text)
    header_pages = HEADER_PDF_SHEETS_PATTERN.search(text)
    return dict(md_path=str(path.resolve()), md_bytes=len(data),
                md_sha256=hashlib.sha256(data).hexdigest(),
                sheet_markers=len(sheets),
                sheet_first=min(sheets) if sheets else None,
                sheet_last=max(sheets) if sheets else None,
                header_source_sha256=header_sha.group(1) if header_sha else None,
                header_pdf_sheets=int(header_pages.group(1)) if header_pages else None)


def _job_status(job):
    run = Path(job.get('run_dir') or '')
    state = _read_json_file(run / 'state.json', {})
    return state.get('status', job.get('status', 'UNKNOWN'))


def _latest_book_status(storage, book_id):
    jobs = _read_json_file(Path(storage) / 'jobs.json', {})
    status = 'UNKNOWN'
    for job in (jobs.values() if isinstance(jobs, dict) else []):
        if isinstance(job, dict) and job.get('book_id') == book_id:
            status = _job_status(job)
    return status


def _reconcile_job_id(book_id, *parts):
    payload = '|'.join([book_id] + [str(part) for part in parts])
    return 'rc' + hashlib.sha256(payload.encode('utf-8')).hexdigest()[:22]


def _upsert_reconcile_job(storage, jobs, record, book, run_dir):
    """Append one audit job for the reconciliation and keep it last for the book."""
    job = dict(id=record['job_id'], book_id=record['book_id'], action='reconcile', status='COMPLETED',
               engine='none', language=(book or {}).get('language', 'eng'),
               source=(book or {}).get('path'), source_stat=(book or {}).get('source_stat'),
               run_dir=str(run_dir), storage=str(Path(storage)),
               created_at=record.get('reconciled_at') or now(),
               reconciled_job=True,
               reconciled_from_job=(record.get('evidence') or {}).get('job_id'),
               md_sha256=(record.get('evidence') or {}).get('md_sha256'))
    ordered = {jid: value for jid, value in jobs.items() if jid != job['id']}
    ordered[job['id']] = job
    jobs.clear()
    jobs.update(ordered)
    _write_json_if_changed(Path(storage) / 'jobs.json', jobs)
    return job


def _record_step0_meta(target_dir, book_id, subject, md_path, source_sha256, source_path):
    """Record step0_meta.json only after verified non-empty book.md and zero-dash check."""
    md_file = Path(md_path)
    if not md_file.is_file():
        return False
    try:
        if md_file.stat().st_size <= 0:
            return False
        md_text = md_file.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return False
    if not md_text.strip():
        return False
    if '\u2013' in md_text or '\u2014' in md_text:
        return False
    subject_slug = str(subject or 'other').strip() or 'other'
    src_str = str(source_path or '')
    archive_name = Path(src_str).name if src_str else f'{book_id}.pdf'
    archive_path = str(Path(r'E:\learning-studio-archive\done-pdfs') / subject_slug / archive_name)
    meta = {
        'book_id': book_id,
        'subject': subject_slug,
        'source_sha256': source_sha256,
        'source_path': src_str,
        'archive_path': archive_path,
        'md_sha256': sha(md_file),
        'zero_dash_verified': True,
        'verified_at': now(),
    }
    atomic_json(Path(target_dir) / 'step0_meta.json', meta)
    return True


def reconcile_book_state(storage, book_id, job_id=None, md_path=None):
    """Record a COMPLETED book status only from verified existing evidence.

    The helper reads the runtime layout (catalog.json, jobs.json and
    runs/<book_id>/<job_id>/state.json), verifies the Markdown artifact hash and
    the source PDF hash, then writes a stable 'reconciled' record containing the
    evidence, the previous job status and a timestamp. It returns the new status
    string, normally 'COMPLETED'.

    Evidence is one of two kinds:
      RUN_STATE_COMPLETED: a run whose state.json is COMPLETED and whose md_file
        exists with the recorded sha256.
      EXISTING_MARKDOWN_ARTIFACT: an explicit md_path. The artifact is copied
        into a reconcile run directory for serving, its origin path and hash are
        recorded, and fresh_worker_run stays False.

    A failed historical job is never rewritten as COMPLETED. Its state gets a
    reconciled pointer while its own status remains intact. Repeating the call
    with unchanged evidence is idempotent: same timestamp, no duplicate jobs and
    the same returned status. Missing, partial or checksum mismatched evidence
    raises ValueError instead of inventing completion.
    """
    storage = Path(storage)
    if not storage.is_dir():
        raise ValueError('Storage directory is missing: ' + str(storage))
    if not isinstance(book_id, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', book_id):
        raise ValueError('Invalid book id')
    catalog = _read_json_file(storage / 'catalog.json', {})
    jobs = _read_json_file(storage / 'jobs.json', {})
    if not isinstance(jobs, dict):
        jobs = {}
    records = _read_json_file(storage / 'reconciliations.json', {})
    if not isinstance(records, dict):
        records = {}
    book = catalog.get(book_id) if isinstance(catalog, dict) else None
    book_jobs = [(jid, job) for jid, job in jobs.items()
                 if isinstance(job, dict) and job.get('book_id') == book_id]
    real_jobs = [(jid, job) for jid, job in book_jobs if not job.get('reconciled_job')]
    prior = records.get(book_id) if isinstance(records.get(book_id), dict) else None

    active = [jid for jid, job in real_jobs if _job_status(job) in ('QUEUED', 'RUNNING')]
    if active:
        if job_id or md_path:
            raise ValueError('Book has an active job; reconciliation is deferred until it reaches a terminal state.')
        return _latest_book_status(storage, book_id)
    if not job_id and not md_path:
        # Reapply a stable record while its artifact still verifies, unless a
        # newer completed run has appeared since the reconciliation.
        if prior:
            evidence = prior.get('evidence') or {}
            artifact = evidence.get('artifact_md_path')
            reconcile_run = storage / 'runs' / book_id / str(prior.get('job_id') or '')
            source_path = book.get('path') if isinstance(book, dict) else None
            source_now = None
            if source_path and Path(source_path).is_file():
                source_now = sha(Path(source_path))
            try:
                artifact_ok = (bool(artifact) and Path(artifact).is_file() and
                               sha(Path(artifact)) == evidence.get('md_sha256') and
                               Path(artifact).resolve() == (reconcile_run / 'book.md').resolve() and
                               bool(evidence.get('source_sha256')) and
                               source_now == evidence.get('source_sha256'))
            except OSError:
                artifact_ok = False
            newer_completed = []
            if artifact_ok:
                for jid, job in real_jobs:
                    if (job.get('created_at') or '') <= (prior.get('reconciled_at') or ''):
                        continue
                    if _job_status(job) == 'COMPLETED':
                        run = Path(job.get('run_dir') or '')
                        if (run / 'book.md').is_file():
                            newer_completed.append(jid)
            if artifact_ok and not newer_completed:
                record = dict(prior)
                record.setdefault('job_id', _reconcile_job_id(book_id, str(evidence.get('md_sha256') or '')))
                record.setdefault('reconcile_run_dir', str(reconcile_run))
                _upsert_reconcile_job(storage, jobs, record, book, reconcile_run)
                records[book_id] = record
                _write_json_if_changed(storage / 'reconciliations.json', records)
                return 'COMPLETED'

    evidence_state = {}
    evidence_run = None
    evidence_md = None
    mode = None
    evidence_job_id = job_id
    if job_id:
        candidate = jobs.get(job_id)
        if not isinstance(candidate, dict) or candidate.get('book_id') != book_id:
            raise ValueError('Unknown job for this book: ' + str(job_id))
        evidence_run = Path(candidate.get('run_dir') or '')
        evidence_state = _read_json_file(evidence_run / 'state.json', {})
        if candidate.get('reconciled_job') or evidence_state.get('completion_basis') in ('RUN_STATE_COMPLETED', 'EXISTING_MARKDOWN_ARTIFACT'):
            raise ValueError('Job ' + str(job_id) + ' is a reconciliation record, not a worker run.')
        if evidence_state.get('status') != 'COMPLETED':
            raise ValueError('Run ' + str(job_id) + ' is ' + str(evidence_state.get('status')) +
                             '; refusing to promote non-completed evidence.')
        evidence_md = evidence_run / str(evidence_state.get('md_file') or 'book.md')
        mode = 'RUN_STATE_COMPLETED'
    elif md_path:
        evidence_md = Path(md_path)
        mode = 'EXISTING_MARKDOWN_ARTIFACT'
    else:
        candidates = []
        for jid, job in real_jobs:
            run = Path(job.get('run_dir') or '')
            state = _read_json_file(run / 'state.json', {})
            if state.get('status') == 'COMPLETED' and (run / str(state.get('md_file') or 'book.md')).is_file():
                candidates.append((job.get('created_at') or state.get('finished_at') or '', jid, run, state))
        if not candidates:
            runs_root = storage / 'runs' / book_id
            if runs_root.is_dir():
                for run in runs_root.iterdir():
                    state = _read_json_file(run / 'state.json', {})
                    if state.get('status') == 'COMPLETED' and not state.get('reconciled'):
                        md = run / str(state.get('md_file') or 'book.md')
                        if md.is_file():
                            candidates.append((state.get('finished_at') or state.get('started_at') or '', run.name, run, state))
        if not candidates:
            raise ValueError('No verified COMPLETED run with Markdown found for book ' + book_id)
        candidates.sort(key=lambda item: item[0])
        _, evidence_job_id, evidence_run, evidence_state = candidates[-1]
        evidence_md = evidence_run / str(evidence_state.get('md_file') or 'book.md')
        mode = 'RUN_STATE_COMPLETED'

    if evidence_md is None or not Path(evidence_md).is_file():
        raise ValueError('Evidence Markdown is missing: ' + str(evidence_md))
    md = _markdown_evidence(evidence_md)
    if mode == 'RUN_STATE_COMPLETED':
        recorded = evidence_state.get('md_sha256')
        if not recorded:
            raise ValueError('Run state has no Markdown checksum; refusing unverified evidence.')
        if recorded != md['md_sha256']:
            raise ValueError('Markdown checksum does not match run state; refusing to reconcile.')

    source_path = book.get('path') if isinstance(book, dict) else None
    if not source_path or not Path(source_path).is_file():
        raise ValueError('Source PDF is missing; refusing unverified evidence.')
    source_sha = sha(Path(source_path))
    expected_source = evidence_state.get('source_sha256') if mode == 'RUN_STATE_COMPLETED' else md.get('header_source_sha256')
    if not expected_source:
        raise ValueError('Artifact has no source SHA-256 binding; refusing unverified evidence.')
    if expected_source != source_sha:
        raise ValueError('Source PDF changed since the artifact was produced; refusing stale evidence.')

    state_page_count = evidence_state.get('page_count') if mode == 'RUN_STATE_COMPLETED' else None
    state_pages_done = evidence_state.get('pages_done') if mode == 'RUN_STATE_COMPLETED' else None
    page_count = state_page_count or md.get('header_pdf_sheets') or md.get('sheet_last')
    if not page_count:
        raise ValueError('No page count evidence in run state or Markdown.')
    first_sheet, last_sheet, markers = md.get('sheet_first'), md.get('sheet_last'), md['sheet_markers']
    if markers and first_sheet == 1 and last_sheet == page_count and markers == page_count:
        coverage = 'FULL_SHEET_MARKER_RANGE'
    elif markers:
        coverage = 'PARTIAL_SHEET_MARKER_RANGE'
    else:
        coverage = 'NO_SHEET_MARKERS'
    fresh_run = mode == 'RUN_STATE_COMPLETED' and state_pages_done == page_count

    previous_job_id = None
    previous_status = 'UNKNOWN'
    if real_jobs:
        previous_job_id, previous_job = sorted(real_jobs, key=lambda item: item[1].get('created_at') or '')[-1]
        previous_status = _job_status(previous_job)

    digest_payload = dict(book_id=book_id, mode=mode, md_sha256=md['md_sha256'], source_sha256=source_sha,
                          page_count=page_count, sheet_markers=markers, sheet_first=first_sheet,
                          sheet_last=last_sheet, coverage=coverage,
                          origin=(md['md_path'] if mode == 'EXISTING_MARKDOWN_ARTIFACT' else None),
                          evidence_job_id=evidence_job_id)
    digest = hashlib.sha256(json.dumps(digest_payload, sort_keys=True).encode('utf-8')).hexdigest()
    if prior and prior.get('evidence_digest') == digest:
        reconciled_at = prior.get('reconciled_at') or now()
        previous_job_id = prior.get('previous_job_id', previous_job_id)
        previous_status = prior.get('previous_status', previous_status)
    else:
        reconciled_at = now()

    reconcile_job = (_reconcile_job_id(book_id, md['md_sha256']) if mode == 'EXISTING_MARKDOWN_ARTIFACT'
                     else _reconcile_job_id(book_id, evidence_job_id, md['md_sha256']))
    reconcile_run = storage / 'runs' / book_id / reconcile_job
    reconcile_run.mkdir(parents=True, exist_ok=True)
    artifact_md = reconcile_run / 'book.md'
    if not (artifact_md.is_file() and sha(artifact_md) == md['md_sha256']):
        temp = artifact_md.with_name(artifact_md.name + '.' + uuid.uuid4().hex + '.tmp')
        shutil.copyfile(evidence_md, temp)
        try:
            if sha(temp) != md['md_sha256']:
                raise RuntimeError('Copied Markdown artifact failed checksum verification.')
            os.replace(temp, artifact_md)
        finally:
            if temp.exists():
                temp.unlink()
    if mode == 'EXISTING_MARKDOWN_ARTIFACT':
        evidence_job_id = reconcile_job
        evidence_run = reconcile_run

    record = dict(
        book_id=book_id, status='COMPLETED', book_status='COMPLETED', status_scope='BOOK',
        previous_status=previous_status, previous_status_scope='LATEST_JOB_STATE',
        previous_job_id=previous_job_id, reconciled_at=reconciled_at,
        evidence_digest=digest, job_id=reconcile_job, reconcile_run_dir=str(reconcile_run),
        evidence_job_status=('COMPLETED' if mode == 'RUN_STATE_COMPLETED' else 'NOT_APPLICABLE'),
        status_basis='VERIFIED_EXISTING_EVIDENCE',
        note=('Reconciled from a completed worker run state and its checksum verified Markdown.'
              if mode == 'RUN_STATE_COMPLETED' else
              'Reconciled from an existing Markdown artifact. No fresh worker run is claimed.'),
        evidence=dict(kind=mode, job_id=evidence_job_id, run_dir=str(evidence_run),
                      evidence_md_path=str(evidence_md), artifact_md_path=str(artifact_md),
                      md_path=md['md_path'], md_sha256=md['md_sha256'], md_bytes=md['md_bytes'],
                      origin_md_path=(md['md_path'] if mode == 'EXISTING_MARKDOWN_ARTIFACT' else None),
                      source_sha256=source_sha,
                      source_sha256_matches=bool(expected_source and source_sha and expected_source == source_sha),
                      page_count=page_count, state_page_count=state_page_count,
                      state_pages_done=state_pages_done, sheet_markers=markers,
                      sheet_first=first_sheet, sheet_last=last_sheet, coverage=coverage,
                      fresh_worker_run=fresh_run,
                      claimed_worker_pages=(state_pages_done if fresh_run else None)))

    state = dict(id=reconcile_job, book_id=book_id, action='reconcile', status='COMPLETED',
                 phase=('Reconciled from completed run ' + str(evidence_job_id) +
                        '; the run itself is not rerun' if mode == 'RUN_STATE_COMPLETED' else
                        'Reconciled from existing Markdown artifact; no fresh worker run'),
                 engine='none', language=(book or {}).get('language', 'eng'),
                 source=source_path, source_sha256=source_sha, md_ready=True, md_file='book.md',
                 md_sha256=md['md_sha256'], md_bytes=md['md_bytes'], md_backup_verified=False,
                 page_count=page_count, started_at=reconciled_at, finished_at=reconciled_at,
                 completion_basis=mode, evidence_job_id=evidence_job_id,
                 evidence_run_dir=str(evidence_run), evidence_md_path=str(evidence_md),
                 artifact_md_path=str(artifact_md),
                 origin_md_path=(md['md_path'] if mode == 'EXISTING_MARKDOWN_ARTIFACT' else None),
                 source_sha256_matches=bool(expected_source and source_sha and expected_source == source_sha),
                 sheet_markers=markers, sheet_first=first_sheet, sheet_last=last_sheet, coverage=coverage,
                 fresh_worker_run=False, evidence_fresh_worker_run=fresh_run,
                 evidence_pages_done=state_pages_done,
                 pages_done=(state_pages_done if mode == 'RUN_STATE_COMPLETED' else None),
                 pages_done_source=('EVIDENCE_RUN_' + str(evidence_job_id)
                                    if mode == 'RUN_STATE_COMPLETED' else 'NOT_APPLICABLE'))
    state['reconciled'] = record
    state['book_status'] = 'COMPLETED'
    _write_json_if_changed(reconcile_run / 'state.json', state)

    if mode == 'RUN_STATE_COMPLETED':
        evidence_state_path = evidence_run / 'state.json'
        evidence_state = _read_json_file(evidence_state_path, {})
        if evidence_state.get('status') != 'COMPLETED':
            raise ValueError('Evidence run state is no longer COMPLETED; refusing to reconcile.')
        evidence_state['reconciled'] = record
        evidence_state['book_status'] = 'COMPLETED'
        _write_json_if_changed(evidence_state_path, evidence_state)

    if previous_job_id and previous_job_id not in (evidence_job_id, reconcile_job):
        previous_job = jobs.get(previous_job_id)
        if isinstance(previous_job, dict) and previous_job.get('run_dir'):
            previous_state_path = Path(previous_job['run_dir']) / 'state.json'
            previous_state = _read_json_file(previous_state_path, {})
            if previous_state:
                previous_state['reconciled'] = dict(
                    book_id=book_id, book_status='COMPLETED', status='COMPLETED',
                    evidence_job_id=evidence_job_id, evidence_digest=digest,
                    reconciled_at=reconciled_at,
                    previous_status=previous_state.get('status', previous_status),
                    note='Historical job status is preserved; this record does not rewrite it.')
                _write_json_if_changed(previous_state_path, previous_state)

    _upsert_reconcile_job(storage, jobs, record, book, reconcile_run)
    records[book_id] = record
    _write_json_if_changed(storage / 'reconciliations.json', records)
    rec_subject = (book.get('subject') if isinstance(book, dict) else None) or evidence_state.get('subject') or 'other'
    rec_source_path = (book.get('path') if isinstance(book, dict) else None) or evidence_state.get('source_path') or ''
    _record_step0_meta(
        reconcile_run,
        book_id,
        rec_subject,
        reconcile_run / 'book.md',
        expected_source or '',
        rec_source_path,
    )
    return 'COMPLETED'


def reconcile_runtime(storage, catalog=None):
    """Reapply evidence based completion records before a fresh server load.

    Integration line for server.Store.__init__, placed after jobs.json is read:
        self.jobs = reconcile_runtime(self.storage, self.catalog)
    The call only reads evidence, writes stable records and returns the refreshed
    jobs mapping. It never launches, kills or restarts a worker.
    """
    storage = Path(storage)
    jobs = _read_json_file(storage / 'jobs.json', {})
    if not isinstance(jobs, dict):
        return {}
    catalog = catalog if isinstance(catalog, dict) else _read_json_file(storage / 'catalog.json', {})
    records = _read_json_file(storage / 'reconciliations.json', {})
    if not isinstance(records, dict):
        records = {}
    for book_id in sorted(records):
        try:
            reconcile_book_state(storage, book_id)
        except (OSError, ValueError, RuntimeError):
            continue
    return _read_json_file(storage / 'jobs.json', jobs)


def pick_engine(requested, language, caps):
    """Resolve OCR only; layout engines use pypdf text plus an explicit layout pass."""
    if requested in ('pypdf', 'pymupdf4llm', 'pdfplumber'):
        requested = 'auto'
    needed = language.split('+')
    if requested == 'tesseract':
        if not caps['tesseract']:
            raise RuntimeError('Tesseract OCR engine unavailable for language ' + language + '. Install Tesseract 5.x and its language packs. No fallback used.')
        missing = [item for item in needed if item not in caps['tesseract_languages']]
        if missing:
            raise RuntimeError('Tesseract is installed but missing language pack(s) ' + ', '.join(missing) + ' for language ' + language + '. No fallback used.')
        return 'tesseract'
    if requested == 'rapidocr':
        if language != 'eng':
            raise RuntimeError('RapidOCR is not qualified for language ' + language + '. Install local Tesseract with hin+eng. No fallback used.')
        if not caps['rapidocr']:
            raise RuntimeError('RapidOCR engine unavailable for language ' + language + '. See Tools panel. No fallback used.')
        return 'rapidocr'
    if caps['tesseract'] and all(item in caps['tesseract_languages'] for item in needed):
        return 'tesseract'
    if language == 'eng' and caps['rapidocr']:
        return 'rapidocr'
    raise RuntimeError('OCR engine unavailable for selected language: ' + language + '. Install local Tesseract hin+eng or provide the missing language pack. See Tools panel. No online/paid fallback used.')


def execute(config, ocr_runner=None):
    """Run pass 1 native extraction and then the pass 2 OCR set it flags.

    ocr_runner is an optional injected page OCR callable used by unit tests. It
    receives the same arguments as ocr_page. Production leaves it None so OCR
    pages run in separate worker processes with page level parallelism.

    Idempotency: config may contain 'idempotency_key' for convert requests.
    Fenced lease: one active attempt per book via lease file in storage/leases/.
    """
    import shutil
    run = Path(config['run_dir'])
    run.mkdir(parents=True, exist_ok=True)
    book_id = config['book_id']
    job_id = config['id']
    storage = config['storage']

    # Fenced lease: acquire or fail if another active job holds it
    if not create_lease(storage, book_id, job_id):
        raise RuntimeError(f'Book {book_id} already has an active job (lease held by another process)')

    # Idempotency key for convert requests (stored in state for audit)
    idempotency_key = config.get('idempotency_key')
    if idempotency_key:
        state_idempotency = dict(idempotency_key=idempotency_key)
    else:
        state_idempotency = {}

    state = dict(id=job_id, book_id=book_id, action=config['action'], status='RUNNING',
                 phase='Starting Python worker', pid=os.getpid(), started_at=now(), pages=[], pages_done=0,
                 md_ready=False, backup_verified=False, capabilities=capabilities(), **state_idempotency)
    def update(**values):
        state.update(values)
        atomic_json(run / 'state.json', state)
    try:
        # Verify we still hold the lease before proceeding
        if not check_lease(storage, book_id, job_id):
            raise RuntimeError('Lease lost; another job claimed this book')

        source = Path(config['source'])
        if not source.exists():
            raise RuntimeError('Source PDF is missing. Rescan the authorized roots.')
        stat = source.stat()
        if [stat.st_size, stat.st_mtime_ns] != config['source_stat']:
            raise RuntimeError('Source changed after inventory. Rescan before starting a new job.')
        update(phase='Hashing original PDF')
        source_hash = sha(source)
        update(source_sha256=source_hash)
        _kill_injection_point('temp_write')

        # Guard (d): pre-extraction SHA-256 dedup
        if _guards is not None and _loader is not None and config['action'] == 'convert':
            subject = config.get('subject') or 'other'
            # Build lookup of existing COMPLETED books by subject|sha256
            index = _loader.load_book_md_index()
            existing = {}
            for entry in index.get('books', []):
                if entry.get('status') == 'COMPLETED' and entry.get('source_sha256'):
                    key = f"{str(entry.get('subject','')).strip().lower()}|{str(entry.get('source_sha256','')).strip().lower()}"
                    if key not in existing:
                        existing[key] = entry
            is_dup, dup_reason = _guards.duplicate_source_decision(source_hash, subject, existing)
            if is_dup:
                update(status='DUPLICATE_SOURCE', md_ready=False, finished_at=now(),
                       error=f'Duplicate source PDF already completed: {dup_reason}')
                release_lease(storage, book_id, job_id)
                _kill_injection_point('response')
                return

        # Compute config hash for reuse checking
        config_for_hash = {
            'engine': config.get('engine', 'auto'),
            'language': config.get('language', 'eng'),
            'workers': config.get('workers', 2),
            'action': config.get('action', 'convert'),
        }
        config_hash = hashlib.sha256(json.dumps(config_for_hash, sort_keys=True).encode('utf-8')).hexdigest()
        update(config_hash=config_hash)

        # Reuse check for convert action
        if config['action'] == 'convert':
            reused, existing_md_path, existing_md_sha, existing_run_dir = reuse_check(Path(config['storage']), source_hash, config_hash)
            if reused:
                # Copy existing MD to this run
                import shutil
                md_dest = run / 'book.md'
                shutil.copyfile(existing_md_path, md_dest)
                if sha(md_dest) != existing_md_sha:
                    raise RuntimeError('Reused markdown checksum verification failed.')
                md_backup = run / 'book.backup.md'
                shutil.copyfile(md_dest, md_backup)
                if sha(md_backup) != existing_md_sha:
                    raise RuntimeError('Reused markdown backup verification failed.')
                # Read existing run's state and pages.json for full state reproduction
                if existing_run_dir:
                    existing_run = Path(existing_run_dir)
                else:
                    existing_run = Path(existing_md_path).parent
                existing_state = _read_json_file(existing_run / 'state.json', {})
                existing_pages = _read_json_file(existing_run / 'pages.json', {})
                ledger_data = existing_pages.get('ledger') or existing_pages.get('pages') or []
                atomic_json(run / 'pages.json', dict(source_sha256=source_hash, ledger=ledger_data, reused=True))
                # Reproduce key state fields from existing run
                update_fields = dict(
                    md_file='book.md', md_sha256=existing_md_sha, md_backup_file='book.backup.md',
                    md_backup_verified=True, md_ready=True, status='COMPLETED', reused=True,
                    phase='Reused existing markdown artifact', finished_at=now(),
                )
                # Copy pass data from existing run, updating ocr_pass to reflect markdown reuse
                for key in ('native_pass', 'inspection', 'page_workers', 'figures', 'figures_skipped'):
                    if key in existing_state:
                        update_fields[key] = existing_state[key]
                # Update ocr_pass to show all OCR pages were reused via markdown reuse
                if 'ocr_pass' in existing_state:
                    ocr_pass = dict(existing_state['ocr_pass'])
                    required = ocr_pass.get('required', [])
                    ocr_pass.update({
                        'reused_count': len(required),
                        'fresh_count': 0,
                        'skipped_reason': 'Full markdown artifact reused',
                    })
                    update_fields['ocr_pass'] = ocr_pass
                update(**update_fields)
                _record_step0_meta(
                    run,
                    book_id,
                    config.get('subject') or 'other',
                    md_dest,
                    source_hash,
                    source,
                )
                release_lease(storage, book_id, job_id)
                _kill_injection_point('response')
                return
        
        # Conversion always reads a verified immutable backup snapshot.
        if config['action'] == 'convert':
            update(phase='Creating and verifying backup')
            snapshot = source_backup(source, Path(config['storage']), source_hash)
            update(backup_verified=True, backup_ref=str(snapshot.relative_to(Path(config['storage']))), backup_sha256=sha(snapshot))
        else:
            snapshot = source
        _kill_injection_point('rename')
        pages = inspect_pdf(snapshot, run, update, workers=config.get('workers', 2))
        if sha(source) != source_hash:
            raise RuntimeError('Original PDF changed during inspection. Result is stale; rescan and retry.')
        counts = Counter(p['route'] for p in pages)
        summary = dict(total=len(pages), native=counts['NATIVE'], mixed=counts['MIXED'], ocr=counts['OCR'], blank=counts['BLANK_CANDIDATE'], errors=counts['ERROR'],
                       pages_with_images=sum(bool(p['image_objects']) for p in pages))
        atomic_json(run / 'pages.json', dict(source_sha256=source_hash, pages=pages, quality='INSPECTION_HEURISTICS_NOT_FIDELITY_ACCEPTANCE'))
        _kill_injection_point('db_commit')
        update(pages=pages, inspection=summary, pages_done=len(pages))
        passes = two_pass_summary(pages)
        update(native_pass=passes['native_pass'], ocr_pass=passes['ocr_pass'])
        if config['action'] == 'inspect':
            update(status='INSPECTED', phase='Inspection finished; no Markdown generated',
                   ocr_pass={**passes['ocr_pass'],
                             'skipped_reason': 'Inspection only; no OCR pass requested for this job.'},
                   finished_at=now())
            release_lease(storage, book_id, job_id)
            _kill_injection_point('response')
            return
        layout = {}
        if config['engine'] in ('pymupdf4llm', 'pdfplumber'):
            update(phase='Extracting layout-aware native text with ' + config['engine'])
            try:
                layout = layout_pages(snapshot, config['engine'])
                update(native_engine=config['engine'], layout_page_count=len(layout))
            except Exception as error:
                update(warnings=['Layout engine failed; pypdf native text used: ' + str(error)])
        update(pages_done=0, phase='Extracting native pages', completed_pages=0)
        texts = {}
        for p in pages:
            if p['route'] in ('NATIVE', 'BLANK_CANDIDATE'):
                native = (run / 'native' / f'{p["page"]:05}.txt').read_text(encoding='utf-8')
                if layout.get(p['page'], '').strip():
                    native = layout[p['page']]
                texts[p['page']] = native
        ocr_required = list(passes['ocr_pass']['required'])
        needs_ocr = [p['page'] for p in pages if p['route'] in OCR_ROUTES]
        if needs_ocr != ocr_required:
            raise RuntimeError('Native pass OCR set changed unexpectedly; refusing an unplanned OCR pass.')
        update(native_pass={**passes['native_pass'], 'done': True, 'text_pages': len(texts),
                            'layout_engine': config['engine'] if layout else None},
               ocr_pass={**passes['ocr_pass'], 'required': ocr_required, 'required_count': len(ocr_required)})
        figure_candidates = [p['page'] for p in pages if p['route'] in OCR_ROUTES and p['image_objects']]
        figure_pages = set(figure_candidates[:500])
        figures_skipped = max(0, len(figure_candidates) - 500)
        def merge_ocr_result(result, page_dir):
            """Move one completed OCR page into the text ledger; MIXED pages keep native text first."""
            ocr_text = (page_dir / result['text_file']).read_text(encoding='utf-8')
            original = pages[result['page'] - 1]
            if original['route'] == 'MIXED':
                native = layout.get(result['page'], '').strip() or (run / 'native' / f'{result["page"]:05}.txt').read_text(encoding='utf-8')
                norm = lambda t: re.sub(r'\W+', '', t).lower()
                existing = {norm(line) for line in native.splitlines() if norm(line)}
                additions = [line for line in ocr_text.splitlines() if norm(line) and norm(line) not in existing]
                texts[result['page']] = native + ('\n\n### OCR additions (possible repeats; reading order needs review)\n\n' + '\n'.join(additions) if additions else '')
            else:
                texts[result['page']] = ocr_text

        page_results = []
        if needs_ocr:
            page_dir = run / 'ocr'
            page_dir.mkdir(exist_ok=True)
            try:
                engine = pick_engine(config['engine'], config['language'], state['capabilities'])
            except Exception as error:
                update(ocr_pass={**state['ocr_pass'], 'required': ocr_required, 'required_count': len(ocr_required),
                                 'done': [], 'done_count': 0, 'fresh_count': 0, 'reused_count': 0,
                                 'failed_pages': list(ocr_required),
                                 'skipped_reason': 'OCR pass could not start: ' + str(error)})
                raise
            # Pass 2 reuses verified prior-run OCR evidence before paying for OCR again.
            prior_runs = [p for p in (config.get('reuse_ocr_runs') or []) if Path(p).is_dir()]
            fresh = []
            for i in ocr_required:
                # Verify lease before each OCR page
                if not check_lease(storage, book_id, job_id):
                    raise RuntimeError('Lease lost during OCR; another job claimed this book')
                reused = reuse_ocr_page(prior_runs, i, engine, config['language'], run)
                if reused:
                    page_results.append(reused)
                    merge_ocr_result(reused, page_dir)
                else:
                    fresh.append(i)
            if not set(fresh).issubset(set(ocr_required)):
                raise RuntimeError('OCR scheduler selected a page the native pass did not flag.')
            update(phase='Running OCR page processes', engine=engine, worker_limit=config['workers'],
                   ocr_total=len(ocr_required), ocr_reused=len(page_results), ocr_ocr_total=len(fresh),
                   ocr_pass={**state['ocr_pass'], 'required': ocr_required, 'required_count': len(ocr_required),
                             'done': [r['page'] for r in page_results if r.get('status') == 'COMPLETED'],
                             'done_count': len([r for r in page_results if r.get('status') == 'COMPLETED']),
                             'reused_count': len([r for r in page_results if r.get('reused_from')]),
                             'fresh_count': len(fresh), 'failed_pages': [], 'skipped_reason': None})
            def ocr_snapshot():
                done_now = sorted({r['page'] for r in page_results if r.get('status') == 'COMPLETED'})
                failed_now = sorted({r['page'] for r in page_results if r.get('status') != 'COMPLETED'})
                return {**state['ocr_pass'], 'required': ocr_required, 'required_count': len(ocr_required),
                        'done': done_now, 'done_count': len(done_now),
                        'reused_count': len([r for r in page_results if r.get('reused_from')]),
                        'fresh_count': len(fresh), 'failed_pages': failed_now,
                        'skipped_reason': (None if not failed_now else
                                           'Some flagged pages did not complete OCR; see ocr_results.')}
            # Independent Python worker processes; never uncontrolled detached jobs.
            if fresh:
                if ocr_runner is not None:
                    for i in fresh:
                        # Verify lease before each fresh OCR page
                        if not check_lease(storage, book_id, job_id):
                            raise RuntimeError('Lease lost during OCR; another job claimed this book')
                        try:
                            result = ocr_runner(str(snapshot), i, engine, config['language'], str(page_dir), i in figure_pages)
                        except Exception as error:
                            result = dict(page=i, status='ERROR', error=str(error))
                        page_results.append(result)
                        if result.get('status') == 'COMPLETED':
                            merge_ocr_result(result, page_dir)
                        update(ocr_results=page_results, completed_pages=len(texts), pages_done=len(texts),
                               ocr_pass=ocr_snapshot())
                else:
                    with ProcessPoolExecutor(max_workers=config['workers']) as pool:
                        futures = {pool.submit(ocr_page, str(snapshot), i, engine, config['language'], str(page_dir), i in figure_pages): i for i in fresh}
                        for future in as_completed(futures):
                            # Verify lease before collecting each result
                            if not check_lease(storage, book_id, job_id):
                                raise RuntimeError('Lease lost during OCR; another job claimed this book')
                            try:
                                result = future.result()
                            except Exception as e:
                                result = dict(page=futures[future], status='ERROR', error=str(e))
                            page_results.append(result)
                            if result['status'] == 'COMPLETED':
                                merge_ocr_result(result, page_dir)
                            update(ocr_results=page_results, completed_pages=len(texts), pages_done=len(texts),
                                   ocr_pass=ocr_snapshot())
            update(ocr_results=page_results, completed_pages=len(texts), pages_done=len(texts),
                   ocr_pass=ocr_snapshot())
            # Each OCR page process records its own pid; surface them so a run proves
            # which page was produced by which worker instead of asserting it.
            update(page_workers=[dict(page=r.get('page'), pid=r.get('pid'))
                                 for r in sorted(page_results, key=lambda item: item.get('page') or 0)
                                 if r.get('pid')])
        else:
            update(ocr_pass={**state['ocr_pass'], 'required': [], 'required_count': 0, 'done': [], 'done_count': 0,
                             'reused_count': 0, 'fresh_count': 0, 'failed_pages': [],
                             'skipped_reason': 'No page was flagged by the native pass; OCR not required.'})
        errors = [p for p in pages if p['route'] == 'ERROR'] + [p for p in page_results if p['status'] == 'ERROR']
        figures = []
        seen_figures = set()
        for result in sorted(page_results, key=lambda item: item.get('page', 0)):
            name = result.get('figure_file')
            if not name or name in seen_figures or not (run / name).is_file():
                continue
            seen_figures.add(name)
            figures.append(dict(page=result['page'], file=name, bytes=(run / name).stat().st_size, engine=result.get('engine')))
        atomic_json(run / 'figures.json', dict(source_sha256=source_hash, figures=figures, skipped=figures_skipped,
                                           stage='STAGE1_DETERMINISTIC_PAGE_RENDERS',
                                           ai_explanation='SEPARATE_UNVERIFIED_STAGE_NOT_MERGED',
                                           ai_image_tag='[AI_IMAGE_EXPLANATION_UNVERIFIED]',
                                           note='Page renders for review only. AI explanation is never merged silently into raw text.'))
        _kill_injection_point('db_commit')
        update(figures=figures, figures_skipped=figures_skipped)
        # Always retain partial evidence; incomplete output is never final book.md.
        chunks = [f'# {source.stem}', '', 'Status: GENERATED_UNREVIEWED' if not errors else 'Status: PARTIAL_INCOMPLETE',
                  '', f'Source SHA-256: {source_hash}', f'PDF sheets: {len(pages)}',
                  '', 'PDF sheet indices are not printed page labels. Layout, tables, figures and transcription fidelity require review.', '']
        figure_by_page = {item['page']: item['file'] for item in figures}
        for p in pages:
            i = p['page']
            body = texts.get(i, '[UNRESOLVED PAGE: see page ledger/error]') if p['route'] != 'BLANK_CANDIDATE' else '[BLANK CANDIDATE: verify original page]'
            if i in figure_by_page:
                body += '\n\n[FIGURE: ' + figure_by_page[i] + ']'
            chunks.extend([f'<!-- source:{source_hash} sheet:{i} -->', f'<a id="sheet-{i:05}"></a>', f'## PDF sheet {i}', '', body, ''])
        update(phase='Assembling Markdown in page order', pages_done=len(texts), completed_pages=len(texts))
        md = run / ('partial.md' if errors else 'book.md')
        md.write_text('\n'.join(chunks), encoding='utf-8')
        md_hash = sha(md)
        md_backup = run / ('partial.backup.md' if errors else 'book.backup.md')
        shutil.copyfile(md, md_backup)
        if sha(md_backup) != md_hash:
            raise RuntimeError('Markdown backup verification failed.')
        
        # Build page ledger with sheet markers, printed labels, char/word counts
        printed_labels = {p.get('page'): p.get('printed_label') for p in pages if p.get('printed_label')}
        ledger_data = page_ledger(pages, source_hash, printed_labels)
        
        # Content-addressed storage for MD artifact (only for successful convert)
        stored_path = None
        conflict = False
        if config['action'] == 'convert' and not errors:
            md_bytes = md.read_bytes()
            stored_path, content_md_sha, reused, conflict = content_addressed_store(
                Path(config['storage']), md_bytes, source_hash, config_hash)
            # Verify content hash matches
            if content_md_sha != md_hash:
                raise RuntimeError('Content-addressed store hash mismatch.')
            # Update reuse index
            update_reuse_index(Path(config['storage']), source_hash, config_hash, stored_path, md_hash, run_dir=str(run))
        
        # Write pages.json with ledger
        pages_json_data = dict(
            source_sha256=source_hash,
            pages=pages,
            ocr_results=page_results,
            ledger=ledger_data['ledger'],
            printed_labels_known=ledger_data['printed_labels_known'],
            total_sheets=ledger_data['total_sheets'],
            quality='NOT_INDEPENDENTLY_REVIEWED',
            content_addressed=bool(stored_path),
            conflict=conflict,
        )
        atomic_json(run / 'pages.json', pages_json_data)
        _kill_injection_point('db_commit')

        # Prepare final status - apply guards before publishing COMPLETED
        final_md_ready = not errors
        final_status = 'ERROR' if errors else 'COMPLETED'
        final_phase = 'Incomplete: inspect page errors and partial output' if errors else 'Markdown generated; review required'
        final_error = 'One or more pages remain unresolved; partial output preserved.' if errors else None

        if not errors and _guards is not None:
            # Guard (a) zero-page blocker
            pages_done = len(texts)
            total_pages = len(pages)
            blocked, reason = _guards.zero_page_blocker(pages_done, total_pages)
            if blocked:
                final_md_ready = False
                final_status = 'NEEDS_OCR'
                final_phase = f'Zero pages extracted: {reason}'
                final_error = reason
            else:
                # Guard (b) extraction assessment
                md_bytes = md.stat().st_size
                needs_ocr, ocr_reason = _guards.assess_extraction(md_bytes, pages_done, total_pages, str(md))
                if needs_ocr:
                    final_md_ready = False
                    final_status = 'NEEDS_OCR'
                    final_phase = f'Low extraction quality: {ocr_reason}'
                    final_error = ocr_reason
                else:
                    # Guard (c) broken CMap
                    broken, metrics = _guards.detect_broken_cmap(str(md))
                    if broken:
                        final_md_ready = False
                        final_status = 'QUARANTINED_BROKEN_CMAP'
                        final_phase = 'Broken CMap detected in extracted text'
                        final_error = 'BROKEN_CMAP'

        update(md_file=md.name, md_sha256=md_hash, md_backup_file=md_backup.name, md_backup_verified=True,
               errors=errors, md_ready=final_md_ready, status=final_status,
               phase=final_phase, error=final_error,
               content_stored=bool(stored_path), content_conflict=conflict, finished_at=now())
        if final_md_ready:
            _record_step0_meta(
                run,
                book_id,
                config.get('subject') or 'other',
                md,
                source_hash,
                source,
            )
        release_lease(storage, book_id, job_id)
        _kill_injection_point('response')
    except Exception as e:
        release_lease(storage, book_id, job_id)
        update(status='ERROR', phase='Stopped with error', error=str(e), finished_at=now(), traceback=traceback.format_exc()[-6000:])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    args = parser.parse_args()
    execute(json.loads(Path(args.config).read_text(encoding='utf-8')))
