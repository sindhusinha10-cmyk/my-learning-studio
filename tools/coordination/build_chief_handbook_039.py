#!/usr/bin/env python3
"""Build a requested procedural handbook from existing headings, NOT syllabus/source acceptance.
No runtime dispatch, manuscript edits, story creation or privileged state changes.
"""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import json
import re
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'work/design/chief-execution-039'
class Headings(HTMLParser):
    def __init__(self):super().__init__();self.rows=[];self.tag=None;self.buf=[];self.attrs={}
    def handle_starttag(self,tag,attrs):
        if tag in ('h2','h3'):
            if self.tag:raise ValueError('Nested heading requires manual inspection')
            self.tag=tag;self.buf=[];self.attrs=dict(attrs)
    def handle_data(self,text):
        if self.tag:self.buf.append(text)
    def handle_endtag(self,tag):
        if self.tag==tag:
            self.rows.append({'level':tag,'raw_heading':' '.join(''.join(self.buf).split()),'dom_id':self.attrs.get('id')});self.tag=None

def clean(s):return s.replace('\u2013','-').replace('\u2014','-').replace('\n',' ')
def build():
    chapters=[]
    focus={}
    for line in (ROOT/'work/researcher-2/CHAPTER-FEATURE-AND-TEAM-MAP-033.md').read_text().splitlines():
        if re.match(r'\| H\d\d \|',line):
            cells=[c.strip()for c in line.strip('|').split('|')];focus[cells[0]]=cells[-1]
    for path in sorted((ROOT/'history/book/src').glob('*.html')):
        if not re.match(r'^\d\d-',path.name):continue
        number=int(path.name[:2]);cid=f'H{number:02d}';raw=path.read_bytes();parser=Headings();parser.feed(raw.decode('utf-8'))
        counts={}
        topics=[]
        for index,row in enumerate(parser.rows,1):
            h=row['raw_heading'];counts[h]=counts.get(h,0)+1
            topics.append(dict(row,occurrence=counts[h],instruction_id=f'{cid}-HEAD-{index:03d}',evidence_status='MECHANICALLY_EXTRACTED_NOT_SOURCE_OR_SYLLABUS_ACCEPTED'))
        chapters.append({'chapter_id':cid,'path':str(path.relative_to(ROOT)),'manuscript_sha256':hashlib.sha256(raw).hexdigest(),'focus':focus[cid],'feature':{'H16':'F-H16-CONTINUATION','H17':'F-H17','H20':'F-H20'}.get(cid,f'F-{cid}-CHAPTER'),'topics':topics,'canonical_served_identity':'UNVERIFIED_BY_THIS_GENERATOR','syllabus_completeness':'UNVERIFIED'})
    assert len(chapters)==28
    register={'schema_version':1,'purpose':'Actual local heading occurrences as navigation candidates, not fixed task quota or complete curriculum','baseline_factory_inspected':'bb41751bc62f459836097d4993b0552d3b627cee','chapters':chapters}
    (OUT/'TOPIC-REGISTER.json').write_text(json.dumps(register,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
    lines=['# Chief comprehensive execution handbook R2-039','','Status: PROPOSED_FOR_INDEPENDENT_REVIEW; no live execution claim.','','Read README.md first; this is a reference to slice into actual scoped worker packets, not one giant chat injection.','','## Part I: common operating contract','']
    lines+=(OUT/'OPERATING-CONTRACT.md').read_text().splitlines()
    lines+=['','## Part II: chapter and actual-heading application cards','','Heading text below is observed local input, not a factual endorsement. Repeated headings remain distinct occurrences. All cells start UNVERIFIED until actual work supplies evidence.','Each card describes checks to reconcile into existing stories. It is not a task-count quota or permission to execute unapproved work.','']
    for c in chapters:
        cid=c['chapter_id'];feature=c['feature']
        lines += [f'## {cid}: {Path(c["path"]).stem[3:].replace("-"," ")}',f'- Input manuscript: `{c["path"]}`.',f'- Frozen local inputSHA256: `{c["manuscript_sha256"]}`; resolve actual served/staging identity before writes.',f'- Feature: `{feature}`; reuse actual existing stories and preserve current owners/review receipts.',f'- Chapter-specific review focus: {clean(c["focus"])}.',f'- First Chief action for {cid}: reconcile actual syllabus, prior baseline, current sources and prerequisite/adjacent chapter boundaries; heading presence is insufficient.',f'- Assign {cid} work only after current claim/dependency/capability/blueprint gates; reserve actual different source/teaching/visual reviewers as applicable.',f'- Keep {cid} source-by-topic cursor, actual coverage dispositions, question/visual deltas, acceptance ledger and next eligible task in the existing stores.',f'- Close {cid} only on current-byte independent chapter evidence, including factual/teaching/technical/rights/AT/print/human gates, not this procedural card.','']
        for t in c['topics']:
            key=t['instruction_id'];heading=clean(t['raw_heading']);occ=t['occurrence']
            lines += [f'### {key}: {heading}',f'- Locate occurrence{occ} ({t["level"]}) in `{c["path"]}`; map stable blockID and current hash, preserving any duplicate-ID/heading issue.',f'- Scope: ask what `{heading}` must teach within {cid}; check actual syllabus, question demand, prerequisite and adjacent-topic omissions before assuming adequacy.',f'- Book pass: select actual relevant source/edition/page spans for `{key}` from existing read ledger; hash input and record PDF versus printed locator before comparing claims.',f'- Already-present pass: link each supported current `{key}` claim to its actual paragraph/table/answer/visual twin and page evidence; KEEP rather than duplicate adequate explanation.',f'- Missing-fact pass: record relevant absent or misleading `{key}` claims as proposed deltas with source, uncertainty, learner value and exact insertion target; unread remains UNREAD.',f'- Contradiction pass: inspect chronology, geography, terms and author perspectives affecting `{key}`; preserve conflicting evidence and seek qualified independent resolution.',f'- Teaching/visual pass: check `{key}` causal explanation, vocabulary and prerequisites; propose meaningful diagrams/maps/timelines only when useful and keep rendered labels/text twins consistent.',f'- Assignment: Chief reconciles `{key}` gaps into existing story or minimal new proposal; name actual eligible writer/child/reviewer and current inputs, outputs, gates and dependencies.',f'- Independent check: a different qualified reviewer examines current `{key}` high-impact claims plus independently chosen samples and rendered teaching/answer/visual consistency; author cannot accept.',f'- Cursor and deviation: checkpoint actual `{key}` last source/page/claim and next unresolved cell; immediately fence affected wrong/unauthorized writes on detection, notify Chief and retest corrections.',f'- Exit/handoff: report `{key}` KEEP/REPAIR/OPEN/NOT_APPLICABLE_WITH_REASON, actual evidence/NOT_RUN, owner and next topic/source; do not equate this instruction with completed work.','']
    lines+=['## Final Chief dispatch checkpoint','- Publish own analysis/dispositions and actual next assignments using this package and current canonical pool; do not copy assertions of finished book coverage.','- Record reviewers, changed input hashes, unresolved decisions and actual cadence evidence. No instruction document can guarantee unattended intervention by itself.','']
    (OUT/'CHIEF-COMPREHENSIVE-INSTRUCTIONS.md').write_text('\n'.join(lines),encoding='utf-8')
    return {'chapters':len(chapters),'heading_occurrences':sum(len(c['topics'])for c in chapters),'handbook_lines':len((OUT/'CHIEF-COMPREHENSIVE-INSTRUCTIONS.md').read_text().splitlines()),'status':'AUTHORED_PROCEDURES_NOT_EXECUTED'}
if __name__=='__main__':print(json.dumps(build(),indent=2))
