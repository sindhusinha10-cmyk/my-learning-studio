#!/usr/bin/env python3
"""Intake for an outside audit: one row per finding, a disposition on every row.

The point of this script is that no finding can be quietly dropped. A row without a
disposition is an unanswered finding, and the check refuses to pass while one exists. A row
that rejects a finding without a reason is refused too, because a rejection is a claim about
the record and has to name the record.

    python3 tools/audit_intake.py             # validate and summarise
    python3 tools/audit_intake.py --open      # the unanswered ones only
    python3 tools/audit_intake.py --append "claim" fact "blocks acceptance" "my finding"
"""
import argparse
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
PATH = os.path.join(ROOT, 'polity', 'work', '01', '34-audit-intake.csv')

COLS = ['id', 'claim', 'type', 'severity', 'my_finding', 'disposition', 'reason',
        'action', 'state']
TYPES = {'fact', 'coverage', 'figure', 'image', 'text', 'structure', 'process'}
SEVERITY = {'blocks acceptance', 'serious', 'cosmetic'}
DISPOSITIONS = {'accepted', 'accepted in part', 'rejected', 'needs a source', ''}


def load():
    if not os.path.exists(PATH):
        return []
    with open(PATH, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def save(rows):
    with open(PATH, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, '') for k in COLS})


def validate(rows):
    problems = []
    for r in rows:
        rid = r.get('id', '?')
        if not r.get('disposition'):
            problems.append(f'{rid}: no disposition, so the finding is unanswered')
        elif r['disposition'] not in DISPOSITIONS:
            problems.append(f'{rid}: disposition {r["disposition"]!r} is not one of the four')
        if r.get('disposition') == 'rejected' and len(r.get('reason', '')) < 12:
            problems.append(f'{rid}: rejected without a reason that names the record')
        if r.get('disposition') in ('accepted', 'accepted in part') and not r.get('action'):
            problems.append(f'{rid}: accepted but no stage or file to absorb it')
        if r.get('type') and r['type'] not in TYPES:
            problems.append(f'{rid}: type {r["type"]!r} is not one of the seven')
        if r.get('severity') and r['severity'] not in SEVERITY:
            problems.append(f'{rid}: severity {r["severity"]!r} is not one of the three')
    return problems


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--open', action='store_true')
    ap.add_argument('--append', nargs=5, metavar=('CLAIM', 'TYPE', 'SEVERITY',
                                                  'MY_FINDING', 'ACTION'))
    a = ap.parse_args(argv[1:])
    rows = load()
    if a.append is not None:
        claim, typ, sev, mine, action = a.append
        rid = f'X{len(rows) + 1:02d}'
        rows.append({'id': rid, 'claim': claim, 'type': typ, 'severity': sev,
                     'my_finding': mine, 'disposition': '', 'reason': '', 'action': action,
                     'state': 'open'})
        save(rows)
        print(f'added {rid}: {claim[:60]}')
        return 0
    if a.open:
        for r in rows:
            if not r.get('disposition'):
                print(f"{r['id']}  {r['claim'][:90]}")
        return 0
    problems = validate(rows)
    from collections import Counter
    print(f'{len(rows)} findings taken in')
    print('dispositions:', dict(Counter(r.get('disposition') or 'unanswered' for r in rows)))
    print('by type:', dict(Counter(r.get('type') or '-' for r in rows)))
    if problems:
        print('\nrefused:')
        for p in problems:
            print('  ' + p)
        return 1
    print('\nevery finding carries a disposition')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
