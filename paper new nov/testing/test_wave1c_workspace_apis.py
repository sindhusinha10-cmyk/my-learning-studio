"""Contract tests for the Wave 1C workspace APIs.

Covers paper new nov/step0/routers/wave1c_workspace_apis.py through its pure
builders and its lazily built FastAPI router: the unified sub-step ledger,
Gate C media provenance, Step 0 OCR health, quarantine actions, and Step 2.5
pilot calibration. Everything runs against throwaway tmp_path artifacts and a
tmp_path SQLite store; no server is started and no network is touched.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

STEP0_DIR = Path(__file__).resolve().parents[1] / "step0"
NOV_ROOT = STEP0_DIR.parent
for _path in (NOV_ROOT, STEP0_DIR):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from db_store import FactoryDBStore  # noqa: E402
from routers import wave1c_workspace_apis as w1c  # noqa: E402

EXPECTED_STOPS = ["0", "1", "2", "2.5", "3-4", "5"]
EXPECTED_SUBSTEP_IDS = {
    "0A", "0B", "0C", "0D",
    "1A", "1B", "1C", "1D", "1E", "1F",
    "2A", "2B", "2C", "2D",
    "2.5A", "2.5B", "2.5C",
    "3A", "3B", "3C", "3D", "3E",
    "4A", "4B", "4C",
    "5A", "5B", "5C", "5D",
}
STATUSES = {"IDLE", "WAITING_OWNER", "PASS", "PARTIAL", "STALE", "FAIL", "LIVE"}


@pytest.fixture()
def store(tmp_path, monkeypatch):
    monkeypatch.delenv("NEON_DATABASE_URL", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("FACTORY_ALLOW_DRIVE_SYNC", raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / "factory.db")


@pytest.fixture()
def client(store, tmp_path):
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    app = FastAPI()
    app.include_router(w1c.build_wave1c_router(tmp_path, store=store))
    return TestClient(app)


def _write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def _write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Unified sub-step ledger
# ---------------------------------------------------------------------------

def test_substeps_shape_with_no_artifacts(tmp_path, store):
    payload = w1c.build_substeps_payload(tmp_path, "polity", store)

    assert payload["ok"] is True
    assert payload["subject"] == "polity"
    assert [stop["stop"] for stop in payload["stops"]] == EXPECTED_STOPS
    by_id = {sub["id"]: sub for sub in payload["substeps"]}
    assert set(by_id) == EXPECTED_SUBSTEP_IDS
    assert payload["counts"]["total"] == len(EXPECTED_SUBSTEP_IDS)
    assert sum(len(stop["substeps"]) for stop in payload["stops"]) == len(EXPECTED_SUBSTEP_IDS)
    assert payload["owner_gates"] == {}
    for sub in payload["substeps"]:
        assert {"id", "stop", "label", "status", "is_stale", "bullets", "report_path", "allure_url"} <= set(sub)
        assert set(sub["bullets"]) == {"found", "passed", "failed", "next"}
        assert sub["status"] in STATUSES
        assert sub["stop"] in EXPECTED_STOPS


def test_substeps_partial_report_is_never_pass(tmp_path, store):
    _write_json(
        tmp_path / "work" / "subjects" / "polity" / "reports" / "step1" / "validation.json",
        {
            "ok": True,
            "counts": {"passed": 1, "failed": 0, "total": 2},
            "c1_checklist": [{"id": "C1", "status": "NOT_RUN"}],
        },
    )

    payload = w1c.build_substeps_payload(tmp_path, "polity", store)
    by_id = {sub["id"]: sub for sub in payload["substeps"]}

    sub = by_id["1F"]
    assert sub["status"] == "PARTIAL"
    assert sub["status"] != "PASS"
    assert sub["report_path"] == "work/subjects/polity/reports/step1/validation.json"
    assert payload["counts"]["PARTIAL"] >= 1


# ---------------------------------------------------------------------------
# Gate C media provenance
# ---------------------------------------------------------------------------

def test_media_provenance_manifest_absent(tmp_path):
    payload = w1c.build_media_provenance_payload(tmp_path)

    assert payload["ok"] is True
    assert payload["manifest_present"] is False
    assert payload["note"]
    assert payload["files"] == []
    assert payload["summary"]["total"] == 0
    assert payload["summary"]["publishable_blockers"] == 0


def test_media_provenance_summary_maps_manifest_counts(tmp_path):
    _write_json(
        tmp_path / "work" / "gates" / "MEDIA-PROVENANCE-MANIFEST.json",
        {
            "branch": "arena/deepai-master-factory",
            "counts": {
                "total_files": 3,
                "verified": 2,
                "by_media_role": {"INTERNAL_QA_SCREENSHOT": 1, "SAMPLE_AI_TEST_ONLY": 0},
                "unresolved_publishable_blockers": 1,
                "svg_min_font_below_12": 1,
                "publishable": 2,
                "non_publishable": 1,
            },
            "files": [
                {
                    "relative_path": "work/media/interfaces/fig-1.svg",
                    "sha256": "a" * 64,
                    "media_role": "INTERNAL_QA_SCREENSHOT",
                    "publishability": "non_publishable",
                    "svg_min_font_px": 10,
                    "svg_min_font_px_below_12": True,
                }
            ],
        },
    )

    payload = w1c.build_media_provenance_payload(tmp_path, "polity")
    summary = payload["summary"]

    assert payload["manifest_present"] is True
    assert payload["note"] == ""
    assert payload["branch"] == "arena/deepai-master-factory"
    assert summary["total"] == 3
    assert summary["verified"] == 2
    assert summary["internal_qa"] == 1
    assert summary["sample_only"] == 0
    assert summary["publishable_blockers"] == 1
    assert summary["svg_font_violations"] == 1
    assert summary["publishable"] == 2
    assert summary["non_publishable"] == 1
    assert len(payload["files"]) == 1
    assert payload["files"][0]["relative_path"] == "work/media/interfaces/fig-1.svg"
    assert payload["files"][0]["media_role"] == "INTERNAL_QA_SCREENSHOT"


# ---------------------------------------------------------------------------
# Step 0 OCR health
# ---------------------------------------------------------------------------

def test_ocr_health_no_source_is_clean_with_note(tmp_path, store):
    payload = w1c.build_ocr_health_payload(tmp_path, "polity", store)

    assert payload["status"] == "CLEAN"
    assert payload["files"] == []
    assert payload["files_total"] == 0
    assert payload["files_scanned"] == 0
    assert payload["read_only"] is True
    assert "No Step 0 source markdown found" in payload["note"]


def test_ocr_health_clean_book_is_clean(tmp_path, store):
    # Plain prose only: a bare markdown "#" heading token has no alphanumeric
    # characters, so _token_unreadable counts it as unreadable and one such
    # token in ten already crosses the 0.10 WARN ratio.
    _write_text(
        tmp_path / "work" / "subjects" / "polity" / "books" / "src" / "book.md",
        "Polity notes on the Constitution of India.\nThe supreme law of the land applies to every state.\n",
    )

    payload = w1c.build_ocr_health_payload(tmp_path, "polity", store)

    assert payload["status"] == "CLEAN"
    assert payload["files_scanned"] == 1
    assert payload["broken_glyph_count"] == 0
    assert payload["note"] == ""
    assert payload["files"][0]["status"] == "CLEAN"


def test_ocr_health_poison_book_is_read_only(tmp_path, store):
    book = _write_text(
        tmp_path / "work" / "subjects" / "polity" / "books" / "src" / "book.md",
        "�" * 40 + " (cid:12) (cid:13) normal tail words\n",
    )
    before = book.read_bytes()

    payload = w1c.build_ocr_health_payload(tmp_path, "polity", store)

    after = book.read_bytes()
    assert before == after
    assert payload["status"] == "POISON"
    assert payload["files_total"] == 1
    assert len(payload["files"]) == 1
    assert payload["broken_glyph_count"] > 0
    assert payload["files"][0]["broken_glyph_count"] > 0
    assert payload["files"][0]["status"] == "POISON"


# ---------------------------------------------------------------------------
# Step 0 quarantine actions
# ---------------------------------------------------------------------------

def test_quarantine_actions_over_http_persist_to_db_and_jsonl(client, store, tmp_path):
    ticket = store.create_quarantine_ticket("polity", "work/x/book.md", "ENCRYPTED")
    ticket_id = ticket["ticket_id"]

    for action, expected in (("re_ocr", "RETRY"), ("ignore", "EXCLUDE"), ("mark_unreadable", "RESOLVED")):
        res = client.post(
            "/api/step0/quarantine/" + ticket_id + "/action",
            json={"action": action, "note": "test " + action},
        )
        assert res.status_code == 200
        body = res.json()
        assert body["ok"] is True
        assert body["ticket"]["ticket_id"] == ticket_id
        assert body["ticket"]["status"] == expected
        assert body["ticket"]["persisted"] == "db"

    rows = store.list_quarantine_tickets(subject_slug="polity")
    assert len(rows) == 1
    assert rows[0]["status"] == "RESOLVED"

    audit = tmp_path / "paper new nov" / "runtime" / "step0" / "quarantine_actions.jsonl"
    assert audit.is_file()
    records = [json.loads(line) for line in audit.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert [rec["status"] for rec in records] == ["RETRY", "EXCLUDE", "RESOLVED"]
    assert all(rec["ticket_id"] == ticket_id for rec in records)


def test_quarantine_unknown_ticket_returns_404(client):
    res = client.post("/api/step0/quarantine/qt_missing/action", json={"action": "ignore"})

    assert res.status_code == 404
    assert "qt_missing" in res.json()["detail"]


def test_quarantine_invalid_action_returns_400(client, store):
    ticket = store.create_quarantine_ticket("polity", "work/x/book.md", "ENCRYPTED")

    bad = client.post("/api/step0/quarantine/" + ticket["ticket_id"] + "/action", json={"action": "nuke"})
    empty = client.post("/api/step0/quarantine/" + ticket["ticket_id"] + "/action", json={})

    assert bad.status_code == 400
    assert empty.status_code == 400


def test_quarantine_jsonl_audit_survives_store_failure(tmp_path):
    class _UnavailableStore:
        def _connect(self):
            raise RuntimeError("store unavailable")

        def _sql(self, query):
            return query

    result = w1c.apply_quarantine_action(
        tmp_path, "qt_orphan", "re_ocr", note="audit only", store=_UnavailableStore()
    )

    assert result is not None
    assert result["persisted"] == "jsonl"
    assert result["status"] == "RETRY"
    assert result["action"] == "re_ocr"
    audit = tmp_path / "paper new nov" / "runtime" / "step0" / "quarantine_actions.jsonl"
    records = [json.loads(line) for line in audit.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(records) == 1
    assert records[0]["ticket_id"] == "qt_orphan"
    assert records[0]["status"] == "RETRY"
    assert records[0]["note"] == "audit only"


# ---------------------------------------------------------------------------
# Step 2.5 pilot calibration
# ---------------------------------------------------------------------------

def test_pilot_calibration_not_ready_without_benchmark(tmp_path, store):
    payload = w1c.build_pilot_calibration_payload(tmp_path, "polity", store)

    assert payload["state"] == "NOT_READY"
    assert payload["benchmark"]["present"] is False
    assert payload["results"]["present"] is False
    assert payload["owner_gate"]["auto_signed"] is False
    assert payload["owner_gate"]["status"] == "PENDING_M4_REVIEW"


def test_pilot_calibration_ready_with_benchmark(tmp_path, store):
    _write_text(
        tmp_path / "work" / "gates" / "JUDGE-CALIBRATION-BENCHMARK-01.md",
        "# Judge Calibration Benchmark\n\n"
        "| Calibration Rule | gold fail recall must be 1.0 |\n"
        "| Target | step2_5 |\n"
        "| Results file | judge_calibration_results.json |\n\n"
        "### PASS-01\n\nGold pass sample.\n\n"
        "### FAIL-01\n\nGold fail sample.\n",
    )

    payload = w1c.build_pilot_calibration_payload(tmp_path, "polity", store)

    assert payload["state"] == "READY"
    assert payload["benchmark"]["present"] is True
    meta = payload["benchmark"]["metadata"]
    assert meta["benchmark_id"] == "JUDGE-CALIBRATION-BENCHMARK-01"
    assert meta["gold_pass_count"] == 1
    assert meta["gold_fail_count"] == 1
    assert meta["gold_set_count"] == 2
    assert meta["calibration_rule"] == "gold fail recall must be 1.0"
    assert meta["target_gate"] == "step2_5"
    assert meta["results_file"] == "judge_calibration_results.json"


def test_pilot_dry_run_is_offline_and_not_ok_without_toc(tmp_path, store):
    payload = w1c.run_pilot_calibration_dry_run(tmp_path, "polity", store)

    assert payload["dry_run"] is True
    assert payload["offline"] is True
    assert payload["paid_ai_calls"] == 0
    assert payload["ai_off"] is True
    assert payload["vault_locked"] is True
    assert payload["ok"] is False
    checks = {check["name"]: check for check in payload["checks"]}
    assert set(checks) == {"benchmark_file", "step1_toc_lock", "pilot_candidates"}
    assert checks["step1_toc_lock"]["ok"] is False
    assert payload["candidates"] == []
    assert payload["step1"]["toc_present"] is False
    assert payload["step1"]["auto_signed"] is False


def test_pilot_dry_run_ok_with_benchmark_and_two_candidates(tmp_path, store):
    _write_text(tmp_path / "work" / "gates" / "JUDGE-CALIBRATION-BENCHMARK-01.md", "# Benchmark\n")
    _write_json(
        tmp_path / "paper new nov" / "runtime" / "step1" / "polity" / "toc.json",
        {
            "toc": [
                {"id": "n1", "title": "Chapter One", "level": 1},
                {"id": "n2", "title": "Chapter Two", "level": 1},
                {"id": "n3", "title": "Chapter Three", "level": 1},
            ]
        },
    )

    payload = w1c.run_pilot_calibration_dry_run(tmp_path, "polity", store)

    assert payload["ok"] is True
    assert payload["step1"]["toc_present"] is True
    assert [cand["node_id"] for cand in payload["candidates"]] == ["n1", "n2"]
    assert all(check["ok"] for check in payload["checks"])


# ---------------------------------------------------------------------------
# Slug validation over HTTP
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "method,path",
    [
        ("get", "/api/v2/subjects/bad_slug/substeps"),
        ("get", "/api/v2/subjects/bad_slug/pilot-calibration"),
        ("post", "/api/v2/subjects/bad_slug/pilot-calibration/dry-run"),
    ],
    ids=["substeps", "pilot-calibration", "dry-run"],
)
def test_invalid_slug_returns_400(client, method, path):
    if method == "post":
        res = client.post(path, json={})
    else:
        res = client.get(path)

    assert res.status_code == 400


def test_media_provenance_tolerates_unvalidated_subject_label(client):
    # media-provenance never resolves a path from the subject, so it echoes the
    # label instead of validating it; only the slug-routing helpers raise 400.
    res = client.get("/api/v2/subjects/bad_slug/media-provenance")

    assert res.status_code == 200
    body = res.json()
    assert body["manifest_present"] is False
    assert body["subject"] == "bad_slug"
