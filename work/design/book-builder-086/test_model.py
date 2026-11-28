import hashlib
import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
M = json.loads((ROOT / 'model.json').read_text())

class ModelTests(unittest.TestCase):
    def test_one_topic_and_exact_source_coverage(self):
        ids = [b['id'] for b in M['blocks']]
        self.assertEqual(len(ids), len(set(ids)))
        placed = []
        def walk(nodes):
            for node in nodes:
                placed.extend(node.get('blocks', []))
                walk(node['children'])
        walk(M['registry'])
        expected = [b['id'] for b in M['blocks'] if b['type'] != 'heading']
        self.assertCountEqual(placed, expected)
        self.assertEqual(len(placed), len(set(placed)))
        self.assertTrue(any(b['type'] == 'table' for b in M['blocks']))
        for b in M['blocks']:
            self.assertIn(b['raw'], M['article'])
            self.assertEqual(hashlib.sha256(b['raw'].encode()).hexdigest(), b['hash'])
        remainder = re.sub(r'<figure\b[\s\S]*?</figure>|<table\b[\s\S]*?</table>|<h2\b[^>]*>[\s\S]*?</h2>|<p\b[^>]*>[\s\S]*?</p>|<h1\b[^>]*>[\s\S]*?</h1>|</?article[^>]*>', '', M['article'])
        self.assertFalse(remainder.strip(), 'Unaccounted content in selected source article')

    def test_actual_alternatives_and_no_missing_teacher_prose(self):
        self.assertEqual(len(M['alternatives']), 3)
        originals = re.findall(r'<p\b[^>]*>[\s\S]*?</p>', M['article'])
        for candidate in M['alternatives']:
            self.assertEqual(hashlib.sha256(candidate['html'].encode()).hexdigest(), candidate['hash'])
            self.assertTrue(re.findall(r'<svg[\s\S]*?</svg>', candidate['html']))
            for svg in re.findall(r'<svg[\s\S]*?</svg>', candidate['html']):
                ElementTree.fromstring(svg)
                self.assertNotIn('<script', svg.lower())
            for paragraph in originals:
                self.assertIn(paragraph, M['finals'][candidate['id']], candidate['id'])
        self.assertEqual(M['finals']['original'], M['article'])
        for name in ['Plassey', 'Buxar', 'Diwani', 'DEMO-A', 'DEMO-B']:
            self.assertNotIn(name, M['article'])
            self.assertNotIn(name, json.dumps(M['registry']))

if __name__ == '__main__': unittest.main()
