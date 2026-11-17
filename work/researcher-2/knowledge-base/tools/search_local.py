"""Local FTS5 retrieval. No model/API call. Discovery returns locators, not source text."""
import argparse,json,sqlite3,re
from pathlib import Path
import os
BASE=Path(os.environ.get('R2_KB_CACHE','.cache/r2-knowledge'))
def search(query,topic=None,discovery=False,limit=5):
 path=BASE/('discovery.sqlite' if discovery else 'pilot.sqlite')
 if not path.is_file():raise FileNotFoundError('Rebuild required: '+str(path))
 db=sqlite3.connect(path);db.row_factory=sqlite3.Row
 # One narrow, declared spelling alias; no general entity disambiguation claim.
 expanded='Tantia' if not discovery and query.strip().lower()=='tatya' else query
 if discovery:
  sql='SELECT p.page_id,p.source_id,p.path,p.subject,p.pdf_page,p.scan_status,bm25(page_text) AS rank FROM page_text JOIN pages p ON p.page_id=page_text.page_id WHERE page_text MATCH ?'
  args=[expanded]
  if topic:sql+=' AND p.subject=?';args.append(topic)
 else:
  sql='SELECT e.*,bm25(evidence_fts) AS rank FROM evidence_fts JOIN evidence e ON e.evidence_id=evidence_fts.evidence_id WHERE evidence_fts MATCH ?';args=[expanded]
  if topic:sql+=' AND e.topic=?';args.append(topic)
 sql+=' ORDER BY rank LIMIT ?';args.append(limit)
 fallback=None
 try:
  rows=[dict(r) for r in db.execute(sql,args)]
  # Narrow transparent lexical repair for natural-language question queries.
  # Never broaden quoted entity queries such as Tantia Bhil into unrelated names.
  if not rows and not discovery and re.match(r'^(who|what|why|how|when|where)\b',query.strip(),re.I) and '"' not in query:
   stop={'who','what','why','how','when','where','the','a','an','is','was','were','are','to','of','in','on','after','before','did','does','do','and','or','it','its','this','that'}
   words=[w.lower() for w in re.findall(r'[A-Za-z]+',query) if len(w)>2 and w.lower() not in stop]
   if words:
    expanded=' OR '.join('"'+w+'"' for w in dict.fromkeys(words));args[0]=expanded
    rows=[dict(r) for r in db.execute(sql,args)]
    fallback='No conjunctive hits; natural-language question retried with OR tokens. Relevance requires review.'
 finally:db.close()
 return {'query':query,'expanded_query':expanded,'fallback':fallback,'method':'LOCAL_LEXICAL_FTS5_WITH_OPTIONAL_ALIAS_AND_QUESTION_FALLBACK','scope':'unreviewed candidate page discovery' if discovery else '15 producer-checked selected evidence units, not accepted corpus','hits':rows,'limits':'No semantic-vector retrieval, no factual confidence from rank, no exhaustive source coverage.'}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('query');ap.add_argument('--topic');ap.add_argument('--discovery',action='store_true');ap.add_argument('--limit',type=int,default=5);a=ap.parse_args()
 try:result=search(a.query,a.topic,a.discovery,max(1,min(a.limit,100)))
 except (sqlite3.Error,FileNotFoundError) as e:result={'status':'ERROR','error':str(e)};print(json.dumps(result,indent=2));return 1
 print(json.dumps(result,indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
