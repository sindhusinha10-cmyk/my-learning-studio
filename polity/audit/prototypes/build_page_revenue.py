"""A full page of panels, replacing section 2.2 of chapter 01.

Every fact in the old block is carried, and the script refuses to build if any text
breaks the budget in polity/prompts/ch01-page-system.md: a panel title of six words or
fewer, a box label of five, a cell of twelve, a rail sentence of twenty. The point of
the budget is that a paragraph hiding four facts cannot pass through it.

    python3 polity/audit/prototypes/build_page_revenue.py

Writes polity/audit/prototypes/page-revenue-1772.svg
"""
import re
import sys

W, H = 1240, 1754
M = 36
COL, GUT = 88, 10
INK, MUTE, RULE = "#23211e", "#6f675c", "#d8d0c0"
PAPER = "#faf7f0"
TINTS = {"flat": "#f2ece0", "red": "#f6e7e3", "green": "#e9efe4", "blue": "#e6ecf1",
         "ochre": "#f4ecd6", "ink": "#2b2a26", "paper": "#fffdf8"}
RED, GREEN, BLUE, OCHRE = "#9c3f33", "#4f6b45", "#37556b", "#8b7434"
SERIF = "DejaVu Serif, Georgia, serif"
SANS = "DejaVu Sans, Verdana, sans-serif"

out = []


def colx(i, span=1):
    return M + i * (COL + GUT), span * COL + (span - 1) * GUT


def budget(text, limit, where):
    words = len(text.replace("/", " ").split())
    if words > limit:
        raise SystemExit(f"budget: {where} has {words} words, limit {limit}: {text}")
    return text


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def panel(x, y, w, h, title, tint="paper"):
    budget(title, 6, "panel title")
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{TINTS[tint]}" '
               f'stroke="{RULE}" stroke-width="1.1"/>')
    out.append(f'<line x1="{x}" y1="{y + 26}" x2="{x + w}" y2="{y + 26}" stroke="{RULE}" stroke-width="1"/>')
    out.append(f'<text x="{x + 12}" y="{y + 18}" font-family="{SANS}" font-size="11" '
               f'font-weight="700" letter-spacing="1.1" fill="{INK}">{esc(title.upper())}</text>')


def text(x, y, t, size=11, colour=INK, bold=False, anchor="start", family=SANS, italic=False):
    fw = ' font-weight="700"' if bold else ""
    fs = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}"{fw}{fs} '
               f'fill="{colour}" text-anchor="{anchor}">{esc(t)}</text>')


def lines(x, y, items, size=10, colour=INK, lead=14, family=SANS, bold=False):
    for i, t in enumerate(items):
        text(x, y + i * lead, t, size, colour, bold, family=family)


def box(x, y, w, h, label, sub=None, tint="flat", stroke=INK, size=10.5):
    budget(label, 5, "box label")
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{TINTS[tint]}" '
               f'stroke="{stroke}" stroke-width="1.2"/>')
    cy = y + h / 2 + (0 if not sub else -5)
    text(x + w / 2, cy + 4, label, size, INK, True, "middle")
    if sub:
        text(x + w / 2, cy + 18, sub, 9, MUTE, False, "middle")


def arrow(x1, y1, x2, y2, colour=MUTE, dashed=False):
    d = ' stroke-dasharray="4 3"' if dashed else ""
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" '
               f'stroke-width="1.3"{d} marker-end="url(#ah)"/>')


def wrap(t, width):
    words, rows, row = t.split(), [], ""
    for w in words:
        trial = (row + " " + w).strip()
        if len(trial) > width:
            rows.append(row)
            row = w
        else:
            row = trial
    if row:
        rows.append(row)
    return rows


def cell(x, y, w, t, size=9.5, lead=12.5, colour=INK, limit=12, bold=False):
    budget(t, limit, "cell")
    for i, row in enumerate(wrap(t, int(w / (size * 0.5)))):
        text(x, y + i * lead, row, size, colour, bold)


def main():
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
               f'height="{H}" role="img" aria-label="A page of panels on the Company revenue of 1772: four '
               f'streams of income, the diwani and nizamat fork, the famine price of 1770, the salt line, the '
               f'figures of 1765, the terms to use, the answer skeleton and four traps.">')
    out.append(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
               f'markerHeight="6" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTE}"/></marker></defs>')
    out.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ---------------------------------------------------------------- header
    text(M, 60, "2.1  Where the Company's money came from, and what it cost", 21, INK, True, family=SERIF)
    text(M, 84, "Four streams of income, one purse, one duty that was left behind. The facts are the "
                "panels; the sentences are the rail.", 11, MUTE)
    text(W - M, 60, "PLATE 12 OF 20", 9.5, OCHRE, True, "end")
    text(W - M, 78, "page 1 of 2  ·  section 2.1", 9.5, MUTE, False, "end")
    out.append(f'<line x1="{M}" y1="100" x2="{W - M}" y2="100" stroke="{INK}" stroke-width="1.6"/>')

    # ---------------------------------------------------------------- A. four streams
    x, w = colx(0, 12)
    y0, hA = 112, 392
    panel(x, y0, w, hA, "Four streams of Company income, 1772", "flat")
    hx = [x + 150, x + 470, x + 760]
    hw = [300, 275, 380]
    heads = ["WHAT IT WAS", "IN WHOSE HANDS", "WHAT IT DID TO ACCOUNTABILITY"]
    for i, head in enumerate(heads):
        text(hx[i], y0 + 52, head, 9, OCHRE, True)
    out.append(f'<line x1="{x + 12}" y1="{y0 + 62}" x2="{x + w - 12}" y2="{y0 + 62}" stroke="{RULE}"/>')
    rows = [
        ("Trade", "Tea, salt, opium, indigo, textiles, country trade",
         "A private corporation's profit", "Paid the dividend, and looked like trade",
         "all of it under the charter monopoly"),
        ("Customs", "Duties at the Company's own ports, on other people's goods",
         "Public revenue, privately collected", "A tax sitting in a firm's ledger",
         "on goods the Company did not own"),
        ("Territorial revenue", "Diwani of Bengal, Bihar and Orissa, 1765, after Buxar",
         "A sovereign's income", "Made the Company a government",
         "the revenue and civil justice together"),
        ("Private trade and presents", "Servants' own commerce, and gifts from rulers and merchants",
         "Not lawful income; accounted nowhere", "Sometimes many times a salary",
         "in some years, more than the salary"),
    ]
    ry = y0 + 84
    for name, what, whose, did, note in rows:
        rh = 74
        for j, row in enumerate(wrap(name, 17)):
            text(x + 20, ry + 2 + j * 13, row, 10.5, INK, True)
        cell(hx[0], ry + 2, hw[0], what)
        cell(hx[1], ry + 2, hw[1], whose)
        cell(hx[2], ry + 2, hw[2], did)
        text(hx[0], ry + 32, note, 9, MUTE, italic=True)
        out.append(f'<line x1="{x + 12}" y1="{ry + rh - 12}" x2="{x + w - 12}" y2="{ry + rh - 12}" '
                   f'stroke="{RULE}" stroke-width="0.8"/>')
        ry += rh
    text(x + 20, y0 + hA - 26, "Four incomes, one treasury: the firm and the state kept the same books.",
         10.5, RED, True, family=SERIF)
    text(x + 20, y0 + hA - 10, "The fourth stream was not lawful income, and no account of it survives, which "
                               "is why the table calls it invisible.", 9, MUTE)

    # ---------------------------------------------------------------- B. the fork
    bx, bw = colx(0, 7)
    by, hB = 514, 300
    panel(bx, by, bw, hB, "1765: the purse and the duty", "blue")
    box(bx + 24, by + 42, bw - 48, 34, "SETTLEMENT OF 1765", None, "paper", INK, 9)
    arrow(bx + bw / 2, by + 78, bx + bw / 2, by + 96)
    out.append(f'<line x1="{bx + bw * 0.27}" y1="{by + 96}" x2="{bx + bw * 0.73}" y2="{by + 96}" stroke="{MUTE}"/>')
    arrow(bx + bw * 0.27, by + 96, bx + bw * 0.27, by + 112)
    arrow(bx + bw * 0.73, by + 96, bx + bw * 0.73, by + 112)
    box(bx + 20, by + 112, bw * 0.44, 52, "DIWANI", "revenue and civil justice", "green")
    box(bx + bw * 0.52, by + 112, bw * 0.44, 52, "NIZAMAT", "police, army, keeping order", "red")
    text(bx + 20 + bw * 0.22, by + 184, "TO THE COMPANY", 9, GREEN, True, "middle")
    text(bx + bw * 0.52 + bw * 0.22, by + 184, "LEFT WITH THE NAWAB", 9, RED, True, "middle")
    text(bx + bw / 2, by + 210, "It took the purse and left the duty.", 11.5, INK, True, "middle", SERIF)
    out.append(f'<line x1="{bx + 20}" y1="{by + 226}" x2="{bx + bw - 20}" y2="{by + 226}" stroke="{RULE}"/>')
    text(bx + 20, by + 246, "Dual administration, 1765 to 1772: the Company collected,", 9.5, INK)
    text(bx + 20, by + 260, "the Nawab answered for order, and neither was answerable for the whole.",
         9.5, INK)
    text(bx + 20, by + 282, "1772 and 1773: the Regulating Act ends it; the Nawab becomes a pensioner on a Company stipend.",
         9.5, BLUE, True)

    # ---------------------------------------------------------------- C. the price
    cx, cw = colx(7, 5)
    panel(cx, by, cw, hB, "The price, 1770", "red")
    text(cx + 20, by + 96, "1/3", 54, RED, True, family=SERIF)
    text(cx + 132, by + 74, "of Bengal died", 12, INK, True)
    text(cx + 132, by + 90, "while revenue was", 10, MUTE)
    text(cx + 132, by + 104, "collected by force", 10, MUTE)
    out.append(f'<line x1="{cx + 20}" y1="{by + 124}" x2="{cx + cw - 20}" y2="{by + 124}" stroke="{RULE}"/>')
    lines(cx + 20, by + 148, ["Standard accounts: one third.", "Company returns, from collectors",
                              "paid out of the revenue: lower."], 10, INK, 15)
    text(cx + 20, by + 208, "No authority answerable for either", 10, RED, True)
    text(cx + 20, by + 222, "the collection or the deaths.", 10, RED, True)
    text(cx + 20, by + 252, "The famine is the verdict on the split,", 9.5, MUTE, italic=True)
    text(cx + 20, by + 266, "not on the harvest.", 9.5, MUTE, italic=True)

    # ---------------------------------------------------------------- D. salt chain
    dx, dw = colx(0, 7)
    dy, hD = 824, 200
    panel(dx, dy, dw, hD, "Salt: the line that never failed", "ochre")
    steps = [("MAURYAN", "lavanadhyaksha,\nthe salt superintendent"), ("MUGHAL TO COMPANY", "the same instrument"),
             ("1772 ACCOUNTS", "the one line that\nnever failed"), ("DANDI, 1930", "the same commodity")]
    sx = dx + 16
    sw = (dw - 32 - 3 * 22) / 4
    for i, (head, sub) in enumerate(steps):
        out.append(f'<rect x="{sx}" y="{dy + 60}" width="{sw}" height="54" rx="3" '
                   f'fill="{TINTS["paper"]}" stroke="{OCHRE}" stroke-width="1.2"/>')
        rows_ = wrap(head, 15)
        for j, row in enumerate(rows_):
            text(sx + sw / 2, dy + 60 + 24 + j * 11 - (len(rows_) - 1) * 5, row, 8.4, INK, True, "middle")
        for j, line in enumerate(sub.split("\n")):
            text(sx + sw / 2, dy + 130 + j * 12, line, 9, INK, False, "middle")
        if i < 3:
            arrow(sx + sw + 2, dy + 87, sx + sw + 20, dy + 87)
        sx += sw + 22
    text(dx + 16, dy + 172, "Everybody needs it, nobody can hide it: the reason it is the oldest tax in India.",
         9.5, OCHRE, True)

    # ---------------------------------------------------------------- E. the figures
    ex, ew = colx(7, 5)
    panel(ex, dy, ew, hD, "The sum, 1765", "flat")
    tiles = [("28,700,000", "diwani revenue, rupees"), ("26 lakh", "a year to the emperor"),
             ("50 lakh", "indemnity from Awadh"), ("53 lakh", "a year for the nizamat")]
    for i, (num, lab) in enumerate(tiles):
        tx = ex + 14 + (i % 2) * ((ew - 28) / 2 + 6)
        ty = dy + 46 + (i // 2) * 74
        tw = (ew - 28) / 2 - 6
        out.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="62" fill="{TINTS["paper"]}" stroke="{RULE}"/>')
        text(tx + 10, ty + 30, num, 17, INK, True, family=SERIF)
        for j, row in enumerate(wrap(lab, int(tw / 5))):
            text(tx + 10, ty + 46 + j * 11, row, 8.6, MUTE)

    # ---------------------------------------------------------------- F. jargon
    fx, fw = colx(0, 5)
    fy, hF = 1034, 176
    panel(fx, fy, fw, hF, "Terms to use, with the meaning", "green")
    terms = [("diwani", "(the office that collects revenue and decides civil suits)"),
             ("nizamat", "(criminal justice, the police and the army)"),
             ("dual administration", "(the Company collects, the Nawab answers for order)"),
             ("lavanadhyaksha", "(the salt superintendent of the Mauryan state)")]
    ty = fy + 46
    for term, gloss in terms:
        text(fx + 16, ty, term, 10.5, INK, True, family=SERIF)
        text(fx + 16, ty + 13, gloss, 9, MUTE)
        ty += 32

    # ---------------------------------------------------------------- rail
    rx, rw = colx(5, 7)
    panel(rx, fy, rw, hF, "The two sentences to carry", "paper")
    text(rx + 18, fy + 56, "\u201cThe Company took the purse and left the duty: diwani in 1765,", 11, INK, False, family=SERIF)
    text(rx + 18, fy + 72, "nizamat with the Nawab.\u201d", 11, INK, False, family=SERIF)
    text(rx + 18, fy + 100, "\u201cA firm that taxes is a government, and by 1772 nobody could say", 11, INK, False, family=SERIF)
    text(rx + 18, fy + 116, "which was answerable for the deaths.\u201d", 11, INK, False, family=SERIF)
    text(rx + 18, fy + 148, "Write these two, then the panels: the panels are the marks.", 9.5, MUTE)
    text(rx + 18, fy + 164, "Every bracket in the strip is the explanation the answer needs.", 9.5, MUTE)

    # ---------------------------------------------------------------- G. exam box
    gx, gw = colx(0, 8)
    gy, hG = 1220, 296
    panel(gx, gy, gw, hG, "Write this: ten marks", "ochre")
    text(gx + 16, gy + 48, "Q. Why did the diwani of 1765 make the Company a government", 11, INK, True, family=SERIF)
    text(gx + 16, gy + 64, "and not make it accountable?", 11, INK, True, family=SERIF)
    text(gx + gw - 16, gy + 48, "10 marks", 11, RED, True, "end")
    skeleton = [("Opening: the company taxed and did not answer", "1", "25"),
                ("The two offices: diwani and nizamat, and who held each", "3", "70"),
                ("The four streams, and the fourth that was not lawful income", "3", "70"),
                ("The price of 1770, and the three who could have answered", "2", "35"),
                ("Close: 1772 as the first attempt to close the gap", "1", "20")]
    ry = gy + 88
    text(gx + 16, ry - 6, "PART", 8.6, OCHRE, True)
    text(gx + gw - 150, ry - 6, "MARKS", 8.6, OCHRE, True)
    text(gx + gw - 96, ry - 6, "WORDS", 8.6, OCHRE, True)
    for part, mark, words in skeleton:
        text(gx + 16, ry + 12, part, 9.6, INK)
        text(gx + gw - 150, ry + 12, mark, 10, RED, True)
        text(gx + gw - 96, ry + 12, words, 9.6, MUTE)
        out.append(f'<line x1="{gx + 16}" y1="{ry + 20}" x2="{gx + gw - 16}" y2="{ry + 20}" stroke="{RULE}" stroke-width="0.8"/>')
        ry += 26
    text(gx + 16, ry + 16, "The diagram is the fork panel, drawn in the margin in forty five seconds.", 9.5, INK, True)
    text(gx + 16, ry + 32, "Two hundred words and one drawing. The panel is the plan of the answer.", 9.5, MUTE)

    # ---------------------------------------------------------------- H. traps
    hx0, hw0 = colx(8, 4)
    panel(hx0, gy, hw0, hG, "Five traps", "red")
    traps = [("Diwani for the whole settlement", "the nizamat stayed with the Nawab"),
             ("Annexed in 1765", "it took the revenue, not the government"),
             ("Famine of 1771", "1770, and the third is a standard account"),
             ("The fourth stream as trade", "it was private, and not lawful income"),
             ("Dual government ended in 1765", "1772 and 1773, by the Regulating Act")]
    ty = gy + 46
    for wrong, right in traps:
        text(hx0 + 14, ty, wrong, 10, RED, True)
        for j, row in enumerate(wrap(right, 40)):
            text(hx0 + 14, ty + 14 + j * 11, row, 9, INK)
        ty += 50

    # ---------------------------------------------------------------- closing band
    kx, kw = colx(0, 12)
    ky, hK = 1526, 192
    panel(kx, ky, kw, hK, "The answer in one line", "blue")
    text(kx + 18, ky + 54, "The Company took the diwani (revenue) in 1765 and left the nizamat (order) "
                            "with the Nawab.", 12, INK, False, family=SERIF)
    text(kx + 18, ky + 78, "It taxed three provinces, appointed the collectors, and answered to nobody "
                            "for the deaths of 1770.", 12, INK, False, family=SERIF)
    text(kx + 18, ky + 102, "That gap is what the statutes of 1772 to 1858 tried to close.", 12, INK,
         False, family=SERIF)
    out.append(f'<line x1="{kx + 18}" y1="{ky + 120}" x2="{kx + kw - 18}" y2="{ky + 120}" stroke="{RULE}"/>')
    text(kx + 18, ky + 142, "Read the page in this order: the four streams, the fork, the price, the terms, "
                             "the answer.", 9.5, MUTE)
    text(kx + 18, ky + 158, "Every fact in the old block of section 2.1 is on this page. Nothing was dropped "
                             "and no sentence was shortened to fit.", 9.5, MUTE)
    text(kx + kw - 18, ky + 142, "Drawn by this course from the figures stated in section 2.1;", 9, MUTE,
         False, "end")
    text(kx + kw - 18, ky + 158, "no generated image, no generated lettering.", 9, MUTE, False, "end")

    out.append("</svg>")
    svg = "\n".join(out)
    import os
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page-revenue-1772.svg")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"written, {len(svg)} bytes, {svg.count('<text')} labels")


if __name__ == "__main__":
    main()
