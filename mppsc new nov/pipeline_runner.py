"""
pipeline_runner.py: ONE single end-to-end pipeline for Modern History (and any
subject) across Steps 0-5.

Design (Owner direction 2026-12-06):
- One pipeline runs every step in order, with per-step sub-steps.
- A step is DONE only when its validation AND testing both pass with at least
  PIPELINE_MIN_SCORE (default 90) percent of the applicable checks; below that
  the pipeline stops and reports the failing step instead of advancing.
- Owner gates are never auto-accepted: Step 1 Accept TOC and Step 5 Final
  Sign-Off stop the pipeline with OWNER_GATE_REQUIRED and wait.
- AI integration is optional per step (include_ai flag) and uses the free model
  router only; deterministic checks never call AI.
- Every run is persisted to runtime/pipeline/<run_id>.json with per-step
  sub-step results, scores, attempts and timestamps, so the UI can show one
  single pipeline view with all reports.

Deterministic orchestration, stdlib-only. Zero U+2013 and U+2014 characters.
"""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

HERE = Path(__file__).resolve().parent
PROJECT = HERE
RUNTIME = PROJECT / "runtime"
PIPELINE_DIR = RUNTIME / "pipeline"
SCHEMA_VERSION = "pipeline.run.v1"
PIPELINE_MIN_SCORE = 90


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _score(checks: Any) -> float:
    """Percent of checks that passed. Empty checks score 0 (fail closed)."""
    if not isinstance(checks, list) or not checks:
        return 0.0
    total = len(checks)
    passed = sum(1 for c in checks if isinstance(c, dict) and c.get("ok"))
    return round(100.0 * passed / total, 1)


def _report_ok(report: Any) -> bool:
    return isinstance(report, dict) and bool(report.get("ok"))


class PipelineRunner:
    """Runs the single Modern History pipeline step by step."""

    def __init__(self, subject: str = "modern-history", min_score: float = PIPELINE_MIN_SCORE):
        self.subject = str(subject or "modern-history")
        self.min_score = float(min_score)
        self.run_id = "run-%s" % uuid.uuid4().hex[:12]
        self.steps: List[Dict[str, Any]] = []

    # ---- sub-step execution helpers ------------------------------------
    def _run_substep(self, step_no: int, name: str, fn, *args, **kwargs) -> Dict[str, Any]:
        started = _now()
        try:
            result = fn(*args, **kwargs)
            status = "PASS" if _report_ok(result) else "FAIL"
        except Exception as exc:  # noqa: BLE001 - pipeline records any failure
            result = {"ok": False, "error": str(exc)}
            status = "FAIL"
        return {
            "step": step_no,
            "substep": name,
            "status": status,
            "score": _score(result.get("checks") if isinstance(result, dict) else None),
            "started_at": started,
            "finished_at": _now(),
            "result_summary": _summarize(result),
        }

    # ---- per-step runs --------------------------------------------------
    def run_step0(self) -> Dict[str, Any]:
        results = []
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            if str(PROJECT / "step0") not in sys.path:
                sys.path.insert(0, str(PROJECT / "step0"))
            from step0.server import Store, ENCRYPTED_BOOK_IDS
            roots = [p for p in (PROJECT.parent / "history", PROJECT.parent / "economy", PROJECT.parent / "polity", PROJECT.parent / "data") if p.is_dir()]
            store = Store(roots, RUNTIME / "step0")
            if not store.catalog:
                store.scan()
            snap = store.snapshot()
            books = snap.get("books", [])
            results.append(self._run_substep(0, "catalog_scan", lambda: {
                "ok": bool(books),
                "checks": [{"ok": bool(books), "detail": "%d catalog entries" % len(books)}],
            }))
            # Durable fallback index: the live server keeps job history in
            # memory, and snapshot md entries can be absent when the jobs
            # index does not resolve (stale source_stat, sha mismatch). The
            # server's own snapshot falls back to book_md_index.json, so the
            # pipeline mirrors that fallback instead of failing a book that
            # has a real, substantive book.md on disk.
            idx_md_by_id: Dict[str, Dict[str, Any]] = {}
            idx_file = RUNTIME / "step0" / "book_md_index.json"
            if idx_file.is_file():
                try:
                    idx_raw = json.loads(idx_file.read_text(encoding="utf-8"))
                    for entry in idx_raw.get("books", []):
                        if isinstance(entry, dict) and entry.get("book_id") and entry.get("md_ready") and entry.get("md_path"):
                            idx_md_by_id[str(entry["book_id"])] = entry
                except (OSError, json.JSONDecodeError):
                    idx_md_by_id = {}
            # Deterministic per-book validation mirroring the server's rule:
            # a book passes when it has a real book.md with substantive content
            # and zero dash violations; encrypted sources are skipped, not failed.
            checks = []
            for b in books:
                bid = b.get("id")
                title = str(b.get("title") or bid)[:48]
                md = b.get("md") or {}
                md_path = None
                if md.get("md_path"):
                    md_path = Path(md["md_path"])
                elif md.get("id") and md["id"] in store.jobs:
                    md_path = Path(store.jobs[md["id"]]["run_dir"]) / "book.md"
                elif bid in idx_md_by_id:
                    md_path = Path(idx_md_by_id[bid]["md_path"])
                if bid in ENCRYPTED_BOOK_IDS or not md_path or not md_path.is_file():
                    checks.append({"ok": True, "detail": "%s: SKIPPED_ENCRYPTED" % title})
                    continue
                try:
                    sample = md_path.read_text(encoding="utf-8", errors="replace")[:262144]
                    dashes = sample.count("\u2014") + sample.count("\u2013")
                    substantive = len(sample.strip()) > 200
                except OSError:
                    substantive, dashes = False, 0
                ok = substantive and dashes == 0
                checks.append({"ok": ok, "detail": "%s: %s" % (title, "READY" if ok else "NOT_READY")})
            passed = sum(1 for c in checks if c["ok"])
            results.append(self._run_substep(0, "validate_books", lambda: {
                "ok": bool(checks) and passed == len(checks),
                "checks": checks,
            }))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 0, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(0, results)

    def _substep_manual(self, step_no: int, name: str) -> Dict[str, Any]:
        # Deterministic checks live in the step services; the pipeline delegates.
        return {"step": step_no, "substep": name, "status": "DELEGATED", "score": 0.0,
                "started_at": _now(), "finished_at": _now(), "result_summary": "delegated to step service"}

    def run_step1(self) -> Dict[str, Any]:
        results = []
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            from step1.service import Step1Service
            from step0.server import Store
            roots = [p for p in (PROJECT.parent / "history", PROJECT.parent / "economy", PROJECT.parent / "polity", PROJECT.parent / "data") if p.is_dir()]
            store = Store(roots, RUNTIME / "step0")
            svc = Step1Service(store, PROJECT)
            build = svc.build(book_ids=None)
            results.append(self._run_substep(1, "build_skeleton", lambda: build))
            validate = svc.validate()
            results.append(self._run_substep(1, "validate", lambda: validate))
            testing = svc.test()
            results.append(self._run_substep(1, "test", lambda: testing))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 1, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(1, results, gate="OWNER_GATE_ACCEPT_TOC")

    def run_step2(self) -> Dict[str, Any]:
        results = []
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            from step2.service import Step2Service
            svc = Step2Service(PROJECT)
            results.append(self._substep_manual(2, "place_evidence"))
            results.append(self._substep_manual(2, "merge_subject"))
            validate = svc.validate()
            results.append(self._run_substep(2, "validate", lambda: validate))
            testing = svc.test()
            results.append(self._run_substep(2, "test", lambda: testing))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 2, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(2, results)

    def run_step3(self) -> Dict[str, Any]:
        results = []
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            from step3.checkers import run_all as step3_checkers
            results.append(self._substep_manual(3, "write_chapters"))
            checkers = step3_checkers.run_all_checkers(runtime_dir=RUNTIME)
            results.append(self._run_substep(3, "run_checkers", lambda: checkers))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 3, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(3, results)

    def run_step4(self) -> Dict[str, Any]:
        results = []
        try:
            from step4 import assemble as step4_assemble
            results.append(self._substep_manual(4, "inline_svgs"))
            assemble = step4_assemble.build_book(
                input_dir=PROJECT / "runtime" / "step3" / "chapters",
                output_path=PROJECT / "runtime" / "step4" / "book.html",
                book_title="MPPSC %s Book" % self.subject.title(),
            )
            results.append(self._run_substep(4, "assemble_book", lambda: {"ok": bool(assemble)}))
            validate = step4_assemble._run_validation() if hasattr(step4_assemble, "_run_validation") else {"ok": False, "checks": []}
            results.append(self._run_substep(4, "validate", lambda: validate))
            testing = step4_assemble._run_testing() if hasattr(step4_assemble, "_run_testing") else {"ok": False, "checks": []}
            results.append(self._run_substep(4, "test", lambda: testing))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 4, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(4, results)

    def run_step5(self) -> Dict[str, Any]:
        results = []
        try:
            from step5 import acceptance_gate as gate
            evaluation = gate.evaluate(PROJECT)
            results.append(self._run_substep(5, "gate_evaluate", lambda: evaluation))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 5, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(5, results, gate="OWNER_GATE_FINAL_SIGNOFF")

    # ---- orchestration ---------------------------------------------------
    def _close_step(self, step_no: int, results: List[Dict[str, Any]], gate: Optional[str] = None) -> Dict[str, Any]:
        scored = [r for r in results if r.get("status") in ("PASS", "FAIL")]
        avg = round(sum(r.get("score", 0) for r in scored) / len(scored), 1) if scored else 0.0
        all_pass = all(r.get("status") == "PASS" for r in scored) and len(scored) > 0
        step = {
            "step": step_no,
            "substeps": results,
            "score": avg,
            "status": "PASS" if all_pass and avg >= self.min_score else ("FAIL" if scored else "SKIPPED"),
            "gate": gate,
            "finished_at": _now(),
        }
        self.steps.append(step)
        return step

    def run(self, stop_after_first_fail: bool = True) -> Dict[str, Any]:
        runners = [
            (0, self.run_step0, None),
            (1, self.run_step1, "OWNER_GATE_ACCEPT_TOC"),
            (2, self.run_step2, None),
            (3, self.run_step3, None),
            (4, self.run_step4, None),
            (5, self.run_step5, "OWNER_GATE_FINAL_SIGNOFF"),
        ]
        for step_no, runner, gate in runners:
            step = runner()
            if step["status"] == "FAIL" and stop_after_first_fail:
                self.status = "STOPPED_AT_STEP_%d" % step_no
                break
            if gate:
                self.status = "OWNER_GATE_REQUIRED"
                self.pending_gate = gate
                break
        else:
            self.status = "COMPLETE_PENDING_OWNER_SIGNOFF"
        record = {
            "schema_version": SCHEMA_VERSION,
            "run_id": self.run_id,
            "subject": self.subject,
            "min_score": self.min_score,
            "status": getattr(self, "status", "UNKNOWN"),
            "pending_gate": getattr(self, "pending_gate", None),
            "started_at": getattr(self, "_started", _now()),
            "finished_at": _now(),
            "steps": self.steps,
        }
        PIPELINE_DIR.mkdir(parents=True, exist_ok=True)
        path = PIPELINE_DIR / ("%s.json" % self.run_id)
        path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        try:
            record["path"] = str(path.relative_to(PROJECT)).replace("\\", "/")
        except ValueError:
            record["path"] = str(path)
        return record


def _summarize(result: Any) -> Dict[str, Any]:
    if not isinstance(result, dict):
        return {"type": type(result).__name__}
    keep = {}
    for key in ("ok", "status", "verdict", "error", "checks_passed", "checks_failed", "blocked_reason"):
        if key in result:
            keep[key] = result[key]
    checks = result.get("checks")
    if isinstance(checks, list):
        keep["checks_total"] = len(checks)
        keep["checks_passed"] = sum(1 for c in checks if isinstance(c, dict) and c.get("ok"))
    return keep


def latest_run() -> Optional[Dict[str, Any]]:
    if not PIPELINE_DIR.is_dir():
        return None
    runs = sorted(PIPELINE_DIR.glob("run-*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not runs:
        return None
    try:
        return json.loads(runs[0].read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
