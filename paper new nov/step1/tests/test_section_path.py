"""A-004: section paths, observed headings and ambiguous headings.

The TOC used to name a title and a sheet only. These tests pin the three rules of
the repair: every row carries a readable path, a heading seen in the book outranks
a number computed from the contents list, and a heading the path cannot separate
refuses coverage credit.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import coverage_map
import section_path


def _row(row_id, title, level, sheet, status='COVERED'):
    return dict(id=row_id, title=title, level=level, sheet_start=sheet, sheet_end=sheet,
                status=status, location_method='contents_offset', book_id='book-a')


def _book_text():
    return '\n'.join([
        '# A book',
        '## PDF sheet 40',
        'Contents',
        '7. All India Judicial Service (AIJS) 39',
        '7.1. Historical background 40',
        '## PDF sheet 39',
        '7. All India Judicial Service (AIJS)',
        'body about the judicial service',
        '## PDF sheet 40',
        '7.1. Historical background',
        'body about the proposal',
    ])


def test_every_row_carries_a_readable_section_path():
    rows = [_row('a', '7. All India Judicial Service (AIJS)', 1, 39),
            _row('b', '7.1. Historical background', 3, 40)]
    section_path.annotate(rows, _book_text(), pages_total=41)
    # A row with no parent heading is its own chapter; its part stays empty
    # because the book printed no parent heading above it.
    assert rows[0]['part_title'] == ''
    assert rows[0]['chapter_title'] == '7. All India Judicial Service (AIJS)'
    assert rows[0]['section_path'] == '7. All India Judicial Service (AIJS)'
    assert rows[1]['part_title'] == '7. All India Judicial Service (AIJS)'
    assert rows[1]['chapter_title'] == '7. All India Judicial Service (AIJS)'
    assert rows[1]['section_path'] == ('7. All India Judicial Service (AIJS)'
                                       ' > 7.1. Historical background')


def test_observed_body_heading_outranks_a_computed_offset():
    # The contents list puts this section on sheet 38; the book itself prints the
    # heading on sheet 40, and only that observed sheet may be used.
    rows = [_row('b', '7.1. Historical background', 1, 38)]
    report = section_path.annotate(rows, _book_text(), pages_total=41)
    assert rows[0]['sheet_start'] == 40
    assert rows[0]['location_method'] == section_path.OBSERVED
    assert rows[0]['locator_evidence']['line'] == 10
    assert rows[0]['locator_evidence']['previous_sheet'] == 38
    assert report['adopted'] == 1


def test_a_heading_far_from_the_computed_sheet_never_moves_the_row():
    # A body line can name a heading anywhere, so a sighting outside the window
    # is recorded and the computed sheet is kept.
    rows = [_row('b', '7.1. Historical background', 1, 12)]
    report = section_path.annotate(rows, _book_text(), pages_total=41)
    assert rows[0]['sheet_start'] == 12
    assert rows[0]['location_method'] == 'contents_offset'
    assert rows[0]['locator_evidence']['kind'] == 'heading_seen_elsewhere'
    assert rows[0]['locator_evidence']['seen_sheet'] == 40
    assert report['elsewhere'] == 1
    # The computed sheet was never confirmed, so the row refuses coverage credit.
    assert rows[0]['status'] == section_path.UNCONFIRMED
    assert report['unconfirmed'] == 1


def test_a_row_seen_on_its_own_sheet_keeps_that_sheet():
    rows = [_row('a', '7. All India Judicial Service (AIJS)', 1, 39)]
    section_path.annotate(rows, _book_text(), pages_total=41)
    assert rows[0]['sheet_start'] == 39
    assert rows[0]['locator_evidence']['kind'] == section_path.OBSERVED
    assert rows[0]['locator_evidence']['heading_text'] == '7. All India Judicial Service (AIJS)'


def test_a_heading_the_path_cannot_separate_is_marked_ambiguous():
    text = '\n'.join([
        '## PDF sheet 5',
        '1. Introduction',
        'first introduction',
        '## PDF sheet 9',
        '1. Introduction',
        'second introduction',
    ])
    # The row's own sheet is 1, and the title is printed on sheets 5 and 9, so
    # nothing tells the two apart.
    rows = [_row('a', '1. Introduction', 1, 1)]
    report = section_path.annotate(rows, text, pages_total=10)
    assert rows[0]['status'] == section_path.AMBIGUOUS
    assert report['ambiguous'] == 1


def test_a_row_without_any_observation_keeps_the_computed_location():
    rows = [_row('a', 'A chapter the book never prints as a line', 1, 12)]
    section_path.annotate(rows, _book_text(), pages_total=41)
    assert rows[0]['sheet_start'] == 12
    assert rows[0]['location_method'] == 'contents_offset'
    assert rows[0]['locator_evidence']['sheet'] == 12
    assert 'line' not in rows[0]['locator_evidence']


def test_an_unconfirmed_locator_is_never_credited_as_coverage():
    rows = [dict(id='far', title='Historical Background', level=1, sheet_start=12,
                 sheet_end=12, status=section_path.UNCONFIRMED)]
    units = [dict(unit_id='u1', topic_id='t1', topic='Historical Background',
                  subtopic='', part='')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows))
    row = result['rows'][0]
    assert row['matched_row_id'] == ''
    assert row['status'] == coverage_map.STATUS_GAP
    assert row['counts_as_coverage'] is False


def test_an_override_cannot_credit_an_ambiguous_row():
    rows = [dict(id='amb', title='Historical Background', level=1, sheet_start=5,
                 sheet_end=5, status=section_path.AMBIGUOUS)]
    units = [dict(unit_id='u1', topic_id='t1', topic='Historical Background',
                  subtopic='', part='')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows),
                                    overrides={'u1': ['amb']})
    row = result['rows'][0]
    # An override is a human placement, not a licence to skip the refusal rule.
    assert row['status'] == coverage_map.STATUS_GAP
    assert row['counts_as_coverage'] is False


def test_a_draft_tree_may_not_refuse_a_unit_by_the_part_rule():
    rows = [dict(id='r1', title='Fundamental Rights and Duties', level=1, sheet_start=8,
                 sheet_end=12, status='COVERED', part_title='Union Executive')]
    units = [dict(unit_id='u1', topic_id='t1', topic='Fundamental Rights', subtopic='',
                  part='Foundations of the Constitution')]
    coverage_map.last_syllabus_meta = dict(
        status='DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION', title='draft tree')
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows),
                                    part_rule=True)
    row = result['rows'][0]
    # A draft status informs layout only. It must not refuse a unit.
    assert row['status'] == coverage_map.STATUS_COVERED
    assert row['part_conflict'] is False
    assert row['part_check'] == 'RULE_OFF'
    assert row['counts_as_coverage'] is True


def test_the_part_rule_does_not_borrow_the_chapter_title_as_a_part():
    coverage_map.last_syllabus_meta = dict(status='CONFIRMED', title='confirmed tree')
    rows = [dict(id='r1', title='Fundamental Rights and Duties', level=1, sheet_start=8,
                 sheet_end=12, status='COVERED', part_title='',
                 chapter_title='Fundamental Rights and Duties')]
    units = [dict(unit_id='u1', topic_id='t1', topic='Fundamental Rights', subtopic='',
                  part='Foundations of the Constitution')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows))
    row = result['rows'][0]
    assert row['status'] == coverage_map.STATUS_COVERED
    assert row['part_conflict'] is False
    # The check did not run, and it says so rather than passing silently.
    assert row['part_check'] == coverage_map.PART_NO_ROW_PART
    assert result['totals']['part_unchecked_units'] == 1


def test_an_ambiguous_row_is_never_credited_as_coverage():
    rows = [
        dict(id='amb', title='Historical Background', level=1, sheet_start=5, sheet_end=5,
             status=section_path.AMBIGUOUS, part_title='Part One'),
        dict(id='ok', title='Historical Background and the Assembly', level=1,
             sheet_start=20, sheet_end=24, status='COVERED'),
    ]
    units = [dict(unit_id='u1', topic_id='t1', topic='Historical Background',
                  subtopic='', part='')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows))
    row = result['rows'][0]
    assert row['matched_row_id'] == 'ok'
    assert result['totals']['covered_real'] == 1


def test_a_contradicted_syllabus_part_does_not_count_as_covered():
    coverage_map.last_syllabus_meta = dict(status='CONFIRMED', title='confirmed tree')
    rows = [dict(id='r1', title='Fundamental Rights and Duties', level=1, sheet_start=8,
                 sheet_end=12, status='COVERED', part_title='Union Executive')]
    units = [dict(unit_id='u1', topic_id='t1', topic='Fundamental Rights', subtopic='',
                  part='Foundations of the Constitution')]
    result = coverage_map.map_units(units, coverage_map.normalise_toc_rows(rows))
    row = result['rows'][0]
    assert row['status'] == coverage_map.STATUS_PARTIAL
    assert row['part_conflict'] is True
    assert row['counts_as_coverage'] is False
