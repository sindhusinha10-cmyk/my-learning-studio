"""Run the committed Step 1 validator and write the report to an explicit path.

Mimics the server's POST /api/step1/validate handler (which builds a
Step1Service for one subject's runtime root and calls validate()) but writes
the report to a chosen file so it can be committed as durable tracked evidence
instead of only landing in the gitignored runtime. Read-only with respect to
source data; validate() itself also persists the same report to
runtime/step1/<subject>/latest_step1_validation.json, which is its normal
behaviour.

Every run names one of four states, so an empty subject is never read as a pass:

  PASS         the validator ran and every check passed on real artifacts
  FAIL         the validator ran and at least one check failed
  NO_EVIDENCE  a skeleton and TOC exist but hold no node, so there is nothing to
               validate and no source behind it
  NOT_RUN      the subject has no skeleton at all, so no validation was possible

The report file carries the same state. PASS and FAIL keep the validator's own
ok field; NO_EVIDENCE and NOT_RUN write ok as null, because neither is a pass.

    python tools/step1_validate_snapshot.py --subject polity --out work/x.json
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NOV = REPO / 'paper new nov'


class _EmptyStore:
    """Minimal stand-in for the server Store with no book jobs loaded.

    validate() only iterates store.jobs and reads store.catalog to decorate
    inventory; with no jobs loaded the deterministic checks are unaffected.
    This keeps the snapshot tool independent of live server process state.
    Evidence notes should disclose that inventory is empty in this snapshot.
    """

    jobs = {}
    catalog = {}


def _read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='Run committed Step 1 validation for one subject and write the report JSON to a path.')
    parser.add_argument('--subject', required=True, help='subject slug, for example polity')
    parser.add_argument('--out', required=True, help='where to write the report JSON')
    args = parser.parse_args(argv)

    sys.path.insert(0, str(NOV))
    step1_dir = NOV / 'step1'
    if str(step1_dir) not in sys.path:
        sys.path.insert(0, str(step1_dir))

    root = NOV / 'runtime' / 'step1' / args.subject
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    skeleton = _read_json(root / 'skeleton.json')
    if not isinstance(skeleton, dict):
        report = dict(ok=None, state='NOT_RUN', subject=args.subject,
                      detail='no runtime skeleton for subject, so no validation was run',
                      evidence_root=str(root))
        out.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
                       encoding='utf-8')
        print('state=NOT_RUN subject=' + args.subject + ' (no skeleton at ' + str(root) + ')')
        print('wrote ' + str(out))
        return 3

    toc = _read_json(root / 'toc.json') or {}
    nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []
    rows = toc.get('toc') if isinstance(toc.get('toc'), list) else []
    books = toc.get('books') if isinstance(toc.get('books'), list) else []

    from step1.service import Step1Service
    from step1 import validator_guard

    svc = Step1Service(_EmptyStore(), root=root)
    report = svc.validate()
    extra_checks = validator_guard.step1_legibility_gates(rows, nodes)
    existing_names = {c.get('check') for c in (report.get('checks') or []) if isinstance(c, dict)}
    for chk in extra_checks:
        if chk['check'] not in existing_names:
            report.setdefault('checks', []).append(chk)
    if nodes or rows:
        report['ok'] = all(bool(c.get('ok')) for c in (report.get('checks') or []) if isinstance(c, dict))
    report['subject'] = args.subject
    report['evidence_root'] = str(root)
    if not nodes and not rows:
        report['state'] = 'NO_EVIDENCE'
        report['ok'] = None
        report['detail'] = ('skeleton and TOC hold no node (' + str(len(books))
                            + ' book record(s)), so there is no source evidence to validate')
        print('state=NO_EVIDENCE subject=' + args.subject + ' checks=' + str(len(report.get('checks', []))))
    else:
        report['state'] = 'PASS' if report.get('ok') else 'FAIL'
        print('state=' + report['state'] + ' subject=' + args.subject
              + ' ok=' + str(report.get('ok')) + ' checks=' + str(len(report.get('checks', []))))
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
                   encoding='utf-8')
    print('wrote ' + str(out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
