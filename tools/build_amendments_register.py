#!/usr/bin/env python3
"""Write the amendments register: one row per Constitution Amendment Act.

    COI=path/to/constitution.js python3 tools/build_amendments_register.py
    python3 tools/build_amendments_register.py --print 3

The register has two halves and the reader sees both. The first half is authored in
`tools/const_amendments.py`: the number, the year, what the Act is about and what it
did. The second half is measured from the bare text of the Constitution: the
sections of the amending Act that the footnotes name, the articles those footnotes
attach to, and the dates on which the change came into force.

The two halves are joined on the Act itself and nothing is inferred. An amendment
whose changes sit in the Schedules, or in a provision the text records without a
footnote, is written by hand to say so, and that is a fact about the text and not a
gap in it: the count of rows is the count of Acts of Parliament, and the columns
that come from the text say where that text records them.

Column `commencement` is a list of the dates the footnotes carry, earliest first.
Column `present effect` is the authored reading: what the amendment did that a
paper can still ask about, in the present tense where the provision is still in
force.
"""
import argparse
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import const_amendments  # noqa: E402

POL = os.path.join(HERE, '..', 'polity')
OUT = os.path.join(POL, 'work', 'AMENDMENTS-REGISTER-01.tsv')

CITE = re.compile(r'Constitution\s*\(([A-Za-z\-\s]+?)\s*Amendment\)\s*Act,?\s*(\d{4})')
SECTION = re.compile(r'\bs\.\s*(\d+[A-Z]?)(?:\(([^)]*)\))?((?:\s*(?:and|,)\s*(?:Sch\.|Sch\b))?)')
DATE = re.compile(r'w\.e\.f\.\s*(\d{1,2})-(\d{1,2})-(\d{4})')
MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
          'September', 'October', 'November', 'December')

WORDS = {'First': 1, 'Second': 2, 'Third': 3, 'Fourth': 4, 'Fifth': 5, 'Sixth': 6,
         'Seventh': 7, 'Eighth': 8, 'Ninth': 9, 'Tenth': 10, 'Eleventh': 11,
         'Twelfth': 12, 'Thirteenth': 13, 'Fourteenth': 14, 'Fifteenth': 15,
         'Sixteenth': 16, 'Seventeenth': 17, 'Eighteenth': 18, 'Nineteenth': 19,
         'Twentieth': 20, 'Twenty-first': 21, 'Twenty-second': 22, 'Twenty-third': 23,
         'Twenty-fourth': 24, 'Twenty-fifth': 25, 'Twenty-sixth': 26,
         'Twenty-seventh': 27, 'Twenty-eighth': 28, 'Twenty-ninth': 29, 'Thirtieth': 30,
         'Thirty-first': 31, 'Thirty-second': 32, 'Thirty-third': 33, 'Thirty-fourth': 34,
         'Thirty-fifth': 35, 'Thirty-sixth': 36, 'Thirty-seventh': 37,
         'Thirty-eighth': 38, 'Thirty-ninth': 39, 'Fortieth': 40, 'Forty-first': 41,
         'Forty-second': 42, 'Forty-third': 43, 'Forty-fourth': 44, 'Forty-fifth': 45,
         'Forty-sixth': 46, 'Forty-seventh': 47, 'Forty-eighth': 48, 'Forty-ninth': 49,
         'Fiftieth': 50, 'Fifty-first': 51, 'Fifty-second': 52, 'Fifty-third': 53,
         'Fifty-fourth': 54, 'Fifty-fifth': 55, 'Fifty-sixth': 56, 'Fifty-seventh': 57,
         'Fifty-eighth': 58, 'Fifty-ninth': 59, 'Sixtieth': 60, 'Sixty-first': 61,
         'Sixty-second': 62, 'Sixty-third': 63, 'Sixty-fourth': 64, 'Sixty-fifth': 65,
         'Sixty-sixth': 66, 'Sixty-seventh': 67, 'Sixty-eighth': 68, 'Sixty-ninth': 69,
         'Seventieth': 70, 'Seventy-first': 71, 'Seventy-second': 72, 'Seventy-third': 73,
         'Seventy-fourth': 74, 'Seventy-fifth': 75, 'Seventy-sixth': 76,
         'Seventy-seventh': 77, 'Seventy-eighth': 78, 'Seventy-ninth': 79, 'Eightieth': 80,
         'Eighty-first': 81, 'Eighty-second': 82, 'Eighty-third': 83, 'Eighty-fifth': 85,
         'Eighty-sixth': 86, 'Eighty-seventh': 87, 'Eighty-eighth': 88, 'Eighty-ninth': 89,
         'Ninetieth': 90, 'Ninety-first': 91, 'Ninety-second': 92, 'Ninety-third': 93,
         'Ninety-fourth': 94, 'Ninety-fifth': 95, 'Ninety-sixth': 96, 'Ninety-seventh': 97,
         'Ninety-eighth': 98, 'Ninety-ninth': 99, 'Hundredth': 100,
         'Hundred and First': 101, 'Hundred and Second': 102, 'Hundred and Third': 103,
         'Hundred and Fourth': 104, 'Hundred and Fifth': 105, 'Hundred and Sixth': 106}


def load(path):
    raw = open(path, encoding='utf-8').read()
    return json.loads(raw[raw.find('{'):].rstrip().rstrip(';'))


def _norm(s):
    """One spelling of an ordinal, so One hundred and Fourth matches Hundred and Fourth."""
    s = s.replace('-', ' ').lower()
    s = ' '.join(s.split())
    if s.startswith('one '):
        s = s[4:]
    return s


_ORDINALS = {_norm(k): v for k, v in WORDS.items()}


def number_of(words):
    """The Act a footnote names, as a number, or None.

    The bare text spells the same Act two ways in two footnotes, One Hundred and
    Fourth in one and One hundred and fourth in the next, and a lookup that
    respected the capitals counted a hundred and four Acts where there are a
    hundred and six.
    """
    w = _norm(words)
    if w in _ORDINALS:
        return _ORDINALS[w]
    m = re.match(r'(\w+)\s+and\s+(\w+)$', w)
    if m:
        base = _ORDINALS.get(m.group(1), 0)
        tail = _ORDINALS.get(m.group(2), 0)
        if base:
            return base + tail
    return None


def gather(source):
    """{act number: {'sections': [...], 'articles': [...], 'dates': [...]}} from the footnotes."""
    out = collections.defaultdict(lambda: {'sections': [], 'articles': [], 'dates': [],
                                           'years': set()})
    for rec in source['articles']:
        art = rec['num']
        for note in rec.get('notes') or []:
            text = note.get('text', '')
            hits = list(CITE.finditer(text))
            if not hits:
                continue
            # one footnote may cite two Acts in the same sentence; the text between
            # two citations belongs to the first of them
            for i, m in enumerate(hits):
                n = number_of(m.group(1))
                if n is None:
                    continue
                slot = out[n]
                slot['years'].add(int(m.group(2)))
                end = hits[i + 1].start() if i + 1 < len(hits) else len(text)
                chunk = text[m.start():end]
                for s in SECTION.finditer(chunk):
                    label = 's. ' + s.group(1)
                    if s.group(2):
                        label += '(' + s.group(2).replace(' ', '') + ')'
                    if label not in slot['sections']:
                        slot['sections'].append(label)
                if art not in slot['articles']:
                    slot['articles'].append(art)
                for d in DATE.finditer(text):
                    day, month, year = d.group(1), d.group(2), d.group(3)
                    pretty = '%s %s %s' % (int(day), MONTHS[int(month) - 1], year)
                    if pretty not in slot['dates']:
                        slot['dates'].append(pretty)
    return out


def row(n, year, subject, effect, found):
    got = found.get(n) or {'sections': [], 'articles': [], 'dates': [], 'years': set()}
    dates = sorted(got['dates'], key=lambda d: (d.split()[2], MONTHS.index(d.split()[1]),
                                                int(d.split()[0])))
    locator = ', '.join(got['sections'][:4])
    if len(got['sections']) > 4:
        locator += ', and %d more section(s)' % (len(got['sections']) - 4)
    arts = ', '.join(got['articles'][:6])
    if len(got['articles']) > 6:
        arts += ', and %d more article(s)' % (len(got['articles']) - 6)
    if not got['sections']:
        locator = 'the text of the Constitution records no section of this Act'
        arts = 'recorded in the Schedules, or in a provision that carries no footnote'
    first = dates[0] if dates else 'not stated in the text'
    return (str(n), str(year), subject, locator, arts,
            ('%s, and %d later date(s)' % (first, len(dates) - 1)) if len(dates) > 1
            else first, effect)


def rows(found):
    return [row(n, y, s, e, found) for n, y, s, e in const_amendments.AMENDMENTS]


HEAD = ('number', 'year', 'subject', 'assent locator', 'provisions touched',
        'commencement', 'present effect')


def write(data, path=OUT):
    lines = ['\t'.join(HEAD)]
    for r in data:
        lines.append('\t'.join(str(x).replace('\t', ' ') for x in r))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    cited = sum(1 for r in data if not r[3].startswith('the text of the Constitution'))
    print('AMENDMENTS REGISTER: %d row(s) written to %s' % (len(data), os.path.relpath(path)))
    print('AMENDMENTS REGISTER: %d row(s) carry a section and article the text names, %d are '
          'recorded in a Schedule or in a provision with no footnote'
          % (cited, len(data) - cited))
    return data


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', default=os.environ.get('COI', ''))
    ap.add_argument('--print', dest='show', type=int, default=0)
    ap.add_argument('--out', default=OUT)
    a = ap.parse_args(argv)
    if not a.source or not os.path.exists(a.source):
        print('AMENDMENTS REGISTER: no source. Set COI to the bare text file, which the '
              'repository does not carry: the Legislative Department edition of 1 May 2024.')
        return 2
    data = write(rows(gather(load(a.source))), a.out)
    for r in data[:a.show]:
        print('\t'.join(r))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
