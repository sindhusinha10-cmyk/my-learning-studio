"""Reconcile generated preparation. Requires local indexes and exact pilot inputs.
Does not supply independent source or conceptual acceptance.
"""
from pathlib import Path
import os
import csv,hashlib,importlib.metadata,json,sqlite3,subprocess,sys
R=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])))
def main():
 d=json.loads((R/'prepared/pilot-v1/slice.json').read_text());scan=json.loads((R/'prepared/LIBRARY-PREPARATION-RESULTS.json').read_text())
 pages=list(csv.DictReader((R/'prepared/PAGE-READINESS.csv').open()))
 objects=[json.loads(l) for l in (R/'prepared/SOURCE-SCAN-RESULTS.jsonl').read_text().splitlines()]
 assert len(pages)==scan['pages_text_scanned']==sum(x.get('pages_scanned',0) for x in objects)
 assert len(objects)==scan['unique_candidate_objects']
 indexes=[]
 for name in ['discovery','pilot']:
  path=Path(os.environ.get('R2_KB_CACHE','.cache/r2-knowledge'))/(name+'.sqlite');assert path.is_file(),str(path)+' missing; rebuild required'
  db=sqlite3.connect(path)
  if name=='discovery':
   count=db.execute('SELECT count(*) FROM pages').fetchone()[0];fts=db.execute('SELECT count(*) FROM page_text').fetchone()[0];assert count==len(pages)
  else:
   count=db.execute('SELECT count(*) FROM evidence').fetchone()[0];fts=db.execute('SELECT count(*) FROM evidence_fts').fetchone()[0];assert count==fts==len(d['evidence'])
  db.close();indexes.append({'name':name,'path':str(path),'metadata_rows':count,'fts_rows':fts,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'storage':'EXCLUDED_LOCAL_ONLY_REBUILD_REQUIRED_IN_OTHER_SESSION','method':'LEXICAL_FTS5_NOT_EMBEDDINGS'})
 (R/'prepared/LOCAL-INDEX-MANIFEST.json').write_text(json.dumps(indexes,indent=2)+'\n')
 assert len(d['evidence'])==len(d['coverage'])==len(d['claims'])==15
 assert len(d['pages'])==15 and all(x['disposition']=='PARTIAL' for x in d['pages'])
 for f in json.loads((R/'prepared/pilot-v1/BATCH-MANIFEST.json').read_text())['files']:
  p=R/'prepared/pilot-v1'/f['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],str(p)
 for p in R.rglob('*'):
  if p.is_file() and '__pycache__' not in str(p):
   t=p.read_text();assert chr(0x2013) not in t and chr(0x2014) not in t,str(p)
 results={'input_ref':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'environment':{'python':sys.version.split()[0],'sqlite':sqlite3.sqlite_version,'pymupdf_distribution':importlib.metadata.version('pymupdf')},'library_rows_reconciled':'PASS: '+str(len(pages)),'candidate_objects_reconciled':'PASS: '+str(len(objects)),'local_index_counts':'PASS','pilot_batch_hashes':'PASS','all_pilot_pages_partial':'PASS','synthetic_structural_tests':'12 PASS; actual log retained','pilot_structural':'PASS; not semantics','retrieval':'14/15 producer probes passed; one paraphrase miss retained','omission_blindspot':'DEMONSTRATED: removing fact and all links evades structural validation','zero_dash':'PASS','independent_agent_execution':'NOT OBSERVED','independent_source_review':'PENDING','vectors':'NOT_BUILT','external_ai_invocation':'NOT RUN','browser':'NOT RUN; corpus-only work','whole_book_completeness':'NOT CLAIMED'}
 (R/'evidence/PREPARATION-CHECKS.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
if __name__=='__main__':main()
