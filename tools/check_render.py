#!/usr/bin/env python3
"""The render gate: the type floor, computed, and the printed figure numbers.

THE FLOOR. A line of SVG text is printed at

    rendered px = font size x display width / viewBox width

and the floor is 11.00 rendered px. Nothing here is eyeballed: the display width
is read from the page's own rules, the viewBox from the svg the text sits in, and
the font size from the element, its style, the nearest group or the svg's own
default, in that order, with the nesting depth reported.

THE DISPLAY WIDTH is the svg's own content box, which is what its viewBox is
scaled into. The book sets its column in rem, so the chain is converted at the
page's root size rather than assumed: html{font-size:19px}, .page{max-width:47rem}
less 3.4rem of side padding, then the svg's own .6rem padding and 1px border come
off, which leaves 739.0px, and a drawing inside a .byhand block is capped at
38rem, which leaves 697.2px. A page that declares no column still falls back to
the 980 convention, and the summary line prints how many pages were read and how
many were assumed, so a run of this tool can never be quoted without that count.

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


ROOT_PX = 16.0


def _css_rules(text):
    """[(selector, declarations)] from every style block, media queries dropped.

    Media queries are removed before parsing, because this tool measures the
    page as a reader's window shows it at the book's own column: a rule that
    applies only below a breakpoint is not the measure, and reading it as one
    would report a width nobody sees.
    """
    out = []
    for block in re.findall(r'<style\b[^>]*>(.*?)</style>', text, re.S):
        block = re.sub(r'/\*.*?\*/', '', block, flags=re.S)
        block = re.sub(r'@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}', '', block, flags=re.S)
        for m in re.finditer(r'([^{}@]+)\{([^{}]*)\}', block):
            out.append((' '.join(m.group(1).split()), m.group(2)))
    return out


def _px(token, root):
    """A CSS length as pixels, converting rem and em at the page's root size."""
    m = re.fullmatch(r'\s*(-?[\d.]+)\s*(px|rem|em)?\s*', token or '')
    if not m:
        return None
    v = float(m.group(1))
    return v * root if (m.group(2) or 'px') in ('rem', 'em') else v


def _shorthand_lr(value, root):
    """The left plus right pixels of a padding or border shorthand."""
    parts = (value or '').split()
    if not parts:
        return 0.0
    if len(parts) == 1:
        return 2 * (_px(parts[0], root) or 0.0)
    if len(parts) in (2, 3):
        return 2 * (_px(parts[1], root) or 0.0)
    return (_px(parts[1], root) or 0.0) + (_px(parts[3], root) or 0.0)


def layout(text):
    """The width a figure inside this page is actually drawn at, and its chain.

    The book sets its column in rem, so a measurement that assumes 980 measures
    a canvas the reader never sees. The chain, read from the page's own rules:

        root        html{font-size:19px}                       the rem's size
        column      .page{max-width:47rem}                     the box
        padding     .page{padding:... 3.4rem ...}              the column inside it
        svg box     figure.fig svg{width:100%;padding:.6rem;border:1px}
        cap         .byhand figure.fig svg{max-width:38rem}    where the page sets one

    and the display a drawing is scaled into is the svg's own content box, which
    is the box the viewBox maps onto. Returns {wide, capped, chain, read}.
    """
    rules = _css_rules(text)
    root, root_how = None, 'no root rule, the browser default'
    for sel, decls in rules:
        if sel.replace(' ', '') in ('html', ':root', 'html,:root', 'html,:root,html'):
            m = re.search(r'font-size:\s*(\d+(?:\.\d+)?)px', decls)
            if m:
                root = float(m.group(1))
                root_how = 'html{font-size:%gpx}' % root
    if root is None:
        root = ROOT_PX
    column, pad_lr, col_how = None, 0.0, ''
    for sel, decls in rules:
        if not re.search(r'(?:^|[\s,>])\.page\s*(?:,|$)', sel + ' '):
            continue
        m = re.search(r'max-width:\s*([^;]+)', decls)
        if not m:
            m = re.search(r'width:\s*([^;]+)', decls)
        if not m:
            continue
        column = _px(m.group(1), root)
        if column is None:
            continue
        pd = re.search(r'padding:\s*([^;}]+)', decls)
        if pd:
            pad_lr = _shorthand_lr(pd.group(1), root)
        else:
            for side in ('padding-left', 'padding-right'):
                m2 = re.search(side + r':\s*([^;}]+)', decls)
                if m2:
                    pad_lr += _px(m2.group(1), root) or 0.0
        col_how = '.page{max-width:%s}' % m.group(1).strip()
        if pad_lr:
            col_how += ' less %gpx of side padding' % pad_lr
        break
    if column is None:
        return {'wide': None, 'capped': None, 'read': False,
                'chain': 'no column rule on the page, so 980 was assumed',
                'chain_capped': 'no column rule on the page, so 980 was assumed',
                'root': root, 'root_how': root_how}
    svg_pad, svg_border, cap = 0.0, 0.0, None
    for sel, decls in rules:
        if 'svg' not in sel:
            continue
        if 'width:100%' in decls.replace(' ', ''):
            m = re.search(r'padding:\s*([^;}]+)', decls)
            if m:
                svg_pad = _shorthand_lr(m.group(1), root)
            m = re.search(r'border:\s*([^;}]+)', decls)
            if m:
                w = re.match(r'\s*([\d.]+)\s*(px|rem)?', m.group(1))
                if w:
                    svg_border = 2 * ((float(w.group(1)) * (root if w.group(2) == 'rem' else 1)))
        if 'max-width' in decls:
            m = re.search(r'max-width:\s*([^;}]+)', decls)
            if m and 'byhand' in sel:
                cap = _px(m.group(1), root)
    wide = column - pad_lr - svg_pad - svg_border
    capped = (cap - svg_pad - svg_border) if cap else None
    chain = ('root %s; %s; the svg\'s own %gpx padding and %gpx border taken off'
             % (root_how, col_how, svg_pad, svg_border))
    chain_capped = chain
    if capped:
        chain_capped = chain + '; the drawing sits in a .byhand block, capped at %gpx' % cap
    return {'wide': wide, 'capped': capped, 'read': True, 'chain': chain,
            'chain_capped': chain_capped, 'root': root, 'root_how': root_how}


def page_display(text):
    """(display width, how it was read) for a page with no .byhand figures."""
    lay = layout(text)
    if not lay['read']:
        return DEFAULT_DISPLAY, 'assumed 980'
    return lay['wide'], 'the page rule'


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


def _own_width(svg):
    """The width in px a drawing declares for itself, or None.

    A facsimile of a sheet or a page is not scaled into the column: it is shown at
    its own size inside a frame that scrolls, because a document drawn to be read
    at eleven pixels is a document whose type cannot shrink to a third of it. Such
    a drawing declares `style="...width:1300px..."` and this reads that number,
    which is then the display the floor is measured against. A drawing that says
    nothing is measured at the page column, as before.
    """
    a = _attrs(re.search(r'^<svg\b[^>]*>', svg, re.S).group(0)) if re.match(r'<svg\b', svg) else {}
    if not a:
        return None
    style = a.get('style', '')
    m = re.search(r'width:\s*([\d.]+)px', style)
    if m:
        return float(m.group(1))
    if a.get('width', '').endswith('px'):
        m = re.match(r'([\d.]+)px', a['width'])
        if m:
            return float(m.group(1))
    return None


def _scale_from(attrs):
    """The scale a transform applies to everything inside it, as one number.

    `scale(k)` and `scale(k, k)` are the shapes this book uses, and a matrix with
    equal x and y scale is read as the same thing. A translate or a rotate does
    not change a type size and is ignored.
    """
    t = attrs.get('transform', '')
    if not t:
        return 1.0
    k = 1.0
    for m in re.finditer(r'scale\(\s*([\d.]+)(?:\s*,\s*([\d.]+))?\s*\)', t):
        k *= float(m.group(1))
    for m in re.finditer(r'matrix\(\s*([\d.-]+)\s*,\s*([\d.-]+)\s*,\s*([\d.-]+)\s*,'
                         r'\s*([\d.-]+)\s*,', t):
        k *= abs(float(m.group(1)))
    return k


def byhand_ranges(text):
    """[(start, end)] of every .byhand block on a page, by element nesting.

    A byhand block is a `<section class="byhand">` in this book, not a div, so
    the scan tracks every block level element and remembers whether the element
    it opened carried the class.
    """
    ranges, stack = [], []
    for m in re.finditer(r'<(/?)(div|section|article)\b([^>]*)>', text):
        if m.group(1):
            if stack:
                start = stack.pop()
                if start is not None:
                    ranges.append((start, m.start()))
        else:
            stack.append(m.start() if 'byhand' in m.group(3) else None)
    for start in stack:
        if start is not None:
            ranges.append((start, len(text)))
    return ranges


def figures(html):
    """[(slug, svg, in_byhand)] for every figure on a built page, in order."""
    spans = byhand_ranges(html)
    for m in re.finditer(r'<figure\b[^>]*>.*?</figure>', html, re.S):
        block = m.group(0)
        slug = re.search(r'data-slug="([^"]+)"', block)
        in_byhand = any(a < m.start() < b for a, b in spans)
        for svg in re.finditer(r'<svg\b.*?</svg>', block, re.S):
            yield (slug.group(1) if slug else 'unnamed', svg.group(0), in_byhand)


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
                stack.append(['svg', _size_from(a), vb, par, depth, _scale_from(a)])
                depth += 1
            continue
        if tag in ('defs', 'marker', 'symbol', 'clipPath'):
            # not drawn inline: the shapes inside are definitions, never a reader's text
            if not selfclose:
                stack.append([tag, None, None, None, depth, 1.0])
            continue
        if tag == 'g':
            if not selfclose:
                stack.append(['g', _size_from(a), None, None, depth, _scale_from(a)])
            continue
        if tag in ('text', 'tspan'):
            size = _size_from(a)
            vb = None
            par = 'xMidYMid meet'
            inner = False
            k = _scale_from(a)
            for frame in reversed(stack):
                if frame[0] in ('defs', 'marker', 'symbol', 'clipPath'):
                    inner = True
                    break
                if size is None and frame[1] is not None:
                    size = frame[1]
                if vb is None and frame[0] == 'svg':
                    vb = frame[2]
                    par = frame[3]
                k *= frame[5] if len(frame) > 5 else 1.0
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
            out.append((label[:48], size * k, vb, len([f for f in stack if f[0] == 'svg']) - 1))
    return out, unmeasured


def page_figures(text):
    """([(slug, svg, display, in_byhand)], layout) for one built page.

    The display is resolved per figure, because a page can cap one figure and not
    another: `.byhand figure.fig svg{max-width:38rem}` binds only inside a byhand
    block, and a drawing's rendered width is its own svg content box.
    """
    lay = layout(text)
    out = []
    for slug, svg, in_byhand in figures(text):
        own = _own_width(svg)
        if own:
            disp = own
        elif not lay['read']:
            disp = DEFAULT_DISPLAY
        elif in_byhand and lay['capped']:
            disp = lay['capped']
        else:
            disp = lay['wide']
        out.append((slug, svg, disp, in_byhand))
    return out, lay


def floor_scan(book=BOOK, verbose=True):
    pages = sorted(glob.glob(os.path.join(book, '*.html')))
    if not pages:
        print('check_render.py: no page under %s' % book)
        return None
    rows, total_figs, total_runs, below, unmeasured = [], 0, 0, 0, 0
    figs_below, fig_rows = 0, []
    figs_in_units = 0
    scanned, assumed, measures = 0, [], {}
    for path in pages:
        name = os.path.basename(path)[:-5]
        text = open(path, encoding='utf-8').read()
        if not is_content_page(name, text):
            continue
        scanned += 1
        figs, lay = page_figures(text)
        if not lay['read']:
            assumed.append(name)
        for slug, svg, display, in_byhand in figs:
            total_figs += 1
            why = lay['chain_capped'] if (in_byhand and lay['capped']) else lay['chain']
            measures.setdefault(round(display, 1), {'pages': set(), 'figures': 0, 'why': why})
            measures[round(display, 1)]['pages'].add(name)
            measures[round(display, 1)]['figures'] += 1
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
                              'display=%.1f  viewBox=%.0f%s%s'
                              % (name, slug, label, rendered, display, vb,
                                 '  depth=%d' % (depth + 1) if depth else '',
                                 '  assumed 980' if not lay['read'] else ''))
            # the same lines read against the drawing's own units, which is the
            # convention the sheet's 71 was counted under: a size under 11 on a
            # canvas equal to the viewBox. Scored here only so a report can quote
            # both numbers from one command, never as the gate.
            if any(size < FLOOR - 0.005 for _l, size, _vb, _d in runs):
                figs_in_units += 1
            if any_below:
                figs_below += 1
                fig_rows.append((name, slug, len(runs)))
    if verbose:
        print()
        print('check_render.py: %d figures, %d text runs, %d below %.2f, %d unmeasured, exit %d'
              % (total_figs, total_runs, below, FLOOR, unmeasured, 1 if (below or unmeasured) else 0))
        print('check_render.py: %d figure(s) carry at least one line under the floor; '
              'the rewrites are R8' % figs_below)
        print('check_render.py: display width read from the page\'s own rules on %d of %d '
              'content page(s), assumed 980 on %d; %d of %d figures under the floor'
              % (scanned - len(assumed), scanned, len(assumed), figs_below, total_figs))
        print('check_render.py: %d figure(s) carry a line under 11.00 read against their own '
              'units, the canvas equal to the viewBox; the gate scores the page measure above, '
              'and the sheet\'s earlier 71 was this count' % figs_in_units)
        for d in sorted(measures, reverse=True):
            m = measures[d]
            print('  display %.1fpx on %d page(s) and %d figure(s): %s'
                  % (d, len(m['pages']), m['figures'], m['why']))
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


def _scan_one(fixture):
    """floor_scan on one fixture in a directory of its own."""
    tmp = tempfile.mkdtemp(prefix='render-selftest-')
    shutil.copy(fixture, tmp)
    got = floor_scan(tmp, verbose=False)
    shutil.rmtree(tmp, ignore_errors=True)
    return got


def selftest():
    """Two legs: the floor catches a small line, and rem is converted, not assumed.

    Leg one is a page with no styling, so the 980 convention applies and a 9px
    line fails where a 14px line passes. Leg two carries the book's own rules and
    proves the arithmetic: the column is 47rem at a 19px root, so the drawing is
    scaled into 739.0px, and an 11 unit line that passes at an assumed 980 fails
    there. A tool that assumed 980 would pass leg two, which is the defect this
    leg exists to catch.
    """
    ok = True
    fixture = os.path.join(FIXTURES, 'render-two-sizes.html')
    if not os.path.exists(fixture):
        print('check_render.py: the fixture is missing at %s' % fixture)
        return 2
    got = _scan_one(fixture)
    if got is None:
        return 2
    rows, figs, runs, below, unmeasured, figs_below = got
    print('SELFTEST fixture: %d figure(s), %d text run(s), %d below the floor, %d unmeasured'
          % (figs, runs, below, unmeasured))
    for r in rows:
        print('  %s  label="%s"  size=%s' % (r[6], r[2], r[3]))
    ok1 = below == 1 and unmeasured == 0 and figs == 1
    print('SELFTEST leg one:', 'the 9px line is caught and the 14px line passes, one failure '
          'and no more' if ok1 else 'DOES NOT DISCRIMINATE')

    rem = os.path.join(FIXTURES, 'render-rem-column.html')
    if not os.path.exists(rem):
        print('check_render.py: the rem fixture is missing at %s' % rem)
        return 2
    got = _scan_one(rem)
    if got is None:
        return 2
    rows, figs, runs, below, unmeasured, figs_below = got
    display = rows[0][4] if rows else None
    print('SELFTEST rem column: display %s, %d figure(s), %d text run(s), %d below the floor'
          % ('%.1f' % display if display else 'unread', figs, runs, below))
    for r in rows:
        print('  %s  label="%s"  size=%s  display=%s' % (r[6], r[2], r[3], r[4]))
    ok2 = display is not None and abs(display - 739.0) < 0.1 and below == 1 and figs == 1
    print('SELFTEST leg two:', "the rem column is read as 739.0px and the 11 unit line that "
          "passes at 980 is caught" if ok2 else 'DOES NOT DISCRIMINATE: the rem was not converted')
    grp = os.path.join(FIXTURES, 'render-scaled-group.html')
    if not os.path.exists(grp):
        print('check_render.py: the scale fixture is missing at %s' % grp)
        return 2
    got = _scan_one(grp)
    if got is None:
        return 2
    rows, figs, runs, below, unmeasured, figs_below = got
    print('SELFTEST scaled group: %d figure(s), %d text run(s), %d below the floor'
          % (figs, runs, below))
    for r in rows:
        print('  %s  label="%s"  size=%s' % (r[6], r[2], r[3]))
    ok3 = below == 1 and figs == 1 and 'outside the group' in (rows[0][2] if rows else '')
    print('SELFTEST leg three:', 'the type inside scale two is measured at twice its size and the '
          'line outside it is caught' if ok3 else 'DOES NOT READ THE TRANSFORM')

    own = os.path.join(FIXTURES, 'render-own-width.html')
    if not os.path.exists(own):
        print('check_render.py: the own width fixture is missing at %s' % own)
        return 2
    got = _scan_one(own)
    if got is None:
        return 2
    rows, figs, runs, below, unmeasured, figs_below = got
    print('SELFTEST own width: %d figure(s), %d text run(s), %d below the floor'
          % (figs, runs, below))
    for r in rows:
        print('  %s  label="%s"  size=%s  display=%s' % (r[6], r[2], r[3], r[4]))
    ok4 = below == 1 and figs == 2 and 'at the column' in (rows[0][2] if rows else '')
    print('SELFTEST leg four:', 'a drawing that declares its own width is measured at it, and the '
          'one that declares nothing is measured at the column' if ok4
          else 'DOES NOT READ THE DECLARED WIDTH')
    print('SELFTEST:', 'the floor measures the page as it is drawn, not a canvas it assumed'
          if (ok1 and ok2 and ok3 and ok4) else 'THE GATE DOES NOT DISCRIMINATE')
    return 0 if (ok1 and ok2 and ok3 and ok4) else 1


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
