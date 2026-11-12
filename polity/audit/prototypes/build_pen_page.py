"""A mock of the handwritten page: margin sketch, note card, answer skeleton.

This is a layout mock and not a scan of a hand. It exists so that the station can
be told what its BY HAND block has to look like: the diagram drawn in the margin
before the paragraph, six bullets at sixty words, and a skeleton with the marks
written in.

The ink is deliberately uneven, because a straight line drawn by the model would
mislead a candidate about what a pen can do in forty five seconds.
"""
import random
import sys

W, H = 1240, 1200
PAPER, RULE, MARGIN = "#fdfcf8", "#cfd8d3", "#c98d84"
INK, PENCIL = "#2b2b2b", "#8a8378"
RED = "#a33a33"
RULE_Y0, RULE_STEP = 128, 34
LEFT, RIGHT, MARGIN_X = 96, 1176, 168

random.seed(7)


def jitter_path(pts):
    """A path of short segments with a one pixel wobble, like a pen."""
    d = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        mx = (x1 + x2) / 2 + random.uniform(-1.6, 1.6)
        my = (y1 + y2) / 2 + random.uniform(-1.6, 1.6)
        d.append(f"Q {mx:.1f} {my:.1f} {x2 + random.uniform(-0.8, 0.8):.1f} {y2 + random.uniform(-0.8, 0.8):.1f}")
    return " ".join(d)


def box(x, y, w, h, label, size=13, sub=None, colour=INK):
    out = [f'<path d="{jitter_path([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)])}" '
           f'fill="none" stroke="{colour}" stroke-width="1.6"/>']
    out.append(f'<text x="{x + w / 2}" y="{y + (h / 2) + 4}" text-anchor="middle" '
               f'font-family="DejaVu Serif, Georgia, serif" font-size="{size}" fill="{colour}">{label}</text>')
    if sub:
        out.append(f'<text x="{x + w / 2}" y="{y + h + 16}" text-anchor="middle" '
                   f'font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{PENCIL}">{sub}</text>')
    return out


def main():
    out, add = [], None
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="A mock answer-booklet page for a question on dyarchy: the governor-general at the top, two lists '
        f'below with the purse drawn on the reserved side, six note bullets and an answer skeleton with the marks.">')
    add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ruling and margin
    y = RULE_Y0
    while y < H - 40:
        add(f'<line x1="{LEFT}" y1="{y}" x2="{RIGHT}" y2="{y}" stroke="{RULE}" stroke-width="0.9"/>')
        y += RULE_STEP
    add(f'<line x1="{MARGIN_X}" y1="112" x2="{MARGIN_X}" y2="{H - 40}" stroke="{MARGIN}" stroke-width="1.2"/>')
    add(f'<text x="{LEFT}" y="92" font-family="DejaVu Serif, Georgia, serif" font-size="13" fill="{PENCIL}">'
        f'Mock of the page, not a scan of a hand. What the station must make the candidate able to do.</text>')

    # the question
    add(f'<text x="{LEFT}" y="124" font-family="DejaVu Serif, Georgia, serif" font-size="16" fill="{INK}">'
        f'Q. "Dyarchy failed because the money stayed on the other side." Examine. (10)</text>')
    add(f'<text x="{RIGHT}" y="150" text-anchor="end" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{RED}">'
        f'diagram 2, points 7, close 1</text>')

    # ---------------- margin sketch ----------------
    add(f'<text x="{LEFT + 8}" y="186" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{PENCIL}" '
        f'letter-spacing="1">THE SKETCH, 45 SECONDS</text>')
    add(f'<path d="{jitter_path([(420, 205), (760, 205), (760, 249), (420, 249), (420, 205)])}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    add(f'<text x="590" y="233" text-anchor="middle" font-family="DejaVu Serif, Georgia, serif" font-size="13" fill="{INK}">GOVERNOR-GENERAL</text>')
    add(f'<path d="{jitter_path([(590, 249), (590, 272)])}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    add(f'<path d="{jitter_path([(350, 272), (830, 272)])}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    add(f'<path d="{jitter_path([(350, 272), (350, 296)])}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    add(f'<path d="{jitter_path([(830, 272), (830, 296)])}" fill="none" stroke="{INK}" stroke-width="1.6"/>')

    out.extend(box(215, 296, 270, 50, "RESERVED", 13, "police, finance, justice, revenue"))
    out.extend(box(695, 296, 270, 50, "TRANSFERRED", 13, "education, health, agriculture, local self"))
    # the purse, drawn on the reserved side and to its left
    add(f'<path d="{jitter_path([(150, 306), (196, 306), (196, 338), (150, 338), (150, 306)])}" fill="none" stroke="{RED}" stroke-width="1.5"/>')
    add(f'<path d="{jitter_path([(160, 306), (160, 294), (186, 294), (186, 306)])}" fill="none" stroke="{RED}" stroke-width="1.4"/>')
    add(f'<text x="173" y="328" text-anchor="middle" font-family="DejaVu Serif, Georgia, serif" font-size="10" fill="{RED}">Rs</text>')
    add(f'<text x="146" y="360" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{RED}">the purse</text>')
    add(f'<text x="1000" y="320" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{PENCIL}">ministers sat here,</text>')
    add(f'<text x="1000" y="336" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{PENCIL}">with no money to spend</text>')

    # ---------------- the answer ----------------
    lines = [
        ("Dyarchy was a division of the provincial subjects, not of the provincial purse, and the", INK),
        ("purse decided the division. The Act of 1919 split the province into transferred and", INK),
        ("reserved subjects, and put the ministers on one side and the finance on the other.", INK),
        ("", INK),
        ("1  Two lists: 47 central and 50 provincial subjects, by the Devolution Rules of 1921.", INK),
        ("2  The provincial list split again: transferred subjects with the governor acting on", INK),
        ("   ministerial advice, reserved subjects with him acting in his own discretion.", INK),
        ("3  Ministers held education, health, agriculture and local self-government.", INK),
        ("4  The reserved side held the police, the courts, the land revenue and the budget.", INK),
        ("5  A minister who proposed a scheme was told the money was on the other side; the", INK),
        ("   governor could certify a charge as reserved, and the salaries were charged first.", INK),
        ("6  So the transferred side was blamed for what it could not fund. It failed from 1921,", INK),
        ("   and the Act of 1935 abolished it.", INK),
        ("", INK),
        ("Close: the 1935 Act moved the purse to the province, made the minister answerable for", INK),
        ("both lists, and left Article 356 as the reserve power that dyarchy had kept as a whole", INK),
        ("system.", INK),
    ]
    y = 452
    for text, colour in lines:
        if text:
            add(f'<text x="{LEFT + 6}" y="{y}" font-family="DejaVu Serif, Georgia, serif" font-size="14" fill="{colour}">{text}</text>')
        y += 30

    # ---------------- the note card, in the bottom margin ----------------
    cy = 986
    add(f'<path d="{jitter_path([(96, cy), (760, cy), (760, cy + 168), (96, cy + 168), (96, cy)])}" '
        f'fill="none" stroke="{PENCIL}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    add(f'<text x="{LEFT + 14}" y="{cy + 24}" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{PENCIL}" '
        f'letter-spacing="1">THE NOTE CARD, SIX BULLETS, SIXTY WORDS</text>')
    card = ["1  47 and 50", "2  transferred and reserved", "3  education, health, agriculture, local self",
            "4  police, finance, justice, revenue", "5  purse on the reserved side", "6  failed 1921, ended 1935"]
    for i, line in enumerate(card):
        add(f'<text x="{LEFT + 14}" y="{cy + 52 + i * 19}" font-family="DejaVu Serif, Georgia, serif" font-size="12" fill="{INK}">{line}</text>')

    # skeleton strip
    add(f'<text x="800" y="{cy + 24}" font-family="DejaVu Serif, Georgia, serif" font-size="11" fill="{PENCIL}" letter-spacing="1">THE SKELETON</text>')
    sk = [("open", "1"), ("instrument", "3"), ("diagram", "2"), ("argument", "3"), ("close", "1")]
    for i, (label, mark) in enumerate(sk):
        yy = cy + 46 + i * 22
        add(f'<text x="800" y="{yy}" font-family="DejaVu Serif, Georgia, serif" font-size="12" fill="{INK}">{label}</text>')
        add(f'<text x="960" y="{yy}" font-family="DejaVu Serif, Georgia, serif" font-size="12" fill="{RED}">{mark}</text>')

    add('</svg>')
    svg = "\n".join(out)
    open("polity/audit/prototypes/pen-page-1919.svg", "w", encoding="utf-8").write(svg)
    print(f"written, {len(svg)} bytes")


main()
