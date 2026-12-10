"""Story, acceptance criterion and test case scorer for Steps 0 to 5.

Runs the per step story acceptance test files with pytest, reads the JUnit XML,
maps every test back to its Acceptance Criterion through the STORY_INDEX table in
the test module, and writes an honest score to runtime/testing/stories-score.json.

The score is evidence about tests, not an acceptance decision. It never marks a
criterion PASSED unless its own test actually ran and passed.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "runtime" / "testing"
JUNIT = RUNTIME / "stories-junit.xml"
OUT_JSON = RUNTIME / "stories-score.json"
OUT_MD = RUNTIME / "stories-score.md"

STEPS = {
    0: {"doc": "testing/stories/STEP0-STORIES-AC-TESTS.md", "test": "step0/test_story_acceptance_s0.py", "label": "Step 0 Intake and Extraction"},
    1: {"doc": "testing/stories/STEP1-STORIES-AC-TESTS.md", "test": "step1/tests/test_story_acceptance_s1.py", "label": "Step 1 TOC and Skeleton"},
    2: {"doc": "testing/stories/STEP2-STORIES-AC-TESTS.md", "test": "step2/tests/test_story_acceptance_s2.py", "label": "Step 2 Passage Ledger"},
    3: {"doc": "testing/stories/STEP3-STORIES-AC-TESTS.md", "test": "step3/tests/test_story_acceptance_s3.py", "label": "Step 3 Teaching Blueprint"},
    4: {"doc": "testing/stories/STEP4-STORIES-AC-TESTS.md", "test": "step4/tests/test_story_acceptance_s4.py", "label": "Step 4 Assembly"},
    5: {"doc": "testing/stories/STEP5-STORIES-AC-TESTS.md", "test": "step5/tests/test_story_acceptance_s5.py", "label": "Step 5 Acceptance"},
}
THRESHOLD = 90.0
SEVERITY_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}


def read_index(module_path: Path) -> tuple[list[dict], str]:
    """Import one test module by path and return its STORY_INDEX plus an error string."""
    if not module_path.is_file():
        return [], "test module missing"
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(module_path.parent))
    spec = importlib.util.spec_from_file_location("story_index_" + module_path.stem, module_path)
    if spec is None or spec.loader is None:
        return [], "cannot build import spec"
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as exc:
        return [], "import failed: " + exc.__class__.__name__ + ": " + str(exc)
    index = getattr(module, "STORY_INDEX", None)
    if not isinstance(index, list):
        return [], "STORY_INDEX list not found"
    clean = [row for row in index if isinstance(row, dict) and row.get("ac") and row.get("test")]
    if len(clean) != len(index):
        return clean, str(len(index) - len(clean)) + " malformed STORY_INDEX rows ignored"
    return clean, ""


def parse_junit(path: Path) -> dict:
    out = {}
    if not path.is_file():
        return out
    try:
        tree = ET.parse(path)
    except Exception:
        return out
    for case in tree.iter("testcase"):
        name = (case.get("name") or "").strip()
        status = "passed"
        for child in case:
            tag = str(child.tag).lower()
            if tag in ("failure", "error"):
                status = "failed"
                break
            if tag == "skipped":
                status = "skipped"
                break
        out[name] = status
    return out


def run_tests(test_files: list) -> int:
    RUNTIME.mkdir(parents=True, exist_ok=True)
    JUNIT.unlink(missing_ok=True)
    rel = [str(p.relative_to(ROOT)) for p in test_files]
    cmd = [sys.executable, "-m", "pytest", *rel, "-q", "--tb=no", "--continue-on-collection-errors", "--junitxml=" + str(JUNIT)]
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT)
    print("running: " + " ".join(cmd))
    proc = subprocess.run(cmd, cwd=str(ROOT), env=env)
    return proc.returncode


def score_step(step: int, rows: list, statuses: dict, doc_path: Path) -> dict:
    doc_text = doc_path.read_text(encoding="utf-8", errors="replace") if doc_path.is_file() else ""
    doc_acs = sorted(set(re.findall(r"AC-S" + str(step) + r"-\d+", doc_text)))
    doc_tcs = sorted(set(re.findall(r"TC-S" + str(step) + r"-\d+", doc_text)))
    by_ac = {}
    for row in rows:
        ac = str(row.get("ac"))
        test = str(row.get("test"))
        severity = str(row.get("severity") or "MEDIUM").upper()
        entry = by_ac.setdefault(ac, {"tests": [], "severities": set()})
        entry["tests"].append({"test": test, "tc": row.get("tc"), "status": statuses.get(test, "not_collected")})
        entry["severities"].add(severity)

    ac_rows = []
    for ac in sorted(set(doc_acs) | set(by_ac)):
        entry = by_ac.get(ac, {"tests": [], "severities": {"MEDIUM"}})
        tests = entry["tests"]
        seen = [t["status"] for t in tests]
        if not tests:
            verdict = "NOT_RUN"
        elif any(s in ("failed", "not_collected") for s in seen):
            verdict = "FAIL"
        elif all(s == "skipped" for s in seen):
            verdict = "BLOCKED"
        elif all(s == "passed" for s in seen):
            verdict = "PASS"
        else:
            verdict = "PARTIAL"
        severity = min(entry["severities"], key=lambda s: SEVERITY_RANK.get(s, 2))
        ac_rows.append({"ac": ac, "verdict": verdict, "severity": severity, "tests": tests})

    passed = sum(1 for r in ac_rows if r["verdict"] == "PASS")
    failed = sum(1 for r in ac_rows if r["verdict"] in ("FAIL", "PARTIAL"))
    blocked = sum(1 for r in ac_rows if r["verdict"] == "BLOCKED")
    not_run = sum(1 for r in ac_rows if r["verdict"] == "NOT_RUN")
    total = len(ac_rows)
    open_critical = [r["ac"] for r in ac_rows if r["severity"] in ("CRITICAL", "HIGH") and r["verdict"] != "PASS"]
    strict = (100.0 * passed / total) if total else 0.0
    executed = passed + failed
    executable = (100.0 * passed / executed) if executed else 0.0
    return {
        "step": step,
        "label": STEPS[step]["label"],
        "doc": str(doc_path.relative_to(ROOT)) if doc_path.is_file() else None,
        "criteria_total": total,
        "criteria_passed": passed,
        "criteria_failed": failed,
        "criteria_blocked": blocked,
        "criteria_not_run": not_run,
        "test_cases_in_doc": len(doc_tcs),
        "score_strict_percent": round(strict, 2),
        "score_executable_percent": round(executable, 2),
        "open_critical_high": open_critical,
        "meets_90": bool(total and strict >= THRESHOLD and not open_critical),
        "criteria": ac_rows,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Score the Step 0 to Step 5 story, acceptance criterion and test case suite.")
    parser.add_argument("--step", type=int, default=None, help="Score one step only.")
    parser.add_argument("--no-run", action="store_true", help="Reuse the existing JUnit XML instead of running pytest.")
    args = parser.parse_args(argv)

    wanted = [args.step] if args.step is not None else sorted(STEPS)
    test_files = [ROOT / STEPS[s]["test"] for s in wanted if (ROOT / STEPS[s]["test"]).is_file()]
    pytest_rc = None
    if not args.no_run:
        if not test_files:
            print("ERROR: no story acceptance test files exist yet: " + ", ".join(STEPS[s]["test"] for s in wanted))
            return 2
        pytest_rc = run_tests(test_files)
    statuses = parse_junit(JUNIT)

    results = []
    for step in wanted:
        rows, err = read_index(ROOT / STEPS[step]["test"])
        scored = score_step(step, rows, statuses, ROOT / STEPS[step]["doc"])
        scored["index_error"] = err
        results.append(scored)

    overall_total = sum(r["criteria_total"] for r in results)
    overall_passed = sum(r["criteria_passed"] for r in results)
    payload = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "threshold_percent": THRESHOLD,
        "pytest_rc": pytest_rc,
        "junit": str(JUNIT.relative_to(ROOT)),
        "overall": {
            "criteria_total": overall_total,
            "criteria_passed": overall_passed,
            "score_percent": round(100.0 * overall_passed / overall_total, 2) if overall_total else 0.0,
        },
        "steps": results,
    }
    RUNTIME.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    lines = [
        "# Story and acceptance criterion score",
        "",
        "Generated: " + payload["generated_at"],
        "",
        "Strict score counts a criterion as met only when its own test ran and passed. BLOCKED and NOT_RUN are not passes.",
        "",
        "| Step | Criteria | PASS | FAIL | BLOCKED | NOT_RUN | Strict percent | Executable percent | Open CRITICAL or HIGH | Meets 90 percent |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- |",
    ]
    for r in results:
        lines.append(
            "| " + r["label"] + " | " + str(r["criteria_total"]) + " | " + str(r["criteria_passed"])
            + " | " + str(r["criteria_failed"]) + " | " + str(r["criteria_blocked"]) + " | " + str(r["criteria_not_run"])
            + " | " + str(r["score_strict_percent"]) + " | " + str(r["score_executable_percent"])
            + " | " + (", ".join(r["open_critical_high"]) or "none") + " | " + ("YES" if r["meets_90"] else "NO") + " |"
        )
    lines.append("")
    lines.append("Per criterion detail is in stories-score.json.")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")

    for r in results:
        print("[" + r["label"] + "] strict=" + str(r["score_strict_percent"]) + "% pass=" + str(r["criteria_passed"])
              + "/" + str(r["criteria_total"]) + " blocked=" + str(r["criteria_blocked"]) + " not_run=" + str(r["criteria_not_run"])
              + " open_critical_high=" + str(len(r["open_critical_high"])) + " meets90=" + str(r["meets_90"]))
        if r["index_error"]:
            print("  index note: " + r["index_error"])
    print("score json: " + str(OUT_JSON))
    print("score md: " + str(OUT_MD))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())