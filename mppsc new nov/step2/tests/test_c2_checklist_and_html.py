"""Tests for step2 C2 checklist and render_ourdata_html.

Standard library only. No network, no subprocess. Deterministic fixtures.
No em-dash (U+2014) or en-dash (U+2013) characters appear in this file.
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

import service  # noqa: E402
from service import ACCEPTED_STATUS, GateError, Step2Service  # noqa: E402
from ourdata_builder import render_ourdata_html  # noqa: E402


def _write_accepted_station(root: Path) -> None:
    station = root / 'runtime' / 'step1'
    station.mkdir(parents=True, exist_ok=True)
    (station / 'skeleton.json').write_text(
        json.dumps(dict(schema_version='step1.skeleton.v1',
                        acceptance_status=ACCEPTED_STATUS,
                        is_accepted_toc=True)), encoding='utf-8')


OUR_DATA = {
    'schema_version': 'step2.ourdata.v1',
    'step3_status': 'HELD_STEP3',
    'evidence_sha256': 'abc123',
    'step1': {'accepted_skeleton_sha256': 'def456'},
    'validation': {'non_author': 'PENDING'},
    'counts': {'total_claims': 1, 'total_mentions': 1, 'total_tables': 0,
               'total_figures': 0, 'total_conflicts': 0, 'total_omissions': 0},
    'claims': [{
        'claim_id': 'cla_x', 'block_id': 'blk-1', 'node_id': 'node-1',
        'text_span': 'Madhya Pradesh formed on 1 November 1956 <safe> & ok',
        'text_hash': 'h1', 'page': 1, 'sheet_range_start': 1, 'sheet_range_end': 1,
    }],
    'conflicts': [],
    'omissions': [],
}


class RenderOurdataHtmlTests(unittest.TestCase):

    def test_render_is_static_and_escaped(self):
        html = render_ourdata_html(OUR_DATA)
        self.assertTrue(html.startswith('<!DOCTYPE html>'))
        self.assertIn('<pre>', html)
        self.assertIn('&lt;safe&gt;', html)
        self.assertIn('&amp;', html)
        self.assertNotIn('<script', html)
        self.assertNotIn('\u2014', html)
        self.assertNotIn('\u2013', html)

    def test_render_handles_empty(self):
        html = render_ourdata_html({})
        self.assertIn('No conflicts recorded.', html)
        self.assertIn('No omissions recorded.', html)


class Step2C2ChecklistTests(unittest.TestCase):

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix='step2-c2-'))
        self.svc = Step2Service(self.root)

    def test_c2_checklist_has_all_ids(self):
        _write_accepted_station(self.root)
        records = self.svc.get_c2_checklist('book-1')
        ids = [r['id'] for r in records]
        self.assertEqual(ids, ['C2-' + str(i).zfill(2) for i in range(1, 13)])
        for record in records:
            self.assertIn(record['verdict'], ('PASS', 'FAIL', 'BLOCKED', 'NOT_RUN', 'PENDING'))
            self.assertTrue(record['evidence'])

    def test_c2_checklist_reflects_our_data(self):
        _write_accepted_station(self.root)
        book_dir = self.svc._book_dir('book-1')
        book_dir.mkdir(parents=True, exist_ok=True)
        (book_dir / service.OUR_DATA_FILE).write_text(json.dumps(OUR_DATA), encoding='utf-8')
        records = {r['id']: r for r in self.svc.get_c2_checklist('book-1')}
        self.assertEqual(records['C2-01']['verdict'], 'PASS')
        self.assertEqual(records['C2-10']['verdict'], 'PASS')
        self.assertEqual(records['C2-11']['verdict'], 'PASS')
        self.assertEqual(records['C2-12']['verdict'], 'PASS')

    def test_render_ourdata_html_gate(self):
        with self.assertRaises(GateError):
            self.svc.render_ourdata_html('book-1')

    def test_render_ourdata_html_ok(self):
        _write_accepted_station(self.root)
        book_dir = self.svc._book_dir('book-1')
        book_dir.mkdir(parents=True, exist_ok=True)
        (book_dir / service.OUR_DATA_FILE).write_text(json.dumps(OUR_DATA), encoding='utf-8')
        html = self.svc.render_ourdata_html('book-1')
        self.assertIn('<!DOCTYPE html>', html)
        self.assertIn('Madhya Pradesh', html)

    def test_no_dash_in_source(self):
        for module in (service,):
            source = Path(module.__file__).read_text(encoding='utf-8')
            self.assertNotIn('\u2014', source)
            self.assertNotIn('\u2013', source)


if __name__ == '__main__':
    unittest.main()