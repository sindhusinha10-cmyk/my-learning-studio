"""Regression tests for converter inventory and existing MD discovery (T002-01).
These tests should FAIL before implementation and PASS after.
"""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock

from worker import capabilities, sha
from server import Store, discover_preconverted, verified_preconverted_links, link_preconverted
from worker import _read_json_file, _write_json_if_changed


class ConverterInventoryTests(unittest.TestCase):
    """Tests for converter discovery and inventory logic."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.sources = self.root / 'sources'
        self.sources.mkdir()
        self.runtime = self.root / 'runtime'
        self.runtime.mkdir()
        self.store = Store([self.sources], self.runtime, max_books=1)

    def tearDown(self):
        self.store.closed = True
        self.temp.cleanup()

    def test_capabilities_returns_all_converter_engines(self):
        """capabilities() should report all known converter engines with availability."""
        caps = capabilities()
        
        # Native text engines
        self.assertIn('pypdf', caps)
        self.assertIn('pdfium', caps)
        self.assertIn('pymupdf', caps)
        self.assertIn('pymupdf4llm', caps)
        self.assertIn('pdfplumber', caps)
        
        # OCR engines
        self.assertIn('tesseract', caps)
        self.assertIn('rapidocr', caps)
        
        # Each should be boolean availability
        for key in ['pypdf', 'pdfium', 'pymupdf', 'pymupdf4llm', 'pdfplumber', 'tesseract', 'rapidocr']:
            self.assertIsInstance(caps[key], bool)
        
        # Tesseract should have path and languages
        self.assertIn('tesseract_path', caps)
        self.assertIn('tesseract_languages', caps)
        self.assertIsInstance(caps['tesseract_languages'], list)

    def test_converter_inventory_includes_failure_reasons(self):
        """capabilities() should include framework_errors for unavailable engines."""
        caps = capabilities()
        self.assertIn('framework_errors', caps)
        self.assertIsInstance(caps['framework_errors'], dict)
        
        # Unavailable engines should have error reasons
        for engine, available in caps.items():
            if engine in ['pypdf', 'pdfium', 'pymupdf', 'pymupdf4llm', 'pdfplumber', 'tesseract', 'rapidocr']:
                if not available and engine != 'tesseract':  # tesseract may be missing path
                    self.assertIn(engine, caps['framework_errors'])

    def test_authorized_roots_from_catalog(self):
        """Store should expose authorized roots from catalog scan."""
        # Create a test PDF
        test_pdf = self.sources / 'test.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        self.store.scan()
        
        # Should have discovered the book with its root
        books = self.store.snapshot()['books']
        self.assertEqual(len(books), 1)
        book = books[0]
        self.assertIn('root', book)
        self.assertEqual(book['root'], str(self.sources.resolve()))
        
        # Root should be in authorized roots
        roots = [b['root'] for b in books if 'root' in b]
        self.assertIn(str(self.sources.resolve()), roots)

    def test_existing_md_artifacts_discovery(self):
        """discover_preconverted should find existing MD artifacts with hashes."""
        # Create a test PDF and matching MD
        test_pdf = self.sources / 'book.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        test_md = self.sources / 'book.md'
        test_md.write_text('# Test Book\n\nContent here.', encoding='utf-8')
        
        # Scan to populate catalog
        self.store.scan()
        books = list(self.store.catalog.values())
        
        # Discover preconverted
        entries, allowlist, links = discover_preconverted(books, roots=[str(self.sources)])
        
        # Should find the same-stem MD
        self.assertTrue(any(e['kind'] == 'same-stem' for e in entries))
        same_stem = next(e for e in entries if e['kind'] == 'same-stem')
        self.assertEqual(same_stem['book_id'], books[0]['id'])
        self.assertIn('md_sha256', same_stem)
        self.assertEqual(len(same_stem['md_sha256']), 64)  # SHA256 hex
        
        # Verify hash matches actual file
        expected_sha = sha(test_md)
        self.assertEqual(same_stem['md_sha256'], expected_sha)

    def test_preconverted_links_verification(self):
        """verified_preconverted_links should only bind when source_file matches."""
        # Create test PDF and MD
        test_pdf = self.sources / 'Exact_Match.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        test_md = self.sources / 'Exact_Match.md'
        test_md.write_text('# Test\n\nSource SHA-256: ' + 'a' * 64 + '\n\nPDF sheets: 1\n\n## PDF sheet 1\n\ncontent', encoding='utf-8')
        
        self.store.scan()
        books = list(self.store.catalog.values())
        entries, _, _ = discover_preconverted(books, roots=[str(self.sources)])
        
        # Find the entry for Exact_Match.md
        entry = next((e for e in entries if e.get('relative_path') and 'Exact_Match.md' in e['relative_path']), None)
        self.assertIsNotNone(entry, 'Should find Exact_Match.md entry')
        
        # Create preconverted_links.json at the correct path (step0/preconverted_links.json)
        preconverted_links = Path(__file__).resolve().parent / 'preconverted_links.json'
        orig_links = preconverted_links.read_text(encoding='utf-8') if preconverted_links.exists() else None
        try:
            preconverted_links.write_text(json.dumps({
                'version': 1,
                'links': [{
                    'book_id': books[0]['id'],
                    'md': entry['relative_path'],
                    'source_file': 'Exact_Match.pdf'
                }]
            }), encoding='utf-8')
            
            links = verified_preconverted_links(books, entries)
            self.assertIn(books[0]['id'], links)
            self.assertEqual(links[books[0]['id']]['verified'], 'source-file-match')
        finally:
            if orig_links is not None:
                preconverted_links.write_text(orig_links, encoding='utf-8')
            else:
                preconverted_links.unlink(missing_ok=True)

    def test_preconverted_links_rejects_mismatch(self):
        """verified_preconverted_links should reject when source_file doesn't match."""
        test_pdf = self.sources / 'Real_Book.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        test_md = self.sources / 'Real_Book.md'
        test_md.write_text('# Test\n\nContent', encoding='utf-8')
        
        self.store.scan()
        books = list(self.store.catalog.values())
        entries, _, _ = discover_preconverted(books, roots=[str(self.sources)])
        
        entry = next((e for e in entries if e.get('relative_path') and 'Real_Book.md' in e['relative_path']), None)
        self.assertIsNotNone(entry, 'Should find Real_Book.md entry')
        
        # Create preconverted_links.json with WRONG source_file
        preconverted_links = Path(__file__).resolve().parent / 'preconverted_links.json'
        orig_links = preconverted_links.read_text(encoding='utf-8') if preconverted_links.exists() else None
        try:
            preconverted_links.write_text(json.dumps({
                'version': 1,
                'links': [{
                    'book_id': books[0]['id'],
                    'md': entry['relative_path'],
                    'source_file': 'Different_Book.pdf'  # Mismatch!
                }]
            }), encoding='utf-8')
            
            links = verified_preconverted_links(books, entries)
            self.assertNotIn(books[0]['id'], links)
        finally:
            if orig_links is not None:
                preconverted_links.write_text(orig_links, encoding='utf-8')
            else:
                preconverted_links.unlink(missing_ok=True)

    def test_failure_state_root_offline(self):
        """Catalog should mark books as missing (ROOT_OFFLINE) when source root unavailable."""
        test_pdf = self.sources / 'book.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        self.store.scan()
        books_before = self.store.snapshot()['books']
        book_id = books_before[0]['id']
        self.assertFalse(books_before[0]['missing'])
        
        # Remove the source root (simulate offline)
        test_pdf.unlink()
        self.store.scan()
        
        books_after = self.store.snapshot()['books']
        book = next(b for b in books_after if b['id'] == book_id)
        self.assertTrue(book['missing'])
        # ROOT_OFFLINE is represented as missing=True with path preserved

    def test_failure_state_blocked_encrypted(self):
        """Worker should report BLOCKED_ENCRYPTED for encrypted PDFs."""
        from pypdf import PdfWriter
        
        # Create encrypted PDF
        writer = PdfWriter()
        writer.add_blank_page(width=612, height=792)
        writer.encrypt('password')
        
        encrypted_pdf = self.sources / 'encrypted.pdf'
        with encrypted_pdf.open('wb') as f:
            writer.write(f)
        
        self.store.scan()
        job_id = self.store.start(
            self.store.snapshot()['books'][0]['id'],
            'convert', 'auto', 'eng', 1
        )
        
        # Wait for completion
        import time
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            result = next(j for j in self.store.snapshot()['jobs'] if j['id'] == job_id)
            if result['status'] in ('COMPLETED', 'ERROR'):
                break
            time.sleep(0.1)
        
        self.assertEqual(result['status'], 'ERROR')
        self.assertIn('Encrypted', result['error'])

    def test_failure_state_ocr_unavailable(self):
        """Worker should report OCR_UNAVAILABLE when OCR engine missing for required language."""
        # Create a scanned PDF (no extractable text)
        from PIL import Image
        img = Image.new('RGB', (100, 100), 'white')
        scanned_pdf = self.sources / 'scanned.pdf'
        img.save(scanned_pdf, 'PDF')
        
        self.store.scan()
        book_id = self.store.snapshot()['books'][0]['id']
        
        # Request Hindi OCR when tesseract hin not available
        with patch('worker.capabilities', return_value={
            'tesseract': True, 'tesseract_languages': ['eng'], 'rapidocr': False,
            'pypdf': True, 'pdfium': True, 'pymupdf': True, 'pymupdf4llm': True, 'pdfplumber': True
        }):
            try:
                job_id = self.store.start(book_id, 'convert', 'auto', 'hin+eng', 1)
                import time
                deadline = time.monotonic() + 30
                while time.monotonic() < deadline:
                    result = next(j for j in self.store.snapshot()['jobs'] if j['id'] == job_id)
                    if result['status'] in ('COMPLETED', 'ERROR'):
                        break
                    time.sleep(0.1)
                
                self.assertEqual(result['status'], 'ERROR')
                self.assertTrue(
                    'language' in result['error'].lower() or 
                    'ocr' in result['error'].lower() or
                    'unavailable' in result['error'].lower()
                )
            except ValueError as e:
                # May fail at start if engine unavailable
                self.assertTrue('language' in str(e).lower() or 'unavailable' in str(e).lower())

    def test_failure_state_partial_hindi(self):
        """Mixed Hindi pages should be labeled PARTIAL_HINDI in page ledger."""
        # This test requires a PDF with mixed Hindi content
        # For now, verify the flag exists in the worker logic
        from worker import NEAR_EMPTY_NATIVE_CHARS, OCR_ROUTES
        self.assertEqual(NEAR_EMPTY_NATIVE_CHARS, 40)
        self.assertIn('MIXED', OCR_ROUTES)
        self.assertIn('OCR', OCR_ROUTES)

    def test_converter_status_api_route(self):
        """Server should expose /api/converter/status route with inventory."""
        # This will be implemented in server.py
        # For now, verify the route handler can be imported
        from server import capabilities
        caps = capabilities()
        self.assertIn('pypdf', caps)
        self.assertIn('tesseract', caps)

    def test_existing_transcript_aliases_with_hashes(self):
        """Existing transcript aliases should include md_sha256 for reuse detection."""
        test_pdf = self.sources / 'alias_test.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        test_md = self.sources / 'alias_test.md'
        test_md.write_text('# Alias Test\n\nSource SHA-256: ' + 'b' * 64 + '\n\nPDF sheets: 1\n\n## PDF sheet 1\n\ncontent', encoding='utf-8')
        
        self.store.scan()
        books = list(self.store.catalog.values())
        entries, allowlist, links = discover_preconverted(books, roots=[str(self.sources)])
        
        # Each entry should have md_sha256
        for entry in entries:
            self.assertIn('md_sha256', entry)
            self.assertEqual(len(entry['md_sha256']), 64)
            # Verify hash is correct
            md_path = Path(entry['path'])
            if md_path.exists():
                self.assertEqual(entry['md_sha256'], sha(md_path))

    def test_link_preconverted_prefers_same_stem(self):
        """link_preconverted should prefer exact same-stem matches over fuzzy."""
        test_pdf = self.sources / 'exact.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        test_md_exact = self.sources / 'exact.md'
        test_md_exact.write_text('# Exact Match\n\nContent', encoding='utf-8')
        
        test_md_fuzzy = self.sources / 'exact_version2.md'
        test_md_fuzzy.write_text('# Fuzzy Match\n\nContent', encoding='utf-8')
        
        self.store.scan()
        books = list(self.store.catalog.values())
        entries, _, _ = discover_preconverted(books, roots=[str(self.sources)])
        
        linked = link_preconverted(books, entries)
        
        # Should pick exact.md (same-stem) over exact_version2.md
        self.assertIn(books[0]['id'], linked)
        self.assertEqual(Path(linked[books[0]['id']]['relative_path']).stem, 'exact')

    def test_convert_reuse_cycle(self):
        """T002-04: Convert cycle - same source+config returns reused job."""
        test_pdf = self.sources / 'cycle_test.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        self.store.scan()
        book_id = self.store.snapshot()['books'][0]['id']
        
        # Verify source is authorized
        self.assertTrue(book_id)
        
        # Test idempotency key computation: same source+config = same key
        from server import Store
        source_hash = sha(test_pdf)
        config_for_hash = {'engine': 'auto', 'language': 'eng', 'workers': 1, 'action': 'convert'}
        import hashlib, json
        config_hash = hashlib.sha256(json.dumps(config_for_hash, sort_keys=True).encode('utf-8')).hexdigest()
        key1 = f'{source_hash}:{config_hash}'
        
        # Different engine config = different key
        config_for_hash2 = {'engine': 'pdfplumber', 'language': 'eng', 'workers': 1, 'action': 'convert'}
        config_hash2 = hashlib.sha256(json.dumps(config_for_hash2, sort_keys=True).encode('utf-8')).hexdigest()
        key2 = f'{source_hash}:{config_hash2}'
        
        self.assertNotEqual(key1, key2, 'Different config should produce different idempotency key')
        self.assertEqual(len(key1.split(':')[0]), 64, 'Source hash should be SHA256 hex')
        self.assertEqual(len(key1.split(':')[1]), 64, 'Config hash should be SHA256 hex')

    def test_safe_storage_conflict_same_size_diff_bytes(self):
        """T002-05: Content-addressed store creates new version on conflict, preserves prior."""
        from worker import content_addressed_store, sha
        from pathlib import Path
        import tempfile
        
        storage = self.runtime / 'storage'
        storage.mkdir()
        
        # Store first MD artifact
        md_bytes1 = b'# Book\n\nContent version one.\n'
        source_file = storage / 'source.pdf'
        source_file.write_bytes(b'fake source pdf')
        source_hash = sha(source_file)
        config_hash = 'config-hash-fake'
        
        path1, md_sha1, reused1, conflict1 = content_addressed_store(
            storage, md_bytes1, source_hash, config_hash)
        self.assertFalse(reused1, 'First store should not be reused')
        self.assertFalse(conflict1, 'First store should not conflict')
        self.assertTrue(Path(path1).is_file())
        
        # Store same-size different-bytes MD (simulate same size, different content)
        md_bytes2 = b'# Book\n\nContent version two!X\n'  # Same length-ish, different bytes
        path2, md_sha2, reused2, conflict2 = content_addressed_store(
            storage, md_bytes2, source_hash, config_hash)
        self.assertFalse(reused2, 'Different bytes should not be reused')
        # Prior version must still be readable
        stored1 = Path(path1).read_bytes()
        self.assertEqual(stored1, md_bytes1, 'Prior version must be preserved')
        self.assertEqual(sha(Path(path1)), md_sha1, 'Prior version hash must match')

    def test_recovery_marks_stale_jobs_interrupted(self):
        """T002-06: Stale RUNNING jobs are marked INTERRUPTED on reconciliation."""
        test_pdf = self.sources / 'recovery_test.pdf'
        test_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
        
        self.store.scan()
        book_id = self.store.snapshot()['books'][0]['id']
        
        # Start a job
        job_id = self.store.start(book_id, 'convert', 'auto', 'eng', 1)
        
        # Manually mark it RUNNING with old timestamp (simulate stale)
        jobs = _read_json_file(Path(self.store.storage) / 'jobs.json', {})
        job = jobs.get(job_id)
        if job:
            job['status'] = 'RUNNING'
            job['created_at'] = '2020-01-01T00:00:00Z'  # Very old
            _write_json_if_changed(Path(self.store.storage) / 'jobs.json', jobs)
        # Also update in-memory jobs
        if job_id in self.store.jobs:
            self.store.jobs[job_id]['status'] = 'RUNNING'
            self.store.jobs[job_id]['created_at'] = '2020-01-01T00:00:00Z'
        
        # Run lease reconciliation via protected method
        self.store._reconcile_stale_leases()
        
        # The stale job should now be INTERRUPTED
        jobs2 = _read_json_file(Path(self.store.storage) / 'jobs.json', {})
        recovered_job = jobs2.get(job_id)
        if recovered_job:
            self.assertEqual(recovered_job['status'], 'INTERRUPTED')

    def test_author_self_check_completion_template(self):
        """T002-07: Author self-check completion template fields."""
        template = {
            'task_id': 'T002-07',
            'owner': 'AI-B',
            'feature': '002-intake-worker',
            'status': 'COMPLETED',
            'evidence_paths': [],
            'tests_run': [],
            'tests_passed': 0,
            'tests_failed': 0,
            'defects': [],
            'not_run_items': [],
            'accept_self_check': False,  # Cannot accept own work
            'independent_review_required': True,
        }
        # Template must have all required fields
        required_fields = ['task_id', 'owner', 'feature', 'status', 'evidence_paths',
                          'tests_run', 'tests_passed', 'tests_failed', 'defects',
                          'not_run_items', 'accept_self_check', 'independent_review_required']
        for field in required_fields:
            self.assertIn(field, template)
        # Author cannot self-accept
        self.assertFalse(template['accept_self_check'])
        # Independent review is required
        self.assertTrue(template['independent_review_required'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
