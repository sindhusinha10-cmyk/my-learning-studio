#!/usr/bin/env python3
"""Pure staggered Chief checkpoint planner. Does NOT invoke agents or certify reviews."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path


def parse_utc(value):
    t=datetime.fromisoformat(value.replace('Z','+00:00'))
    if t.tzinfo is None:raise ValueError('Timezone required')
    return t.astimezone(timezone.utc)


def plan(anchor, now, chiefs, plan_hash, grace_seconds=300):
    if len(chiefs)!=2 or len(set(chiefs))!=2 or not all(chiefs):raise ValueError('Two distinct confirmed identities required')
    if len(plan_hash)!=64 or any(c not in '0123456789abcdef' for c in plan_hash):raise ValueError('Lowercase SHA256 required')
    if not 0<=grace_seconds<1800:raise ValueError('Grace must be0..1799seconds')
    start=parse_utc(anchor);current=parse_utc(now)
    elapsed=(current-start).total_seconds()
    if elapsed<0:return {'status':'NOT_DUE','scope':'Plan only; no execution or review'}
    slot=int(elapsed//1800);due=start.timestamp()+slot*1800
    key=f'{start.isoformat()}|{slot}|{plan_hash}'
    return {'status':'CHECKPOINT_PLANNED_NOT_EXECUTED','slot':slot,'checkpoint_id':hashlib.sha256(key.encode()).hexdigest(),'expected_chief':chiefs[slot%2],'counterpart':chiefs[1-slot%2],'due_at':datetime.fromtimestamp(due,timezone.utc).isoformat(),'next_due_at':datetime.fromtimestamp(due+1800,timezone.utc).isoformat(),'late_by_seconds':int(current.timestamp()-due),'failover_may_be_considered':current.timestamp()-due>=grace_seconds,'plan_sha256':plan_hash,'scope':'Latest due slot only, not historical completed review count. Requires external durable lease/fence, actual authorized invocation, evidence, discussion and peer receipt. No auto-failover or dispatch.'}


def validate_receipt(receipt):
    required=['checkpoint_id','chief_identity','plan_sha256','artifact_sha256','execution_evidence','observations','verdict','counterpart_identity','discussion_message_id']
    missing=[k for k in required if not receipt.get(k)]
    errors=['missing:'+k for k in missing]
    if receipt.get('chief_identity')==receipt.get('counterpart_identity'):errors.append('counterpart_must_be_distinct')
    if receipt.get('verdict') not in ('ALIGNED','IMPROVEMENT_PROPOSED','UNAPPROVED_DRIFT','BLOCKED'):errors.append('invalid_verdict')
    for k in ('plan_sha256','artifact_sha256'):
        value=receipt.get(k,'')
        if len(value)!=64 or any(c not in '0123456789abcdef' for c in value):errors.append('invalid:'+k)
    # Schema completeness is not authenticity, proof of actual reasoning or release approval.
    return {'schema_status':'INVALID' if errors else 'COMPLETE_UNVERIFIED','errors':errors,'actual_execution_verified':False,'release_approval':False}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--anchor',required=True);p.add_argument('--now',required=True);p.add_argument('--chief-a',required=True);p.add_argument('--chief-b',required=True);p.add_argument('--plan-sha256',required=True);p.add_argument('--output',type=Path);a=p.parse_args()
    try:v=plan(a.anchor,a.now,[a.chief_a,a.chief_b],a.plan_sha256)
    except ValueError as e:p.error(str(e))
    text=json.dumps(v,indent=2)+'\n'
    if a.output:a.output.write_text(text)
    print(text,end='')
