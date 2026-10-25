"""Chapter 01 final audit scorecard. Ten categories, ten marks each, one plate.

Geometry is fixed and measured: one row per category, bar length linear in the
score, the band that decides the verdict drawn across the plate. The script
prints any collision it can see rather than shipping a plate it has not checked.
"""
import sys

W, H = 1400, 960
PAPER = "#fdfcf8"
INK = "#23211e"
MUTED = "#6f675c"
RULE = "#d8d2c4"
BAR = "#33475b"
BAR_LOW = "#74383c"
BAR_MID = "#8b7434"
BAR_TOP = "#3e5a4c"

CATS = [
    ("1", "Causal problem statement", 9, "crisis, act, consequence for all fifteen"),
    ("2", "Pillar 1, trade and the monopoly", 7, "1694 and 1712 privileges absent"),
    ("3", "Pillar 2, London government", 9, "two masters stated as a mechanism"),
    ("4", "Pillar 3, council arithmetic", 8, "1935 council of three, one mention"),
    ("5", "Pillar 4, legislature and lists", 7, "Provincial List absent, Article 246 twice"),
    ("6", "Pillar 5, purse and audit", 5, "Article 266, 80th Amendment, 15th Commission absent"),
    ("7", "Pillar 6, judicature", 7, "codification unnamed, Article 124 once"),
    ("8", "The constitutional graft", 5, "Articles 105, 194, 361 absent"),
    ("9", "Subaltern and regional record", 4, "Champaran, Kheda, Bardoli, Moplah, Eka, Chauri Chaura absent"),
    ("10", "Typography and sources", 7, "33 of 139 caption clauses, 40 long paragraphs"),
]

LEFT = 470          # where the bars start
BARW = 620          # length of a full ten
ROW0 = 236
ROW_H = 56

def colour(score):
    if score >= 9: return BAR_TOP
    if score >= 7: return BAR
    if score >= 5: return BAR_MID
    return BAR_LOW

out = []
add = out.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'role="img" aria-label="Final audit scorecard for Chapter 01: eight of ten categories, '
    f'total 68 of 100, verdict Reject, with the two lowest scoring categories being the graft and the subaltern record.">')
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

# header
add(f'<text x="56" y="64" font-family="Georgia, serif" font-size="34" fill="{INK}">Chapter 01, final audit</text>')
add(f'<text x="56" y="98" font-family="Georgia, serif" font-size="17" fill="{MUTED}">'
    f'Ten categories, ten marks each. Two chapters, 79,977 words, 139 figures, 56 tables.</text>')
add(f'<text x="56" y="124" font-family="Georgia, serif" font-size="17" fill="{MUTED}">'
    f'Measured 26 October 2026 on 8d2f6ac. Gates closed, rubric open.</text>')

# verdict block
add(f'<rect x="1110" y="40" width="234" height="104" fill="#f1e5e5" stroke="{BAR_LOW}" stroke-width="1.5"/>')
add(f'<text x="1227" y="86" text-anchor="middle" font-family="Georgia, serif" font-size="42" fill="{BAR_LOW}">68</text>')
add(f'<text x="1227" y="112" text-anchor="middle" font-family="Georgia, serif" font-size="19" fill="{BAR_LOW}">REJECT</text>')
add(f'<text x="1227" y="132" text-anchor="middle" font-family="Georgia, serif" font-size="12" fill="{MUTED}">below 75, returns to research</text>')

# band ruler
add(f'<line x1="{LEFT}" y1="176" x2="{LEFT+BARW}" y2="176" stroke="{RULE}" stroke-width="1"/>')
for frac, lab, x in ((0.0, "0", LEFT), (0.75, "75", LEFT+BARW*0.75), (1.0, "100", LEFT+BARW)):
    add(f'<line x1="{x}" y1="170" x2="{x}" y2="182" stroke="{MUTED}" stroke-width="1"/>')
    add(f'<text x="{x}" y="166" text-anchor="middle" font-family="Georgia, serif" font-size="11" fill="{MUTED}">{lab}</text>')
add(f'<line x1="{LEFT+BARW*0.75}" y1="196" x2="{LEFT+BARW*0.75}" y2="{ROW0+ROW_H*10-18}" '
    f'stroke="{BAR_MID}" stroke-width="1" stroke-dasharray="4 4"/>')
add(f'<text x="{LEFT+BARW*0.75+8}" y="212" font-family="Georgia, serif" font-size="12" fill="{BAR_MID}">'
    f'the pass line, 75</text>')

# ruler header
add(f'<text x="56" y="212" font-family="Georgia, serif" font-size="12" fill="{MUTED}">CATEGORY</text>')
add(f'<text x="{LEFT-16}" y="212" text-anchor="end" font-family="Georgia, serif" font-size="12" fill="{MUTED}">MARKS</text>')

collisions = []
for k, (num, name, score, note) in enumerate(CATS):
    y = ROW0 + k * ROW_H
    add(f'<line x1="56" y1="{y-14}" x2="{LEFT+BARW+40}" y2="{y-14}" stroke="{RULE}" stroke-width="0.7"/>')
    add(f'<text x="56" y="{y+4}" font-family="Georgia, serif" font-size="13" fill="{MUTED}">{num}</text>')
    add(f'<text x="80" y="{y+4}" font-family="Georgia, serif" font-size="16" fill="{INK}">{name}</text>')
    add(f'<text x="{LEFT-16}" y="{y+4}" text-anchor="end" font-family="Georgia, serif" font-size="17" fill="{colour(score)}">{score}</text>')
    add(f'<rect x="{LEFT}" y="{y-12}" width="{BARW*score/10:.1f}" height="16" fill="{colour(score)}"/>')
    add(f'<text x="{LEFT+8}" y="{y+26}" font-family="Georgia, serif" font-size="12" fill="{MUTED}">{note}</text>')
    if len(note) * 6.1 > BARW + 220:
        collisions.append(("note too long", name, len(note)))

# total strip
ty = ROW0 + ROW_H * 10 + 6
add(f'<line x1="56" y1="{ty}" x2="{LEFT+BARW+40}" y2="{ty}" stroke="{INK}" stroke-width="1.4"/>')
add(f'<text x="56" y="{ty+34}" font-family="Georgia, serif" font-size="19" fill="{INK}">Total, ten categories</text>')
add(f'<text x="{LEFT-16}" y="{ty+36}" text-anchor="end" font-family="Georgia, serif" font-size="26" fill="{BAR_LOW}">68</text>')
add(f'<text x="56" y="{ty+70}" font-family="Georgia, serif" font-size="15" fill="{MUTED}">'
    f'Four categories carry the deficit: the purse, the graft, the subaltern record, and the pillar plate that is drawn and approved but not yet built into any station.</text>')

# footer
add(f'<line x1="56" y1="{H-58}" x2="{W-56}" y2="{H-58}" stroke="{RULE}" stroke-width="0.8"/>')
add(f'<text x="56" y="{H-32}" font-family="Georgia, serif" font-size="13" fill="{MUTED}">'
    f'Audited under the charter of the Chief Forensic Auditor. No chapter file was edited in this audit.</text>')
add('</svg>')

svg = "\n".join(out)
open("polity/audit/prototypes/scorecard-01.svg", "w", encoding="utf-8").write(svg)
for c in collisions:
    print("COLLISION", c, file=sys.stderr)
print(f"written, {len(svg)} bytes, total {sum(c[2] for c in CATS)}")
