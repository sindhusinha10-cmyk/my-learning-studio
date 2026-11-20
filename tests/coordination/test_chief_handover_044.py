"""Knowledge/packet integrity only: no actual session, assignment or authority transfer proof."""
from pathlib import Path
import hashlib
import json
import subprocess
import unittest
ROOT=Path(__file__).resolve().parents[2];KB=ROOT/'mppsc important/chief-kb-044'
REG=json.loads((KB/'CHIEF-ROLE-REGISTRY.json').read_text());LEADS=json.loads((KB/'FEATURE-LEAD-REQUESTS.json').read_text());LEG=json.loads((KB/'LEGACY-SOURCE-INDEX.json').read_text())
class HandoverTests(unittest.TestCase):
    def test_two_requested_not_fabricated_actual_chiefs(self):
        self.assertEqual({x['requested_display_name']for x in REG['requested_successors']},{'Chief Arena','Chief Gravity'})
        for x in REG['requested_successors']:
            for field in ['actual_session_id','actual_assigned_branch','registered_actor','verified_mail_route','receipt']:self.assertIsNone(x[field])
            self.assertFalse(x['authority_granted_by_this_file'])
    def test_r2_identity_preserved(self):self.assertEqual(REG['actual_current_sender'],'researcher2');self.assertEqual(REG['actual_current_branch'],'arena/0bc8aeb1-mp')
    def test_four_unique_feature_requests(self):
        r=LEADS['requests'];self.assertEqual(len(r),4);self.assertEqual(len({x['feature_id']for x in r}),4);self.assertEqual(len({x['requested_actor']for x in r}),4)
    def test_four_bounded_tasks_and_receipt_pending(self):
        for x in LEADS['requests']:
            self.assertEqual(len(x['tasks']),4);self.assertIn('PENDING',x['status']);self.assertIn('PENDING',x['reviewer']);self.assertIn('context',x['parallelism'])
    def test_packets_exist_and_include_safety_and_return(self):
        for x in LEADS['requests']:
            text=(ROOT/x['packet']).read_text()
            for term in [x['feature_id'],'CHILD_UNAVAILABLE','independent acceptance','PROPOSED','canonical','first response','NOT_RUN']:self.assertIn(term,text)
    def test_legacy_index_pinned_hashes(self):
        self.assertEqual(len(LEG['files']),10)
        for s in LEG['files']:
            raw=subprocess.check_output(['git','show',s['revision']+':'+s['path']],cwd=ROOT);self.assertEqual(hashlib.sha256(raw).hexdigest(),s['sha256']);self.assertIn('NOT_FULL',s['inspection'])
    def test_old_chief_contribution_not_invented(self):
        self.assertEqual(REG['old_chief_contribution'],'REQUESTED_PENDING');self.assertIn('None recorded',(KB/'OLD-CHIEF-RECONCILIATION.md').read_text())
    def test_both_ignitions_have_admission_and_limits(self):
        for name in ['CHIEF-ARENA-IGNITION.md','CHIEF-GRAVITY-IGNITION.md']:
            text=(KB/name).read_text();self.assertIn('UNREGISTERED',text);self.assertIn('do not spoof',text.lower());self.assertIn('No paidfallback',text);self.assertIn('OVERDUE',text)
    def test_document_set(self):
        for name in ['CURRENT-STATE.md','DECISIONS-AND-RISKS.md','OPERATIONS-AND-QUALITY.md','HANDOVER-CHECKLIST.md','OLD-CHIEF-RECONCILIATION.md','CHIEF-ARENA-IGNITION.md','CHIEF-GRAVITY-IGNITION.md']:self.assertTrue((KB/name).is_file())
        self.assertTrue((ROOT/'mppsc important/00-CHIEF-HANDOVER-START-HERE-044.md').is_file())
    def test_authored_docs_zero_long_dashes(self):
        for p in list(KB.glob('*.md'))+[ROOT/'mppsc important/00-CHIEF-HANDOVER-START-HERE-044.md']+list((ROOT/'work/coordination-v1/prompts/feature-leads-044').glob('*.md')):
            t=p.read_text();self.assertNotIn('\u2013',t);self.assertNotIn('\u2014',t)
if __name__=='__main__':unittest.main()
