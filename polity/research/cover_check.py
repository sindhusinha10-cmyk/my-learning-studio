"""The no fact lost test, station by station.

Reads one research part and one served page, groups the blocks by the station on
their HOME line, and checks every number in each CLAIM against the section of the
page that carries that station. A number that is not in its own section is either
a fact the page has not served or a number the page prints in words, so the report
is a list of claims to read, not a verdict.

Usage:
    python3 polity/research/cover_check.py <part file> <page file> <station prefix>

Example:
    python3 polity/research/cover_check.py \
        polity/research/PACK-01/parts/part-22.md \
        polity/book/src/19-centre-state-relations.html s18
"""

import re
import sys


def plain(html):
    text = re.sub(r'<[^>]+>', ' ', html)
    return re.sub(r'\s+', ' ', text)


def station_pattern(prefix):
    """Chapter 01 numbers its stations p3-s6, every other chapter s18-1."""
    return r'%s\d+' % prefix if prefix.endswith('-') or re.search(r'-s$', prefix) \
        else r'%s-\d+' % prefix


def sections(page, prefix):
    heads = list(re.finditer(r'<h2 id="(%s)"' % station_pattern(prefix), page))
    out = {}
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(page)
        body = plain(page[m.start():end])
        out[m.group(1)] = (body, body.replace(',', ''))
    return out


def blocks(part, prefix):
    home = {}
    for chunk in re.split(r'\n(?=### \[)', part):
        m = re.search(r'### \[([\w-]+)\]', chunk)
        h = re.search(r'HOME:\s*(?:ch\d+\s*)?(%s)' % station_pattern(prefix), chunk)
        c = re.search(r'CLAIM:\s*(.*?)\nSOURCE:', chunk, re.S)
        if m and h and c:
            home.setdefault(h.group(1), []).append((m.group(1), plain(c.group(1))))
    return home


def main():
    part = open(sys.argv[1], encoding='utf-8').read()
    page = open(sys.argv[2], encoding='utf-8').read()
    prefix = sys.argv[3]
    home = blocks(part, prefix)
    secs = sections(page, prefix)
    print('blocks on a HOME line: %d, stations served on the page: %d'
          % (sum(len(v) for v in home.values()), len(secs)))
    short = []
    for st in sorted(home, key=lambda x: int(re.search(r'(\d+)$', x).group(1))):
        if st not in secs:
            print('%-8s %2d blocks, NO SECTION ON THE PAGE' % (st, len(home[st])))
            short.append(st)
            continue
        body, bare = secs[st]
        miss = []
        for bid, claim in home[st]:
            nums = [n for n in re.findall(r'\d[\d,]*', claim) if len(n.replace(',', '')) > 1]
            absent = [n for n in nums if n.replace(',', '') not in bare]
            if absent:
                miss.append((bid, sorted(set(absent))[:8]))
        if miss:
            short.append(st)
        print('%-8s %2d blocks, %s' % (st, len(home[st]), 'all numbers served' if not miss else miss))
    print('\nstations with a number not in their section: %d of %d' % (len(short), len(home)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
