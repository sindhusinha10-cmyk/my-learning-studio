import importlib.util
import sys
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "number_census.py"
SPEC = importlib.util.spec_from_file_location("number_census", MODULE_PATH)
census = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = census
SPEC.loader.exec_module(census)


def ledger_row(**changes):
    row = {header: "" for header in census.NUMBER_LEDGER_HEADERS}
    row.update(
        {
            "number_id": "NUM-E02-S1-001",
            "unit": "percent",
            "verification_status": "VERIFIED",
        }
    )
    row.update(changes)
    return row


class NumberCensusTests(unittest.TestCase):
    def test_covered_verified_number_passes(self):
        html = """
        <section id="e02-s1">
          <p>The synthetic rate is
            <span data-number-id="NUM-E02-S1-001">4.5 percent</span>.
          </p>
        </section>
        """
        findings, referenced = census.census_html(
            html, {"NUM-E02-S1-001": ledger_row()}
        )
        self.assertEqual(findings, [])
        self.assertEqual(referenced, {"NUM-E02-S1-001"})

    def test_uncovered_percentage_fails(self):
        findings, _referenced = census.census_html(
            "<p>The synthetic rate is 4.5 percent.</p>", {}
        )
        self.assertEqual([finding.code for finding in findings], ["UNREGISTERED_NUMBER"])

    def test_unknown_and_unverified_ids_fail(self):
        unknown, _ = census.census_html(
            '<p><span data-number-id="NUM-E02-S1-999">4.5 percent</span></p>', {}
        )
        self.assertIn("UNKNOWN_NUMBER_ID", {finding.code for finding in unknown})

        unverified, _ = census.census_html(
            '<p><span data-number-id="NUM-E02-S1-001">4.5 percent</span></p>',
            {
                "NUM-E02-S1-001": ledger_row(verification_status="UNVERIFIED")
            },
        )
        self.assertIn("UNVERIFIED_NUMBER_ID", {finding.code for finding in unverified})

    def test_number_without_unit_refuses(self):
        findings, _ = census.census_html(
            '<p><span data-number-id="NUM-E02-S1-001">4.5 percent</span></p>',
            {"NUM-E02-S1-001": ledger_row(unit="")},
        )
        self.assertIn("NUMBER_WITHOUT_UNIT", {finding.code for finding in findings})

    def test_one_number_id_cannot_cover_a_table_of_values(self):
        html = """
        <table data-number-id="NUM-E02-S1-001">
          <tr><td>9.7 percent</td><td>1,23,456 crore</td></tr>
          <tr><td>8.1 percent</td><td>2,34,567 crore</td></tr>
        </table>
        """
        findings, _ = census.census_html(
            html, {"NUM-E02-S1-001": ledger_row()}
        )
        self.assertIn(
            "NUMBER_ID_COVERAGE_EXCEEDED",
            {finding.code for finding in findings},
        )

    def test_exemption_applies_only_to_direct_text(self):
        html = """
        <p data-number-exempt="Pattern count held in the notification inventory">
          The paper has 5 zones.
          <span>Output reached 9.7 percent.</span>
        </p>
        """
        findings, _ = census.census_html(html, {})
        self.assertEqual(
            [finding.code for finding in findings], ["UNREGISTERED_NUMBER"]
        )

    def test_small_counts_number_words_and_attributes_are_visible(self):
        cases = [
            "<p>The district has 441 villages.</p>",
            "<p>Output was twelve crore tonnes.</p>",
            '<p><img alt="Production reached 9.7 percent"></p>',
        ]
        for html in cases:
            with self.subTest(html=html):
                findings, _ = census.census_html(html, {})
                self.assertIn(
                    "UNREGISTERED_NUMBER",
                    {finding.code for finding in findings},
                )

    def test_year_and_reasoned_exemption_do_not_fail(self):
        html = """
        <p>Display 02 begins with the base year 2022.</p>
        <p data-number-exempt="Examination pattern value carried in the notification ledger">
          The synthetic paper carries 200 marks.
        </p>
        """
        findings, _ = census.census_html(html, {})
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
