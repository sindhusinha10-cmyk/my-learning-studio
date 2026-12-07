"""Rebuild Step 1 (TOC plus skeleton) for Modern History with measured evidence.

Differences from build.py (which is not modified):
- The Step 0 store is rooted at runtime/step0, the server default storage. The
  old build script passed runtime/ and therefore read a different catalog.json
  and jobs.json, which is where the 'inventory 10 / jobs 42' confusion came from.
- store.scan() is not called, so catalog.json is not rewritten by this run.
- Book counts, limitations and test coverage are measured, never hardcoded, so
  persist.py does not need to run (its hardcoded counts would be false claims).

Writes runtime/step1 artifacts plus latest_step1_validation.json and
latest_step1_testing.json, mirrors them into
work/step1-artifacts/modern-history/, and prints a machine-readable summary.
Acceptance stays PENDING_M4_REVIEW; nothing here can accept a TOC.
"""
import argparse
import json
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(r'F:\Code by Akshat\mppsc\mppsc new nov')
WORK = Path(r'F:\Code by Akshat\mppsc\work')
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'step0'))

ARTIFACT_NAMES = ('toc.json', 'skeleton.json', 'coverage.md', 'GAPS.md', 'manifest.json',
                  'latest_step1_validation.json', 'latest_step1_testing.json')


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', default=str(WORK / 'step1-artifacts' / 'modern-history'))
    parser.add_argument('--skip-unittest-run', action='store_true',
                        help='skip the embedded pytest fan-out when the caller runs pytest itself')
    parser.add_argument('--current-affairs', default=None,
                        help='candidate slots JSON merged as GAP nodes before export')
    args = parser.parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    import server as step0_server
    from step1.service import Step1Service
    from subject_pipeline import SubjectRegistry, subject_for_book

    runtime = ROOT / 'runtime'
    step0 = runtime / 'step0'
    catalog = json.loads((step0 / 'catalog.json').read_text(encoding='utf-8'))

    store = step0_server.Store([ROOT], step0, 1)
    svc = Step1Service(store, root=runtime / 'step1')

    inventory = svc.inventory()
    reg = SubjectRegistry(step0)
    mh_defined = sorted(k for k, b in catalog.items() if subject_for_book(b, reg) == 'modern-history')
    mh_built = [row for row in inventory if row['book_id'] in set(mh_defined)]
    built_ids = sorted({row['book_id'] for row in mh_built})
    discovery = Counter(row['discovery'] for row in mh_built)
    has_pages = Counter(bool(row.get('has_pages')) for row in mh_built)

    state = svc.build(book_ids=built_ids, include_ai=False)
    toc = json.loads((runtime / 'step1' / 'toc.json').read_text(encoding='utf-8'))
    skel = json.loads((runtime / 'step1' / 'skeleton.json').read_text(encoding='utf-8'))
    candidate_report = None
    if args.current_affairs:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from merge_current_affairs import inject as inject_candidates
        candidates = json.loads(Path(args.current_affairs).read_text(encoding='utf-8-sig'))
        skel, candidate_report = inject_candidates(skel, candidates.get('proposals') or [],
                                                  toc.get('books') or [], toc)
        (runtime / 'step1' / 'skeleton.json').write_text(
            json.dumps(skel, ensure_ascii=False, indent=1), encoding='utf-8')
        print('CANDIDATES', json.dumps({'added': len(candidate_report['added']),
                                        'skipped': len(candidate_report['skipped'])}))

    export_packet = svc.export()
    validation = svc.validate()
    testing = None
    if not args.skip_unittest_run:
        testing = svc.test()

    nodes = skel.get('nodes') or []
    node_status = Counter(str(n.get('status')) for n in nodes if isinstance(n, dict))
    node_kind = Counter(str(n.get('kind')) for n in nodes if isinstance(n, dict))
    coverage = skel.get('coverage') or {}
    c1 = validation.get('c1_checklist') or (svc.state().get('c1_checklist') or [])
    c1_verdicts = Counter(str(row.get('verdict')) for row in c1)

    counts = {
        'catalog_books_total': len(catalog),
        'modern_history_defined': len(mh_defined),
        'modern_history_built_with_md': len(built_ids),
        'modern_history_without_md_on_host': len(mh_defined) - len(built_ids),
        'inventory_books_discovered_total': len(inventory),
        'inventory_by_discovery': dict(discovery),
        'built_with_pages_json': has_pages.get(True, 0),
        'built_without_pages_json': has_pages.get(False, 0),
        'toc_books': len(toc.get('books') or []),
        'toc_rows': len(toc.get('toc') or []),
        'skeleton_nodes': len(nodes),
        'skeleton_status_split': dict(node_status),
        'skeleton_kind_split': dict(node_kind),
        'coverage_nodes': coverage.get('nodes_covered'),
        'coverage_nodes_total': coverage.get('nodes_total'),
        'gaps_in_toc': len(toc.get('gaps') or []),
        'gaps_in_skeleton': len(skel.get('gaps') or []),
        'linked_runs_unresolved': len(svc.linked_unresolved),
        'unit_test_files_run': len((testing or {}).get('tests') or []) if testing else None,
    }
    limitations = list(validation.get('limitations') or [])
    limitations.append(str(counts['modern_history_without_md_on_host'])
                       + ' of ' + str(counts['modern_history_defined'])
                       + ' Modern History catalog books have no extracted book.md in any visible run'
                       ' directory on this host; they cannot be built here.')

    validation['counts'] = counts
    validation['limitations'] = limitations
    validation['acceptance_status'] = 'PENDING_M4_REVIEW'
    validation['is_accepted_toc'] = False
    validation['rebuilt_at'] = utc_now()
    testing_payload = testing or {'ok': None, 'note': 'unit tests run separately by the caller'}
    testing_payload['schema_version'] = 'step1.testing.v1'
    testing_payload['subject'] = validation.get('subject')
    testing_payload['acceptance_status'] = 'PENDING_M4_REVIEW'

    testing_payload['limitations'] = [
        'Embedded pytest fan-out covers step1/tests/test_toc_extractor.py, test_front_matter.py,'
        ' test_skeleton_builder.py, test_service.py and test_toc_handoff.py; the full step1/tests'
        ' directory run (including the rebuild lane test_linked_runs.py and the AI draft, DB'
        ' persistence, server-route and story-acceptance suites) is reported separately.',
        'Owner Accept TOC stays PENDING_M4_REVIEW by instruction.',
    ]

    state = svc.state()
    from subject_reports import write_report
    from audit_log import save_report
    from audit_log import save_report
    # write_report persists the canonical pillar and the subject-scoped audit copy.
    # The extra save_report(subject_id=None) mirrors the unscoped audit store, the
    # same surfaces persist.py updated, minus its hardcoded counts.
    write_report(ROOT, 'step1', 'validation', 'modern-history', validation)
    write_report(ROOT, 'step1', 'testing', 'modern-history', testing_payload)
    save_report(runtime, 'step1', 'validation', validation, subject_id=None)
    save_report(runtime, 'step1', 'testing', testing_payload, subject_id=None)

    # Full per-subject reports: written under dedicated names because the flat
    # runtime/step1/latest_step1_*.json files belong to subject_reports as the
    # cross-subject rollup format, and the pillar history lives in
    # runtime/step1/validation_reports/modern-history/.
    full_validation = runtime / 'step1' / 'step1_validation_report_modern-history.json'
    full_testing = runtime / 'step1' / 'step1_testing_report_modern-history.json'
    full_validation.write_text(json.dumps(validation, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    full_testing.write_text(json.dumps(testing_payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    from subject_reports import rebuild_rollup
    rebuild_rollup(ROOT, 'step1', 'validation')
    rebuild_rollup(ROOT, 'step1', 'testing')

    export_dir = runtime / 'step1' / 'export'
    mirror = {'toc.json': runtime / 'step1' / 'toc.json',
              'skeleton.json': runtime / 'step1' / 'skeleton.json',
              'coverage.md': export_dir / 'coverage.md',
              'GAPS.md': export_dir / 'GAPS.md',
              'manifest.json': export_dir / 'manifest.json',
              'review-packet-manifest.json': export_dir / 'manifest.json',
              'latest_step1_validation.json': full_validation,
              'latest_step1_testing.json': full_testing,
              'latest_step1_validation.rollup.json': runtime / 'step1' / 'latest_step1_validation.json',
              'latest_step1_testing.rollup.json': runtime / 'step1' / 'latest_step1_testing.json'}
    copied = {}
    for name, src in mirror.items():
        if src.is_file():
            shutil.copyfile(src, out_dir / name)
            copied[name] = True
        else:
            copied[name] = False
    summary = dict(built_at=utc_now(), counts=counts,
                   validation_status='PASSED' if validation.get('ok') else 'FAILED',
                   deterministic_checks_ok=bool(validation.get('ok')),
                   c1_verdicts=dict(c1_verdicts),
                   validation_checks=len(validation.get('checks') or []),
                   validation_checks_passed=sum(1 for c in (validation.get('checks') or []) if c.get('ok')),
                   testing_status=('PASSED' if testing.get('ok') else 'FAILED') if testing else 'RUN_SEPARATELY',
                   export_files=[f['name'] for f in export_packet.get('files', [])],
                   mirrored=copied,
                   toc_sha256=state.get('toc_sha256') or Step1Service._sha(runtime / 'step1' / 'toc.json'),
                   skeleton_sha256=state.get('skeleton_sha256') or Step1Service._sha(runtime / 'step1' / 'skeleton.json'),
                   acceptance_status='PENDING_M4_REVIEW', is_accepted_toc=False,
                   limitations=limitations)
    (out_dir / 'rebuild-summary.json').write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0 if validation.get('ok') else 1


if __name__ == '__main__':
    raise SystemExit(main())
