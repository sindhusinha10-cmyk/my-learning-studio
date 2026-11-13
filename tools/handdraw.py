#!/usr/bin/env python3
"""handdraw: a margin sketch drawn the way a pen draws one in forty five seconds.

A BY HAND block needs a drawing the candidate can reproduce in the answer book,
not a plate for the printed page. Two consequences decide everything here:

  * the lines wobble, because a hand does not draw a straight line, and a model
    that draws a perfect rectangle teaches a candidate to reach for a ruler;
  * the drawing is allowed eight words of label and two numbers, so the text is
    placed by the sketch and measured, never wrapped by the renderer.

The wobble is seeded, so the same sketch comes out the same on every build and a
diff of the page is a diff of the drawing and not of the noise.
"""
import random

INK = '#23211e'
PENCIL = '#6f675c'
RED = '#74383c'
SLATE = '#33475b'
GREEN = '#3e5a4c'
PAPER = '#fdfcf8'
SERIF = "DejaVu Serif,Georgia,serif"


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;'))


def svg(w, h, aria, body):
    """Wrap a sketch. role and aria-label are mandatory: a figure must say what
    relation it shows, and the checker refuses one that does not."""
    defs = (
        '<defs>'
        '<marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{INK}"/></marker>'
        '<marker id="ahr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{RED}"/></marker>'
        '</defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(aria)}">'
            f'<rect width="{w}" height="{h}" fill="{PAPER}"/>{defs}'
            + ''.join(body) + '</svg>')


class Pen:
    """One pen, one page. Every method returns SVG strings, in draw order."""

    def __init__(self, seed=7):
        self.r = random.Random(seed)

    # ------------------------------------------------------------ the strokes
    def stroke(self, pts, colour=INK, width=1.6, dash=None):
        d = [f'M {pts[0][0]:.1f} {pts[0][1]:.1f}']
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            mx = (x1 + x2) / 2 + self.r.uniform(-1.5, 1.5)
            my = (y1 + y2) / 2 + self.r.uniform(-1.5, 1.5)
            d.append(f'Q {mx:.1f} {my:.1f} '
                     f'{x2 + self.r.uniform(-0.7, 0.7):.1f} '
                     f'{y2 + self.r.uniform(-0.7, 0.7):.1f}')
        da = f' stroke-dasharray="{dash}"' if dash else ''
        return (f'<path d="{" ".join(d)}" fill="none" stroke="{colour}" '
                f'stroke-width="{width}"{da}/>')

    def arrow(self, pts, colour=INK, width=1.6, dash=None):
        """The same stroke, headed. The head is a marker so the checker can see
        that the drawing asserts a relation and not just a frame."""
        m = 'ahr' if colour == RED else 'ah'
        d = [f'M {pts[0][0]:.1f} {pts[0][1]:.1f}']
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            mx = (x1 + x2) / 2 + self.r.uniform(-1.5, 1.5)
            my = (y1 + y2) / 2 + self.r.uniform(-1.5, 1.5)
            d.append(f'Q {mx:.1f} {my:.1f} '
                     f'{x2 + self.r.uniform(-0.7, 0.7):.1f} '
                     f'{y2 + self.r.uniform(-0.7, 0.7):.1f}')
        da = f' stroke-dasharray="{dash}"' if dash else ''
        return (f'<path d="{" ".join(d)}" fill="none" stroke="{colour}" '
                f'stroke-width="{width}" marker-end="url(#{m})"{da}/>')

    def box(self, x, y, w, h, label='', size=13, colour=INK, dash=None,
            tint='none'):
        out = [self.stroke([(x, y), (x + w, y), (x + w, y + h), (x, y + h),
                            (x, y)], colour, 1.6, dash)]
        if tint != 'none':
            out.insert(0, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
                          f'fill="{tint}" stroke="none"/>')
        if label:
            out.append(self.at(x + w / 2, y + h / 2 + 5, label, size, colour,
                               'middle'))
        return ''.join(out)

    def at(self, x, y, s, size=13, colour=INK, anchor='start', italic=False):
        a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
        i = ' font-style="italic"' if italic else ''
        return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SERIF}" '
                f'font-size="{size}" fill="{colour}"{a}{i}>{esc(s)}</text>')

    def tick(self, x, y, colour=GREEN, size=14):
        """A hand tick: down stroke, up stroke, no curve."""
        return (self.stroke([(x, y), (x + size * 0.55, y + size * 0.6),
                             (x + size * 1.5, y - size)], colour, 2.0))

    def cross(self, x, y, colour=RED, size=12):
        return (self.stroke([(x, y), (x + size, y + size)], colour, 1.8)
                + self.stroke([(x, y + size), (x + size, y)], colour, 1.8))

    def step(self, x, y, tread, rise, colour=INK):
        """One rung of a staircase: riser then tread, drawn as a pen would."""
        return self.stroke([(x, y), (x, y - rise), (x + tread, y - rise)],
                           colour, 1.8)
