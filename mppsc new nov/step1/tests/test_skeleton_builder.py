import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import skeleton_builder as sb

FIXED = '2026-01-01T00:00:00Z'


def _toc(items=None):
    items = items if items is not None else [
        {'id': 't1', 'book_id': 'b1', 'title': 'Chapter One', 'level': 1, 'sheet_start': 1, 'sheet_end': 2,
         'printed_label': '1', 'source': 'heading'},
        {'id': 't2', 'book_id': 'b1', 'title': 'Section A', 'level': 2, 'sheet_start': 1, 'sheet_end': 1,
         'printed_label': '1', 'source': 'heading'},
        {'id': 't3', 'book_id': 'b1', 'title': 'Section A', 'level': 2, 'sheet_start': 1, 'sheet_end': 1,
         'printed_label': '1', 'source': 'heading'},
        {'id': 't4', 'book_id': 'b1', 'title': 'Deep Note', 'level': 3, 'sheet_start': 2, 'sheet_end': 2,
         'printed_label': '2', 'source': 'heading'},
        {'id': 't5', 'book_id': 'b1', 'title': 'Chapter Two', 'level': 1, 'sheet_start': 3, 'sheet_end': 3,
         'printed_label': '3', 'source': 'heading'},
        {'id': 't6', 'book_id': 'b1', 'title': 'Unplaced', 'level': 2, 'sheet_start': None, 'sheet_end': None,
         'printed_label': None, 'source': 'heading'},
    ]
    return {'schema_version': 'step1.toc.v1', 'generated_at': FIXED, 'books': [
        {'book_id': 'b1', 'title': 'Book One', 'pages_total': 3, 'md_rel': 'book.md'}],
        'toc': items, 'sheets': [], 'gaps': [], 'evidence_sha256': 'abc'}


def test_hierarchy_merge_gap_and_levels():
    skeleton = sb.build_skeleton(_toc(), generated_at=FIXED)
    assert skeleton['schema_version'] == 'step1.skeleton.v1'
    assert skeleton['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert skeleton['is_accepted_toc'] is False
    nodes = skeleton['nodes']
    assert [node['title'] for node in nodes] == ['Chapter One', 'Section A', 'Deep Note', 'Chapter Two', 'Unplaced']
    chapter = nodes[0]
    section = nodes[1]
    deep = nodes[2]
    assert chapter['parent_id'] is None and chapter['level'] == 1
    assert section['parent_id'] == chapter['id'] and section['level'] == 2
    assert len(section['source_map']) == 1
    assert deep['parent_id'] == section['id'] and deep['level'] == 3
    assert nodes[3]['parent_id'] is None
    assert nodes[4]['status'] == 'GAP' and nodes[4]['source_map'] == []
    assert skeleton['coverage']['nodes_covered'] == 4
    assert skeleton['coverage']['nodes_gap'] == 1
    # Chapter One owns sheets 1 and 2 and Section A copies sheet 1 as its child
    # range. Counting every node would report sheet 1 twice, so the ratio walks
    # leaf nodes only: Section A (1), Deep Note (2) and Chapter Two (3).
    assert skeleton['coverage']['sheets_mapped'] == 3


def test_same_title_in_two_books_stays_separate():
    toc = {'schema_version': 'step1.toc.v1', 'generated_at': FIXED,
           'books': [{'book_id': 'b1', 'title': 'One', 'pages_total': 1, 'md_rel': 'one.md'},
                     {'book_id': 'b2', 'title': 'Two', 'pages_total': 1, 'md_rel': 'two.md'}],
           'toc': [
               {'id': 's1', 'book_id': 'b1', 'title': 'Introduction', 'level': 1, 'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
               {'id': 's2', 'book_id': 'b2', 'title': 'Introduction', 'level': 1, 'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
           ], 'evidence_sha256': 'abc'}
    nodes = sb.build_skeleton(toc, generated_at=FIXED)['nodes']
    assert len(nodes) == 2
    assert {node['book_id'] for node in nodes} == {'b1', 'b2'}
    assert len(nodes[0]['source_map']) == 1 and len(nodes[1]['source_map']) == 1


def test_four_level_parent_chain():
    items = [
        {'id': 'l1', 'book_id': 'b1', 'title': 'Chapter', 'level': 1, 'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
        {'id': 'l2', 'book_id': 'b1', 'title': 'Section', 'level': 2, 'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
        {'id': 'l3', 'book_id': 'b1', 'title': 'Topic', 'level': 3, 'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
        {'id': 'l4', 'book_id': 'b1', 'title': 'Sub-topic', 'level': 4, 'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
    ]
    toc = _toc(items)
    nodes = sb.build_skeleton(toc, generated_at=FIXED)['nodes']
    assert [node['level'] for node in nodes] == [1, 2, 3, 4]
    assert nodes[0]['parent_id'] is None
    assert nodes[1]['parent_id'] == nodes[0]['id']
    assert nodes[2]['parent_id'] == nodes[1]['id']
    assert nodes[3]['parent_id'] == nodes[2]['id']


def test_ids_stable_when_book_order_changes():
    base = {'schema_version': 'step1.toc.v1', 'generated_at': FIXED,
            'books': [{'book_id': 'b1', 'title': 'One', 'pages_total': 1, 'md_rel': 'one.md'},
                      {'book_id': 'b2', 'title': 'Two', 'pages_total': 1, 'md_rel': 'two.md'}],
            'toc': [{'id': 'x1', 'book_id': 'b1', 'title': 'One chapter', 'level': 1,
                     'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'},
                    {'id': 'x2', 'book_id': 'b2', 'title': 'Two chapter', 'level': 1,
                     'sheet_start': 1, 'sheet_end': 1, 'source': 'heading'}],
            'evidence_sha256': 'abc'}
    first = sb.build_skeleton(base, generated_at=FIXED)
    shuffled = dict(base)
    shuffled['books'] = list(reversed(base['books']))
    shuffled['toc'] = list(reversed(base['toc']))
    second = sb.build_skeleton(shuffled, generated_at=FIXED)
    assert [node['id'] for node in first['nodes']] == [node['id'] for node in second['nodes']]
    assert first['nodes'] == second['nodes']


def test_invalid_level_and_duplicate_item_id_rejected():
    bad = _toc()
    bad['toc'][0]['level'] = 5
    try:
        sb.build_skeleton(bad, generated_at=FIXED)
    except ValueError as error:
        assert '1..4' in str(error)
    else:
        raise AssertionError('level 5 was accepted')
    duplicate = _toc()
    duplicate['toc'][1]['id'] = duplicate['toc'][0]['id']
    try:
        sb.build_skeleton(duplicate, generated_at=FIXED)
    except ValueError as error:
        assert 'duplicate' in str(error)
    else:
        raise AssertionError('duplicate id was accepted')


def test_legacy_is_reference_only():
    legacy = [{'source_file': 'CANDIDATE.json', 'is_accepted': True, 'item': {'title': 'Old chapter', 'level': 1}}]
    skeleton = sb.build_skeleton(_toc(), legacy=legacy, generated_at=FIXED)
    node = [item for item in skeleton['nodes'] if item['status'] == 'LEGACY_REFERENCE'][0]
    assert node['source_map'] == []
    assert node['legacy_refs'][0]['is_accepted'] is False
    assert skeleton['legacy_refs'] == [{'source_file': 'CANDIDATE.json', 'is_accepted': False}]
    assert skeleton['is_accepted_toc'] is False


def test_ai_draft_is_prefixed_and_never_coverage():
    def router(prompt, system=None):
        assert 'unverified draft' in prompt
        return {'status': 'ok', 'text': json.dumps({'nodes': [{'title': 'AI chapter', 'level': 1}]})}

    skeleton = sb.build_skeleton(_toc(), generated_at=FIXED, include_ai=True, router=router)
    node = [item for item in skeleton['nodes'] if item['status'] == 'AI_DRAFT'][0]
    assert node['title'].startswith(sb.AI_PREFIX)
    assert node['source_map'] == []
    assert not any(gap['kind'] == 'AI_DRAFT_UNAVAILABLE' for gap in skeleton['gaps'])
    assert skeleton['coverage']['nodes_ai_draft'] == 1


def test_ai_failure_keeps_deterministic_skeleton():
    def broken(prompt, system=None):
        raise RuntimeError('offline')

    skeleton = sb.build_skeleton(_toc(), generated_at=FIXED, include_ai=True, router=broken)
    assert skeleton['coverage']['nodes_total'] == 5
    assert any(gap['kind'] == 'AI_DRAFT_UNAVAILABLE' for gap in skeleton['gaps'])


def test_export_hashes_and_pending_status(tmp_path):
    skeleton = sb.build_skeleton(_toc(), generated_at=FIXED)
    toc = _toc()
    result = sb.write_export(skeleton, tmp_path, toc=toc)
    out = tmp_path
    for name in ('manifest.json', 'skeleton.json', 'coverage.md', 'GAPS.md'):
        assert (out / name).is_file()
    manifest = json.loads((out / 'manifest.json').read_text(encoding='utf-8'))
    assert manifest['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert manifest['is_accepted_toc'] is False
    assert len(result['files']) == 4
    for entry in result['files']:
        import hashlib
        data = (out / entry['name']).read_bytes()
        assert entry['sha256'] == hashlib.sha256(data).hexdigest()
        assert entry['bytes'] == len(data)
    assert 'not an accepted table of contents' in (out / 'coverage.md').read_text(encoding='utf-8')


def test_no_dash_characters():
    skeleton = sb.build_skeleton(_toc(), generated_at=FIXED)
    text = json.dumps(skeleton, ensure_ascii=False)
    assert chr(8211) not in text
    assert chr(8212) not in text


def _spine(title='Revolt of 1857 and Its Aftermath', children=(), source_map=()):
    topic_id = 'topic-' + sb._norm(title).replace(' ', '-')
    return {'topics': [dict(id=topic_id, parent_id=None, level=1, title=title, order=0,
                            book_id='', source_map=list(source_map), status='GAP',
                            source='derived_topic', kind='CANONICAL_TOPIC')],
            'children': {topic_id: [dict(title=child) for child in children]}}


def test_topic_with_a_source_mapped_child_becomes_covered():
    items = [{'id': 't1', 'book_id': 'b1', 'title': 'The Revolt of 1857', 'level': 1,
              'sheet_start': 3, 'sheet_end': 6, 'printed_label': '3', 'source': 'heading'}]
    spine = _spine(children=['The Revolt of 1857'],
                   source_map=[dict(book_id='b1', sheet_start=3, sheet_end=6)])
    skeleton = sb.build_skeleton(_toc(items), generated_at=FIXED, spine=spine)
    topic = [node for node in skeleton['nodes'] if node['source'] == 'derived_topic'][0]
    child = [node for node in skeleton['nodes'] if node['title'] == 'The Revolt of 1857'][0]
    assert topic['status'] == 'COVERED'
    assert topic['kind'] == 'CANONICAL_TOPIC'
    assert child['parent_id'] == topic['id'] and child['level'] == 2
    # The spine range and the child range are the same sheets, so the merged map
    # keeps one entry and takes the concrete book and sheet bounds from the child.
    assert len(topic['source_map']) == 1
    entry = topic['source_map'][0]
    assert entry['book_id'] == 'b1' and entry['sheet_start'] == 3 and entry['sheet_end'] == 6
    assert skeleton['coverage']['nodes_covered'] == 2  # the topic and its child


def test_unmapped_topic_stays_a_gap_candidate():
    items = [{'id': 't1', 'book_id': 'b1', 'title': 'Chapter One', 'level': 1,
              'sheet_start': 1, 'sheet_end': 2, 'printed_label': '1', 'source': 'heading'}]
    skeleton = sb.build_skeleton(_toc(items), generated_at=FIXED, spine=_spine())
    topic = [node for node in skeleton['nodes'] if node['source'] == 'derived_topic'][0]
    assert topic['status'] == 'GAP'
    assert topic['kind'] == 'GAP_CANDIDATE'
    assert topic['source_map'] == []
    assert any(gap['kind'] == 'GAP' and gap['node_id'] == topic['id'] for gap in skeleton['gaps'])
    # The unclaimed chapter is still visible at the top level.
    chapter = [node for node in skeleton['nodes'] if node['title'] == 'Chapter One'][0]
    assert chapter['parent_id'] is None


def test_a_verified_topic_range_survives_a_missing_child_node():
    spine = _spine(children=['Heading Not In This TOC'],
                   source_map=[dict(book_id='b1', sheet_start=3, sheet_end=6)])
    skeleton = sb.build_skeleton(_toc(), generated_at=FIXED, spine=spine)
    topic = [node for node in skeleton['nodes'] if node['source'] == 'derived_topic'][0]
    assert topic['status'] == 'COVERED'
    assert topic['source_map'] == [dict(book_id='b1', sheet_start=3, sheet_end=6)]

