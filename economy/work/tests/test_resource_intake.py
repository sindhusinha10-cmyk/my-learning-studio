import csv
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "resource_intake.py"
SPEC = importlib.util.spec_from_file_location("resource_intake", MODULE_PATH)
resource_intake = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = resource_intake
SPEC.loader.exec_module(resource_intake)


def manifest_row(**changes):
    row = {header: "" for header in resource_intake.EXPECTED_MANIFEST_HEADERS}
    row.update(
        {
            "resource_id": "ER-01",
            "deposit_status": "NOT_DEPOSITED",
            "ocr_status": "NOT_ASSESSED",
            "chapter_map_status": "NOT_STARTED",
            "source_class": "UNASSIGNED",
            "notes": "Test row",
        }
    )
    row.update(changes)
    return row


def fake_extractor(samples, page_count=20, engine="TEST"):
    def extract(path, max_samples):
        return resource_intake.PdfAnalysis(
            engine=engine,
            page_count=page_count,
            metadata_title="Synthetic Economics",
            metadata_author="Test Author",
            samples=samples,
        )

    return extract


class ResourceIntakeTests(unittest.TestCase):
    def test_choose_sample_pages_spans_book(self):
        pages = resource_intake.choose_sample_pages(100)
        self.assertEqual(pages[:5], [1, 2, 3, 4, 5])
        self.assertIn(50, pages)
        self.assertEqual(pages[-3:], [98, 99, 100])
        self.assertLessEqual(len(pages), 15)

    def test_classifies_text_native_mixed_and_image_based(self):
        text_page = resource_intake.PdfSample(1, 500, 80)
        blank_page = resource_intake.PdfSample(2, 0, 0)
        native = resource_intake.PdfAnalysis(
            engine="TEST", page_count=10, samples=[text_page] * 9 + [blank_page]
        )
        mixed = resource_intake.PdfAnalysis(
            engine="TEST", page_count=10, samples=[text_page] * 4 + [blank_page] * 6
        )
        image = resource_intake.PdfAnalysis(
            engine="TEST", page_count=10, samples=[text_page] + [blank_page] * 9
        )
        self.assertEqual(resource_intake.classify_pdf(native)[0], "TEXT_NATIVE")
        self.assertEqual(resource_intake.classify_pdf(mixed)[0], "MIXED")
        self.assertEqual(resource_intake.classify_pdf(image)[0], "IMAGE_BASED")

    def test_missing_pdf_engine_is_not_called_image_based(self):
        analysis = resource_intake.PdfAnalysis(engine="NONE", page_count=None)
        self.assertEqual(
            resource_intake.classify_pdf(analysis)[0], "UNKNOWN_NO_PDF_ENGINE"
        )

    def test_inventory_hashes_and_suggests_empty_resource_slot(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            resource_root = root / "economy/resource"
            resource_root.mkdir(parents=True)
            (resource_root / ".gitkeep").write_text("", encoding="utf-8")
            pdf = resource_root / "synthetic-economics.pdf"
            pdf.write_bytes(b"%PDF synthetic")
            samples = [resource_intake.PdfSample(page, 500, 80) for page in range(1, 11)]
            rows, summary = resource_intake.build_inventory(
                root=root,
                resource_root=resource_root,
                manifest_rows=[manifest_row()],
                pdf_extractor=fake_extractor(samples),
            )
            self.assertEqual(summary["actual_files"], 1)
            self.assertEqual(summary["ignored_placeholder_files"], 1)
            self.assertEqual(rows[0]["resource_id"], "ER-01")
            self.assertEqual(rows[0]["resource_id_basis"], "SUGGESTED_EMPTY_SLOT")
            self.assertEqual(rows[0]["text_layer_class"], "TEXT_NATIVE")
            self.assertEqual(len(rows[0]["sha256"]), 64)
            self.assertIn("UNREGISTERED_FILE", rows[0]["issues"])

    def test_inventory_detects_hash_mismatch_and_missing_deposit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            resource_root = root / "economy/resource"
            resource_root.mkdir(parents=True)
            pdf = resource_root / "registered.pdf"
            pdf.write_bytes(b"%PDF registered")
            samples = [resource_intake.PdfSample(1, 500, 80)]
            manifest = [
                manifest_row(
                    resource_id="ER-01",
                    deposit_status="DEPOSITED",
                    file_path="economy/resource\\registered.pdf",
                    file_sha256="0" * 64,
                    page_count="20",
                ),
                manifest_row(
                    resource_id="ER-02",
                    deposit_status="DEPOSITED",
                    file_path="economy/resource/missing.pdf",
                    page_count="10",
                ),
            ]
            rows, summary = resource_intake.build_inventory(
                root=root,
                resource_root=resource_root,
                manifest_rows=manifest,
                pdf_extractor=fake_extractor(samples),
            )
            by_id = {row["resource_id"]: row for row in rows}
            self.assertEqual(by_id["ER-01"]["hash_status"], "MISMATCH")
            self.assertIn("HASH_MISMATCH", by_id["ER-01"]["issues"])
            self.assertEqual(by_id["ER-02"]["text_layer_class"], "MISSING_FILE")
            self.assertEqual(summary["missing_deposited_files"], 1)

    def test_write_tsv_uses_frozen_report_headers(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "report.tsv"
            resource_intake.write_tsv(output, [])
            with output.open(encoding="utf-8", newline="") as handle:
                self.assertEqual(
                    next(csv.reader(handle, delimiter="\t")),
                    resource_intake.REPORT_HEADERS,
                )


if __name__ == "__main__":
    unittest.main()
