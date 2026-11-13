"""The gap gate: the 36 rows of the register, measured home first and tree second.

This module is imported by `tools/coverage_audit.py --gaps`. It is a separate
file because the audit is 400 lines of article and amendment counting and the
gap gate asks a different question: for each of 36 subjects, does the book treat
it. The rows come from the register and from nowhere else.

The six requirements it is built to, from the round order section 6A part B:

  1  the rows come from `polity/work/GAPS.md` and from no list in this file;
  2  the registered home page is counted first, and the count, the station ids
     it fell in and the page it fell on are printed;
  3  the whole of `polity/book/src` is counted separately and printed;
  4  the state is one of four and there is no fifth: TREATED, TREATED
     ELSEWHERE, PARTIAL, ABSENT, on the rule in the register's section 0;
  5  the pattern each row was measured with is printed, so a loose one is
     visible in the output and not in an argument;
  6  one clean fixture passes and one drifted fixture fails, both committed at
     `tools/fixtures/gaps-clean/` and `tools/fixtures/gaps-drifted/`.

The measurement, so that two people reading the same page get the same answer:

  * a station is an `h2` with an id, and its text runs to the next `h2`; the
    station's `data-num` is printed beside the id because the register cites
    stations by number, as "treated on 17 at 16.14";
  * a station is the row's own when its heading matches the row's pattern, or
    when the pattern stands in the station's first forty words: a station that
    opens on the subject is about the subject, whatever its heading says;
  * a row is treated at a station only when that station also names the row's
    head phrase, the first object its subject line names. The rest of a subject
    is qualifiers, and a qualifier alone is not the row: "presiding officers"
    stands in a station about presiding officers of a state legislature, which
    is not the Second Schedule of emoluments. The head is the object; the
    station must carry the object;
  * a station is developed when it is the row's own, holds at least three
    matches and at least forty words;
  * TREATED           a developed station of its own on a registered home page;
  * TREATED ELSEWHERE a developed station of its own on a page the register does
                      not name, and no developed station on a home page;
  * PARTIAL           the pattern matches somewhere but no station is developed,
                      so the row is named and not treated;
  * ABSENT            the pattern matches nothing in `polity/book/src` at all.

The rule the register states and this file obeys: search the home first and the
whole tree second, never the home alone, and never trust the register's state
column without re-measuring it.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
POLITY = os.path.join(HERE, '..', 'polity')
BOOK = os.path.join(POLITY, 'book', 'src')
REGISTER = os.path.join(POLITY, 'work', 'GAPS.md')

# UNMEASURED is not a fifth shade of treatment: it is the gate refusing to grade
# a row it cannot measure. A row whose pattern is one word matches the whole
# book and certifies itself, so the run says so and the row stays open.
STATES = ('TREATED', 'TREATED ELSEWHERE', 'PARTIAL', 'ABSENT', 'UNMEASURED')

# A station is the row's own if the pattern stands inside this many words.
OPENING = 40
# A station is developed at these floors. Both are printed with every run.
MIN_HITS = 3
MIN_WORDS = 40

# Words that carry no subject on their own, so a phrase made only of these is
# not a pattern, and a phrase of one word is flagged LOOSE when it is printed.
STOP = {'the', 'a', 'an', 'of', 'and', 'or', 'in', 'on', 'at', 'to', 'for', 'by',
        'its', 'his', 'her', 'their', 'with', 'from', 'as', 'is', 'are', 'was',
        'were', 'be', 'not', 'no', 'per', 'into', 'that', 'this', 'these',
        'those', 'it', 'which', 'what', 'when', 'where', 'who', 'how', 'than',
        'then', 'so', 'but', 'if', 'may', 'must', 'shall', 'can', 'named'}

TAG = re.compile(r'<[^>]+>')
SVG = re.compile(r'<svg\b.*?</svg>', re.S)
STATION = re.compile(r'<h2\b([^>]*)>(.*?)</h2>(.*?)(?=<h2\b|\Z)', re.S)
H2ID = re.compile(r'\bid="([^"]+)"')
H2NUM = re.compile(r'\bdata-num="([^"]+)"')


def plain(fragment):
    """Reader visible text, with svg labels and tags taken out."""
    fragment = SVG.sub(' ', fragment)
    fragment = TAG.sub(' ', fragment)
    fragment = (fragment.replace('&amp;', '&').replace('&nbsp;', ' ')
                .replace('&#8217;', "'"))
    return re.sub(r'\s+', ' ', fragment).strip()


def register_rows(path=REGISTER):
    """[(id, subject, [home file numbers])] from the register's own tables.

    Three tables carry G-nn rows and all three put the id, the subject and the
    home page in the first three columns, so one parse reads all 36.
    """
    if not os.path.exists(path):
        raise SystemExit('gap gate: the register is missing at %s' % path)
    rows, seen = [], set()
    for line in open(path, encoding='utf-8'):
        if not line.startswith('| G-'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 3:
            continue
        rid, subject, home = cells[0], cells[1], cells[2]
        if rid in seen:
            continue
        seen.add(rid)
        # Section 3 states a depth target in the subject cell, as "Parliament,
        # at 55 words per source page". The target is the row's question and it
        # is printed with the row; it is not part of the subject's pattern,
        # because no page writes that sentence.
        depth = ''
        m = re.search(r',?\s+at (\d+) words? per source page\s*$', subject)
        if m:
            depth = ' '.join(m.group(0).strip(' ,').split())
            subject = subject[:m.start()]
        # A row may carry the phrases it is measured by, in any cell, written
        # `phrases: one; two; three`. The register is prose and a prose subject
        # is cut by the tool's own guesses; a row that says its phrases says them
        # once, here, and the tool reads them rather than guessing.
        phrases = []
        for cell in cells:
            if cell.lower().startswith('phrases:'):
                phrases = [p.strip() for p in cell.split(':', 1)[1].split(';')
                           if p.strip()]
        rows.append((rid, subject, [int(n) for n in re.findall(r'\d+', home)],
                     depth, phrases))
    return rows


def phrases_of(subject):
    """The candidate phrases of a subject line, in the order they are written.

    A subject is prose, so it is cut at the punctuation that separates one
    candidate from the next. The first survivor is the head, the object the row
    is about; the rest qualify it.

    A chunk is what the register wrote between the commas, and it is kept
    whole: the Comptroller and Auditor General is one office, and cutting it at
    `and` would make two phrases that are not the subject. The exception is the
    list of articles, "Article 129 and Article 215", where each part carries its
    own number and each part is the row: a chunk is split at `and` only when
    every part of it contains a digit.

    A candidate is dropped when it is only stop words, only a number, or a
    single word the register writes in lower case. `judges` matches half a
    shelf; `Comptroller` does not.
    """
    text = re.sub(r'\([^)]*\)', ' ', subject)
    chunks = []
    for piece in re.split(r'[,;:]', text):
        piece = re.sub(r'\s+', ' ', piece).strip(' .')
        if not piece:
            continue
        parts = [p.strip(' .') for p in piece.split(' and ')]
        if len(parts) > 1 and all(re.search(r'\d', p) for p in parts):
            chunks.extend(parts)
        else:
            chunks.append(piece)
    out = []
    for chunk in chunks:
        words = chunk.split()
        while words and words[0].lower() in STOP:
            words.pop(0)
        while words and words[-1].lower() in STOP:
            words.pop()
        if not words or all(w.lower() in STOP for w in words):
            continue
        content = [w for w in words if w.lower() not in STOP]
        if not any(len(w) >= 3 and re.search(r'[A-Za-z]', w) for w in content):
            continue
        if len(words) == 1 and not words[0][:1].isupper():
            continue
        out.append(' '.join(words))
    keep = []
    for p in out:
        if p.lower() in (k.lower() for k in keep):
            continue
        if keep and ' ' not in p:
            # A one word qualifier is a common noun in a title's clothes: the
            # register's "the Governors" is every Governor on every page, and
            # its count says nothing about the Second Schedule. The head keeps
            # its one word, because the head is what the row is about.
            continue
        keep.append(p)
    return keep


def _regex(phrases):
    """One alternation of the phrases, longest first so the longer word wins.

    A hyphen and a space are the same word written two ways: the page headed
    "Non Constitutional Bodies" and the register's "Non-constitutional bodies"
    are the same subject, so a hyphen in a phrase matches a hyphen, a space or
    nothing at all.
    """
    parts = []
    for p in sorted(phrases, key=lambda x: (-len(x), x)):
        words = []
        for w in p.split(' '):
            body = re.escape(w)
            if w.endswith('s') and len(w) > 3:
                body = body[:-1] + 's?'
            words.append(body.replace(r'\-', r'[-\s]?'))
        parts.append(r'\s+'.join(words))
    source = r'\b(?:%s)\b' % '|'.join(parts)
    return re.compile(source, re.I), source


def pattern_of(subject, phrases=None):
    """(regex, source text, loose flag, head regex) for one subject line.

    A phrase ending in `s` matches with or without it, because a book writes
    "Lok Adalat" in a heading and "Lok Adalats" in the register, and the same
    subject in the singular and the plural is the same subject.
    """
    phrases = list(phrases or []) or phrases_of(subject)
    if not phrases:
        return None, '', True, None
    pattern, source = _regex(phrases)
    head, _ = _regex([phrases[0]])
    loose = all(' ' not in p for p in phrases)
    return pattern, source, loose, head

def home_pages_for(book, homes):
    """The source pages a register row names, file numbers resolved by glob."""
    out = []
    for n in homes:
        out.extend(sorted(glob.glob(os.path.join(book, '%02d-*.html' % n))))
    return out


def home_pages(homes):
    """The same, against the tree this module was configured for."""
    return home_pages_for(BOOK, homes)


def stations_of(path):
    """[(id, num, heading, text)] for one source page, in page order."""
    html = open(path, encoding='utf-8', errors='ignore').read()
    out = []
    for attrs, heading, body in STATION.findall(html):
        sid = H2ID.search(attrs)
        if not sid:
            continue
        num = H2NUM.search(attrs)
        out.append((sid.group(1), num.group(1) if num else '',
                    plain(heading), plain(body)))
    return out


def own_station(pattern, heading, body):
    """Is this station the row's own?

    The heading decides when it names the pattern. When it does not, the
    station still owns the subject if the subject stands in its first words:
    a station that opens on the thing is about the thing.
    """
    if pattern.search(heading):
        return True
    return bool(pattern.search(' '.join(body.split()[:OPENING])))


def measure_page(path, pattern, head):
    """(page hits, [(station id, num, hits, words, own, head hits)])."""
    html = open(path, encoding='utf-8', errors='ignore').read()
    hits = len(pattern.findall(plain(html)))
    rows = []
    for sid, num, heading, body in stations_of(path):
        n = len(pattern.findall(body))
        if not n:
            continue
        rows.append((sid, num, n, len(body.split()),
                     own_station(pattern, heading, body),
                     len(head.findall(heading + ' ' + body))))
    return hits, rows


def classify(subject, homes, book=BOOK, phrases=None):
    """One row measured. A dict carrying the state and what produced it.

    A loose pattern is refused before the pages are opened. One word is every
    sentence that contains it, so the count says nothing about the row: the
    word Parliament is on page 13 thirty three times and the register's own
    sentence says the working of the committees is not there. The row is called
    UNMEASURED, and UNMEASURED is content, so the gate stays red until the row
    carries phrases that can tell a treatment from a mention.
    """
    pattern, source, loose, head = pattern_of(subject, phrases)
    names = list(phrases or []) or phrases_of(subject)
    result = {'subject': subject, 'pattern': source, 'loose': loose,
              'phrases': names,
              'head': names[0] if names else '',
              'home_files': [os.path.basename(p) for p in homes],
              'home_hits': 0, 'home_stations': [], 'book_hits': 0,
              'book_pages': 0, 'state': 'ABSENT', 'where': ''}
    if pattern is None:
        return result
    if loose:
        result['state'] = 'UNMEASURED'
        return result

    for path in homes:
        hits, rows = measure_page(path, pattern, head)
        result['home_hits'] += hits
        for sid, num, n, words, own, hn in rows:
            result['home_stations'].append(
                (os.path.basename(path), sid, num, n, words, own, hn))
            if own and hn and n >= MIN_HITS and words >= MIN_WORDS:
                result['state'] = 'TREATED'
                result['where'] = '%s#%s' % (os.path.basename(path), num or sid)
                return result

    elsewhere = []
    for path in sorted(glob.glob(os.path.join(book, '*.html'))):
        hits, rows = measure_page(path, pattern, head)
        if hits:
            result['book_hits'] += hits
            result['book_pages'] += 1
        if path in homes:
            continue
        for sid, num, n, words, own, hn in rows:
            if own and hn and n >= MIN_HITS and words >= MIN_WORDS:
                elsewhere.append('%s#%s' % (os.path.basename(path), num or sid))

    if elsewhere:
        result['state'] = 'TREATED ELSEWHERE'
        result['where'] = elsewhere[0]
        return result
    if result['home_hits'] or result['book_hits']:
        result['state'] = 'PARTIAL'
        return result
    return result


def measure_all(register=REGISTER, book=BOOK):
    """[(rid, subject, homes, depth, result)] for every row of the register."""
    out = []
    for rid, subject, homes, depth, phrases in register_rows(register):
        paths = home_pages_for(book, homes)
        out.append((rid, subject, homes, depth,
                    classify(subject, paths, book, phrases=phrases)))
    return out


def audit(register=REGISTER, book=BOOK, strict=False, out=print):
    """Every row of the register, printed, then the four counts. Exit code.

    Two things fail this gate whatever the flags, because both mean the census
    cannot be trusted and not that the book has work left:

      * a register row names a home page the tree does not have, so the home
        count was never taken;
      * a row returns a state that is not one of the four.
    """
    rows = measure_all(register, book)
    out('GAP GATE: %d row(s) from %s, the home page counted first and the whole '
        'tree second' % (len(rows), os.path.relpath(register, os.path.join(HERE, '..'))))
    out('  a station is developed when it is the row\'s own (heading, or first %d '
        'words), names the row\'s head phrase, runs %d words and holds %d match(es)'
        % (OPENING, MIN_WORDS, MIN_HITS))
    counts = {state: 0 for state in STATES}
    missing, strange = [], []
    for rid, subject, homes, depth, got in rows:
        if got['state'] not in STATES:
            strange.append(rid)
        counts[got['state']] += 1
        if not got['home_files']:
            missing.append('%s home %s' % (rid, ','.join(str(n) for n in homes)))
        fell = ','.join('%s#%s:%d' % (page.replace('.html', ''), num or sid, n)
                        for page, sid, num, n, _w, _o, _h in got['home_stations']) or 'none'
        out('%s  %-16s home %-12s %3d hit(s) in %-44s book %3d hit(s) on %2d page(s)  %s'
            % (rid, got['state'], ','.join(str(n) for n in homes) or '?',
               got['home_hits'], fell[:44], got['book_hits'], got['book_pages'],
               ('where ' + got['where']) if got['where'] else ''))
        out('      subject  %s' % subject)
        out('      pattern  %s   head %s%s'
            % (got['pattern'] or 'none', got['head'],
               '   LOOSE, a single word, and a single word cannot certify a row'
               if got['loose'] else ''))
        if got.get('phrases') and not got['loose']:
            out('      phrases  %s' % '; '.join(got['phrases']))
        if depth:
            out('      depth    target %s; this gate counts coverage, and '
                'station_words.py counts words' % depth)
    out('')
    out('GAP GATE: %s over %d row(s)' % (
        ', '.join('%s %d' % (state, counts[state]) for state in STATES), len(rows)))
    if missing:
        out('GAP GATE: %d register home page(s) not in the tree: %s'
            % (len(missing), '; '.join(missing)))
        return 1
    if strange:
        out('GAP GATE: a state outside the four was returned for %s'
            % ', '.join(strange))
        return 1
    content = counts['PARTIAL'] + counts['ABSENT'] + counts['UNMEASURED']
    if content:
        out('GAP GATE: %d row(s) carry content to write, %d PARTIAL, %d ABSENT '
            'and %d UNMEASURED, and %d row(s) need the register amended, the '
            'ELSEWHERE rows; the register is polity/work/GAPS.md'
            % (content, counts['PARTIAL'], counts['ABSENT'],
               counts['UNMEASURED'], counts['TREATED ELSEWHERE']))
    if strict and content:
        return 1
    return 0
