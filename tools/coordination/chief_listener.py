"""Bounded remote-aware mailbox listener. Detection is NOT AI invocation or ACK.

Replaces the local-inbox-after-fetch pattern. Reads remote Git objects without
switching/merging branches. Emits a small event that a supported IDE/coordinator
can consume. It cannot wake an inactive chat by itself.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
import uuid

import check_remote_work

ACTORS = ('chief', 'researcher2', 'kilo', 'deepai-legion', 'deepai-avd', 'coordinator')


def atomic(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    temp.write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')
    os.replace(temp, path)


def pending_events(observation, actor, message=None):
    """Only transport facts. Never execute mailbox text or invent a receipt."""
    events, invalid = [], []
    for record in observation.get('unread', []):
        mail = record.get('mail', {})
        mid = mail.get('id', '')
        if not isinstance(mid, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,96}', mid):
            invalid.append('Invalid message identifier')
            continue
        if mail.get('to', mail.get('recipient')) != actor or (message and mid != message):
            continue
        body = mail.get('body', '')
        if not isinstance(body, str):
            invalid.append(mid + ': nontext body')
            continue
        events.append(dict(type='MAIL_DETECTED_REQUIRES_AGENT', actor=actor,
                           message_id=mid, sender=mail.get('sender'),
                           revision=record['revision'], ref=record['ref'], path=record['path'],
                           body_sha256=hashlib.sha256(body.encode()).hexdigest(),
                           receiver_ack=False, ai_invoked=False))
    return events, invalid


def run(actor, state_dir, message=None, interval=30, checks=5, scan=check_remote_work.scan, sleep=time.sleep):
    state_dir = Path(state_dir)
    state_dir.mkdir(parents=True, exist_ok=True)
    # One process per listener state. An orphan lock needs manual reconciliation.
    lock = state_dir / 'listener.lock'
    try:
        fd = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
    except FileExistsError:
        raise RuntimeError('Listener state is locked. Verify prior process before recovering it.')
    result = dict(actor=actor, target_message=message, state='STARTED', checks=[],
                  semantics='Delivery observation only, not an AI invocation, receiver ACK or completed work.')
    try:
        for number in range(checks):
            if number:
                sleep(interval)
            try:
                observation = scan(actor)
                events, invalid = pending_events(observation, actor, message)
                errors = observation.get('errors', []) + invalid
            except Exception as exc:
                events, errors = [], [type(exc).__name__ + ': ' + str(exc)]
            check = dict(number=number + 1, events=events, errors=errors)
            result['checks'].append(check)
            if events:
                result['state'] = 'MAIL_DETECTED_REQUIRES_AGENT'
                # Stable message IDs keep repeated observations from becoming new tasks.
                for event in events:
                    atomic(state_dir / 'events' / (event['message_id'] + '.json'), event)
            elif errors:
                result['state'] = 'OBSERVATION_ERROR_NO_EMPTY_INBOX_CLAIM'
            else:
                result['state'] = 'NO_MATCHING_PUBLISHED_MAIL_OBSERVED'
            atomic(state_dir / 'status.json', result)
            print(json.dumps(dict(state=result['state'], check=number + 1,
                                  message_ids=[e['message_id'] for e in events], errors=errors)), flush=True)
            if events:
                return result
            if errors:
                return result
        result['state'] = 'BOUNDED_WAIT_ENDED_MANUAL_RESUME_REQUIRED'
        atomic(state_dir / 'status.json', result)
        return result
    finally:
        lock.unlink(missing_ok=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--actor', choices=ACTORS, default='chief')
    p.add_argument('--state-dir', default='.cache/remote-mail-listener-chief')
    p.add_argument('--message', help='Observe one exact message ID rather than historical backlog')
    p.add_argument('--interval', type=int, default=30)
    p.add_argument('--checks', type=int, default=5, help='Includes the immediate baseline; no infinite loop')
    a = p.parse_args()
    if not 5 <= a.interval <= 900 or not 1 <= a.checks <= 30:
        p.error('Interval must be 5..900 seconds and checks 1..30')
    if a.message and not re.fullmatch(r'[A-Za-z0-9_-]{1,96}', a.message):
        p.error('Invalid message ID')
    result = run(a.actor, a.state_dir, a.message, a.interval, a.checks)
    return 2 if result['state'] == 'OBSERVATION_ERROR_NO_EMPTY_INBOX_CLAIM' else 0


if __name__ == '__main__':
    sys.exit(main())
