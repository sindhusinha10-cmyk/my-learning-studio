"""Owner direction 2026-12-10: an English TOC carries no mojibake and no leaders.

The polity TOC was still showing 148 headings left in a legacy Devanagari font
('¬⁄U ÷Ê⁄UÃ ∑§Ê ŸÊªÁ⁄U∑§ ‚◊¤ÊÊ ¡Ê∞ªÊ') and 57 headings that kept the printed dot
leader ('9. MISCELLANEOUS __________________'). The leader also broke
deduplication, because 'Trade ____' and 'Trade' compared as two topics.

The books being built are English, so nothing here converts KrutiDev. A heading
in that font signature is refused as unreadable text and never admitted to the
TOC, and a trailing underscore or dot leader is removed before a title is
normalised, stored or compared. Every test below fails if either rule is removed.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import legibility  # noqa: E402
import skeleton_builder  # noqa: E402
import toc_extractor  # noqa: E402
import topic_dedup  # noqa: E402
import validator_guard  # noqa: E402

FIXED = '2026-01-01T00:00:00Z'

# Verbatim from runtime/step1/polity/toc.json before this change.
LEGACY_FONT_TITLES = (
    '¬⁄U ÷Ê⁄UÃ ∑§Ê ŸÊªÁ⁄U∑§ ‚◊¤ÊÊ ¡Ê∞ªÊ',
    '•¬ÁˇÊÃ Ÿ „UÙ,',
    'vvz. (v) ÿÁŒ',
    'ÁŸL§h Á∑§ÿÊ ¡ÊŸÊ ¬˝ÊÁœ∑Î§Ã Ÿ„UË¥ ∑§⁄‘UªË ¡’ Ã∑§ Á∑§',
)

# Verbatim from the same file after the change.
LEADER_TITLES = {
    '9. MISCELLANEOUS __________________': '9. MISCELLANEOUS',
    '9.1. Gambling ________________________': '9.1. Gambling',
    'LABOUR REFORMS____________________': 'LABOUR REFORMS',
    'Classes _______________________________': 'Classes',
    '1.3. Basic Structure _____________________': '1.3. Basic Structure',
    'Trade .... 42': 'Trade',
}


def _book(tmp_path, name, markdown):
    folder = tmp_path / name
    folder.mkdir()
    md = folder / 'book.md'
    md.write_text(markdown, encoding='utf-8')
    pages = folder / 'pages.json'
    pages.write_text(json.dumps({'page_count': 2, 'pages': [{'page': 1}, {'page': 2}]}),
                     encoding='utf-8')
    return md, pages


# ------------------------------------------------------------------ mojibake

def test_every_legacy_font_title_is_unreadable():
    for title in LEGACY_FONT_TITLES:
        assert legibility.is_unlegible(title) is True, title


def test_the_legacy_font_signature_is_recorded():
    detail = legibility.unlegible_detail(LEGACY_FONT_TITLES[0], book_id='b1')
    assert detail['status'] == legibility.UNLEGIBLE_STATUS
    assert detail['offending_count'] >= 2
    assert detail['codepoints'] == sorted(set(detail['codepoints']))


def test_an_english_heading_with_one_accent_still_reads():
    # One accented letter is a real English heading, not a broken text layer.
    assert legibility.is_unlegible('Résumé Writing for the Interview') is False
    assert legibility.is_unlegible('Historical Background and Making of the Constitution') is False


# ---------------------------------------------------------------- dot leaders

def test_strip_dot_leader_removes_the_printed_leader():
    for stored, expected in LEADER_TITLES.items():
        assert topic_dedup.strip_dot_leader(stored) == expected


def test_a_long_leader_run_is_stripped_without_backtracking():
    # The polity book prints runs of 200 underscores. A grouped pattern
    # backtracked exponentially on this input and froze the whole rebuild.
    long_run = 'Classes ' + '_' * 200
    assert topic_dedup.strip_dot_leader(long_run) == 'Classes'
    assert topic_dedup.strip_dot_leader('Trade ' + '.' * 120 + ' 42') == 'Trade'


def test_strip_dot_leader_leaves_a_real_number_alone():
    assert topic_dedup.strip_dot_leader('Five Year Plans') == 'Five Year Plans'
    assert topic_dedup.strip_dot_leader('Targets for 2030') == 'Targets for 2030'
    assert topic_dedup.strip_dot_leader('1.1.1. Informal employment') == '1.1.1. Informal employment'


def test_deduplication_merges_a_leader_and_a_bare_title():
    rows = [dict(id='a', title='Trade ____', level=1, book_id='b1', part_title='',
                 sheet_start=4, sheet_end=6, status='COVERED'),
            dict(id='b', title='Trade', level=1, book_id='b1', part_title='',
                 sheet_start=4, sheet_end=6, status='COVERED')]
    merged, stats = topic_dedup.dedupe_rows(rows)
    assert stats['merged_rows'] == 1
    assert len(merged) == 1
    # The extractor stores the leader-free title; the comparison form is what
    # proves the two copies are one topic.
    assert topic_dedup.norm_title(merged[0]['title']) == topic_dedup.norm_title('Trade')


# ------------------------------------------------------------- stored titles

def test_the_toc_extractor_strips_the_leader(tmp_path):
    md, pages = _book(tmp_path, 'a',
                      '## PDF sheet 1\n'
                      '# 9. MISCELLANEOUS __________________\n'
                      '## PDF sheet 2\n'
                      '# Classes _______________________________\n')
    result = toc_extractor.extract_book(md, pages, 'b1', 'Book One', generated_at=FIXED)
    titles = [row['title'] for row in result['toc']]
    assert '9. MISCELLANEOUS' in titles
    assert 'Classes' in titles
    assert not [title for title in titles if topic_dedup.DOT_LEADER_RE.search(title)]


def test_the_skeleton_builder_strips_the_leader():
    assert skeleton_builder._clean('4. JUDICIARY _______________________') == '4. JUDICIARY'
    assert skeleton_builder._clean('An unled title') == 'An unled title'


def test_build_toc_refuses_a_legacy_font_heading(tmp_path):
    md, pages = _book(tmp_path, 'a',
                      '## PDF sheet 1\n'
                      '# ' + LEGACY_FONT_TITLES[0] + '\n'
                      'body under the garbled heading\n'
                      '## PDF sheet 2\n'
                      '# Indian Federalism\n'
                      'body under the clean heading\n')
    specs = [{'book_id': 'b1', 'title': 'Book One', 'md_path': str(md), 'pages_path': str(pages)}]
    toc = toc_extractor.build_toc(specs, generated_at=FIXED)
    assert [row['title'] for row in toc['toc']] == ['Indian Federalism']
    assert len(toc['refused']) == 1
    assert toc['refused'][0]['book_id'] == 'b1'
    assert toc['refused'][0]['offending_count'] >= 2
    assert 'title' not in toc['refused'][0]
    assert toc['books'][0]['refused_unreadable_headings'] == 1
    stored = json.dumps(toc, ensure_ascii=False)
    for title in LEGACY_FONT_TITLES:
        assert title not in stored


# ----------------------------------------------------------------- the gate

def test_title_hygiene_fails_on_a_legacy_font_row():
    row = validator_guard.title_hygiene_row([{'id': 'r1', 'title': LEGACY_FONT_TITLES[0]}], [])
    assert row['check'] == 'title_hygiene'
    assert row['ok'] is False
    assert '1 of 1' in row['detail']


def test_title_hygiene_fails_on_a_stored_dot_leader():
    row = validator_guard.title_hygiene_row([], [{'id': 'n1', 'title': '5. ELECTIONS _______'}])
    assert row['ok'] is False
    assert 'dot leader' in row['detail']


def test_title_hygiene_passes_clean_artifacts():
    rows = [{'id': 'r1', 'title': 'Indian Federalism'},
            {'id': 'r2', 'title': '9. MISCELLANEOUS'}]
    nodes = [{'id': 'n1', 'title': 'Rule of Law'}]
    row = validator_guard.title_hygiene_row(rows, nodes)
    assert row['ok'] is True
    assert '0 of 3' in row['detail']
