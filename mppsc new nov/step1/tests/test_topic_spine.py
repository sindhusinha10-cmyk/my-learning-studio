"""Step 1 topic spine: design topics become nodes only on real chapter evidence."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from step1 import topic_spine as spine


def chapter(title, book='book-a', start=2, end=5):
    return dict(title=title, book_id=book,
                source_map=[dict(book_id=book, sheet_start=start, sheet_end=end)])


def test_admin_rows_never_become_nodes():
    declared = [dict(title='Admin Notes', kind='admin', evidence_file='x'),
                dict(title='Scratch Draft', kind='', evidence_file='x'),
                dict(title='Revolt of 1857', kind='', evidence_file='x')]
    here, foreign, admin = spine.split_design_topics(declared)
    assert [t['title'] for t in admin] == ['Admin Notes', 'Scratch Draft']
    assert [t['title'] for t in here] == ['Revolt of 1857']


def test_foreign_subject_families_are_requests_not_nodes():
    declared = [dict(title='Madhya Pradesh Economy and Development', family='economy'),
                dict(title='Madhya Pradesh Polity and Administration', family='polity'),
                dict(title='Revolt of 1857', family='')]
    here, foreign, admin = spine.split_design_topics(declared)
    assert [t['title'] for t in here] == ['Revolt of 1857']
    assert len(foreign) == 2


def test_topic_without_evidence_is_a_request_not_a_node():
    declared = [dict(title='Cultural Heritage of Madhya Pradesh', evidence_file='x')]
    result = spine.derive_topic_spine([chapter('Revolt of 1857')], declared=declared)
    assert result['topics'] == []
    assert [r['title'] for r in result['design_requests']] == ['Cultural Heritage of Madhya Pradesh']
    assert [r['kind'] for r in result['design_requests']] == ['NO_SOURCE_CHAPTER']


def test_topic_copies_its_children_ranges_instead_of_inventing_them():
    declared = [dict(title='Revolt of 1857 and Its Aftermath', evidence_file='x')]
    rows = [chapter('The Revolt of 1857', start=212, end=236)]
    result = spine.derive_topic_spine(rows, declared=declared)
    topic = result['topics'][0]
    assert topic['status'] == 'COVERED'
    assert topic['source_map'] == [dict(book_id='book-a', sheet_start=212, sheet_end=236)]
    assert rows[0]['parent_id'] == topic['id']


def test_each_chapter_has_exactly_one_parent_and_unclaimed_chapters_stay_visible():
    declared = [dict(title='Revolt of 1857'), dict(title='Partition and Independence')]
    rows = [chapter('The Revolt of 1857'), chapter('Independence with Partition'),
            chapter('Unrelated Administrative Detail')]
    result = spine.derive_topic_spine(rows, declared=declared)
    parents = [row.get('parent_id') for row in rows]
    assert parents[0] is not None and parents[1] is not None
    assert parents[0] != parents[1]
    assert parents[2] is None
    assert [row['title'] for row in result['unassigned']] == ['Unrelated Administrative Detail']


def test_chapter_assignment_is_deterministic():
    declared = [dict(title='Growth of Nationalism and Early Congress'),
                dict(title='Extremist Phase and Swadeshi Movement')]
    rows = [chapter('Growth of Militant Nationalism'), chapter('The Swadeshi and Boycott Movement')]
    first = spine.derive_topic_spine([dict(r) for r in rows], declared=declared)
    second = spine.derive_topic_spine([dict(r) for r in rows], declared=declared)
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)


def test_scaffold_is_read_as_a_design_source_not_an_approval():
    root = Path(__file__).resolve().parents[1]
    declared = spine.load_design_topics(root)
    assert declared, 'the canonical scaffold should be readable'
    by_title = {t['title']: t for t in declared}
    scaffold = by_title['Revolt of 1857 and Its Aftermath']
    assert scaffold['origin'] == 'scaffold'
    assert 'PENDING' in scaffold['approval']
    assert scaffold['approval'] != 'ACCEPTED'
