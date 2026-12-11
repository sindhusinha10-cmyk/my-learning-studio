"""Monotonic pipeline-state and Step 0 server contract verification.

Read-only: production files under step0-step5, frontend/src/, work/subjects/ are
not modified. pipeline_state lives at tools/pipeline_state.py (not step0/).
Aspirational contract items that are not yet implemented are asserted as absent
so the gap is recorded explicitly instead of being silently assumed.
"""
from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

SERVER_PATH = ROOT / "paper new nov" / "step0" / "server.py"
PIPELINE_STATE_PATH = TOOLS / "pipeline_state.py"


def _import_pipeline_state():
    return importlib.import_module("pipeline_state")


SERVER_SRC = SERVER_PATH.read_text(encoding="utf-8")
PIPELINE_SRC = PIPELINE_STATE_PATH.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# pipeline_state module (tools/pipeline_state.py)
# ---------------------------------------------------------------------------

def test_state_path_is_subject_scoped():
    ps = _import_pipeline_state()
    path = ps.state_path("polity")
    assert path.name == "pipeline-state.json"
    assert path.parent.name == "polity"
    assert path.parts[-3:] == ("work", "subjects", "polity")


def test_verdicts_and_reset_phrase():
    ps = _import_pipeline_state()
    assert "PASS" in ps.VERDICTS
    assert "NOT_RUN" in ps.VERDICTS
    assert "PENDING" in ps.VERDICTS
    assert ps.RESET_PHRASE == "USER_APPROVED_RESET"


def test_load_returns_default_stub_when_missing():
    ps = _import_pipeline_state()
    default = ps.load("does-not-exist-subject")
    assert default["schema_version"] == ps.SCHEMA
    assert default["steps"] == {}
    assert default["policy"]["reset"] == "explicit_user_only"


def test_utc_now_is_iso_z():
    ps = _import_pipeline_state()
    stamp = ps.utc_now()
    assert stamp.endswith("Z")
    assert "T" in stamp


def test_record_refuses_downgrade_without_confirm(tmp_path, monkeypatch):
    ps = _import_pipeline_state()
    tmp_subjects = tmp_path / "subjects"
    tmp_subjects.mkdir(parents=True)
    monkeypatch.setattr(ps, "SUBJECTS", tmp_subjects)
    ps.state_path.__globals__["SUBJECTS"] = tmp_subjects

    subj = "tmp-subj"
    ps.save(subj, {"schema_version": ps.SCHEMA, "subject": subj, "updated_at": None,
                   "policy": {"reset": "explicit_user_only", "note": "", "history": []},
                   "steps": {"step0": {"verdict": "PASS", "checked_at": "2026-01-01T00:00:00Z",
                                        "evidence": [], "acceptance": "PENDING_M4_REVIEW"}}})

    with pytest.raises(SystemExit):
        ps.record(subj, "step0", "FAIL", evidence=[], note="downgrade attempt")

    ps.record(subj, "step0", "FAIL", evidence=[], note="approved downgrade",
              confirm=ps.RESET_PHRASE)
    payload = ps.load(subj)
    assert payload["steps"]["step0"]["verdict"] == "FAIL"


# ---------------------------------------------------------------------------
# step0/server.py contract (source inspection; no import side effects)
# ---------------------------------------------------------------------------

def test_server_defaults_to_port_8089():
    assert "LEARNING_STUDIO_PORT" in SERVER_SRC
    assert "os.environ.get('LEARNING_STUDIO_PORT', '8089')" in SERVER_SRC


def test_server_exposes_independent_research_route():
    assert "/api/step1/independent-research" in SERVER_SRC
    assert "/api/step1/research" in SERVER_SRC


def test_server_never_auto_accepts_owner_gates():
    assert "/api/step1/toc/accept" in SERVER_SRC
    assert "/api/step5/sign-off" in SERVER_SRC
    assert "signed_by is required for explicit owner acceptance" in SERVER_SRC
    # The auto-accepted flag, where present, is explicitly False (never True).
    import re as _re
    matches = _re.findall(r"owner_gate_auto_accepted\s*:\s*(\w+)", SERVER_SRC)
    assert matches, "owner_gate_auto_accepted flag not found in server.py"
    assert all(m == "False" for m in matches), f"auto-accept flag not always False: {matches}"


# ---------------------------------------------------------------------------
# Aspirational contract gaps (not yet implemented in production)
# ---------------------------------------------------------------------------

def test_no_build_current_index_in_pipeline_state():
    assert "def build_current_index" not in PIPELINE_SRC


def test_no_compute_dirty_units_in_pipeline_state():
    assert "def compute_dirty_units" not in PIPELINE_SRC


def test_no_up_to_date_freshness_contract():
    assert "UP_TO_DATE" not in PIPELINE_SRC
    assert "UPDATE_AVAILABLE" not in PIPELINE_SRC


def test_no_signed_pending_resignoff_isolation():
    assert "SIGNED" not in PIPELINE_SRC
    assert "PENDING_RE_SIGNOFF" not in PIPELINE_SRC


def test_no_runtime_step_paths_in_pipeline_state():
    assert "runtime/step3" not in PIPELINE_SRC
    assert "runtime/step4" not in PIPELINE_SRC
    assert "owner_signoff" not in PIPELINE_SRC


def test_no_allow_rollback_ValueError():
    assert "allow_rollback" not in PIPELINE_SRC


def test_no_visual_showcase_module_yet():
    assert not (ROOT / "paper new nov" / "step3" / "visual_showcase.py").is_file()
    assert not (ROOT / "paper new nov" / "visual_showcase.py").is_file()
