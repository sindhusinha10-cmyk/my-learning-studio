"""Bounded LOCAL PDF slicing. Defaults to metadata only. Never sends an LLM request.
Requires PyMuPDF. This does not discover/validate historical claims or token budgets.
"""
import argparse,hashlib,json,re
from pathlib import Path
import pymupdf

def pages_arg(value,max_pages):
 result=[]
 for part in value.split(','):
  if not re.fullmatch(r'[1-9][0-9]*(?:-[1-9][0-9]*)?',part):raise ValueError('Pages must be positive explicit PDF positions/ranges')
  nums=list(map(int,part.split('-')));a=nums[0];b=nums[-1]
  if b<a or b-a+1>max_pages:raise ValueError('Reversed or oversized page range')
  result.extend(range(a,b+1))
  if len(result)>max_pages:raise ValueError('Page limit exceeded; split explicitly')
 if len(set(result))!=len(result):raise ValueError('Duplicate page positions')
 return result

def inspect(source,expected_sha,pages,max_pages=20,max_chars=60000):
 if not re.fullmatch('[0-9a-f]{64}',expected_sha):raise ValueError('Full lowercase SHA256 required')
 if not 1<=max_pages<=20 or not 1<=max_chars<=120000:raise ValueError('Invalid bounded limits')
 p=Path(source);sha=hashlib.sha256(p.read_bytes()).hexdigest()
 if sha!=expected_sha:raise ValueError('Source hash mismatch; no fallback')
 nums=pages_arg(pages,max_pages);records=[];text=[]
 with pymupdf.open(p) as doc:
  if doc.needs_pass:raise ValueError('Encrypted source; no bypass')
  for n in nums:
   if n>len(doc):raise ValueError('Page exceeds source')
   t=doc[n-1].get_text('text');nonspace=''.join(t.split())
   flags=[]
   if len(nonspace)<100:flags.append('LOW_TEXT_NEEDS_VISUAL')
   if any(ord(c)<32 and c not in '\n\r\t' for c in t) or '\ufffd' in t:flags.append('SUSPECT_ENCODING')
   if len(nonspace)<250 and any(x in t.lower() for x in ['telegram','instant updates']):flags.append('OVERLAY_ONLY_SUSPECTED')
   records.append({'pdf_page':n,'printed_label':None,'printed_label_status':'REQUIRES_PAGE_INSPECTION','characters':len(t),'flags':flags,'extracted_text_sha256':hashlib.sha256(t.encode()).hexdigest()})
   text.append(f'\n## PDF {n}; printed label UNVERIFIED\n\n'+t)
 payload=''.join(text)
 if len(payload)>max_chars:raise ValueError('Character cap exceeded; do not truncate, split/re-scope the page selection')
 report={'source_path':str(p),'source_sha256':sha,'source_id':'SRC-'+sha,'pdf_page_count':len(records),'selected_pdf_pages':nums,'character_count_with_headers':len(payload),'pages':records,'method':'LOCAL_PYMUPDF_TEXT_NOT_OCR','source_fidelity':'UNREVIEWED','rights_clearance':'NOT_INFERRED','token_count':None,'token_budget_state':'UNMEASURED_DO_NOT_ASSERT_15K_TO_35K','quality_state':'VISUAL_REVIEW_REQUIRED' if any(x['flags'] for x in records) else 'TEXT_PRESENT_STILL_UNREVIEWED'}
 return report,payload

def write_local(report,payload,output,authorized):
 if not authorized:raise ValueError('Explicit local-storage authorization required to write extracted text')
 root=Path('.cache').resolve();out=Path(output).resolve()
 if root not in out.parents:raise ValueError('Raw extracts must stay under excluded local .cache')
 if report['quality_state']=='VISUAL_REVIEW_REQUIRED':raise ValueError('Quality flags: render/inspect selected pages; do not relay broken text')
 if out.exists() or out.with_name(out.name+'.manifest.json').exists():raise FileExistsError('Immutable output or manifest already exists; use a new run path')
 out.parent.mkdir(parents=True,exist_ok=True)
 # The raw extract intentionally preserves source punctuation. Authored prose, not raw evidence, has zero-dash gates.
 with out.open('x') as f:f.write(payload)
 meta=out.with_name(out.name+'.manifest.json')
 with meta.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
 return str(out)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--sha256',required=True);p.add_argument('--pages',required=True);p.add_argument('--max-pages',type=int,default=20);p.add_argument('--max-chars',type=int,default=60000);p.add_argument('--write-local');p.add_argument('--local-storage-authorized',action='store_true');a=p.parse_args()
 try:
  report,payload=inspect(a.source,a.sha256,a.pages,a.max_pages,a.max_chars)
  if a.write_local:report['local_output']=write_local(report,payload,a.write_local,a.local_storage_authorized)
  print(json.dumps(report,indent=2))
 except (ValueError,FileExistsError,OSError) as e:p.exit(1,json.dumps({'status':'ERROR','reason':str(e)})+'\n')
