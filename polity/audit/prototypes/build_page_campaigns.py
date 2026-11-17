#!/usr/bin/env python3
"""Build page-campaigns.svg: six campaigns of station 3.6 on one mixed page.

Four carriers on one page, each chosen for what it does best:
  cards   for the six campaigns, five fields each
  arrows  for the lag between a movement and its instrument
  table   for the twelve organisations and their year
  text    for the answer box

Every cell is a fact from the station's own tables. Nothing is added.

    python3 build_page_campaigns.py
"""
import os

W, H = 1240, 1754
M = 36
INK, MUTE, RULE = '#12161a', '#5b6570', '#c9d0d6'
RED, BLUE, PALE = '#8c1c13', '#123a5c', '#f2f4f6'

CARDS = [
    ('Champaran', '1917', [
        ('Why', 'Tinkathia bound every tenant to plant indigo on three kathas in twenty.'),
        ('How', 'Statements taken village by village before any refusal; a section 144 order ignored.'),
        ('Who', 'Gandhi, Rajendra Prasad, Brajkishore Prasad; the planters association against.'),
        ('When', '15 April 1917 at Motihari; the inquiry committee appointed 13 June 1917.'),
        ('Won', 'The binding clause voided, and contracts over three years at a fixed rate voided.'),
    ]),
    ('Kheda', '1918', [
        ('Why', 'Harvest failed; suspension allowed only below four annas in the rupee.'),
        ('How', 'Crop measured village by village; the pledge taken at Nadiad, 22 March 1918.'),
        ('Who', 'Gandhi, Vallabhbhai Patel, Mohanlal Pandya, the onion thief.'),
        ('When', 'April to May 1918, crops and cattle attached; the district holds.'),
        ('Won', 'Conceded in substance, refused in form; collectors told to take only from those able.'),
    ]),
    ('Bardoli', '1928', [
        ('Why', 'Revision proposed about thirty per cent and notified twenty two.'),
        ('How', '69 of 90 patels and 11 of 35 talatis resigned; nothing resisted.'),
        ('Who', 'Vallabhbhai Patel, called Sardar here, and the resigning village officers.'),
        ('When', 'Resolution 12 February 1928; attachments March to June.'),
        ('Won', 'Settlement 4 August 1928; inquiry fixed the rise at 6.03 per cent.'),
    ]),
    ('Khilafat and non-cooperation', '1919 to 1922', [
        ('Why', 'The Caliphate at risk under Sevres, 10 August 1920; Rowlatt and the Punjab wrongs beside it.'),
        ('How', 'Titles surrendered; councils, courts, schools and foreign cloth boycotted; no violence.'),
        ('Who', 'Mohammad Ali, Shaukat Ali, Azad, Ajmal Khan, Hasrat Mohani, Gandhi.'),
        ('When', 'Khilafat Day 17 October 1919; campaign launched 1 August 1920; Tilak dies the same day.'),
        ('Won', 'Nothing. The grievance dissolved when Turkey abolished the Sultanate in November 1922.'),
    ]),
    ('Chauri Chaura', '1922', [
        ('Why', 'A picket outside a liquor shop arrested and beaten by the thana police.'),
        ('How', 'Not by plan: police fired, the crowd burned the thana, twenty two policemen died.'),
        ('Who', 'The peasants of Chauri Chaura, named in the trial record and nowhere else.'),
        ('When', '4 February 1922; three villagers and twenty two policemen dead.'),
        ('Won', 'The movement withdrawn by its own leadership; no statute, no inquiry, no concession.'),
    ]),
    ('The Malabar rising', '1921', [
        ('Why', 'Mappila tenants held on terms the British courts enforced, with eviction and renewal fees.'),
        ('How', 'Not by non-cooperation: after the mosque raid at Tirurangadi, 20 August 1921.'),
        ('Who', 'Ali Musaliar; Variyamkunnath Kunjahammed Haji, executed 20 January 1922.'),
        ('When', 'The siege, the firing, and a parallel authority raised in the district.'),
        ('Won', 'Suppressed. Official return: 2,339 killed, 1,652 wounded, 45,404 imprisoned.'),
    ]),
]

LAGS = [
    ('Pilgrim tax agitation', '1805 to 1840', 'Act X of 1840', 35),
    ('Indigo refusal, Bengal', '1859 to 1860', 'Indigo Commission, November 1860', 1),
    ('Pabna agrarian leagues', '1873', 'Bengal Tenancy Act 1885', 12),
    ('Deccan riots', '1875', "Deccan Agriculturists' Relief Act 1879", 4),
    ('Khilafat and non-cooperation', '1919 to 1922', 'none', None),
    ('Vaikom satyagraha', '1924 to 1925', 'temple entry, 1936', 12),
]

ORGS = [('Sannyasi and Fakir resistance', 1763), ('Indian Association', 1876),
        ('Servants of India Society', 1905), ('Bhikaiji Cama at Stuttgart', 1907),
        ('Ghadar party', 1913), ('All India Hindu Sabha', 1915),
        ('Justice Party', 1916), ('All India Trade Union Congress', 1920),
        ('Communist Party of India', 1925), ('Kakori', 1925),
        ('Congress Socialist Party', 1934), ('Forward Bloc', 1939)]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(text, chars):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) <= chars:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="DejaVu Sans, Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>']

    o.append(f'<rect x="{M}" y="{M}" width="{W - 2 * M}" height="86" fill="{PALE}"/>')
    o.append(f'<text x="{M + 16}" y="{M + 33}" font-size="24" font-weight="bold" fill="{INK}">'
             'Six campaigns, five fields, and what each one won</text>')
    o.append(f'<text x="{M + 16}" y="{M + 58}" font-size="13" fill="{MUTE}">'
             'Station 3.6. Cards for the campaigns, arrows for the lag, a table for the organisations, '
             'and one answer box.</text>')
    o.append(f'<text x="{M + 16}" y="{M + 76}" font-size="11" fill="{MUTE}">'
             'Every cell is a fact from the section tables. Read a card down, not across.</text>')

    # cards, three across, two down
    cw, ch, gap = 380, 380, 14
    y0 = M + 86 + 18
    for i, (name, years, fields) in enumerate(CARDS):
        cx = M + (i % 3) * (cw + gap)
        cy = y0 + (i // 3) * (ch + gap)
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="none" stroke="{RULE}"/>')
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="44" fill="{PALE}"/>')
        o.append(f'<text x="{cx + 12}" y="{cy + 20}" font-size="14" font-weight="bold" fill="{INK}">'
                 f'{esc(name)}</text>')
        o.append(f'<text x="{cx + 12}" y="{cy + 36}" font-size="11" fill="{MUTE}">{esc(years)}</text>')
        fy = cy + 58
        for label, text in fields:
            o.append(f'<text x="{cx + 12}" y="{fy}" font-size="10" font-weight="bold" fill="{BLUE}">'
                     f'{esc(label.upper())}</text>')
            fy += 14
            for line in wrap(text, 51):
                o.append(f'<text x="{cx + 12}" y="{fy}" font-size="13" fill="{INK}">{esc(line)}</text>')
                fy += 17
            fy += 8

    # lag band
    ly = y0 + 2 * (ch + gap) + 8
    o.append(f'<rect x="{M}" y="{ly}" width="{W - 2 * M}" height="262" fill="none" stroke="{RULE}"/>')
    o.append(f'<text x="{M + 14}" y="{ly + 26}" font-size="16" font-weight="bold" fill="{INK}">'
             'The lag from pressure to instrument</text>')
    o.append(f'<text x="{M + 460}" y="{ly + 26}" font-size="11" fill="{MUTE}">'
             'bar length is the wait; the cut arrow is the one that produced nothing</text>')
    for i, (name, years, produced, lag) in enumerate(LAGS):
        ry = ly + 58 + i * 32
        o.append(f'<text x="{M + 14}" y="{ry}" font-size="12.5" fill="{INK}">{esc(name)}</text>')
        o.append(f'<text x="{M + 300}" y="{ry}" font-size="11.5" fill="{MUTE}">{esc(years)}</text>')
        bx0, bx1, scale = M + 420, M + 700, 8.4
        if lag is None:
            o.append(f'<path d="M {bx0} {ry - 4} L {bx1} {ry - 4}" stroke="{RED}" stroke-width="2" '
                     'stroke-dasharray="9 6"/>')
            o.append(f'<text x="{bx1 + 12}" y="{ry}" font-size="11" fill="{RED}">arrow cut, no instrument</text>')
        else:
            o.append(f'<path d="M {bx0} {ry - 4} L {bx0 + lag * scale} {ry - 4}" stroke="{BLUE}" stroke-width="2.4"/>')
            o.append(f'<circle cx="{bx0}" cy="{ry - 4}" r="3.6" fill="{BLUE}"/>')
            o.append(f'<text x="{bx0 + lag * scale + 8}" y="{ry}" font-size="11" font-weight="bold" '
                     f'fill="{BLUE}">{lag}</text>')
            o.append(f'<text x="{M + 760}" y="{ry}" font-size="11.5" fill="{INK}">{esc(produced)}</text>')

    # organisations, two columns
    oy = ly + 278
    o.append(f'<rect x="{M}" y="{oy}" width="{W - 2 * M}" height="222" fill="none" stroke="{RULE}"/>')
    o.append(f'<text x="{M + 14}" y="{oy + 26}" font-size="16" font-weight="bold" fill="{INK}">'
             'Twelve organisations, and the year each enters the record</text>')
    for i, (name, year) in enumerate(ORGS):
        col, row = i // 6, i % 6
        ox = M + 16 + col * 580
        ry = oy + 58 + row * 27
        o.append(f'<text x="{ox}" y="{ry}" font-size="12.5" fill="{INK}">{esc(name)}</text>')
        o.append(f'<circle cx="{ox + 340}" cy="{ry - 4}" r="3" fill="{BLUE}"/>')
        o.append(f'<text x="{ox + 350}" y="{ry}" font-size="12" font-weight="bold" fill="{BLUE}">{year}</text>')

    # answer box
    ay = oy + 236
    o.append(f'<rect x="{M}" y="{ay}" width="{W - 2 * M}" height="196" fill="{PALE}"/>')
    o.append(f'<text x="{M + 16}" y="{ay + 26}" font-size="15" font-weight="bold" fill="{INK}">'
             'The answer these six cards write, in the hall</text>')
    lines = [
        'Six campaigns, three methods: inquiry before defiance, refusal without confrontation, and no plan at all.',
        'Four won something: Champaran voided a clause, Kheda a practice, Bardoli a rise from twenty two to 6.03.',
        'Two won nothing, and neither is a failure of method: Khilafat dissolved with the Sultanate, Chauri Chaura was stopped.',
        'And the instrument came late: 35 years from the pilgrim tax to Act X of 1840, 4 years from the Deccan riots.',
    ]
    for j, line in enumerate(lines):
        for k, sub in enumerate(wrap(line, 150)):
            o.append(f'<text x="{M + 16}" y="{ay + 56 + j * 30 + k * 17}" font-size="13" fill="{INK}">{esc(sub)}</text>')

    o.append(f'<text x="{M}" y="{H - 24}" font-size="11" fill="{MUTE}">'
             'Chapter 01, station 3.6. Drawn from the station tables. No external figure, no generated image.</text>')
    o.append('</svg>')

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page-campaigns.svg')
    open(path, 'w', encoding='utf-8').write('\n'.join(o))
    print('written', path)


if __name__ == '__main__':
    main()
