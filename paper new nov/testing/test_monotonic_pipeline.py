"""Monotonic pipeline state contract tests for the Step 0 pipeline.

Covers step0/pipeline_state.py (build_current_index, compute_dirty_units,
update_pipeline_state monotonic guard, get_subject_scoped_paths,
compute_chapter_freshness, update_chapter_signoff) and read-only contract
assertions about step0/server.py (port 8089, independent-research route,
owner gates never auto-accepted). The server is never started; it is only
inspected as source text / route literals.

Follows the plain-function pytest style of step1/tests (tmp_path/monkeypatch
fixtures, parametrize). Filesystem isolation uses tmp_path; selected tests
patch the atomic-write / JSON-read seam with unittest.mock.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path
from unittest.mock import patch

import pytest

TESTS_DIR = Path(__file__).resolve().parent
NOV_ROOT = TESTS_DIR.parent
STEP0_DIR = NOV_ROOT / "step0"
SERVER_PATH = STEP0_DIR / "server.py"
PIPELINE_STATE_PATH = STEP0_DIR / "pipeline_state.py"
CONFIG_PATH = STEP0_DIR / "config.py"


def _load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


# Loaded under a unique name so this suite cannot collide with the unrelated
# tools/pipeline_state.py module when both end up on sys.path.
ps = _load_module("step0_pipeline_state_under_test", PIPELINE_STATE_PATH)
step0_config = _load_module("step0_config_under_test", CONFIG_PATH)

SERVER_SRC = SERVER_PATH.read_text(encoding="utf-8")
PIPELINE_SRC = PIPELINE_STATE_PATH.read_text(encoding="utf-8")


def _write_md(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _subject_root(tmp_path, subject="economy"):
    root = tmp_path / "work" / "subjects" / subject
    root.mkdir(parents=True, exist_ok=True)
    return root


@pytest.fixture()
def subject_root(tmp_path):
    return _subject_root(tmp_path)


# ---------------------------------------------------------------------------
# build_current_index
# ---------------------------------------------------------------------------

def test_build_current_index_structure_subject_and_timestamp(subject_root):
    _write_md(
        subject_root / "current" / "ca_01_economy_basics.md",
        "# Economy Basics\n\n<!-- page: 1 -->\n\n## Sectors\n\nPrimary sector.\n",
    )
    result = ps.build_current_index(subject_root)

    assert result["schema_version"] == "step0.current_index.v1"
    assert result["subject"] == "economy"
    assert result["generated_at"].endswith("Z")
    assert "T" in result["generated_at"]
    assert result["count"] == 1
    assert result["current_affairs_count"] == 1
    assert result["subject_current_count"] == 1
    assert result["linked_current_affairs_count"] == 0
    assert isinstance(result["files"], list)
    assert isinstance(result["by_file"], dict)
    assert result["by_file"]["ca_01_economy_basics.md"] is result["files"][0]


def test_build_current_index_file_entry_hash_pages_and_tags(subject_root):
    text = (
        "# Economy Basics\n\n<!-- page: 1 -->\n\nBody t-01.\n\n"
        "<!-- page: 2 -->\n\n## Sector Detail\n\nMore.\n"
    )
    md = _write_md(subject_root / "current" / "ca_01_economy_basics.md", text)
    result = ps.build_current_index(subject_root)
    entry = result["files"][0]

    assert entry["file"] == "ca_01_economy_basics.md"
    assert entry["id"] == "ca_01_economy_basics"
    assert entry["rel_path"] == "current/ca_01_economy_basics.md"
    assert entry["origin"] == "subject_current"
    assert entry["kind"] == "current_affairs"
    assert entry["title"] == "Economy Basics"
    assert entry["page_count"] == 2
    assert result["total_pages"] == 2
    # Compare against actual file bytes: Windows write_text emits CRLF.
    assert entry["bytes"] == len(md.read_bytes())
    assert entry["sha256"] == hashlib.sha256(md.read_bytes()).hexdigest()
    assert entry["updated_at"].endswith("Z")
    assert "t-01" in entry["toc_topic_tags"]


def test_build_current_index_multiple_files_counts(subject_root):
    _write_md(subject_root / "current" / "ca_01_a.md", "# A\n\n<!-- page: 1 -->\n")
    _write_md(subject_root / "current" / "ca_02_b.md", "# B\n\nno page markers here\n")
    result = ps.build_current_index(subject_root)

    assert result["count"] == 2
    assert result["subject_current_count"] == 2
    # Fallback page count is 1 for non-empty text without page markers.
    assert result["total_pages"] == 2
    assert [e["file"] for e in result["files"]] == ["ca_01_a.md", "ca_02_b.md"]
    assert result["current_sha256"]


def test_build_current_index_empty_subject(subject_root):
    (subject_root / "current").mkdir(parents=True, exist_ok=True)
    result = ps.build_current_index(subject_root)

    assert result["count"] == 0
    assert result["files"] == []
    assert result["total_pages"] == 0
    assert result["current_sha256"] == hashlib.sha256(b"").hexdigest()


def test_build_current_index_writes_index_file(subject_root):
    _write_md(subject_root / "current" / "ca_01_a.md", "# A\n")
    result = ps.build_current_index(subject_root)

    on_disk = json.loads((subject_root / "current_index.json").read_text(encoding="utf-8"))
    assert on_disk == result


def test_build_current_index_uses_atomic_write(subject_root):
    _write_md(subject_root / "current" / "ca_01_a.md", "# A\n")
    with patch.object(ps, "_atomic_write_json") as mock_write:
        result = ps.build_current_index(subject_root)

    mock_write.assert_called_once()
    written_path = mock_write.call_args.args[0]
    assert written_path.name == "current_index.json"
    assert result["count"] == 1


def test_build_current_index_linked_current_affairs(tmp_path):
    root = _subject_root(tmp_path, "geography")
    (root / "current").mkdir(parents=True, exist_ok=True)
    linked_dir = tmp_path / "work" / "subjects" / "current_affairs" / "current" / "india_geo_2024"
    linked_dir.mkdir(parents=True)
    (linked_dir / "step0_meta.json").write_text(
        json.dumps({"linked_subjects": ["geography"], "title": "India Geography 2024"}),
        encoding="utf-8",
    )
    _write_md(
        linked_dir / "book.md",
        "# India Geography\n\n<!-- page: 1 -->\n\n## Rivers\n\nText.\n",
    )
    result = ps.build_current_index(root)

    assert result["linked_current_affairs_count"] == 1
    assert result["count"] == 1
    entry = result["files"][0]
    assert entry["origin"] == "linked_current_affairs"
    assert entry["file"] == "current_affairs/india_geo_2024/book.md"
    assert entry["linked_subjects"] == ["geography"]


def test_build_current_index_unlinked_current_affairs_excluded(tmp_path):
    root = _subject_root(tmp_path, "geography")
    (root / "current").mkdir(parents=True, exist_ok=True)
    linked_dir = tmp_path / "work" / "subjects" / "current_affairs" / "current" / "other_2024"
    linked_dir.mkdir(parents=True)
    (linked_dir / "step0_meta.json").write_text(
        json.dumps({"linked_subjects": ["polity"]}), encoding="utf-8"
    )
    _write_md(linked_dir / "book.md", "# Other\n")
    result = ps.build_current_index(root)

    assert result["linked_current_affairs_count"] == 0
    assert result["count"] == 0


# ---------------------------------------------------------------------------
# compute_dirty_units
# ---------------------------------------------------------------------------

def _entry(file, sha, tags):
    return {"file": file, "id": Path(file).stem, "sha256": sha, "toc_topic_tags": tags}


def test_compute_dirty_units_added_files(subject_root):
    prev = {"files": []}
    new = {"files": [_entry("current/ca_01.md", "hash-a", ["t-01"])]}
    result = ps.compute_dirty_units(subject_root, prev, new)

    assert result["schema_version"] == "step1.dirty_units.v1"
    assert result["subject"] == "economy"
    assert result["generated_at"].endswith("Z")
    assert result["has_changes"] is True
    assert result["added_files"] == ["current/ca_01.md"]
    assert result["changed_files"] == []
    assert result["removed_files"] == []
    assert result["dirty_units"] == ["t-01"]
    assert result["dirty_count"] == 1


def test_compute_dirty_units_changed_file_by_hash(subject_root):
    prev = {"files": [_entry("current/ca_01.md", "old-hash", ["t-01"])]}
    new = {"files": [_entry("current/ca_01.md", "new-hash", ["t-01"])]}
    result = ps.compute_dirty_units(subject_root, prev, new)

    assert result["has_changes"] is True
    assert result["changed_files"] == ["current/ca_01.md"]
    assert result["added_files"] == []
    assert result["dirty_units"] == ["t-01"]


def test_compute_dirty_units_untouched_units_preserved(subject_root):
    prev = {"files": [_entry("current/ca_01.md", "same-hash", ["t-01"])]}
    new = {"files": [_entry("current/ca_01.md", "same-hash", ["t-01"])]}
    result = ps.compute_dirty_units(subject_root, prev, new)

    assert result["has_changes"] is False
    assert result["untouched_files"] == ["current/ca_01.md"]
    assert result["dirty_units"] == []
    assert result["dirty_count"] == 0
    assert result["untouched_units"] == ["t-01"]


def test_compute_dirty_units_removed_files_not_dirty(subject_root):
    prev = {"files": [_entry("current/ca_01.md", "hash-a", ["t-01"])]}
    result = ps.compute_dirty_units(subject_root, prev, {"files": []})

    assert result["removed_files"] == ["current/ca_01.md"]
    assert result["has_changes"] is False
    assert result["dirty_units"] == []


def test_compute_dirty_units_shared_unit_dirty_wins(subject_root):
    # t-01 appears in both a changed file and an untouched file: it must be
    # reported dirty only, never simultaneously untouched.
    prev = {"files": [
        _entry("current/ca_01.md", "old-hash", ["t-01"]),
        _entry("current/ca_02.md", "same-hash", ["t-01", "t-02"]),
    ]}
    new = {"files": [
        _entry("current/ca_01.md", "new-hash", ["t-01"]),
        _entry("current/ca_02.md", "same-hash", ["t-01", "t-02"]),
    ]}
    result = ps.compute_dirty_units(subject_root, prev, new)

    assert result["dirty_units"] == ["t-01"]
    assert result["untouched_units"] == ["t-02"]


def test_compute_dirty_units_none_indexes(subject_root):
    result = ps.compute_dirty_units(subject_root, None, None)

    assert result["has_changes"] is False
    assert result["dirty_units"] == []
    assert result["added_files"] == []
    assert result["changed_files"] == []
    assert result["removed_files"] == []


def test_compute_dirty_units_writes_file(subject_root):
    result = ps.compute_dirty_units(subject_root, {"files": []}, {"files": [_entry("current/ca_01.md", "h", ["t-01"])]})
    on_disk = json.loads((subject_root / "dirty_units.json").read_text(encoding="utf-8"))
    assert on_disk == result


def test_compute_dirty_units_uses_atomic_write(subject_root):
    with patch.object(ps, "_atomic_write_json") as mock_write:
        ps.compute_dirty_units(subject_root, {"files": []}, {"files": [_entry("current/ca_01.md", "h", ["t-01"])]})
    mock_write.assert_called_once()
    assert mock_write.call_args.args[0].name == "dirty_units.json"


# ---------------------------------------------------------------------------
# Monotonic forward-only guard (update_pipeline_state)
# ---------------------------------------------------------------------------

def test_pipeline_state_default_for_missing_subject(subject_root):
    state = ps.read_pipeline_state(subject_root)

    assert state["schema_version"] == "pipeline.state.v1"
    assert state["subject"] == "economy"
    assert state["stage"] == "STEP0_INDEXED"
    assert state["stage_rank"] == 0
    assert state["toc_frozen"] is False
    assert state["owner_gates"] == {"step1_accept_toc": "PENDING", "step5_signoff": "PENDING"}
    assert state["history"] == []


def test_forward_transitions_across_all_stages(subject_root):
    for stage in ps.STAGE_ORDER:
        state = ps.update_pipeline_state(subject_root, {"stage": stage})
        assert state["stage"] == stage
        assert state["stage_rank"] == ps.STAGE_ORDER.index(stage)


def test_same_stage_update_is_allowed(subject_root):
    ps.update_pipeline_state(subject_root, {"stage": "STEP2_EVIDENCE_BUILT"})
    state = ps.update_pipeline_state(subject_root, {"stage": "STEP2_EVIDENCE_BUILT"})
    assert state["stage_rank"] == 3


@pytest.mark.parametrize("from_stage,to_stage", [
    ("STEP1_MATCHED", "STEP0_INDEXED"),
    ("STEP2_EVIDENCE_BUILT", "STEP1_MATCHED"),
    ("STEP3_CHAPTERS_WRITTEN", "STEP1_TOC_FROZEN"),
    ("STEP4_BOOK_ASSEMBLED", "STEP2_EVIDENCE_BUILT"),
    ("STEP5_SIGNED_OFF", "STEP0_INDEXED"),
])
def test_backward_transition_raises_value_error(subject_root, from_stage, to_stage):
    ps.update_pipeline_state(subject_root, {"stage": from_stage})
    with pytest.raises(ValueError, match="Monotonic forward-only violation"):
        ps.update_pipeline_state(subject_root, {"stage": to_stage})
    # The recorded stage must be unchanged after the rejected transition.
    assert ps.read_pipeline_state(subject_root)["stage"] == from_stage


def test_backward_transition_allowed_with_allow_rollback(subject_root):
    ps.update_pipeline_state(subject_root, {"stage": "STEP3_CHAPTERS_WRITTEN"})
    state = ps.update_pipeline_state(
        subject_root, {"stage": "STEP1_MATCHED"}, allow_rollback=True
    )

    assert state["stage"] == "STEP1_MATCHED"
    assert state["stage_rank"] == 1
    assert state["history"][-1]["rollback"] is True
    assert state["history"][-1]["from_stage"] == "STEP3_CHAPTERS_WRITTEN"


def test_backward_guard_blocks_write_before_persistence(subject_root):
    ps.update_pipeline_state(subject_root, {"stage": "STEP2_EVIDENCE_BUILT"})
    with patch.object(ps, "_atomic_write_json") as mock_write:
        with pytest.raises(ValueError, match="Monotonic forward-only violation"):
            ps.update_pipeline_state(subject_root, {"stage": "STEP0_INDEXED"})
    mock_write.assert_not_called()


def test_unknown_stage_raises_value_error(subject_root):
    with pytest.raises(ValueError, match="Unknown pipeline stage"):
        ps.update_pipeline_state(subject_root, {"stage": "STEP9_NOPE"})


def test_numeric_stage_and_alias_canonicalized(subject_root):
    state = ps.update_pipeline_state(subject_root, {"stage": 4})
    assert state["stage"] == "STEP3_CHAPTERS_WRITTEN"

    state = ps.update_pipeline_state(subject_root, {"stage": "STEP4"})
    assert state["stage"] == "STEP4_BOOK_ASSEMBLED"
    assert state["stage_rank"] == 5


def test_toc_unfreeze_guard(subject_root):
    ps.update_pipeline_state(subject_root, {"stage": "STEP1_TOC_FROZEN", "toc_frozen": True})
    with pytest.raises(ValueError, match="cannot unfreeze"):
        ps.update_pipeline_state(subject_root, {"toc_frozen": False})
    assert ps.read_pipeline_state(subject_root)["toc_frozen"] is True


def test_toc_unfreeze_allowed_with_allow_rollback(subject_root):
    ps.update_pipeline_state(subject_root, {"toc_frozen": True})
    state = ps.update_pipeline_state(subject_root, {"toc_frozen": False}, allow_rollback=True)
    assert state["toc_frozen"] is False


def test_history_records_forward_transitions(subject_root):
    ps.update_pipeline_state(subject_root, {"stage": "STEP1_MATCHED"})
    state = ps.update_pipeline_state(subject_root, {"stage": "STEP1_TOC_FROZEN"})

    assert len(state["history"]) == 2
    assert state["history"][0]["from_stage"] == "STEP0_INDEXED"
    assert state["history"][0]["to_stage"] == "STEP1_MATCHED"
    assert state["history"][0]["rollback"] is False
    assert state["history"][1]["to_stage"] == "STEP1_TOC_FROZEN"
    assert state["history"][1]["timestamp"].endswith("Z")


def test_history_capped_at_100(subject_root):
    # Production keeps history[-100:] and persists it verbatim.
    state = None
    for _ in range(105):
        state = ps.update_pipeline_state(subject_root, {"stage": "STEP0_INDEXED"})
    assert len(state["history"]) == 100


@pytest.mark.parametrize("alias,rank", [
    ("STEP0", 0), ("STEP0_INDEXED", 0),
    ("STEP1", 1), ("STEP1_MATCHED", 1), ("STEP1_DELTA_MATCHED", 1),
    ("STEP1_TOC_FROZEN", 2), ("STEP1_ACCEPTED", 2),
    ("STEP2", 3), ("STEP2_EVIDENCE_BUILT", 3),
    ("STEP3", 4), ("STEP3_CHAPTERS_WRITTEN", 4),
    ("STEP4", 5), ("STEP4_BOOK_ASSEMBLED", 5),
    ("STEP5", 6), ("STEP5_SIGNED_OFF", 6),
])
def test_stage_alias_to_rank(alias, rank):
    assert ps._stage_rank(alias) == rank


def test_record_stage_name_is_update_pipeline_state():
    # The contract's record_stage(subject, unit, stage) concept is realised
    # in production as update_pipeline_state(subject_dir, {"stage": ...}).
    assert callable(ps.update_pipeline_state)
    assert "Allow_rollback" not in PIPELINE_SRC  # guard is lowercase allow_rollback
    assert "allow_rollback" in PIPELINE_SRC


# ---------------------------------------------------------------------------
# Subject-scoped path resolution
# ---------------------------------------------------------------------------

def test_subject_scoped_canonical_paths(tmp_path):
    runtime = tmp_path / "runtime"
    runtime.mkdir(parents=True)
    paths = ps.get_subject_scoped_paths(runtime, "economy")

    assert paths["subject"] == "economy"
    assert paths["step3_chapters_dir"] == runtime / "step3" / "economy" / "chapters"
    assert paths["step4_book_html"] == runtime / "step4" / "economy" / "book.html"
    assert paths["step4_book_pdf"] == runtime / "step4" / "economy" / "book_proof.pdf"
    assert paths["step5_owner_signoff"] == runtime / "step5" / "owner_signoff.economy.json"
    assert paths["step2_register"] == runtime / "step2" / "economy" / "our_data.json"
    assert all(v is False for v in paths["using_legacy_fallback"].values())


def test_subject_scoped_slug_sanitized(tmp_path):
    paths = ps.get_subject_scoped_paths(tmp_path, "Modern History")
    assert paths["subject"] == "modern-history"
    assert paths["step5_owner_signoff"].name == "owner_signoff.modern-history.json"


@pytest.mark.parametrize("bad_subject", ["", "   ", "!!!"])
def test_subject_scoped_rejects_empty_subject(tmp_path, bad_subject):
    with pytest.raises(ValueError):
        ps.get_subject_scoped_paths(tmp_path, bad_subject)


def test_subject_scoped_legacy_fallback_reads(tmp_path):
    runtime = tmp_path / "runtime"
    (runtime / "step2" / "subject").mkdir(parents=True)
    (runtime / "step2" / "subject" / "our_data.json").write_text("{}", encoding="utf-8")
    (runtime / "step3" / "chapters").mkdir(parents=True)
    (runtime / "step4").mkdir(parents=True)
    (runtime / "step4" / "book.html").write_text("<html></html>", encoding="utf-8")
    (runtime / "step5").mkdir(parents=True, exist_ok=True)
    (runtime / "step5" / "owner_signoff.json").write_text("{}", encoding="utf-8")

    paths = ps.get_subject_scoped_paths(runtime, "economy")

    # Canonical write paths stay subject-scoped; read paths fall back legacy.
    assert paths["step3_chapters_dir"] == runtime / "step3" / "economy" / "chapters"
    assert paths["read_step3_chapters_dir"] == runtime / "step3" / "chapters"
    assert paths["read_step4_book_html"] == runtime / "step4" / "book.html"
    assert paths["read_step5_owner_signoff"] == runtime / "step5" / "owner_signoff.json"
    assert paths["using_legacy_fallback"]["step3_chapters_dir"] is True
    assert paths["using_legacy_fallback"]["step5_owner_signoff"] is True


def test_subject_scoped_canonical_preferred_over_legacy(tmp_path):
    runtime = tmp_path / "runtime"
    canonical = runtime / "step4" / "economy"
    canonical.mkdir(parents=True)
    (canonical / "book.html").write_text("<html>new</html>", encoding="utf-8")
    (runtime / "step4").mkdir(parents=True, exist_ok=True)
    (runtime / "step4" / "book.html").write_text("<html>old</html>", encoding="utf-8")

    paths = ps.get_subject_scoped_paths(runtime, "economy")

    assert paths["read_step4_book_html"] == canonical / "book.html"
    assert paths["using_legacy_fallback"]["step4_book_html"] is False


def test_subject_scoped_alt_subjects_path(tmp_path):
    runtime = tmp_path / "runtime"
    alt = runtime / "step4" / "subjects" / "economy"
    alt.mkdir(parents=True)
    (alt / "book.html").write_text("<html>alt</html>", encoding="utf-8")

    paths = ps.get_subject_scoped_paths(runtime, "economy")

    assert paths["read_step4_book_html"] == alt / "book.html"
    assert paths["using_legacy_fallback"]["step4_book_html"] is False


# ---------------------------------------------------------------------------
# Chapter freshness: UP_TO_DATE vs UPDATE_AVAILABLE
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("meta,latest_ev,latest_ca,badge,ev_changed,ca_changed", [
    ({"evidence_sha256": "ev-1", "current_sha256": "ca-1"}, "ev-1", "ca-1", "UP_TO_DATE", False, False),
    ({"evidence_sha256": "ev-old", "current_sha256": "ca-1"}, "ev-new", "ca-1", "UPDATE_AVAILABLE", True, False),
    ({"evidence_sha256": "ev-1", "current_sha256": "ca-old"}, "ev-1", "ca-new", "UPDATE_AVAILABLE", False, True),
    ({"evidence_sha256": "ev-old", "current_sha256": "ca-old"}, "ev-new", "ca-new", "UPDATE_AVAILABLE", True, True),
    ({}, None, None, "UP_TO_DATE", False, False),
    ({"evidence_sha256": "ev-1", "current_sha256": "ca-1"}, None, None, "UP_TO_DATE", False, False),
])
def test_chapter_freshness_hash_cases(meta, latest_ev, latest_ca, badge, ev_changed, ca_changed):
    result = ps.compute_chapter_freshness(meta, latest_ev, latest_ca)
    assert result["badge"] == badge
    assert result["is_fresh"] is (badge == "UP_TO_DATE")
    assert result["evidence_changed"] is ev_changed
    assert result["current_changed"] is ca_changed
    assert result["overwrite_blocked"] is True


def test_chapter_freshness_no_stored_hash_with_latest_is_update(tmp_path):
    # A chapter with no stored hash cannot be proven fresh against a new hash.
    result = ps.compute_chapter_freshness({}, "ev-new", None)
    assert result["badge"] == "UPDATE_AVAILABLE"
    assert result["evidence_changed"] is True
    assert result["stored_evidence_sha256"] is None
    assert result["latest_evidence_sha256"] == "ev-new"


def test_frontend_dist_freshness_by_mtime(tmp_path):
    # The mtime-based freshness contract realised in this module.
    frontend = tmp_path / "frontend"
    src = frontend / "src"
    dist = frontend / "dist"
    src.mkdir(parents=True)
    dist.mkdir(parents=True)
    src_file = src / "app.js"
    dist_file = dist / "index.html"
    src_file.write_text("src", encoding="utf-8")
    dist_file.write_text("dist", encoding="utf-8")

    # Source newer than dist: stale.
    future = time.time() + 3600
    os.utime(src_file, (future, future))
    os.utime(dist_file, (time.time() - 3600, time.time() - 3600))
    stale = ps.check_frontend_dist_freshness(frontend)
    assert stale["stale"] is True
    assert stale["newest_src_mtime"] > stale["dist_mtime"]

    # Dist newer than every source: fresh.
    os.utime(src_file, (time.time() - 3600, time.time() - 3600))
    os.utime(dist_file, (future, future))
    fresh = ps.check_frontend_dist_freshness(frontend)
    assert fresh["stale"] is False


def test_frontend_dist_freshness_missing_dist_is_stale(tmp_path):
    frontend = tmp_path / "frontend"
    (frontend / "src").mkdir(parents=True)
    (frontend / "src" / "app.js").write_text("src", encoding="utf-8")
    result = ps.check_frontend_dist_freshness(frontend)
    assert result["stale"] is True
    assert result["dist_mtime"] is None


# ---------------------------------------------------------------------------
# Per-chapter sign-off isolation
# ---------------------------------------------------------------------------

def test_signoff_new_chapter_pending_never_auto_signed(tmp_path):
    path = tmp_path / "step5" / "owner_signoff.economy.json"
    manifest = ps.update_chapter_signoff(path, "ch01", "sha-111", "PENDING")

    chapter = manifest["chapters"]["ch01"]
    assert chapter["status"] == "PENDING"
    assert chapter["auto_signed"] is False
    assert manifest["auto_signed"] is False
    assert manifest["summary"] == {
        "total_chapters": 1, "signed": 0, "pending_re_signoff": 0,
        "pending": 1, "rejected": 0, "all_signed": False,
    }


def test_signoff_explicit_signed_records_signer(tmp_path):
    path = tmp_path / "owner_signoff.economy.json"
    manifest = ps.update_chapter_signoff(path, "ch01", "sha-111", "SIGNED", signed_by="Owner")

    chapter = manifest["chapters"]["ch01"]
    assert chapter["status"] == "SIGNED"
    assert chapter["signed_by"] == "Owner"
    assert chapter["signed_at"].endswith("Z")
    assert manifest["summary"]["all_signed"] is True


def test_signoff_signed_chapter_untouched_when_other_chapter_changes(tmp_path):
    path = tmp_path / "owner_signoff.economy.json"
    ps.update_chapter_signoff(path, "ch01", "sha-111", "SIGNED", signed_by="Owner")
    manifest = ps.update_chapter_signoff(path, "ch02", "sha-222", "PENDING")

    ch01 = manifest["chapters"]["ch01"]
    assert ch01["status"] == "SIGNED"
    assert ch01["chapter_sha256"] == "sha-111"
    assert ch01["signed_by"] == "Owner"
    assert manifest["summary"]["signed"] == 1


def test_signoff_regenerated_chapter_pending_resignoff(tmp_path):
    path = tmp_path / "owner_signoff.economy.json"
    ps.update_chapter_signoff(path, "ch01", "sha-111", "SIGNED", signed_by="Owner")
    manifest = ps.update_chapter_signoff(path, "ch01", "sha-999", "PENDING")

    chapter = manifest["chapters"]["ch01"]
    assert chapter["status"] == "PENDING_RE_SIGNOFF"
    assert chapter["chapter_sha256"] == "sha-999"
    assert chapter["previous_chapter_sha256"] == "sha-111"
    assert chapter["auto_signed"] is False
    assert manifest["summary"]["pending_re_signoff"] == 1
    assert manifest["summary"]["signed"] == 0


@pytest.mark.parametrize("requested", ["AUTO", "REFRESHED", ""])
def test_signoff_auto_alias_maps_to_pending_resignoff(tmp_path, requested):
    path = tmp_path / "owner_signoff.economy.json"
    manifest = ps.update_chapter_signoff(path, "ch01", "sha-111", requested)
    assert manifest["chapters"]["ch01"]["status"] == "PENDING_RE_SIGNOFF"


def test_signoff_explicit_resign_after_regeneration(tmp_path):
    path = tmp_path / "owner_signoff.economy.json"
    ps.update_chapter_signoff(path, "ch01", "sha-111", "SIGNED")
    ps.update_chapter_signoff(path, "ch01", "sha-999", "PENDING")
    manifest = ps.update_chapter_signoff(path, "ch01", "sha-999", "SIGNED", signed_by="Owner")

    chapter = manifest["chapters"]["ch01"]
    assert chapter["status"] == "SIGNED"
    assert chapter["signed_by"] == "Owner"
    assert manifest["summary"]["all_signed"] is True


def test_signoff_persists_to_disk_subject_scoped(tmp_path):
    runtime = tmp_path / "runtime"
    signoff_path = ps.get_subject_scoped_paths(runtime, "economy")["step5_owner_signoff"]
    ps.update_chapter_signoff(signoff_path, "ch01", "sha-111", "PENDING")

    assert signoff_path.name == "owner_signoff.economy.json"
    on_disk = json.loads(signoff_path.read_text(encoding="utf-8"))
    assert on_disk["chapters"]["ch01"]["chapter_sha256"] == "sha-111"


@pytest.mark.parametrize("chapter_id,sha,status", [
    ("", "sha-111", "PENDING"),
    ("ch01", "", "PENDING"),
    ("ch01", "sha-111", "MAYBE_SIGNED"),
])
def test_signoff_rejects_invalid_inputs(tmp_path, chapter_id, sha, status):
    with pytest.raises(ValueError):
        ps.update_chapter_signoff(tmp_path / "owner_signoff.economy.json", chapter_id, sha, status)


def test_signoff_with_unreadable_existing_manifest_starts_fresh(tmp_path):
    # Patch the JSON-read seam: a corrupt/missing manifest yields a fresh one
    # instead of crashing, and the atomic-write seam captures the payload.
    path = tmp_path / "owner_signoff.economy.json"
    with patch.object(ps, "_read_json", return_value=None), \
            patch.object(ps, "_atomic_write_json") as mock_write:
        manifest = ps.update_chapter_signoff(path, "ch01", "sha-111", "PENDING")

    mock_write.assert_called_once()
    assert manifest["chapters"]["ch01"]["status"] == "PENDING"
    assert mock_write.call_args.args[1]["auto_signed"] is False


# ---------------------------------------------------------------------------
# step0/server.py read-only assertions (server is never started)
# ---------------------------------------------------------------------------

def test_server_port_8089_hardcoded_default():
    assert step0_config.DEFAULT_PORT == 8089
    assert step0_config.LEARNING_STUDIO_PORT == 8089
    assert step0_config.get_port(8089) == 8089
    # server.py falls back to the same literal when config import fails.
    assert "os.environ.get('LEARNING_STUDIO_PORT', '8089')" in SERVER_SRC


def test_server_independent_research_route_registered():
    assert "'/api/step1/independent-research'" in SERVER_SRC
    assert "/api/step1/research" in SERVER_SRC
    assert "run_independent_research" in SERVER_SRC


def test_server_pipeline_gates_default_pending():
    assert "'step1_accept_toc': 'PENDING'" in PIPELINE_SRC
    assert "'step5_signoff': 'PENDING'" in PIPELINE_SRC
    # Onboarding initialises the same PENDING gates and reports no auto-accept.
    assert "'step1_accept_toc': 'PENDING'" in SERVER_SRC
    assert "'step5_signoff': 'PENDING'" in SERVER_SRC
    assert "'owner_gates_auto_accepted': False" in SERVER_SRC


def test_server_accepted_gate_only_written_by_record_helper():
    # The single ACCEPTED assignment lives in _record_step1_acceptance_state;
    # reaching it requires an explicit accept endpoint to have succeeded.
    assert SERVER_SRC.count("'step1_accept_toc': 'ACCEPTED'") == 1
    helper_at = SERVER_SRC.index("def _record_step1_acceptance_state")
    accepted_at = SERVER_SRC.index("'step1_accept_toc': 'ACCEPTED'")
    assert helper_at < accepted_at < helper_at + 1500

    lines = SERVER_SRC.splitlines()
    call_lines = [
        i for i, line in enumerate(lines)
        if "_record_step1_acceptance_state(" in line and "def " not in line
    ]
    assert len(call_lines) >= 3
    for idx in call_lines:
        window = "\n".join(lines[max(0, idx - 60):idx])
        assert (
            "accept_toc" in window
            or "prepared-toc/accept" in window
            or "accept_consolidated_toc" in window
            or "accept_prepared_toc" in window
        ), f"acceptance-state call at line {idx + 1} is not inside an explicit accept handler"


def test_server_non_accept_handlers_keep_toc_pending_m4_review():
    # TOC merge/build output stays PENDING_M4_REVIEW; it never writes ACCEPTED.
    assert "'acceptance_status': 'PENDING_M4_REVIEW'" in SERVER_SRC
    merge_at = SERVER_SRC.index("/api/step1/toc/merge")
    merge_block = SERVER_SRC[merge_at:merge_at + 1500]
    assert "PENDING_M4_REVIEW" in merge_block
    assert "_record_step1_acceptance_state" not in merge_block


def test_server_signoff_requires_explicit_signed_by():
    assert "/api/step5/sign-off" in SERVER_SRC
    assert "signed_by is required for explicit owner chapter sign-off" in SERVER_SRC
    assert "signed_by is required for explicit owner acceptance" in SERVER_SRC
    # Chapter sign-off defaults to PENDING_RE_SIGNOFF, not SIGNED.
    assert "data.get('status') or 'PENDING_RE_SIGNOFF'" in SERVER_SRC


@pytest.mark.parametrize(
    "src,label",
    [(SERVER_SRC, "server.py"), (PIPELINE_SRC, "pipeline_state.py")],
    ids=["server.py", "pipeline_state.py"],
)
def test_no_auto_signed_true_anywhere(src, label):
    assert "'auto_signed': True" not in src, label
    assert '"auto_signed": True' not in src, label
    assert "'owner_gate_auto_accepted': True" not in src, label


def test_server_no_auto_signed_gate_values():
    assert "'step5_signoff': 'SIGNED'" not in SERVER_SRC
    assert '"step5_signoff": "SIGNED"' not in SERVER_SRC
    assert "'auto_signed': False" in SERVER_SRC
