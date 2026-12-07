"""Tests for Step 2 Stage 1B Station B: ourdata_builder.py

Standard library only. No network, no subprocess. Deterministic fixtures.
"""

import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ourdata_builder import (
    SCHEMA_VERSION,
    MENTION_TYPES,
    build_passage_map,
    build_claims,
    build_figure_refs,
    build_mention_index,
    build_ourdata,
    build_table_entries,
    detect_conflicts,
    detect_omissions,
    map_blocks_to_nodes,
    sha256_text,
    write_chapter_markdown,
)

ID_RE = re.compile(r'^(cla|men|tbl|fig|cnf|omt)_[0-9a-f]{32}$')

FIXTURE_PASSAGES = [
    {
        'block_id': 'blk-alpha-1', 'node_id': 'node-alpha', 'page': 1, 'page_number': 1,
        'start_char': 0, 'end_char': 22, 'raw_text': 'Madhya Pradesh 1947 event',
        'raw_text_sha256': sha256_text('Madhya Pradesh 1947 event'),
        'sheet_start': 1, 'sheet_end': 1,
        'source_id': 'test-book-1', 'step0_job_id': 'job-1', 'book_title': 'Test Book',
        'edition': '1st Edition', 'edition_status': 'OBSERVED',
        'source_pdf_sha256': 'a' * 64, 'book_md_sha256': 'b' * 64, 'pages_sha256': 'c' * 64,
        'disposition': 'PLACED', 'printed_page': '1',
    },
    {
        'block_id': 'blk-beta-1', 'node_id': 'node-beta', 'page': 1, 'page_number': 1,
        'start_char': 23, 'end_char': 41, 'raw_text': 'formed on 1 November 1956',
        'raw_text_sha256': sha256_text('formed on 1 November 1956'),
        'sheet_start': 1, 'sheet_end': 1,
        'source_id': 'test-book-1', 'step0_job_id': 'job-1', 'book_title': 'Test Book',
        'edition': '1st Edition', 'edition_status': 'OBSERVED',
        'source_pdf_sha256': 'a' * 64, 'book_md_sha256': 'b' * 64, 'pages_sha256': 'c' * 64,
        'disposition': 'PLACED', 'printed_page': '1',
    },
    {
        'block_id': 'blk-gamma-1', 'node_id': '', 'page': 4, 'page_number': 4,
        'start_char': 100, 'end_char': 115, 'raw_text': 'unplaced block here',
        'raw_text_sha256': sha256_text('unplaced block here'),
        'sheet_start': 9, 'sheet_end': 9,
        'source_id': 'test-book-1', 'step0_job_id': 'job-1', 'book_title': 'Test Book',
        'edition': '1st Edition', 'edition_status': 'OBSERVED',
        'source_pdf_sha256': 'a' * 64, 'book_md_sha256': 'b' * 64, 'pages_sha256': 'c' * 64,
        'disposition': 'EXCLUDED_WITH_REASON', 'printed_page': '4',
    },
    {
        'block_id': 'blk-table-1', 'node_id': 'node-alpha', 'page': 2, 'page_number': 2,
        'start_char': 200, 'end_char': 240,
        'raw_text': 'Item | Price | Qty\nRice | 30 | 5\nWheat | 25 | 10',
        'raw_text_sha256': sha256_text('Item | Price | Qty\nRice | 30 | 5\nWheat | 25 | 10'),
        'sheet_start': 2, 'sheet_end': 2,
        'source_id': 'test-book-1', 'step0_job_id': 'job-1', 'book_title': 'Test Book',
        'edition': '1st Edition', 'edition_status': 'OBSERVED',
        'source_pdf_sha256': 'a' * 64, 'book_md_sha256': 'b' * 64, 'pages_sha256': 'c' * 64,
        'disposition': 'PLACED', 'printed_page': '2',
    },
    {
        'block_id': 'blk-figure-1', 'node_id': 'node-alpha', 'page': 3, 'page_number': 3,
        'start_char': 300, 'end_char': 340,
        'raw_text': 'See [FIGURE: maps/mp-district.svg] for the boundary detail.',
        'raw_text_sha256': sha256_text('See [FIGURE: maps/mp-district.svg] for the boundary detail.'),
        'sheet_start': 3, 'sheet_end': 3,
        'source_id': 'test-book-1', 'step0_job_id': 'job-1', 'book_title': 'Test Book',
        'edition': '1st Edition', 'edition_status': 'OBSERVED',
        'source_pdf_sha256': 'a' * 64, 'book_md_sha256': 'b' * 64, 'pages_sha256': 'c' * 64,
        'disposition': 'PLACED', 'printed_page': '3',
    },
]

FIXTURE_SKELETON = {
    'schema_version': 'step1.skeleton.v1',
    'nodes': [
        {'id': 'node-alpha', 'level': 1, 'status': 'COVERED',
         'source_map': [{'sheet_start': 1, 'sheet_end': 5}]},
        {'id': 'node-beta', 'level': 2, 'status': 'COVERED', 'parent_id': 'node-alpha',
         'source_map': [{'sheet_start': 1, 'sheet_end': 3}]},
        {'id': 'node-gap', 'level': 1, 'status': 'GAP', 'source_map': []},
        {'id': 'node-legacy', 'level': 1, 'status': 'LEGACY_REFERENCE', 'source_map': []},
    ],
}

FIXTURE_ACCEPTANCE = {
    'accepted_skeleton_sha256': 'a' * 64,
    'source_manifest_sha256': 'b' * 64,
    'source_toc_sha256': 'c' * 64,
    'toc_evidence_sha256': 'd' * 64,
    'accepted_at': '2026-01-01T00:00:00Z',
    'accepted_by': 'Owner',
}

CLAIM_FIELDS = ('claim_id', 'block_id', 'node_id', 'text_span', 'text_hash',
                'page', 'sheet_range_start', 'sheet_range_end')


def _claim(claim_id, block_id, node_id, text_span, page=1, sheet_start=1, sheet_end=1):
    return {
        'claim_id': claim_id,
        'block_id': block_id,
        'node_id': node_id,
        'text_span': text_span,
        'text_hash': sha256_text(text_span),
        'page': page,
        'sheet_range_start': sheet_start,
        'sheet_range_end': sheet_end,
    }


class NoDashConstraint(unittest.TestCase):
    def test_source_file_has_no_dash_characters(self):
        source = Path(__file__).resolve().parent.parent / 'ourdata_builder.py'
        content = source.read_text(encoding='utf-8')
        self.assertEqual(content.count('\u2014'), 0, 'em-dash found in source')
        self.assertEqual(content.count('\u2013'), 0, 'en-dash found in source')


class TestBuildPassageMap(unittest.TestCase):
    def test_groups_by_node_id_preserving_order(self):
        passage_map = build_passage_map(FIXTURE_PASSAGES)
        self.assertEqual(set(passage_map.keys()), {'node-alpha', 'node-beta', ''})
        self.assertEqual([p['block_id'] for p in passage_map['node-alpha']],
                         ['blk-alpha-1', 'blk-table-1', 'blk-figure-1'])
        self.assertEqual([p['block_id'] for p in passage_map['node-beta']], ['blk-beta-1'])
        self.assertEqual([p['block_id'] for p in passage_map['']], ['blk-gamma-1'])

    def test_empty_input(self):
        self.assertEqual(build_passage_map([]), {})


class TestMapBlocksToNodes(unittest.TestCase):
    def test_maps_to_deepest_covered_node(self):
        node_map = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        # sheet 1 is covered by node-alpha (level 1) and node-beta (level 2) -> deepest is node-beta
        self.assertEqual(node_map['blk-alpha-1'], 'node-beta')
        self.assertEqual(node_map['blk-beta-1'], 'node-beta')
        self.assertEqual(node_map['blk-table-1'], 'node-beta')  # sheet 2 within node-beta range 1-3
        self.assertEqual(node_map['blk-figure-1'], 'node-beta')  # sheet 3 within node-beta range 1-3
        # sheet 9 covered by no COVERED node
        self.assertEqual(node_map['blk-gamma-1'], '')

    def test_gap_and_legacy_nodes_are_not_targets(self):
        skeleton = json.loads(json.dumps(FIXTURE_SKELETON))
        # make node-alpha GAP so only node-beta (level 2, sheets 1-3) remains COVERED
        skeleton['nodes'][0]['status'] = 'GAP'
        node_map = map_blocks_to_nodes(FIXTURE_PASSAGES, skeleton)
        self.assertEqual(node_map['blk-alpha-1'], 'node-beta')
        self.assertEqual(node_map['blk-table-1'], 'node-beta')  # sheet 2 within node-beta range 1-3
        self.assertEqual(node_map['blk-gamma-1'], '')  # sheet 9 covered by no COVERED node

    def test_deterministic(self):
        first = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        second = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        self.assertEqual(first, second)


class TestBuildClaims(unittest.TestCase):
    def test_claim_structure_and_fields(self):
        node_map = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        claims = build_claims(FIXTURE_PASSAGES, node_map)
        self.assertEqual(len(claims), len(FIXTURE_PASSAGES))
        for claim in claims:
            self.assertEqual(set(claim.keys()), set(CLAIM_FIELDS))
            self.assertTrue(ID_RE.match(claim['claim_id']), 'bad claim_id: ' + claim['claim_id'])
            self.assertEqual(claim['text_hash'], sha256_text(claim['text_span']))
            self.assertTrue(claim['text_span'])  # verbatim, non-empty

    def test_text_span_is_verbatim(self):
        node_map = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        claims = build_claims(FIXTURE_PASSAGES, node_map)
        by_block = {c['block_id']: c for c in claims}
        self.assertEqual(by_block['blk-beta-1']['text_span'], 'formed on 1 November 1956')
        self.assertEqual(by_block['blk-figure-1']['text_span'],
                         'See [FIGURE: maps/mp-district.svg] for the boundary detail.')

    def test_node_id_comes_from_node_map(self):
        node_map = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        claims = build_claims(FIXTURE_PASSAGES, node_map)
        self.assertEqual({c['block_id']: c['node_id'] for c in claims}, node_map)

    def test_deterministic(self):
        node_map = map_blocks_to_nodes(FIXTURE_PASSAGES, FIXTURE_SKELETON)
        first = build_claims(FIXTURE_PASSAGES, node_map)
        second = build_claims(FIXTURE_PASSAGES, node_map)
        self.assertEqual(first, second)


class TestBuildMentionIndex(unittest.TestCase):
    def test_indexes_dates_names_numbers(self):
        claims = [_claim('cla-x', 'blk-1', 'node-1',
                         'Madhya Pradesh was formed on 1 November 1956. Population 70 million.')]
        index = build_mention_index(claims)
        self.assertEqual(set(index.keys()), {'date', 'name', 'number'})
        dates = [m['mention_text'] for m in index['date']]
        self.assertIn('1 November 1956', dates)
        names = [m['mention_text'] for m in index['name']]
        self.assertIn('Madhya Pradesh', names)
        numbers = [m['mention_text'] for m in index['number']]
        self.assertIn('70', numbers)

    def test_mention_structure(self):
        claims = [_claim('cla-x', 'blk-1', 'node-1', 'Madhya Pradesh 1947')]
        index = build_mention_index(claims)
        for mention_type in MENTION_TYPES:
            for mention in index[mention_type]:
                self.assertEqual(set(mention.keys()),
                                 {'mention_id', 'claim_id', 'mention_type', 'mention_text', 'char_start', 'char_end'})
                self.assertTrue(ID_RE.match(mention['mention_id']))
                self.assertEqual(mention['claim_id'], 'cla-x')
                self.assertEqual(mention['mention_type'], mention_type)
                self.assertEqual(mention['mention_text'], claims[0]['text_span'][mention['char_start']:mention['char_end']])

    def test_spans_do_not_overlap(self):
        claims = [_claim('cla-x', 'blk-1', 'node-1', '1 November 1956 and 70 million')]
        index = build_mention_index(claims)
        spans = []
        for mention_type in MENTION_TYPES:
            for mention in index[mention_type]:
                spans.append((mention['char_start'], mention['char_end']))
        for i in range(len(spans)):
            for j in range(i + 1, len(spans)):
                a, b = spans[i], spans[j]
                self.assertFalse(a[0] < b[1] and b[0] < a[1], 'overlapping spans: ' + str(spans))

    def test_empty_claims(self):
        self.assertEqual(build_mention_index([]), {'date': [], 'name': [], 'number': []})


class TestBuildTableEntries(unittest.TestCase):
    def test_extracts_pipe_table(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-table-1']
        tables = build_table_entries(passages)
        self.assertEqual(len(tables), 1)
        table = tables[0]
        self.assertTrue(ID_RE.match(table['table_id']))
        self.assertEqual(table['block_id'], 'blk-table-1')
        self.assertEqual(table['table_text'], 'Item | Price | Qty\nRice | 30 | 5\nWheat | 25 | 10')
        self.assertEqual(table['text_hash'], sha256_text(table['table_text']))
        self.assertEqual(table['row_count'], 3)
        self.assertEqual(table['col_count'], 3)

    def test_extracts_tab_table(self):
        passages = [{'block_id': 'blk-tab', 'page': 1, 'page_number': 1,
                     'start_char': 0, 'end_char': 9,
                     'text': 'A\tB\tC\n1\t2\t3', 'sheet_start': 1, 'sheet_end': 1}]
        tables = build_table_entries(passages)
        self.assertEqual(len(tables), 1)
        self.assertEqual(tables[0]['row_count'], 2)
        self.assertEqual(tables[0]['col_count'], 3)

    def test_skips_non_table_passage(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-alpha-1']
        self.assertEqual(build_table_entries(passages), [])

    def test_deterministic(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-table-1']
        self.assertEqual(build_table_entries(passages), build_table_entries(passages))


class TestBuildFigureRefs(unittest.TestCase):
    def test_extracts_figure_token(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-figure-1']
        figures = build_figure_refs(passages)
        self.assertEqual(len(figures), 1)
        figure = figures[0]
        self.assertTrue(ID_RE.match(figure['fig_id']))
        self.assertEqual(figure['block_id'], 'blk-figure-1')
        self.assertEqual(figure['figure_token'], '[FIGURE: maps/mp-district.svg]')
        self.assertEqual(figure['figure_path'], 'maps/mp-district.svg')
        self.assertEqual(figure['text_hash'], sha256_text(figure['figure_token']))

    def test_multiple_figures_in_one_passage(self):
        passages = [{'block_id': 'blk-2fig', 'page': 1, 'page_number': 1,
                     'start_char': 0, 'end_char': 60,
                     'text': '[FIGURE: img/one.svg] text [FIGURE: img/two.svg] end',
                     'sheet_start': 1, 'sheet_end': 1}]
        figures = build_figure_refs(passages)
        self.assertEqual(len(figures), 2)
        self.assertEqual(figures[0]['figure_token'], '[FIGURE: img/one.svg]')
        self.assertEqual(figures[1]['figure_token'], '[FIGURE: img/two.svg]')
        self.assertNotEqual(figures[0]['fig_id'], figures[1]['fig_id'])

    def test_skips_passage_without_figure(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-alpha-1']
        self.assertEqual(build_figure_refs(passages), [])


class TestDetectConflicts(unittest.TestCase):
    def test_finds_conflict_without_choosing_winner(self):
        claims = [
            _claim('cla-a', 'blk-1', 'node-1', 'Battle of Plassey fought in 1757'),
            _claim('cla-b', 'blk-2', 'node-1', 'Battle of Plassey fought in 1764'),
        ]
        conflicts = detect_conflicts(claims)
        self.assertEqual(len(conflicts), 1)
        conflict = conflicts[0]
        self.assertTrue(ID_RE.match(conflict['conflict_id']))
        self.assertEqual(set(conflict.keys()),
                         {'conflict_id', 'claim_id_1', 'claim_id_2', 'node_id', 'entity',
                          'conflicting_field', 'value_1', 'value_2', 'page_1', 'page_2'})
        self.assertIn(conflict['conflicting_field'], MENTION_TYPES)
        self.assertEqual(conflict['conflicting_field'], 'date')
        self.assertEqual({conflict['claim_id_1'], conflict['claim_id_2']}, {'cla-a', 'cla-b'})
        self.assertEqual({conflict['value_1'], conflict['value_2']}, {'1757', '1764'})
        # both readings recorded, no winner field present
        self.assertNotIn('winner', conflict)
        self.assertNotIn('resolution', conflict)

    def test_same_entity_same_value_no_conflict(self):
        claims = [
            _claim('cla-a', 'blk-1', 'node-1', 'Madhya Pradesh formed in 1956'),
            _claim('cla-b', 'blk-2', 'node-1', 'Madhya Pradesh was formed in 1956 after reorganisation'),
        ]
        self.assertEqual(detect_conflicts(claims), [])

    def test_same_entity_across_nodes_no_conflict(self):
        claims = [
            _claim('cla-a', 'blk-1', 'node-1', 'Battle of Plassey fought in 1757'),
            _claim('cla-b', 'blk-2', 'node-2', 'Battle of Plassey fought in 1764'),
        ]
        self.assertEqual(detect_conflicts(claims), [])

    def test_different_entities_no_conflict(self):
        claims = [
            _claim('cla-a', 'blk-1', 'node-1', 'Madhya Pradesh 1947'),
            _claim('cla-b', 'blk-2', 'node-1', 'Chhattisgarh 2000'),
        ]
        self.assertEqual(detect_conflicts(claims), [])

    def test_deterministic(self):
        claims = [
            _claim('cla-a', 'blk-1', 'node-1', 'Chief Minister Shivraj Singh on 1 November 1956'),
            _claim('cla-b', 'blk-2', 'node-1', 'Chief Minister Shivraj Singh on 1 November 1956. Extra note.'),
        ]
        self.assertEqual(detect_conflicts(claims), detect_conflicts(claims))


class TestDetectOmissions(unittest.TestCase):
    def test_finds_unplaced_passage_and_uncovered_node(self):
        # Only an unmapped sheet-9 passage: every COVERED node is uncovered.
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-gamma-1']
        node_map = map_blocks_to_nodes(passages, FIXTURE_SKELETON)
        omissions = detect_omissions(passages, FIXTURE_SKELETON, node_map)
        types = {o['type'] for o in omissions}
        self.assertIn('unplaced_block', types)
        self.assertIn('uncovered_node', types)
        unplaced = [o for o in omissions if o['type'] == 'unplaced_block']
        self.assertEqual(len(unplaced), 1)
        self.assertEqual(unplaced[0]['block_id'], 'blk-gamma-1')
        self.assertEqual(unplaced[0]['reason'], 'block not mapped to any COVERED node')
        uncovered = sorted(o['node_id'] for o in omissions if o['type'] == 'uncovered_node')
        self.assertEqual(uncovered, ['node-alpha', 'node-beta'])
        for o in omissions:
            if o['type'] == 'uncovered_node':
                self.assertEqual(o['reason'], 'COVERED node has no passages mapped to it')

    def test_gap_and_legacy_nodes_not_reported(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-alpha-1']
        node_map = map_blocks_to_nodes(passages, FIXTURE_SKELETON)
        omissions = detect_omissions(passages, FIXTURE_SKELETON, node_map)
        node_ids = {o.get('node_id') for o in omissions if o.get('node_id')}
        self.assertNotIn('node-gap', node_ids)
        self.assertNotIn('node-legacy', node_ids)

    def test_omission_structure(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] == 'blk-gamma-1']
        node_map = map_blocks_to_nodes(passages, FIXTURE_SKELETON)
        omissions = detect_omissions(passages, FIXTURE_SKELETON, node_map)
        for omission in omissions:
            self.assertTrue(ID_RE.match(omission['omission_id']))
            self.assertIn(omission['type'], ('unplaced_block', 'uncovered_node'))
            self.assertIsInstance(omission['reason'], str)

    def test_deterministic(self):
        passages = [p for p in FIXTURE_PASSAGES if p['block_id'] != 'blk-beta-1']
        node_map = map_blocks_to_nodes(passages, FIXTURE_SKELETON)
        self.assertEqual(detect_omissions(passages, FIXTURE_SKELETON, node_map),
                         detect_omissions(passages, FIXTURE_SKELETON, node_map))


class TestBuildOurData(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.output = self.work / 'our_data.json'

    def test_complete_output_and_counts(self):
        result = build_ourdata(FIXTURE_PASSAGES, FIXTURE_SKELETON, FIXTURE_ACCEPTANCE, self.output)
        self.assertEqual(set(result.keys()),
                         {'total_claims', 'total_mentions', 'total_tables',
                          'total_figures', 'total_conflicts', 'total_omissions', 'total_placements',
                          'topic_accounting', 'book_accounting', 'restore_evidence_count'})
        self.assertEqual(result['total_claims'], len(FIXTURE_PASSAGES))
        self.assertEqual(result['total_mentions'], 7)
        self.assertEqual(result['total_tables'], 1)
        self.assertEqual(result['total_figures'], 1)
        self.assertEqual(result['total_conflicts'], 0)
        self.assertEqual(result['total_omissions'], 2)
        self.assertEqual(result['total_placements'], 5)
        self.assertIn('node-beta', result['topic_accounting'])
        self.assertIn('test-book-1', result['book_accounting'])
        self.assertEqual(result['restore_evidence_count'], 5)
        self.assertTrue(self.output.is_file())

    def test_written_json_is_valid_and_deterministic(self):
        build_ourdata(FIXTURE_PASSAGES, FIXTURE_SKELETON, FIXTURE_ACCEPTANCE, self.output)
        data = json.loads(self.output.read_text(encoding='utf-8'))
        self.assertEqual(data['schema_version'], SCHEMA_VERSION)
        expected_keys = {'schema_version', 'generated_at', 'acceptance_status', 'is_accepted',
                         'independent_acceptance', 'owner_acceptance', 'step3_status',
                         'step1', 'books', 'nodes', 'placements', 'claims', 'mention_index',
                         'tables', 'figures', 'conflicts', 'omissions', 'gaps', 'validation',
                         'evidence_sha256', 'counts', 'restore_evidence'}
        self.assertTrue(expected_keys.issubset(set(data.keys())))
        self.assertEqual(data['acceptance_status'], 'PENDING_M4_REVIEW')
        self.assertEqual(data['is_accepted'], False)
        self.assertEqual(data['independent_acceptance'], 'PENDING')
        self.assertEqual(data['owner_acceptance'], 'PENDING')
        self.assertEqual(data['step3_status'], 'HELD_STEP3')
        self.assertEqual(data['counts'], {
            'total_claims': len(FIXTURE_PASSAGES),
            'total_mentions': 7,
            'total_tables': 1,
            'total_figures': 1,
            'total_conflicts': 0,
            'total_omissions': 2,
            'total_placements': 5,
            'topic_accounting': {'node-beta': 4},
            'book_accounting': {'test-book-1': 5},
        })
        self.assertEqual(len(data['restore_evidence']), 5)
        second = self.work / 'second.json'
        build_ourdata(FIXTURE_PASSAGES, FIXTURE_SKELETON, FIXTURE_ACCEPTANCE, second)
        # generated_at is wall-clock time; determinism applies to everything else.
        first_data = json.loads(self.output.read_text(encoding='utf-8'))
        second_data = json.loads(second.read_text(encoding='utf-8'))
        first_data.pop('generated_at')
        second_data.pop('generated_at')
        self.assertEqual(first_data, second_data)

    def test_claims_have_text_hash_of_verbatim_span(self):
        build_ourdata(FIXTURE_PASSAGES, FIXTURE_SKELETON, FIXTURE_ACCEPTANCE, self.output)
        data = json.loads(self.output.read_text(encoding='utf-8'))
        for claim in data['claims']:
            self.assertEqual(claim['text_hash'], sha256_text(claim['text_span']))


class TestWriteChapterMarkdown(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.output = self.work / 'chapter.md'
        claims = [
            _claim('cla-a', 'blk-a', 'node-alpha', 'Madhya Pradesh 1947 event', page=1, sheet_start=1, sheet_end=1),
            _claim('cla-b', 'blk-b', 'node-alpha', 'formed on 1 November 1956', page=1, sheet_start=1, sheet_end=1),
            _claim('cla-c', 'blk-c', 'node-beta', 'Conflicting 1 November 1956 reading', page=2, sheet_start=1, sheet_end=1),
        ]
        conflicts = [
            {'conflict_id': 'cnf_' + 'a' * 32, 'claim_id_1': 'cla-b', 'claim_id_2': 'cla-c',
             'conflicting_field': 'date', 'value_1': '1 November 1956', 'value_2': '1 November 1956',
             'page_1': 1, 'page_2': 2},
        ]
        omissions = [
            {'omission_id': 'omt_' + 'b' * 32, 'type': 'unplaced_block', 'block_id': 'blk-x',
             'node_id': '', 'reason': 'block not mapped to any COVERED node'},
        ]
        self.our_data = {
            'schema_version': SCHEMA_VERSION,
            'claims': claims,
            'conflicts': conflicts,
            'omissions': omissions,
            'counts': {'total_claims': 3, 'total_mentions': 0, 'total_tables': 0,
                       'total_figures': 0, 'total_conflicts': 1, 'total_omissions': 1},
        }

    def test_writes_header_and_sections(self):
        write_chapter_markdown(self.our_data, self.output)
        content = self.output.read_text(encoding='utf-8')
        self.assertIn('# Chapter Placement - Our Data', content)
        self.assertIn('total_claims: 3', content)
        self.assertIn('## Node node-alpha', content)
        self.assertIn('## Node node-beta', content)
        self.assertIn('### Block blk-a', content)
        self.assertIn('## Conflict Register', content)
        self.assertIn('## Omission Register', content)

    def test_preserves_text_verbatim(self):
        write_chapter_markdown(self.our_data, self.output)
        content = self.output.read_text(encoding='utf-8')
        self.assertIn('Madhya Pradesh 1947 event', content)
        self.assertIn('formed on 1 November 1956', content)
        self.assertIn('Conflicting 1 November 1956 reading', content)

    def test_no_dash_characters_in_output(self):
        write_chapter_markdown(self.our_data, self.output)
        content = self.output.read_text(encoding='utf-8')
        self.assertEqual(content.count('\u2014'), 0)
        self.assertEqual(content.count('\u2013'), 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)