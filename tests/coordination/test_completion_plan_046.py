"""Remaining-work planning integrity only; no source/runtime/release acceptance."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import shutil
import unittest

ROOT=Path(__file__).resolve().parents[2]
PKG=ROOT/'work/design/remaining-work-046'
T=json.loads((PKG/'TRACEABILITY.json').read_text())
CAT=json.loads((ROOT/'work/backlog/features/catalog.json').read_text())
SPEC=importlib.util.spec_from_file_location('audit046', ROOT/'tools/coordination/audit_completion_plan_046.py')
MOD=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

class CompletionPlanTests(unittest.TestCase):
    def test_link_audit(self):
        self.assertEqual(MOD.audit()['errors'], [])

    def test_all_feature_chapter_coverage(self):
        self.assertEqual(T['counts'], {'features':37,'chapters':28,'new_proposals':70,'conditional_heading_cards':252})
        self.assertEqual(len(set(T['new_story_ids'])),70)
        self.assertEqual({c['chapter_id'] for c in T['chapters']},{f'H{i:02d}' for i in range(1,29)})
        for c in T['chapters']:
            self.assertTrue((PKG/'chapters'/f"{c['chapter_id']}.md").is_file())

    def test_old_story_bytes_preserved(self):
        paths=subprocess.check_output(['git','ls-tree','-r','--name-only','cc93b019','work/coordination-v1/data/stories'],cwd=ROOT,text=True).splitlines()
        for name in paths:
            self.assertEqual((ROOT/name).read_bytes(),subprocess.check_output(['git','show','cc93b019:'+name],cwd=ROOT))

    def test_catalog_only_appends_declared_deltas(self):
        old=json.loads(subprocess.check_output(['git','show','cc93b019:work/backlog/features/catalog.json'],cwd=ROOT))
        now={f['id']:f for f in CAT['features']}
        self.assertEqual(set(now),{f['id'] for f in old['features']})
        for f in old['features']:
            n=now[f['id']]
            self.assertEqual({k:v for k,v in f.items() if k!='stories'},{k:v for k,v in n.items() if k!='stories'})
            self.assertEqual(n['stories'][:len(f['stories'])],f['stories'])
            self.assertTrue(set(n['stories'])-set(f['stories'])<=set(T['new_story_ids']))
        for sid,parts in old['subtasks'].items():
            self.assertEqual(CAT['subtasks'][sid][:len(parts)],parts)

    def test_new_records_proposed_detailed_unassigned(self):
        for sid in T['new_story_ids']:
            s=json.loads((ROOT/f'work/coordination-v1/data/stories/{sid}.json').read_text())
            self.assertEqual(s['state'],'PROPOSED')
            for k in ('assignee','review','handover_ack'):
                self.assertIsNone(s[k])
            d=T['story_details'][sid]
            for k in ('positive_acceptance','negative_acceptance','required_outputs','entry_criteria','definition_of_done'):
                self.assertGreaterEqual(len(d[k]),2)
            self.assertIn('different',d['reviewer_lane'])
            self.assertIn('Parent links are not executable',s['description'])

    def test_topic_cards_cover_actual_frozen_occurrences(self):
        cards=json.loads((PKG/'TOPIC-PLANNING-CARDS.json').read_text())['cards']
        reg=json.loads((PKG/'INPUT-REGISTER.json').read_text())
        def norm(s): return s.replace('\u2013','-').replace('\u2014','-')
        expected=[(c['chapter_id'],norm(t['raw_heading']),t['occurrence'],c['manuscript_sha256']) for c in reg['chapters'] for t in c['topics']]
        self.assertEqual(expected,[(c['chapter_id'],c['heading'],c['occurrence'],c['input_sha256']) for c in cards])
        for c in cards:
            self.assertIsNone(c['canonical_story_id'])
            self.assertEqual(len(c['positive_acceptance']),5)
            self.assertEqual(len(c['negative_acceptance']),3)
            self.assertFalse((ROOT/f"work/coordination-v1/data/stories/{c['id']}.json").exists())

    def test_frozen_inputs_recomputed(self):
        reg=json.loads((PKG/'INPUT-REGISTER.json').read_text())
        for c in reg['chapters']:
            raw=subprocess.check_output(['git','show',reg['input_revision']+':'+c['path']],cwd=ROOT)
            self.assertEqual(hashlib.sha256(raw).hexdigest(),c['manuscript_sha256'])

    def test_independent_exits_use_gap_prerequisite_not_parent_cycle(self):
        for c in T['chapters']:
            d=T['story_details'][c['independent_exit_story']]
            self.assertEqual(d['dependencies'],[c['new_gap_story']])
            self.assertNotIn(c['existing_exit_story'],T['story_details'][c['new_gap_story']]['dependencies'])
        h16=next(c for c in T['chapters'] if c['chapter_id']=='H16')
        self.assertEqual(h16['existing_exit_story'],'R2-022-H16-EXACT-RETEST')

    def test_authored_docs_no_long_dashes(self):
        paths=list(PKG.rglob('*.md'))+list((ROOT/'work/coordination-v1/data/stories').glob('R2-046-*.json'))
        for p in paths:
            self.assertNotIn('\u2013',p.read_text())
            self.assertNotIn('\u2014',p.read_text())

    def test_negative_broken_feature_link_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            for rel in ('work/design/remaining-work-046','work/coordination-v1/data/stories','work/backlog/features'):
                shutil.copytree(ROOT/rel,root/rel)
            p=root/'work/design/remaining-work-046/FEATURE-COMPLETION-MAP.json'
            v=json.loads(p.read_text());v['features'][0]['effective_required_story_ids'].append('NO-SUCH-STORY');p.write_text(json.dumps(v))
            self.assertTrue(any('Unknown feature story' in e for e in MOD.audit(root)['errors']))

    def test_negative_dependency_cycle_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            for rel in ('work/design/remaining-work-046','work/coordination-v1/data/stories','work/backlog/features'):
                shutil.copytree(ROOT/rel,root/rel)
            sid=T['new_story_ids'][0];p=root/f'work/coordination-v1/data/stories/{sid}.json'
            s=json.loads(p.read_text());s['dependencies']=[sid];p.write_text(json.dumps(s))
            self.assertTrue(any('Dependency cycle' in e for e in MOD.audit(root)['errors']))

    def test_not_claiming_actual_acceptance(self):
        r=MOD.audit()
        self.assertIn('NOT_EVALUATED',r['execution_acceptance'])
        self.assertIn('NONE',r['authority'])
        self.assertEqual(T['status'],'PROPOSED_NOT_EXECUTED_OR_CANONICALLY_SYNCHRONIZED')

if __name__=='__main__':
    unittest.main()
