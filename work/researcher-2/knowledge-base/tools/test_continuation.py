"""Intake safety and real role-isolated tool portability, not agent execution."""
import io,json,os,subprocess,sys,tarfile,tempfile,unittest
from pathlib import Path
from bootstrap_agent import archive_files,intake,PREFIX
from observe_agent_returns import validate_return
R=Path('work/researcher-2/knowledge-base')
def tarblob(name,symlink=False):
 b=io.BytesIO()
 with tarfile.open(fileobj=b,mode='w') as t:
  m=tarfile.TarInfo(name)
  if symlink:m.type=tarfile.SYMTYPE;m.linkname='/tmp/outside'
  else:m.size=1
  t.addfile(m,None if symlink else io.BytesIO(b'x'))
 return b.getvalue()
class IntakeTests(unittest.TestCase):
 def setUp(self):
  Path('.cache').mkdir(exist_ok=True);self.temp=tempfile.TemporaryDirectory(prefix='r2-intake-tests-',dir='.cache');self.root=Path(self.temp.name)
 def tearDown(self):self.temp.cleanup()
 def test_reject_traversal(self):
  with self.assertRaises(ValueError):archive_files(tarblob(PREFIX+'../../escape'))
 def test_reject_symlink(self):
  with self.assertRaises(ValueError):archive_files(tarblob(PREFIX+'link',True))
 def test_reject_unexpected_prefix(self):
  with self.assertRaises(ValueError):archive_files(tarblob('other/file'))
 def test_dry_run_no_writes(self):
  target=self.root/'dry';d=intake('HEAD','auditor-1',False,str(target));self.assertEqual(d['state'],'DRY_RUN_NO_FILES_WRITTEN');self.assertFalse(target.exists())
 def test_materialize_and_resume_preserves_run(self):
  target=self.root/'role';d=intake('HEAD','auditor-1',True,str(target));run=Path(d['run_root']);(run/'agent-note.txt').write_text('real work placeholder in disposable test only')
  d2=intake('HEAD','auditor-1',True,str(target));self.assertFalse(d2['run_created']);self.assertTrue((run/'agent-note.txt').exists())
 def test_snapshot_conflict_not_overwritten(self):
  target=self.root/'role';d=intake('HEAD','auditor-1',True,str(target));p=next(Path(d['snapshot']).rglob('*.md'));p.write_text('changed')
  with self.assertRaises(ValueError):intake('HEAD','auditor-1',True,str(target))
  self.assertEqual(p.read_text(),'changed')
 def test_return_role_and_state_validation(self):
  d={'role':'auditor-1','status':'WORKING','input_commit':'a'*40,'scope':'fixture','artifacts':[],'checks':[],'findings':[],'next_actions':[]}
  self.assertEqual(validate_return(d,'auditor-1'),[]);self.assertTrue(validate_return(d,'auditor-2'))
 def test_completion_requires_artifact(self):
  d={'role':'auditor-1','status':'COMPLETED_WITH_LIMITS','input_commit':'a'*40,'scope':'fixture','artifacts':[],'checks':[],'findings':[],'next_actions':[]}
  self.assertIn('completion without artifacts',validate_return(d,'auditor-1'))
 def test_actual_tools_write_to_run_not_producer(self):
  target=self.root/'tool-output';target.mkdir();cache=self.root/'index';env={**os.environ,'R2_KB_ROOT':str(target),'R2_KB_CACHE':str(cache)}
  before=(R/'prepared/pilot-v1/slice.json').read_bytes()
  subprocess.run([sys.executable,str(R/'tools/build_pilot.py')],env=env,check=True,capture_output=True)
  self.assertTrue((target/'prepared/pilot-v1/slice.json').is_file());self.assertTrue((cache/'pilot.sqlite').is_file());self.assertEqual(before,(R/'prepared/pilot-v1/slice.json').read_bytes())
  result=subprocess.run([sys.executable,str(R/'tools/search_local.py'),'Son AND Ganga','--topic','geography'],env=env,check=True,capture_output=True,text=True)
  self.assertIn('R2-PILOT-E011',[h['evidence_id'] for h in json.loads(result.stdout)['hits']])
if __name__=='__main__':unittest.main()
