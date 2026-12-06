#!/usr/bin/env python3
"""Local serialized coordination records. Git transport and receiver execution are external."""
import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import uuid

# antigravity-avd is Chief2 on AVD. It already sends on this transport, so it is
# a registered peer and replies must be able to address it directly.
AGENTS = ('chief', 'researcher2', 'auditor3', 'coordinator', 'kilo', 'deepai-avd', 'deepai-legion', 'kilo-aniket', 'kilo-antigravity', 'kilo-aniket-service', 'deepai-aniket', 'deepai-rakesh', 'antigravity-avd')
IMAGE_FIELDS = ('learning_goal', 'placement', 'source_refs', 'supported_facts', 'uncertainties', 'prompt', 'negative_prompt', 'illustration_label', 'rights', 'caption', 'accessible_equivalent', 'output_spec', 'review_plan')

def validate_image(brief):
    if not isinstance(brief, dict):
        raise ValueError('Image brief must be an object')
    missing = [key for key in IMAGE_FIELDS if not isinstance(brief.get(key), str) or not brief[key].strip() or brief[key].strip().startswith('REPLACE:')]
    if missing:
        raise ValueError('Incomplete image brief: ' + ', '.join(missing))
    return brief

TRANSITIONS = {'READY': ['IN_PROGRESS'], 'IN_PROGRESS': ['BLOCKED', 'RESULT_SUBMITTED'], 'BLOCKED': ['IN_PROGRESS', 'READY'], 'RESULT_SUBMITTED': ['CHANGES_REQUIRED', 'ACCEPTED'], 'CHANGES_REQUIRED': ['IN_PROGRESS'], 'ACCEPTED': ['CLOSED'], 'CLOSED': []}

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    temp.write_text(json.dumps(obj, indent=2) + '\n', encoding='utf-8')
    os.replace(temp, path)

def valid(value):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,95}', value):
        raise ValueError('Unsafe identifier')
    return value

@contextlib.contextmanager
def locked(root):
    root.mkdir(parents=True, exist_ok=True)
    lock = root / '.write-lock'
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise ValueError('Writer lock exists; stop and investigate, do not delete blindly')
    try:
        os.close(fd)
        yield
    finally:
        lock.unlink()

def event(root, actor, kind, data):
    record = dict(id=uuid.uuid4().hex, time=dt.datetime.now(dt.timezone.utc).isoformat(), actor=actor, kind=kind, **data)
    save(root / 'events' / (record['id'] + '.json'), record)
    return record

def run(a):
    root = Path(a.root).resolve()
    if a.command == 'features':
        catalog = load(Path(a.catalog))
        output = []
        for feature in catalog['features']:
            rows = []
            for sid in feature['stories']:
                path = root / 'stories' / (valid(sid) + '.json')
                story = load(path) if path.exists() else {}
                rows.append(dict(id=sid, state=story.get('state', 'NOT_INTEGRATED'), assignee=story.get('assignee'), subtasks={key: story.get('subtasks', {}).get(key, {'state': 'NOT_REPORTED'}) for key in catalog['subtasks'].get(sid, [])}))
            output.append(dict(feature=feature, stories=rows, accepted=sum(row['state'] in ('ACCEPTED','CLOSED') for row in rows), total=len(rows)))
        return output
    if a.command in ('status', 'check', 'inbox', 'overdue'):
        loaded_messages = []
        for p in sorted((root / 'mail').glob('*/*.json')):
            try:
                data = load(p)
                if isinstance(data, dict):
                    loaded_messages.append(data)
            except Exception:
                continue
        messages = loaded_messages
        loaded_stories = []
        for p in sorted((root / 'stories').glob('*.json')):
            try:
                data = load(p)
                if isinstance(data, dict):
                    loaded_stories.append(data)
            except Exception:
                continue
        stories = loaded_stories
        if a.command == 'inbox':
            result = []
            for m in messages:
                to_actor = m.get('to') or m.get('recipient')
                if to_actor == a.actor and (a.all or not m.get('ack')):
                    result.append(m)
            return result
        if a.command == 'overdue':
            now = dt.datetime.now(dt.timezone.utc)
            result = []
            for m in messages:
                to_actor = m.get('to') or m.get('recipient')
                msg_time = m.get('time') or m.get('created_at')
                if not m.get('ack') and msg_time and to_actor:
                    try:
                        if (now - dt.datetime.fromisoformat(msg_time)).total_seconds() >= a.minutes * 60:
                            result.append(dict(id=m.get('id'), to=to_actor, state='NO_ACK_OBSERVED_MANUAL_RELAY_REQUIRED'))
                    except Exception:
                        continue
            return result
        errors = []
        for s in stories:
            if s['state'] in ('ACCEPTED', 'CLOSED') and (not s.get('review') or s['review']['actor'] == s.get('assignee')):
                errors.append(s['id'] + ': independent review missing')
            if s['state'] == 'CLOSED' and not s.get('handover_ack'):
                errors.append(s['id'] + ': handover ACK missing')
        return dict(initialized=(root / 'config.json').exists(), stories=stories, messages=len(messages), errors=errors, scope='Local records only; no fleet receipt or factual certification')
    with locked(root):
        if a.command == 'init':
            config = root / 'config.json'
            if config.exists():
                raise ValueError('Already initialized; no overwrite')
            save(config, dict(version=1, agents=list(AGENTS), authority=['chief','researcher2','coordinator'], reviewers=['chief','researcher2','auditor3'], integration='single authoritative checkout; no concurrent clone mutation'))
            return event(root, a.actor, 'INITIALIZED', {})
        config = load(root / 'config.json')
        if a.actor not in config['agents']:
            raise ValueError('Actor not registered')
        if a.command == 'send':
            if a.to not in config['agents']:
                raise ValueError('Recipient not registered')
            if a.reply_to and not list((root / 'mail').glob('*/' + valid(a.reply_to) + '.json')):
                raise ValueError('Reply target missing')
            e = event(root, a.actor, 'MAIL_PUBLISHED_LOCAL', {})
            m = dict(id=e['id'], time=e['time'], sender=a.actor, to=a.to, subject=a.subject, body=Path(a.body_file).read_text(encoding='utf-8'), reply_to=a.reply_to, ack=None)
            save(root / 'mail' / a.to / (m['id'] + '.json'), m)
            return m
        if a.command == 'ack':
            p = root / 'mail' / a.actor / (valid(a.id) + '.json')
            m = load(p)
            if m['ack']:
                raise ValueError('Already acknowledged')
            m['ack'] = event(root, a.actor, 'RECEIVER_ACK', dict(message=a.id, input_ref=a.evidence))
            save(p, m)
            return m
        if a.command == 'propose':
            sid = valid(a.id)
            p = root / 'stories' / (sid + '.json')
            if p.exists():
                raise ValueError('Story already exists')
            s = dict(id=sid, title=a.title, requester=a.actor, description=Path(a.body_file).read_text(encoding='utf-8'), state='PROPOSED', assignee=None, dependencies=a.depends, comments=[], review=None, handover_ack=None)
            if a.image_brief:
                s['kind'] = 'image'
                s['image_brief'] = validate_image(load(Path(a.image_brief)))
            save(p, s)
            return event(root, a.actor, 'PROPOSED', dict(story=sid))
        p = root / 'stories' / (valid(a.id) + '.json')
        s = load(p)
        if a.command == 'comment':
            if bool(a.subtask) != bool(a.progress):
                raise ValueError('Use --subtask and --progress together')
            if a.subtask:
                valid(a.subtask)
                if a.actor != s.get('assignee') and a.actor not in config['authority']:
                    raise ValueError('Only assignee or triage authority updates execution subtask progress')
            entry = event(root, a.actor, 'COMMENT', dict(story=a.id, text=a.text, subtask=a.subtask, progress=a.progress))
            s['comments'].append(entry)
            if a.subtask:
                s.setdefault('subtasks', {})[a.subtask] = dict(state=a.progress, actor=a.actor, evidence=a.text, event=entry['id'])
        elif a.command == 'review-claim':
            if s['state'] != 'RESULT_SUBMITTED' or a.actor == s.get('assignee') or a.actor not in config['reviewers']:
                raise ValueError('Eligible non-author reviewer and submitted result required')
            if s.get('review_claim'):
                raise ValueError('Reviewer already reserved; do not duplicate')
            s['review_claim'] = dict(actor=a.actor, evidence=a.evidence)
            event(root, a.actor, 'REVIEW_RESERVED', dict(story=a.id, evidence=a.evidence))
        elif a.command == 'ready':
            if a.actor not in config['authority'] or s['state'] != 'PROPOSED':
                raise ValueError('Only triage authority can ready a proposal')
            if s.get('kind') == 'image':
                validate_image(s['image_brief'])
                s['generation_authorization'] = dict(actor=a.actor, evidence=a.evidence)
            s['state'] = 'READY'
            event(root, a.actor, 'READY', dict(story=a.id, evidence=a.evidence))
        elif a.command == 'claim':
            if a.actor in ('researcher2', 'coordinator') or s['state'] != 'READY' or s['assignee']:
                raise ValueError('Ineligible actor, state or duplicate claim')
            if s.get('kind') == 'image':
                validate_image(s['image_brief'])
                if a.actor != 'auditor3' or not s.get('generation_authorization'):
                    raise ValueError('Image generation reserved for Auditor3 with authorized brief')
            for existing in (root / 'stories').glob('*.json'):
                other = load(existing)
                if other['assignee'] == a.actor and other['state'] in ('IN_PROGRESS', 'CHANGES_REQUIRED'):
                    raise ValueError('Worker already has active execution story')
            for dep in s['dependencies']:
                if load(root / 'stories' / (valid(dep) + '.json'))['state'] not in ('ACCEPTED', 'CLOSED'):
                    raise ValueError('Dependency not accepted: ' + dep)
            s.update(state='IN_PROGRESS', assignee=a.actor)
            event(root, a.actor, 'CLAIM_CONFIRMED_LOCAL', dict(story=a.id, input_ref=a.evidence))
        elif a.command == 'state':
            target = a.state
            if target not in TRANSITIONS.get(s['state'], []):
                raise ValueError('Invalid transition')
            if target in ('ACCEPTED', 'CHANGES_REQUIRED'):
                if a.actor == s['assignee'] or a.actor not in config['reviewers']:
                    raise ValueError('Independent designated reviewer required')
                if s.get('review_claim') and s['review_claim']['actor'] != a.actor:
                    raise ValueError('Another reviewer owns this review round')
                s['review'] = dict(actor=a.actor, evidence=a.evidence)
            elif target == 'CLOSED':
                # Receiver must acknowledge the handover, not the submitting worker.
                m = load(root / 'mail' / a.actor / (valid(a.handover) + '.json')) if a.handover else None
                if not m or not m['ack'] or m['sender'] != s['assignee'] or a.id not in m['subject']:
                    raise ValueError('Receiver ACK of assignee handover with story ID required')
                s['handover_ack'] = m['id']
            elif a.actor != s['assignee']:
                raise ValueError('Only assignee changes execution state')
            if target == 'READY':
                s['assignee'] = None
            if target == 'RESULT_SUBMITTED':
                s.pop('review_claim', None)
                s['review'] = None
            s['state'] = target
            event(root, a.actor, 'STATE', dict(story=a.id, state=target, evidence=a.evidence))
        save(p, s)
        return s

def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='work/coordination-v1/data')
    p.add_argument('--actor', required=True, choices=AGENTS)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('init')
    q = sub.add_parser('features'); q.add_argument('--catalog', default='work/backlog/features/catalog.json')
    for cmd in ['status', 'check']: sub.add_parser(cmd)
    q = sub.add_parser('inbox'); q.add_argument('--all', action='store_true')
    q = sub.add_parser('overdue'); q.add_argument('--minutes', type=int, default=10)
    q = sub.add_parser('send'); q.add_argument('--to', required=True, choices=AGENTS); q.add_argument('--subject', required=True); q.add_argument('--body-file', required=True); q.add_argument('--reply-to')
    q = sub.add_parser('ack'); q.add_argument('id'); q.add_argument('--evidence', required=True)
    q = sub.add_parser('propose'); q.add_argument('id'); q.add_argument('--title', required=True); q.add_argument('--body-file', required=True); q.add_argument('--depends', nargs='*', default=[]); q.add_argument('--image-brief', help='Complete image brief JSON; creates an image story')
    for cmd in ['ready', 'claim', 'state', 'comment', 'review-claim']:
        q = sub.add_parser(cmd); q.add_argument('id')
        if cmd == 'comment':
            q.add_argument('--text', required=True); q.add_argument('--subtask'); q.add_argument('--progress', choices=['PENDING','IN_PROGRESS','BLOCKED','SUBMITTED','DONE'])
        else: q.add_argument('--evidence', required=True)
        if cmd == 'state':
            q.add_argument('--state', required=True, choices=list(TRANSITIONS)); q.add_argument('--handover')
    return p

if __name__ == '__main__':
    args = parser().parse_args()
    try:
        result = run(args)
        print(json.dumps(result, indent=2))
        if args.command == 'check' and result['errors']: raise SystemExit(1)
    except (ValueError, OSError, KeyError) as exc:
        raise SystemExit('ERROR: ' + str(exc))
