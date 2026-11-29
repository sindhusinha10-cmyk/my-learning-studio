"""Private deterministic book intake console. Standard-library web server, local workers."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import secrets
import signal
import subprocess
import sys
from threading import Lock, Thread
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from worker import atomic_json, capabilities, now

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parent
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


class Store:
    def __init__(self, roots, storage, max_books=2):
        self.roots = [p.resolve() for p in roots if p.is_dir()]
        self.storage = storage.resolve()
        self.storage.mkdir(parents=True, exist_ok=True)
        self.lock = Lock()
        self.max_books = max_books
        self.processes = {}
        self.verified_outputs = {}
        self.closed = False
        self.catalog = self.read(self.storage / 'catalog.json', {})
        self.jobs = self.read(self.storage / 'jobs.json', {})
        # Never rerun an uncertain job after a server restart.
        for job in self.jobs.values():
            state = self.read(Path(job['run_dir']) / 'state.json', {})
            if state.get('status', job['status']) not in TERMINAL:
                state.update(id=job['id'], book_id=job['book_id'], status='INTERRUPTED', phase='Server restarted; inspect and retry explicitly', md_ready=False)
                atomic_json(Path(job['run_dir']) / 'state.json', state)
            job['status'] = state.get('status', job['status'])
        atomic_json(self.storage / 'jobs.json', self.jobs)
        self.thread = Thread(target=self.scheduler, daemon=True)
        self.thread.start()

    @staticmethod
    def read(path, default):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (FileNotFoundError, json.JSONDecodeError):
            return default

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
        if action not in ('inspect', 'convert') or engine not in ('auto', 'rapidocr', 'tesseract') or language not in ('eng', 'hin', 'hin+eng'):
            raise ValueError('Unsupported action, engine or language')
        if not isinstance(workers, int) or isinstance(workers, bool) or workers not in (1, 2, 3, 4):
            raise ValueError('Choose 1 to 4 OCR page processes per book')
        with self.lock:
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
                       source=book['path'], source_stat=book['source_stat'], run_dir=str(run), storage=str(self.storage), created_at=now())
            atomic_json(run / 'config.json', job)
            atomic_json(run / 'state.json', {**job, 'phase': 'Waiting for a free book worker', 'md_ready': False})
            self.jobs[job_id] = job
            book['language'] = language
            atomic_json(self.storage / 'jobs.json', self.jobs)
            atomic_json(self.storage / 'catalog.json', self.catalog)
            return job_id

    def scheduler(self):
        while not self.closed:
            with self.lock:
                for jid, process in list(self.processes.items()):
                    code = process.poll()
                    if code is None and time.monotonic() - getattr(process, 'launched_at', time.monotonic()) > 1800:
                        stop_worker(process)
                        state = self.read(Path(self.jobs[jid]['run_dir']) / 'state.json', {})
                        state.update(status='ERROR', error='Book worker reached the 30-minute safety limit. Evidence preserved; retry explicitly.', md_ready=False)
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
                  'md_file', 'md_sha256', 'md_backup_verified', 'engine', 'language', 'worker_limit', 'completed_pages', 'error', 'errors']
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
        output['page_workers'] = workers
        output['active_page_processes'] = len({w.get('pid') for w in workers if w.get('status') == 'RUNNING'})
        output['active_book_process'] = job['id'] in self.processes
        return output

    def snapshot(self):
        with self.lock:
            jobs = [self.public_job(j) for j in self.jobs.values()]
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
                                  prior_md_stale=any(j.get('md_ready') for j in bj) and not md))
            return dict(books=books, jobs=jobs, roots=[str(r) for r in self.roots], max_book_workers=self.max_books,
                        active_book_processes=len(self.processes), active_page_processes=sum(j['active_page_processes'] for j in jobs),
                        queued=sum(j.get('status') == 'QUEUED' for j in jobs), updated_at=now(), external_ai=False)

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
        from worker import image_count, text_quality
        source = self.book_pdf(book_id)
        book = self.catalog[book_id]
        frameworks = [
            {'name': 'pypdf', 'installed': importlib.util.find_spec('pypdf') is not None, 'role': 'Native text extraction and image detection'},
            {'name': 'pypdfium2', 'installed': importlib.util.find_spec('pypdfium2') is not None, 'role': 'Fallback text and page rendering'},
            {'name': 'rapidocr_onnxruntime', 'installed': importlib.util.find_spec('rapidocr_onnxruntime') is not None, 'role': 'Local English OCR for scanned/image pages'},
            {'name': 'tesseract', 'installed': bool(shutil.which('tesseract')), 'role': 'Local OCR (English/Hindi/Mixed where language packs installed)'},
            {'name': 'pymupdf4llm', 'installed': importlib.util.find_spec('pymupdf4llm') is not None, 'role': 'Layout-aware PDF to Markdown framework'},
            {'name': 'pdfplumber', 'installed': importlib.util.find_spec('pdfplumber') is not None, 'role': 'Table and layout extraction framework'},
            {'name': 'docling', 'installed': importlib.util.find_spec('docling') is not None, 'role': 'Document layout + OCR to Markdown framework'},
            {'name': 'marker', 'installed': importlib.util.find_spec('marker') is not None, 'role': 'Complex PDF/equation to Markdown framework'},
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
                try:
                    kind = args.get('kind', ['md'])[0]
                    path = store.artifact(args.get('job', [''])[0], kind)
                    if args.get('download') == ['1']:
                        return self.output(200, path.read_bytes(), 'application/octet-stream', path.name)
                    # Preview is bounded, full download is explicit. Never render transcript as HTML.
                    with path.open('rb') as f:
                        data = f.read(750000)
                        truncated = bool(f.read(1))
                    return self.output(200, dict(text=data.decode('utf-8', errors='replace'), truncated=truncated, bytes=path.stat().st_size, path=str(path)))
                except ValueError as e:
                    return self.output(404, {'error': str(e)})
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
                    raise ValueError('Invalid request size')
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
                return self.output(404, {'error': 'Not found'})
            except (ValueError, OSError, TypeError) as e:
                return self.output(400, {'error': str(e)})
    return Handler


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8090)
    parser.add_argument('--source-root', action='append', default=[])
    parser.add_argument('--storage', default=str(PROJECT / 'runtime' / 'step0'))
    parser.add_argument('--book-workers', type=int, choices=[1, 2], default=2)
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
