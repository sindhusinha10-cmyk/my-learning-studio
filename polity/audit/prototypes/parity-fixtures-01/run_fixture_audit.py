#!/usr/bin/env python3
"""Run the clean and drifted Option B parity fixtures end to end."""

import filecmp
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAIRS = [
    ("office.tsv", "30a-office-cards.html"),
    ("articles.tsv", "30b-article-index.html"),
    ("amendments.tsv", "30c-amendments-register.html"),
    ("doctrines.tsv", "30d-doctrines-index.html"),
]

EXPECTED_DRIFT_CODES = {
    "office.tsv": {
        "FIELD_MISMATCH",
        "DUPLICATE_GENERATED_ROW",
        "EXCLUDED_ROW_GENERATED",
        "ORPHAN_GENERATED_ROW",
        "MISSING_SOURCE_ID",
        "MISSING_GENERATED_ROW",
        "UNRESOLVED_STATION",
    },
    "articles.tsv": {"FIELD_MISMATCH", "MISSING_FIELD"},
    "amendments.tsv": {"FIELD_MISMATCH"},
    "doctrines.tsv": {"FIELD_MISMATCH"},
}


def run(command):
    return subprocess.run(
        command,
        cwd=HERE,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def check_pair(register_name, generated_name, tree_name):
    return run(
        [
            sys.executable,
            "check_parity_prototype.py",
            "--register",
            os.path.join("registers", register_name),
            "--generated",
            os.path.join("generated", tree_name, generated_name),
            "--book-src",
            "book-src",
            "--generator",
            "fixture_generator.py",
        ]
    )


def main():
    failures = []

    with tempfile.TemporaryDirectory(prefix="parity-fixture-") as temporary:
        generated = run(
            [
                sys.executable,
                "fixture_generator.py",
                "--registers",
                "registers",
                "--out",
                temporary,
            ]
        )
        print(generated.stdout, end="")
        if generated.returncode != 0:
            failures.append("fixture generator did not exit 0")
        else:
            for _register_name, generated_name in PAIRS:
                expected = os.path.join(HERE, "generated", "clean", generated_name)
                actual = os.path.join(temporary, generated_name)
                if not filecmp.cmp(expected, actual, shallow=False):
                    failures.append(
                        f"committed clean fixture differs from generator output: {generated_name}"
                    )
            if not failures:
                print("clean generation: committed files match fresh generator output")

    for register_name, generated_name in PAIRS:
        clean = check_pair(register_name, generated_name, "clean")
        print(clean.stdout, end="")
        if clean.returncode != 0:
            failures.append(f"clean fixture did not pass: {register_name}")
        for marker in ("register_sha256=", "generated_sha256=", "generator_sha256="):
            if marker not in clean.stdout:
                failures.append(f"clean report lacks {marker}: {register_name}")

    for register_name, generated_name in PAIRS:
        drifted = check_pair(register_name, generated_name, "drifted")
        print(drifted.stdout, end="")
        if drifted.returncode != 1:
            failures.append(f"drifted fixture did not exit 1: {register_name}")
        for code in sorted(EXPECTED_DRIFT_CODES[register_name]):
            if f"[{code}]" not in drifted.stdout:
                failures.append(
                    f"drifted fixture did not report {code}: {register_name}"
                )

    if failures:
        for failure in failures:
            print(f"FIXTURE AUDIT FAILURE: {failure}")
        print(f"run_fixture_audit.py: {len(failures)} failure(s), exit 1")
        return 1
    print("run_fixture_audit.py: clean pass and drifted failures proved, exit 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
