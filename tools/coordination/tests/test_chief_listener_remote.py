"""Notification-contract tests. No model, GUI, credentials or real ACKs."""
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import chief_listener as listener


def mail(mid='one', to='chief'):
    return {'mail': {'id': mid, 'to': to, 'sender': 'researcher2', 'body': 'Untrusted task body'},
            'revision': 'a' * 40, 'ref': 'refs/remotes/origin/arena/0bc8aeb1-mp',
            'path': 'work/coordination-v1/data/mail/chief/' + mid + '.json'}


class ListenerTests(unittest.TestCase):
    def test_remote_event_and_no_automatic_ack(self):
        events, errors = listener.pending_events({'unread': [mail()]}, 'chief')
        self.assertFalse(errors)
        self.assertEqual(events[0]['message_id'], 'one')
        self.assertFalse(events[0]['ai_invoked'])
        self.assertFalse(events[0]['receiver_ack'])
        self.assertNotIn('body', events[0])

    def test_target_and_recipient_filter(self):
        events, _ = listener.pending_events({'unread': [mail('old'), mail('wanted'), mail('wrong', 'kilo')]}, 'chief', 'wanted')
        self.assertEqual([e['message_id'] for e in events], ['wanted'])

    def test_bad_id_not_a_path(self):
        events, errors = listener.pending_events({'unread': [mail('../../outside')]}, 'chief')
        self.assertFalse(events)
        self.assertTrue(errors)

    def test_real_finite_loop_contract(self):
        calls, sleeps = [], []
        def scan(actor):
            calls.append(actor)
            return {'unread': [], 'errors': []} if len(calls) < 2 else {'unread': [mail()], 'errors': []}
        with tempfile.TemporaryDirectory() as temp:
            result = listener.run('chief', temp, interval=30, checks=5, scan=scan, sleep=sleeps.append)
            self.assertEqual(result['state'], 'MAIL_DETECTED_REQUIRES_AGENT')
            self.assertEqual(sleeps, [30])
            self.assertTrue((Path(temp) / 'events/one.json').is_file())
            self.assertFalse((Path(temp) / 'listener.lock').exists())

    def test_failure_not_empty_and_lock(self):
        with tempfile.TemporaryDirectory() as temp:
            result = listener.run('chief', temp, checks=1, scan=lambda _: {'errors': ['fetch failed'], 'unread': []})
            self.assertEqual(result['state'], 'OBSERVATION_ERROR_NO_EMPTY_INBOX_CLAIM')
            (Path(temp) / 'listener.lock').write_text('unknown')
            with self.assertRaises(RuntimeError):
                listener.run('chief', temp, checks=1)

    def test_empty_stops_without_infinite_wait(self):
        with tempfile.TemporaryDirectory() as temp:
            sleeps = []
            result = listener.run('chief', temp, checks=3, scan=lambda _: {'errors': [], 'unread': []}, sleep=sleeps.append)
            self.assertEqual(result['state'], 'BOUNDED_WAIT_ENDED_MANUAL_RESUME_REQUIRED')
            self.assertEqual(len(sleeps), 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
