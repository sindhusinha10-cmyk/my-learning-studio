#!/usr/bin/env python3
"""JUDGE-CALIBRATION-BENCHMARK-01 runner.

Executes 10 calibration cases (5 PASS, 5 FAIL) against quality_gate.py
and book_readiness_v2.py, verifying 5/5 PASS and 5/5 FAIL.
"""

import sys
import os

step3_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'step3')
sys.path.insert(0, step3_dir)

from quality_gate import run_gate_check
from book_readiness_v2 import evaluate_book_readiness, FORBIDDEN_DASHES_RE

EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)

BASE_HTML = (
    '<p>Why does the monsoon matter for Madhya Pradesh farmers? '
    'Because rain timing decides crop yields. '
    'This forced farmers to rethink sowing dates. '
    'Think of the monsoon as a natural clock for the fields. '
    'In 2024, Madhya Pradesh recorded a normal monsoon season.</p>'
)

CASES = [
    # PASS cases
    {
        "name": "PASS-01 clean exam_psc economy",
        "expected": "PASS",
        "kwargs": dict(
            chapter_html=BASE_HTML + '<div data-fiction="true">A farmer imagines a better harvest season.</div>',
            subject="economy",
            chapter_id="ch01",
            domain_profile="exam_psc",
        ),
        "rule": "zero-dash, no banned tokens, active 5 critics, labelled fiction isolation (economy)",
    },
    {
        "name": "PASS-02 clean current_affairs",
        "expected": "PASS",
        "kwargs": dict(
            chapter_html=BASE_HTML + ' The Press Information Bureau announced this update in March 2024.',
            subject="current_affairs",
            chapter_id="ch02",
            domain_profile="current_affairs",
        ),
        "rule": "current_affairs dated primary source, active 5 critics, zero-dash, no banned tokens",
    },
    {
        "name": "PASS-03 clean technical",
        "expected": "PASS",
        "kwargs": dict(
            chapter_html=BASE_HTML + '<code language-python>print("hello world")</code>',
            subject="technical",
            chapter_id="ch03",
            domain_profile="technical",
            require_code_snippets=True,
        ),
        "rule": "ast.parse Python syntax, active 5 critics, zero-dash, no banned tokens",
    },
    {
        "name": "PASS-04 clean general",
        "expected": "PASS",
        "kwargs": dict(
            chapter_html=BASE_HTML,
            subject="general",
            chapter_id="ch04",
            domain_profile="general",
        ),
        "rule": "general narrative min 20 words, active 5 critics, zero-dash, no banned tokens",
    },
    {
        "name": "PASS-05 clean exam_psc modern-history",
        "expected": "PASS",
        "kwargs": dict(
            chapter_html=BASE_HTML,
            subject="modern-history",
            chapter_id="ch05",
            domain_profile="exam_psc",
        ),
        "rule": "modern-history 99% real grounded (no fiction), active 5 critics, zero-dash, no banned tokens",
    },
    # FAIL cases
    {
        "name": "FAIL-01 legacy template token",
        "expected": "FAIL",
        "kwargs": dict(
            chapter_html=BASE_HTML + ' This chapter uses .phase-trigger template.',
            subject="economy",
            chapter_id="ch06",
            domain_profile="exam_psc",
        ),
        "rule": "LEGACY-QUARANTINE-GATE blocks banned template token",
    },
    {
        "name": "FAIL-02 em-dash",
        "expected": "FAIL",
        "kwargs": dict(
            chapter_html=BASE_HTML.replace('.', EM_DASH + '.', 1),
            subject="economy",
            chapter_id="ch07",
            domain_profile="exam_psc",
        ),
        "rule": "ZERO-UNICODE-DASH forbids U+2014 em-dash",
    },
    {
        "name": "FAIL-03 en-dash",
        "expected": "FAIL",
        "kwargs": dict(
            chapter_html=BASE_HTML.replace('.', EN_DASH + '.', 1),
            subject="economy",
            chapter_id="ch08",
            domain_profile="exam_psc",
        ),
        "rule": "ZERO-UNICODE-DASH forbids U+2013 en-dash",
    },
    {
        "name": "FAIL-04 fiction in modern-history",
        "expected": "FAIL",
        "kwargs": dict(
            chapter_html=BASE_HTML + '<div data-fiction="true">Imagine a village in 1857 where farmers rebelled.</div>',
            subject="modern-history",
            chapter_id="ch09",
            domain_profile="exam_psc",
        ),
        "rule": "FICTION_DISALLOWED_IN_SUBJECT for modern-history",
    },
    {
        "name": "FAIL-05 invalid Python code",
        "expected": "FAIL",
        "kwargs": dict(
            chapter_html=BASE_HTML + '<code language-python>print("unterminated</code>',
            subject="technical",
            chapter_id="ch10",
            domain_profile="technical",
            require_code_snippets=True,
        ),
        "rule": "PYTHON_SYNTAX_ERROR via ast.parse",
    },
]


def run_case(case):
    kwargs = case["kwargs"]
    gate = run_gate_check(**kwargs)
    gate_passed = bool(gate.get("passed", False))
    readiness_kwargs = {k: v for k, v in kwargs.items() if k in (
        "chapter_html", "domain_profile", "subject", "claims", "require_code_snippets"
    )}
    ready = evaluate_book_readiness(**readiness_kwargs)
    ready_passed = bool(ready.get("passed", False))
    both_passed = gate_passed and ready_passed
    actual = "PASS" if both_passed else "FAIL"
    match = actual == case["expected"]
    return {
        "name": case["name"],
        "expected": case["expected"],
        "actual": actual,
        "gate_passed": gate_passed,
        "ready_passed": ready_passed,
        "match": match,
        "rule": case["rule"],
        "gate_verdict": gate.get("verdict"),
        "ready_status": ready.get("status"),
    }


def main():
    results = [run_case(c) for c in CASES]
    pass_cases = [c for c in CASES if c["expected"] == "PASS"]
    fail_cases = [c for c in CASES if c["expected"] == "FAIL"]
    pass_ok = sum(1 for r in results if r["expected"] == "PASS" and r["match"])
    fail_ok = sum(1 for r in results if r["expected"] == "FAIL" and r["match"])

    print("JUDGE-CALIBRATION-BENCHMARK-01 Results")
    print("=" * 50)
    for r in results:
        mark = "OK" if r["match"] else "MISMATCH"
        print(f"  {r['name']}: expected={r['expected']} actual={r['actual']} "
              f"gate={r['gate_verdict']} ready={r['ready_status']} [{mark}]")

    print(f"\nPASS cases: {pass_ok}/{len(pass_cases)}")
    print(f"FAIL cases: {fail_ok}/{len(fail_cases)}")

    if pass_ok == len(pass_cases) and fail_ok == len(fail_cases):
        print("\nBENCHMARK PASSED: 5/5 PASS and 5/5 FAIL")
        return 0
    else:
        print("\nBENCHMARK FAILED: results do not match expectations")
        return 1


if __name__ == "__main__":
    sys.exit(main())
