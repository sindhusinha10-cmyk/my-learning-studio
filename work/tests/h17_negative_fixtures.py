"""Negative fixtures for the H17 static suite.

A green suite proves nothing unless it can go red on a real defect. These fixtures
mutate a copy of the chapter in memory-only fashion (written to .cache/neg/), run the
suite against the mutant, and require the specific rule to FAIL.

Fixture 1 (R9 semantic): replace the Avantibai hedge with a hostile sentence that
asserts the opposite and denies any disagreement. A purely lexical checker passes this;
a checker anchored to the claim's subject and its actual hedge content must fail it.

Fixture 2 (R8 identity): rename one appendix code so a code is duplicated and another
is missing. Row totals stay identical, so a count-only checker passes; a set comparison
must fail it.

Usage: python work/tests/h17_negative_fixtures.py
Exit code 0 only when both mutants are detected.
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUITE = ROOT / "work/tests/h17_static_suite.py"
TARGET = ROOT / "work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html"
CLAIM_MAP = ROOT / "work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md"
OUT = ROOT / ".cache/neg"


def mutate(name, transform):
    OUT.mkdir(parents=True, exist_ok=True)
    text = TARGET.read_text(encoding="utf-8")
    mutant, changed = transform(text)
    if not changed:
        raise SystemExit("fixture %s did not change the text; anchor is stale" % name)
    path = OUT / ("%s.html" % name)
    path.write_text(mutant, encoding="utf-8", newline="")
    return path


def hostile_hedge(text):
    old = "Every account has her taking her own life rather than being taken alive"
    if old in text:
        rest = text.index(old)
        end = text.index(".", rest) + 1
        mutant = text[:rest] + "She died while fighting, and no source disagrees." + text[end:]
        return mutant, True
    return text, False


def duplicate_code(text):
    start = text.index('id="h17-source-status"')
    end = text.index("</section>", start)
    section = text[start:end]
    if "S4-27" in section:
        mutated = section.replace("<td>S4-27", "<td>S4-25", 1)
        return text[:start] + mutated + text[end:], True
    return text, False


def run(target):
    result = subprocess.run(
        [sys.executable, str(SUITE), "--target", str(target), "--claim-map", str(CLAIM_MAP)],
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stdout


def main():
    checks = [
        ("R9_semantic", hostile_hedge, "[FAIL] R9"),
        ("R8_identity", duplicate_code, "[FAIL] R8"),
    ]
    failures = 0
    print("negative fixtures against %s" % hashlib.sha256(TARGET.read_bytes()).hexdigest())
    for name, transform, expected in checks:
        target = mutate(name, transform)
        code, out = run(target)
        detected = code != 0 and any(line.startswith(expected) for line in out.splitlines())
        print("[%s] fixture %s: exit=%d, expected %s -> %s" % (
            "PASS" if detected else "FAIL", name, code, expected,
            "detected" if detected else "NOT detected"))
        if not detected:
            failures += 1
            for line in out.splitlines():
                if line.startswith("[FAIL]") or line.startswith("SUMMARY"):
                    print("    " + line[:200])
    print("SUMMARY: %d of %d fixtures correctly detected" % (len(checks) - failures, len(checks)))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
