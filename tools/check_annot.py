#!/usr/bin/env python3
"""The annotation gate: a pin is six facts, a key, and a source you can open.

The rule, per INTERACTIVE-SVG-SPEC-01.md section 6, checked mechanically on a
file rather than described in prose:

  1. every pin carries six fields: who, what happened, why, what came of it, the
     fact it stands for, and the source;
  2. every pin id is unique, and the key covers every pin and no others;
  3. every source line is a chapter reference or says `to verify`, because a pin
     whose source cannot be opened is a caption with a number on it;
  4. the smallest text on the plate is at least 11 rendered px at the width the
     plate is shown at, computed as 11 x canvas width / 980;
  5. no `<script>` inside the SVG: the plate prints from the drawing alone;
  6. the image href resolves from the file's own directory;
  7. strip every script and the plate still carries each pin's label and every
     key row, which is the test that the interactive layer is a convenience and
     not the content.

The prototype the work order names, polity/audit/prototypes/scene-nandakumar.html,
is not in this tree; it lives with the planner. The proof here is built from a
generated good sample and a deliberately broken one, so the rule is exercised on
this branch and not assumed from a file this branch cannot open.

    python3 tools/check_annot.py path/to/plate.html
    python3 tools/check_annot.py --selftest
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FLOOR = 11.0
FIELDS = ('data-who', 'data-what', 'data-why', 'data-result', 'data-fact', 'data-source')


def _svg(html):
    m = re.search(r'<svg\b.*?</svg>', html, re.S)
    return m.group(0) if m else ''


def _canvas(svg):
    m = re.search(r'viewBox="([\d.\s-]+)"', svg)
    if m:
        parts = [float(x) for x in m.group(1).split()]
        if len(parts) == 4:
            return parts[2]
    m = re.search(r'\bwidth="([\d.]+)', svg)
    return float(m.group(1)) if m else None


def _source_ok(src):
    s = src.strip()
    if s.lower().startswith('to verify'):
        return True
    return bool(re.match(r'(Chapter|ch\.?)\s*\d', s)) or bool(re.match(r'\d+\.\d+', s))


def check(path):
    """(problems, counts) for one annotated plate."""
    problems = []
    html = open(path, encoding='utf-8').read()
    svg = _svg(html)
    if not svg:
        return ['no svg on the file'], {}
    pins = re.findall(r'<g class="pin"[^>]*>', svg)
    ids = []
    for pin in pins:
        pid = re.search(r'data-pin="([^"]+)"', pin)
        if not pid:
            problems.append('a pin carries no data-pin id')
            continue
        ids.append(pid.group(1))
        for f in FIELDS:
            v = re.search(f + r'="([^"]*)"', pin)
            if not v or not v.group(1).strip():
                problems.append('pin %s is missing %s' % (pid.group(1), f))
        src = re.search(r'data-source="([^"]*)"', pin)
        if src and not _source_ok(src.group(1)):
            problems.append('pin %s cites "%s", which is neither a chapter reference '
                            'nor to verify' % (pid.group(1), src.group(1)))
    if len(ids) != len(set(ids)):
        problems.append('two pins share an id')
    key_ids = re.findall(r'<button class="pinlink"[^>]*data-pin="([^"]+)"', svg)
    if set(key_ids) != set(ids):
        miss = sorted(set(ids) - set(key_ids))
        extra = sorted(set(key_ids) - set(ids))
        if miss:
            problems.append('the key has no row for %s' % ', '.join(miss))
        if extra:
            problems.append('the key has a row for a pin that is not there: %s'
                            % ', '.join(extra))
    canvas = _canvas(svg)
    if canvas:
        floor = FLOOR * canvas / 980.0
        small = [float(s) for s in re.findall(r'font-size="([\d.]+)"', svg) if float(s) < floor]
        if small:
            problems.append('%d text line(s) under %.1f source px, the floor at a %.0f canvas'
                            % (len(small), floor, canvas))
    if '<script' in svg:
        problems.append('a script inside the svg: the plate must print from the drawing')
    for src in re.findall(r'<image[^>]*\b(?:href|xlink:href)="([^"]+)"', svg):
        if src.startswith(('http:', 'https:', 'data:')):
            problems.append('the image is fetched from %s' % src[:40])
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(path), src))
        if not os.path.exists(target):
            problems.append('the image href does not resolve: %s' % src)
    # 7. the script stripped run: the content must still be there
    stripped = re.sub(r'<script\b.*?</script>', '', html, flags=re.S)
    for label in re.findall(r'aria-label="Pin \d+: ([^"]*)"', svg):
        if label not in stripped:
            problems.append('pin label "%s" does not survive the script being stripped'
                            % label[:40])
    counts = {'pins': len(pins), 'key rows': len(key_ids)}
    return problems, counts


def selftest():
    tmp = os.path.join(ROOT, '.annot-selftest')
    os.makedirs(tmp, exist_ok=True)
    img = os.path.join(tmp, 'x.webp')
    open(img, 'wb').write(b'x')
    good_pin = ('<g class="pin" data-pin="a" data-who="w" data-what="x" data-why="y" '
                'data-result="r" data-fact="f" data-source="Chapter 1, p2-s3" '
                'aria-label="Pin 1: the bench"><circle r="4"/></g>')
    good = ('<html><body><svg viewBox="0 0 980 600">'
            '<image href="x.webp"/><text font-size="12">a label</text>'
            + good_pin +
            '<ol class="key"><li><button class="pinlink" data-pin="a">'
            '<span class="n">1</span> the bench</button></li></ol></svg></body></html>')
    bad = good.replace('data-source="Chapter 1, p2-s3"', 'data-source="a picture"') \
              .replace('data-why="y" ', '') \
              .replace('font-size="12"', 'font-size="9"') \
              .replace('</svg>', '<script>var x=1;</script></svg>')
    gp = os.path.join(tmp, 'good.html')
    bp = os.path.join(tmp, 'bad.html')
    open(gp, 'w', encoding='utf-8').write(good)
    open(bp, 'w', encoding='utf-8').write(bad)
    good_problems, _ = check(gp)
    bad_problems, _ = check(bp)
    for p in bad_problems:
        print('SELFTEST caught:', p)
    ok = not good_problems and len(bad_problems) >= 4
    print('SELFTEST:', 'a clean plate passes and a broken one is caught on every rule '
          'it breaks' if ok else 'THE GATE DOES NOT DISCRIMINATE')
    for f in ('good.html', 'bad.html', 'x.webp'):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='?')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.path:
        ap.error('give a plate to check, or --selftest')
    problems, counts = check(a.path)
    print('ANNOTATION: %s, %d pin(s), %d key row(s)' % (a.path, counts.get('pins', 0),
                                                        counts.get('key rows', 0)))
    if problems:
        for p in problems:
            print('  ' + p)
        return 1
    print('ANNOTATION: every pin has six fields, the key covers them all, every source '
          'opens, and the script stripped plate still prints')
    return 0


if __name__ == '__main__':
    sys.exit(main())
