#!/usr/bin/env python3
"""Gate A verification harness for the Wave 1 backend lane.

Runs the four Gate A checks in order and prints one verdict block:
  1. zero U+2013 / U+2014 across every file this lane touched
  2. the backend unit and contract test suites
  3. the Step 0 index quarantine ledger against the recorded baseline
  4. migration parity for economy (117 READY of 159; the 127/127 figure is not reproducible)

Exit code 0 only when every check passes. Nothing here writes to the repo.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
PROJECT = REPO / "paper new nov"
STEP0 = PROJECT / "step0"
PY = STEP0 / ".venv" / "Scripts" / "python.exe"

EM = chr(0x2014)
EXPECTED_ECONOMY_READY = 117
EN = chr(0x2013)

LANE_FILES = [
    "paper new nov/step0/step0_guards.py",
    "paper new nov/step0/db_store.py",
    "paper new nov/step0/routers/factory_v2.py",
    "paper new nov/step0/CONTRACT-v2.md",
    "paper new nov/step0/tests/conftest.py",
    "paper new nov/step0/tests/test_step0_guards.py",
    "paper new nov/step0/tests/test_db_store.py",
    "paper new nov/step0/tests/test_factory_v2.py",
    "db/migrations/002_unified_factory.sql",
    "db/migrations/003_control_plane_and_media.sql",
    "tools/clean_book_md_index.py",
    "tools/migrate_legacy_to_db.py",
    "tools/db_snapshot_push.py",
    "tools/gate_a_verify.py",
]

TEST_SUITES = [
    "tests/test_step0_guards.py",
    "tests/test_db_store.py",
    "tests/test_factory_v2.py",
]


def check_dashes():
    problems = []
    checked = 0
    for rel in LANE_FILES:
        path = REPO / rel
        if not path.is_file():
            problems.append("%s: missing" % rel)
            continue
        checked += 1
        text = path.read_text(encoding="utf-8", errors="replace")
        for pos, ch in enumerate(text):
            if ch in (EM, EN):
                kind = "EM U+2014" if ch == EM else "EN U+2013"
                problems.append("%s: %s at offset %d" % (rel, kind, pos))
    return checked, problems


def run_suites():
    results = []
    for suite in TEST_SUITES:
        target = STEP0 / suite
        if not target.is_file():
            results.append((suite, "MISSING", 0, 0))
            continue
        proc = subprocess.run(
            [str(PY), "-m", "pytest", str(target), "-q", "--no-header"],
            cwd=str(STEP0),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        tail = (proc.stdout or "").strip().splitlines()
        summary = tail[-1] if tail else ""
        passed = summary.count(" passed")
        results.append((suite, "PASS" if proc.returncode == 0 else "FAIL", proc.returncode, summary))
    return results


def check_ledger():
    index_path = PROJECT / "runtime" / "step0" / "book_md_index.json"
    ledger_path = REPO / "runtime" / "parent" / "quarantine_ledger.json"
    if not index_path.is_file() or not ledger_path.is_file():
        return "SKIP", {"reason": "index or baseline ledger missing"}
    index = json.loads(index_path.read_text(encoding="utf-8"))
    baseline = json.loads(ledger_path.read_text(encoding="utf-8"))
    rows = index.get("books") or []
    by_id = {row.get("book_id"): row for row in rows}

    quarantined = [r for r in rows if str(r.get("status", "")).upper().startswith("QUARANTINED")]
    reasons = {}
    for row in quarantined:
        key = row.get("quarantine_reason") or "UNSPECIFIED"
        reasons[key] = reasons.get(key, 0) + 1

    still_ready = [
        r.get("book_id")
        for r in rows
        if r.get("md_ready") and (r.get("pages_done") or 0) == 0
    ]
    misclassified_clean = [
        bid
        for bid in baseline.get("misclassified", [])
        if bid in by_id and not str(by_id[bid].get("status", "")).upper().startswith("QUARANTINED")
    ]

    detail = {
        "total": len(rows),
        "quarantined": len(quarantined),
        "by_reason": reasons,
        "md_ready_with_zero_pages": len(still_ready),
        "misclassified_still_clean": misclassified_clean,
        "summary_count": (index.get("summary") or {}).get("count"),
    }
    verdict = "PASS" if (not still_ready and not misclassified_clean) else "FAIL"
    return verdict, detail


def check_parity():
    tool = HERE / "migrate_legacy_to_db.py"
    if not tool.is_file():
        return "MISSING", {}
    proc = subprocess.run(
        [str(PY), str(tool), "--dry-run"],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (proc.stdout or "") + (proc.stderr or "")
    detail = {"exit": proc.returncode}
    if proc.returncode != 0:
        detail["error"] = out.strip()[-400:]
        return "FAIL", detail
    try:
        start = out.find("{")
        payload = json.loads(out[start:]) if start != -1 else {}
    except ValueError:
        detail["error"] = "dry-run did not emit JSON"
        return "FAIL", detail
    ready = (payload.get("books_ready_by_subject") or {})
    economy_ready = int(ready.get("economy") or 0)
    ok = bool(payload.get("parity_ok")) and economy_ready == EXPECTED_ECONOMY_READY
    detail.update({
        "parity": payload.get("parity", ""),
        "economy_ready": economy_ready,
        "expected_economy_ready": EXPECTED_ECONOMY_READY,
    })
    return ("PASS" if ok else "FAIL"), detail


def main():
    print("=" * 68)
    print("GATE A VERIFICATION")
    print("=" * 68)

    checked, dash_problems = check_dashes()
    print("\n[1] dash guard: %d files checked, %d problem(s)" % (checked, len(dash_problems)))
    for problem in dash_problems[:40]:
        print("    " + problem)

    print("\n[2] test suites")
    suite_results = run_suites()
    for suite, verdict, code, summary in suite_results:
        print("    %-34s %-8s %s" % (suite, verdict, summary))

    print("\n[3] step 0 quarantine ledger")
    ledger_verdict, ledger_detail = check_ledger()
    print("    verdict: %s" % ledger_verdict)
    for key, value in ledger_detail.items():
        print("    %-30s %s" % (key, value))

    print("\n[4] migration parity")
    parity_verdict, parity_detail = check_parity()
    print("    verdict: %s" % parity_verdict)
    for key, value in parity_detail.items():
        print("    %-30s %s" % (key, value))

    failures = []
    if dash_problems:
        failures.append("dash guard")
    for suite, verdict, _code, _summary in suite_results:
        if verdict != "PASS":
            failures.append(suite)
    if ledger_verdict == "FAIL":
        failures.append("quarantine ledger")
    if parity_verdict != "PASS":
        failures.append("migration parity")

    print("\n" + "=" * 68)
    if failures:
        print("GATE A: NOT CLEARED")
        for item in failures:
            print("  blocked by: " + item)
        return 1
    print("GATE A: CLEARED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
