"""Deterministic artifact checks, not historical verification or browser tests."""
import json,unittest,datetime
from pathlib import Path
P=Path(__file__).parent
D=json.loads((P/'data.json').read_text())
def validate(c):
 required=['id','chapter','topic','leaf','headings','questions','evidence','beats','nodes','prompt','takeaway','bridge']
 if not all(c.get(k) for k in required): return False
 return len(c['nodes'])==4 and all(len(q)==2 and all(q) for q in c['questions']) and all(len(e)==4 and e[3] != 'VERIFIED' for e in c['evidence'])
class PacketTests(unittest.TestCase):
 def test_subjects(self): self.assertEqual({x['id'] for x in D},{'polity','ancient','modern','economics','english'})
 def test_unique(self): self.assertEqual(len({x['id'] for x in D}),len(D))
 def test_contract(self):
  for c in D:
   with self.subTest(c=c['id']):self.assertTrue(validate(c))
 def test_negative_missing_evidence(self):
  c=dict(D[0]);c['evidence']=[];self.assertFalse(validate(c))
 def test_negative_empty_topic(self):
  c=dict(D[0]);c['topic']='';self.assertFalse(validate(c))
 def test_negative_false_verification(self):
  c=dict(D[0]);c['evidence']=[['X','Title only','No locator','VERIFIED']];self.assertFalse(validate(c))
 def test_arithmetic(self):self.assertEqual(sum([100,160-100,240-160]),240);self.assertEqual(sum([100,160,240]),500)
 def test_static_assets_exist(self):
  for f in ['index.html','app.js','style.css','data.json']:self.assertTrue((P/f).is_file())
 def test_no_external_runtime(self):
  t=(P/'index.html').read_text();self.assertNotIn('https://',t);self.assertNotIn('http://',t)
 def test_local_punctuation(self):
  for f in ['data.json','index.html','app.js','style.css']:
   t=(P/f).read_text();self.assertFalse(any(ch in t for ch in ['\u2014','\u2013']))
if __name__=='__main__':
 s=unittest.defaultTestLoader.loadTestsFromTestCase(PacketTests);r=unittest.TextTestRunner(verbosity=2).run(s)
 report={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':'python poc/learning-studio/test_poc.py','tests_run':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'status':'PASS' if r.wasSuccessful() else 'FAIL','scope':'Packet structure, negative fixtures, illustrative arithmetic and local asset checks only. No browser or historical/source verification.'}
 (P/'test-results.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(not r.wasSuccessful())
