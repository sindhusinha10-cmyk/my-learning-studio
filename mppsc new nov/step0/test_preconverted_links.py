"""Reviewed pre-converted MD bindings must stay source verified."""
import json
import sys
from pathlib import Path

STEP0 = Path(__file__).resolve().parent
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

import server as s


def catalog_books():
    raw = json.loads((s.RUNTIME / 'step0' / 'catalog.json').read_text(encoding='utf-8'))
    return list(raw.values())


def test_every_manifest_pair_is_source_verified():
    raw = json.loads((STEP0 / 'preconverted_links.json').read_text(encoding='utf-8'))
    pairs = raw['links']
    assert len(pairs) == 11
    by_id = {b['id']: b for b in catalog_books()}
    books_seen = set()
    mds_seen = set()
    for pair in pairs:
        book = by_id[pair['book_id']]
        assert pair['book_id'] not in books_seen
        assert pair['md'] not in mds_seen
        books_seen.add(pair['book_id'])
        mds_seen.add(pair['md'])
        book_file = Path(book['relative_path']).name.lower()
        assert pair['source_file'].lower() in book_file, pair['md']
        md = s.REPO / pair['md']
        assert md.is_file()
        head = md.read_text(encoding='utf-8', errors='replace')[:600]
        assert pair['source_file'] in head, pair['md']


def test_discovery_links_only_verified_pairs():
    books = catalog_books()
    entries, _allow, links = s.discover_preconverted(books)
    assert len(entries) == 13
    assert len(links) == 11
    for book_id, link in links.items():
        assert link.get('verified') == 'source-file-match'
        assert link['relative_path'] in {e['relative_path'] for e in entries}
    unbound = [e['relative_path'] for e in entries if not e.get('book_id')]
    assert unbound == [
        'polity/resource/mains365-2025/extract-1-constitution.md',
        'polity/resource/mains365-2025/extract-2-legislature-judiciary.md',
    ]