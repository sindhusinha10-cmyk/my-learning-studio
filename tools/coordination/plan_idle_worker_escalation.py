#!/usr/bin/env python3
"""Pure three-attempt escalation policy. No registration, heartbeat, broadcast or task writes.
Input identity/activity/evidence must be verified by the authorized coordinator.
A policy result is NOT proof of authenticated identity, delivery, model wake or assignment.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

TOKEN=re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$')
def utc(value):
    dt=datetime.fromisoformat(value.replace('Z','+00:00'))
    if dt.tzinfo is None:raise ValueError('Timezone required')
    return dt.astimezone(timezone.utc)
def token(value):
    if not isinstance(value,str) or not TOKEN.fullmatch(value):raise ValueError('Invalid bounded identifier')
    return value

def plan(request, sessions, now, existing_alert_ids=(), min_interval=120, heartbeat_ttl=300):
    current=utc(now)
    if not isinstance(min_interval,int) or isinstance(min_interval,bool) or min_interval<1:raise ValueError('Positive interval required')
    if not isinstance(heartbeat_ttl,int) or isinstance(heartbeat_ttl,bool) or heartbeat_ttl<1:raise ValueError('Positive TTL required')
    sid=token(request['session_id']);episode=token(request['episode_id'])
    base={'session_id':sid,'episode_id':episode,'scope':'POLICY_PLAN_ONLY_NOT_SENT_OR_ASSIGNED','requester_identity_verified':False}
    if request.get('assignment_receipt'):
        return dict(base,status='STOP_ASSIGNED',qualifying_attempts=0)
    if request.get('withdrawn') is True:return dict(base,status='STOP_WITHDRAWN',qualifying_attempts=0)
    valid=[];seen=set();last=None
    for a in sorted(request.get('attempts',[]),key=lambda x:utc(x['published_at'])):
        rid=token(a['request_id']);published=utc(a['published_at']);deadline=utc(a['deadline_at'])
        if rid in seen:continue
        seen.add(rid)
        if deadline<=published or published>current:continue
        if a.get('outcome') not in ('NO_ELIGIBLE_WORK','NO_RESPONSE_AFTER_DEADLINE'):continue
        if not a.get('publication_receipt') or deadline>current:continue
        # A transport/parser error is not an unanswered published work request.
        if a.get('transport_error'):continue
        if last is not None and (published-last).total_seconds()<min_interval:continue
        valid.append(rid);last=published
    base['qualifying_attempts']=len(valid);base['request_ids']=valid
    if len(valid)<3:return dict(base,status='WAIT_FOR_THREE_DISTINCT_COMPLETED_ATTEMPTS')
    alert='idle-'+hashlib.sha256((sid+'|'+episode).encode()).hexdigest()[:32]
    if alert in existing_alert_ids:return dict(base,status='ALREADY_ESCALATED',alert_id=alert)
    recipients={};unreachable=[]
    for s in sessions:
        target=token(s['session_id'])
        if target==sid or s.get('admission_state')!='VERIFIED' or s.get('notification_enabled') is not True:continue
        if not s.get('activity_evidence_ref') or not s.get('last_seen_at'):continue
        age=(current-utc(s['last_seen_at'])).total_seconds()
        if not 0<=age<=heartbeat_ttl:continue
        # ACTIVE status must derive from admitted session evidence, not mail/commit presence.
        if s.get('state')!='ACTIVE':continue
        if not s.get('route_ref'):
            unreachable.append(target);continue
        recipients[target]={'session_id':target,'route_ref':s['route_ref'],'delivery_key':alert+':'+target,'state':'PENDING_NOT_DELIVERED'}
    return dict(base,status='ESCALATION_PROPOSED',alert_id=alert,kind='UNASSIGNED_WORKER_AFTER_THREE_ATTEMPTS',recipient_snapshot=sorted(recipients.values(),key=lambda x:x['session_id']),active_unroutable_sessions=sorted(set(unreachable)),no_active_recipient=not bool(recipients),assignment_authority='NONE: offers require real registration/capability/READY/recusal/dependency checks and fenced claim via existing pool',delivery='NOT_ATTEMPTED: needs durable outbox and authorized actual adapter')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',required=True,type=Path);p.add_argument('--now',required=True);p.add_argument('--output',type=Path);a=p.parse_args()
    try:
        data=json.loads(a.input.read_text());result=plan(data['request'],data['sessions'],a.now,data.get('existing_alert_ids',[]))
    except (ValueError,KeyError,TypeError) as e:p.error(str(e))
    out=json.dumps(result,indent=2)+'\n'
    if a.output:a.output.write_text(out)
    print(out,end='')
