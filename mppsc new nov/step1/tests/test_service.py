import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1.service import Step1Busy, Step1Service

STEP1 = Path(__file__).resolve().parents[1]


def scaffold_titles():
    """The level-1 syllabus topics the Owner-visible scaffold declares."""
    payload = json.loads((STEP1 / 'canonical_topics.json').read_text(encoding='utf-8'))
    return [row['title'] for row in payload['topics'] if row.get('title')]


def spine_nodes(state):
    """The level-1 syllabus topic rows in a built state."""
    return [node for node in state['nodes'] if node.get('source') == 'derived_topic']


def assert_syllabus_spine(state):
    """Every syllabus topic is a node, and coverage is only ever backed by a range.

    A topic with no claimed chapter stays GAP with an empty source_map, a COVERED
    node always carries a locator, and the reported count matches the rows.
    """
    topics = spine_nodes(state)
    assert [node['title'] for node in topics] == scaffold_titles()
    assert all(node['level'] == 1 and node['parent_id'] is None for node in topics)
    for node in state['nodes']:
        if node['status'] == 'GAP':
            assert node['source_map'] == [], 'a GAP node must not claim a source range'
    covered = [node for node in state['nodes'] if node['status'] == 'COVERED']
    for node in covered:
        assert node['source_map'], 'a COVERED node must carry a real source range'
    assert state['coverage']['nodes_covered'] == len(covered)


class FakeStore:
    def __init__(self, run_dir):
        self.jobs = {'j1': {'id': 'j1', 'book_id': 'b1', 'run_dir': str(run_dir), 'created_at': '2026-01-01'}}
        self.catalog = {'b1': {'title': 'Book One', 'relative_path': 'history/book.pdf'}}

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def secrets_snapshot(self):
        return {}


def _run_dir(tmp_path):
    run = tmp_path / 'run'
    run.mkdir()
    (run / 'book.md').write_text(
        '## PDF sheet 1\n# Chapter One\nbody\n## PDF sheet 2\n# Chapter Two\nbody\n', encoding='utf-8')
    (run / 'pages.json').write_text(json.dumps({'page_count': 2, 'pages': [
        {'page': 1, 'printed_label': '1'}, {'page': 2, 'printed_label': '2'}]}), encoding='utf-8')
    (run / 'state.json').write_text(json.dumps({'status': 'COMPLETED', 'md_ready': True}), encoding='utf-8')
    return run


def test_build_state_node_and_export(tmp_path):
    run = _run_dir(tmp_path)
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    assert state['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert state['is_accepted_toc'] is False
    # The whole syllabus scaffold is visible as level-1 topic nodes. Neither test
    # chapter shares a specific token with a topic title, so both stay unclaimed
    # rows and no topic may be promoted on their evidence.
    assert_syllabus_spine(state)
    covered = [node for node in state['nodes'] if node['status'] == 'COVERED']
    assert sorted(node['title'] for node in covered) == ['Chapter One', 'Chapter Two']
    assert all(node['status'] == 'GAP' for node in spine_nodes(state))
    chapter = next(node for node in covered if node['title'] == 'Chapter One')
    node = service.node(chapter['id'])
    assert node['is_accepted_toc'] is False
    assert node['node']['source_map'][0]['md_rel'] == 'book.md'
    gap_topic = service.node(spine_nodes(state)[0]['id'])
    assert gap_topic['node']['status'] == 'GAP'
    assert gap_topic['node']['source_map'] == []
    packet = service.export()
    assert packet['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert len(packet['files']) == 4
    restored = service.state()
    assert restored['export']['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert {item['name'] for item in restored['export']['files']} == {'manifest.json', 'skeleton.json', 'coverage.md', 'GAPS.md'}
    assert service.packet_file('manifest.json').is_file()
    rebuilt = service.build()
    assert rebuilt['export'] is None
    assert rebuilt['has_skeleton'] is True
    try:
        service.packet_file('../state.json')
    except ValueError:
        pass
    else:
        raise AssertionError('path traversal was accepted')


def test_build_rejects_empty_scope_and_busy(tmp_path):
    run = _run_dir(tmp_path)
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    try:
        service.build(book_id='missing')
    except ValueError:
        pass
    else:
        raise AssertionError('missing book was accepted')
    service.lock.acquire()
    try:
        try:
            service.build()
        except Step1Busy:
            pass
        else:
            raise AssertionError('concurrent build was accepted')
    finally:
        service.lock.release()


def test_state_has_no_absolute_source_path(tmp_path):
    run = _run_dir(tmp_path)
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    text = json.dumps(state, ensure_ascii=False)
    assert str(tmp_path) not in text
    assert chr(8211) not in text and chr(8212) not in text


def test_topic_with_a_mapped_child_is_covered(tmp_path):
    run = tmp_path / 'run'
    run.mkdir()
    (run / 'book.md').write_text(
        '## PDF sheet 212\n# Revolt of 1857 and Its Aftermath\nbody\n'
        '## PDF sheet 213\n### Detail\nmore\n', encoding='utf-8')
    (run / 'pages.json').write_text(json.dumps({'page_count': 2, 'pages': [
        {'page': 212, 'printed_label': '1'}, {'page': 213, 'printed_label': '2'}]}), encoding='utf-8')
    (run / 'state.json').write_text(json.dumps({'status': 'COMPLETED', 'md_ready': True}), encoding='utf-8')
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    assert_syllabus_spine(state)
    topic = next(node for node in spine_nodes(state)
                 if node['title'] == 'Revolt of 1857 and Its Aftermath')
    assert topic['status'] == 'COVERED'
    assert topic['source_map'][0]['book_id'] == 'b1'
    assert topic['source_map'][0]['sheet_start'] == 212
    # The classroom heading is the child that carries the locator, and every other
    # topic stays a visible gap instead of inheriting this range.
    child = next(node for node in state['nodes'] if node['level'] == 2)
    assert child['parent_id'] == topic['id']
    gap_topics = [node for node in spine_nodes(state) if node['status'] == 'GAP']
    assert len(gap_topics) == len(scaffold_titles()) - 1
    assert all(node['source_map'] == [] for node in gap_topics)


def test_missing_markdown_is_reported_as_blocker(tmp_path):
    run = _run_dir(tmp_path)
    (run / 'book.md').unlink()
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    # A book with no readable chapters still yields the syllabus spine, so the
    # backlog stays visible; nothing is covered without a source range.
    assert_syllabus_spine(state)
    assert all(node['status'] == 'GAP' for node in state['nodes'])
    assert state['coverage']['nodes_covered'] == 0
    assert state['blockers']
    assert 'book.md is missing' in state['blockers'][0]['detail']
    assert state['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert state['is_accepted_toc'] is False


def test_topic_spine_ignores_unit_and_part_rows(tmp_path):
    """A UNIT or PART line is a division label, never a chapter to parent on."""
    service = Step1Service(FakeStore(tmp_path), root=tmp_path / 'step1')
    toc = {'toc': [
        {'book_id': 'b1', 'title': 'UNIT 1', 'level': 1, 'sheet_start': 1, 'sheet_end': 4},
        {'book_id': 'b1', 'title': 'Part II', 'level': 1, 'sheet_start': 5, 'sheet_end': 8},
        {'book_id': 'b1', 'title': 'Unit VI', 'level': 1, 'sheet_start': 9, 'sheet_end': 12},
        {'book_id': 'b1', 'title': 'Zorawar Trade Notes', 'level': 1,
         'sheet_start': 13, 'sheet_end': 20},
        {'book_id': 'b1', 'title': 'A Fine Section', 'level': 3,
         'sheet_start': 14, 'sheet_end': 15},
    ]}
    spine = service._topic_spine(toc)
    assert spine is not None
    assert [row['title'] for row in spine['unassigned']] == ['Zorawar Trade Notes']
    for children in spine['children'].values():
        assert all(not str(child['title']).casefold().startswith(('unit', 'part'))
                   for child in children)
