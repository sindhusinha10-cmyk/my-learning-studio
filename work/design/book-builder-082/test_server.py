import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer

spec = importlib.util.spec_from_file_location('workshop', Path(__file__).with_name('server.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class Tests(unittest.TestCase):
    def test_full_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            m.STATE = Path(tmp) / 'decisions.json'
            srv = ThreadingHTTPServer(('127.0.0.1', 0), m.Handler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            base = 'http://127.0.0.1:%s' % srv.server_port
            def call(path, body=None):
                req = Request(base + path, data=json.dumps(body).encode() if body is not None else None,
                              headers={'Content-Type': 'application/json'})
                try:
                    with urlopen(req) as r: return r.status, json.load(r)
                except HTTPError as e: return e.code, json.load(e)
            try:
                self.assertEqual(call('/api/state')[1]['revision'], 0)
                self.assertEqual(call('/api/lock', {'answers': {}, 'revision': 0})[0], 400)
                self.assertEqual(call('/api/save', {'answers': {'bogus': {}}, 'revision': 0})[0], 400)
                self.assertEqual(call('/api/save', {'answers': {}, 'revision': 0})[0], 200)
                self.assertEqual(call('/api/save', {'answers': {}, 'revision': 0})[0], 409)
                answers = {q['id']: {'choice': 'custom', 'custom': 'Owner custom decision'} for q in m.QUESTIONS}
                code, result = call('/api/lock', {'answers': answers, 'revision': 1})
                self.assertEqual(code, 200)
                self.assertTrue(result['locked'])
                self.assertEqual(len(result['sha256']), 64)
                self.assertEqual(call('/api/save', {'answers': answers, 'revision': 2})[0], 409)
                self.assertEqual(call('/api/export')[1]['answers'], answers)
                self.assertEqual(call('/../../.git/config')[0], 404)
                self.assertEqual(len(list(Path(tmp).glob('revision-*.json'))), 2)
            finally:
                srv.shutdown()
                srv.server_close()

if __name__ == '__main__': unittest.main()
