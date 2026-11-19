"""Small structural validator. NOT source, semantic, rights or retrieval acceptance."""
import json, sys
from pathlib import Path

DISPOSITIONS={'EXTRACTED_UNREVIEWED','EXTRACTED_REVIEWED','PARTIAL','UNREADABLE','NONCONTENT_CONFIRMED','DUPLICATE_LINKED','DEFERRED'}
def validate(d):
    errors=[]
    def err(msg):errors.append(msg)
    def indexed(name,key):
        result={}
        for row in d.get(name,[]):
            ident=row.get(key)
            if not ident:err(f'{name}: missing {key}');continue
            if ident in result:err(f'{name}: duplicate {ident}')
            result[ident]=row
        return result
    sources=indexed('sources','source_id');pages=indexed('pages','page_id');evidence=indexed('evidence','evidence_id');claims=indexed('claims','claim_id')
    for sid,source in sources.items():
        sha=source.get('sha256','')
        if not isinstance(sha,str) or len(sha)!=64 or any(c not in '0123456789abcdef' for c in sha):err('invalid source sha256 '+sid)
        elif sid!='SRC-'+sha:err('source ID/hash mismatch '+sid)
        for key in ['path','title','pages','authority_status','rights_status','limitation']:
            if source.get(key) in (None,''):err('source missing '+key+': '+sid)
        if type(source.get('pages')) is not int or source.get('pages',0)<1:err('invalid source page count '+sid)
    declared_destinations={x.get('destination_id') for x in d.get('destinations',[])}
    for sid,scope in d.get('scope',{}).items():
        if sid not in sources:err('scope unknown source '+sid)
        if not isinstance(scope,list) or any(type(n) is not int or n<1 for n in scope):err('invalid scope '+sid);continue
        if len(set(scope))!=len(scope):err('duplicate scope page '+sid)
        for n in scope:
            matches=[p for p in pages.values() if p.get('source_id')==sid and p.get('pdf_page')==n]
            if len(matches)!=1:err(f'scope page must occur exactly once: {sid}:{n}')
    positions=set()
    for ident,p in pages.items():
        sid=p.get('source_id');n=p.get('pdf_page');pos=(sid,n)
        if sid not in sources:err('page unknown source '+ident)
        if n not in d.get('scope',{}).get(sid,[]):err('page outside declared scope '+ident)
        if ident!=f'{sid}:PDF:{n}':err('page ID/location mismatch '+ident)
        if type(n) is not int or n<1:err('invalid page number '+ident)
        elif sid in sources and type(sources[sid].get('pages')) is int and n>sources[sid]['pages']:err('page exceeds source count '+ident)
        if pos in positions:err('duplicate source page '+ident)
        positions.add(pos)
        status=p.get('disposition')
        if status not in DISPOSITIONS:err('invalid disposition '+ident)
        for k in ['printed_label','modalities','evidence_ids','issue']:
            if k not in p:err(f'page missing {k}: {ident}')
        if status in {'PARTIAL','UNREADABLE','DEFERRED','NONCONTENT_CONFIRMED','DUPLICATE_LINKED'} and not p.get('issue'):err('disposition needs reason '+ident)
        for eid in p.get('evidence_ids',[]):
            if eid not in evidence:err('page references unknown evidence '+str(eid))
            elif ident not in evidence[eid].get('page_ids',[]):err('page/evidence backlink mismatch '+ident)
    for ident,e in evidence.items():
        for k in ['source_id','page_ids','kind','statement','support_locator','status','qualifiers','export_permission']:
            if k not in e:err(f'evidence missing {k}: {ident}')
        if e.get('source_id') not in sources:err('evidence unknown source '+ident)
        if not e.get('statement'):err('empty evidence statement '+ident)
        if e.get('status')!='synthetic' and not e.get('page_ids'):err('evidence has no pages '+ident)
        for pid in e.get('page_ids',[]):
            if pid not in pages:err('evidence unknown page '+ident)
            else:
                if pages[pid].get('source_id')!=e.get('source_id'):err('evidence/page source mismatch '+ident)
                if ident not in pages[pid].get('evidence_ids',[]):err('evidence/page backlink mismatch '+ident)
    covered=set()
    for c in d.get('coverage',[]):
        eid=c.get('evidence_id');status=c.get('disposition')
        if eid not in evidence:err('coverage unknown evidence '+str(eid))
        if eid in covered:err('duplicate coverage disposition '+str(eid))
        covered.add(eid)
        if status not in {'included','merged','deferred','excluded'}:err('invalid coverage disposition '+str(eid))
        if not c.get('reason'):err('coverage needs reason '+str(eid))
        if status in {'included','merged'} and not c.get('destination'):err('coverage needs destination '+str(eid))
        if status=='merged' and (c.get('destination') not in evidence or c.get('destination')==eid):err('invalid merge target '+str(eid))
        if status=='included' and c.get('destination') not in claims and c.get('destination') not in declared_destinations:err('included destination not declared '+str(eid))
    for eid in evidence:
        if eid not in covered:err('missing forward coverage '+eid)
    for ident,c in claims.items():
        status=c.get('status')
        if not c.get('text'):err('empty claim '+ident)
        if status not in {'supported','uncertain','synthetic','interpretation'}:err('invalid claim status '+ident)
        if status in {'supported','interpretation'} and not c.get('evidence_ids'):err('claim lacks evidence '+ident)
        for eid in c.get('evidence_ids',[]):
            if eid not in evidence:err('claim unknown evidence '+ident)
            elif status=='supported' and evidence[eid].get('status') in {'synthetic','pending','disputed'}:err('supported claim uses unsuitable evidence '+ident)
    return errors

def main():
    d=json.loads(Path(sys.argv[1]).read_text());errors=validate(d)
    print(json.dumps({'structural_status':'FAIL' if errors else 'PASS','errors':errors,'limits':'No semantic entailment, source authenticity, source-forward page sampling, OCR, privacy or retrieval checks.'},indent=2))
    return bool(errors)
if __name__=='__main__':sys.exit(main())
