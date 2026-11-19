import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('observer', HERE / 'observe_replies.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class Tests(unittest.TestCase):
    def setUp(self):
        self.item = {'request_id': 'REQ-X', 'challenge': 'UNIQUE-X', 'recipient': 'x', 'reply_paths': ['reply.md']}
    def test_exact_record(self):
        self.assertTrue(m.matches('REPLY_TO: REQ-X\nCHALLENGE: UNIQUE-X\nSTATUS: ACK\n', self.item))
    def test_old_generic_ack_not_enough(self):
        self.assertFalse(m.matches('STATUS: ACK\nI am ready', self.item))
    def test_split_records_not_enough(self):
        self.assertFalse(m.matches('## Request\nREQ-X\nUNIQUE-X\n## Old reply\nSTATUS: ACK', self.item))
    def test_missing_ref(self):
        with patch.object(m, 'git', return_value=(1, '')):
            result = m.scan([self.item])
        self.assertEqual(result['matches'], {})
        self.assertTrue(all(v == 'REF_UNAVAILABLE' for v in result['refs'].values()))
    def test_no_forbidden_dashes(self):
        for p in HERE.rglob('*'):
            if p.is_file() and p.suffix in ('.py', '.md', '.json'):
                self.assertFalse(any(c in p.read_text() for c in ('\u2013', '\u2014')), p)

if __name__ == '__main__':
    unittest.main()
