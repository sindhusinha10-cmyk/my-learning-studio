#!/usr/bin/env python3
"""Minimal rejection test for tools/validate_static_topic.py.

This harness proves what the existing structural validator does and does not
reject. It does not modify the validator and it does not touch any frozen
artifact.

Four rejections are required by the engineering charter:
  1. a calculated page number
  2. a missing screen-reader twin
  3. a script tag
  4. an em dash

A fifth case is a control that must be accepted, so a validator that rejects
everything cannot pass this harness.

Run:
    python work/factory/subarchitect-engineering/validate-topic-test.py

Exit codes:
    0  every case behaved as required
    1  at least one case did not behave as required
    2  the harness could not run
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
REPO_ROOT = HERE.parents[2]
VALIDATOR = REPO_ROOT / "tools" / "validate_static_topic.py"

EM_DASH = chr(0x2014)


def build_cases(scratch: Path) -> list[tuple[str, int, Path, str]]:
    sys.path.insert(0, str(FIXTURES))
    import cases as case_module

    built: list[tuple[str, int, Path, str]] = []
    for case_id, expected, template, rationale in case_module.CASES:
        text = template.replace("{EM}", EM_DASH)
        path = scratch / f"{case_id}.html"
        path.write_text(text, encoding="utf-8", newline="\n")
        built.append((case_id, expected, path, rationale))
    return built


def run_case(html: Path, packet: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(VALIDATOR), str(html), "--packet", str(packet)],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--keep",
        action="store_true",
        help="keep the generated scratch fixtures for inspection",
    )
    args = parser.parse_args()

    if not VALIDATOR.is_file():
        print(f"HARNESS_ERROR validator not found: {VALIDATOR}")
        return 2
    packet = FIXTURES / "packet.yaml"
    if not packet.is_file():
        print(f"HARNESS_ERROR packet fixture not found: {packet}")
        return 2

    scratch = Path(tempfile.mkdtemp(prefix=".scratch-cases-", dir=str(HERE)))
    results: list[tuple[str, int, int, bool, str, str]] = []
    try:
        for case_id, expected, path, rationale in build_cases(scratch):
            code, output = run_case(path, packet)
            passed = code == expected
            results.append((case_id, expected, code, passed, rationale, output))
    finally:
        if not args.keep:
            shutil.rmtree(scratch, ignore_errors=True)

    width = max(len(r[0]) for r in results)
    print("VALIDATOR_REJECTION_TEST")
    print(f"validator: {VALIDATOR.relative_to(REPO_ROOT).as_posix()}")
    print(f"packet:    {packet.relative_to(REPO_ROOT).as_posix()}")
    print("")
    print(f"{'case'.ljust(width)}  expect  actual  verdict")
    for case_id, expected, actual, passed, _rationale, _output in results:
        verdict = "OK" if passed else "MISMATCH"
        print(f"{case_id.ljust(width)}  {expected:6d}  {actual:6d}  {verdict}")

    print("")
    failures = [r for r in results if not r[3]]
    if failures:
        for case_id, expected, actual, _passed, rationale, output in failures:
            print(f"--- {case_id}: expected exit {expected}, got {actual}")
            print(f"    required behaviour: {rationale}")
            first = output.splitlines()[0] if output else "(no output)"
            print(f"    validator first line: {first}")
        print("")
        print(f"REJECTION_TEST_RESULT: FAIL ({len(failures)} of {len(results)} cases)")
        print(
            "LIMITS harness checks exit codes only; it does not test facts, teaching, "
            "screen reader, print rendering or release acceptance"
        )
        return 1

    print(f"REJECTION_TEST_RESULT: PASS ({len(results)} of {len(results)} cases)")
    print(
        "LIMITS harness checks exit codes only; it does not test facts, teaching, "
        "screen reader, print rendering or release acceptance"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
