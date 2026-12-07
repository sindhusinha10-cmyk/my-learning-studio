"""Zero-dash check for every file created or edited by the Step 1 rebuild lane.

The repo checker (tools/verify_zero_dash.py) hardcodes a different file list,
so this lane-local runner applies the same U+2013/U+2014 rule to the rebuild's
sources and published artifacts. Exits non-zero when any dash is found.
"""
import sys
from pathlib import Path

REPO = Path(r'F:\Code by Akshat\mppsc')
TARGETS = [
    r'mppsc new nov/step1/service.py',
    r'mppsc new nov/step1/toc_extractor.py',
    r'mppsc new nov/step1/skeleton_builder.py',
    r'mppsc new nov/step1/tests/test_linked_runs.py',
    r'mppsc new nov/step0/linked_runs.py',
    r'mppsc new nov/step0/book_index_loader.py',
    r'work/step1-artifacts/tools/rebuild_mh_step1.py',
    r'work/step1-artifacts/tools/verify_page_markers.py',
    r'work/step1-artifacts/modern-history/toc.json',
    r'work/step1-artifacts/modern-history/skeleton.json',
    r'work/step1-artifacts/modern-history/coverage.md',
    r'work/step1-artifacts/modern-history/GAPS.md',
    r'work/step1-artifacts/modern-history/manifest.json',
    r'work/step1-artifacts/modern-history/latest_step1_validation.json',
    r'work/step1-artifacts/modern-history/latest_step1_testing.json',
    r'work/step1-artifacts/modern-history/rebuild-summary.json',
    r'work/step1-artifacts/modern-history/inline_page_marker_verification.json',
]

EM = '\u2014'
EN = '\u2013'
failures = 0
for rel in TARGETS:
    path = REPO / rel
    if not path.is_file():
        print('MISSING: ' + rel)
        failures += 1
        continue
    text = path.read_text(encoding='utf-8', errors='replace')
    em, en = text.count(EM), text.count(EN)
    status = 'PASS' if em == 0 and en == 0 else 'FAIL'
    if em or en:
        failures += 1
    print(status + ': ' + rel + ' (em=' + str(em) + ', en=' + str(en) + ')')
print()
print('RESULT: ' + ('PASS - Zero em-dashes and zero en-dashes' if failures == 0
                    else 'FAIL - ' + str(failures) + ' file(s) not clean'))
raise SystemExit(1 if failures else 0)
