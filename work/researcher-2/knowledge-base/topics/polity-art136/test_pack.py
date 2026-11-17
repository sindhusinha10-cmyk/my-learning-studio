import hashlib,json,tempfile,unittest,xml.etree.ElementTree as ET
from pathlib import Path
from use_pack import ROOT,verify,load,build,search
class Article136Pack(unittest.TestCase):
 def test_source_hashes_and_bidirectional_page_links(self):self.assertEqual(verify()['authored_evidence_units'],15)
 def test_all_three_used_sources_and_excluded_input(self):
  self.assertEqual({l['source_key'] for e in load('evidence.json') for l in e['locators']},{'COI','LAX','BASU'})
  excluded=load('excluded-inputs.json')[0]
  self.assertEqual(hashlib.sha256(Path(excluded['path']).read_bytes()).hexdigest(),excluded['sha256'])
  self.assertEqual(excluded['disposition'],'EXCLUDED_AS_PANDEY_COMMENTARY')
  self.assertNotIn(excluded['sha256'],{s['sha256'] for s in load('sources.json')})
 def test_no_whole_source_or_official_host_approval(self):
  self.assertTrue(all(c['status']=='PARTIAL_TOPIC_SELECTION' for c in load('coverage.json')))
  coi=next(s for s in load('sources.json') if s['key']=='COI')
  self.assertIn('NOT_OFFICIAL_HOST_AUTHENTICATED',coi['authority_status'])
  self.assertTrue(all(e['qualification'] and not e['raw_export'] for e in load('evidence.json')))
 def test_xml_accessibility_no_script(self):
  r=ET.parse(ROOT/'leave-route.svg').getroot();self.assertEqual(r.attrib['viewBox'],'0 0 1080 820')
  ids={x.attrib.get('id') for x in r.iter()};self.assertTrue(set(r.attrib['aria-labelledby'].split())<=ids)
  self.assertFalse(any(x.tag.endswith('script') for x in r.iter()))
  self.assertIn('fill="black"',(ROOT/'leave-route.svg').read_text())
 def test_keyword_rebuild_positive_negative_and_punctuation(self):
  with tempfile.TemporaryDirectory() as td:
   p=build(Path(td)/'topic.sqlite')
   for q,want in [('discretionary',{'A136-E01','A136-E03'}),('Armed Forces',{'A136-E09'}),('interlocutory',{'A136-E08'}),('residuary',{'A136-E11'}),('merger',{'A136-E15'})]:
    with self.subTest(query=q):self.assertTrue(want<={x['evidence_id'] for x in search(q,p)})
   for q in ['quasar','???','"Tantia Bhil"','section:136?','"unclosed']:
    with self.subTest(query=q):self.assertEqual(search(q,p),[])
   with self.assertRaises(ValueError):search('a'*4097,p)
 def test_deliberate_bad_source_hash_rejected(self):
  # Validate rejection without editing any tracked producer file.
  from unittest.mock import patch
  from use_pack import load as original
  def damaged(name):
   d=original(name)
   if name=='sources.json':d[0]['sha256']='0'*64
   return d
  with patch('use_pack.load',damaged):
   with self.assertRaises(AssertionError):verify()
 def test_manifest_hashes_when_present(self):
  p=ROOT/'05-dispatch-manifest.json'
  if not p.exists():self.skipTest('Manifest finalized after initial checks')
  for f in json.loads(p.read_text())['files']:
   self.assertEqual(hashlib.sha256((ROOT/f['path']).read_bytes()).hexdigest(),f['sha256'],f['path'])
 def test_authored_files_zero_dashes(self):
  for p in ROOT.iterdir():
   if p.is_file() and p.suffix in {'.md','.json','.py','.svg','.txt'}:
    self.assertFalse(any(c in p.read_text() for c in ['\u2013','\u2014']),p.name)
if __name__=='__main__':unittest.main(verbosity=2)
