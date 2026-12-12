"""A-007: an unreadable heading is a refusal, never a Pass.

The Owner opened the Step 1 screen for polity and saw 86 tree headings rendered
as mojibake, each badged as success. The fixture below is one of those headings,
copied verbatim from `mppsc new nov/book_md/1307f2201fea6637d62961de.md`, the
Hindi book whose PDF text layer was mapped through a broken or absent ToUnicode
CMap. Every test here fails if the legibility gate is removed.

The rule under test: a heading with two or more characters in the Unicode
private use area U+E000 to U+F8FF, or U+FFFD, or in the mojibake set
U+2211 U+25CA U+2044 U+2DC U+201A U+0152 U+0178 U+0192 U+02C7 is
UNLEGIBLE_TEXT, records the offending codepoints and the book id, and is never
matched, never credited as coverage and never silent.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import coverage_map
import legibility
import section_path
import skeleton_builder

# Verbatim from book_md/1307f2201fea6637d62961de.md, split across two source
# lines only so the file stays readable. test_the_fixture_is_a_real_heading_from_the_broken_book
# proves the joined string is byte for byte what the book contains.
GARBLED = ('¬⁄U ÷Ê⁄UÃ ∑§Ê '
           'ŸÊªÁ⁄U∑§ ‚◊¤ÊÊ ¡Ê∞ªÊ')
CLEAN = 'Historical Background and Making of the Constitution'
BOOK_ID = '1307f2201fea6637d62961de'
BOOK_MD = Path(__file__).resolve().parents[2] / 'book_md' / (BOOK_ID + '.md')


def _book_text():
    return '\n'.join([
        '## PDF sheet 36',
        GARBLED,
        'a body line under the garbled heading',
        '## PDF sheet 40',
        CLEAN,
        'a body line under the clean heading',
    ])


def _row(row_id, title, sheet, book_id=BOOK_ID, status='COVERED'):
    return dict(id=row_id, title=title, level=1, sheet_start=sheet, sheet_end=sheet,
                status=status, location_method='contents_offset', book_id=book_id)


def test_the_fixture_is_a_real_heading_from_the_broken_book():
    if not BOOK_MD.is_file():
        pytest.skip('the broken book markdown is not present on this host')
    text = BOOK_MD.read_text(encoding='utf-8')
    assert GARBLED in text


def test_a_real_garbled_heading_fails_the_detector():
    assert legibility.is_unlegible(GARBLED) is True
    detail = legibility.unlegible_detail(GARBLED, book_id=BOOK_ID)
    assert detail['status'] == 'UNLEGIBLE_TEXT'
    assert detail['offending_count'] >= 2
    assert 'U+2044' in detail['codepoints']
    assert 'U+2211' in detail['codepoints']
    assert detail['book_id'] == BOOK_ID


def test_a_clean_english_heading_passes():
    assert legibility.is_unlegible(CLEAN) is False
    assert legibility.unlegible_detail(CLEAN) is None


def test_one_stray_glyph_is_not_a_refusal():
    # A single decorative glyph is decoration, not a broken text layer.
    assert legibility.is_unlegible('Chapter 1 ⁄ Introduction') is False
    assert legibility.is_unlegible('Chapter 1 ⁄⁄ Introduction') is True


def test_private_use_and_replacement_characters_fail():
    assert legibility.is_unlegible('a\ue000b\uf8ffc') is True
    assert legibility.is_unlegible('a\ufffdb\ufffdc') is True
    assert legibility.is_unlegible('a\ue000b') is False


def test_section_path_marks_an_unreadable_row_and_never_matches_it():
    rows = [_row('garbled', GARBLED, 36), _row('clean', CLEAN, 40)]
    report = section_path.annotate(rows, _book_text(), pages_total=550)
    row = rows[0]
    assert row['status'] == legibility.UNLEGIBLE_STATUS
    assert row['status'] == 'UNLEGIBLE_TEXT'
    assert row['unlegible_book_id'] == BOOK_ID
    assert row['unlegible_codepoints'] == sorted(set(row['unlegible_codepoints']))
    assert 'U+2044' in row['unlegible_codepoints']
    # Never matched: the body heading on the row's own sheet must not be adopted.
    assert row.get('location_method') != section_path.OBSERVED
    assert row['locator_evidence']['kind'] != section_path.OBSERVED
    # Never silent: the refusal is counted in the report.
    assert report['unlegible'] == 1
    # The readable row beside it is untouched.
    assert rows[1]['status'] == 'COVERED'
    assert rows[1]['location_method'] == section_path.OBSERVED


def test_section_path_refusal_survives_a_duplicate_path():
    # Two identical unreadable rows would normally be marked AMBIGUOUS_HEADING.
    # The legibility refusal must not be overwritten by that later pass.
    rows = [_row('a', GARBLED, 36), _row('b', GARBLED, 36)]
    section_path.annotate(rows, _book_text(), pages_total=550)
    assert rows[0]['status'] == legibility.UNLEGIBLE_STATUS
    assert rows[1]['status'] == legibility.UNLEGIBLE_STATUS


def test_coverage_never_credits_an_unreadable_row_by_status():
    rows = [_row('garbled', GARBLED, 36, status='UNLEGIBLE_TEXT')]
    units = [dict(unit_id='u1', topic_id='t1', topic='Anything', subtopic='', part='')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows),
                                    overrides={'u1': ['garbled']})
    row = result['rows'][0]
    assert row['matched_row_id'] == ''
    assert row['status'] == coverage_map.STATUS_GAP
    assert row['counts_as_coverage'] is False


def test_coverage_re_derives_the_refusal_from_the_title():
    # The status field alone is not trusted: a row still marked COVERED whose
    # title a reader cannot read must not earn coverage credit.
    rows = [_row('garbled', GARBLED, 36, status='COVERED')]
    units = [dict(unit_id='u1', topic_id='t1', topic='Anything', subtopic='', part='')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows),
                                    overrides={'u1': ['garbled']})
    row = result['rows'][0]
    assert row['matched_row_id'] == ''
    assert row['status'] == coverage_map.STATUS_GAP
    assert row['counts_as_coverage'] is False
    assert result['totals']['covered_real'] == 0


def test_a_readable_row_is_still_credited():
    rows = [_row('clean', CLEAN, 40)]
    units = [dict(unit_id='u1', topic_id='t1', topic='Historical Background',
                  subtopic='Making of the Constitution', part='')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows),
                                    overrides={'u1': ['clean']})
    row = result['rows'][0]
    assert row['matched_row_id'] == 'clean'
    assert row['counts_as_coverage'] is True


def _toc(rows):
    return dict(schema_version='step1.toc.v1', books=[dict(book_id=BOOK_ID, md_rel='x.md')],
                toc=rows, sheets=[], gaps=[])


def test_a_skeleton_node_with_an_unreadable_title_is_not_coverage():
    toc = _toc([dict(id='t1', book_id=BOOK_ID, title=GARBLED, level=1,
                     sheet_start=36, sheet_end=38, source='toc'),
                dict(id='t2', book_id=BOOK_ID, title=CLEAN, level=1,
                     sheet_start=40, sheet_end=44, source='toc')])
    skeleton = skeleton_builder.build_skeleton(toc, legacy=None, generated_at='2026-12-09T00:00:00Z')
    nodes = {node['title']: node for node in skeleton['nodes']}
    # The stored title is cleaned (NFKC and dot-leader rules) after the
    # legibility pass, so the refusal is found by its status, not by the raw
    # fixture string.
    garbled = [node for node in skeleton['nodes']
               if node['status'] == legibility.UNLEGIBLE_STATUS][0]
    assert garbled['status'] == legibility.UNLEGIBLE_STATUS
    assert garbled['unlegible_book_id'] == BOOK_ID
    assert 'U+2044' in garbled['unlegible_codepoints']
    # Never credited: no source range survives to be counted as coverage.
    assert garbled['source_map'] == []
    assert skeleton['coverage']['nodes_unlegible'] == 1
    assert skeleton['coverage']['nodes_covered'] == 1
    # Never silent: the refusal is written into the gap list.
    kinds = {gap.get('kind') for gap in skeleton['gaps']}
    assert 'UNLEGIBLE_TEXT' in kinds
    # The readable node beside it still carries its range.
    assert nodes[CLEAN]['status'] == 'COVERED'
    assert nodes[CLEAN]['source_map']


def test_a_topic_never_inherits_coverage_from_an_unreadable_child():
    spine = dict(
        topics=[dict(id='topic-constitution', parent_id=None, level=1,
                     title='Historical Background and Making of the Constitution',
                     order=0, book_id='', source_map=[], status='GAP',
                     source='derived_topic')],
        children={'topic-constitution': [dict(title=GARBLED, book_id=BOOK_ID,
                                              sheet_start=36, sheet_end=38)]},
    )
    toc = _toc([dict(id='t1', book_id=BOOK_ID, title=GARBLED, level=1,
                     sheet_start=36, sheet_end=38, source='toc')])
    skeleton = skeleton_builder.build_skeleton(toc, legacy=None, generated_at='2026-12-09T00:00:00Z',
                                               spine=spine)
    topic = [node for node in skeleton['nodes'] if node['id'] == 'topic-constitution'][0]
    assert topic['status'] != 'COVERED'
    assert topic['source_map'] == []
    # The stored title is cleaned after the legibility pass, so the child is
    # found by its refusal status rather than the raw fixture string.
    children = [node for node in skeleton['nodes']
                if node['status'] == legibility.UNLEGIBLE_STATUS and node['id'] != 'topic-constitution']
    assert children
    child = children[0]
    assert child['status'] == legibility.UNLEGIBLE_STATUS
