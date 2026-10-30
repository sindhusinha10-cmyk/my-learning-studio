#!/usr/bin/env python3
"""The render gate: the type floor, computed, and the printed figure numbers.

THE FLOOR. A line of SVG text is printed at

    rendered px = font size x display width / viewBox width

and the floor is 11.00 rendered px at the book's 980 display. Nothing here is
eyeballed: the display width is read from the page, the viewBox from the svg the
text sits in, and the font size from the element, its style, the nearest group or
the svg's own default, in that order, with the nesting depth reported.

    python3 tools/check_render.py                  the floor; exit 1 if any line is under it
    python3 tools/check_render.py --figures        the figure numbers; exit 1 on a hole,
                                                   a duplicate or an unnumbered figure
    python3 tools/check_render.py --book DIR       another root
    python3 tools/check_render.py --report X.tsv   machine readable rows
    python3 tools/check_render.py --selftest       the fixture with one 14px and one 9px line

Exit 0 clean, 1 a failure was found, 2 the tool could not run. A line that says
only "FAIL" is not a line: every failure prints page, figure, label and the
computed size.

The floor is red today, by design. 71 figures are under it and the rewrites are
R8's, in the order the work order gives. The gate is not wired into --check
while it is red; the figure count gate is, because it is green.
"""
import argparse
import glob
import html as htmllib
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, 'polity', 'book')
FIXTURES = os.path.join(HERE, 'fixtures')
FLOOR = 11.0
DEFAULT_DISPLAY = 980.0

TAG = re.compile(r'<(/?)(svg|g|text|tspan|defs|marker|clipPath|symbol|style|script)\b([^>]*?)(/?)>',
                 re.I)


def is_content_page(name, text):
    """True for a page a reader opens as part of the book.

    index and read are the contents and the reader, and a redirect stub is a
    page that sends a reader somewhere else. Three kinds of file in polity/book
    are not a chapter, and a count that includes them is a count of files.
    """
    if name in ('index', 'read'):
        return False
    return 'http-equiv="refresh"' not in text


def page_display(text):
    """(display width, how it was read) for one built page.

    The book sets no px width on a figure, so the width a reader sees is the
    measure of the column, and the house convention fixes that at 980. A page
    that sets its own width in a rule is believed over the convention.
    """
    m = re.search(r'\.bookbody\s*\{[^}]*max-width:\s*(\d+)px', text)
    if m:
        return float(m.group(1)), 'bookbody max-width'
    m = re.search(r'(?:figure|\.fig)[^{}]*\{[^}]*width:\s*(\d+)px', text)
    if m:
        return float(m.group(1)), 'figure rule'
    return DEFAULT_DISPLAY, 'assumed 980'


def _attrs(s):
    return dict(re.findall(r'([\w:-]+)\s*=\s*"([^"]*)"', s))


def _size_from(attrs):
    for key in ('font-size', 'font_size'):
        if key in attrs:
            m = re.match(r'([\d.]+)', attrs[key])
            if m:
                return float(m.group(1))
    style = attrs.get('style', '')
    m = re.search(r'font-size:\s*([\d.]+)px', style)
    if m:
        return float(m.group(1))
    return None


def figures(html):
    """(slug, svg) for every figure on a built page, in document order."""
    for m in re.finditer(r'<figure\b[^>]*>.*?</figure>', html, re.S):
        block = m.group(0)
        slug = re.search(r'data-slug="([^"]+)"', block)
        for svg in re.finditer(r'<svg\b.*?</svg>', block, re.S):
            yield (slug.group(1) if slug else 'unnamed', svg.group(0))


def text_runs(svg, display):
    """([(label, size, viewbox, depth)], unmeasured) for one drawn figure."""
    out, unmeasured = [], []
    stack = []          # [(tag, size or None, viewbox or None, preserveAspectRatio)]
    depth = 0
    for m in TAG.finditer(svg):
        closing, tag, attrs_s, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        a = _attrs(attrs_s)
        if tag in ('style', 'script'):
            continue
        if closing:
            if stack and stack[-1][0] == tag:
                stack.pop()
                if tag == 'svg':
                    depth = max(0, depth - 1)
            continue
        if tag == 'svg':
            vb = None
            if 'viewBox' in a:
                parts = [float(x) for x in a['viewBox'].split()[:4]] if len(a['viewBox'].split()) == 4 else None
                if parts:
                    vb = parts[2]
            elif 'width' in a:
                w = re.match(r'([\d.]+)', a['width'])
                vb = float(w.group(1)) if w else None
            par = a.get('preserveAspectRatio', 'xMidYMid meet')
            if not selfclose:
                stack.append(['svg', _size_from(a), vb, par, depth])
                depth += 1
            continue
        if tag in ('defs', 'marker', 'symbol', 'clipPath'):
            # not drawn inline: the shapes inside are definitions, never a reader's text
            if not selfclose:
                stack.append([tag, None, None, None, depth])
            continue
        if tag == 'g':
            if not selfclose:
                stack.append(['g', _size_from(a), None, None, depth])
            continue
        if tag in ('text', 'tspan'):
            size = _size_from(a)
            vb = None
            par = 'xMidYMid meet'
            inner = False
            for frame in reversed(stack):
                if frame[0] in ('defs', 'marker', 'symbol', 'clipPath'):
                    inner = True
                    break
                if size is None and frame[1] is not None:
                    size = frame[1]
                if vb is None and frame[0] == 'svg':
                    vb = frame[2]
                    par = frame[3]
            if inner:
                continue
            body = svg[m.end():svg.find('</', m.end())] if tag == 'text' else ''
            label = htmllib.unescape(re.sub(r'<[^>]+>', '', body)).strip()
            if size is None or not vb:
                unmeasured.append((label[:48], 'no font size' if size is None else 'no viewBox'))
                continue
            if par != 'xMidYMid meet':
                unmeasured.append((label[:48], 'unscored: preserveAspectRatio'))
                continue
            out.append((label[:48], size, vb, len([f for f in stack if f[0] == 'svg']) - 1))
    return out, unmeasured


def floor_scan(book=BOOK, verbose=True):
    pages = sorted(glob.glob(os.path.join(book, '*.html')))
    if not pages:
        print('check_render.py: no page under %s' % book)
        return None
    rows, total_figs, total_runs, below, unmeasured = [], 0, 0, 0, 0
    figs_below, fig_rows = 0, []
    assumed, scanned = [], 0
    for path in pages:
        name = os.path.basename(path)[:-5]
        text = open(path, encoding='utf-8').read()
        if not is_content_page(name, text):
            continue
        scanned += 1
        display, how = page_display(text)
        if how.startswith('assumed'):
            assumed.append(name)
        for slug, svg in figures(text):
            total_figs += 1
            runs, un = text_runs(svg, display)
            total_runs += len(runs) + len(un)
            unmeasured += len(un)
            for label, why in un:
                rows.append((name, slug, label, '', display, '', 'UNMEASURED ' + why))
                if verbose:
                    print('UNMEASURED  page=%s  figure=%s  label="%s"  %s'
                          % (name, slug, label, why))
            any_below = False
            for label, size, vb, depth in runs:
                rendered = size * display / vb
                if rendered < FLOOR - 0.005:
                    below += 1
                    any_below = True
                    rows.append((name, slug, label, round(rendered, 2), display, vb, 'BELOW FLOOR'))
                    if verbose:
                        print('BELOW FLOOR  page=%s  figure=%s  label="%s"  size=%.1f  '
                              'display=%.0f  viewBox=%.0f%s%s'
                              % (name, slug, label, rendered, display, vb,
                                 '  depth=%d' % (depth + 1) if depth else '',
                                 '  assumed 980' if how.startswith('assumed') else ''))
            if any_below:
                figs_below += 1
                fig_rows.append((name, slug, len(runs)))
    if verbose:
        print()
        print('check_render.py: %d figures, %d text runs, %d below %.2f, %d unmeasured, exit %d'
              % (total_figs, total_runs, below, FLOOR, unmeasured, 1 if (below or unmeasured) else 0))
        print('check_render.py: %d figure(s) carry at least one line under the floor; '
              'the rewrites are R8' % figs_below)
        print('check_render.py: display width read from a page rule on %d of %d content '
              'page(s); the other %d measured at the assumed 980, because the book sets '
              'its column in rem and this tool converts no rem'
              % (scanned - len(assumed), scanned, len(assumed)))
    return rows, total_figs, total_runs, below, unmeasured, figs_below


def numbering(book=BOOK, verbose=True):
    """The printed figure numbers: 1..n, no hole, no duplicate, none missing."""
    pages = sorted(glob.glob(os.path.join(book, '*.html')))
    if not pages:
        print('check_render.py: no page under %s' % book)
        return None
    bad = 0
    for path in pages:
        name = os.path.basename(path)[:-5]
        text = open(path, encoding='utf-8').read()
        if not is_content_page(name, text):
            continue
        blocks = re.findall(r'<figure\b[^>]*>.*?</figure>', text, re.S)
        nums, unnumbered = [], 0
        for b in blocks:
            m = re.search(r'<span class="fignum">Fig (\d+)</span>', b)
            if m:
                nums.append(int(m.group(1)))
            else:
                unnumbered += 1
        holes = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []
        dupes = sorted({n for n in nums if nums.count(n) > 1})
        problems = []
        if holes:
            problems.append('%d hole(s) at %s' % (len(holes), ', '.join(map(str, holes))))
        if dupes:
            problems.append('%d duplicate(s): %s' % (len(dupes), ', '.join(map(str, dupes))))
        if unnumbered:
            problems.append('%d figure(s) print no number' % unnumbered)
        if problems:
            bad += 1
            print('FIGURE COUNT  page=%s  %s' % (name, '; '.join(problems)))
        elif verbose and nums:
            print('FIGURE COUNT  page=%s  %d figures, numbers 1 to %d, 0 holes, 0 duplicates, '
                  '0 unnumbered' % (name, len(blocks), len(nums)))
    print()
    print('check_render.py --figures: %d page(s) break the count, exit %d'
          % (bad, 1 if bad else 0))
    return bad


def selftest():
    fixture = os.path.join(FIXTURES, 'render-two-sizes.html')
    if not os.path.exists(fixture):
        print('check_render.py: the fixture is missing at %s' % fixture)
        return 2
    # Scan the one fixture in a directory of its own. The fixtures folder also
    # holds the self-containment page, and scanning the folder counted its
    # figures as this fixture's, which made the selftest fail on a good gate.
    tmp = tempfile.mkdtemp(prefix='render-selftest-')
    shutil.copy(fixture, tmp)
    got = floor_scan(tmp, verbose=False)
    shutil.rmtree(tmp, ignore_errors=True)
    if got is None:
        return 2
    rows, figs, runs, below, unmeasured, figs_below = got
    print('SELFTEST fixture: %d figure(s), %d text run(s), %d below the floor, %d unmeasured'
          % (figs, runs, below, unmeasured))
    for r in rows:
        print('  %s  label="%s"  size=%s' % (r[6], r[2], r[3]))
    ok = below == 1 and unmeasured == 0 and figs == 1
    print('SELFTEST:', 'the 9px line is caught and the 14px line passes, one failure and no more'
          if ok else 'THE GATE DOES NOT DISCRIMINATE')
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--report', default='')
    ap.add_argument('--figures', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not os.path.isdir(a.book):
        print('check_render.py: %s is not a directory' % a.book)
        return 2
    if a.figures:
        bad = numbering(a.book)
        return 2 if bad is None else (1 if bad else 0)
    got = floor_scan(a.book)
    if got is None:
        return 2
    rows, figs, runs, below, unmeasured, figs_below = got
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('page\tfigure\tlabel\tsize\tdisplay\tviewBox\tfinding\n')
            for r in rows:
                fh.write('\t'.join(str(x) for x in r) + '\n')
        print('REPORT: %s, %d row(s)' % (a.report, len(rows)))
    return 1 if (below or unmeasured) else 0


if __name__ == '__main__':
    sys.exit(main())
