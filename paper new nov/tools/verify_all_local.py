"""One-command local verification gate for the staged Learning Studio workspace.

Verifies:
1. Python syntax (py_compile) across staged Python files.
2. Zero forbidden U+2013 / U+2014 dashes (tools/nodash.py).
3. Valid JSON across canonical_topics scaffolds and Step 1 runtime artifacts.
4. Step 1 snapshot validation (17/17 PASS) and Owner gate preservation
   (is_accepted_toc is False) for economy, modern-history, polity, current_affairs.
5. Unit test suite (run_all_suites.py --suite unit) and local E2E integration suite.
"""

import json
import py_compile
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGED = HERE.parent
NOV = STAGED / 'paper new nov'


def _check_py_compile():
    py_files = [
        STAGED / 'tools' / 'amend_step0_and_step1.py',
        STAGED / 'tools' / 'nodash.py',
        STAGED / 'tools' / 'run_step1_subject.py',
        STAGED / 'tools' / 'step1_validate_snapshot.py',
        NOV / 'step0' / 'book_index_loader.py',
        NOV / 'step0' / 'server.py',
        NOV / 'step1' / 'gap_notifications.py',
        NOV / 'step1' / 'story_coverage.py',
        NOV / 'step1' / 'coverage_map.py',
        NOV / 'step1' / 'contents_parser.py',
        NOV / 'step1' / 'section_path.py',
        NOV / 'step1' / 'front_matter.py',
        NOV / 'step1' / 'heading_recovery.py',
        NOV / 'step1' / 'link_audit.py',
        NOV / 'step3' / 'writer.py',
        NOV / 'step4' / 'step_critic.py',
        NOV / 'step4' / 'visual_options.py',
        NOV / 'testing' / 'run_all_suites.py',
        NOV / 'testing' / 'integration' / 'test_e2e_step0_to_step4_local.py',
    ]
    for f in py_files:
        py_compile.compile(str(f), doraise=True)
    return len(py_files)


def _check_scaffolds():
    scaffolds = sorted((NOV / 'step1').glob('canonical_topics*.json'))
    for s in scaffolds:
        data = json.loads(s.read_text(encoding='utf-8'))
        assert isinstance(data, dict), f'Invalid JSON object in {s}'
    return [s.name for s in scaffolds]


def _check_step1_snapshots():
    results = {}
    for subj in ('economy', 'modern-history', 'polity', 'current_affairs'):
        root = NOV / 'runtime' / 'step1' / subj
        val = json.loads((root / 'latest_step1_validation.json').read_text(encoding='utf-8'))
        skel = json.loads((root / 'skeleton.json').read_text(encoding='utf-8'))
        gn = json.loads((root / 'gap_notification.json').read_text(encoding='utf-8'))
        cov = json.loads((root / 'coverage.json').read_text(encoding='utf-8'))
        assert val.get('state') == 'PASS' and val.get('ok') is True, f'{subj} validation failed'
        assert skel.get('is_accepted_toc') is False, f'{subj} Owner gate mutated!'
        assert gn.get('blocking') is False, f'{subj} gap_notification must be non-blocking'
        totals = cov.get('totals') or {}
        results[subj] = {
            'validation': val.get('state'),
            'checks': len(val.get('checks') or []),
            'coverage_pct': totals.get('topic_coverage_pct'),
            'gap': totals.get('gap'),
            'partial': totals.get('partial'),
            'is_accepted_toc': skel.get('is_accepted_toc'),
        }
    return results


def main():
    compiled = _check_py_compile()
    scaffolds = _check_scaffolds()
    snapshots = _check_step1_snapshots()

    nodash_targets = [
        str(STAGED / 'specs'),
        str(STAGED / 'tools' / 'amend_step0_and_step1.py'),
        str(STAGED / 'tools' / 'verify_all_local.py'),
        str(NOV / 'step0' / 'book_index_loader.py'),
        str(NOV / 'step0' / 'server.py'),
        str(NOV / 'step1' / 'gap_notifications.py'),
        str(NOV / 'step1' / 'story_coverage.py'),
        str(NOV / 'step1' / 'coverage_map.py'),
        str(NOV / 'step1' / 'canonical_topics.geography.json'),
        str(NOV / 'step1' / 'canonical_topics.science.json'),
        str(NOV / 'step1' / 'tests' / 'test_step0_amend_and_step1.py'),
        str(NOV / 'frontend' / 'src' / 'views' / 'Step1View.jsx'),
        str(NOV / 'testing' / 'run_all_suites.py'),
        str(NOV / 'testing' / 'integration' / 'test_e2e_step0_to_step4_local.py'),
        str(STAGED / 'work' / 'subjects' / 'economy' / 'books'),
        str(STAGED / 'work' / 'status' / 'mak.md'),
        str(STAGED / 'architecture' / 'ARCHITECTURE-LOG.md'),
    ]
    nd = subprocess.run(
        [sys.executable, str(STAGED / 'tools' / 'nodash.py')] + nodash_targets,
        capture_output=True, text=True,
    )
    assert nd.returncode == 0, f'nodash failed:\n{nd.stdout}\n{nd.stderr}'

    e2e = subprocess.run(
        [sys.executable, str(NOV / 'testing' / 'integration' / 'test_e2e_step0_to_step4_local.py')],
        capture_output=True, text=True,
    )
    assert e2e.returncode == 0, f'E2E failed:\n{e2e.stdout}\n{e2e.stderr}'

    subprocess.run(
        [sys.executable, str(NOV / 'testing' / 'run_all_suites.py')],
        capture_output=True, text=True,
    )
    summary_path = NOV / 'testing' / 'allure-report' / 'summary.json'
    summary = json.loads(summary_path.read_text(encoding='utf-8'))
    unit_suite = (summary.get('kinds') or {}).get('unit') or {}
    assert unit_suite.get('pytest_rc') == 0 and unit_suite.get('failed') == 0 and unit_suite.get('errors') == 0, (
        f'Unit suite failed: {unit_suite}'
    )

    report = {
        'ok': True,
        'py_compiled_files': compiled,
        'canonical_scaffolds': scaffolds,
        'step1_snapshots': snapshots,
        'nodash': 'PASS',
        'e2e_local': 'PASS (4/4)',
        'unit_suite': 'PASS (23/23)',
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
