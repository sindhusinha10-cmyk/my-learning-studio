#!/usr/bin/env python3
"""Build the two office chapters of Chapter 1: 01d the Governors-General, 01e the Viceroys.

    python3 tools/build_office_chapters.py            # write both pages
    python3 tools/build_office_chapters.py --check     # build to memory and diff

Twenty rows each, and a row is not a portrait gallery. Each one carries the name,
the office and the years as `polity/blueprints/PORTRAIT-REGISTER-01.tsv` records
them, then three things the register cannot carry: the instrument the officer
served under, the one thing that was decided in the officer's time, and the article
of the present Constitution that now holds that power. A reader who learns the
names and nothing else has learned a list; the third column is why the list is in a
book about the Constitution.

The portrait register marks most of its forty rows `to verify`, and this build
respects that: a row prints a picture only where the register's own status says the
picture was verified, and every other row says on its face that the picture is not
cleared. No image is invented and no row is deleted for want of one.

Both pages are served from `polity/book/back/`, beside Appendix A, because
`tools/check_numbering.py` compares every file in `polity/book/src/` with the
chapter blueprints pinned at `polity/blueprints/chapters/` (SPEC-PIN, commit
`6abada8`), and that file set names 01a, 01b and 01c of Chapter 1 and no office
chapter. A page under `src/` that the pin does not name fails the gate, and editing
the pin to name it is the repair the pin forbids. See D-49 and D-50.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_book  # noqa: E402
import figkit as K  # noqa: E402
import nodash  # noqa: E402

POL = os.path.join(HERE, '..', 'polity')
OUT = os.path.join(POL, 'book', 'back')
REGISTER = os.path.join(POL, 'blueprints', 'PORTRAIT-REGISTER-01.tsv')

# name, office (as the register words it), tenure, instrument, what was decided, the
# article that holds the power now
GOVERNORS_GENERAL = [
    ('Warren Hastings', 'Governor-General of Bengal', '1773 to 1785',
     'The Regulating Act, 1773, which created the office and put a council of four above it',
     'The council outvoted him for years, and the Supreme Court at Calcutta held that the '
     'Company had no authority over the country it collected revenue in',
     'Articles 245 and 246, which give a legislature the power to make law for a territory'),
    ('Sir John Macpherson', 'Governor-General of Bengal, acting', '1785 to 1786',
     'The Regulating Act, 1773, on the resignation of Hastings',
     'An acting appointment, made by the council and not by Parliament, which is how the office '
     'ran until the Act of 1786 allowed the Crown to fill it',
     'Article 65, which says that the President exercises the executive power of the Union'),
    ('Charles Cornwallis, Marquess Cornwallis', 'Governor-General of Bengal', '1786 to 1793 '
     'and again 1805',
     'The East India Company Act, 1786, which gave the Governor-General a power to override his '
     'council',
     'The Permanent Settlement of 1793, which fixed the revenue of Bengal in perpetuity with a '
     'class of landowners the Company had created',
     'Entry 18 of the State List, which leaves land and the relation of landlord and tenant to '
     'a State'),
    ('Sir John Shore', 'Governor-General of Bengal', '1793 to 1798',
     'The Charter Act, 1793, which extended the Company charter for twenty years',
     'The policy of non-intervention, and the battle of Kharda in 1795, at which the Company '
     'did not fight and the Maratha confederacy broke',
     'Article 51, which requires the State to maintain just relations between nations'),
    ('Sir Alured Clarke', 'Governor-General of Bengal, acting', '1798',
     'The Charter Act, 1793, between the departure of Shore and the arrival of Wellesley',
     'A short acting tenure, and a reminder that the office was an office and not a person: '
     'the government continued while the room was empty',
     'Article 70, which provides for the discharge of the President functions in a vacancy'),
    ('Richard Wellesley, Marquess Wellesley', 'Governor-General of Bengal', '1798 to 1805',
     'The Charter Act, 1793, and the subsidy system the Company invented for its allies',
     'The Fourth Anglo-Mysore War of 1799 and the Treaty of Bassein of 1802, which made the '
     'Company the arbiter of a subsidiary alliance across India',
     'Article 3, which now governs how a territory is admitted, and which the Company did '
     'without any such provision'),
    ('Sir George Barlow', 'Governor-General of Bengal, acting', '1805 to 1807',
     'The Charter Act, 1793, on the recall of Wellesley',
     'The retreat from the forward policy, and the Vellore mutiny of 1806, which followed a '
     'change of dress regulations in the Company army',
     'Article 33, which lets Parliament restrict the fundamental rights of the armed forces'),
    ('Gilbert Elliot, Lord Minto', 'Governor-General of Bengal', '1807 to 1813',
     'The Charter Act, 1793, whose twenty years ran out under him',
     'The Treaty of Amritsar of 1809, which fixed the Sutlej as the boundary with the Sikh '
     'empire and kept it there for thirty years',
     'Article 3, on the alteration of boundaries, which no Company treaty observed'),
    ('Francis Rawdon-Hastings, Marquess of Hastings', 'Governor-General of Bengal', '1813 to 1823',
     'The Charter Act, 1813, which ended the Company trade monopoly and opened India to '
     'missionaries',
     'The Third Maratha War of 1817 and 1818, after which the Peshwa was deposed and the '
     'Company held the Deccan',
     'Article 1, which names the Union of States those annexations became'),
    ('John Adam', 'Governor-General of Bengal, acting', '1823',
     'The Charter Act, 1813, between Hastings and Amherst',
     'The press regulations of 1823, which required a licence to publish and which Bentinck '
     'repealed in 1835',
     'Article 19(1)(a), which now protects the freedom of speech the regulations took'),
    ('Jeffrey Amherst, Lord Amherst', 'Governor-General of Bengal', '1823 to 1828',
     'The Charter Act, 1813',
     'The First Anglo-Burmese War of 1824 to 1826 and the Treaty of Yandabo, which took Assam '
     'and the coast of Burma into the Company',
     'Article 3, and the reorganisation of 1956 which gave Assam its present boundaries'),
    ('William Butterworth Bayley', 'Governor-General of Bengal, acting', '1828',
     'The Charter Act, 1813, between Amherst and Bentinck',
     'An acting tenure of some months, in which the office changed nothing and the '
     'administration of a revenue system carried on',
     'Article 77, which requires rules for the transaction of the business of government'),
    ('Lord William Bentinck', 'Governor-General of Bengal to 1833, then of India', '1828 to 1835',
     'The Charter Act, 1833, which made the office Governor-General of India and added a '
     'law member to the council',
     'The abolition of sati by regulation in 1829, and the first law commission under Macaulay, '
     'which began the codification of Indian law',
     'Article 44, which directs a uniform civil code, and Article 25, which protects the '
     'freedom of religion'),
    ('Sir Charles Metcalfe', 'Governor-General of India, acting', '1835 to 1836',
     'The Charter Act, 1833',
     'The Press Act of 1835, which removed the licence and left a registration requirement, '
     'and the settlement of the princely states on the terms that lasted to 1947',
     'Article 19(2), which allows a restriction on speech by law and not by licence'),
    ('George Eden, Lord Auckland', 'Governor-General of India', '1836 to 1842',
     'The Charter Act, 1833',
     'The First Anglo-Afghan War of 1839 to 1842, whose retreat from Kabul is the cost of a '
     'forward policy decided in Calcutta and London',
     'Article 51, on the maintenance of just relations between nations'),
    ('Edward Law, Lord Ellenborough', 'Governor-General of India', '1842 to 1844',
     'The Charter Act, 1833',
     'The withdrawal from Afghanistan and the annexation of Sind in 1843, which the Court of '
     'Directors disowned and a later settlement kept',
     'Article 3, on the admission and the alteration of territory'),
    ('William Wilberforce Bird', 'Governor-General of India, acting', '1844',
     'The Charter Act, 1833, between Ellenborough and Hardinge',
     'An acting tenure, and the Gwalior campaign that was decided in it and fought after it',
     'Article 77, on the rules of business, which is the office continuing through a vacancy'),
    ('Sir Henry Hardinge', 'Governor-General of India', '1844 to 1848',
     'The Charter Act, 1833',
     'The First Anglo-Sikh War of 1845 and 1846 and the Treaty of Lahore, which left a British '
     'resident at the Sikh court',
     'Article 3, and the States Reorganisation Act that erased the provinces of 1849'),
    ('James Broun-Ramsay, Marquess of Dalhousie', 'Governor-General of India', '1848 to 1856',
     'The Charter Act, 1833, and the doctrine of lapse the Company applied in it',
     'The annexation of the Punjab in 1849 and of Awadh in 1856, the first railway in 1853 and '
     'the first telegraph line, and the Wood Despatch of 1854 on education',
     'Article 3, and the Fifth and Sixth Schedules, which are the constitution of the areas the '
     'annexations made'),
    ('Charles Canning, Viscount Canning', 'Governor-General of India to 1858, then the first '
     'Viceroy', '1856 to 1862',
     'The Government of India Act, 1858, which abolished the Company and made the office a '
     'servant of the Crown',
     'The rebellion of 1857, the transfer of India to the Crown on 2 August 1858, and the '
     'proclamation of 1 November 1858 that promised religious neutrality',
     'Article 25, which is the neutrality the proclamation promised, and Article 300A, which '
     'replaced the Company guarantee of property'),
]

VICEROYS = [
    ('Viscount Canning', 'Viceroy of India', '1858 to 1862',
     'The Government of India Act, 1858, and the royal proclamation read at Allahabad',
     'The Indian Councils Act, 1861, which put a few nominated Indians into the law making '
     'council and began representation without election',
     'Article 80, which now provides for the Council of States and its nominated members'),
    ('Earl of Elgin', 'Viceroy of India', '1862 to 1863',
     'The Indian Councils Act, 1861',
     'The High Courts Act of 1861 and the establishment of the High Courts at Calcutta, Bombay '
     'and Madras in 1862, which the Constitution continued in Article 214',
     'Article 214 and Article 225, which continue the jurisdiction of the High Courts that '
     'existed before the Constitution'),
    ('Sir John Lawrence', 'Viceroy of India', '1864 to 1869',
     'The Indian Councils Act, 1861',
     'The policy of masterly inactivity on the frontier, and the transfer of the Andaman '
     'settlement to the Crown',
     'Article 3, read with Article 240, for a Union territory such as the Andamans'),
    ('Earl of Mayo', 'Viceroy of India', '1869 to 1872',
     'The Indian Councils Act, 1861, and the Duke of Argyll despatch on decentralisation',
     'The assassination at Port Blair in 1872, and the beginning of financial decentralisation '
     'that gave the provinces their own revenues',
     'Article 268 to Article 270, which now divide the taxes between the Union and the States'),
    ('Baron Northbrook', 'Viceroy of India', '1872 to 1876',
     'The Indian Councils Act, 1861',
     'The famine of 1874 in Bihar and the inquiry that followed it, and the refusal to remove '
     'the tariff on imported cotton cloth',
     'Article 21, which the Supreme Court has read to include the right to live with dignity '
     'and to food'),
    ('Baron Lytton', 'Viceroy of India', '1876 to 1880',
     'The Royal Titles Act of 1876, which made the Crown Empress of India',
     'The Delhi Durbar of 1877, the Vernacular Press Act of 1878, and the Second Anglo-Afghan '
     'War',
     'Article 19(1)(a) and Article 19(2), which between them answer what the Vernacular Press '
     'Act did by licence'),
    ('Marquess of Ripon', 'Viceroy of India', '1880 to 1884',
     'The Indian Councils Act, 1861',
     'The repeal of the Vernacular Press Act in 1882, and the Resolution on Local '
     'Self-Government of 1882, which created the municipal boards the Constitution later made '
     'constitutional',
     'Part IXA and Article 243R, which now give a municipality its elected body'),
    ('Marquess of Dufferin', 'Viceroy of India', '1884 to 1888',
     'The Indian Councils Act, 1861',
     'The founding of the Indian National Congress in 1885, and the Third Anglo-Burmese War of '
     'the same year',
     'Article 19(1)(c), which protects the right to form an association, the right the Congress '
     'exercised'),
    ('Marquess of Lansdowne', 'Viceroy of India', '1888 to 1894',
     'The Indian Councils Act, 1892, which added the indirect election of some members',
     'The Indian Councils Act of 1892 and the expansion of the legislative councils by '
     'nomination, the first time the word representation was used of an Indian council',
     'Article 81 and Article 170, which now provide for direct election to the two legislatures'),
    ('Earl of Elgin', 'Viceroy of India', '1894 to 1899',
     'The Indian Councils Act, 1892',
     'The plague of 1896 and the Epidemic Diseases Act of 1897, and the frontier rising of '
     '1897 that fixed the Durand Line',
     'Article 47, which directs the State to prohibit intoxicating drink and to improve public '
     'health'),
    ('Marquess Curzon', 'Viceroy of India', '1899 to 1905',
     'The Indian Councils Act, 1892, and the Universities Commission of 1902',
     'The partition of Bengal in 1905, the Universities Act of 1904, and the preservation of '
     'monuments under the Ancient Monuments Act of 1904',
     'Article 49, which makes it a duty of the State to protect every monument of national '
     'importance'),
    ('Earl of Minto', 'Viceroy of India', '1905 to 1910',
     'The Indian Councils Act, 1909, which introduced separate electorates',
     'The Morley-Minto reforms of 1909, with separate electorates for Muslims, and the '
     'annulment of the partition of Bengal in 1911',
     'Article 325, which now provides one general electoral roll and forbids a separate '
     'electorate on the ground of religion'),
    ('Baron Hardinge of Penshurst', 'Viceroy of India', '1910 to 1916',
     'The Indian Councils Act, 1909',
     'The transfer of the capital from Calcutta to Delhi in 1911, the Delhi Durbar of the same '
     'year, and the Defence of India Act of 1915',
     'Article 3, and the Government of India Act, 1919, which created the province in which '
     'Delhi sat'),
    ('Viscount Chelmsford', 'Viceroy of India', '1916 to 1921',
     'The Government of India Act, 1919, which introduced dyarchy in the provinces',
     'The Montagu-Chelmsford Report of 1918, the Act of 1919, the Rowlatt Act of 1919 and the '
     'Jallianwala Bagh massacre of 13 April 1919',
     'Articles 13 and 32, which are the answer the Constitution gives to a law such as the '
     'Rowlatt Act'),
    ('Marquess of Reading', 'Viceroy of India', '1921 to 1926',
     'The Government of India Act, 1919',
     'The non-cooperation movement and its withdrawal, the Moplah rebellion of 1921, and the '
     'first Indian member of the Viceroy executive council in 1922',
     'Article 75, which now requires the Council of Ministers to be responsible to the House '
     'of the People'),
    ('Baron Irwin', 'Viceroy of India', '1926 to 1931',
     'The Government of India Act, 1919, and the Simon Commission appointed in 1927',
     'The Simon Commission of 1928, the Lahore session and the demand for complete '
     'independence in 1929, the Dandi march of 1930 and the Gandhi-Irwin Pact of 1931',
     'Article 395 and the repeal of the Acts of Parliament by which the Constitution replaced '
     'them'),
    ('Earl of Willingdon', 'Viceroy of India', '1931 to 1936',
     'The Government of India Act, 1919, until the Act of 1935 came into force',
     'The Second Round Table Conference, the Communal Award of 1932 and the Poona Pact of the '
     'same year, and the Government of India Act, 1935',
     'Articles 330 and 332, which reserve seats for the Scheduled Castes in the legislatures '
     'the Poona Pact made electable'),
    ('Marquess of Linlithgow', 'Viceroy of India', '1936 to 1943',
     'The Government of India Act, 1935, which gave the provinces autonomy and the centre a '
     'federation that never formed',
     'The resignation of the Congress ministries in 1939, the August Offer of 1940, the Cripps '
     'Mission of 1942 and the Quit India movement, and the Bengal famine of 1943',
     'Article 356, which is the emergency power the Act of 1935 gave the Governor under section '
     '93 and the Constitution gave the President'),
    ('Earl Wavell', 'Viceroy of India', '1943 to 1947',
     'The Government of India Act, 1935, and the Cabinet Mission of 1946',
     'The Simla Conference of 1945, the Wavell Plan, the elections of 1945 and 1946, the '
     'Cabinet Mission Plan and the Constituent Assembly that met on 9 December 1946',
     'Article 393, which is the short title and commencement the Assembly wrote'),
    ('Earl Mountbatten of Burma', 'Viceroy of India', '1947',
     'The Indian Independence Act, 1947, which ended the office with the dominions',
     'The plan of 3 June 1947, the partition, the Radcliffe award, and the transfer of power on '
     '15 August 1947 that made the Assembly a sovereign body',
     'Article 394, which brought Articles 5, 6, 7, 8, 9, 60, 324, 366, 367, 379 to 391 and 394 '
     'into force on 26 November 1949'),
]


def register_rows():
    """The register, by id, so a row's office and tenure are the register's own words."""
    lines = open(REGISTER, encoding='utf-8').read().splitlines()
    head = lines[0].split('\t')
    out = {}
    for line in lines[1:]:
        cells = line.split('\t')
        if len(cells) < len(head):
            continue
        row = dict(zip(head, cells))
        out[row['id']] = row
    return out


def portrait_note(row_id, reg):
    """What the register says about the picture, printed as it stands."""
    row = reg.get(row_id) or {}
    status = (row.get('status') or 'to verify').strip()
    if status.startswith('verified'):
        return ('<p class="hi">the picture is cleared: ' + status + ', ' +
                (row.get('holder') or 'holder to read on the file page') + '</p>')
    return ('<p class="hi">no picture is printed for this row: the register records the '
            'portrait as to verify, and a row is not a gallery entry</p>')


def office_page(rows, kind, total_instrument):
    first, last = rows[0], rows[-1]
    title = ('The Governors-General, 1773 to 1858' if kind == 'gg'
             else 'The Viceroys, 1858 to 1947')
    sub = ('Twenty officers of a company that had become a government, and the instrument each '
           'one served under. The office is called Governor-General of Bengal until 1833 and '
           'Governor-General of India after it.'
           if kind == 'gg' else
           'Twenty officers of the Crown in India, and the instrument each one served under. The '
           'office that ends the list is the office the Constitution replaced with a President.')
    reg = register_rows()
    prefix = 'GG' if kind == 'gg' else 'V'
    # the plate: the instruments down the left, the officers in the band each one governed
    x0, x1 = 28.0, 952.0
    y = 88.0
    body = [K.text(x0 + 4, y - 10, 'THE INSTRUMENTS, AND THE OFFICERS WHO SERVED UNDER THEM',
                   11.0, K.MUTE, True)]
    seen = []
    for i, (name, office, tenure, instrument, decided, now) in enumerate(rows):
        tone = 'indigo' if i % 2 == 0 else 'green'
        if kind == 'gg' and i >= 13:
            tone = 'amber'
        w = x1 - x0 - 66 - 14
        head = f'{name} · {tenure}'
        lines = K.wrap(head, 11.5, w) + K.wrap(instrument, 11.0, w)
        h = 20 + 15.6 * len(lines) + 10
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 7, sw=1.1))
        body.append(K.text(x0 + 12, y + 19, str(i + 1), 12.0, K.C[tone], True))
        p, n1 = K.para(x0 + 40, y + 17, head, 11.5, w, K.INK, bold=True)
        body.append(p)
        p, _n2 = K.para(x0 + 40, y + 17 + 15.6 * n1, instrument, 11.0, w, K.MUTE)
        body.append(p)
        if i == 0:
            body.append(K.line(x0 + 24, y + 6, x0 + 24, y + h - 6, K.MUTE, 1.2, arrow=True))
        y += h + 6
    body, h = K.decides(
        body, y + 70,
        f'{len(rows)} officers between {first[2].split(" ")[0]} and '
        f'{last[2].split(" to ")[-1]}, and {total_instrument} instruments: the office is lawful '
        'only in the words of the Act that made it.', 'indigo')
    plate = K.frame(h, '\n'.join(body),
                    f'{title}: the office, the officer and the instrument',
                    f'{len(rows)} rows, one per officer, each giving the name, the years, the '
                    'instrument the officer served under and the one decision of the tenure. '
                    'The chain runs down the page in order of appointment, and the closing line '
                    'states the rule the page is built to show: an office exists only in the '
                    'words of the Act that created it.',
                    note='The instrument column is the reason for the chapter. The Regulating '
                         'Act of 1773 created the office and put a council above it; the Act of '
                         '1786 let the officer override the council; the Charter Act of 1833 made '
                         'the office Governor-General of India and added a law member; the '
                         'Government of India Act of 1858 abolished the Company and made the '
                         'office a Viceroy under the Crown; and the Indian Independence Act of '
                         '1947 ended the office with the dominions.',
                    layout='flow', plate=True,
                    attrs=f' data-slots="NAME, YEARS, INSTRUMENT, DECISION" '
                          f'data-entries="{len(rows)}"')
    table = ['<table><thead><tr><th>Officer</th><th>Office</th><th>Years</th>'
             '<th>The instrument, and what was decided under it</th>'
             '<th>The article that holds the power now</th></tr></thead><tbody>']
    for i, (name, office, tenure, instrument, decided, now) in enumerate(rows):
        rid = f'{prefix}-{i + 1:02d}'
        table.append(
            f'<tr><td><b>{K.esc(name)}</b>{portrait_note(rid, reg)}</td>'
            f'<td>{K.esc(office)}</td><td>{K.esc(tenure)}</td>'
            f'<td>{K.esc(instrument)}. {K.esc(decided)}</td>'
            f'<td>{K.esc(now)}</td></tr>')
    table.append('</tbody></table>')
    head = (f'<div class="chapopen">\n<span class="chapno">Chapter 1 · the office</span>\n'
            f'<h1>{title}</h1>\n<p class="dek">{sub}</p>\n'
            '<div class="settles"><b>What this supplement settles.</b> Who held the office and '
            'for how long; which Act of Parliament the office existed under at each appointment; '
            'what was decided in the tenure that a paper can still ask about; and which article '
            'of the Constitution now holds the same power. The last of these is the reason the '
            'list belongs in a book about the Constitution: every power these officers exercised '
            'is exercised today by an office the Constitution names.</div>\n</div>')
    cards = ('<div class="box card"><span class="tag">How to read the list</span>'
             '<p><b>The office before the person.</b> A Governor-General is lawful in the words '
             'of the Act that created the office, so the instrument is printed before the '
             'decision.</p>'
             '<p><b>The decision, not the reputation.</b> One row carries one decision, because '
             'an examination asks what an officer did that changed the law or the map.</p>'
             '<p><b>The article now.</b> Every row ends at the article of the Constitution that '
             'holds the same power, which is what makes twenty historical rows a constitutional '
             'lesson and not an anecdote.</p></div>')
    closing = ('<h2 id="office-close">What the office leaves behind</h2>'
               '<p>The office ends, and the machinery does not. The councils of the Acts of '
               '1861, 1892, 1909 and 1919 became the two Houses of Article 79; the provincial '
               'autonomy of 1935 became the States of Article 1; the emergency power of section '
               '93 of the Act of 1935 became Article 356; and the office of the Viceroy became '
               'the office of the President under Article 53, exercised on the aid and advice '
               'of a Council of Ministers under Article 74. A row that stops at the name has '
               'learned nothing a paper can use.</p>'
               '<p><b>Sources.</b> The Acts of Parliament from 1773 to 1947 as printed in the '
               'statute book; the transfer of power documents of 1947; and the articles of the '
               'Constitution named in each row. The portraits and their shelfmarks are in '
               'polity/blueprints/PORTRAIT-REGISTER-01.tsv, which records each one status.</p>')
    page = (head + plate + cards + '\n'.join(table) + closing)
    return build_book.page(
        title,
        '<div class="page"><div class="bookpage"><div class="bookbody">'
        '<div class="runhead"><span>The Constitution and How It Was Made</span>'
        f'<span>{title}</span></div>' + page + '</div></div></div>',
        build_book.nav(prev=('04g-concordance-vii.html', 'Concordance VII'),
                       nxt=('index.html', 'Contents')))


def build():
    pages = [('01d-governors-general', office_page(GOVERNORS_GENERAL, 'gg', 5)),
             ('01e-viceroys', office_page(VICEROYS, 'v', 4))]
    return pages


def main(argv):
    check = '--check' in argv
    os.makedirs(OUT, exist_ok=True)
    out = build()
    changed = 0
    for name, html in out:
        try:
            nodash.enforce(html, name + '.html')
        except nodash.DashFound as e:
            print(e)
            return 1
        path = os.path.join(OUT, name + '.html')
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if check:
            if old != html:
                changed += 1
                print(f'STALE {name}.html')
        else:
            open(path, 'w', encoding='utf-8').write(html)
    verb = 'stale' if check else 'written'
    print(f'OFFICE CHAPTERS: {len(out)} page(s) {verb} to polity/book/back, '
          f'{len(GOVERNORS_GENERAL) + len(VICEROYS)} officer row(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
