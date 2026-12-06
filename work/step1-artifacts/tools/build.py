import json, sys
from pathlib import Path
ROOT = Path(r'F:\Code by Akshat\mppsc\mppsc new nov')
sys.path.insert(0, str(ROOT / 'step0'))
sys.path.insert(0, str(ROOT))
import server as s
from step1.service import Step1Service
from subject_pipeline import SubjectRegistry, subject_for_book
runtime = ROOT / 'runtime'
cat = json.loads((runtime / 'step0' / 'catalog.json').read_text(encoding='utf-8'))
roots = sorted({b['root'] for b in cat.values() if b.get('root')})
store = s.Store([Path(r) for r in roots], runtime, 1)
store.scan()
svc = Step1Service(store, root=runtime / 'step1')
inv = svc.inventory()
reg = SubjectRegistry(runtime / 'step0')
mh = [row for row in inv if subject_for_book(store.catalog.get(row['book_id'], {}), reg) == 'modern-history']
print(json.dumps({'inventory': len(inv), 'modern_history': len(mh)}))
print(json.dumps([r['book_id'] for r in mh]))
if True:
    if not mh:
        raise SystemExit('no modern history books with md and pages')
    state = svc.build(book_ids=[r['book_id'] for r in mh], include_ai=False)
    print('BUILD', json.dumps({k: state.get(k) for k in ('updated_at', 'toc_sha256', 'skeleton_sha256')}))
    toc = json.loads((runtime / 'step1' / 'toc.json').read_text(encoding='utf-8'))
    sk = json.loads((runtime / 'step1' / 'skeleton.json').read_text(encoding='utf-8'))
    print('TOC', json.dumps({'books': len(toc.get('books') or []), 'rows': len(toc.get('toc') or [])}))
    print('SKELETON', json.dumps({'nodes': len(sk.get('nodes') or []), 'acceptance_status': sk.get('acceptance_status'), 'is_accepted_toc': sk.get('is_accepted_toc')}))
    pkt = svc.export()
    print('EXPORT', json.dumps({'files': [f['name'] for f in pkt['files']], 'dir': pkt['export_dir']}))
    v = svc.validate()
    t = svc.test()
    print('VALIDATE', json.dumps({'status': v.get('status'), 'ok': v.get('ok'), 'checks': len(v.get('checks') or [])}))
    print('TEST', json.dumps({'status': t.get('status'), 'ok': t.get('ok'), 'checks': len(t.get('checks') or [])}))