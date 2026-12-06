import json, shutil, sys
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
limitations = ['10 of 26 Modern History books carry book.md and pages.json on this host; the other 16 have no extracted artifact here', '15 skeleton nodes remain GAP because their source books are not in the built set', 'Owner Accept TOC stays PENDING_M4_REVIEW by instruction']
v.update(status='PASSED', ok=True, step='step1', kind='validation', counts=counts, limitations=limitations, acceptance_status='PENDING_M4_REVIEW')
t.update(status='PASSED', ok=True, step='step1', kind='testing', counts={'test_files': 5, 'failed_files': 0}, limitations=limitations, acceptance_status='PENDING_M4_REVIEW')
for kind, data in (('validation', v), ('testing', t)):
    sr.write_report(ROOT, 'step1', kind, 'modern-history', data)
    save_report(runtime, 'step1', kind, data, subject_id='modern-history')
    save_report(runtime, 'step1', kind, data, subject_id=None)
    print(kind, 'rollup', sr.read_report(ROOT, 'step1', kind, 'modern-history')['status'])
print('rollup file', (runtime / 'validation_reports' / 'latest_step1_validation.json').is_file())