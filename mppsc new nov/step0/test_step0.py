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
from worker import execute, sha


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

    def test_symlink_and_missing_source(self):
        src = self.sources / 'native.pdf'
        native_pdf(src)
        if hasattr(os, 'symlink'):
            outside = self.root / 'outside.pdf'
            native_pdf(outside)
            (self.sources / 'escape.pdf').symlink_to(outside)
        self.store.scan()
        self.assertEqual(len(self.store.catalog), 1)
        src.unlink()
        self.store.scan()
        self.assertTrue(self.store.snapshot()['books'][0]['missing'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
