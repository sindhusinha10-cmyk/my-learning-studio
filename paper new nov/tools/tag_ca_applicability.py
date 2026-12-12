"""Tag every syllabus unit with whether online current-affairs search applies.

Static book coverage and online current-affairs coverage are two different
questions, and they must not be blended into one number. This tool only decides
the second: for each unit in `step1/syllabus/<subject>.json` it records
`ca_applicable`, a boolean, with a short reason. The tags are written to the
subject's Step 1 blueprint at
`work/subjects/<subject>/blueprints/blueprint-ca-tagging.json` as a standalone
record, so the existing current-affairs blueprint is not overwritten.

The rule is a conservative keyword rule, stated in the record itself:

  false  a unit that can only be answered from a fixed text: constitutional
         clauses, historical events, statutory structure, doctrine, procedure.
  true   a unit whose answer changes with the current period: current affairs,
         recent, today, budget, trends, performance of the state today, the
         recent period.

A unit with no matching keyword is tagged true, because a missing tag would
silently shrink the current-affairs workload. The Owner can flip any tag; the
record keeps the reason for each so a flip is a one-line edit.

    python3-64 "paper new nov/tools/tag_ca_applicability.py" [--subjects polity economy modern-history]
"""

import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOV = HERE.parent
REPO = NOV.parent

# Words in a unit title that make it a live, period-dependent topic.
CA_MARKERS = (
    'current', 'recent', 'today', 'budget', 'trend', 'performance',
    'disinvestment', 'privatisation', 'liberalisation', 'digital', 'cryptocurrency',
    'the debate', 'outstanding issues', 'how it has worked', 'the current period',
    'competition', 'dispute', 'reform',
)
# Words that pin a unit to a fixed text or a past event.
STATIC_MARKERS = (
    'historical', 'origins', 'origin', 'evolution', 'early', 'before independence',
    'of 1919', 'of 1935', 'of 1773', 'of 1784', 'of 1793', 'of 1813', 'of 1833',
    'of 1853', 'of 1861', 'of 1892', 'of 1909', 'of 1905', 'of 1757', 'of 1764',
    'of 1857', 'of 1885', 'of 1937', 'of 1939', 'of 1940', 'of 1942', 'of 1943',
    'of 1945', 'of 1946', 'of 1947', 'of 1920', 'of 1950', 'of 1956', 'of 2000',
    'enactment', 'commencement', 'procedure', 'composition of', 'jurisdiction',
    'first and second', 'schedules', 'amendment act', 'doctrine', 'principles',
    'rights', 'duties', 'sessions', 'privileges', 'committees', 'presiding',
    'election machinery', 'anti-defection', 'registration and recognition',
    'panchayati raj', 'constitutional provisions', 'financial relations',
    'appointment', 'powers and functions', 'qualifications', 'wars', 'treaties',
    'annexations', 'revolt', 'movements', 'reform', 'famine', 'land revenue',
    'permanent settlement', 'ryotwari', 'mahalwari', 'spread', 'course',
)


def _contains(title, marker):
    """A single word must match a whole word; a phrase matches as a substring.

    Without this, 'evolution' matched inside 'revolution' and pinned the Green
    Revolution and the White Revolution to static coverage.
    """
    if ' ' in marker:
        return marker in title
    return re.search(r'\b%s\b' % re.escape(marker), title) is not None


def _reason(title):
    lower = title.casefold()
    for marker in CA_MARKERS:
        if _contains(lower, marker):
            return True, 'names a live or period-dependent topic (%s)' % marker
    for marker in STATIC_MARKERS:
        if _contains(lower, marker):
            return False, 'pinned to a fixed text, procedure or past event (%s)' % marker
    return True, 'no static marker; kept current-affairs applicable by default'


def _units(tree):
    for part in tree.get('parts') or []:
        for topic in part.get('topics') or []:
            for sub in topic.get('subtopics') or []:
                yield sub


def tag_subject(subject):
    syllabus = NOV / 'step1' / 'syllabus' / ('%s.json' % subject)
    tree = json.loads(syllabus.read_text(encoding='utf-8-sig'))
    units = []
    for unit in _units(tree):
        applicable, reason = _reason(str(unit.get('title') or ''))
        units.append(dict(unit_id=str(unit.get('id') or ''),
                          title=str(unit.get('title') or ''),
                          ca_applicable=applicable, reason=reason))
    applicable_count = sum(1 for unit in units if unit['ca_applicable'])
    target = REPO / 'work' / 'subjects' / subject / 'blueprints' / 'blueprint-ca-tagging.json'
    record = dict(
        schema='step1.ca_tagging.v1',
        subject=subject,
        syllabus=str(syllabus.relative_to(REPO)).replace('\\', '/'),
        syllabus_status=str(tree.get('status') or ''),
        generated_at='',
        rule=('false when a unit is pinned to a fixed text, a procedure or a past event; '
              'true when it names a live or period-dependent topic; true by default'),
        totals=dict(units=len(units), ca_applicable=applicable_count,
                    static_only=len(units) - applicable_count),
        units=units,
    )
    # A rerun that reproduces every tag must also reproduce the stamp, so the
    # file stays byte-identical and a rerun leaves no diff to review.
    previous = _read_previous(target)
    carried = ''
    if previous is not None and _without_stamp(previous) == _without_stamp(record):
        carried = str(previous.get('generated_at') or '')
    record['generated_at'] = carried or _now()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return target, record['totals']


def _now():
    import datetime
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _read_previous(target):
    """The record already on disk, or None when there is none to compare with."""
    try:
        previous = json.loads(Path(target).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return previous if isinstance(previous, dict) else None


def _without_stamp(record):
    """Everything a rerun must reproduce to count as unchanged."""
    return {key: value for key, value in record.items() if key != 'generated_at'}


def main(argv=None):
    parser = argparse.ArgumentParser(description='Tag syllabus units with ca_applicable.')
    parser.add_argument('--subjects', nargs='*', default=['polity', 'economy', 'modern-history'])
    args = parser.parse_args(argv)
    for subject in args.subjects:
        target, totals = tag_subject(subject)
        print('%s: %s -> %s' % (subject, json.dumps(totals), target.relative_to(REPO)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
