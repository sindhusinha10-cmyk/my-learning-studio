"""Measure the same polity rows against two syllabus trees and four rules.

The polity coverage number is a percentage of a tree this project authored. The
printed MPPSC syllabus is a different tree, and the strict part rule compares a
book chapter against the part title of whichever tree is loaded. So one run cannot
answer both questions. This tool loads both trees, keeps the TOC rows fixed, and
measures every combination, so the Owner can choose from numbers instead of
arguments.

    "paper new nov/step0/.venv/Scripts/python.exe" tools/compare_syllabus_labels.py --subject polity

What is held fixed across every column: the TOC rows, the tokenizer, the two-token
floor, the ambiguous and unconfirmed refusals, and the linked-sheet reading. What
changes: the unit list (the tree) and whether the part rule runs. No artifact under
runtime/step1 is written. The report goes to
work/subjects/<subject>/reports/step1/syllabus-label-comparison.md.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'paper new nov'
STEP1 = NOV / 'step1'
DASHES = (chr(8211), chr(8212))


def _read(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None


def _measure(units, rows, part_rule):
    import coverage_map
    import link_audit

    part_of = coverage_map.part_labels(_TREE)
    for unit in units:
        unit['part'] = part_of.get(str(unit.get('unit_id') or ''), '')
    coverage_map.last_syllabus_meta = coverage_map.syllabus_meta(_TREE)
    coverage = coverage_map.map_units(units, rows, subject=_SUBJECT,
                                      syllabus_file=_REL, part_rule=part_rule)
    link_audit.audit_coverage(coverage)
    totals = coverage['totals']
    verdicts = {}
    for row in coverage['rows']:
        word = str(row.get('verdict') or 'NONE')
        verdicts[word] = verdicts.get(word, 0) + 1
    return coverage, totals, verdicts


def main(argv=None):
    global _TREE, _SUBJECT, _REL
    parser = argparse.ArgumentParser(description='Compare two polity syllabus labels.')
    parser.add_argument('--subject', default='polity')
    parser.add_argument('--tree', action='append', default=[],
                        help='label=path; defaults to the registered tree and the official draft')
    args = parser.parse_args(argv)

    sys.path.insert(0, str(STEP1))
    import coverage_map
    import link_audit
    import syllabus

    _SUBJECT = args.subject
    root = NOV / 'runtime' / 'step1' / args.subject
    toc = _read(root / 'toc.json') or {}
    rows = coverage_map.normalise_toc_rows(toc.get('toc') or [])
    if not rows:
        print('no TOC rows in %s' % (root / 'toc.json'))
        return 2

    registered = syllabus.syllabus_path(args.subject)
    trees = []
    if args.tree:
        for item in args.tree:
            label, _, path = item.partition('=')
            trees.append((label or Path(path).stem, Path(PROJECT / path)))
    else:
        trees = [('authored tree (registered)', registered),
                 ('official printed headings (draft)', STEP1 / 'syllabus' /
                  ('%s_official_draft.json' % args.subject))]

    results = []
    for label, path in trees:
        _TREE = syllabus.load_syllabus_file(path)
        _REL = 'step1/' + path.relative_to(STEP1).as_posix()
        units = list(syllabus.iter_units(_TREE))
        for part_rule in (True, False):
            coverage, totals, verdicts = _measure(units, rows, part_rule)
            results.append(dict(tree=label, tree_file=_REL, part_rule=part_rule,
                                units=len(units),
                                covered=totals['covered_real'],
                                pct=totals['topic_coverage_pct'],
                                partial=totals['partial'],
                                gap=totals['gap'],
                                part_conflict=totals.get('part_conflict_units', 0),
                                part_unchecked=totals.get('part_unchecked_units', 0),
                                verdicts=verdicts))

    lines = ['# Step 1 coverage measured against two syllabus trees: %s' % args.subject, '',
             'Every column uses the same TOC rows, the same tokenizer, the same two-token '
             'floor, and the same refusals for an ambiguous or an unconfirmed heading. '
             'Only the unit list and the part rule change.',
             '',
             'rows: %d' % len(rows),
             '',
             '| Syllabus tree | Part rule | Units | Covered | Percent | PARTIAL | GAP | part_conflict | part check not run | FULL / PARTLY / NONE |',
             '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    for item in results:
        verdicts = item['verdicts']
        lines.append('| %s | %s | %d | %d | %.1f | %d | %d | %d | %d | %d / %d / %d |' % (
            item['tree'], 'on' if item['part_rule'] else 'off', item['units'],
            item['covered'], item['pct'], item['partial'], item['gap'],
            item['part_conflict'], item['part_unchecked'],
            verdicts.get('FULL', 0), verdicts.get('PARTLY', 0), verdicts.get('NONE', 0)))
    lines.extend(['',
                  'The percent is covered units divided by units in that tree. A tree with '
                  'fewer units can produce a higher percent without covering more of the '
                  'library, so read the covered count beside the percent.',
                  '',
                  'A part check that did not run is counted in its own column: a row that '
                  'prints no parent part has nothing to compare, and passing it silently '
                  'would hide that.',
                  ''])
    text = '\n'.join(lines)
    for dash in DASHES:
        text = text.replace(dash, '-')
    target = PROJECT / 'work' / 'subjects' / args.subject / 'reports' / 'step1' / \
        'syllabus-label-comparison.md'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding='utf-8')
    print(json.dumps(dict(results=results, written=str(target)), indent=2))
    return 0


_TREE = {}
_SUBJECT = 'polity'
_REL = ''

if __name__ == '__main__':
    sys.exit(main())
