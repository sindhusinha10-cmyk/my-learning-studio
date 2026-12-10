"""Write one subject's canonical topic scaffold from its own syllabus tree.

The Step 1 skeleton rolls chapters up under topic nodes. That scaffold was read
from one global file, so the economy and modern-history skeletons carried the
polity topics. This tool writes a scaffold per subject, taken from the topic list
of that subject's own syllabus tree, so a chapter is never filed under another
subject's topic.

The output is design text, not evidence. Status stays
DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION and no gate is touched.

    .venv/Scripts/python.exe tools/build_subject_scaffold.py --subject economy
    .venv/Scripts/python.exe tools/build_subject_scaffold.py --check
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'paper new nov'
STEP1 = NOV / 'step1'

STATUS = 'DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION'
SCHEMA = 'step1.canonical_topics.v1'
TARGETS = ('economy', 'modern-history')


def _syllabus_path(subject):
    return STEP1 / 'syllabus' / ('%s.json' % subject)


def _scaffold_path(subject):
    return STEP1 / ('canonical_topics.%s.json' % subject)


def build(subject):
    """Return the scaffold payload for one subject, from its syllabus topics."""
    tree = json.loads(_syllabus_path(subject).read_text(encoding='utf-8-sig'))
    topics = []
    seen = set()
    for part in tree.get('parts') or []:
        for topic in part.get('topics') or []:
            title = ' '.join(str(topic.get('title') or '').split())
            if not title or title.casefold() in seen:
                continue
            seen.add(title.casefold())
            topics.append(dict(title=title, part=' '.join(str(part.get('title') or '').split())))
    return dict(schema_version=SCHEMA,
                subject=subject,
                status=STATUS,
                note=('Topic labels for this subject, copied from step1/syllabus/%s.json. '
                      'They are design text for the skeleton spine and are not source evidence. '
                      'No Owner gate is accepted by this file.' % subject),
                topics=topics)


def _payload_text(payload):
    return json.dumps(payload, indent=2, ensure_ascii=False) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description='Write a subject canonical topic scaffold.')
    parser.add_argument('--subject', choices=TARGETS)
    parser.add_argument('--check', action='store_true', help='report drift and write nothing')
    args = parser.parse_args(argv)

    subjects = [args.subject] if args.subject else list(TARGETS)
    drift = 0
    for subject in subjects:
        payload = build(subject)
        path = _scaffold_path(subject)
        text = _payload_text(payload)
        current = path.read_text(encoding='utf-8') if path.is_file() else ''
        changed = current != text
        drift += 1 if changed else 0
        if args.check:
            print('%s: %s (%d topics)' % (subject, 'DRIFT' if changed else 'ok', len(payload['topics'])))
            continue
        if changed:
            path.write_text(text, encoding='utf-8')
        print('%s: %s (%d topics) %s' % (subject, 'wrote' if changed else 'unchanged',
                                         len(payload['topics']), path.as_posix()))
    return 1 if (args.check and drift) else 0


if __name__ == '__main__':
    sys.exit(main())
