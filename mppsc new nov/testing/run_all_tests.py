"""Master Automated Test Runner (Unit + API + UI + Content Quality + Allure + Optional AI Hook)."""
from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
TESTING_DIR = Path(__file__).resolve().parent
RUNTIME_TEST_DIR = ROOT / "runtime" / "testing"
ALLURE_RESULTS = RUNTIME_TEST_DIR / "allure-results"
ALLURE_REPORT = RUNTIME_TEST_DIR / "allure-report"


def write_fallback_html(results_dir: Path, out_html: Path) -> dict:
    rows = []
    passed = failed = skipped = 0
    for f in sorted(results_dir.glob("*-result.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        status = d.get("status", "unknown")
        if status == "passed":
            passed += 1
        elif status in ("failed", "broken"):
            failed += 1
        elif status == "skipped":
            skipped += 1
        name = html.escape(d.get("name", f.stem))
        full = html.escape(d.get("fullName", ""))
        rows.append(f"<tr><td>{name}</td><td>{full}</td><td>{html.escape(status)}</td></tr>")

    doc = (
        "<!doctype html><html><head><meta charset='utf-8'>"
        "<title>MPPSC Allure Summary Report</title>"
        "<style>body{font-family:system-ui,sans-serif;background:#f4f1ea;color:#272b33;padding:24px}"
        "table{border-collapse:collapse;width:100%;background:#fff}th,td{border:1px solid #cfc9bd;padding:8px;text-align:left;font-size:13px}"
        "th{background:#e3dfd6}</style></head><body>"
        "<h1>MPPSC Automated Test Report</h1>"
        f"<p>Passed: {passed} | Failed: {failed} | Skipped: {skipped} | Total: {passed + failed + skipped}</p>"
        "<table><thead><tr><th>Test</th><th>Full Name</th><th>Status</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></body></html>"
    )
    out_html.write_text(doc, encoding="utf-8")
    return {"passed": passed, "failed": failed, "skipped": skipped, "total": passed + failed + skipped}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run MPPSC automated test suite with Allure reporting.")
    parser.add_argument("--full", action="store_true", help="Include all step0..step5 + backend unit suites + nodash.")
    args = parser.parse_args(argv)

    if ALLURE_RESULTS.exists():
        shutil.rmtree(ALLURE_RESULTS)
    ALLURE_RESULTS.mkdir(parents=True, exist_ok=True)

    targets = [str(TESTING_DIR)]
    if args.full:
        targets = [
            "step0/test_step0.py",
            "step0/test_vault.py",
            "step0/test_secret_vault.py",
            "step0/test_book_index_and_validation.py",
            "step0/test_server_routes.py",
            "step1/tests",
            "step2/tests",
            "step3/tests",
            "step4/tests",
            "step5/tests",
            "backend/tests",
            "testing",
        ]

    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT)
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", *targets, f"--alluredir={ALLURE_RESULTS}", "-q", "--tb=short"],
        cwd=str(ROOT),
        env=env,
    )

    nodash_rc = 0
    if args.full:
        nodash_proc = subprocess.run([sys.executable, str(REPO / "tools" / "nodash.py"), str(ROOT)], cwd=str(REPO))
        nodash_rc = nodash_proc.returncode

    summary_html = RUNTIME_TEST_DIR / "allure-summary.html"
    counts = write_fallback_html(ALLURE_RESULTS, summary_html)
    summary_json = RUNTIME_TEST_DIR / "latest_summary.json"
    summary_json.write_text(json.dumps({**counts, "pytest_rc": proc.returncode, "nodash_rc": nodash_rc, "full": args.full}, indent=2), encoding="utf-8")

    print(f"Allure results JSONs: {ALLURE_RESULTS}")
    print(f"Summary HTML report: {summary_html}")
    print(f"Summary JSON: {summary_json}")

    allure_cli = shutil.which("allure")
    if allure_cli:
        subprocess.run([allure_cli, "generate", str(ALLURE_RESULTS), "-o", str(ALLURE_REPORT), "--clean"], check=False)
        print(f"Full Allure HTML report: {ALLURE_REPORT / 'index.html'}")

    return 1 if (proc.returncode != 0 or nodash_rc != 0) else 0


if __name__ == "__main__":
    raise SystemExit(main())
