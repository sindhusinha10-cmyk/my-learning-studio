"""Status/prompt integrity, not Studio or deployment acceptance."""
import json
from pathlib import Path
import subprocess
import unittest

ROOT=Path(__file__).resolve().parents[2]
PKG=ROOT/'work/design/status-047'
S=json.loads((PKG/'STATUS-SNAPSHOT.json').read_text())
PROMPT=ROOT/'work/coordination-v1/prompts/ALL-WORKERS-STATUS-AND-NEXT-WORK-047.md'

class StatusTests(unittest.TestCase):
    def test_counts_sum(self):
        self.assertEqual(sum(S['canonical_state_counts'].values()),S['canonical_stories'])
        self.assertEqual(S['canonical_stories'],64)
        self.assertEqual(S['canonical_features'],34)
        self.assertEqual(len(S['ready_with_assignee_conflicts']),5)
        self.assertEqual(len(S['ready_unassigned_candidates_not_eligibility']),3)

    def test_cited_staged_artifacts_not_published(self):
        for item in S['claimed_studio_artifacts']:
            q=subprocess.run(['git','cat-file','-e',S['canonical_revision']+':'+item['path']],cwd=ROOT,capture_output=True)
            self.assertEqual(q.returncode==0,item['published_in_inspected_factory'])
            self.assertEqual(item['review'],'BLOCKED_BYTES_NOT_AVAILABLE')

    def test_prompt_preserves_authority_and_implementation_evidence(self):
        text=PROMPT.read_text()
        for term in ('serialized canonical claim','RESULT_SUBMITTED','TypeScript','LOCAL_ONLY','different qualified reviewer','actual authorized human release','Parent links'):
            self.assertIn(term,text)

    def test_status_and_prompt_authored_dash_policy(self):
        for p in [PKG/'DONE-AND-LEFT.md',PROMPT]:
            for ch in ('\u2013','\u2014'):
                self.assertNotIn(ch,p.read_text())

    def test_no_false_plan_integration(self):
        q=subprocess.run(['git','merge-base','--is-ancestor','e860d796',S['canonical_revision']],cwd=ROOT)
        self.assertEqual(q.returncode,1)
        self.assertIn('NOT_OBSERVED',S['plan_046_factory_integration'])

if __name__=='__main__':
    unittest.main()
