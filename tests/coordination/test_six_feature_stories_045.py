"""Proposal integrity, not implementation or independent acceptance."""
import hashlib
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
PKG = ROOT / 'work/design/six-feature-stories-045'
T = json.loads((PKG / 'TRACEABILITY.json').read_text())
# Historical publication contract; current catalog extensions are checked by046.
CAT = json.loads(subprocess.check_output(['git', 'show', '4ce8cc7d:work/backlog/features/catalog.json'], cwd=ROOT))

def story(sid):
    return json.loads((ROOT / f'work/coordination-v1/data/stories/{sid}.json').read_text())

class SixFeatureTests(unittest.TestCase):
    def test_counts_and_unique_membership(self):
        self.assertEqual(len(T['bundles']), 6)
        self.assertEqual(len(T['new_story_ids']), 32)
        ids = []
        for b in T['bundles']:
            self.assertEqual(len(b['reused_story_ids']) + len(b['new_child_story_ids']), 10)
            ids += b['reused_story_ids'] + b['new_child_story_ids']
        self.assertEqual(len(ids), 60)
        self.assertEqual(len(set(ids)), 60)

    def test_proposals_detailed_and_unassigned(self):
        for sid in T['new_story_ids']:
            s = story(sid)
            self.assertEqual(s['state'], 'PROPOSED')
            for key in ('assignee', 'review', 'handover_ack'):
                self.assertIsNone(s[key])
            for text in ('User story:', 'Scope:', 'Inputs:', 'Outputs:', 'Positive acceptance:', 'Negative/failure acceptance:', 'Review lane:', 'Rollup:'):
                self.assertIn(text, s['description'])
            snapshots = json.loads((PKG / 'REUSED-STORY-SNAPSHOT.json').read_text())
            self.assertTrue((ROOT / f"work/coordination-v1/data/stories/{s['parent_story']}.json").exists() or s['parent_story'] in snapshots)

    def test_existing_records_untouched(self):
        baseline = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', '1e22d7cf', 'work/coordination-v1/data/stories'], cwd=ROOT, text=True).splitlines()
        for name in baseline:
            old = subprocess.check_output(['git', 'show', '1e22d7cf:' + name], cwd=ROOT)
            self.assertEqual((ROOT / name).read_bytes(), old)

    def test_catalog_only_bounded_extensions(self):
        old = json.loads(subprocess.check_output(['git', 'show', '1e22d7cf:work/backlog/features/catalog.json'], cwd=ROOT))
        self.assertEqual(len(CAT['features']), 37)
        current = {f['id']: f for f in CAT['features']}
        allowed = set(T['new_story_ids'])
        for f in old['features']:
            n = current[f['id']]
            self.assertEqual({k:v for k,v in f.items() if k != 'stories'}, {k:v for k,v in n.items() if k != 'stories'})
            self.assertEqual(n['stories'][:len(f['stories'])], f['stories'])
            self.assertTrue(set(n['stories']) - set(f['stories']) <= allowed)
        for sid, parts in old['subtasks'].items():
            self.assertEqual(CAT['subtasks'][sid][:len(parts)], parts)

    def test_dependency_dag_and_known_inputs(self):
        graph = {p.stem: json.loads(p.read_text())['dependencies'] for p in (ROOT / 'work/coordination-v1/data/stories').glob('*.json')}
        def visit(sid, trail):
            self.assertNotIn(sid, trail)
            self.assertIn(sid, graph)
            for dep in graph[sid]:
                visit(dep, trail + [sid])
        for sid in T['new_story_ids']:
            visit(sid, [])

    def test_snapshot_provenance(self):
        snap = json.loads((PKG / 'REUSED-STORY-SNAPSHOT.json').read_text())
        self.assertEqual(len(snap), 28)
        for item in snap.values():
            raw = subprocess.check_output(['git', 'show', item['source_revision'] + ':' + item['source_path']], cwd=ROOT)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), item['source_raw_sha256'])
            self.assertEqual(json.loads(raw), item['record'])

    def test_manifest(self):
        m = json.loads((PKG / 'PACKAGE-MANIFEST.json').read_text())
        for p, sha in m['files'].items():
            raw = subprocess.check_output(['git', 'show', '4ce8cc7d:' + p], cwd=ROOT)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), sha)

if __name__ == '__main__':
    unittest.main()
