"""Synthetic structural tests, not actual source acceptance."""
import copy, json, unittest, hashlib
from pathlib import Path
import os
from validate_slice import validate

SHA=hashlib.sha256(b'synthetic structural fixture').hexdigest()
SID='SRC-'+SHA
PID=SID+':PDF:1'
def fixture():
    return {'scope':{SID:[1]},'sources':[{'source_id':SID,'sha256':SHA,'pages':1,'synthetic':True,'path':'synthetic://fixture','title':'Authored fixture','authority_status':'SYNTHETIC','rights_status':'SYNTHETIC','limitation':'No empirical source claim'}],
      'pages':[{'page_id':PID,'source_id':SID,'pdf_page':1,'printed_label':None,'disposition':'EXTRACTED_UNREVIEWED','modalities':['prose'],'evidence_ids':['E1'],'issue':''}],
      'evidence':[{'evidence_id':'E1','source_id':SID,'page_ids':[PID],'kind':'authored_example','statement':'Fixture only: no claim about a real book.','support_locator':'Synthetic fixture page 1','status':'synthetic','qualifiers':['Not empirical evidence'],'export_permission':'synthetic_clear'}],
      'coverage':[{'evidence_id':'E1','disposition':'included','destination':'C1','reason':'Synthetic structural demonstration'}],
      'claims':[{'claim_id':'C1','text':'Synthetic demonstration only','evidence_ids':['E1'],'status':'synthetic'}]}

class ContractTests(unittest.TestCase):
    def test_valid_synthetic_fixture(self):self.assertEqual(validate(fixture()),[])
    def fails(self,change,expected):
        d=fixture();change(d);self.assertTrue(any(expected in e for e in validate(d)),validate(d))
    def test_omitted_page(self):self.fails(lambda d:d['scope'][SID].append(2),'scope page must occur')
    def test_duplicate_evidence(self):self.fails(lambda d:d['evidence'].append(copy.deepcopy(d['evidence'][0])),'duplicate E1')
    def test_unknown_claim_reference(self):self.fails(lambda d:d['claims'][0].update(evidence_ids=['NOPE']),'claim unknown evidence')
    def test_missing_forward_coverage(self):self.fails(lambda d:d.update(coverage=[]),'missing forward coverage')
    def test_partial_without_reason(self):self.fails(lambda d:d['pages'][0].update(disposition='PARTIAL'),'disposition needs reason')
    def test_unsupported_empirical_claim(self):self.fails(lambda d:d['claims'][0].update(status='supported',evidence_ids=[]),'claim lacks evidence')
    def test_synthetic_not_empirical_support(self):self.fails(lambda d:d['claims'][0].update(status='supported'),'unsuitable evidence')
    def test_backlink(self):self.fails(lambda d:d['evidence'][0].update(page_ids=[]),'backlink mismatch')
    def test_merge_to_self(self):self.fails(lambda d:d['coverage'][0].update(disposition='merged',destination='E1'),'invalid merge target')
    def test_invalid_page_number(self):self.fails(lambda d:d['pages'][0].update(pdf_page=0),'invalid page number')
    def test_missing_qualifier_field(self):
        def change(d):del d['evidence'][0]['qualifiers']
        self.fails(change,'evidence missing qualifiers')

if __name__=='__main__':
    out=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])))/'fixtures';out.mkdir(parents=True,exist_ok=True)
    (out/'synthetic-valid-slice.json').write_text(json.dumps(fixture(),indent=2)+'\n')
    unittest.main()
