"""Step 1 topic spine: every declared topic is a node, coverage needs evidence."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from step1 import topic_spine as spine

STEP1 = Path(__file__).resolve().parents[1]


def chapter(title, book='book-a', start=2, end=5):
    return dict(title=title, book_id=book,
                source_map=[dict(book_id=book, sheet_start=start, sheet_end=end)])


def scaffold_rows():
    payload = json.loads((STEP1 / 'canonical_topics.json').read_text(encoding='utf-8'))
    return [row['title'] for row in payload['topics']]


def test_admin_rows_never_become_nodes():
    declared = [dict(title='Admin Notes', kind='admin', evidence_file='x'),
                dict(title='Scratch Draft', kind='', evidence_file='x'),
                dict(title='Revolt of 1857', kind='', evidence_file='x')]
    here, foreign, admin = spine.split_design_topics(declared)
    assert [t['title'] for t in admin] == ['Admin Notes', 'Scratch Draft']
    assert [t['title'] for t in here] == ['Revolt of 1857']


def test_declared_foreign_family_stays_out_of_this_subject():
    declared = [dict(title='Madhya Pradesh Economy and Development', family='economy'),
                dict(title='Madhya Pradesh Polity and Administration', family='polity'),
                dict(title='Revolt of 1857', family='')]
    here, foreign, admin = spine.split_design_topics(declared)
    assert [t['title'] for t in here] == ['Revolt of 1857']
    assert len(foreign) == 2


def test_undeclared_family_is_not_read_as_another_subject():
    # The scaffold rows declare no family. A missing family is not evidence that
    # another subject owns the topic, so the row stays in this subject's spine.
    declared = [dict(title='Madhya Pradesh Polity and Administration'),
                dict(title='Madhya Pradesh Economy and Development')]
    here, foreign, admin = spine.split_design_topics(declared)
    assert len(here) == 2
    assert foreign == [] and admin == []


def test_topic_without_evidence_is_a_node_with_a_request():
    declared = [dict(title='Cultural Heritage of Madhya Pradesh', evidence_file='x')]
    result = spine.derive_topic_spine([chapter('Revolt of 1857')], declared=declared)
    assert [t['title'] for t in result['topics']] == ['Cultural Heritage of Madhya Pradesh']
    node = result['topics'][0]
    assert node['status'] == 'GAP'
    assert node['source_map'] == []
    assert node['level'] == 1 and node['parent_id'] is None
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
    assert result['design_requests'] == []


def test_child_sheet_bounds_are_synthesised_into_a_source_map():
    # The extraction service passes rows with sheet_start and sheet_end and no
    # source_map list, so the topic range is rebuilt from those two bounds.
    declared = [dict(title='Cultural Heritage of Madhya Pradesh', evidence_file='x')]
    rows = [dict(title='Cultural Heritage of Madhya Pradesh', book_id='book-a',
                 sheet_start=40, sheet_end=52)]
    result = spine.derive_topic_spine(rows, declared=declared)
    topic = result['topics'][0]
    assert topic['status'] == 'COVERED'
    assert topic['source_map'] == [dict(book_id='book-a', sheet_start=40, sheet_end=52)]


@pytest.mark.parametrize('start,end', [(40, None), (None, 52), (52, 40), (0, 12)])
def test_incomplete_or_reversed_bounds_never_become_a_locator(start, end):
    declared = [dict(title='Cultural Heritage of Madhya Pradesh', evidence_file='x')]
    rows = [dict(title='Cultural Heritage of Madhya Pradesh', book_id='book-a',
                 sheet_start=start, sheet_end=end)]
    result = spine.derive_topic_spine(rows, declared=declared)
    topic = result['topics'][0]
    assert topic['status'] == 'GAP'
    assert topic['source_map'] == []
    # The chapter was still claimed; only the locator is refused.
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


def test_stronger_multi_token_match_beats_an_earlier_weak_match():
    # The first chapter shares two tokens with 'Revolutionary Movements' and only
    # 'phase' with the earlier declared Extremist topic. A topic-by-topic walk
    # gave the chapter to the Extremist topic on that one token and left the
    # stronger topic with no child at all.
    declared = [dict(title='Extremist Phase and Swadeshi Movement'),
                dict(title='Revolutionary Movements')]
    rows = [chapter('The Second Phase of Revolutionary Movements'),
            chapter('The Swadeshi Movement')]
    result = spine.derive_topic_spine(rows, declared=declared)
    extremist, revolutionary = result['topics']
    assert [row['title'] for row in result['children'][revolutionary['id']]] == [
        'The Second Phase of Revolutionary Movements']
    assert [row['title'] for row in result['children'][extremist['id']]] == ['The Swadeshi Movement']
    assert rows[0]['parent_id'] == revolutionary['id']
    assert rows[1]['parent_id'] == extremist['id']
    assert [node['status'] for node in result['topics']] == ['COVERED', 'COVERED']
    assert result['design_requests'] == []
    assert result['unassigned'] == []


def test_equal_match_goes_to_the_earlier_declared_topic():
    # One shared token for each topic is a tie, so the earlier declared topic
    # keeps the chapter and the later topic stays a visible gap with a request.
    declared = [dict(title='Revolutionary Movements'),
                dict(title='Trade Union Movements')]
    rows = [chapter('Movements in Bengal')]
    result = spine.derive_topic_spine(rows, declared=declared)
    early, late = result['topics']
    assert rows[0]['parent_id'] == early['id']
    assert [row['title'] for row in result['children'][early['id']]] == ['Movements in Bengal']
    assert early['status'] == 'COVERED'
    assert result['children'][late['id']] == []
    assert late['status'] == 'GAP' and late['source_map'] == []
    assert [row['title'] for row in result['design_requests']] == ['Trade Union Movements']


def test_scoped_topic_ignores_a_chapter_from_another_scope():
    # The corpus holds no Madhya Pradesh book, so an all-India chapter that
    # happens to share the word 'development' must not mark the MP topic
    # COVERED. The topic stays a visible gap with a design request.
    declared = [dict(title='Madhya Pradesh Economy and Development')]
    rows = [chapter('Chapter 30: Development of Education')]
    result = spine.derive_topic_spine(rows, declared=declared)
    node = result['topics'][0]
    assert node['status'] == 'GAP' and node['source_map'] == []
    assert 'parent_id' not in rows[0]
    assert result['unassigned'] == rows
    assert [r['title'] for r in result['design_requests']] == ['Madhya Pradesh Economy and Development']


def test_scoped_topic_accepts_a_chapter_that_shares_the_scope():
    declared = [dict(title='Madhya Pradesh Economy and Development')]
    rows = [chapter('Madhya Pradesh: Development of Industry')]
    result = spine.derive_topic_spine(rows, declared=declared)
    node = result['topics'][0]
    assert node['status'] == 'COVERED'
    assert rows[0]['parent_id'] == node['id']
    assert result['design_requests'] == []


def test_scaffold_is_read_as_a_design_source_not_an_approval():
    declared = spine.load_design_topics(STEP1)
    assert declared, 'the canonical scaffold should be readable'
    by_title = {t['title']: t for t in declared}
    scaffold = by_title['Fundamental Rights']
    assert scaffold['origin'] == 'scaffold'
    assert 'PENDING' in scaffold['approval']
    assert scaffold['approval'] != 'ACCEPTED'


def test_real_scaffold_emits_one_node_for_every_declared_topic():
    declared = spine.load_design_topics(STEP1)
    expected = scaffold_rows()
    # The count is read from the scaffold file itself: adding a canonical
    # chapter to the backbone must not require editing this test.
    count = len(expected)
    assert count >= 20
    result = spine.derive_topic_spine([], declared=declared, root=STEP1)
    # An empty corpus still shows the whole syllabus: nothing is dropped because
    # a topic has no chapter yet.
    assert len(result['topics']) == count
    assert [node['title'] for node in result['topics']] == expected
    assert len({node['id'] for node in result['topics']}) == count
    assert all(node['status'] == 'GAP' for node in result['topics'])
    assert all(node['source_map'] == [] for node in result['topics'])
    assert len(result['design_requests']) == count


def test_real_scaffold_keeps_unmapped_topics_as_gap_without_invented_locators():
    declared = spine.load_design_topics(STEP1)
    rows = [dict(title='Fundamental Rights and Remedies', book_id='book-a', sheet_start=212, sheet_end=236)]
    result = spine.derive_topic_spine(rows, declared=declared, root=STEP1)
    assert len(result['topics']) == len(scaffold_rows())
    covered = [node for node in result['topics'] if node['status'] == 'COVERED']
    gaps = [node for node in result['topics'] if node['status'] == 'GAP']
    assert len(covered) == 1 and covered[0]['title'] == 'Fundamental Rights'
    assert len(gaps) >= 18
    for node in gaps:
        assert node['source_map'] == []
    requested = {row['title'] for row in result['design_requests']}
    assert requested == {node['title'] for node in gaps}
    for node in covered:
        for item in node['source_map']:
            assert item['book_id'] and item['sheet_start'] <= item['sheet_end']


def test_each_subject_reads_its_own_scaffold():
    polity = spine.load_design_topics(STEP1, subject='polity')
    economy = spine.load_design_topics(STEP1, subject='economy')
    history = spine.load_design_topics(STEP1, subject='modern-history')
    polity_titles = [row['title'] for row in polity]
    economy_titles = [row['title'] for row in economy]
    history_titles = [row['title'] for row in history]
    assert 'Fundamental Rights' in polity_titles
    assert 'Fundamental Rights' not in economy_titles
    assert 'Fundamental Rights' not in history_titles
    assert 'Taxation and Fiscal Federalism' in economy_titles
    assert 'The Revolt of 1857' in history_titles
    assert spine.scaffold_path('economy', STEP1).name == 'canonical_topics.economy.json'
    assert spine.scaffold_path('unknown-subject', STEP1) is None


def test_whole_scaffold_derivation_is_deterministic():

    declared = spine.load_design_topics(STEP1)
    rows = [dict(title='The Revolt of 1857', book_id='book-a', sheet_start=212, sheet_end=236),
            dict(title='Independence with Partition', book_id='book-b')]
    first = spine.derive_topic_spine([dict(r) for r in rows], declared=declared, root=STEP1)
    second = spine.derive_topic_spine([dict(r) for r in rows], declared=declared, root=STEP1)
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)
