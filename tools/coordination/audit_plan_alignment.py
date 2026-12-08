#!/usr/bin/env python3
"""Pinned read-only policy/evidence checks. Findings are not full factual or learner acceptance."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],timeout=45)
def inspect(ref):
    revision=git('rev-parse',ref+'^{commit}').decode().strip()
    def text(path):return git('show',revision+':'+path).decode()
    paths={'chapter':'history/book/src/17-great-revolt-1857.html','map':'work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md','review':'work/reports/US-11-H17-TEACHING-REVIEW.md','image':'work/coordination-v1/data/stories/IMG-H17-01.json','config':'work/coordination-v1/data/config.json','daemon':'tools/avd_mailbox_daemon.py'}
    docs={};errors=[]
    for key,path in paths.items():
        try:docs[key]=text(path)
        except subprocess.CalledProcessError:errors.append({'path':path,'error':'NOT_AVAILABLE_AT_REF'})
    findings=[]
    def add(code,verdict,evidence,action):findings.append({'id':code,'verdict':verdict,'evidence':evidence,'next_action':action})
    chapter=docs.get('chapter','')
    if chapter:
        sha=hashlib.sha256(chapter.encode()).hexdigest()
        matches=[i for i,line in enumerate(chapter.splitlines(),1) if '1:3' in line]
        add('H17-PRIOR-REPAIR','FAIL' if sha=='4354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a' else 'REVIEW_REQUIRED',{'sha256':sha,'1_to_3_lines':matches},'Adjudicate prior source findings, apply approved repair and independently retest exact changed bytes.')
    counts=Counter()
    for line in docs.get('map','').splitlines():
        if line.startswith('| S'):
            cells=[c.strip() for c in line.split('|')]
            if len(cells)>3 and cells[3] in ('SUPPORTED_REPO','UNSUPPORTED','VERIFIED_LEDGER','CONFLICT'):counts[cells[3]]+=1
    add('SOURCE-CLOSURE','FAIL' if counts['UNSUPPORTED']+counts['CONFLICT'] else 'NOT_ASSESSED',dict(counts),'Inspect source locators for open rows. Repository ledger labels alone are not external verification.')
    review=docs.get('review','')
    if 'UNCONDITIONALLY APPROVED' in review and counts['UNSUPPORTED']+counts['CONFLICT']:
        add('REVIEW-CONTRADICTION','FAIL',{'review':paths['review'],'open_source_rows':counts['UNSUPPORTED']+counts['CONFLICT']},'Withdraw release inference pending scope/source adjudication and independent author-conflict assessment; retain raw report.')
    config=json.loads(docs.get('config','{}'))
    add('DISTINCT-SESSION-ROUTING','BLOCKED' if len(config.get('agents',[]))==7 else 'REVIEW_REQUIRED',{'registered_agents':config.get('agents',[])},'Chief confirms actual new sessions and registers authorized separate routes. Mail aliases are not distinct authenticated voters.')
    daemon=docs.get('daemon','')
    add('AUTO-ACK-SEMANTICS','FAIL' if 'Auto-ACK by zero-token listener' in daemon and 'RECEIVER_ACK' in daemon else 'NOT_ASSESSED',{'path':paths['daemon']},'Separate transport receipt from actual read/worker acceptance; observer cannot satisfy approval quorum.')
    image=json.loads(docs.get('image','{}'));brief=image.get('image_brief',{})
    details=['9-pounder','clear morning','visible anguish','52nd']
    found=[d for d in details if d in json.dumps(brief)]
    add('IMAGE-SOURCE-READINESS','REVIEW_REQUIRED',{'story_state':image.get('state'),'scene_details_requiring_locator_check':found,'source_refs':brief.get('source_refs')},'READY/schema fields are not historical proof. Auditor3 verifies precise scene claims/rights, narrows unsupported detail, then creates authorized illustration; separate reviewer.')
    return {'revision':revision,'scope':'Exact pinned repository consistency checks, not complete source/browser/AT/print or subagent execution verification','source_paths':paths,'errors':errors,'findings':findings,'summary':dict(Counter(f['verdict'] for f in findings))}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ref',default='refs/remotes/origin/arena/deepai-master-factory');p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    result=inspect(a.ref);a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result['summary']))
if __name__=='__main__':main()
