#!/usr/bin/env python3
"""Read-only chapter/story/dispatch identity diagnostics. No claims, mail or mutations.
A clear result is NOT source/curriculum/actor approval or distributed writer fencing.
Explicit mail selection only: historical mail is not automatically a current dispatch.
"""
import argparse
import json
from pathlib import Path
import re
from freeze_chief_inputs_040 import git, revision, chapter_paths
RECORD=re.compile(r'^R2-034-(H\d\d)-BASELINE$')
PATH=re.compile(r'history/book/src/[A-Za-z0-9_-]+\.html')

def audit(story,expected_path,mail=None):
    sid=story.get('id','');match=RECORD.fullmatch(sid)
    if not match:raise ValueError('Select an R2-034 chapter baseline story')
    findings=[]
    def add(code,detail):findings.append({'code':code,'detail':detail})
    state=story.get('state');owner=story.get('assignee')
    if state=='READY' and owner:add('READY_ALREADY_HAS_ASSIGNEE','Current claim requires READY and no assignee; Chief must reconcile reservation versus real claim, not blindly clear ownership.')
    if state in ('IN_PROGRESS','CHANGES_REQUIRED','RESULT_SUBMITTED') and not owner:add('EXECUTION_STATE_MISSING_OWNER','Actual execution/submission identity is missing.')
    if state not in ('PROPOSED','READY','IN_PROGRESS','BLOCKED','RESULT_SUBMITTED','CHANGES_REQUIRED','ACCEPTED','CLOSED'):add('UNKNOWN_STATE','No authoritative state contract.')
    if 'status'in story and story['status']!=state:add('CONFLICTING_STATUS','status cannot override canonical state.')
    desc=story.get('description','')
    paths=set(PATH.findall(desc))
    if paths!={expected_path}:add('STORY_CHAPTER_PATH_MISMATCH',{'expected':expected_path,'observed':sorted(paths)})
    if mail is not None:
        body=mail.get('body','')
        if not isinstance(body,str):raise ValueError('Mail body must be string')
        ids=set(re.findall(r'R2-034-H\d\d-BASELINE',body))
        if ids!={sid}:add('DISPATCH_STORY_ID_MISMATCH',{'expected':sid,'observed':sorted(ids)})
        observed=set(PATH.findall(body))
        if observed!={expected_path}:add('DISPATCH_CHAPTER_PATH_MISMATCH',{'expected':expected_path,'observed':sorted(observed)})
    return {'story_id':sid,'chapter_id':match[1],'expected_path':expected_path,'observed_state':state,'observed_assignee':owner,'findings':findings,'disposition':'STOP_AFFECTED_DISPATCH_AND_RECONCILE'if findings else'NO_STRUCTURAL_MISMATCH_NOT_EXECUTION_APPROVAL','limits':'Does not understand historical scope, prove curriculum coverage, source facts, exact working bytes, real identity, required approvals or canonical claim. Human/AI actual scope review and040bytevalidatorstillrequired.'}

def inspect(ref,story_id,mail_id=None):
    if not RECORD.fullmatch(story_id):raise ValueError('Invalid chapter baseline ID')
    rev=revision(ref);cid=RECORD.fullmatch(story_id)[1];expected=chapter_paths(rev)[cid]
    story=json.loads(git('show',rev+':work/coordination-v1/data/stories/'+story_id+'.json'))
    mail=None;mail_path=None
    if mail_id:
        if not re.fullmatch(r'[a-f0-9]{32}',mail_id):raise ValueError('Invalid mail ID')
        candidates=[p for p in git('ls-tree','-r','--name-only',rev,'work/coordination-v1/data/mail/').decode().splitlines()if p.endswith('/'+mail_id+'.json')]
        if len(candidates)!=1:raise ValueError('Mail must have one unique stored path')
        mail_path=candidates[0];mail=json.loads(git('show',rev+':'+mail_path))
    result=audit(story,expected,mail);result.update(input_revision=rev,mail_path=mail_path);return result
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ref',required=True);p.add_argument('--story-id',required=True);p.add_argument('--mail-id');p.add_argument('--output',type=Path);a=p.parse_args()
    try:r=inspect(a.ref,a.story_id,a.mail_id)
    except (ValueError,KeyError,TypeError,OSError)as e:p.error(str(e))
    out=json.dumps(r,indent=2)+'\n'
    if a.output:a.output.write_text(out,encoding='utf-8')
    print(out,end='');raise SystemExit(2 if r['findings']else 0)
