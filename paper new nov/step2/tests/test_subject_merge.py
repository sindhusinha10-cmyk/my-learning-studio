"""Subject merge: union per-book registers, keep provenance, name missing books."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step2 import subject_merge as sm


def _register(book_id, claims, placements, nodes):
    return {
        'schema_version': 'step2.ourdata.v1',
        'book_id': book_id,
        'claims': claims,
        'placements': placements,
        'nodes': nodes,
        'books': [{'book_id': book_id, 'step0_job_ids': ['job-' + book_id]}],
        'mention_index': {'date': [{'value': '1857'}], 'name': [], 'number': []},
        'tables': [], 'figures': [], 'conflicts': [], 'omissions': [], 'gaps': [],
        'acceptance_status': 'PENDING_M4_REVIEW',
        'step3_status': 'HELD_STEP3',
        'step1': {'accepted_skeleton_sha256': 'abc'},
        'evidence_sha256': 'sha-' + book_id,
    }


def _write(root, book_id, payload):
    folder = root / book_id
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'our_data.json').write_text(json.dumps(payload), encoding='utf-8')


def test_merge_unions_records_and_keeps_provenance(tmp_path):
    _write(tmp_path, 'book-a', _register(
        'book-a',
        [{'claim_id': 'c1', 'book_id': 'book-a', 'node_id': 'n1', 'page': 4}],
        [{'placement_id': 'p1', 'book_id': 'book-a', 'node_id': 'n1'}],
        [{'id': 'n1', 'status': 'COVERED'}, {'id': 'n2', 'status': 'GAP'}]))
    _write(tmp_path, 'book-b', _register(
        'book-b',
        [{'claim_id': 'c2', 'book_id': 'book-b', 'node_id': 'n2', 'page': 9}],
        [{'placement_id': 'p2', 'book_id': 'book-b', 'node_id': 'n2'}],
        [{'id': 'n1', 'status': 'GAP'}, {'id': 'n2', 'status': 'COVERED'}]))

    merged = sm.merge_books(['book-a', 'book-b'], tmp_path, acceptance={})

    assert [claim['claim_id'] for claim in merged['claims']] == ['c1', 'c2']
    assert merged['counts']['total_claims'] == 2
    assert merged['counts']['total_placements'] == 2
    assert merged['counts']['nodes_covered'] == 2
    assert merged['counts']['total_books'] == 2
    assert merged['missing_book_ids'] == []
    assert [node['id'] for node in merged['nodes']] == ['n1', 'n2']
    assert all(node['status'] == 'COVERED' for node in merged['nodes'])
    assert merged['step3_status'] == 'HELD_STEP3'
    assert merged['is_accepted'] is False
    assert merged['evidence_sha256']
    assert merged['mention_index']['date'] == [{'value': '1857'}]


def test_missing_book_is_named_not_silently_dropped(tmp_path):
    _write(tmp_path, 'book-a', _register('book-a', [], [], [{'id': 'n1', 'status': 'COVERED'}]))
    merged = sm.merge_books(['book-a', 'book-z'], tmp_path)
    assert merged['book_ids'] == ['book-a']
    assert merged['missing_book_ids'] == ['book-z']
    assert merged['counts']['total_books_missing'] == 1


def test_no_registers_at_all_is_an_error(tmp_path):
    try:
        sm.merge_books(['book-a'], tmp_path)
    except sm.SubjectMergeError as error:
        assert 'our_data.json' in str(error)
    else:
        raise AssertionError('an empty merge must not look like evidence')


def test_accepted_skeleton_nodes_carry_coverage(tmp_path):
    _write(tmp_path, 'book-a', _register(
        'book-a',
        [{'claim_id': 'c1', 'book_id': 'book-a', 'node_id': 'n1', 'page': 4}],
        [{'placement_id': 'p1', 'book_id': 'book-a', 'node_id': 'n1'}],
        []))
    nodes = [{'id': 'n1', 'title': 'Plassey', 'level': 1},
             {'id': 'n2', 'title': 'Revolt of 1857', 'level': 1}]
    merged = sm.merge_books(['book-a'], tmp_path, nodes=nodes)
    by_id = {node['id']: node for node in merged['nodes']}
    assert by_id['n1']['status'] == 'COVERED'
    assert by_id['n1']['books'] == ['book-a']
    assert by_id['n1']['title'] == 'Plassey'
    assert by_id['n2']['status'] == 'GAP'
    assert merged['counts']['total_nodes'] == 2
    assert merged['counts']['nodes_covered'] == 1


def test_written_subject_round_trips_without_dashes(tmp_path):
    _write(tmp_path, 'book-a', _register('book-a', [], [], [{'id': 'n1', 'status': 'COVERED'}]))
    merged = sm.merge_books(['book-a'], tmp_path)
    target = sm.write_subject(merged, tmp_path / 'subject' / 'our_data.json')
    text = target.read_text(encoding='utf-8')
    assert chr(8211) not in text
    assert chr(8212) not in text
    assert json.loads(text)['evidence_sha256'] == merged['evidence_sha256']
