"""Isolated authored PDFs only. No real book is accepted or modified by these tests."""
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

from server import Store, stop_worker
from worker import execute, sha, reconcile_book_state, reconcile_runtime, capabilities, atomic_json


def native_pdf(path, pages=2):
    from pypdf import PdfWriter
    from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
    writer = PdfWriter()
    for i in range(pages):
        p = writer.add_blank_page(width=612, height=792)
        font = DictionaryObject({NameObject('/Type'): NameObject('/Font'), NameObject('/Subtype'): NameObject('/Type1'), NameObject('/BaseFont'): NameObject('/Helvetica')})
        p[NameObject('/Resources')] = DictionaryObject({NameObject('/Font'): DictionaryObject({NameObject('/F1'): writer._add_object(font)})})
        text = f'Step zero native text fixture page {i+1}. This original sentence must survive extraction and preserve its page order.'
        stream = DecodedStreamObject()
        stream.set_data(('BT /F1 13 Tf 45 710 Td (' + text + ') Tj ET').encode())
        p[NameObject('/Contents')] = writer._add_object(stream)
    with Path(path).open('wb') as f:
        writer.write(f)


def scan_pdf(path, pages=2):
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 38) if Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf').exists() else ImageFont.load_default(size=38)
    images = []
    for i in range(pages):
        image = Image.new('RGB', (1100, 1500), 'white')
        draw = ImageDraw.Draw(image)
        draw.text((65, 130), f'LOCAL OCR TEST PAGE {i+1}', font=font, fill='black')
        draw.text((65, 220), 'The original source is unchanged.', font=font, fill='black')
        draw.text((65, 310), 'Readable English text for extraction.', font=font, fill='black')
        images.append(image)
    images[0].save(path, 'PDF', save_all=True, append_images=images[1:])


class Step0Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.sources = self.root / 'sources'
        self.sources.mkdir()
        self.store = Store([self.sources], self.root / 'runtime', max_books=1)

    def tearDown(self):
        self.store.closed = True
        for p in list(self.store.processes.values()):
            stop_worker(p)
            p.wait(timeout=10)
        self.store.thread.join(timeout=5)
        self.temp.cleanup()

    def start(self, path, action='convert', **kwargs):
        self.store.scan()
        book = next(b for b in self.store.catalog.values() if b['path'] == str(path.resolve()))
        job_id = self.store.start(book['id'], action, kwargs.get('engine', 'auto'), kwargs.get('language', 'eng'), 2)
        deadline = time.monotonic() + 120
        while time.monotonic() < deadline:
            result = next(j for j in self.store.snapshot()['jobs'] if j['id'] == job_id)
            if result['status'] in ('COMPLETED', 'ERROR', 'INSPECTED'):
                return result, book
            time.sleep(.1)
        self.fail('Worker did not finish within test deadline')


    def require_rapidocr(self):
        caps = capabilities()
        if not caps.get('rapidocr'):
            reason = (caps.get('framework_errors') or {}).get('rapidocr') or 'import failed'
            self.skipTest('RapidOCR engine is unavailable in this environment (' + reason[:160] +
                          '). Real OCR was not run and nothing was faked.')

    def direct_run(self, source, name='direct', action='convert', engine='auto', language='eng',
                   workers=2, reuse=None, ocr_runner=None, pick='fake'):
        run = self.root / 'direct' / name
        run.mkdir(parents=True, exist_ok=True)
        stat = source.stat()
        config = dict(id='test-' + name, book_id='test-book-' + name, action=action, engine=engine,
                      language=language, workers=workers, source=str(source),
                      source_stat=[stat.st_size, stat.st_mtime_ns], run_dir=str(run),
                      storage=str(self.root / 'direct-storage'), reuse_ocr_runs=reuse or [])
        if pick is None:
            execute(config, ocr_runner=ocr_runner)
        else:
            with patch('worker.pick_engine', return_value=pick):
                execute(config, ocr_runner=ocr_runner)
        return run, json.loads((run / 'state.json').read_text())

    @staticmethod
    def fake_ocr(calls, prefix='STUB OCR'):
        def runner(source, index, engine, language, page_dir, save_figure=False):
            page_dir = Path(page_dir)
            page_dir.mkdir(parents=True, exist_ok=True)
            text = f'{prefix} PAGE {index} synthetic evidence'
            (page_dir / f'{index:05}.txt').write_text(text, encoding='utf-8')
            state = dict(page=index, pid=0, status='COMPLETED', engine=engine, language=language,
                         chars=len(text), text_file=f'{index:05}.txt', started_at='stub',
                         finished_at='stub', seconds=0)
            atomic_json(page_dir / f'{index:05}.json', state)
            calls.append(index)
            return state
        return runner

    def test_native_backup_order_and_stale_source(self):
        src = self.sources / 'native.pdf'
        native_pdf(src)
        before = sha(src)
        result, book = self.start(src)
        self.assertEqual(result['status'], 'COMPLETED', result)
        self.assertEqual(result['inspection']['native'], 2)
        self.assertTrue(result['backup_verified'])
        self.assertTrue(result['md_backup_verified'])
        self.assertEqual(before, sha(src))
        md = self.store.artifact(result['id'], 'md')
        backup = self.store.artifact(result['id'], 'md-backup')
        self.assertEqual(sha(md), sha(backup))
        self.assertLess(md.read_text().index('page 1.'), md.read_text().index('page 2.'))
        self.assertEqual(md.read_text().count('<!-- source:'), 2)
        self.assertEqual(before, sha(self.store.storage / result['backup_ref']))
        native_pdf(src, 3)
        self.assertIsNone(self.store.snapshot()['books'][0]['md'])
        with self.assertRaises(ValueError):
            self.store.start(book['id'], 'convert', 'auto', 'eng', 2)

    def test_inspect_only_no_md_and_bad_pdf_error(self):
        src = self.sources / 'native.pdf'
        native_pdf(src)
        result, _ = self.start(src, 'inspect')
        self.assertEqual(result['status'], 'INSPECTED')
        self.assertFalse(result['md_ready'])
        self.assertFalse(result['backup_verified'])
        broken = self.sources / 'broken.pdf'
        broken.write_bytes(b'not a PDF')
        result, _ = self.start(broken)
        self.assertEqual(result['status'], 'ERROR')
        self.assertTrue(result['error'])
        self.assertFalse(result['md_ready'])

    def test_real_ocr_parallel_pages(self):
        self.require_rapidocr()
        src = self.sources / 'scan.pdf'
        scan_pdf(src)
        before = sha(src)
        result, _ = self.start(src, engine='rapidocr')
        self.assertEqual(result['status'], 'COMPLETED', result)
        self.assertEqual(result['inspection']['ocr'], 2)
        self.assertEqual(len(result['page_workers']), 2)
        self.assertEqual(len({w['pid'] for w in result['page_workers']}), 2)
        md = self.store.artifact(result['id'], 'md').read_text()
        self.assertIn('LOCALOCRTESTPAGE1', ''.join(md.split()))
        self.assertIn('LOCALOCRTESTPAGE2', ''.join(md.split()))
        self.assertEqual(before, sha(src))

    def test_hindi_not_silently_english_and_missing_engine(self):
        src = self.sources / 'scan.pdf'
        scan_pdf(src, 1)
        result, _ = self.start(src, engine='rapidocr', language='hin+eng')
        self.assertEqual(result['status'], 'ERROR')
        self.assertIn('language', result['error'])
        self.assertFalse(result['md_ready'])
        self.assertTrue(result['backup_verified'])

    def test_integrity_validation_and_duplicate_start(self):
        src = self.sources / 'native.pdf'
        native_pdf(src)
        result, book = self.start(src)
        md = self.store.artifact(result['id'], 'md')
        md.write_text('tampered output')
        self.assertIsNone(self.store.snapshot()['books'][0]['md'])
        with self.assertRaisesRegex(ValueError, 'checksum'):
            self.store.artifact(result['id'], 'md')
        with self.assertRaises(ValueError):
            self.store.start(book['id'], 'convert', 'arbitrary-command', 'eng', 2)
        with self.assertRaises(ValueError):
            self.store.start(book['id'], 'convert', 'auto', 'eng', True)
        with self.assertRaises(ValueError):
            self.store.artifact('../../secret', 'md')
        with self.store.lock:
            self.store.jobs['fake-active'] = {'book_id': book['id'], 'status': 'RUNNING'}
        with self.assertRaises(ValueError):
            self.store.start(book['id'], 'inspect', 'auto', 'eng', 1)
        with self.store.lock:
            del self.store.jobs['fake-active']

    def test_mixed_page_and_blank_ledger(self):
        self.require_rapidocr()
        from pypdf import PdfReader, PdfWriter
        native = self.root / 'native-fixture.pdf'
        image = self.root / 'image-fixture.pdf'
        native_pdf(native, 1)
        scan_pdf(image, 1)
        page = PdfReader(str(image)).pages[0]
        page.merge_page(PdfReader(str(native)).pages[0])
        writer = PdfWriter()
        writer.add_page(page)
        writer.add_blank_page(width=612, height=792)
        source = self.sources / 'mixed.pdf'
        with source.open('wb') as f:
            writer.write(f)
        result, _ = self.start(source, engine='rapidocr')
        self.assertEqual(result['status'], 'COMPLETED', result)
        self.assertEqual(result['inspection']['mixed'], 1)
        self.assertEqual(result['inspection']['blank'], 1)
        md = self.store.artifact(result['id'], 'md').read_text()
        self.assertIn('Step zero native text fixture page 1', md)
        self.assertIn('BLANK CANDIDATE', md)
        self.assertIn('OCR additions', md)

    def test_watermark_and_encrypted_pdf_not_success(self):
        from pypdf import PdfReader, PdfWriter
        template = self.root / 'repeated.pdf'
        native_pdf(template, 1)
        page = PdfReader(str(template)).pages[0]
        writer = PdfWriter()
        for _ in range(3):
            writer.add_page(page)
        source = self.sources / 'repeated-watermark.pdf'
        with source.open('wb') as f:
            writer.write(f)
        result, _ = self.start(source, 'inspect')
        self.assertEqual(result['inspection']['ocr'], 3)
        secured = self.sources / 'encrypted.pdf'
        writer.encrypt('test-fixture-only')
        with secured.open('wb') as f:
            writer.write(f)
        result, _ = self.start(secured)
        self.assertEqual(result['status'], 'ERROR')
        self.assertIn('Encrypted PDF', result['error'])
        self.assertFalse(result['md_ready'])

    def test_restart_marks_unknown_job_interrupted(self):
        from worker import atomic_json
        self.store.closed = True
        self.store.thread.join(timeout=5)
        runtime = self.root / 'restarted'
        run = runtime / 'runs' / 'fake-job'
        run.mkdir(parents=True)
        job = dict(id='fake-job', book_id='b', status='RUNNING', run_dir=str(run), created_at='source-reported')
        atomic_json(runtime / 'jobs.json', {'fake-job': job})
        atomic_json(run / 'state.json', {'status': 'RUNNING', 'md_ready': False})
        recovered = Store([self.sources], runtime, max_books=1)
        try:
            self.assertEqual(recovered.jobs['fake-job']['status'], 'INTERRUPTED')
            self.assertFalse(recovered.processes)
        finally:
            recovered.closed = True
            recovered.thread.join(timeout=5)


    def test_two_pass_native_pages_never_ocr(self):
        src = self.sources / 'native.pdf'
        native_pdf(src)

        def explode(*args, **kwargs):
            raise AssertionError('native pages must never be sent to an OCR engine')

        run, state = self.direct_run(src, name='native-only', engine='rapidocr', ocr_runner=explode, pick=None)
        self.assertEqual(state['status'], 'COMPLETED', state.get('error'))
        self.assertTrue(state['native_pass']['done'])
        self.assertEqual(state['native_pass']['pages'], 2)
        self.assertEqual(state['native_pass']['empty_page_count'], 0)
        self.assertEqual(state['ocr_pass']['required'], [])
        self.assertEqual(state['ocr_pass']['done_count'], 0)
        self.assertTrue(state['ocr_pass']['skipped_reason'])
        self.assertFalse(list((run / 'ocr').glob('*.json')), 'OCR ledger must stay empty for native pages')

    def test_two_pass_low_text_pages_use_ocr(self):
        from pypdf import PdfReader, PdfWriter
        native = self.root / 'native-one.pdf'
        native_pdf(native, 1)
        scan = self.root / 'scan-one.pdf'
        scan_pdf(scan, 1)
        source = self.root / 'native-and-scan.pdf'
        writer = PdfWriter()
        writer.add_page(PdfReader(native).pages[0])
        writer.add_page(PdfReader(scan).pages[0])
        with source.open('wb') as f:
            writer.write(f)
        calls = []
        run, state = self.direct_run(source, name='mixed-ocr', engine='rapidocr',
                                     ocr_runner=self.fake_ocr(calls, prefix='STUB LOW TEXT'))
        self.assertEqual(state['status'], 'COMPLETED', state.get('error'))
        self.assertEqual(state['inspection']['native'], 1)
        self.assertEqual(state['inspection']['ocr'], 1)
        self.assertEqual(state['native_pass']['empty_pages'], [2])
        self.assertEqual(state['ocr_pass']['required'], [2])
        self.assertEqual(state['ocr_pass']['done'], [2])
        self.assertEqual(state['ocr_pass']['fresh_count'], 1)
        self.assertEqual(calls, [2], 'only the low-text page may reach the OCR runner')
        md = (run / 'book.md').read_text(encoding='utf-8')
        self.assertIn('STUB LOW TEXT PAGE 2', md)
        self.assertIn('Step zero native text fixture page 1', md)
        self.assertNotIn('STUB LOW TEXT PAGE 1', md)

    def test_two_pass_ocr_evidence_reused(self):
        src = self.sources / 'scan.pdf'
        scan_pdf(src)
        calls = []
        run1, state1 = self.direct_run(src, name='reuse-1', engine='rapidocr',
                                       ocr_runner=self.fake_ocr(calls))
        self.assertEqual(state1['status'], 'COMPLETED', state1.get('error'))
        self.assertEqual(sorted(calls), [1, 2])
        self.assertEqual(state1['ocr_pass']['reused_count'], 0)

        def explode(*args, **kwargs):
            raise AssertionError('a reused OCR page must not call the OCR engine again')

        run2, state2 = self.direct_run(src, name='reuse-2', engine='rapidocr', reuse=[str(run1)],
                                       ocr_runner=explode)
        self.assertEqual(state2['status'], 'COMPLETED', state2.get('error'))
        self.assertEqual(state2['ocr_pass']['required'], [1, 2])
        self.assertEqual(state2['ocr_pass']['done'], [1, 2])
        self.assertEqual(state2['ocr_pass']['reused_count'], 2)
        self.assertEqual(state2['ocr_pass']['fresh_count'], 0)
        md = (run2 / 'book.md').read_text(encoding='utf-8')
        self.assertIn('STUB OCR PAGE 1', md)
        self.assertIn('STUB OCR PAGE 2', md)

    def test_book_timeout_default_disabled_and_env_overridable(self):
        import server
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop('STEP0_BOOK_TIMEOUT_SECONDS', None)
            self.assertEqual(server.book_timeout_seconds(), 0)
        with patch.dict(os.environ, {'STEP0_BOOK_TIMEOUT_SECONDS': '7200'}):
            self.assertEqual(server.book_timeout_seconds(), 7200)
        with patch.dict(os.environ, {'STEP0_BOOK_TIMEOUT_SECONDS': 'not-a-number'}):
            self.assertEqual(server.book_timeout_seconds(), 0)
        with patch.dict(os.environ, {'STEP0_BOOK_TIMEOUT_SECONDS': '-5'}):
            self.assertEqual(server.book_timeout_seconds(), 0)

    def _reconcile_fixture(self, book_id, job_a, job_b, md_text, source, storage_name):
        storage = self.root / storage_name
        run_a = storage / 'runs' / book_id / job_a
        run_a.mkdir(parents=True)
        (run_a / 'book.md').write_text(md_text, encoding='utf-8')
        atomic_json(run_a / 'state.json', dict(
            id=job_a, book_id=book_id, status='COMPLETED', md_file='book.md',
            md_sha256=sha(run_a / 'book.md'), md_ready=True, page_count=2, pages_done=2,
            source_sha256=sha(source), started_at='2026-01-01T00:00:00+00:00',
            finished_at='2026-01-01T00:01:00+00:00'))
        run_b = storage / 'runs' / book_id / job_b
        run_b.mkdir(parents=True)
        atomic_json(run_b / 'state.json', dict(
            id=job_b, book_id=book_id, status='ERROR', page_count=2, pages_done=1,
            error='simulated historical failure', started_at='2026-01-02T00:00:00+00:00',
            finished_at='2026-01-02T00:01:00+00:00'))
        stat = source.stat()
        catalog = {book_id: dict(id=book_id, title='Reconcile fixture', path=str(source),
                                 source_stat=[stat.st_size, stat.st_mtime_ns], language='eng')}
        atomic_json(storage / 'catalog.json', catalog)
        jobs = {
            job_a: dict(id=job_a, book_id=book_id, status='COMPLETED', run_dir=str(run_a),
                        created_at='2026-01-01T00:00:00+00:00', source_stat=catalog[book_id]['source_stat']),
            job_b: dict(id=job_b, book_id=book_id, status='ERROR', run_dir=str(run_b),
                        created_at='2026-01-02T00:00:00+00:00', source_stat=catalog[book_id]['source_stat']),
        }
        atomic_json(storage / 'jobs.json', jobs)
        return storage, run_a, run_b

    @staticmethod
    def _markdown_for(source, pages=2):
        return ('# Reconcile fixture\n\nStatus: GENERATED_UNREVIEWED\n\nSource SHA-256: ' + sha(source) +
                '\n\nPDF sheets: ' + str(pages) + '\n\n' +
                '\n'.join('## PDF sheet ' + str(i) + '\n\nfixture page ' + str(i) + '\n' for i in range(1, pages + 1)))

    def test_reconcile_completed_run_supersedes_later_error(self):
        source = self.sources / 'reconcile.pdf'
        native_pdf(source)
        storage, run_a, run_b = self._reconcile_fixture(
            'bookA', 'jobA', 'jobB', self._markdown_for(source), source, 'runtime-reconcile')
        self.assertEqual(reconcile_book_state(storage, 'bookA'), 'COMPLETED')
        saved = json.loads((storage / 'jobs.json').read_text(encoding='utf-8'))
        book_jobs = [jid for jid, job in saved.items() if job.get('book_id') == 'bookA']
        self.assertEqual(len(book_jobs), 3)
        latest = saved[book_jobs[-1]]
        self.assertEqual(latest['action'], 'reconcile')
        self.assertEqual(latest['status'], 'COMPLETED')
        error_state = json.loads((run_b / 'state.json').read_text(encoding='utf-8'))
        self.assertEqual(error_state['status'], 'ERROR', 'historical failure must not be rewritten')
        self.assertEqual(error_state['reconciled']['book_status'], 'COMPLETED')
        completed_state = json.loads((run_a / 'state.json').read_text(encoding='utf-8'))
        self.assertEqual(completed_state['status'], 'COMPLETED')
        self.assertEqual(completed_state['reconciled']['evidence']['md_sha256'], sha(run_a / 'book.md'))
        record = json.loads((storage / 'reconciliations.json').read_text(encoding='utf-8'))['bookA']
        self.assertEqual(record['previous_status'], 'ERROR')
        self.assertTrue(record['evidence']['fresh_worker_run'])
        self.assertTrue(record['evidence']['source_sha256_matches'])
        self.assertEqual(record['evidence']['coverage'], 'FULL_SHEET_MARKER_RANGE')
        first_at = record['reconciled_at']
        with self.assertRaises(ValueError):
            reconcile_book_state(storage, 'bookA', job_id=record['job_id'])

        self.assertEqual(reconcile_book_state(storage, 'bookA'), 'COMPLETED')
        saved2 = json.loads((storage / 'jobs.json').read_text(encoding='utf-8'))
        self.assertEqual(len([j for j in saved2.values() if j.get('book_id') == 'bookA']), 3)
        record2 = json.loads((storage / 'reconciliations.json').read_text(encoding='utf-8'))['bookA']
        self.assertEqual(record2['reconciled_at'], first_at)
        self.assertEqual(record2['evidence_digest'], record['evidence_digest'])
        source.write_bytes(b'%PDF-1.4 changed after reconciliation')
        with self.assertRaises(ValueError):
            reconcile_book_state(storage, 'bookA')

    def test_reconcile_external_markdown_artifact(self):
        source = self.sources / 'external.pdf'
        native_pdf(source)
        external_md = self.root / 'Grover_step0.md'
        external_md.write_text(self._markdown_for(source), encoding='utf-8')
        external_sha = sha(external_md)
        storage, run_a, run_b = self._reconcile_fixture(
            'bookB', 'jobA', 'jobB', '# placeholder\n', source, 'runtime-external')
        self.assertEqual(reconcile_book_state(storage, 'bookB', md_path=external_md), 'COMPLETED')
        saved = json.loads((storage / 'jobs.json').read_text(encoding='utf-8'))
        book_jobs = [jid for jid, job in saved.items() if job.get('book_id') == 'bookB']
        latest = saved[book_jobs[-1]]
        self.assertEqual(latest['action'], 'reconcile')
        self.assertEqual(latest['status'], 'COMPLETED')
        record = json.loads((storage / 'reconciliations.json').read_text(encoding='utf-8'))['bookB']
        evidence = record['evidence']
        self.assertEqual(evidence['kind'], 'EXISTING_MARKDOWN_ARTIFACT')
        self.assertFalse(evidence['fresh_worker_run'])
        self.assertEqual(evidence['origin_md_path'], str(external_md.resolve()))
        self.assertEqual(evidence['md_sha256'], external_sha)
        artifact = Path(evidence['artifact_md_path'])
        self.assertTrue(artifact.is_file())
        self.assertEqual(sha(artifact), external_sha)
        self.assertTrue(str(artifact).startswith(str(storage)))
        reconcile_state = json.loads((Path(evidence['run_dir']) / 'state.json').read_text(encoding='utf-8'))
        self.assertEqual(reconcile_state['status'], 'COMPLETED')
        self.assertFalse(reconcile_state['fresh_worker_run'])
        self.assertEqual(reconcile_state['completion_basis'], 'EXISTING_MARKDOWN_ARTIFACT')
        first_at = record['reconciled_at']

        self.assertEqual(reconcile_book_state(storage, 'bookB'), 'COMPLETED')
        record2 = json.loads((storage / 'reconciliations.json').read_text(encoding='utf-8'))['bookB']
        self.assertEqual(record2['reconciled_at'], first_at)
        refreshed = reconcile_runtime(storage, json.loads((storage / 'catalog.json').read_text(encoding='utf-8')))
        self.assertEqual(refreshed[book_jobs[-1]]['status'], 'COMPLETED')
        with self.assertRaises(ValueError):
            reconcile_book_state(storage, 'bookB', md_path=self.root / 'missing.md')

    def test_symlink_and_missing_source(self):
        src = self.sources / 'native.pdf'
        native_pdf(src)
        if hasattr(os, 'symlink'):
            outside = self.root / 'outside.pdf'
            native_pdf(outside)
            try:
                (self.sources / 'escape.pdf').symlink_to(outside)
            except OSError as error:
                if getattr(error, 'winerror', None) != 1314:
                    raise
                self.skipTest('Windows symlink privilege is unavailable (WinError 1314)')
        self.store.scan()
        self.assertEqual(len(self.store.catalog), 1)
        src.unlink()
        self.store.scan()
        self.assertTrue(self.store.snapshot()['books'][0]['missing'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
