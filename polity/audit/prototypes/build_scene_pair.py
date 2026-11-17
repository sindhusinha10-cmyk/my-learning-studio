"""Scene pair prototype, 1773: a character card and the room he walked into.

Two panels on one plate, which is the smallest full instance of the scene system:

  left   the character card: who he was, what he wanted, what stopped him, and
         the article his office became
  right  the room: the four men the Act put beside him, and the arithmetic that
         defeated him

No likeness is drawn and none is generated. A card without a verified portrait
carries an emblem and says so, because a face that cannot be sourced is not
evidence.
"""
import sys

W, H = 1520, 940
PAPER, INK, MUTED, RULE = "#fdfcf8", "#23211e", "#6f675c", "#ddd7c9"
AMBER, INDIGO, GREEN, CRIMSON = "#96603f", "#33475b", "#3e5a4c", "#74383c"
TINT = "#f4f1e9"


def tw(t, s):
    return len(t) * s * 0.52


def wrap(t, width, size):
    words, lines, cur = t.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(trial, size) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


FIELDS = [
    ("APPOINTED BY", "the Court of Directors, in London, and not by the Crown"),
    ("IN OFFICE", "Governor of Bengal from 1772, Governor-General of Bengal from 1774 to 1785"),
    ("WHAT HE WANTED", "one authority in Calcutta, his own, so that Bengal could be governed and not only taxed"),
    ("WHAT STOOD IN THE WAY", "four councillors, named in the statute, who outvoted him three to one and could not be removed"),
    ("WHAT IT COST HIM", "his council overruled him, Francis fought him, and he was impeached in 1788 and acquitted in 1795"),
    ("THE ARTICLE IT BECAME", "Article 74: a council whose advice the head of state must take, and Article 78: the duty to report"),
]


def main():
    out = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="A scene pair for 1773: on the left a character card for Warren Hastings, what he wanted and what '
        f'stopped him; on the right the room of the council of 1774, four named councillors who could outvote him three '
        f'to one, and the note that the Act gave him a chair and not a veto.">')
    add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # titles
    add(f'<text x="48" y="58" font-family="Georgia, serif" font-size="30" fill="{INK}">1773, a man and a room</text>')
    add(f'<text x="48" y="86" font-family="Georgia, serif" font-size="15" fill="{MUTED}">'
        f'The pair a station uses when the statute is decided by people: the character card, then the scene. '
        f'Sixty seconds to read, forty five to redraw.</text>')

    # ---------------- left panel: the card ----------------
    add(f'<rect x="48" y="110" width="660" height="{H - 200}" fill="{TINT}" stroke="{RULE}"/>')
    add(f'<text x="76" y="146" font-family="Georgia, serif" font-size="11" fill="{AMBER}" letter-spacing="2">THE MAN</text>')
    add(f'<text x="76" y="182" font-family="Georgia, serif" font-size="26" fill="{INK}">Warren Hastings</text>')
    add(f'<text x="76" y="206" font-family="Georgia, serif" font-size="13" fill="{MUTED}">1732 to 1818. The first man to hold the office the Act created.</text>')

    # emblem, not a face
    add(f'<rect x="76" y="228" width="150" height="170" fill="{PAPER}" stroke="{MUTED}" stroke-width="1"/>')
    add(f'<circle cx="151" cy="292" r="34" fill="none" stroke="{AMBER}" stroke-width="2"/>')
    add(f'<circle cx="151" cy="292" r="24" fill="none" stroke="{AMBER}" stroke-width="1"/>')
    add(f'<path d="M151 268 L151 316 M127 292 L175 292" stroke="{AMBER}" stroke-width="1.4"/>')
    add(f'<path d="M133 350 L151 330 L169 350" fill="none" stroke="{AMBER}" stroke-width="1.8"/>')
    add(f'<text x="151" y="378" text-anchor="middle" font-family="Georgia, serif" font-size="9" fill="{MUTED}">a seal, not a face</text>')
    add(f'<text x="248" y="252" font-family="Georgia, serif" font-size="11" fill="{MUTED}">NO PORTRAIT IS DRAWN</text>')
    for k, line in enumerate(wrap("A likeness that cannot be sourced is not evidence. Where an archive holds an engraving "
                                  "with a clear licence, it goes here with the licence and the retrieval date. Otherwise the "
                                  "card carries an emblem and says so.", 400, 12)):
        add(f'<text x="248" y="{272 + k * 16}" font-family="Georgia, serif" font-size="12" fill="{INK}">{line}</text>')

    y = 424
    for label, text in FIELDS:
        add(f'<line x1="76" y1="{y - 14}" x2="680" y2="{y - 14}" stroke="{RULE}" stroke-width="0.7"/>')
        add(f'<text x="76" y="{y + 4}" font-family="Georgia, serif" font-size="10" fill="{AMBER}" letter-spacing="1.5">{label}</text>')
        for k, line in enumerate(wrap(text, 588, 13)):
            add(f'<text x="76" y="{y + 26 + k * 17}" font-family="Georgia, serif" font-size="13" fill="{INK}">{line}</text>')
        y += 26 + 17 * len(wrap(text, 588, 13)) + 14

    # ---------------- right panel: the room ----------------
    add(f'<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTED}"/></marker></defs>')
    add(f'<rect x="736" y="110" width="{W - 784}" height="{H - 200}" fill="{PAPER}" stroke="{RULE}"/>')
    add(f'<text x="764" y="146" font-family="Georgia, serif" font-size="11" fill="{INDIGO}" letter-spacing="2">THE ROOM, 1774</text>')
    add(f'<text x="764" y="176" font-family="Georgia, serif" font-size="20" fill="{INK}">Four men he could not dismiss</text>')
    for k, line in enumerate(wrap("The statute named them. He did not choose them, he could not remove them, and each of them held one vote.", 660, 12)):
        add(f'<text x="764" y="{202 + k * 17}" font-family="Georgia, serif" font-size="12" fill="{MUTED}">{line}</text>')

    seats = [("CLAVERING", 764), ("MONSON", 900), ("BARWELL", 1040), ("FRANCIS", 1180)]
    for name, x in seats:
        add(f'<rect x="{x}" y="252" width="128" height="58" rx="6" fill="{PAPER}" stroke="{INDIGO}" stroke-width="1.4"/>')
        add(f'<text x="{x + 64}" y="276" text-anchor="middle" font-family="Georgia, serif" font-size="12" fill="{INDIGO}">{name}</text>')
        add(f'<text x="{x + 64}" y="296" text-anchor="middle" font-family="Georgia, serif" font-size="10" fill="{MUTED}">councillor, one vote</text>')
        add(f'<line x1="{x + 64}" y1="310" x2="{x + 64}" y2="414" stroke="{INDIGO}" stroke-width="1.2"/>')

    add(f'<text x="764" y="438" font-family="Georgia, serif" font-size="12" fill="{INDIGO}">three votes out of four carry a question, and the three were usually against him</text>')

    add(f'<rect x="900" y="462" width="330" height="92" rx="6" fill="{TINT}" stroke="{MUTED}"/>')
    add(f'<text x="1065" y="492" text-anchor="middle" font-family="Georgia, serif" font-size="14" fill="{INK}">the council table</text>')
    add(f'<text x="1065" y="514" text-anchor="middle" font-family="Georgia, serif" font-size="12" fill="{MUTED}">every question is put here</text>')
    add(f'<text x="1065" y="534" text-anchor="middle" font-family="Georgia, serif" font-size="12" fill="{MUTED}">and decided by the majority</text>')

    add(f'<line x1="1065" y1="554" x2="1065" y2="600" stroke="{MUTED}" stroke-width="1.4" marker-end="url(#arr)"/>')
    add(f'<text x="1080" y="584" font-family="Georgia, serif" font-size="11" fill="{MUTED}">his one vote arrives last</text>')

    add(f'<rect x="990" y="606" width="150" height="60" rx="6" fill="{CRIMSON}" opacity="0.12" stroke="{CRIMSON}"/>')
    add(f'<text x="1065" y="632" text-anchor="middle" font-family="Georgia, serif" font-size="13" fill="{CRIMSON}">HASTINGS</text>')
    add(f'<text x="1065" y="652" text-anchor="middle" font-family="Georgia, serif" font-size="11" fill="{MUTED}">Governor-General, one vote</text>')

    add(f'<text x="764" y="716" font-family="Georgia, serif" font-size="13" fill="{INK}">The Act of 1773 gave him a chair and not a veto.</text>')
    for k, line in enumerate(wrap("He could delay, and he could not decide. The casting vote settled a tie and nothing more, so two "
                                  "councillors who agreed with each other could govern Bengal and ignore him. That is the mechanism "
                                  "Article 74 reversed in 1950: advice that binds.", 660, 12)):
        add(f'<text x="764" y="{738 + k * 17}" font-family="Georgia, serif" font-size="12" fill="{MUTED}">{line}</text>')

    # footer
    add(f'<line x1="48" y1="{H - 62}" x2="{W - 48}" y2="{H - 62}" stroke="{RULE}"/>')
    add(f'<text x="48" y="{H - 36}" font-family="Georgia, serif" font-size="11" fill="{MUTED}">'
        f'Scene pair prototype, drawn by the auditor. Left: the card that introduces a person. Right: the room that decides. '
        f'Both carry their own text; no generated lettering is used anywhere.</text>')
    add('</svg>')

    svg = "\n".join(out)
    open("polity/audit/prototypes/scene-pair-1773.svg", "w", encoding="utf-8").write(svg)

    # crude collision tripwire: the six field blocks must end above the footer band
    if y > H - 90:
        print(f"OVERFLOW: left panel ends at {y}, plate bottom is {H}", file=sys.stderr)
    print(f"written, {len(svg)} bytes, left panel ends at y={y}")


main()
