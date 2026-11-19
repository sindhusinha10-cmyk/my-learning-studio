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

if __name__ == '__main__': unittest.main()
