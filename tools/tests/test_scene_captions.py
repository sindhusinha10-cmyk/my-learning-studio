#!/usr/bin/env python3
"""The negative test for the picture ledger (S-15).

Two claims are tested, and both are claims about what the reader is told.

The first is the caption. A picture in this book is a drawing, and a drawing is
a reconstruction: the reader is told so in the caption, and is told where the
facts the caption states come from. The clause that says so already exists
(figures_all.CLAUSE holds it word for word), and the source line is what this
test found missing on all seven served scenes: each caption named the event and
its date and named no carrier for either.

The second is the ledger. `polity/audit/REPORT-IMAGES-01.md` has one row for
every file in `polity/assets/img`, so a file dropped into that folder without a
row is a picture nobody has vouched for. The gate must refuse it, and the test
drops one in to prove that it does, then takes it out again.

Run either way:

    python3 tools/tests/test_scene_captions.py
    pytest -q tools/tests/test_scene_captions.py
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)

POL = os.path.join(ROOT, 'polity')
BOOK = os.path.join(POL, 'book')
IMG = os.path.join(POL, 'assets', 'img')
LEDGER = os.path.join(POL, 'audit', 'REPORT-IMAGES-01.md')

FIGURE = re.compile(r'<figure\b[^>]*>.*?</figure>', re.S)


def served_captions():
    """[(page, file, caption text)] for every picture the book prints."""
    out = []
    for name in sorted(os.listdir(BOOK)):
        if not name.endswith('.html'):
            continue
        html = open(os.path.join(BOOK, name), encoding='utf-8').read()
        for block in FIGURE.findall(html):
            img = re.search(r'<img[^>]*src="([^"]*)"', block)
            if not img:
                continue
            cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', block, re.S)
            text = ' '.join(re.sub(r'<[^>]+>', ' ', cap.group(1)).split()) if cap else ''
            out.append((name, os.path.basename(img.group(1)), text))
    return out


def test_every_served_scene_says_reconstruction():
    bad = [(p, f) for p, f, text in served_captions() if 'Reconstruction' not in text]
    assert not bad, 'a picture is not captioned as a reconstruction: %s' % bad


def test_every_served_scene_names_a_source():
    bad = [(p, f) for p, f, text in served_captions() if 'Source' not in text]
    assert not bad, '%d picture(s) state facts with no source: %s' % (len(bad), bad)


def test_no_served_scene_is_called_a_photograph():
    bad = []
    for page, f, text in served_captions():
        if re.search(r'\bphotograph\b', text) and 'not a photograph' not in text:
            bad.append((page, f))
        if re.search(r'\bcontemporary image\b|\bphoto by\b', text):
            bad.append((page, f))
    assert not bad, bad


def test_the_ledger_covers_every_file():
    files = sorted(f for f in os.listdir(IMG) if not f.startswith('.'))
    text = open(LEDGER, encoding='utf-8').read()
    missing = [f for f in files if '`%s`' % f not in text]
    assert not missing, missing


def test_an_unlisted_file_is_refused():
    """The gate's own teeth: a new file with no row must exit 1."""
    name = 'zz-selftest-unlisted.webp'
    path = os.path.join(IMG, name)
    with open(path, 'wb') as fh:
        fh.write(b'RIFF0000WEBPVP8 ')
    try:
        p = subprocess.run([sys.executable, os.path.join(TOOLS, 'check_images.py')],
                           capture_output=True, text=True)
    finally:
        os.remove(path)
    assert p.returncode == 1, 'check_images exited %d with an unlisted file' % p.returncode
    assert 'NO ROW' in (p.stdout or ''), p.stdout


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith('test_') and callable(v)]
    bad = 0
    for t in tests:
        try:
            t()
        except Exception as e:
            bad += 1
            print('FAIL  %s: %s: %s' % (t.__name__, type(e).__name__, str(e)[:300]))
        else:
            print('ok    %s' % t.__name__)
    print('%d test(s), %d failing' % (len(tests), bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
