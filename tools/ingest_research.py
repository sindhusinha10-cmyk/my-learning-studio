#!/usr/bin/env python3
"""Ingest and validate a research return.

The prompts in polity/prompts/ ask another model for claims in a fixed
contract. This parses that contract, checks it, and files it as
polity/research/<chapter>.md — one file per chapter, which the chapter
builder then reads instead of re-searching.

    python3 tools/ingest_research.py answers.md --chapter 08b
    python3 tools/ingest_research.py answers.md --chapter 08b --strict

Hard errors (missing SOURCE, malformed DATE, unknown TYPE) fail the run.
Soft warnings (a claim with no number in a FACT block, the word "recently",
a JUDGMENT with no year) are reported but do not fail unless --strict.
"""
import argparse
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, '..', 'polity', 'research')

TYPES = {
    'VERBATIM':  ['CLAIM', 'SOURCE'],
    'JUDGMENT':  ['CLAIM', 'SOURCE'],
    'FACT':      ['CLAIM', 'SOURCE', 'DATE'],
    'CURRENT':   ['CLAIM', 'SOURCE', 'DATE', 'WINDOW'],
    'MP':        ['CLAIM', 'SOURCE', 'SLOT'],
    'PYQ':       ['CLAIM', 'SOURCE'],
    'CORRECTION':['CLAIM', 'WRONG_IN', 'SOURCE'],
}
PREFIX = {'V': 'VERBATIM', 'J': 'JUDGMENT', 'F': 'FACT', 'C': 'CURRENT',
          'M': 'MP', 'P': 'PYQ', 'X': 'CORRECTION'}
WINDOWS = {'A', 'B'}
STATUSES = {'current', 'superseded', 'withdrawn'}
CONFIDENCE = {'high', 'medium', 'low'}
SLOTS = {f'MP-{i}' for i in range(1, 9)}

HEAD = re.compile(r'^###\s*\[([A-Z]+)-(\d+)\]\s*([A-Za-z]+)\s*·\s*(.+?)\s*$', re.M)
FIELD = re.compile(r'^([A-Z][A-Z_ ]{1,20}):\s*(.*)$')


def parse(text):
    items, gaps = [], ''
    m = re.search(r'^#+\s*GAPS\s*$', text, re.M | re.I)
    if m:
        gaps, text = text[m.end():].strip(), text[:m.start()]
    marks = list(HEAD.finditer(text))
    for i, h in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        body = text[h.end():end]
        fields, extra = {}, []
        for line in body.splitlines():
            f = FIELD.match(line.strip())
            if f:
                fields[f.group(1).strip().replace(' ', '_')] = f.group(2).strip()
            elif line.strip() and not line.strip().startswith('```'):
                extra.append(line.strip())
        pre = h.group(1)
        items.append({
            'id': f'{pre}-{h.group(2)}',
            'type': PREFIX.get(pre, pre),
            'kind': h.group(3).upper(),
            'title': h.group(4),
            'fields': fields,
            'extra': extra,
        })
    return items, gaps


def validate(items):
    errors, warns = [], []
    seen = set()
    for it in items:
        tag = f"{it['id']} ({it['type']} · {it['title'][:44]})"
        if it['id'] in seen:
            errors.append(f'{tag}: duplicate id')
        seen.add(it['id'])
        if it['type'] not in TYPES:
            errors.append(f'{tag}: unknown type {it["type"]!r} — allowed: '
                          + ', '.join(TYPES))
            continue
        f = it['fields']
        for need in TYPES[it['type']]:
            if not f.get(need):
                errors.append(f'{tag}: missing {need}')
        d = f.get('DATE')
        if d:
            if not re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', d):
                errors.append(f'{tag}: DATE {d!r} is not YYYY / YYYY-MM / YYYY-MM-DD')
            else:
                y = int(d[:4])
                if y < 1600 or y > dt.date.today().year + 1:
                    errors.append(f'{tag}: DATE {d} is out of range')
        if it['type'] == 'CURRENT':
            w = (f.get('WINDOW') or '').strip().upper()
            if w and w not in WINDOWS:
                errors.append(f'{tag}: WINDOW must be A or B, got {f.get("WINDOW")!r}')
            s = (f.get('STATUS') or 'current').lower()
            if s not in STATUSES:
                errors.append(f'{tag}: STATUS must be one of {sorted(STATUSES)}')
        if it['type'] == 'MP' and f.get('SLOT') and f['SLOT'] not in SLOTS:
            errors.append(f'{tag}: SLOT must be MP-1 … MP-8')
        c = (f.get('CONFIDENCE') or '').lower()
        if c and c not in CONFIDENCE:
            warns.append(f'{tag}: CONFIDENCE {f.get("CONFIDENCE")!r} is not high/medium/low')
        claim = f.get('CLAIM', '')
        if re.search(r'\brecently\b', claim, re.I):
            warns.append(f'{tag}: uses "recently" — give the date')
        blob = ' '.join([claim, f.get('SOURCE', ''), f.get('DATE', '')])
        if it['type'] in ('JUDGMENT', 'FACT', 'CURRENT') and not re.search(r'\b(1[89]|20)\d{2}\b', blob):
            warns.append(f'{tag}: no year in the claim')
        if it['type'] == 'FACT' and not re.search(r'\d', claim):
            warns.append(f'{tag}: FACT with no number')
        if claim.lower().startswith(('the supreme court has held', 'it is important')):
            warns.append(f'{tag}: vague opener — name the case or cut the sentence')
    return errors, warns


def render(chapter, items, gaps, errors, warns, source_name):
    today = dt.date.today().isoformat()
    by = {}
    for it in items:
        by.setdefault(it['type'], []).append(it)
    out = [f'# Research · chapter {chapter}', '',
           f'Ingested from `{os.path.basename(source_name)}` on {today}. '
           f'**{len(items)} claims.** This file is source material: chapter text is written from it, '
           f'not pasted out of it.', '',
           '| Type | Count |', '|---|---:|']
    for t in TYPES:
        if by.get(t):
            out.append(f'| {t} | {len(by[t])} |')
    out.append('')
    if errors or warns:
        out.append('## Validation report')
        out.append('')
        for e in errors:
            out.append(f'- **ERROR** {e}')
        for w in warns:
            out.append(f'- _warn_ {w}')
        out.append('')
    else:
        out += ['## Validation report', '', 'No errors, no warnings.', '']

    for t in TYPES:
        if not by.get(t):
            continue
        out += [f'## {t}', '']
        for it in by[t]:
            out.append(f"### [{it['id']}] {it['title']}")
            for k, v in it['fields'].items():
                out.append(f'- **{k}**: {v}')
            for line in it['extra']:
                out.append(f'  {line}')
            out.append('')
    if gaps:
        out += ['## GAPS (as reported)', '', gaps, '']
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('answer')
    ap.add_argument('--chapter', required=True)
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    text = open(a.answer, encoding='utf-8').read()
    items, gaps = parse(text)
    if not items:
        sys.exit('no [ID] blocks found — the answer did not follow the return contract')
    errors, warns = validate(items)

    print(f'{len(items)} claims · {len(errors)} error(s) · {len(warns)} warning(s)')
    for e in errors:
        print('  ERROR', e)
    for w in warns:
        print('  warn ', w)

    if errors and a.strict:
        sys.exit('strict mode: fix the errors and re-run')

    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, f'{a.chapter}.md')
    body = render(a.chapter, items, gaps, errors, warns, a.answer)
    if a.dry_run:
        print('\n--- dry run, not written ---\n' + body[:1200])
        return 0
    open(path, 'w', encoding='utf-8').write(body)
    print('wrote', path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
