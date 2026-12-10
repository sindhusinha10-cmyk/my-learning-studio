"""Run each MPPSC Factory Studio test kind separately with Allure reporting.

Kinds: unit, integration, e2e, ui.
Each kind runs under its own pytest process and --alluredir, then gets its own
Allure HTML report under testing/allure-report/<kind>/. A single summary JSON is
written for the Factory Studio UI at testing/allure-report/summary.json.

Exit code 0 when every existing kind passes or has no tests; non-zero when any
kind has failing or errored tests.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTING_DIR = Path(__file__).resolve().parent
ALLURE_RESULTS_ROOT = TESTING_DIR / "allure-results"
ALLURE_REPORT_ROOT = TESTING_DIR / "allure-report"

KINDS = ("unit", "integration", "e2e", "ui")

PYTHON = sys.executable


def count_allure_results(results_dir: Path) -> dict[str, int]:
    counts = {"passed": 0, "failed": 0, "skipped": 0, "errors": 0}
    if not results_dir.is_dir():
        return counts
    for path in sorted(results_dir.glob("*-result.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            counts["errors"] += 1
            continue
        status = str(data.get("status", "")).lower()
        if status == "passed":
            counts["passed"] += 1
        elif status == "failed":
            counts["failed"] += 1
        elif status == "skipped":
            counts["skipped"] += 1
        else:
            counts["errors"] += 1
    return counts


def run_pytest(test_dir: Path, results_dir: Path) -> tuple[int, dict[str, int]]:
    if results_dir.exists():
        shutil.rmtree(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        PYTHON, "-m", "pytest",
        str(test_dir),
        "-q",
        "--tb=short",
        "--continue-on-collection-errors",
        f"--alluredir={results_dir}",
    ]
    proc = subprocess.run(cmd, cwd=str(ROOT))
    counts = count_allure_results(results_dir)
    if sum(counts.values()) == 0 and proc.returncode not in (0, 5):
        counts["errors"] += 1
    return proc.returncode, counts


def generate_html_report(results_dir: Path, report_dir: Path) -> bool:
    allure_cli = shutil.which("allure")
    if not allure_cli:
        return False
    report_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [allure_cli, "generate", str(results_dir), "-o", str(report_dir), "--clean"],
        check=False,
    )
    return (report_dir / "index.html").is_file()


def main() -> int:
    ALLURE_RESULTS_ROOT.mkdir(parents=True, exist_ok=True)
    ALLURE_REPORT_ROOT.mkdir(parents=True, exist_ok=True)

    kind_summaries: dict[str, dict] = {}
    overall = {"passed": 0, "failed": 0, "skipped": 0, "errors": 0, "total": 0}
    any_failure = False

    for kind in KINDS:
        test_dir = TESTING_DIR / kind
        results_dir = ALLURE_RESULTS_ROOT / kind
        report_dir = ALLURE_REPORT_ROOT / kind

        entry: dict = {
            "kind": kind,
            "test_dir": str(test_dir),
            "allure_results_dir": str(results_dir),
            "allure_report_dir": str(report_dir),
        }

        if not test_dir.is_dir():
            entry.update({
                "skipped": True,
                "reason": "test directory does not exist",
                "passed": 0, "failed": 0, "skipped": 0, "errors": 0, "total": 0,
                "pytest_rc": None,
                "report_html": None,
            })
            kind_summaries[kind] = entry
            print(f"[run_all_suites] {kind}: skipped (no test directory at {test_dir})")
            continue

        pytest_rc, counts = run_pytest(test_dir, results_dir)
        total = sum(counts.values())
        report_ok = generate_html_report(results_dir, report_dir)

        failing = counts["failed"] > 0 or counts["errors"] > 0
        if failing:
            any_failure = True

        entry.update({
            "skipped": False,
            "passed": counts["passed"],
            "failed": counts["failed"],
            "skipped": counts["skipped"],
            "errors": counts["errors"],
            "total": total,
            "pytest_rc": pytest_rc,
            "report_html": str(report_dir / "index.html") if report_ok else None,
            "allure_cli_available": shutil.which("allure") is not None,
        })
        kind_summaries[kind] = entry

        for key in ("passed", "failed", "skipped", "errors"):
            overall[key] += counts[key]
        overall["total"] = sum(overall[key] for key in ("passed", "failed", "skipped", "errors"))

        status_word = "FAILED" if failing else "ok"
        print(
            f"[run_all_suites] {kind}: {status_word} "
            f"(pytest_rc={pytest_rc}, passed={counts['passed']}, "
            f"failed={counts['failed']}, skipped={counts['skipped']}, "
            f"errors={counts['errors']})"
        )

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "root": str(ROOT),
        "testing_dir": str(TESTING_DIR),
        "allure_results_root": str(ALLURE_RESULTS_ROOT),
        "allure_report_root": str(ALLURE_REPORT_ROOT),
        "kinds": kind_summaries,
        "overall": {
            **overall,
            "all_passed": not any_failure,
            "exit_code": 0 if not any_failure else 1,
        },
    }

    summary_path = ALLURE_REPORT_ROOT / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    ov = overall
    print(f"Summary JSON: {summary_path}")
    print(
        f"Overall: passed={ov['passed']} failed={ov['failed']} "
        f"skipped={ov['skipped']} errors={ov['errors']} total={ov['total']}"
    )
    return 1 if any_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
