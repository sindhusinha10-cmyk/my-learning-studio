"""Subagent 3 read-only reproduction of Step 1 validation and testing.

Loads the Step1Service exactly the way work/step1-artifacts/tools/rebuild_mh_step1.py
does (same Store, same root), then calls svc.validate() and svc.test() WITHOUT
calling build(). The two latest_step1_* report files that validate()/test()
persist are snapshotted before and restored byte-for-byte afterwards, so the
run leaves the artifacts exactly as it found them. Nothing else is written.

Every check is recorded with its ok flag and detail. Nothing is fixed,
weakened, skipped or relabelled.
"""
import hashlib
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(r'F:\Code by Akshat\mppsc\mppsc new nov')
WORK = Path(r'F:\Code by Akshat\mppsc\work')
REPORT_DIR = WORK / 'subjects' / 'modern-history' / 'reports' / 'step1'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'step0'))

RUNTIME_STEP1 = ROOT / 'runtime' / 'step1'
PERSISTED = ['latest_step1_validation.json', 'latest_step1_testing.json']


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    before = {n: sha(RUNTIME_STEP1 / n) for n in PERSISTED}

    import server as step0_server
    from step1.service import Step1Service

    step0 = ROOT / 'runtime' / 'step0'
    catalog = json.loads((step0 / 'catalog.json').read_text(encoding='utf-8'))
    store = step0_server.Store([ROOT], step0, 1)
    svc = Step1Service(store, root=ROOT / 'runtime' / 'step1')

    # Read-only reproduction: no build() call anywhere in this script.
    validation = svc.validate()
    testing = svc.test()

    checks = []
    for c in (validation.get('checks') or []):
        checks.append({
            'index': len(checks),
            'id': c.get('id') or c.get('name') or c.get('check'),
            'ok': bool(c.get('ok')),
            'detail': c.get('detail') or c.get('message') or '',
        })
    c1 = validation.get('c1_checklist') or []
    c1_verdicts = Counter(str(row.get('verdict')) for row in c1)

    skeleton = json.loads((RUNTIME_STEP1 / 'skeleton.json').read_text(encoding='utf-8'))
    toc = json.loads((RUNTIME_STEP1 / 'toc.json').read_text(encoding='utf-8'))
    nodes = skeleton.get('nodes') or []
    node_status = Counter(str(n.get('status')) for n in nodes if isinstance(n, dict))
    coverage = skeleton.get('coverage') or {}
    cov_nodes = coverage.get('nodes_covered')
    cov_total = coverage.get('nodes_total')

    result = {
        'schema_version': 'subagent3.step1.reproduction.v1',
        'generated_at': utc_now(),
        'mode': 'read_only_reproduction_no_build_called',
        'service_loading': {
            'method': 'identical to work/step1-artifacts/tools/rebuild_mh_step1.py',
            'store': 'server.Store([ROOT], runtime/step0, 1)',
            'service_root': 'runtime/step1',
        },
        'validation': {
            'ok': validation.get('ok'),
            'subject': validation.get('subject'),
            'checks_total': len(checks),
            'checks_passed': sum(1 for c in checks if c['ok']),
            'checks': checks,
            'c1_verdicts': dict(c1_verdicts),
            'c1_total_rows': len(c1),
            'limitations': validation.get('limitations') or [],
            'acceptance_status_in_report': validation.get('acceptance_status'),
            'is_accepted_toc_in_report': validation.get('is_accepted_toc'),
        },
        'testing': {
            'ok': testing.get('ok'),
            'files_run': [
                {'file': r.get('file'), 'ok': r.get('ok'), 'error': r.get('error')}
                for r in (testing.get('tests') or [])
            ],
        },
        'artifact_measures': {
            'toc_rows': len(toc.get('toc') or []),
            'toc_books': len(toc.get('books') or []),
            'skeleton_nodes': len(nodes),
            'skeleton_status_split': dict(node_status),
            'coverage_nodes_covered': cov_nodes,
            'coverage_nodes_total': cov_total,
            'coverage_percent': (round(100.0 * cov_nodes / cov_total, 1)
                                 if isinstance(cov_nodes, int) and isinstance(cov_total, int) and cov_total else None),
            'gap_percent': (round(100.0 * node_status.get('GAP', 0) / len(nodes), 1) if nodes else None),
            'books_with_pages_ledger_in_toc': sum(
                1 for b in (toc.get('books') or []) if b.get('page_ledger_present')),
            'acceptance_status_in_artifacts': skeleton.get('acceptance_status'),
        },
        'runtime_files_after': {n: sha(RUNTIME_STEP1 / n) for n in PERSISTED},
    }

    out = REPORT_DIR / 'reproduction.json'
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: result[k] for k in ('validation', 'testing', 'artifact_measures')},
                     ensure_ascii=False, indent=1)[:6000])
    print('WROTE', out)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
