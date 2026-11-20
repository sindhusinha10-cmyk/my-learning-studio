"""Proposal integrity only, NOT source, curriculum, worker or release acceptance."""
from pathlib import Path
import json
import subprocess
import unittest
ROOT=Path(__file__).resolve().parents[2]
PKG=ROOT/'work/design/completion-backlog-042'
T=json.loads((PKG/'TRACEABILITY.json').read_text())
CAT=json.loads((ROOT/'work/backlog/features/catalog.json').read_text())
CON=json.loads((PKG/'FEATURE-COMPLETION-CONTRACTS.json').read_text())['features']
def proposal(sid):return json.loads((ROOT/f'work/coordination-v1/data/stories/{sid}.json').read_text())
class CompletionTests(unittest.TestCase):
    def test_feature_counts_unique(self):
        ids=[f['id']for f in CAT['features']];self.assertEqual(len(ids),37);self.assertEqual(len(ids),len(set(ids)));self.assertEqual(set(CON),set(ids))
    def test_existing_catalog_metadata_members_preserved(self):
        baseline=json.loads(subprocess.check_output(['git','show',T['baseline_factory']+':work/backlog/features/catalog.json'],cwd=ROOT));current={f['id']:f for f in CAT['features']}
        for f in baseline['features']:
            now=current[f['id']];self.assertEqual({k:v for k,v in f.items()if k!='stories'},{k:v for k,v in now.items()if k!='stories'});self.assertEqual(now['stories'][:len(f['stories'])],f['stories'])
        remaining=ROOT/'work/design/remaining-work-046/TRACEABILITY.json'
        allowed=set(json.loads(remaining.read_text())['new_story_ids']) if remaining.exists() else set()
        for sid,parts in baseline['subtasks'].items():
            self.assertEqual(CAT['subtasks'][sid][:len(parts)],parts)
            self.assertTrue(set(CAT['subtasks'][sid][len(parts):])<=allowed)
    def test_new_stories_proposed_not_assigned(self):
        self.assertEqual(len(T['new_story_ids']),44)
        for sid in T['new_story_ids']:
            s=proposal(sid);self.assertEqual(s['state'],'PROPOSED');self.assertIsNone(s['assignee']);self.assertIsNone(s['review']);self.assertIsNone(s['handover_ack'])
    def test_each_new_story_one_feature(self):
        ids=[sid for f in CAT['features']for sid in f['stories']]
        for sid in T['new_story_ids']:self.assertEqual(ids.count(sid),1)
    def test_all_deps_exist_and_no_cycles(self):
        base=subprocess.check_output(['git','ls-tree','-r','--name-only',T['baseline_factory'],'work/coordination-v1/data/stories'],cwd=ROOT,text=True).splitlines();known={Path(p).stem for p in base}|set(T['new_story_ids']);graph={s:proposal(s)['dependencies']for s in T['new_story_ids']}
        for deps in graph.values():self.assertTrue(set(deps)<=known)
        def visit(s,trail):
            self.assertNotIn(s,trail)
            for dep in graph.get(s,[]):visit(dep,trail+[s])
        for s in graph:visit(s,[])
    def test_all_28_chapter_exits_and_h16_reuse(self):
        chapters=[f for f in CON.values()if 'chapter_id'in f];self.assertEqual({c['chapter_id']for c in chapters},{f'H{i:02d}'for i in range(1,29)});self.assertEqual(len(T['chapter_completion_stories']),28);self.assertEqual(CON['F-H16-CONTINUATION']['completion_story'],'R2-022-H16-EXACT-RETEST');self.assertFalse((ROOT/'work/coordination-v1/data/stories/R2-042-H16-COMPLETE.json').exists())
    def test_final_gate_depends_all_chapters(self):
        s=proposal(T['human_release_story']);self.assertTrue(set(T['chapter_completion_stories'])<=set(s['dependencies']));self.assertIn('R2-042-BROWSER-AT',s['dependencies']);self.assertIn('R2-042-PRINT-EXPORT',s['dependencies']);self.assertIn('R2-042-RIGHTS-REVIEW',s['dependencies'])
    def test_not_fixed_topic_task_quota(self):
        self.assertTrue(T['no_claim_or_ready_promotion']);self.assertEqual(T['source_topic_decomposition'],'OPEN_UNTIL_ACTUAL_FINDINGS')
        for f in CON.values():
            if 'chapter_id'in f:self.assertFalse(f['new_authoring_permission']);self.assertIn('Actual',f['topic_decomposition'])
    def test_projected_counts_not_current(self):self.assertEqual(T['counts']['existing_factory_stories'],64);self.assertEqual(T['counts']['projected_pool_after_integration'],108)
    def test_claim_guard_and_circular_source_items(self):
        self.assertIn('READY+assignee',proposal('R2-042-CLAIM-CONTRACT')['description']);self.assertIn('SUPPORTED_REPO',proposal('R2-042-CLAIM-COVERAGE')['description']);self.assertIn('coaching',proposal('R2-042-OFFICIAL-SYLLABUS')['description'])
if __name__=='__main__':unittest.main()
