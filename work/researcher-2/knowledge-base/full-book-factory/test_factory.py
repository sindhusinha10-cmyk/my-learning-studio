import hashlib,json,tempfile,unittest
from pathlib import Path
import pymupdf
from slice_source import inspect,pages_arg,write_local
ROOT=Path(__file__).resolve().parent
class FactoryChecks(unittest.TestCase):
 def setUp(self):
  Path('.cache').mkdir(exist_ok=True);self.t=tempfile.TemporaryDirectory(dir='.cache');self.root=Path(self.t.name)
  self.p=self.root/'source.pdf';d=pymupdf.open();page=d.new_page();page.insert_textbox(pymupdf.Rect(50,50,500,500),'This synthetic page supports only test data. '*9);d.new_page();d.save(self.p);d.close();self.sha=hashlib.sha256(self.p.read_bytes()).hexdigest()
 def tearDown(self):self.t.cleanup()
 def test_explicit_page_limits(self):
  self.assertEqual(pages_arg('1-3,5',20),[1,2,3,5])
  for q in ['0','3-1','1-500','1,1','1;cat','-1']:
   with self.subTest(q=q),self.assertRaises(ValueError):pages_arg(q,20)
 def test_hash_page_and_char_failures(self):
  for sha,pages,cap in [('0'*64,'1',60000),(self.sha,'3',60000),(self.sha,'1',10)]:
   with self.subTest(pages=pages,cap=cap),self.assertRaises(ValueError):inspect(self.p,sha,pages,max_chars=cap)
 def test_quality_gate_and_no_token_claim(self):
  report,text=inspect(self.p,self.sha,'2');self.assertEqual(report['quality_state'],'VISUAL_REVIEW_REQUIRED');self.assertIsNone(report['token_count'])
  with self.assertRaises(ValueError):write_local(report,text,self.root/'blank.md',True)
 def test_local_authorization_paths_and_immutability(self):
  report,text=inspect(self.p,self.sha,'1');self.assertEqual(report['quality_state'],'TEXT_PRESENT_STILL_UNREVIEWED')
  with self.assertRaises(ValueError):write_local(report,text,self.root/'x.md',False)
  with self.assertRaises(ValueError):write_local(report,text,'raw-for-git.md',True)
  out=self.root/'slice.md';write_local(report,text,out,True);self.assertTrue(out.exists())
  with self.assertRaises(FileExistsError):write_local(report,text,out,True)
 def test_roadmap_coverage_and_dag(self):
  d=json.loads((ROOT/'MODERN-HISTORY-28-ROADMAP.json').read_text());cs=d['chapters'];self.assertEqual(len(cs),28);self.assertEqual(len({c['chapter_id'] for c in cs}),28)
  seen=set()
  for c in cs:
   self.assertTrue(set(c['prerequisites'])<=seen);seen.add(c['chapter_id']);self.assertEqual(len(c['phase_states']),16)
   self.assertTrue(all(v=='NOT_RUN' for v in c['phase_states'].values()))
 def test_authored_zero_dashes(self):
  for p in ROOT.iterdir():
   if p.is_file() and p.suffix in {'.md','.py','.json'}:self.assertFalse(any(c in p.read_text() for c in ['\u2013','\u2014']),p.name)
if __name__=='__main__':unittest.main(verbosity=2)
