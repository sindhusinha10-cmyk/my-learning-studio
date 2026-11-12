#!/usr/bin/env python3
"""Numbers that disagree with themselves, station by station.

The chapter is a book of arithmetic, and the same label recurs in several places:
the Assembly of 1919 is 145 in the seat table, in the Act card and in the twelve
numbers at the end. When one of those places carries a different number from the
others, no reading of the prose will find it, because each sentence is true on
its own. This reads the source and reports every label that carries more than one
value inside one station.

    python3 tools/numbers_agree.py            report and write the csv
    python3 tools/numbers_agree.py --strict   exit 1 if any label disagrees

The csv is `polity/work/01/32-numbers.csv`: station, label, value, file, line,
conflict. A label is the count noun the number counts, so "145 seats" and
"41 seats" are one label with two values and are reported, while "145 seats" and
"145 members" are two labels and are not.

What it deliberately ignores: a year, which is a date and not a count (1773,
1935), and a bare article or section number with no count noun after it (356).
Without those two exclusions the report is 148 lines of dates and is read by
nobody, which is how the 41 and 104 survived eleven rounds in the first place.
"""
import csv
import os
import re
import sys

FILES = ['polity/book/src/01a-trading-company.html',
         'polity/book/src/01b-company-rule.html',
         'polity/book/src/01c-crown-and-transfer.html']
OUT = 'polity/work/01/32-numbers.csv'

# the nouns this chapter counts. A label outside this list is prose, not a
# quantity, and a report of prose is noise.
COUNT = set("""
seats members provinces states subjects lists sections schedules articles
ministries voters electorates constituencies princes representatives judges
ministers councils chambers houses classes categories stages rungs statutes acts
numbers clauses entries amendments years months days weeks hours lakh lakhs crore
crores per cent votes delegates women men villages districts towns officers
servants memberships seats speakers governors viceroys presidencies presidencies
percent rupees annas pagodas ships factories shareholders directors committees
conventions sessions sittings meetings demands resolutions parties leagues
associations sabhas conferences round tables pillars columns panels plates figures
pages bullets
""".split())
STOP = {'the', 'a', 'an', 'and', 'or', 'of', 'to', 'in', 'on', 'at', 'by', 'for',
        'with', 'as', 'that', 'which', 'this', 'it', 'its', 'was', 'were', 'is',
        'are', 'from', 'but', 'so', 'then', 'than', 'into', 'over', 'under',
        'his', 'her', 'their', 'not', 'no', 'each', 'every', 'only', 'after',
        'before', 'between', 'during', 'since', 'until', 'against', 'although',
        'abolished', 'accepted', 'added', 'allowed', 'asked', 'became', 'become',
        'began', 'called', 'came', 'carried', 'carries', 'changed', 'complete',
        'created', 'followed', 'gave', 'given', 'held', 'made', 'named', 'passed',
        'reached', 'said', 'set', 'took', 'went', 'written', 'gave', 'left'}
UNITS = ('lakh', 'lakhs', 'crore', 'crores', 'per cent')
IDENT = {'article', 'articles', 'section', 'sections', 'schedule',
         'schedules', 'part', 'chapter', 'rule', 'rules', 'para',
         'clause', 'clauses', 'act', 'acts'}
NUM = re.compile(r'(?<![\w.])(\d[\d,]*(?:\.\d+)?)(?![\w])')
YEAR = re.compile(r'^(1[6-9]\d\d|20[0-3]\d)$')


def plain(html):
    """Text with tags and comments gone, and the newlines kept.

    Line numbers are the whole point of the csv: a conflict without a line is a
    rumour. Collapsing whitespace here would put every number on line one.
    """
    html = re.sub(r'<script.*?</script>', ' ', html, flags=re.S)
    html = re.sub(r'<!--.*?-->', ' ', html, flags=re.S)
    html = re.sub(r'<[^>]+>', ' ', html)
    html = html.replace('’', "'").replace('‡', ' ')
    return re.sub(r'[ \t]+', ' ', html)


def station_at(stations, line_no):
    found = 'front'
    for no, sid in stations:
        if no <= line_no:
            found = sid
        else:
            break
    return found


def label_of(text, end):
    """The count noun the number counts, plus any unit.

    Two words at most, and the first must be a count noun: "145 members",
    "three lists", "14 per cent of the population" all reduce to a label.
    """
    m = re.match(r"\s*(lakhs?|crores?|per cent)?\s*([A-Za-z][\w'-]*)"
                 r"(?:\s+([A-Za-z][\w'-]*))?", text[end:end + 70])
    if not m:
        return '', ''
    unit = (m.group(1) or '').strip()
    if unit == 'per cent':
        # "14 per cent" is itself the quantity; the noun it qualifies is usually
        # two words further on and belongs to the sentence, not to the label
        return 'per cent', unit
    words = [w.lower().strip("',.;:") for w in (m.group(2), m.group(3)) if w]
    head = words[0] if words else ''
    if head not in COUNT:
        # the count comes first in "the three lists of 59, 54 and 36", so fall
        # back to the nearest count noun before the number
        before = re.findall(r"[A-Za-z][\w'-]*", text[max(0, end - 40):end])[::-1]
        head = ''
        for word in before[:4]:
            word = word.lower()
            if word in STOP:
                continue
            if word in COUNT and word not in ('schedules', 'articles'):
                head = word
            break
        if not head:
            return '', unit
        return head, unit
    keep = [head]
    if len(words) > 1 and words[1] not in STOP and words[1] not in COUNT \
            and words[1].isalpha():
        keep.append(words[1])
    return ' '.join(keep), unit


def scan(path):
    raw = open(path, encoding='utf-8').read()
    text = plain(raw)
    stations = []
    for m in re.finditer(r'<h2[^>]*\bid="(p\d-s\d+)"', raw):
        stations.append((raw.count('\n', 0, m.start()) + 1, m.group(1)))
    starts = [0]
    for i, ch in enumerate(text):
        if ch == '\n':
            starts.append(i + 1)

    def line_of(pos):
        lo, hi = 0, len(starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if starts[mid] <= pos:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    rows = []
    for m in NUM.finditer(text):
        value = m.group(1).rstrip(',')
        if YEAR.match(value) or '.' in value:
            continue
        # "Article 356" and "Second Schedule" are names of provisions, not counts
        lead = re.findall(r"[A-Za-z][\w'-]*", text[max(0, m.start() - 24):m.start()])
        if lead and lead[-1].lower() in IDENT:
            continue
        label, unit = label_of(text, m.end())
        if not label:
            continue
        line = line_of(m.start())
        rows.append({'station': station_at(stations, line), 'label': label,
                     'value': f'{value} {unit}'.strip(), 'file': os.path.basename(path),
                     'line': line})
    return rows


# Labels that legitimately carry more than one value inside one station, each
# with the reason. Strict mode fails on a label that is not here, so a new
# disagreement cannot arrive quietly, and an old one cannot be "fixed" by
# deleting the number that disagrees.
KNOWN = {
    ('p2-s1', 'rupees'): 'three different payments, the tribute, the salary and the army cost',
    ('p3-s10', 'members'): 'the Chamber of Princes at 120 and an executive council of 12',
    ('p3-s10', 'seats'): 'the Lucknow demand of 150, the Act of 205, and the 41 nominated inside it',
    ('p3-s10', 'years'): 'three year Assembly, five year Council, and the terms around them',
    ('p3-s11', 'delegates'): '89 in all, and 16 in each of two of the three groups',
    ('p3-s12', 'seats'): 'Poona Pact 71 and 148, provincial 175, and the 250 of the federal half',
    ('p3-s13', 'lists'): 'the three lists, counted 59, 54 and 36',
    ('p3-s14', 'members'): '389 in the Assembly and 296 from British India inside it',
    ('p3-s21', 'members'): 'the council of 60 and the Chamber of Princes at 120',
    ('p3-s21', 'seats'): 'the council of 60 and its 28 officials',
    ('p3-s24', 'members'): 'the committee of 39 and the 27 in its working group',
    ('p3-s28', 'members'): 'the Assembly of 389 and its 296, beside the 41 nominated of 1919',
    ('p3-s18', 'articles'): 'a table of what India took from each constitution, several '
                            'article numbers to a line, so one label holds many',
}


def main(argv):
    strict = '--strict' in argv
    rows = []
    for path in FILES:
        rows.extend(scan(path))
    groups = {}
    for r in rows:
        groups.setdefault((r['station'], r['label']), set()).add(r['value'])
    conflicts = {k: v for k, v in groups.items() if len(v) > 1}
    for r in rows:
        r['conflict'] = 'yes' if (r['station'], r['label']) in conflicts else ''

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['station', 'label', 'value', 'file',
                                           'line', 'conflict'])
        w.writeheader()
        for r in sorted(rows, key=lambda x: (x['station'], x['label'], x['line'])):
            w.writerow({k: r[k] for k in w.fieldnames})

    unknown = {k: v for k, v in conflicts.items() if k not in KNOWN}
    print(f'{len(rows)} numbers with a count noun, {len(groups)} labels, '
          f'{len(conflicts)} labels disagree, {len(unknown)} of them new')
    for (station, label), values in sorted(conflicts.items()):
        hit = next(r for r in rows if r['station'] == station and r['label'] == label)
        mark = 'NEW' if (station, label) in unknown else 'known'
        print(f'  {mark:5} {station:8} {label:12} '
              f'{sorted(values, key=lambda v: (len(v), v))}  {hit["file"]}:{hit["line"]}')
        if (station, label) in unknown:
            print(f'        {hit["file"]}:{hit["line"]} needs a reason or a correction')
    print(f'written {OUT}')
    return 1 if (strict and unknown) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
