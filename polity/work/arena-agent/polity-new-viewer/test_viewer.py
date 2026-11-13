import importlib.util
from pathlib import Path
import threading
import unittest
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('viewer', HERE / 'server.py')
viewer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(viewer)


class ViewerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = viewer.ThreadingHTTPServer(('127.0.0.1', 0), viewer.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = 'http://127.0.0.1:' + str(cls.server.server_address[1])

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def get(self, path):
        with urlopen(self.url + path, timeout=5) as response:
            return response.read().decode('utf-8')

    def test_manifest_counts_and_scopes(self):
        data = viewer.read_manifest()
        chapters = data['chapters']
        atoms = [a for chapter in chapters for a in chapter['subtopics']]
        html = self.get('/')
        self.assertIn(f'>{len(chapters)}</strong>', html)
        self.assertIn(f'>{len(atoms)}</strong>', html)
        self.assertIn('not proof of complete coverage', html)
        self.assertIn('not independently rerun', html)

    def test_real_blueprint_and_assignment_render_escaped(self):
        path = viewer.read_manifest()['chapters'][0]['output_path']
        html = self.get('/doc?path=' + quote(path, safe=''))
        self.assertIn(viewer.escape(path), html)
        self.assertIn('<pre>', html)
        self.assertIn('Prepared agent assignments', self.get('/'))
        self.assertIn('bounded 01B.4 research', self.get('/doc?path=' + quote(viewer.PACKET, safe='')))

    def test_rejects_unlisted_and_traversal(self):
        for path in ('/.git/config', '/doc?path=.git%2Fconfig', '/doc?path=..%2F..%2Fetc%2Fpasswd'):
            with self.subTest(path=path), self.assertRaises(HTTPError) as err:
                self.get(path)
            self.assertEqual(err.exception.code, 404)

    def test_svg_prototype_available(self):
        html = self.get('/prototype')
        self.assertIn('<svg', html)
        self.assertIn('Text equivalent', html)


if __name__ == '__main__':
    unittest.main()
