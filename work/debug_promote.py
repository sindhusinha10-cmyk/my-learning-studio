import json, sys, re
from pathlib import Path

sys.path.insert(0, str(Path('paper new nov')))
sys.path.insert(0, str(Path('paper new nov/step1')))
from step1.service import Step1Service

class EmptyStore:
    jobs = {}
    catalog = {}

def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None

subj = 'polity'
root = Path('paper new nov/runtime/step1') / subj
svc = Step1Service(EmptyStore(), root=root)
report = svc.validate()
nodes = (read_json(root / 'skeleton.json') or {}).get('nodes') or []
toc = read_json(root / 'toc.json') or {}
rows = toc.get('toc') or []
books = toc.get('books') or []

# Replicate promoted logic per book
from step1.service import PAGE_HEADING_ORIGINS, PRINTED_HEADING_SOURCES
promoted = []
for book in books:
    book_id = str(book.get('book_id'))
    md_path = svc._book_markdown_path(book) if hasattr(svc, '_book_markdown_path') else None
    # use report detail? instead recompute heading texts
    items = ([r for r in rows if book_id in (r.get('book_id') or '') or book_id in [s.get('book_id') for s in (r.get('sources') or [])] ]
             + [n for n in nodes if book_id in (n.get('book_id') or '') or book_id in [s.get('book_id') for s in (n.get('sources') or [])]])
    page_fallback = str(book.get('toc_origin') or '').strip().casefold() in PAGE_HEADING_ORIGINS
    # need all_heading_texts; skip, just collect candidates lacking provenance
    for item in items:
        title = str(item.get('title') or '')
        if not title.strip():
            continue
        src = str(item.get('source') or item.get('kind') or '')
        kind = str(item.get('kind') or '')
        other = (src in PRINTED_HEADING_SOURCES) or (page_fallback and src=='page_heading') or (kind.upper()=='CANONICAL_TOPIC') or (src=='derived_topic')
        if not other:
            promoted.append((book_id, str(book.get('title')), str(book.get('toc_origin')), src, title))

print('TOTAL candidate-promoted (lacking other provenance):', len(promoted))
from collections import Counter
print('sources:', Counter(p[3] for p in promoted))
for p in promoted[:60]:
    print(' ', p[2], '|', p[3], '|', p[4][:110])
