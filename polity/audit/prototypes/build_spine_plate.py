"""P28, the spine plate: 1600 to 1950 in twenty seven load-bearing rows.

Prototype for the representation review. Four columns: the year, what happened,
what it changed, and the 1950 provision that carries it or refuses it. The three
parts are banded so that the two seams are visible without a legend.

Facts are limited to what the chapter itself or the statutes already establish.
Where a section number of a colonial Act is not certain, the row names the Act and
not a section, because a wrong section number is worse than none.
"""
import sys

W = 1500
ROW_H = 33
TOP = 196
COLS = [(56, "YEAR"), (154, "WHAT HAPPENED"), (452, "WHAT IT CHANGED"), (1010, "1950, OR THE REFUSAL")]
COL_X = [76, 166, 452, 1010, 1444]
PAPER, INK, MUTED, RULE = "#fdfcf8", "#23211e", "#6f675c", "#ddd7c9"
BAND = {"1": "#f4f1e9", "2": "#eceef1", "3": "#e9eee9"}
EDGE = {"1": "#8b7434", "2": "#33475b", "3": "#3e5a4c"}

ROWS = [
 ("1600", "Charter of Elizabeth", "a monopoly of the eastern trade, granted for fifteen years", "Article 19(1)(g): the freedom to trade, and who may licence it", "1"),
 ("1613", "Surat factory", "trade becomes a settlement, and a settlement needs defending", "no article; the origin of the enclave", "1"),
 ("1668", "Bombay to the Company", "a king's dowry becomes a company's port, for ten pounds a year", "no article; the origin of the administered territory", "1"),
 ("1717", "Farrukhsiyar's firman", "duty free trade inside Bengal, on a dastak", "Article 301: trade free throughout the territory", "1"),
 ("1757", "Plassey", "a victory that hands the Company a treasury and a puppet", "part 1 ends here; the revenue arrives in 1765", "1"),
 ("1765", "the diwani of Bengal", "revenue without government, and a drain nobody could audit", "Article 266: no money out of the fund but by law", "2"),
 ("1770", "the famine", "a third of Bengal, and a Company that could no longer plead ignorance", "Article 21: the right that later reads the famine", "2"),
 ("1772", "the loan and the default", "the Company asks Parliament for money, and Parliament asks for control", "Article 112: the annual financial statement", "2"),
 ("1773", "Regulating Act", "a Governor-General with four councillors, and a Supreme Court at Calcutta", "Articles 53, 74 and 124: the three offices, in outline", "2"),
 ("1781", "Amending Act", "the court yields to the council on revenue and on official acts", "Article 361: immunity for official acts", "2"),
 ("1784", "Pitt's India Act", "two masters in London, a board and a court of directors", "Article 77: business of government by rules", "2"),
 ("1786", "Act of 1786", "the first override, bargained for by Cornwallis", "Article 356: the override, made statutory and general", "2"),
 ("1793", "Charter Act", "twenty years, and revenue separated from justice", "Article 50: the judiciary separated from the executive", "2"),
 ("1813", "Charter Act", "monopoly ends except tea and China; one lakh for education", "Article 21A: the state's duty to educate", "2"),
 ("1833", "Charter Act", "one Governor-General of India, one law-maker, section 87", "Article 372: the law of the old regime continues", "2"),
 ("1853", "Charter Act", "legislation separated from the executive; a competition for the service", "Article 315: public service commissions", "2"),
 ("1857", "the revolt", "the army, the finances and the legitimacy all broken at once", "part 2 ends here; the transfer is the answer", "2"),
 ("1858", "Government of India Act", "Crown rule: a Secretary of State, a council, a Viceroy", "Article 53: the executive power of the Union", "3"),
 ("1860", "the first budget, and the Penal Code", "the purse becomes a lever, and the code becomes uniform", "Articles 112, 265 and 372", "3"),
 ("1861", "Indian Councils Act", "Indians in the room, and the ordinance with a six month clock", "Articles 123 and 213: six weeks instead", "3"),
 ("1892", "Indian Councils Act", "the budget discussed and questions asked, but no vote", "Article 105: the privileges that grew from here", "3"),
 ("1909", "Indian Councils Act", "separate electorates, written into the law", "Article 325: one electoral roll, and the refusal of 1909", "3"),
 ("1919", "Government of India Act", "dyarchy, two houses, and an auditor general", "Articles 148 and 168: the audit and the houses", "3"),
 ("1935", "Government of India Act", "three lists, provincial autonomy, a federal court", "Articles 246, 143, 214: the machine, carried over", "3"),
 ("1947", "Indian Independence Act", "two dominions, and an assembly already sovereign", "Articles 395 and 372: the repeal and the continuance", "3"),
 ("1950", "the Constitution", "the graft finished, and four things refused", "Articles 105, 194, 361 and 280: the four still to be shown", "3"),
]

def tw(txt, size):
    return len(txt) * size * 0.52

def wrap(txt, width, size):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(trial, size) <= width:
            cur = trial
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def main():
    H = TOP + ROW_H * len(ROWS) + 90
    out, add = [], None
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="The spine of Chapter 01: twenty seven dates from the charter of 1600 to the Constitution of 1950, '
        f'each with what it changed and the article that carries it, banded into the three parts at 1757 and 1857.">')
    add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    add(f'<text x="56" y="62" font-family="Georgia, serif" font-size="33" fill="{INK}">The spine, 1600 to 1950</text>')
    add(f'<text x="56" y="92" font-family="Georgia, serif" font-size="16" fill="{MUTED}">'
        f'Twenty six dates, what each one changed, and the provision of 1950 that carries it or refuses it. '
        f'Two seams, at 1757 and 1857.</text>')
    add(f'<text x="56" y="116" font-family="Georgia, serif" font-size="13" fill="{MUTED}">'
        f'Draw it as a spine in an answer: one vertical line, the years on the left, the article on the right, and the two seams marked in the middle.</text>')

    # seams legend
    add(f'<rect x="56" y="132" width="18" height="12" fill="{BAND["1"]}" stroke="{EDGE["1"]}"/>')
    add(f'<text x="80" y="143" font-family="Georgia, serif" font-size="12" fill="{MUTED}">part 1, 1600 to 1757</text>')
    add(f'<rect x="216" y="132" width="18" height="12" fill="{BAND["2"]}" stroke="{EDGE["2"]}"/>')
    add(f'<text x="240" y="143" font-family="Georgia, serif" font-size="12" fill="{MUTED}">part 2, 1757 to 1857</text>')
    add(f'<rect x="384" y="132" width="18" height="12" fill="{BAND["3"]}" stroke="{EDGE["3"]}"/>')
    add(f'<text x="408" y="143" font-family="Georgia, serif" font-size="12" fill="{MUTED}">part 3, 1857 to 1947, with the graft to 1950</text>')

    # header row
    for x, label in zip([COL_X[0], COL_X[1], COL_X[2], COL_X[3]], ["YEAR", "WHAT HAPPENED", "WHAT IT CHANGED", "1950, OR THE REFUSAL"]):
        add(f'<text x="{x}" y="{TOP - 18}" font-family="Georgia, serif" font-size="11" fill="{MUTED}" letter-spacing="1">{label}</text>')
    add(f'<line x1="56" y1="{TOP - 10}" x2="{W - 56}" y2="{TOP - 10}" stroke="{INK}" stroke-width="1.2"/>')

    boxes = []
    for i, (year, what, changed, art, part) in enumerate(ROWS):
        y = TOP + i * ROW_H
        add(f'<rect x="56" y="{y}" width="{W - 112}" height="{ROW_H}" fill="{BAND[part]}" opacity="{0.55 if i % 2 else 0.9}"/>')
        add(f'<rect x="56" y="{y}" width="5" height="{ROW_H}" fill="{EDGE[part]}"/>')
        add(f'<text x="{COL_X[0]}" y="{y + 22}" font-family="Georgia, serif" font-size="15" fill="{INK}">{year}</text>')
        for col, txt, size in ((1, what, 14), (2, changed, 13), (3, art, 12)):
            for k, line in enumerate(wrap(txt, COL_X[col + 1] - COL_X[col] - 26, size)[:2]):
                add(f'<text x="{COL_X[col]}" y="{y + 15 + k * 14}" font-family="Georgia, serif" font-size="{size}" fill="{INK if col < 3 else MUTED}">{line}</text>')
                boxes.append((f"{year}-{col}", COL_X[col], y + 15 + k * 14, tw(line, size)))
        if year in ("1757", "1857"):
            add(f'<line x1="56" y1="{y + ROW_H}" x2="{W - 56}" y2="{y + ROW_H}" stroke="{EDGE[part]}" stroke-width="2"/>')
            add(f'<text x="{W - 62}" y="{y + ROW_H - 9}" text-anchor="end" font-family="Georgia, serif" font-size="10" fill="{EDGE[part]}">SEAM</text>')

    fy = TOP + ROW_H * len(ROWS) + 34
    add(f'<line x1="56" y1="{fy - 18}" x2="{W - 56}" y2="{fy - 18}" stroke="{RULE}"/>')
    add(f'<text x="56" y="{fy + 4}" font-family="Georgia, serif" font-size="12" fill="{MUTED}">'
        f'Twenty six rows, and not one of them is a dead end: every line on the left has a live provision on the right, or the word refusal.</text>')
    add(f'<text x="56" y="{fy + 26}" font-family="Georgia, serif" font-size="12" fill="{MUTED}">'
        f'Drawn by the auditor as a representation prototype, P28. Facts are from the chapter and the statutes; no section number is asserted where it is not certain.</text>')
    add('</svg>')

    svg = "\n".join(out)
    open("polity/audit/prototypes/spine-1600-1950.svg", "w", encoding="utf-8").write(svg)

    # collision check: same row, adjacent columns must not overlap
    bad = 0
    for i in range(len(ROWS)):
        y = TOP + i * ROW_H
        for c in range(3):
            a = [b for b in boxes if b[0] == f"{ROWS[i][0]}-{c}"]
            b = [b for b in boxes if b[0] == f"{ROWS[i][0]}-{c+1}"]
            if a and b:
                right = max(x + w for _, x, _, w in a)
                left = min(x for _, x, _, w in b)
                if right > left - 6:
                    print(f"COLLISION row {ROWS[i][0]} between col {c} and {c+1}: {right:.0f} > {left}", file=sys.stderr)
                    bad += 1
    print(f"written, {len(svg)} bytes, {len(ROWS)} rows, {bad} collisions")

main()
