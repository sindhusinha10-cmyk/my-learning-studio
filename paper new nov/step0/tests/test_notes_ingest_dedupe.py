import hashlib
import io
import json
import sys
from pathlib import Path

STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

import notes_ingest
import worker


def _seed_verified_work_book(root: Path, subject: str, book_id: str, source_sha256: str, md_text: str) -> Path:
    book_dir = root / 'work' / 'subjects' / subject / 'books' / book_id
    book_dir.mkdir(parents=True, exist_ok=True)
    (book_dir / 'book.md').write_text(md_text, encoding='utf-8')
    meta = {
        'book_id': book_id,
        'subject': subject,
        'source_sha256': source_sha256,
        'source_path': f'sources/pdfs/{subject}/{book_id}.pdf',
        'archive_path': rf'E:\learning-studio-archive\done-pdfs\{subject}\{book_id}.pdf',
    }
    (book_dir / 'step0_meta.json').write_text(json.dumps(meta, indent=2), encoding='utf-8')
    return book_dir


def test_save_stream_reuses_verified_work_book_without_duplicating(tmp_path: Path):
    pdf_bytes = b'%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\n%%EOF\n'
    digest = hashlib.sha256(pdf_bytes).hexdigest()
    original_md = '# Existing Report\n\nVerified non-empty content.\n'
    book_dir = _seed_verified_work_book(tmp_path, 'polity', 'laxmikanth-ch1', digest, original_md)

    res = notes_ingest.save_stream(io.BytesIO(pdf_bytes), 'laxmikanth.pdf', 'polity', tmp_path)

    assert res['ok'] is True
    assert res['reused'] is True
    assert res['book_id'] == 'laxmikanth-ch1'
    assert res['sha256'] == digest
    assert res['relative_path'] == 'work/subjects/polity/books/laxmikanth-ch1/book.md'
    assert (book_dir / 'book.md').read_text(encoding='utf-8') == original_md
    pdf_dir = tmp_path / 'sources' / 'pdfs' / 'polity'
    assert not pdf_dir.exists() or list(pdf_dir.iterdir()) == []


def test_ingest_text_reuses_verified_work_book_without_duplicating(tmp_path: Path):
    note_text = '# Polity Notes\n\nArticle 21 protects life and personal liberty.\n'
    clean_bytes = ('\n'.join(note_text.splitlines()) + '\n').encode('utf-8')
    digest = hashlib.sha256(clean_bytes).hexdigest()
    original_md = '# Existing Note Report\n\nDo not overwrite.\n'
    book_dir = _seed_verified_work_book(tmp_path, 'polity', 'art21-note', digest, original_md)

    res = notes_ingest.ingest_text(note_text, 'Article 21', 'polity', tmp_path)

    assert res['ok'] is True
    assert res['reused'] is True
    assert res['book_id'] == 'art21-note'
    assert res['sha256'] == digest
    assert res['relative_path'] == 'work/subjects/polity/books/art21-note/book.md'
    assert (book_dir / 'book.md').read_text(encoding='utf-8') == original_md
    notes_dir = tmp_path / 'sources' / 'notes' / 'polity'
    assert not notes_dir.exists() or list(notes_dir.iterdir()) == []


def test_record_step0_meta_enforces_non_empty_and_zero_dash(tmp_path: Path):
    run_dir = tmp_path / 'run'
    run_dir.mkdir()
    src_pdf = tmp_path / 'sample.pdf'
    src_pdf.write_bytes(b'%PDF-1.4\n%%EOF\n')
    src_sha = hashlib.sha256(src_pdf.read_bytes()).hexdigest()

    empty_md = run_dir / 'empty.md'
    empty_md.write_text('   \n', encoding='utf-8')
    assert worker._record_step0_meta(run_dir, 'b1', 'modern', empty_md, src_sha, src_pdf) is False
    assert not (run_dir / 'step0_meta.json').exists()

    dash_md = run_dir / 'dash.md'
    dash_md.write_text('# Title\n\nBad en\u2013dash here.\n', encoding='utf-8')
    assert worker._record_step0_meta(run_dir, 'b1', 'modern', dash_md, src_sha, src_pdf) is False
    assert not (run_dir / 'step0_meta.json').exists()

    good_md = run_dir / 'book.md'
    good_md.write_text('# Title\n\nClean ASCII-hyphen content.\n', encoding='utf-8')
    assert worker._record_step0_meta(run_dir, 'b1', 'modern', good_md, src_sha, src_pdf) is True
    meta = json.loads((run_dir / 'step0_meta.json').read_text(encoding='utf-8'))
    assert meta['source_sha256'] == src_sha
    assert meta['source_path'] == str(src_pdf)
    assert meta['archive_path'] == r'E:\learning-studio-archive\done-pdfs\modern\sample.pdf'
    assert meta['zero_dash_verified'] is True
