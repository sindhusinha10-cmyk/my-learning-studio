import csv
import os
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


def valid_number_row(fieldnames, **changes):
    row = {field: "" for field in fieldnames}
    row.update(
        {
            "number_id": "NUM-E01-S1-001",
            "display_no": "01",
            "station_id": "E01-S1",
            "subtopic_ids": "E01-S1.1",
            "indicator_name": "Synthetic population",
            "value_text": "100",
            "numeric_value": "100",
            "period_label": "2025-26",
            "geography": "India",
            "unit": "persons",
            "base_year_or_price_basis": "NOT_APPLICABLE",
            "definition_or_series": "Synthetic audit fixture",
            "series_vintage": "Fixture vintage",
            "series_break_status": "CURRENT_SERIES",
            "release_status": "FINAL",
            "source_title": "Synthetic source",
            "source_publisher": "Audit fixture",
            "source_locator": "fixture://number",
            "source_page_or_table": "Table 1",
            "source_opened_date": "2026-11-03",
            "quoted_or_computed": "QUOTED",
            "rounding_rule": "No rounding",
            "page_home": "economy/book/src/01-economic-reasoning.html#e01-s1",
            "data_twin_locator": "fixture-table-1",
            "next_review_date": "2099-12-31",
            "verification_status": "VERIFIED",
            "notes": "Synthetic fixture. NOT_APPLICABLE is used only for price basis.",
        }
    )
    row.update(changes)
    return row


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
        # The audit prints rupee signs (U+20B9). On a Windows cp1252 console
        # that print raises UnicodeEncodeError and aborts the audit, so the
        # child is pinned to UTF-8 instead of the locale code page.
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run(
            [sys.executable, str(AUDIT_SCRIPT), "--root", str(self.root), *extra],
            text=True,
            capture_output=True,
            check=False,
            env=env,
        )

    def test_current_control_ledgers_are_structurally_valid(self):
        result = self.run_audit("--allow-incomplete")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("resource_rows=18 deposited=18", result.stdout)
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
        self.assertIn("verified fact claim lacks source_page_or_table", result.stdout)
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

    def test_computed_ratio_with_mixed_geographies_fails(self):
        path = self.root / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        rows.extend(
            [
                valid_number_row(fieldnames),
                valid_number_row(
                    fieldnames,
                    number_id="NUM-E01-S1-002",
                    value_text="10",
                    numeric_value="10",
                    geography="Madhya Pradesh",
                ),
                valid_number_row(
                    fieldnames,
                    number_id="NUM-E01-S1-003",
                    indicator_name="Synthetic population ratio",
                    value_text="10",
                    numeric_value="10",
                    geography="India and Madhya Pradesh",
                    unit="ratio",
                    denominator_label="Madhya Pradesh population",
                    denominator_value="10",
                    quoted_or_computed="COMPUTED",
                    calculation_formula="NUM-E01-S1-001 / NUM-E01-S1-002",
                    input_number_ids="NUM-E01-S1-001;NUM-E01-S1-002",
                ),
            ]
        )
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(
            "computed inputs disagree on geography without an explicit comparison basis",
            result.stdout,
        )

    def test_verified_number_past_review_date_fails(self):
        path = self.root / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        rows.append(
            valid_number_row(fieldnames, next_review_date="2000-01-01")
        )
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("VERIFIED number is past next_review_date", result.stdout)

    def test_researched_formula_without_formula_text_fails(self):
        path = self.root / "economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv"
        fieldnames, rows = read_rows(path)
        rows[0]["research_status"] = "RESEARCHED"
        rows[0]["derivation_requirement"] = "IDENTITY_DERIVATION_REQUIRED"
        for field in ("formula_text", "symbol_table", "unit_of_result"):
            rows[0][field] = ""
        write_rows(path, fieldnames, rows)
        result = self.run_audit()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("researched mathematics row lacks formula_text", result.stdout)
        self.assertIn("researched mathematics row lacks symbol_table", result.stdout)
        self.assertIn("researched mathematics row lacks unit_of_result", result.stdout)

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
