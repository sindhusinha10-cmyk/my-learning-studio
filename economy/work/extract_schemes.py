#!/usr/bin/env python3
"""Extract scheme mentions from economy HTML for SCHEMES-LEDGER population."""
import os, re, sys

root = 'economy/book'
pat = re.compile(r'(Yojana|Scheme|PM [A-Z][a-z]+|Mukhyamantri|Ladli|Sambal|Bhavantar|DBT|Awas|Annapurna|KISAN|MGNREGA|PMJAY|Ujjwala|Sansad|PM-KISAN|Jan Dhan|Krishi|Sinchayee|Fasal|Bema|Jeevan|Suraksha)')

out = []
for f in sorted(os.listdir(root)):
    if not f.endswith('.html'):
        continue
    text = open(os.path.join(root, f), encoding='utf-8').read()
    found = set()
    for m in pat.finditer(text):
        start = max(0, m.start() - 40)
        end = min(len(text), m.end() + 40)
        ctx = text[start:end].replace('\n', ' ').strip()
        found.add(ctx[:100])
    if found:
        out.append('=== ' + f + ' ===')
        for c in sorted(found)[:10]:
            out.append('  ...' + c + '...')
        out.append('')

sys.stdout.reconfigure(encoding='utf-8')
print('\n'.join(out))