"""Front matter readers: printed contents, title location, edition evidence."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import front_matter as fm


def _pages(**kwargs):
    return {int(key[1:]): value for key, value in kwargs.items()}


CONTENTS_PAGE = (
    'sr .no lessons\n'
    '1. The Decline of Mughals\n'
    '2. Indian states and society in 18th century\n'
    '3. European penetration and British conquest\n'
    '4. Structure of government 1757-1857\n'
    '5. The revolt of 1857\n'
)


def test_page_texts_normalises_crlf():
    text = '## PDF sheet 1\r\nbody one\r\n## PDF sheet 2\r\nbody two\r\n'
    pages = fm.page_texts(text)
    assert sorted(pages) == [1, 2]
    assert 'body two' in pages[2]


def test_printed_contents_needs_a_run_and_reads_titles():
    pages = _pages(p1='cover page\n', p2=CONTENTS_PAGE, p3='chapter body\n',
                   p4='The Decline of Mughals\nlong body\n', p5='The revolt of 1857\n')
    entries, used = fm.printed_toc_entries(pages)
    assert used == [2]
    assert [row['title'] for row in entries][:2] == ['The Decline of Mughals',
                                                     'Indian states and society in 18th century']
    assert all(row['level'] == 1 for row in entries)


def test_numbered_question_list_is_not_a_contents_page():
    questions = ''.join(str(n) + '. What caused the revolt?\n' for n in range(1, 9))
    pages = _pages(p1='quiz\n', p2=questions)
    entries, used = fm.printed_toc_entries(pages)
    assert entries == []
    assert used == []


def test_locate_title_finds_the_body_page_and_reports_absence():
    pages = _pages(p1=CONTENTS_PAGE, p2='intro\n', p3='notes\n',
                   p4='The revolt of 1857 opened here\n')
    sheet, score = fm.locate_title('The revolt of 1857', pages, after_page=1)
    assert sheet == 4
    assert score >= 0.6
    missing, missing_score = fm.locate_title('A chapter that never appears', pages, after_page=1)
    assert missing is None
    assert missing_score == 0.0


def test_edition_evidence_reads_a_title_page():
    pages = _pages(p1='Modern India\nRevised Edition 2019\nPublished by Example Press\n')
    found = fm.edition_evidence(pages)
    assert found['status'] == 'OBSERVED'
    assert found['year'] == '2019'
    assert 'Revised Edition' in found['edition']
    assert found['sheet'] == 1


def test_edition_evidence_is_absent_when_the_text_has_none():
    pages = _pages(p1='plain notes without a title page\n')
    found = fm.edition_evidence(pages)
    assert found['status'] == 'ABSENT_IN_TEXT'
    assert found['edition'] is None
    assert found['year'] is None


def test_page_headings_anchor_to_the_page_and_skip_running_headers():
    pages = _pages(
        p1='Modern History Notes\nbody\n',
        p2='Gandhi Irwin Pact\nbody two\n',
        p3='Modern History Notes\nbody three\n',
        p4='Salt Satyagraha\nbody four\n',
        p5='Modern History Notes\nbody five\n',
        p6='A long sentence that keeps going and ends with a full stop.\nbody six\n',
    )
    entries, count = fm.page_heading_entries(pages)
    titles = [row['title'] for row in entries]
    assert 'Gandhi Irwin Pact' in titles
    assert 'Salt Satyagraha' in titles
    assert 'A long sentence that keeps going and ends with a full stop.' not in titles
    assert all(row['location_method'] == 'page_first_line' for row in entries)
    assert count == len(entries) == 2
    assert [row['sheet_start'] for row in entries] == [2, 4]


def test_page_headings_need_more_than_one_entry():
    pages = _pages(p1='Only One Heading\nbody\n', p2='12345\nbody\n')
    entries, count = fm.page_heading_entries(pages)
    assert entries == []
    assert count == 1


def test_no_forbidden_dashes_in_module_output():
    pages = _pages(p1=CONTENTS_PAGE, p2='The revolt of 1857\n')
    entries, _used = fm.printed_toc_entries(pages)
    text = str(entries) + str(fm.edition_evidence(pages))
    assert chr(8211) not in text
    assert chr(8212) not in text
