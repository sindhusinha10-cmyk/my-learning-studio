import json
import sys
from pathlib import Path

STEP0_DIR = Path(__file__).resolve().parent.parent
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

import book_index_loader as loader


def _write_archived_book(root: Path, subject: str, book_id: str, meta: dict, content: str = '# Title\nBody\n'):
    book_dir = root / 'work' / 'subjects' / subject / 'books' / book_id
    book_dir.mkdir(parents=True, exist_ok=True)
    (book_dir / 'book.md').write_text(content, encoding='utf-8')
    (book_dir / 'step0_meta.json').write_text(json.dumps(meta), encoding='utf-8')
    return book_dir


def test_discover_work_subjects_reads_archive_metadata(tmp_path):
    _write_archived_book(
        tmp_path,
        'history',
        'book-a',
        {
            'title': 'Book A',
            'source_sha256': 'AAA111',
            'source_path': '/src/book_a.pdf',
            'archive_path': 'work/subjects/history/books/book-a',
        },
    )
    _write_archived_book(
        tmp_path,
        'history',
        'book-b',
        {
            'title': 'Book B',
            'sha256': 'BBB222',
            'source_path': '/src/book_b.pdf',
            'archive_path': 'work/subjects/history/books/book-b',
        },
    )
    _write_archived_book(tmp_path, 'history', 'book-empty', {'source_sha256': 'CCC333'}, content='')

    discovered = {b['book_id']: b for b in loader._discover_work_subjects_books(tmp_path)}
    assert 'book-empty' not in discovered
    assert discovered['book-a']['source_sha256'] == 'AAA111'
    assert discovered['book-a']['source_path'] == '/src/book_a.pdf'
    assert discovered['book-a']['archive_path'] == 'work/subjects/history/books/book-a'
    assert discovered['book-b']['source_sha256'] == 'BBB222'


def test_find_book_by_source_sha256_and_not_source_missing(tmp_path, monkeypatch):
    _write_archived_book(
        tmp_path,
        'polity',
        'laxmikanth',
        {
            'title': 'Laxmikanth',
            'source_sha256': 'deadbeef1234',
            'source_path': '/missing/laxmikanth.pdf',
            'archive_path': 'work/subjects/polity/books/laxmikanth',
        },
    )
    runtime_step0 = tmp_path / 'runtime' / 'step0'
    runtime_step0.mkdir(parents=True, exist_ok=True)
    index_path = runtime_step0 / 'book_md_index.json'
    index_path.write_text(
        json.dumps(
            {
                'books': [],
                'non_completed': [
                    {
                        'book_id': 'laxmikanth',
                        'subject': 'polity',
                        'status': 'SOURCE_MISSING',
                        'md_ready': False,
                    }
                ],
                'total_books': 1,
                'linked_md_count': 0,
                'non_completed_count': 1,
            }
        ),
        encoding='utf-8',
    )

    monkeypatch.setattr(loader, 'REPO_ROOT', tmp_path)
    monkeypatch.setattr(loader, 'RUNTIME_STEP0', runtime_step0)
    monkeypatch.setattr(loader, 'INDEX_PATH', index_path)

    index = loader.load_book_md_index()
    assert index['non_completed'] == []
    assert index['non_completed_count'] == 0
    assert any(b['book_id'] == 'laxmikanth' and b['md_ready'] for b in index['books'])

    found = loader.find_book_by_source_sha256('polity', 'DEADBEEF1234')
    assert found is not None
    assert found['book_id'] == 'laxmikanth'
    assert loader.find_book_by_source_sha256('history', 'DEADBEEF1234') is None
    assert loader.find_book_by_source_sha256('polity', '0000') is None
