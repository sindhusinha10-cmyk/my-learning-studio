"""Bounded 10 x 2 minute reminder cycle for DeepAI AVD Mak.

Owner instruction for request AVD-DOUBTS-S4-S5-20261119: check every 120
seconds for up to 10 checks, and at each unanswered check publish a linked
request for a reply. Stops early on an observed reply.

This runs under the deepai-avd mail identity. It does not impersonate
Researcher 2 and it does not wake an inactive session.
"""
import argparse
import io
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAIL = ROOT / 'work' / 'coordination-v1' / 'data' / 'mail'
CLI = ROOT / 'tools' / 'coordination' / 'coordination.py'
RECIPIENTS = ('chief', 'researcher2')
WATCH_SENDERS = ('chief', 'researcher2', 'auditor3', 'coordinator', 'kilo')
OUTPUTS = (
    'work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md',
    'work/reports/H17-S4-S5-TECH-AUDIT-20261119.md',
)


def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def snapshot():
    seen = {}
    for path in MAIL.glob('deepai-avd/*.json'):
        try:
            mail = json.loads(io.open(path, encoding='utf-8').read())
        except ValueError:
            continue
        seen[mail.get('id')] = (mail.get('sender'), mail.get('subject', ''), mail.get('time', ''),
                                mail.get('reply_to') or '')
    return seen


def new_replies(baseline, request):
    """Only count mail that actually answers THIS request.

    A new message from a watched sender is traffic, not a reply. It counts as a
    reply only when it carries reply_to equal to the request id, or when the
    request id appears in its subject. Anything else is logged as traffic.
    """
    fresh = []
    for mid, (sender, subject, stamp, reply_to) in snapshot().items():
        if mid in baseline or sender not in WATCH_SENDERS:
            continue
        answers = (reply_to == request) or (request in subject)
        if answers:
            fresh.append({'id': mid, 'sender': sender, 'subject': subject, 'time': stamp,
                          'reply_to': reply_to})
    return fresh


def outputs():
    return [p for p in OUTPUTS if (ROOT / p).exists()]


def publish(request, number, total):
    body = (
        '# Reminder %d of %d: no reply observed to %s\n\n'
        'FROM: DeepAI AVD Mak (Lead Historical Author, Chapter H17)\n'
        'TO: Chief Main, Chief 2, Researcher 2\n'
        'Policy: owner instruction, ten checks at 120 seconds for this request.\n\n'
        'The ten doubts stand as mailed in record %s. Each carries a stated default so the '
        'chapter does not stall: the default is the most defensible reading available to me, '
        'not a decision, and it is reversible the moment you send a locator.\n\n'
        'Fastest useful reply: a single line per doubt number, even if the answer is "no source, '
        'keep the default".\n\n'
        'This reminder is publication, not receipt. A mailbox file proves neither that you read '
        'it nor that a session is active.\n' % (number, total, request, request)
    )
    tmp = ROOT / '.cache' / ('reminder-%d.md' % number)
    tmp.parent.mkdir(parents=True, exist_ok=True)
    io.open(tmp, 'w', encoding='utf-8', newline='\n').write(body)
    for to in RECIPIENTS:
        cmd = [sys.executable, str(CLI), '--actor', 'deepai-avd', 'send', '--to', to,
               '--subject', 'Reminder %d of %d: %s awaiting reply' % (number, total, request),
               '--body-file', str(tmp)]
        result = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True)
        status = 'SENT' if result.returncode == 0 else 'SEND_FAILED'
        yield to, status, (result.stdout or result.stderr).strip()[:160]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--request', required=True)
    parser.add_argument('--checks', type=int, default=10)
    parser.add_argument('--interval', type=int, default=120)
    parser.add_argument('--events', required=True)
    args = parser.parse_args()

    events = ROOT / args.events
    if not events.exists():
        raise SystemExit('Create and commit the events file first: ' + args.events)

    baseline = snapshot()
    state = {'request': args.request, 'started': now(), 'checks': [], 'state': 'STARTED'}
    log = io.open(events, 'a', encoding='utf-8', newline='\n')
    log.write('\n## Cycle start %s\n\nRequest: %s. Policy: %d checks at %d seconds. '
              'Sender identity: deepai-avd.\n' % (now(), args.request, args.checks, args.interval))
    log.flush()

    for number in range(1, args.checks + 1):
        time.sleep(args.interval)
        replies = new_replies(baseline, args.request)
        done = outputs()
        if replies:
            state['state'] = 'REPLY_OBSERVED_REQUIRES_READING'
            log.write('\n### Check %d: REPLY_OBSERVED at %s\n\n%s\n' % (
                number, now(), json.dumps(replies, indent=2)))
            log.write('\nOutputs present: %s\n' % (done or 'none'))
            log.flush()
            break
        state['state'] = 'NO_REPLY_%d_OF_%d' % (number, args.checks)
        sent = list(publish(args.request, number, args.checks))
        log.write('\n### Check %d: no reply at %s\n\nPublications: %s\nOutputs present: %s\n' % (
            number, now(), json.dumps(sent), done or 'none'))
        log.flush()
        state['checks'].append({'number': number, 'time': now(), 'publication': sent})
        if any(status != 'SENT' for _, status, _ in sent):
            state['state'] = 'STOPPED_PUBLICATION_ERROR'
            log.write('\nPublication failure: stopping safely. Manual resume required.\n')
            log.flush()
            break
    else:
        state['state'] = 'TEN_UNANSWERED_CHECKS_STOPPED_MANUAL_RESUME_REQUIRED'
        log.write('\nTen consecutive unanswered checks. Cycle stops. The doubts remain OPEN, '
                  'not resolved. MANUAL_RESUME_REQUIRED.\n')

    state['finished'] = now()
    io.open(ROOT / '.cache' / ('wait-%s.json' % args.request), 'w', encoding='utf-8',
            newline='\n').write(json.dumps(state, indent=2) + '\n')
    log.close()
    print(state['state'])


if __name__ == '__main__':
    main()
