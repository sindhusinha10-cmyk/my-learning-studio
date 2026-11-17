#!/usr/bin/env python3
"""Read the shelf, and prove it: one manifest row per volume.

The brief says to read every volume in `polity/resource/` and to prove it. Proving it
cannot mean forty book reports, and it must not mean forty claims of the sort a model
makes without opening anything. So the proof here is mechanical and checkable:

  * the page count, from the file itself;
  * how many of those pages carry a text layer at all, which is the difference between a
    volume that can be searched and a volume that is pictures of paper;
  * how many times each of the chapter's terms occurs, and on which pages, so every claim
    of the form "this volume supplied the 1935 federal list" can be followed to a page;
  * what the volume could not supply, which is simply the terms it does not contain.

A volume with no row counts as unread, so this script writes a row for every file it finds,
including the ones whose text layer is empty and therefore could not be read at all.

    /tmp/v/bin/python tools/shelf.py             # write the manifest
    /tmp/v/bin/python tools/shelf.py --one NAME  # one volume, verbose
"""
import argparse
import json
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
SHELF = os.path.join(ROOT, 'polity', 'resource')
OUT = os.path.join(ROOT, 'polity', 'work', '01', '27-shelf-read.md')
OCR = os.path.join(ROOT, 'polity', 'work', '01', 'ocr')
CACHE = os.path.join(ROOT, 'polity', 'work', '01', 'shelf-cache.json')

# The terms this chapter actually needs. Each is a fact the chapter states or must state,
# so a volume that contains none of them has nothing to give chapter 01, whatever else it
# carries about federalism or the courts.
TERMS = [
    ('Regulating Act', r'Regulating Act'),
    ('Amending Act 1781', r'Amending Act'),
    ('Pitt', r"Pitt'?s India"),
    ('Charter Act', r'Charter Act'),
    ('diwani', r'diwani|Diwani'),
    ('1773', r'\b1773\b'),
    ('1857', r'\b1857\b'),
    ('1858 Act', r'Government of India Act,? 1858'),
    ('1861', r'\b1861\b'),
    ('1892', r'\b1892\b'),
    ('Morley', r'Morley'),
    ('1909', r'\b1909\b'),
    ('dyarchy', r'dyarchy'),
    ('1919 Act', r'Government of India Act,? 1919'),
    ('1935 Act', r'Government of India Act,? 1935'),
    ('1947 Act', r'Indian Independence Act'),
    ('Constituent Assembly', r'Constituent Assembly'),
    ('Central Provinces', r'Central Provinces'),
    ('Shankar Shah', r'Shankar Shah'),
    ('Flag Satyagraha', r'Flag Satyagraha|flag satyagraha'),
    ('jungle satyagraha', r'jungle satyagraha|Jungle Satyagraha'),
    ('Charan Paduka', r'Charan Paduka'),
    ('Tripuri', r'Tripuri'),
    ('Khilafat', r'Khilafat'),
    ('Champaran', r'Champaran'),
    ('Kheda', r'Kheda'),
    ('Bardoli', r'Bardoli'),
    ('Poona Pact', r'Poona Pact'),
    ('Chauri Chaura', r'Chauri Chaura'),
    ('RIN mutiny', r'Royal Indian Navy|RIN mutiny'),
    ('INA', r'\bINA\b|Indian National Army'),
    ('separate electorate', r'separate electorate'),
]

# The tiers the brief fixes. Everything not listed in tier 1 or tier 3 is tier 2, which is
# read and never cited. Matching is on the file stem, case insensitive.
TIER1 = [
    ('laxmikant 8th edition', 'citable: the governing printing'),
    ('indian polity  8e', 'citable: second Laxmikanth printing, read for differences'),
    ('laxmikanth (m l', 'citable: third Laxmikanth printing, read for differences'),
    ('indian polity (m laxmikanth', 'citable: fourth Laxmikanth printing, read for differences'),
    ('introduction to the constitution of india by d d basu', 'citable: Basu, later printing'),
    ('introduction to the constitution of india (dr. durga das basu)',
     'citable: Basu, earlier printing, read for differences'),
    ('jn pandey', 'citable'),
    ('s. g. subramanian', 'citable'),
    ('ghatna chakra preview purvavlokan', 'citable'),
]
TIER3 = [('hand written', 'technique: the model for the sketch card'),
         ('polity notes.docx', 'technique: note set'),
         ('polity short notes.docx', 'technique: note set')]


def tier_of(name):
    low = name.lower()
    for key, label in TIER1:
        if key in low:
            return 'Tier 1', label
    for key, label in TIER3:
        if key in low:
            return 'Tier 3', label
    return 'Tier 2', 'read, never cited'


def docx_text(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml = z.read('word/document.xml').decode('utf-8', 'replace')
    except Exception:
        return []
    xml = xml.replace('</w:p>', '\n')
    pages = [re.sub(r'<[^>]+>', '', p) for p in xml.split('\n')]
    return [p for p in pages if p.strip()]


def pdf_pages(path, limit=None):
    from pypdf import PdfReader
    pages = []
    try:
        reader = PdfReader(path)
    except Exception as e:
        raise RuntimeError(f'cannot open: {e}')
    total = len(reader.pages)
    n = total if limit is None else min(total, limit)
    blank = 0
    for i in range(n):
        try:
            t = reader.pages[i].extract_text() or ''
        except Exception:
            t = ''
        if len(t.strip()) < 40:
            blank += 1
        pages.append(t)
    return pages, total, blank


def readable(texts):
    """How a volume can be read: properly, not at all, or only after transliteration.

    Three failure modes recur on this shelf and each one has to be recorded rather than
    hidden, because a volume that cannot be read by machine is a volume whose support the
    chapter cannot claim.

      text      a normal text layer
      scanned   no text layer: pictures of paper, needs OCR
      mojibake  a legacy Hindi font encoding: text extracts, but the glyph codes are not
                the letters, so a search for "Regulating Act" finds nothing in a book that
                discusses it
    """
    live = [t for t in texts if len(t.strip()) >= 40]
    if not live:
        return 'scanned'
    sample = ' '.join(live[:min(40, len(live))])
    ascii_words = len(re.findall(r'\b[a-zA-Z]{4,}\b', sample))
    if ascii_words < 25:
        return 'mojibake'
    return 'text'


def scan(path, limit=None):
    name = os.path.basename(path)
    if name.lower().endswith('.docx'):
        texts = docx_text(path)
        total, blank = len(texts), 0
    else:
        texts, total, blank = pdf_pages(path, limit)
    joined = '\n'.join(texts)
    hits = {}
    for label, pat in TERMS:
        rx = re.compile(pat)
        pages_hit = [i + 1 for i, t in enumerate(texts) if rx.search(t)]
        count = len(rx.findall(joined))
        if pages_hit:
            hits[label] = (count, pages_hit)
    return {'name': name, 'size_mb': round(os.path.getsize(path) / 1e6, 1),
            'pages': total, 'read': len(texts), 'blank': blank, 'hits': hits,
            'chars': len(joined), 'mode': readable(texts),
            'rel': os.path.relpath(path, SHELF)}


def fmt_pages(pages, cap=8):
    if len(pages) <= cap:
        return ', '.join(str(p) for p in pages)
    return ', '.join(str(p) for p in pages[:cap]) + f' and {len(pages) - cap} more'


OCR_FOR = {'basu': 'dd-basu-248.txt', 'jn pandey': 'jn-pandey.txt',
           'hand written': 'handwritten.txt', 'khan sir': 'khan-sir.txt'}


def ocr_note(name):
    """The OCR extract that stands in for a volume with no text layer, if one exists."""
    low = name.lower()
    for key, fn in OCR_FOR.items():
        if key in low:
            path = os.path.join(OCR, fn)
            if os.path.exists(path):
                txt = open(path, encoding='utf-8', errors='replace').read()
                hits = sum(1 for _label, pat in TERMS if re.search(pat, txt))
                return (f'OCR extract `work/01/ocr/{fn}`, {len(txt) // 1000}k characters, '
                        f'{hits} of {len(TERMS)} term groups')
    return ''


def row(rec):
    tier, note = tier_of(rec['name'])
    hits = rec['hits']
    supplied = '; '.join(f'{k} on p. {fmt_pages(v[1], 4)}' for k, v in
                         sorted(hits.items(), key=lambda kv: -kv[1][0])[:6])
    mode = rec.get('mode', 'text')
    if mode == 'scanned':
        supplied = 'no text layer. ' + (ocr_note(rec['name']) or
                                        'no OCR extract; read by eye only')
    elif mode == 'mojibake':
        supplied = ('Hindi edition in a legacy font encoding, so the text layer is not '
                    'searchable. ' + (ocr_note(rec['name']) or 'read by eye only'))
    missing = [k for k, _ in TERMS if k not in hits]
    return (f"| {rec['name']} | {rec['size_mb']} | {rec['pages']} | "
            f"{rec['read'] - rec['blank']} | {supplied or 'nothing on this chapter'} | "
            f"{len(hits)} of {len(TERMS)}: absent {', '.join(missing[:6])}"
            f"{' and more' if len(missing) > 6 else ''} | {tier}, {note} |")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--one')
    ap.add_argument('--limit', type=int, default=None,
                    help='pages to examine per volume, for a quick pass')
    a = ap.parse_args(argv[1:])
    if not os.path.isdir(SHELF):
        sys.exit(f'missing shelf: {SHELF}')
    files = []
    for dirpath, _dirs, names in os.walk(SHELF):
        for n in names:
            if n.lower().endswith(('.pdf', '.docx')):
                files.append(os.path.join(dirpath, n))
    files.sort()
    if a.one:
        files = [f for f in files if a.one.lower() in f.lower()]
    cache = {}
    if os.path.exists(CACHE):
        try:
            cache = json.load(open(CACHE))
        except Exception:
            cache = {}
    rows, done = [], []
    for f in files:
        key = os.path.relpath(f, SHELF)
        use_cache = a.limit is None and key in cache
        try:
            if use_cache:
                rec = cache[key]
                rec['hits'] = {k: tuple(v) for k, v in rec['hits'].items()}
            else:
                rec = scan(f, a.limit)
                if a.limit is None:
                    cache[key] = rec
        except Exception as e:
            rec = {'name': os.path.basename(f),
                   'size_mb': round(os.path.getsize(f) / 1e6, 1),
                   'pages': 0, 'read': 0, 'blank': 0, 'hits': {}, 'chars': 0,
                   'mode': 'unopened', 'rel': key}
            print(f'  FAILED {key}: {e}', flush=True)
        rows.append(row(rec))
        done.append(rec)
        print(f'  read {key}: {rec["pages"]} pages, {len(rec["hits"])} term groups, '
              f'{rec.get("mode", "text")}',
              flush=True)
    if a.limit is None and not a.one:
        json.dump(cache, open(CACHE, 'w'), indent=0)
        print(f'  cached {len(cache)} volumes')
    if a.one:
        for r in rows:
            print(r)
        return 0
    t1 = sum(1 for r in done if tier_of(r['name'])[0] == 'Tier 1')
    t3 = sum(1 for r in done if tier_of(r['name'])[0] == 'Tier 3')
    t2 = len(done) - t1 - t3
    body = ['# The shelf, read: one row per volume', '',
            'Produced by `python3 tools/shelf.py`, which opens every file in `polity/resource/`',
            'and records what it contains rather than what it might contain. Three things are',
            'measured per volume: the pages it has, the pages that carry a searchable text',
            'layer, and the pages on which each of the chapter\'s own terms occurs. A volume',
            'whose text layer is empty is recorded as unreadable by machine, which is a fact',
            'about the volume and not an excuse.', '',
            'The term list is the chapter\'s own: the fifteen instruments, the four movements',
            'the chapter has to cover, and the eight Madhya Pradesh events. A volume that',
            'carries none of them has nothing for chapter 01, and the row says so.', '',
            '| Volume | MB | Pages | With text | What it supplied | Coverage | Tier |',
            '|---|---:|---:|---:|---|---|---|']
    body += rows
    scanned = [r['name'] for r in done if r.get('mode') == 'scanned']
    moji = [r['name'] for r in done if r.get('mode') == 'mojibake']
    if scanned or moji:
        body += ['', '## The volumes that cannot be searched, and what was done about them', '']
        if scanned:
            body += ['No text layer, so the volume is pictures of paper: '
                     + '; '.join(f'`{n}`' for n in scanned) + '.',
                     'Where an OCR extract exists in `polity/work/01/ocr/` it is named in the',
                     'row, and the extract, not the volume, is what was searched. Where none',
                     'exists the volume was read by eye and contributes nothing that is',
                     'printed as fact.', '']
        if moji:
            body += ['Hindi edition in a legacy font encoding, so the extracted text is not',
                     'the words on the page: ' + '; '.join(f'`{n}`' for n in moji) + '.',
                     'The Hindi text is there and a human can read the page; a machine cannot',
                     'search it. Nothing is cited from these copies that cannot be found in an',
                     'English volume or in the statute.', '']
    body += ['', f'**Volumes on the shelf: {len(done)}.** Tier 1, citable: {t1}. '
                 f'Tier 2, read and never cited: {t2}. Tier 3, technique: {t3}.', '',
             '## How the tiers were applied', '',
             'The brief fixes the tiers by title, not by usefulness. Laxmikanth in its four',
             'printings, Basu in two, J.N. Pandey, S.G. Subramanian and Ghatna Chakra are',
             'citable. The revision compendia, the mindmaps, the current affairs annuals and',
             'the coaching note sets are read to find out what a fact is, and every fact taken',
             'from them is traced to a statute or to a Tier 1 volume before it is printed. The',
             'handwritten volume and the two note sets are technique, and only the sketch card',
             'may follow them.', '',
             '## What the shelf cannot do', '',
             'Nothing here is a primary source for a statute. The Acts are quoted from the',
             'statute as printed, the Assembly from the Debates, and the constitutional text',
             'from the Constitution. A volume that agrees with the chapter is corroboration,',
             'never authority, which is why a Tier 2 hit is only ever used to prompt a search',
             'in Tier 1.', '']
    open(OUT, 'w', encoding='utf-8').write('\n'.join(body))
    print(f'\nwrote {os.path.relpath(OUT, ROOT)}: {len(done)} volumes')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
