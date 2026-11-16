"""Verify locator integrity, not historical correctness or completeness."""
import csv
import hashlib
import re
import unittest
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[3]
INDEX = ROOT / "history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv"


class CandidateIndexTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with INDEX.open(encoding="utf-8", newline="") as handle:
            cls.rows = list(csv.DictReader(handle, delimiter="\t"))

    def test_all_module_labels_have_rows(self):
        self.assertEqual({r["module"] for r in self.rows}, {f"H{i:02}" for i in range(1, 29)})

    def test_status_and_blank_no_match(self):
        for row in self.rows:
            self.assertIn(row["status"], {"CANDIDATE_UNREVIEWED", "NO_TEXT_MATCH"})
            if row["status"] == "NO_TEXT_MATCH":
                self.assertEqual((row["source_path"], row["source_sha256"], row["physical_pdf_page"]), ("", "", ""))

    def test_hash_and_extracted_page_match(self):
        sources = {r["source_path"] for r in self.rows if r["source_path"]}
        for source in sources:
            rows = [r for r in self.rows if r["source_path"] == source]
            path = ROOT / source
            sha = hashlib.sha256(path.read_bytes()).hexdigest()
            with pymupdf.open(path) as doc:
                for row in rows:
                    self.assertEqual(row["source_sha256"], sha)
                    physical = int(row["physical_pdf_page"])
                    self.assertTrue(1 <= physical <= len(doc))
                    text = re.sub(r"\s+", " ", doc[physical - 1].get_text())
                    pattern = r"(?<!\w)" + re.escape(row["search_term"]) + r"(?!\w)"
                    self.assertRegex(text.lower(), pattern.lower())


if __name__ == "__main__":
    unittest.main()
