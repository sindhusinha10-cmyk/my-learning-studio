"""Mechanical package checks only; not historical/curriculum or runtime acceptance."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib
import json
import subprocess
import unittest
ROOT=Path(__file__).resolve().parents[2]
PKG=ROOT/'work/design/chief-execution-039'
REG=json.loads((PKG/'TOPIC-REGISTER.json').read_text())
GUIDE=(PKG/'CHIEF-COMPREHENSIVE-INSTRUCTIONS.md').read_text()
class Headings(HTMLParser):
    def __init__(self):super().__init__();self.n=0
    def handle_starttag(self,tag,attrs):
        if tag in ('h2','h3'):self.n+=1
class HandbookTests(unittest.TestCase):
    def test_requested_scope_lines(self):self.assertGreaterEqual(len(GUIDE.splitlines()),2000)
    def test_chapters(self):self.assertEqual({c['chapter_id']for c in REG['chapters']},{f'H{i:02d}'for i in range(1,29)})
    def test_original_publication_manuscript_hashes(self):
        # Historical039package stays intact;040 separately gates current inputs.
        for c in REG['chapters']:
            raw=subprocess.check_output(['git','show','e9baf452:'+c['path']],cwd=ROOT);self.assertEqual(hashlib.sha256(raw).hexdigest(),c['manuscript_sha256'])
    def test_original_publication_heading_count(self):
        for c in REG['chapters']:
            raw=subprocess.check_output(['git','show','e9baf452:'+c['path']],cwd=ROOT);p=Headings();p.feed(raw.decode('utf-8'));self.assertEqual(len(c['topics']),p.n)
    def test_unique_occurrence_ids_present(self):
        ids=[t['instruction_id']for c in REG['chapters']for t in c['topics']];self.assertEqual(len(ids),len(set(ids)))
        for key in ids:self.assertEqual(GUIDE.count('### '+key+':'),1)
    def test_preserve_duplicates(self):
        for c in REG['chapters']:
            counts={}
            for t in c['topics']:
                key=t['raw_heading'];counts[key]=counts.get(key,0)+1;self.assertEqual(t['occurrence'],counts[key])
    def test_no_false_coverage_acceptance(self):
        for c in REG['chapters']:
            self.assertEqual(c['canonical_served_identity'],'UNVERIFIED_BY_THIS_GENERATOR');self.assertEqual(c['syllabus_completeness'],'UNVERIFIED')
            for t in c['topics']:self.assertEqual(t['evidence_status'],'MECHANICALLY_EXTRACTED_NOT_SOURCE_OR_SYLLABUS_ACCEPTED')
    def test_source_and_assignment_boundaries(self):
        c=json.loads((PKG/'DATA-AND-ASSIGNMENT-CONTRACTS.json').read_text());self.assertIn('UNREAD',c['source_topic_cell']['disposition_enum']);self.assertIn('CONFLICT',c['source_topic_cell']['disposition_enum']);self.assertTrue(c['deviation_record']['affected_scope_only']);self.assertIn('state',str(c['assignment_packet']['invariants']));self.assertIn('actual_AT_evidence_or_NOT_RUN',c['chapter_acceptance']['required'])
    def test_authored_prose_zero_long_dashes(self):
        for name in ['OPERATING-CONTRACT.md','README.md','OPEN-DECISIONS.md','CHIEF-COMPREHENSIVE-INSTRUCTIONS.md']:
            text=(PKG/name).read_text();self.assertNotIn('\u2013',text);self.assertNotIn('\u2014',text)
    def test_core_operating_contract_included_verbatim(self):self.assertIn((PKG/'OPERATING-CONTRACT.md').read_text().rstrip(),GUIDE)
if __name__=='__main__':unittest.main()
