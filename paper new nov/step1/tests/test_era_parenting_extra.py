"""Additional era_parenting tests: skip-path guard and file entry point.

TC-EP-07: a skeleton with a missing flagged child or parent fragment must
record it in report["skipped"] with a reason and must not raise.
TC-EP-08: apply_to_file writes the fixed skeleton and the parenting report
as a JSON pair on disk.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import era_parenting as ep  # noqa: E402


def test_missing_fragment_is_skipped_not_raised():
    # Minimal skeleton: only one level-1 era exists; none of the 9 flagged
    # children are present, so every decision must land in "skipped".
    skeleton = {
        "nodes": [
            {"id": "p1", "level": 1, "title": "Some Era (1800-1900)", "parent_id": None, "order": 1, "source_map": []},
            {"id": "c1", "level": 2, "title": "An unrelated chapter", "parent_id": "p1", "order": 1, "source_map": []},
        ]
    }
    report = ep.reparent(skeleton)
    assert report["moves"] == []
    assert len(report["skipped"]) == len(ep.OWNER_DECISIONS)
    for entry in report["skipped"]:
        assert entry["reason"] == "child or parent not found"
    # The unflagged node is untouched.
    assert skeleton["nodes"][1]["parent_id"] == "p1"


def test_apply_to_file_writes_skeleton_and_report_pair(tmp_path):
    skeleton_path = tmp_path / "skeleton.json"
    report_path = tmp_path / "parenting_report.json"
    skeleton = {
        "nodes": [
            {
                "id": "p-old", "level": 1, "title": "Bengal conquest era (1757-1818)",
                "parent_id": None, "order": 1, "source_map": [],
            },
            {
                "id": "p-new", "level": 1, "title": "Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1916)",
                "parent_id": None, "order": 2, "source_map": [],
            },
            {
                "id": "c1", "level": 2, "title": "The Partition of Bengal",
                "parent_id": "p-old", "order": 1, "source_map": [],
            },
        ]
    }
    skeleton_path.write_text(json.dumps(skeleton), encoding="utf-8")
    report = ep.apply_to_file(skeleton_path, report_path)
    assert report["moves_applied"] == 1
    assert report["moves"][0]["new_parent"].startswith("Militant Nationalism")
    # Skeleton on disk is fixed; report on disk parses and matches.
    written = json.loads(skeleton_path.read_text(encoding="utf-8"))
    by_id = {n["id"]: n for n in written["nodes"]}
    assert by_id["c1"]["parent_id"] == "p-new"
    on_disk = json.loads(report_path.read_text(encoding="utf-8"))
    assert on_disk["schema_version"] == ep.SCHEMA_VERSION
    assert on_disk["moves_applied"] == 1