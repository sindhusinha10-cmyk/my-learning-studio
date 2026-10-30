#!/usr/bin/env python3
"""Two gates on the page a reader opens: is the type big enough, and does the
figure count hold.

THE FLOOR. A line of SVG text is printed at

    rendered px = font size x display width / viewBox width

so at a 980 display and a 980 viewBox the two are equal and the check is
arithmetic, never an eyeball. The floor is 11.00 rendered px. The count is what
this round reports: the rewrites are R8's, and a gate that turns red on 71 known
figures is a gate somebody disables in a week. `--strict` is the tool for the
round that has finished the rewrites.

THE FIGURE COUNT. A page numbers every figure that prints a caption, in page
order, from 1, with no hole and no duplicate, and a captioned figure with no
number is a figure a reader cannot cite. A hole is how a reader loses their
place: 01c printed 1 to 114 with fourteen holes, at 79, 87 to 98 and 105, where
an uncaptioned thumbnail had spent a number that nothing printed. That gate
fails always, because the build now spends the number in one pass and a hole
means the pass was bypassed.

    python3 tools/check_render.py             the table, the count, the gate
    python3 tools/check_render.py --strict    also fail on any figure below 11px
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, 'polity', 'book')
FLOOR = 11.0
DISPLAY = 980.0


def _display_width(svg):
    """The width the svg is drawn at, in px, on the page that carries it."""
    m = re.search(r'<svg[^>]*\bwidth="([\d.]+)', svg)
    if m:
        return float(m.group(1))
    m = re.search(r'<svg[^>]*style="[^"]*width:\s*([\d.]+)px', svg)
    if m:
        return float(m.group(1))
    return DISPLAY


def _viewbox(svg):
    m = re.search(r'viewBox="([\d.\s-]+)"', svg)
    if not m:
        return None
    parts = [float(x) for x in m.group(1).split()]
    return parts[2] if len(parts) == 4 and parts[2] else None


def small_text(svg):
    """(label, rendered px) for every text line under the floor."""
    vb = _viewbox(svg)
    if not vb:
        return []
    scale = _display_width(svg) / vb
    out = []
    for m in re.finditer(r'<text\b([^>]*)>(.*?)</text>', svg, re.S):
        attrs, body = m.group(1), m.group(2)
        size = re.search(r'font-size="([\d.]+)', attrs)
        if not size:
            continue
        rendered = float(size.group(1)) * scale
        if rendered < FLOOR - 0.005:
            label = re.sub(r'<[^>]+>', '', body).strip()[:48]
            out.append((label, rendered))
    return out


def figures(html):
    """(figure id, block, has caption) in page order."""
    for m in re.finditer(r'<figure\b[^>]*>.*?</figure>', html, re.S):
        block = m.group(0)
        fid = re.search(r'data-fig="([^"]+)"', block)
        yield (fid.group(1) if fid else '?', block, '<figcaption' in block)


def numbering(html):
    """(numbers printed, captioned figures without a number) for one page."""
    nums, missing = [], []
    for fid, block, has_caption in figures(html):
        m = re.search(r'<span class="fignum">Fig (\d+)</span>', block)
        if m:
            nums.append(int(m.group(1)))
        elif has_caption:
            missing.append(fid)
    return nums, missing


def scan(strict=False, verbose=True):
    pages = sorted(f for f in glob.glob(os.path.join(BOOK, '*.html'))
                   if os.path.basename(f) != 'read.html')
    rows, holes, total, below = [], [], 0, 0
    for path in pages:
        name = os.path.basename(path)
        html = open(path, encoding='utf-8').read()
        nums, missing = numbering(html)
        bad = []
        expect = list(range(1, len(nums) + 1))
        if nums != expect:
            dupes = sorted({n for n in nums if nums.count(n) > 1})
            gap = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []
            bad.append('printed %d number(s), %s%s%s' % (
                len(nums),
                'holes at ' + ', '.join(map(str, gap)) if gap else '',
                '; ' if gap and dupes else '',
                'duplicates ' + ', '.join(map(str, dupes)) if dupes else ''))
        if missing:
            bad.append('%d captioned figure(s) without a number: %s'
                       % (len(missing), ', '.join(missing[:6])))
        if bad:
            holes.append((name, '; '.join(bad)))
        n_below = 0
        for m in re.finditer(r'<svg\b.*?</svg>', html, re.S):
            total += 1
            small = small_text(m.group(0))
            if small:
                n_below += 1
                below += 1
                if verbose and len(rows) < 400:
                    rows.append((name, small[0][1], small[0][0]))
        if verbose:
            print('  %-40s figures %3d  numbered %3d  below floor %2d'
                  % (name, len(nums) + len(missing), len(nums), n_below))
    if verbose:
        print()
        print('FLOOR: %d drawn figure(s), %d with text under %.2f rendered px' % (total, below, FLOOR))
        for name, size, label in rows[:12]:
            print('   %-38s %5.2fpx  %s' % (name, size, label))
        if len(rows) > 12:
            print('   ... and %d more, counted not listed' % (len(rows) - 12))
    ok = not holes and (not strict or not below)
    return ok, holes, below, total


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--strict', action='store_true', help='fail on any figure under the floor')
    ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args(argv)
    ok, holes, below, total = scan(a.strict, not a.quiet)
    print()
    if holes:
        print('FIGURE COUNT: %d page(s) break the count' % len(holes))
        for name, why in holes:
            print('  %s: %s' % (name, why))
    else:
        print('FIGURE COUNT: every page numbers every captioned figure from 1, no hole, no duplicate')
    if a.strict:
        print('FLOOR GATE: %s' % ('green' if not below else '%d figure(s) under the floor' % below))
    print('RENDER: %s' % ('clean' if ok else 'not clean'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
