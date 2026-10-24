#!/usr/bin/env python3
"""Mine the shelf for one chapter, and report what each book actually holds.

`tools/audit_books.py` answers "does the chapter carry what the book says". This
tool answers the question that comes *before* writing a chapter:

    what is on the shelf, in what quantity, in which book, on which page,
    and which of it is unique to one book?

How it works.

  * every readable PDF on the shelf is parsed once, and the page numbers are
    kept, so a passage can be cited as "book, physical page";
  * each chapter is a spec: a list of subtopics, each with a set of keyword
    patterns and a human name;
  * a sentence that matches a subtopic is recorded against that book, that
    page and that subtopic;
  * identical sentences are collapsed, and a passage carried by three or more
    books is marked COMMON, while one carried by a single book is marked UNIQUE
    (that is the book's contribution, and the thing to read first);
  * the output is a coverage matrix, then the passages themselves.

    python3 tools/extract_chapter.py 03            # write polity/work/03/01-corpus.md
    python3 tools/extract_chapter.py 03 --list unique
    python3 tools/extract_chapter.py --books        # what is readable, and how much

Requires `pypdf` (or PyMuPDF) outside the repository:

    pip install --target /tmp/vp pypdf
    PYTHONPATH=/tmp/vp python3 tools/extract_chapter.py 03
"""
import argparse
import hashlib
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(HERE, '..', 'polity')
SHELF = os.path.join(POL, 'resource')
OCR = os.path.join(POL, 'work', '01', 'ocr')
CACHE = '/tmp/shelf3'

# Files on the shelf that carry a user password. Kept here so the extractor can
# read them like any other book; a password is a property of the file, not of
# the analysis, and hiding it behind a flag only means the file goes unread.
PASSWORDS = ['8578']

# --------------------------------------------------------------- the chapters
# Each subtopic is (slug, name, patterns). Patterns are case-insensitive regex.
# Chapter 03's spec is kept here because it is the one the tool was written for;
# every new chapter goes into chapter_specs.py, which is merged below.
CHAPTERS_LEGACY = {
    '03': dict(
        title='03 · “An Elite Document”?',
        question='Is the charge true in authorship and false in purpose?',
        anchors=[
            r'constituent assembly', r'drafting committee', r'the assembly',
            r'framers', r'framing of the constitution', r'ambedkar', r'objectives resolution',
            r'26 november 1949', r'assembly (met|adopted|passed)',
        ],
        topics=[
            ('composition', 'The Assembly: how it was elected and who sat in it', [
                r'constituent assembly', r'indirect(ly)? elect', r'provincial assembl',
                r'franchise', r'\b389\b', r'\b296\b', r'\b292\b', r'one (vote|man) one vote',
                r'Muslim League.{0,40}(boycott|absent|withdrew)']),
            ('committees', 'The committees and who chaired them', [
                r'drafting committee', r'union powers committee', r'union constitution committee',
                r'provincial constitution committee', r'advisory committee', r'fundamental rights',
                r'steering committee', r'rules of procedure', r'flag committee',
                r'states committee', r'chairman of the drafting']),
            ('sessions', 'The sessions, the sittings and the three dates', [
                r'objectives resolution', r'22 January 1947', r'13 December 1946',
                r'26 November 1949', r'24 January 1950', r'26 January 1950',
                r'two years.{0,30}eleven months', r'eleven sessions', r'\b166 days\b',
                r'\b114 days\b', r'article 394', r'article 395', r'commencement']),
            ('charge-representation', 'Charge 1: not elected, not representative', [
                r'elite', r'representative (body|assembly)', r'universal (adult )?suffrage',
                r'not (a )?directly elected', r'minorit.{0,30}representation']),
            ('charge-one-party', 'Charge 2: one party, no opposition', [
                r'one party', r'single party', r'dominance of the congress', r'congress majority',
                r'no opposition', r'opposition.{0,30}(absent|weak)']),
            ('charge-lawyers', 'Charge 3: lawyers and politicians', [
                r'lawyer', r'legalist', r'lawyers.{0,30}document', r'profession.{0,30}assembly']),
            ('charge-speed', 'Charge 4: too fast, or too slow', [
                r'too (fast|quick|slow)', r'in a hurry', r'two years.{0,20}eleven months',
                r'borrow', r'copied', r'ransacked', r'ready made']),
            ('charge-communal', 'Charge 5: the communal settlement and the League absent', [
                r'communal (award|settlement)', r'separate electorat', r'league.{0,30}absent',
                r'secular', r'minority (rights|committee)']),
            ('charge-social', 'Charge 6: no social revolution, or a quiet one', [
                r'social revolution', r'bloodless', r'peaceful (revolution|transfer)',
                r'conciliation', r'compromise', r'granville austin', r'cornerstone',
                r'ivor jennings', r'elephant']),
            ('replies', 'The replies, in the Assembly and after it', [
                r'25 november 1949', r'constitutional morality', r'grammar of anarchy',
                r'tryst with destiny', r'ambedkar.{0,60}(reply|said|observed)',
                r'nehru.{0,60}(said|observed|moved)', r'rajendra prasad',
                r'naziruddin', r'somnath lahiri', r'krishnamachari', r'h ?v kamath',
                r'dr ambedkar.{0,40}25']),
            ('defeated', 'The amendments that were defeated', [
                r'amendment.{0,40}(defeated|negatived|rejected)',
                r'negatived', r'voted down', r'division.{0,20}(defeated)']),
            ('legacy', 'The document after 1950', [
                r'75 years', r'samvidhan divas', r'constitution day',
                r'samvidhan hatya', r'constitution day.{0,30}2015',
                r'article 372', r'repeal(ed)? the.{0,30}act']),
        ]),
}


# Specs added after the tool was generalised. A chapter in this dict can be
# mined with the same command as chapter 03.
try:
    from chapter_specs import SPECS
except ImportError:                                   # pragma: no cover
    SPECS = {}
CHAPTERS = {**SPECS, **CHAPTERS_LEGACY}


# --------------------------------------------------------------------- reading
def read_pdf(path):
    """Read a PDF page by page, through PyMuPDF if it is there, else pypdf.

    PyMuPDF decrypts AES natively; pypdf needs `cryptography` and raises a
    DependencyError per page if it is missing, which quietly turns an encrypted
    book into an empty one. That silence is the thing this tool exists to
    prevent, so the reader is chosen once, here.
    """
    try:
        import pymupdf
        doc = pymupdf.open(path)
        if doc.needs_pass:
            for pw in PASSWORDS:
                if doc.authenticate(pw):
                    break
        pages = [(page.get_text() or '') for page in doc]
        doc.close()
        if sum(len(p) for p in pages) > 5000:
            return pages
    except Exception:
        pass
    try:
        import pypdf
        r = pypdf.PdfReader(path)
        if getattr(r, 'is_encrypted', False):
            for pw in PASSWORDS:
                try:
                    r.decrypt(pw)
                    break
                except Exception:
                    continue
        pages = []
        for pg in r.pages:
            try:
                pages.append(pg.extract_text() or '')
            except Exception:
                pages.append('')
        return pages
    except Exception:
        return []


def cache_path(rel):
    key = hashlib.sha1(rel.encode('utf-8')).hexdigest()[:16]
    return os.path.join(CACHE, key + '.json')


def shelf_books():
    """Yield (label, [page text, ...]) for every readable file on the shelf."""
    import json
    os.makedirs(CACHE, exist_ok=True)
    for dirpath, _, files in os.walk(SHELF):
        for f in sorted(files):
            if not f.lower().endswith('.pdf'):
                continue
            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, SHELF)
            cp = cache_path(rel)
            pages = []
            if os.path.exists(cp):
                pages = json.load(open(cp, encoding='utf-8'))
                # A cached empty read is not a fact about the file: it may have
                # been made before the password was known. Retry those once.
                if sum(len(p) for p in pages) < 5000:
                    pages = []
            if not pages:
                pages = read_pdf(path)
                json.dump(pages, open(cp, 'w', encoding='utf-8'))
            text = ''.join(pages)
            if len(text.strip()) < 5000:
                yield None, rel, pages, 'no text layer'
                continue
            yield 'pdf', rel, strip_running_heads(pages), ''
    if os.path.isdir(OCR):
        for f in sorted(os.listdir(OCR)):
            if not f.endswith('.txt'):
                continue
            raw = open(os.path.join(OCR, f), encoding='utf-8').read()
            pages, cur = [], []
            for line in raw.splitlines():
                if line.startswith('=== page '):
                    if cur:
                        pages.append(' '.join(cur))
                    cur = []
                else:
                    cur.append(line)
            if cur:
                pages.append(' '.join(cur))
            if sum(len(p) for p in pages) < 5000:
                yield None, 'OCR · ' + f[:-4], pages, 'OCR too short'
                continue
            yield 'ocr', 'OCR · ' + f[:-4], pages, ''


SENT = re.compile(r'(?<=[.;:])\s+')
CLEAN = re.compile(r'\s+')

# Publisher furniture: phone numbers, URLs, and the coaching-institute masthead
# that sits at the top of every page. Left in, it becomes the most quoted
# "sentence" in the corpus, which is how a shelf audit ends up measuring
# marketing.
FURNITURE = re.compile(r'(8468022022|www\.|https?://|@|©|\bVision IAS\b|'
                       r'DELHI JAIPUR PUNE|Scanned by|z-library|1lib\.sk)', re.I)


def strip_running_heads(pages):
    """Drop lines that repeat on a quarter of the pages, and furniture."""
    if not pages:
        return pages
    counts = defaultdict(int)
    for p in pages:
        for line in {l.strip() for l in p.splitlines() if l.strip()}:
            counts[line] += 1
    cut = max(3, int(0.25 * len(pages)))
    running = {l for l, c in counts.items() if c >= cut and len(l) < 90}
    out = []
    for p in pages:
        keep = [l for l in p.splitlines()
                if l.strip() and l.strip() not in running and not FURNITURE.search(l)]
        out.append('\n'.join(keep))
    return out


def sentences_of(page_text):
    t = CLEAN.sub(' ', page_text)
    for s in SENT.split(t):
        s = s.strip()
        if 60 < len(s) < 400:
            yield s


def key(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())[:120]


# ------------------------------------------------------------------- the mine
def text_fingerprint(pages):
    body = '\n'.join(pages)
    return hashlib.sha1(re.sub(r'\W+', '', body).lower().encode('utf-8', 'ignore')).hexdigest()


def mine(code, spec):
    """Collect sentences that match a topic *and* an anchor for this chapter.

    The anchor is what stops the shelf's own vocabulary from swamping the map.
    "Constituent Assembly" appears in half the books on a hundred unrelated
    pages, so a sentence has to be about this chapter's subject before its
    period is worth counting.
    """
    anchors = spec.get('anchors') or ['.']
    hits = defaultdict(list)          # (book, page) -> [(topic, sentence)]
    per_book = defaultdict(lambda: defaultdict(int))
    book_pages = defaultdict(int)
    pages_with_hits = defaultdict(set)
    unreadable = []
    fingerprints = {}
    duplicates = []
    for kind, label, pages, why in shelf_books():
        if kind is None:
            unreadable.append((label, why))
            continue
        fp = text_fingerprint(pages)
        if fp in fingerprints:
            duplicates.append((label, fingerprints[fp]))
            continue
        fingerprints[fp] = label
        book_pages[label] = len(pages)
        for n, ptext in enumerate(pages, 1):
            if not ptext:
                continue
            for s in sentences_of(ptext):
                low = s.lower()
                if not any(re.search(a, low) for a in anchors):
                    continue
                for slug, name, pats in spec['topics']:
                    if any(re.search(p, low) for p in pats):
                        hits[(label, n)].append((slug, s))
                        per_book[label][slug] += 1
                        pages_with_hits[label].add(n)
    return hits, per_book, book_pages, unreadable, pages_with_hits, duplicates


def report(code, spec):
    hits, per_book, book_pages, unreadable, pages_with_hits, duplicates = mine(code, spec)
    topics = [t[0] for t in spec['topics']]
    names = {t[0]: t[1] for t in spec['topics']}

    # collapse duplicate sentences; a sentence is a "passage"
    by_sentence = defaultdict(lambda: {'books': set(), 'pages': set(), 'topics': set()})
    for (book, page), rows in hits.items():
        for slug, s in rows:
            k = key(s)
            by_sentence[k]['text'] = s
            by_sentence[k]['books'].add(book)
            by_sentence[k]['pages'].add((book, page))
            by_sentence[k]['topics'].add(slug)

    out = [f"# Corpus audit · {spec['title']}", '',
           f"*Generated by `tools/extract_chapter.py {code}`. Every readable file on the shelf "
           f"was parsed page by page, and every sentence matching a subtopic pattern was recorded "
           f"against its book, page and subtopic. Identical sentences were collapsed, so the "
           f"counts below are distinct passages, not repetitions.*", '',
           f"**Question the chapter answers.** {spec['question']}", '',
           '---', '', '## 1. What the shelf holds', '',
           '| Book | Pages read | Pages with material | Passages | Topics touched |',
           '|---|---:|---:|---:|---:|']
    rows = sorted(per_book.items(), key=lambda kv: -sum(kv[1].values()))
    for book, counts in rows:
        out.append(f'| {book[:70]} | {book_pages[book]} | {len(pages_with_hits[book])} | '
                   f'{sum(counts.values())} | {len(counts)}/{len(topics)} |')
    total = sum(sum(c.values()) for _b, c in rows)
    out += ['', f'**{len(rows)} books carry something on this chapter**, '
                f'{total} passages in all, {len(by_sentence)} of them distinct.', '']
    if duplicates:
        out += ['Identical copies, counted once:', '']
        for label, first in duplicates:
            out.append(f'* {label[:64]} is the same file as {first[:58]}')
        out.append('')
    if unreadable:
        out += ['Files that yielded nothing:', '']
        for label, why in unreadable:
            out.append(f'* {label[:70]} · {why}')
        out.append('')

    out += ['## 2. Coverage matrix', '',
            'A dot means the book has nothing on that subtopic. The last column counts books '
            'that carry the subtopic at all.', '',
            '| Subtopic | ' + ' | '.join(short(b) for b, _ in rows[:14]) + ' | books |',
            '|---|' + '---:|' * min(len(rows), 14) + '---:|']
    for slug in topics:
        cells = [str(per_book[b][slug]) if per_book[b][slug] else '·' for b, _ in rows[:14]]
        carry = sum(1 for b, _ in rows if per_book[b][slug])
        out.append(f'| **{names[slug]}** | ' + ' | '.join(cells) + f' | {carry} |')
    out += ['', f'Columns, in order: ' + ', '.join(f'**{short(b)}** = {b[:48]}'
                                                   for b, _ in rows[:14]), '']

    out += ['## 3. The passages, subtopic by subtopic', '',
            'Ranked so that the passages fewest books carry come first: a passage in one book is '
            'that book\'s contribution, a passage in five books is what every candidate already '
            'has. Physical page numbers are the PDF page, not the printed page.', '']
    for slug in topics:
        pool = [(k, v) for k, v in by_sentence.items() if slug in v['topics']]
        pool.sort(key=lambda kv: (len(kv[1]['books']), kv[0]))
        out += [f'### {names[slug]}', '',
                f'*{len(pool)} distinct passages, carried by '
                f'{len({b for _k, v in pool for b in v["books"]})} books.*', '']
        for k, v in pool[:12]:
            where = ', '.join(f'{b[:34]} p{p}' for b, p in sorted(v['pages'])[:3])
            out.append(f'- {v["text"]}  \n  <sub>{where}</sub>')
        if len(pool) > 12:
            out.append(f'- *… {len(pool) - 12} more passages in this subtopic.*')
        out.append('')

    unique = [(k, v) for k, v in by_sentence.items() if len(v['books']) == 1]
    common = [(k, v) for k, v in by_sentence.items() if len(v['books']) >= 4]
    out += ['## 4. The shape of the shelf', '',
            f'| Class | Passages | Reading of it |', '|---|---:|---|',
            f'| Unique to one book | {len(unique)} | the shelf\'s own contribution; read these first |',
            f'| In two or three books | {len(by_sentence) - len(unique) - len(common)} | '
            f'the shared textbook core |',
            f'| In four books or more | {len(common)} | the material a candidate already knows |', '']
    if unique:
        out += ['### The unique passages, by book', '']
        bybook = defaultdict(list)
        for _k, v in unique:
            bybook[next(iter(v['books']))].append(v['text'])
        for book, texts in sorted(bybook.items(), key=lambda kv: -len(kv[1])):
            out += [f'**{book}** · {len(texts)} unique', '']
            for t in texts[:6]:
                out.append(f'- {t}')
            out.append('')
    return '\n'.join(out)


def short(book):
    b = re.sub(r'\(z-lib.*?\)|\(Z-Library\)|\.pdf$', '', book)
    b = re.sub(r'\s+', ' ', b).strip()
    words = b.split()
    return ' '.join(words[:2])[:22]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('chapter', nargs='?', default='03')
    ap.add_argument('--books', action='store_true')
    ap.add_argument('--chapters', action='store_true')
    ap.add_argument('--list', default='')
    args = ap.parse_args(argv)
    if args.chapters:
        for key in sorted(CHAPTERS):
            spec = CHAPTERS[key]
            print(f"{key}  {spec['title']}  ({len(spec['topics'])} subtopics)")
        return
    if args.books:
        for kind, label, pages, why in shelf_books():
            print(f'{kind or "SKIP":5s} {len(pages):5d}p {len("".join(pages)):8d}ch '
                  f'{label[:60]} {why}')
        return
    spec = CHAPTERS[args.chapter]
    text = report(args.chapter, spec)
    outdir = os.path.join(POL, 'work', args.chapter)
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, '01-corpus.md')
    open(path, 'w', encoding='utf-8').write(text)
    print('written', path)
    if args.list:
        print('\n'.join(l for l in text.splitlines() if l.startswith('- '))[:4000])


if __name__ == '__main__':
    main(sys.argv[1:])
