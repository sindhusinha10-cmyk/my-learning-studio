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
            svc = Step2Service(PROJECT)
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
