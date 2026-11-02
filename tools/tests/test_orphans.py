#!/usr/bin/env python3
"""The negative test for the pages nobody scores (S-17).

`check_chapter --strict` reported 29 of 29 because it scores the pages the
manifest carries, and three pages in `polity/` are carried by no manifest and
linked from nowhere: `01-historical-background`, `01b-crown-rule` and
`03-elite-document`. A fourth, `04-mains-answer`, is reachable from the site's
own home page and was outside the count all the same. A scorecard that reports
29 of 29 while four pages sit outside it is reporting its own reading.

Six questions:

  orphans     no page in polity/ is outside the manifest unless it is one of
              the four surfaces that are not chapters (index, figures, scenes,
              read)
  deleted     the three named orphans are not in the tree
  mains       the mains answer page is either scored or gone
  negative    a new orphan dropped into polity/ makes check_chapter --strict
              exit 1, which is what makes the first question a gate and not a
              wish
  census      the picture count of the two office chapters is printed, whatever
              it is
  photographs no office chapter claims a photograph it does not carry

Run either way:

    python3 tools/tests/test_orphans.py
    pytest -q tools/tests/test_orphans.py
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
POL = os.path.join(ROOT, 'polity')
sys.path.insert(0, TOOLS)

import check_chapter  # noqa: E402

# The surfaces of the site that are not chapters: the home page, the two picture
# galleries and the assembled book. They carry no chapter contract and the
# scorecard does not grade them.
SURFACES = {'index', 'figures', 'scenes', 'read'}
ORPHANS = ('01-historical-background', '01b-crown-rule', '03-elite-document')
OFFICE = ('01d-governors-general', '01e-viceroys')


def pages():
    return sorted(f[:-5] for f in os.listdir(POL) if f.endswith('.html'))


def test_no_page_is_outside_the_manifest():
    man = check_chapter.manifest()
    outside = [p for p in pages() if p not in man and p not in SURFACES]
    assert not outside, 'outside the scorecard: %s' % outside


def test_the_three_orphans_are_gone():
    still = [p for p in ORPHANS if p + '.html' in os.listdir(POL)]
    assert not still, 'the orphans are still served: %s' % still


def test_the_mains_page_is_scored_or_gone():
    man = check_chapter.manifest()
    present = '04-mains-answer' in pages()
    assert (not present) or ('04-mains-answer' in man), \
        '04-mains-answer is served and not scored'


def test_a_new_orphan_is_refused():
    name = 'zz-orphan-selftest.html'
    path = os.path.join(POL, name)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
                 '<title>An orphan</title></head><body><h1>Nothing links here</h1>'
                 '</body></html>')
    try:
        p = subprocess.run([sys.executable, os.path.join(TOOLS, 'check_chapter.py'),
                            '--strict'], capture_output=True, text=True, cwd=ROOT)
    finally:
        os.remove(path)
    assert p.returncode == 1, 'check_chapter exited %d with an orphan in the tree' % p.returncode
    assert name[:-5] in (p.stdout or ''), (p.stdout or '')[-400:]


def test_the_office_chapters_print_their_picture_count():
    """The census the story asks for, printed, whatever it says."""
    for stem in OFFICE:
        path = os.path.join(POL, 'book', 'back', stem + '.html')
        if not os.path.exists(path):
            print('  %s: absent' % stem)
            continue
        html = open(path, encoding='utf-8').read()
        pics = len(re.findall(r'<img\b', html))
        svgs = len(re.findall(r'<svg\b', html))
        print('  %s: %d picture file(s), %d drawing(s)' % (stem, pics, svgs))


def test_no_office_chapter_claims_a_photograph_it_does_not_carry():
    for stem in OFFICE:
        path = os.path.join(POL, 'book', 'back', stem + '.html')
        if not os.path.exists(path):
            continue
        html = open(path, encoding='utf-8').read()
        pics = len(re.findall(r'<img\b', html))
        claims = len(re.findall(r'\bphotograph of\b|\bportrait of\b', html, re.I))
        assert pics or not claims, '%s claims %d picture(s) and carries none' % (stem, claims)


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
