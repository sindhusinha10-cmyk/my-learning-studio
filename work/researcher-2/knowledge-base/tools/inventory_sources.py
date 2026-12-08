"""Read-only inventory of tracked PDF/EPUB/DOCX candidates, not source acceptance.
Run from repo root. Optional pymupdf supplies PDF metadata without extracting prose.
"""
import argparse, collections, hashlib, json, subprocess
from pathlib import Path
import os

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',default=str(Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])))/'inventory'));args=ap.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    try:import pymupdf
    except ImportError:pymupdf=None
    pin=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    paths=subprocess.check_output(['git','ls-files','-z','*.pdf','*.epub','*.docx']).decode().split('\0')
    rows=[]
    for name in sorted(x for x in paths if x):
        p=Path(name); in_shelf=('/resource/' in name or '/reference/' in name)
        row={'path':name,'inventory_ref':pin,'classification':'source_candidate' if in_shelf else 'other_tracked_document_requires_triage','authority_status':'UNREVIEWED','rights_status':'UNREVIEWED_NO_EXTERNAL_UPLOAD','edition_status':'UNVERIFIED','subject_hint':name.split('/')[0], 'metadata_status':'NOT_OPENED','pages':None}
        if not p.is_file():row['availability']='MISSING_FROM_WORKTREE';rows.append(row);continue
        row.update(availability='PRESENT',bytes=p.stat().st_size,sha256=digest(p))
        row['source_id']='SRC-'+row['sha256']
        if p.suffix.lower()=='.pdf' and pymupdf:
            try:
                with pymupdf.open(p) as d:
                    metadata=d.metadata
                    row.update(pages=len(d),metadata_status='PDF_METADATA_READ' if metadata is not None else 'PDF_METADATA_LIMITED',encrypted=bool(d.needs_pass),embedded_title=(metadata or {}).get('title',''))
                    if metadata is None: row['metadata_note']='Metadata unavailable; do not infer corrupt file or content readability.'
            except Exception as e:row.update(metadata_status='ERROR',error=type(e).__name__+': '+str(e)[:300])
        rows.append(row)
    groups=collections.defaultdict(list)
    for r in rows:
        if 'sha256' in r:groups[r['sha256']].append(r['path'])
    summary={'inventory_ref':pin,'scope':'Tracked PDF, EPUB and DOCX paths visible in current checkout. Not all source formats, all branches or official-source completeness.','total_paths':len(rows),'source_candidate_paths':sum(r['classification']=='source_candidate' for r in rows),'unique_present_byte_objects':len(groups),'exact_duplicate_groups':[{'sha256':k,'paths':v} for k,v in groups.items() if len(v)>1],'availability':dict(collections.Counter(r['availability'] for r in rows)),'metadata_status':dict(collections.Counter(r['metadata_status'] for r in rows)),'source_reading':'NOT PERFORMED; page count is not extracted-page coverage','next':'Implementor1 triages candidates; Auditor1 validates identity/authority/edition/rights; preserve aliases of duplicate byte objects.'}
    (out/'SOURCE-CANDIDATES.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=True)+'\n' for r in rows))
    (out/'INVENTORY-SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='exact_duplicate_groups'},indent=2))
if __name__=='__main__':main()
