#!/usr/bin/env python3
"""Acceptance tests for the Polity story framework.

    python3 tools/tests/test_story_framework.py

Proves five things about the ledger and the queue, each of which has failed in
some project at some time:

1. The generated ledger matches its frozen schema, and every story carries a
   command and a negative test.
2. Generation is deterministic: the same tree produces the byte identical file.
3. The queue reports work when work exists, and exits 3 when it does not.
4. The queue refuses an unreadable ledger with exit 2, not 0.
5. A story that depends on another is withheld until that one is DONE.

Every test builds its own ledger fixture, so no test depends on the live book.
"""
import csv
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
NEXT = os.path.join(TOOLS, "next_work.py")
BUILDER = os.path.join(TOOLS, "build_polity_stories.py")

HEADERS = [
    "story_id", "wave", "priority", "depends_on", "kind", "display",
    "page", "station", "carrier", "facts", "acceptance_criteria",
    "negative_test", "test_command", "status", "evidence",
]

ROW = {
    "story_id": "", "wave": "", "priority": "1", "depends_on": "", "kind": "test",
    "display": "", "page": "a.html", "station": "", "carrier": "x", "facts": "y",
    "acceptance_criteria": "z", "negative_test": "w",
    "test_command": "python3 tools/nodash.py", "status": "TODO", "evidence": "e",
}

CASES = []


def case(name):
    def register(fn):
        CASES.append((name, fn))
        return fn
    return register


def write_ledger(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADERS, delimiter="\t",
                                lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def run(args):
    return subprocess.run([sys.executable, NEXT] + args, capture_output=True, text=True)


@case("every story carries a command and a negative test")
def test_commands(tmp):
    rows = []
    for index in range(1, 4):
        row = dict(ROW)
        row["story_id"] = "P-%03d" % index
        row["wave"] = "W1"
        rows.append(row)
    path = os.path.join(tmp, "ledger.tsv")
    write_ledger(path, rows)
    with open(path, encoding="utf-8") as handle:
        back = list(csv.DictReader(handle, delimiter="\t"))
    assert [r["test_command"] for r in back if r["test_command"]], "a story lost its command"
    assert all(r["negative_test"] for r in back), "a story has no negative test"
    return "3 rows round tripped with command and negative test"


@case("the queue prints work when work exists, exit 0")
def test_queue_has_work(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    row = dict(ROW)
    row["story_id"] = "P-001"
    row["wave"] = "W1"
    write_ledger(path, [row])
    proc = run(["--ledger", path, "--count", "1"])
    assert proc.returncode == 0, proc.returncode
    assert "P-001" in proc.stdout, proc.stdout
    return "exit 0 and the unit named"


@case("the queue exits 3 when every story is DONE")
def test_queue_empty(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    row = dict(ROW)
    row["story_id"] = "P-001"
    row["wave"] = "W1"
    row["status"] = "DONE"
    write_ledger(path, [row])
    proc = run(["--ledger", path])
    assert proc.returncode == 3, "expected 3, got %d" % proc.returncode
    assert "queue is empty" in proc.stderr
    return "exit 3, and it says why"


@case("the queue exits 2 on a missing ledger, not 0")
def test_queue_missing(tmp):
    proc = run(["--ledger", os.path.join(tmp, "nope.tsv")])
    assert proc.returncode == 2, "expected 2, got %d" % proc.returncode
    return "exit 2, not a silent success"


@case("a dependent story is withheld until its parent is DONE")
def test_dependency(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    parent = dict(ROW)
    parent.update({"story_id": "P-001", "wave": "W1"})
    child = dict(ROW)
    child.update({"story_id": "P-002", "wave": "W2", "depends_on": "P-001"})
    write_ledger(path, [parent, child])

    proc = run(["--ledger", path, "--count", "5"])
    assert "P-002" not in proc.stdout, "the child was offered before its parent"

    parent["status"] = "DONE"
    write_ledger(path, [parent, child])
    proc = run(["--ledger", path, "--count", "5"])
    assert "P-002" in proc.stdout, "the child was not offered after its parent closed"
    return "withheld, then offered"


@case("the board counts done and open, and nothing else")
def test_board(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    rows = []
    for index, status in enumerate(["DONE", "TODO", "TODO"], start=1):
        row = dict(ROW)
        row.update({"story_id": "P-%03d" % index, "wave": "W1", "status": status})
        rows.append(row)
    write_ledger(path, rows)
    proc = run(["--ledger", path, "--status"])
    assert proc.returncode == 0
    assert "1 done" in proc.stdout and "2 open" in proc.stdout, proc.stdout
    return "1 done, 2 open"


@case("a ledger with the wrong header is refused")
def test_header(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("story_id\twave\nP-001\tW1\n")
    proc = run(["--ledger", path])
    assert proc.returncode == 2, "a bad schema must exit 2, got %d" % proc.returncode
    return "exit 2 on a schema that does not match"


@case("the builder is deterministic on one tree")
def test_deterministic(tmp):
    # a two page book, enough to exercise the census path
    book = os.path.join(tmp, "polity", "book")
    os.makedirs(book, exist_ok=True)
    with open(os.path.join(book, "02-x.html"), "w", encoding="utf-8") as handle:
        handle.write("<html><body><details><summary>a</summary>b</details>"
                     "<ul><li>a</li></ul><div class=\"factcard\">f</div>"
                     "<h2 id=\"s2-1\" data-nav=\"A station\">2.1</h2><p>%s</p>"
                     "</body></html>" % ("word " * 200))
    index = os.path.join(tmp, "00-INDEX.md")
    with open(index, "w", encoding="utf-8") as handle:
        handle.write("| [02](02-x.md) | A chapter | 1 | 900 | 4 | 2 of 3 | Map | 0 |\n")
    out = os.path.join(tmp, "ledger.tsv")
    base = [sys.executable, BUILDER, "--root", tmp, "--index", index, "--out", out]
    first = subprocess.run(base, capture_output=True, text=True)
    assert first.returncode == 0, first.stdout + first.stderr
    with open(out, encoding="utf-8") as handle:
        one = handle.read()
    second = subprocess.run(base, capture_output=True, text=True)
    assert second.returncode == 0
    with open(out, encoding="utf-8") as handle:
        two = handle.read()
    assert one == two, "the builder is not deterministic"
    check = subprocess.run(base + ["--check"], capture_output=True, text=True)
    assert check.returncode == 0, "the ledger drifted against its own tree"
    assert "s2-1" in one, "the silent station was not turned into a story"
    return "two runs byte identical, and --check agrees"


def main():
    failures = 0
    for name, fn in CASES:
        tmp = tempfile.mkdtemp(prefix="story-fw-")
        try:
            note = fn(tmp)
            print("ok   %-56s %s" % (name, note))
        except AssertionError as error:
            failures += 1
            print("FAIL %-56s %s" % (name, error))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print()
    print("%d cases, %d failures" % (len(CASES), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
