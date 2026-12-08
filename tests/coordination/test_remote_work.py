import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('remote_work', Path(__file__).resolve().parents[2] / 'tools/coordination/check_remote_work.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class RemoteWorkTests(unittest.TestCase):
    def test_receiver_ack_prevents_false_unread(self):
        a = {'mail': {'id':'a', 'ack':None}}
        b = {'mail': {'id':'a', 'ack':{'actor':'auditor3'}}}
        self.assertTrue(m.reconcile([a,b])[0]['mail']['ack'])
        self.assertTrue(m.reconcile([b,a])[0]['mail']['ack'])
    def test_fetch_errors_are_not_empty_success(self):
        with patch.object(m, 'git', side_effect=RuntimeError('offline')):
            result = m.scan('auditor3')
        self.assertEqual(len(result['errors']), 2)
        self.assertEqual(result['pool'], [])
    def test_no_write_commands(self):
        calls = []
        def fake(*args):
            calls.append(args)
            if args[0] == 'rev-parse': return 'abc\n'
            return ''
        with patch.object(m, 'git', side_effect=fake): m.scan('auditor3')
        self.assertTrue(any(c[0] == 'fetch' for c in calls))
        self.assertFalse(any(c[0] in ('merge','checkout','commit','push') for c in calls))

if __name__ == '__main__': unittest.main()
