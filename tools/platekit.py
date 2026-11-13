#!/usr/bin/env python3
"""The plate grammar: a measured frame in which a figure must earn its space.

A plate is not an illustration of a paragraph. It is the paragraph, redrawn, with the
sentence deleted. That makes three things non-negotiable, and this module is where they
are enforced rather than remembered:

  1. **Measured labels.** Every label is measured against real DejaVu Sans advance widths
     before it is drawn. A label that does not fit its band is an error at build time, not
     a discovery at inspection time. Hand-written SVG text does not wrap, so a label that
     is too long is not merely ugly, it is wrong: it runs across its neighbour.
  2. **No collision.** Label boxes are compared pairwise. Two labels that overlap are
     refused. So is a label that leaves the frame.
  3. **No empty patch.** The drawing is cut into a 120 by 120 grid and every cell must be
     touched by something. A plate that leaves a quarter of itself blank has not earned
     the space it took from the prose.

The four bands are the ones stated in the revision brief, on a 980 frame:

    clause   110   a quoted clause, with its number in the margin
    chart    250   a map or a chart, the widest kind
    register 165   a list of particulars, three or four columns
    ruler    160   a dated ruler, one line of time

A plate must carry at least twelve particulars: a fact, a date, a number, a name. Fewer
than twelve means the plate is an ornament and belongs in prose, not in a band.

Run the self test with `python3 tools/platekit.py --test`.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nodash  # noqa: E402  a plate may carry no dash either

W = 980.0
MARGIN = 26.0
MIN_FONT = 11.0          # house floor, the same one figkit enforces
GRID = 120.0             # the empty-patch test

BANDS = {'clause': 110.0, 'chart': 250.0, 'register': 165.0, 'ruler': 160.0}

INK = '#23211e'
MUTE = '#6f675c'
RULE = '#cdc4b4'
PAPER = '#faf7f0'
TINT = {'ink': '#f1ece1', 'amber': '#f6ecd2', 'indigo': '#e7e6ef',
        'green': '#e6efe4', 'crimson': '#f4e3e0', 'gold': '#f6efdc', 'slate': '#e9ecef'}

FAMILY = 'DejaVu Sans, Segoe UI, Roboto, Helvetica, Arial, sans-serif'

# Advance widths in em, measured from DejaVu Sans and DejaVu Sans Bold at 400px and
# divided down. Regenerate with tools/platekit.py --remeasure if the face ever changes.
_ADV_REGULAR = {' ': 0.3175, '!': 0.4, '"': 0.46, '#': 0.8375, '$': 0.6375, '%': 0.95, '&': 0.78, "'": 0.275, '(': 0.39, ')': 0.39, '*': 0.5, '+': 0.8375, ',': 0.3175, '-': 0.36, '.': 0.3175, '/': 0.3375, '0': 0.6375, '1': 0.6375, '2': 0.6375, '3': 0.6375, '4': 0.6375, '5': 0.6375, '6': 0.6375, '7': 0.6375, '8': 0.6375, '9': 0.6375, ':': 0.3375, ';': 0.3375, '<': 0.8375, '=': 0.8375, '>': 0.8375, '?': 0.53, '@': 1.0, 'A': 0.685, 'B': 0.685, 'C': 0.6975, 'D': 0.77, 'E': 0.6325, 'F': 0.575, 'G': 0.775, 'H': 0.7525, 'I': 0.295, 'J': 0.295, 'K': 0.655, 'L': 0.5575, 'M': 0.8625, 'N': 0.7475, 'O': 0.7875, 'P': 0.6025, 'Q': 0.7875, 'R': 0.695, 'S': 0.635, 'T': 0.61, 'U': 0.7325, 'V': 0.685, 'W': 0.99, 'X': 0.685, 'Y': 0.61, 'Z': 0.685, '[': 0.39, '\\': 0.3375, ']': 0.39, '^': 0.8375, '_': 0.5, '`': 0.5, 'a': 0.6125, 'b': 0.635, 'c': 0.55, 'd': 0.635, 'e': 0.615, 'f': 0.3525, 'g': 0.635, 'h': 0.635, 'i': 0.2775, 'j': 0.2775, 'k': 0.58, 'l': 0.2775, 'm': 0.975, 'n': 0.635, 'o': 0.6125, 'p': 0.635, 'q': 0.635, 'r': 0.41, 's': 0.52, 't': 0.3925, 'u': 0.635, 'v': 0.5925, 'w': 0.8175, 'x': 0.5925, 'y': 0.5925, 'z': 0.525, '{': 0.6375, '|': 0.3375, '}': 0.6375, '~': 0.8375, '‘': 0.3175, '’': 0.3175, '“': 0.5175, '”': 0.5175, '·': 0.3175, '•': 0.59, ' - ': 1.0, '-': 0.5, '₹': 0.6375, '°': 0.5}

_ADV_BOLD = {' ': 0.3475, '!': 0.455, '"': 0.52, '#': 0.8375, '$': 0.695, '%': 1.0025, '&': 0.8725, "'": 0.305, '(': 0.4575, ')': 0.4575, '*': 0.5225, '+': 0.8375, ',': 0.38, '-': 0.415, '.': 0.38, '/': 0.365, '0': 0.695, '1': 0.695, '2': 0.695, '3': 0.695, '4': 0.695, '5': 0.695, '6': 0.695, '7': 0.695, '8': 0.695, '9': 0.695, ':': 0.4, ';': 0.4, '<': 0.8375, '=': 0.8375, '>': 0.8375, '?': 0.58, '@': 1.0, 'A': 0.775, 'B': 0.7625, 'C': 0.735, 'D': 0.83, 'E': 0.6825, 'F': 0.6825, 'G': 0.82, 'H': 0.8375, 'I': 0.3725, 'J': 0.3725, 'K': 0.775, 'L': 0.6375, 'M': 0.995, 'N': 0.8375, 'O': 0.85, 'P': 0.7325, 'Q': 0.85, 'R': 0.77, 'S': 0.72, 'T': 0.6825, 'U': 0.8125, 'V': 0.775, 'W': 1.1025, 'X': 0.77, 'Y': 0.725, 'Z': 0.725, '[': 0.4575, '\\': 0.365, ']': 0.4575, '^': 0.8375, '_': 0.5, '`': 0.5, 'a': 0.675, 'b': 0.715, 'c': 0.5925, 'd': 0.715, 'e': 0.6775, 'f': 0.435, 'g': 0.715, 'h': 0.7125, 'i': 0.3425, 'j': 0.3425, 'k': 0.665, 'l': 0.3425, 'm': 1.0425, 'n': 0.7125, 'o': 0.6875, 'p': 0.715, 'q': 0.715, 'r': 0.4925, 's': 0.595, 't': 0.4775, 'u': 0.7125, 'v': 0.6525, 'w': 0.925, 'x': 0.645, 'y': 0.6525, 'z': 0.5825, '{': 0.7125, '|': 0.365, '}': 0.7125, '~': 0.8375, '‘': 0.38, '’': 0.38, '“': 0.6575, '”': 0.6575, '·': 0.38, '•': 0.64, ' - ': 1.0, '-': 0.5, '₹': 0.695, '°': 0.5}


def measure(s, size=12.0, bold=False):
    """Rendered width of `s` in px at `size`. Unknown glyphs are charged at 0.75 em."""
    tbl = _ADV_BOLD if bold else _ADV_REGULAR
    em = 0.0
    for ch in s:
        em += tbl.get(ch, 0.75)
    # resvg applies kerning, which is almost always negative; the small margin keeps the
    # estimate on the safe side of the box it has to fit into.
    return em * size * 1.012


def fits(s, size, max_w, bold=False):
    return measure(s, size, bold) <= max_w


def fit_size(s, max_w, start=13.0, floor=MIN_FONT, bold=False):
    """Largest size at or below `start` that fits `max_w`, or None below the floor."""
    size = start
    while size >= floor:
        if fits(s, size, max_w, bold):
            return size
        size -= 0.5
    return None


def wrap(s, size, max_w, bold=False):
    """Greedy wrap to `max_w`. Raises if a single word cannot fit, because a word that
    cannot fit is the author's problem, not the renderer's."""
    words, lines, cur = s.split(), [], ''
    for wd in words:
        trial = (cur + ' ' + wd).strip()
        if not cur or fits(trial, size, max_w, bold):
            cur = trial
        else:
            lines.append(cur)
            cur = wd
        if not fits(cur, size, max_w, bold):
            raise ValueError('plate: the word %r does not fit %.0fpx at %.1fpx'
                             % (cur, max_w, size))
    if cur:
        lines.append(cur)
    return lines


class Plate:
    """A frame that refuses to hold a bad drawing.

    Everything drawn is registered, so `audit()` can answer three questions the brief
    asks of every plate: does anything overflow, does anything collide, is any 120 by
    120 patch empty. `svg()` refuses to return a drawing that fails any of them.
    """

    def __init__(self, height, title='', aria='', note='', w=W):
        self.w, self.h = float(w), float(height)
        self.title, self.aria, self.note = title, aria, note
        self.parts = []       # svg fragments
        self.labels = []      # (x0, y0, x1, y1, text)
        self.boxes = []       # (x0, y0, x1, y1)
        self.particulars = []

    # ---- drawing -----------------------------------------------------------
    def box(self, x, y, w, h, tone='ink', r=8.0, stroke=RULE, sw=1.2):
        self.parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                          f'rx="{r:.1f}" fill="{TINT.get(tone, TINT["ink"])}" '
                          f'stroke="{stroke}" stroke-width="{sw}"/>')
        self.boxes.append((x, y, x + w, y + h))

    def rule(self, x1, y1, x2, y2, color=RULE, sw=1.2, arrow=False):
        a = ' marker-end="url(#parrow)"' if arrow else ''
        self.parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                          f'stroke="{color}" stroke-width="{sw}"{a}/>')
        self.boxes.append((min(x1, x2) - 1, min(y1, y2) - 1, max(x1, x2) + 1, max(y1, y2) + 1))

    def boxed(self, x, y, w, h, cap, size=11.5, tone='ink'):
        """A particular in a box: the register band's unit."""
        self.box(x, y, w, h, tone)
        self.label(x + 8, y + h / 2 + size * 0.36, cap, size, max_w=w - 16)

    def label(self, x, y, s, size=12.0, bold=False, anchor='start', max_w=None,
              color=INK, particular=False):
        """Draw a measured label. `y` is the baseline, as in SVG."""
        if ' - ' in s or '-' in s:
            raise ValueError('plate: a label may not carry a dash: %r' % s)
        if size < MIN_FONT:
            raise ValueError('plate: %.1fpx is below the %.0fpx floor: %r'
                             % (size, MIN_FONT, s))
        if max_w is None:
            max_w = self.w - MARGIN - x
        if not fits(s, size, max_w, bold):
            raise ValueError('plate: label overflows %.0fpx at %.1fpx: %r (%.1fpx)'
                             % (max_w, size, s, measure(s, size, bold)))
        wpx = measure(s, size, bold)
        x0 = x if anchor == 'start' else (x - wpx if anchor == 'end' else x - wpx / 2)
        b = ' font-weight="600"' if bold else ''
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FAMILY}" '
                          f'font-size="{size}"{b} fill="{color}">{_esc(s)}</text>')
        self.labels.append((x0, y - size * 0.80, x0 + wpx, y + size * 0.22, s))
        if particular or re.search(r'\d', s):
            self.particulars.append(s)
        return size

    def para(self, x, y, s, size=11.5, max_w=300, color=INK, leading=1.5, bold=False):
        """A wrapped block. Returns the y after the last line."""
        for i, line in enumerate(wrap(s, size, max_w, bold)):
            self.label(x, y + i * size * leading, line, size, bold, color=color)
        return y + (len(wrap(s, size, max_w, bold)) - 1) * size * leading

    # ---- the audit ---------------------------------------------------------
    def audit(self):
        problems = []
        for (x0, y0, x1, y1, s) in self.labels:
            if x0 < 0 or x1 > self.w or y0 < 0 or y1 > self.h:
                problems.append('outside the frame: %r' % s)
        L = self.labels
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                a, b = L[i], L[j]
                ox = min(a[2], b[2]) - max(a[0], b[0])
                oy = min(a[3], b[3]) - max(a[1], b[1])
                if ox > 1.0 and oy > 1.0:
                    problems.append('collision: %r and %r overlap by %.0fpx'
                                    % (a[4], b[4], min(ox, oy)))
        empty = self.empty_patches()
        if empty:
            problems.append('%d empty 120 by 120 patch(es), first at %s'
                            % (len(empty), empty[0]))
        if len(set(self.particulars)) < 12:
            problems.append('only %d particulars, twelve are required'
                            % len(set(self.particulars)))
        return problems

    def _touch(self, x, y):
        for (a0, b0, a1, b1) in self.boxes:
            if a0 <= x <= a1 and b0 <= y <= b1:
                return True
        for (a0, b0, a1, b1, _s) in self.labels:
            if a0 <= x <= a1 and b0 <= y <= b1:
                return True
        return False

    def empty_patches(self):
        out = []
        # the middle of each cell is sampled, so a rule that merely grazes a corner does
        # not count as content: a patch is full only if something is drawn inside it
        y = 0.0
        while y + GRID <= self.h:
            x = 0.0
            while x + GRID <= self.w:
                if not self._touch(x + GRID / 2, y + GRID / 2):
                    out.append('(%.0f, %.0f)' % (x, y))
                x += GRID
            y += GRID
        return out

    # ---- output ------------------------------------------------------------
    def svg(self, strict=True):
        problems = self.audit()
        if problems and strict:
            raise ValueError('plate refused:\n  ' + '\n  '.join(problems))
        # A sheet is a facsimile of a document and is shown at its own size: at the
        # page column a 980 unit sheet would print its labels at 8.3 pixels, and a
        # facsimile that cannot be read is not a facsimile. Declaring the width puts
        # the sheet in a frame that scrolls and lets one unit print as one pixel,
        # which is what the floor is measured against for a drawing that declares it.
        sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)"', '\n'.join(self.parts))]
        own = bool(sizes) and min(sizes) >= MIN_FONT - 0.005
        style = ('display:block;width:%.0fpx;height:auto' % self.w) if own \
            else 'display:block;width:100%;height:auto'
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" '
                f'role="img" aria-label="{_esc(self.aria or self.title)}" '
                f'data-facsimile="{"own" if own else "column"}" '
                f'style="{style}">'
                f'<rect x="0" y="0" width="{self.w:.0f}" height="{self.h:.0f}" fill="{PAPER}"/>'
                '<defs><marker id="parrow" viewBox="0 0 10 10" refX="8" refY="5" '
                'markerWidth="7" markerHeight="7" orient="auto">'
                f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{RULE}"/></marker></defs>')
        tail = ''
        if self.note:
            tail = self._note_band()
        out = head + '\n' + '\n'.join(self.parts) + '\n' + tail + '</svg>'
        nodash.enforce(out, 'plate %r' % (self.title or 'untitled'))
        return out

    def _note_band(self):
        h = self.h
        lines = wrap(self.note, 11.5, self.w - 2 * MARGIN - 24)
        bh = 16 + len(lines) * 17
        y = h - bh - 10
        self.parts.append(f'<rect x="{MARGIN}" y="{y:.0f}" width="{self.w - 2 * MARGIN:.0f}" '
                          f'height="{bh}" rx="7" fill="{TINT["gold"]}" stroke="{RULE}"/>')
        for i, line in enumerate(lines):
            self.label(MARGIN + 14, y + 22 + i * 17, line, 11.5, color=MUTE,
                       max_w=self.w - 2 * MARGIN - 28)
        return '\n'.join(self.parts[-len(lines) - 1:])


def _esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def band(name, y, label, value, x=0.0, w=W):
    """One ready-made band: its name, its height, and the number it exists to carry."""
    return {'name': name, 'y': y, 'h': BANDS[name], 'label': label, 'value': value,
            'x': x, 'w': w}


# ---------------------------------------------------------------- self test
def _test():
    ok = 0
    # 1. the measured width, against the figure PIL gave for the same string
    # the same string measures 685.97px at 100px in DejaVu Sans; the module adds a
    # 1.2 per cent margin, so the check allows for it and no more
    got = measure('London, 1772', 100.0)
    assert abs(got - 685.97 * 1.012) < 3.0, got
    ok += 1
    # 2. wrap refuses a word that cannot fit
    try:
        wrap('Constantinopolitan', 12.0, 40.0)
    except ValueError:
        ok += 1
    # 3. a label that overflows is refused
    p = Plate(200.0)
    try:
        p.label(10, 40, 'a label that is far too wide for the space it has been given', 12.0,
                max_w=100)
    except ValueError:
        ok += 1
    # 4. a collision is refused
    p = Plate(200.0)
    p.label(10, 40, 'one', 12.0)
    p.label(12, 42, 'two', 12.0)
    assert any('collision' in s for s in p.audit()), p.audit()
    ok += 1
    # 5. an empty patch is found
    p = Plate(240.0, aria='empty on purpose')
    p.label(30, 30, '1793', 12.0)
    assert any('empty' in s for s in p.audit())
    ok += 1
    # 6. a dash inside a label is refused
    p = Plate(240.0)
    try:
        p.label(10, 40, 'one \u2014 two', 12.0)
    except ValueError:
        ok += 1
    # 7. a plate with fewer than twelve particulars is refused
    p = Plate(240.0, aria='t')
    for i in range(4):
        p.box(20 + i * 200, 20, 180, 40, 'ink')
        p.label(30 + i * 200, 45, 'fact %d' % i, 11.5)
    assert any('particulars' in s for s in p.audit())
    ok += 1
    print('platekit self test: %d checks passed' % ok)


if __name__ == '__main__':
    if '--test' in sys.argv:
        _test()
    else:
        print(__doc__)
