import sys
from pathlib import Path
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools/coordination'))
import coordination as c
import migrate_mail as m

class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.repo = Path(self.t.name)
        self.root = self.repo / 'data'
        c.run(c.parser().parse_args(['--root', str(self.root), '--actor', 'chief', 'init']))
        self.report = self.repo / 'report.md'; self.report.write_text('Actual local tests; fleet NOT_RUN')
    def tearDown(self): self.t.cleanup()
    def call(self, *args, actor='chief'):
        return m.execute(m.parser().parse_args(['--root', str(self.root), '--repo', str(self.repo), '--actor', actor, *args]))
    def activate(self):
        self.call('prepare', '--required', 'researcher2', 'auditor3', '--evidence', 'approved roster')
        return self.call('activate', '--validation-file', str(self.report), '--evidence', 'tests')
    def test_no_early_cutover(self):
        self.activate()
        with self.assertRaises(ValueError): self.call('finalize', '--evidence', 'not ready')
        self.assertEqual(self.call('status')['phase'], 'DUAL')
    def test_cutover_and_drift(self):
        state = self.activate()
        for actor, msg in state['notices'].items():
            c.run(c.parser().parse_args(['--root', str(self.root), '--actor', actor, 'ack', msg, '--evidence', 'read activation']))
        self.call('finalize', '--evidence', 'all required receivers acked')
        self.assertEqual(self.call('status')['phase'], 'NEW_ONLY')
        p = self.repo / 'work/mailboxes/old/REPLY.md'; p.parent.mkdir(parents=True); p.write_text('unexpected old write')
        # Empty baseline is still a meaningful snapshot.
        self.assertIn('work/mailboxes/old/REPLY.md', self.call('status')['legacy_changed_since_cutover'])
    def test_authority(self):
        with self.assertRaises(ValueError): self.call('prepare', '--required', 'chief', '--evidence', 'x', actor='kilo')
    def test_activation_needs_report(self):
        self.call('prepare', '--required', 'chief', '--evidence', 'roster')
        with self.assertRaises(ValueError): self.call('activate', '--validation-file', str(self.repo / 'missing'), '--evidence', 'x')

if __name__ == '__main__': unittest.main()
