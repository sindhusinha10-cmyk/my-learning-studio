#!/usr/bin/env python3
"""Read-only bounded Owner wait: five120s then three600s; stop on new mail for review.
No mails sent, no auto ACKs, no actual model wakes, claims or approvals. New mail
is a candidate for substantive review, not automatically a meaningful response.
"""
from datetime import datetime, timezone
import argparse
import json
from pathlib import Path
import time
import check_remote_work
SCHEDULE=(120,120,120,120,120,600,600,600)
def observe(actor,output,scan=check_remote_work.scan,sleep=time.sleep,clock=time.monotonic):
    start=clock();state={'actor':actor,'schedule_seconds':list(SCHEDULE),'checks':[],'state':'STARTING','scope':'Read-only observation, not AI invocation/heartbeat/autonomous reasoning. No fabricated sleep; elapsed monotonic recorded.'}
    def save():
        output.parent.mkdir(parents=True,exist_ok=True);tmp=output.with_suffix(output.suffix+'.tmp');tmp.write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8');tmp.replace(output)
    def inspect():
        try:
            r=scan(actor);return {'unread':[{'id':x['mail']['id'],'sender':x['mail']['sender'],'subject':x['mail']['subject']}for x in r['unread']],'errors':r['errors'],'pool':r['pool'],'observed_at':datetime.now(timezone.utc).isoformat()}
        except Exception as exc:return {'unread':[],'errors':[str(exc)[:500]],'observed_at':datetime.now(timezone.utc).isoformat()}
    state['baseline']=inspect()
    if state['baseline']['errors']:state['state']='STOPPED_TRANSPORT_ERROR_REQUIRES_REPAIR';save();return state
    if state['baseline']['unread']:state['state']='NEW_MAIL_REQUIRES_REVIEW';save();return state
    state['state']='WAITING';save()
    for i,interval in enumerate(SCHEDULE,1):
        sleep(interval);r=inspect();r.update(number=i,scheduled_wait_seconds=interval,actual_elapsed_seconds=clock()-start);state['checks'].append(r)
        if r['errors']:state['state']='STOPPED_TRANSPORT_ERROR_REQUIRES_REPAIR'
        elif r['unread']:state['state']='NEW_MAIL_REQUIRES_REVIEW'
        elif i==len(SCHEDULE):state['state']='COMPLETED_BOUNDED_40_MINUTE_BUDGET_NO_NEW_MAIL'
        save();print(json.dumps({'check':i,'state':state['state'],'elapsed':clock()-start}),flush=True)
        if state['state']!='WAITING':return state
    return state
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--actor',default='researcher2',choices=['researcher2','chief','auditor3']);p.add_argument('--output',type=Path,required=True);a=p.parse_args();observe(a.actor,a.output)
