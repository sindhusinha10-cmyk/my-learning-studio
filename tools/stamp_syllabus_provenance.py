"""Add and verify the provenance fields on the Step 1 syllabus trees.

Step 1 refuses a syllabus file that does not name the exam, the document title,
the date, the URL and a content hash. Four trees declared none of these, and the
exam they belong to is recorded in the confirmed exam-keyed files
`step1/syllabus/<subject>/mppsc-2026.json`.

What this tool writes, and what it does not claim:

  exam_id / exam_title / exam_date / exam_url
      the exam scope the tree declares, copied from the confirmed exam file. It is
      the exam the tree is aligned to, not a claim that the wording was copied.
  content_sha256
      the SHA-256 of this tree's own canonical body, so the number is reproducible
      on this host. For a tree whose wording was copied from the official PDF text
      layer (polity_official_draft.json) the recorded hash of that PDF is used
      instead, taken from the confirmed exam file.
  content_sha256_scope
      says which of the two the hash covers, so nobody reads a tree hash as a
      source document hash.
  provenance_scope
      `authored_tree_scoped_to_exam` or `copied_from_official_pdf_text_layer`.

The tool is idempotent: the provenance keys are excluded from the hashed body, so
a second run writes the same bytes.

    .venv/Scripts/python.exe tools/stamp_syllabus_provenance.py --check
    .venv/Scripts/python.exe tools/stamp_syllabus_provenance.py --write
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SYLLABUS = PROJECT / 'paper new nov' / 'step1' / 'syllabus'

PROVENANCE_KEYS = ('exam_id', 'exam_title', 'exam_date', 'exam_url', 'content_sha256',
                   'content_sha256_scope', 'provenance_scope')
AUTHORED = ('economy.json', 'modern-history.json', 'polity.json')
COPIED = {'polity_official_draft.json': 'polity'}


def _read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def exam_source(subject):
    """The confirmed exam-keyed tree for one subject."""
    return _read(SYLLABUS / subject / 'mppsc-2026.json')


def body_sha256(tree):
    """SHA-256 of the tree without its provenance keys, in canonical JSON."""
    body = {key: value for key, value in tree.items() if key not in PROVENANCE_KEYS}
    text = json.dumps(body, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def stamp(name, tree):
    """Return the tree with provenance fields filled from the confirmed exam file."""
    subject = COPIED.get(name) or str(tree.get('subject') or '').strip().casefold()
    exam = exam_source(subject)
    out = dict(tree)
    out['exam_id'] = str(exam.get('exam_id') or '')
    out['exam_title'] = str(exam.get('exam_title') or '')
    out['exam_date'] = str(exam.get('exam_date') or '')
    out['exam_url'] = str(exam.get('exam_url') or '')
    if name in COPIED:
        out['content_sha256'] = str(exam.get('content_sha256') or '')
        out['content_sha256_scope'] = 'official_syllabus_pdf'
        out['provenance_scope'] = 'copied_from_official_pdf_text_layer'
    else:
        out['content_sha256'] = body_sha256(tree)
        out['content_sha256_scope'] = 'canonical_tree_body'
        out['provenance_scope'] = 'authored_tree_scoped_to_exam'
    return out


def _text(payload):
    return json.dumps(payload, indent=2, ensure_ascii=False) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description='Stamp syllabus provenance fields.')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    if args.write == args.check:
        parser.error('choose exactly one of --write or --check')

    names = list(AUTHORED) + list(COPIED)
    drift = 0
    for name in names:
        path = SYLLABUS / name
        tree = _read(path)
        stamped = stamp(name, tree)
        text = _text(stamped)
        current = path.read_text(encoding='utf-8-sig')
        changed = current != text
        drift += 1 if changed else 0
        if args.write and changed:
            path.write_text(text, encoding='utf-8')
        print('%s: %s (%s)' % (name, 'DRIFT' if changed else 'ok',
                               stamped.get('provenance_scope')))
    return 1 if (args.check and drift) else 0


if __name__ == '__main__':
    sys.exit(main())
