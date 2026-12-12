"""
Merge pytest Allure result files into one summary JSON.

Walks testing/allure-results recursively (allure-pytest writes one
*-result.json per test), maps statuses to passed / failed / skipped, and
writes testing/allure_summary.json with:

    {"totals": {"passed", "failed", "skipped", "total", "generated_at"},
     "tests": [{"title", "status", "user_story", "suite"}]}

The user story comes from the Allure labels (story / feature / tag) when a
test sets one, otherwise it is null. Run after pytest with --alluredir:

  py testing/playwright/make_allure_summary.py \
      --results testing/allure-results \
      --out testing/allure_summary.json
"""

import argparse
import json
import os
from datetime import datetime, timezone


def _label(labels, name):
    for label in labels or []:
        if label.get("name") == name:
            return label.get("value")
    return None


def _classify(status):
    if status == "passed":
        return "passed"
    if status == "skipped":
        return "skipped"
    # failed, broken, unknown count as failures.
    return "failed"


def collect(results_dir):
    tests = []
    for root, _dirs, files in os.walk(results_dir):
        for name in sorted(files):
            if not name.endswith("-result.json"):
                continue
            path = os.path.join(root, name)
            try:
                with open(path, encoding="utf-8") as fh:
                    data = json.load(fh)
            except (OSError, ValueError):
                continue
            labels = data.get("labels") or []
            tests.append(
                {
                    "title": data.get("name") or name,
                    "full_name": data.get("fullName") or "",
                    "status": _classify(data.get("status")),
                    "raw_status": data.get("status"),
                    "user_story": _label(labels, "story")
                    or _label(labels, "feature")
                    or _label(labels, "tag"),
                    "suite": _label(labels, "suite") or _label(labels, "parentSuite") or "",
                    "source": os.path.relpath(path, results_dir).replace(os.sep, "/"),
                }
            )
    return tests


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", default="testing/allure-results")
    parser.add_argument("--out", default="testing/allure_summary.json")
    args = parser.parse_args()

    tests = collect(args.results)
    totals = {"passed": 0, "failed": 0, "skipped": 0, "total": len(tests)}
    for test in tests:
        totals[test["status"]] += 1
    totals["generated_at"] = datetime.now(timezone.utc).isoformat()

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump({"totals": totals, "tests": tests}, fh, indent=2)
    print(
        "allure summary: {passed} passed, {failed} failed, {skipped} skipped, "
        "{total} total -> {out}".format(out=args.out, **totals)
    )


if __name__ == "__main__":
    main()
