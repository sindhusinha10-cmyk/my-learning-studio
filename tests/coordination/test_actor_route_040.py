"""Compatibility with actual Chief-published actor registration; no wake/identity proof."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[2]
s=importlib.util.spec_from_file_location('route040',ROOT/'tools/coordination/coordination.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class RouteTests(unittest.TestCase):
    def test_new_named_actor_choices(self):
        for actor in ['deepai-aniket','deepai-rakesh','kilo-aniket-service']:self.assertIn(actor,m.AGENTS)
    def test_registered_send_and_real_receiver_ack(self):
        with tempfile.TemporaryDirectory()as d:
            r=Path(d);config={'agents':list(m.AGENTS),'authority':['chief'],'reviewers':['chief']};(r/'config.json').write_text(json.dumps(config));body=r/'body.txt';body.write_text('actual bounded test fixture, not real invocation')
            a=m.parser().parse_args(['--root',str(r),'--actor','researcher2','send','--to','deepai-aniket','--subject','fixture','--body-file',str(body)]);mail=m.run(a);self.assertEqual(mail['to'],'deepai-aniket');self.assertIsNone(mail['ack'])
            a=m.parser().parse_args(['--root',str(r),'--actor','deepai-aniket','ack',mail['id'],'--evidence','fixture receipt']);self.assertEqual(m.run(a)['ack']['actor'],'deepai-aniket')
    def test_parser_admission_not_registration(self):
        with tempfile.TemporaryDirectory()as d:
            r=Path(d);(r/'config.json').write_text(json.dumps({'agents':['researcher2'],'authority':[],'reviewers':[]}));body=r/'b';body.write_text('fixture')
            a=m.parser().parse_args(['--root',str(r),'--actor','researcher2','send','--to','deepai-aniket','--subject','fixture','--body-file',str(body)])
            with self.assertRaisesRegex(ValueError,'Recipient not registered'):m.run(a)
if __name__=='__main__':unittest.main()
