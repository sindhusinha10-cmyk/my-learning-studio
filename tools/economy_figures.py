#!/usr/bin/env python3
"""Economy figure registry. Tokens in book/src resolve to these."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import figkit as F  # noqa: E402

def _w(s, sz, w, b=False): return F.wrap(s, sz, w, b)
def _t(x, y, s, sz=13, c=F.INK, b=False, a='start', i=False, f=F.FONT):
    return F.text(x, y, s, sz, c, b, a, i, f)
def _p(x, y, s, sz=13, mw=200, c=F.INK, b=False, a='start', ld=1.35):
    return F.para(x, y, s, sz, mw, c, b, a, ld)
def _r(x, y, w, h, fill='white', stroke=F.RULE, r=8, dash=None, sw=1.2):
    return F.rect(x, y, w, h, fill, stroke, r, dash, sw)
def _l(x1, y1, x2, y2, stroke=F.RULE, sw=1.6, dash=None, arrow=False):
    return F.line(x1, y1, x2, y2, stroke, sw, dash, arrow)
def _ar(x1, y1, x2, y2, stroke='#6b6558', sw=1.6):
    return F.rough_arrow(x1, y1, x2, y2, stroke, sw)
def _c(x, y, r, fill=F.INK, sw=1.2, stroke=F.RULE):
    return F.rect(x - r, y - r, r * 2, r * 2, fill, stroke, r=r)
def _box(x, y, w, h, title, body, tone='indigo', size=12.5):
    return F.rough_box(x, y, w, h, F.C[tone], sw=1.2)
def _svg(parts, w=980.0, h=360.0, title='', aria=''):
    return F.frame(h, '\n'.join(parts), title, aria, w=w)
def _cap(title, caption, note=''):
    return title, _svg([], 980, 360, title, aria=caption), caption