#!/usr/bin/env python3
"""Acceptance tests for tools/census_built_surface.py.

Run directly, because pytest is not installed in this environment:

    python3 tools/tests/test_census_built_surface.py

Every test builds a throwaway tree, seeds exactly one defect, and asserts that
the census refuses with the named code. One test asserts the census passes on a
clean tree, because a gate that only ever refuses is as useless as one that
only ever passes.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "census_built_surface.py")

CHAPTER = """<!doctype html><html><body>
<h1>Chapter 2</h1>
<p>Short teaching paragraph.</p>
<details><summary>Open the worked example</summary><p>Inside.</p></details>
<ul><li>One</li><li>Two</li></ul>
<div class="factcard"><b>Fact check.</b> Claim, verdict, source.</div>
<h2 id="s2-1" data-nav="First station">2.1 First station</h2>
<figure class="fig"><svg viewBox="0 0 10 10">{labels}</svg></figure>
<p>{filler}</p>
<img src="../assets/img/plate-01.webp" alt="A scene">
</body></html>
"""

BACK = """<!doctype html><html><body>
<h1>Prelims bank</h1>
<details><summary>How to use</summary><p>Inside.</p></details>
<ul><li>Note</li></ul>
<table><tr><td><b>P-U-001</b></td><td>MODEL</td><td>Question text</td></tr></table>
<figure class="fig page"><svg viewBox="0 0 10 10">{labels}</svg></figure>
</body></html>
"""

SCENE = """<!doctype html><html><body>
<h1>Chapter 1</h1>
<details><summary>Open</summary><p>Inside.</p></details>
<ul><li>One</li></ul>
<div class="factcard">Fact check.</div>
<h2 id="s1-1" data-nav="A room">1.1 The room</h2>
<p>{filler}</p>
<figure class="fig scene" data-slug="ch01-room">
  <img src="../assets/img/room.webp" alt="The room">
  <svg class="annot" viewBox="0 0 10 10"><text>1</text></svg>
  <ol class="legend"><li>First fact</li><li>Second fact</li><li>Third fact</li></ol>
</figure>
</body></html>
"""


FILLER = "word " * 140


def labels(count):
    return "".join("<text x='1' y='%d'>L%d</text>" % (index, index)
                   for index in range(count))


def write_tree(tmp, chapter=None, back=None, scene=None):
    os.makedirs(tmp, exist_ok=True)
    chapter = chapter if chapter is not None else CHAPTER.format(labels=labels(7), filler=FILLER)
    back = back if back is not None else BACK.format(labels=labels(7), filler=FILLER)
    scene = scene if scene is not None else SCENE.format(labels=labels(7), filler=FILLER)
    for name, body in (("02-chapter.html", chapter),
                       ("28b-prelims-upsc.html", back),
                       ("01a-scene.html", scene)):
        with open(os.path.join(tmp, name), "w", encoding="utf-8") as handle:
            handle.write(body)


def run(root, extra=None):
    command = [sys.executable, TOOL, "--root", root, "--json"]
    if extra:
        command.extend(extra)
    proc = subprocess.run(command, capture_output=True, text=True)
    return proc


def codes_from(proc):
    payload = json.loads(proc.stdout)
    return {code: value for code, value in payload["checks"].items()}


CASES = []


def case(name):
    def register(fn):
        CASES.append((name, fn))
        return fn
    return register


@case("clean tree passes every check")
def test_clean(tmp):
    write_tree(tmp)
    proc = run(tmp)
    checks = codes_from(proc)
    failed = {code: value["findings"] for code, value in checks.items() if not value["ok"]}
    assert proc.returncode == 0, "expected exit 0, got %d: %s" % (proc.returncode, failed)
    assert not failed, failed
    return "all nine checks within threshold"


@case("SV01 refuses a station section with no visual")
def test_sv01(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER)
    body = body.replace('<figure class="fig"><svg viewBox="0 0 10 10">%s</svg></figure>'
                        % labels(7), "")
    body = body.replace('<img src="../assets/img/plate-01.webp" alt="A scene">', "")
    body = body.replace("<ul><li>One</li><li>Two</li></ul>", '<p>no list here</p>')
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["SV01"]["ok"], "SV01 should fail"
    assert checks["SV01"]["findings"][0]["station"] == "s2-1"
    return "SV01 fired on station s2-1"


@case("SV01 ignores a section below the word floor")
def test_sv01_floor(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        '<figure class="fig"><svg viewBox="0 0 10 10">%s</svg></figure>' % labels(7), "")
    body = body.replace('<img src="../assets/img/plate-01.webp" alt="A scene">', "")
    body = body.replace("word " * 140, "short")
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    assert codes_from(proc)["SV01"]["ok"], "a short station should not be told to draw"
    return "short station left alone"


@case("SV01 ignores an apparatus section")
def test_sv01_apparatus(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        'data-nav="First station"', 'data-nav="The card"')
    body = body.replace('<figure class="fig"><svg viewBox="0 0 10 10">%s</svg></figure>'
                        % labels(7), "")
    body = body.replace('<img src="../assets/img/plate-01.webp" alt="A scene">', "")
    write_tree(tmp, chapter=body)
    assert codes_from(run(tmp))["SV01"]["ok"], "a card section should not need a plate"
    return "card section left alone"


@case("SV01 reads every station ID family the book uses")
def test_families(tmp):
    families = ["s2-1", "p3-s7", "s3a-0", "s3b-4", "s3c-11"]
    parts = [CHAPTER.format(labels=labels(7), filler=FILLER).split("<h2")[0]]
    for index, sid in enumerate(families):
        # no figure on purpose: every family must come back as a finding
        parts.append('<h2 id="%s" data-nav="A station %d">%d</h2>'
                     '<p>%s</p>' % (sid, index, index, FILLER))
    body = "".join(parts) + "</body></html>"
    write_tree(tmp, chapter=body)
    proc = run(tmp, ["--check", "SV01", "--json"])
    checks = codes_from(proc)
    seen = {f["station"] for f in checks["SV01"]["findings"]}
    assert proc.returncode == 1, proc.returncode
    assert seen == set(families), "SV01 saw %s" % sorted(seen)
    return "all five families read"


@case("DV01 refuses a station ID printed twice")
def test_dv01(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER)
    body = body.replace("</body>",
                        '<h2 id="s2-1" data-nav="First station again">2.1 again</h2>'
                        "<p>word short</p></body>")
    write_tree(tmp, chapter=body)
    checks = codes_from(run(tmp))
    assert not checks["DV01"]["ok"], "DV01 must catch a repeated station id"
    assert checks["DV01"]["findings"][0]["station"] == "s2-1"
    return "DV01 fired on s2-1 printed twice"


@case("LS01 refuses a long page with no list")
def test_ls01(tmp):
    filler = "<p>%s</p>" % ("word " * 4200)
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        "<ul><li>One</li><li>Two</li></ul>", filler)
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["LS01"]["ok"]
    assert checks["LS01"]["findings"][0]["page"] == "02-chapter.html"
    return "LS01 fired on the long page"


@case("PW01 refuses a page over the ceiling")
def test_pw01(tmp):
    filler = "<p>%s</p>" % ("word " * 21000)
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        "<ul><li>One</li><li>Two</li></ul>",
        filler + "<ul><li>One</li></ul>")
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["PW01"]["ok"]
    assert checks["PW01"]["findings"][0]["words"] > 20000
    return "PW01 fired at over 20000 words"


@case("IX01 refuses a page with no interactive element")
def test_ix01(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        '<details><summary>Open the worked example</summary><p>Inside.</p></details>', "")
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["IX01"]["ok"]
    assert checks["IX01"]["findings"][0]["page"] == "02-chapter.html"
    return "IX01 fired on the page with no details element"


@case("RF01 refuses a chapter that serves no raster")
def test_rf01(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        '<img src="../assets/img/plate-01.webp" alt="A scene">', "")
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["RF01"]["ok"]
    assert checks["RF01"]["findings"][0]["page"] == "02-chapter.html"
    assert codes_from(proc)["RF01"]["findings"][0]["detail"].startswith("chapter page")
    return "RF01 fired on the chapter with no raster"


@case("QP01 refuses an unlabelled examination item")
def test_qp01(tmp):
    body = BACK.format(labels=labels(7), filler=FILLER).replace("<td>MODEL</td>", "<td>Prelims</td>")
    write_tree(tmp, back=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["QP01"]["ok"]
    assert checks["QP01"]["findings"][0]["station"] == "P-U-001"
    return "QP01 fired on P-U-001"


@case("FC01 refuses a chapter with no fact block")
def test_fc01(tmp):
    body = CHAPTER.format(labels=labels(7), filler=FILLER).replace(
        '<div class="factcard"><b>Fact check.</b> Claim, verdict, source.</div>', "")
    write_tree(tmp, chapter=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["FC01"]["ok"]
    assert checks["FC01"]["findings"][0]["page"] == "02-chapter.html"
    return "FC01 fired on the chapter with no fact card"


@case("MD01 refuses a facsimile diagram below the label floor")
def test_md01(tmp):
    write_tree(tmp, back=BACK.format(labels=labels(4)))
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["MD01"]["ok"]
    assert checks["MD01"]["findings"][0]["words"] == 4
    return "MD01 fired at four labels"


@case("MD01 sees a diagram in a div, not only inside a figure")
def test_md01_div(tmp):
    body = BACK.format(labels=labels(7), filler=FILLER).replace(
        '<figure class="fig page"><svg viewBox="0 0 10 10">%s</svg></figure>' % labels(7),
        '<div class="fm-sketch"><svg viewBox="0 0 10 10">%s</svg></div>' % labels(4))
    write_tree(tmp, back=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["MD01"]["ok"], "MD01 must see an svg that is not in a figure"
    assert checks["MD01"]["findings"][0]["words"] == 4
    return "MD01 fired on the div wrapped sketch"


@case("SC01 refuses a scene with no overlay svg")
def test_sc01_svg(tmp):
    body = SCENE.format(labels=labels(7), filler=FILLER).replace(
        '<svg class="annot" viewBox="0 0 10 10"><text>1</text></svg>', "")
    write_tree(tmp, scene=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["SC01"]["ok"]
    assert "no annotation svg" in checks["SC01"]["findings"][0]["detail"]
    return "SC01 fired on the missing overlay"


@case("SC01 refuses a scene legend below three facts")
def test_sc01_legend(tmp):
    body = SCENE.format(labels=labels(7), filler=FILLER).replace(
        "<li>Third fact</li>", "")
    write_tree(tmp, scene=body)
    proc = run(tmp)
    checks = codes_from(proc)
    assert proc.returncode == 1
    assert not checks["SC01"]["ok"]
    assert "legend carries 2 facts" in checks["SC01"]["findings"][0]["detail"]
    return "SC01 fired on a two fact legend"


@case("one seeded defect does not fail the other eight checks")
def test_isolation(tmp):
    body = BACK.format(labels=labels(7), filler=FILLER).replace("<td>MODEL</td>", "<td>Prelims</td>")
    write_tree(tmp, back=body)
    proc = run(tmp)
    checks = codes_from(proc)
    failed = sorted(code for code, value in checks.items() if not value["ok"])
    assert failed == ["QP01"], "expected only QP01 to fail, got %s" % failed
    return "only QP01 failed"


@case("--check narrows the run to one check")
def test_only(tmp):
    body = BACK.format(labels=labels(7), filler=FILLER).replace("<td>MODEL</td>", "<td>Prelims</td>")
    write_tree(tmp, back=body)
    proc = run(tmp, ["--check", "SV01"])
    checks = codes_from(proc)
    assert list(checks) == ["SV01"], checks.keys()
    assert proc.returncode == 0
    return "SV01 alone passes on a tree that fails QP01"


@case("a missing root exits 2, not 0")
def test_missing_root(tmp):
    proc = run(os.path.join(tmp, "no-such-tree"))
    assert proc.returncode == 2, proc.returncode
    return "exit 2 on an unreadable root"


def main():
    failures = 0
    leaked = []
    for name, fn in CASES:
        tmp = tempfile.mkdtemp(prefix="census-test-")
        try:
            note = fn(tmp)
            print("ok   %-58s %s" % (name, note))
        except AssertionError as error:
            failures += 1
            print("FAIL %-58s %s" % (name, error))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print()
    print("%d cases, %d failures" % (len(CASES), failures))
    if not leaked:
        pass
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
