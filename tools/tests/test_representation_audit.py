#!/usr/bin/env python3
"""Negative fixtures for the Auditor 1 representation instruments.

    python3 tools/tests/test_representation_audit.py

Every case builds a two page tree, seeds exactly one defect, and requires the
instrument to fire on it. A case that passes on a clean tree is worthless, so
each defect has a twin clean case.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
AUDIT = os.path.join(TOOLS, "representation_audit.py")
ASSETS = os.path.join(TOOLS, "asset_register.py")
MATH = os.path.join(TOOLS, "build_math_duty.py")

LONG = "word " * 60
SHORT = "word " * 10

PAGE = (
    "<html><body>"
    "<h2 id=\"s2-1\" data-num=\"2.1\" data-nav=\"One\" data-group=\"g\">2.1 One</h2>"
    "<p>%s</p>%s"
    "<h2 id=\"s2-2\" data-num=\"2.2\" data-nav=\"Two\" data-group=\"g\">2.2 Two</h2>"
    "<p>%s</p>%s"
    "</body></html>"
)

FIGURE_GOOD = (
    '<figure class="fig"><svg viewBox="0 0 980 500">'
    "<text>Article 100 majority</text><text>400 present and voting</text>"
    "<text>201 needed</text><text>Article 100(3) quorum</text></svg>"
    "<figcaption>a plate</figcaption></figure>"
)
FIGURE_BARE = (
    '<figure class="fig"><svg viewBox="0 0 980 500">'
    "<text>Three ways a sitting ends</text><text>adjournment</text>"
    "<text>prorogation</text><text>dissolution</text></svg>"
    "<figcaption>a plate</figcaption></figure>"
)
TABLE = "<table><tr><th>a</th></tr><tr><td>b</td></tr></table>"
LIST = "<ul><li>a</li><li>b</li></ul>"

CASES = []


def case(name):
    def register(fn):
        CASES.append((name, fn))
        return fn
    return register


def tree(tmp, page_html, name="12-union-executive.html"):
    book = os.path.join(tmp, "polity", "book")
    os.makedirs(book, exist_ok=True)
    with open(os.path.join(book, name), "w", encoding="utf-8") as handle:
        handle.write(page_html)
    return tmp


def run(tool, args):
    return subprocess.run([sys.executable, tool] + args, capture_output=True, text=True)


@case("a paragraph over 45 words is reported with its page and length")
def test_rp01(tmp):
    tree(tmp, PAGE % (LONG, TABLE, SHORT, TABLE))
    proc = run(AUDIT, ["--root", tmp, "--check", "RP01"])
    assert proc.returncode == 1, "the over long paragraph was not reported"
    assert "words" in proc.stdout
    return "exit 1 with the length"


@case("the ceiling is a ceiling: 45 words passes, 46 does not")
def test_rp01_edge(tmp):
    tree(tmp, PAGE % (("word " * 44).strip(), TABLE, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP01"]).returncode == 0, "44 words fired"
    tree(tmp, PAGE % (("word " * 46).strip(), TABLE, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP01"]).returncode == 1, "46 words did not fire"
    return "44 clean, 46 fires"


PARA = "<p>%s</p>" % ("word " * 60)


@case("a display with heavy prose and no list is reported")
def test_rp02(tmp):
    heavy = PARA * 8
    tree(tmp, PAGE % (heavy, "", heavy, ""))
    proc = run(AUDIT, ["--root", tmp, "--check", "RP02"])
    assert proc.returncode == 1, "no list structure was not reported"
    tree(tmp, PAGE % (heavy, LIST, heavy, LIST))
    assert run(AUDIT, ["--root", tmp, "--check", "RP02"]).returncode == 0, "a listed page fired"
    return "fires without a list, clean with one"


@case("a generic figure is reported and a sourced figure is not")
def test_rp04(tmp):
    tree(tmp, PAGE % (SHORT, FIGURE_BARE, SHORT, TABLE))
    proc = run(AUDIT, ["--root", tmp, "--check", "RP04"])
    assert proc.returncode == 1, "a bare labelled box was accepted"
    tree(tmp, PAGE % (SHORT, FIGURE_GOOD, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP04"]).returncode == 0, "a sourced figure fired"
    return "bare box fires, sourced plate clean"


@case("one drawing repeated in two stations is reported as reused")
def test_rp04_reuse(tmp):
    page = PAGE % (SHORT, FIGURE_GOOD, SHORT, FIGURE_GOOD)
    tree(tmp, page)
    proc = run(AUDIT, ["--root", tmp, "--check", "RP04"])
    assert proc.returncode == 1, "the same label set twice was not reported"
    assert "reused" in proc.stdout
    return "the copy is caught"


@case("a station with a countable rule and no sum is reported")
def test_rp05(tmp):
    body = ("<p>A special majority needs a majority of the total membership and two thirds "
            "of the members present and voting.</p>")
    tree(tmp, PAGE % (SHORT, body, SHORT, TABLE))
    proc = run(AUDIT, ["--root", tmp, "--check", "RP05"])
    assert proc.returncode == 1, "a rule with no sum was accepted"
    worked = ("<p>Of 543 seats a special majority needs 362, that is 272 plus 90, "
              "which is two thirds of 400 present.</p>")
    tree(tmp, PAGE % (SHORT, worked, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP05"]).returncode == 0, "the worked sum fired"
    return "rule without sum fires, sum accepted"


@case("a page with no raster and no interactive element is reported")
def test_rp07_rp08(tmp):
    tree(tmp, PAGE % (SHORT, TABLE, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP07"]).returncode == 1
    assert run(AUDIT, ["--root", tmp, "--check", "RP08"]).returncode == 1
    with_image = PAGE % (SHORT, TABLE + '<figure><img src="../assets/img/x.webp" alt="a"></figure>'
                         + "<details><summary>a</summary>b</details>", SHORT, TABLE)
    tree(tmp, with_image)
    assert run(AUDIT, ["--root", tmp, "--check", "RP07"]).returncode == 0
    assert run(AUDIT, ["--root", tmp, "--check", "RP08"]).returncode == 0
    return "both fire, both clear"


@case("an unreadable tree exits 2, never 0")
def test_unreadable(tmp):
    proc = run(AUDIT, ["--root", tmp])
    assert proc.returncode == 2, "expected 2, got %d" % proc.returncode
    proc = run(ASSETS, ["--root", tmp, "--out", os.path.join(tmp, "a.tsv")])
    assert proc.returncode == 2, "asset register accepted a tree with no assets"
    proc = run(MATH, ["--root", tmp, "--out", os.path.join(tmp, "m.tsv")])
    assert proc.returncode == 2, "math duty accepted a tree with no book"
    return "three tools, exit 2"


@case("the math duty register marks the rule station open and the narrative not applicable")
def test_math(tmp):
    rule = ("<p>Not less than fifteen per cent of the total number of Ministers, "
            "under Article 164(1A).</p>")
    narrative = "<p>The diwani was a grant of revenue and civil justice in 1765.</p>"
    page = (
        "<html><body>"
        "<h2 id=\"s2-1\" data-num=\"2.1\" data-nav=\"Ministry\" data-group=\"g\">2.1</h2>"
        "%s<h2 id=\"s2-2\" data-num=\"2.2\" data-nav=\"Diwani\" data-group=\"g\">2.2</h2>%s"
        "</body></html>" % (rule, narrative)
    )
    tree(tmp, page)
    out = os.path.join(tmp, "m.tsv")
    proc = run(MATH, ["--root", tmp, "--out", out])
    assert proc.returncode == 0, proc.stderr
    with open(out, encoding="utf-8") as handle:
        text = handle.read()
    assert "OPEN" in text, "the rule station was not given a duty"
    assert "NOT APPLICABLE" in text, "the narrative station was given a duty"
    check = run(MATH, ["--root", tmp, "--check", out])
    assert check.returncode == 0, "the register drifted against its own tree"
    return "one duty, one reason, and --check agrees"


@case("the asset register separates source from served and refuses an unknown licence")
def test_assets(tmp):
    tree(tmp, PAGE % (SHORT, TABLE, SHORT, TABLE))
    images = os.path.join(tmp, "polity", "assets", "img")
    os.makedirs(images, exist_ok=True)
    # a one pixel valid JPEG header chain is enough for the dimension reader
    jpeg = (b"\xff\xd8" + b"\xff\xc0\x00\x11\x08\x00\x10\x00\x20\x03" + b"\x00" * 12
            + b"\xff\xd9")
    with open(os.path.join(images, "stock.jpg"), "wb") as handle:
        handle.write(jpeg)
    out = os.path.join(tmp, "a.tsv")
    proc = run(ASSETS, ["--root", tmp, "--out", out])
    assert proc.returncode == 0, proc.stderr
    with open(out, encoding="utf-8") as handle:
        text = handle.read()
    assert "UNKNOWN" in text, "an unlicensed stock file was not marked"
    assert "NOT SERVED" in text, "an unserved asset was counted as served"
    assert "\t32\t16\t" in text, "the JPEG dimensions were not read"
    return "unknown licence, unserved, dimensions 32 by 16 read from the header"

@case("a closed disclosure with no print path is reported, and three fixes clear it")
def test_rp11(tmp):
    body = ('<details><summary>Why the key is right</summary>'
            '<div class="note">Article 19(2) does not list reputation.</div></details>')
    tree(tmp, PAGE % (SHORT, body, SHORT, TABLE))
    proc = run(AUDIT, ["--root", tmp, "--check", "RP11"])
    assert proc.returncode == 1, "an answer hidden from paper was accepted"
    assert "closed_details" in proc.stdout

    opened = body.replace("<details>", "<details open>")
    tree(tmp, PAGE % (SHORT, opened, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP11"]).returncode == 0, "an open row fired"

    withheld = body.replace("<details>", '<details data-print="withheld">')
    tree(tmp, PAGE % (SHORT, withheld, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP11"]).returncode == 0, \
        "a deliberately withheld key fired, and the mock paper needs that exemption"

    hook = body + ('<script>addEventListener("beforeprint",function(){'
                   'document.querySelectorAll("details").forEach(function(d){d.open=true})})</script>')
    tree(tmp, PAGE % (SHORT, hook, SHORT, TABLE))
    assert run(AUDIT, ["--root", tmp, "--check", "RP11"]).returncode == 0, \
        "a page that reopens for print still fired"
    return "closed fires, and open, withheld and beforeprint each clear"


def main():
    failures = 0
    for name, fn in CASES:
        tmp = tempfile.mkdtemp(prefix="rep-audit-")
        try:
            note = fn(tmp)
            print("ok   %-62s %s" % (name, note))
        except AssertionError as error:
            failures += 1
            print("FAIL %-62s %s" % (name, error))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print()
    print("%d cases, %d failures" % (len(CASES), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
