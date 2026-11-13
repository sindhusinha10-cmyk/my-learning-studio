import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, MagicMock
import chapter_handoff as flow


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.source = self.root / 'input.md'
        self.source.write_text('source content\n')
        self.part1 = self.root / 'one.md'
        self.part1.write_text('First finding\n')
        self.part2 = self.root / 'two.md'
        self.part2.write_text('Second finding\n')
        self.task = self.root / 'polity-New/05-communication/threads/next-steps/task-1'
        self.patch_git = patch('chapter_handoff.git', side_effect=lambda root, *args: {
            ('branch', '--show-current'): 'session-branch',
            ('rev-parse', 'HEAD'): 'a' * 40,
            ('remote', 'get-url', 'origin'): 'https://github.com/example/repo.git'
        }[args])
        self.patch_git.start()
        self.patch_sub = patch('chapter_handoff.subprocess.run', return_value=MagicMock(returncode=0, stdout=b'source content\n'))
        self.patch_sub.start()

    def tearDown(self):
        self.patch_git.stop()
        self.patch_sub.stop()
        self.tmp.cleanup()

    def create(self, **overrides):
        values = dict(task_id='task-1', subject='polity', chapter='01A', owner='owner',
                      recipient='researcher', mode='manual', objective='Check sources',
                      inputs=['input.md'])
        values.update(overrides)
        return flow.create_task(self.root, self.task, **values)

    def test_manual_prompt_records_commit_and_branch(self):
        self.create()
        text = (self.task / 'prompt.md').read_text()
        self.assertIn('Requester branch: session-branch', text)
        self.assertIn('Input commit: ' + 'a' * 40, text)
        self.assertIn('prepared, not sent', text)
        self.assertIn('none (manual response', text)

    def test_branch_mode_requires_actual_assignment(self):
        with self.assertRaises(flow.HandoffError):
            self.create(mode='branch')
        self.create(mode='branch', recipient_branch='assigned-branch')
        self.assertIn('Recipient branch: assigned-branch', (self.task / 'prompt.md').read_text())

    def test_invalid_location_and_traversal_fail(self):
        with self.assertRaises(flow.HandoffError):
            flow.create_task(self.root, self.root / 'polity/audit/no', task_id='x',
                             subject='polity', chapter='01A', owner='o', recipient='r',
                             mode='manual', objective='check', inputs=['input.md'])
        with self.assertRaises(flow.HandoffError):
            self.create(inputs=['../outside'])

    def test_multipart_out_of_order_and_no_early_assembly(self):
        self.create()
        flow.receive_part(self.root, self.task, self.part2, 2, 2)
        with self.assertRaises(flow.HandoffError):
            flow.assemble(self.root, self.task)
        flow.receive_part(self.root, self.task, self.part1, 1, 2)
        text = flow.assemble(self.root, self.task).read_text()
        self.assertLess(text.index('First finding'), text.index('Second finding'))
        with self.assertRaises(flow.HandoffError):
            flow.assemble(self.root, self.task)

    def test_duplicate_and_inconsistent_totals_rejected(self):
        self.create()
        flow.receive_part(self.root, self.task, self.part1, 1, 2)
        with self.assertRaises(flow.HandoffError):
            flow.receive_part(self.root, self.task, self.part1, 1, 2)
        with self.assertRaises(flow.HandoffError):
            flow.receive_part(self.root, self.task, self.part2, 2, 3)

    def test_tampered_part_detected(self):
        self.create()
        flow.receive_part(self.root, self.task, self.part1, 1, 1)
        (self.task / 'returns/part-001.md').write_text('modified')
        with self.assertRaises(flow.HandoffError):
            flow.assemble(self.root, self.task)

    def test_symlink_return_escape_is_rejected(self):
        self.create()
        (self.task / 'returns').symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(flow.HandoffError):
            flow.receive_part(self.root, self.task, self.part1, 1, 1)

    def test_credential_remote_rejected(self):
        with patch('chapter_handoff.git', side_effect=lambda root, *args:
                   'https://user:secret@example.test/repo.git' if args[0] == 'remote' else 'x'):
            with self.assertRaises(flow.HandoffError):
                self.create()

    def test_untracked_input_is_not_claimed_available_in_git(self):
        with patch('chapter_handoff.subprocess.run', return_value=MagicMock(returncode=1)):
            self.create()
        info = json.loads((self.task / 'task.json').read_text())
        self.assertFalse(info['inputs'][0]['tracked'])
        self.assertIn('worktree only or changed', (self.task / 'prompt.md').read_text())


if __name__ == '__main__':
    unittest.main()
