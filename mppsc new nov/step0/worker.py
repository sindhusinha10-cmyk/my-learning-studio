"""Deterministic local PDF inspection/conversion worker. No model/API calls."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import traceback
import uuid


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


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def capabilities():
    langs = []
    if shutil.which('tesseract'):
        try:
            p = subprocess.run(['tesseract', '--list-langs'], capture_output=True, text=True, timeout=15)
            langs = [s.strip() for s in p.stdout.splitlines() if re.fullmatch(r'[a-z_]+', s.strip())]
        except (OSError, subprocess.TimeoutExpired):
            pass
    return {'pypdf': importlib.util.find_spec('pypdf') is not None,
            'pdfium': importlib.util.find_spec('pypdfium2') is not None,
            'pillow': importlib.util.find_spec('PIL') is not None,
            'rapidocr': importlib.util.find_spec('rapidocr_onnxruntime') is not None,
            'tesseract': bool(shutil.which('tesseract')), 'tesseract_languages': langs,
            'python': sys.version.split()[0], 'external_ai': False}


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


def inspect_pdf(source, run, update):
    from pypdf import PdfReader
    try:
        import pypdfium2 as pdfium
    except ImportError:
        pdfium = None
    update(status='RUNNING', phase='Inspecting pages', pages_done=0, page_count=0)
    reader = PdfReader(str(source))
    if reader.is_encrypted and not reader.decrypt(''):
        raise RuntimeError('Encrypted PDF requires an authorized readable copy. No password guessing or bypass attempted.')
    doc = pdfium.PdfDocument(str(source)) if pdfium else None
    pages = []
    for i, page in enumerate(reader.pages):
        update(page_count=len(reader.pages), current_page=i + 1)
        try:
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
            (run / 'native').mkdir(exist_ok=True)
            (run / 'native' / f'{i+1:05}.txt').write_text(text, encoding='utf-8')
        except Exception as e:
            item = dict(page=i + 1, printed_label=None, native_chars=0, image_objects=None,
                        route='ERROR', reason=str(e), flags=['PAGE_INSPECTION_FAILED'])
        pages.append(item)
        update(pages_done=i + 1, pages=pages)
    if doc is not None:
        doc.close()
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


def ocr_page(source, index, engine, language, page_dir):
    """Independent page process, with real PID and persistent attempt/error evidence."""
    import pypdfium2 as pdfium
    import numpy as np
    global _RAPID
    page_dir = Path(page_dir)
    status_file = page_dir / f'{index:05}.json'
    state = dict(page=index, pid=os.getpid(), status='RUNNING', engine=engine, started_at=now())
    atomic_json(status_file, state)
    start = time.monotonic()
    image_path = page_dir / f'{index:05}.png'
    try:
        doc = pdfium.PdfDocument(source)
        page = doc[index - 1]
        # Bound raster dimensions without dropping a page from the ledger.
        width, height = page.get_size()
        scale = min(2.5, 3600 / max(width, height))
        bitmap = page.render(scale=scale)
        image = bitmap.to_pil().convert('RGB')
        image.save(image_path)
        bitmap.close()
        page.close()
        doc.close()
        scores = []
        if engine == 'tesseract':
            result = subprocess.run(['tesseract', str(image_path), 'stdout', '-l', language, '--psm', '3'],
                                    capture_output=True, text=True, timeout=180)
            if result.returncode:
                raise RuntimeError(result.stderr[-1500:] or 'Tesseract failed')
            text = result.stdout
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
            raise RuntimeError('OCR returned no text for a nonblank page. Page remains unresolved, not completed.')
        text_file = page_dir / f'{index:05}.txt'
        text_file.write_text(text, encoding='utf-8')
        state.update(status='COMPLETED', chars=len(text), text_file=text_file.name,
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


def pick_engine(requested, language, caps):
    if requested in ('auto', 'tesseract') and caps['tesseract'] and all(l in caps['tesseract_languages'] for l in language.split('+')):
        return 'tesseract'
    if requested in ('auto', 'rapidocr') and language == 'eng' and caps['rapidocr']:
        return 'rapidocr'
    raise RuntimeError('OCR engine unavailable for selected language. Required local language: ' + language + '. See Tools panel. Native pages and backup are preserved. No online/paid fallback used.')


def execute(config):
    run = Path(config['run_dir'])
    run.mkdir(parents=True, exist_ok=True)
    state = dict(id=config['id'], book_id=config['book_id'], action=config['action'], status='RUNNING',
                 phase='Starting Python worker', pid=os.getpid(), started_at=now(), pages=[], pages_done=0,
                 md_ready=False, backup_verified=False, capabilities=capabilities())
    def update(**values):
        state.update(values)
        atomic_json(run / 'state.json', state)
    try:
        source = Path(config['source'])
        if not source.exists():
            raise RuntimeError('Source PDF is missing. Rescan the authorized roots.')
        stat = source.stat()
        if [stat.st_size, stat.st_mtime_ns] != config['source_stat']:
            raise RuntimeError('Source changed after inventory. Rescan before starting a new job.')
        update(phase='Hashing original PDF')
        source_hash = sha(source)
        update(source_sha256=source_hash)
        # Conversion always reads a verified immutable backup snapshot.
        if config['action'] == 'convert':
            update(phase='Creating and verifying backup')
            snapshot = source_backup(source, Path(config['storage']), source_hash)
            update(backup_verified=True, backup_ref=str(snapshot.relative_to(Path(config['storage']))), backup_sha256=sha(snapshot))
        else:
            snapshot = source
        pages = inspect_pdf(snapshot, run, update)
        if sha(source) != source_hash:
            raise RuntimeError('Original PDF changed during inspection. Result is stale; rescan and retry.')
        counts = Counter(p['route'] for p in pages)
        summary = dict(total=len(pages), native=counts['NATIVE'], mixed=counts['MIXED'], ocr=counts['OCR'], blank=counts['BLANK_CANDIDATE'], errors=counts['ERROR'],
                       pages_with_images=sum(bool(p['image_objects']) for p in pages))
        atomic_json(run / 'pages.json', dict(source_sha256=source_hash, pages=pages, quality='INSPECTION_HEURISTICS_NOT_FIDELITY_ACCEPTANCE'))
        update(pages=pages, inspection=summary, pages_done=len(pages))
        if config['action'] == 'inspect':
            update(status='INSPECTED', phase='Inspection finished; no Markdown generated', finished_at=now())
            return
        update(pages_done=0, phase='Extracting native pages', completed_pages=0)
        texts = {}
        for p in pages:
            if p['route'] in ('NATIVE', 'BLANK_CANDIDATE'):
                texts[p['page']] = (run / 'native' / f'{p["page"]:05}.txt').read_text(encoding='utf-8')
        needs_ocr = [p['page'] for p in pages if p['route'] in ('OCR', 'MIXED')]
        page_results = []
        if needs_ocr:
            engine = pick_engine(config['engine'], config['language'], state['capabilities'])
            page_dir = run / 'ocr'
            page_dir.mkdir(exist_ok=True)
            update(phase='Running OCR page processes', engine=engine, worker_limit=config['workers'], ocr_total=len(needs_ocr))
            # Independent Python worker processes; never uncontrolled detached jobs.
            with ProcessPoolExecutor(max_workers=config['workers']) as pool:
                futures = {pool.submit(ocr_page, str(snapshot), i, engine, config['language'], str(page_dir)): i for i in needs_ocr}
                for future in as_completed(futures):
                    try:
                        result = future.result()
                    except Exception as e:
                        result = dict(page=futures[future], status='ERROR', error=str(e))
                    page_results.append(result)
                    if result['status'] == 'COMPLETED':
                        ocr_text = (page_dir / result['text_file']).read_text(encoding='utf-8')
                        original = pages[result['page'] - 1]
                        if original['route'] == 'MIXED':
                            native = (run / 'native' / f'{result["page"]:05}.txt').read_text(encoding='utf-8')
                            norm = lambda t: re.sub(r'\W+', '', t).lower()
                            existing = {norm(line) for line in native.splitlines() if norm(line)}
                            additions = [line for line in ocr_text.splitlines() if norm(line) and norm(line) not in existing]
                            texts[result['page']] = native + ('\n\n### OCR additions (possible repeats; reading order needs review)\n\n' + '\n'.join(additions) if additions else '')
                        else:
                            texts[result['page']] = ocr_text
                    update(ocr_results=page_results, completed_pages=len(texts), pages_done=len(texts))
        errors = [p for p in pages if p['route'] == 'ERROR'] + [p for p in page_results if p['status'] == 'ERROR']
        # Always retain partial evidence; incomplete output is never final book.md.
        chunks = [f'# {source.stem}', '', 'Status: GENERATED_UNREVIEWED' if not errors else 'Status: PARTIAL_INCOMPLETE',
                  '', f'Source SHA-256: {source_hash}', f'PDF sheets: {len(pages)}',
                  '', 'PDF sheet indices are not printed page labels. Layout, tables, figures and transcription fidelity require review.', '']
        for p in pages:
            i = p['page']
            chunks.extend([f'<!-- source:{source_hash} sheet:{i} -->', f'<a id="sheet-{i:05}"></a>', f'## PDF sheet {i}', '',
                           texts.get(i, '[UNRESOLVED PAGE: see page ledger/error]') if p['route'] != 'BLANK_CANDIDATE' else '[BLANK CANDIDATE: verify original page]', ''])
        update(phase='Assembling Markdown in page order', pages_done=len(texts), completed_pages=len(texts))
        md = run / ('partial.md' if errors else 'book.md')
        md.write_text('\n'.join(chunks), encoding='utf-8')
        md_hash = sha(md)
        md_backup = run / ('partial.backup.md' if errors else 'book.backup.md')
        shutil.copyfile(md, md_backup)
        if sha(md_backup) != md_hash:
            raise RuntimeError('Markdown backup verification failed.')
        atomic_json(run / 'pages.json', dict(source_sha256=source_hash, pages=pages, ocr_results=page_results,
                                           printed_labels='UNKNOWN', quality='NOT_INDEPENDENTLY_REVIEWED'))
        update(md_file=md.name, md_sha256=md_hash, md_backup_file=md_backup.name, md_backup_verified=True,
               errors=errors, md_ready=not errors, status='ERROR' if errors else 'COMPLETED',
               phase='Incomplete: inspect page errors and partial output' if errors else 'Markdown generated; review required',
               error='One or more pages remain unresolved; partial output preserved.' if errors else None, finished_at=now())
    except Exception as e:
        update(status='ERROR', phase='Stopped with error', error=str(e), finished_at=now(), traceback=traceback.format_exc()[-6000:])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    args = parser.parse_args()
    execute(json.loads(Path(args.config).read_text(encoding='utf-8')))
