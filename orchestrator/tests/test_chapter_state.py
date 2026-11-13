import json
from pathlib import Path
import tempfile
import unittest
import chapter_state as state
from chapter_handoff import HandoffError


class StateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.path = self.root / 'plan.json'
        self.evidence = self.root / 'evidence.md'
        self.evidence.write_text('a real file')
        self.path.write_text(json.dumps({'version': 1, 'subject': 'Polity', 'chapter': '01A',
                                         'owner': 'owner', 'steps': [
                                             {'id': 'a', 'action': 'work', 'status': 'active'},
                                             {'id': 'b', 'action': 'review', 'status': 'todo'}]}))

    def tearDown(self):
        self.tmp.cleanup()

    def test_resume_and_waiting_are_distinct(self):
        state.update(self.root, self.path, 'a', 'waiting', 'sent to reviewer', [])
        _, plan = state.load(self.root, self.path)
        ready, paused = state.next_actions(plan)
        self.assertEqual([x['id'] for x in ready], ['b'])
        self.assertEqual([x['id'] for x in paused], ['a'])
        state.update(self.root, self.path, 'a', 'done', 'review returned', ['evidence.md'])
        _, plan = state.load(self.root, self.path)
        self.assertEqual(state.next_actions(plan)[1], [])

    def test_done_needs_real_evidence(self):
        with self.assertRaises(HandoffError):
            state.update(self.root, self.path, 'a', 'done', 'completed', [])
        with self.assertRaises(HandoffError):
            state.update(self.root, self.path, 'a', 'done', 'completed', ['missing'])
        _, plan = state.load(self.root, self.path)
        self.assertEqual(plan['steps'][0]['status'], 'active')

    def test_missing_note_invalid_and_duplicate_invalid(self):
        with self.assertRaises(HandoffError):
            state.update(self.root, self.path, 'a', 'waiting', '', [])
        data = json.loads(self.path.read_text())
        data['steps'][1]['id'] = 'a'
        self.path.write_text(json.dumps(data))
        with self.assertRaises(HandoffError):
            state.load(self.root, self.path)


if __name__ == '__main__':
    unittest.main()
