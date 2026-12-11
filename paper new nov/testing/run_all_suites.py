"""Run each MPPSC Factory Studio test kind separately with Allure or JUnit XML reporting.

Kinds: unit, integration, e2e, ui.
Each kind runs under its own pytest process, with guarded --alluredir (only when
allure_pytest is installed) and automatic JUnit XML fallback so counts are always
honestly recorded even without the Allure plugin.
"""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTING_DIR = Path(__file__).resolve().parent
ALLURE_RESULTS_ROOT = TESTING_DIR / "allure-results"
ALLURE_REPORT_ROOT = TESTING_DIR / "allure-report"

KINDS = ("unit", "integration", "e2e", "ui")
PYTHON = sys.executable
HAS_ALLURE_PLUGIN = importlib.util.find_spec("allure_pytest") is not None


def discover_test_targets(kind: str) -> list[Path]:
    """Return test directories for a kind; for unit, fall back to step*/tests if testing/unit is absent."""
    primary = TESTING_DIR / kind
    if primary.is_dir() and any(primary.rglob("test_*.py")):
        return [primary]
    if kind == "unit":
        stage_dirs = [
            ROOT / stage / "tests"
            for stage in ("step0", "step1", "step2", "step3", "step4", "step5")
            if (ROOT / stage / "tests").is_dir() and any((ROOT / stage / "tests").rglob("test_*.py"))
        ]
        if stage_dirs:
            return stage_dirs
    return []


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


def count_junit_xml(junit_path: Path) -> dict[str, int]:
    counts = {"passed": 0, "failed": 0, "skipped": 0, "errors": 0}
    if not junit_path.is_file():
        return counts
    try:
        tree = ET.parse(junit_path)
        root = tree.getroot()
    except Exception:
        counts["errors"] += 1
        return counts
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    for suite in suites:
        tests = int(suite.attrib.get("tests", 0))
        failures = int(suite.attrib.get("failures", 0))
        errors = int(suite.attrib.get("errors", 0))
        skipped = int(suite.attrib.get("skipped", 0))
        counts["failed"] += failures
        counts["errors"] += errors
        counts["skipped"] += skipped
        counts["passed"] += max(0, tests - failures - errors - skipped)
    return counts


def run_pytest(test_targets: list[Path], results_dir: Path) -> tuple[int, dict[str, int]]:
    if results_dir.exists():
        shutil.rmtree(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    junit_path = results_dir / "junit.xml"

    cmd = [
        PYTHON, "-m", "pytest",
        *[str(p) for p in test_targets],
        "-q",
        "--tb=short",
        "--continue-on-collection-errors",
        f"--junitxml={junit_path}",
    ]
    if HAS_ALLURE_PLUGIN:
        cmd.append(f"--alluredir={results_dir}")

    proc = subprocess.run(cmd, cwd=str(ROOT))
    counts = count_allure_results(results_dir) if HAS_ALLURE_PLUGIN else count_junit_xml(junit_path)
    if sum(counts.values()) == 0 and proc.returncode not in (0, 5):
        counts["errors"] += 1
    return proc.returncode, counts


def generate_html_report(results_dir: Path, report_dir: Path) -> bool:
    allure_cli = shutil.which("allure")
    if not allure_cli or not HAS_ALLURE_PLUGIN:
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
        targets = discover_test_targets(kind)
        results_dir = ALLURE_RESULTS_ROOT / kind
        report_dir = ALLURE_REPORT_ROOT / kind

        entry: dict = {
            "kind": kind,
            "test_dirs": [str(t) for t in targets],
            "allure_results_dir": str(results_dir),
            "allure_report_dir": str(report_dir),
            "allure_plugin_available": HAS_ALLURE_PLUGIN,
        }

        if not targets:
            entry.update({
                "suite_skipped": True,
                "reason": "no test files discovered for kind",
                "passed": 0, "failed": 0, "skipped": 0, "errors": 0, "total": 0,
                "pytest_rc": None,
                "report_html": None,
            })
            kind_summaries[kind] = entry
            print(f"[run_all_suites] {kind}: skipped (no tests discovered)")
            continue

        pytest_rc, counts = run_pytest(targets, results_dir)
        total = sum(counts.values())
        report_ok = generate_html_report(results_dir, report_dir)

        failing = counts["failed"] > 0 or counts["errors"] > 0
        if failing:
            any_failure = True

        entry.update({
            "suite_skipped": False,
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
    print(f"Summary JSON: {summary_path}")
    print(
        f"Overall: passed={overall['passed']} failed={overall['failed']} "
        f"skipped={overall['skipped']} errors={overall['errors']} total={overall['total']}"
    )
    return 1 if any_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
