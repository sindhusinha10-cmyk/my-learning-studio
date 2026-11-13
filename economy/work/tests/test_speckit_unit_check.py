import csv
import importlib.util
import shutil
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


WORK_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = WORK_DIR.parents[1]
sys.path.insert(0, str(WORK_DIR))
MODULE_PATH = WORK_DIR / "speckit_unit_check.py"
SPEC = importlib.util.spec_from_file_location("speckit_unit_check", MODULE_PATH)
unit_check = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = unit_check
SPEC.loader.exec_module(unit_check)


def run_main(*args):
    output = io.StringIO()
    with redirect_stdout(output):
        code = unit_check.main(["--root", str(REPO_ROOT), *args])
    return code, output.getvalue()


class SpecKitUnitCheckTests(unittest.TestCase):
    def test_repo_path_normalises_windows_separators(self):
        path = unit_check.repo_path(
            REPO_ROOT, "economy/resource\\synthetic-economics.pdf"
        )
        self.assertEqual(
            path, REPO_ROOT / "economy/resource/synthetic-economics.pdf"
        )
        self.assertEqual(unit_check.EXPECTED_RESOURCE_ROWS, 18)

    def test_design_package_passes(self):
        code, output = run_main("--mode", "design")
        self.assertEqual(code, 0, output)
        self.assertIn("speckit units=44", output)
        self.assertIn("unit_stories=199", output)

    def test_control_unit_implementation_passes(self):
        code, output = run_main(
            "--unit", "SKU-CTRL-01", "--mode", "implementation"
        )
        self.assertEqual(code, 0, output)

    def test_amended_chapter_drafts_fail_for_the_right_reasons(self):
        # Construct independent negatives. Live chapters and ledgers may advance.
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            shutil.copytree(
                REPO_ROOT / "economy", root / "economy",
                ignore=shutil.ignore_patterns("resource", "__pycache__"),
            )
            representation = root / "economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv"
            with representation.open(encoding="utf-8", newline="") as handle:
                reader = csv.DictReader(handle, delimiter="\t")
                fields, rows = reader.fieldnames, list(reader)
            for row in rows:
                if row["display_no"] in {"01", "02"}:
                    row["build_status"] = "NOT_BUILT"
            with representation.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            stories = root / "economy/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv"
            with stories.open(encoding="utf-8", newline="") as handle:
                reader = csv.DictReader(handle, delimiter="\t")
                fields, rows = reader.fieldnames, list(reader)
            for row in rows:
                if row["story_id"] in {"US-CH01", "US-CH02"}:
                    row["dev_status"] = "NOT_STARTED"
            with stories.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            for display in ("01", "02"):
                home = root / unit_check.CANONICAL_CHAPTER_HOMES[display]
                missing = 4 if display == "01" else 6
                sections = "".join(
                    f'<section id="e{display}-s{n}"><p class="source">Source: NSO.</p></section>'
                    for n in range(1, 7) if n != missing
                )
                stale = "" if display == "01" else "IIP base year = 2011-12 (current)."
                home.write_text(f"<html><body>{stale}{sections}</body></html>", encoding="utf-8")
                output = io.StringIO()
                with redirect_stdout(output):
                    code = unit_check.main([
                        "--root", str(root), "--unit", f"SKU-CH{display}",
                        "--mode", "implementation",
                    ])
                report = output.getvalue()
                self.assertEqual(code, 1, report)
                self.assertIn(f"missing station anchor e{display}-s{missing}", report)
                self.assertIn("source locator is generic or missing", report)
                self.assertIn("built representations: 0 of 24", report)
                self.assertIn(f"US-CH{display}: product story is not DEV_DONE", report)
                if display == "01":
                    self.assertIn("current National Accounts base 2022-23 is absent", report)
                else:
                    self.assertIn("stale base year claim", report)

    def test_wrong_canonical_filename_is_rejected(self):
        checker = unit_check.Checker(REPO_ROOT)
        checker.product_stories = {}

        def fake_rows(relative):
            if relative.endswith("STATION-COVERAGE-LEDGER-01.tsv"):
                return [
                    {
                        "display_no": "01",
                        "station_id": f"E01-S{number}",
                        "required_home": "economy/book/src/wrong-name.html",
                    }
                    for number in range(1, 7)
                ]
            return []

        checker.rows = fake_rows
        checker.check_chapter(
            {"display_no": "01", "product_story_ids": ""}, None
        )
        joined = "\n".join(checker.findings)
        self.assertIn("canonical chapter home mismatch", joined)
        self.assertIn("01-national-income-aggregates.html", joined)

    def test_stale_base_and_generic_locator_helpers(self):
        stale = unit_check.stale_base_findings(
            "02", "IIP base year = 2011-12 (current). CPI has no current base note."
        )
        self.assertTrue(any("stale base year claim" in item for item in stale))
        clean = unit_check.stale_base_findings(
            "02",
            "CPI base 2024 = 100. IIP, WPI and PPI use base 2022-23.",
        )
        self.assertEqual(clean, [])

        generic = (
            '<section id="e01-s1"><p class="source">Source: NSO.</p></section>'
        )
        exact = (
            '<section id="e01-s1"><p class="source">'
            "Source: NSO release, Table 4, page 12.</p></section>"
        )
        self.assertEqual(
            len(unit_check.source_locator_findings("01", generic, ["E01-S1"])),
            1,
        )
        self.assertEqual(
            unit_check.source_locator_findings("01", exact, ["E01-S1"]), []
        )

    def test_examination_source_lock_names_missing_official_categories(self):
        code, output = run_main(
            "--unit", "SKU-EXAM-01", "--mode", "implementation"
        )
        self.assertEqual(code, 1, output)
        self.assertIn("official examination source missing: UPSC syllabus", output)
        self.assertIn("official examination source missing: MPPSC Mains paper", output)
        self.assertIn(
            "official examination source missing: MPPSC Prelims answer key", output
        )
        self.assertNotIn("question ledger has zero PYQ_OFFICIAL rows", output)

    def test_coaching_examination_deposit_counts_zero(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            deposited = root / "coaching.pdf"
            deposited.write_bytes(b"coaching compilation")
            row = {
                "exam_track": "UPSC",
                "stage": "Prelims",
                "document_type": "solved_papers",
                "paper_or_notification": "Topic wise solved papers",
                "title": "Coaching solved papers",
                "issuing_authority": "Example Coaching Publication",
                "official_locator": "https://example.invalid/book",
                "deposited_file_path": "coaching.pdf",
                "file_sha256": unit_check.sha256_file(deposited),
                "source_opened_date": "2026-11-03",
                "syllabus_or_pattern_status": "pattern_reference_only",
                "notes": "Coaching publication",
            }
            self.assertEqual(
                unit_check.counted_official_exam_rows(root, [row]), []
            )
            self.assertEqual(
                len(unit_check.missing_exam_lock_categories(root, [row])), 10
            )

            official = root / "official-syllabus.pdf"
            official.write_bytes(b"official syllabus deposit")
            official_row = dict(row)
            official_row.update(
                {
                    "exam_year": "2026",
                    "file_bytes": str(len(b"official syllabus deposit")),
                    "document_type": "syllabus",
                    "paper_or_notification": "Civil Services Examination syllabus",
                    "title": "Official syllabus",
                    "issuing_authority": "Union Public Service Commission (UPSC)",
                    "official_locator": "https://upsc.gov.in/syllabus",
                    "deposited_file_path": "official-syllabus.pdf",
                    "file_sha256": unit_check.sha256_file(official),
                    "syllabus_or_pattern_status": "syllabus_locked",
                    "notes": "Opened from the commission website",
                }
            )
            self.assertEqual(
                len(unit_check.counted_official_exam_rows(root, [official_row])),
                1,
            )

    def test_pyq_provenance_is_checked_in_prelims_unit(self):
        checker = unit_check.Checker(REPO_ROOT)

        def fake_rows(relative):
            if relative.endswith("QUESTION-LEDGER-01.tsv"):
                return [
                    {
                        "question_id": "Q-TEST-001",
                        "question_class": "PYQ_OFFICIAL",
                        "exam_track": "UPSC",
                        "stage": "PRELIMS",
                        "source_paper_path_or_url": "coaching/book.pdf",
                        "question_text_or_locator": "",
                        "source_page": "",
                        "official_key": "",
                        "key_source_locator": "",
                        "source_opened_date": "",
                    }
                ]
            return []

        checker.rows = fake_rows
        checker.check_platform({"unit_id": "SKU-PRELIMS-01"})
        joined = "\n".join(checker.findings)
        self.assertIn("PYQ_OFFICIAL source does not resolve", joined)
        self.assertIn("PYQ_OFFICIAL question locator is incomplete", joined)
        self.assertIn("PYQ_OFFICIAL key locator is incomplete", joined)

    def test_unknown_unit_is_structural_failure(self):
        code, output = run_main(
            "--unit", "SKU-UNKNOWN", "--mode", "implementation"
        )
        self.assertEqual(code, 2, output)
        self.assertIn("unknown SpecKit unit", output)


if __name__ == "__main__":
    unittest.main()
