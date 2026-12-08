#!/usr/bin/env python3
"""Structural design checks, not historical/pedagogical approval."""
import argparse
import json
from pathlib import Path

KINDS = {'book','part','chapter','topic','subtopic','section'}
BLOCKS = {'explanation','prerequisite_bridge','historical_story','hypothetical_case',
          'data','table','svg','image','current_context','comparison','learner_check','transition'}

def check(d):
    errors = []
    def need(ok,msg):
        if not ok: errors.append(msg)
    def index(key):
        rows=d.get(key,[])
        need(isinstance(rows,list),key+': list required')
        if not isinstance(rows,list): return {}
        result={}
        for r in rows:
            if not isinstance(r,dict) or not r.get('id'):
                errors.append(key+': record ID missing');continue
            need(r['id'] not in result,key+': duplicate ID '+r['id'])
            result[r['id']]=r
        return result
    need(d.get('schema_version')==1,'unsupported schema version')
    need(bool(d.get('scope')),'scope required')
    nodes=index('nodes');goals=index('goals');claims=index('claims');blocks=index('blocks')
    sources=index('sources');visuals=index('representations')
    all_ids=list(nodes)+list(goals)+list(claims)+list(blocks)+list(sources)+list(visuals)
    need(len(set(all_ids))==len(all_ids),'IDs must be globally unique')
    root=d.get('root_id')
    need(root in nodes,'missing root')
    for nid,n in nodes.items():
        need(n.get('kind') in KINDS,nid+': invalid node kind')
        need(bool(n.get('title')) and bool(n.get('scope')),nid+': title/scope required')
        need(bool(n.get('questions')) and bool(n.get('goals')),nid+': questions/goals missing')
        need(n.get('parent_id') in nodes if nid!=root else n.get('parent_id') is None,
             nid+': parent invalid')
        children=n.get('children',[])
        need(len(children)==len(set(children)),nid+': repeated ordered child')
        for cid in children:
            need(cid in nodes and nodes[cid].get('parent_id')==nid,nid+': inconsistent child '+cid)
        if nid!=root and n.get('parent_id') in nodes:
            need(nid in nodes[n['parent_id']].get('children',[]),nid+': missing parent child link')
        for gid in n.get('goals',[]):need(gid in goals,nid+': unknown goal '+gid)
        for dep in n.get('prerequisites',[]):need(dep in nodes and dep!=nid,nid+': invalid prerequisite')
        ids=n.get('blocks',[])
        need(len(ids)==len(set(ids)),nid+': duplicate block placement')
        need(bool(children or ids),nid+': no children or planned content')
        for bid in ids:need(bid in blocks and blocks[bid].get('node_id')==nid,nid+': invalid block')
    def cycles(graph,label):
        active=set();done=set()
        def visit(n):
            if n in active: errors.append(label+' cycle at '+n);return
            if n in done:return
            active.add(n)
            for child in graph.get(n,[]):
                if child in graph:visit(child)
            active.remove(n);done.add(n)
        for n in graph:visit(n)
    cycles({k:v.get('children',[]) for k,v in nodes.items()},'hierarchy')
    cycles({k:v.get('prerequisites',[]) for k,v in nodes.items()},'prerequisite')
    if root in nodes:
        seen=set();stack=[root]
        while stack:
            n=stack.pop()
            if n in seen:continue
            seen.add(n);stack.extend(x for x in nodes[n].get('children',[]) if x in nodes)
        need(seen==set(nodes),'orphan nodes outside declared root')
    for gid,g in goals.items():
        need(bool(g.get('outcome')) and bool(g.get('test_plan')),gid+': outcome/test missing')
        need(any(gid in n.get('goals',[]) for n in nodes.values()),gid+': unused goal')
    approved=d.get('status')=='DESIGN_APPROVED'
    for cid,c in claims.items():
        need(bool(c.get('statement')),cid+': statement missing')
        need(c.get('source_id') in sources,cid+': source missing')
        if approved:
            need(c.get('status')=='VERIFIED' and bool(c.get('locator')),cid+': claim not creation-ready')
    for bid,b in blocks.items():
        node=nodes.get(b.get('node_id'),{})
        need(bid in node.get('blocks',[]),bid+': unplaced block')
        need(b.get('type') in BLOCKS,bid+': unknown block type')
        need(bool(b.get('purpose')) and bool(b.get('meaning')),bid+': purpose/meaning missing')
        need(bool(b.get('goals')),bid+': goal links missing')
        for gid in b.get('goals',[]):need(gid in goals,bid+': unknown goal')
        for cid in b.get('claims',[]):need(cid in claims,bid+': unknown claim')
        for rid in b.get('representations',[]):need(rid in visuals,bid+': unknown representation')
        spec=b.get('spec',{})
        if b.get('type') in {'historical_story','hypothetical_case'}:
            mode=spec.get('mode')
            need(mode in {'documented','hypothetical'},bid+': story mode missing')
            if mode=='hypothetical':
                need(bool(spec.get('learner_label')) and bool(spec.get('assumptions')),
                     bid+': fictional label/assumptions missing')
            else:need(bool(b.get('claims')),bid+': documented story lacks claims')
        if b.get('type') in {'data','table'}:
            for key in ['variables','units','provenance','transformations']:
                need(key in spec,bid+': data spec missing '+key)
        if b.get('type')=='current_context':
            need(bool(spec.get('as_of')) and bool(spec.get('refresh_trigger')),
                 bid+': freshness missing')
    for rid,r in visuals.items():
        for key in ['question','meaning','caption','text_equivalent','print_plan','test_plan']:
            need(bool(r.get(key)),rid+': representation missing '+key)
        need(any(rid in b.get('representations',[]) for b in blocks.values()),rid+': orphan visual')
        for cid in r.get('claims',[]):need(cid in claims,rid+': unknown visual claim')
    if approved:
        approvals=d.get('approvals',[])
        for role in ['independent_peer','phase_architect','main_architect']:
            matches=[x for x in approvals if x.get('role')==role and x.get('decision')=='APPROVE']
            need(len(matches)==1,'missing/ambiguous approval: '+role)
            for a in matches:
                need(bool(a.get('actor')) and bool(a.get('evidence_ref')),'approval evidence missing')
                need(a.get('design_revision')==d.get('revision'),'stale design approval')
                if role=='independent_peer':need(a.get('actor')!=d.get('author'),'author self-review')
        need(d.get('open_essential_gaps')==[],'essential design gaps unresolved')
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('design',type=Path);a=p.parse_args()
    try:errors=check(json.loads(a.design.read_text(encoding='utf-8')))
    except (OSError,ValueError,TypeError,AttributeError,KeyError,RecursionError) as e:
        errors=['invalid design: '+type(e).__name__]
    print(json.dumps({'status':'FAIL' if errors else 'STRUCTURE_VALID_NOT_SEMANTIC_ACCEPTANCE',
                      'findings':errors},indent=2));raise SystemExit(bool(errors))
if __name__=='__main__':main()
