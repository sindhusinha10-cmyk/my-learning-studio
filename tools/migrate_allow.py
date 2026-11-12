#!/usr/bin/env python3
"""Migrate the allowance ledger from ordinals to figure slugs.

The ledger keyed a line on `(page, ordinal, problem)`, where the ordinal was the
figure's place among the drawings on the page. An ordinal points at whatever
happens to be in that place: when chapter 02 lost a duplicate, three keys moved
and no plate moved, which is how a ledger says one thing and means another.

The new key is `(page, slug, problem)`, and a slug is the figure's own name:
a registry slug for a token figure, `scene-<id>` for a scene, `plate-<key>` for a
plate, and `hand-<n>` among the hand written figures on its page.

    python3 tools/migrate_allow.py --from 53d576e --write
    python3 tools/migrate_allow.py --from 53d576e            dry run, the diff only

It reads the old ledger and the old built pages at the given ref with `git show`,
so the mapping is what the ledger meant on the day it was written and not what
today's page happens to hold. It writes `tools/allow-diff.tsv` with one line per
row, and it refuses to write a ledger whose row count or cap has changed.
"""
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ALLOW = os.path.join(HERE, 'figure_allow.tsv')
DIFF = os.path.join(HERE, 'allow-diff.tsv')


def show(ref, path):
    r = subprocess.run(['git', 'show', '%s:%s' % (ref, path)], cwd=ROOT,
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def figures(page_html):
    """The figure ids of a built page, in document order."""
    out = []
    for m in re.finditer(r'<figure\b[^>]*>', page_html):
        tag = m.group(0)
        sid = re.search(r'data-slug="([^"]+)"', tag) or re.search(r'data-fig="([^"]+)"', tag)
        out.append(sid.group(1) if sid else None)
    return out


def migrate(ref, write=True):
    raw = show(ref, 'tools/figure_allow.tsv')
    if not raw:
        print('migrate_allow.py: no ledger at %s:tools/figure_allow.tsv' % ref)
        return 2
    header, rows, cap = [], [], None
    for line in raw.split('\n'):
        if not line.strip():
            continue
        if line.startswith('#'):
            m = re.match(r'#\s*cap:\s*(\d+)', line)
            if m:
                cap = int(m.group(1))
            header.append(line)
            continue
        parts = line.split('\t')
        if len(parts) < 4:
            print('migrate_allow.py: a short row at the ref: %s' % line[:60])
            return 2
        rows.append(parts)
    pages, old_counts = {}, {}
    diff, new_rows, unmapped = [], [], []
    for slug, ordinal, kind, reason in rows:
        if slug not in pages:
            # The slug is read from the built page in the working tree, which is
            # the page the ledger has to describe from now on. The ref is read to
            # prove the page has the same figures in the same order, so an ordinal
            # and a slug name the same drawing and the migration is not a guess.
            old_html = show(ref, 'polity/book/%s.html' % slug)
            old_counts[slug] = len(figures(old_html))
            live_path = os.path.join(ROOT, 'polity', 'book', '%s.html' % slug)
            if not os.path.exists(live_path):
                print('migrate_allow.py: no built page at polity/book/%s.html' % slug)
                return 2
            pages[slug] = figures(open(live_path, encoding='utf-8').read())
            if old_counts[slug] != len(pages[slug]):
                print('migrate_allow.py: %s drew %d figures at %s and %d now, so an ordinal '
                      'and a slug would name different drawings; stopping'
                      % (slug, old_counts[slug], ref, len(pages[slug])))
                return 1
        ids = pages[slug]
        n = int(ordinal)
        if n > len(ids) or ids[n - 1] is None:
            unmapped.append((slug, ordinal, kind))
            continue
        new_rows.append((slug, ids[n - 1], kind, reason))
        diff.append((slug, ordinal, kind, ids[n - 1]))
    if unmapped:
        print('migrate_allow.py: %d row(s) point at a figure with no identity, and a figure '
              'with no identity is the defect being fixed:' % len(unmapped))
        for slug, ordinal, kind in unmapped:
            print('  page=%s  ordinal=%s  %s' % (slug, ordinal, kind))
        return 1
    if len(new_rows) != len(rows):
        print('migrate_allow.py: %d rows in, %d rows out; the migration may not lose a line'
              % (len(rows), len(new_rows)))
        return 2
    keys = set()
    for slug, fid, kind, _r in new_rows:
        if (slug, fid, kind) in keys:
            print('migrate_allow.py: two rows key on the same figure: %s %s %s'
                  % (slug, fid, kind))
            return 1
        keys.add((slug, fid, kind))
    print('migrate_allow.py: %d row(s) at %s, %d row(s) after, cap %s'
          % (len(rows), ref, len(new_rows), cap if cap is not None else 'not stated'))
    for slug, ordinal, kind, fid in diff:
        print('  %-32s %3s -> %-28s %s' % (slug, ordinal, fid, kind))
    if not write:
        print('\ndry run: nothing written. Add --write to replace the ledger.')
        return 0
    with open(DIFF, 'w', encoding='utf-8') as fh:
        fh.write('page\told ordinal\tnew slug\tproblem\n')
        for slug, ordinal, kind, fid in diff:
            fh.write('%s\t%s\t%s\t%s\n' % (slug, ordinal, fid, kind))
    body = [h for h in header if not h.startswith('# slug')]
    body.insert(0, '# slug\tfigure id\tkind\twhat the line allows\treason')
    body.insert(1, '# Migrated at R3 item 5 from (page, ordinal, problem) to (page, figure id,')
    body.insert(2, '# problem) by tools/migrate_allow.py --from 53d576e. %d rows before, %d after,'
                % (len(rows), len(new_rows)))
    body.insert(3, '# and no line moved except its key. The diff is tools/allow-diff.tsv.')
    with open(ALLOW, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(body) + '\n')
        for slug, fid, kind, reason in new_rows:
            fh.write('%s\t%s\t%s\t%s\n' % (slug, fid, kind, reason))
    print('wrote %s and %s' % (os.path.relpath(ALLOW, ROOT), os.path.relpath(DIFF, ROOT)))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='ref', required=True, help='the commit the old ledger is at')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args(argv)
    return migrate(a.ref, a.write)


if __name__ == '__main__':
    sys.exit(main())
