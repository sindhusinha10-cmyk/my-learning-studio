"""Injected clock tests are NOT evidence of real waiting or active AI monitoring."""
from pathlib import Path
import tempfile
import sys
import unittest
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools/coordination'))
import observe_owner_wait_040 as m
class WaitTests(unittest.TestCase):
    def run_case(self,results):
        data=iter(results);waits=[];elapsed=[0]
        def sleep(n):waits.append(n);elapsed[0]+=n
        with tempfile.TemporaryDirectory()as d:r=m.observe('researcher2',Path(d)/'state.json',lambda a:next(data),sleep,lambda:elapsed[0])
        return r,waits
    def empty(self):return {'unread':[],'errors':[],'pool':[]}
    def mail(self):return {'unread':[{'mail':{'id':'actual-new-id','sender':'chief','subject':'reply'}}],'errors':[],'pool':[]}
    def test_full_exact_schedule(self):
        r,w=self.run_case([self.empty()for _ in range(9)]);self.assertEqual(w,[120]*5+[600]*3);self.assertEqual(sum(w),2400);self.assertEqual(r['state'],'COMPLETED_BOUNDED_40_MINUTE_BUDGET_NO_NEW_MAIL')
    def test_existing_unread_no_wait(self):
        r,w=self.run_case([self.mail()]);self.assertFalse(w);self.assertEqual(r['state'],'NEW_MAIL_REQUIRES_REVIEW')
    def test_new_mail_stops_for_human_model_review(self):
        r,w=self.run_case([self.empty(),self.empty(),self.mail()]);self.assertEqual(w,[120,120]);self.assertEqual(r['state'],'NEW_MAIL_REQUIRES_REVIEW')
    def test_parse_error_not_no_mail(self):
        bad=self.empty();bad['errors']=['badJSON'];r,w=self.run_case([self.empty(),bad]);self.assertEqual(w,[120]);self.assertIn('TRANSPORT_ERROR',r['state'])
    def test_initial_error_no_wait(self):
        bad=self.empty();bad['errors']=['offline'];r,w=self.run_case([bad]);self.assertFalse(w);self.assertIn('TRANSPORT_ERROR',r['state'])
    def test_progress_without_mail_retained(self):
        q=self.empty();q['pool']=[{'id':'story','state':'RESULT_SUBMITTED','assignee':'deepai-avd'}];r,w=self.run_case([self.empty(),q,self.mail()]);self.assertEqual(r['checks'][0]['pool'][0]['state'],'RESULT_SUBMITTED')
if __name__=='__main__':unittest.main()
