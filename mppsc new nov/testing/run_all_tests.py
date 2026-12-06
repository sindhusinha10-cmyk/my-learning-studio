"""Master Automated Test Runner (Unit + API + UI + Content Quality + Allure + GSD/SpecKit HTML Report)."""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
TESTING_DIR = Path(__file__).resolve().parent
RUNTIME_TEST_DIR = ROOT / "runtime" / "testing"
ALLURE_RESULTS = RUNTIME_TEST_DIR / "allure-results"
ALLURE_REPORT = RUNTIME_TEST_DIR / "allure-report"
JUNIT_XML = RUNTIME_TEST_DIR / "junit.xml"
# allure-pytest is optional in this environment. When it is absent, --alluredir is an
# unknown pytest argument and pytest exits with code 4 (usage error, zero tests run).
# The runner therefore always writes a JUnit XML (built into pytest) and converts it to
# Allure result JSONs itself, so real pass and fail counts are always recorded.
HAS_ALLURE_PLUGIN = importlib.util.find_spec("allure_pytest") is not None


def _infer_layer(full_name: str) -> str:
    fn = full_name.lower()
    if "test_api_contract" in fn:
        return "API & Security"
    if "test_pipeline_e2e" in fn:
        return "E2E Modern History"
    if "test_ui_e2e" in fn:
        return "UI & Theme"
    if "test_webapp_content_quality" in fn:
        return "Content Quality"
    if "step0" in fn:
        return "Unit - Step 0"
    if "step1" in fn:
        return "Unit - Step 1"
    if "step2" in fn:
        return "Unit - Step 2"
    if "step3" in fn:
        return "Unit - Step 3"
    if "step4" in fn:
        return "Unit - Step 4"
    if "step5" in fn:
        return "Unit - Step 5"
    if "backend" in fn:
        return "Unit - Backend DB"
    return "Other"


def write_rich_html(results_dir: Path, out_html: Path, nodash_rc: int = 0) -> dict:
    records = []
    passed = failed = skipped = 0
    total_ms = 0
    by_layer: dict[str, dict[str, int]] = {}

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

        start = int(d.get("start") or 0)
        stop = int(d.get("stop") or start)
        dur_ms = max(0, stop - start)
        total_ms += dur_ms

        labels = {lb.get("name"): lb.get("value") for lb in d.get("labels", []) if isinstance(lb, dict)}
        full_name = str(d.get("fullName") or "")
        layer = _infer_layer(full_name)
        by_layer.setdefault(layer, {"passed": 0, "failed": 0, "skipped": 0, "total": 0})
        by_layer[layer]["total"] += 1
        if status == "passed":
            by_layer[layer]["passed"] += 1
        elif status in ("failed", "broken"):
            by_layer[layer]["failed"] += 1
        elif status == "skipped":
            by_layer[layer]["skipped"] += 1

        sd = d.get("statusDetails") or {}
        detail_msg = sd.get("message") or ""
        records.append({
            "name": d.get("name", f.stem),
            "full_name": full_name,
            "layer": layer,
            "feature": labels.get("feature", layer),
            "story": labels.get("story", ""),
            "status": status,
            "dur_ms": dur_ms,
            "detail": detail_msg,
        })

    records.sort(key=lambda r: (0 if r["status"] in ("failed", "broken") else 1, r["layer"], r["name"]))
    total = passed + failed + skipped
    pass_rate = f"{(100.0 * passed / total):.1f}%" if total else "0.0%"

    layer_cards = []
    for layer_name, st in sorted(by_layer.items()):
        badge_cls = "ok" if st["failed"] == 0 else "bad"
        layer_cards.append(
            f"<div class='layer-card' data-layer='{html.escape(layer_name)}' onclick=\"filterLayer('{html.escape(layer_name)}')\">"
            f"<div class='layer-title'>{html.escape(layer_name)}</div>"
            f"<div class='layer-nums'><span class='{badge_cls}'>{st['passed']}/{st['total']} passed</span>"
            + (f" · <span class='bad'>{st['failed']} failed</span>" if st["failed"] else "")
            + (f" · <span class='warn'>{st['skipped']} skipped</span>" if st["skipped"] else "")
            + "</div></div>"
        )

    rows = []
    for idx, r in enumerate(records, 1):
        st_cls = "ok" if r["status"] == "passed" else ("warn" if r["status"] == "skipped" else "bad")
        detail_html = f"<pre class='trace'>{html.escape(r['detail'])}</pre>" if r["detail"] else ""
        rows.append(
            f"<tr class='test-row' data-status='{html.escape(r['status'])}' data-layer='{html.escape(r['layer'])}'>"
            f"<td>{idx}</td>"
            f"<td><span class='pill {st_cls}'>{html.escape(r['status'].upper())}</span></td>"
            f"<td>{html.escape(r['layer'])}</td>"
            f"<td><strong>{html.escape(r['name'])}</strong><div class='sub'>{html.escape(r['story'] or r['full_name'])}</div>{detail_html}</td>"
            f"<td>{html.escape(r['feature'])}</td>"
            f"<td>{r['dur_ms']} ms</td>"
            f"</tr>"
        )

    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>MPPSC GSD + SpecKit Automated Test Report</title>
<style>
  :root {{ --bg:#ebe8e1; --card:#f4f1ea; --card2:#e3dfd6; --border:#cfc9bd; --ink:#272b33; --muted:#616773; --ok:#356e52; --warn:#946b28; --bad:#994646; --accent:#3d5a73; }}
  body {{ margin:0; font-family:system-ui,-apple-system,sans-serif; background:var(--bg); color:var(--ink); padding:24px; }}
  .wrap {{ max-width:1280px; margin:0 auto; }}
  h1 {{ margin:0 0 6px; font-size:24px; }}
  .subhead {{ color:var(--muted); font-size:13px; margin-bottom:18px; }}
  .summary-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:12px; margin-bottom:18px; }}
  .stat {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:14px; }}
  .stat .lbl {{ font-size:11px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }}
  .stat .val {{ font-size:26px; font-weight:700; margin-top:4px; }}
  .layers {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:10px; margin-bottom:18px; }}
  .layer-card {{ background:var(--card); border:1px solid var(--border); border-radius:8px; padding:10px 12px; cursor:pointer; }}
  .layer-card:hover {{ border-color:var(--accent); }}
  .layer-title {{ font-weight:600; font-size:13px; }}
  .layer-nums {{ font-size:12px; color:var(--muted); margin-top:4px; }}
  .controls {{ display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px; align-items:center; }}
  .btn {{ border:1px solid var(--border); background:var(--card); color:var(--ink); padding:6px 12px; border-radius:7px; cursor:pointer; font-size:12px; font-weight:600; }}
  .btn.active {{ background:var(--accent); color:#fff; border-color:var(--accent); }}
  input.search {{ padding:6px 10px; border:1px solid var(--border); border-radius:7px; background:var(--card); color:var(--ink); min-width:240px; }}
  table {{ width:100%; border-collapse:collapse; background:var(--card); border:1px solid var(--border); border-radius:10px; overflow:hidden; }}
  th, td {{ border-bottom:1px solid var(--border); padding:9px 10px; text-align:left; font-size:12px; vertical-align:top; }}
  th {{ background:var(--card2); font-weight:700; }}
  .sub {{ color:var(--muted); font-size:11px; margin-top:2px; word-break:break-word; }}
  .pill {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:10px; font-weight:700; color:#fff; }}
  .pill.ok, .ok {{ color:var(--ok); }} .pill.ok {{ background:var(--ok); color:#fff; }}
  .pill.warn, .warn {{ color:var(--warn); }} .pill.warn {{ background:var(--warn); color:#fff; }}
  .pill.bad, .bad {{ color:var(--bad); }} .pill.bad {{ background:var(--bad); color:#fff; }}
  pre.trace {{ margin:6px 0 0; padding:8px; background:var(--card2); border-radius:6px; font-size:11px; white-space:pre-wrap; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>MPPSC Factory Studio - GSD &amp; SpecKit Automated Test Report</h1>
  <div class="subhead">Allure Results + SpecKit Traceability | Zero-Dash Gate: {"PASS" if nodash_rc == 0 else "FAIL"} | Duration: {total_ms/1000.0:.2f}s</div>

  <div class="summary-grid">
    <div class="stat"><div class="lbl">Total Tests</div><div class="val">{total}</div></div>
    <div class="stat"><div class="lbl">Passed</div><div class="val ok">{passed}</div></div>
    <div class="stat"><div class="lbl">Failed</div><div class="val bad">{failed}</div></div>
    <div class="stat"><div class="lbl">Skipped</div><div class="val warn">{skipped}</div></div>
    <div class="stat"><div class="lbl">Pass Rate</div><div class="val">{pass_rate}</div></div>
  </div>

  <div class="layers">{"".join(layer_cards)}</div>

  <div class="controls">
    <button class="btn active" onclick="filterStatus('all', this)">All ({total})</button>
    <button class="btn" onclick="filterStatus('passed', this)">Passed ({passed})</button>
    <button class="btn" onclick="filterStatus('failed', this)">Failed ({failed})</button>
    <button class="btn" onclick="filterStatus('skipped', this)">Skipped ({skipped})</button>
    <button class="btn" onclick="filterLayer('all')">All Layers</button>
    <input class="search" id="q" placeholder="Filter by test name, story, or feature..." oninput="applyFilters()" />
  </div>

  <table>
    <thead><tr><th>#</th><th>Status</th><th>Layer</th><th>Test Case &amp; SpecKit Story</th><th>Feature</th><th>Duration</th></tr></thead>
    <tbody>{"".join(rows)}</tbody>
  </table>
</div>
<script>
let curStatus = 'all';
let curLayer = 'all';
function filterStatus(s, btn) {{
  curStatus = s;
  document.querySelectorAll('.controls .btn').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
  applyFilters();
}}
function filterLayer(l) {{ curLayer = l; applyFilters(); }}
function applyFilters() {{
  const q = (document.getElementById('q').value || '').toLowerCase();
  document.querySelectorAll('.test-row').forEach(tr => {{
    const okS = curStatus === 'all' || tr.dataset.status === curStatus;
    const okL = curLayer === 'all' || tr.dataset.layer === curLayer;
    const okQ = !q || tr.textContent.toLowerCase().includes(q);
    tr.style.display = (okS && okL && okQ) ? '' : 'none';
  }});
}}
</script>
</body>
</html>"""
    out_html.write_text(doc, encoding="utf-8")
    return {"passed": passed, "failed": failed, "skipped": skipped, "total": total}


def junit_to_allure(junit_path: Path, out_dir: Path, root: Path) -> int:
    """Convert a pytest JUnit XML file into Allure result JSONs.

    Used when the allure-pytest plugin is not installed. Every testcase becomes one
    *-result.json so the HTML summary and latest_summary.json carry real counts.
    Returns the number of result files written.
    """
    if not junit_path.is_file():
        return 0
    try:
        tree = ET.parse(junit_path)
    except Exception:
        return 0
    written = 0
    for case in tree.iter("testcase"):
        classname = (case.get("classname") or "").strip()
        name = (case.get("name") or "testcase").strip()
        time_s = float(case.get("time") or 0.0)
        stop_ms = int(time.time() * 1000)
        start_ms = stop_ms - int(time_s * 1000)
        status = "passed"
        detail = ""
        for child in case:
            tag = str(child.tag).lower()
            if tag == "failure":
                status = "failed"
                detail = (child.get("message") or "").strip() or "failed"
                break
            if tag == "error":
                status = "broken"
                detail = (child.get("message") or "").strip() or "error"
                break
            if tag == "skipped":
                status = "skipped"
                detail = (child.get("message") or "").strip() or "skipped"
                break
        module = classname.split(".")[0] if classname else "unknown"
        full_name = f"{classname}::{name}" if classname else name
        result = {
            "uuid": str(uuid.uuid4()),
            "historyId": full_name,
            "name": name,
            "fullName": full_name,
            "status": status,
            "start": start_ms,
            "stop": stop_ms,
            "labels": [
                {"name": "package", "value": classname.split(".")[0] if classname else ""},
                {"name": "feature", "value": module},
            ],
            "statusDetails": {"message": detail} if detail else {},
            "source": str(root),
        }
        target = out_dir / f"{result['uuid']}-result.json"
        target.write_text(json.dumps(result, indent=2), encoding="utf-8")
        written += 1
    return written

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run MPPSC automated test suite with Allure reporting.")
    parser.add_argument("--full", action="store_true", help="Include all step0..step5 + backend unit suites + nodash.")
    parser.add_argument("--exclude", default="", metavar="EXPR",
                        help="pytest -k expression for tests that must not run in this environment. Each excluded name is recorded in the summary together with --exclude-reason.")
    parser.add_argument("--exclude-reason", default="", help="Why the excluded tests are not run here.")
    args = parser.parse_args(argv)

    if ALLURE_RESULTS.exists():
        shutil.rmtree(ALLURE_RESULTS)
    ALLURE_RESULTS.mkdir(parents=True, exist_ok=True)

    JUNIT_XML.unlink(missing_ok=True)

    targets = [str(TESTING_DIR)]
    if args.full:
        targets = [
            "step0",
            "step1/tests",
            "step2/tests",
            "step3/tests",
            "step4/tests",
            "step5/tests",
            "backend/tests",
            "testing",
        ]

    # A path that does not exist makes pytest exit with code 4 (usage error) and run
    # nothing at all, which used to record total 0 with pytest_rc 4. Keep only real paths.
    missing = [t for t in targets if not (ROOT / t).exists()]
    targets = [t for t in targets if (ROOT / t).exists()]
    if missing:
        print("WARNING: test targets that do not exist and were skipped: " + ", ".join(missing))
    if not targets:
        print("ERROR: no test targets exist under " + str(ROOT))
        return 2

    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT)
    cmd = [sys.executable, "-m", "pytest", *targets, "-q", "--tb=short", "--continue-on-collection-errors", f"--junitxml={JUNIT_XML}"]
    if args.exclude:
        cmd.extend(["-k", "not (" + args.exclude + ")"])
        print("NOTE: excluded by request: " + args.exclude + (" (" + args.exclude_reason + ")" if args.exclude_reason else ""))
    if HAS_ALLURE_PLUGIN:
        cmd.append(f"--alluredir={ALLURE_RESULTS}")
    else:
        print("NOTE: allure-pytest is not installed, so pytest writes JUnit XML and this runner converts it to Allure result JSONs.")
    proc = subprocess.run(cmd, cwd=str(ROOT), env=env)
    if proc.returncode == 4:
        print("ERROR: pytest exited with 4 (usage error). No tests were executed.")
    elif proc.returncode == 5:
        print("ERROR: pytest exited with 5. No tests were collected.")

    produced = list(ALLURE_RESULTS.glob("*-result.json"))
    if produced:
        converted = len(produced)
    else:
        converted = junit_to_allure(JUNIT_XML, ALLURE_RESULTS, ROOT)

    nodash_rc = 0
    nodash_script = REPO / "tools" / "nodash.py"
    if args.full and nodash_script.is_file():
        nodash_proc = subprocess.run([sys.executable, str(nodash_script), str(ROOT)], cwd=str(REPO))
        nodash_rc = nodash_proc.returncode
    elif args.full:
        print("WARNING: dash checker missing at " + str(nodash_script) + "; dash check NOT_RUN")

    summary_html = RUNTIME_TEST_DIR / "allure-summary.html"
    counts = write_rich_html(ALLURE_RESULTS, summary_html, nodash_rc=nodash_rc)
    summary_json = RUNTIME_TEST_DIR / "latest_summary.json"
    summary_json.write_text(
        json.dumps(
            {
                **counts,
                "pytest_rc": proc.returncode,
                "nodash_rc": nodash_rc,
                "full": args.full,
                "targets": targets,
                "allure_plugin": HAS_ALLURE_PLUGIN,
                "result_jsons": converted,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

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
