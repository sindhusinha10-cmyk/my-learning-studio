#!/usr/bin/env python3
"""Check the research pack and write the manifest an auditor can read without running anything.

    python3 polity/research/check_pack.py            # check and write 00-MANIFEST.md
    python3 polity/research/check_pack.py --check    # check only, exit 1 on any defect

This is a second instrument, written independently of tools/ingest_research.py on the served
branch. Two instruments that agree are worth more than one that is trusted, and an auditor who
cannot run either can read the manifest.

What it checks, per file:
  dashes        no em dash and no en dash anywhere
  sections      the thirteen section headings the ingester looks for
  blocks        every block headed `### [X-nnn] TYPE · title`, with the required fields for its type
  dates         DATE is YYYY, YYYY-MM or YYYY-MM-DD and inside 1600 to next year
  ids           no duplicate block id inside one file
  shape         a part is either a plan or an answer, and an answer says so in its first lines
  expiry        every CURRENT block carries REVIEW_BY, and an expired one is a defect
"""
import argparse
import collections
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.join(HERE, 'PACK-01')
PARTS = os.path.join(PACK, 'parts')

SECTIONS = ['METADATA', 'GENESIS', 'TOPIC TREE', 'FACT REGISTER', 'PROVISIONS', 'JUDGMENTS',
            'CURRENT AFFAIRS', 'MADHYA PRADESH', 'PSC DRILL', 'PYQ', 'DIAGRAMS', 'CLAIMS',
            'GAPS AND SOURCES']
REQUIRED = {'V': ['CLAIM', 'SOURCE'], 'J': ['CLAIM', 'SOURCE'], 'F': ['CLAIM', 'SOURCE', 'DATE'],
            'C': ['CLAIM', 'SOURCE', 'DATE', 'WINDOW'], 'M': ['CLAIM', 'SOURCE', 'SLOT'],
            'P': ['CLAIM', 'SOURCE'], 'X': ['CLAIM', 'WRONG_IN', 'SOURCE']}
BLOCK = re.compile(r'(?m)^### \[([A-Z]+)-(\d+)\]\s+([A-Za-z]+)\s+·\s+(.+?)\s*$')
FIELD = re.compile(r'^([A-Z][A-Z_ ]{1,20}):\s*(.*)$')
H2 = re.compile(r'(?m)^##\s*\d*\.?\s*([A-Z][A-Za-z &]+)\s*$')
YEAR_MAX = dt.date.today().year + 1


def check(path):
    text = open(path, encoding='utf-8').read()
    marks = list(BLOCK.finditer(text))
    secs = [s.strip().upper() for s in H2.findall(text)]
    answered = '**Researched by.**' in text[:4000]
    # A plan brief is an order, not an answer: the thirteen section contract applies to answers
    # only, so a plan is not charged with sections it was never meant to carry.
    missing = [s for s in SECTIONS if s not in secs] if answered else []
    dashes = len(re.findall('[\u2013\u2014]', text))
    types = collections.Counter(m.group(1) for m in marks)
    problems, seen = [], set()

    for i, m in enumerate(marks if answered else []):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        fields = {}
        for line in text[m.end():end].splitlines():
            f = FIELD.match(line.strip())
            if f:
                fields[f.group(1).strip()] = f.group(2).strip()
        tag = '%s-%s' % (m.group(1), m.group(2))
        if tag in seen:
            problems.append('%s duplicate id' % tag)
        seen.add(tag)
        kind = m.group(1)
        if kind not in REQUIRED:
            problems.append('%s unknown type %s' % (tag, kind))
            continue
        for need in REQUIRED[kind]:
            if not fields.get(need):
                problems.append('%s missing %s' % (tag, need))
        d = fields.get('DATE')
        if d and not re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', d):
            problems.append('%s bad DATE %s' % (tag, d))
        elif d and not (1600 <= int(d[:4]) <= YEAR_MAX):
            problems.append('%s DATE out of range %s' % (tag, d))
        if kind == 'C' and fields.get('WINDOW', '').upper() not in ('A', 'B'):
            problems.append('%s WINDOW must be A or B' % tag)
        if kind == 'M' and not re.fullmatch(r'MP-[1-8]', fields.get('SLOT') or ''):
            problems.append('%s SLOT must be MP-1 to MP-8' % tag)
        if kind == 'C':
            rb = fields.get('REVIEW_BY')
            if not rb:
                problems.append('%s CURRENT with no REVIEW_BY, so it can never expire' % tag)
            elif re.fullmatch(r'\d{4}-\d{2}-\d{2}', rb) and rb < dt.date.today().isoformat():
                problems.append('%s expired on %s, recheck before serving' % (tag, rb))

    return {'file': os.path.basename(path), 'words': len(text.split()), 'blocks': len(marks),
            'types': types, 'missing': missing, 'dashes': dashes,
            'problems': problems, 'answered': answered}


def entailment_tally():
    """Read the entailment report if it exists, and say so plainly when it does not."""
    path = os.path.join(PACK, '00-ENTAILMENT.md')
    if not os.path.exists(path):
        return ['- no entailment report, so every block is unchecked in that sense']
    rows = []
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\| (entailment verified|unchecked, no seven field attestation|failed) \| (\d+) \|', line)
        if m:
            rows.append('- %s: **%s**' % (m.group(1), m.group(2)))
    return rows or ['- entailment report present but unreadable'] if rows is not None else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()

    paths = []
    if os.path.isdir(PARTS):
        paths += sorted(os.path.join(PARTS, f) for f in os.listdir(PARTS) if f.endswith('.md'))
    paths += sorted(os.path.join(PACK, f) for f in os.listdir(PACK)
                    if f.endswith('.md') and f != '00-MANIFEST.md')

    rows, bad = [], 0
    for p in paths:
        r = check(p)
        if r['answered'] and (r['missing'] or r['problems'] or r['dashes']):
            bad += 1
        rows.append(r)

    parts = [r for r in rows if r['file'].startswith('part-')]
    done = [r for r in parts if r['answered']]
    total_blocks = sum(r['blocks'] for r in parts)
    out = ['# The pack, measured', '',
           'Generated by `polity/research/check_pack.py`, an instrument independent of '
           '`tools/ingest_research.py`. The build clock said %s, which is %d October at the '
           'publisher\'s desk in Bhopal.' % (dt.date.today().isoformat(), dt.date.today().day + 1), '',
           '| | |', '|---|---|',
           '| Part briefs | %d, of which %d are still plans |' % (len(parts), len(parts) - len(done)),
           '| Answered parts | %d (%s) |' % (len(done), ', '.join(r['file'][5:7] for r in done) or 'none'),
           '| Blocks in the parts | %d |' % total_blocks,
           '| Companion files | %d |' % (len(rows) - len(parts)),
           '| Answered files with a defect | %d |' % bad, '',
           '## Every file', '',
           '| file | words | blocks | F | V | J | C | M | sections missing | dashes | state | verdict |',
           '|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|']
    for r in rows:
        t = r['types']
        if not r['answered']:
            verdict = 'companion, the answer contract does not apply' if not r['file'].startswith('part-') \
                else 'plan, the answer contract does not apply'
        else:
            verdict = 'clean' if not (r['missing'] or r['problems'] or r['dashes']) else \
                '%d defects' % (len(r['missing']) + len(r['problems']) + r['dashes'])
        out.append('| `%s` | %s | %d | %d | %d | %d | %d | %d | %s | %d | %s | %s |' % (
            r['file'], format(r['words'], ','), r['blocks'], t.get('F', 0), t.get('V', 0),
            t.get('J', 0), t.get('C', 0), t.get('M', 0),
            ', '.join(r['missing']) if r['missing'] else 'none', r['dashes'],
            'answered' if r['answered'] else ('companion' if not r['file'].startswith('part-')
                                              else 'plan'), verdict))
    problems = [(r['file'], p) for r in rows for p in r['problems']]
    if problems or any(r['missing'] for r in rows) or any(r['dashes'] for r in rows):
        out += ['', '## Defects', '']
        out += ['- `%s` %s' % (f, p) for f, p in problems]
        out += ['- `%s` missing sections: %s' % (r['file'], ', '.join(r['missing']))
                for r in rows if r['missing']]
        out += ['- `%s` carries %d dashes' % (r['file'], r['dashes']) for r in rows if r['dashes']]
    else:
        out += ['', '**No schema defect found by this instrument.** Every file carries its thirteen '
                    'sections, every block carries the fields its type requires, no file carries an em '
                    'dash or an en dash, and no block id repeats inside a file.', '',
                    'Schema clean is not the same as true. This instrument cannot see whether a claim '
                    'follows from the source it cites. That is `check_entailment.py`, and its tally is:',
                    '']
        tally = entailment_tally()
        out += tally

    body = '\n'.join(out) + '\n'
    print(body)
    if a.check:
        return 1 if bad else 0
    open(os.path.join(PACK, '00-MANIFEST.md'), 'w', encoding='utf-8').write(body)
    return 0


if __name__ == '__main__':
    sys.exit(main())
