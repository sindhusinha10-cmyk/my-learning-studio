import subprocess
import tempfile
from pathlib import Path
import unittest
import agent_thread as thread
from chapter_handoff import HandoffError


class ThreadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Test User')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('remote', 'add', 'origin', 'https://github.com/example/repo.git')
        (self.root / 'ask.md').write_text('Please propose three ways.\n')
        (self.root / 'reply.md').write_text('First, second, third.\n')
        self.git('add', 'ask.md', 'reply.md')
        self.git('commit', '-qm', 'initial')
        self.input = self.git('rev-parse', 'HEAD')

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.root), *args], text=True).strip()

    def test_request_reply_and_isolated_commit(self):
        (self.root / 'ask.md').write_text('Changed and staged separately.\n')
        self.git('add', 'ask.md')
        req = thread.request(self.root, 'design-01', 'Implementor 1', 'Auditor 1',
                             self.input, 'reply.md', True)
        request_commit = self.git('rev-parse', 'HEAD')
        committed = self.git('show', '--format=', '--name-only', request_commit).splitlines()
        self.assertEqual(committed, [req])
        self.assertEqual(self.git('diff', '--cached', '--name-only'), 'ask.md')
        reply = thread.reply(self.root, 'Auditor 1', request_commit, req, 'reply.md', True)
        contents = (self.root / reply).read_text()
        self.assertIn('Original requester: Implementor 1', contents)
        self.assertIn('> First, second, third.', contents)
        self.assertIn('### Reply', contents)
        self.assertIn(request_commit, contents)
        self.assertIn('delivery is not implied', contents)
        self.assertEqual(self.git('diff', '--cached', '--name-only'), 'ask.md')

    def test_missing_commit_and_uncommitted_request_rejected(self):
        req = thread.request(self.root, 'design-02', 'owner', 'reviewer',
                             self.input, 'ask.md')
        with self.assertRaises(HandoffError):
            thread.reply(self.root, 'reviewer', self.input, req, 'reply.md')
        with self.assertRaises(HandoffError):
            thread.request(self.root, 'design-03', 'owner', 'reviewer',
                           'bad-revision', 'ask.md')

    def test_invalid_paths_and_thread_rejected(self):
        with self.assertRaises(HandoffError):
            thread.request(self.root, '../audit', 'owner', 'reviewer',
                           self.input, 'ask.md')
        with self.assertRaises(HandoffError):
            thread.read_request(self.root, self.input, '../ask.md')

    def test_request_tamper_detected(self):
        req = thread.request(self.root, 'design-04', 'owner', 'reviewer', self.input, 'ask.md')
        path = self.root / req
        path.write_text(path.read_text().replace('Please propose', 'Dishonest change'))
        self.git('add', req)
        self.git('commit', '-qm', 'tampered')
        with self.assertRaises(HandoffError):
            thread.read_request(self.root, self.git('rev-parse', 'HEAD'), req)


if __name__ == '__main__':
    unittest.main()
