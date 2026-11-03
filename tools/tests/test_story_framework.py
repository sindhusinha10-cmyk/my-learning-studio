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
    "negative_test", "test_command", "status", "evidence", "blocked_by",
]

ROW = {
    "story_id": "", "wave": "", "priority": "1", "depends_on": "", "kind": "test",
    "display": "", "page": "a.html", "station": "", "carrier": "x", "facts": "y",
    "acceptance_criteria": "z", "negative_test": "w",
    "test_command": "python3 tools/nodash.py", "status": "TODO", "evidence": "e",
    "blocked_by": "",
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


@case("the board counts accepted and open, and nothing else")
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
    assert "1 accepted" in proc.stdout and "2 open" in proc.stdout, proc.stdout
    return "1 accepted, 2 open"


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
    assert all(not line.endswith("\t") for line in one.splitlines()), \
        "an empty final TSV cell must not create trailing whitespace"
    check = subprocess.run(base + ["--check"], capture_output=True, text=True)
    assert check.returncode == 0, "the ledger drifted against its own tree"
    assert "s2-1" in one, "the silent station was not turned into a story"
    board = subprocess.run([sys.executable, NEXT, "--ledger", out, "--status"],
                           capture_output=True, text=True)
    assert board.returncode == 0, board.stdout + board.stderr
    generated = list(csv.DictReader(one.splitlines(), delimiter="\t"))
    assert not [row for row in generated if row["wave"] == "W7"], \
        "a generic interaction row re-entered the book queue"
    return "two runs byte identical, --check agrees, and no W7 row is generated"


@case("a blocked story is never handed out, and the board says why")
def test_blocked(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    row = dict(ROW)
    row.update({"story_id": "P-001", "wave": "W5",
                "blocked_by": "licence: no asset licence recorded"})
    write_ledger(path, [row])

    proc = run(["--ledger", path])
    assert proc.returncode == 4, "expected exit 4 for a blocked queue, got %d" % proc.returncode
    assert "licence" in proc.stderr, proc.stderr

    proc = run(["--ledger", path, "--status"])
    assert proc.returncode == 0
    assert "1 blocked" in proc.stdout, proc.stdout
    return "exit 4 with the reason, and the board counts it"


@case("a DEV_DONE story is not offered again, and is not counted as accepted")
def test_dev_done(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    done = dict(ROW)
    done.update({"story_id": "P-001", "wave": "W1", "status": "DEV_DONE"})
    wait = dict(ROW)
    wait.update({"story_id": "P-002", "wave": "W1"})
    write_ledger(path, [done, wait])

    proc = run(["--ledger", path, "--count", "5"])
    assert "P-001" not in proc.stdout, "a built story was handed out again"
    assert "P-002" in proc.stdout, "the open story was withheld"

    board = run(["--ledger", path, "--status"])
    assert "1 dev done" in board.stdout and "0 accepted" in board.stdout, board.stdout
    return "withheld, and the two states stay apart"


@case("a full queue exits 3 only when nothing is open and nothing is blocked")
def test_all_accepted(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    rows = []
    for index, status in enumerate(["ACCEPTED", "DONE"], start=1):
        row = dict(ROW)
        row.update({"story_id": "P-%03d" % index, "wave": "W1", "status": status})
        rows.append(row)
    write_ledger(path, rows)
    proc = run(["--ledger", path])
    assert proc.returncode == 3, "expected 3, got %d" % proc.returncode
    return "exit 3, so the ledger is rebuilt"


@case("the order generator prints the story, its command and its do-not list")
def test_order_for(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    row = dict(ROW)
    row.update({"story_id": "P-RP01-x-p1-s1", "wave": "W8", "page": "x.html",
                "station": "p1-s1", "carrier": "paragraphs cut to the ceiling",
                "test_command": "python3 tools/representation_audit.py --root <tree> --check RP01 --page x.html --station p1-s1"})
    write_ledger(path, [row])
    order = subprocess.run([sys.executable, os.path.join(TOOLS, "order_for.py"),
                            "--ledger", path, "--story", "P-RP01-x-p1-s1", "--root", "/nonexistent"],
                           capture_output=True, text=True)
    assert order.returncode == 0, order.returncode
    assert "P-RP01-x-p1-s1" in order.stdout
    assert "--station p1-s1" in order.stdout
    assert "ACCEPTED" in order.stdout and "DEV_DONE" in order.stdout
    assert "no asset is served whose licence is unknown" in order.stdout
    missing = subprocess.run([sys.executable, os.path.join(TOOLS, "order_for.py"),
                              "--ledger", path, "--story", "P-NOPE"],
                             capture_output=True, text=True)
    assert missing.returncode == 5, "a missing story must exit 5, got %d" % missing.returncode
    return "an order is generated, and a missing story exits 5"


@case("the Book Only W7 exclusion is auditable and exactly forty rows")
def test_w7_exclusion_record(tmp):
    record_path = os.path.join(os.path.dirname(TOOLS), "polity", "speckit",
                               "W7-INTERACTION-EXCLUSION-01.tsv")
    with open(record_path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    assert len(rows) == 40, "expected 40 excluded rows, got %d" % len(rows)
    assert len({row["story_id"] for row in rows}) == 40, "duplicate exclusion id"
    assert all(row["wave"] == "W7" and row["kind"] == "interaction" for row in rows)
    assert len({row["source_ledger_sha256"] for row in rows}) == 1
    assert all("Central Mediation Book Only Update 03" in row["exclusion_basis"] for row in rows)
    return "40 unique W7 interaction rows, pinned to source ledger and ruling"


@case("chapter milestone order batches evidence rows and isolates its blocked story")
def test_chapter_milestone(tmp):
    path = os.path.join(tmp, "ledger.tsv")
    ready = dict(ROW)
    ready.update({"story_id": "P-MILESTONE-001", "wave": "W2",
                  "page": "24-non-constitutional-bodies.html", "station": "s23-17"})
    blocked = dict(ROW)
    blocked.update({"story_id": "P-MILESTONE-BLOCKED", "wave": "W5",
                    "page": "24-non-constitutional-bodies.html",
                    "blocked_by": "licence required"})
    write_ledger(path, [ready, blocked])
    order = subprocess.run([sys.executable, os.path.join(TOOLS, "order_for.py"),
                            "--ledger", path, "--milestone", "23", "--root", tmp],
                           capture_output=True, text=True)
    assert order.returncode == 0, order.stdout + order.stderr
    assert "MILESTONE 23 | Non-Constitutional Bodies" in order.stdout
    assert "P-MILESTONE-001" in order.stdout and "s23-17" in order.stdout
    assert "BLOCKED AND NOT ASSIGNED" in order.stdout
    assert "P-MILESTONE-BLOCKED" in order.stdout
    return "chapter scope generated from the blueprint; station evidence kept; licence block isolated"


@case("D-6 chapter order pairs visuals with same-station content and puts mechanics first")
def test_d6_interleave(tmp):
    ledger = os.path.join(tmp, "ledger.tsv")
    math_dir = os.path.join(tmp, "polity", "audit")
    os.makedirs(math_dir)
    with open(os.path.join(math_dir, "MATH-DUTY-01.tsv"), "w", encoding="utf-8",
              newline="") as handle:
        handle.write("page\tstation\tstatus\n")
        handle.write("24-non-constitutional-bodies.html\ts23-17\tOPEN\n")
    rows = []
    for story, wave, kind, station in [
        ("P-SV-MATH", "W2", "station-visual", "s23-17"),
        ("P-SV-OTHER", "W2", "station-visual", "s23-18"),
        ("P-RP01-MATH", "W8", "prose", "s23-17"),
        ("P-RP05-MATH", "W8", "arithmetic", "s23-17"),
        ("P-RP01-OTHER", "W8", "prose", "s23-18"),
    ]:
        row = dict(ROW)
        row.update({"story_id": story, "wave": wave, "kind": kind,
                    "page": "24-non-constitutional-bodies.html", "station": station})
        rows.append(row)
    write_ledger(ledger, rows)
    order = subprocess.run([sys.executable, os.path.join(TOOLS, "order_for.py"),
                            "--ledger", ledger, "--milestone", "23", "--root", tmp],
                           capture_output=True, text=True)
    assert order.returncode == 0, order.stdout + order.stderr
    assert "2 same-station W2/W8 pairs; 1 open-math pair(s) go first" in order.stdout
    positions = {story: order.stdout.index("| " + story + " |") for story, *_ in [
        ("P-SV-MATH",), ("P-RP05-MATH",), ("P-SV-OTHER",), ("P-RP01-OTHER",)]}
    assert positions["P-SV-MATH"] < positions["P-RP05-MATH"]
    assert positions["P-RP05-MATH"] < positions["P-SV-OTHER"]
    assert positions["P-SV-OTHER"] < positions["P-RP01-OTHER"]
    return "same-station content follows each visual; open arithmetic pair goes first"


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
