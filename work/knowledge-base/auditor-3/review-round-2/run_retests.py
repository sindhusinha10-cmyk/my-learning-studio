"""Auditor 3 independent follow-up checks against producer input dfa026..."""
import json, os, sys, sqlite3, copy
from pathlib import Path
RUN=Path(os.environ['R2_KB_ROOT'])
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RUN/'tools'))
from validate_slice import validate
from test_validate_slice import fixture
from search_local import search

OUT=ROOT/'review-round-2'

def structure_tests():
    results=[]
    def check(name, mutate, predicate):
        d=fixture(); mutate(d); errs=validate(d); ok=predicate(errs)
        results.append({'test':name,'passed':bool(ok),'errors':errs})
    check('missing_source_sha_rejected',lambda d:d['sources'][0].pop('sha256'),lambda e:any('sha256' in x.lower() for x in e))
    check('page_outside_declared_scope_rejected',lambda d:d['pages'].append({**d['pages'][0],'page_id':d['sources'][0]['source_id']+':PDF:2','pdf_page':2}),lambda e:any('outside declared scope' in x for x in e))
    def remap(d):
        old=d['pages'][0]['page_id']; new='SILENT-REMAP'; d['pages'][0]['page_id']=new
        for ev in d['evidence']:
            ev['page_ids']=[new if x==old else x for x in ev['page_ids']]
    check('remapped_page_identity_rejected',remap,lambda e:any('ID/location mismatch' in x for x in e))
    check('arbitrary_included_destination_rejected',lambda d:d['coverage'][0].update(destination='ARBITRARY'),lambda e:any('included destination not declared' in x for x in e))
    def declare(d):
        d['coverage'][0]['destination']='SECTION-X';d['destinations']=[{'destination_id':'SECTION-X','kind':'dossier_section'}]
    check('declared_nonclaim_destination_allowed',declare,lambda e:not e)
    check('hash_id_disagreement_rejected',lambda d:d['sources'][0].update(sha256='b'*64),lambda e:any('ID/hash mismatch' in x for x in e))
    return results

def retrieval_tests():
    cases=[json.loads(l) for l in (OUT/'RETRIEVAL-QUERY-SET.jsonl').read_text().splitlines()]
    results=[]
    for q in cases:
        try:
            response=search(q['query'],q['topic'],limit=5)
            hits=response['hits']; ids=[h['evidence_id'] for h in hits]; expected=q['expected_evidence_ids']
            results.append({**q,'observed_evidence_ids':ids,'unexpected_evidence_ids':[x for x in ids if x not in expected], 'expanded_query':response['expanded_query'],'fallback':response['fallback'],'hits':[{'evidence_id':h['evidence_id'],'rank':h['rank'],'statement':h['statement'],'qualifier':h['qualifier']} for h in hits], 'result':'PASS' if set(ids)==set(expected) else ('NOISY' if set(expected).issubset(ids) else 'MISS')})
        except Exception as e:
            results.append({**q,'result':'ERROR','error':f'{type(e).__name__}: {e}'})
    return results

def pilot_only_harness():
    cache=Path(os.environ['R2_KB_CACHE'])
    present=(cache/'discovery.sqlite').exists()
    db=sqlite3.connect(cache/'pilot.sqlite'); count=db.execute('select count(*) from evidence').fetchone()[0];db.close()
    # Run the producer's harness, which must not fail just because discovery is absent.
    import subprocess
    env=os.environ.copy();env['R2_RETRIEVAL_RESULT_FILE']='auditor3-pilot-only.json'
    p=subprocess.run([sys.executable,str(RUN/'tools/test_retrieval.py')],env=env,capture_output=True,text=True)
    out=RUN/'evidence/auditor3-pilot-only.json'
    detail={'pilot_index_present':(cache/'pilot.sqlite').is_file(),'pilot_index_rows':count,'discovery_index_present':present,'harness_exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if out.exists():
        d=json.loads(out.read_text());detail.update({'pilot_queries':len(d.get('queries',[])),'discovery_statuses':[x.get('status') for x in d.get('discovery_probes',[])], 'all_discovery_not_run':all(x.get('status')=='NOT_RUN_INDEX_ABSENT' for x in d.get('discovery_probes',[]))})
    return detail

if __name__=='__main__':
    struct=structure_tests();ret=retrieval_tests();pilot=pilot_only_harness()
    report={'input_commit':'dfa026611fc952ed8eb6daa2b09fd6559ce8e681','batch':'prepared/pilot-v2','producer_tool_scope':'repaired validate_slice.py and search_local.py; only five-subject 15-unit pilot index; no discovery index','structural_tests':struct,'retrieval_results':ret,'retrieval_counts':{s:sum(x['result']==s for x in ret) for s in ('PASS','NOISY','MISS','ERROR')},'pilot_only_harness':pilot,'limits':['Query expectations are independent technical judgements about producer-authored pilot statements, not source truth review.','Only a bounded 15-unit pilot corpus was queried.','No OCR, vectors, semantic relevance validation, source authenticity, rights or currentness clearance.']}
    (OUT/'evidence').mkdir(exist_ok=True);(OUT/'evidence/INDEPENDENT-RETESTS.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'structural_passes':sum(x['passed'] for x in struct),'structural_total':len(struct),'retrieval_counts':report['retrieval_counts'],'pilot_only':pilot},indent=2))
    if not all(x['passed'] for x in struct) or pilot['harness_exit_code']!=0 or not pilot.get('all_discovery_not_run'):sys.exit(1)
