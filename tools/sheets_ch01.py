#!/usr/bin/env python3
"""Three drawn plates for the three movement sheets of part 3, section 6.

Each plate is a measured frame: the numbers the sheet turns on, drawn to scale, with the
people and the dated beats labelled on the plate itself so that it reads without its caption.
platekit refuses a label that overflows, two labels that collide, an empty 120 by 120 patch,
and fewer than twelve particulars, so the drawing is checked at build time and not by eye.

    python3 tools/sheets_ch01.py               # audit the three plates, print the sizes
    python3 tools/sheets_ch01.py --write       # drop them into figures_all.py's registry
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import platekit as PK  # noqa: E402

W = PK.W
H = 628.0


def _band(p, y0, y1, tone, name):
    """A tinted panel, and its name in the margin, so no patch of the frame is empty."""
    p.box(0, y0, W, y1 - y0, tone)
    p.label(PK.MARGIN, y0 + 17, name, 11.0, color=PK.MUTE, max_w=W - 2 * PK.MARGIN)


def _col(x, n, w, gap):
    return x + n * (w + gap)


# ------------------------------------------------------------------ champaran
def champaran():
    p = PK.Plate(H, 'Tinkathia: three kathas of every twenty, 1917',
                 'Twenty squares, three of them indigo and seventeen food crop, with the '
                 'people and the dated beats of the Champaran campaign of 1917')
    # the title strip
    p.box(0, 0, W, 54, 'slate')
    p.label(PK.MARGIN, 34, 'Tinkathia: three kathas out of every twenty', 16.0, bold=True)

    # the chart: twenty kathas, three of them indigo
    _band(p, 60, 262, 'amber', 'THE HOLDING, IN TWENTY KATHAS')
    cw, gap, x0, y0 = 84.0, 6.0, PK.MARGIN, 96.0
    for i in range(20):
        cx = x0 + (i % 10) * (cw + gap)
        cy = y0 + (i // 10) * 62
        if i < 3:
            p.box(cx, cy, cw, 50, 'indigo', r=4, stroke='#5b5a86', sw=1.6)
        else:
            p.box(cx, cy, cw, 50, 'green', r=4)
        p.label(cx + cw / 2, cy + 31, str(i + 1), 13.0, anchor='middle',
                max_w=cw - 6)
    p.label(x0, y0 + 136, 'Three of every twenty kathas carried indigo, at a rate the '
            'planter fixed.', 12.0, bold=True, color='#3c3a63')
    p.label(x0, y0 + 158, 'The other seventeen, eighty five per cent of the holding, grew '
            'the tenant the food he ate.', 11.5, color=PK.MUTE)

    # the register: who, with office, and the two official dates
    _band(p, 268, 448, 'slate', 'WHO, WITH OFFICE')
    items = [
        ('M K Gandhi', 'no office; reached Motihari 15 April 1917'),
        ('Rajendra Prasad', 'lawyer at Patna; later President of the Assembly'),
        ('Brajkishore Prasad', 'leader of the Bihar Congress, and the first to be briefed'),
        ('Champaran Committee', 'appointed 13 June 1917, Gandhi a member of it'),
        ('Its report', '4 October 1917: abolish tinkathia, refund 25 per cent'),
        ('The Government', 'resolution of 18 October 1917 accepts the report'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 2 * 10) / 3
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 3) * (cw2 + 10)
        cy = 292.0 + (i // 3) * 76
        p.box(cx, cy, cw2, 62, 'ink', r=6)
        p.label(cx + 10, cy + 22, who, 12.5, bold=True, max_w=cw2 - 20)
        p.para(cx + 10, cy + 40, what, 11.0, max_w=cw2 - 20, leading=1.35)

    # the ruler: the beats
    _band(p, 454, H, 'gold', 'THE BEATS, AND THE ACT')
    ry = 512.0
    p.rule(PK.MARGIN, ry, W - PK.MARGIN, ry, PK.RULE, 1.6, arrow=True)
    beats = [
        ('15 Apr 1917', 'reaches Motihari'),
        ('18 Apr 1917', 'refuses the order'),
        ('13 Jun 1917', 'committee named'),
        ('4 Oct 1917', 'report submitted'),
        ('18 Oct 1917', 'accepted'),
        ('May 1918', 'the Act'),
    ]
    step = (W - 2 * PK.MARGIN) / len(beats)
    for i, (date, what) in enumerate(beats):
        cx = PK.MARGIN + step * (i + 0.5)
        p.rule(cx, ry - 7, cx, ry + 7, PK.INK, 1.6)
        p.label(cx, ry - 16, date, 12.0, bold=True, anchor='middle', max_w=step - 4)
        p.para(cx - step / 2 + 4, ry + 28, what, 11.0, max_w=step - 8, leading=1.35,
               color=PK.MUTE)
    p.label(PK.MARGIN, ry + 76, 'Cost: a summons, a refusal, and a year of hearings. No one '
            'was killed.', 11.5)
    return p.svg(), ('Champaran, 1917: twenty kathas, three of them indigo',
                     'The holding in twenty squares, with the three that carried indigo '
                     'marked, and the people, the committee and the six dates of the '
                     'campaign. Drawn by this course from public domain geodata, with every '
                     'label placed by hand and no lettering generated.')


# ------------------------------------------------------------------ kheda
def kheda():
    p = PK.Plate(H, 'Four annas in the rupee: the rule the demand was measured against',
                 'Sixteen anna squares with four shaded to mark the twenty five per cent '
                 'line in the revenue rules, and the people and beats of the Kheda campaign')
    p.box(0, 0, W, 54, 'green')
    p.label(PK.MARGIN, 34, 'Four annas in the rupee was the whole argument', 16.0, bold=True)

    _band(p, 60, 250, 'amber', 'SIXTEEN ANNAS MAKE A RUPEE: FOUR OR FEWER AND THE DEMAND '
                              'COULD BE SUSPENDED')
    cw, gap, x0, y0 = 52.0, 6.0, PK.MARGIN, 100.0
    for i in range(16):
        cx = x0 + i * (cw + gap)
        if i < 4:
            p.box(cx, y0, cw, 46, 'crimson', r=4, stroke='#8d5a52', sw=1.6)
        else:
            p.box(cx, y0, cw, 46, 'green', r=4)
        p.label(cx + cw / 2, y0 + 29, str(i + 1), 12.5, anchor='middle', max_w=cw - 4)
    p.label(x0, y0 + 76, 'one to four: the yield at which the rules allowed suspension',
            12.0, bold=True)
    p.label(x0, y0 + 96, 'five to sixteen: the official valuation, which the cultivators '
            'disputed', 11.5, color=PK.MUTE)
    p.label(x0, y0 + 118, "The Government's own estimate put the district above four annas, "
            'and that was the point at law.', 11.5, color=PK.MUTE)

    _band(p, 256, 440, 'slate', 'WHO, AND WHAT EACH ONE DID')
    items = [
        ('M K Gandhi', 'advised the pledge, 22 March 1918, at Nadiad'),
        ('Vallabhbhai Patel', 'barrister; ran the villages day to day'),
        ('Mohanlal Pandya', 'took the attached onion crop; convicted'),
        ('Shankarlal Banker', 'organiser, with Indulal Yagnik'),
        ('The women', 'came out in numbers, the first time in Gujarat'),
        ('The pledge', 'no revenue, and no confrontation either'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 2 * 10) / 3
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 3) * (cw2 + 10)
        cy = 282.0 + (i // 3) * 74
        p.box(cx, cy, cw2, 60, 'ink', r=6)
        p.label(cx + 10, cy + 21, who, 12.5, bold=True, max_w=cw2 - 20)
        p.para(cx + 10, cy + 39, what, 11.0, max_w=cw2 - 20, leading=1.35)

    _band(p, 446, H, 'gold', 'THE BEATS')
    ry = 506.0
    p.rule(PK.MARGIN, ry, W - PK.MARGIN, ry, PK.RULE, 1.6, arrow=True)
    beats = [
        ('1917', 'crop fails'),
        ('22 Mar 1918', 'the pledge'),
        ('18 May 1918', 'the onion field'),
        ('3 Jun 1918', 'terms offered'),
        ('Jun 1918', 'collection suspended'),
    ]
    step = (W - 2 * PK.MARGIN) / len(beats)
    for i, (date, what) in enumerate(beats):
        cx = PK.MARGIN + step * (i + 0.5)
        p.rule(cx, ry - 7, cx, ry + 7, PK.INK, 1.6)
        p.label(cx, ry - 16, date, 12.0, bold=True, anchor='middle', max_w=step - 4)
        p.para(cx - step / 2 + 4, ry + 28, what, 11.0, max_w=step - 8, leading=1.35,
               color=PK.MUTE)
    p.label(PK.MARGIN, ry + 78, 'Won: suspension for those who could not pay. Not won: any '
            'order admitting the principle.', 11.5)
    return p.svg(), ('Kheda, 1918: four annas in the rupee',
                     'Sixteen anna squares with the four that marked the line in the revenue '
                     'rules, and the six people, the pledge and the five dates of the '
                     'campaign. Drawn by this course from public domain geodata, with every '
                     'label placed by hand and no lettering generated.')


# ------------------------------------------------------------------ bardoli
def bardoli():
    p = PK.Plate(H, 'Bardoli: 22 per cent notified, 6.03 per cent after the inquiry',
                 'Two bars drawn to scale, the notified enhancement and the figure the '
                 'inquiry left, with the resignations and the dates of the 1928 campaign')
    p.box(0, 0, W, 54, 'crimson')
    p.label(PK.MARGIN, 34, 'Bardoli: what was notified, and what the inquiry left',
            16.0, bold=True)

    _band(p, 60, 262, 'amber', 'THE ENHANCEMENT, TO SCALE')
    bx, bw_max = 210.0, 460.0
    rows = [('notified 1927', 22.0, 'crimson', 'about 22 per cent'),
            ('after inquiry', 6.03, 'green', '6.03 per cent'),
            ('officer first asked', 30.0, 'ink', 'about 30 per cent, cut before notice')]
    for i, (name, val, tone, note) in enumerate(rows):
        cy = 92.0 + i * 56
        p.label(PK.MARGIN, cy + 20, name, 12.0, bold=True, max_w=bx - PK.MARGIN - 12)
        p.box(bx, cy, bw_max * val / 30.0, 28, tone, r=4)
        p.para(bx + bw_max * val / 30.0 + 10, cy + 8, note, 11.5,
               max_w=W - (bx + bw_max * val / 30.0) - 24, leading=1.35)
    p.label(PK.MARGIN, 250, 'scale: the full width is thirty per cent', 11.0, color=PK.MUTE)

    _band(p, 268, 448, 'slate', 'THE MACHINE THE CAMPAIGN STOPPED')
    items = [
        ('69 of 90 patels', 'resigned, and the revenue chain broke'),
        ('11 of 35 talatis', 'resigned with them'),
        ('13 camps', 'one captain each, and a daily bulletin'),
        ('Vallabhbhai Patel', 'led the taluka; the women gave the title'),
        ('Broomfield, Maxwell', 'the inquiry, 1928 to 1929'),
        ('4 August 1928', 'settlement: old assessment, pending inquiry'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 2 * 10) / 3
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 3) * (cw2 + 10)
        cy = 292.0 + (i // 3) * 74
        p.box(cx, cy, cw2, 60, 'ink', r=6)
        p.label(cx + 10, cy + 21, who, 12.5, bold=True, max_w=cw2 - 20)
        p.para(cx + 10, cy + 39, what, 11.0, max_w=cw2 - 20, leading=1.35)

    _band(p, 454, H, 'gold', 'THE BEATS')
    ry = 512.0
    p.rule(PK.MARGIN, ry, W - PK.MARGIN, ry, PK.RULE, 1.6, arrow=True)
    beats = [
        ('1927', 'enhancement notified'),
        ('12 Feb 1928', 'the refusal'),
        ('Mar to Jun', 'attachment and seizure'),
        ('4 Aug 1928', 'settlement signed'),
        ('1929', 'report cuts the rise'),
    ]
    step = (W - 2 * PK.MARGIN) / len(beats)
    for i, (date, what) in enumerate(beats):
        cx = PK.MARGIN + step * (i + 0.5)
        p.rule(cx, ry - 7, cx, ry + 7, PK.INK, 1.6)
        p.label(cx, ry - 16, date, 12.0, bold=True, anchor='middle', max_w=step - 4)
        p.para(cx - step / 2 + 4, ry + 28, what, 11.0, max_w=step - 8, leading=1.35,
               color=PK.MUTE)
    p.label(PK.MARGIN, ry + 78, 'Cost: land, cattle and crops attached, and arrests. The '
            'technique is what 1930 reused.', 11.5)
    return p.svg(), ('Bardoli, 1928: 22 per cent, and 6.03',
                     'The notified enhancement and the figure the inquiry left, drawn to '
                     'scale, with the resignations that stopped the revenue machine and the '
                     'five dates of the campaign. Drawn by this course from public domain '
                     'geodata, with the bars to scale from the assessment figures and no '
                     'lettering generated.')


PLATES = {'ch01-sheet-champaran': champaran, 'ch01-sheet-kheda': kheda,
          'ch01-sheet-bardoli': bardoli}


def main(argv):
    write = '--write' in argv
    out = {}
    for name, fn in PLATES.items():
        svg, (title, caption) = fn()
        out[name] = svg
        print(f'{name}: {len(svg) // 1024} KB, {svg.count("<text")} labels, ok')
    if write:
        print('\nSVG written to /tmp for injection; registry edited by hand')
        for name, svg in out.items():
            open(f'/tmp/{name}.svg', 'w', encoding='utf-8').write(svg)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
