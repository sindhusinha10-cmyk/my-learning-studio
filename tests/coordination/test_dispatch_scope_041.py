import copy
import sys
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools/coordination'))
import audit_chapter_dispatch_041 as m
SID='R2-034-H19-BASELINE';PATH='history/book/src/19-early-nationalism-inc.html'
def story():return {'id':SID,'state':'READY','assignee':None,'description':'Inputs: '+PATH}
def mail():return {'body':SID+'\nTarget manuscript: '+PATH}
class DispatchTests(unittest.TestCase):
    def codes(self,r):return {x['code']for x in r['findings']}
    def test_matching_packet_is_not_permission(self):self.assertEqual(m.audit(story(),PATH,mail())['disposition'],'NO_STRUCTURAL_MISMATCH_NOT_EXECUTION_APPROVAL')
    def test_wrong_target(self):
        x=mail();x['body']=x['body'].replace('19-early-nationalism-inc','19-tribal-peasant-movements');self.assertIn('DISPATCH_CHAPTER_PATH_MISMATCH',self.codes(m.audit(story(),PATH,x)))
    def test_ready_assignee_blocks(self):
        s=story();s['assignee']='deepai-aniket';self.assertIn('READY_ALREADY_HAS_ASSIGNEE',self.codes(m.audit(s,PATH)))
    def test_claimed_state_with_owner_not_ready_conflict(self):
        s=story();s.update(state='IN_PROGRESS',assignee='deepai-aniket');self.assertFalse(m.audit(s,PATH)['findings'])
    def test_missing_owner_blocks(self):
        s=story();s['state']='RESULT_SUBMITTED';self.assertIn('EXECUTION_STATE_MISSING_OWNER',self.codes(m.audit(s,PATH)))
    def test_wrong_story_target(self):
        s=story();s['description']='history/book/src/22-peasant-tribal-trade-union.html';self.assertIn('STORY_CHAPTER_PATH_MISMATCH',self.codes(m.audit(s,PATH)))
    def test_mismatched_status(self):
        s=story();s.update(state='RESULT_SUBMITTED',assignee='deepai-aniket',status='READY');self.assertIn('CONFLICTING_STATUS',self.codes(m.audit(s,PATH)))
    def test_wrong_story_id(self):
        x=mail();x['body']=x['body'].replace('H19-BASELINE','H22-BASELINE');self.assertIn('DISPATCH_STORY_ID_MISMATCH',self.codes(m.audit(story(),PATH,x)))
    def test_no_path_not_assumed_correct(self):self.assertIn('DISPATCH_CHAPTER_PATH_MISMATCH',self.codes(m.audit(story(),PATH,{'body':SID})))
    def test_invalid_story_selection(self):
        with self.assertRaises(ValueError):m.inspect('HEAD','../../story')
    def test_actual_incident_reproduced(self):
        r=m.inspect('b48a7efbbe25412e557314036d5891f94018ee33',SID,'6ddec4e68f84413bbc69405066f056a5');self.assertIn('READY_ALREADY_HAS_ASSIGNEE',self.codes(r));self.assertIn('DISPATCH_CHAPTER_PATH_MISMATCH',self.codes(r))
    def test_historical_dispatch_not_used_implicitly(self):
        r=m.inspect('b48a7efbbe25412e557314036d5891f94018ee33',SID);self.assertIsNone(r['mail_path']);self.assertNotIn('DISPATCH_CHAPTER_PATH_MISMATCH',self.codes(r))
if __name__=='__main__':unittest.main()
