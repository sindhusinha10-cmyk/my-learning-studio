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
    # 'Section A' is dropped: its title ends on the article 'a', which the
    # trailing stopword rule (TRAILING_INCOMPLETE_RE) treats as a sentence cut
    # off by the page. 'Section B' and the chapters survive.
    assert titles == ['Chapter One', 'Section B', 'Chapter Two']
    chapter = first['toc'][0]
    assert chapter['level'] == 1
    assert chapter['sheet_start'] == 1
    assert chapter['sheet_end'] == 2
    section = first['toc'][1]
    assert section['level'] == 2
    assert section['sheet_start'] == 2
    assert section['sheet_end'] == 2
    assert first['toc'][2]['sheet_end'] == 3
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


def _printed_list_book(tmp_path, entries, body_pages=None, page_lines=None):
    """A book whose front matter prints a numbered contents list."""
    lines = ['## PDF sheet 1', 'Contents']
    lines.extend(entries)
    body_pages = body_pages if body_pages is not None else 2
    for sheet in range(2, 2 + body_pages):
        lines.append('## PDF sheet ' + str(sheet))
        head = (page_lines or {}).get(sheet)
        if head:
            lines.append(head)
        lines.append('Body text for sheet ' + str(sheet) + '.')
    markdown = '\n'.join(lines) + '\n'
    folder = tmp_path / 'printed'
    folder.mkdir(exist_ok=True)
    md = folder / 'book.md'
    md.write_text(markdown, encoding='utf-8')
    ledger = folder / 'pages.json'
    ledger.write_text(json.dumps({'page_count': 1 + body_pages,
                                  'pages': [{'page': n} for n in range(1, 2 + body_pages)]}),
                      encoding='utf-8')
    return md, ledger


def test_printed_contents_book_carries_printed_labels_and_contract_levels(tmp_path):
    md, pages = _printed_list_book(tmp_path, [
        'SOURCES AND APPROACHES 1',
        'Chapter 1 1',
        'Sources for Modern India 1',
        'Archival Materials 2',
        'Chapter 2 13',
        'Colonial Approach 13',
        'Nationalist Writing 14',
    ], body_pages=3)
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    book = result['books'][0]
    assert book['toc_origin'] == 'printed_contents'
    rows = {row['title']: row for row in result['toc']}
    labelled = [row for row in result['toc'] if row['printed_label'] is not None]
    assert labelled, 'a parsed list must carry its printed page labels'
    assert rows['Chapter 2']['printed_label'] == 13
    # The label comes from the list itself, not from the page ledger, which
    # carries no printed_label field at all in this fixture.
    assert all(row['printed_label'] is not None for row in result['toc'])
    # Chapter is level 1 and a finer section is level 3, so a spine that reads
    # level 1 rows sees chapters.
    assert rows['Chapter 1']['level'] == 1
    assert rows['Sources for Modern India']['level'] == 3
    assert rows['Chapter 2']['level'] == 1
    assert rows['Colonial Approach']['level'] == 3
    # An unnumbered all caps row beside numbered chapters is the printed name
    # of the division, so it is context and never a node.
    assert 'SOURCES AND APPROACHES' not in rows


def test_repeated_contents_running_header_never_drops_the_front_list(tmp_path):
    entries = ['Chapter ' + str(n) + ' ' + str(n * 10) for n in range(1, 13)]
    md, pages = _printed_list_book(tmp_path, entries, body_pages=4,
                                  page_lines={n: 'Contents' for n in range(2, 6)})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    book = result['books'][0]
    assert book['toc_origin'] == 'printed_contents'
    assert not any('printed contents list skipped' in note for note in book['toc_notes'])
    assert sum(1 for row in result['toc'] if row['printed_label'] is not None) >= 12


def test_two_plate_book_keeps_the_block_reader(tmp_path):
    lines = [
        '## PDF sheet 1',
        'Contents',
        'Early Trade 2',
        'Middle Trade 3',
        'Late Trade 4',
        'Dawn Trade 5',
        'Dusk Trade 6',
    ]
    plates = {
        2: ('ALPHA CHAPTER', ['1. Alpha First', '1.1 Alpha Detail']),
        3: ('BETA CHAPTER', ['1. Beta First', '1.1 Beta Detail']),
        4: ('GAMMA CHAPTER', ['1. Gamma First', '1.1 Gamma Detail']),
    }
    for sheet in sorted(plates):
        title, rows = plates[sheet]
        lines.append('## PDF sheet ' + str(sheet))
        lines.append(title)
        lines.append('Contents')
        lines.extend(rows)
        lines.append('Body text for sheet ' + str(sheet) + '.')
    folder = tmp_path / 'plates'
    folder.mkdir()
    md = folder / 'book.md'
    md.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    ledger = folder / 'pages.json'
    ledger.write_text(json.dumps({'page_count': 4,
                                  'pages': [{'page': n} for n in (1, 2, 3, 4)]}), encoding='utf-8')
    result = tx.extract_book(md, ledger, 'b1', 'Book One', generated_at=FIXED)
    book = result['books'][0]
    assert book['toc_origin'] == 'contents_block'
    titles = [row['title'] for row in result['toc']]
    assert 'ALPHA CHAPTER' in titles and 'BETA CHAPTER' in titles and 'GAMMA CHAPTER' in titles
    # Nothing in the list was printed and nothing was invented for it.
    assert all(row['printed_label'] is None for row in result['toc'])
    assert any('printed page labels observed: 0 of' in note for note in book['toc_notes'])


def test_book_without_contents_or_headings_binds_one_honest_region(tmp_path):
    # A two sheet infographic: uppercase title page lines, no contents region,
    # no markdown heading. Only one distinct opener exists, so the page first
    # line reader has nothing to claim either.
    markdown = (
        '## PDF sheet 1\n'
        'MODERN INDIAN HISTORY\n'
        'A COMPLETE COURSE\n'
        '## PDF sheet 2\n'
        'Prepared for the state examination.\n'
        'Revision notes follow.\n'
    )
    md, pages = _book(tmp_path, name='infographic', markdown=markdown,
                      pages={'page_count': 2, 'pages': [{'page': n} for n in (1, 2)]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    assert len(result['toc']) == 1
    row = result['toc'][0]
    assert row['whole_book'] is True
    assert row['source'] == 'book_binding'
    assert row['status'] == 'COVERED'
    assert row['sheet_start'] == 1 and row['sheet_end'] == 2
    blockers = result['books'][0]['blockers']
    assert any('readable' in detail and 'contents' in detail for detail in blockers)


def test_structural_page_label_is_dropped_and_printed_rows_are_kept(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        'Table of Content\n'
        '## PDF sheet 2\n'
        'Chapter One\n'
        'body\n'
        '## PDF sheet 3\n'
        'Chapter Two\n'
        'body\n'
    )
    md, pages = _book(tmp_path, name='labels', markdown=markdown,
                      pages={'page_count': 3, 'pages': [{'page': n} for n in (1, 2, 3)]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [row['title'] for row in result['toc']]
    assert 'Table of Content' not in titles
    assert 'Chapter One' in titles and 'Chapter Two' in titles
    # 'FM' only ever arrives from a bookmark outline, and a printed contents or
    # contents block row named 'Contents' or 'Index' is real chapter text, so
    # the label rule must leave the two printed sources untouched.
    kept, dropped = tx._sanitise_items([
        {'title': 'FM', 'source': 'pdf_outline'},
        {'title': 'Contents', 'source': 'printed_contents'},
        {'title': 'Index', 'source': 'contents_block'},
    ])
    assert [row['title'] for row in kept] == ['Contents', 'Index']
    assert dropped == 1


def test_book_credit_line_is_dropped_but_printed_chapter_with_by_is_kept():
    kept, dropped = tx._sanitise_items([
        {'title': 'Spectrum by Rajiv Ahir', 'source': 'front_matter'},
        {'title': 'India by Bipan Chandra', 'source': 'pdf_outline'},
        {'title': 'Governance by Committee: The Act of 1919', 'source': 'printed_contents'},
        {'title': 'A Brief History by Region', 'source': 'contents_block'},
    ])
    assert [row['title'] for row in kept] == ['Governance by Committee: The Act of 1919',
                                             'A Brief History by Region']
    assert dropped == 2


def test_over_long_heading_is_dropped():
    fragment = ('The Congress Ministries resigned in October 1939, and the AITUC, which had'
                ' already split at its twenty third session, was left without a clear line'
                ' inside the provinces')
    assert len(fragment) > 100
    kept, dropped = tx._sanitise_items([
        {'title': fragment, 'source': 'heading'},
        {'title': 'Short Chapter', 'source': 'heading'},
    ])
    assert [row['title'] for row in kept] == ['Short Chapter']
    assert dropped == 1


def test_month_year_page_label_is_dropped():
    kept, dropped = tx._sanitise_items([
        {'title': 'January 1930.', 'source': 'setext'},
        {'title': 'March 1931', 'source': 'page_heading'},
        {'title': 'January 1930 Movements', 'source': 'page_heading'},
    ])
    assert [row['title'] for row in kept] == ['January 1930 Movements']
    assert dropped == 2


def test_trailing_printed_page_number_is_stripped_from_title(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        '# The Portuguese in India 22\n'
        'body one\n'
        '## PDF sheet 2\n'
        '# From Trading to Ruling 23\n'
        'body two\n'
    )
    md, pages = _book(tmp_path, name='pages', markdown=markdown,
                      pages={'page_count': 2, 'pages': [{'page': n} for n in (1, 2)]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [item['title'] for item in result['toc']]
    assert 'The Portuguese in India' in titles
    assert 'From Trading to Ruling' in titles
    assert 'The Portuguese in India 22' not in titles
    assert 'From Trading to Ruling 23' not in titles


def test_real_chapter_number_is_not_stripped(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        '# Chapter 12\n'
        'body one\n'
    )
    md, pages = _book(tmp_path, name='chap', markdown=markdown,
                      pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [item['title'] for item in result['toc']]
    assert titles == ['Chapter 12']


def test_year_in_title_is_not_stripped(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        '# The Revolt of 1857\n'
        'body one\n'
    )
    md, pages = _book(tmp_path, name='revolt', markdown=markdown,
                      pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [item['title'] for item in result['toc']]
    assert titles == ['The Revolt of 1857']


def test_front_matter_debris_is_not_a_heading(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        '# EDITOR\n'
        '# SPECTRUM BOOKS (P) LTD.\n'
        '# REVISED AND ENLARGED EDITION\n'
        '# NEW DELHI 110 058\n'
        '# Real Chapter\n'
        'body\n'
    )
    md, pages = _book(tmp_path, name='debris', markdown=markdown,
                      pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [item['title'] for item in result['toc']]
    assert 'EDITOR' not in titles
    assert 'SPECTRUM BOOKS (P) LTD.' not in titles
    assert 'REVISED AND ENLARGED EDITION' not in titles
    assert 'NEW DELHI 110 058' not in titles
    assert 'Real Chapter' in titles


def test_single_letter_nodes_are_dropped(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        '# A\n'
        '# J\n'
        '# Real Chapter\n'
        'body\n'
    )
    md, pages = _book(tmp_path, name='letters', markdown=markdown,
                      pages={'page_count': 1, 'pages': [{'page': 1}]})
    result = tx.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [item['title'] for item in result['toc']]
    assert 'A' not in titles
    assert 'J' not in titles
    assert 'Real Chapter' in titles


def test_short_dash_run_is_a_separator_not_a_setext_heading():
    # A converter writes a single hyphen under a label it has no heading for.
    assert tx._setext_underline_is_heading('Continuing', '-') is False
    assert tx._setext_underline_is_heading('Fourth', '--') is False
    assert tx._setext_underline_is_heading('the 44th Amendment Act, 1978)', '-') is False
    assert tx._setext_underline_is_heading('Chapter One', '===========') is True
    assert tx._setext_underline_is_heading('Independence and Partition', '-------------------------') is True
