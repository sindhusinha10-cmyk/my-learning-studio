from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import local_pdf_search as index


class Page:
    def __init__(self, text=None, fail=False):
        self.text, self.fail = text, fail

    def extract_text(self):
        if self.fail:
            raise ValueError('synthetic extraction failure')
        return self.text


class Reader:
    def __init__(self, pages):
        self.pages = pages


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.pdf = self.root / 'example.pdf'
        self.pdf.write_bytes(b'fake pdf content')
        self.reader = Reader([Page('A merchant company received a charter in 1600. The text is fictional for testing.'),
                              Page('tiny'), Page('A factory was a trading post in this synthetic example document.')])
        self.mock = patch('local_pdf_search.pdf_reader', return_value=self.reader)
        self.mock.start()

    def tearDown(self):
        self.mock.stop()
        self.tmp.cleanup()

    def ingest(self, **kwargs):
        options = {'pdf': self.pdf, 'source_id': 'demo', 'subject': 'polity',
                   'title': 'Synthetic reference', 'first': 1, 'last': 3, 'rights_confirmed': True}
        options.update(kwargs)
        return index.ingest(self.root, 'scratch/test.sqlite3', **options)

    def test_page_citations_low_text_and_idempotent(self):
        result = self.ingest()
        self.assertEqual(result['indexed'], [1, 3])
        self.assertEqual(result['low_text'], [2])
        inventory = index.inventory(self.root, 'scratch/test.sqlite3', 'polity')
        self.assertEqual(inventory[0]['indexed'], [1, 3])
        self.assertEqual(inventory[0]['low_text'], [2])
        self.assertEqual(inventory[0]['pdf_pages'], 3)
        self.ingest()
        results = index.search(self.root, 'scratch/test.sqlite3', 'polity', 'charter')
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['pdf_page'], 1)
        self.assertTrue(results[0]['source_matches_index'])
        self.assertEqual(index.search(self.root, 'scratch/test.sqlite3', 'economy', 'charter'), [])

    def test_stale_and_missing_source_are_marked(self):
        self.ingest()
        self.pdf.write_bytes(b'changed content')
        self.assertFalse(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'charter')[0]['source_matches_index'])
        self.pdf.unlink()
        self.assertFalse(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'charter')[0]['source_matches_index'])

    def test_failed_refresh_rolls_back(self):
        self.ingest()
        self.reader.pages[2] = Page(fail=True)
        with self.assertRaises(index.SearchError):
            self.ingest()
        self.assertEqual(len(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'charter')), 1)
        self.assertEqual(len(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'trading')), 1)

    def test_modified_source_reindex_discards_old_pages(self):
        self.ingest()
        self.pdf.write_bytes(b'new version')
        self.ingest(first=3, last=3)
        self.assertEqual(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'charter'), [])
        self.assertEqual(len(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'trading')), 1)

    def test_permission_range_and_scratch_guards(self):
        with self.assertRaises(index.SearchError):
            self.ingest(rights_confirmed=False)
        with self.assertRaises(index.SearchError):
            self.ingest(first=1, last=101)
        with self.assertRaises(index.SearchError):
            index.safe_db(self.root, 'tracked.sqlite3')
        with self.assertRaises(index.SearchError):
            index.search(self.root, 'scratch/nonexistent.sqlite3', 'polity', 'charter')
        with self.assertRaises(index.SearchError):
            self.ingest(subject='outside / policy')

    def test_query_is_a_literal_and_does_not_cross_subjects(self):
        self.ingest()
        self.assertEqual(index.search(self.root, 'scratch/test.sqlite3', 'polity', 'charter OR factory'), [])
        with self.assertRaises(index.SearchError):
            index.search(self.root, 'scratch/test.sqlite3', 'polity', '', 5)

    def test_subject_cannot_be_reassigned_under_same_id(self):
        self.ingest()
        with self.assertRaises(index.SearchError):
            self.ingest(subject='economy')


if __name__ == '__main__':
    unittest.main()
