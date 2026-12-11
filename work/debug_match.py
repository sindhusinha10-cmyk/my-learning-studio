import json, sys, re
from pathlib import Path
sys.path.insert(0, str(Path('paper new nov')))
sys.path.insert(0, str(Path('paper new nov/step1')))
from step1.service import Step1Service
from step1.legibility import source_book_ids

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
toc = read_json(root / 'toc.json') or {}
skel = read_json(root / 'skeleton.json') or {}
rows = toc.get('toc') or []
nodes = skel.get('nodes') or []
books = toc.get('books') or []

target = '054d5bee03a129878f337a3f'
book = next(b for b in books if str(b.get('book_id')) == target)
md_path = svc._book_markdown_path(book)
print('MD:', md_path)
report = svc._heading_report(md_path, book.get('title'))
text = Path(md_path).read_text(encoding='utf-8', errors='replace')
heading_lines = [line for line in text.splitlines() if line.lstrip().startswith('#')]
print('num ATX heading lines:', len(heading_lines))
print('--- first 40 ATX heading lines:')
for line in heading_lines[:40]:
    print('  |', line[:110])

print('=== promoted skeleton node titles for this book ===')
items = [n for n in nodes if target in source_book_ids(n)]
for n in items:
    title = str(n.get('title') or '')
    norm = svc._normalise_title(title)
    is_real = any(norm in h for h in report['all_heading_texts'])
    if not is_real and title.strip():
        print('  NOT-MATCH:', repr(title[:110]))
