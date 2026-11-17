#!/usr/bin/env python3
"""Negative fixtures for the blueprint parity check.

    python3 tools/tests/test_blueprint_parity.py

`blueprint_parity.py` had no test until 3 November 2026, which by the operating
manual's own rule made it not a gate. Each case builds a one display tree with a
one row index, seeds exactly one kind of disagreement, and requires the verdict
it names. The clean case is the twin, so a check that always passes is caught.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
PARITY = os.path.join(TOOLS, "blueprint_parity.py")

CASES = []


def case(name):
    def register(fn):
        CASES.append((name, fn))
        return fn
    return register


def tree(tmp, stations, index_stations):
    book = os.path.join(tmp, "polity", "book")
    os.makedirs(book, exist_ok=True)
    heads = "".join(
        '<h2 id="s2-%d" data-num="2.%d" data-nav="Station %d" data-group="g">%d</h2><p>text</p>'
        % (n, n, n, n) for n in range(stations))
    with open(os.path.join(book, "12-union-executive.html"), "w", encoding="utf-8") as handle:
        handle.write("<html><body>%s</body></html>" % heads)
    index = os.path.join(tmp, "00-INDEX.md")
    with open(index, "w", encoding="utf-8") as handle:
        # the page `12-union-executive.html` is display 11 in the map, not 12
        handle.write("| [11](11-union-executive.md) | Union Executive | %d | 5000 | 9 | 6 of 7 | Matrix | 3 |\n"
                     % index_stations)
    return index


def run(root, index):
    return subprocess.run([sys.executable, PARITY, "--root", root, "--index", index],
                          capture_output=True, text=True)


@case("a matching blueprint and page give MATCH and exit 0")
def test_match(tmp):
    index = tree(tmp, 19, 19)
    proc = run(tmp, index)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "MATCH" in proc.stdout, proc.stdout
    return "19 and 19 is a match"


@case("a blueprint that has fallen behind the page is BLUEPRINT STALE")
def test_stale(tmp):
    index = tree(tmp, 19, 13)
    proc = run(tmp, index)
    assert proc.returncode == 1, "a stale blueprint was accepted"
    assert "BLUEPRINT STALE" in proc.stdout, proc.stdout
    assert "+6" in proc.stdout, "the delta was not printed: %s" % proc.stdout
    return "stale, with the delta"


@case("a blueprint that counts stations the page no longer has is SERVED SHORT")
def test_served_short(tmp):
    index = tree(tmp, 42, 43)
    proc = run(tmp, index)
    assert proc.returncode == 1, "a plan ahead of the page was accepted"
    assert "SERVED SHORT" in proc.stdout, proc.stdout
    return "served short"


@case("a display the index does not carry is NO BLUEPRINT")
def test_no_blueprint(tmp):
    index = tree(tmp, 9, 9)
    with open(index, "w", encoding="utf-8") as handle:
        # an index that plans display 13 and not the display the page serves
        handle.write("| [13](13-state-executive.md) | State Executive | 9 | 5000 | 9 | 6 of 7 | Matrix | 3 |\n")
    proc = run(tmp, index)
    assert proc.returncode == 1, "an unplanned display was accepted"
    assert "NO BLUEPRINT" in proc.stdout, proc.stdout
    return "no blueprint"


@case("an h2 without data-nav is not a station, and an unreadable tree exits 2")
def test_ruler_and_unreadable(tmp):
    book = os.path.join(tmp, "polity", "book")
    os.makedirs(book, exist_ok=True)
    with open(os.path.join(book, "12-union-executive.html"), "w", encoding="utf-8") as handle:
        handle.write('<html><body><h2 id="panel-12">The panel</h2>'
                     '<h2 id="s2-1" data-num="2.1" data-nav="One" data-group="g">2.1 One</h2>'
                     "</body></html>")
    index = os.path.join(tmp, "00-INDEX.md")
    with open(index, "w", encoding="utf-8") as handle:
        handle.write("| [11](11-union-executive.md) | Union Executive | 1 | 5000 | 9 | 6 of 7 | Matrix | 3 |\n")
    proc = run(tmp, index)
    assert proc.returncode == 0, "the panel heading was counted as a station: %s" % proc.stdout

    empty = os.path.join(tmp, "empty")
    os.makedirs(empty, exist_ok=True)
    proc = run(empty, index)
    assert proc.returncode == 2, "a tree with no book must exit 2, got %d" % proc.returncode
    return "one station, and exit 2 when the book is absent"


def main():
    failures = 0
    for name, fn in CASES:
        tmp = tempfile.mkdtemp(prefix="parity-")
        try:
            note = fn(tmp)
            print("ok   %-64s %s" % (name, note))
        except AssertionError as error:
            failures += 1
            print("FAIL %-64s %s" % (name, error))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print()
    print("%d cases, %d failures" % (len(CASES), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
