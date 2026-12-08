"""Check reproducibility/reference integrity only; not scholarly or learner acceptance."""
import hashlib
import json
from pathlib import Path
import subprocess
import unittest
import datetime
import re

def check_trace_definitions(text, traces):
    """Structural checks only: never infer that a typed edge is legally correct."""
    definitions = {
        "questions": re.findall(r"^\| (Q\d+) \|", text, re.M),
        "claims": re.findall(r"^- \*\*(C\d+):\*\*", text, re.M),
        "passages": re.findall(r"^#{3,4} (H\d+(?:\.\d+)?)\.?(?: |:)", text, re.M),
        "media": re.findall(r"^### (V\d+):|^(I\d+) \|", text, re.M),
        "test": re.findall(r"^\| (T\d+):", text, re.M),
        "criterion": re.findall(r"\| (AC-[A-Z]+):", text),
    }
    definitions["media"] = [a or b for a,b in definitions["media"]]
    for field, ids in definitions.items():
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate {field} definition")
    for trace in traces:
        for field in definitions:
            ids = trace[field] if isinstance(trace[field], list) else [trace[field]]
            for identifier in ids:
                if identifier not in definitions[field]:
                    raise ValueError(f"{trace['id']}: undefined {field} {identifier}")
        row = next(line for line in text.splitlines() if line.startswith("| " + trace["test"] + ":"))
        if "| " + trace["criterion"] + ":" not in row:
            raise ValueError(f"{trace['id']}: test/criterion mismatch")


ROOT = Path(__file__).resolve().parent
E = ROOT / 'evidence'
POC = 'b69456e5c3ab0e722416813fdb0be55f37a33a0d'

class ConsultationChecks(unittest.TestCase):
    def test_poc_unmodified(self):
        r = subprocess.run(['git','diff','--exit-code',POC,'--','poc/learning-studio'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
    def test_fixed_branch(self):
        self.assertEqual(subprocess.check_output(['git','branch','--show-current'],text=True).strip(),'arena/0bc8aeb1-mp')
    def test_pinned_inputs(self):
        for row in json.loads((E/'inspection-manifest.json').read_text())['files']:
            with self.subTest(path=row['path']):
                data=subprocess.check_output(['git','show',row['commit']+':'+row['path']])
                self.assertEqual(hashlib.sha256(data).hexdigest(),row['sha256'])
    def test_known_failures_reproduced(self):
        r=subprocess.run(['python',str(ROOT/'reproduce_adversarial.py')],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        d=json.loads((E/'adversarial-results.json').read_text())
        self.assertTrue(d['junk_packet_accepted'])
        self.assertFalse(d['otherwise_original_packet_with_fifth_node_accepted'])
        self.assertEqual(d['unknown_station_stage2']['score'],98)
    def test_missing_consultation_disclosed(self):
        data=json.loads((E/'ref-inventory.json').read_text())
        self.assertFalse(any(r['consultation_file_present'] for r in data['refs']))
        self.assertIn('cannot assert compliance',(ROOT/'00-UNIFIED-RESPONSE.md').read_text())
    def test_trace_references_present(self):
        b=(ROOT/'01-WORKED-BLUEPRINT-ARTICLE-136.md').read_text()
        check_trace_definitions(b,json.loads((E/'worked-trace.json').read_text()))
    def test_trace_checker_rejects_missing_definition_despite_mentions(self):
        b=(ROOT/'01-WORKED-BLUEPRINT-ARTICLE-136.md').read_text()
        traces=json.loads((E/'worked-trace.json').read_text())
        for original in ['#### H2.1 Who acts, and what may they grant?', '- **C1:**', '| Q03 |', '### V2:', '| T1:']:
            with self.subTest(deleted=original):
                self.assertIn(original,b)
                with self.assertRaises(ValueError):
                    check_trace_definitions(b.replace(original,'REMOVED',1),traces)
    def test_trace_checker_rejects_wrong_criterion_and_duplicate(self):
        b=(ROOT/'01-WORKED-BLUEPRINT-ARTICLE-136.md').read_text()
        traces=json.loads((E/'worked-trace.json').read_text())
        wrong=json.loads(json.dumps(traces))
        wrong[0]['criterion']='AC-SCOPE'
        with self.assertRaises(ValueError):check_trace_definitions(b,wrong)
        with self.assertRaises(ValueError):check_trace_definitions(b+'\n### V2: duplicate\n',traces)
    def test_evidence_status_boundaries(self):
        b=(ROOT/'01-WORKED-BLUEPRINT-ARTICLE-136.md').read_text()
        for limit in ['SOURCE_OPENED_MIRROR','NOT RUN','S3','No independent academic reviewer']:
            self.assertIn(limit,b)
    def test_authored_punctuation(self):
        for p in ROOT.rglob('*'):
            if p.suffix in {'.md','.json','.py'}:
                t=p.read_text()
                self.assertNotIn(chr(0x2014),t,str(p))
                self.assertNotIn(chr(0x2013),t,str(p))

if __name__=='__main__':
    r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ConsultationChecks))
    report={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':'python work/consultation-02/validate_response.py','tests_run':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'result':'PASS' if r.wasSuccessful() else 'FAIL','scope':'Pinned-input hashes, unchanged POC, local trace/reference integrity, disclosed limitations, punctuation and reproducibility of observed old-code defects only. NOT academic, independent-review, real-browser or learner acceptance.'}
    (E/'response-checks.json').write_text(json.dumps(report,indent=2)+'\n')
    raise SystemExit(not r.wasSuccessful())
