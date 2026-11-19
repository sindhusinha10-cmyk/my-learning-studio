import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]
def load(name,file):
    s=importlib.util.spec_from_file_location(name,ROOT/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ids=load('ids','tools/coordination/audit_h17_appendix_ids.py')
view=load('view','tools/coordination/build_chapter_phase_view.py')
MAP='| S4-01 First | here | UNSUPPORTED |\n| S4-02 Second | here | CONFLICT |'
HTML='<section id="h17-source-status"><table><tbody><tr><td>S4-01 First</td><td>UNSUPPORTED</td></tr><tr><td>S4-02 Second</td><td>CONFLICT</td></tr></tbody></table></section>'
class EvidenceTests(unittest.TestCase):
    def test_exact(self):self.assertEqual(ids.audit(HTML,MAP)['verdict'],'PASS')
    def test_duplicate_same_count(self):
        r=ids.audit(HTML.replace('S4-02','S4-01'),MAP);self.assertEqual(r['verdict'],'FAIL');self.assertIn('S4-02',r['missing_ids']);self.assertIn('S4-01',r['duplicate_appendix_ids'])
    def test_wrong_grade(self):self.assertEqual(ids.audit(HTML.replace('CONFLICT','UNSUPPORTED'),MAP)['verdict'],'FAIL')
    def test_missing_section(self):self.assertEqual(ids.audit(HTML.replace('h17-source-status','other'),MAP)['verdict'],'FAIL')
    def test_empty_map(self):self.assertEqual(ids.audit(HTML,'' )['verdict'],'FAIL')
    def test_duplicate_map(self):self.assertEqual(ids.audit(HTML,MAP+'\n| S4-01 First | here | UNSUPPORTED |')['verdict'],'FAIL')
    def test_phases(self):self.assertEqual(len(set(view.PHASES)),21)
    def test_heading_text(self):
        h=view.Headings();h.feed('<h2>A <em>topic</em></h2><h3>Sub &amp; detail</h3>');self.assertEqual(h.rows,[{'level':2,'text':'A topic'},{'level':3,'text':'Sub & detail'}])
technical=load('technical','tools/coordination/audit_history_technical_snapshot.py')
class TechnicalTests(unittest.TestCase):
    def scan(self,text):return technical.analyze('book/chapter.html',text.encode(),{'book/asset.png'})
    def test_safe(self):self.assertEqual(self.scan('<h1>Reader question</h1><img src="asset.png" alt="A diagram">')['failed_rule_groups'],[])
    def test_no_mandatory_boxes(self):self.assertEqual(self.scan('<p>Plain explanation with no forced labels.</p>')['technical_verdict'],'NO_FINDINGS_IN_CHECKED_RULES')
    def test_script_and_handler(self):
        r=self.scan('<script></script><p onmouseover="x()">x</p>');self.assertIn('script_elements',r['failed_rule_groups']);self.assertIn('inline_event_handler_count',r['failed_rule_groups'])
    def test_duplicate_and_anchor(self):
        r=self.scan('<p id="a"></p><p id="a"></p><a href="#missing">x</a>');self.assertIn('duplicate_ids',r['failed_rule_groups']);self.assertIn('broken_same_document_anchors',r['failed_rule_groups'])
    def test_svg_xml(self):self.assertIn('svg_xml_errors',self.scan('<svg><g></svg>')['failed_rule_groups'])
    def test_heading_and_dash(self):
        r=self.scan('<h1><h2>Bad</h1>\u2014');self.assertIn('heading_parse_errors',r['failed_rule_groups']);self.assertIn('forbidden_dash_count',r['failed_rule_groups'])
    def test_route_candidate(self):
        r=self.scan('<img src="missing.png">');self.assertEqual(len(r['findings']['missing_relative_reference_candidates']),1);self.assertEqual(r['failed_rule_groups'],[])
    def test_aria(self):self.assertIn('unresolved_aria_labelledby',self.scan('<svg aria-labelledby="missing"></svg>')['failed_rule_groups'])
if __name__=='__main__':unittest.main()
