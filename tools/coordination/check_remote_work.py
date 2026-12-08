#!/usr/bin/env python3
"""Read published inbox/pool from Git refs, without merging or starting a second pool."""
import argparse
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[2]
BRANCHES = ('arena/deepai-master-factory', 'arena/0bc8aeb1-mp')

def git(*args):
    p = subprocess.run(['git', *args], capture_output=True, text=True, timeout=45)
    if p.returncode: raise RuntimeError(p.stderr.strip() or 'Git command failed')
    return p.stdout

def read_json(ref, path):
    return json.loads(git('show', ref + ':' + path))

def reconcile(messages):
    """Same message ID may have ACK on receiver branch before factory integrates it."""
    found = {}
    for item in messages:
        mid = item['mail']['id']
        if mid in found:
            if item['mail'].get('ack'): found[mid] = item
        else: found[mid] = item
    return list(found.values())

def scan(actor, branches=BRANCHES):
    messages, pools, errors = [], [], []
    for branch in branches:
        ref = 'refs/remotes/origin/' + branch
        try:
            git('fetch', 'origin', '+refs/heads/' + branch + ':' + ref)
            revision = git('rev-parse', ref).strip()
            names = git('ls-tree', '-r', '--name-only', ref, 'work/coordination-v1/data/mail/' + actor).splitlines()
            for path in names:
                if path.endswith('.json'):
                    m = read_json(ref, path)
                    if m.get('to') == actor:
                        messages.append(dict(ref=ref, revision=revision, path=path, mail=m))
            # Only factory records are authoritative execution states. R2 branch adds proposals/ACKs.
            if branch == BRANCHES[0]:
                for path in git('ls-tree', '-r', '--name-only', ref, 'work/coordination-v1/data/stories').splitlines():
                    if path.endswith('.json'):
                        s = read_json(ref, path)
                        pools.append(dict(id=s['id'], state=s['state'], assignee=s.get('assignee'), title=s.get('title'), revision=revision))
        except (RuntimeError, ValueError, KeyError, subprocess.TimeoutExpired) as exc:
            errors.append(dict(branch=branch, error=str(exc)))
    return dict(unread=[m for m in reconcile(messages) if not m['mail'].get('ack')], pool=pools,
                ready_candidates=[s for s in pools if s['state'] == 'READY'],
                assigned_records=[s for s in pools if s['assignee'] == actor], errors=errors,
                warning='Read-only published evidence. READY is a candidate, not proof of eligibility/confirmed claim. Narrative assignment can precede structured readiness. No ACK, claim, merge or reminder sent.')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--actor', required=True, choices=['researcher2','auditor3','chief','coordinator','kilo','deepai-avd','deepai-legion','kilo-aniket','kilo-antigravity'])
    p.add_argument('--watch', action='store_true', help='Baseline then at most five two-minute checks; stop when actionable records exist')
    a = p.parse_args()
    # Resolve Git root from cwd: script can be fetched into .cache without installation.
    git('rev-parse', '--show-toplevel')
    def show(n):
        result = scan(a.actor)
        print(json.dumps(dict(check=n, **result), indent=2), flush=True)
        return result
    result = show(0)
    if not a.watch or result['unread'] or result['assigned_records'] or result['ready_candidates']:
        return
    for n in range(1, 6):
        time.sleep(120)
        result = show(n)
        if result['unread'] or result['assigned_records'] or result['ready_candidates']:
            print('STOP: inspect actionable record now; do not keep waiting.', flush=True)
            return
    print('STOP: five checks completed; manual resume/checkpoint required. No reminders were sent by this read-only tool.', flush=True)

if __name__ == '__main__': main()
