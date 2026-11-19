#!/usr/bin/env python3
"""Pinned story/feature/History acceptance-evidence inventory, not automatic acceptance."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

def git(*args):
    return subprocess.check_output(['git', *args], timeout=45)

def summarize(stories):
    counts = Counter(s['state'] for s in stories)
    complete = sum(counts[k] for k in ('ACCEPTED', 'CLOSED'))
    return {'total':len(stories),'states':dict(sorted(counts.items())), 'accepted_or_closed':complete,'not_accepted':len(stories)-complete,'awaiting_review':counts['RESULT_SUBMITTED'],'executable_ready':counts['READY'], 'note':'Submitted is not accepted; READY still needs eligibility and actual claim. Count covers this structured pool only, not every historical task file.'}

def inventory(ref):
    revision = git('rev-parse', ref+'^{commit}').decode().strip()
    def read(path): return git('show', revision+':'+path)
    paths=git('ls-tree','-r','--name-only',revision).decode().splitlines()
    stories=[json.loads(read(p)) for p in paths if p.startswith('work/coordination-v1/data/stories/') and p.endswith('.json')]
    catalog=json.loads(read('work/backlog/features/catalog.json'))
    linked={sid for f in catalog['features'] for sid in f['stories']}
    ids={s['id'] for s in stories}
    chapters=[]
    for path in paths:
        if not re.match(r'history/book/src/\d\d-.*\.html$',path) or path.endswith('-v2.html'): continue
        data=read(path)
        chapters.append({'path':path,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'acceptance_status':'NOT_ESTABLISHED_BY_THIS_INVENTORY'})
    return {'revision':revision,'story_summary':summarize(stories),'stories':[{'id':s['id'],'title':s['title'],'state':s['state'],'assignee':s.get('assignee'),'review_present':bool(s.get('review'))} for s in stories],'features':len(catalog['features']),'unbundled_story_ids':sorted(ids-linked),'catalog_missing_story_ids':sorted(linked-ids),'history':{'primary_named_chapter_files':len(chapters),'fully_accepted_chapters_verified_by_this_check':0,'meaning':'No full current-hash source/teaching/technical/human/release package established by this scoped inventory; this is NOT proof every chapter is defective. File existence and unrelated-volume reports are not History acceptance. Full book-wide substantive review remains pending.','alternate_h16_present':'history/book/src/16-advent-europeans-expansion-v2.html' in paths,'chapters':chapters}}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ref',default='origin/arena/deepai-master-factory');p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    value=inventory(a.ref);a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(value,indent=2)+'\n');print(json.dumps(value['story_summary']));print('Unbundled:',value['unbundled_story_ids'])

if __name__=='__main__':main()
