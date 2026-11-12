"""Gap scan: the supplied Laxmikanth chapters against the pages of this book.

Reads polity/corpus/NN-laxmikanth.txt, which is the extracted text of the supplied
PDF, and checks every case name, article number and numbered table in the source
against the page of this book that owns the subject. Writes
polity/blueprints/GAP-REPORT-laxmikanth.md.

A hit is a lead and not a defect: a case name can be absent because the page
carries the doctrine in other words. Nothing here writes to a page.

Usage: python3 polity/research/gap_scan.py
"""

import re, os, glob, collections

MAP = {
 '01': ['01a-trading-company','01b-company-rule','01c-crown-and-transfer'],
 '02': ['02-making-of-constitution'],
 '03': ['02-making-of-constitution','03b-the-charges'],
 '04': ['02-making-of-constitution','11-system-of-government','16-supreme-court'],
 '05': ['05-preamble'],
 '06': ['06-citizenship'],
 '07': ['07-union-and-territories'],
 '08': ['08a-architecture-of-rights','08b-equality-and-freedom','08c-exploitation-religion-minorities'],
 '09': ['09-dpsp'],
 '10': ['10-amendment-basic-structure'],
 '11': ['11-system-of-government'],
 '12': ['12-union-executive'],
 '13': ['13-union-legislature'],
 '14': ['14-state-executive'],
 '15': ['15-state-legislature'],
 '16': ['16-supreme-court'],
 '17': ['17-high-courts'],
 '18': ['18-emergency'],
 '19': ['19-centre-state-relations'],
 '20': ['../20-inter-state-relations'],
 '21': ['../21-local-government'],
 '22': ['../22-uts-scheduled-tribal-areas'],
 '23': ['../23-constitutional-bodies'],
 '24': ['../24-non-constitutional-bodies'],
 '25': ['../25-regulatory-quasi-judicial'],
 '26': ['../26-elections-rpa'],
 '27': ['../27-administration-governance'],
}
CASE = re.compile(r"([A-Z][A-Za-z.&'’]*(?:\s+[A-Z][A-Za-z.&'’]*){0,3})\s+(?:vs?\.?|versus)\s+"
                  r"([A-Z][A-Za-z.&'’]*(?:\s+[A-Z][A-Za-z.&'’]*){0,4})")

def text_of(rel):
    if rel.startswith('../'):
        p = os.path.join('polity', rel[3:] + '.html')
        if os.path.exists(p):
            s = open(p, encoding='utf-8', errors='replace').read()
            return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))
        return ''
    for base in ('polity/book/src','polity'):
        p = os.path.join(base, rel + '.html')
        if os.path.exists(p):
            s = open(p, encoding='utf-8', errors='replace').read()
            return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))
    return ''

def corpus(n):
    p = 'polity/corpus/%s-laxmikanth.txt' % n
    c = re.sub(r'\[\[page \d+\]\]', '', open(p, encoding='utf-8', errors='replace').read())
    return re.sub(r'INDIAN POLIY BY M LAXMIKANTH 8TH EDITION', '', c)

whole = ' '.join(text_of(os.path.basename(f)[:-5]) for f in glob.glob('polity/book/src/*.html')).lower()
whole += ' ' + ' '.join(text_of(os.path.basename(f)[:-5]) for f in glob.glob('polity/*.html')).lower()

rows = []
for n in sorted(MAP):
    c = corpus(n)
    title = re.search(r'CHAPTER\s*\d+\s*:?\s*([A-Za-z&,\' -]+)', c)
    title = title.group(1).strip() if title else '?'
    page = ' '.join(text_of(r) for r in MAP[n])
    plow = page.lower()
    cases = []
    for m in CASE.finditer(c):
        full = re.sub(r'\s+', ' ', m.group(0)).strip()
        surname = m.group(1).split()[-1].strip('.')
        if len(surname) < 3: continue
        year = re.search(r'\(?(1[89]\d\d|20[0-2]\d)\)?', c[m.end():m.end() + 160])
        # a year is printed only when the source puts it in brackets right after the
        # case name; a year from the surrounding sentence belongs to some other case
        tight = re.match(r'\s*\(?\s*(1[6-9]\d\d|20[0-2]\d)\s*\)?', c[m.end():m.end() + 10])
        second = m.group(2)
        # a court case names a court, a State or an office on one side, or a party with
        # initials or a composite name; a bare pair of single words is a contrast in the
        # text, and the source uses that shape for caste pairs as well as for cases
        official = re.search(r'\b(State|Union|India|Government|Court|Bank|Board|Corporation|'
                             r'Commission|University|Council|Bharat|Municipal|Administrator|'
                             r'Superintendent|Collector|Passport|Home Secretary|Registrar)\b', second)
        long_party = ' ' in m.group(1).strip() or '.' in m.group(1) or len(m.group(1)) > 14
        if not (official or long_party):
            continue
        cases.append((surname, full[:60], tight.group(1) if tight else ''))
    uniq = {}
    for sn, full, y in cases: uniq.setdefault(sn, (full, y))
    miss_page = [(sn, f, y) for sn, (f, y) in uniq.items() if sn.lower() not in plow]
    miss_book = [(sn, f, y) for sn, f, y in miss_page if sn.lower() not in whole]
    tables = re.findall(r'Table\s+\d+\.\d+\s+([A-Z][^\n]{8,90})', c)
    arts = sorted(set(re.findall(r'Articles?\s+(\d+[A-Z]?)', c)),
                  key=lambda x: (int(re.sub(r'\D', '', x) or 0), x))
    miss_arts = [a for a in arts if not re.search(r'\barticle\s+%s\b' % a, plow)]
    rows.append(dict(n=n, title=title, page=', '.join('`%s.html`' % r for r in MAP[n]),
                     cw=len(c.split()), pw=len(page.split()),
                     cases=len(uniq), mp=len(miss_page), mb=len(miss_book),
                     miss=miss_book or miss_page, tables=tables[:6], miss_arts=miss_arts[:14]))
    print(n, title[:30], 'cases', len(uniq), 'not on page', len(miss_page), 'not in book', len(miss_book))




# ---------------------------------------------------------------- the report

import re, json, os

MAP_EXTRA = {}
out=[]
out.append('# Gap report: the supplied book against the book we have\n')
out.append('Source: `polity/corpus/NN-laxmikanth.txt`, the extracted text of *Indian Polity*, M. Laxmikanth, 8th edition, which is the supplied PDF. '
           'Each Laxmikanth chapter is set against the page or pages of this book that carry the same subject. '
           'Two counts are given: facts **not on the page** that owns the subject, and facts **not anywhere in the book**.\n')
out.append('Method: every `X vs. Y` case name in the source is matched on its first party against the page text; every `Article N` is matched against `Article N` on the page; every numbered table in the source is listed for a manual read. '
           'A hit is a lead and not a defect: a case can be absent because the page carries the doctrine in other words. '
           'Nothing in this report has been written into a page.\n')

tot_mb=sum(r['mb'] for r in rows); tot_mp=sum(r['mp'] for r in rows)
out.append('## Totals\n')
out.append('| source chapter | subject | page | source words | page words | cases in the source | not on the page | not anywhere in the book |')
out.append('|---|---|---|---:|---:|---:|---:|---:|')
for r in rows:
    clean=r['title'].title().replace('\u2013',' and ').replace('\u2014',' and ')
    out.append('| %s | %s | %s | %s | %s | %d | %d | %d |'%(r['n'], clean, r['page'], f"{r['cw']:,}", f"{r['pw']:,}", r['cases'], r['mp'], r['mb']))
out.append('| **total** | | | | | | **%d** | **%d** |'%(tot_mp,tot_mb))
out.append('')

def ctx(c, name, n=150):
    i=c.find(name)
    if i<0: return ''
    seg=re.sub(r'\s+',' ',c[i:i+n])
    return seg.replace('|','/')

order=sorted(rows, key=lambda r:-r['mb'])
for r in order:
    if r['mb']==0 and r['mp']==0 and not r['tables']: continue
    out.append('## %s. %s\n'%(r['n'], r['title'].title().replace('\u2013',' and ').replace('\u2014',' and ')))
    out.append('Page: %s. Source %s words, page %s words. Cases in the source: %d; absent from the page: %d; absent from the whole book: %d.\n'
               %(r['page'], f"{r['cw']:,}", f"{r['pw']:,}", r['cases'], r['mp'], r['mb']))
    if r['miss']:
        out.append('**Absent from the whole book**' if r['mb'] else '**Absent from this page, present elsewhere in the book**')
        out.append('')
        for sn, full, year in r['miss'][:16]:
            out.append('- %s%s'%(full, ' (%s)'%year if year else ''))
        out.append('')
    if r['miss_arts']:
        out.append('Article numbers the source mentions that the page does not spell out in an `Article N` form: %s. Most are cross references and not gaps; each is a two second check.\n'%(', '.join(r['miss_arts'])))
    if r['tables']:
        out.append('Numbered tables in the source, to be read one by one, because a table is where a book puts the data a paragraph skips: %s.\n'%('; '.join(t.strip()[:70] for t in r['tables'])))
out.append('## What to do next, in the order the work already runs\n')
out.append('Four batches, each one commit, each one re-gated before it is committed:\n')
by={r['n']:r for r in rows}
out.append('1. **Chapter 16, the Supreme Court**, the widest gap: %d case names in the source that appear nowhere in the book, including the service and judiciary cases after 1993. Read the source chapter, take the cases that carry a doctrine, and give each one its year and its holding.'%by['16']['mb'])
out.append('2. **The pages still outside `book/src`**: Public Services (%d absent), NITI Aayog, Tribunals, Political Parties, Panchayati Raj, Inter-State Relations and Union Territories, which are served by the older root pages and have never been through a rewrite.'%by['27']['mb'])
out.append('3. **Chapters 10, 04 and 09**: %d, %d and %d absent cases, plus the numbered tables the source uses for the amendment list, the salient features and the directive principles.'%(by['10']['mb'],by['04']['mb'],by['09']['mb']))
out.append('4. **Everything else**, chapter by chapter, folded into the scheduled rewrite of that chapter rather than run as a separate sweep.\n')
out.append('A case name is a lead. Before anything is written, the source sentence is read, the holding is checked against the page it would join, and any figure that this book may not print stays a to verify entry in `polity/blueprints/OPEN-QUESTIONS.md`.\n')
text='\n'.join(out).replace('\u2013',' and ').replace('\u2014',' and ')
open('polity/blueprints/GAP-REPORT-laxmikanth.md','w',encoding='utf-8').write('\n'.join(out))
print('written', len('\n'.join(out).split()), 'words')
