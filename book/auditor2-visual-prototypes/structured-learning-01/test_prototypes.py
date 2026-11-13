"""Narrow structural checks for these examples, not an accessibility or print audit."""
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'


def validate_svg(data):
    root = ET.fromstring(data)
    if root.tag != NS + 'svg' or not root.get('viewBox'):
        return False
    ids = [node.get('id') for node in root.iter() if node.get('id')]
    if len(ids) != len(set(ids)):
        return False
    labels = root.get('aria-labelledby', '').split()
    if len(labels) != 2 or not all(item in ids for item in labels):
        return False
    return bool(root.find(NS + 'title') is not None and root.find(NS + 'desc') is not None)


class PrototypeChecks(unittest.TestCase):
    def test_both_svg_files(self):
        for path in HERE.glob('*.svg'):
            with self.subTest(path=path.name):
                self.assertTrue(validate_svg(path.read_text(encoding='utf-8')))
        self.assertEqual(len(list(HERE.glob('*.svg'))), 2)

    def test_duplicate_id_rejected(self):
        data = (HERE / 'e01-gva-gdp-bridge.svg').read_text(encoding='utf-8')
        self.assertFalse(validate_svg(data.replace('id="e01p-desc"', 'id="e01p-title"')))

    def test_missing_reference_rejected(self):
        data = (HERE / 'g06-indefinite-article-sound.svg').read_text(encoding='utf-8')
        self.assertFalse(validate_svg(data.replace('g06p-title g06p-desc', 'g06p-title missing')))

    def test_adjacent_twins_and_examples_present(self):
        html = (HERE / 'index.html').read_text(encoding='utf-8')
        self.assertEqual(html.count('<h3>Accessible text and'), 2)
        for fragment in ('100 + 10 = 110', '100 + 12 - 5 = 107', 'an EU official', 'a university'):
            self.assertIn(fragment.lower(), html.lower())


if __name__ == '__main__':
    unittest.main()
