"""Bounded new-mail waiter for any registered actor, per OWNER-WAIT-5X2-V1.

Captures the current unread set, then checks every interval for a bounded number
of cycles and exits as soon as a mail id that was not in the baseline appears.
No ACK, no claim, no reminder: this only observes published mail.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_remote_work


def now():
    return datetime.now(timezone.utc).isoformat()


def unread_ids(actor):
    observation = check_remote_work.scan(actor)
    rows = observation.get('unread') or []
    return {str(row['mail'].get('id')): row['mail'] for row in rows}, observation.get('errors') or []


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--actor', required=True)
    parser.add_argument('--cycles', type=int, default=5)
    parser.add_argument('--interval', type=int, default=120)
    parser.add_argument('--log', default='')
    args = parser.parse_args()

    baseline, errors = unread_ids(args.actor)
    log_path = Path(args.log) if args.log else None
    events = []

    def emit(event):
        event['at'] = now()
        events.append(event)
        line = json.dumps(event, ensure_ascii=False)
        print(line, flush=True)
        if log_path:
            log_path.parent.mkdir(parents=True, exist_ok=True)
            with log_path.open('a', encoding='utf-8') as handle:
                handle.write(line + chr(10))

    emit(dict(event='baseline', actor=args.actor, unread=len(baseline), errors=errors))

    for index in range(1, args.cycles + 1):
        time.sleep(args.interval)
        current, scan_errors = unread_ids(args.actor)
        fresh = [mail for identifier, mail in current.items() if identifier not in baseline]
        emit(dict(event='check', cycle=index, unread=len(current), new=len(fresh), errors=scan_errors,
                  subjects=[{'id': mail.get('id'), 'sender': mail.get('sender'), 'subject': mail.get('subject')}
                            for mail in fresh]))
        if fresh:
            emit(dict(event='received', cycle=index, count=len(fresh)))
            print('RECEIVED ' + json.dumps(fresh, ensure_ascii=False))
            return 0

    emit(dict(event='manual_resume_required', cycles=args.cycles))
    print('MANUAL_RESUME_REQUIRED')
    return 3


if __name__ == '__main__':
    raise SystemExit(main())