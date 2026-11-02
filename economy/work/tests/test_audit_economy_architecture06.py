import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
AUDIT_SCRIPT = REPO_ROOT / "economy/work/audit_economy.py"


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return reader.fieldnames, list(reader)


def write_rows(path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


class Architecture06AuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "repo"
        shutil.copytree(
            REPO_ROOT / "economy",
            self.root / "economy",
            ignore=shutil.ignore_patterns("__pycache__"),
        )

    def tearDown(self):
        self.temp.cleanup()

    def run_audit(self, *extra):
        return subprocess.run(
            [sys.executable, str(AUDIT_SCRIPT), "--root", str(self.root), *extra],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_current_control_ledgers_are_structurally_valid(self):
        result = self.run_audit("--allow-incomplete")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("asset_requests=936", result.stdout)
        self.assertIn("research_requests=42", result.stdout)
        self.assertIn("user_stories=182", result.stdout)

    def test_unknown_representation_component_is_structural_failure(self):
        path = self.root / "economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        rows[0]["svg_component_id"] = "AST-DOES-NOT-EXIST"
        write_rows(path, fieldnames, rows)
        result = self.run_audit("--allow-incomplete")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("representation component does not resolve", result.stdout)

    def test_fact_verdict_without_source_fails(self):
        path = self.root / "economy/research/FACT-CHECK-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        row = {field: "" for field in fieldnames}
        row.update(
            {
                "claim_id": "FC-E01-S1-001",
                "display_no": "01",
                "station_id": "E01-S1",
                "subtopic_ids": "E01-S1.1",
                "claim_text": "Synthetic negative test claim",
                "claim_type": "DEFINITION",
                "verdict": "CORRECT",
                "page_treatment": "MYTH_CARD",
            }
        )
        rows.append(row)
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("verified fact claim lacks official_source_locator", result.stdout)
        self.assertIn("MYTH_CARD row lacks documented myth_or_trap_text", result.stdout)

    def test_received_research_result_must_exist(self):
        path = self.root / "economy/research/RESEARCH-REGISTER-01.tsv"
        fieldnames, rows = read_rows(path)
        rows[0]["result_status"] = "RECEIVED_UNREVIEWED"
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("result marked received but expected result file is absent", result.stdout)

    def test_verified_number_without_unit_fails(self):
        path = self.root / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        row = {field: "" for field in fieldnames}
        row.update(
            {
                "number_id": "NUM-E01-S1-001",
                "display_no": "01",
                "station_id": "E01-S1",
                "subtopic_ids": "E01-S1.1",
                "indicator_name": "Synthetic rate",
                "value_text": "4.5",
                "numeric_value": "4.5",
                "verification_status": "VERIFIED",
            }
        )
        rows.append(row)
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("VERIFIED number lacks unit", result.stdout)

    def test_researched_formula_without_worked_example_fails(self):
        path = self.root / "economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        rows[0]["research_status"] = "RESEARCHED"
        rows[0]["worked_example_requirement"] = ""
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("researched mathematics row lacks worked_example_requirement", result.stdout)


if __name__ == "__main__":
    unittest.main()
