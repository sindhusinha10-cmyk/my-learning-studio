import json
from pathlib import Path
import subprocess
import unittest
ROOT=Path(__file__).resolve().parents[2]
TRACE=json.loads((ROOT/'work/design/modern-history-034/TRACEABILITY.json').read_text())
CAT=json.loads((ROOT/'work/backlog/features/catalog.json').read_text())
class TraceabilityTests(unittest.TestCase):
    def test_requirements_all_mapped(self):
        self.assertEqual({r['id']for r in TRACE['requirements']},{f'REQ{i:02d}'for i in range(1,15)})
        self.assertTrue(all(r['stories']and r['status']=='MAPPED_NOT_ACCEPTED'for r in TRACE['requirements']))
    def test_chapters_all_present(self):
        self.assertEqual({c['chapter_id']for c in TRACE['chapters']},{f'H{i:02d}'for i in range(1,29)})
        ids={f['id']for f in CAT['features']};self.assertTrue(all(c['catalog_feature_id']in ids for c in TRACE['chapters']))
    def test_new_stories_proposed_unassigned_at_publication(self):
        self.assertEqual(len(TRACE['new_proposed_stories']),33);self.assertEqual(len(TRACE['new_crosscut_stories']),8);self.assertEqual(len(TRACE['new_chapter_baseline_stories']),25)
        for sid in TRACE['new_proposed_stories']:
            s=json.loads(subprocess.check_output(['git','show',f'e435ec72:work/coordination-v1/data/stories/{sid}.json'],cwd=ROOT));self.assertEqual(s['state'],'PROPOSED');self.assertIsNone(s['assignee']);self.assertIsNone(s['review'])
    def test_no_orphan_new_story(self):
        linked={s for f in CAT['features']for s in f['stories']};self.assertTrue(set(TRACE['new_proposed_stories'])<=linked)
    def test_existing_catalog_preserved(self):
        old=json.loads(subprocess.check_output(['git','show',TRACE['baseline_factory']+':work/backlog/features/catalog.json'],cwd=ROOT));new={f['id']:f for f in CAT['features']}
        extensions=ROOT/'work/design/modern-history-034/TRACEABILITY-038.json'
        allowed={json.loads(extensions.read_text())['story']} if extensions.exists() else set()
        completion=ROOT/'work/design/completion-backlog-042/TRACEABILITY.json'
        if completion.exists():allowed.update(json.loads(completion.read_text())['new_story_ids'])
        detailed=ROOT/'work/design/six-feature-stories-045/TRACEABILITY.json'
        if detailed.exists():allowed.update(json.loads(detailed.read_text())['new_story_ids'])
        remaining=ROOT/'work/design/remaining-work-046/TRACEABILITY.json'
        if remaining.exists():allowed.update(json.loads(remaining.read_text())['new_story_ids'])
        for f in old['features']:
            actual=new[f['id']]
            self.assertEqual({k:v for k,v in actual.items() if k!='stories'},{k:v for k,v in f.items() if k!='stories'})
            self.assertTrue(set(f['stories'])<=set(actual['stories']))
            self.assertTrue(set(actual['stories'])-set(f['stories'])<=allowed)
    def test_all_new_dependencies_exist(self):
        baseline=subprocess.check_output(['git','ls-tree','-r','--name-only',TRACE['baseline_factory'],'work/coordination-v1/data/stories'],cwd=ROOT,text=True).splitlines();ids={Path(x).stem for x in baseline}|set(TRACE['new_proposed_stories'])
        graph={}
        for sid in TRACE['new_proposed_stories']:
            s=json.loads((ROOT/f'work/coordination-v1/data/stories/{sid}.json').read_text());self.assertTrue(set(s['dependencies'])<=ids);graph[sid]=s['dependencies']
        def visit(node,stack):
            self.assertNotIn(node,stack)
            for dep in graph.get(node,[]):visit(dep,stack+[node])
        for n in graph:visit(n,[])
    def test_no_self_execution_claim(self):self.assertTrue(TRACE['no_fabricated_execution']);self.assertTrue(TRACE['external_gates'])
if __name__=='__main__':unittest.main()
