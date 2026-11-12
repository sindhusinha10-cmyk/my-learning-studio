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

# The provenance clause. These plates are drawn from dates, offices and figures taken from
# the record; there is no map and no geodata anywhere in them, so the geodata clause that
# stood on the first three was false and is replaced by the one below.
#
# It is defined here and printed nowhere in this file. On 27 October 2026 the auditor counted
# it under six of the six captions in station 3.6, and six times is clutter in the densest
# station in the book. The clause now stands once, in the section note, and the captions end
# on their own fact. Printed from SECTION_NOTE below so that the wording cannot drift.
NODATA = ('Drawn by this course from the dates and figures stated in the sheet; no geodata '
          'and no generated lettering.')


def section_note():
    """The provenance clause, to be printed once in the section that holds the sheets."""
    return NODATA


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
    p.label(x0, y0 + 158, 'The other seventeen kathas, 85 per cent of the holding, grew '
            'the food the tenant ate.', 11.5, color=PK.MUTE)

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
                     'campaign.')


# ------------------------------------------------------------------ kheda
def kheda():
    p = PK.Plate(H, 'Four annas in the rupee: the rule the demand was measured against',
                 'Sixteen anna squares with four shaded to mark the twenty five per cent '
                 'line in the revenue rules, and the people and beats of the Kheda campaign')
    p.box(0, 0, W, 54, 'green')
    p.label(PK.MARGIN, 34, 'A crop below four annas in the rupee was the whole argument', 15.0,
            bold=True)

    _band(p, 60, 250, 'amber', 'SIXTEEN ANNAS MAKE A RUPEE: BELOW FOUR, AND THE DEMAND '
                              'COULD BE SUSPENDED')
    cw, gap, x0, y0 = 52.0, 6.0, PK.MARGIN, 100.0
    for i in range(16):
        cx = x0 + i * (cw + gap)
        if i < 3:
            p.box(cx, y0, cw, 46, 'crimson', r=4, stroke='#8d5a52', sw=1.6)
        elif i == 3:
            # the threshold itself: four annas was outside the rule, so it is marked, not shaded
            p.box(cx, y0, cw, 46, 'gold', r=4, stroke='#8a6f2a', sw=2.0)
        else:
            p.box(cx, y0, cw, 46, 'green', r=4)
        p.label(cx + cw / 2, y0 + 29, str(i + 1), 12.5, anchor='middle', max_w=cw - 4)
    p.label(x0, y0 + 76, 'below four annas: the yield at which the rules allowed suspension',
            12.0, bold=True)
    p.label(x0, y0 + 96, 'four is the threshold itself, outside the rule, and five to sixteen '
            'is the official valuation', 11.5, color=PK.MUTE)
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
    return p.svg(), ('Kheda, 1918: a crop below four annas in the rupee',
                     'Sixteen anna squares, the three below the line that the revenue rules '
                     'allowed to claim suspension and the fourth that marks the threshold '
                     'itself, with the six people, the pledge and the five dates of the '
                     'campaign.')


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
        ('Broomfield', 'judicial officer, the inquiry of 1928 to 1929'),
        ('Maxwell', 'revenue officer, whose revision was challenged'),
        ('4 August 1928', 'settlement: old assessment, pending inquiry'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 3 * 10) / 4
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 4) * (cw2 + 10)
        cy = 288.0 + (i // 4) * 76
        p.box(cx, cy, cw2, 64, 'ink', r=6)
        p.label(cx + 9, cy + 20, who, 12.0, bold=True, max_w=cw2 - 18)
        p.para(cx + 9, cy + 37, what, 11.0, max_w=cw2 - 18, leading=1.3)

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
                     'five dates of the campaign.')




def khilafat():
    p = PK.Plate(H, 'Khilafat and non-cooperation, 1919 to 1922: nineteen months, four boycotts',
                 'The nineteen months from the launch of non-cooperation on 1 August 1920 to '
                 'its withdrawal on 12 February 1922, with the four boycotts, the two '
                 'conferences and the treaty that kept the grievance alive')
    p.box(0, 0, W, 54, 'slate')
    p.label(PK.MARGIN, 34, 'Khilafat and non cooperation: four boycotts, one withdrawal',
            15.0, bold=True)

    _band(p, 60, 250, 'amber', 'NINETEEN MONTHS, ONE CELL TO A MONTH, AUGUST 1920 TO '
                              'FEBRUARY 1922')
    cells = [('Aug', 1920), ('Sep', 1920), ('Oct', 1920), ('Nov', 1920), ('Dec', 1920),
             ('Jan', 1921), ('Feb', 1921), ('Mar', 1921), ('Apr', 1921), ('May', 1921),
             ('Jun', 1921), ('Jul', 1921), ('Aug', 1921), ('Sep', 1921), ('Oct', 1921),
             ('Nov', 1921), ('Dec', 1921), ('Jan', 1922), ('Feb', 1922)]
    cw = (W - 2 * PK.MARGIN - 18 * 3) / 19.0
    y0 = 96.0
    for i, (m, yr) in enumerate(cells):
        cx = PK.MARGIN + i * (cw + 3)
        if i in (0, 18):
            p.box(cx, y0, cw, 46, 'crimson', r=4, stroke='#8d5a52', sw=1.6)
        else:
            p.box(cx, y0, cw, 46, 'green', r=4)
        p.label(cx + cw / 2, y0 + 29, m, 11.5, anchor='middle', max_w=cw - 4)
    for label, first, last in (('1920', 0, 4), ('1921', 5, 16), ('1922', 17, 18)):
        x1 = PK.MARGIN + first * (cw + 3)
        x2 = PK.MARGIN + last * (cw + 3) + cw
        p.rule(x1, y0 + 58, x2, y0 + 58, PK.RULE, 1.4)
        p.label((x1 + x2) / 2, y0 + 76, label, 12.0, bold=True, anchor='middle',
                max_w=(x2 - x1))
    p.label(PK.MARGIN, y0 + 104, 'The programme was four surrenders: titles, the councils, '
            'the courts and the schools, with foreign cloth boycotted.',
            11.5, color=PK.MUTE)
    p.label(PK.MARGIN, y0 + 126, 'Nineteen months, from the launch of 1 August 1920 to the '
            'withdrawal of 12 February 1922 at Bardoli.', 11.5, color=PK.MUTE)

    _band(p, 256, 440, 'slate', 'WHO, AND WHAT EACH ONE DID')
    items = [
        ('Khilafat Day', 'observed 17 October 1919, with shops shut and fasts'),
        ('Delhi conference', '23 and 24 November 1919: Gandhi presides'),
        ('Ali brothers', 'Mohammad Ali and Shaukat Ali, the Khilafat leaders'),
        ('Treaty of Sèvres', '10 August 1920: the terms that kept the grievance alive'),
        ('Nagpur, December 1920', 'the Congress ratifies the programme'),
        ('12 February 1922', 'Bardoli: the working committee withdraws it'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 2 * 10) / 3
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 3) * (cw2 + 10)
        cy = 282.0 + (i // 3) * 74
        p.box(cx, cy, cw2, 60, 'ink', r=6)
        p.label(cx + 10, cy + 21, who, 12.5, bold=True, max_w=cw2 - 20)
        p.para(cx + 10, cy + 39, what, 11.0, max_w=cw2 - 20, leading=1.35)

    _band(p, 446, H, 'gold', 'THE BEATS')
    ry = 508.0
    p.rule(PK.MARGIN, ry, W - PK.MARGIN, ry, PK.RULE, 1.6, arrow=True)
    beats = [
        ('17 Oct 1919', 'Khilafat Day'),
        ('23 Nov 1919', 'Delhi conference'),
        ('1 Aug 1920', 'launched'),
        ('Dec 1920', 'Nagpur ratifies'),
        ('12 Feb 1922', 'withdrawn'),
    ]
    step = (W - 2 * PK.MARGIN) / len(beats)
    for i, (date, what) in enumerate(beats):
        cx = PK.MARGIN + step * (i + 0.5)
        p.rule(cx, ry - 7, cx, ry + 7, PK.INK, 1.6)
        p.label(cx, ry - 16, date, 12.0, bold=True, anchor='middle', max_w=step - 4)
        p.para(cx - step / 2 + 4, ry + 28, what, 11.0, max_w=step - 8, leading=1.35,
               color=PK.MUTE)
    p.label(PK.MARGIN, ry + 78, 'Cost: about thirty thousand arrested in 1921 and 1922, and '
            'Gandhi sentenced to six years on 18 March 1922.', 11.5)
    return p.svg(), ('Khilafat and non-cooperation, 1919 to 1922: nineteen months',
                     'One cell to a month from the launch of 1 August 1920 to the withdrawal '
                     'of 12 February 1922, with the four boycotts, the Delhi conference of '
                     'November 1919 and the six people who ran it.')


# ------------------------------------------------------------------ chauri chaura
def chauri():
    p = PK.Plate(H, 'Chauri Chaura: twenty two policemen, two hundred and twenty five tried',
                 'The numbers of the trial drawn to scale, from the two hundred and twenty '
                 'five charged to the nineteen hanged, with the village, the thana and the '
                 'withdrawal the killing caused')
    p.box(0, 0, W, 54, 'crimson')
    p.label(PK.MARGIN, 34, 'Chauri Chaura: the numbers of the trial, to scale', 15.0,
            bold=True)

    _band(p, 60, 268, 'amber', 'FROM THE VILLAGE TO THE GALLOWS, DRAWN TO SCALE')
    bx, bw_max = 250.0, 470.0
    rows = [('charged', 225, 'ink', '225 brought to trial'),
            ('sentenced to death', 172, 'crimson', '172, on 9 January 1923'),
            ('sentences cut on appeal', 110, 'indigo', '110 commuted, 38 acquitted'),
            ('hanged', 19, 'crimson', '19, between 2 and 11 July 1923')]
    for i, (name, val, tone, note) in enumerate(rows):
        cy = 88.0 + i * 46
        p.label(PK.MARGIN, cy + 18, name, 12.0, bold=True, max_w=bx - PK.MARGIN - 12)
        p.box(bx, cy, bw_max * val / 225.0, 24, tone, r=4)
        p.label(bx + bw_max * val / 225.0 + 10, cy + 17, note, 11.5,
                max_w=W - (bx + bw_max * val / 225.0) - 30)
    p.label(PK.MARGIN, 262, 'The scale: the full width is 225, the number charged. Six of '
            'the accused died in custody before the trial ended.', 11.0, color=PK.MUTE)

    _band(p, 274, 456, 'slate', 'WHAT HAPPENED, AND WHO')
    items = [
        ('4 February 1922', 'a picket at the liquor shop; police beat a volunteer'),
        ('The thana', 'the crowd burned the police station; 22 policemen died'),
        ('Gandhi', 'a five day fast, and the withdrawal on 12 February 1922'),
        ('The trial', 'Gorakhpur sessions, 8 months, 225 accused'),
        ('Allahabad', 'the High Court, 30 April 1923, and Malaviya for the appeal'),
        ('The cost', '19 hanged, 110 transported or imprisoned, one movement ended'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 2 * 10) / 3
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 3) * (cw2 + 10)
        cy = 298.0 + (i // 3) * 74
        p.box(cx, cy, cw2, 60, 'ink', r=6)
        p.label(cx + 10, cy + 21, who, 12.5, bold=True, max_w=cw2 - 20)
        p.para(cx + 10, cy + 39, what, 11.0, max_w=cw2 - 20, leading=1.35)

    _band(p, 462, H, 'gold', 'THE BEATS')
    ry = 520.0
    p.rule(PK.MARGIN, ry, W - PK.MARGIN, ry, PK.RULE, 1.6, arrow=True)
    beats = [
        ('4 Feb 1922', 'the thana burned'),
        ('12 Feb 1922', 'withdrawn at Bardoli'),
        ('9 Jan 1923', 'the sessions judgment'),
        ('30 Apr 1923', 'the appeal decided'),
        ('Jul 1923', 'nineteen hanged'),
    ]
    step = (W - 2 * PK.MARGIN) / len(beats)
    for i, (date, what) in enumerate(beats):
        cx = PK.MARGIN + step * (i + 0.5)
        p.rule(cx, ry - 7, cx, ry + 7, PK.INK, 1.6)
        p.label(cx, ry - 16, date, 12.0, bold=True, anchor='middle', max_w=step - 4)
        p.para(cx - step / 2 + 4, ry + 28, what, 11.0, max_w=step - 8, leading=1.35,
               color=PK.MUTE)
    p.label(PK.MARGIN, ry + 78, 'Three villagers also died. The figure for the day is given '
            'as 4 February in the official record and as 5 February in most accounts.',
            11.0)
    return p.svg(), ('Chauri Chaura, 1922: 225 charged, 19 hanged',
                     'Four bars to scale from the two hundred and twenty five brought to '
                     'trial to the nineteen hanged, with the liquor picket, the thana, the '
                     'fast and the three dates of the appeal.')


# ------------------------------------------------------------------ moplah
def moplah():
    p = PK.Plate(H, 'Malabar, 1921: seventy dead in the wagon, and a tenancy grievance',
                 'One hundred squares for the prisoners in the wagon that left Tirur on 20 '
                 'November 1921, sixty four dead on opening and six more in hospital, with '
                 'the mosque, the leaders, the martial law and the official casualty figures')
    p.box(0, 0, W, 54, 'indigo')
    p.label(PK.MARGIN, 34, 'Malabar, 1921: one hundred prisoners, sixty four dead', 15.0,
            bold=True)

    _band(p, 60, 268, 'amber', 'THE WAGON AT TIRUR, 20 NOVEMBER 1921, ONE SQUARE A PRISONER')
    gap, x0, y0, per = 3.0, PK.MARGIN, 90.0, 25
    cw = (W - 2 * PK.MARGIN - (per - 1) * gap) / per
    for i in range(100):
        cx = x0 + (i % per) * (cw + gap)
        cy = y0 + (i // per) * 34
        if i < 64:
            p.box(cx, cy, cw, 24, 'crimson', r=3, stroke='#8d5a52', sw=1.2)
        elif i < 70:
            p.box(cx, cy, cw, 24, 'gold', r=3, stroke='#8a6f2a', sw=1.4)
        else:
            p.box(cx, cy, cw, 24, 'green', r=3)
    p.label(x0, y0 + 146, '64 were dead when the wagon was opened at Podanur, six more died in '
            'hospital, 70 in all.', 12.0, bold=True, color='#7d2a20')
    p.label(x0, y0 + 168, 'Left Tirur on 19 November and opened at Podanur on 20 November 1921; '
            'the toll is 64 at the door and 70 with the six who died in hospital.', 11.0,
            color=PK.MUTE)

    _band(p, 274, 456, 'slate', 'WHO, AND WHAT EACH ONE DID')
    items = [
        ('20 August 1921', 'the raid on the Mambaram mosque at Tirurangadi'),
        ('Ali Musaliar', 'the Khilafat leader arrested; the crowd besieged the station'),
        ('Kunjahammed Haji', 'raised a parallel authority; executed 20 January 1922'),
        ('Martial law', 'Malabar Special Police, Gurkhas and Dorsets, six taluks'),
        ('Official figures', '2,339 killed, 1,652 wounded, 45,404 imprisoned'),
        ('The tenancy', 'the grievance under the religious slogan, and its own history'),
    ]
    cw2 = (W - 2 * PK.MARGIN - 2 * 10) / 3
    for i, (who, what) in enumerate(items):
        cx = PK.MARGIN + (i % 3) * (cw2 + 10)
        cy = 298.0 + (i // 3) * 74
        p.box(cx, cy, cw2, 60, 'ink', r=6)
        p.label(cx + 10, cy + 21, who, 12.5, bold=True, max_w=cw2 - 20)
        p.para(cx + 10, cy + 39, what, 11.0, max_w=cw2 - 20, leading=1.35)

    _band(p, 462, H, 'gold', 'THE BEATS')
    ry = 520.0
    p.rule(PK.MARGIN, ry, W - PK.MARGIN, ry, PK.RULE, 1.6, arrow=True)
    beats = [
        ('20 Aug 1921', 'Tirurangadi'),
        ('Sep 1921', 'Eranad and Valluvanad'),
        ('10 Nov 1921', 'the wagon'),
        ('20 Jan 1922', 'Haji executed'),
        ('1922', 'the inquiry and the cost'),
    ]
    step = (W - 2 * PK.MARGIN) / len(beats)
    for i, (date, what) in enumerate(beats):
        cx = PK.MARGIN + step * (i + 0.5)
        p.rule(cx, ry - 7, cx, ry + 7, PK.INK, 1.6)
        p.label(cx, ry - 16, date, 12.0, bold=True, anchor='middle', max_w=step - 4)
        p.para(cx - step / 2 + 4, ry + 28, what, 11.0, max_w=step - 8, leading=1.35,
               color=PK.MUTE)
    p.label(PK.MARGIN, ry + 78, 'The official return is the basis of the three figures above; '
            'unofficial estimates put the dead at about ten thousand.', 11.0)
    return p.svg(), ('Malabar, 1921: one hundred prisoners, seventy dead',
                     'One hundred squares for the sealed wagon of 20 November 1921, sixty '
                     'four dead when it was opened and six more in hospital, with '
                     'Tirurangadi, the two leaders, the martial law and the official '
                     'returns.')


PLATES = {'ch01-sheet-champaran': champaran, 'ch01-sheet-kheda': kheda,
          'ch01-sheet-bardoli': bardoli, 'ch01-sheet-khilafat': khilafat,
          'ch01-sheet-chauri': chauri, 'ch01-sheet-moplah': moplah}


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
