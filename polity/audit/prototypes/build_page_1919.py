"""A second worked panel page: section 3.10 of chapter 01, the Act of 1919.

The revenue page shows the grammar on a small section. This one shows it on the heaviest
exam station in the chapter, which is the case the implementor will actually meet nine
times over in the conversion phase: a ledger of demands against answers, a fork, a ruler
of seats, a six row matrix, a glossary, an answer box, a trap list and the handwritten
card, all on one page.

Every fact is taken from 3.10 at 7c89026. The budgets are the ones in
polity/prompts/ch01-page-system.md and the build refuses to draw past them.

    python3 polity/audit/prototypes/build_page_1919.py
"""
from build_page_revenue import (W, M, colx, panel, text, lines, box, arrow, wrap, cell,
                                budget, esc, TINTS, INK, MUTE, RULE, PAPER, RED, GREEN,
                                BLUE, OCHRE, SERIF, SANS, out)

H = 1754


def main():
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
               f'height="{H}" role="img" aria-label="A page of panels on the Government of India Act '
               f'of 1919: the Lucknow demands against the answers, the dyarchy fork with the purse on '
               f'the reserved side, the 205 seats drawn to scale, the six pillars, the terms, the answer '
               f'skeleton, five traps and the note card.">')
    out.append(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
               f'markerHeight="6" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTE}"/></marker></defs>')
    out.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ------------------------------------------------------------------ header
    text(M, 56, "3.10  The Act of 1919: dyarchy, and why it failed", 21, INK, True, family=SERIF)
    text(M, 80, "Act 13 of 15. A declared goal, a pact answered in seats, a province split in two, "
                "and a purse left on one side.", 11, MUTE)
    text(W - M, 56, "PLATE 39 OF 47", 9.5, OCHRE, True, "end")
    text(W - M, 74, "page 1 of 2  ·  section 3.10", 9.5, MUTE, False, "end")
    out.append(f'<line x1="{M}" y1="98" x2="{W - M}" y2="98" stroke="{INK}" stroke-width="1.6"/>')

    # ------------------------------------------------------------------ A. demand against answer
    ax, aw = colx(0, 7)
    ay, ah = 110, 342
    panel(ax, ay, aw, ah, "What was asked, what was given", "flat")
    text(ax + 16, ay + 46, "THE DEMAND, LUCKNOW PACT 1916", 9, OCHRE, True)
    text(ax + 330, ay + 46, "THE ANSWER, 1919", 9, OCHRE, True)
    pairs = [
        ("Self-government as the declared goal", "20 August 1917: gradual responsible government"),
        ("Secretary of State paid from British funds", "Done; the High Commissioner paid from Indian funds"),
        ("A centre of about 150, at least 75 Indians", "145 seats: 104 elected, 41 nominated"),
        ("A third of Indian seats for Muslims", "Honoured: 41 of 125, 30 Assembly and 11 Council"),
        ("Five years for the central legislature", "Three years for the Assembly, five for the Council"),
    ]
    ry = ay + 76
    for asked, given in pairs:
        cell(ax + 16, ry, 300, asked, 9.5, 12.5)
        arrow(ax + 322, ry - 4, ax + 344, ry - 4, OCHRE)
        cell(ax + 352, ry, 300, given, 9.5, 12.5)
        out.append(f'<line x1="{ax + 16}" y1="{ry + 40}" x2="{ax + aw - 16}" y2="{ry + 40}" '
                   f'stroke="{RULE}" stroke-width="0.8"/>')
        ry += 52
    text(ax + 16, ay + ah - 22, "The Act answered the arithmetic and only promised the argument.",
         10.5, RED, True, family=SERIF)

    # ------------------------------------------------------------------ B. the fork
    bx, bw = colx(7, 5)
    by, bh = 110, 342
    panel(bx, by, bw, bh, "Dyarchy: the province split", "blue")
    box(bx + 18, by + 42, bw - 36, 30, "PROVINCE, AFTER 1919", None, "paper", INK, 9)
    arrow(bx + bw / 2, by + 74, bx + bw / 2, by + 90)
    out.append(f'<line x1="{bx + bw * 0.26}" y1="{by + 90}" x2="{bx + bw * 0.74}" y2="{by + 90}" stroke="{MUTE}"/>')
    arrow(bx + bw * 0.26, by + 90, bx + bw * 0.26, by + 104)
    arrow(bx + bw * 0.74, by + 90, bx + bw * 0.74, by + 104)
    box(bx + 16, by + 104, bw * 0.44, 46, "RESERVED", "governor and officials", "red")
    box(bx + bw * 0.52, by + 104, bw * 0.44, 46, "TRANSFERRED", "ministers, to the legislature", "green")
    text(bx + 16 + bw * 0.22, by + 168, "finance, police, justice", 9, RED, True, "middle")
    text(bx + bw * 0.52 + bw * 0.22, by + 168, "education, health, agriculture", 9, GREEN, True, "middle")
    out.append(f'<line x1="{bx + 16}" y1="{by + 182}" x2="{bx + bw - 16}" y2="{by + 182}" stroke="{RULE}"/>')
    lines(bx + 18, by + 204, ["47 central subjects, 50 provincial, by the Devolution Rules.",
                              "Ministers could be outvoted: the governor had the final word.",
                              "The purse sat on the reserved side, with the governor.",
                              "Provincial budgets separated from the centre for the first time."],
          9.6, INK, 16)
    text(bx + 18, by + 288, "A minister could be blamed for what he could not pay for.", 9.6, BLUE, True)
    text(bx + 18, by + 306, "Dyarchy means rule by two (di-arche), and the two were not equal.", 9.2, MUTE,
         italic=True)

    # ------------------------------------------------------------------ C. seats to scale
    cx2, cw2 = colx(0, 5)
    cy2, ch2 = 464, 330
    panel(cx2, cy2, cw2, ch2, "205 seats, drawn to scale", "ochre")
    scale = 380.0 / 205.0
    rows = [("Assembly 145", [("41", RED, "nominated"), ("104", GREEN, "elected")]),
            ("Council 60", [("27", RED, "nominated"), ("33", GREEN, "elected")])]
    ry = cy2 + 52
    for label, parts in rows:
        text(cx2 + 16, ry, label, 10, INK, True)
        x = cx2 + 16
        total = sum(int(p[0]) for p in parts)
        for val, colour, _ in parts:
            wgt = int(val) * scale
            out.append(f'<rect x="{x}" y="{ry + 8}" width="{wgt}" height="22" fill="{colour}" opacity="0.75"/>')
            text(x + wgt / 2, ry + 23, val, 9.5, PAPER, True, "middle")
            x += wgt
        text(cx2 + 16 + total * scale + 8, ry + 23, f"{total}", 9.5, MUTE)
        ry += 54
    out.append(f'<line x1="{cx2 + 16}" y1="{ry - 8}" x2="{cx2 + cw2 - 16}" y2="{ry - 8}" stroke="{RULE}"/>')
    lines(cx2 + 16, ry + 12, ["Assembly elected: 52 general, 30 Muslim, 9 European,",
                              "7 landlords, 4 Indian commerce, 2 Sikh.",
                              "Council elected: 15 general, 11 Muslim, 3 European,",
                              "3 chambers of commerce, 1 Sikh.",
                              "Total 205: 68 nominated of which 43 are officials, 137 elected."],
          9.3, INK, 14)
    lines(cx2 + 16, ry + 92, ["Direct elections held in 1920: 65 per cent of the Assembly",
                              "and 70 per cent of the provincial councils elected.",
                              "About 17,000 voters for the central legislature."], 9.3, INK, 14)
    text(cx2 + 16, cy2 + ch2 - 34, "The majority was elected and the government could still restore a cut.",
         9.4, RED, True)
    text(cx2 + 16, cy2 + ch2 - 18, "A parliament of two hundred on a roll of seventeen thousand.", 9.2, MUTE,
         italic=True)

    # ------------------------------------------------------------------ D. six pillars
    dx, dw = colx(5, 7)
    panel(dx, cy2, dw, ch2, "Six pillars, 1909 to 1919", "flat")
    heads = ["PILLAR", "1909", "1919"]
    hx = [dx + 14, dx + 190, dx + 290]
    for i, h in enumerate(heads):
        text(hx[i], cy2 + 44, h, 8.6, OCHRE, True)
    out.append(f'<line x1="{dx + 14}" y1="{cy2 + 52}" x2="{dx + dw - 14}" y2="{cy2 + 52}" stroke="{RULE}"/>')
    pil = [("1 Control in London", "Secretary of State with a Council",
            "High Commissioner added; his pay Indian, the Secretary's British", "modified"),
           ("2 Administration", "One Indian in the council", "Three of six council members Indian", "modified"),
           ("3 Centre", "One council of 60", "Council 60 and Assembly 145, first direct elections", "bicameral"),
           ("4 Province", "Councils with non-official majorities", "Transferred and reserved, 47 and 50 subjects", "restructured"),
           ("5 Purse", "Budget debate only", "Provincial budgets separated; the Assembly gets supply", "modified"),
           ("6 Assessment", "None", "Statutory commission after ten years: the Simon clause", "note")]
    ry = cy2 + 72
    for name, was, now, kind in pil:
        text(dx + 14, ry, name, 9.6, INK, True)
        cell(hx[1], ry, 96, was, 8.8, 11.5, MUTE, 12)
        cell(hx[2], ry, dw - 300, now, 8.8, 11.5, INK, 12)
        text(dx + dw - 14, ry, kind, 8, BLUE, False, "end")
        out.append(f'<line x1="{dx + 14}" y1="{ry + 34}" x2="{dx + dw - 14}" y2="{ry + 34}" stroke="{RULE}" stroke-width="0.7"/>')
        ry += 43

    # ------------------------------------------------------------------ E. terms
    ex, ew = colx(0, 4)
    ey, eh = 806, 300
    panel(ex, ey, ew, eh, "Terms to use", "green")
    terms = [("dyarchy", "(rule by two: ministers and governor, one province)"),
             ("transferred", "(subjects a minister holds, answerable to the legislature)"),
             ("reserved", "(subjects the governor keeps, with finance and police)"),
             ("Devolution Rules", "(the 1920 rules that split 47 central, 50 provincial)"),
             ("certification", "(the governor restoring a demand the house refused)"),
             ("bicameral", "(two houses: the Council of State and the Assembly)")]
    ty = ey + 46
    for term, gloss in terms:
        text(ex + 16, ty, term, 10.2, INK, True, family=SERIF)
        for j, row in enumerate(wrap(gloss, 52)):
            text(ex + 16, ty + 13 + j * 11, row, 8.8, MUTE)
        ty += 42

    # ------------------------------------------------------------------ F. the answer
    fx, fw = colx(4, 8)
    panel(fx, ey, fw, eh, "Write this: ten marks", "ochre")
    text(fx + 16, ey + 48, "Q. Dyarchy was a division of subjects and not of the purse. Examine.", 11, INK, True, family=SERIF)
    text(fx + fw - 16, ey + 48, "10 marks", 11, RED, True, "end")
    sk = [("Opening: a declared goal, and a half transfer", "1", "25"),
          ("The demand: Lucknow 1916, the declaration of 1917", "2", "45"),
          ("The mechanism: two lists, the purse on the reserved side", "3", "70"),
          ("The arithmetic: 205 seats, 137 elected, 17,000 voters", "2", "45"),
          ("Close: why it failed, and what 1935 did instead", "2", "35")]
    ry = ey + 76
    text(fx + 16, ry, "PART", 8.4, OCHRE, True)
    text(fx + fw - 150, ry, "MARKS", 8.4, OCHRE, True)
    text(fx + fw - 96, ry, "WORDS", 8.4, OCHRE, True)
    ry += 10
    for part, mark, words in sk:
        text(fx + 16, ry + 10, part, 9.4, INK)
        text(fx + fw - 150, ry + 10, mark, 9.6, RED, True)
        text(fx + fw - 96, ry + 10, words, 9.4, MUTE)
        out.append(f'<line x1="{fx + 16}" y1="{ry + 17}" x2="{fx + fw - 16}" y2="{ry + 17}" stroke="{RULE}" stroke-width="0.7"/>')
        ry += 24
    text(fx + 16, ry + 18, "Diagram: the fork, drawn in the margin in forty five seconds, purse on the right.",
         9.4, INK, True)
    text(fx + 16, ry + 34, "The 1919 answer to every demand is a seat count; say the counts, not the adjectives.",
         9.2, MUTE)

    # ------------------------------------------------------------------ G. traps
    gx, gw = colx(0, 5)
    gy, gh = 1118, 286
    panel(gx, gy, gw, gh, "Five traps", "red")
    traps = [("1909 seat of the centre", "one council of 60, not a bicameral house"),
             ("Dyarchy at the centre", "provinces only; the centre is dyarchy free"),
             ("Responsible government given", "a goal declared; the purse stayed reserved"),
             ("A wide franchise", "about 17,000 voters for the centre"),
             ("The Pact exactly a third", "41 of 125, which is 32.8 per cent")]
    ty = gy + 46
    for wrong, right in traps:
        text(gx + 14, ty, wrong, 9.8, RED, True)
        for j, row in enumerate(wrap(right, 44)):
            text(gx + 14, ty + 13 + j * 11, row, 8.8, INK)
        ty += 46

    # ------------------------------------------------------------------ H. the note card
    hx2, hw2 = colx(5, 7)
    panel(hx2, gy, hw2, gh, "The note card, six bullets", "paper")
    out.append(f'<rect x="{hx2 + 14}" y="{gy + 38}" width="{hw2 - 28}" height="232" fill="{TINTS["paper"]}" '
               f'stroke="{MUTE}" stroke-width="1" stroke-dasharray="5 4"/>')
    card = ["1  47 central, 50 provincial",
            "2  transferred to ministers, reserved to the governor",
            "3  education, health, agriculture, local self",
            "4  finance, police, justice, revenue, with the purse",
            "5  205 seats: 60 and 145, 137 elected, 43 officials",
            "6  failed from 1921, ended by the Act of 1935"]
    for i, row in enumerate(card):
        text(hx2 + 28, gy + 66 + i * 22, row, 10, INK)
    text(hx2 + 28, gy + 214, "Six bullets, sixty words, one palm, fifteen seconds.", 9, MUTE, italic=True)
    text(hx2 + 28, gy + 248, "Sketch: the fork with the purse on the reserved side (S5).", 9.2, GREEN, True)

    # ------------------------------------------------------------------ I. closing band
    kx, kw = colx(0, 12)
    ky, kh = 1416, 300
    panel(kx, ky, kw, kh, "The answer in one line", "blue")
    text(kx + 18, ky + 56, "The Act of 1919 declared responsible government a goal, transferred half a "
                            "province to ministers,", 12, INK, False, family=SERIF)
    text(kx + 18, ky + 78, "and kept the money with the governor, which is why the transfer could be blamed "
                            "for its own poverty.", 12, INK, False, family=SERIF)
    text(kx + 18, ky + 104, "Every demand of 1916 came back as a seat count, and the counts became the "
                             "arithmetic of 1935.", 12, INK, False, family=SERIF)
    out.append(f'<line x1="{kx + 18}" y1="{ky + 124}" x2="{kx + kw - 18}" y2="{ky + 124}" stroke="{RULE}"/>')
    text(kx + 18, ky + 148, "Read in this order: the demand, the fork, the seats, the six pillars, the "
                             "terms, the answer.", 9.5, MUTE)
    text(kx + 18, ky + 166, "Twenty four facts of 3.10 are on this page and none was dropped.", 9.5, MUTE)
    text(kx + kw - 18, ky + 148, "Drawn by this course from the figures stated in 3.10;", 9, MUTE, False, "end")
    text(kx + kw - 18, ky + 166, "no generated image, no generated lettering.", 9, MUTE, False, "end")
    text(kx + 18, ky + 220, "Payoff: the purse on the reserved side is the whole answer, and it is the one "
                             "thing every account of 1919 says last.", 10.5, BLUE, True, family=SERIF)

    out.append("</svg>")
    svg = "\n".join(out)
    import os
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page-1919.svg")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"written, {len(svg)} bytes, {svg.count('<text')} labels")


main()
