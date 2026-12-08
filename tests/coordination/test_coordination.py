import importlib.util
from pathlib import Path
import tempfile
import json
import unittest

spec = importlib.util.spec_from_file_location('coord', Path(__file__).resolve().parents[2] / 'tools/coordination/coordination.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

class CoordinationTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.root = Path(self.t.name) / 'data'
        self.body = Path(self.t.name) / 'body.md'; self.body.write_text('Evidence and acceptance criteria')
        self.call('chief', 'init')
    def tearDown(self): self.t.cleanup()
    def call(self, actor, *args):
        return c.run(c.parser().parse_args(['--root', str(self.root), '--actor', actor, *args]))
    def story(self):
        self.call('kilo', 'propose', 'US-X', '--title', 'Example', '--body-file', str(self.body))
        self.call('researcher2', 'ready', 'US-X', '--evidence', 'reviewed')
    def test_mail_recipient_only_ack(self):
        m = self.call('chief', 'send', '--to', 'auditor3', '--subject', 'task', '--body-file', str(self.body))
        self.assertEqual(len(self.call('auditor3', 'inbox')), 1)
        with self.assertRaises(FileNotFoundError): self.call('kilo', 'ack', m['id'], '--evidence', 'read')
        self.call('auditor3', 'ack', m['id'], '--evidence', 'actual-input-ref')
        self.assertEqual(self.call('auditor3', 'inbox'), [])
    def test_claim_and_review(self):
        self.story()
        with self.assertRaises(ValueError): self.call('researcher2', 'claim', 'US-X', '--evidence', 'ref')
        self.call('kilo', 'claim', 'US-X', '--evidence', 'ref')
        with self.assertRaises(ValueError): self.call('auditor3', 'claim', 'US-X', '--evidence', 'ref')
        self.call('kilo', 'comment', 'US-X', '--text', 'Actual checkpoint')
        self.call('kilo', 'state', 'US-X', '--state', 'RESULT_SUBMITTED', '--evidence', 'artifact')
        with self.assertRaises(ValueError): self.call('kilo', 'state', 'US-X', '--state', 'ACCEPTED', '--evidence', 'self')
        self.call('chief', 'state', 'US-X', '--state', 'ACCEPTED', '--evidence', 'independent report')
        with self.assertRaises(ValueError): self.call('chief', 'state', 'US-X', '--state', 'CLOSED', '--evidence', 'no ack')
        m = self.call('kilo', 'send', '--to', 'chief', '--subject', 'US-X handover', '--body-file', str(self.body))
        self.call('chief', 'ack', m['id'], '--evidence', 'read artifact')
        self.call('chief', 'state', 'US-X', '--state', 'CLOSED', '--evidence', 'decision', '--handover', m['id'])
        self.assertEqual(self.call('chief', 'check')['errors'], [])
    def test_single_active_story(self):
        self.story()
        self.call('kilo', 'claim', 'US-X', '--evidence', 'ref')
        self.call('chief', 'propose', 'US-Z', '--title', 'Second', '--body-file', str(self.body))
        self.call('chief', 'ready', 'US-Z', '--evidence', 'review')
        with self.assertRaises(ValueError): self.call('kilo', 'claim', 'US-Z', '--evidence', 'ref')
    def test_reply_target(self):
        with self.assertRaises(ValueError):
            self.call('chief', 'send', '--to', 'kilo', '--subject', 'reply', '--body-file', str(self.body), '--reply-to', 'missing')
    def test_image_claim_and_non_author_review(self):
        brief = Path(self.t.name) / 'brief.json'
        brief.write_text(json.dumps({key: 'Actual reviewed specification' for key in c.IMAGE_FIELDS}))
        self.call('chief', 'propose', 'IMG-X', '--title', 'Image', '--body-file', str(self.body), '--image-brief', str(brief))
        with self.assertRaises(ValueError): self.call('auditor3', 'claim', 'IMG-X', '--evidence', 'not ready')
        self.call('chief', 'ready', 'IMG-X', '--evidence', 'source/design reviewed')
        with self.assertRaises(ValueError): self.call('kilo', 'claim', 'IMG-X', '--evidence', 'not eligible')
        self.call('auditor3', 'claim', 'IMG-X', '--evidence', 'capability checked')
        self.call('auditor3', 'state', 'IMG-X', '--state', 'RESULT_SUBMITTED', '--evidence', 'actual image')
        with self.assertRaises(ValueError): self.call('auditor3', 'state', 'IMG-X', '--state', 'ACCEPTED', '--evidence', 'self')
    def test_incomplete_image_brief(self):
        brief = Path(self.t.name) / 'brief.json'; brief.write_text('{}')
        with self.assertRaises(ValueError): self.call('chief', 'propose', 'IMG-X', '--title', 'Image', '--body-file', str(self.body), '--image-brief', str(brief))
        self.assertFalse((self.root / 'stories/IMG-X.json').exists())
    def test_template_not_ready(self):
        with self.assertRaises(ValueError): c.validate_image({key: 'REPLACE: placeholder' for key in c.IMAGE_FIELDS})
    def test_subtask_progress_does_not_accept_story(self):
        self.story(); self.call('kilo', 'claim', 'US-X', '--evidence', 'ref')
        result = self.call('kilo', 'comment', 'US-X', '--text', 'Actual output ref', '--subtask', 'source-check', '--progress', 'DONE')
        self.assertEqual(result['subtasks']['source-check']['state'], 'DONE')
        self.assertEqual(result['state'], 'IN_PROGRESS')
        with self.assertRaises(ValueError): self.call('auditor3', 'comment', 'US-X', '--text', 'override', '--subtask', 'source-check', '--progress', 'DONE')
    def test_review_reservation(self):
        self.story(); self.call('kilo', 'claim', 'US-X', '--evidence', 'ref')
        self.call('kilo', 'state', 'US-X', '--state', 'RESULT_SUBMITTED', '--evidence', 'result')
        self.call('auditor3', 'review-claim', 'US-X', '--evidence', 'non-author declaration')
        with self.assertRaises(ValueError): self.call('chief', 'review-claim', 'US-X', '--evidence', 'duplicate')
        with self.assertRaises(ValueError): self.call('chief', 'state', 'US-X', '--state', 'ACCEPTED', '--evidence', 'interference')
        self.call('auditor3', 'state', 'US-X', '--state', 'CHANGES_REQUIRED', '--evidence', 'findings')
        self.call('kilo', 'state', 'US-X', '--state', 'IN_PROGRESS', '--evidence', 'repair')
        result = self.call('kilo', 'state', 'US-X', '--state', 'RESULT_SUBMITTED', '--evidence', 'new bytes')
        self.assertNotIn('review_claim', result)
    def test_features_missing_records_are_not_done(self):
        catalog = Path(self.t.name) / 'catalog.json'
        catalog.write_text(json.dumps({'features':[{'id':'F-X','stories':['US-MISSING']}], 'subtasks':{}}))
        result = self.call('chief', 'features', '--catalog', str(catalog))
        self.assertEqual(result[0]['accepted'], 0)
        self.assertEqual(result[0]['stories'][0]['state'], 'NOT_INTEGRATED')
    def test_lock(self):
        with c.locked(self.root):
            with self.assertRaises(ValueError): self.call('chief', 'init')
    def test_traversal(self):
        with self.assertRaises(ValueError): self.call('chief', 'propose', '../escape', '--title', 'x', '--body-file', str(self.body))
    def test_dependency(self):
        self.call('kilo', 'propose', 'US-Y', '--title', 'dependency', '--body-file', str(self.body), '--depends', 'US-MISSING')
        self.call('chief', 'ready', 'US-Y', '--evidence', 'triage')
        with self.assertRaises(FileNotFoundError): self.call('kilo', 'claim', 'US-Y', '--evidence', 'ref')
    def test_no_overwrite(self):
        self.story()
        with self.assertRaises(ValueError): self.call('chief', 'init')

if __name__ == '__main__': unittest.main()
