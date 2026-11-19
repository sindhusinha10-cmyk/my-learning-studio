import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

TOOLS=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(TOOLS))
def module(name):
    spec=importlib.util.spec_from_file_location(name,TOOLS/(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
inv=module('inventory_history_work')
obs=module('observe_request_mail')

class ResumeInventoryTests(unittest.TestCase):
    def test_submitted_not_accepted(self):
        v=inv.summarize([{'state':'RESULT_SUBMITTED'},{'state':'READY'},{'state':'PROPOSED'}])
        self.assertEqual(v['not_accepted'],3);self.assertEqual(v['accepted_or_closed'],0)
    def test_only_explicit_accepted_states_count(self):
        v=inv.summarize([{'state':'ACCEPTED'},{'state':'CLOSED'},{'state':'IN_PROGRESS'}])
        self.assertEqual(v['accepted_or_closed'],2);self.assertEqual(v['not_accepted'],1)
    def test_empty_pool(self):
        self.assertEqual(inv.summarize([])['total'],0)
    def test_ten_waits_and_no_reply_calls(self):
        calls=[];waits=[]
        def scan(actor):
            calls.append(actor);return {'unread':[],'errors':[],'pool':[]}
        with tempfile.TemporaryDirectory() as d:
            result=obs.observe('researcher2',Path(d)/'result.json',10,120,scan,waits.append)
        self.assertEqual(len(calls),11);self.assertEqual(waits,[120]*10)
        self.assertEqual(result['state'],'COMPLETED_REQUEST_LIMIT_STOPPED')
    def test_observed_mail_is_not_auto_acknowledged(self):
        record={'mail':{'id':'fixture','sender':'chief','subject':'task','ack':None}}
        def scan(actor):return {'unread':[record],'errors':[],'pool':[]}
        with tempfile.TemporaryDirectory() as d:
            result=obs.observe('researcher2',Path(d)/'result.json',1,1,scan,lambda n:None)
        self.assertEqual(len(result['checks'][0]['unread']),1);self.assertIsNone(record['mail']['ack'])
    def test_invalid_wait_rejected(self):
        with self.assertRaises(ValueError):obs.observe('researcher2',Path('not-written'),11,120)

if __name__=='__main__':unittest.main()
