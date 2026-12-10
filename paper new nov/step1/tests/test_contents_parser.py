"""Tests for the guarded printed contents parser.

Every fixture below is synthetic text written for this file. No real book, no
network and no model call is used. Each assertion is about the shape of the
parse, and every asserted title is copied from the fixture, so no invented
heading can pass.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import contents_parser as cp
from step1 import front_matter as fm
from step1 import toc_extractor as te

FIXED = '2026-01-01T00:00:00Z'


def _rows(text):
    return text.splitlines()


def test_wrapped_entry_joins_into_one_title():
    lines = _rows(
        'Contents\n'
        'The Portuguese in India 22\n'
        'The Quest for and Discovery of a 22\n'
        'Sea Route to India\n'
        'From Trading to Ruling 23\n'
    )
    entries = cp.parse_entry_lines(lines)
    titles = [entry['title'] for entry in entries]
    assert 'Contents' not in titles
    assert 'Sea Route to India' not in titles
    joined = [entry for entry in entries
              if entry['title'] == 'The Quest for and Discovery of a Sea Route to India']
    assert len(joined) == 1
    assert joined[0]['printed_page'] == 22
    assert [entry['printed_page'] for entry in entries if entry['title'].startswith('From')] == [23]


def test_colon_glued_page_is_split_from_the_title():
    entries = cp.parse_entry_lines(['Company:1'])
    assert len(entries) == 1
    assert entries[0]['title'] == 'Company'
    assert entries[0]['printed_page'] == 1


def test_glued_long_digit_run_is_ambiguous_and_never_guessed():
    split = cp.split_entry_line('1857102')
    assert split['printed_page'] is None
    assert split['split_ambiguous'] is True
    glued = cp.split_entry_line('The Cold War1857102')
    assert glued['printed_page'] is None
    assert glued['split_ambiguous'] is True
    assert glued['title'] == 'The Cold War1857102'
    entries = cp.parse_entry_lines(['The Cold War1857102'])
    assert entries[0]['printed_page'] is None
    assert entries[0]['split_ambiguous'] is True


def test_chapter_number_and_page_on_one_line():
    entries = cp.parse_entry_lines(['Chapter 2 13'])
    assert entries[0]['title'] == 'Chapter 2'
    assert entries[0]['printed_page'] == 13


def test_unit_marker_resets_the_monotonic_guard():
    lines = _rows(
        'UNIT 1\n'
        'Chapter 1\n'
        'Early Trade 5\n'
        'Late Trade 9\n'
        'UNIT 2\n'
        'Chapter 2\n'
        'New Beginning 3\n'
        'Fresh Start 7\n'
    )
    entries = cp.parse_entry_lines(lines)
    pages = [entry['printed_page'] for entry in entries if entry['printed_page'] is not None]
    assert pages == [5, 9, 3, 7]
    titles = [entry['title'] for entry in entries]
    assert 'Chapter 1: Early Trade' in titles
    assert 'Chapter 2: New Beginning' in titles
    # A UNIT line is a division label, not a heading: it never becomes a node
    # and never prefixes a title. It numbers the rows it opens instead.
    assert not [title for title in titles if title.upper().startswith('UNIT')]
    assert [entry['unit'] for entry in entries] == [1, 1, 2, 2]
    # Chapters are level 1; a finer section under a chapter is level 3.
    levels = {entry['title']: entry['level'] for entry in entries}
    assert levels['Chapter 1: Early Trade'] == 1
    assert levels['Late Trade'] == 3
    assert levels['Chapter 2: New Beginning'] == 1
    assert levels['Fresh Start'] == 3


def test_all_caps_chapter_and_sentence_case_sections_get_the_contract_levels():
    lines = _rows(
        'Contents\n'
        'SOURCES AND APPROACHES 1\n'
        'Sources for Modern India 1\n'
        'Archival Materials 2\n'
        'Chapter 2 13\n'
        'Colonial Approach 14\n'
    )
    entries = cp.parse_entry_lines(lines)
    rows = {entry['title']: entry for entry in entries}
    # The unnumbered all caps row is the printed name of the division that
    # 'Chapter 2' belongs to, so the whole list is not flat: it is division
    # context, never a node.
    assert 'SOURCES AND APPROACHES' not in rows
    assert rows['Sources for Modern India']['level'] == 1
    assert rows['Chapter 2']['level'] == 1
    assert rows['Colonial Approach']['level'] == 3


def test_all_caps_title_stays_a_chapter_when_the_list_numbers_nothing():
    lines = _rows(
        'Contents\n'
        'SOURCES AND APPROACHES 1\n'
        'Sources for Modern India 1\n'
        'Archival Materials 2\n'
    )
    entries = cp.parse_entry_lines(lines)
    rows = {entry['title']: entry for entry in entries}
    # With no numbered chapter beside it, the all caps row is the chapter
    # itself and keeps level 1.
    assert rows['SOURCES AND APPROACHES']['level'] == 1
    assert rows['Sources for Modern India']['level'] == 3
    assert rows['Archival Materials']['level'] == 3


def test_numbered_contents_list_keeps_chapters_at_level_one():
    lines = _rows(
        'CONTENTS\n'
        '1. India Under the East India Company:1\n'
        '2. Lord Cornwallis (1786-1793)15\n'
        '3. The Marquess of Wellesley (1798-1805)24\n'
        '4. Lord Hastings (1813-1823)37\n'
        '5. Lord William Bentinck (1828-1835)46\n'
    )
    entries = cp.parse_entry_lines(lines)
    assert [entry['level'] for entry in entries] == [1, 1, 1, 1, 1]
    assert [entry['printed_page'] for entry in entries] == [1, 15, 24, 37, 46]
    # The printed page after a closing bracket is its own field, never part of
    # the title.
    assert entries[1]['title'] == '2. Lord Cornwallis (1786-1793)'


def test_a_page_that_steps_backwards_inside_a_unit_is_dropped():
    lines = _rows(
        'Chapter 1\n'
        'First Section 40\n'
        'Second Section 12\n'
        'Third Section 44\n'
    )
    entries = cp.parse_entry_lines(lines)
    assert [entry['title'] for entry in entries] == ['Chapter 1: First Section', 'Third Section']


def test_stray_part_line_never_becomes_an_entry():
    lines = _rows(
        'Early Trade 5\n'
        'part 2\n'
        'Late Trade 9\n'
    )
    entries = cp.parse_entry_lines(lines)
    assert [entry['title'] for entry in entries] == ['Early Trade', 'Late Trade']


def test_out_of_range_number_stays_in_the_title():
    entries = cp.parse_entry_lines(['The Revolt of 1857 167'])
    assert entries[0]['title'] == 'The Revolt of 1857'
    assert entries[0]['printed_page'] == 167


def test_repeated_contents_header_and_roman_folio_are_not_entries():
    lines = _rows(
        'Contents\n'
        '(v)\n'
        '(vi)\n'
        'Summary 12\n'
    )
    entries = cp.parse_entry_lines(lines)
    assert [entry['title'] for entry in entries] == ['Summary']


def test_ocr_addition_block_is_excluded():
    text = (
        '# Book\n'
        '<!-- source:abc sheet:1 -->\n'
        '## PDF sheet 1\n'
        'Contents\n'
        'Summary 12\n'
        'Radical Repeat Title 99\n'
        '### OCR additions (possible repeats; reading order needs review)\n'
        '### Garbage Heading From Ocr 44\n'
        '### Another Repeated Heading 55\n'
        '<!-- source:abc sheet:2 -->\n'
        '## PDF sheet 2\n'
        'body\n'
    )
    cleaned, line_map = cp.strip_ocr_blocks(text)
    assert 'Garbage Heading From Ocr' not in cleaned
    assert 'Radical Repeat Title' in cleaned
    assert len(line_map) == len(cleaned.splitlines())
    # The cleaned text keeps the sheet marker that closed the block, and the
    # line map still points at the original line of every kept line.
    assert '## PDF sheet 2' in cleaned
    kept_lines = cleaned.splitlines()
    assert line_map[kept_lines.index('## PDF sheet 2')] == text.splitlines().index('## PDF sheet 2') + 1


def _spectrum_style_text():
    return (
        '# Book Title\n'
        '\n'
        '<!-- source:abc sheet:1 -->\n'
        '## PDF sheet 1\n'
        'A Brief History\n'
        'of Modern India\n'
        'by\n'
        'Rajiv Ahir\n'
        'I.P.S.\n'
        'With contributions from\n'
        'R. Vidya\n'
        'Editor\n'
        'Kalpana Rajaram\n'
        'Revised and Enlarged Edition\n'
        '2019\n'
        'SPECTRUM BOOKS (P) LTD.\n'
        'A1 291, First Floor, Janakpuri,\n'
        'New Delhi 110 058\n'
        'July 2019\n'
        '\n'
        '<!-- source:abc sheet:2 -->\n'
        '## PDF sheet 2\n'
        '(v)\n'
        'Contents\n'
        'UNIT 1\n'
        'SOURCES AND APPROACHES 1\n'
        'Chapter 1\n'
        'Sources for Modern India 1\n'
        'Archival Materials 2\n'
        'Summary 12\n'
        'Chapter 2 13\n'
        'Major Approaches to Modern India 13\n'
        'Colonial Approach 14\n'
        '\n'
        '<!-- source:abc sheet:3 -->\n'
        '## PDF sheet 3\n'
        'Sources for Modern India\n'
        'Archival Materials\n'
        '\n'
        '<!-- source:abc sheet:4 -->\n'
        '## PDF sheet 4\n'
        'Major Approaches to Modern India\n'
        'Colonial Approach\n'
    )


def test_front_matter_strings_never_become_titles():
    text = _spectrum_style_text()
    pages = fm.page_texts(text)
    result = cp.extract_contents(text, pages)
    titles = [item['title'] for item in result['items']]
    assert titles, 'the printed contents list must be read'
    for junk in ('Rajiv Ahir', 'R. Vidya', 'SPECTRUM BOOKS (P) LTD.', 'New Delhi 110 058',
                 'July 2019', 'Editor', 'Revised and Enlarged Edition', 'A', 'J', '(v)',
                 'Contents'):
        assert junk not in titles
    assert 'Kalpana Rajaram' not in titles
    assert result['method'] == 'printed_contents'


def test_printed_page_is_stored_in_its_own_field_and_sheet_by_offset():
    text = (
        '# Book\n'
        '<!-- source:abc sheet:1 -->\n'
        '## PDF sheet 1\n'
        'Contents\n'
        'Early Trade 21\n'
        'Middle Trade 22\n'
        'Late Trade 23\n'
        'Dawn Trade 24\n'
        'Dusk Trade 25\n'
        '\n'
        '<!-- source:abc sheet:11 -->\n'
        '## PDF sheet 11\n'
        'Early Trade\n'
        'body\n'
        '<!-- source:abc sheet:12 -->\n'
        '## PDF sheet 12\n'
        'Middle Trade\n'
        'body\n'
        '<!-- source:abc sheet:13 -->\n'
        '## PDF sheet 13\n'
        'Late Trade\n'
        'body\n'
        '<!-- source:abc sheet:14 -->\n'
        '## PDF sheet 14\n'
        'Dawn Trade\n'
        'body\n'
        '<!-- source:abc sheet:15 -->\n'
        '## PDF sheet 15\n'
        'Dusk Trade\n'
        'body\n'
    )
    pages = fm.page_texts(text)
    result = cp.extract_contents(text, pages)
    rows = {item['title']: item for item in result['items']}
    assert set(rows) == {'Early Trade', 'Middle Trade', 'Late Trade', 'Dawn Trade', 'Dusk Trade'}
    assert rows['Early Trade']['printed_label'] == 21
    assert rows['Middle Trade']['printed_label'] == 22
    assert rows['Early Trade']['sheet_start'] == 11
    assert rows['Dusk Trade']['sheet_start'] == 15
    # A-004: a page this entry's own title was observed on outranks the offset
    # derived from the unit's printed pages. Early Trade is seen on sheet 11, so
    # it reports the observed sheet and not the computed one.
    assert rows['Early Trade']['location_method'] == 'body_text_match'
    # A printed page number never leaks into the title.
    for title in rows:
        assert not title.endswith(('21', '22', '23', '24', '25'))


def test_unanchored_row_keeps_printed_label_and_no_sheet():
    text = (
        '# Book\n'
        '<!-- source:abc sheet:1 -->\n'
        '## PDF sheet 1\n'
        'Contents\n'
        'Early Trade 21\n'
        'Written In A Lost Font 400\n'
        'Late Trade 23\n'
        'Dawn Trade 24\n'
        'Dusk Trade 25\n'
        '\n'
        '<!-- source:abc sheet:2 -->\n'
        '## PDF sheet 2\n'
        'Early Trade\n'
        'body\n'
        '<!-- source:abc sheet:3 -->\n'
        '## PDF sheet 3\n'
        'Late Trade\n'
        'body\n'
        '<!-- source:abc sheet:4 -->\n'
        '## PDF sheet 4\n'
        'Dawn Trade\n'
        'body\n'
        '<!-- source:abc sheet:5 -->\n'
        '## PDF sheet 5\n'
        'Dusk Trade\n'
        'body\n'
    )
    pages = fm.page_texts(text)
    result = cp.extract_contents(text, pages)
    rows = {item['title']: item for item in result['items']}
    lost = rows['Written In A Lost Font']
    assert lost['printed_label'] == 400
    assert lost['sheet_start'] is None
    assert lost['location_method'] == 'unlocated'


def test_book_without_a_contents_list_falls_back(tmp_path):
    markdown = (
        '## PDF sheet 1\n'
        'A body sentence about something else entirely.\n'
        '## PDF sheet 2\n'
        'Another body sentence with no list at all.\n'
    )
    pages = fm.page_texts(markdown)
    result = cp.extract_contents(markdown, pages)
    assert result['items'] == []
    assert result['method'] == 'none'
    md = tmp_path / 'book.md'
    md.write_text(markdown, encoding='utf-8')
    ledger = tmp_path / 'pages.json'
    ledger.write_text('{"page_count": 2, "pages": [{"page": 1}, {"page": 2}]}', encoding='utf-8')
    toc = te.extract_book(md, ledger, 'b1', 'Book', generated_at=FIXED)
    assert toc['books'][0]['toc_origin'] != 'printed_contents'
    assert toc['toc'], 'the fallback must still produce rows'


def _plated_contents_text():
    """A chapter plate that opens with two blank lines before its label.

    This is the Vision shape: the extracted page starts with blank lines, then
    the repeated banner and folio, then the printed 'Contents' label, then a
    numbered list whose titles carry dotted leaders and printed page numbers.
    Every title and page below is written for this fixture only.
    """
    return (
        '## PDF sheet 2\n'
        '\n'
        '\n'
        'Contents\n'
        '1. Decline of the Mughals .... 3\n'
        '2. Rise of the Marathas .... 12\n'
        '3. The Later Mughals .... 21\n'
        '4. Regional Powers .... 30\n'
        '5. Trade and Towns .... 44\n'
        '## PDF sheet 3\n'
        'body text\n'
    )


def test_leading_blank_lines_do_not_hide_the_contents_label():
    text = _plated_contents_text()
    pages = fm.page_texts(text)
    # The raw window of six lines would end on 'Rise of the Marathas', so the
    # label and the hint both have to be read from the first non-empty lines.
    assert cp._page_rows(pages, 2)[:2] == ['', '']
    assert cp._has_hint(pages, 2) is True
    assert cp._has_contents_label(pages, 2) is True
    regions = cp.contents_regions(pages)
    assert len(regions) == 1
    assert regions[0]['start_page'] == 2
    result = cp.extract_contents(text, pages)
    assert result['method'] == 'printed_contents'
    rows = {item['title']: item for item in result['items']}
    assert set(rows) == {'1. Decline of the Mughals', '2. Rise of the Marathas',
                         '3. The Later Mughals', '4. Regional Powers',
                         '5. Trade and Towns'}
    assert [rows[title]['printed_label'] for title in (
        '1. Decline of the Mughals', '2. Rise of the Marathas',
        '3. The Later Mughals', '4. Regional Powers', '5. Trade and Towns')] == [3, 12, 21, 30, 44]


def _vision_plated_text():
    """Two chapter plates in the shape Vision_2021_Modern_History prints.

    Each plate opens with blank lines, a city banner, the address row, a
    'Student notes' line, an unnumbered all caps theme title, the standalone
    'Contents' label and then the numbered entries. Every title and page below
    is written for this fixture only.
    """
    return (
        '## PDF sheet 2\n'
        '\n'
        '\n'
        'DELHI JAIPUR PUNE HYDERABAD AHMEDABAD LUCKNOW\n'
        '1 www.visionias.in # 8468022022 Vision IAS\n'
        'Student Notes:\n'
        'INDIA IN 18TH CENTURY\n'
        'Contents\n'
        '1. Decline of the Mughals .... 3\n'
        "1.1. Aurangzeb's Responsibility .... 3\n"
        '1.2. Weak successors of Aurangzeb .... 4\n'
        '2. Rise of the Marathas .... 12\n'
        '2.1. Shivaji and the Maratha Administration .... 14\n'
        '## PDF sheet 3\n'
        'body text of the first chapter\n'
        '## PDF sheet 4\n'
        '\n'
        '\n'
        'DELHI JAIPUR PUNE HYDERABAD AHMEDABAD LUCKNOW\n'
        '17 www.visionias.in # 8468022022 Vision IAS\n'
        'Student Notes:\n'
        'INDIAN RENAISSANCE AND REFORM MOVEMENT\n'
        'Contents\n'
        '1. Background of the Reform Movement .... 18\n'
        '1.1. Causes of Reform .... 18\n'
        '1.2. Social Reform .... 20\n'
        '2. Religious Reform .... 26\n'
        '2.1. Brahmo Samaj .... 27\n'
        '## PDF sheet 5\n'
        'body text of the second chapter\n'
    )


def test_plate_furniture_never_prefixes_a_title_and_levels_follow_the_numbering():
    text = _vision_plated_text()
    pages = fm.page_texts(text)
    result = cp.extract_contents(text, pages)
    assert result['method'] == 'printed_contents'
    titles = [item['title'] for item in result['items']]
    rows = {item['title']: item for item in result['items']}
    assert titles, 'both plates must be read'
    # The banner, the address row, the 'Student notes' line and the unnumbered
    # theme title are plate heading furniture, never the wrapped first line of
    # the entry printed under the Contents label.
    for title in titles:
        assert 'DELHI' not in title
        assert 'Student Notes' not in title
        assert 'visionias' not in title.lower()
        assert not title.startswith('INDIA IN 18TH CENTURY')
        assert not title.startswith('INDIAN RENAISSANCE')
    assert 'INDIA IN 18TH CENTURY' not in titles
    assert 'INDIAN RENAISSANCE AND REFORM MOVEMENT' not in titles
    # The printed numbering decides the level even though the unnumbered theme
    # title was discarded: one number is a chapter, two or three parts is a
    # section under it.
    assert rows['1. Decline of the Mughals']['level'] == 1
    assert rows["1.1. Aurangzeb's Responsibility"]['level'] == 3
    assert rows['1.2. Weak successors of Aurangzeb']['level'] == 3
    assert rows['2. Rise of the Marathas']['level'] == 1
    assert rows['2.1. Shivaji and the Maratha Administration']['level'] == 3
    assert rows['1. Background of the Reform Movement']['level'] == 1
    assert rows['1.1. Causes of Reform']['level'] == 3
    assert rows['1.2. Social Reform']['level'] == 3
    assert rows['2. Religious Reform']['level'] == 1
    assert rows['2.1. Brahmo Samaj']['level'] == 3
    # Every row carries the page the typesetter printed beside it.
    assert set(titles) == {
        '1. Decline of the Mughals', "1.1. Aurangzeb's Responsibility",
        '1.2. Weak successors of Aurangzeb', '2. Rise of the Marathas',
        '2.1. Shivaji and the Maratha Administration',
        '1. Background of the Reform Movement', '1.1. Causes of Reform',
        '1.2. Social Reform', '2. Religious Reform', '2.1. Brahmo Samaj',
    }
    for item in result['items']:
        assert item['printed_label'] is not None
    assert rows['1. Decline of the Mughals']['printed_label'] == 3
    assert rows['2.1. Shivaji and the Maratha Administration']['printed_label'] == 14
    assert rows['1. Background of the Reform Movement']['printed_label'] == 18
    assert rows['2.1. Brahmo Samaj']['printed_label'] == 27


def test_body_sentence_with_a_hint_word_does_not_open_a_region():
    text = (
        '## PDF sheet 1\n'
        '\n'
        '\n'
        'The following topics are discussed in this chapter.\n'
        'z First unnumbered idea\n'
        'z Second unnumbered idea\n'
        'z Third unnumbered idea\n'
        'z Fourth unnumbered idea\n'
        'z Fifth unnumbered idea\n'
        'z Sixth unnumbered idea\n'
        '## PDF sheet 2\n'
        'body text\n'
    )
    pages = fm.page_texts(text)
    # The hint word is present and the blank-line skip reaches it, but a
    # sentence is not a label on its own line and unnumbered bullets are not
    # printed entries, so no region opens.
    assert cp._has_hint(pages, 1) is True
    assert cp._has_contents_label(pages, 1) is False
    assert cp.contents_regions(pages) == []
    result = cp.extract_contents(text, pages)
    assert result['items'] == []
    assert result['method'] == 'none'


def test_leading_blank_lines_do_not_change_the_entry_profile():
    numbered = (
        '\n'
        '\n'
        'Contents\n'
        '1. Decline of the Mughals .... 3\n'
        '2. Rise of the Marathas .... 12\n'
        '3. The Later Mughals .... 21\n'
    )
    same_without_blanks = '\n'.join(numbered.splitlines()[2:]) + '\n'
    with_blanks = fm.page_texts('## PDF sheet 1\n' + numbered)
    without_blanks = fm.page_texts('## PDF sheet 1\n' + same_without_blanks)
    assert cp._page_profile(with_blanks, 1) == cp._page_profile(without_blanks, 1) == (3, 0)
