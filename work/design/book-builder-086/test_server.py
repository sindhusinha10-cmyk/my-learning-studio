import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer

spec = importlib.util.spec_from_file_location('workshop086', Path(__file__).with_name('server.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class Tests(unittest.TestCase):
    def test_review_and_lock_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            m.STATE = Path(tmp) / 'decisions.json'
            srv = ThreadingHTTPServer(('127.0.0.1', 0), m.Handler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            base = 'http://127.0.0.1:%s' % srv.server_port
            def call(route, body=None, headers=None):
                req = Request(base + route, data=json.dumps(body).encode() if body is not None else None,
                              headers={'Content-Type': 'application/json', **(headers or {})})
                try:
                    with urlopen(req) as r: return r.status, json.load(r)
                except HTTPError as e: return e.code, json.load(e)
            def payload(a, rev=0): return {'answers': a, 'revision': rev, 'modelHash': m.MODEL['contentHash']}
            def a(choice): return {'choice': choice, 'custom': ''}
            try:
                self.assertEqual(call('/api/state')[1]['revision'], 0)
                self.assertEqual(call('/api/save', {'answers': {}, 'revision': 0})[0], 400)
                self.assertEqual(call('/api/lock', payload({}))[0], 400)
                self.assertEqual(call('/api/save', payload({'bogus': a('bad')}))[0], 400)
                self.assertEqual(call('/api/save', payload({}), {'Sec-Fetch-Site': 'cross-site'})[0], 403)
                approvals = {'review-final': a('Approve this assembled example version')}
                self.assertEqual(call('/api/save', payload(approvals))[0], 400)
                approvals.update({'review-skeleton': a('Approve this example skeleton'), 'review-placement': a('Approve this example placement'), 'review-text': a('Approve this example text version'), 'visual-choice': a('vertical'),
                                  'review-svg': a('Approve selected example SVG bundle'),
                                  'review-images': a('Request meaningful sourced images before approval')})
                self.assertEqual(call('/api/save', payload(approvals))[0], 400)
                approvals['review-images'] = a('Accept no raster images for this example')
                code, result = call('/api/save', payload(approvals))
                self.assertEqual(code, 200)
                self.assertEqual(result['artifactBindings']['selectedAsset'], 'vertical')
                self.assertEqual(result['artifactBindings']['productionAcceptance'], 'BLOCKED')
                self.assertEqual(len(result['artifactBindings']['assembledHash']), 64)
                self.assertEqual(call('/api/save', payload(approvals))[0], 409)
                all_answers = {q['id']: a(q['options'][0]) for q in m.QUESTIONS}
                code, result = call('/api/lock', payload(all_answers, 1))
                self.assertEqual(code, 200)
                self.assertTrue(result['locked'])
                self.assertEqual(call('/api/save', payload(all_answers, 2))[0], 409)
                self.assertEqual(call('/api/export')[1]['answers'], all_answers)
                self.assertEqual(call('/../../.git/config')[0], 404)
                self.assertEqual(call('/api/production-accept', {})[0], 404)
                self.assertEqual(len(list(Path(tmp).glob('revision-*.json'))), 2)
            finally:
                srv.shutdown()
                srv.server_close()

if __name__ == '__main__': unittest.main()
