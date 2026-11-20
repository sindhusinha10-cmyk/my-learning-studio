"""Plan consistency only: not academic, visual, runtime or human acceptance."""
from pathlib import Path
import importlib.util
import json
import subprocess
import hashlib
import unittest
ROOT=Path(__file__).resolve().parents[2];PKG=ROOT/'work/design/topic-stories-043'
PLAN=json.loads((PKG/'TOPIC-STORY-RECIPES.json').read_text());BY={r['id']:r for r in PLAN['recipes']}
EX=json.loads((PKG/'H16-S5-PLANNING-EXAMPLE.json').read_text());IMG=json.loads((PKG/'IMAGE-STORY-CONTRACT.json').read_text())
s=importlib.util.spec_from_file_location('topic043coord',ROOT/'tools/coordination/coordination.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class TopicStoryTests(unittest.TestCase):
    def test_32_unique_recipes(self):self.assertEqual(len(BY),32);self.assertEqual(len(PLAN['recipes']),32)
    def test_all_groups(self):
        self.assertEqual({g:sum(r['group']==g for r in BY.values())for g in ['CONTENT','ENHANCEMENT','VISUAL','TESTING']},{'CONTENT':8,'ENHANCEMENT':6,'VISUAL':5,'TESTING':13})
    def test_story_contracts_complete_and_proposed(self):
        for r in BY.values():
            for k in ['user_story','create_when','scope','positive_acceptance','negative_acceptance','required_outputs','reviewer_lane','reuse_rules','not_applicable_rule']:self.assertTrue(r[k])
            self.assertEqual(r['pool_state_when_instantiated'],'PROPOSED');self.assertIsNone(r['assignee_when_instantiated'])
    def test_recipe_evidence_graph_is_valid_dag(self):
        def visit(key,trail):
            self.assertNotIn(key,trail)
            for p in BY[key]['prerequisite_recipes']:self.assertIn(p,BY);visit(p,trail+[key])
        for key in BY:visit(key,[])
    def test_existing_phase_order_preserved(self):self.assertEqual(PLAN['phase_receipts'],['P0','P1','P1.5','P2','P2.5','P3','P4','P5','P6','P7','P7.5','P8','P9','P10','P10.5','P11','P12','P13','P14','P15','P16'])
    def test_image_contract_matches_existing_13_fields(self):self.assertEqual(set(IMG['brief_fields']),set(m.IMAGE_FIELDS));self.assertEqual(len(IMG['brief_fields']),13);self.assertTrue(IMG['output_approval_is_separate_from_prompt_approval'])
    def test_generation_and_svg_routes_separate(self):
        self.assertIn('IMAGE-PRODUCE',IMG['branch_routes']['generated']);self.assertNotIn('IMAGE-PRODUCE',IMG['branch_routes']['SVG_or_map_or_existing']);self.assertIn('TEST-VISUAL',IMG['branch_routes']['SVG_or_map_or_existing'])
    def test_example_all_recipe_decisions_not_approvals(self):
        self.assertEqual(set(EX['recipe_decisions']),set(BY))
        for d in EX['recipe_decisions'].values():self.assertTrue(d['reason']);self.assertEqual(d['actual_approval'],'NOT_GRANTED')
    def test_example_source_identity_at_named_commit(self):
        raw=subprocess.check_output(['git','show',EX['input_revision']+':'+EX['path']],cwd=ROOT);self.assertEqual(hashlib.sha256(raw).hexdigest(),EX['sha256']);self.assertEqual(len(raw),EX['bytes'])
    def test_preview_tasks_not_in_pool_or_assigned(self):
        self.assertEqual(len(EX['preview_stories']),3)
        for d in EX['preview_stories']:
            self.assertEqual(d['state'],'PROPOSED');self.assertIsNone(d['assignee']);self.assertTrue(d['preview_only']);self.assertFalse((ROOT/'work/coordination-v1/data/stories'/ (d['id']+'.json')).exists());self.assertTrue(d['reuse_candidates'])
    def test_authored_docs_no_en_em_dashes(self):
        for p in PKG.glob('*'):
            if p.is_file():self.assertNotIn('\u2013',p.read_text());self.assertNotIn('\u2014',p.read_text())
if __name__=='__main__':unittest.main()
