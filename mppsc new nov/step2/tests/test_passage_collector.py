"""Tests for Step 2 Stage 1A Station A: passage_collector.py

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

from passage_collector import (
    ACCEPTED_STATUS,
    build_passage_map,
    collect_passages,
    extract_passages,
    find_accepted_station,
    load_skeleton,
    verify_reconstruction,
    write_passages_jsonl,
)

BLOCK_ID_RE = re.compile(r'^blk_[0-9a-f]{32}$')

FIXTURE_BOOK_MD = """# Station 1A Test Book

<!-- source:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef sheet:1 -->
<a id="sheet-00001"></a>
## PDF sheet 1

Page one content: hyphen - test, digit 7, negation: not false.
Devanagari: prarambhik bharat - prachin kal.

## PDF sheet 2

Page two content: table row 1 | row 2 | row 3 stays one block.
More negations: never and none.
"""

FIXTURE_PAGES = {
    'pages': [
        {'page': 1, 'printed_label': None, 'native_chars': 100, 'route': 'NATIVE', 'flags': []},
        {'page': 2, 'printed_label': None, 'native_chars': 100, 'route': 'NATIVE', 'flags': []},
    ]
}

FIXTURE_SKELETON = {
    'schema_version': 'step1.skeleton.v1',
    'acceptance_status': 'ACCEPTED_M4',
    'is_accepted_toc': True,
    'nodes': [
        {
            'id': 'node-alpha',
            'book_id': 'book-1',
            'title': 'Chapter One',
            'level': 1,
            'status': 'COVERED',
            'source_map': [
                {'book_id': 'book-1', 'sheet_start': 1, 'sheet_end': 2,
                 'printed_label': None, 'md_rel': 'book.md'}
            ],
        }
    ],
}

# Test metadata for new API
FIXTURE_META = {
    'source_id': 'test-book-1',
    'step0_job_id': 'job_test123',
    'book_title': 'Test Book',
    'edition': '1st Edition',
    'edition_status': 'OBSERVED',
    'source_pdf_sha256': 'a' * 64,
    'book_md_sha256': 'b' * 64,
    'pages_sha256': 'c' * 64,
}


def _make_station(root, acceptance_status=ACCEPTED_STATUS, is_accepted_toc=True,
                  skeleton=None, tamper_hashes=False):
    """Write a station directory under root/accepted/ and return its path."""
    station = root / 'accepted' / 'station-alpha'
    station.mkdir(parents=True)
    skeleton = skeleton if skeleton is not None else FIXTURE_SKELETON
    skeleton_path = station / 'skeleton.json'
    skeleton_path.write_text(json.dumps(skeleton, ensure_ascii=False, indent=2,
                                        sort_keys=True), encoding='utf-8')
    (station / 'toc.json').write_text('{}', encoding='utf-8')
    (station / 'manifest.json').write_text('{}', encoding='utf-8')
    acceptance = {
        'acceptance_status': acceptance_status,
        'is_accepted_toc': is_accepted_toc,
        'skeleton_sha256': hashlib.sha256(skeleton_path.read_bytes()).hexdigest(),
        'toc_sha256': hashlib.sha256((station / 'toc.json').read_bytes()).hexdigest(),
    }
    if tamper_hashes:
        acceptance['skeleton_sha256'] = '0' * 64
        acceptance['toc_sha256'] = 'f' * 64
    (station / 'acceptance.json').write_text(json.dumps(acceptance), encoding='utf-8')
    return station


class TestFindAcceptedStation(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def test_missing_accepted_directory_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            find_accepted_station(self.root)

    def test_empty_accepted_directory_raises_file_not_found(self):
        (self.root / 'accepted').mkdir()
        with self.assertRaises(FileNotFoundError):
            find_accepted_station(self.root)

    def test_station_missing_files_raises_value_error(self):
        station = self.root / 'accepted' / 's1'
        station.mkdir(parents=True)
        (station / 'skeleton.json').write_text('{}', encoding='utf-8')
        with self.assertRaises(ValueError):
            find_accepted_station(self.root)

    def test_wrong_acceptance_status_raises_value_error(self):
        _make_station(self.root, acceptance_status='PENDING_M4_REVIEW')
        with self.assertRaises(ValueError):
            find_accepted_station(self.root)

    def test_toc_not_accepted_raises_value_error(self):
        _make_station(self.root, is_accepted_toc=False)
        with self.assertRaises(ValueError):
            find_accepted_station(self.root)

    def test_hash_mismatch_raises_value_error(self):
        _make_station(self.root, tamper_hashes=True)
        with self.assertRaises(ValueError):
            find_accepted_station(self.root)

    def test_valid_station_returns_path(self):
        station = _make_station(self.root)
        result = find_accepted_station(self.root)
        self.assertEqual(result, station)
        self.assertTrue(result.is_dir())


class TestExtractPassages(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.book_md = self.work / 'book.md'
        self.book_md.write_text(FIXTURE_BOOK_MD, encoding='utf-8')
        self.pages_json = self.work / 'pages.json'
        self.pages_json.write_text(json.dumps(FIXTURE_PAGES), encoding='utf-8')
        self.text = self.book_md.read_text(encoding='utf-8')
        self.first_marker = self.text.index('## PDF sheet 1')
        self.second_marker = self.text.index('## PDF sheet 2')

    def _expected_block_id(self, node_id, page, start, end):
        material = json.dumps([str(node_id), int(page), int(start), int(end)],
                              ensure_ascii=False, sort_keys=True, separators=(',', ':'))
        return 'blk_' + hashlib.sha256(material.encode('utf-8')).hexdigest()[:32]

    def test_passage_count_page_numbers_and_order(self):
        passages = extract_passages(FIXTURE_SKELETON, self.book_md, self.pages_json, **FIXTURE_META)
        self.assertEqual(len(passages), 2)
        self.assertEqual([p['page_number'] for p in passages], [1, 2])
        self.assertEqual(passages, sorted(passages,
                                          key=lambda p: (p['page_number'], p['start_char'])))

    def test_block_ids_format_and_determinism(self):
        passages = extract_passages(FIXTURE_SKELETON, self.book_md, self.pages_json, **FIXTURE_META)
        again = extract_passages(FIXTURE_SKELETON, self.book_md, self.pages_json, **FIXTURE_META)
        self.assertEqual(passages, again)
        for passage in passages:
            self.assertTrue(BLOCK_ID_RE.match(passage['block_id']),
                            'bad block id: ' + passage['block_id'])
        self.assertEqual(passages[0]['block_id'],
                         self._expected_block_id('node-alpha', 1, 0, self.second_marker))
        self.assertEqual(passages[1]['block_id'],
                         self._expected_block_id('node-alpha', 2, self.second_marker,
                                                 len(self.text)))

    def test_node_id_sheet_range_and_verbatim_text(self):
        passages = extract_passages(FIXTURE_SKELETON, self.book_md, self.pages_json, **FIXTURE_META)
        for passage in passages:
            self.assertEqual(passage['node_id'], 'node-alpha')
            self.assertEqual(passage['sheet_start'], 1)
            self.assertEqual(passage['sheet_end'], 2)
            self.assertEqual(passage['raw_text'], self.text[passage['char_start']:passage['char_end']])
            self.assertEqual(passage['raw_text_sha256'],
                             hashlib.sha256(passage['raw_text'].encode('utf-8')).hexdigest())
        self.assertEqual(passages[0]['char_start'], 0)
        self.assertEqual(passages[0]['char_end'], self.second_marker)
        self.assertEqual(passages[1]['char_start'], self.second_marker)
        self.assertEqual(passages[1]['char_end'], len(self.text))

    def test_devanagari_and_hyphens_survive_verbatim(self):
        passages = extract_passages(FIXTURE_SKELETON, self.book_md, self.pages_json, **FIXTURE_META)
        joined = ''.join(p['raw_text'] for p in passages)
        self.assertEqual(joined, self.text)
        self.assertIn('prarambhik bharat - prachin kal', joined)
        self.assertIn('hyphen - test', joined)
        self.assertIn('negation: not false', joined)
        self.assertIn('digit 7', joined)

    def test_uncovered_pages_get_empty_node_id(self):
        skeleton = json.loads(json.dumps(FIXTURE_SKELETON))
        skeleton['nodes'][0]['status'] = 'GAP'
        skeleton['nodes'][0]['source_map'] = []
        passages = extract_passages(skeleton, self.book_md, self.pages_json, **FIXTURE_META)
        self.assertEqual(len(passages), 2)
        for passage in passages:
            self.assertEqual(passage['node_id'], '')
            self.assertEqual(passage['sheet_start'], passage['page_number'])
            self.assertEqual(passage['sheet_end'], passage['page_number'])

    def test_missing_book_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            extract_passages(FIXTURE_SKELETON, self.work / 'missing.md', self.pages_json, **FIXTURE_META)

    def test_missing_pages_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            extract_passages(FIXTURE_SKELETON, self.book_md, self.work / 'missing.json', **FIXTURE_META)


class TestBuildPassageMap(unittest.TestCase):
    def test_groups_by_node_id_preserving_order(self):
        passages = [
            {'block_id': 'blk_a1', 'node_id': 'node-a', 'page_number': 1,
             'start_char': 0, 'end_char': 2, 'raw_text': 'ab', 'raw_text_sha256': 'x',
             'sheet_start': 1, 'sheet_end': 1},
            {'block_id': 'blk_b1', 'node_id': 'node-b', 'page_number': 1,
             'start_char': 0, 'end_char': 2, 'raw_text': 'cd', 'raw_text_sha256': 'y',
             'sheet_start': 1, 'sheet_end': 1},
            {'block_id': 'blk_a2', 'node_id': 'node-a', 'page_number': 2,
             'start_char': 3, 'end_char': 5, 'raw_text': 'ef', 'raw_text_sha256': 'z',
             'sheet_start': 2, 'sheet_end': 2},
        ]
        passage_map = build_passage_map(passages)
        self.assertEqual(set(passage_map.keys()), {'node-a', 'node-b'})
        self.assertEqual([p['block_id'] for p in passage_map['node-a']], ['blk_a1', 'blk_a2'])
        self.assertEqual([p['block_id'] for p in passage_map['node-b']], ['blk_b1'])

    def test_empty_input(self):
        self.assertEqual(build_passage_map([]), {})


class TestWritePassagesJsonl(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.passages = [
            {'block_id': 'blk_aaa', 'node_id': 'node-1', 'page_number': 1,
             'start_char': 0, 'end_char': 3, 'raw_text': 'abc',
             'raw_text_sha256': hashlib.sha256(b'abc').hexdigest(),
             'sheet_start': 1, 'sheet_end': 1},
            {'block_id': 'blk_bbb', 'node_id': 'node-1', 'page_number': 2,
             'start_char': 4, 'end_char': 7, 'raw_text': 'def',
             'raw_text_sha256': hashlib.sha256(b'def').hexdigest(),
             'sheet_start': 2, 'sheet_end': 2},
        ]

    def test_writes_valid_jsonl(self):
        output_path = self.work / 'passages.jsonl'
        write_passages_jsonl(self.passages, output_path)
        content = output_path.read_text(encoding='utf-8')
        self.assertTrue(content.endswith('\n'))
        lines = content.splitlines()
        self.assertEqual(len(lines), 2)
        for line, passage in zip(lines, self.passages):
            obj = json.loads(line)
            self.assertEqual(obj, passage)
            self.assertIn('block_id', obj)
            self.assertIn('node_id', obj)
            self.assertIn('raw_text_sha256', obj)

    def test_output_is_deterministic(self):
        out1 = self.work / 'one.jsonl'
        out2 = self.work / 'two.jsonl'
        write_passages_jsonl(self.passages, out1)
        write_passages_jsonl(self.passages, out2)
        self.assertEqual(out1.read_bytes(), out2.read_bytes())


class TestVerifyReconstruction(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.book_md = self.work / 'book.md'
        self.book_md.write_text(FIXTURE_BOOK_MD, encoding='utf-8')
        self.pages_json = self.work / 'pages.json'
        self.pages_json.write_text(json.dumps(FIXTURE_PAGES), encoding='utf-8')
        self.passages = extract_passages(FIXTURE_SKELETON, self.book_md, self.pages_json, **FIXTURE_META)

    def test_passes_for_known_book(self):
        verified, sha = verify_reconstruction(self.passages, self.book_md)
        self.assertTrue(verified)
        self.assertEqual(sha, hashlib.sha256(FIXTURE_BOOK_MD.encode('utf-8')).hexdigest())

    def test_fails_for_tampered_passage_text(self):
        tampered = [dict(passage) for passage in self.passages]
        tampered[0] = dict(tampered[0], raw_text=tampered[0]['raw_text'] + ' X')
        verified, sha = verify_reconstruction(tampered, self.book_md)
        self.assertFalse(verified)

    def test_fails_for_tampered_book(self):
        bad_book = self.work / 'bad.md'
        bad_book.write_text(FIXTURE_BOOK_MD + 'tampered tail', encoding='utf-8')
        verified, sha = verify_reconstruction(self.passages, bad_book)
        self.assertFalse(verified)

    def test_fails_for_empty_passages(self):
        verified, sha = verify_reconstruction([], self.book_md)
        self.assertFalse(verified)


class TestCollectPassages(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.root = self.work / 'runtime'
        self.root.mkdir()
        self.book_md = self.work / 'book.md'
        self.book_md.write_text(FIXTURE_BOOK_MD, encoding='utf-8')
        self.pages_json = self.work / 'pages.json'
        self.pages_json.write_text(json.dumps(FIXTURE_PAGES), encoding='utf-8')

    def test_end_to_end_counts_and_output(self):
        station = _make_station(self.root)
        output_path = self.work / 'out' / 'passages.jsonl'
        result = collect_passages(
            station, self.book_md, self.pages_json, output_path, **FIXTURE_META
        )
        self.assertEqual(set(result.keys()),
                         {'total_passages', 'nodes_covered', 'bytes_processed',
                          'reconstruction_verified', 'reconstruction_sha256', 'structural_ledger'})
        self.assertEqual(result['total_passages'], 2)
        self.assertEqual(result['nodes_covered'], 1)
        self.assertEqual(result['bytes_processed'],
                         len(self.book_md.read_text(encoding='utf-8').encode('utf-8')))
        self.assertTrue(result['reconstruction_verified'])
        self.assertTrue(output_path.is_file())

    def test_is_deterministic(self):
        station = _make_station(self.root)
        out1 = self.work / 'one.jsonl'
        out2 = self.work / 'two.jsonl'
        result1 = collect_passages(station, self.book_md, self.pages_json, out1, **FIXTURE_META)
        result2 = collect_passages(station, self.book_md, self.pages_json, out2, **FIXTURE_META)
        self.assertEqual(result1, result2)
        self.assertEqual(out1.read_bytes(), out2.read_bytes())


if __name__ == '__main__':
    unittest.main(verbosity=2)