"""Discovery-only page scan and LOCAL FTS index. Never exports source prose.
Full page text stays in excluded .cache; committed CSV contains numeric scan metrics.
No OCR, semantic extraction, rights clearance or acceptance is implied.
"""
import csv, hashlib, json, sqlite3, time
from pathlib import Path
import os
import pymupdf
ROOT=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])))
CACHE=Path(os.environ.get('R2_KB_CACHE','.cache/r2-knowledge'));CACHE.mkdir(parents=True,exist_ok=True)
OUT=ROOT/'prepared';OUT.mkdir(exist_ok=True)
def run():
    rows=[json.loads(l) for l in (ROOT/'inventory/SOURCE-CANDIDATES.jsonl').read_text().splitlines()]
    groups={}
    for r in rows:
        if r['classification']=='source_candidate' and r.get('sha256'):groups.setdefault(r['sha256'],[]).append(r)
    db=sqlite3.connect(CACHE/'discovery.sqlite');db.execute('DROP TABLE IF EXISTS page_text');db.execute('DROP TABLE IF EXISTS pages')
    db.execute('CREATE TABLE pages(page_id TEXT PRIMARY KEY, source_id TEXT, path TEXT, subject TEXT, pdf_page INTEGER, scan_status TEXT)')
    db.execute('CREATE VIRTUAL TABLE page_text USING fts5(page_id UNINDEXED, text, tokenize="unicode61")')
    summary=[];count=0;start=time.time()
    with (OUT/'PAGE-READINESS.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['source_id','pdf_page','chars','letters','replacement_chars','images','scan_status'],lineterminator='\n');writer.writeheader()
        for sha,aliases in groups.items():
            r=aliases[0];source={'source_id':r['source_id'],'aliases':[x['path'] for x in aliases],'path':r['path'],'scope':'candidate discovery, not accepted source','scan_status':'NOT_STARTED','pages_scanned':0,'status_counts':{}}
            if Path(r['path']).suffix.lower()!='.pdf':source['scan_status']='UNSUPPORTED_FORMAT';summary.append(source);continue
            try:
                doc=pymupdf.open(r['path']);source['pages_declared']=len(doc)
                if doc.needs_pass:source['scan_status']='ENCRYPTED_NO_BYPASS';summary.append(source);doc.close();continue
                for i in range(len(doc)):
                    try:
                        page=doc[i];text=page.get_text();n=len(text);letters=sum(c.isalpha() for c in text);replacements=text.count('\ufffd')+text.count('\x00');images=len(page.get_images())
                        status='TEXT_PRESENT_UNREVIEWED'
                        if n<80:status='LOW_TEXT_NEEDS_VISUAL_CHECK'
                        elif replacements>0 or letters/max(n,1)<.35:status='SUSPECT_ENCODING_NEEDS_CHECK'
                        writer.writerow({'source_id':r['source_id'],'pdf_page':i+1,'chars':n,'letters':letters,'replacement_chars':replacements,'images':images,'scan_status':status})
                        pid=r['source_id']+':PDF:'+str(i+1)
                        db.execute('INSERT INTO pages VALUES(?,?,?,?,?,?)',(pid,r['source_id'],r['path'],r['subject_hint'],i+1,status))
                        if text.strip():db.execute('INSERT INTO page_text VALUES(?,?)',(pid,text))
                        count+=1;source['pages_scanned']+=1;source['status_counts'][status]=source['status_counts'].get(status,0)+1
                    except Exception as e:
                        source.setdefault('page_errors',[]).append({'pdf_page':i+1,'error':str(e)[:200]})
                        writer.writerow({'source_id':r['source_id'],'pdf_page':i+1,'scan_status':'PAGE_ERROR'})
                doc.close();source['scan_status']='SCANNED_WITH_ERRORS' if source.get('page_errors') else 'SCANNED_UNREVIEWED';db.commit()
            except Exception as e:source.update(scan_status='OPEN_ERROR',error=str(e)[:300])
            summary.append(source)
            if len(summary)%10==0:print('scanned candidate objects',len(summary),'pages',count,flush=True)
    db.commit();db.close()
    (OUT/'SOURCE-SCAN-RESULTS.jsonl').write_text(''.join(json.dumps(s,ensure_ascii=True)+'\n' for s in summary))
    result={'unique_candidate_objects':len(groups),'processed_objects':len(summary),'pages_text_scanned':count,'elapsed_seconds':round(time.time()-start,2),'local_discovery_index':str(CACHE/'discovery.sqlite'),'index_bytes':(CACHE/'discovery.sqlite').stat().st_size,'scan_status_counts':{},'limitations':['No OCR or page-image review in full-library scan','Text present is not evidence quality or extraction completeness','Full source text is excluded local storage; no external upload','Source authority/rights and facts remain unreviewed','Local index is lexical FTS5, not embeddings or semantic vectors']}
    for s in summary:result['scan_status_counts'][s['scan_status']]=result['scan_status_counts'].get(s['scan_status'],0)+1
    (OUT/'LIBRARY-PREPARATION-RESULTS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)
if __name__=='__main__':run()
