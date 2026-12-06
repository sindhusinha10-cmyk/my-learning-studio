"""Structured append-only JSONL audit logger for MPPSC Factory Studio (Steps 0 to 5)."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import Any

_LOCK = Lock()


def _log_path(runtime_dir: Path) -> Path:
    p = runtime_dir / "logs" / "factory_audit.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def log_event(
    runtime_dir: Path,
    category: str,
    action: str,
    status: str,
    detail: dict[str, Any] | None = None,
    duration_ms: float | None = None,
) -> dict[str, Any]:
    """Append a structured audit event to runtime/logs/factory_audit.jsonl."""
    entry: dict[str, Any] = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "category": str(category),
        "action": str(action),
        "status": str(status),
    }
    if duration_ms is not None:
        entry["duration_ms"] = round(float(duration_ms), 1)
    if detail:
        entry["detail"] = detail

    line = json.dumps(entry, ensure_ascii=False)
    path = _log_path(runtime_dir)
    with _LOCK:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    return entry


def read_recent(runtime_dir: Path, limit: int = 150, category: str | None = None) -> list[dict[str, Any]]:
    """Return the most recent audit log entries (newest first)."""
    path = _log_path(runtime_dir)
    if not path.is_file():
        return []
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []
    out: list[dict[str, Any]] = []
    for raw in reversed(lines):
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if category and obj.get("category") != category:
            continue
        out.append(obj)
        if len(out) >= limit:
            break
    return out


def _extract_cases(step: str, kind: str, report: dict[str, Any]) -> list[dict[str, Any]]:
    """Normalize any Step 0-5 validation/testing/checker report into itemized test cases."""
    cases: list[dict[str, Any]] = []
    if isinstance(report.get("results"), list):
        for r in report["results"]:
            if not isinstance(r, dict):
                continue
            st = "SKIPPED" if r.get("skipped_encrypted") else ("PASSED" if r.get("ok") else "FAILED")
            ai = r.get("ai_diff") if isinstance(r.get("ai_diff"), dict) else {}
            model_info = " / ".join(x for x in (ai.get("provider"), ai.get("model_used")) if x)
            msg = "; ".join(r.get("reasons") or []) or "; ".join(r.get("advisory_warnings") or []) or ai.get("summary") or "OK"
            cases.append({
                "name": str(r.get("title") or r.get("book_id") or "Book"),
                "suite": f"{step} ({kind})",
                "status": st,
                "duration_ms": r.get("duration_ms") or 0,
                "model": model_info,
                "detail": str(msg)[:400],
            })
    if isinstance(report.get("checks"), list):
        for c in report["checks"]:
            if not isinstance(c, dict):
                continue
            cases.append({
                "name": str(c.get("check") or c.get("name") or "Check"),
                "suite": f"{step} ({kind})",
                "status": "PASSED" if c.get("ok") else "FAILED",
                "duration_ms": c.get("duration_ms") or 0,
                "model": "",
                "detail": str(c.get("detail") or c.get("error") or ("Passed" if c.get("ok") else "Failed"))[:400],
            })
    if isinstance(report.get("tests"), list):
        for t in report["tests"]:
            if not isinstance(t, dict):
                continue
            cases.append({
                "name": str(t.get("file") or t.get("name") or "Test"),
                "suite": f"{step} ({kind})",
                "status": "PASSED" if t.get("ok") else "FAILED",
                "duration_ms": t.get("duration_ms") or 0,
                "model": "",
                "detail": str(t.get("error") or t.get("stderr") or t.get("stdout") or ("Passed" if t.get("ok") else "Failed"))[-400:],
            })
    if isinstance(report.get("checkers"), list):
        for c in report["checkers"]:
            if not isinstance(c, dict):
                continue
            fails = c.get("failures") or c.get("issues") or []
            detail = "; ".join(str(x) for x in fails[:5]) if fails else str(c.get("error") or c.get("message") or "OK")
            cases.append({
                "name": str(c.get("name") or c.get("checker") or "Checker"),
                "suite": f"{step} checkers",
                "status": "PASSED" if c.get("ok") else "FAILED",
                "duration_ms": 0,
                "model": "",
                "detail": detail[:400],
            })
    if not cases and report.get("verdict"):
        reasons = report.get("reasons") or []
        cases.append({
            "name": f"Release Verdict: {report.get('verdict')}",
            "suite": step,
            "status": "PASSED" if report.get("verdict") == "ACCEPTED" else "FAILED",
            "duration_ms": 0,
            "model": "",
            "detail": "; ".join(str(r) for r in reasons) or "All release gates verified.",
        })
    return cases


def render_allure_html(meta: dict[str, Any], report: dict[str, Any]) -> str:
    """Render a standalone, dash-safe Allure-style HTML report for one Step 0-5 run."""
    import html as _html
    step = str(meta.get("step") or "step")
    kind = str(meta.get("kind") or "report")
    ts = str(meta.get("ts") or "")
    sha = str(meta.get("sha256") or "")[:16]
    cases = _extract_cases(step, kind, report)
    total = len(cases)
    passed = sum(1 for c in cases if c["status"] == "PASSED")
    failed = sum(1 for c in cases if c["status"] == "FAILED")
    skipped = sum(1 for c in cases if c["status"] == "SKIPPED")
    pct = round((passed / total) * 100, 1) if total else (100.0 if meta.get("ok") else 0.0)

    rows_html = []
    for c in cases:
        st = c["status"]
        cls = "pass" if st == "PASSED" else ("skip" if st == "SKIPPED" else "fail")
        rows_html.append(
            f"<tr class='case-row {cls}'>"
            f"<td><span class='badge {cls}'>{_html.escape(st)}</span></td>"
            f"<td><strong>{_html.escape(c['name'])}</strong><div class='muted'>{_html.escape(c['suite'])}</div></td>"
            f"<td>{_html.escape(str(c['duration_ms']))} ms</td>"
            f"<td>{_html.escape(c['model'] or '-')}</td>"
            f"<td class='detail'>{_html.escape(c['detail'])}</td>"
            f"</tr>"
        )
    table_body = "\n".join(rows_html) or "<tr><td colspan='5'>No itemized cases recorded in this report.</td></tr>"
    verdict_cls = "pass" if meta.get("ok") else "fail"
    verdict_txt = "PASSED" if meta.get("ok") else "NEEDS ATTENTION / FAILED"

    return (
        "<!DOCTYPE html>\n<html lang='en'>\n<head>\n<meta charset='utf-8'/>\n"
        f"<title>Allure Report: {_html.escape(step.upper())} ({_html.escape(kind)})</title>\n"
        "<style>"
        "body{font-family:system-ui,-apple-system,sans-serif;background:#0f172a;color:#e2e8f0;margin:0;padding:24px;}"
        ".wrap{max-width:1180px;margin:0 auto;}"
        ".head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:20px;}"
        ".cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-bottom:20px;}"
        ".card{background:#1e293b;border:1px solid #334155;border-radius:10px;padding:14px;}"
        ".card b{display:block;font-size:24px;margin-top:4px;}"
        ".badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;}"
        ".pass{color:#4ade80;border-color:#166534;} .badge.pass{background:rgba(34,197,94,0.18);color:#4ade80;}"
        ".fail{color:#f87171;border-color:#991b1b;} .badge.fail{background:rgba(239,68,68,0.18);color:#f87171;}"
        ".skip{color:#fbbf24;} .badge.skip{background:rgba(245,158,11,0.18);color:#fbbf24;}"
        "table{width:100%;border-collapse:collapse;background:#1e293b;border:1px solid #334155;border-radius:10px;overflow:hidden;}"
        "th,td{padding:10px 12px;text-align:left;border-bottom:1px solid #334155;font-size:13px;vertical-align:top;}"
        "th{background:#0f172a;color:#94a3b8;font-size:11px;text-transform:uppercase;}"
        ".muted{color:#94a3b8;font-size:11px;margin-top:2px;}"
        ".detail{word-break:break-word;max-width:460px;color:#cbd5e1;}"
        "</style>\n</head>\n<body>\n<div class='wrap'>\n"
        "<div class='head'>"
        f"<div><div class='muted'>MPPSC FACTORY STUDIO ALLURE REPORT</div><h1 style='margin:4px 0'>{_html.escape(step.upper())} : {_html.escape(kind)}</h1>"
        + (f"<div class='muted'>Subject: {_html.escape(str(report.get('subject')))}</div>" if report.get('subject') else '')
        + f"<div class='muted'>Timestamp: {_html.escape(ts)} | SHA-256: {_html.escape(sha)}</div></div>"
        f"<span class='badge {verdict_cls}' style='font-size:13px;padding:6px 14px'>{verdict_txt}</span>"
        "</div>\n"
        "<div class='cards'>"
        f"<div class='card'><span class='muted'>Total Cases</span><b>{total}</b></div>"
        f"<div class='card'><span class='muted'>Passed</span><b class='pass'>{passed}</b></div>"
        f"<div class='card'><span class='muted'>Failed</span><b class='fail'>{failed}</b></div>"
        f"<div class='card'><span class='muted'>Skipped</span><b class='skip'>{skipped}</b></div>"
        f"<div class='card'><span class='muted'>Pass Rate</span><b>{pct}%</b></div>"
        "</div>\n"
        "<table><thead><tr><th>Status</th><th>Test / Check Case</th><th>Duration</th><th>AI Model</th><th>Details / Reasons</th></tr></thead>"
        f"<tbody>{table_body}</tbody></table>\n"
        "</div>\n</body>\n</html>\n"
    )


def save_report(
    runtime_dir: Path,
    step: str,
    kind: str,
    report: dict[str, Any],
    subject_id: str | None = None,
) -> dict[str, Any]:
    """Persist a timestamped, SHA-256-bound JSON + Allure HTML report under runtime/reports/."""
    import hashlib
    reports_dir = runtime_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    ts_slug = ts.replace(":", "").replace("-", "")
    safe_step = "".join(c for c in str(step) if c.isalnum() or c in ("_", "-")) or "step"
    safe_kind = "".join(c for c in str(kind) if c.isalnum() or c in ("_", "-")) or "report"
    safe_subject = "".join(c for c in str(subject_id or "") if c.isalnum() or c in ("_", "-")) or None
    body_bytes = json.dumps(report, ensure_ascii=False, indent=2, default=str).encode("utf-8")
    sha256 = hashlib.sha256(body_bytes).hexdigest()
    rid = f"{ts_slug}_{safe_step}_{safe_kind}_{sha256[:8]}"
    fname = f"{rid}.json"
    if safe_subject:
        target_dir = reports_dir / "subjects" / safe_subject / safe_step / safe_kind
        target_dir.mkdir(parents=True, exist_ok=True)
    else:
        target_dir = reports_dir
    (target_dir / fname).write_bytes(body_bytes)

    ok_flag = bool(
        report.get("ok")
        if "ok" in report
        else (report.get("accepted_90") if "accepted_90" in report else report.get("verdict") == "ACCEPTED")
    )
    meta = {
        "id": rid,
        "ts": ts,
        "step": safe_step,
        "kind": safe_kind,
        "subject_id": safe_subject,
        "ok": ok_flag,
        "sha256": sha256,
        "filename": fname,
        "html_filename": f"{rid}.html",
        "bytes": len(body_bytes),
    }
    html_text = render_allure_html(meta, report)
    (target_dir / f"{rid}.html").write_text(html_text, encoding="utf-8")
    if safe_subject:
        (target_dir.parent / "latest.html").write_text(html_text, encoding="utf-8")
    (reports_dir / f"latest_{safe_step}.html").write_text(html_text, encoding="utf-8")

    idx_path = reports_dir / "index.json"
    with _LOCK:
        try:
            existing = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.is_file() else []
            if not isinstance(existing, list):
                existing = []
        except Exception:
            existing = []
        existing.insert(0, meta)
        idx_path.write_text(json.dumps(existing[:200], ensure_ascii=False, indent=2), encoding="utf-8")
    return meta


def list_reports(runtime_dir: Path, step: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
    """List saved reports (newest first)."""
    idx_path = runtime_dir / "reports" / "index.json"
    if not idx_path.is_file():
        return []
    try:
        items = json.loads(idx_path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            return []
    except Exception:
        return []
    if step:
        items = [x for x in items if isinstance(x, dict) and x.get("step") == step]
    return items[:limit]


def _report_path(runtime_dir: Path, report_id: str) -> Path | None:
    """Resolve a report id to its JSON file, including subject scoped reports."""
    safe_id = "".join(c for c in str(report_id) if c.isalnum() or c in ("_", "-"))
    if not safe_id:
        return None
    reports_dir = runtime_dir / "reports"
    direct = reports_dir / f"{safe_id}.json"
    if direct.is_file():
        return direct
    scoped = sorted((reports_dir / "subjects").glob(f"*/*/*/{safe_id}.json"))
    if scoped:
        return scoped[0]
    return None


def get_report(runtime_dir: Path, report_id: str) -> dict[str, Any] | None:
    """Load one saved report JSON by id, whether it is run wide or subject scoped."""
    target = _report_path(runtime_dir, report_id)
    if target is None:
        return None
    try:
        return json.loads(target.read_text(encoding="utf-8"))
    except Exception:
        return None
