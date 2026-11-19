import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[2]/'tools/coordination/plan_chief_review_slot.py'
s=importlib.util.spec_from_file_location('cadence',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
HASH='a'*64
class CadenceTests(unittest.TestCase):
    def at(self,t):return m.plan('2026-11-16T00:00:00Z',t,['actual-a','actual-b'],HASH)
    def test_initial(self):self.assertEqual(self.at('2026-11-16T00:00:00Z')['expected_chief'],'actual-a')
    def test_half_hour(self):self.assertEqual(self.at('2026-11-16T00:30:00Z')['expected_chief'],'actual-b')
    def test_hour(self):self.assertEqual(self.at('2026-11-16T01:00:00Z')['expected_chief'],'actual-a')
    def test_restart_same_id(self):self.assertEqual(self.at('2026-11-16T00:31:00Z')['checkpoint_id'],self.at('2026-11-16T00:35:00Z')['checkpoint_id'])
    def test_distinct_slots(self):self.assertNotEqual(self.at('2026-11-16T00:00:00Z')['checkpoint_id'],self.at('2026-11-16T00:30:00Z')['checkpoint_id'])
    def test_before_anchor(self):self.assertEqual(self.at('2026-11-15T23:59:00Z')['status'],'NOT_DUE')
    def test_duplicate_identity_rejected(self):
        with self.assertRaises(ValueError):m.plan('2026-11-16T00:00:00Z','2026-11-16T00:00:00Z',['a','a'],HASH)
    def test_timezone_required(self):
        with self.assertRaises(ValueError):self.at('2026-11-16T00:00:00')
    def test_missed_slots_not_claimed(self):
        r=self.at('2026-11-16T03:01:00Z');self.assertEqual(r['slot'],6);self.assertEqual(r['status'],'CHECKPOINT_PLANNED_NOT_EXECUTED');self.assertNotIn('completed_reviews',r)
    def test_failover_not_immediate(self):
        self.assertFalse(self.at('2026-11-16T00:34:59Z')['failover_may_be_considered']);self.assertTrue(self.at('2026-11-16T00:35:00Z')['failover_may_be_considered'])
    def test_receipt_no_self_peer(self):self.assertIn('counterpart_must_be_distinct',m.validate_receipt({'chief_identity':'a','counterpart_identity':'a'})['errors'])
    def test_complete_is_not_execution_or_release(self):
        r={k:'x' for k in ['checkpoint_id','execution_evidence','observations','discussion_message_id']};r.update(chief_identity='a',counterpart_identity='b',plan_sha256=HASH,artifact_sha256=HASH,verdict='ALIGNED');v=m.validate_receipt(r);self.assertEqual(v['schema_status'],'COMPLETE_UNVERIFIED');self.assertFalse(v['actual_execution_verified']);self.assertFalse(v['release_approval'])
if __name__=='__main__':unittest.main()
