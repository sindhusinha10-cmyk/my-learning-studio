"""Regression: books whose pages are delimited by '<!-- page N -->' comments and
whose chapters open with a 'Contents' plate plus dotted numbered section lines.

One discovered Vision IAS volume used this exact shape. The extractor matched
only the '## PDF sheet N' and '## Page N' dialects, so the page map was empty,
the wrapper heading survived filtering, and the whole 245-page book contributed
a single GAP row. None of these tests read the real file; every fixture below
is synthetic but keeps the line shapes, and every asserted title is copied from
the fixture text, so no invented heading can pass.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import front_matter as fm
from step1 import toc_extractor as te

FIXTURE = """# Big_Book_Title_unlocked

<!-- page 1 -->
FRONT COVER OF THE BOOK
a publisher note without structure
<!-- page 2 -->
DELHI              PUNE              LUCKNOW
2                               www.bigpub.in                             (c)BigPub
Student Notes:
INDIA UNDER THE BRITISH RAJ
Contents
1. Decline of Provincial Powers .................................. 4
1.1. Court Factions and Factions .................................. 4
2. Early Uprisings in the Province .................................. 5
2.1. Peasant Uprisings .................................. 5
3. Religious Reform Movements .................................. 6
<!-- page 3 -->
DELHI              PUNE              LUCKNOW
3                               www.bigpub.in                             (c)BigPub
Student Notes:
1. Decline of Provincial Powers
The provinces fell one after the other after 1757.
<!-- page 4 -->
DELHI              PUNE              LUCKNOW
4                               www.bigpub.in                             (c)BigPub
Student Notes:
1.1. Court Factions and Factions
Every court had its rivals.
<!-- page 5 -->
DELHI              PUNE              LUCKNOW
5                               www.bigpub.in                             (c)BigPub
Student Notes:
2. Early Uprisings in the Province
Uprisings started before 1857.
<!-- page 6 -->
DELHI              PUNE              LUCKNOW
6                               www.bigpub.in                             (c)BigPub
Student Notes:
THE AGE OF CONSENT AND REFORM
Contents
1. Social Legislation
Bills were debated at length.
2. Pressure from organised sections
Petitions arrived in bulk.
<!-- page 7 -->
DELHI              PUNE              LUCKNOW
7                               www.bigpub.in                             (c)BigPub
Student Notes:
1. Social Legislation
The first act was debated for years.
2. Pressure from organised sections
Organised petitions followed.
<!-- page 8 -->
DELHI              PUNE              LUCKNOW
8                               www.bigpub.in                             (c)BigPub
Student Notes:
THE PRESS AND PUBLIC OPINION
Contents
1. Newspapers and editors
The editors wrote weekly.
2. Public Meetings and Petitions
Meetings filled the halls.
<!-- page 9 -->
DELHI              PUNE              LUCKNOW
9                               www.bigpub.in                             (c)BigPub
Student Notes:
1. Newspapers and editors
The press grew quickly.
2. Public Meetings and Petitions
The meetings grew too.
<!-- page 10 -->
DELHI              PUNE              LUCKNOW
10                               www.bigpub.in                             (c)BigPub
Student Notes:
END OF THE VOLUME
"""


def _extract(tmp_path):
    md = tmp_path / 'bigbook.md'
    md.write_text(FIXTURE, encoding='utf-8')
    pages = tmp_path / 'missing' / 'pages.json'
    return te.extract_book(md, pages, 'bigbook', 'Big_Book_Title')


def test_page_texts_reads_the_comment_dialect():
    pages = fm.page_texts(FIXTURE)
    assert sorted(pages) == list(range(1, 11))
    assert 'Court Factions' in pages[4]


def test_numbered_runs_accept_dotted_section_numbers():
    run = fm._numbered_run(FIXTURE.splitlines())
    titles = [row['title'] for row in run]
    assert 'Decline of Provincial Powers' in titles
    assert 'Court Factions and Factions' in titles
    assert len(run) >= 3


def test_comments_yield_chapter_and_section_headings(tmp_path):
    result = _extract(tmp_path)
    book = result['books'][0]
    assert book['toc_origin'] == 'contents_block'
    assert book['headings_found'] >= 6
    assert book['nodes_located'] == book['headings_found']
    assert not book['blockers'] or book['blockers'] == ['pages.json is missing']
    titles = [row['title'] for row in result['toc']]
    # Chapter plates and numbered sections are taken with their real pages.
    assert 'INDIA UNDER THE BRITISH RAJ' in titles
    assert 'THE AGE OF CONSENT AND REFORM' in titles
    assert 'THE PRESS AND PUBLIC OPINION' in titles
    rows = {row['title']: row for row in result['toc']}
    assert rows['Decline of Provincial Powers']['sheet_start'] == 3
    assert rows['Decline of Provincial Powers']['status'] == 'COVERED'
    assert rows['Early Uprisings in the Province']['sheet_start'] == 5
    assert rows['Court Factions and Factions']['sheet_start'] == 4
    assert rows['Social Legislation']['sheet_start'] == 7
    # Dotted numbers sit one level below the plate chapter headings.
    assert rows['INDIA UNDER THE BRITISH RAJ']['level'] == 1
    assert rows['Decline of Provincial Powers']['level'] == 2
    assert rows['Court Factions and Factions']['level'] == 3
    # Nothing is invented: every emitted title occurs verbatim in the file,
    # and the running banner never becomes a heading.
    for row in result['toc']:
        assert row['title'] in FIXTURE
        assert 'www.bigpub.in' not in row['title']
        assert not row['title'].startswith('DELHI')
    # The unmarked wrapper that only repeats the file title is dropped.
    assert all('Big_Book_Title_unlocked' not in row['title'] for row in result['toc'])
    assert all('Big_Book_Title' not in row['title'] for row in result['toc'])


def test_page_ranges_stay_inside_observed_pages(tmp_path):
    result = _extract(tmp_path)
    sheets = {row['sheet_start'] for row in result['toc']}
    assert 10 not in sheets  # END OF THE VOLUME is prose, not a heading
    for row in result['toc']:
        assert row['status'] == 'COVERED'
        assert 1 <= row['sheet_start'] <= 9
        assert row['sheet_start'] <= row['sheet_end'] <= 10


def test_comment_markers_are_not_reported_as_heading_less(tmp_path):
    result = _extract(tmp_path)
    details = ' | '.join(result['books'][0]['blockers'])
    assert 'no inline PDF sheet markers' not in details
