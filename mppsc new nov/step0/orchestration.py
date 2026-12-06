"""Internal AI advisory orchestration for subject validation (Amendment 001, Wave B).

Everything here is in process. No Task tool, no task queue framework, no
langchain/langgraph/crewai/guardrails-ai dependency. The free model router does
provider selection, rotation and cooldown; this module adds bounded concurrency,
guardrails and persisted model health.

Important: AI output is advisory only. Gate state is computed from deterministic
checks in subject_reports.py, never from a model verdict.
"""

from __future__ import annotations

import json
import os
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

MAX_WORKERS = 3
MAX_AI_REPAIRS = 1
EM_DASH = "\u2014"
EN_DASH = "\u2013"

# Pinned advisory schema. Unknown keys are rejected so a model cannot smuggle
# extra structure into a persisted report.
ADVISORY_KEYS = {"verdict", "issues", "citations"}
VERDICTS = {"PASS", "FAIL", "UNCERTAIN"}


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def atomic_json(path: Path, payload: Any) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")
    os.replace(temp, path)
    return path


def read_json(path: Path, fallback: Any = None) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return fallback


class GuardrailFailure(Exception):
    """Raised when model output fails a guardrail and cannot be repaired."""


def dash_hits(text: Any) -> int:
    body = str(text or "")
    return body.count(EM_DASH) + body.count(EN_DASH)


def assert_no_dashes(text: Any, label: str = "output") -> None:
    hits = dash_hits(text)
    if hits:
        raise GuardrailFailure("%s contains %d forbidden U+2013/U+2014 dash(es)" % (label, hits))


def scrub(text: Any, secrets: Optional[dict]) -> str:
    """Reuse the router scrubber so provider keys never reach a report."""
    body = str(text or "")
    if not secrets:
        return body
    try:
        import free_model_router as router
        return router._scrub(body, secrets)
    except Exception:
        pass
    for value in secrets.values():
        if isinstance(value, str) and len(value) >= 8:
            body = body.replace(value, "[redacted]")
    return body


def validate_advisory_schema(payload: Any) -> dict:
    """Pinned advisory JSON: verdict enum, issues list of strings, optional citations."""
    if not isinstance(payload, dict):
        raise GuardrailFailure("advisory payload is not a JSON object")
    extra = set(payload) - ADVISORY_KEYS
    if extra:
        raise GuardrailFailure("advisory payload has unknown key(s): %s" % ", ".join(sorted(extra)))
    verdict = str(payload.get("verdict") or "").upper()
    if verdict not in VERDICTS:
        raise GuardrailFailure("advisory verdict must be one of %s" % ", ".join(sorted(VERDICTS)))
    issues = payload.get("issues")
    if not isinstance(issues, list) or any(not isinstance(item, str) for item in issues):
        raise GuardrailFailure("advisory issues must be a list of strings")
    citations = payload.get("citations", [])
    if citations is None:
        citations = []
    if not isinstance(citations, list) or any(not isinstance(item, str) for item in citations):
        raise GuardrailFailure("advisory citations must be a list of strings")
    return {"verdict": verdict, "issues": [item.strip()[:400] for item in issues if item.strip()][:20],
            "citations": [item.strip()[:200] for item in citations if item.strip()][:20]}


def citation_resolves(citation: str, page_bounds: Optional[dict]) -> bool:
    """A citation resolves when its page number exists in the subject evidence.

    page_bounds maps book_id to {"max_page": int}. A citation without a number is
    not a resolved citation; it is kept as an unresolved advisory note.
    """
    match = re.search(r"\b(?:p|page|sheet)?\s*\.?\s*(\d{1,5})\b", str(citation or ""), re.I)
    if not match:
        return False
    page = int(match.group(1))
    if not isinstance(page_bounds, dict) or not page_bounds:
        return False
    for bounds in page_bounds.values():
        if isinstance(bounds, dict):
            try:
                if page <= int(bounds.get("max_page") or 0):
                    return True
            except (TypeError, ValueError):
                continue
    return False


class ModelPerf:
    """Persisted per-model, per-task latency and error tracking (atomic + locked)."""

    def __init__(self, root: Path):
        self.path = Path(root) / "runtime" / "model_perf.json"
        self.lock = threading.Lock()

    def snapshot(self) -> dict:
        data = read_json(self.path, {})
        return data if isinstance(data, dict) else {}

    def record(self, model: str, task_type: str, latency_ms: float, ok: bool,
               status: str = "") -> None:
        key = str(model or "auto")[:160]
        task = str(task_type or "validation")[:40]
        with self.lock:
            data = self.snapshot()
            entry = data.setdefault(key, {})
            bucket = entry.setdefault(task, {"runs": 0, "errors": 0, "total_ms": 0.0,
                                             "last_used": "", "last_status": ""})
            bucket["runs"] = int(bucket.get("runs") or 0) + 1
            if not ok:
                bucket["errors"] = int(bucket.get("errors") or 0) + 1
            bucket["total_ms"] = round(float(bucket.get("total_ms") or 0.0) + float(latency_ms), 1)
            bucket["last_used"] = utc_now()
            bucket["last_status"] = str(status or ("ok" if ok else "fail"))[:40]
            bucket["avg_ms"] = round(bucket["total_ms"] / bucket["runs"], 1) if bucket["runs"] else 0.0
            atomic_json(self.path, data)


def _digest(step: str, subject_slug: str, report: dict, max_chars: int = 4000) -> str:
    checks = report.get("checks") or []
    lines = ["Step: %s" % step, "Subject: %s" % subject_slug,
             "Deterministic status: %s" % report.get("status"),
             "Checks:"]
    for item in checks[:40]:
        lines.append("- %s: %s (%s)" % (item.get("check"), "PASS" if item.get("ok") else "FAIL",
                                        str(item.get("detail") or "")[:220]))
    body = "\n".join(lines)
    return body[:max_chars]


def _prompt(step: str, subject_slug: str, report: dict, repair: bool = False) -> str:
    base = (
        "You are an independent reviewer of an automated validation report. "
        "Read the deterministic checks and identify concrete gaps the checks may miss. "
        "Do not invent page numbers, facts or sources. "
        "Reply with JSON only, no prose, using exactly these keys: "
        '{"verdict": "PASS" | "FAIL" | "UNCERTAIN", "issues": ["short issue"], "citations": ["page 12"]}. '
        "Use an empty issues list when nothing is wrong. Never use em dashes or en dashes.\n\n"
    )
    if repair:
        base = ("Your previous reply was not valid JSON for the pinned schema. " + base)
    return base + _digest(step, subject_slug, report)


def _parse_json_block(text: str) -> Any:
    body = str(text or "").strip()
    if body.startswith("```"):
        body = re.sub(r"^```[a-zA-Z0-9]*\s*", "", body)
        body = re.sub(r"\s*```$", "", body)
    try:
        return json.loads(body)
    except ValueError:
        match = re.search(r"\{.*\}", body, re.S)
        if not match:
            raise GuardrailFailure("model reply contains no JSON object")
        return json.loads(match.group(0))


class ValidationOrchestrator:
    """Bounded, guarded AI advisory over deterministic validation reports."""

    def __init__(self, root: Path, max_workers: int = MAX_WORKERS):
        self.root = Path(root)
        self.executor = ThreadPoolExecutor(max_workers=max(1, int(max_workers)),
                                           thread_name_prefix="ai-advisory")
        self.perf = ModelPerf(self.root)
        self._provider_locks: Dict[str, threading.Lock] = {}
        self._lock = threading.Lock()

    def _provider_lock(self, model: str) -> threading.Lock:
        provider = str(model or "").split("::")[0].split("/")[0] or "auto"
        with self._lock:
            return self._provider_locks.setdefault(provider, threading.Lock())

    def _ask(self, prompt: str, model: Optional[str], extra_keys: Optional[dict]) -> dict:
        import free_model_router as router
        started = time.perf_counter()
        if model:
            with self._provider_lock(model):
                result = router.route_free_completion(prompt, extra_keys, preferred=model)
        else:
            result = router.route_free_completion(prompt, extra_keys)
        duration = (time.perf_counter() - started) * 1000.0
        used = "%s::%s" % (result.get("provider") or "", result.get("model_used") or "")
        ok = result.get("status") == "ok"
        self.perf.record(used or (model or "auto"), "validation_advisory", duration, ok,
                         str(result.get("status") or ""))
        return dict(result, duration_ms=duration, used=used)

    def _guard(self, text: str, extra_keys: Optional[dict]) -> dict:
        cleaned = scrub(text, extra_keys)
        assert_no_dashes(cleaned, "advisory reply")
        return validate_advisory_schema(_parse_json_block(cleaned))

    def _advisory_for(self, step: str, subject_slug: str, report: dict,
                      model: Optional[str], extra_keys: Optional[dict]) -> dict:
        prompt = _prompt(step, subject_slug, report)
        attempts = 0
        last_error = ""
        while attempts <= MAX_AI_REPAIRS:
            routed = self._ask(prompt, model, extra_keys)
            if routed.get("status") != "ok":
                return {"status": "ADVISORY_UNAVAILABLE", "verdict": "UNCERTAIN", "issues": [],
                        "reason": str(routed.get("reason") or routed.get("status") or "")[:300],
                        "model": routed.get("used") or model or "auto", "attempts": attempts + 1}
            try:
                advisory = self._guard(str(routed.get("text") or ""), extra_keys)
                advisory.update({"status": "OK", "model": routed.get("used") or model or "auto",
                                 "attempts": attempts + 1})
                return advisory
            except GuardrailFailure as exc:
                last_error = str(exc)
                attempts += 1
                if attempts > MAX_AI_REPAIRS:
                    break
                prompt = _prompt(step, subject_slug, report, repair=True)
        return {"status": "FAIL_BLOCKED", "verdict": "UNCERTAIN", "issues": [],
                "reason": last_error[:300], "model": model or "auto",
                "attempts": attempts}

    def run_advisory(self, step: str, subject_slug: str, report: dict,
                     model: Optional[str] = None,
                     extra_keys: Optional[dict] = None) -> dict:
        """Run one guarded advisory pass. Never raises, never changes gate state."""
        started = time.perf_counter()
        try:
            advisory = self._advisory_for(step, subject_slug, report, model, extra_keys)
        except Exception as exc:  # noqa: BLE001 - advisory must not fail the run
            advisory = {"status": "ADVISORY_UNAVAILABLE", "verdict": "UNCERTAIN",
                        "issues": [], "reason": str(exc)[:300], "model": model or "auto"}
        advisory["duration_ms"] = round((time.perf_counter() - started) * 1000.0, 1)
        advisory["generated_at"] = utc_now()
        advisory["advisory_only"] = True
        return advisory

    def close(self) -> None:
        self.executor.shutdown(wait=False)
