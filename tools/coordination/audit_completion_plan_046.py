#!/usr/bin/env python3
"""Read-only planning-link audit. Does not approve/promote/claim/accept any work."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def audit(root=ROOT):
    pkg = root / 'work/design/remaining-work-046'
    trace = json.loads((pkg / 'TRACEABILITY.json').read_text())
    snap = json.loads((pkg / 'CANONICAL-STORY-SNAPSHOT.json').read_text())
    known = {sid: item['record'] for sid, item in snap['stories'].items()}
    known.update({json.loads(p.read_text())['id']: json.loads(p.read_text()) for p in (root / 'work/coordination-v1/data/stories').glob('*.json')})
    catalog = json.loads((root / 'work/backlog/features/catalog.json').read_text())
    fmap = json.loads((pkg / 'FEATURE-COMPLETION-MAP.json').read_text())
    cards = json.loads((pkg / 'TOPIC-PLANNING-CARDS.json').read_text())['cards']
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    require(len({f['id'] for f in catalog['features']}) == 37, 'Expected37unique feature IDs')
    require({f['feature_id'] for f in fmap['features']} == {f['id'] for f in catalog['features']}, 'Feature completion map does not cover catalog')
    require({c['chapter_id'] for c in trace['chapters']} == {f'H{i:02d}' for i in range(1,29)}, 'Missing/duplicate chapter scope')
    cat = {f['id']:f for f in catalog['features']}
    for f in fmap['features']:
        require(f['effective_required_story_ids'] == cat[f['feature_id']]['stories'], 'Feature map/catalog mismatch: '+f['feature_id'])
        for sid in f['effective_required_story_ids']:
            require(sid in known, 'Unknown feature story: '+sid)
    for sid in trace['new_story_ids']:
        require(sid in known, 'Missing new story: '+sid)
        if sid not in known:
            continue
        s = known[sid]
        require(s['parent_story'] in known, 'Unknown parent: '+sid)
        require(s['feature_id'] in cat and sid in cat[s['feature_id']]['stories'], 'Bad feature link: '+sid)
        for dep in s['dependencies']:
            require(dep in known, 'Unknown dependency: '+sid+' -> '+dep)
    done = set()
    def visit(sid, trail):
        if sid in trail:
            errors.append('Dependency cycle: '+' -> '.join(trail+[sid]))
            return
        if sid in done:
            return
        for dep in known.get(sid, {}).get('dependencies', []):
            if dep in known:
                visit(dep, trail+[sid])
        done.add(sid)
    for sid in trace['new_story_ids']:
        visit(sid, [])
    require(len({c['id'] for c in cards}) == len(cards), 'Duplicate conditional card IDs')
    for card in cards:
        require(card['planning_parent'] in trace['new_story_ids'], 'Unknown conditional planning parent: '+card['id'])
        require(card['canonical_story_id'] is None, 'Conditional card silently promoted: '+card['id'])
    manifest = pkg / 'PACKAGE-MANIFEST.json'
    if manifest.exists():
        for name, sha in json.loads(manifest.read_text())['files'].items():
            p = root / name
            require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == sha, 'Manifest mismatch: '+name)
    else:
        errors.append('Missing manifest')
    return dict(status='PLAN_INTEGRITY_PASS_NOT_EXECUTION_ACCEPTANCE' if not errors else 'PLAN_INTEGRITY_FAIL', errors=errors,
                counts=trace['counts'], input_revision=trace['baseline_factory'],
                execution_acceptance='NOT_EVALUATED: requires actual current canonical claims, source/blueprint, independent current-byte reviews, runtime/browser/AT/print/rights and human evidence',
                authority='NONE: read-only audit; no automatic canonical synchronization or rollup enforcement')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    a=p.parse_args()
    result=audit(a.root)
    print(json.dumps(result, indent=2))
    return 1 if result['errors'] else 0

if __name__ == '__main__':
    raise SystemExit(main())
