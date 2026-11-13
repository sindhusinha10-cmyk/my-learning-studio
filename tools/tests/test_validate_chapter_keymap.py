import csv
import json
from pathlib import Path
import tempfile
import unittest
from validate_chapter_keymap import validate, REQUIRED


class KeyMapTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.catalog = self.root / 'catalog.yaml'
        self.matrix = self.root / 'matrix.csv'
        self.catalog.write_text(json.dumps({'sources': [{'id': 'S', 'title': 'Source',
                                                        'url': 'https://example.test',
                                                        'access': 'opened'}]}))
        self.row = {'atom_id': '01A.1', 'concept': 'charter', 'source_id': 'S',
                    'location': 'p25', 'status': 'partial',
                    'observed_contribution': 'grant', 'next_action': 'inspect original'}
        self.write_rows([self.row])

    def tearDown(self):
        self.tmp.cleanup()

    def write_rows(self, rows):
        with self.matrix.open('w', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=sorted(REQUIRED))
            writer.writeheader()
            writer.writerows(rows)

    def check(self):
        return validate(self.catalog, self.matrix, self.root)

    def test_valid_structure(self):
        self.assertEqual([], self.check())

    def test_empty_matrix_fails(self):
        self.write_rows([])
        self.assertTrue(self.check())

    def test_unknown_source_fails(self):
        self.row['source_id'] = 'missing'
        self.write_rows([self.row])
        self.assertTrue(self.check())

    def test_duplicate_row_fails(self):
        self.write_rows([self.row, self.row])
        self.assertTrue(self.check())

    def test_invalid_status_and_empty_location_fail(self):
        self.row.update(status='verified', location='')
        self.write_rows([self.row])
        self.assertGreaterEqual(len(self.check()), 2)

    def test_missing_local_source_fails(self):
        self.catalog.write_text(json.dumps({'sources': [{'id': 'S', 'title': 's',
                                                        'path': 'missing.pdf',
                                                        'access': 'not opened'}]}))
        self.assertTrue(self.check())


if __name__ == '__main__':
    unittest.main()
