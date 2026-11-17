"""Verify excluded pilot inputs; optionally reacquire pinned mirrors via gh.
No uploads, credential access or official-host authentication. Default: verify only.
"""
from pathlib import Path
import os
import argparse,hashlib,json,subprocess
R=Path(os.environ.get('R2_KB_ROOT',str(Path(__file__).resolve().parents[1])))
def run(fetch=False):
 manifest=json.loads((R/'prepared/SUPPLEMENTAL-SOURCE-ORIGINS.json').read_text());results=[]
 for item in manifest:
  p=Path(item['local_path'])
  if not p.is_file() and fetch:
   p.parent.mkdir(parents=True,exist_ok=True)
   endpoint=f"repos/{item['repository']}/contents/{item['repository_path']}?ref={item['commit']}"
   response=subprocess.run(['gh','api',endpoint,'-H','Accept: application/vnd.github.raw+json'],capture_output=True)
   if response.returncode:
    results.append({'path':str(p),'status':'FETCH_FAILED','detail':response.stderr.decode(errors='replace')[:200]});continue
   data=response.stdout
   if hashlib.sha256(data).hexdigest()!=item['sha256']:
    results.append({'path':str(p),'status':'FETCH_HASH_MISMATCH_NOT_SAVED'});continue
   p.write_bytes(data)
  status='MISSING_REACQUISITION_NEEDED'
  if p.is_file():status='HASH_MATCH' if hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'] else 'HASH_MISMATCH_NOT_OVERWRITTEN'
  results.append({'path':str(p),'status':status,'limit':item['provenance_limit']})
 print(json.dumps(results,indent=2));return all(r['status']=='HASH_MATCH' for r in results)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--fetch',action='store_true',help='Explicit local-only reacquisition of missing pinned mirrors');a=ap.parse_args();raise SystemExit(0 if run(a.fetch) else 1)
