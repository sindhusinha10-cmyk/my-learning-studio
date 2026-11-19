import copy
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('gate', Path(__file__).with_name('check_gate.py'))
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        def save(name, text):
            (self.root / name).write_text(text)
            return {'path': name, 'sha256': hashlib.sha256(text.encode()).hexdigest()}
        self.art = save('reader.html', '<main><h1>History</h1><p>TEST FIXTURE ONLY.</p></main>')
        ev = save('fixture-evidence.md', 'SYNTHETIC TEST DATA, NOT A REAL REVIEW.')
        self.m = {'schema_version': 1, 'chapter_id': 'FIXTURE', 'author': 'author',
                  'artifact': self.art, 'open_essential_defects': [],
                  'progression': 'APPROVE_PROMOTION'}
        for k in ['source_map','coverage_map','blueprint','revision_companion','rubric','promotion_decision']:
            self.m[k] = ev
        self.m['pipeline'] = {k: {'status':'COMPLETE','actor':'fixture', 'evidence':ev}
          for k in ['extraction','gap_research','blueprint_review','assembly','forensic_audit']}
        self.m['phases'] = {k:{'status':'PASS','question_refs':['fixture question'], 'evidence':ev}
                            for k in gate.PHASES}
        self.m['reviews'] = [{'lane':k,'verdict':'PASS','reviewer':'independent-fixture',
          'artifact_sha256':self.art['sha256'],'evidence':ev,'inputs':[ev]}
          for k in ['source','teaching','technical','forensic']]
        self.m['tests'] = {k:{'status':'PASS','artifact_sha256':self.art['sha256'],'evidence':ev}
          for k in ['source','teaching_transfer','rendering','accessibility','print','build']}
    def test_complete_synthetic_record(self):
        self.assertEqual([], gate.check(self.root, self.m))
    def test_missing_lane(self):
        self.m['reviews'].pop()
        self.assertTrue(gate.check(self.root,self.m))
    def test_self_review(self):
        self.m['reviews'][0]['reviewer']='author'
        self.assertTrue(gate.check(self.root,self.m))
    def test_stale_inputs(self):
        (self.root/'fixture-evidence.md').write_text('changed')
        self.assertTrue(gate.check(self.root,self.m))
    def test_template_boxes(self):
        text='<main><div class="phase-trigger">Text</div></main>'
        (self.root/'reader.html').write_text(text)
        digest=hashlib.sha256(text.encode()).hexdigest()
        self.m['artifact']['sha256']=digest
        self.assertTrue(any('phase-box' in e for e in gate.check(self.root,self.m)))
    def test_renamed_template_heading(self):
        (self.root/'reader.html').write_text('<h2>Exam Trap</h2>')
        self.assertTrue(any('heading' in e for e in gate.check(self.root,self.m)))
    def test_failed_test_not_compensated_by_score(self):
        self.m['score']=100
        self.m['tests']['print']['status']='NOT_RUN'
        self.assertTrue(gate.check(self.root,self.m))
    def test_traversal(self):
        self.m['blueprint']={'path':'../outside','sha256':'x'}
        self.assertTrue(gate.check(self.root,self.m))
    def test_future_feedback_honest(self):
        self.m['phases']['P15'].update(status='PENDING_POST_RELEASE',reason='No real learner yet')
        self.assertEqual([],gate.check(self.root,self.m))
    def test_stale_review(self):
        self.m['reviews'][0]['artifact_sha256']='old'
        self.assertTrue(gate.check(self.root,self.m))
    def test_missing_pipeline(self):
        del self.m['pipeline']['gap_research']
        self.assertTrue(gate.check(self.root,self.m))
    def test_missing_phase(self):
        del self.m['phases']['P5']
        self.assertTrue(gate.check(self.root,self.m))

if __name__ == '__main__': unittest.main()
