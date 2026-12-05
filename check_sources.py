import json
from pathlib import Path

inspection_path = Path('work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json')
if inspection_path.exists():
    data = json.loads(inspection_path.read_text(encoding='utf-8', errors='replace'))
    sources = data.get('sources', [])
    print(f'Sources: {len(sources)}')
    for s in sources[:10]:
        print(f'  {s.get("filename")}: {s.get("readability")} - {s.get("pages")} pages')
else:
    print('Source inspection file not found')
    ev_dir = Path('work/factory/evidence')
    if ev_dir.exists():
        for f in ev_dir.iterdir():
            print(f'  {f.name}')
