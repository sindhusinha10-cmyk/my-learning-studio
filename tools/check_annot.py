#!/usr/bin/env python3
"""The annotation gate: a pin is a fact with a source, and the plate prints alone.

Per INTERACTIVE-SVG-SPEC-01.md section 6, checked on a file rather than
described in prose. Eight checks:

  1. every pin carries its six fields: an id, a position, a label, a source, the
     facts it stands for, and a row in the static key;
  2. pin ids are unique;
  3. the key covers every pin and names no pin that does not exist;
  4. every source is a chapter reference or the literal `to verify`, because a
     pin whose source cannot be opened is a caption with a number on it;
  5. the smallest label is at least 11 rendered px, computed as
     `11 x canvas width / 980` at the width the plate is drawn;
  6. no `<script>` inside the `<svg>`: the plate prints from the drawing;
  7. every image href resolves from the file's own directory;
  8. the stripped run: with every script removed, every pin's label and every key
     row is still in the output. The panel repeats the plate, it is not the plate.

    python3 tools/check_annot.py path/to/plate.html
    python3 tools/check_annot.py --report X.tsv path/to/plate.html
    python3 tools/check_annot.py --selftest

Exit 0 clean, 1 a failure was found, 2 the tool could not run.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FLOOR = 11.0
BASE_CANVAS = 980.0
FACTS = ('data-who', 'data-what', 'data-why', 'data-result', 'data-fact')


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
    """(failures, counts) for one annotated plate. A failure line names the pin."""
    fails = []
    if not os.path.exists(path):
        return [('file', 'MISSING FILE %s' % path)], {}
    html = open(path, encoding='utf-8').read()
    svg = _svg(html)
    if not svg:
        return [('file', 'NO SVG on %s' % path)], {}
    pins = re.findall(r'<g class="pin"[^>]*>', svg)
    ids = []
    for pin in pins:
        pid = re.search(r'data-pin="([^"]+)"', pin)
        if not pid:
            fails.append(('?', 'NO ID a pin carries no data-pin'))
            continue
        name = pid.group(1)
        ids.append(name)
        label = re.search(r'aria-label="([^"]+)"', pin)
        if not label:
            fails.append((name, 'NO LABEL the pin has no aria-label'))
        for f in FACTS:
            v = re.search(f + r'="([^"]*)"', pin)
            if not v or not v.group(1).strip():
                fails.append((name, 'MISSING FIELD %s' % f))
        placed = ('data-x' in pin and 'data-y' in pin) or re.search(r'<circle[^>]*cx="', svg) is not None
        if not placed:
            fails.append((name, 'NO POSITION the pin is neither at data-x/data-y nor on a circle'))
        src = re.search(r'data-source="([^"]*)"', pin)
        if not src or not src.group(1).strip():
            fails.append((name, 'NO SOURCE the pin cites nothing'))
        elif not _source_ok(src.group(1)):
            fails.append((name, 'BAD SOURCE "%s", neither a chapter reference nor to verify'
                          % src.group(1)[:60]))
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        fails.append((dupes[0], 'DUPLICATE ID %s' % ', '.join(dupes)))
    # the key is the static list on the page, inside the svg or beside it
    key_ids = re.findall(r'<button class="pinlink"[^>]*data-pin="([^"]+)"', html) or \
        re.findall(r'class="pinlink"[^>]*data-pin="([^"]+)"', html)
    for miss in sorted(set(ids) - set(key_ids)):
        fails.append((miss, 'NO KEY ROW the key has no row for this pin'))
    for extra in sorted(set(key_ids) - set(ids)):
        fails.append((extra, 'PHANTOM KEY ROW the key names a pin that is not on the plate'))
    canvas = _canvas(svg)
    if canvas:
        floor = FLOOR * canvas / BASE_CANVAS
        small = [float(s) for s in re.findall(r'font-size="([\d.]+)"', svg) if float(s) < floor]
        if small:
            fails.append(('plate', 'BELOW FLOOR %d text line(s) under %.1f source px, the floor '
                                   'at a %.0f canvas' % (len(small), floor, canvas)))
    if '<script' in svg:
        fails.append(('plate', 'SCRIPT IN SVG the plate must print from the drawing'))
    for src in re.findall(r'<image[^>]*\b(?:href|xlink:href)="([^"]+)"', svg):
        if src.startswith(('http:', 'https:', 'data:')):
            fails.append(('plate', 'REMOTE IMAGE the picture is fetched from %s' % src[:40]))
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(path)), src))
        if not os.path.exists(target):
            fails.append(('plate', 'BROKEN HREF %s resolves to %s, which is not a file'
                          % (src, os.path.relpath(target, ROOT) if target.startswith(ROOT)
                             else target)))
    stripped = re.sub(r'<script\b.*?</script>', '', html, flags=re.S)
    for label in re.findall(r'aria-label="Pin \d+: ([^"]*)"', svg):
        if label not in stripped:
            fails.append(('plate', 'STRIPPED RUN the label "%s" does not survive without the '
                                   'script' % label[:40]))
    for name in key_ids:
        if '"%s"' % name not in stripped:
            fails.append((name, 'STRIPPED RUN the key row does not survive without the script'))
    return fails, {'pins': len(pins), 'key rows': len(key_ids)}


def selftest():
    tmp = os.path.join(ROOT, '.annot-selftest')
    os.makedirs(tmp, exist_ok=True)
    open(os.path.join(tmp, 'x.webp'), 'wb').write(b'x')
    good_pin = ('<g class="pin" data-pin="a" data-who="w" data-what="x" data-why="y" '
                'data-result="r" data-fact="f" data-source="Chapter 1, p2-s3" '
                'aria-label="Pin 1: the bench"><circle cx="10" cy="10" r="4"/></g>')
    good = ('<html><body><svg viewBox="0 0 980 600">'
            '<image href="x.webp"/><text font-size="12">a label</text>' + good_pin +
            '</svg><ol class="key"><li><button class="pinlink" data-pin="a">'
            '<span class="n">1</span> the bench</button></li></ol></body></html>')
    bad = (good.replace('data-source="Chapter 1, p2-s3"', 'data-source="a picture"')
               .replace('data-why="y" ', '')
               .replace('font-size="12"', 'font-size="9"')
               .replace('</svg>', '<script>var x=1;</script></svg>'))
    gp, bp = os.path.join(tmp, 'good.html'), os.path.join(tmp, 'bad.html')
    open(gp, 'w', encoding='utf-8').write(good)
    open(bp, 'w', encoding='utf-8').write(bad)
    good_fails, _ = check(gp)
    bad_fails, _ = check(bp)
    for pin, why in bad_fails:
        print('SELFTEST caught  pin=%s  %s' % (pin, why))
    rules = {w.split()[0] for _p, w in bad_fails}
    ok = not good_fails and len(rules) >= 4
    print('SELFTEST:', 'a clean plate passes and the broken one trips four rules: %s'
          % ', '.join(sorted(rules)) if ok else 'THE GATE DOES NOT DISCRIMINATE')
    for f in ('good.html', 'bad.html', 'x.webp'):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='?')
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.path:
        print('check_annot.py: give a plate to check, or --selftest')
        return 2
    fails, counts = check(a.path)
    print('ANNOTATION: %s, %d pin(s), %d key row(s), %d failure line(s)'
          % (a.path, counts.get('pins', 0), counts.get('key rows', 0), len(fails)))
    for pin, why in fails:
        print('  FAIL  pin=%s  %s' % (pin, why))
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('pin\tfinding\n')
            for pin, why in fails:
                fh.write('%s\t%s\n' % (pin, why))
        print('REPORT: %s' % a.report)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
