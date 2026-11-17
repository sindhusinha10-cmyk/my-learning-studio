"""Independent tests of validator omissions and Auditor 3's additional invariants."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
RUN = Path(__import__("os").environ["R2_KB_ROOT"])
sys.path.insert(0, str(RUN / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_slice import validate  # noqa: E402
from strict_contract_checks import (  # noqa: E402
    coverage_destination_errors,
    manifest_hash_errors,
    page_scope_errors,
    source_identity_errors,
)

SLICE_PATH = RUN / "prepared/pilot-v1/slice.json"
BATCH_PATH = RUN / "prepared/pilot-v1/BATCH-MANIFEST.json"


class IntegrityFindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = json.loads(SLICE_PATH.read_text(encoding="utf-8"))

    def test_rebuilt_producer_slice_passes_the_small_baseline_validator(self):
        self.assertEqual(validate(copy.deepcopy(self.original)), [])

    def test_baseline_accepts_missing_hash_but_auditor_check_rejects_it(self):
        d = copy.deepcopy(self.original)
        del d["sources"][0]["sha256"]
        self.assertEqual(validate(d), [])
        self.assertTrue(any(x.startswith("invalid_sha256:") for x in source_identity_errors(d)))

    def test_baseline_accepts_page_outside_declared_scope_but_auditor_rejects_it(self):
        d = copy.deepcopy(self.original)
        source = d["sources"][0]
        n = source["pages"]
        d["pages"].append({"page_id": f"{source['source_id']}:PDF:{n}", "source_id": source["source_id"], "pdf_page": n, "printed_label": None, "disposition": "DEFERRED", "modalities": [], "evidence_ids": [], "issue": "Synthetic extra page"})
        self.assertEqual(validate(d), [])
        self.assertTrue(any(x.startswith("page_outside_scope:") for x in page_scope_errors(d)))

    def test_baseline_accepts_page_id_that_does_not_encode_its_location(self):
        d = copy.deepcopy(self.original)
        old = d["pages"][0]["page_id"]
        new = "P-SILENT-REMAP"
        d["pages"][0]["page_id"] = new
        for e in d["evidence"]:
            e["page_ids"] = [new if x == old else x for x in e["page_ids"]]
        self.assertEqual(validate(d), [])
        self.assertTrue(any(x.startswith("page_id_position_mismatch:") for x in page_scope_errors(d)))

    def test_baseline_accepts_included_coverage_with_dangling_destination(self):
        d = copy.deepcopy(self.original)
        d["coverage"][0]["destination"] = "NO-SUCH-CLAIM"
        self.assertEqual(validate(d), [])
        self.assertTrue(any(x.startswith("included_destination_not_claim:") for x in coverage_destination_errors(d)))

    def test_manifest_hash_drift_is_detected_from_copy_without_mutating_pilot(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            from shutil import copytree
            pilot = RUN / "prepared/pilot-v1"
            scratch = Path(td) / "pilot-v1"
            copytree(pilot, scratch)
            manifest = json.loads((scratch / "BATCH-MANIFEST.json").read_text(encoding="utf-8"))
            (scratch / "claims.jsonl").write_text("{}\n", encoding="utf-8")
            self.assertTrue(any(x == "manifest_hash_mismatch:claims.jsonl" for x in manifest_hash_errors(scratch, manifest)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
