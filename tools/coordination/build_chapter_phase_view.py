#!/usr/bin/env python3
"""Read-only pinned manuscript heading census and unverified phase visualization."""
import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess

class Headings(HTMLParser):
    def __init__(self):
        super().__init__(); self.rows=[]; self.active=None; self.parts=[]
    def handle_starttag(self, tag, attrs):
        if re.fullmatch('h[1-6]',tag): self.active=int(tag[1]); self.parts=[]
    def handle_data(self,data):
        if self.active: self.parts.append(data)
    def handle_endtag(self,tag):
        if self.active and tag=='h'+str(self.active):
            self.rows.append({'level':self.active,'text':' '.join(''.join(self.parts).split())}); self.active=None

PHASES=['P0','P1','P1.5','P2','P2.5','P3','P4','P5','P6','P7','P7.5','P8','P9','P10','P10.5','P11','P12','P13','P14','P15','P16']
def build(ref, output):
    def git(*args): return subprocess.check_output(['git',*args])
    rev=git('rev-parse',ref+'^{commit}').decode().strip()
    paths=git('ls-tree','-r','--name-only',rev).decode().splitlines()
    chapters=[]
    for path in paths:
        if not re.fullmatch(r'history/book/src/\d\d-.*\.html',path) or path.endswith('-v2.html'): continue
        data=git('show',rev+':'+path); parser=Headings(); parser.feed(data.decode())
        chapters.append({'id':'H'+Path(path).name[:2],'path':path,'sha256':hashlib.sha256(data).hexdigest(),'headings':parser.rows,'h2_topic_candidates':sum(h['level']==2 for h in parser.rows),'h3_subtopic_candidates':sum(h['level']==3 for h in parser.rows),'phases':{p:{'status':'UNVERIFIED','evidence':None,'reviewer':None,'verdict':None} for p in PHASES}})
    value={'revision':rev,'scope':'History primary-named manuscript census, NOT syllabus coverage or phase acceptance. H2/H3 are structural candidates including exercises/appendices. Canonical H16 v2 and served routes require auditor reconciliation. No phase artifacts audited by this generator.','phase_ids':PHASES,'separate_gates':['Track A continuous claim KB','P10-A/B lane responsibilities within P10, verify protocol','Gate F final release'],'chapters':chapters}
    output.mkdir(parents=True,exist_ok=True); (output/'chapter-phase-data.json').write_text(json.dumps(value,indent=2)+'\n')
    esc=html.escape
    cells=''.join('<th>'+p+'</th>' for p in PHASES)
    rows='';details=''
    for c in chapters:
        title=next((h['text'] for h in c['headings'] if h['level']==1),c['id'])
        rows+='<tr><th><a href="#'+c['id']+'">'+c['id']+'</a></th><td>'+esc(title)+'</td><td>'+str(c['h2_topic_candidates'])+'</td><td>'+str(c['h3_subtopic_candidates'])+'</td>'+''.join('<td title="Unverified: no audited phase receipt linked">?</td>' for _ in PHASES)+'</tr>'
        details+='<details id="'+c['id']+'"><summary>'+c['id']+' - '+esc(title)+'</summary><p>Manuscript: '+esc(c['path'])+'<br>SHA256: <code>'+c['sha256']+'</code></p><ul>'+''.join('<li>H'+str(h['level'])+': '+esc(h['text'])+'</li>' for h in c['headings'])+'</ul><p>Phase status for these topic/subtopic candidates: unverified. Auditor must map approved blueprint and exact-byte receipts; chapter-level evidence must not be inherited blindly.</p></details>'
    page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>History chapter and 21-phase evidence map</title><style>body{font:16px/1.5 system-ui;margin:2rem;color:#172739;background:#f5f7fb}main{max-width:1600px;margin:auto}h1{line-height:1.2}.cards{display:flex;flex-wrap:wrap;gap:1rem}.cards p{background:white;padding:1rem;border:1px solid #bbc8d5;border-radius:8px}table{border-collapse:collapse;background:white;font-size:13px}th,td{border:1px solid #c3ccd7;padding:8px}td[title]{text-align:center;background:#edf0f4}th{background:#e2ebf4}a{color:#0754a1}details{background:white;padding:1rem;margin:1rem 0;border:1px solid #c3ccd7}code{overflow-wrap:anywhere}.scroll{overflow:auto}summary{cursor:pointer;font-weight:bold}@media print{body{margin:0}.scroll{overflow:visible}table{font-size:8px}th,td{padding:2px}}</style><main><h1>History: chapter, topic and phase evidence map</h1>'''
    page+='<p>Pinned factory revision: <code>'+rev+'</code>. Structural baseline awaiting independent Auditor3 completion audit.</p><div class="cards"><p><strong>'+str(len(chapters))+'</strong> primary manuscripts</p><p><strong>'+str(sum(c['h2_topic_candidates'] for c in chapters))+'</strong> H2 topic candidates</p><p><strong>'+str(sum(c['h3_subtopic_candidates'] for c in chapters))+'</strong> H3 subtopic candidates</p><p><strong>0</strong> complete gate packages verified by this view</p></div>'
    page+='<p><strong>Legend: ? = UNVERIFIED, not failed or not done.</strong> No phase completion is inferred from headings, file presence, a story state or a green script. H2/H3 counts include exercises and appendices, not validated curricular totals. H16 v2/served baseline needs reconciliation. The 21 workflow stops are not lesson headings. Track A and Gate F are additional continuous/final controls; P10-A/B are lane responsibilities requiring confirmation.</p><div class="scroll" tabindex="0" aria-label="Scrollable chapter phase matrix"><table><caption>28 manuscript candidates by 21 workflow stops: receipt audit pending</caption><thead><tr><th>Chapter</th><th>Title</th><th>H2</th><th>H3</th>'+cells+'</tr></thead><tbody>'+rows+'</tbody></table></div><h2>Inspect candidate topics and subtopics</h2>'+details+'<p>Machine-readable source: chapter-phase-data.json. Audit request: AUDITOR3-CHAPTER-COMPLETION-AND-21-PHASE-REQUEST-023.md.</p></main></html>'
    (output/'index.html').write_text(page)
    return value
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ref',default='origin/arena/deepai-master-factory');p.add_argument('--output',type=Path,default=Path('work/researcher-2/chapter-phase-view'));a=p.parse_args();v=build(a.ref,a.output);print(json.dumps({'revision':v['revision'],'chapters':len(v['chapters']),'h2_candidates':sum(c['h2_topic_candidates'] for c in v['chapters']),'h3_candidates':sum(c['h3_subtopic_candidates'] for c in v['chapters'])}))
