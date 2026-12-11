import json
import re
from pathlib import Path

NOV_ROOT = Path(__file__).resolve().parents[2]
SERVER_PY = NOV_ROOT / "step0" / "server.py"
FRONTEND_DIR = NOV_ROOT / "frontend" / "src" / "studio_v2"
REPORT_PATH = Path(__file__).resolve().parent / "route_parity_report.json"

DOCUMENTED_GAPS = {
    "/api/artifact",
    "/api/book-pdf",
    "/api/existing-md",
    "/api/pipeline/reports",
    "/api/state",
    "/api/step0/book-index",
    "/api/step0/current-index",
    "/api/step0/latest-reports",
    "/api/step0/linked-materials",
    "/api/step0/reconcile-leases",
    "/api/step0/subject",
    "/api/step1/acceptance-status",
    "/api/step1/consolidated",
    "/api/step1/dirty-units",
    "/api/step1/export/file",
    "/api/step1/gap-notification",
    "/api/step1/prepared-toc",
    "/api/step1/state",
    "/api/step2/conflicts",
    "/api/step2/file",
    "/api/step2/html",
    "/api/step2/model-options",
    "/api/step2/node",
    "/api/step2/omissions",
    "/api/step2/proposals",
    "/api/step2/state",
    "/api/step2/tree",
    "/api/step3/chapter",
    "/api/step3/revise",
    "/api/step3/state",
    "/api/step4/book",
    "/api/step4/image-prompts",
    "/api/step4/pdf",
    "/api/step4/state",
    "/api/step4/visual-options",
    "/api/step5/signoff-manifest",
    "/api/step5/state",
    "/api/ai-review/models",
    "/api/ai/status",
    "/api/amend-subject",
    "/api/assemble",
    "/api/batch-start",
    "/api/cancel",
    "/api/catalog",
    "/api/check-images",
    "/api/converter/status",
    "/api/convert-text-only",
    "/api/current-index/rebuild",
    "/api/generate",
    "/api/ide/targets",
    "/api/ingest",
    "/api/link-material",
    "/api/logs/recent",
    "/api/model-options",
    "/api/note",
    "/api/onboard",
    "/api/pipeline/gates",
    "/api/pipeline/latest",
    "/api/pipeline/state",
    "/api/pipeline/status",
    "/api/pipeline/subject-status",
    "/api/proposals",
    "/api/queue-size",
    "/api/reconcile-leases",
    "/api/reports",
    "/api/reports/get",
    "/api/reports/html",
    "/api/scan",
    "/api/settings",
    "/api/start",
    "/api/subjects",
    "/api/subjects/onboard",
    "/api/system/frontend-freshness",
    "/api/teach",
    "/api/test-books",
    "/api/tools",
    "/api/validate-books",
    "/allure-summary.html",
    "/api/testing/allure-summary",
    "/api/tests/report",
    "/api/tree",
    "/api/vault/init",
    "/api/vault/lock",
    "/api/vault/unlock",
    "/api/visual-options",
}

def _read_server_routes():
    text = SERVER_PY.read_text(encoding="utf-8")
    routes = set()
    for m in re.finditer(r"url\.path\s*==\s*['\"](/[^'\"]+)['\"]", text):
        routes.add(m.group(1))
    for m in re.finditer(r"post_url\.path\s*==\s*['\"](/[^'\"]+)['\"]", text):
        routes.add(m.group(1))
    for m in re.finditer(r"url\.path\s*in\s*\(([^)]*)\)", text):
        inner = m.group(1)
        for sub in re.finditer(r"['\"](/[^'\"]+)['\"]", inner):
            routes.add(sub.group(1))
    for m in re.finditer(r"url\.path\.startswith\(\s*['\"](/[^'\"]+)['\"]", text):
        routes.add(m.group(1))
    routes = {r for r in routes if not r.endswith("/")}
    return sorted(routes)

def _read_ui_calls():
    calls = set()
    for jsx in FRONTEND_DIR.glob("*.jsx"):
        text = jsx.read_text(encoding="utf-8")
        for m in re.finditer(r"api\.(get|post)\(\s*['\"]([^'\"]+)['\"]", text):
            path = m.group(2).split("?")[0]
            calls.add(path)
    return calls

def test_api_ui_route_parity():
    routes = _read_server_routes()
    ui_calls = _read_ui_calls()
    results = []
    uncovered = []
    for route in routes:
        covered = any(ui == route or ui.startswith(route + "/") or route.startswith(ui + "/") for ui in ui_calls)
        results.append({
            "route": route,
            "covered": covered,
            "documented_gap": route in DOCUMENTED_GAPS,
        })
        if not covered and route not in DOCUMENTED_GAPS:
            uncovered.append(route)
    report = {
        "api_routes_total": len(routes),
        "covered": sum(1 for r in results if r["covered"]),
        "documented_gaps": sum(1 for r in results if r["documented_gap"]),
        "uncovered_undocumented": uncovered,
        "routes": results,
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    assert not uncovered, "API routes without UI coverage and not documented as gaps: " + ", ".join(uncovered)
