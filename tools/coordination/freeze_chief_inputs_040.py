#!/usr/bin/env python3
"""Freeze actual Git chapter inputs; fail closed on changes. Never dispatches or edits books.
Local files, served routes and external staged manuscripts need separate runtime identity checks.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from build_chief_handbook_039 import Headings, clean
ROOT=Path(__file__).resolve().parents[2]
def git(*args):
    r=subprocess.run(['git','-C',str(ROOT),*args],capture_output=True,timeout=60)
    if r.returncode:raise ValueError(r.stderr.decode(errors='replace')[:500])
    return r.stdout

def revision(ref):
    if not isinstance(ref,str) or not ref or ref.startswith('-'):raise ValueError('Unsafe ref')
    return git('rev-parse','--verify',ref+'^{commit}').decode().strip()
def chapter_paths(rev):
    paths=git('ls-tree','-r','--name-only',rev,'history/book/src/').decode().splitlines()
    result={}
    for path in paths:
        match=re.fullmatch(r'history/book/src/(\d\d)-[^/]+\.html',path)
        if not match:continue
        num=int(match[1])
        if not 1<=num<=28:continue
        if path.endswith('-v2.html'):continue  # Record separately, do not assume served identity.
        cid=f'H{num:02d}'
        if cid in result:raise ValueError('Ambiguous primary chapter '+cid)
        result[cid]=path
    if set(result)!={f'H{i:02d}'for i in range(1,29)}:raise ValueError('Expected exactly28unambiguousprimarychapters')
    return result

def freeze(ref):
    rev=revision(ref);chapters=[]
    for cid,path in sorted(chapter_paths(rev).items()):
        raw=git('show',rev+':'+path);p=Headings();p.feed(raw.decode('utf-8'));seen={};topics=[]
        for i,t in enumerate(p.rows,1):
            text=t['raw_heading'];seen[text]=seen.get(text,0)+1
            topics.append(dict(t,occurrence=seen[text],instruction_id=f'{cid}-040-HEAD-{i:03d}',evidence_status='MECHANICALLY_EXTRACTED_NOT_SOURCE_OR_SYLLABUS_ACCEPTED'))
        chapters.append({'chapter_id':cid,'input_revision':rev,'path':path,'git_blob':git('rev-parse',rev+':'+path).decode().strip(),'manuscript_sha256':hashlib.sha256(raw).hexdigest(),'topics':topics,'served_identity':'NOT_VERIFIED','source_syllabus_acceptance':'NOT_ESTABLISHED','on_mismatch':'STOP_AFFECTED_DISPATCH_AND_REFREEZE_REVIEW'})
    return {'version':1,'input_revision':rev,'chapters':chapters,'scope':'PinnedGitprimarychapterinputsonly;H16v2/staging/servedidentitymustbeseparatelyreconciled','dispatch_authority':'NONE: actual gates, current file validation and canonical claim still required'}

def verify(register,target_ref,chapter_id=None,worktree=None):
    rev=revision(target_ref);failures=[];checked=0
    chapters=register['chapters']
    if chapter_id:
        chapters=[c for c in chapters if c['chapter_id']==chapter_id]
        if not chapters:raise ValueError('Unknown chapter selection')
    elif len(chapters)!=28 or {c['chapter_id']for c in chapters}!={f'H{i:02d}'for i in range(1,29)}:
        raise ValueError('Register must contain28uniquechapters')
    if not re.fullmatch(r'[a-f0-9]{40,64}',register['input_revision']):raise ValueError('Invalid input revision')
    for c in chapters:
        path=c['path'];parts=PurePosixPath(path).parts
        if not path.startswith('history/book/src/') or '..'in parts or not path.endswith('.html'):raise ValueError('Unsafe manuscript path')
        if c['input_revision']!=register['input_revision']:raise ValueError('Mixed input revisions')
        frozen=git('show',c['input_revision']+':'+path)
        if hashlib.sha256(frozen).hexdigest()!=c['manuscript_sha256'] or git('rev-parse',c['input_revision']+':'+path).decode().strip()!=c['git_blob']:raise ValueError('Tampered/incorrect frozen identity')
        parser=Headings();parser.feed(frozen.decode('utf-8'))
        if [(r['level'],r['raw_heading'],r['dom_id'])for r in parser.rows]!=[(r['level'],r['raw_heading'],r['dom_id'])for r in c['topics']]:raise ValueError('Frozen headings do not match input')
        checked+=1
        try:current=git('show',rev+':'+path)
        except ValueError:
            failures.append({'chapter_id':c['chapter_id'],'reason':'TARGET_PATH_MISSING','path':path});continue
        if hashlib.sha256(current).hexdigest()!=c['manuscript_sha256']:
            failures.append({'chapter_id':c['chapter_id'],'reason':'TARGET_HASH_MISMATCH','path':path})
        if worktree:
            base=Path(worktree).resolve();local=(base/path).resolve()
            if not local.is_relative_to(base):raise ValueError('Worktree path escaped root')
            if not local.is_file() or hashlib.sha256(local.read_bytes()).hexdigest()!=c['manuscript_sha256']:
                failures.append({'chapter_id':c['chapter_id'],'reason':'WORKTREE_MISSING_OR_DIRTY_INPUT','path':path})
    return {'status':'STOP_AFFECTED_DISPATCH'if failures else 'INPUT_BYTES_MATCH_NOT_EXECUTION_APPROVAL','checked':checked,'frozen_revision':register['input_revision'],'target_revision':rev,'worktree_checked':str(worktree)if worktree else 'NOT_CHECKED: runtime must validate actual file/served identity before writes','failures':failures,'limits':'Noactor/source/blueprintapproval/canonicalclaim/servedrouteauthenticationprovided. Revalidatebeforewrite: nofilesystemlockorTOCTOUprotection.'}

def handbook(register,contract):
    rev=register['input_revision'];lines=['# R2-040 corrected pinned Chief application handbook','','Supersedes039chapterinputcardsONLY. Original039retainedashistoricalevidence. Actual independent review and runtime acceptance remain pending.','',f'Input revision: `{rev}`. Pin/hash mismatch means STOP affected dispatch, never approximately continue.','','## Common contract','',contract.rstrip(),'','## Corrected chapter cards','']
    for c in register['chapters']:
        cid=c['chapter_id'];lines += [f'## {cid}',f'- Actual pinned input: `{rev}:{c["path"]}`.',f'- SHA256: `{c["manuscript_sha256"]}`; Gitblob `{c["git_blob"]}`.',f'- STOP affected dispatch if actual target path/bytes differ. Invoke freeze_chief_inputs_040.py check on this chapter and actual worktree; current served/staged identity needs separate reconciliation.',f'- Input topics are observed headings, not accepted syllabus, source truth or story quota. Chief must find missing topics and respect existing owners/reviews.','']
        for t in c['topics']:
            key=t['instruction_id'];heading=clean(t['raw_heading'])
            lines += [f'### {key}: {heading}',f'- Locate occurrence{t["occurrence"]} ({t["level"]}) in `{rev}:{c["path"]}`; freeze real blockID/current file/served hash before assigning work.',f'- STOP on path/hash mismatch; do not navigate old039headingsascurrentinput. Changes need new frozen packet and affected reviewer revalidation.',f'- Scope `{heading}` by actual syllabus/questions/prerequisites and adjacent topic boundaries; add genuinely missing topics, do not assume heading sufficiency.',f'- Compare applicable book/edition/page claims with actual `{key}` prose, diagrams, timelines, answers and text twins; bounded versioned extracts, wholePDFoutsidecontext.',f'- Supported adequately present=>KEEPwithactualsource/currentblocklocators; missingrelevantfact=>stageddelta,learnerpurpose,insertiontargetanduncertainty;unreadstaysUNREAD.',f'- Resolve contradictory dates/regions/interpretations with qualified source criticism, not majority vote or fabricated source support; preserve unresolved gaps.',f'- Chief assigns only actual eligible scoped worker/child through existing READY/dependency/capability/recusal/blueprint gates and authoritative single claim; no duplicate writer.',f'- Reserve an actual different reviewer for current `{key}` source, teaching and visual/answer consistency; self-authored repairs cannot accept themselves.',f'- On detected material deviation fence only affected writes, preserve evidence, notify actual Chief/peer, correct or replan and independently retest before resuming.',f'- Checkpoint actual last source/page/claim and next unresolved source/topic cell; report KEEP/REPAIR/OPEN/NOT_APPLICABLE_WITH_REASON and actual evidence/NOT_RUN, not a completed-coverage claim.','']
    return '\n'.join(lines).rstrip()+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    f=sub.add_parser('freeze');f.add_argument('--ref',required=True);f.add_argument('--output-dir',type=Path,required=True)
    c=sub.add_parser('check');c.add_argument('--register',type=Path,required=True);c.add_argument('--target-ref',required=True);c.add_argument('--chapter');c.add_argument('--worktree',type=Path)
    a=p.parse_args()
    try:
        if a.cmd=='freeze':
            reg=freeze(a.ref);a.output_dir.mkdir(parents=True,exist_ok=True);(a.output_dir/'TOPIC-REGISTER.json').write_text(json.dumps(reg,indent=2)+'\n',encoding='utf-8');text=handbook(reg,(ROOT/'work/design/chief-execution-039/OPERATING-CONTRACT.md').read_text());(a.output_dir/'CHIEF-CORRECTED-INSTRUCTIONS.md').write_text(text,encoding='utf-8');print(json.dumps({'input_revision':reg['input_revision'],'chapters':len(reg['chapters']),'heading_occurrences':sum(len(c['topics'])for c in reg['chapters']),'handbook_lines':len(text.splitlines())},indent=2))
        else:
            result=verify(json.loads(a.register.read_text()),a.target_ref,a.chapter,a.worktree);print(json.dumps(result,indent=2));return 2 if result['failures']else 0
    except (ValueError,KeyError,TypeError,OSError)as e:p.error(str(e))
    return 0
if __name__=='__main__':raise SystemExit(main())
