"""List Polity book_ids whose jobs have no pages.json in any run_dir (Step 0 evidence).

Read-only analysis: loads runtime/step0/catalog.json and jobs.json, classifies
books to subject via subject_pipeline.subject_for_book with a SubjectRegistry
rooted at runtime/step0, keeps subject 'polity', then writes the ids with no
pages.json ledger to testing/polity_missing_ids.json plus a detail ledger.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP0 = HERE.parent / 'step0'
sys.path.insert(0, str(STEP0))

from subject_pipeline import SubjectRegistry, subject_for_book  # noqa: E402

RUNTIME = STEP0.parent / 'runtime' / 'step0'

catalog = json.loads((RUNTIME / 'catalog.json').read_text(encoding='utf-8'))
jobs = json.loads((RUNTIME / 'jobs.json').read_text(encoding='utf-8'))

books = list(catalog.values()) if isinstance(catalog, dict) else catalog

registry = SubjectRegistry(RUNTIME)

if isinstance(jobs, dict):
    job_list = list(jobs.values()) if all(isinstance(v, dict) for v in jobs.values()) else []
    if not job_list and 'jobs' in jobs:
        job_list = jobs['jobs']
else:
    job_list = jobs

by_book = {}
for j in job_list:
    if isinstance(j, dict) and j.get('book_id'):
        by_book.setdefault(j['book_id'], []).append(j)

polity = []
for b in books:
    try:
        subj = subject_for_book(b, registry)
    except Exception as exc:
        print('SUBJECT_ERROR', b.get('id'), exc)
        continue
    if subj == 'polity':
        polity.append(b)

print('POLITY_BOOKS', len(polity))

missing = []
have = []
for b in polity:
    bid = b.get('id')
    jbs = by_book.get(bid, [])
    has_pages = False
    rundirs = []
    for j in jbs:
        rd = j.get('run_dir')
        if rd:
            rundirs.append(rd)
            if (Path(rd) / 'pages.json').is_file():
                has_pages = True
    if has_pages:
        have.append(bid)
    else:
        missing.append({'book_id': bid, 'title': b.get('title'),
                        'n_jobs': len(jbs), 'run_dirs': rundirs})

print('WITH_PAGES_JSON', len(have))
print('MISSING_PAGES_JSON', len(missing))
for m in missing:
    print('-', m['book_id'], '|', m['title'], '| jobs=', m['n_jobs'])

(HERE / 'polity_missing_pages_ledger.json').write_text(
    json.dumps({'polity_total': len(polity), 'with_pages_json': len(have),
                'missing': missing}, indent=2, ensure_ascii=False), encoding='utf-8')
(HERE / 'polity_missing_ids.json').write_text(
    json.dumps([m['book_id'] for m in missing]), encoding='utf-8')
print('WROTE polity_missing_ids.json and polity_missing_pages_ledger.json')