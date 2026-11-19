import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest

TOOLS = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('coordination_routes', TOOLS / 'coordination.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

class RegisteredKiloRouteTests(unittest.TestCase):
    def test_registered_actors_can_read_inbox(self):
        for actor in ('kilo-aniket', 'kilo-antigravity'):
            self.assertEqual(c.parser().parse_args(['--actor', actor, 'inbox']).actor, actor)
    def test_distinct_mail_destinations_parse(self):
        for actor in ('kilo-aniket', 'kilo-antigravity'):
            args = c.parser().parse_args(['--actor','chief','send','--to',actor,'--subject','fixture','--body-file','fixture.txt'])
            self.assertEqual(args.to,actor)
    def test_proposed_session_is_not_registered_implicitly(self):
        self.assertNotIn('DEEPAI-GAP-QA-01',c.AGENTS)
        self.assertNotIn('DEEPAI-OPERATIONS-02',c.AGENTS)
    def test_scanner_help_exposes_registered_routes(self):
        out = subprocess.check_output([sys.executable,str(TOOLS/'check_remote_work.py'),'--help'],text=True)
        self.assertIn('kilo-aniket',out)
        self.assertIn('kilo-antigravity',out)

if __name__ == '__main__': unittest.main()
