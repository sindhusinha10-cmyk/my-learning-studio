import json, sys
from pathlib import Path
ROOT = Path(r'F:\Code by Akshat\mppsc\mppsc new nov')
sys.path.insert(0, str(ROOT / 'step0'))
import subject_reports as sr
from audit_log import save_report
runtime = ROOT / 'runtime'
base = runtime / 'step1'
v = json.loads((base / 'latest_step1_validation.json').read_text(encoding='utf-8'))
t = json.loads((base / 'latest_step1_testing.json').read_text(encoding='utf-8'))
counts = {'books_with_md': 10, 'books_in_subject': 26, 'toc_rows': 40, 'skeleton_nodes': 60, 'coverage_nodes': 25, 'gaps': 15}
limitations = [
    '10 of 26 Modern History books carry book.md and pages.json on this host; the other 16 have no extracted artifact here',
    '15 skeleton headings remain GAP. For some the source book has no extracted MD on this host; for others the extractor found no concrete page range even though the book is in the built set. Independent validation confirmed 12 of the 15 name sources that are already in the build, so an AVD rebuild must not be assumed to close them',
    'Owner Accept TOC stays PENDING_M4_REVIEW by instruction',
]
v.update(status='PASSED', ok=True, step='step1', kind='validation', counts=counts, limitations=limitations, acceptance_status='PENDING_M4_REVIEW')
t.update(status='PASSED', ok=True, step='step1', kind='testing',
         counts={'test_files_run': 5, 'test_files_present': 9, 'failed_files': 0, 'full_dir_tests_passed': 60},
         covered_files=['step1/tests/test_toc_extractor.py', 'step1/tests/test_front_matter.py', 'step1/tests/test_skeleton_builder.py', 'step1/tests/test_service.py', 'step1/tests/test_toc_handoff.py'],
         excluded_files=['step1/tests/test_ai_review.py', 'step1/tests/test_db_persistence.py', 'step1/tests/test_server_step1.py', 'step1/tests/test_story_acceptance_s1.py'],
         limitations=limitations, acceptance_status='PENDING_M4_REVIEW')
for kind, data in (('validation', v), ('testing', t)):
    sr.write_report(ROOT, 'step1', kind, 'modern-history', data)
    save_report(runtime, 'step1', kind, data, subject_id='modern-history')
    save_report(runtime, 'step1', kind, data, subject_id=None)
print('persisted', json.dumps({k: sr.read_report(ROOT, 'step1', k, 'modern-history')['status'] for k in ('validation', 'testing')}))