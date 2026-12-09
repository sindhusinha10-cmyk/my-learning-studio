"""Step 1 story builder: a REAL segment needs traced evidence, never invention."""
import copy
import json
import sys
from pathlib import Path

import pytest

# parents[2] is the folder that holds the step1 package, so `from step1 import
# story_builder` resolves whether pytest is started inside this folder or from
# the repository above it.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import story_builder as story

STEP1 = Path(__file__).resolve().parents[1]
RUNTIME = STEP1.parent / 'runtime' / 'step1'


def topic(identifier, title, order=None):
    node = dict(id=identifier, parent_id=None, level=1, title=title, source_map=[])
    if order is not None:
        node['order'] = order
    return node


def child(identifier, parent, book='book-a', start=2, end=5):
    return dict(id=identifier, parent_id=parent, level=2, title='Chapter ' + identifier,
                source_map=[dict(book_id=book, sheet_start=start, sheet_end=end,
                                 printed_label=start)])


def child_without_map(identifier, parent):
    return dict(id=identifier, parent_id=parent, level=2, title='Unlocated ' + identifier,
                source_map=[])


def test_only_topics_with_a_supported_child_become_segments():
    nodes = [topic('topic-a', 'Topic A', 1), topic('topic-b', 'Topic B', 2),
             topic('topic-c', 'Topic C', 3),
             child('n1', 'topic-a'), child('n2', 'topic-b'),
             child_without_map('n3', 'topic-c')]
    result = story.build_story(nodes, 'polity')
    assert [seg['title'] for seg in result['segments']] == ['Topic A', 'Topic B']
    assert [seg['children'] for seg in result['segments']] == [['n1'], ['n2']]


def test_topic_with_an_unlocated_child_is_unframed_not_a_fake_real_segment():
    # A chapter that was claimed under a topic but never located on a sheet cannot
    # support a REAL segment. The topic is reported instead of being dressed up.
    nodes = [topic('topic-a', 'Topic A', 1), child_without_map('n1', 'topic-a')]
    result = story.build_story(nodes, 'modern-history')
    assert result['segments'] == []
    assert result['unframed_topics'] == [dict(topic_id='topic-a', title='Topic A')]


def test_segment_title_is_the_topic_title_and_ranges_are_merged_not_invented():
    nodes = [topic('topic-a', 'Advent of Europeans and British Expansion', 1),
             child('n1', 'topic-a', book='book-b', start=10, end=20),
             child('n2', 'topic-a', book='book-a', start=5, end=6),
             child('n3', 'topic-a', book='book-a', start=2, end=4)]
    result = story.build_story(nodes, 'modern-history')
    segment = result['segments'][0]
    assert segment['title'] == 'Advent of Europeans and British Expansion'
    assert segment['source_map'] == [
        dict(book_id='book-a', sheet_start=2, sheet_end=4),
        dict(book_id='book-a', sheet_start=5, sheet_end=6),
        dict(book_id='book-b', sheet_start=10, sheet_end=20)]
    assert segment['children'] == ['n1', 'n2', 'n3']


def test_a_repeated_range_is_deduplicated_in_the_merged_source_map():
    nodes = [topic('topic-a', 'Topic A', 1),
             child('n1', 'topic-a', start=4, end=9),
             child('n2', 'topic-a', start=4, end=9)]
    result = story.build_story(nodes, 'polity')
    assert result['segments'][0]['source_map'] == [dict(book_id='book-a', sheet_start=4, sheet_end=9)]
    assert result['segments'][0]['children'] == ['n1', 'n2']


@pytest.mark.parametrize('start,end', [(40, None), (None, 52), (52, 40), (0, 12)])
def test_incomplete_or_reversed_bounds_support_no_segment(start, end):
    nodes = [topic('topic-a', 'Topic A', 1),
             dict(id='n1', parent_id='topic-a', book_id='book-a',
                  sheet_start=start, sheet_end=end, source_map=[])]
    result = story.build_story(nodes, 'polity')
    assert result['segments'] == []
    assert [row['topic_id'] for row in result['unframed_topics']] == ['topic-a']


def test_written_beat_wins_and_a_missing_beat_falls_back():
    nodes = [topic('topic-a', 'Topic A', 1), topic('topic-b', 'Topic B', 2),
             child('n1', 'topic-a'), child('n2', 'topic-b')]
    result = story.build_story(nodes, 'polity', beats={'Topic A': 'A written factual line.'})
    beats = [seg['beat'] for seg in result['segments']]
    assert beats[0] == 'A written factual line.'
    assert beats[1] == 'Chapters from 1 book(s) support this topic.'


def test_blank_beat_is_treated_as_absent():
    nodes = [topic('topic-a', 'Topic A', 1), child('n1', 'topic-a')]
    result = story.build_story(nodes, 'polity', beats={'Topic A': '   '})
    assert result['segments'][0]['beat'] == 'Chapters from 1 book(s) support this topic.'


def test_fallback_beat_counts_distinct_books_not_chapters():
    nodes = [topic('topic-a', 'Topic A', 1),
             child('n1', 'topic-a', book='book-a', start=1, end=2),
             child('n2', 'topic-a', book='book-a', start=5, end=6),
             child('n3', 'topic-a', book='book-b', start=3, end=4)]
    result = story.build_story(nodes, 'polity')
    assert result['segments'][0]['beat'] == 'Chapters from 2 book(s) support this topic.'


def test_segment_takes_its_part_from_the_parts_map():
    parts = story.part_map('polity')
    nodes = [topic('topic-a', 'Fundamental Rights', 1),
             topic('topic-b', 'Emergency Provisions', 2),
             child('n1', 'topic-a'), child('n2', 'topic-b')]
    result = story.build_story(nodes, 'polity', parts=parts)
    assert [seg['part'] for seg in result['segments']] == [
        'Part II Rights and duties', 'Part IV Federalism and local government']


def test_topic_no_part_declares_goes_to_further_topics():
    parts = [{'title': 'Part I The foundations', 'topics': ['Preamble']}]
    nodes = [topic('topic-a', 'Preamble', 1), topic('topic-b', 'Unlisted Topic', 2),
             child('n1', 'topic-a'), child('n2', 'topic-b')]
    result = story.build_story(nodes, 'polity', parts=parts)
    assert [seg['part'] for seg in result['segments']] == [
        'Part I The foundations', 'Further topics']


def test_parts_none_puts_every_segment_in_further_topics():
    nodes = [topic('topic-a', 'Fundamental Rights', 1), child('n1', 'topic-a')]
    result = story.build_story(nodes, 'polity', parts=None)
    assert [seg['part'] for seg in result['segments']] == ['Further topics']


def test_segment_ids_and_order_are_deterministic_across_two_runs():
    nodes = [topic('topic-b', 'Topic B', 2), topic('topic-a', 'Topic A', 1),
             topic('topic-c', 'Topic C', 3),
             child('n1', 'topic-a'), child('n2', 'topic-b'), child('n3', 'topic-c')]
    before = copy.deepcopy(nodes)
    first = story.build_story(nodes, 'polity', parts=story.part_map('polity'))
    second = story.build_story(nodes, 'polity', parts=story.part_map('polity'))
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)
    assert [seg['id'] for seg in first['segments']] == ['seg-1', 'seg-2', 'seg-3']
    assert [seg['order'] for seg in first['segments']] == [1, 2, 3]
    assert [seg['title'] for seg in first['segments']] == ['Topic A', 'Topic B', 'Topic C']
    assert nodes == before, 'the builder must not write back onto the skeleton'
    assert first['schema'] == 'step1.story.v1'
    assert first['subject'] == 'polity'


def test_every_segment_is_real_with_an_empty_fiction_note():
    nodes = [topic('topic-a', 'Topic A', 1), child('n1', 'topic-a')]
    segment = story.build_story(nodes, 'polity')['segments'][0]
    assert segment['provenance'] == 'REAL'
    assert segment['fiction_note'] == ''
    assert segment['subjects'] == ['polity']
    assert list(segment.keys()) == ['id', 'order', 'part', 'title', 'beat', 'provenance',
                                    'fiction_note', 'subjects', 'source_map', 'children']


def test_real_polity_part_map_names_every_canonical_scaffold_topic():
    payload = json.loads((STEP1 / 'canonical_topics.json').read_text(encoding='utf-8'))
    scaffold = [row['title'] for row in payload['topics']]
    declared = [title for part in story.PART_MAPS['polity'] for title in part['topics']]
    assert len(declared) == len(set(declared)) == len(scaffold)
    assert set(declared) == set(scaffold)
    assert story.PART_MAPS['economy'] == []


def test_written_beats_are_short_factual_lines():
    for subject, beats in story.BEAT_MAPS.items():
        assert beats, subject + ' should carry beats'
        for title, beat in beats.items():
            assert beat.strip(), title
            assert len(beat) < 140, title + ' beat is too long'
            assert beat.isascii(), title + ' beat is not plain ASCII'
            for dash in (chr(8211), chr(8212)):
                assert dash not in beat, title + ' beat carries a forbidden dash'
            assert 'gandhi said' not in beat.casefold(), title + ' beat invents dialogue'


def test_real_modern_history_skeleton_builds_one_segment_per_supported_topic():
    path = RUNTIME / 'modern-history' / 'skeleton.json'
    if not path.is_file():
        pytest.skip('modern-history skeleton is not present on this host')
    payload = json.loads(path.read_text(encoding='utf-8-sig'))
    nodes = payload['nodes']
    result = story.build_story(payload, 'modern-history',
                               parts=story.part_map('modern-history'),
                               beats=story.beat_map('modern-history'))
    topics = [node for node in nodes if str(node.get('id', '')).startswith('topic-')]
    supported = []
    for node in topics:
        kids = [row for row in nodes if row.get('parent_id') == node['id']]
        if any(story.child_source_map(row) for row in kids):
            supported.append(node['title'])
    assert [seg['title'] for seg in result['segments']] == supported
    assert len(result['segments']) == len(supported)
    assert len(supported) + len(result['unframed_topics']) == len(topics)
    for segment in result['segments']:
        assert segment['provenance'] == 'REAL' and segment['fiction_note'] == ''
        assert segment['source_map'], segment['title']
        assert segment['part'].startswith('Part '), segment['title']
