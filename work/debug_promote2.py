import json, sys, re
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path('paper new nov')))
sys.path.insert(0, str(Path('paper new nov/step1')))
from step1.service import Step1Service, PAGE_HEADING_ORIGINS, PRINTED_HEADING_SOURCES

class EmptyStore:
    jobs = {}
    catalog = {}

def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None

subj = sys.argv[1] if len(sys.argv) > 1 else 'polity'
root = Path('paper new nov/runtime/step1') / subj
svc = Step1Service(EmptyStore(), root=root)
toc = read_json(root / 'toc.json') or {}
skel = read_json(root / 'skeleton.json') or {}
rows = toc.get('toc') or []
nodes = skel.get('nodes') or []
books = toc.get('books') or []

promoted = []
for book in books:
    book_id = str(book.get('book_id'))
    md_path = svc._book_markdown_path(book)
    report = svc._heading_report(md_path, book.get('title'))
    if report is None:
        continue
    if not report['heading_lines'] or report['content']:
        continue
    items = [r for r in rows if book_id in (r.get('book_id') or '') or book_id in [s.get('book_id') for s in (r.get('sources') or [])]]
    items += [n for n in nodes if book_id in (n.get('book_id') or '') or book_id in [s.get('book_id') for s in (n.get('sources') or [])]]
    page_fallback = str(book.get('toc_origin') or '').strip().casefold() in PAGE_HEADING_ORIGINS
    atexts = report['all_heading_texts']
    for item in items:
        title = str(item.get('title') or '')
        if not title.strip():
            continue
        norm = svc._normalise_title(title)
        if not norm:
            continue
        is_real = any(norm in h for h in atexts)
        if is_real:
            continue
        src = str(item.get('source') or item.get('kind') or '')
        kind = str(item.get('kind') or '')
        other = (src in PRINTED_HEADING_SOURCES) or (page_fallback and src == 'page_heading') or (kind.upper() == 'CANONICAL_TOPIC') or (src == 'derived_topic')
        if not other:
            promoted.append((str(book.get('toc_origin')), src, kind, title))

print('PROMOTED count:', len(promoted))
print('sources:', Counter(p[1] for p in promoted))
for p in promoted[:80]:
    print(' [%s|%s|%s] %s' % (p[0], p[1], p[2], p[3][:120]))
