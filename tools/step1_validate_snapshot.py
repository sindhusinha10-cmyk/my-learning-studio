"""Run the committed Step 1 validator and write the report to an explicit path.

Mimics the server's POST /api/step1/validate handler (which builds a
Step1Service for one subject's runtime root and calls validate()) but writes
the report to a chosen file so it can be committed as durable tracked evidence
instead of only landing in the gitignored runtime. Read-only with respect to
source data; validate() itself also persists the same report to
runtime/step1/<subject>/latest_step1_validation.json, which is its normal
behaviour.
"""
import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NOV = REPO / 'mppsc new nov'


class _EmptyStore:
    """Minimal stand-in for the server Store with no book jobs loaded.

    validate() only iterates store.jobs and reads store.catalog to decorate
    inventory; with no jobs loaded the deterministic checks are unaffected.
    This keeps the snapshot tool independent of live server process state.
    Evidence notes should disclose that inventory is empty in this snapshot.
    """

    jobs = {}
    catalog = {}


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
    from step1.service import Step1Service

    root = NOV / 'runtime' / 'step1' / args.subject
    if not (root / 'skeleton.json').is_file():
        raise SystemExit('no runtime skeleton for subject, refusing to validate: ' + str(root))
    svc = Step1Service(_EmptyStore(), root=root)
    report = svc.validate()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
                   encoding='utf-8')
    print('ok=' + str(report.get('ok')) + ' checks=' + str(len(report.get('checks', []))))
    print('wrote ' + str(out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
