#!/usr/bin/env python3
"""Validate a research answer and file it for the chapter writer.

An answer comes back from the prompts in polity/prompts/. This checks it
against the brief's contract, reports what is missing or unsourced, and
writes polity/research/<chapter>.md: the file a chapter is written from.

    python3 tools/ingest_research.py polity/prompts/responses/08b-equality-and-freedom.md \
        --chapter 08b
    ... --strict      # fail on hard errors
    ... --dry-run     # report only, write nothing
"""
import argparse
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, '..', 'polity', 'research')

SECTIONS = [
    ('METADATA', ['metadata']),
    ('GENESIS', ['genesis', 'chronology']),
    ('TOPIC TREE', ['topic tree', 'topics', 'content']),
    ('FACT REGISTER', ['fact register', 'register', 'facts']),
    ('PROVISIONS', ['provisions', 'articles']),
    ('JUDGMENTS', ['judgments', 'cases']),
    ('CURRENT AFFAIRS', ['current affairs', 'current']),
    ('MADHYA PRADESH', ['madhya pradesh', 'mp']),
    ('PSC DRILL', ['psc drill', 'psc', 'mppsc']),
    ('PYQ', ['pyq', 'previous year']),
    ('DIAGRAMS', ['diagrams', 'figures', 'svg']),
    ('CLAIMS', ['claims']),
    ('GAPS AND SOURCES', ['gaps', 'sources']),
]

TYPES = {
    'VERBATIM': ['CLAIM', 'SOURCE'],
    'JUDGMENT': ['CLAIM', 'SOURCE'],
    'FACT': ['CLAIM', 'SOURCE', 'DATE'],
    'CURRENT': ['CLAIM', 'SOURCE', 'DATE', 'WINDOW'],
    'MP': ['CLAIM', 'SOURCE', 'SLOT'],
    'PYQ': ['CLAIM', 'SOURCE'],
    'CORRECTION': ['CLAIM', 'WRONG_IN', 'SOURCE'],
}
PREFIX = {'V': 'VERBATIM', 'J': 'JUDGMENT', 'F': 'FACT', 'C': 'CURRENT',
          'M': 'MP', 'P': 'PYQ', 'X': 'CORRECTION'}
WINDOWS = {'A', 'B'}
STATUSES = {'current', 'superseded', 'withdrawn'}
CONFIDENCE = {'high', 'medium', 'low'}
SLOTS = {f'MP-{i}' for i in range(1, 9)}

HEAD = re.compile(r'^###\s*\[([A-Z]+)-(\d+)\]\s*([A-Za-z]+)\s*·\s*(.+?)\s*$', re.M)
FIELD = re.compile(r'^([A-Z][A-Z_ ]{1,20}):\s*(.*)$')
H2 = re.compile(r'^##\s*(\d+)?\.?\s*([A-Z][A-Za-z &]+)\s*$', re.M)


def sections_of(text):
    found = {}
    for m in H2.finditer(text):
        name = m.group(2).strip().lower()
        for key, aliases in SECTIONS:
            if any(a in name for a in aliases):
                found.setdefault(key, m.start())
                break
    return found


def parse_claims(text):
    items = []
    marks = list(HEAD.finditer(text))
    for i, h in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        fields = {}
        for line in text[h.end():end].splitlines():
            f = FIELD.match(line.strip())
            if f:
                fields[f.group(1).strip().replace(' ', '_')] = f.group(2).strip()
        pre = h.group(1)
        items.append({'id': f'{pre}-{h.group(2)}',
                      'type': PREFIX.get(pre, pre),
                      'title': h.group(4), 'fields': fields})
    return items


def validate(items):
    errors, warns, seen = [], [], set()
    for it in items:
        tag = f"{it['id']} ({it['type']} · {it['title'][:44]})"
        if it['id'] in seen:
            errors.append(f'{tag}: duplicate id')
        seen.add(it['id'])
        if it['type'] not in TYPES:
            errors.append(f'{tag}: unknown type: allowed: ' + ', '.join(TYPES))
            continue
        f = it['fields']
        for need in TYPES[it['type']]:
            if not f.get(need):
                errors.append(f'{tag}: missing {need}')
        d = f.get('DATE')
        if d:
            if not re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', d):
                errors.append(f'{tag}: DATE {d!r} is not YYYY / YYYY-MM / YYYY-MM-DD')
            elif not (1600 <= int(d[:4]) <= dt.date.today().year + 1):
                errors.append(f'{tag}: DATE {d} out of range')
        if it['type'] == 'CURRENT':
            w = (f.get('WINDOW') or '').strip().upper()
            if w and w not in WINDOWS:
                errors.append(f'{tag}: WINDOW must be A or B')
            s = (f.get('STATUS') or 'current').lower()
            if s not in STATUSES:
                errors.append(f'{tag}: STATUS must be current/superseded/withdrawn')
        if it['type'] == 'MP' and f.get('SLOT') and f['SLOT'] not in SLOTS:
            errors.append(f'{tag}: SLOT must be MP-1 … MP-8')
        c = (f.get('CONFIDENCE') or '').lower()
        if c and c not in CONFIDENCE:
            warns.append(f'{tag}: CONFIDENCE should be high/medium/low')
        claim = f.get('CLAIM', '')
        blob = ' '.join([claim, f.get('SOURCE', ''), f.get('DATE', '')])
        if re.search(r'\brecently\b', claim, re.I):
            warns.append(f'{tag}: uses "recently": give the date')
        # The date window starts at 1600 because chapter 01 is locked to 1600 to 1950, and a
        # 1600 to 1799 year is as good a date as an 1800 one.
        if it['type'] in ('JUDGMENT', 'FACT', 'CURRENT') and not re.search(r'\b(1[6-9]|20)\d{2}\b', blob):
            warns.append(f'{tag}: no year anywhere in the block')
        if it['type'] == 'FACT' and not re.search(r'\d', claim):
            warns.append(f'{tag}: FACT with no number in the claim')
        if claim.lower().startswith(('the supreme court has held', 'it is important')):
            warns.append(f'{tag}: vague opener: name the case or cut the sentence')
    return errors, warns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('answer')
    ap.add_argument('--chapter', required=True)
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    text = open(a.answer, encoding='utf-8').read()
    secs = sections_of(text)
    items = parse_claims(text)
    errors, warns = validate(items)

    missing = [k for k, _ in SECTIONS if k not in secs]
    svg = len(re.findall(r'<svg\b', text))
    urls = len(set(re.findall(r'https?://[^\s)>\]]+', text)))
    words = len(text.split())

    print(f'{a.chapter}: {words:,} words · {len(items)} claim blocks · {svg} SVG · {urls} unique URLs')
    print('  sections present : ' + ', '.join(k for k, _ in SECTIONS if k in secs))
    if missing:
        print('  sections MISSING : ' + ', '.join(missing))
    for e in errors:
        print('  ERROR', e)
    for w in warns:
        print('  warn ', w)

    if errors and a.strict:
        sys.exit('strict mode: fix the errors and re-run')
    if 'CLAIMS' not in secs and not items:
        print('  note: no claim blocks: the answer cannot be machine-validated')

    out = [f'# Research · chapter {a.chapter}', '',
           f'Ingested from `{os.path.basename(a.answer)}` on {dt.date.today().isoformat()}.', '',
           '| | |', '|---|---|',
           f'| Words | {words:,} |', f'| Claim blocks | {len(items)} |',
           f'| SVG figures | {svg} |', f'| Sources cited (unique URLs) | {urls} |',
           f'| Sections missing | {", ".join(missing) if missing else "none"} |',
           f'| Errors | {len(errors)} |', f'| Warnings | {len(warns)} |', '']
    if errors or warns:
        out.append('## Validation report')
        out.append('')
        out += [f'- **ERROR** {e}' for e in errors]
        out += [f'- _warn_ {w}' for w in warns]
        out.append('')
    out += ['---', '', text]
    body = '\n'.join(out)

    if a.dry_run:
        print('\n--- dry run, nothing written ---')
        print(body[:900])
        return 0
    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, f'{a.chapter}.md')
    open(path, 'w', encoding='utf-8').write(body)
    print('wrote', path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
