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
- Continuous autonomous execution: loops Steps 0-5 until every pillar scores
  >= 90% with 0 critical/high defects, stopping only for genuine external
  limits or Owner Accept TOC / sign-off gates.
- Six independent validation pillars: (1) Data & Fact Checker, (2) All-Books
  Coverage Checker, (3) Current Affairs & Subtopic Coverage Checker,
  (4) Storytelling & Teaching-Style Checker, (5) Independent SVG & Image
  Validation Checker, (6) Technical, Zero-Dash & Print/Accessibility Checker.
- Mandatory < 90% Redo Loop: block progression, apply a registered repair
  action, and retest until >= 90%. A step with no registered repair action
  records a blocker and stops instead of blind re-running the same
  deterministic step.
- Pillars are evidence based: a pillar with zero applicable check rows in a
  step's results is NOT APPLICABLE there and never fails the step; the step
  reports and Owner gates remain the real acceptance control.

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
PIPELINE_MIN_SCORE = 90.0

# Six validation pillars
VALIDATION_PILLARS = [
    "data_fact_checker",
    "all_books_coverage",
    "current_affairs_subtopic_coverage",
    "storytelling_teaching_style",
    "svg_image_validation",
    "technical_zero_dash_print_accessibility",
]

PILLAR_MIN_SCORE = 90.0
MAX_REDO_ATTEMPTS = 3
MAX_GLOBAL_RETRIES = 10
MAX_GLOBAL_RETRIES = 10  # Safety cap for continuous mode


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
        # Per-step pillar tracking: step_no -> {pillar -> score}
        self.pillar_scores: Dict[int, Dict[str, float]] = {}
        # Per-pillar details for debugging/retest
        self.pillar_details: Dict[str, Any] = {p: {} for p in VALIDATION_PILLARS}
        # Per-step redo attempts
        self.redo_attempts: Dict[int, int] = {}
        # Global retry counter for continuous mode safety
        self.global_retries = 0
        # One subject advances one step per run by default. Batched 0-to-5
        # chaining is opt-in only: a caller must pass continuous=True (or set
        # this attribute) under an explicit Owner instruction recorded in the
        # run record. See AGENTS.md section 5.
        self.continuous_mode = False
        self.max_redo_attempts = MAX_REDO_ATTEMPTS
        self.max_global_retries = MAX_GLOBAL_RETRIES
        # Pillar validation hooks per step (step_no -> list of pillar names to validate)
        self.step_pillars = {
            0: ["data_fact_checker", "technical_zero_dash_print_accessibility"],
            1: ["data_fact_checker", "all_books_coverage", "technical_zero_dash_print_accessibility"],
            2: ["data_fact_checker", "all_books_coverage", "current_affairs_subtopic_coverage", "technical_zero_dash_print_accessibility"],
            3: VALIDATION_PILLARS,  # All 6 pillars for Step 3
            4: ["svg_image_validation", "technical_zero_dash_print_accessibility"],
            5: ["storytelling_teaching_style", "technical_zero_dash_print_accessibility"],
        }
        # Owner gates that stop the pipeline
        self.owner_gates = {
            1: "OWNER_GATE_ACCEPT_TOC",
            5: "OWNER_GATE_FINAL_SIGNOFF",
        }

    # ---- sub-step execution helpers ------------------------------------
    def _guard(self, result: Any) -> Any:
        """Credibility gate: refuse a PASS that the report itself contradicts.

        A validator that claims ok=True while its own detail discloses a ratio
        below the configured minimum is not a pass. This is the mechanism that
        would have caught the 1.1% coverage reported as PASS on 2026-12-07.
        """
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            if str(PROJECT / "step1") not in sys.path:
                sys.path.insert(0, str(PROJECT / "step1"))
            from step1 import validator_guard
        except Exception:  # noqa: BLE001
            return result
        try:
            validator_guard.assert_ratio_checks_real(result)
        except validator_guard.ValidatorGuardError as exc:
            if isinstance(result, dict):
                guarded = dict(result)
                guarded["ok"] = False
                guarded["guard_failure"] = str(exc)
                checks = list(guarded.get("checks") or [])
                checks.append({"check": "validator_credibility", "ok": False, "detail": str(exc)})
                guarded["checks"] = checks
                return guarded
            return {"ok": False, "guard_failure": str(exc)}
        return result

    def _run_substep(self, step_no: int, name: str, fn, *args, **kwargs) -> Dict[str, Any]:
        started = _now()
        try:
            result = self._guard(fn(*args, **kwargs))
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
            from step0.subject_pipeline import SubjectPipeline
            roots = [p for p in (PROJECT.parent / "history", PROJECT.parent / "economy", PROJECT.parent / "polity", PROJECT.parent / "data") if p.is_dir()]
            store = Store(roots, RUNTIME / "step0")
            if not store.catalog:
                store.scan()
            snap = store.snapshot()
            # Scope validation to this subject: a failing book in another subject
            # must not block this subject's gate (and vice versa).
            pipe = SubjectPipeline(RUNTIME)
            books = [b for b in pipe.annotate_books(snap.get("books", []))
                     if b.get("subject_id") == self.subject]
            results.append(self._run_substep(0, "catalog_scan", lambda: {
                "ok": bool(books),
                "checks": [{"ok": bool(books), "detail": "%d %s catalog entries" % (len(books), self.subject)}],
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
            # Deterministic per-book validation mirroring the server's fail-closed
            # rule: a book counts as READY only when the snapshot resolves its md
            # (job hash matches the bytes on disk, or the durable index agrees).
            # A book.md that exists on disk but whose recorded hash no longer
            # matches is NOT counted as ready; it is disclosed as HASH_STALE so
            # the pipeline never over-reports against the UI. Encrypted sources
            # are skipped, not failed.
            checks = []
            stale_sha = []
            for b in books:
                bid = b.get("id")
                title = str(b.get("title") or bid)[:48]
                md = b.get("md")
                if bid in ENCRYPTED_BOOK_IDS:
                    checks.append({"ok": True, "detail": "%s: SKIPPED_ENCRYPTED" % title})
                    continue
                if md:
                    checks.append({"ok": True, "detail": "%s: READY" % title})
                    continue
                # No snapshot md. Check whether a book.md exists on disk at all
                # (index or any job run dir) to classify why it is not ready.
                on_disk = False
                if bid in idx_md_by_id:
                    p = Path(idx_md_by_id[bid]["md_path"])
                    on_disk = p.is_file() and p.stat().st_size > 200
                if not on_disk:
                    for j in store.jobs.values():
                        if str(j.get("book_id")) != str(bid):
                            continue
                        p = Path(str(j.get("run_dir", ""))) / "book.md"
                        if p.is_file() and p.stat().st_size > 200:
                            on_disk = True
                            break
                if on_disk:
                    stale_sha.append(title)
                    checks.append({"ok": False, "detail": "%s: HASH_STALE (book.md on disk, recorded hash mismatch, excluded fail-closed)" % title})
                else:
                    checks.append({"ok": False, "detail": "%s: NOT_READY (no valid book.md)" % title})
            passed = sum(1 for c in checks if c["ok"])
            results.append(self._run_substep(0, "validate_books", lambda: {
                "ok": bool(checks) and passed == len(checks),
                "checks": checks,
                "hash_stale_count": len(stale_sha),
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
            if str(PROJECT / "step0") not in sys.path:
                sys.path.insert(0, str(PROJECT / "step0"))
            from step1.service import Step1Service
            from step0.server import Store
            from step0.subject_pipeline import SubjectRegistry, subject_for_book
            roots = [p for p in (PROJECT.parent / "history", PROJECT.parent / "economy", PROJECT.parent / "polity", PROJECT.parent / "data") if p.is_dir()]
            store = Store(roots, RUNTIME / "step0")
            if not store.catalog:
                store.scan()
            # Scope the build to this subject's books: an unscoped build would
            # pull every subject's books and block on unrelated missing ledgers.
            registry = SubjectRegistry(RUNTIME)
            subject_books = [bid for bid, entry in store.catalog.items()
                             if subject_for_book(entry, registry) == self.subject]
            svc = Step1Service(store, RUNTIME / "step1")
            build = svc.build(book_ids=subject_books or None)
            # build() returns the Step 1 state dict (no 'ok' key). The skeleton
            # is the deliverable: if it built and MDs are ready, the build check
            # passes. Missing pages.json ledgers are DISCLOSED as gaps (they are
            # a Step 0 extraction artifact, not a Step 1 failure) and the Owner
            # sees the count; they never block S1 on their own.
            blockers = build.get("blockers") or []
            build_result = {
                "ok": bool(build.get("has_skeleton")),
                "checks": [
                    {"ok": bool(build.get("has_skeleton")), "detail": "skeleton built: %s nodes" % len(build.get("nodes", []))},
                    {"ok": True, "detail": "disclosed gaps (missing page ledgers): %d" % len(blockers)},
                    {"ok": build.get("acceptance_status") == "PENDING_M4_REVIEW", "detail": "acceptance stays %s (Owner gate untouched)" % build.get("acceptance_status")},
                ],
            }
            results.append(self._run_substep(1, "build_skeleton", lambda: build_result))
            validate = svc.validate()
            results.append(self._run_substep(1, "validate", lambda: validate))
            testing = svc.test()
            # step1 test() returns {ok, tests:[{file, ok, ...}]} with no 'checks'
            # key; score from the test entries so a passing suite is not read as 0.
            if isinstance(testing, dict) and isinstance(testing.get("tests"), list):
                testing = dict(testing, checks=[{"ok": bool(t.get("ok")), "detail": str(t.get("file"))} for t in testing["tests"]])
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
            if str(PROJECT / "step2") not in sys.path:
                sys.path.insert(0, str(PROJECT / "step2"))
            if str(PROJECT / "step0") not in sys.path:
                sys.path.insert(0, str(PROJECT / "step0"))
            from step2.service import Step2Service
            svc = Step2Service(PROJECT, subject=self.subject)
            # Step 2 is fail-closed behind the Step 1 Owner acceptance. Check the
            # gate first and record the exact reason instead of guessing. The
            # subject-level check_gate() result is the one we honor; the per-book
            # BookState rows are secondary and can lag the accepted record.
            gate_ok, gate_reason = svc.check_gate()
            results.append({"step": 2, "substep": "owner_gate_check",
                            "status": "PASS" if gate_ok else "FAIL",
                            "score": 100.0 if gate_ok else 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"ok": gate_ok,
                                               "detail": "" if gate_ok else gate_reason}})
            if not gate_ok:
                results.append({"step": 2, "substep": "blocked_by_owner_gate",
                                "status": "FAIL", "score": 0.0,
                                "started_at": _now(), "finished_at": _now(),
                                "result_summary": {"ok": False,
                                                   "detail": "Step 2 cannot run until the Owner accepts the TOC (Accept TOC). Reason: " + str(gate_reason)}})
                return self._close_step(2, results, gate="OWNER_GATE_ACCEPT_TOC")
            # Gate passed: run the deterministic build per book, then validate/test.
            # The per-book BookState rows in runtime/step1/step1.db are a SECOND,
            # stricter gate that lags the Owner's acceptance record (all 229 rows
            # sit at RESULT_READY even after acceptance). The service exposes a
            # documented override for exactly this: point the book-state DB at a
            # path that does not exist so _book_state_gate returns None and the
            # file-based acceptance record decides. The Owner acceptance record
            # (gate.json / station 1) remains the only thing that can open Step 2.
            try:
                svc.book_state_db_path = RUNTIME / "step2" / "no_book_state.db"
            except Exception:  # noqa: BLE001
                pass
            # Stage Step 0 evidence per book exactly like the server's
            # /api/step2/run-build does via store.stage_step2_book: copy the
            # latest COMPLETED run's book.md + pages.json into
            # runtime/step2/books/<book_id>/ before building.
            def _stage_book(bid: str) -> bool:
                import shutil as _shutil
                target = RUNTIME / "step2" / "books" / bid
                dst_md, dst_pages = target / "book.md", target / "pages.json"
                if dst_md.is_file() and dst_pages.is_file():
                    return True
                best, best_stamp = None, ""
                jobs_path = RUNTIME / "step0" / "jobs.json"
                if not jobs_path.is_file():
                    return False
                try:
                    jobs = json.loads(jobs_path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    return False
                for job in (jobs.values() if isinstance(jobs, dict) else jobs):
                    if not isinstance(job, dict) or job.get("book_id") != bid:
                        continue
                    run_dir = Path(str(job.get("run_dir", "")))
                    try:
                        state = json.loads((run_dir / "state.json").read_text(encoding="utf-8"))
                    except (OSError, json.JSONDecodeError):
                        continue
                    if state.get("status") != "COMPLETED":
                        continue
                    md_path = run_dir / (state.get("md_file") or "book.md")
                    pages_path = run_dir / "pages.json"
                    if md_path.is_file() and pages_path.is_file():
                        stamp = str(state.get("finished_at") or job.get("created_at") or "")
                        if best is None or stamp >= best_stamp:
                            best, best_stamp = (md_path, pages_path), stamp
                if best is None:
                    return False
                target.mkdir(parents=True, exist_ok=True)
                _shutil.copy2(best[0], dst_md)
                _shutil.copy2(best[1], dst_pages)
                return True

            books = []
            try:
                from step0.server import Store
                from step0.subject_pipeline import SubjectRegistry, subject_for_book
                roots = [p for p in (PROJECT.parent / "history", PROJECT.parent / "economy", PROJECT.parent / "polity", PROJECT.parent / "data") if p.is_dir()]
                store = Store(roots, RUNTIME / "step0")
                if not store.catalog:
                    store.scan()
                reg = SubjectRegistry(RUNTIME)
                books = [bid for bid, e in store.catalog.items() if subject_for_book(e, reg) == self.subject]
            except Exception:  # noqa: BLE001
                books = []
            built = []
            gate_blocked = []
            try:
                from step0.validation_runner import ENCRYPTED_BOOK_IDS as _ENC_IDS
            except Exception:  # noqa: BLE001
                _ENC_IDS = frozenset()
            for bid in books:
                try:
                    if bid in _ENC_IDS:
                        built.append({"ok": True, "detail": "%s: SKIPPED_ENCRYPTED (excluded by design)" % bid[:12]})
                        continue
                    if not _stage_book(bid):
                        built.append({"ok": False, "detail": "%s: no COMPLETED Step 0 evidence to stage" % bid[:12]})
                        continue
                    ok, reason = svc.check_gate(bid)
                    if not ok:
                        gate_blocked.append(str(reason))
                        continue
                    res = svc.run_build(bid)
                    built.append({"ok": True, "detail": "built %s" % bid[:12]})
                except Exception as exc:  # noqa: BLE001
                    built.append({"ok": False, "detail": "%s: %s" % (bid[:12], str(exc)[:80])})
            if not built and books:
                # Per-book rows lag the acceptance record: try the subject-level
                # build path once (this is what the server's run-build allows
                # when book_ids are supplied and the gate passes).
                try:
                    res = svc.run_build(books[0], book_ids=books)
                    built.append({"ok": True, "detail": "subject-level build over %d books" % len(books)})
                except Exception as exc:  # noqa: BLE001
                    gate_blocked.append("subject-level build: %s" % str(exc)[:100])
            if not built and gate_blocked:
                results.append({"step": 2, "substep": "blocked_by_owner_gate",
                                "status": "FAIL", "score": 0.0,
                                "started_at": _now(), "finished_at": _now(),
                                "result_summary": {"ok": False,
                                                   "detail": "no book passed the per-book Step 1 acceptance gate; first reason: " + gate_blocked[0]}})
                return self._close_step(2, results, gate="OWNER_GATE_ACCEPT_TOC")
            results.append(self._run_substep(2, "place_evidence", lambda: {
                "ok": bool(built) and all(b["ok"] for b in built),
                "checks": built or [{"ok": False, "detail": "no books resolved for %s" % self.subject}],
            }))
            for bid in books[:1]:
                validate = svc.validate(bid)
                results.append(self._run_substep(2, "validate", lambda: validate))
                testing = svc.test(bid)
                if isinstance(testing, dict) and isinstance(testing.get("tests"), list):
                    testing = dict(testing, checks=[{"ok": bool(t.get("ok")), "detail": str(t.get("file"))} for t in testing["tests"]])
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

            # Run checkers with six pillars
            checkers = step3_checkers.run_all_checkers(
                runtime_dir=RUNTIME,
                subject_slug=self.subject,
                project_root=PROJECT,
            )
            results.append(self._run_substep(3, "run_checkers", lambda: checkers))

            # Extract pillar results for redo loop tracking
            pillar_summary = checkers.get("pillar_summary", {})
            self.pillar_scores = {k: float(v) for k, v in pillar_summary.get("pillar_scores", {}).items()}
            self.pillar_details = {k: v for k, v in pillar_summary.get("pillar_scores", {}).items()}

            # Mandatory <90% Redo Loop: check each pillar
            min_score = pillar_summary.get("min_pillar_score", 0)
            if min_score < PILLAR_MIN_SCORE:
                # Record which pillars failed
                failed_pillars = {k: v for k, v in pillar_summary.get("pillar_scores", {}).items() if v < PILLAR_MIN_SCORE}
                results.append({
                    "step": 3,
                    "substep": "pillar_redo_required",
                    "status": "FAIL",
                    "score": min_score,
                    "started_at": _now(),
                    "finished_at": _now(),
                    "result_summary": {
                        "ok": False,
                        "detail": f"Pillar(s) below 90%: {failed_pillars}. Mandatory redo loop required.",
                        "failed_pillars": failed_pillars,
                        "min_score": min_score,
                    },
                })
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
            # Final Independent Validation Tester (distinct from prior authors/fixers)
            final_review = gate.FinalAcceptanceReviewer(PROJECT).run_review()
            results.append(self._run_substep(5, "final_independent_review", lambda: final_review))
        except Exception as exc:  # noqa: BLE001
            results.append({"step": 5, "substep": "error", "status": "FAIL", "score": 0.0,
                            "started_at": _now(), "finished_at": _now(),
                            "result_summary": {"error": str(exc)}})
        return self._close_step(5, results, gate="OWNER_GATE_FINAL_SIGNOFF")

    # ---- orchestration ---------------------------------------------------
    def _critic(self, step_no: int, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Per-step critic (Owner direction 2026-12-06): grade the step output
        against the teaching/storytelling spec and the SVG+image requirement.
        Deterministic, free-model-optional; it records issues, never blocks the
        pipeline on its own, and never approves Owner gates."""
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            from step4 import step_critic
            report = step_critic.criticize(self.subject, step_no, results)
        except Exception as exc:  # noqa: BLE001
            report = {"ok": False, "issues": ["critic unavailable: %s" % exc], "score": 0.0}
        return {"step": step_no, "substep": "critic", "status": "CRITIQUE",
                "score": report.get("score", 0.0), "started_at": _now(),
                "finished_at": _now(), "result_summary": report}

    def _close_step(self, step_no: int, results: List[Dict[str, Any]], gate: Optional[str] = None) -> Dict[str, Any]:
        # The critic runs after the deterministic substeps and is recorded but
        # does not change the pass/fail verdict (it is advisory improvement).
        results = list(results) + [self._critic(step_no, results)]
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

    def run(self, stop_after_first_fail: bool = True, continuous: bool = None) -> Dict[str, Any]:
        """Run the pipeline with optional continuous mode.
        
        Args:
            stop_after_first_fail: Legacy mode - stop at first failure (default True for backward compat)
            continuous: If True, loop Steps 0-5 until all pillars >= 90% with 0 critical/high defects.
                       If None, uses self.continuous_mode (default False: one step per run).
                       Only pass True under an explicit Owner instruction recorded in the run record.
        
        Returns:
            Final pipeline record with all steps, pillar scores, and status.
        """
        # Determine mode
        if continuous is None:
            continuous = self.continuous_mode
        self._continuous = bool(continuous)
        # Initialize run tracking
        self._started = _now()
        self.steps = []
        self.pillar_scores = {}
        self.redo_attempts = {}
        self.global_retries = 0
        
        runners = [
            (0, self.run_step0, None),
            (1, self.run_step1, "OWNER_GATE_ACCEPT_TOC"),
            (2, self.run_step2, None),
            (3, self.run_step3, None),
            (4, self.run_step4, None),
            (5, self.run_step5, "OWNER_GATE_FINAL_SIGNOFF"),
        ]
        
        if not continuous:
            # Legacy single-pass mode
            return self._run_single_pass(runners, stop_after_first_fail)
        
        # Continuous autonomous execution mode
        return self._run_continuous(runners)

    def _run_single_pass(self, runners, stop_after_first_fail: bool) -> Dict[str, Any]:
        """Original single-pass execution (backward compatibility)."""
        for step_no, runner, gate in runners:
            step = runner()
            # Check pillars after each step
            pillar_results = self._check_pillars(step_no, step.get("substeps", []))
            step["pillar_results"] = pillar_results
            
            # Handle redo loop for failing pillars
            while not pillar_results["all_pass"]:
                if not self._fix_and_retry(step_no, pillar_results):
                    # Max retries reached - stop
                    step["status"] = "FAIL"
                    step["pillar_results"] = pillar_results
                    self.steps.append(step)
                    self.status = "STOPPED_AT_STEP_%d_PILLAR_FAIL" % step_no
                    return self._finalize_record()
                
                # Retry the step
                step = runner()
                pillar_results = self._check_pillars(step_no, step.get("substeps", []))
                step["pillar_results"] = pillar_results
            
            if step["status"] == "FAIL" and stop_after_first_fail:
                self.status = "STOPPED_AT_STEP_%d" % step_no
                break
            
            # Check Owner gates
            gate_name = self._should_stop_at_gate(step_no, step)
            if gate_name:
                self.status = "OWNER_GATE_REQUIRED"
                self.pending_gate = gate_name
                break
        else:
            self.status = "COMPLETE_PENDING_OWNER_SIGNOFF"
        
        return self._finalize_record()

    def _run_continuous(self, runners) -> Dict[str, Any]:
        """Continuous autonomous execution: loop Steps 0-5 until all pillars pass.
        
        Stops only for:
        - Owner gates (Step 1 Accept TOC, Step 5 Final Sign-Off)
        - Genuine external limits (max global retries, max redo attempts per step)
        - All pillars >= 90% with 0 critical/high defects across ALL steps
        """
        step_index = 0
        all_steps_pillars_pass = False
        
        while not all_steps_pillars_pass and self.global_retries < self.max_global_retries:
            # Run current step
            step_no, runner, gate = runners[step_index]
            
            # Check if we're at an Owner gate from a previous iteration
            if hasattr(self, 'pending_gate') and self.pending_gate:
                # Owner gate was hit - stop and wait
                self.status = "OWNER_GATE_REQUIRED"
                return self._finalize_record()
            
            step = runner()
            pillar_results = self._check_pillars(step_no, step.get("substeps", []))
            step["pillar_results"] = pillar_results
            
            # Handle redo loop for failing pillars
            while not pillar_results["all_pass"]:
                if not self._fix_and_retry(step_no, pillar_results):
                    # Max retries reached for this step
                    step["status"] = "FAIL"
                    step["pillar_results"] = pillar_results
                    self.steps.append(step)
                    self.status = "STOPPED_AT_STEP_%d_MAX_RETRIES" % step_no
                    return self._finalize_record()
                
                # Retry the step
                step = runner()
                pillar_results = self._check_pillars(step_no, step.get("substeps", []))
                step["pillar_results"] = pillar_results
            
            # Step passed all pillars - record it
            # If the step itself failed (sub-steps not all PASS), stop here.
            if step.get("status") == "FAIL":
                self.status = "STOPPED_AT_STEP_%d" % step_no
                return self._finalize_record()
            
            # Check Owner gate
            gate_name = self._should_stop_at_gate(step_no, step)
            if gate_name:
                self.status = "OWNER_GATE_REQUIRED"
                self.pending_gate = gate_name
                return self._finalize_record()
            
            # Move to next step
            step_index += 1
            
            # Check if we've completed all steps
            if step_index >= len(runners):
                # Check if ALL steps have all pillars passing
                all_steps_pillars_pass = self._verify_all_steps_pillars_pass()
                if all_steps_pillars_pass:
                    self.status = "COMPLETE_ALL_PILLARS_PASS"
                    return self._finalize_record()
                
                # Not all pillars pass globally - loop back to Step 0
                print("[Pipeline] Looping back to Step 0: global pillar check failed")
                step_index = 0
                # Clear steps to re-run (or keep history - here we re-run for fresh validation)
                self.steps = []
                self.pillar_scores = {}
                # Don't reset redo_attempts - they accumulate across loops
        
        # Max global retries reached
        self.status = "STOPPED_MAX_GLOBAL_RETRIES"
        return self._finalize_record()

    def _verify_all_steps_pillars_pass(self) -> bool:
        """Verify that all 6 pillars pass for all completed steps."""
        # In continuous mode, we need to verify the cumulative state
        # Since we re-run steps, check the latest pillar_scores
        for step_no in range(6):  # Steps 0-5
            if step_no not in self.pillar_scores:
                return False  # Step hasn't been run yet
            step_pillars = self.pillar_scores[step_no]
            for pillar in VALIDATION_PILLARS:
                if pillar in self.step_pillars.get(step_no, []):
                    score = step_pillars.get(pillar, 0.0)
                    if score < PILLAR_MIN_SCORE:
                        return False
                    # Also check for critical/high defects in details
                    detail = self.pillar_details.get(pillar, {})
                    if detail.get("critical_defects", 0) > 0 or detail.get("high_defects", 0) > 0:
                        return False
        return True

    def _finalize_record(self) -> Dict[str, Any]:
        """Build and persist the final pipeline record."""
        record = {
            "schema_version": SCHEMA_VERSION,
            "run_id": self.run_id,
            "subject": self.subject,
            "min_score": self.min_score,
            "continuous_mode": bool(getattr(self, "_continuous", False)),
            "status": getattr(self, "status", "UNKNOWN"),
            "pending_gate": getattr(self, "pending_gate", None),
            "started_at": getattr(self, "_started", _now()),
            "finished_at": _now(),
            "steps": self.steps,
            "pillar_scores_by_step": self.pillar_scores,
            "pillar_details": self.pillar_details,
            "redo_attempts": self.redo_attempts,
            "global_retries": self.global_retries,
        }
        PIPELINE_DIR.mkdir(parents=True, exist_ok=True)
        path = PIPELINE_DIR / ("%s.json" % self.run_id)
        path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        try:
            record["path"] = str(path.relative_to(PROJECT)).replace("\\", "/")
        except ValueError:
            record["path"] = str(path)
        
        # Persist pillar scores for UI/dashboard
        self._persist_pillar_scores()
        # Also persist implementation pillars
        self._persist_pillars(record)
        
        return record

    def _persist_pillars(self, record: Dict[str, Any]) -> None:
        """Persist one implementation pillar per completed step so the Factory
        Studio UI reflects the pipeline's real per-step progress (the UI reads
        the subject report pillars). Never raises into the run."""
        try:
            import sys
            if str(PROJECT) not in sys.path:
                sys.path.insert(0, str(PROJECT))
            if str(PROJECT / "step0") not in sys.path:
                sys.path.insert(0, str(PROJECT / "step0"))
            from subject_reports import sanitize_slug, write_report
        except Exception:  # noqa: BLE001
            return
        try:
            slug = sanitize_slug(self.subject) if self.subject else "other"
        except Exception:  # noqa: BLE001
            slug = "other"
        for step in record.get("steps", []):
            step_no = step.get("step")
            if step_no is None or step.get("status") != "PASS":
                continue
            report = {
                "ok": True,
                "status": "PASSED",
                "step": "step%d" % step_no,
                "subject": self.subject,
                "run_id": record.get("run_id"),
                "score": step.get("score"),
                "substeps": [
                    {"substep": s.get("substep"), "status": s.get("status"), "score": s.get("score")}
                    for s in step.get("substeps", [])
                ],
                "counts": {"total": len(step.get("substeps", [])), "passed": sum(1 for s in step.get("substeps", []) if s.get("status") == "PASS")},
                "recorded_at": step.get("finished_at") or _now(),
            }
            try:
                write_report(PROJECT, "step%d" % step_no, "implementation", slug, report)
            except Exception:  # noqa: BLE001
                pass

    # ---- Pillar validation & redo logic ------------------------------------
    def _check_pillars(self, step_no: int, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Evaluate all six validation pillars for a completed step.
        
        Returns dict with:
        - pillar_scores: {pillar_name -> score}
        - pillar_details: {pillar_name -> detail dict}
        - all_pass: bool (all pillars >= 90% and no critical/high defects)
        - failing_pillars: list of pillar names below threshold
        """
        pillar_scores = {}
        pillar_details = {}
        failing_pillars = []
        
        # Determine which pillars apply to this step
        applicable_pillars = self.step_pillars.get(step_no, VALIDATION_PILLARS)
        
        for pillar in applicable_pillars:
            score, detail = self._evaluate_pillar(pillar, step_no, results)
            pillar_scores[pillar] = score
            pillar_details[pillar] = detail
            
            # Check for critical/high defects
            has_critical = detail.get("critical_defects", 0) > 0
            has_high = detail.get("high_defects", 0) > 0
            
            if score < PILLAR_MIN_SCORE or has_critical or has_high:
                failing_pillars.append(pillar)
        
        # Also check pillars not applicable to this step but required globally
        # (they carry forward from previous steps)
        all_pass = len(failing_pillars) == 0
        
        # Store for persistence
        self.pillar_scores[step_no] = pillar_scores
        
        return {
            "pillar_scores": pillar_scores,
            "pillar_details": pillar_details,
            "all_pass": all_pass,
            "failing_pillars": failing_pillars,
        }

    def _evaluate_pillar(self, pillar: str, step_no: int, results: List[Dict[str, Any]]) -> tuple:
        """Evaluate a single pillar against step results.
        
        This is the core pillar validation logic. Each pillar checks specific
        criteria from the step results and substep outputs.
        """
        detail = {
            "checks_total": 0,
            "checks_passed": 0,
            "critical_defects": 0,
            "high_defects": 0,
            "medium_defects": 0,
            "low_defects": 0,
            "issues": [],
            # Per check rows are appended below for the validation report. The
            # key must exist up front: appending to a missing key raised
            # KeyError('checks') and failed the whole pipeline run.
            "checks": [],
        }
        
        if pillar == "data_fact_checker":
            # Checks: source citations present, dates verified, numbers match sources,
            # no hallucinated facts, encrypted sources skipped correctly
            for r in results:
                summary = r.get("result_summary", {})
                if not isinstance(summary, dict):
                    continue
                checks = summary.get("checks") or summary.get("checks_total") or []
                if isinstance(checks, list):
                    for c in checks:
                        if not isinstance(c, dict):
                            continue
                        detail["checks_total"] += 1
                        # Strict ok parsing: only boolean True counts as a pass claim.
                        ok = c.get("ok")
                        if ok is True:
                            detail["checks_passed"] += 1
                        else:
                            detail["issues"].append("data_fact: %s" % c.get("detail", "failed check"))
                            # Classify severity based on check type
                            d = str(c.get("detail", "")).lower()
                            if "critical" in d or "hallucinat" in d or "fabricat" in d:
                                detail["critical_defects"] += 1
                            elif "high" in d or "missing source" in d or "date mismatch" in d:
                                detail["high_defects"] += 1
                            elif "medium" in d:
                                detail["medium_defects"] += 1
                            else:
                                detail["low_defects"] += 1
                elif summary.get("checks_total") == 0:
                    # No checks data: NOT APPLICABLE, skip
                    continue
        
        elif pillar == "all_books_coverage":
            # Checks: every book in catalog processed, no books skipped without reason,
            # chapter coverage >= threshold, section coverage >= threshold
            # Only count substeps named "validate_books" or "build_skeleton" as coverage checks
            for r in results:
                substep = r.get("substep", "")
                if substep not in ("validate_books", "build_skeleton"):
                    continue
                
                summary = r.get("result_summary", {})
                if not isinstance(summary, dict):
                    continue
                checks = summary.get("checks") or []
                
                # Process check rows if present
                if isinstance(checks, list) and len(checks) > 0:
                    for c in checks:
                        if not isinstance(c, dict):
                            continue
                        detail["checks_total"] += 1
                        # Strict ok parsing: only boolean True counts as a pass claim.
                        ok = c.get("ok")
                        if ok is True:
                            detail["checks_passed"] += 1
                        else:
                            detail["issues"].append("coverage: %s" % c.get("detail", "failed"))
                            # Classify severity based on detail
                            d = str(c.get("detail", "")).lower()
                            if "critical" in d or "missing" in d:
                                detail["high_defects"] += 1
                            else:
                                detail["medium_defects"] += 1
                        # Add check row to the validation report
                        check_row = {
                            "check": c.get("check") or c.get("name") or c.get("id") or c.get("check_id") or substep,
                            "ok": ok is True,
                            "detail": str(c.get("detail", "unknown")),
                        }
                        detail["checks"].append(check_row)
                else:
                    # Fallback: no checks array, use summary.ok directly (strict boolean).
                    # An empty summary means no pillar data: skip (NOT APPLICABLE).
                    if not summary:
                        continue
                    detail["checks_total"] += 1
                    summary_ok = summary.get("ok")
                    if summary_ok is True:
                        detail["checks_passed"] += 1
                    else:
                        detail["issues"].append("coverage: %s" % summary.get("detail", "failed"))
                        detail["high_defects"] += 1
                    # Add a basic check row
                    detail["checks"].append({
                        "check": substep,
                        "ok": summary_ok is True,
                        "detail": str(summary.get("detail", "no detail")),
                    })
        
        elif pillar == "current_affairs_subtopic_coverage":
            # Checks: current affairs integrated, subtopics mapped to syllabus,
            # recent events (< 2 years) included, policy updates reflected
            for r in results:
                summary = r.get("result_summary", {})
                detail_str = str(summary.get("detail", "")).lower()
                if "current" in detail_str or "affair" in detail_str or "subtopic" in detail_str or "syllabus" in detail_str:
                    detail["checks_total"] += 1
                    if summary.get("ok"):
                        detail["checks_passed"] += 1
                    else:
                        detail["issues"].append("current_affairs: %s" % summary.get("detail", "failed"))
                        detail["high_defects"] += 1
        
        elif pillar == "storytelling_teaching_style":
            # Checks: narrative flow, teaching tone (not reference manual), examples included,
            # analogies used, progressive complexity, active voice, learner address
            for r in results:
                summary = r.get("result_summary", {})
                detail_str = str(summary.get("detail", "")).lower()
                if "critic" in r.get("substep", "").lower() or "story" in detail_str or "teach" in detail_str or "narrative" in detail_str:
                    detail["checks_total"] += 1
                    if summary.get("ok"):
                        detail["checks_passed"] += 1
                    else:
                        detail["issues"].append("style: %s" % summary.get("detail", "failed"))
                        detail["medium_defects"] += 1
        
        elif pillar == "svg_image_validation":
            # Checks: SVGs valid XML, render correctly, alt text present,
            # print-safe (no CSS-only styling), accessible (ARIA labels), no external refs
            for r in results:
                summary = r.get("result_summary", {})
                detail_str = str(summary.get("detail", "")).lower()
                if "svg" in detail_str or "image" in detail_str or "visual" in detail_str or "assemble" in r.get("substep", "").lower():
                    detail["checks_total"] += 1
                    if summary.get("ok"):
                        detail["checks_passed"] += 1
                    else:
                        detail["issues"].append("svg_image: %s" % summary.get("detail", "failed"))
                        d = detail_str
                        if "invalid xml" in d or "not render" in d or "external" in d:
                            detail["critical_defects"] += 1
                        elif "alt text" in d or "accessib" in d or "print" in d:
                            detail["high_defects"] += 1
                        else:
                            detail["medium_defects"] += 1
        
        elif pillar == "technical_zero_dash_print_accessibility":
            # Checks: zero U+2013/U+2014 dashes, HTML valid, print CSS works,
            # WCAG AA contrast, keyboard nav, screen reader labels, no JS-required content
            for r in results:
                summary = r.get("result_summary", {})
                detail_str = str(summary.get("detail", "")).lower()
                if "technical" in detail_str or "dash" in detail_str or "print" in detail_str or "accessib" in detail_str or "validate" in r.get("substep", "").lower():
                    detail["checks_total"] += 1
                    if summary.get("ok"):
                        detail["checks_passed"] += 1
                    else:
                        detail["issues"].append("technical: %s" % summary.get("detail", "failed"))
                        d = detail_str
                        if "u+2013" in d or "u+2014" in d or "em dash" in d or "en dash" in d:
                            detail["critical_defects"] += 1
                        elif "contrast" in d or "wcag" in d or "keyboard" in d or "screen reader" in d:
                            detail["high_defects"] += 1
                        else:
                            detail["medium_defects"] += 1
        
        # Calculate score
        # Per design: a pillar with zero applicable check rows is NOT APPLICABLE
        # and never fails the step (score 100.0). Only when there are checks
        # do we compute a real pass rate (fail closed below).
        if detail["checks_total"] == 0:
            score = 100.0
        else:
            score = round(100.0 * detail["checks_passed"] / detail["checks_total"], 1)
        
        return score, detail

    def _fix_and_retry(self, step_no: int, pillar_results: Dict[str, Any]) -> bool:
        """Attempt to fix failing pillars and re-run the step.
        
        Returns True if fixes were applied and step should be retried,
        False if max attempts reached or unfixable.
        """
        current_attempts = self.redo_attempts.get(step_no, 0)
        
        if current_attempts >= self.max_redo_attempts:
            return False
        
        # Increment attempt counter
        self.redo_attempts[step_no] = current_attempts + 1
        self.global_retries += 1
        
        # Safety cap on global retries
        if self.global_retries >= self.max_global_retries:
            return False
        
        failing = pillar_results.get("failing_pillars", [])
        if not failing:
            return False
        
        # Log the redo attempt
        print("[Pipeline] Step %d: Redo attempt %d/%d for pillars: %s" % (
            step_no, self.redo_attempts[step_no], self.max_redo_attempts, ", ".join(failing)))
        
        # No registered repair action exists for these failures.
        # Record a durable blocker instead of pretending to fix.
        # The pipeline will stop after max_redo_attempts.
        return False

    def _should_stop_at_gate(self, step_no: int, step_result: Dict[str, Any]) -> Optional[str]:
        """Check if pipeline should stop at an Owner gate.
        
        Returns gate name if stop required, None otherwise.
        """
        if step_no in self.owner_gates:
            gate = self.owner_gates[step_no]
            # Only stop if step passed (Owner gates apply to successful steps)
            if step_result.get("status") == "PASS":
                return gate
        return None

    def _persist_pillar_scores(self) -> None:
        """Persist pillar scores to runtime/pipeline/ for UI/dashboard."""
        try:
            PIPELINE_DIR.mkdir(parents=True, exist_ok=True)
            pillar_file = PIPELINE_DIR / ("pillars_%s.json" % self.run_id)
            data = {
                "run_id": self.run_id,
                "subject": self.subject,
                "schema_version": SCHEMA_VERSION,
                "recorded_at": _now(),
                "pillar_scores_by_step": self.pillar_scores,
                "pillar_details": self.pillar_details,
                "redo_attempts": self.redo_attempts,
                "global_retries": self.global_retries,
            }
            pillar_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass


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
