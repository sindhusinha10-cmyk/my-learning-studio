#!/usr/bin/env python3
"""station_counts.py , the station counts, produced from HOME lines and not typed by hand.

The station map states, for every station, how many research blocks it must end up
carrying. That number is the implementor's test after every station: a station that lands
short means a block was dropped. A number typed by hand is therefore a test that can be
wrong in exactly the way the prose is wrong, and it was: the map gave the card station
zero blocks and the courts-outside-courts station five, when the HOME lines say one and
four. The total was right and both rows were wrong.

So the map's count column is generated. This instrument reads the `HOME:` line of every
block in the answered parts, publishes the count per station, and then checks the map
against that count and refuses a disagreement.

    python3 polity/research/station_counts.py              counts, then the map check
    python3 polity/research/station_counts.py --table 15    one part, as a markdown table
    python3 polity/research/station_counts.py --check       the map check only, exit 1 on a mismatch

A block whose HOME is absent, empty or not of the form `ch<N> s<N>-<N>` is a defect of
the research file, not of the map, and is printed as an unplaced block.
"""

import argparse
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(HERE, 'PACK-01', 'parts')
MAP = os.path.join(HERE, 'PACK-01', '00-STATION-MAP-ANSWERED.md')

BLOCK = re.compile(r'^### \[([A-Z])-(\d+)\]', re.M)
HOME = re.compile(r'^HOME:\s*(.+)$', re.M)
# A station id is `s<chapter>-<n>` for most chapters, `s<chapter><part>-<n>` where a chapter
# is served as several pages (chapter 07 is s7a-*, s7b-* and s7c-*), and `p<page>-s<n>` for
# chapter 01, which was built before the s-ids existed and still carries p1-s1 and p2-s7.
STATION = re.compile(r'(?<![A-Za-z0-9])(?P<id>s[0-9]+[a-z]?-[0-9]+|p[0-9]+-s[0-9]+)(?![0-9])')
# The order column is `18.13` for most chapters, `7a.3` where a chapter has parts, and
# `1.s23` for chapter 01, whose ids are of the p-form (`p3-s23`). The earlier pattern read
# only the numeric form, so every chapter 01 row was silently skipped and the check passed
# on a table it had never read. The order cell is therefore matched as digits and letters.
MAP_ROW = re.compile(r'^\|\s*([0-9][0-9.a-z]*)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*$', re.M)


def key(station):
    m = STATION.search(station)
    if not m:
        return ('z', 99, 'z', 99)
    sid = m.group('id')
    head, tail = sid.split('-')
    prefix, letter = head[0], head[-1] if not head[-1].isdigit() else ''
    number = head[1:] if not letter else head[1:-1]
    return (prefix, int(number), letter, int(tail))



def parse_part(path):
    """Return (counts, unplaced, total) for one part file."""
    text = open(path, encoding='utf-8').read()
    marks = [m for m in BLOCK.finditer(text)]
    counts = collections.Counter()
    unplaced = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        body = text[m.end():end]
        h = HOME.search(body)
        value = h.group(1).strip().strip('`') if h else ''
        if not STATION.search(value):
            unplaced.append('%s-%s' % (m.group(1), m.group(2)))
            continue
        counts[STATION.search(value).group(0)] += 1
    return counts, unplaced, len(marks)


def map_rows(path=MAP):
    """Yield (chapter_number, served_id, home, count) from every station table in the map."""
    text = open(path, encoding='utf-8').read()
    for m in MAP_ROW.finditer(text):
        order, served, home, title, count = m.groups()
        rows = [mm.group('id') for mm in STATION.finditer(home)]
        yield order.strip(), served.strip().strip('`'), rows, int(count), title.strip()


def check(path=MAP):
    problems = []
    by_chapter = {}
    for name in sorted(os.listdir(PARTS)):
        if not name.endswith('.md'):
            continue
        counts, unplaced, total = parse_part(os.path.join(PARTS, name))
        if not total:
            continue
        by_chapter[name] = (counts, unplaced, total)
        for b in unplaced:
            problems.append('%s block %s has no usable HOME line' % (name, b))

    # one chapter can span two parts, so the count for a station is the sum over all parts
    pooled = collections.Counter()
    for counts, _, _ in by_chapter.values():
        pooled.update(counts)

    # every research HOME id the map names must exist, with the count the HOME lines give
    for order, served, homes, count, title in map_rows(path):
        for h in homes:
            found = pooled.get(h)
            if found is None:
                problems.append('map row %s (%s) names %s, which no HOME line in the parts uses'
                                % (order, served, h))
            elif found != count:
                problems.append('map row %s (%s): map says %d block(s) at %s, HOME lines say %d'
                                % (order, served, count, h, found))
    return problems, by_chapter


def pooled_counts():
    pooled = collections.Counter()
    for name in sorted(os.listdir(PARTS)):
        if name.endswith('.md'):
            counts, _, _ = parse_part(os.path.join(PARTS, name))
            pooled.update(counts)
    return pooled


def write_map(path=MAP):
    """Rewrite the Blocks column of every station table row from the HOME lines."""
    pooled = pooled_counts()
    text = open(path, encoding='utf-8').read()

    def repl(m):
        order, served, home, title, count = m.groups()
        ids = [mm.group('id') for mm in STATION.finditer(home)]
        if len(ids) != 1:
            return m.group(0)
        sid = ids[0]
        if sid not in pooled:
            return m.group(0)
        return '| %s | %s | %s | %s | %d |' % (order, served, home, title, pooled[sid])

    open(path, 'w', encoding='utf-8').write(MAP_ROW.sub(repl, text))


def table(part):
    path = os.path.join(PARTS, 'part-%02d.md' % part)
    counts, unplaced, total = parse_part(path)
    print('| station | blocks |')
    print('|---|---:|')
    for s in sorted(counts, key=key):
        print('| `%s` | %d |' % (s, counts[s]))
    print('| **total** | **%d** |' % total)
    if unplaced:
        print('\nUnplaced blocks: %s' % ', '.join(unplaced), file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description='Count research blocks per station from the HOME lines.')
    ap.add_argument('--table', type=int, help='print one part as a markdown table')
    ap.add_argument('--check', action='store_true', help='check the station map against the HOME lines')
    ap.add_argument('--write', action='store_true',
                    help='rewrite the count column of the station map from the HOME lines, then check')
    a = ap.parse_args()

    if a.table:
        table(a.table)
        return 0

    if a.write:
        write_map()
        print('count column rewritten from the HOME lines')
        a.check = True

    problems, by_chapter = check()
    grand = 0
    for name, (counts, unplaced, total) in sorted(by_chapter.items()):
        grand += total
        if a.check:
            continue
        print('%s: %d blocks over %d stations%s'
              % (name, total, len(counts), (', %d unplaced' % len(unplaced)) if unplaced else ''))
        for s in sorted(counts, key=key):
            print('   %-8s %d' % (s, counts[s]))
    print('\n%d blocks in the answered parts' % grand)
    if problems:
        print('\nThe map disagrees with the HOME lines:')
        for p in problems:
            print('  - ' + p)
        return 1
    print('The map agrees with the HOME lines, station by station.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
