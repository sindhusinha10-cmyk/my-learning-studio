"""Tests for the pedagogy layer: six field chain and six question recall.

The layer is written by tools/build_pedagogy.py from the records in
polity/work/pedagogy/*.json. These tests check the built sources, so that a
record that is dropped, a block that is duplicated, or a chain whose Gap field
is left blank fails here rather than in print.

    python3 -m unittest discover -s polity/work/tests
"""
import glob
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(ROOT, 'polity', 'book', 'src')
BUILT = os.path.join(ROOT, 'polity', 'book')
RECORDS = os.path.join(ROOT, 'polity', 'work', 'pedagogy')

FIELDS = ['Demand', 'Actor', 'Forum', 'Instrument', 'Outcome', 'Gap']


def pages():
    return sorted(glob.glob(os.path.join(SRC, '*.html')))


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def section(text, name):
    m = re.search(r'<section class="%s"[^>]*>(.*?)</section>' % name, text, re.S)
    return m.group(1) if m else None


class ChainTest(unittest.TestCase):
    def test_every_page_carries_one_chain(self):
        for path in pages():
            text = read(path)
            self.assertEqual(text.count('data-causal="6"'), 1, path)

    def test_six_fields_in_order(self):
        for path in pages():
            body = section(read(path), 'chain')
            self.assertIsNotNone(body, path)
            found = re.findall(r'<tr><td><b>(\w+)</b></td><td>(.*?)</td></tr>', body, re.S)
            self.assertEqual([f for f, _ in found], FIELDS, path)

    def test_gap_is_written_and_specific(self):
        for path in pages():
            body = section(read(path), 'chain')
            found = dict(re.findall(r'<tr><td><b>(\w+)</b></td><td>(.*?)</td></tr>', body, re.S))
            gap = re.sub(r'<[^>]+>', '', found['Gap'])
            self.assertGreaterEqual(len(gap.split()), 20, path)
            self.assertNotIn('to be filled', gap.lower(), path)


class RecallTest(unittest.TestCase):
    def test_every_page_carries_one_recall(self):
        for path in pages():
            self.assertEqual(read(path).count('data-recall="6"'), 1, path)

    def test_exactly_six_questions(self):
        for path in pages():
            body = section(read(path), 'recall')
            self.assertIsNotNone(body, path)
            items = re.findall(r'<li>(.*?)</li>', body, re.S)
            self.assertEqual(len(items), 6, path)

    def test_six_answers_in_the_same_order(self):
        for path in pages():
            body = section(read(path), 'recall')
            rows = re.findall(r'<tr><td>(\d)</td><td>', body)
            self.assertEqual(rows, ['1', '2', '3', '4', '5', '6'], path)

    def test_three_factual_then_three_analytical(self):
        for page, record in records().items():
            kinds = [q[0] for q in record['questions']]
            self.assertEqual(kinds, ['F', 'F', 'F', 'A', 'A', 'A'], page)


class DashTest(unittest.TestCase):
    def test_no_dash_in_sources(self):
        for path in pages():
            text = read(path)
            self.assertNotIn('\u2014', text, path)
            self.assertNotIn('\u2013', text, path)

    def test_no_dash_in_built_pages(self):
        for path in sorted(glob.glob(os.path.join(BUILT, '*.html'))):
            text = read(path)
            self.assertNotIn('\u2014', text, path)
            self.assertNotIn('\u2013', text, path)


def records():
    out = {}
    for path in sorted(glob.glob(os.path.join(RECORDS, '*.json'))):
        with open(path, encoding='utf-8') as f:
            out.update(json.load(f))
    return out


class RecordTest(unittest.TestCase):
    def test_every_page_has_a_record(self):
        names = [os.path.basename(p)[:-5] for p in pages()]
        missing = [n for n in names if n not in records()]
        self.assertEqual(missing, [], 'pages without a record')

    def test_no_orphan_records(self):
        names = {os.path.basename(p)[:-5] for p in pages()}
        orphans = [k for k in records() if k not in names]
        self.assertEqual(orphans, [], 'records without a page')

    def test_record_shape(self):
        for page, record in records().items():
            self.assertEqual(sorted(record['chain']), sorted(FIELDS), page)
            self.assertEqual(len(record['questions']), 6, page)
            for kind, question, answer in record['questions']:
                self.assertIn(kind, ('F', 'A'), page)
                self.assertTrue(question.strip().endswith('?'), page)
                self.assertTrue(answer.strip(), page)


if __name__ == '__main__':
    unittest.main()
