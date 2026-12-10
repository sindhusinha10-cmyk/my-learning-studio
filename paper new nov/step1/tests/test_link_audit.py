"""The link audit reads the linked sheets and reports word presence, nothing more."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import coverage_map
import link_audit


@pytest.fixture(autouse=True)
def _no_stale_book_text():
    link_audit.clear_cache()
    yield
    link_audit.clear_cache()


def row(topic='Fundamental Rights', subtopic='Right to Equality', book='book-a',
        start=2, end=3, evidence=True):
    units = [dict(unit_id='t-1-s1', topic_id='t-1', topic=topic, subtopic=subtopic)]
    toc_rows = [dict(id='r-1', title='Fundamental Rights and Equality',
                     source_map=[dict(book_id=book, sheet_start=start, sheet_end=end)]
                     if evidence else [])]
    result = coverage_map.map_units(units, toc_rows)
    return result['rows'][0]


def reader_for(pages):
    """pages: {book_id: {sheet: text}} as one markdown string per book."""
    def read(book_id):
        sheets = pages.get(book_id)
        if sheets is None:
            return None
        return '\n'.join('## PDF sheet %d\n%s' % (number, text)
                         for number, text in sorted(sheets.items()))
    return read


def test_a_range_that_holds_every_unit_word_is_reported_at_one_hundred_percent():
    target = row()
    read = reader_for({'book-a': {2: 'The right to equality before the law.',
                                  3: 'Equality is a fundamental right.'}})
    link = link_audit.audit_row(target, read)
    assert link['text_checked'] == coverage_map.TEXT_READ
    assert link['fully_covered'] == 'ALL_UNIT_WORDS_IN_LINKED_RANGE'
    assert link['text_match_pct'] == 100.0
    assert link['tokens_missing'] == []


def test_a_missing_unit_word_is_named_instead_of_a_percentage_alone():
    target = row(subtopic='Right to Equality')
    read = reader_for({'book-a': {2: 'Fundamental rights in the constitution.'}})
    link = link_audit.audit_row(target, read)
    assert link['fully_covered'] == 'SOME_UNIT_WORDS_MISSING'
    assert 'equality' in link['tokens_missing']
    assert 'equality' not in link['tokens_found']
    assert link['text_match_pct'] < 100.0


def test_a_book_with_no_markdown_is_reported_as_unreadable_not_as_no_match():
    target = row()
    link = link_audit.audit_row(target, lambda book_id: None)
    assert link['text_checked'] == coverage_map.TEXT_NO_MD_FILE
    assert link['fully_covered'] == coverage_map.TEXT_NOT_MEASURED
    assert link['text_match_pct'] is None
    assert link['tokens_found_count'] == 0


def test_a_range_outside_the_extracted_sheets_is_reported_as_no_sheets():
    target = row(start=90, end=95)
    read = reader_for({'book-a': {2: 'Fundamental right to equality.'}})
    link = link_audit.audit_row(target, read)
    assert link['text_checked'] == coverage_map.TEXT_NO_SHEETS
    assert link['fully_covered'] == coverage_map.TEXT_NOT_MEASURED


def test_a_row_without_a_locator_is_reported_as_having_nothing_to_read():
    target = row(evidence=False)
    assert target['link']['locator'] == coverage_map.LINK_LOCATOR_MISSING
    link = link_audit.audit_row(target, lambda book_id: '## PDF sheet 2\nanything')
    assert link['text_checked'] == coverage_map.TEXT_NO_LINK
    assert link['fully_covered'] == coverage_map.TEXT_NOT_MEASURED


def test_the_audit_refreshes_link_counters_and_leaves_the_percentage_alone():
    units = [dict(unit_id='t-1-s1', topic_id='t-1', topic='Fundamental Rights',
                  subtopic='Right to Equality'),
             dict(unit_id='t-2-s1', topic_id='t-2', topic='Directive Principles',
                  subtopic='Policy on Education')]
    toc_rows = [dict(id='r-1', title='Fundamental Rights and Equality',
                     source_map=[dict(book_id='book-a', sheet_start=2, sheet_end=3)]),
                dict(id='r-2', title='Directive Principles of Policy',
                     source_map=[dict(book_id='book-b', sheet_start=1, sheet_end=1)])]
    coverage = coverage_map.map_units(units, toc_rows)
    before = dict(coverage['totals'])
    read = reader_for({'book-a': {2: 'The right to equality.', 3: 'Equality before law.'},
                       'book-b': {1: 'Directive principles of state policy on education.'}})
    audited = link_audit.audit_coverage(coverage, read)
    assert audited['totals']['topic_coverage_pct'] == before['topic_coverage_pct']
    assert audited['totals']['covered_real'] == before['covered_real']
    assert audited['totals']['text_checked_units'] == 2
    assert audited['totals']['text_unavailable_units'] == 0
    assert audited['link_audit']['audited_units'] == 2


def test_the_audit_counts_an_unreadable_book_separately_from_a_missing_link():
    units = [dict(unit_id='t-1-s1', topic_id='t-1', topic='Fundamental Rights',
                  subtopic='Right to Equality'),
             dict(unit_id='t-9-s1', topic_id='t-9', topic='Madhya Pradesh Polity',
                  subtopic='Formation of the State')]
    toc_rows = [dict(id='r-1', title='Fundamental Rights and Equality',
                     source_map=[dict(book_id='book-a', sheet_start=2, sheet_end=3)])]
    coverage = coverage_map.map_units(units, toc_rows)
    audited = link_audit.audit_coverage(coverage, lambda book_id: None)
    assert audited['totals']['text_unavailable_units'] == 1
    assert audited['totals']['text_checked_units'] == 0
    assert audited['totals']['link_locator_missing'] == 1


def test_each_book_is_parsed_once_however_many_units_cite_it():
    calls = []

    def counting_reader(book_id):
        calls.append(book_id)
        return '## PDF sheet 2\nFundamental right to equality.'

    target = row()
    for _ in range(4):
        link_audit.audit_row(target, counting_reader)
    assert len(calls) == 1
