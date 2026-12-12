import importlib.util
from pathlib import Path
import threading
import unittest
from unittest.mock import patch
from urllib.request import urlopen
from urllib.error import HTTPError

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('desk', HERE / 'server.py')
desk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(desk)

class Tests(unittest.TestCase):
    def test_missing_ref_does_not_invent_activity(self):
        with patch.object(desk, 'git_text', return_value=None):
            data = desk.snapshot()
        self.assertIsNone(data['revision'])
        self.assertFalse(data['automatic_resume'])
        self.assertTrue(all(r['state'] == 'NOT_FOUND' for r in data['records']))

    def test_snapshot_is_revision_bound(self):
        def fake(*args):
            return 'a' * 40 if args[0] == 'rev-parse' else '<script>not executable</script>'
        with patch.object(desk, 'git_text', side_effect=fake):
            data = desk.snapshot()
        self.assertEqual(data['revision'], 'a' * 40)
        self.assertEqual(len(data['records']), 10)
        self.assertEqual(data['records'][0]['text'], '<script>not executable</script>')

    def test_http_allowlist(self):
        server = desk.ThreadingHTTPServer(('127.0.0.1', 0), desk.Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f'http://127.0.0.1:{server.server_port}'
            with urlopen(base + '/') as response:
                self.assertIn(b'textContent', response.read())
            with urlopen(base + '/api/prompt') as response:
                self.assertIn(b'MANUAL_RESUME_REQUIRED', response.read())
            with self.assertRaises(HTTPError) as exc:
                urlopen(base + '/../../AGENTS.md')
            self.assertEqual(exc.exception.code, 404)
        finally:
            server.shutdown(); server.server_close(); thread.join()

    def test_protocol_constraints(self):
        text = (HERE / 'AUDITOR3-CONTINUITY-PROTOCOL.md').read_text()
        self.assertGreaterEqual(len(text.splitlines()), 1000)
        for p in HERE.iterdir():
            if p.is_file() and p.suffix in ('.py', '.md', '.html'):
                self.assertFalse(any(c in p.read_text() for c in ('\u2013', '\u2014')), p)

if __name__ == '__main__':
    unittest.main()
