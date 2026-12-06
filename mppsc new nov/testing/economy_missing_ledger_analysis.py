"""List Economy book_ids whose jobs have no pages.json in any run_dir (Step 0 evidence).

Read-only analysis: loads runtime/step0/catalog.json and jobs.json, classifies
books to subject 'economy' via subject_pipeline.subject_for_book with a
SubjectRegistry rooted at runtime/step0.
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

if isinstance(catalog, dict) and 'books' not in catalog:
    # catalog.json is a dict keyed by book_id
    books = list(catalog.values())
else:
    books = catalog.get('books') if isinstance(catalog, dict) else catalog
    if isinstance(books, dict):
        books = list(books.values())

registry = SubjectRegistry(RUNTIME)

# Map book_id -> list of job records (jobs.json may be dict keyed by job id or list)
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

economy = []
for b in books:
    try:
        subj = subject_for_book(b, registry)
    except Exception as exc:  # record but do not guess
        print('SUBJECT_ERROR', b.get('id'), exc)
        continue
    if subj == 'economy':
        economy.append(b)

print('ECONOMY_BOOKS', len(economy))

missing = []
for b in economy:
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
    # also check run dirs referenced by latest job state? jobs already carry run_dir.
    if not has_pages:
        missing.append((bid, b.get('title'), len(jbs), rundirs))

print('MISSING_PAGES_JSON', len(missing))
out = []
for bid, title, njobs, rundirs in missing:
    print(f'- {bid} | {title} | jobs={njobs}')
    out.append({'book_id': bid, 'title': title, 'n_jobs': njobs, 'run_dirs': rundirs})

result_path = HERE / 'economy_missing_pages_ledger.json'
result_path.write_text(json.dumps({'missing': out}, indent=2, ensure_ascii=False), encoding='utf-8')
print('WROTE', result_path)