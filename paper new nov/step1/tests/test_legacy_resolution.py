"""Legacy reference resolution: evidence or nothing.

Covers the rule added in skeleton_builder: a LEGACY_REFERENCE canonical topic
becomes COVERED only when an attached child has a concrete source range and
shares at least two specific (non stopword) title tokens with the topic.
Topics without that evidence stay LEGACY_REFERENCE, keep an empty source_map
and are disclosed as LEGACY_UNRESOLVED gap records.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import skeleton_builder as sb

FIXED = '2026-01-01T00:00:00Z'


def _toc(items, pages_total=10):
    return {'schema_version': 'step1.toc.v1', 'generated_at': FIXED, 'books': [
        {'book_id': 'b1', 'title': 'Book One', 'pages_total': pages_total, 'md_rel': 'book.md'}],
        'toc': items, 'sheets': [], 'gaps': [], 'evidence_sha256': 'abc'}


def _legacy(title):
    return [{'source_file': 'CANDIDATE.json', 'is_accepted': False, 'item': {'title': title, 'level': 1}}]


def _node_by_status(skeleton, status):
    return [n for n in skeleton['nodes'] if n['status'] == status]


def test_strong_heading_evidence_promotes_legacy_topic_to_covered():
    toc = _toc([
        {'id': 'h1', 'book_id': 'b1', 'title': 'The Revolt of 1857', 'level': 1,
         'sheet_start': 3, 'sheet_end': 6, 'source': 'page_heading'},
    ])
    skeleton = sb.build_skeleton(toc, legacy=_legacy('The Great Revolt of 1857 (Pan-India)'), generated_at=FIXED)
    topic = [n for n in skeleton['nodes'] if n['source'] == 'legacy'][0]
    assert topic['status'] == 'COVERED'
    assert topic['kind'] == 'CANONICAL_TOPIC'
    # The promoted range is the child's real source range, not an invented one.
    assert topic['source_map'] == [{'book_id': 'b1', 'sheet_start': 3, 'sheet_end': 6,
                                    'printed_label': None, 'md_rel': 'book.md'}]
    assert skeleton['coverage']['nodes_covered'] == 2  # child + promoted topic
    assert not any(g['kind'] == 'LEGACY_UNRESOLVED' for g in skeleton['gaps'])
    assert skeleton['is_accepted_toc'] is False


def test_single_generic_token_collision_stays_legacy_reference():
    # 'fort' is the only shared specific token; promoting here would fabricate
    # coverage, which is exactly the Subhas Bose / Fort William College case.
    toc = _toc([
        {'id': 'h1', 'book_id': 'b1', 'title': 'Established Fort William College at Calcutta', 'level': 1,
         'sheet_start': 2, 'sheet_end': 2, 'source': 'page_heading'},
    ])
    skeleton = sb.build_skeleton(toc, legacy=_legacy('Subhas Chandra Bose, Azad Hind Fauj (INA), Red Fort Trials'),
                                 generated_at=FIXED)
    topic = [n for n in skeleton['nodes'] if n['source'] == 'legacy'][0]
    assert topic['status'] == 'LEGACY_REFERENCE'
    assert topic['kind'] == 'LEGACY_REFERENCE'
    assert topic['source_map'] == []
    unresolved = [g for g in skeleton['gaps'] if g['kind'] == 'LEGACY_UNRESOLVED']
    assert len(unresolved) == 1
    assert unresolved[0]['node_id'] == topic['id']
    assert 'Red Fort' in unresolved[0]['detail']
    assert skeleton['coverage']['nodes_covered'] == 1  # only the real child
    assert skeleton['coverage']['nodes_legacy'] == 1


def test_two_token_match_without_source_range_does_not_promote():
    # Child matches on two specific tokens but has no concrete sheet range (GAP),
    # so the topic must stay a reference.
    toc = _toc([
        {'id': 'h1', 'book_id': 'b1', 'title': 'Decline of the Mughals', 'level': 1,
         'sheet_start': None, 'sheet_end': None, 'source': 'page_heading'},
    ])
    skeleton = sb.build_skeleton(toc, legacy=_legacy('Decline of Mughals and 18th Century Polities'),
                                 generated_at=FIXED)
    topic = [n for n in skeleton['nodes'] if n['source'] == 'legacy'][0]
    assert topic['status'] == 'LEGACY_REFERENCE'
    assert topic['source_map'] == []
    assert any(g['kind'] == 'LEGACY_UNRESOLVED' for g in skeleton['gaps'])


def test_unmatched_legacy_topic_is_disclosed_not_dropped():
    toc = _toc([
        {'id': 'h1', 'book_id': 'b1', 'title': 'Anglo French Struggle', 'level': 1,
         'sheet_start': 1, 'sheet_end': 1, 'source': 'page_heading'},
    ])
    skeleton = sb.build_skeleton(toc, legacy=_legacy('Madhya Pradesh Subaltern Freedom Fighters Chronicle'),
                                 generated_at=FIXED)
    topic = [n for n in skeleton['nodes'] if n['source'] == 'legacy'][0]
    assert topic['status'] == 'LEGACY_REFERENCE'
    unresolved = [g for g in skeleton['gaps'] if g['kind'] == 'LEGACY_UNRESOLVED']
    assert len(unresolved) == 1 and unresolved[0]['node_id'] == topic['id']
    assert skeleton['coverage']['nodes_legacy'] == 1


def test_no_legacy_means_no_unresolved_records():
    skeleton = sb.build_skeleton(_toc([
        {'id': 'h1', 'book_id': 'b1', 'title': 'Some Heading', 'level': 1,
         'sheet_start': 1, 'sheet_end': 1, 'source': 'page_heading'},
    ]), legacy=None, generated_at=FIXED)
    assert not any(g['kind'] == 'LEGACY_UNRESOLVED' for g in skeleton['gaps'])


def test_resolution_is_deterministic_and_acceptance_stays_pending():
    items = [
        {'id': 'h1', 'book_id': 'b1', 'title': 'The Revolt of 1857', 'level': 1,
         'sheet_start': 3, 'sheet_end': 6, 'source': 'page_heading'},
        {'id': 'h2', 'book_id': 'b1', 'title': 'Established Fort William College', 'level': 1,
         'sheet_start': 7, 'sheet_end': 8, 'source': 'page_heading'},
    ]
    first = sb.build_skeleton(_toc(items), legacy=_legacy('The Great Revolt of 1857'), generated_at=FIXED)
    second = sb.build_skeleton(_toc(list(reversed(items))), legacy=_legacy('The Great Revolt of 1857'),
                               generated_at=FIXED)
    assert [n['status'] for n in first['nodes']] == [n['status'] for n in second['nodes']]
    assert [n['source_map'] for n in first['nodes']] == [n['source_map'] for n in second['nodes']]
    assert first['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert first['is_accepted_toc'] is False
