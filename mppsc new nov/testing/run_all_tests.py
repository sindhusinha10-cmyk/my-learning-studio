"""Master Automated Test Runner with Allure Results & Static HTML Report."""
from __future__ import annotations

import html
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTING_DIR = Path(__file__).resolve().parent
RUNTIME_TEST_DIR = ROOT / "runtime" / "testing"
ALLURE_RESULTS = RUNTIME_TEST_DIR / "allure-results"
ALLURE_REPORT = RUNTIME_TEST_DIR / "allure-report"


def write_fallback_html(results_dir: Path, out_html: Path) -> None:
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
        f"<h1>MPPSC Automated Test Report</h1>"
        f"<p>Passed: {passed} | Failed: {failed} | Skipped: {skipped} | Total: {passed + failed + skipped}</p>"
        "<table><thead><tr><th>Test</th><th>Full Name</th><th>Status</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></body></html>"
    )
    out_html.write_text(doc, encoding="utf-8")


def main() -> int:
    if ALLURE_RESULTS.exists():
        shutil.rmtree(ALLURE_RESULTS)
    ALLURE_RESULTS.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable,
        "-m",
        "pytest",
        str(TESTING_DIR),
        f"--alluredir={ALLURE_RESULTS}",
        "-q",
    ]
    proc = subprocess.run(cmd, cwd=str(ROOT))

    summary_html = RUNTIME_TEST_DIR / "allure-summary.html"
    write_fallback_html(ALLURE_RESULTS, summary_html)
    print(f"Allure results JSONs: {ALLURE_RESULTS}")
    print(f"Summary HTML report: {summary_html}")

    allure_cli = shutil.which("allure")
    if allure_cli:
        subprocess.run([allure_cli, "generate", str(ALLURE_RESULTS), "-o", str(ALLURE_REPORT), "--clean"], check=False)
        print(f"Full Allure HTML report: {ALLURE_REPORT / 'index.html'}")
    else:
        print("Note: 'allure' CLI not installed; allure-results JSONs + allure-summary.html generated.")

    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
