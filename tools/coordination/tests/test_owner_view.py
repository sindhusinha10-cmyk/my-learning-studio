import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('owner_view', Path(__file__).resolve().parents[1] / 'serve_owner_view.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class OwnerViewTests(unittest.TestCase):
    def test_receiver_ack_wins_without_changing_source(self):
        original = {'data': {'id':'abc', 'time':'2026', 'ack':None, 'body':'hello'}, 'commit':'a'}
        acked = {'data': {**original['data'], 'ack': {'actor':'receiver'}}, 'commit':'b'}
        self.assertEqual(m.combine([acked, original]), [acked])
        self.assertIsNone(original['data']['ack'])

    def test_summary_limits_and_omits_body(self):
        records = [{'data': {'id':str(i), 'body':'private payload', 'subject':'subject'}, 'commit':'a'} for i in range(105)]
        result = m.public_state({'messages':records, 'health':'PARTIAL'})
        self.assertEqual(result['total_messages'],105)
        self.assertEqual(len(result['messages']),100)
        self.assertNotIn('body',result['messages'][0]['data'])
        self.assertIn('body',records[0]['data'])

    def test_initial_state_does_not_claim_presence(self):
        state = m.Store().get()
        self.assertEqual(state['runtime_presence'],'UNKNOWN')
        self.assertEqual(state['health'],'LOADING')

class ReceiptProvenanceTests(unittest.TestCase):
    def test_no_receipt(self):
        self.assertEqual(m.receipt_kind({'ack': None}), 'NO_ACK_RECORDED')

    def test_daemon_receipt_is_not_worker_acceptance(self):
        mail = {'ack': {'actor': 'deepai-avd', 'input_ref': 'Auto-ACK by zero-token listener; sender: chief'}}
        self.assertEqual(m.receipt_kind(mail), 'AUTOMATED_TRANSPORT_ONLY')
        self.assertEqual(mail['ack']['actor'], 'deepai-avd')
        public = m.public_state({'messages': [{'data': mail}]})
        self.assertEqual(public['messages'][0]['receipt_kind'], 'AUTOMATED_TRANSPORT_ONLY')

    def test_other_receipt_does_not_prove_acceptance(self):
        self.assertEqual(m.receipt_kind({'ack': {'input_ref': 'Read pinned mail'}}), 'ACK_RECORDED_NOT_ACCEPTANCE')

if __name__ == '__main__': unittest.main()
