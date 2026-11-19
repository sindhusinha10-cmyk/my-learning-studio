#!/usr/bin/env python3
"""Bounded read-only request observation. Does not wake models, ACK, dispatch or mutate Git."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import time
import check_remote_work


def observe(actor, output, checks=10, interval=120, scan=check_remote_work.scan, sleep=time.sleep):
    if not 1 <= checks <= 10 or interval < 1:
        raise ValueError('checks must be1..10; interval at least1second')
    state={'actor':actor,'checks_requested':checks,'interval_seconds':interval,'state':'STARTING','baseline':None,'checks':[],'scope':'Read-only observation, not worker read/response, heartbeat, deployment or automatic model resume'}
    def save():
        output.parent.mkdir(parents=True,exist_ok=True)
        tmp=output.with_suffix(output.suffix+'.tmp')
        tmp.write_text(json.dumps(state,indent=2)+'\n');tmp.replace(output)
    def inspect():
        try:
            result=scan(actor)
            return {'observed_at':datetime.now(timezone.utc).isoformat(),'unread':[{'id':r['mail']['id'],'sender':r['mail']['sender'],'subject':r['mail']['subject']} for r in result['unread']],'errors':result['errors'],'story_count':len(result['pool'])}
        except Exception as exc:
            return {'observed_at':datetime.now(timezone.utc).isoformat(),'unread':[],'errors':[{'error':str(exc)[:500]}]}
    state['baseline']=inspect();state['state']='OBSERVING';save()
    print('Baseline recorded; no replies or ACKs sent.',flush=True)
    for number in range(1,checks+1):
        sleep(interval)
        item=inspect();item['number']=number;state['checks'].append(item)
        if number==checks:state['state']='COMPLETED_REQUEST_LIMIT_STOPPED'
        save();print(f"Check {number}/{checks}: unread={len(item['unread'])}, errors={len(item['errors'])}; {state['state']}",flush=True)
    return state


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--actor',required=True,choices=['researcher2','auditor3','chief']);p.add_argument('--output',type=Path,required=True);p.add_argument('--checks',type=int,default=10);p.add_argument('--interval',type=int,default=120);a=p.parse_args()
    observe(a.actor,a.output,a.checks,a.interval)

if __name__=='__main__':main()
