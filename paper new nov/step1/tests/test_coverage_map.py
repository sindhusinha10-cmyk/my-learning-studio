"""Step 1 coverage map: a unit is covered only by a row with real evidence."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import coverage_map as coverage

DASHES = (chr(8211), chr(8212))


def toc_row(row_id, title, book='book-a', start=2, end=5, source_map=None):
    if source_map is None:
        source_map = [dict(book_id=book, sheet_start=start, sheet_end=end)]
    return dict(id=row_id, title=title, source_map=source_map)


def unit(unit_id, topic, subtopic='', topic_id='t-1'):
    return dict(unit_id=unit_id, topic_id=topic_id, topic=topic, subtopic=subtopic)


def segment(seg_id, seg_title, children, provenance='REAL', note=''):
    return dict(id=seg_id, title=seg_title, source_map=[], children=list(children),
                provenance=provenance, fiction_note=note)


def by_unit(result):
    return {row['unit_id']: row for row in result['rows']}


@pytest.fixture
def polity_syllabus_meta(monkeypatch):
    """State the syllabus metadata this record reports, and put the module back.

    `map_units` reads a module-level `last_syllabus_meta` that only
    `collect_units` ever fills in. A test that calls `map_units` directly
    therefore reports whatever the previous caller happened to leave behind,
    which is why this test failed when it ran alone and could leak its own
    state into the tests after it. The fixture names the metadata explicitly,
    taken from the real polity tree rather than from ambient module state, and
    monkeypatch restores the module to the value it held before the test.
    """
    import syllabus
    meta = coverage.syllabus_meta(syllabus.load_syllabus('polity'))
    monkeypatch.setattr(coverage, 'last_syllabus_meta', meta)
    return meta


def test_two_shared_tokens_with_evidence_cover_a_unit(polity_syllabus_meta):
    units = [unit('t-1-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies', start=12, end=30)]
    result = coverage.map_units(units, rows, subject='polity',
                                syllabus_file='step1/syllabus/polity.json')
    row = result['rows'][0]
    assert row['status'] == coverage.STATUS_COVERED
    assert row['provenance'] == coverage.PROVENANCE_REAL
    assert row['counts_as_coverage'] is True
    assert row['evidence'] == [dict(book_id='book-a', sheet_start=12, sheet_end=30)]
    assert result['syllabus']['file'] == 'step1/syllabus/polity.json'
    assert result['syllabus']['units'] == 1
    # The record names the tree the percentage is a percentage of, and its status,
    # so a reader cannot mistake it for the official exam syllabus.
    assert result['syllabus']['status'] == 'DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION'
    assert result['syllabus']['title']


def test_one_shared_token_is_partial():
    units = [unit('t-1-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Rights of Minorities')]
    row = coverage.map_units(units, rows)['rows'][0]
    assert row['status'] == coverage.STATUS_PARTIAL
    assert row['provenance'] == coverage.PROVENANCE_REAL
    assert row['evidence'] == [dict(book_id='book-a', sheet_start=2, sheet_end=5)]
    assert row['counts_as_coverage'] is False


def test_no_shared_token_is_a_gap_without_evidence_or_coverage():
    units = [unit('t-1-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Directive Principles of State Policy')]
    row = coverage.map_units(units, rows)['rows'][0]
    assert row['status'] == coverage.STATUS_GAP
    assert row['provenance'] == coverage.PROVENANCE_NONE
    assert row['evidence'] == []
    assert row['story_segment'] == '' and row['story_title'] == ''
    assert row['counts_as_coverage'] is False


def test_row_without_a_source_map_never_evidences_a_unit():
    # The second row names the unit exactly, but a row with no locator cannot
    # stand behind the claim, so the unit keeps the weaker evidenced row instead.
    units = [unit('t-1-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Rights of Minorities'),
            toc_row('r-2', 'Fundamental Rights and Remedies', source_map=[])]
    row = coverage.map_units(units, rows)['rows'][0]
    assert row['status'] == coverage.STATUS_PARTIAL
    assert row['evidence'] == [dict(book_id='book-a', sheet_start=2, sheet_end=5)]
    assert all(item.get('book_id') == 'book-a' for item in row['evidence'])


def test_a_locator_free_row_leaves_an_otherwise_matching_unit_a_gap():
    units = [unit('t-1-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Fundamental Rights', source_map=[])]
    row = coverage.map_units(units, rows)['rows'][0]
    assert row['status'] == coverage.STATUS_GAP
    assert row['evidence'] == []
    assert row['counts_as_coverage'] is False


def test_override_forces_partial_when_the_row_shares_no_token():
    # The score finds nothing, so the unit is a gap until someone places it. The
    # override forces at least PARTIAL, never COVERED, without a shared token.
    units = [unit('t-6-s1', 'Citizenship', 'Modes of Acquisition')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies'),
            toc_row('r-2', 'Union Executive', start=40, end=52)]
    plain = coverage.map_units(units, rows)['rows'][0]
    assert plain['status'] == coverage.STATUS_GAP
    placed = coverage.map_units(units, rows, overrides={'t-6-s1': ['r-2']})['rows'][0]
    assert placed['status'] == coverage.STATUS_PARTIAL
    assert placed['evidence'] == [dict(book_id='book-a', sheet_start=40, sheet_end=52)]
    assert placed['counts_as_coverage'] is False
    assert coverage.last_unplaced_overrides == []


def test_override_reaches_covered_when_the_row_shares_a_token():
    units = [unit('t-6-s1', 'Citizenship', 'Modes of Acquisition')]
    rows = [toc_row('r-1', 'Union Executive'),
            toc_row('r-3', 'Citizenship at Commencement', start=7, end=9)]
    row = coverage.map_units(units, rows, overrides={'t-6-s1': ['r-3']})['rows'][0]
    assert row['status'] == coverage.STATUS_COVERED
    assert row['evidence'] == [dict(book_id='book-a', sheet_start=7, sheet_end=9)]
    assert row['counts_as_coverage'] is True


def test_override_may_name_a_lowercase_title_substring():
    units = [unit('t-6-s1', 'Citizenship', 'Modes of Acquisition')]
    rows = [toc_row('r-1', 'Fundamental Rights'), toc_row('r-2', 'Union Executive')]
    row = coverage.map_units(units, rows, overrides={'t-6-s1': ['union exec']})['rows'][0]
    assert row['status'] == coverage.STATUS_PARTIAL
    assert row['evidence'] == [dict(book_id='book-a', sheet_start=2, sheet_end=5)]


def test_unmatched_override_is_recorded_and_leaves_the_unit_a_gap():
    units = [unit('t-8-s1', 'Elections', 'Electoral Roll'),
             unit('t-8-s2', 'Citizenship', 'Modes of Acquisition')]
    rows = [toc_row('r-1', 'Fundamental Rights'),
            toc_row('r-4', 'Citizenship Studies', source_map=[])]
    overrides = {'t-8-s1': ['no-such-row-id'], 't-8-s2': ['r-4']}
    result = coverage.map_units(units, rows, overrides=overrides)
    rows_by_unit = by_unit(result)
    for unit_id in ('t-8-s1', 't-8-s2'):
        assert rows_by_unit[unit_id]['status'] == coverage.STATUS_GAP
        assert rows_by_unit[unit_id]['evidence'] == []
        assert rows_by_unit[unit_id]['counts_as_coverage'] is False
    assert coverage.last_unplaced_overrides == ['t-8-s1', 't-8-s2']


@pytest.mark.parametrize('row_title', ['Rights of Minorities',
                                       'Directive Principles of State Policy'])
def test_counts_as_coverage_is_never_true_for_partial_or_gap(row_title):
    units = [unit('t-1-s1', 'Fundamental Rights', 'Right to Equality')]
    row = coverage.map_units(units, [toc_row('r-1', row_title)])['rows'][0]
    assert row['status'] in (coverage.STATUS_PARTIAL, coverage.STATUS_GAP)
    assert row['counts_as_coverage'] is False


def test_story_segment_comes_from_the_segment_that_owns_the_row():
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies')]
    segments = [segment('seg-3', 'Earlier Segment', []),
                segment('seg-4', 'Rights in Practice', ['r-1']),
                segment('seg-5', 'Later Segment', ['r-1'])]
    row = coverage.map_units(units, rows, segments=segments)['rows'][0]
    assert row['story_segment'] == 'seg-4'
    assert row['story_title'] == 'Rights in Practice'
    assert row['status'] == coverage.STATUS_COVERED


def test_normalise_toc_rows_fills_bounds_and_refuses_incomplete_ones():
    # The extracted rows carry book_id and sheet bounds instead of a source_map
    # list, so the caller converts them once. An incomplete range stays empty.
    rows = [dict(id='r-1', title='Fundamental Rights', book_id='book-b',
                 sheet_start=40, sheet_end=52),
            dict(id='r-2', title='Preamble', book_id='book-b', sheet_start=52, sheet_end=40),
            dict(id='r-3', title='Duties', book_id='book-b', sheet_start=None, sheet_end=9),
            dict(id='r-4', title='Union', book_id='book-b',
                 source_map=[dict(book_id='book-c', sheet_start=1, sheet_end=2)])]
    prepared = coverage.normalise_toc_rows(rows)
    assert [row['id'] for row in prepared] == ['r-1', 'r-2', 'r-3', 'r-4']
    assert prepared[0]['source_map'] == [dict(book_id='book-b', sheet_start=40, sheet_end=52)]
    assert prepared[1]['source_map'] == [] and prepared[2]['source_map'] == []
    assert prepared[3]['source_map'] == [dict(book_id='book-c', sheet_start=1, sheet_end=2)]
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality')]
    row = coverage.map_units(units, prepared)['rows'][0]
    assert row['status'] == coverage.STATUS_COVERED
    assert row['evidence'] == [dict(book_id='book-b', sheet_start=40, sheet_end=52)]
    assert 'source_map' not in rows[0]


def test_totals_arithmetic_and_percentage_rounding():
    rows = [dict(status=coverage.STATUS_COVERED, counts_as_coverage=True),
            dict(status=coverage.STATUS_COVERED, counts_as_coverage=True),
            dict(status=coverage.STATUS_PARTIAL, counts_as_coverage=False),
            dict(status=coverage.STATUS_GAP, counts_as_coverage=False)]
    segments = [segment('seg-1', 'One', [], provenance='REAL'),
                segment('seg-2', 'Two', [], provenance='FICTIONAL'),
                segment('seg-3', 'Three', [], provenance='MIXED')]
    totals = coverage.compute_totals(rows, segments)
    assert totals == dict(units=4, covered_real=2, partial=1, gap=1,
                          topic_coverage_pct=50.0, fiction_segments=1, segments=3,
                          part_conflict_units=0, part_unchecked_units=0,
                          link_scope_refused=0, link_locator_missing=0,
                          text_checked_units=0, text_unavailable_units=0,
                          word_complete_units=0, word_absent_units=0)
    one_of_seven = [dict(status=coverage.STATUS_GAP, counts_as_coverage=False)] * 6
    one_of_seven.append(dict(status=coverage.STATUS_COVERED, counts_as_coverage=True))
    assert coverage.compute_totals(one_of_seven)['topic_coverage_pct'] == 14.3
    two_of_three = [dict(status=coverage.STATUS_COVERED, counts_as_coverage=True)] * 2
    two_of_three.append(dict(status=coverage.STATUS_GAP, counts_as_coverage=False))
    assert coverage.compute_totals(two_of_three)['topic_coverage_pct'] == 66.7


def test_totals_of_an_empty_map_are_zero_and_never_divide_by_zero():
    totals = coverage.compute_totals([], None)
    assert totals == dict(units=0, covered_real=0, partial=0, gap=0,
                          topic_coverage_pct=0.0, fiction_segments=0, segments=0,
                          part_conflict_units=0, part_unchecked_units=0,
                          link_scope_refused=0, link_locator_missing=0,
                          text_checked_units=0, text_unavailable_units=0,
                          word_complete_units=0, word_absent_units=0)


def test_a_covered_row_reports_which_words_matched_and_that_the_text_was_not_read():
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality', 't-4')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies')]
    result = coverage.map_units(units, rows)
    link = result['rows'][0]['link']
    assert link['locator'] == coverage.LINK_LOCATOR_PRESENT
    assert link['scope'] == coverage.LINK_SCOPE_SATISFIED
    assert set(link['shared_tokens']) == {'fundamental', 'rights'}
    assert 'equality' not in link['shared_tokens']
    assert link['text_checked'] == coverage.TEXT_NOT_MEASURED
    assert link['fully_covered'] == coverage.TEXT_NOT_MEASURED
    assert link['tokens_total'] == len(coverage.unit_tokens(units[0]))


def test_a_gap_row_reports_no_locator_and_no_words():
    units = [unit('t-9-s1', 'Madhya Pradesh Polity', 'Formation of the State', 't-9')]
    rows = [toc_row('r-1', 'Development of Education')]
    result = coverage.map_units(units, rows)
    link = result['rows'][0]['link']
    assert link['locator'] == coverage.LINK_LOCATOR_MISSING
    assert link['scope'] == coverage.LINK_SCOPE_NONE
    assert link['shared_count'] == 0
    assert result['totals']['link_locator_missing'] == 1


def test_an_override_outside_the_unit_scope_is_reported_as_refused():
    units = [unit('t-9-s1', 'Madhya Pradesh Economy', 'Agriculture in the State', 't-9')]
    rows = [toc_row('r-1', 'Agriculture and Rural Development'),
            toc_row('r-2', 'Madhya Pradesh Agriculture and Rural Development')]
    result = coverage.map_units(units, rows, overrides={'t-9-s1': ['r-1']})
    link = result['rows'][0]['link']
    assert link['scope'] == coverage.LINK_SCOPE_REFUSED
    assert link['locator'] == coverage.LINK_LOCATOR_PRESENT
    assert result['totals']['link_scope_refused'] == 1


def test_the_link_section_names_the_shared_words_of_a_partial_row():
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality', 't-4')]
    rows = [toc_row('r-1', 'Rights')]
    result = coverage.map_units(units, rows)
    text = coverage._render_markdown(result, [])
    assert '## Link quality' in text
    assert 'linked text NOT_MEASURED' in text
    assert 'How sound the link is' in text


def test_write_coverage_writes_both_files_with_matching_table_rows(tmp_path):
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality', 't-4'),
             unit('t-5-s1', 'Judicial Review', 'Remedies in Public Law', 't-5')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies')]
    segments = [segment('seg-4', 'Rights in Practice', ['r-1'])]
    result = coverage.map_units(units, rows, segments=segments, subject='polity',
                                syllabus_file='step1/syllabus/polity.json')
    json_path, md_path = coverage.write_coverage(tmp_path, result)
    assert json_path == tmp_path / 'coverage.json'
    assert md_path == tmp_path / 'coverage.md'
    assert json.loads(json_path.read_text(encoding='utf-8')) == result
    assert list(result) == ['schema', 'subject', 'syllabus', 'rows', 'totals', 'generated_at']
    assert result['totals']['units'] == 2
    assert result['totals']['covered_real'] == 1
    assert result['totals']['partial'] == 1

    text = md_path.read_text(encoding='utf-8')
    assert text.startswith('# Step 1 syllabus coverage: polity')
    assert '| Topic | Subtopic | Segment | Status | Matched chapter | Evidence | Provenance |' in text
    assert '| Fundamental Rights | Right to Equality | seg-4 | COVERED | Fundamental Rights and Remedies | book-a 2-5 | REAL |' in text
    assert ('| Judicial Review | Remedies in Public Law | seg-4 | PARTIAL '
            '| Fundamental Rights and Remedies | book-a 2-5 | REAL |' in text)
    assert 'units: 2' in text
    assert 'covered_real: 1' in text
    assert 'partial: 1' in text
    assert 'gap: 0' in text
    assert 'topic_coverage_pct: 50.0' in text
    assert 'covered units rest on 1 distinct chapter(s) from 1 distinct book(s)' in text


def test_write_coverage_lists_fictional_segments(tmp_path):
    units = [unit('t-9-s1', 'Directive Principles', 'State Policy and Welfare'),
             unit('t-9-s2', 'Emergency Provisions', 'National Emergency')]
    segments = [segment('seg-9', 'Directive Principles of State Policy in Practice', [],
                        provenance='FICTIONAL',
                        note='Invented classroom walkthrough, not evidence.'),
                segment('seg-10', 'Emergency Provisions and the States', [],
                        provenance='MIXED', note='Half real, half reconstruction.')]
    result = coverage.map_units(units, [], segments=segments, subject='polity')
    rows_by_unit = by_unit(result)
    assert rows_by_unit['t-9-s1']['status'] == coverage.STATUS_GAP
    assert rows_by_unit['t-9-s1']['provenance'] == coverage.PROVENANCE_FICTIONAL
    assert rows_by_unit['t-9-s1']['story_segment'] == 'seg-9'
    assert rows_by_unit['t-9-s1']['counts_as_coverage'] is False
    assert result['totals']['fiction_segments'] == 1
    assert result['totals']['covered_real'] == 0
    assert result['totals']['topic_coverage_pct'] == 0.0

    _json_path, md_path = coverage.write_coverage(tmp_path, result)
    text = md_path.read_text(encoding='utf-8')
    assert '## Fictional segments' in text
    assert '- seg-9: Invented classroom walkthrough, not evidence.' in text
    assert '- seg-10: Half real, half reconstruction.' in text


def test_fiction_section_says_none_when_every_segment_is_real(tmp_path):
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies')]
    segments = [segment('seg-4', 'Rights in Practice', ['r-1'])]
    result = coverage.map_units(units, rows, segments=segments, subject='polity')
    _json_path, md_path = coverage.write_coverage(tmp_path, result)
    text = md_path.read_text(encoding='utf-8')
    assert '## Fictional segments' in text
    assert 'None.' in text


def test_outputs_contain_no_en_or_em_dash(tmp_path):
    units = [unit('t-4-s1', 'Fundamental Rights' + chr(8211), 'Right to Equality'),
             unit('t-9-s1', 'Directive Principles', 'State Policy')]
    rows = [toc_row('r-1', 'Fundamental Rights' + chr(8212) + ' and Remedies')]
    segments = [segment('seg-9', 'Directive Principles of State Policy', [],
                        provenance='FICTIONAL', note='Invented' + chr(8212) + 'scene.')]
    result = coverage.map_units(units, [dict(row) for row in rows], segments=segments,
                                subject='polity')
    json_path, md_path = coverage.write_coverage(tmp_path, result)
    for path in (json_path, md_path):
        text = path.read_text(encoding='utf-8')
        for dash in DASHES:
            assert dash not in text
    assert chr(8211) not in json.dumps(result)


def test_mapping_is_deterministic(tmp_path):
    units = [unit('t-4-s1', 'Fundamental Rights', 'Right to Equality'),
             unit('t-4-s2', 'Fundamental Rights', 'Right to Constitutional Remedies'),
             unit('t-8-s1', 'Elections', 'Electoral Roll')]
    rows = [toc_row('r-1', 'Fundamental Rights and Remedies'),
            toc_row('r-2', 'Rights of Minorities')]
    segments = [segment('seg-4', 'Rights in Practice', ['r-1', 'r-2'])]
    first = coverage.map_units([dict(u) for u in units], [dict(r) for r in rows],
                               segments=[dict(s) for s in segments], subject='polity',
                               syllabus_file='step1/syllabus/polity.json')
    second = coverage.map_units([dict(u) for u in units], [dict(r) for r in rows],
                                segments=[dict(s) for s in segments], subject='polity',
                                syllabus_file='step1/syllabus/polity.json')
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)
    first_paths = coverage.write_coverage(tmp_path / 'one', first)
    second_paths = coverage.write_coverage(tmp_path / 'two', second)
    for left, right in zip(first_paths, second_paths):
        assert left.read_text(encoding='utf-8') == right.read_text(encoding='utf-8')


def test_scoped_unit_is_not_covered_by_a_row_from_another_scope():
    # The library holds no Madhya Pradesh book. An all India chapter that shares
    # one word must not cover an MP scoped unit; the scope rule in topic_spine
    # keeps the unit a visible gap.
    units = [unit('t-21-s1', 'Madhya Pradesh Economy and Development', 'Industrial growth')]
    rows = [toc_row('r-1', 'Development of Education')]
    row = coverage.map_units(units, rows, subject='modern-history')['rows'][0]
    assert row['status'] == coverage.STATUS_GAP
    assert row['evidence'] == []
    assert row['counts_as_coverage'] is False
