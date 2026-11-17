"""Producer regressions derived from Auditor3 findings; not independent acceptance."""
import copy,json,os,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
from validate_slice import validate
from test_validate_slice import fixture,SID,PID
from search_local import search
ROOT=Path(__file__).resolve().parents[1]
class ReviewRepairs(unittest.TestCase):
 def test_missing_source_hash_rejected(self):
  d=fixture();del d['sources'][0]['sha256'];self.assertTrue(any('sha256' in e for e in validate(d)))
 def test_extra_page_outside_scope_rejected(self):
  d=fixture();d['sources'][0]['pages']=2;d['pages'].append({'page_id':SID+':PDF:2','source_id':SID,'pdf_page':2,'printed_label':None,'disposition':'DEFERRED','modalities':[],'evidence_ids':[],'issue':'fixture'})
  self.assertTrue(any('outside declared scope' in e for e in validate(d)))
 def test_id_remap_rejected_even_with_links_updated(self):
  d=fixture();d['pages'][0]['page_id']='SILENT-REMAP';d['evidence'][0]['page_ids']=['SILENT-REMAP'];self.assertTrue(any('ID/location mismatch' in e for e in validate(d)))
 def test_dangling_included_destination_rejected(self):
  d=fixture();d['coverage'][0]['destination']='NO-SUCH-CLAIM';self.assertTrue(any('included destination not declared' in e for e in validate(d)))
 def test_explicit_section_destination_supported(self):
  d=fixture();d['coverage'][0]['destination']='SECTION';d['destinations']=[{'destination_id':'SECTION','kind':'dossier_section'}];self.assertEqual(validate(d),[])
 def test_source_hash_id_disagreement_rejected(self):
  d=fixture();d['sources'][0]['sha256']='b'*64;self.assertTrue(any('ID/hash mismatch' in e for e in validate(d)))
 def test_all_visible_auditor_queries_strictly_match_expected(self):
  f=ROOT/'review-round-1/evidence/AUDITOR3-QUERY-FIXTURE.jsonl'
  for l in f.read_text().splitlines():
   q=json.loads(l)
   with self.subTest(query=q['query_id']):self.assertEqual(set(x['evidence_id'] for x in search(q['query'],q['topic'])['hits']),set(q['expected_evidence_ids']))
 def test_punctuation_is_not_raw_fts_grammar(self):
  for q in ['Forty-second Amendment, section 2?','???','"Tantia Bhil"','title:unmatched [ *','"unclosed']:
   with self.subTest(q=q):self.assertIsInstance(search(q)['hits'],list)
 def test_pilot_harness_survives_absent_discovery(self):
  with tempfile.TemporaryDirectory(dir='.cache') as td:
   root=Path(td);cache=root/'cache';cache.mkdir();shutil.copy2(Path(os.environ.get('R2_KB_CACHE','.cache/r2-knowledge'))/'pilot.sqlite',cache/'pilot.sqlite')
   env={**os.environ,'R2_KB_ROOT':str(root),'R2_KB_CACHE':str(cache),'R2_RETRIEVAL_RESULT_FILE':'pilot-only.json'}
   p=subprocess.run([sys.executable,str(ROOT/'tools/test_retrieval.py')],env=env,capture_output=True,text=True);self.assertEqual(p.returncode,0,p.stderr)
   d=json.loads((root/'evidence/pilot-only.json').read_text());self.assertEqual(len(d['queries']),15);self.assertTrue(all(x['status']=='NOT_RUN_INDEX_ABSENT' for x in d['discovery_probes']))
if __name__=='__main__':unittest.main(verbosity=2)
