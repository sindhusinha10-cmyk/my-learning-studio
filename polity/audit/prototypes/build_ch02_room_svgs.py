#!/usr/bin/env python3
"""Build three Chapter 02 room SVG master prototypes and one narrow proof.

Design proof only. Production use waits for the fact locks in
CH02-IMPLEMENTOR-VALIDATION-e0a2635.md.
"""
import html
import math
import os
import random

OUT = os.path.dirname(os.path.abspath(__file__))

PAPER = "#fdfcf8"
INK = "#23211e"
MUTE = "#6f675c"
RULE = "#d8d0c0"
INDIGO = "#33475b"
CRIMSON = "#74383c"
GREEN = "#3e5a4c"
GOLD = "#8b7434"
AMBER = "#96603f"
PANEL = "#faf7f0"
CREAM = "#f2eddd"
PALE_BLUE = "#e8eef2"
PALE_GREEN = "#e7efe7"
PALE_RED = "#f1e5e3"
PALE_GOLD = "#f4ecd9"
GREY = "#b7b0a3"

SERIF = "Georgia, 'DejaVu Serif', Palatino, serif"
SANS = "'DejaVu Sans', Verdana, sans-serif"


def e(s):
    return html.escape(str(s), quote=True)


def txt(x, y, s, size=14, fill=INK, weight=400, anchor="start", family=SANS, ls=None):
    extra = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{e(s)}</text>')


def para(x, y, lines, size=13.5, fill=INK, weight=400, anchor="start", gap=17, family=SANS):
    return "\n".join(txt(x, y + i * gap, line, size, fill, weight, anchor, family)
                     for i, line in enumerate(lines))


def rect(x, y, w, h, fill=PAPER, stroke=RULE, sw=1.3, rx=7):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, stroke=MUTE, sw=1.5, arrow=False, dash=None):
    arr = ' marker-end="url(#arrow)"' if arrow else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{stroke}" stroke-width="{sw}"{arr}{da}/>')


def path(d, stroke=MUTE, sw=1.5, fill="none", arrow=False, dash=None):
    arr = ' marker-end="url(#arrow)"' if arrow else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"{arr}{da}/>'


def circle(cx, cy, r, fill=INDIGO, stroke=PAPER, sw=1):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def tag(x, y, w, h, title, lines, fill=PANEL, edge=RULE, title_fill=INK, align="middle", title_size=11.5, body_size=12.5):
    out = [rect(x, y, w, h, fill, edge, 1.2, 6)]
    if align == "middle":
        out.append(txt(x + w / 2, y + (24 if title_size > 13 else 22), title, title_size, title_fill, 700, "middle", SANS, "0.05em" if title_size > 13 else "0.08em"))
        out.append(para(x + w / 2, y + (49 if body_size > 14 else 40), lines, body_size, INK, 400, "middle", 19 if body_size > 14 else 15))
    else:
        out.append(txt(x + 12, y + 22, title, 11.5, title_fill, 700, "start", SANS, "0.08em"))
        out.append(para(x + 12, y + 40, lines, 12.5, INK, 400, "start", 15))
    return "\n".join(out)


def head(w, h, title, subtitle, svg_title, desc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{e(svg_title)}</title>
<desc id="desc">{e(desc)}</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTE}"/></marker></defs>
<rect x="0" y="0" width="{w}" height="{h}" fill="{PAPER}"/>
{txt(38, 42, title, 27, INK, 700, family=SERIF)}
{txt(38, 68, subtitle, 14.5, MUTE)}
'''


def footer(w, y, exam, trap, source):
    return "\n".join([
        rect(35, y, w - 70, 54, CREAM, RULE, 1.2, 7),
        rect(35, y, 5, 54, GOLD, GOLD, 0, 2),
        txt(54, y + 22, "EXAM LINE", 11, GOLD, 700, ls="0.12em"),
        txt(54, y + 42, exam, 13.5, INK, 600),
        txt(w - 54, y + 22, "TRAP", 11, CRIMSON, 700, "end", ls="0.12em"),
        txt(w - 54, y + 42, trap, 13.5, INK, 400, "end"),
        txt(38, y + 78, source, 11.5, MUTE),
        txt(w - 38, y + 78, "PROTOTYPE: locators attach before production", 11, MUTE, 400, "end"),
    ])


def first_sitting():
    W, H = 1200, 830
    p = [head(W, H,
              "Inside the room: the first sitting, 9 December 1946",
              "A schematic top view. Offices and the register explain the event. Dot positions are count symbols, not the historic seating plan.",
              "First sitting of the Constituent Assembly, 9 December 1946",
              "A labelled schematic room with the temporary chair, deputy chair, secretary and register, 389 planned seat symbols, 207 marked present, and a six step account of the sitting.")]

    # Main room panel
    p.append(rect(35, 90, 730, 500, "#fffefa", RULE, 1.5, 10))
    p.append(txt(58, 120, "CONSTITUTION HALL, NEW DELHI · 11:00 A.M.", 12, INDIGO, 700, ls="0.12em"))
    p.append(txt(742, 120, "SCHEMATIC ROOM", 11.5, MUTE, 700, "end", ls="0.1em"))
    p.append(rect(68, 136, 664, 382, "#f8f4ea", RULE, 1.4, 18))
    p.append(path("M 96 486 L 96 190 Q 400 105 704 190 L 704 486", "#c9bfa9", 2))

    # Chair and offices
    p.append(tag(318, 150, 164, 62, "TEMPORARY CHAIR", ["Dr Sachchidananda", "Sinha"], PALE_RED, CRIMSON, CRIMSON))
    p.append(tag(515, 154, 154, 58, "DEPUTY CHAIR", ["Frank Anthony", "for register work"], PANEL, GOLD, GOLD))
    p.append(tag(128, 154, 154, 58, "OPENING", ["Oldest member", "takes the chair"], PANEL, INDIGO, INDIGO))
    p.append(tag(292, 232, 216, 60, "SECRETARY AND REGISTER", ["H. V. R. Iyengar calls names", "Credentials are checked here"], PALE_BLUE, INDIGO, INDIGO))

    # 389 dots in arcs. Statuses are deterministically mixed: this is a count lens, not a seat map.
    counts = [24, 31, 38, 45, 52, 59, 66, 74]
    statuses = (["present"] * 207) + (["absent"] * 89) + (["state"] * 93)
    random.Random(19461209).shuffle(statuses)
    coords = []
    cx, cy = 400, 292
    for r_i, n in enumerate(counts):
        radius = 96 + r_i * 22
        for j in range(n):
            ang = math.radians(18 + (144 * j / max(1, n - 1)))
            coords.append((cx + radius * math.cos(ang), cy + radius * math.sin(ang) * 0.72))
    # The lowest arc is 292 + 250*0.72 = 472, so it stays in the room field.
    for (x, y), st in zip(coords, statuses):
        if st == "present":
            p.append(circle(x, y, 4.4, INDIGO, PAPER, 0.7))
        elif st == "absent":
            p.append(circle(x, y, 4.4, "#fffefa", AMBER, 1.5))
        else:
            p.append(circle(x, y, 4.4, "#d9d2c4", GREY, 0.8))

    # Count lens for women and absence callouts
    p.append(rect(83, 522, 310, 56, PANEL, CRIMSON, 1.3, 7))
    for i in range(9):
        p.append(circle(100 + i * 17, 537, 5.5, CRIMSON, PAPER, 1))
    p.append(txt(252, 537, "9 WOMEN PRESENT", 11, CRIMSON, 700, ls="0.03em"))
    p.append(txt(99, 560, "Count lens only. Seat positions are not recorded here.", 11, MUTE))

    p.append(rect(408, 522, 327, 56, PANEL, AMBER, 1.3, 7))
    p.append(circle(425, 537, 5.5, "#fffefa", AMBER, 1.8))
    p.append(txt(440, 537, "ABSENCE IS PART OF THE SCENE", 11, AMBER, 700, ls="0.02em"))
    p.append(para(425, 555, ["Muslim League boycott: 73 elected members stay away.", "Princely state seats are not seated at this sitting."], 11, INK, 400, gap=13))

    # Legend
    lx, ly = 86, 496
    p.append(circle(lx, ly, 5, INDIGO)); p.append(txt(lx + 12, ly + 4, "207 present", 11.5, INK, 600))
    p.append(circle(lx + 118, ly, 5, "#fffefa", AMBER, 1.6)); p.append(txt(lx + 130, ly + 4, "89 British Indian seats not in the count", 11.5, INK))
    p.append(circle(lx + 390, ly, 5, "#d9d2c4", GREY, 1)); p.append(txt(lx + 402, ly + 4, "93 princely seats in the plan", 11.5, INK))

    # Right sequence panel
    p.append(rect(790, 90, 375, 500, PANEL, RULE, 1.5, 10))
    p.append(txt(814, 124, "WHAT HAPPENED", 13, CRIMSON, 700, ls="0.13em"))
    steps = [
        ("1", "The Assembly meets", ["Constitution Hall, New Delhi,", "at 11 in the morning."]),
        ("2", "Sinha takes the chair", ["The oldest member presides", "until a President is chosen."]),
        ("3", "A deputy is nominated", ["Frank Anthony assists with", "credentials and the register."]),
        ("4", "Names are called", ["The Secretary calls members", "province by province."]),
        ("5", "Members sign", ["Each present member presents", "credentials and signs."]),
        ("6", "The House adjourns", ["Rajendra Prasad is elected", "President on 11 December."]),
    ]
    y = 148
    for num, title, lines in steps:
        p.append(circle(824, y + 8, 13, INDIGO, PAPER, 1.4))
        p.append(txt(824, y + 13, num, 12, "white", 700, "middle"))
        p.append(txt(848, y + 6, title, 14.5, INK, 700))
        p.append(para(848, y + 24, lines, 12.5, MUTE, gap=15))
        if num != "6":
            p.append(line(824, y + 23, 824, y + 48, RULE, 1.4))
        y += 54
    p.append(rect(812, 482, 331, 86, PALE_BLUE, INDIGO, 1.2, 7))
    p.append(txt(830, 505, "AUTHORITY AT THIS MOMENT", 11.5, INDIGO, 700, ls="0.08em"))
    p.append(para(830, 526, ["Created under the Cabinet Mission Plan.", "Fully sovereign only after the Indian", "Independence Act takes effect in 1947."], 12.5, INK, gap=16))

    # Bottom counts
    cards = [
        ("389", "planned seats", "296 + 93", INDIGO),
        ("296", "British India", "292 provinces + 4", GREEN),
        ("207", "present", "register count", CRIMSON),
        ("9", "women present", "first day", CRIMSON),
        ("93", "princely seats", "not seated that day", GOLD),
    ]
    x = 35
    for big, label, sub, col in cards:
        w = 214 if big != "296" else 230
        p.append(rect(x, 612, w, 92, "#fffefa", RULE, 1.3, 8))
        p.append(txt(x + 22, 658, big, 34, col, 700, family=SERIF))
        p.append(txt(x + 104, 642, label, 13, INK, 700))
        p.append(txt(x + 104, 662, sub, 11.5, MUTE))
        x += w + 14

    p.append(footer(W, 722,
                    "The Assembly first organised itself in public before it wrote a single article.",
                    "389 is the plan. 207 is attendance. They are not the same number.",
                    "SOURCE: CAD Vol. I, 9 Dec 1946, opening proceedings and attendance register."))
    p.append("</svg>")
    return "\n".join(p)


def drafting_room():
    W, H = 1200, 830
    p = [head(W, H,
              "Inside the drafting workshop: how reports became a Constitution",
              "A room and workflow plate. The table shows who handled the text. The side panels show where decisions entered and where the draft went next.",
              "Drafting Committee workshop and draft evolution",
              "A labelled committee room with seven original Drafting Committee seats, two replacements, input reports, B. N. Rau draft, public comment, readings and the size change from 243 articles to 315 and then 395.")]

    # Inputs
    p.append(rect(35, 92, 238, 476, PANEL, INDIGO, 1.5, 10))
    p.append(txt(58, 124, "WHAT ENTERED THE ROOM", 12.5, INDIGO, 700, ls="0.09em"))
    inputs = [
        ("OBJECTIVES", ["The purpose set by the", "Objectives Resolution"]),
        ("COMMITTEE REPORTS", ["Union, provincial, rights", "and minorities decisions"]),
        ("RAU WORKING DRAFT", ["October 1947", "243 Articles · 13 Schedules"]),
        ("1935 MACHINERY FILE", ["Lists, services, courts and", "emergency machinery to test"]),
    ]
    y = 150
    for title, lines in inputs:
        p.append(tag(55, y, 198, 76, title, lines, "#fffefa", RULE, INDIGO, align="left"))
        p.append(line(253, y + 36, 304, y + 36, INDIGO, 1.8, True))
        y += 86
    p.append(rect(55, 496, 198, 56, PALE_RED, CRIMSON, 1.2, 7))
    p.append(para(68, 516, ["INPUT RULE", "Committees settle policy.", "Draftsmen give legal form."], 11, INK, gap=14))

    # Central room
    p.append(rect(300, 92, 570, 476, "#fffefa", RULE, 1.6, 12))
    p.append(txt(326, 124, "DRAFTING COMMITTEE ROOM · APPOINTED 29 AUGUST 1947", 12, CRIMSON, 700, ls="0.07em"))
    p.append(tag(326, 142, 162, 66, "ADVISER DESK", ["B. N. Rau", "Constitutional Adviser"], PALE_BLUE, INDIGO, INDIGO))
    p.append(tag(682, 142, 162, 66, "SECRETARIAT DESK", ["S. N. Mukherjee", "Chief Draftsman"], PALE_BLUE, INDIGO, INDIGO))

    # Table
    p.append(f'<ellipse cx="585" cy="318" rx="205" ry="102" fill="#f5ead2" stroke="{GOLD}" stroke-width="2"/>')
    p.append(txt(585, 286, "THE WORK ON THE TABLE", 12, GOLD, 700, "middle", ls="0.1em"))
    docs = [("REPORT", 490, 304), ("DRAFT", 565, 304), ("ARTICLE FILE", 640, 304)]
    for label, x, y0 in docs:
        p.append(rect(x - 38, y0, 76, 48, PAPER, RULE, 1.1, 4))
        words = label.split()
        p.append(para(x, y0 + 21, words, 11, INK, 700, "middle", 12))
    p.append(para(585, 375, ["Compare · harmonise · draft", "Number · cross refer · clean text"], 11.5, MUTE, 400, "middle", 15))

    seats = [
        (585, 205, "CHAIR", "B. R. Ambedkar", CRIMSON),
        (420, 250, "MEMBER", "Alladi Krishnaswami Ayyar", INDIGO),
        (750, 250, "MEMBER", "N. Gopalaswami Ayyangar", INDIGO),
        (405, 345, "MEMBER", "K. M. Munshi", GREEN),
        (765, 345, "MEMBER", "Syed Mohammad Saadulla", GREEN),
        (475, 430, "ORIGINAL", "B. L. Mitter", AMBER),
        (695, 430, "ORIGINAL", "D. P. Khaitan", AMBER),
    ]
    for x, y0, role, name, col in seats:
        p.append(circle(x, y0, 17, col, PAPER, 2))
        p.append(txt(x, y0 + 7, "•", 20, "white", 700, "middle", SERIF))
        # Name labels sit away from the table centre.
        ly = y0 - 28 if y0 <= 250 else y0 + 34
        p.append(txt(x, ly, role, 11, col, 700, "middle", ls="0.05em"))
        p.append(txt(x, ly + 14, name, 11.5, INK, 700, "middle"))

    p.append(rect(326, 482, 518, 68, PALE_GOLD, GOLD, 1.2, 7))
    p.append(txt(344, 504, "SEVEN SEATS · NINE PERSONS SERVED", 12, GOLD, 700, ls="0.07em"))
    p.append(para(344, 524, ["Mitter resigned: N. Madhava Rau replaced him.", "Khaitan died: T. T. Krishnamachari replaced him."], 12, INK, gap=15))

    # Outputs
    p.append(rect(895, 92, 270, 476, PANEL, GREEN, 1.5, 10))
    p.append(txt(918, 124, "WHAT LEFT THE ROOM", 12.5, GREEN, 700, ls="0.09em"))
    outputs = [
        ("PUBLISHED DRAFT", ["February 1948", "315 Articles · 8 Schedules"]),
        ("PUBLIC COMMENT", ["Provincial governments, courts,", "bar, universities and citizens"]),
        ("REVISED DRAFT", ["October 1948", "Comments return to the House"]),
        ("ASSEMBLY READINGS", ["General debate, then clause", "by clause, then final vote"]),
        ("ADOPTED TEXT", ["26 November 1949", "395 Articles · 8 Schedules"]),
    ]
    y = 148
    for title, lines in outputs:
        p.append(tag(915, y, 230, 68, title, lines, "#fffefa", RULE, GREEN, align="left"))
        if y < 470:
            p.append(line(1030, y + 68, 1030, y + 82, GREEN, 1.6, True))
        y += 82
    p.append(path("M 915 330 C 850 330, 855 392, 800 392", CRIMSON, 1.8, arrow=True, dash="5 4"))
    p.append(txt(852, 420, "comments re-enter", 11, CRIMSON, 700, "middle"))

    # Bottom sequence
    steps = ["Committees decide", "Rau drafts", "Committee gives legal form", "Country comments", "Assembly amends", "Text is adopted"]
    x = 35
    for i, s in enumerate(steps, 1):
        w = 176 if i not in (3,) else 218
        p.append(rect(x, 590, w, 86, PALE_BLUE if i % 2 else PALE_GREEN, RULE, 1.2, 8))
        p.append(circle(x + 24, 616, 13, INDIGO if i % 2 else GREEN, PAPER, 1.2))
        p.append(txt(x + 24, 621, str(i), 12, "white", 700, "middle"))
        words = s.split()
        mid = (len(words) + 1) // 2
        p.append(para(x + 46, 612, [" ".join(words[:mid]), " ".join(words[mid:])], 13, INK, 700, gap=16))
        if i < len(steps):
            p.append(line(x + w + 2, 633, x + w + 14, 633, MUTE, 1.8, True))
        x += w + 16

    p.append(footer(W, 694,
                    "Committees supplied conclusions; the Drafting Committee gave legal form.",
                    "243/13 is the Rau stage, not the February 1948 draft.",
                    "SOURCE: Draft Constitution 1948, committee reports, CAD 4 Nov 1948 and 25 to 26 Nov 1949."))
    p.append("</svg>")
    return "\n".join(p)


def signing_room():
    W, H = 1200, 850
    p = [head(W, H,
              "The last sitting: signing the originals and switching the Constitution on",
              "Left: what the room did on 24 January 1950. Right: which legal switches Article 394 had already turned on at adoption.",
              "Signing of the Constitution and Article 394 commencement switchboard",
              "A labelled signing room with three copies, a member queue and 284 signatories, beside an Article 394 board listing sixteen provisions that commenced on adoption and the general commencement on 26 January 1950.")]

    # Room left
    p.append(rect(35, 92, 610, 500, "#fffefa", RULE, 1.6, 12))
    p.append(txt(58, 124, "CONSTITUTION HALL · 24 JANUARY 1950", 12, CRIMSON, 700, ls="0.1em"))
    p.append(tag(245, 142, 190, 68, "THE CHAIR", ["Dr Rajendra Prasad", "President of the Assembly"], PALE_RED, CRIMSON, CRIMSON))
    p.append(rect(92, 238, 496, 88, "#f5ead2", GOLD, 1.6, 10))
    p.append(txt(340, 261, "THE SIGNING TABLE: THREE COPIES", 12, GOLD, 700, "middle", ls="0.08em"))
    docs = [
        (118, "A", "ENGLISH", "handwritten copy"),
        (262, "B", "HINDI", "handwritten copy"),
        (406, "C", "ENGLISH", "printed copy"),
    ]
    for x, letter, lang, sub in docs:
        p.append(rect(x, 274, 122, 38, PAPER, RULE, 1.2, 5))
        p.append(circle(x + 19, 293, 12, GOLD, PAPER, 1.2))
        p.append(txt(x + 19, 298, letter, 12, "white", 700, "middle"))
        p.append(txt(x + 38, 288, lang, 11.5, INK, 700))
        p.append(txt(x + 38, 304, sub, 11, MUTE))

    # Queue of abstract member markers
    p.append(txt(92, 364, "MEMBERS ARE CALLED ONE BY ONE", 11.5, INDIGO, 700, ls="0.08em"))
    qx, qy = 104, 392
    for i in range(16):
        x = qx + i * 31
        p.append(circle(x, qy, 10, INDIGO, PAPER, 1.2))
        p.append(line(x, qy + 11, x, qy + 28, INDIGO, 2))
    p.append(path("M 104 442 C 230 390, 420 390, 545 438", GREEN, 2, arrow=True, dash="6 4"))
    p.append(txt(340, 432, "come to the table · sign · return to seat", 12, GREEN, 700, "middle"))

    p.append(rect(78, 462, 160, 96, PALE_RED, CRIMSON, 1.3, 8))
    p.append(txt(158, 500, "284", 38, CRIMSON, 700, "middle", SERIF))
    p.append(txt(158, 527, "SIGNATORIES", 12, INK, 700, "middle", ls="0.1em"))
    p.append(txt(158, 546, "copy level register required", 11, MUTE, 400, "middle"))

    p.append(tag(258, 462, 170, 96, "SAME SITTING", ["Rajendra Prasad is", "elected first President", "of India"], PALE_BLUE, INDIGO, INDIGO))
    p.append(tag(448, 462, 170, 96, "ALSO RECORDED", ["National anthem and", "national song statement", "belongs to this sitting"], PALE_GREEN, GREEN, GREEN))

    # Switchboard right
    p.append(rect(670, 92, 495, 500, PANEL, INDIGO, 1.6, 12))
    p.append(txt(694, 124, "ARTICLE 394 · THE SWITCHBOARD", 12.5, INDIGO, 700, ls="0.08em"))
    p.append(rect(694, 142, 447, 176, PALE_BLUE, INDIGO, 1.3, 9))
    p.append(txt(714, 168, "ON AT ADOPTION · 26 NOVEMBER 1949", 12, INDIGO, 700, ls="0.05em"))
    p.append(txt(1122, 168, "16 ARTICLES", 12, CRIMSON, 700, "end"))
    arts = ["5", "6", "7", "8", "9", "60", "324", "366", "367", "379", "380", "388", "391", "392", "393", "394"]
    x0, y0 = 714, 184
    for i, a in enumerate(arts):
        x = x0 + (i % 8) * 53
        y = y0 + (i // 8) * 43
        p.append(rect(x, y, 44, 31, PAPER, INDIGO, 1.1, 5))
        p.append(txt(x + 22, y + 21, a, 13, INK, 700, "middle"))
    p.append(para(714, 282, ["Citizenship, elections, the President's oath, interpretation", "and provisional machinery can work before Republic Day."], 12.5, INK, gap=16))

    p.append(rect(694, 336, 447, 94, PALE_GREEN, GREEN, 1.3, 9))
    p.append(txt(714, 363, "GENERAL COMMENCEMENT · 26 JANUARY 1950", 12, GREEN, 700, ls="0.03em"))
    p.append(para(714, 386, ["The remaining provisions come into force.", "The Assembly then continues as the Provisional Parliament."], 12.5, INK, gap=16))

    p.append(rect(694, 448, 447, 110, PALE_RED, CRIMSON, 1.3, 9))
    p.append(txt(714, 475, "ARTICLE 395 · THE LEGAL ENDING", 12, CRIMSON, 700, ls="0.05em"))
    p.append(para(714, 498, ["Repeals the Government of India Act 1935 and the", "Indian Independence Act 1947, with the stated exception.", "The new text does not merely begin. It closes the old order."], 12.5, INK, gap=16))

    # Timeline
    events = [
        ("26 NOV 1949", "ADOPTED", "16 Articles switch on", INDIGO),
        ("24 JAN 1950", "SIGNED", "284 sign the copies", CRIMSON),
        ("24 JAN 1950", "PRESIDENT ELECTED", "Rajendra Prasad", GREEN),
        ("26 JAN 1950", "COMMENCED", "Republic begins", GOLD),
    ]
    x = 35
    for date, title, sub, col in events:
        p.append(rect(x, 614, 270, 92, "#fffefa", RULE, 1.3, 8))
        p.append(rect(x, 614, 270, 7, col, col, 0, 3))
        p.append(txt(x + 20, 646, date, 12, col, 700, ls="0.05em"))
        p.append(txt(x + 20, 670, title, 16, INK, 700, family=SERIF))
        p.append(txt(x + 20, 692, sub, 12, MUTE))
        if x < 900:
            p.append(line(x + 272, 660, x + 290, 660, MUTE, 1.8, True))
        x += 292

    p.append(footer(W, 724,
                    "Adoption agreed the text; signature authenticated it; commencement enforced it.",
                    "24 Jan is signature. 26 Jan is commencement.",
                    "SOURCE: CAD Vol. XII, 24 Jan 1950; Articles 394 and 395; signatory register."))
    p.append("</svg>")
    return "\n".join(p)



def first_sitting_mobile():
    W, H = 760, 1660
    p = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Mobile stacked first sitting room, 9 December 1946</title>
<desc id="desc">A phone width stacked version of the first sitting plate with the room, six steps, counts, authority, exam line and trap in large type.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTE}"/></marker></defs>
<rect x="0" y="0" width="{W}" height="{H}" fill="{PAPER}"/>
{txt(34, 42, "Inside the room", 32, INK, 700, family=SERIF)}
{txt(34, 76, "First sitting · 9 Dec 1946", 25, CRIMSON, 700, family=SERIF)}
{txt(34, 104, "Schematic top view. Dots count seats, not exact places.", 17, MUTE)}
''']

    p.append(rect(30, 126, 700, 546, "#fffefa", RULE, 1.6, 12))
    p.append(txt(54, 160, "CONSTITUTION HALL · 11:00 A.M.", 17, INDIGO, 700, ls="0.06em"))
    p.append(tag(54, 178, 190, 70, "OPENING", ["Oldest member chairs"], PANEL, INDIGO, INDIGO, title_size=15, body_size=15))
    p.append(tag(262, 178, 236, 70, "TEMPORARY CHAIR", ["Dr Sachchidananda Sinha"], PALE_RED, CRIMSON, CRIMSON, title_size=15, body_size=15))
    p.append(tag(516, 178, 190, 70, "DEPUTY CHAIR", ["Frank Anthony"], PANEL, GOLD, GOLD, title_size=15, body_size=15))
    p.append(tag(190, 262, 380, 68, "SECRETARY AND REGISTER", ["H. V. R. Iyengar calls names"], PALE_BLUE, INDIGO, INDIGO, title_size=15, body_size=15))

    counts = [24, 31, 38, 45, 52, 59, 66, 74]
    statuses = (["present"] * 207) + (["absent"] * 89) + (["state"] * 93)
    random.Random(19461209).shuffle(statuses)
    coords = []
    cx, cy = 380, 344
    for r_i, n in enumerate(counts):
        radius = 82 + r_i * 23
        for j in range(n):
            ang = math.radians(17 + (146 * j / max(1, n - 1)))
            coords.append((cx + radius * math.cos(ang) * 1.18, cy + radius * math.sin(ang) * 0.62))
    for (x, y), st in zip(coords, statuses):
        if st == "present":
            p.append(circle(x, y, 4.8, INDIGO, PAPER, 0.7))
        elif st == "absent":
            p.append(circle(x, y, 4.8, "#fffefa", AMBER, 1.6))
        else:
            p.append(circle(x, y, 4.8, "#d9d2c4", GREY, 0.8))

    p.append(circle(58, 526, 6, INDIGO))
    p.append(txt(72, 532, "207 present", 17, INK, 700))
    p.append(circle(212, 526, 6, "#fffefa", AMBER, 1.8))
    p.append(txt(226, 532, "89 not in count", 17, INK))
    p.append(circle(410, 526, 6, "#d9d2c4", GREY, 1.2))
    p.append(txt(424, 532, "93 princely plan seats", 17, INK))

    p.append(rect(54, 552, 652, 48, PANEL, CRIMSON, 1.4, 8))
    for i in range(9):
        p.append(circle(78 + i * 22, 576, 7, CRIMSON, PAPER, 1.2))
    p.append(txt(288, 582, "9 women present · count lens only", 18, CRIMSON, 700))
    p.append(rect(54, 612, 652, 42, PANEL, AMBER, 1.4, 8))
    p.append(txt(380, 639, "League boycott and unfilled princely seats are part of the scene", 16.5, INK, 600, "middle"))

    p.append(rect(30, 696, 700, 452, PANEL, RULE, 1.6, 12))
    p.append(txt(54, 734, "WHAT HAPPENED", 18, CRIMSON, 700, ls="0.1em"))
    steps = [
        ("1", "Assembly meets", "Constitution Hall at 11 a.m."),
        ("2", "Sinha chairs", "Oldest member presides for now."),
        ("3", "Deputy nominated", "Frank Anthony helps with the register."),
        ("4", "Names called", "Secretary calls province by province."),
        ("5", "Members sign", "Credentials are presented and checked."),
        ("6", "House adjourns", "Rajendra Prasad is elected on 11 Dec."),
    ]
    y = 758
    for num, title, sub in steps:
        p.append(circle(70, y + 4, 16, INDIGO, PAPER, 1.4))
        p.append(txt(70, y + 10, num, 15, "white", 700, "middle"))
        p.append(txt(100, y, title, 20, INK, 700))
        p.append(txt(100, y + 26, sub, 17, MUTE))
        if num != "6":
            p.append(line(70, y + 22, 70, y + 50, RULE, 1.6))
        y += 56

    p.append(rect(54, 1092, 652, 42, PALE_BLUE, INDIGO, 1.3, 8))
    p.append(txt(380, 1119, "Cabinet Mission body in 1946 · sovereign after 1947", 17.5, INK, 700, "middle"))

    cards = [
        ("389", "planned seats", "296 + 93", INDIGO),
        ("296", "British India", "292 + 4", GREEN),
        ("207", "present", "register count", CRIMSON),
        ("9", "women present", "first day", CRIMSON),
    ]
    positions = [(30, 1176), (390, 1176), (30, 1288), (390, 1288)]
    for (big, label, sub, col), (x, y) in zip(cards, positions):
        p.append(rect(x, y, 340, 96, "#fffefa", RULE, 1.4, 9))
        p.append(txt(x + 24, y + 58, big, 40, col, 700, family=SERIF))
        p.append(txt(x + 126, y + 39, label, 18, INK, 700))
        p.append(txt(x + 126, y + 64, sub, 16, MUTE))

    p.append(rect(30, 1410, 700, 86, PALE_BLUE, INDIGO, 1.4, 9))
    p.append(txt(54, 1438, "AUTHORITY AND OUTCOME", 16, INDIGO, 700, ls="0.08em"))
    p.append(para(54, 1464, ["The Assembly first organised itself in public.", "It then elected a permanent President two days later."], 17.5, INK, gap=20))

    p.append(rect(30, 1516, 340, 92, CREAM, GOLD, 1.4, 9))
    p.append(txt(54, 1544, "EXAM LINE", 16, GOLD, 700, ls="0.08em"))
    p.append(para(54, 1568, ["Self organisation came", "before constitution writing."], 16.5, INK, 600, gap=19))
    p.append(rect(390, 1516, 340, 92, PALE_RED, CRIMSON, 1.4, 9))
    p.append(txt(414, 1544, "TRAP", 16, CRIMSON, 700, ls="0.08em"))
    p.append(para(414, 1568, ["389 is the plan.", "207 is attendance."], 16.5, INK, 600, gap=19))
    p.append(txt(34, 1638, "SOURCE: CAD Vol. I, 9 Dec 1946 · locators attach before production", 16, MUTE))
    p.append("</svg>")
    return "\n".join(p)


def main():
    files = {
        "ch02-room-01-first-sitting.svg": first_sitting(),
        "ch02-room-02-drafting-workshop.svg": drafting_room(),
        "ch02-room-03-signing-commencement.svg": signing_room(),
        "ch02-room-01-first-sitting-mobile.svg": first_sitting_mobile(),
    }
    for name, svg in files.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg + "\n")
        print(path)
    index = """<!doctype html>
<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">
<title>Chapter 02 Room SVG Prototypes</title>
<style>body{font-family:Georgia,serif;background:#f4f1e8;color:#23211e;margin:0}main{max-width:1240px;margin:0 auto;padding:28px}figure{background:#fffefa;border:1px solid #d8d0c0;padding:18px;margin:28px 0}img{width:100%;height:auto;display:block}figcaption{font-family:Verdana,sans-serif;font-size:14px;line-height:1.55;margin-top:12px;color:#5c554a}@media(max-width:700px){main{padding:10px}figure{padding:8px}}</style></head>
<body><main><h1>Chapter 02 · Making of the Constitution</h1><p>Three design prototypes for full information room SVG. Production use waits for claim IDs and paragraph locators.</p>
<figure><picture><source media=\"(max-width: 760px)\" srcset=\"ch02-room-01-first-sitting-mobile.svg\"><img src=\"ch02-room-01-first-sitting.svg\" alt=\"First sitting room prototype\"></picture><figcaption><b>Room 01.</b> First sitting: chair, deputy, secretary, register, planned seats, attendance and absence in one teaching plate. Narrow screens receive the stacked mobile plate, not a shrunken master.</figcaption></figure>
<figure><img src=\"ch02-room-02-drafting-workshop.svg\" alt=\"Drafting workshop prototype\"><figcaption><b>Room 02.</b> Drafting workshop: committee inputs, Rau draft, seven seats and nine persons, public comment and adopted text.</figcaption></figure>
<figure><img src=\"ch02-room-03-signing-commencement.svg\" alt=\"Signing and commencement prototype\"><figcaption><b>Room 03.</b> Signing room plus Article 394 switchboard and Article 395 repeal.</figcaption></figure>
</main></body></html>\n"""
    with open(os.path.join(OUT, "ch02-room-svg-prototypes.html"), "w", encoding="utf-8") as fh:
        fh.write(index)


if __name__ == "__main__":
    main()
