#!/usr/bin/env python3
"""Preview/import existing bucket as non-claimable proposals. Never overwrite records."""
import argparse
import hashlib
import re
from pathlib import Path
import coordination as c

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--bucket', default='work/backlog/USER-STORIES-BUCKET.md')
p.add_argument('--root', default='work/coordination-v1/data')
p.add_argument('--apply', action='store_true')
p.add_argument('--expected-sha256')
a = p.parse_args()
b = Path(a.bucket).read_bytes()
digest = hashlib.sha256(b).hexdigest()
cards = re.findall(r'^### (US-\d+): ([^\n]+)\n(.*?)(?=^### |^## Claim|\Z)', b.decode(), re.M | re.S)
if not cards: raise SystemExit('No cards found')
print('Bucket SHA256:', digest)
print('Import plan: ' + ', '.join(x[0] for x in cards))
print('All imported as PROPOSED, preserving original state and assignment in description. No execution authorized by import.')
if a.apply:
    if a.expected_sha256 != digest: raise SystemExit('Expected exact source hash required')
    root = Path(a.root).resolve()
    with c.locked(root):
        if not (root / 'config.json').exists(): raise SystemExit('Run init first')
        if any((root / 'stories' / (sid + '.json')).exists() for sid, _, _ in cards):
            raise SystemExit('Existing story found; no files replaced')
        for sid, title, body in cards:
            c.save(root / 'stories' / (sid + '.json'), dict(id=sid, title=title, requester='researcher2', description=body, source_sha256=digest, state='PROPOSED', assignee=None, dependencies=[], comments=[], review=None, handover_ack=None))
        c.event(root, 'researcher2', 'BUCKET_IMPORTED_FOR_TRIAGE', dict(source_sha256=digest, stories=[x[0] for x in cards]))
