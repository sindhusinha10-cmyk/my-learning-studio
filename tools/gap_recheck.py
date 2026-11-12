#!/usr/bin/env python3
"""Write the pre-check measurement of the 36 register rows to a table.

    python3 tools/gap_recheck.py            # write polity/work/GAP-RECHECK-01.tsv
    python3 tools/gap_recheck.py --print    # write it and print the rows

The register is a snapshot and it has been wrong: G-28 was recorded absent while
page 17 treats Article 224A in full, and G-02 and G-10 were re-homed because their
treatments sit on pages the register did not name. A row is therefore classified
by a measurement and not by a reading, and this tool is the measurement written
down: one row per register row, with the state the gate returns, the station that
carried it, the number of matches and the words in that station.

It writes a file that can be diffed. A row that moves between two rounds is a
line that changed in this table, and the round's report cites the line.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gap_gate  # noqa: E402

OUT = os.path.join(HERE, '..', 'polity', 'work', 'GAP-RECHECK-01.tsv')

HEAD = ('row', 'subject', 'home', 'state', 'station', 'matches', 'words',
        'pattern', 'reading')


def rows():
    """One tuple per register row, in the register's own order."""
    out = []
    for rid, subject, homes, depth in gap_gate.register_rows():
        pages = gap_gate.home_pages(homes)
        res = gap_gate.classify(subject, pages)
        state, where = res['state'], res['where']
        station = where.split('#')[-1] if where else ''
        matches = ''
        words = ''
        if station:
            for path in pages:
                for sid, num, heading, body in gap_gate.stations_of(path):
                    if sid == station or num == station:
                        pattern, _src, _loose, _head = gap_gate.pattern_of(subject)
                        matches = str(len(pattern.findall(body)))
                        words = str(len(body.split()))
        out.append((rid, subject, ' '.join(str(h) for h in homes), state, station,
                    matches, words, res['pattern'],
                    'TREATED' if state == 'TREATED' else
                    'named and not treated' if state == 'PARTIAL' else
                    'not in the book' if state == 'ABSENT' else state))
    return out


def write(path=OUT):
    data = rows()
    lines = ['\t'.join(HEAD)]
    for r in data:
        lines.append('\t'.join(str(x) for x in r))
    open(path, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    counts = {}
    for r in data:
        counts[r[3]] = counts.get(r[3], 0) + 1
    print('GAP RECHECK: %d row(s) written to %s' % (len(data), os.path.relpath(path)))
    print('GAP RECHECK: ' + ', '.join('%s %d' % (k, counts[k]) for k in sorted(counts)))
    return data


def main(argv):
    data = write()
    if '--print' in argv:
        for r in data:
            print('\t'.join(str(x) for x in r))
    # the table is a measurement and not a gate: a row may be PARTIAL in this
    # round and the table still writes, because a table that refuses to write
    # when a row is open cannot be the record that the row was open
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
