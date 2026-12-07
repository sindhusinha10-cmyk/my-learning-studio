import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import toc_extractor as tx

FIXED = '2026-01-01T00:00:00Z'


def _book(tmp_path, name='book', markdown=None, pages=None):
    folder = tmp_path / name
    folder.mkdir()
    md = folder / 'book.md'
    md.write_text(markdown if markdown is not None else (
        '## PDF sheet 1\n'
        '# Chapter One\n'
        '## Section A\n'
        'body one\n'
        '## PDF sheet 2\n'
        '## Section B\n'
        'body two\n'
        '## PDF sheet 3\n'
        '# Chapter Two\n'
        'body three\n'
    ), encoding='utf-8')
    ledger = pages if pages is not None else {'page_count': 3, 'pages': [
        {'page': n, 'printed_label': str(n), 'native_chars': 10, 'route': 'text', 'flags': []}
        for n in (1, 2, 3)
    ]}
    page_file = folder / 'pages.json'
    page_file.write_text(json.dumps(ledger), encoding='utf-8')
    return md, page_file


def test_levels_ranges_and_stable_output(tmp_path):
    md, pages = _book(tmp_path)
    first = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    second = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    assert first == second
    assert first['schema_version'] == 'step1.toc.v1'
    assert first['books'][0]['pages_total'] == 3
    assert first['books'][0]['unparsed_page_count'] == 0
    titles = [item['title'] for item in first['toc']]
    assert titles == ['Chapter One', 'Section A', 'Section B', 'Chapter Two']
    chapter = first['toc'][0]
    assert chapter['level'] == 1
    assert chapter['sheet_start'] == 1
    assert chapter['sheet_end'] == 2
    section = first['toc'][1]
    assert section['level'] == 2
    assert section['sheet_start'] == 1
    assert section['sheet_end'] == 1
    assert first['toc'][3]['sheet_end'] == 3
    assert len(first['sheets']) == 3
    assert first['evidence_sha256']




def test_boilerplate_part_and_letter_rows_are_ignored(tmp_path):
    md, pages = _book(tmp_path, markdown=(
        '# PART III\n'
        '# A B C D\n'
        '# Chapter One\n'
    ), pages={'page_count': 1, 'pages': [{'page': 1}]})
    toc = tx.extract_book(md, pages, 'b1', 'Book', generated_at=FIXED)
    titles = [item['title'] for item in toc['toc']]
    assert titles == ['Chapter One']


def test_generic_chapter_gets_subtitle_from_its_own_body(tmp_path):
    md, pages = _book(tmp_path, markdown=(
        '# Modern India Chapter 2\n'
        '## Major Approaches to Modern Indian History\n'
        'body text\n'
    ), pages={'page_count': 1, 'pages': [{'page': 1}]})
    toc = tx.extract_book(md, pages, 'b1', 'Book', generated_at=FIXED)
    titles = [item['title'] for item in toc['toc']]
    assert titles[0] == 'Modern India Chapter 2: Major Approaches to Modern Indian History'


def test_four_levels_and_deeper_headings_are_clamped(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        '# Chapter\n'
        '## Section\n'
        '### Topic\n'
        '#### Sub-topic\n'
        '##### Deeper note\n'
        'body\n'
    )
    md, pages = _book(tmp_path, markdown=markdown, pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    assert [item['level'] for item in result['toc']] == [1, 2, 3, 4, 4]


def test_gap_before_first_sheet_and_ignored_ocr(tmp_path):
    markdown = (
        '# Preface\n'
        'no sheet yet\n'
        '## OCR additions (possible repeats; reading order needs review)\n'
        '## PDF sheet 1\n'
        '# Real chapter\n'
        'body\n'
    )
    md, pages = _book(tmp_path, markdown=markdown, pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    assert [item['title'] for item in result['toc']] == ['Preface', 'Real chapter']
    assert result['toc'][0]['status'] == 'GAP'
    assert result['toc'][0]['sheet_start'] is None
    assert result['toc'][1]['status'] == 'COVERED'
    assert any(gap['kind'] == 'GAP' for gap in result['gaps'])


def test_book_binding_when_no_headings(tmp_path):
    markdown = '## PDF sheet 1\nplain text\n'
    md, pages = _book(tmp_path, markdown=markdown, pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    assert len(result['toc']) == 1
    assert result['toc'][0]['source'] == 'book_binding'
    # Rebuilt semantics (2026-12-07): a book whose readable pages carry no
    # headings binds the WHOLE extracted volume as one honest region instead of
    # a page-less GAP. The range comes from the page ledger, not invention.
    assert result['toc'][0]['status'] == 'COVERED'
    assert result['toc'][0]['whole_book'] is True
    assert result['toc'][0]['sheet_start'] == 1
    assert result['toc'][0]['sheet_end'] == 1
    assert result['books'][0]['sheets_mapped'] == 1


def test_missing_files_become_blockers(tmp_path):
    result = tx.extract_book(tmp_path / 'missing.md', tmp_path / 'missing.json', 'b1', 'Book', generated_at=FIXED)
    assert result['toc'] == []
    assert len(result['books'][0]['blockers']) == 2
    assert len(result['gaps']) == 2


def test_build_toc_is_order_independent_and_hashes(tmp_path):
    md_a, pages_a = _book(tmp_path, 'a', markdown='# A\n## PDF sheet 1\nx\n', pages={'page_count': 1, 'pages': [{'page': 1}]})
    md_b, pages_b = _book(tmp_path, 'b', markdown='# B\n## PDF sheet 1\ny\n', pages={'page_count': 1, 'pages': [{'page': 1}]})
    specs = [
        {'book_id': 'b', 'title': 'B', 'md_path': str(md_b), 'pages_path': str(pages_b)},
        {'book_id': 'a', 'title': 'A', 'md_path': str(md_a), 'pages_path': str(pages_a)},
    ]
    first = tx.build_toc(specs, generated_at=FIXED)
    second = tx.build_toc(list(reversed(specs)), generated_at=FIXED)
    assert first == second
    assert [book['book_id'] for book in first['books']] == ['a', 'b']
    out = tmp_path / 'toc.json'
    tx.write_toc(first, out)
    assert json.loads(out.read_text(encoding='utf-8')) == first


def test_no_dash_characters(tmp_path):
    md, pages = _book(tmp_path)
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    text = json.dumps(result, ensure_ascii=False)
    assert chr(8211) not in text
    assert chr(8212) not in text
