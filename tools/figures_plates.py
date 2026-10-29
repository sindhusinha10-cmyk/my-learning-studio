#!/usr/bin/env python3
"""Room plates and hub plates: the drawing that teaches the room.

The standing instruction of 29 October 2026, from `polity/blueprints/
PLATE-STANDARD-INFO.md`: a plate must show the courtroom, the committee room,
the assembly or the hub where an authority meets its instrument, and it must
carry the articles, the dates and the numbers the examination asks for.

Two layouts live here.

    room_plate(spec)   four zones on one landscape plate, left to right, so the
                       reader's eye walks the procedure: the room, the actors,
                       the question in the words the law uses, the output and the
                       instrument that answered it, then the four boxes a
                       candidate draws by hand.
    hub_plate(spec)    a body at the centre and four spokes, each a fact class
                       with its own numerals: in, clock, out, after.

A spec is a dict of plain data. Nothing is drawn freehand, so the same plate
cannot drift from its own labels, and the label budget in the standard (24 to 40
on a Room plate, 18 to 30 on a Hub plate, at least 6 numerals) is met by the
data rather than by hope. `tools/check_plates.py` is the gate.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figkit as F  # noqa: E402

W = F.W


def _plan_room(x, y, w, h, parts, tones=None):
    """Zone 1: the room, drawn in plan, with each piece of furniture labelled."""
    out = [F.rect(x, y, w, h, '#fbf9f3', F.C['slate'], 6, sw=1.4)]
    # the walls, drawn as a light double line so the plan reads as a room
    out.append(F.rect(x + 7, y + 7, w - 14, h - 14, 'none', F.RULE, 3, sw=1.0))
    out.append(F.rect(x + w * 0.52, y + h - 9, 26, 4, 'white', F.MUTE, 1, sw=1.0))
    for (px, py, pw, ph, label, tone) in parts:
        bx, by = x + px * w, y + py * h
        bw, bh = pw * w, ph * h
        out.append(F.rect(bx, by, bw, bh, F.TINT.get(tone, 'white'),
                          F.C.get(tone, F.MUTE), 3, sw=1.1))
        lines = F.wrap(label, 11.0, bw - 6)[:2]
        for j, ln in enumerate(lines):
            out.append(F.text(bx + bw / 2, by + bh / 2 + 4 + (j - (len(lines) - 1) / 2) * 11,
                              ln, 11.0, F.C.get(tone, F.INK), True, anchor='middle'))
    return out


def room_plate(spec):
    """Four zones and a footer strip, per section 2.1 of the plate standard."""
    pad = 40.0
    title = spec.get('title', '')
    body = []
    top = 78.0

    # ---- zone headings
    ax, aw = pad + 2, 246.0                 # the room
    bx, bw = ax + aw + 16, 312.0            # the actors
    cx = bx + bw + 18
    cw = W - pad - 30 - cx                  # question and output
    body.append(F.text(ax, top, 'ZONE 1 · THE ROOM', 11.0, F.MUTE, True))
    body.append(F.text(bx, top, 'ZONE 2 · THE ACTORS', 11.0, F.MUTE, True))
    body.append(F.text(cx, top, 'ZONE 3 · THE QUESTION', 11.0, F.MUTE, True))

    y0 = top + 10
    # ---- zone 1
    room_h = spec.get('room_h', 300.0)
    body += _plan_room(ax, y0, aw, room_h, spec['room'])
    cap = F.wrap(spec['room_caption'], 11.0, aw)
    for j, ln in enumerate(cap):
        body.append(F.text(ax, y0 + room_h + 16 + j * 13.4, ln, 11.0, F.MUTE, italic=True))
    zone1_bottom = y0 + room_h + 16 + len(cap) * 13.4

    # ---- zone 2, the actors
    ay = y0
    for card in spec['actors']:
        name, office, tone = (card[0], card[1], card[2]) if len(card) == 3 else (card[0], card[1] + '. ' + card[2], card[3])
        power = ''
        nl = F.wrap(name, 11.4, bw - 18, bold=True)[:1]
        ol = F.wrap((office + '. ' + power) if power else office, 11.0, bw - 18)[:2]
        pl = []
        ch = 14 + len(nl) * 14 + len(ol) * 13 + 8
        body.append(F.rect(bx, ay, bw, ch, F.TINT.get(tone, 'white'), F.C.get(tone, F.MUTE), 5, sw=1.1))
        yy = ay + 15
        for ln in nl:
            body.append(F.text(bx + 9, yy, ln, 11.4, F.C.get(tone, F.INK), True))
            yy += 14
        for ln in ol:
            body.append(F.text(bx + 9, yy, ln, 11.0, F.INK))
            yy += 13
        for ln in pl:
            body.append(F.text(bx + 9, yy, ln, 11.0, F.MUTE, italic=True))
            yy += 13
        ay += ch + 7
    zone2_bottom = ay

    # ---- zone 3, the question
    ql = F.wrap(spec['question'], 11.0, cw - 20)
    qh = 30 + len(ql) * 13.6
    body.append(F.rect(cx, y0, cw, qh, F.TINT['gold'], F.C['gold'], 6, sw=1.3))
    body.append(F.text(cx + 10, y0 + 15, spec.get('question_head', 'IN THE WORDS OF THE REFERENCE'),
                       11.0, F.C['gold'], True))
    for j, ln in enumerate(ql):
        body.append(F.text(cx + 10, y0 + 32 + j * 13.6, ln, 11.0, F.INK))

    # ---- zone 4, the output column
    oy = y0 + qh + 14
    body.append(F.text(cx, oy + 2, 'ZONE 4 · WHAT CAME OUT OF IT', 11.0, F.MUTE, True))
    oy += 12
    for (when, what, tone) in spec['output']:
        wl = F.wrap(what, 11.0, cw - 20)
        obh = 24 + len(wl) * 13.6
        body.append(F.rect(cx, oy, cw, obh, F.TINT.get(tone, 'white'), F.C.get(tone, F.MUTE), 5, sw=1.1))
        body.append(F.text(cx + 10, oy + 16, when, 11.4, F.C.get(tone, F.INK), True))
        for j, ln in enumerate(wl):
            body.append(F.text(cx + 10, oy + 30 + j * 13.6, ln, 11.0, F.INK))
        body.append(F.line(cx - 12, oy + obh / 2, cx - 3, oy + obh / 2, F.MUTE, 1.2, arrow=True))
        oy += obh + 7

    bottom = max(zone1_bottom, zone2_bottom, oy)

    # ---- the footer strip
    fy = bottom + 22
    fy += 4
    n = len(spec['footer'])
    gap = 8.0
    bwid = (W - pad - 30 - pad - gap * (n - 1)) / n
    for i, label in enumerate(spec['footer']):
        bxx = pad + 2 + i * (bwid + gap)
        body.append(F.rect(bxx, fy, bwid, 40, 'white', F.C['indigo'], 5, sw=1.2))
        lines = F.wrap(label, 11.0, bwid - 14, bold=True)[:2]
        for j, ln in enumerate(lines):
            body.append(F.text(bxx + bwid / 2, fy + 24 + (j - (len(lines) - 1) / 2) * 12,
                               ln, 11.0, F.C['indigo'], True, anchor='middle'))
        if i:
            body.append(F.line(bxx - gap + 1, fy + 20, bxx - 2, fy + 20, F.MUTE, 1.2, arrow=True))
    h = fy + 40 + 30
    svg = F.frame(h, '\n'.join(body), title, spec.get('aria', title),
                  note=spec.get('note', ''), plate=True)
    return svg, h


def hub_plate(spec):
    """A body at the centre, four spokes, each spoke a fact class with numerals."""
    pad = 40.0
    title = spec.get('title', '')
    body = []
    col_w = 262.0
    lx = pad + 2
    rx = W - pad - 30 - col_w
    mx = lx + col_w + 26
    mw = rx - 26 - mx
    top = 74.0

    def spoke(x, y, head, rows, tone, width=col_w):
        out, lines = [], []
        for label, value in rows:
            ll = F.wrap(label, 11.0, width - 18)[:2]
            vl = F.wrap(value, 11.0, width - 18)[:4]
            lines.append((ll, vl))
        hh = 26 + sum(len(a) * 12.4 + len(b) * 13.4 + 6 for a, b in lines) + 8
        out.append(F.rect(x, y, width, hh, F.TINT.get(tone, 'white'), F.C.get(tone, F.MUTE), 6, sw=1.2))
        out.append(F.text(x + 10, y + 17, head, 11.0, F.C.get(tone, F.INK), True))
        yy = y + 32
        for (ll, vl) in lines:
            for ln in ll:
                out.append(F.text(x + 10, yy, ln, 11.0, F.MUTE, True))
                yy += 12.4
            for ln in vl:
                out.append(F.text(x + 10, yy, ln, 11.0, F.INK))
                yy += 13.4
            yy += 6
        return out, hh

    inb, inh = spoke(lx, top, *spec['spokes']['in'])
    clkb, clkh = spoke(lx, top + inh + 14, *spec['spokes']['clock'])
    outb, outh = spoke(rx, top, *spec['spokes']['out'])
    aftb, afth = spoke(rx, top + outh + 14, *spec['spokes']['after'])

    body += inb + clkb + outb + aftb
    # the centre node
    name, article, lines, tone = spec['centre']
    nl = F.wrap(name, 12.2, mw - 40, bold=True)[:4]
    al = F.wrap(article, 11.0, mw - 24)[:3]
    ll = [F.wrap(x, 11.0, mw - 24)[:5] for x in lines]
    ch = 24 + len(nl) * 15 + len(al) * 13 + sum(len(x) for x in ll) * 13 + 16
    cy = top + 26
    body.append(F.rect(mx, cy, mw, ch, F.TINT.get(tone, 'white'), F.C.get(tone, F.MUTE), 8, sw=1.6))
    yy = cy + 22
    for ln in nl:
        body.append(F.text(mx + 12, yy, ln, 12.2, F.C.get(tone, F.INK), True))
        yy += 15
    yy += 2
    for ln in al:
        body.append(F.text(mx + 12, yy, ln, 11.0, F.INK, True))
        yy += 13
    yy += 4
    for block in ll:
        for ln in block:
            body.append(F.text(mx + 12, yy, ln, 11.0, F.MUTE))
            yy += 13
        yy += 3
    cbot = cy + ch
    mid = cy + ch / 2
    body.append(F.line(lx + col_w + 2, top + inh / 2, mx - 4, top + inh / 2, F.MUTE, 1.4, arrow=True))
    body.append(F.line(lx + col_w + 2, top + inh + 14 + clkh / 2, mx - 4, top + inh + 14 + clkh / 2,
                       F.MUTE, 1.4, arrow=True))
    body.append(F.line(mx + mw + 2, top + inh / 2, rx - 4, top + inh / 2, F.MUTE, 1.4, arrow=True))
    body.append(F.line(mx + mw + 2, top + inh + 14 + clkh / 2, rx - 4, top + inh + 14 + clkh / 2,
                       F.MUTE, 1.4, arrow=True))
    body.append(F.line(mx + mw / 2, cbot + 2, mx + mw / 2, cbot + 22, F.C.get(tone, F.MUTE), 1.6, arrow=True))
    base = max(top + inh + 14 + clkh, top + outh + 14 + afth, cbot + 30)
    for j, ln in enumerate(F.wrap(spec.get('footer', ''), 11.0, W - 140)):
        body.append(F.text(pad + 2, base + 18 + j * 13.4, ln, 11.0, F.MUTE, italic=True))
    h = base + 22 + len(F.wrap(spec.get('footer', ''), 11.0, W - 140)) * 13.4 + 24
    svg = F.frame(h, '\n'.join(body), title, spec.get('aria', title),
                  note=spec.get('note', ''), plate=True)
    return svg, h


# --------------------------------------------------------------- the registry
def build(kind, spec):
    """(title, svg, caption) for one spec, in the shape figures_all wants."""
    svg, _h = (room_plate if kind == 'room' else hub_plate)(spec)
    return spec['title'], svg, spec['caption']


def register(specs):
    """Turn a list of (kind, spec) into the FIGS dict the build reads."""
    out = {}
    for kind, spec in specs:
        key = spec['key']

        def fn(_k=kind, _s=spec):
            return build(_k, _s)
        fn.__name__ = 'plate_' + key.replace('-', '_')
        out[key] = fn
    return out


# the furniture sets, so a room is drawn as furniture and not as words
COURT = [(0.05, 0.04, 0.42, 0.14, 'THE BENCH', 'crimson'),
         (0.56, 0.04, 0.36, 0.14, 'THE REGISTRAR', 'slate'),
         (0.05, 0.38, 0.34, 0.17, 'BAR TABLE', 'indigo'),
         (0.46, 0.36, 0.22, 0.19, 'THE DOCK', 'amber'),
         (0.74, 0.34, 0.21, 0.21, 'WITNESS BOX', 'green'),
         (0.05, 0.68, 0.88, 0.24, 'THE GALLERY', 'gold')]

COMMITTEE = [(0.04, 0.05, 0.50, 0.16, 'THE TABLE', 'indigo'),
             (0.58, 0.05, 0.30, 0.16, 'THE CHAIR', 'crimson'),
             (0.04, 0.35, 0.26, 0.18, 'THE WITNESS', 'amber'),
             (0.34, 0.35, 0.24, 0.18, 'THE CLERK', 'slate'),
             (0.62, 0.33, 0.30, 0.22, 'THE DOOR', 'green'),
             (0.05, 0.66, 0.88, 0.26, 'THE GALLERY', 'gold')]

HOUSE = [(0.30, 0.05, 0.40, 0.15, 'THE CHAIR', 'crimson'),
         (0.04, 0.30, 0.40, 0.17, 'GOVERNMENT BENCH', 'indigo'),
         (0.56, 0.30, 0.40, 0.17, 'OPPOSITION BENCH', 'amber'),
         (0.30, 0.52, 0.40, 0.12, 'THE TABLE', 'slate'),
         (0.04, 0.70, 0.92, 0.14, 'THE GALLERY', 'gold'),
         (0.44, 0.86, 0.16, 0.10, 'THE DOOR', 'green')]

DESK = [(0.04, 0.05, 0.44, 0.15, 'THE VICEROY', 'crimson'),
        (0.54, 0.05, 0.42, 0.15, 'THE SECRETARY', 'slate'),
        (0.04, 0.34, 0.56, 0.18, 'THE TABLE', 'indigo'),
        (0.66, 0.34, 0.30, 0.18, 'THE DEPUTATION', 'amber'),
        (0.04, 0.64, 0.40, 0.18, 'THE PRESS', 'gold'),
        (0.50, 0.64, 0.46, 0.18, 'THE DOOR', 'green')]
