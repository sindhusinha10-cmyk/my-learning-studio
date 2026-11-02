#!/usr/bin/env python3
"""Audit how much of the source books the notes actually cover.

Three measurements, all reproducible:

  1. Articles.  Which of Articles 1 to 395, and the lettered articles beside
     them, are named anywhere in the authored text.
  2. Amendments, schedules, parts.  Same question for the 106 amendments, the
     twelve schedules and the twenty-five Parts.
  3. Source chapters.  A checklist of the 95 chapters of Laxmikanth, 8th
     edition, each with the words that would have to appear if the chapter's
     subject had been written into the notes.

    python3 tools/coverage_audit.py               # summary
    python3 tools/coverage_audit.py --articles    # every unmentioned article
    python3 tools/coverage_audit.py --books       # every source chapter
    python3 tools/coverage_audit.py --gaps         # the 36 rows of the register
    python3 tools/coverage_audit.py --gaps --strict   # exit 1 while a row is open
    python3 tools/coverage_audit.py --gaps --selftest # a clean fixture and a drifted one

`--gaps` reads the rows from `polity/work/GAPS.md` and from no list in this file.
For each row it measures the registered home page first and the whole source
tree second, prints the pattern it measured with, and returns one of the four
states of the register's section 0 and no fifth.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'polity')
BOOK = os.path.join(ROOT, 'book', 'src')
SRC = os.path.join(ROOT, 'src')

# The site partials for these chapters are shells. build_polity.py takes the body
# of an overridden chapter from polity/book/src, so the shell is not the chapter.
SUPERSEDED = ('01-', '01b-', '02-', '03a-', '03b-', '03c-', '05-', '06-', '07-',
              '08a-', '08b-', '08c-', '09-', '10-', '11-', '12-', '13-', '14-',
              '15-', '16-', '17-', '18-', '19-')

PARTS = [
    ('I', 'The Union and its Territory', 1, 4),
    ('II', 'Citizenship', 5, 11),
    ('III', 'Fundamental Rights', 12, 35),
    ('IV', 'Directive Principles', 36, 51),
    ('V', 'The Union', 52, 151),
    ('VI', 'The States', 152, 237),
    ('VII', 'Repealed', 238, 238),
    ('VIII', 'Union Territories', 239, 242),
    ('IX', 'Panchayats', 243, 243),
    ('X', 'Scheduled and Tribal Areas', 244, 244),
    ('XI', 'Relations between the Union and the States', 245, 263),
    ('XII', 'Finance, Property, Contracts and Suits', 264, 300),
    ('XIII', 'Trade and Commerce', 301, 307),
    ('XIV', 'Services under the Union and the States', 308, 323),
    ('XIVA', 'Tribunals', 323, 323),
    ('XV', 'Elections', 324, 329),
    ('XVI', 'Special Provisions for Certain Classes', 330, 342),
    ('XVII', 'Official Language', 343, 351),
    ('XVIII', 'Emergency Provisions', 352, 360),
    ('XIX', 'Miscellaneous', 361, 367),
    ('XX', 'Amendment of the Constitution', 368, 368),
    ('XXI', 'Temporary and Transitional Provisions', 369, 392),
    ('XXII', 'Short Title, Commencement and Repeals', 393, 395),
]

LETTERED = ['21A', '31A', '31B', '31C', '31D', '51A', '239AA', '239AB', '243D', '243E',
            '243G', '243K', '243T', '243W', '243ZD', '243ZE', '244A', '300A', '323A',
            '323B', '329A', '338A', '338B', '342A', '371A', '371B', '371C', '371D',
            '371E', '371F', '371G', '371H', '371J', '394A']

UNITS = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh', 'Eighth',
         'Ninth', 'Tenth', 'Eleventh', 'Twelfth']

# Laxmikanth, 8th edition: chapter number, title, and the probes that would be
# present in the notes if the chapter had been written in. A probe is a regular
# expression; the chapter counts as covered when every group matches at least
# once, as partly covered when one group fails, and as missing when two or more
# fail.
LAXMIKANTH = [
    (1, 'Historical Background', [r'Regulating Act', r'Pitt', r'Charter Act']),
    (2, 'Making of the Constitution', [r'Constituent Assembly', r'Objectives Resolution', r'Drafting Committee']),
    (3, 'Concept of the Constitution', [r'constitution', r'Ordinance']),
    (4, 'Salient Features', [r'parliamentary', r'federal', r'Single Citizenship|single citizenship']),
    (5, 'Preamble', [r'Preamble', r'Berubari|Kesavananda']),
    (6, 'Union and Its Territory', [r'Article 3', r'reorganis']),
    (7, 'Citizenship', [r'Citizenship Act', r' domicile', r'OCI']),
    (8, 'Fundamental Rights', [r'Article 32', r'writ', r'Article 21']),
    (9, 'Directive Principles', [r'Article 39', r'Article 37']),
    (10, 'Fundamental Duties', [r'51A|Fundamental Duties']),
    (11, 'Amendment', [r'Article 368', r'special majority']),
    (12, 'Basic Structure', [r'basic structure', r'Kesavananda']),
    (13, 'Parliamentary System', [r'parliamentary', r'Article 75']),
    (14, 'Federal System', [r'federal', r'Article 246']),
    (15, 'Centre-State Relations', [r'Seventh Schedule', r'Article 282', r'Article 356']),
    (16, 'Inter-State Relations', [r'Article 262', r'Inter-State Council', r'Article 263']),
    (17, 'Emergency Provisions', [r'Article 352', r'Article 360', r'Article 356']),
    (18, 'President', [r'Article 54|electoral college', r'Article 72|pardon', r'Article 123|ordinance']),
    (19, 'Vice-President', [r'Vice-President', r'Article 66|Article 65']),
    (20, 'Prime Minister', [r'Prime Minister', r'Article 74']),
    (21, 'Central Council of Ministers', [r'Council of Ministers', r'Article 75']),
    (22, 'Cabinet Committees', [r'[Cc]abinet [Cc]ommittee']),
    (23, 'Parliament', [r'Rajya Sabha', r'Lok Sabha', r'money bill|Money Bill']),
    (24, 'Parliamentary Committees', [r'Public Accounts Committee', r'Estimates Committee']),
    (25, 'Indian Parliamentary Group', [r'Indian Parliamentary Group|IPG']),
    (26, 'Supreme Court', [r'collegium', r'Article 143|advisory']),
    (27, 'Judicial Review', [r'judicial review']),
    (28, 'Judicial Activism', [r'judicial activism']),
    (29, 'Public Interest Litigation', [r'public interest litigation|PIL']),
    (30, 'Governor', [r'Governor', r'Article 200']),
    (31, 'Chief Minister', [r'Chief Minister']),
    (32, 'State Council of Ministers', [r'Council of Ministers', r'Article 164']),
    (33, 'State Legislature', [r'Vidhan Parishad|Legislative Council', r'Article 169']),
    (34, 'High Court', [r'Article 226', r'Article 214']),
    (35, 'State Judiciary', [r'district judge|District Judge', r'Article 233']),
    (36, 'Tribunals', [r'323A|Article 323A', r'Central Administrative Tribunal|CAT']),
    (37, 'Consumer Commissions', [r'Consumer Protection Act|consumer commission']),
    (38, 'Lok Adalats and Other Courts', [r'Lok Adalat', r'Family Court']),
    (39, 'Panchayati Raj', [r'243G|Article 243G', r'Eleventh Schedule']),
    (40, 'Municipalities', [r'243W|Twelfth Schedule', r'Municipal Corporation']),
    (41, 'Union Territories', [r'239AA|Article 239', r'union territory|Union Territory']),
    (42, 'Scheduled and Tribal Areas', [r'Fifth Schedule', r'Sixth Schedule']),
    (43, 'Election Commission', [r'Article 324', r'Chief Election Commissioner']),
    (44, 'UPSC', [r'Article 315', r'Article 320']),
    (45, 'State PSC', [r'State Public Service Commission|State Public Service']),
    (46, 'Finance Commission', [r'Article 280', r'Finance Commission']),
    (47, 'GST Council', [r'GST Council', r'Article 279A|279A']),
    (48, 'NCSC', [r'National Commission for Scheduled Castes|Article 338']),
    (49, 'NCST', [r'National Commission for Scheduled Tribes|338A']),
    (50, 'NCBC', [r'National Commission for Backward Classes|338B']),
    (51, 'Special Officer for Linguistic Minorities', [r'[Ll]inguistic [Mm]inorit']),
    (52, 'CAG', [r'Comptroller and Auditor General', r'Article 148']),
    (53, 'Attorney General', [r'Attorney[- ]General', r'Article 76']),
    (54, 'Advocate General', [r'Advocate[- ]General', r'Article 165']),
    (55, 'Constitutional Prescriptions', [r'oath', r'Article 60|Article 69|Article 75']),
    (56, 'NITI Aayog', [r'NITI Aayog']),
    (57, 'NHRC', [r'National Human Rights Commission|NHRC']),
    (58, 'SHRC', [r'State Human Rights Commission|SHRC']),
    (59, 'NCW', [r'National Commission for Women']),
    (60, 'NCPCR', [r'National Commission for Protection of Child Rights|NCPCR']),
    (61, 'NCM', [r'National Commission for Minorities']),
    (62, 'CIC', [r'Central Information Commission|Information Commission']),
    (63, 'SIC', [r'State Information Commission']),
    (64, 'CVC', [r'Central Vigilance Commission']),
    (65, 'CBI', [r'Central Bureau of Investigation']),
    (66, 'Lokpal', [r'Lokpal']),
    (67, 'NIA', [r'National Investigation Agency']),
    (68, 'NDMA', [r'National Disaster Management|NDMA']),
    (69, 'Bar Council of India', [r'Bar Council']),
    (70, 'Law Commission', [r'Law Commission']),
    (71, 'Delimitation Commission', [r'[Dd]elimitation Commission']),
    (72, 'North Eastern Council', [r'North Eastern Council']),
    (73, 'Co-operative Societies', [r'[Cc]o[- ]operative']),
    (74, 'Official Language', [r'Article 343|official language|Official Language']),
    (75, 'Public Services', [r'Article 311', r'All-India Service|All India Service']),
    (76, 'Rights and Liabilities of the Government', [r'Article 300|Article 299']),
    (77, 'Special Provisions for Certain Classes', [r'Article 330|Article 332', r'Anglo-Indian']),
    (78, 'Special Provisions for Some States', [r'Article 371|371A']),
    (79, 'Political Parties', [r'political part', r'recognition|registered']),
    (80, 'Role of Regional Parties', [r'regional part']),
    (81, 'Elections', [r'Article 324', r'electoral roll']),
    (82, 'Election Laws', [r'Representation of the People Act', r'corrupt practice']),
    (83, 'Electoral Reforms', [r'electoral reform|Electoral Reforms']),
    (84, 'Voting Behaviour', [r'voting behaviour|voting behavior|turnout']),
    (85, 'Coalition Government', [r'coalition']),
    (86, 'Anti-Defection Law', [r'Tenth Schedule', r'defection']),
    (87, 'Pressure Groups', [r'pressure group']),
    (88, 'National Integration', [r'national integration|communalism']),
    (89, 'Foreign Policy', [r'foreign policy']),
    (90, 'NCRWC', [r'National Commission to Review the Working of the Constitution|NCRWC|Venkatachaliah']),
    (91, 'Landmark Judgements', [r'Kesavananda', r'Minerva Mills', r'Maneka']),
    (92, 'Judgements Expanding Fundamental Rights', [r'Puttaswamy', r'Article 21']),
    (93, 'Judgements Relating to the Constitution', [r'Bommai', r'basic structure']),
    (94, 'Doctrines of Interpretation', [r'pith and substance', r'[Cc]olourable legislation', r'harmonious construction']),
    (95, 'World Constitutions', [r'United States|American', r'British|United Kingdom']),
]

# Subjects that Laxmikanth gives a section or a chapter to, that no page of the
# notes treats. The probe is the name of the institution or the instrument: if
# the name never appears, the subject has not been written. A count of one or
# two is a passing mention picked up in some other argument, not a treatment.
# The source column gives the chapter and printed pages of Laxmikanth, 8th
# edition, as mapped in polity/resource/laxmikanth-index.md.
HTML = re.compile(r'<[^>]+>')
SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def corpus():
    files = sorted(glob.glob(os.path.join(BOOK, '*.html')))
    for f in sorted(glob.glob(os.path.join(SRC, '*.html'))):
        if not f.endswith('_old-03-elite-document.html.txt'):
            files.append(f)
    parts = []
    for f in files:
        h = open(f, encoding='utf-8', errors='ignore').read()
        parts.append(h)
    return '\n'.join(parts), files


def plain(html):
    html = SVG.sub(' ', html)
    html = HTML.sub(' ', html)
    return re.sub(r'\s+', ' ', html)


def count(text, pattern):
    return len(re.findall(pattern, text, re.I))


def structure():
    """Per built page: words, figures, and the sections every chapter must carry.

    The built pages are read, not the sources, because build_polity.py injects
    the figures into the page it writes.
    """
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        name = os.path.basename(f)
        if not re.match(r'\d', name):
            continue
        h = open(f, encoding='utf-8', errors='ignore').read()
        svg = len(re.findall(r'<svg', h))
        body = plain(h)
        rows.append((name, len(body.split()), svg,
                     'Madhya Pradesh' in body,
                     bool(re.search(r'current affairs', body, re.I)),
                     bool(re.search(r'Questions and answers', body, re.I)),
                     bool(re.search(r'[Ll]exicon', body))))
    return rows


def articles(text):
    found = set()
    for m in re.finditer(r'\bArticles?\s+(\d{1,3})([A-Z]{1,2})?\b', text):
        found.add(m.group(1) + (m.group(2) or ''))
    for m in re.finditer(r'\b(?:Art|Arts)\.?\s+(\d{1,3})([A-Z]{1,2})?\b', text):
        found.add(m.group(1) + (m.group(2) or ''))
    return found


UNITS_WORDS = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh',
               'Eighth', 'Ninth', 'Tenth', 'Eleventh', 'Twelfth', 'Thirteenth',
               'Fourteenth', 'Fifteenth', 'Sixteenth', 'Seventeenth', 'Eighteenth',
               'Nineteenth', 'Twentieth']


def ordinals(n):
    """Every spelling an amendment number takes: 42nd, Forty-second, Forty second."""
    ones = ['', 'First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh',
            'Eighth', 'Ninth']
    teens = ['Tenth', 'Eleventh', 'Twelfth', 'Thirteenth', 'Fourteenth', 'Fifteenth',
             'Sixteenth', 'Seventeenth', 'Eighteenth', 'Nineteenth']
    tens = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy',
            'Eighty', 'Ninety']
    suffix = 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    out = [f'{n}{suffix}']

    def under_hundred(k):
        if k < 10:
            return [ones[k]]
        if k < 20:
            return [teens[k - 10]]
        t, o = divmod(k, 10)
        if o:
            return [f'{tens[t]}-{ones[o].lower()}', f'{tens[t]} {ones[o].lower()}']
        return [tens[t] + 'th']

    if n < 100:
        out += under_hundred(n)
    else:
        h, r = divmod(n, 100)
        head = ['', 'One', 'Two', 'Three'][h] + ' Hundred'
        if r == 0:
            out += [head + 'th', head]
        else:
            for tail in under_hundred(r):
                out += [f'{head} and {tail}', f'{head}-{tail}']
    return out


def amendments(text):
    found = set()
    for n in range(1, 107):
        if re.search(rf'\b{n}(?:st|nd|rd|th)\s+Amendment', text):
            found.add(n)
        for w in ordinals(n):
            if re.search(rf'\b{w}\s+Amendment', text, re.I):
                found.add(n)
    for n in range(1, 107):
        if re.search(rf'\b{n}(?:st|nd|rd|th)\s+Amend', text):
            found.add(n)
    return found


def option(argv, name):
    """The value of a --name=value option, or ''."""
    for a in argv:
        if a.startswith(name + '='):
            return a.split('=', 1)[1]
    return ''


def gap_selftest():
    """One clean fixture passes and one drifted fixture fails, both committed.

    The fixtures are two small corpora under `tools/fixtures/`, and each holds a
    four row register and a book of pages shaped like the real ones, with
    `h2` stations carrying an id and a number.

    The clean one exercises all four states in one run: a station of its own on
    the home page, a station of its own on a page the register does not name, a
    passing mention, and a subject the book does not carry at all. It exits 0,
    because nothing is wrong with the census.

    The drifted one is the same register after the two ways a page can stop
    carrying a subject: the treatment cut back to a passing mention, and the
    page that carried the second row deleted outright. The gate has to notice
    both, has to refuse to call the first row TREATED, and has to fail, because
    a register row now names a home page that the tree does not have.
    """
    import io
    import gap_gate
    fix = os.path.join(HERE, 'fixtures')
    cases = (
        ('gaps-clean', {'TREATED': 1, 'TREATED ELSEWHERE': 1, 'PARTIAL': 1,
                        'ABSENT': 1}, 0, False),
        ('gaps-drifted', {'TREATED': 0, 'TREATED ELSEWHERE': 0, 'PARTIAL': 2,
                          'ABSENT': 2}, 1, False),
        ('gaps-drifted', None, 1, True),
    )
    ok = True
    for name, want, want_exit, strict in cases:
        root = os.path.join(fix, name)
        register = os.path.join(root, 'GAPS.md')
        book = os.path.join(root, 'book')
        if not (os.path.exists(register) and os.path.isdir(book)):
            print('SELFTEST: the fixture is missing at %s' % root)
            return 2
        rows = gap_gate.measure_all(register, book)
        counts = {state: 0 for state in gap_gate.STATES}
        detail = []
        for rid, _subject, _homes, _depth, got in rows:
            counts[got['state']] += 1
            detail.append('%s %s' % (rid, got['state']))
        heard = []
        got_exit = gap_gate.audit(register, book, strict=strict, out=heard.append)
        same = got_exit == want_exit
        if want is not None:
            same = same and all(counts.get(k, 0) == v for k, v in want.items())
        ok = ok and same
        print('SELFTEST %-13s %-7s %d row(s) %s, exit %d, expected %s and exit %d: %s'
              % (name, 'strict' if strict else 'plain', len(rows),
                 ', '.join(detail), got_exit,
                 ', '.join('%s %d' % (k, v) for k, v in want.items()) if want
                 else 'the same states', want_exit, 'PASS' if same else 'FAIL'))
        if not same:
            for line in heard:
                print('    ' + line)
    # The fifth state, seeded. The clean fixture's first row is rewritten to a
    # one word subject, which is the defect G-34 carried: one word matches every
    # sentence that contains it, so the row has to stop being gradeable rather
    # than turn green on the word.
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp()
    loose_root = os.path.join(tmp, 'gaps-loose')
    shutil.copytree(os.path.join(fix, 'gaps-clean'), loose_root)
    register = os.path.join(loose_root, 'GAPS.md')
    lines = open(register, encoding='utf-8').read().splitlines(True)
    lines = [l.replace('| Consumer commissions |', '| Commissions |', 1)
             if l.startswith('| G-01') else l for l in lines]
    open(register, 'w', encoding='utf-8').write(''.join(lines))
    heard = []
    got_exit = gap_gate.audit(register, os.path.join(loose_root, 'book'),
                              strict=True, out=heard.append)
    rows = gap_gate.measure_all(register, os.path.join(loose_root, 'book'))
    states = [got['state'] for _r, _s, _h, _d, got in rows]
    same = got_exit == 1 and states.count('UNMEASURED') == 1
    ok = ok and same
    print('SELFTEST %-13s %-7s %d row(s) %s, exit %d, expected UNMEASURED 1 and '
          'exit 1: %s' % ('gaps-loose', 'strict', len(rows), ', '.join(states),
                          got_exit, 'PASS' if same else 'FAIL'))
    if not same:
        for line in heard:
            print('    ' + line)
    shutil.rmtree(tmp, ignore_errors=True)
    print('SELFTEST: %s'
          % ('the four states are returned over the clean fixture, the drifted '
             'fixture is refused, the deleted page is the reason it is refused, '
             'and a one word subject is refused a grade'
             if ok else 'THE GATE DOES NOT DISCRIMINATE'))
    return 0 if ok else 1


def main(argv):
    html, files = corpus()
    text = plain(html)
    words = len(text.split())

    arts = articles(text)
    numeric = {a for a in arts if a.isdigit()}
    lettered = {a for a in arts if not a.isdigit()}

    rows, missing = [], []
    for name, title, lo, hi in PARTS:
        have = [n for n in range(lo, hi + 1) if str(n) in numeric]
        gone = [n for n in range(lo, hi + 1) if str(n) not in numeric]
        rows.append((name, title, lo, hi, len(have), len(gone)))
        for n in gone:
            missing.append((name, n))

    if '--articles' in argv:
        print(f'{words:,} words of authored text in {len(files)} files\n')
        print(f'{"Part":6}{"subject":46}{"range":>12}{"named":>8}{"unused":>8}')
        for name, title, lo, hi, n, g in rows:
            rng = f'{lo}' if lo == hi else f'{lo}-{hi}'
            print(f'{name:6}{title:46}{rng:>12}{n:>8}{g:>8}')
        print(f'\nlettered articles named: {", ".join(sorted(lettered))}')
        absent = [l for l in LETTERED if l not in lettered]
        print(f'lettered articles never named: {", ".join(absent) or "none"}')
        print(f'\ntotal principal articles named: {len(numeric)} of 395')
        print('\nnever named, by Part:')
        cur = None
        for name, n in missing:
            if name != cur:
                print(f'  Part {name}:', end='')
                cur = name
            print(f' {n}', end='')
        print()
        return 0

    if '--books' in argv:
        covered = part = absent = 0
        for num, title, probes in LAXMIKANTH:
            fails = [p for p in probes if not re.search(p, text, re.I)]
            if not fails:
                state = 'covered'
                covered += 1
            elif len(fails) < len(probes):
                state = 'thin'
                part += 1
            else:
                state = 'missing'
                absent += 1
            print(f'{state:8}{num:3}. {title:44}'
                  + ('' if not fails else '   absent: ' + '; '.join(fails)))
        print(f'\n{covered} covered, {part} thin, {absent} missing of {len(LAXMIKANTH)}')
        return 0

    if '--gaps' in argv:
        import gap_gate
        if '--selftest' in argv:
            return gap_selftest()
        register = option(argv, '--gaps-file') or gap_gate.REGISTER
        book = option(argv, '--book') or gap_gate.BOOK
        if not os.path.isdir(book):
            print(f'the book is not a directory: {book}')
            return 2
        return gap_gate.audit(register, book, strict='--strict' in argv)

    if '--structure' in argv:
        print(f'{"page":40}{"words":>7}{"figures":>9}  MP   CA   Q&A  Lex')
        for name, w, svg, mp, ca, qa, lex in structure():
            print(f'{name:40}{w:7}{svg:9}  {"yes" if mp else " - ":3}  '
                  f'{"yes" if ca else " - ":3}  {"yes" if qa else " - ":3}  '
                  f'{"yes" if lex else " - "}')
        return 0

    if '--amendments' in argv:
        amds = amendments(text)
        print('named:   ' + ', '.join(str(n) for n in range(1, 107) if n in amds))
        print('not named: ' + ', '.join(str(n) for n in range(1, 107) if n not in amds))
        return 0

    amds = amendments(text)
    scheds = [u for u in UNITS if re.search(rf'\b{u} Schedule', text)]
    parts = [p for p, *_ in PARTS if re.search(rf'\bPart {p}\b', text)]
    print(f'{words:,} words in {len(files)} files')
    print(f'principal articles named: {len(numeric)} of 395')
    listed = [l for l in LETTERED if l in lettered]
    print(f'lettered articles named:  {len(listed)} of {len(LETTERED)} listed'
          f' ({len(lettered)} lettered in all)')
    print(f'amendments named:         {len(amds)} of 106')
    print(f'schedules named:          {len(scheds)} of 12')
    print(f'parts named:              {len(parts)} of 23')
    print('\n--articles, --books, --gaps, --structure, --amendments')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
