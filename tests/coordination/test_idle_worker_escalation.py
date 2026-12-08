from pathlib import Path
import importlib.util
import copy
import unittest
p=Path(__file__).resolve().parents[2]/'tools/coordination/plan_idle_worker_escalation.py';s=importlib.util.spec_from_file_location('idle_policy',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
NOW='2026-11-16T00:10:00Z'
def attempt(n):
    return {'request_id':f'r{n}','published_at':f'2026-11-16T00:0{n*2}:00Z','deadline_at':f'2026-11-16T00:0{n*2+1}:00Z','outcome':'NO_RESPONSE_AFTER_DEADLINE','publication_receipt':f'mail:r{n}'}
def request():return {'session_id':'new-session','episode_id':'onboard-1','attempts':[attempt(i)for i in range(3)]}
def active(name='chief-a'):
    return {'session_id':name,'admission_state':'VERIFIED','notification_enabled':True,'activity_evidence_ref':'actual-receipt-ref','last_seen_at':'2026-11-16T00:09:00Z','state':'ACTIVE','route_ref':'existing-mail:chief'}
class EscalationTests(unittest.TestCase):
    def test_three_escalates_pending_not_sent(self):
        r=m.plan(request(),[active()],NOW);self.assertEqual(r['status'],'ESCALATION_PROPOSED');self.assertEqual(r['recipient_snapshot'][0]['state'],'PENDING_NOT_DELIVERED');self.assertFalse(r['requester_identity_verified'])
    def test_two_no_escalation(self):
        q=request();q['attempts'].pop();self.assertEqual(m.plan(q,[],NOW)['status'],'WAIT_FOR_THREE_DISTINCT_COMPLETED_ATTEMPTS')
    def test_duplicates_not_attempts(self):
        q=request();q['attempts']=[attempt(0)]*3;self.assertEqual(m.plan(q,[],NOW)['qualifying_attempts'],1)
    def test_transport_error_not_attempt(self):
        q=request();q['attempts'][0]['transport_error']='offline';self.assertEqual(m.plan(q,[],NOW)['qualifying_attempts'],2)
    def test_deadline_required(self):
        q=request();q['attempts'][2]['deadline_at']='2026-11-16T00:11:00Z';self.assertEqual(m.plan(q,[],NOW)['qualifying_attempts'],2)
    def test_deduplicated_alert(self):
        r=m.plan(request(),[],NOW);self.assertEqual(m.plan(request(),[],NOW,[r['alert_id']])['status'],'ALREADY_ESCALATED')
    def test_assignment_stops(self):
        q=request();q['assignment_receipt']='actual-claim-ref';self.assertEqual(m.plan(q,[],NOW)['status'],'STOP_ASSIGNED')
    def test_only_recent_verified_active(self):
        stale=active('stale');stale['last_seen_at']='2026-11-16T00:00:00Z';unknown=active('unknown');unknown['admission_state']='PENDING';future=active('future');future['last_seen_at']='2026-11-16T00:11:00Z'
        self.assertEqual([x['session_id']for x in m.plan(request(),[active(),stale,unknown,future],NOW)['recipient_snapshot']],['chief-a'])
    def test_no_active_still_escalates(self):self.assertTrue(m.plan(request(),[],NOW)['no_active_recipient'])
    def test_unroutable_visible(self):
        a=active();del a['route_ref'];self.assertEqual(m.plan(request(),[a],NOW)['active_unroutable_sessions'],['chief-a'])
    def test_recipient_dedupe(self):self.assertEqual(len(m.plan(request(),[active(),active()],NOW)['recipient_snapshot']),1)
    def test_new_episode_new_alert(self):
        a=m.plan(request(),[],NOW)['alert_id'];q=request();q['episode_id']='onboard-2';self.assertNotEqual(a,m.plan(q,[],NOW)['alert_id'])
    def test_future_and_rapid_attempts_not_counted(self):
        q=request();q['attempts'][1]['published_at']='2026-11-16T00:00:20Z';self.assertEqual(m.plan(q,[],NOW)['qualifying_attempts'],2)
    def test_bad_identifier_rejected(self):
        q=request();q['session_id']='../secrets'
        with self.assertRaises(ValueError):m.plan(q,[],NOW)
    def test_withdrawn_stops(self):
        q=request();q['withdrawn']=True;self.assertEqual(m.plan(q,[],NOW)['status'],'STOP_WITHDRAWN')
if __name__=='__main__':unittest.main()
