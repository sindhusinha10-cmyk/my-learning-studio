import csv
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "research_result_check.py"
SPEC = importlib.util.spec_from_file_location("research_result_check", MODULE_PATH)
checker = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = checker
SPEC.loader.exec_module(checker)


def result_body(
    evidence_home="E02-S1.1", station_home="E02-S1", include_gaps=True
):
    gaps = "## GAPS\n\nNo additional gap found in this synthetic fixture.\n" if include_gaps else ""
    return f"""## Result summary

Synthetic validation result.

## Evidence rows

| Row | Station | Subtopics | Claim or data object | Source and locator |
|---|---|---|---|---|
| 1 | {station_home} | {evidence_home} | Synthetic claim | Synthetic source, page 1 |

## Calculations and derivations

None found after the stated search.

## Current and dated changes

None found after the stated search.

## Fact check and candidate myths

None opened in this synthetic fixture.

## Visual and representation implications

A table twin is required.

## Examination implications

No PYQ claim is made.

## Conflicts and unresolved items

None found.

{gaps}"""


class ResearchResultCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.register_path = self.root / "register.tsv"
        rows = []
        for number in (1, 2, 7):
            row = {header: "" for header in checker.EXPECTED_REGISTER_HEADERS}
            row.update(
                {
                    "request_id": f"RR-{number:02d}",
                    "title": "Synthetic",
                    "request_file": f"economy/research/requests/RR-{number:02d}-test.md",
                    "expected_result_file": (
                        f"economy/research/research-result/RR-{number:02d}-test.md"
                    ),
                    "request_status": "ISSUED",
                    "result_status": "NOT_RECEIVED",
                    "ingestion_status": "NOT_STARTED",
                    "auditor_status": "PENDING",
                }
            )
            rows.append(row)
        with self.register_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=checker.EXPECTED_REGISTER_HEADERS,
                delimiter="\t",
                lineterminator="\n",
            )
            writer.writeheader()
            writer.writerows(rows)
        self.register = checker.load_register(self.register_path)

    def tearDown(self):
        self.temp.cleanup()

    def write_result(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_valid_single_result_passes(self):
        path = self.write_result(
            "RR-01-test.md", "# RR-01 Research Result\n\n" + result_body()
        )
        report, blocks = checker.validate_file(path, self.register)
        self.assertEqual(report.errors, 0, report.findings)
        self.assertEqual([block.request_id for block in blocks], ["RR-01"])

    def test_missing_gaps_and_unmapped_evidence_fail(self):
        path = self.write_result(
            "RR-02-test.md",
            "# RR-02 Research Result\n\n"
            + result_body(
                evidence_home="No home stated",
                station_home="No home stated",
                include_gaps=False,
            ),
        )
        report, _blocks = checker.validate_file(path, self.register)
        codes = {finding.code for finding in report.findings}
        self.assertIn("MISSING_SECTION", codes)
        self.assertIn("UNMAPPED_EVIDENCE_ROW", codes)
        self.assertGreater(report.errors, 0)

    def test_invalid_subtopic_id_fails(self):
        path = self.write_result(
            "RR-01-test.md",
            "# RR-01 Research Result\n\n" + result_body(evidence_home="E27-S9.9"),
        )
        report, _blocks = checker.validate_file(path, self.register)
        self.assertIn(
            "INVALID_SUBTOPIC_ID", {finding.code for finding in report.findings}
        )

    def test_combined_result_splits_to_register_names(self):
        combined = self.write_result(
            "COMBINED-return.md",
            "# Combined return\n\n## RR-01\n\n"
            + result_body()
            + "\n## RR-02\n\n"
            + result_body(),
        )
        report, blocks = checker.validate_file(combined, self.register)
        self.assertEqual(report.errors, 0, report.findings)
        output_dir = self.root / "split"
        written = checker.write_split_blocks(
            blocks, self.register, output_dir, combined.name
        )
        self.assertEqual(
            [path.name for path in written], ["RR-01-test.md", "RR-02-test.md"]
        )
        self.assertTrue((output_dir / "RR-01-test.md").read_text().startswith("# RR-01"))


if __name__ == "__main__":
    unittest.main()
