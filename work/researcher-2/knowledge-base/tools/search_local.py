"""Safe local lexical retrieval, not semantic search. No model/API call.
User text is tokenized/quoted, never passed directly to the FTS query grammar.
"""
import argparse,json,sqlite3,re,math,os
from pathlib import Path
BASE=Path(os.environ.get('R2_KB_CACHE','.cache/r2-knowledge'))
STOP=set('who what why how when where the a an is was were are to of in on after before did does do and or it its this that with from while every all same about does'.split())
def terms(query):
    result=[]
    for phrase,word in re.findall(r'"([^\"]+)"|([^\W_]+)',query,re.UNICODE):
        value=' '.join(re.findall(r'[^\W_]+',phrase or word,re.UNICODE))
        if value and value.upper() not in {'AND','OR','NOT','NEAR'}:result.append(value)
    return list(dict.fromkeys(result))[:64]
def quote(value,prefix=False):return '"'+value.replace('"','""')+'"'+('*' if prefix else '')
def search(query,topic=None,discovery=False,limit=5):
    if not isinstance(query,str) or len(query)>4096:raise ValueError('Query must be text of at most 4096 characters')
    limit=max(1,min(int(limit),100));path=BASE/('discovery.sqlite' if discovery else 'pilot.sqlite')
    if not path.is_file():raise FileNotFoundError('Rebuild required: '+str(path))
    tokens=terms('Tantia' if not discovery and query.strip().lower()=='tatya' else query)
    joiner=' OR ' if re.search(r'\bOR\b',query) and '"' not in query else ' AND '
    expanded=joiner.join(quote(w) for w in tokens);fallback=None;rows=[]
    db=sqlite3.connect(path);db.row_factory=sqlite3.Row
    def run(expression):
        if not expression:return []
        if discovery:
            sql='SELECT p.page_id,p.source_id,p.path,p.subject,p.pdf_page,p.scan_status,bm25(page_text) AS rank FROM page_text JOIN pages p ON p.page_id=page_text.page_id WHERE page_text MATCH ?';args=[expression]
            if topic:sql+=' AND p.subject=?';args.append(topic)
        else:
            sql='SELECT e.*,bm25(evidence_fts) AS rank FROM evidence_fts JOIN evidence e ON e.evidence_id=evidence_fts.evidence_id WHERE evidence_fts MATCH ?';args=[expression]
            if topic:sql+=' AND e.topic=?';args.append(topic)
        return [dict(r) for r in db.execute(sql+' ORDER BY rank LIMIT ?',args+[limit])]
    try:
        rows=run(expanded)
        if not rows and not discovery and re.match(r'^(who|what|why|how|when|where)\b',query.strip(),re.I) and '"' not in query:
            total=db.execute('SELECT count(*) FROM evidence'+(' WHERE topic=?' if topic else ''),[topic] if topic else []).fetchone()[0]
            candidates=[]
            for w in tokens:
                if len(w)<3 or w.lower() in STOP:continue
                # Transparent inflection-prefix lead: welcome -> welcom*, not a synonym model.
                value=w[:-1] if len(w)>5 and w.lower().endswith('e') else w
                term=quote(value,prefix=len(w)>=5)
                sql='SELECT count(*) FROM evidence_fts JOIN evidence e ON e.evidence_id=evidence_fts.evidence_id WHERE evidence_fts MATCH ?';args=[term]
                if topic:sql+=' AND e.topic=?';args.append(topic)
                df=db.execute(sql,args).fetchone()[0]
                if df and (total<=1 or df<math.ceil(total*.5)):candidates.append(term)
            expanded=' OR '.join(dict.fromkeys(candidates))
            rows=run(expanded)
            fallback='Filtered question-token/prefix leads only; terms shared by half or more of topic records suppressed. No semantic relevance guarantee.'
    finally:db.close()
    return {'query':query,'expanded_query':expanded,'fallback':fallback,'method':'SAFE_LEXICAL_FTS5_WITH_FILTERED_PREFIX_QUESTION_FALLBACK','scope':'unreviewed candidate page discovery' if discovery else 'selected producer evidence; not accepted corpus','hits':rows,'limits':'No semantic vectors or confidence from rank. Corpus-specific lexical filtering needs wider independent evaluation.'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('query');ap.add_argument('--topic');ap.add_argument('--discovery',action='store_true');ap.add_argument('--limit',type=int,default=5);a=ap.parse_args()
    try:result=search(a.query,a.topic,a.discovery,a.limit)
    except (sqlite3.Error,FileNotFoundError,ValueError) as e:print(json.dumps({'status':'ERROR','error':str(e)},indent=2));return 1
    print(json.dumps(result,indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
