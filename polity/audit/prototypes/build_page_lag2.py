#!/usr/bin/env python3
"""Build page-lag-2.svg: the six pressures, with the context the first version left out.

The first version of this page carried a name, two dates, a lag and an instrument for
each row, and a name and a year for each organisation. It was readable and it was thin:
the chapter's own table gives a "who" and a "what it did" for every organisation, and
thirty nine named people were sitting in that table while the page showed twelve names
and twelve years.

This version keeps the lag, which is the finding, and puts back what the plate dropped:
what each pressure was, who is named in it, and what it produced. Every word is lifted
from the chapter's own text and its two tables. Nothing is added.

    python3 build_page_lag2.py
"""
import os

W = 1240
M = 36
INK, MUTE, RULE = '#12161a', '#5b6570', '#c9d0d6'
RED, BLUE, PALE, CREAM = '#8c1c13', '#123a5c', '#f2f4f6', '#fdfcf8'
SANS = "DejaVu Sans, Verdana, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'DejaVu Serif', Palatino, serif"

# name, years, lag or None, instrument, what it was, who is named, what it produced
PRESSURES = [
    ('Pilgrim tax agitation', '1805 to 1840', 35, 'Act X of 1840',
     'Regulation XII of 5 September 1805 taxed pilgrims at Puri, Gaya and Allahabad, two to ten rupees by the payer\u2019s means, with a Collector of Pilgrim Tax at Puri.',
     'The Company\u2019s Collector at Puri; the Raja of Khurda, paid a fixed subvention; about nine lakh rupees a year at the end.',
     'Passed 20 April 1840. Collection at Puri stopped on 3 May 1840 and the Raja\u2019s subvention was cut with it. Revenue, not religion.'),
    ('Indigo refusal, Bengal', '1859 to 1860', 1, 'Indigo Commission; notification of November 1860',
     'Ryots in Nadia and elsewhere refused to sow indigo on their best land at the price the planter fixed, organised village by village.',
     'The ryots of Nadia; Dinabandhu Mitra, whose play Nil Darpan carried the grievance into Calcutta opinion; the Indigo Commission, reporting in 1860.',
     'A notification of November 1860 declared that no ryot could be compelled to grow indigo. An executive order, not a statute.'),
    ('Pabna agrarian leagues', '1873', 12, 'Bengal Tenancy Act 1885',
     'In Yusufshahi pargana the route was litigation, not refusal: a rent strike against illegal enhancement and a common fund to fight the zamindar\u2019s cases.',
     'The league members of Yusufshahi pargana. The chapter names no leader for this one, and this page does not invent one.',
     'Occupancy rights strengthened. It is the statute most directly traceable to an organised peasant demand.'),
    ('Deccan riots', '1875', 4, 'Deccan Agriculturists\u2019 Relief Act 1879',
     'Began at Supa in Poona district on 12 May. The crowds attacked the moneylender\u2019s bonds and account books, not his person.',
     'The ryots of the Deccan villages; the moneylenders whose bonds were burned. No leader is named in the chapter\u2019s record.',
     'Imprisonment for debt restricted, and the courts allowed to look behind a written bond.'),
    ('Khilafat and non-cooperation', '1919 to 1922', None, 'No instrument. Withdrawn 12 February 1922',
     'Titles surrendered, and the boycott of the councils, the courts, the schools and foreign cloth, with no violence of any kind: a religious demand and a political one in one campaign.',
     'Mohammad Ali and Shaukat Ali; Abul Kalam Azad, Hakim Ajmal Khan, Hasrat Mohani; M K Gandhi. Tilak died on the launch day, 1 August 1920.',
     'Nothing. Withdrawn by its own working committee at Bardoli after Chauri Chaura, and the grievance dissolved when Turkey abolished the Sultanate in November 1922.'),
    ('Vaikom satyagraha', '1924 to 1925', 12, 'Roads 1925 and 1928; Temple Entry Proclamation 1936',
     'A satyagraha in Travancore, 30 March 1924 to 23 November 1925, against the bar on the roads around the Mahadeva temple.',
     'T K Madhavan, K P Kesava Menon, K Kelappan, and Periyar, who came from the Tamil country to join it.',
     'Three of the four roads in 1925, the diversionary roads in November 1925, all temple roads in Travancore in 1928, and the temples by the Proclamation of 12 November 1936.'),
]

ORGS = [
    ('Sannyasi and Fakir resistance', 'first clash 1763, the raid at Bakerganj',
     'Majnu Shah, Bhabani Pathak',
     'Dispossessed sannyasis and madari fakirs raided Company factories and revenue offices in Bengal: the earliest armed resistance to Company fiscal extraction.'),
    ('Indian Association', '26 July 1876, Calcutta',
     'Surendranath Banerjea, Ananda Mohan Bose, Dwarkanath Ganguly',
     'An all India platform for agitation and for Indian entry to the civil service, nine years before the Congress, and it ran the 1877 agitation on the civil service age.'),
    ('Servants of India Society', '12 June 1905, Pune',
     'Gopal Krishna Gokhale, Gopal Krishna Deodhar, Natesh Appaji Dravid',
     'Salaried political workers under a pledge of poverty, which made constitutional advocacy a profession and trained the men of the councils of 1909 and 1919.'),
    ('Bhikaiji Cama at Stuttgart', '22 August 1907',
     'Bhikaiji Cama, Sardar Singh Rana',
     'A flag of green, saffron and red with eight lotuses and Vande Mataram, unfurled before delegates from many countries: the first claim of Indian sovereignty in an international forum.'),
    ('Ghadar party', '1913, the Astoria meeting 15 July',
     'Lala Har Dayal, Sohan Singh Bhakna, Kartar Singh Sarabha, Pandit Kanshi Ram',
     'The Pacific Coast Hindustan Association, printing Ghadar from 1 November 1913 and planning a mutiny for February 1915.'),
    ('All India Hindu Sabha', 'April 1915, Haridwar',
     'Madan Mohan Malaviya, Din Dayal Sharma, Swami Shraddhanand',
     'The all India body formed at the Kumbh with the provincial sabhas behind it. The name Hindu Mahasabha is adopted in 1921, and 1915 belongs to the Sabha.'),
    ('Justice Party', '20 November 1916; ministry December 1920',
     'P. Theagaraya Chetty, T.M. Nair, A. Subbarayalu Reddiar',
     'The South Indian Liberal Federation, which won the November 1920 council election and gave Madras the first ministry under dyarchy, operating from 1921.'),
    ('All India Trade Union Congress', '31 October 1920, Bombay',
     'Lala Lajpat Rai, Joseph Baptista, N.M. Joshi',
     'The first session, Lajpat Rai presiding and 64 unions affiliated. Labour entered the argument for special representation.'),
    ('Communist Party of India', '25 to 28 December 1925, Kanpur',
     'Satyabhakta, Singaravelu Chettiar, S.V. Ghate, Muzaffar Ahmad',
     'The first communist conference on Indian soil, which set up an open party. The group abroad met at Tashkent on 17 October 1920 and is a separate line.'),
    ('Kakori', '9 August 1925',
     'Ram Prasad Bismil, Ashfaqulla Khan, Roshan Singh, Rajendra Lahiri',
     'Ten men of the Hindustan Republican Association stopped the 8 Down train and took the treasury chest. The trial under section 121A is its clearest use.'),
    ('Congress Socialist Party', '17 May 1934, Patna',
     'Jayaprakash Narayan, Acharya Narendra Deva, Minoo Masani, Ram Manohar Lohia',
     'A caucus inside the Congress that carried economic rights and planning into the movement, and from there into the Directive Principles.'),
    ('Forward Bloc', '3 May 1939, Calcutta',
     'Subhas Chandra Bose, Sardul Singh Caveeshar, Senapati Bapat, Hemanta Kumar Basu',
     'Announced after Bose resigned the Congress presidency: the sharpest internal challenge to the strategy of the 1935 Act, and the reason for the 1939 disqualification crisis.'),
]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(text, chars):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) <= chars:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def txt(x, y, s, size=11.8, fill=INK, weight='normal', anchor='start', family=SANS, extra=''):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    fam = f' font-family="{family}"' if family else ''
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"'
            f'{fam}{a}{extra}>{esc(s)}</text>')


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="10" '
         f'viewBox="0 0 {W} 10" font-family="{SANS}">']
    body = []

    # header
    body.append(f'<rect x="0" y="0" width="{W}" height="120" fill="{PALE}"/>')
    body.append(txt(M + 16, 44, 'Six pressures from outside the councils, and what each produced',
                    size=25, weight='bold', family=SERIF))
    body.append(txt(M + 16, 70, 'The lag is the finding. A movement rarely gets a statute in the year it acts. '
                                'What the movement was, who is named in it, and what came out of it are on the same row.',
                    size=13, fill=MUTE))
    body.append(txt(M + 16, 92, 'Station 1.19 of chapter 1. Every cell from the chapter\u2019s own text and its two tables. '
                                'Years are the start of the movement to the instrument, wherever the instrument came.',
                    size=11, fill=MUTE))
    body.append(txt(M + 16, 109, 'dot: the movement acts    arrowhead: the instrument arrives    label: the lag in years    '
                                 'dashed: no instrument at all',
                    size=10.6, fill=MUTE))
    y = 120 + 14

    body.append(txt(M, y + 14, 'The lag from pressure to instrument', size=15, weight='bold', family=SERIF))
    y += 26

    # the six pressure rows
    for name, years, lag, instrument, what, who, produced in PRESSURES:
        what_l = wrap(what, 118)
        who_l = wrap(who, 118)
        res_l = wrap(produced, 118)
        inst_l = wrap(instrument, 40)
        h = 74 + (len(what_l) + len(who_l) + len(res_l)) * 16.5 + 10
        body.append(f'<rect x="{M}" y="{y}" width="{W - 2 * M}" height="{h}" fill="#ffffff" stroke="{RULE}"/>')
        body.append(f'<rect x="{M}" y="{y}" width="4" height="{h}" fill="{RED if lag is None else BLUE}"/>')
        body.append(txt(M + 16, y + 28, name, size=17, weight='bold', family=SERIF))
        body.append(txt(M + 16, y + 46, years, size=11, fill=MUTE))

        # the lag measure
        ax0, ax1 = 330, 720
        if lag is None:
            body.append(f'<line x1="{ax0}" y1="{y + 34}" x2="{ax1}" y2="{y + 34}" stroke="{RED}" '
                        f'stroke-width="2" stroke-dasharray="7 6"/>')
            body.append(f'<path d="M {ax1} {y + 34} l -13 -6 l 0 12 z" fill="{RED}"/>')
            body.append(txt((ax0 + ax1) / 2, y + 24, 'arrow cut', size=11, weight='bold', fill=RED, anchor='middle'))
        else:
            body.append(f'<circle cx="{ax0}" cy="{y + 34}" r="4.2" fill="{BLUE}"/>')
            body.append(f'<line x1="{ax0}" y1="{y + 34}" x2="{ax1}" y2="{y + 34}" stroke="{BLUE}" stroke-width="2"/>')
            body.append(f'<path d="M {ax1} {y + 34} l -13 -6 l 0 12 z" fill="{BLUE}"/>')
            label = f'{lag} years'
            lw = len(label) * 6.6 + 14
            body.append(f'<rect x="{(ax0 + ax1) / 2 - lw / 2}" y="{y + 12}" width="{lw}" height="17" '
                        f'fill="#ffffff" stroke="{RULE}"/>')
            body.append(txt((ax0 + ax1) / 2, y + 24.5, label, size=11, weight='bold', anchor='middle'))

        for i, line in enumerate(inst_l):
            body.append(txt(742, y + 30 + i * 15, line, size=12.6, weight='bold',
                            fill=RED if lag is None else INK))

        yy = y + 70
        for label, lines, fill in (('WHAT IT WAS', what_l, INK), ('WHO IS NAMED', who_l, INK),
                                   ('WHAT IT PRODUCED', res_l, INK)):
            body.append(txt(M + 16, yy, label, size=9.6, weight='bold', fill=MUTE))
            for line in lines:
                body.append(txt(M + 132, yy, line, size=11.8, fill=fill))
                yy += 16.5
            yy += 1
        y += h + 10

    # the organisations, who and what
    y += 8
    body.append(txt(M, y + 14, 'Twelve organisations, and the year, the people and the work', size=15,
                    weight='bold', family=SERIF))
    body.append(txt(M, y + 34, 'The movement register of the station, one row per entry. The first version of this page '
                               'printed the name and the year and dropped the other two columns; this one carries all four.',
                    size=11.4, fill=MUTE))
    y += 50

    colw = (W - 2 * M - 18) // 2
    col_ys = [y, y]
    for i, (oname, odate, owho, owhat) in enumerate(ORGS):
        c = 0 if i < 6 else 1
        x = M + c * (colw + 18)
        yy = col_ys[c]
        what_l = wrap(owhat, 78)
        who_l = wrap(owho, 78)
        h = 52 + len(who_l) * 15 + len(what_l) * 15 + 12
        body.append(f'<rect x="{x}" y="{yy}" width="{colw}" height="{h}" fill="#ffffff" stroke="{RULE}"/>')
        body.append(txt(x + 14, yy + 24, oname, size=13, weight='bold', family=SERIF))
        body.append(txt(x + 14, yy + 41, odate, size=10.6, fill=MUTE))
        ry = yy + 58
        body.append(txt(x + 14, ry, 'WHO', size=9.2, weight='bold', fill=MUTE))
        for line in who_l:
            body.append(txt(x + 58, ry, line, size=11, fill=INK))
            ry += 15
        ry += 2
        body.append(txt(x + 14, ry, 'WHAT', size=9.2, weight='bold', fill=MUTE))
        for line in what_l:
            body.append(txt(x + 58, ry, line, size=11, fill=INK))
            ry += 15
        col_ys[c] = yy + h + 10
    y = max(col_ys) + 8

    # footer
    body.append(f'<rect x="{M}" y="{y}" width="{W - 2 * M}" height="150" fill="{PALE}" stroke="{RULE}"/>')
    body.append(txt(M + 16, y + 28, 'The four numbers to carry out of this page, and what the page now carries', size=14,
                    weight='bold', family=SERIF))
    lines = [
        '35 years from the pilgrim tax agitation to Act X of 1840, the longest lag in the chapter.',
        '4 years from the Deccan riots to relief in 1879, the shortest, because a rent case already existed.',
        '12 years twice: Pabna to the Tenancy Act of 1885, and Vaikom to temple entry in 1936.',
        'None, and only once: 1919 to 1922, withdrawn by its own leadership before anything was drafted.',
    ]
    for i, line in enumerate(lines):
        body.append(txt(M + 16, y + 52 + i * 17, line, size=11.6))
    body.append(txt(M + 16, y + 132, 'Carried here and not in the first version: 6 statements of what each pressure was, '
                                     '6 lists of who is named, 6 statements of what it produced, 39 named people and '
                                     '12 statements of what each organisation did.',
                    size=11, fill=MUTE))
    y += 150 + 16

    body.append(txt(M, y, 'Chapter 1, station 1.19. Drawn from the station\u2019s own tables and text, no external figure.',
                    size=10, fill=MUTE))
    y += 14

    o[0] = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" '
            f'viewBox="0 0 {W} {y}" font-family="{SANS}">')
    out = o[0] + f'<rect width="{W}" height="{y}" fill="{CREAM}"/>' + ''.join(body) + '</svg>'

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'page-lag-2.svg'), 'w', encoding='utf-8') as fh:
        fh.write(out)
    print('wrote page-lag-2.svg', len(out), 'bytes, height', y, 'text nodes', out.count('<text'))


if __name__ == '__main__':
    main()
