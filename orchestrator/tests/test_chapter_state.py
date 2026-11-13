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

class DependencyTests(unittest.TestCase):
    def setUp(self):
        StateTests.setUp(self)
        data = json.loads(self.path.read_text())
        data['steps'][1]['depends_on'] = ['a']
        data['steps'].append({'id': 'c', 'action': 'independent', 'status': 'todo'})
        self.path.write_text(json.dumps(data))

    def tearDown(self):
        StateTests.tearDown(self)

    def test_continue_independent_work_and_defer_dependents(self):
        state.update(self.root, self.path, 'a', 'blocked', 'source unavailable', [])
        _, data = state.load(self.root, self.path)
        self.assertEqual([s['id'] for s in state.next_actions(data)[0]], ['c'])
        self.assertEqual([(s['id'], deps) for s, deps in state.deferred_actions(data)], [('b', ['a'])])
        with self.assertRaises(HandoffError):
            state.update(self.root, self.path, 'b', 'done', 'review', ['evidence.md'])
        _, unchanged = state.load(self.root, self.path)
        self.assertEqual(unchanged['steps'][1]['status'], 'todo')
        state.update(self.root, self.path, 'a', 'done', 'source checked', ['evidence.md'])
        _, data = state.load(self.root, self.path)
        self.assertEqual([s['id'] for s in state.next_actions(data)[0]], ['b', 'c'])

    def test_reject_unknown_and_cycles(self):
        data = json.loads(self.path.read_text())
        data['steps'][0]['depends_on'] = ['missing']
        self.path.write_text(json.dumps(data))
        with self.assertRaises(HandoffError):
            state.load(self.root, self.path)
        data['steps'][0]['depends_on'] = ['b']
        self.path.write_text(json.dumps(data))
        with self.assertRaises(HandoffError):
            state.load(self.root, self.path)

    def test_reopening_dependency_of_done_step_is_rejected(self):
        state.update(self.root, self.path, 'a', 'done', 'completed', ['evidence.md'])
        state.update(self.root, self.path, 'b', 'done', 'reviewed', ['evidence.md'])
        with self.assertRaises(HandoffError):
            state.update(self.root, self.path, 'a', 'active', '', [])


if __name__ == '__main__':
    unittest.main()
