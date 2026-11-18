import json,tempfile,unittest,xml.etree.ElementTree as ET
from pathlib import Path
from use_pack import ROOT,verify,load,build,search
class PackTests(unittest.TestCase):
 def test_hashes_and_bidirectional_page_links(self):self.assertEqual(verify()['authored_evidence_units'],18)
 def test_all_expected_sources_used(self):
  self.assertEqual({l['source_key'] for e in load('evidence.json') for l in e['locators']},{'GROVER','SPECTRUM','DUBE','NCERT'})
 def test_no_complete_or_primary_approval(self):
  self.assertTrue(all(c['status']=='PARTIAL_TOPIC_SELECTION' for c in load('coverage.json')))
  self.assertTrue(all(s['authority']=='SECONDARY_OR_TEXTBOOK_NOT_PRIMARY_ACT' for s in load('sources.json')))
 def test_xml_accessibility_and_no_script(self):
  r=ET.parse(ROOT/'institutional-map.svg').getroot();self.assertEqual(r.attrib['viewBox'],'0 0 960 650')
  ids={x.attrib.get('id') for x in r.iter()};self.assertTrue(set(r.attrib['aria-labelledby'].split())<=ids)
  self.assertFalse(any(x.tag.endswith('script') for x in r.iter()))
  self.assertIn('fill="black"',(ROOT/'institutional-map.svg').read_text())
 def test_rebuild_and_lexical_cases(self):
  with tempfile.TemporaryDirectory() as td:
   p=build(Path(td)/'topic.sqlite')
   self.assertIn('H1858-E13',{x['evidence_id'] for x in search('amnesty',p)})
   self.assertIn('H1858-E04',{x['evidence_id'] for x in search('London body',p)})
   self.assertEqual(search('quasar',p),[])
   self.assertEqual(search('???',p),[])
   self.assertEqual(search('"Tantia Bhil"',p),[])
   self.assertIsInstance(search('section:41?',p),list)
 def test_authored_files_zero_dashes(self):
  for p in ROOT.iterdir():
   if p.is_file() and p.suffix in {'.md','.json','.py','.svg','.txt'}:
    self.assertFalse(any(c in p.read_text() for c in ['\u2013','\u2014']),p.name)
if __name__=='__main__':unittest.main(verbosity=2)
