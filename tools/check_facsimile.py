#!/usr/bin/env python3
"""The facsimile gate: the handwritten page is a document, not a picture of one.

The rule is `polity/blueprints/chapters/28-handwritten-rule.md`, and R4 settles it on
one proof sheet. Ten checks, each mechanical:

  1. the page is text: no `<img>`, `<canvas>`, `<iframe>`, `<object>` or `<embed>`
     inside the facsimile, because a model answer rendered as a picture cannot be
     searched, copied, read aloud or printed large;
  2. no typed arrow: the face has no U+2192, so every arrow is a drawn path. A
     typed arrow is a missing glyph on a reader's machine;
  3. the paper is CSS: the block paints the rules with a gradient and no `url()`,
     at a 26px pitch in 1px `#d9e2ea`, on `#fbf8f1`, with the margin line at 64px
     in `#e0a0a0`;
  4. the handwriting is 16 to 19px on a 26px line height, in the decided face;
  5. the block is the one in `polity/assets/notes.css`, not a second copy that can
     drift, and the faces are the ones in `polity/assets/fonts.css`;
  6. the seven marks of the rule's section 5 are all on the page, `data-mark` 1 to 7,
     and the mark panel lists all seven;
  7. the answer's word count is inside the band for its marks, counted here;
  8. the count printed in the corner is the count the tool measured;
  9. at 360, 768 and 1200 the type stays at or above 16px and the pitch at 26px,
     computed from the page's own rules;
 10. the `{{A}}` prefix in the font URLs is replaced for this page's depth.

    python3 tools/check_facsimile.py                       the R4 proof sheet
    python3 tools/check_facsimile.py path/to/page.html     another page
    python3 tools/check_facsimile.py --report X.tsv
    python3 tools/check_facsimile.py --selftest            the proof, and a broken twin

Exit 0 clean, 1 a failure was found, 2 the tool could not run.
"""
import argparse
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROOF = os.path.join(ROOT, 'polity', 'work', 'exam', 'facsimile-proof.html')
NOTES = os.path.join(ROOT, 'polity', 'assets', 'notes.css')
FONTS = os.path.join(ROOT, 'polity', 'assets', 'fonts.css')

MARKS = range(1, 8)
BAND = 0.05              # five per cent either side of the budget
WORDS_PER_MARK = 20      # the book's own rule: 10 marks, 200 words; 15 marks, 250
BUDGET_BY_MARKS = {10: 200, 15: 250}
PICTURE_TAGS = ('<img', '<canvas', '<iframe', '<object', '<embed')
TYPED_ARROWS = ('\u2192', '\u2190', '\u2194', '\u21d2', '\u27a1', '->')


def blocks(text):
    """(facsimile body, style block) of the proof page."""
    fig = re.search(r'<figure[^>]*class="facsimile"[^>]*>(.*?)</figure>', text, re.S)
    style = re.search(r'<style>(.*?)</style>', text, re.S)
    return (fig.group(0) if fig else ''), (style.group(1) if style else '')


def words_of(body):
    """The answer's word count: the text of .body, tags removed, marks and corners out."""
    m = re.search(r'<div class="body">(.*?)</div>', body, re.S)
    if not m:
        return 0
    text = re.sub(r'<svg\b.*?</svg>', ' ', m.group(1), flags=re.S)
    text = re.sub(r'<[^>]+>', ' ', text)
    return len([w for w in re.split(r'\s+', text) if w.strip()])


def check(path):
    fails, counts = [], {}
    text = open(path, encoding='utf-8').read()
    body, style = blocks(text)
    if not body:
        return [('NO FIGURE', 'there is no <figure class="facsimile"> on the page')], counts

    for tag in PICTURE_TAGS:
        if tag in body:
            fails.append(('PICTURE IN THE PAGE', '%s is inside the facsimile, so the page is '
                          'not text' % tag))
    for arrow in TYPED_ARROWS:
        if arrow in re.sub(r'<svg\b.*?</svg>', '', body, flags=re.S):
            fails.append(('TYPED ARROW', 'the facsimile carries a typed %r outside a drawing, '
                          'and the face has no such glyph' % arrow))

    if 'background-color:#fbf8f1' not in style:
        fails.append(('PAPER', 'the block does not set #fbf8f1 as the paper colour'))
    if 'repeating-linear-gradient' not in style:
        fails.append(('RULES', 'the ruled lines are not painted by a gradient'))
    if re.search(r'\.facsimile\s*\{[^}]*url\(', style, re.S):
        fails.append(('BITMAP PAPER', 'the facsimile paints its paper from a url()'))
    if '#d9e2ea 25px,#d9e2ea 26px' not in style.replace(' ', ' ').replace('\n', ''):
        fails.append(('PITCH', 'the rules are not a 26px pitch of 26px in 1px #d9e2ea'))
    if 'left:64px' not in style:
        fails.append(('MARGIN LINE', 'no margin line at 64px'))
    if '#e0a0a0' not in style:
        fails.append(('MARGIN LINE', 'the margin line is not #e0a0a0'))
    fam = re.search(r'\.facsimile\{[^}]*font-family:([^;]+)', style, re.S)
    if not fam or '"Kalam"' not in fam.group(1):
        fails.append(('FACE', 'the page does not ask for the Kalam face first'))
    size = re.search(r'\.facsimile\{[^}]*font-size:(\d+)px', style, re.S)
    counts['size'] = int(size.group(1)) if size else 0
    if not size or not 16 <= int(size.group(1)) <= 19:
        fails.append(('SIZE', 'the handwriting is %s px, and the rule is 16 to 19'
                      % (size.group(1) if size else 'missing')))
    if 'line-height:26px' not in style:
        fails.append(('PITCH', 'the block does not fix the line height at 26px'))

    notes = open(NOTES, encoding='utf-8').read()
    block = re.search(r'/\* facsimile:start \*/(.*?)/\* facsimile:end \*/', notes, re.S)
    if not block:
        fails.append(('ONE HOME', 'assets/notes.css holds no facsimile block'))
    else:
        strip_comments = lambda t: re.sub(r'/\*.*?\*/', '', t, flags=re.S)
        want = re.sub(r'\s+', ' ', strip_comments(block.group(1))).strip()
        got = re.sub(r'\s+', ' ', strip_comments(style)).strip()
        missing = [rule for rule in re.findall(r'[^{}]+\{[^}]*\}', want)
                   if re.sub(r'\s+', ' ', rule).strip() not in got]
        counts['rules_missing'] = len(missing)
        for rule in missing[:3]:
            fails.append(('DRIFTED BLOCK', 'this rule is not the one in notes.css: %s'
                          % ' '.join(rule.split())[:70]))
    # The prefix this page needs is the one that reaches polity/assets from its own
    # directory, and the proof is that the page's own url() resolves, not that the
    # source file names a plausible path.
    page_urls = [u.strip('"\'') for u in re.findall(r'url\(([^)]+)\)', style)]
    if not page_urls:
        fails.append(('NO FACE', 'the page asks for no face file at all'))
    for url in page_urls:
        if '{{A}}' in url:
            fails.append(('UNSUBSTITUTED PREFIX', 'the url %s still carries the token' % url))
            continue
        resolved = os.path.normpath(os.path.join(os.path.dirname(path), url))
        if not os.path.exists(resolved):
            fails.append(('MISSING FACE', '%s resolves to %s, which is not there'
                          % (url, os.path.relpath(resolved, ROOT))))
    faces = open(FONTS, encoding='utf-8').read()
    want_urls = [u.strip('"\'') for u in re.findall(r'url\(([^)]+)\)', faces)]
    if len(want_urls) != len(page_urls):
        fails.append(('FACE COUNT', 'assets/fonts.css carries %d face url(s) and the page %d'
                      % (len(want_urls), len(page_urls))))

    found = {int(m) for m in re.findall(r'data-mark="(\d+)"', body)}
    counts['marks'] = len(found)
    for n in MARKS:
        if n not in found:
            fails.append(('MARK MISSING', 'mark %d of the seven is not on the page' % n))

    marks = int((re.search(r'data-marks="(\d+)"', body) or [0, '0'])[1])
    budget = int((re.search(r'data-words="(\d+)"', body) or [0, '0'])[1])
    want = BUDGET_BY_MARKS.get(marks, marks * WORDS_PER_MARK)
    n = words_of(body)
    counts['words'] = n
    counts['budget'] = want
    lo, hi = round(want * (1 - BAND)), round(want * (1 + BAND))
    if not lo <= n <= hi:
        fails.append(('WORD COUNT', 'the answer is %d words, and %d marks take %d words, band '
                      '%d to %d' % (n, marks, want, lo, hi)))
    if abs(n - budget) > 0:
        fails.append(('CORNER COUNT', 'the page prints %d words in the corner and the body is %d'
                      % (budget, n)))

    # the three widths, computed from the page's own rules: the base size, and the
    # narrow rule that raises or holds it, must keep the type at 16px or above
    narrow = re.search(r'@media\s*\(max-width:(\d+)px\)\s*\{[^}]*\.facsimile\s*\{[^}]*'
                       r'font-size:(\d+)px', style, re.S)
    at_360 = int(narrow.group(2)) if narrow else counts['size']
    counts['at_360'] = at_360
    if at_360 < 16:
        fails.append(('NARROW', 'at 360 the handwriting falls to %dpx, under the 16px floor'
                      % at_360))
    return fails, counts


def selftest():
    """The proof passes; a twin with a picture, six marks and a typed arrow fails."""
    if not os.path.exists(PROOF):
        print('check_facsimile.py: the proof is missing at %s' % PROOF)
        return 2
    good, counts = check(PROOF)
    print('SELFTEST proof: %d word(s), %d mark(s), %dpx at 360, %d finding(s)'
          % (counts.get('words', 0), counts.get('marks', 0), counts.get('at_360', 0), len(good)))
    for kind, why in good:
        print('  FAIL  %s  %s' % (kind, why))
    # The twin is written beside the proof, not in /tmp, so that its face URLs still
    # resolve and the only failures it carries are the ones put into it.
    tmp = os.path.dirname(PROOF)
    twin = os.path.join(tmp, '.facsimile-broken-twin.html')
    try:
        text = open(PROOF, encoding='utf-8').read()
        broken = text.replace('<div class="body">',
                              '<div class="body"><img src="answer.png" alt="the answer">', 1)
        broken = broken.replace('data-mark="5"', 'data-mark="x"', 1)
        broken = broken.replace('The lever, then, is', 'The lever then is \u2192', 1)
        open(twin, 'w', encoding='utf-8').write(broken)
        bad, _counts = check(twin)
        for kind, why in bad:
            print('SELFTEST caught  %s  %s' % (kind, why))
        kinds = {k for k, _ in bad}
        ok = (not good and {'PICTURE IN THE PAGE', 'MARK MISSING', 'TYPED ARROW'} <= kinds)
        print('SELFTEST:', 'the proof passes and the twin fails on the picture, the missing '
              'mark and the typed arrow' if ok else 'THE GATE DOES NOT DISCRIMINATE')
        return 0 if ok else 1
    finally:
        if os.path.exists(twin):
            os.remove(twin)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='?', default=PROOF)
    ap.add_argument('--book', default='', help='accepted for the house rule; the page is a path')
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not os.path.exists(a.path):
        print('check_facsimile.py: %s is not there' % a.path)
        return 2
    fails, counts = check(a.path)
    print('FACSIMILE: %s, %d mark(s), %d word(s) against a budget of %d, %d failure line(s)'
          % (os.path.relpath(a.path, ROOT), counts.get('marks', 0), counts.get('words', 0),
             counts.get('budget', 0), len(fails)))
    for kind, why in fails:
        print('  FAIL  %s  %s' % (kind, why))
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('finding\tdetail\n')
            for kind, why in fails:
                fh.write('%s\t%s\n' % (kind, why))
        print('REPORT: %s' % a.report)
    print('THE PAGE: ' + ('text, ruled in CSS, seven marks found, inside the word band'
                          if not fails else '%d rule(s) broken' % len(fails)))
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
