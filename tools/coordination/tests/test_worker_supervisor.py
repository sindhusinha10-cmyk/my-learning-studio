import copy
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('supervisor', Path(__file__).resolve().parents[1] / 'worker_supervisor.py')
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)

class SupervisorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.runtime = Path(self.temp.name)
        self.snapshot = {'revision': 'fixture-not-git', 'story_sha256': 'a'*64, 'story': {'id':'US-FIXTURE','state':'IN_PROGRESS','assignee':'kilo'}}
        self.job = {'story_id':'US-FIXTURE','actor':'kilo','session_id':'fixture-session','story_sha256':'a'*64,'enabled':True,'admitted_free':True,'capability_receipt':'local Python fixture only, no model invoked','argv':[sys.executable,'-c','import json,sys; p=json.load(sys.stdin); print(p["story"]["id"])'],'timeout_seconds':3}
    def run_job(self, execute=True):
        return s.run_job(self.job,self.snapshot,self.runtime,execute,loader=lambda sid:self.snapshot)
    def test_default_no_execution(self):
        self.assertEqual(self.run_job(False)['state'],'PREPARED_NOT_EXECUTED')
        self.assertFalse((self.runtime/'attempts').exists())
    def test_result_not_acceptance_and_restart_does_not_duplicate(self):
        first=self.run_job()
        self.assertEqual(first['state'],'RESULT_READY')
        self.assertEqual(first['independent_acceptance'],'PENDING')
        self.assertEqual(self.run_job()['state'],'EXISTING_ATTEMPT')
        self.assertEqual(len(list((self.runtime/'attempts').glob('*/record.json'))),1)
    def test_claim_conflict(self):
        self.snapshot['story']['assignee']='chief'
        self.assertEqual(self.run_job()['state'],'BLOCKED')
    def test_input_change(self):
        self.snapshot['story_sha256']='b'*64
        self.assertEqual(self.run_job()['state'],'BLOCKED')
    def test_timeout(self):
        self.job['argv']=[sys.executable,'-c','import time;time.sleep(10)']
        self.job['timeout_seconds']=1
        self.assertEqual(self.run_job()['state'],'TIMED_OUT_REQUIRES_RECONCILIATION')
        self.assertEqual(self.run_job()['state'],'EXISTING_ATTEMPT')
    def test_failed_command(self):
        self.job['argv']=[sys.executable,'-c','raise SystemExit(7)']
        self.assertEqual(self.run_job()['exit_code'],7)
    def test_no_shell_command_string(self):
        self.job['argv']='echo hello'
        with self.assertRaises(ValueError):self.run_job()
    def test_no_paid_or_disabled_route(self):
        self.job['admitted_free']=False
        with self.assertRaises(ValueError):self.run_job()
    def test_running_attempt_requires_reconciliation(self):
        result=self.run_job()
        p=self.runtime/'attempts'/result['attempt_id']/'record.json'
        result['state']='RUNNING';s.save(p,result)
        self.assertEqual(self.run_job()['record']['state'],'INTERRUPTED_REQUIRES_RECONCILIATION')
    def test_single_supervisor_lock(self):
        (self.runtime/'supervisor.lock').mkdir()
        with self.assertRaises(RuntimeError):s.cycle({'jobs':[]},self.runtime,True)
    def test_second_read_changed_before_launch(self):
        changed=copy.deepcopy(self.snapshot);changed['story_sha256']='c'*64
        r=s.run_job(self.job,self.snapshot,self.runtime,True,loader=lambda sid:changed)
        self.assertEqual(r['reason'],'INPUT_CHANGED_BEFORE_LAUNCH')
    def test_authoritative_loader_and_no_pool_mutation(self):
        with patch.object(s,'get_story',return_value=self.snapshot):
            result=s.cycle({'jobs':[self.job]},self.runtime,False)
        self.assertEqual(result['results'][0]['state'],'PREPARED_NOT_EXECUTED')
        self.assertEqual(self.snapshot['story']['state'],'IN_PROGRESS')

if __name__ == '__main__': unittest.main()
