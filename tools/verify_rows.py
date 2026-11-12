#!/usr/bin/env python3
"""Verify every ledger row against the Tier 1 volumes, by page.

The corpus in `polity/corpus/` is 28 chapter extracts, so a name missing from it proves
nothing. This script goes to the books themselves: it extracts the text of the eight
citable volumes once, then finds the first page on which each ledger row's own key occurs.
The evidence column it writes is a page number in a named volume, which is the only form of
"traceable" a fact can be held to.

    /tmp/v/bin/python tools/verify_rows.py            # annotate the four ledgers
    /tmp/v/bin/python tools/verify_rows.py --report   # the summary only
"""
import argparse
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'polity', 'work', '01')
SHELF = os.path.join(ROOT, 'polity', 'resource')
INDEX = os.path.join(OUT, 'tier1-index.json')

sys.path.insert(0, HERE)
import ch01_ledgers as L  # noqa: E402

# The eight citable volumes, in the order of authority the brief fixes: the 8th edition
# Laxmikanth governs, then the Basu later printing, then the rest.
TIER1 = [
    ('laxmikanth 8th edition', 'Laxmikanth, Indian Polity, 8th edition'),
    ('introduction to the constitution of india by d d basu', 'Basu, Introduction, later printing'),
    ('jn pandey', 'J. N. Pandey, Constitutional Law'),
    ('s. g. subramanian', 'S. G. Subramanian, Indian Constitution'),
    ('ghatna chakra preview purvavlokan', 'Ghatna Chakra, Purvavlokan 2026'),
    ('indian polity  8e', 'Laxmikanth, second printing'),
    ('indian polity (m laxmikanth', 'Laxmikanth, another printing'),
    ('introduction to the constitution of india (dr.', 'Basu, earlier printing'),
]

LEDGERS = [('A', L.LEDGER_A, '24-ledger-a-instruments.csv'),
           ('B', L.LEDGER_B, '24-ledger-b-movements.csv'),
           ('C', L.LEDGER_C, '24-ledger-c-women.csv'),
           ('D', L.LEDGER_D, '24-ledger-d-madhya-pradesh.csv')]

COLS = {'A': ['id', 'instrument', 'year', 'assent', 'crisis', 'actors', 'changed', 'paid',
              'article', 'evidence', 'status'],
        'B': ['id', 'date', 'place', 'actors', 'grievance', 'demand', 'form', 'conceded',
              'instrument', 'evidence', 'status'],
        'C': ['id', 'name', 'date', 'place', 'act', 'demand', 'consequence', 'evidence',
              'status'],
        'D': ['id', 'date', 'place', 'person', 'office', 'grievance', 'demand', 'outcome',
              'picture', 'evidence', 'status']}


def Tier_of(label):
    """Which tier a volume label belongs to, decided by the label the index stored."""
    if label.startswith('compendium:'):
        return 2
    return 1


def build_index():
    """{term: {volume label: first page}} for every ledger row key."""
    from pypdf import PdfReader
    terms = sorted({r['verify'] for _k, rows, _f in LEDGERS for r in rows if r.get('verify')})
    index = {t: {} for t in terms}
    files = sorted(f for f in os.listdir(SHELF) if f.lower().endswith('.pdf'))
    # every volume is scanned. A Tier 1 hit is evidence; a Tier 2 hit is a lead that is
    # recorded as such, because the brief allows the compendia to prompt a search and
    # never to settle one.
    order = [(k, lab) for k, lab in TIER1]
    used = {k for k, _l in order}
    for f in files:
        low = f.lower()
        if any(k in low for k in used):
            continue
        order.append((low[:24], f'compendium: {f[:52]}'))
    for key, label in order:
        match = [f for f in files if key in f.lower()]
        if not match:
            continue
        path = os.path.join(SHELF, match[0])
        try:
            reader = PdfReader(path)
        except Exception as e:
            print(f'  cannot open {label}: {e}', flush=True)
            continue
        found = {}
        for i, page in enumerate(reader.pages):
            try:
                t = page.extract_text() or ''
            except Exception:
                continue
            if not t:
                continue
            low = t
            for term in terms:
                if term in found or term not in low:
                    continue
                rx = re.compile(re.escape(term), re.I)
                if rx.search(low):
                    found[term] = i + 1
            if len(found) == len(terms):
                break
        for term, pg in found.items():
            index[term][label] = pg
            index[term].setdefault('_tier', {})
            index[term]['_tier'][label] = Tier_of(label)
        print(f'  {label}: {len(found)} of {len(terms)} keys found', flush=True)
    json.dump(index, open(INDEX, 'w'), indent=1)
    return index


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--report', action='store_true')
    a = ap.parse_args(argv[1:])
    if a.report and os.path.exists(INDEX):
        index = json.load(open(INDEX))
    else:
        index = build_index()
    ok = flagged = 0
    rows_report = []
    for key, rows, fname in LEDGERS:
        for r in rows:
            term = r.get('verify', '')
            hit = {k: v for k, v in index.get(term, {}).items() if k != '_tier'}
            tiers = index.get(term, {}).get('_tier', {})
            t1 = [k for k in hit if tiers.get(k) == 1]
            if t1:
                # the governing printing first, as the brief fixes the order of authority
                order = [lab for _k, lab in TIER1 if lab in t1]
                label = order[0] if order else t1[0]
                r['evidence'] = f'{label}, p. {hit[label]}'
                r['status'] = 'verified'
                ok += 1
            elif hit:
                label = list(hit)[0]
                r['evidence'] = (f'\u2021 Tier 2 only: {label}, p. {hit[label]}, '
                                 'to be traced to a statute before printing')
                r['status'] = 'flagged'
                flagged += 1
                rows_report.append((key, r['id'], term))
            else:
                r['evidence'] = 'no volume on the shelf carries this key; FLAGGED'
                r['status'] = 'flagged'
                flagged += 1
                rows_report.append((key, r['id'], term))
        with open(os.path.join(OUT, fname), 'w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=COLS[key], extrasaction='ignore')
            w.writeheader()
            for r in rows:
                w.writerow(r)
    print(f'verified {ok}, flagged {flagged}')
    if rows_report:
        print('\nflagged, for the auditor:')
        for key, rid, term in rows_report:
            print(f'  {key}{rid}  key: {term}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
