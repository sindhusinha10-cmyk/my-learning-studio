@echo off
cd /d "C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\step0"
.venv\Scripts\python.exe -c "
import json
with open(r'C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity\skeleton.json', 'r', encoding='utf-8') as f:
    skel = json.load(f)
print('Type:', type(skel).__name__)
if isinstance(skel, dict):
    print('Keys:', list(skel.keys()))
    nodes = skel.get('nodes', [])
    print('Nodes count:', len(nodes))
    # Check for duplicate titles
    from collections import Counter
    titles = [n.get('title', '') for n in nodes]
    title_counts = Counter(titles)
    dupes = {t: c for t, c in title_counts.items() if c > 1}
    print('Unique titles:', len(title_counts))
    print('Duplicate titles:', len(dupes))
    if dupes:
        print('Top 10 duplicates:')
        for t, c in sorted(dupes.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f'  \"{t[:50]}\" x{c}')
    print('Status distribution:')
    from collections import Counter as C2
    status_counts = C2(n.get('status', 'unknown') for n in nodes)
    for s, c in status_counts.most_common():
        print(f'  {s}: {c}')