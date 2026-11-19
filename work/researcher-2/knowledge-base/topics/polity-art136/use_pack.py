"""Rebuild/search an authored-paraphrase index. No raw book text, vectors or API calls."""
import argparse,hashlib,json,re,sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DEFAULT=Path('.cache/r2-knowledge/topics/polity-art136.sqlite')
def load(name):return json.loads((ROOT/name).read_text())
def verify():
 sources=load('sources.json');units=load('evidence.json');coverage=load('coverage.json');byid={s['source_id']:s for s in sources}
 assert len(byid)==len(sources)==3
 assert len({e['evidence_id'] for e in units})==len(units)==15
 for s in sources:
  assert hashlib.sha256(Path(s['path']).read_bytes()).hexdigest()==s['sha256'],s['path']
  assert s['source_id']=='SRC-'+s['sha256']
 for e in units:
  assert e['locators'] and e['qualification'] and not e['raw_export']
  for loc in e['locators']:
   s=byid[loc['source_id']];assert loc['pdf_page'] in s['selected_pdf_pages'];assert loc['printed_page']==s['printed_labels'][str(loc['pdf_page'])]
 for c in coverage:
  assert c['status']=='PARTIAL_TOPIC_SELECTION' and c['evidence_ids']
  actual={e['evidence_id'] for e in units if any(l['source_id']==c['source_id'] and l['pdf_page']==c['pdf_page'] for l in e['locators'])}
  assert actual==set(c['evidence_ids'])
 assert len(coverage)==5
 return {'sources':len(sources),'authored_evidence_units':len(units),'partial_selected_pages':len(coverage),'semantic_vectors':'NOT_BUILT','independent_review':'PENDING'}
def build(path=DEFAULT):
 verify();path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
 # Dedicated topic cache only. Build atomically; never overwrite a shared legacy vault.
 temp=path.with_suffix('.building.sqlite')
 if temp.exists():raise FileExistsError(str(temp)+' exists; inspect interrupted build before retrying')
 db=sqlite3.connect(temp)
 try:
  db.execute('CREATE VIRTUAL TABLE evidence USING fts5(evidence_id UNINDEXED,title,statement,qualification,locators UNINDEXED)')
  for e in load('evidence.json'):db.execute('INSERT INTO evidence VALUES(?,?,?,?,?)',(e['evidence_id'],e['title'],e['statement'],e['qualification'],json.dumps(e['locators'])))
  db.commit()
 finally:db.close()
 temp.replace(path);return path
def search(query,path=DEFAULT):
 if len(query)>4096:raise ValueError('Query too long')
 path=Path(path)
 if not path.is_file():raise FileNotFoundError('Run build first: '+str(path))
 tokens=list(dict.fromkeys(re.findall(r'[^\W_]+',query,re.UNICODE)))[:64]
 if not tokens:return []
 match=' AND '.join('"'+x+'"' for x in tokens)
 db=sqlite3.connect('file:'+str(path.resolve())+'?mode=ro',uri=True);db.row_factory=sqlite3.Row
 try:return [dict(x) for x in db.execute('SELECT *,bm25(evidence) AS rank FROM evidence WHERE evidence MATCH ? ORDER BY rank LIMIT 5',(match,))]
 finally:db.close()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['verify','build','search']);p.add_argument('query',nargs='?',default='');a=p.parse_args()
 print(json.dumps(verify() if a.action=='verify' else {'index':str(build()),'method':'LEXICAL_AUTHORED_PARAPHRASES_ONLY'} if a.action=='build' else {'hits':search(a.query),'limits':'Keyword match, not truth or semantic acceptance; read locators and qualifications.'},indent=2))
