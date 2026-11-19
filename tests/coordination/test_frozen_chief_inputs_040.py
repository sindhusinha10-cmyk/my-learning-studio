"""Git input identity checks, not source/teaching/dispatch acceptance."""
from pathlib import Path
import copy
import importlib.util
import json
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools/coordination'))
import freeze_chief_inputs_040 as m
REG=json.loads((ROOT/'work/design/chief-execution-040/TOPIC-REGISTER.json').read_text())
REV=REG['input_revision']
class FrozenInputTests(unittest.TestCase):
    def test_same_frozen_commit_matches(self):self.assertFalse(m.verify(REG,REV)['failures'])
    def test_byte_match_is_not_execution_approval(self):
        self.assertEqual(m.verify(REG,REV)['status'],'INPUT_BYTES_MATCH_NOT_EXECUTION_APPROVAL')
    def test_older_r2_worktree_fails_closed(self):
        c=next(c for c in REG['chapters']if c['chapter_id']=='H17')
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/c['path'];path.parent.mkdir(parents=True);path.write_bytes(m.git('show','e9baf452:'+c['path']))
            r=m.verify(REG,REV,'H17',Path(d));self.assertEqual(r['status'],'STOP_AFFECTED_DISPATCH');self.assertTrue(any(f['reason']=='WORKTREE_MISSING_OR_DIRTY_INPUT'for f in r['failures']))
    def test_old_revision_hash_fails_closed(self):
        r=m.verify(REG,'e9baf452','H17');self.assertEqual(r['status'],'STOP_AFFECTED_DISPATCH');self.assertEqual(r['failures'][0]['reason'],'TARGET_HASH_MISMATCH')
    def test_renamed_paths_fail_on_old_revision(self):
        self.assertEqual(m.verify(REG,'e9baf452','H25')['failures'][0]['reason'],'TARGET_PATH_MISSING')
    def test_refreeze_deterministic(self):self.assertEqual(m.freeze(REV),REG)
    def test_renamed_paths_preserved(self):
        c={c['chapter_id']:c for c in REG['chapters']};self.assertTrue(c['H25']['path'].endswith('25-major-dynasties-of-madhya-pradesh.html'));self.assertEqual(len(c['H17']['topics']),33)
    def test_tampered_sha_rejected(self):
        r=copy.deepcopy(REG);r['chapters'][0]['manuscript_sha256']='0'*64
        with self.assertRaises(ValueError):m.verify(r,REV,'H01')
    def test_tampered_headings_rejected(self):
        r=copy.deepcopy(REG);r['chapters'][0]['topics'][0]['raw_heading']='invented'
        with self.assertRaises(ValueError):m.verify(r,REV,'H01')
    def test_mixed_revision_rejected(self):
        r=copy.deepcopy(REG);r['chapters'][0]['input_revision']='e9baf452'
        with self.assertRaises(ValueError):m.verify(r,REV,'H01')
    def test_unrecognized_chapter_rejected(self):
        with self.assertRaises(ValueError):m.verify(REG,REV,'H99')
    def test_unsafe_ref_rejected(self):
        with self.assertRaises(ValueError):m.revision('--help')
    def test_unsafe_path_rejected(self):
        r=copy.deepcopy(REG);r['chapters'][0]['path']='history/book/src/../../../secret.html'
        with self.assertRaises(ValueError):m.verify(r,REV,'H01')
    def test_missing_worktree_stops(self):
        with tempfile.TemporaryDirectory() as d:self.assertEqual(m.verify(REG,REV,'H01',Path(d))['status'],'STOP_AFFECTED_DISPATCH')
    def test_no_implicit_worktree_proof(self):self.assertIn('NOT_CHECKED',m.verify(REG,REV,'H01')['worktree_checked'])
if __name__=='__main__':unittest.main()
