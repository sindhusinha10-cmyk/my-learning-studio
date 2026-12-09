"""Step 1 fiction frames: an invented title is allowed only over a real gap."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import fiction

FORBIDDEN = (chr(8211), chr(8212))


def topic(identifier, title):
    return dict(id=identifier, title=title, status='GAP', parent_id=None, source_map=[])


def child(title, parent, book='book-a', start=None, end=None, source_map=None):
    node = dict(title=title, parent_id=parent, book_id=book, source_map=source_map or [])
    if start is not None and end is not None:
        node['sheet_start'] = start
        node['sheet_end'] = end
    return node


def test_topic_with_no_child_rows_gets_a_fictional_frame():
    proposals = fiction.propose_fictions([topic('topic-federalism', 'Fiscal Federalism')],
                                         [], subject='polity')
    assert len(proposals) == 1
    frame = proposals[0]
    assert frame['provenance'] == 'FICTIONAL'
    assert frame['source_map'] == [] and frame['children'] == []
    assert frame['fiction_note']
    assert 'not taken from a book' in frame['fiction_note']
    assert frame['topic_id'] == 'topic-federalism'
    assert frame['title'] == 'A frame without a source: Fiscal Federalism'
    assert frame['beat'] == ('No book in this library covers Fiscal Federalism; this frame '
                             'is an invented bridge and carries no coverage.')
    assert frame['ledger'] == dict(topic_rows=0, rows_with_evidence=0, checked=True)
    assert frame['segment_id'] == 'seg-f1' and frame['order'] == 1
    assert frame['part'] == 'Fiction frames' and frame['subjects'] == ['polity']


def test_children_without_a_locator_still_leave_a_real_gap():
    children = [child('Fiscal Federalism in Practice', 'topic-fiscal', source_map=[]),
                child('Fiscal Federalism Notes', 'topic-fiscal', book='')]
    proposals = fiction.propose_fictions([topic('topic-fiscal', 'Fiscal Federalism')],
                                         children, subject='polity')
    assert len(proposals) == 1
    assert proposals[0]['ledger'] == dict(topic_rows=2, rows_with_evidence=0, checked=True)


def test_topic_with_an_evidenced_child_is_refused_and_never_framed():
    children = [child('Emergency Provisions: Proclamation', 'topic-emergency',
                      start=512, end=549)]
    refused = fiction.refused_fictions([topic('topic-emergency', 'Emergency Provisions')],
                                       children)
    assert [row['topic_id'] for row in refused] == ['topic-emergency']
    assert refused[0]['reason']
    assert 'real source exists' in refused[0]['reason']
    assert fiction.propose_fictions([topic('topic-emergency', 'Emergency Provisions')],
                                    children, subject='polity') == []


def test_merge_appends_after_real_segments_and_summarize_counts_them():
    story = dict(subject='polity', segments=[
        dict(segment_id='seg-1', order=1, provenance='REAL', subjects=['polity'], source_map=[]),
        dict(segment_id='seg-2', order=2, provenance='MIXED', subjects=['polity'], source_map=[]),
    ])
    before = json.dumps(story, sort_keys=True)
    proposals = fiction.propose_fictions(
        [topic('topic-a', 'Topic A'), topic('topic-b', 'Topic B')], [], subject='polity')
    merged = fiction.merge_story(story, proposals)
    assert json.dumps(story, sort_keys=True) == before
    assert [segment['segment_id'] for segment in merged['segments']] == [
        'seg-1', 'seg-2', 'seg-f3', 'seg-f4']
    assert [segment['order'] for segment in merged['segments']] == [1, 2, 3, 4]
    assert merged['segments'][2]['topic_id'] == 'topic-a'
    assert merged['segments'][0]['provenance'] == 'REAL'
    assert fiction.summarize(merged) == dict(segments=4, real=1, mixed=1, fictional=2)
    assert fiction.summarize(story) == dict(segments=2, real=1, mixed=1, fictional=0)


def test_proposals_are_deterministic_across_two_runs():
    topics = [topic('topic-a', 'Topic A'), topic('topic-b', 'Topic B')]
    children = [child('Topic A Evidence', 'topic-b', start=10, end=20)]
    first = fiction.propose_fictions(topics, children, subject='polity', start_order=7)
    second = fiction.propose_fictions(topics, children, subject='polity', start_order=7)
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)
    assert [frame['segment_id'] for frame in first] == ['seg-f7']
    assert fiction.refused_fictions(topics, children) == fiction.refused_fictions(topics, children)


def test_a_frame_is_taken_from_its_topic_without_inventing_a_second_pattern():
    # One topic, one title and one beat line: the frame is declared, not narrated.
    frame = fiction.propose_fictions([topic('topic-x', 'Panchayati Raj in Madhya Pradesh')],
                                     [], subject='polity')[0]
    assert frame['title'].startswith('A frame without a source: ')
    assert frame['beat'].count(';') == 1
    assert 'coverage' in frame['beat'] and 'coverage' in frame['fiction_note']
    assert frame['ledger']['checked'] is True


def test_no_en_or_em_dash_in_any_produced_string():
    dash_topic = topic('topic-dash', 'Fiscal ' + chr(8211) + ' Federalism ' + chr(8212) + ' Now')
    dash_child = child('Fiscal ' + chr(8212) + ' Evidence', 'topic-other', start=3, end=4)
    proposals = fiction.propose_fictions([dash_topic, topic('topic-other', 'Other')],
                                         [dash_child], subject='polity')
    refused = fiction.refused_fictions([dash_topic, topic('topic-other', 'Other')],
                                       [dash_child])
    merged = fiction.merge_story(dict(segments=[dict(segment_id='seg-1', order=1,
                                                     provenance='REAL')]), proposals)
    summary = fiction.summarize(merged)
    payload = json.dumps(dict(proposals=proposals, refused=refused, merged=merged,
                              summary=summary), ensure_ascii=False, sort_keys=True)
    for dash in FORBIDDEN:
        assert dash not in payload
    assert 'Fiscal - Federalism - Now' in proposals[0]['title']
