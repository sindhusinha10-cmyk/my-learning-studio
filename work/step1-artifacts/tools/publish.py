import hashlib, json, shutil
from pathlib import Path
ROOT = Path(r'F:\Code by Akshat\mppsc\mppsc new nov')
runtime = ROOT / 'runtime'
dest = ROOT.parent / 'work' / 'step1-artifacts' / 'modern-history'
dest.mkdir(parents=True, exist_ok=True)
mapping = [
    (runtime / 'step1' / 'toc.json', 'toc.json'),
    (runtime / 'step1' / 'skeleton.json', 'skeleton.json'),
    (runtime / 'step1' / 'validation_reports' / 'modern-history' / 'latest_step1_validation.json', 'latest_step1_validation.json'),
    (runtime / 'step1' / 'validation_reports' / 'modern-history' / 'latest_step1_testing.json', 'latest_step1_testing.json'),
    (runtime / 'step1' / 'latest_step1_validation.json', 'latest_step1_validation.rollup.json'),
    (runtime / 'step1' / 'latest_step1_testing.json', 'latest_step1_testing.rollup.json'),
    (runtime / 'step1' / 'export' / 'manifest.json', 'review-packet-manifest.json'),
    (runtime / 'step1' / 'export' / 'coverage.md', 'coverage.md'),
    (runtime / 'step1' / 'export' / 'GAPS.md', 'GAPS.md'),
]
rows = []
for src, name in mapping:
    shutil.copyfile(src, dest / name)
    rows.append((name, hashlib.sha256((dest / name).read_bytes()).hexdigest(), (dest / name).stat().st_size))
toc = json.loads((dest / 'toc.json').read_text(encoding='utf-8'))
books = [b for b in toc.get('books') or [] if isinstance(b, dict)]
lines = [
    '# Step 1 artifacts: Modern History (deterministic, no AI)',
    '',
    'Status: PENDING_M4_REVIEW. The Owner Accept TOC gate was not touched and no acceptance was recorded.',
    '',
    'Built on 2026-12-06 from the Step 0 extraction runs present on this host. Only 10 of the 26 Modern History books carry book.md and pages.json here, so the TOC covers those 10 and 15 headings stay GAP.',
    '',
    'The GAP causes differ. Some headings name books with no extracted MD on this host (for example Themes in Indian History Part 3, Class 8th NCERT, Spectrum by Rajiv Ahir). Others name books that are already in the build but the extractor found no concrete page range for them (for example 14.TheRevoltof1857, 12.NewspapersandJournals, 13.reformers, Spectrum_Short_Notes, and the Hindi headings from MP CURRENT AFFAIRS 2023). Independent validation found 12 of the 15 GAP headings name sources already in the set, so an AVD rebuild must not be assumed to close them.',
    '',
    '## Provenance',
    '',
    '- Books included: ' + str(len(books)),
    '- TOC rows: ' + str(len(toc.get('toc') or [])),
    '- Skeleton nodes: 60 (25 covered, 15 GAP, 20 other)',
    '- Export packet files: manifest.json, skeleton.json, coverage.md, GAPS.md',
    '- Deterministic validation: 7 checks, all passed',
    '- Deterministic testing: 5 step1 test files, all passed',
    '',
    '## Books',
    '',
]
for b in books:
    lines.append('- ' + str(b.get('book_id')) + ' : ' + str(b.get('title'))[:90])
lines += ['', '## Files and SHA-256', '', '| File | SHA-256 | Bytes |', '| :--- | :--- | :--- |']
for name, digest, size in rows:
    lines.append('| ' + name + ' | ' + digest + ' | ' + str(size) + ' |')
lines += ['', '## Reproduce', '', 'From the repository root on a host that holds the Step 0 runs:', '', '```', 'python mppsc new nov/runtime/testing/_step1_build.py', 'python mppsc new nov/runtime/testing/_step1_persist.py', '```', '', 'The scripts call step1/service.py build, export, validate and test with include_ai=False.']
(dest / 'README.md').write_text(chr(10).join(lines) + chr(10), encoding='utf-8')
print('files', len(rows))
for name, digest, size in rows:
    print(name, size, digest[:16])