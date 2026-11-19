import copy
import importlib.util
import json
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location('design',Path(__file__).with_name('check_design.py'))
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
class Tests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads(Path(__file__).with_name('EXAMPLE-DESIGN.json').read_text())
    def test_proposed_structure(self):self.assertEqual([],g.check(self.d))
    def test_approval_not_invented(self):
        self.d['status']='DESIGN_APPROVED';self.assertTrue(g.check(self.d))
    def test_duplicate_ids(self):
        self.d['nodes'].append(copy.deepcopy(self.d['nodes'][0]));self.assertTrue(g.check(self.d))
    def test_missing_child(self):
        self.d['nodes'][0]['children'].append('absent');self.assertTrue(g.check(self.d))
    def test_unknown_goal(self):
        self.d['blocks'][0]['goals']=['unknown'];self.assertTrue(g.check(self.d))
    def test_orphan_block(self):
        self.d['blocks'][0]['node_id']='unknown';self.assertTrue(g.check(self.d))
    def test_fiction_needs_label(self):
        self.d['blocks'][0]['spec']['learner_label']='';self.assertTrue(g.check(self.d))
    def test_current_needs_date(self):
        self.d['blocks'][0]['type']='current_context';self.assertTrue(g.check(self.d))
    def test_visual_needs_equivalent(self):
        self.d['representations'][0]['text_equivalent']='';self.assertTrue(g.check(self.d))
    def test_prerequisite_cycle(self):
        self.d['nodes'][0]['prerequisites']=[self.d['nodes'][1]['id']]
        self.d['nodes'][1]['prerequisites']=[self.d['nodes'][0]['id']]
        self.assertTrue(g.check(self.d))
    def test_missing_data_definition(self):
        self.d['blocks'][0]['type']='table';self.assertTrue(g.check(self.d))
    def test_source_pending_not_ready(self):
        self.d['claims']=[{'id':'claim','statement':'fixture','source_id':'source','status':'PENDING'}]
        self.d['sources']=[{'id':'source','status':'PENDING'}]
        self.d['status']='DESIGN_APPROVED';self.assertTrue(g.check(self.d))
if __name__=='__main__':unittest.main()
