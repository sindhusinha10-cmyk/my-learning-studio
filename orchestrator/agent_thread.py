#!/usr/bin/env python3
"""Record immutable Git-friendly requests and replies. This does not send messages."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from uuid import uuid4

from chapter_handoff import HandoffError, inside, relative, field

LIMIT = 1024 * 1024
THREAD = re.compile(r'^[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}$')
COMMIT = re.compile(r'^[0-9a-f]{40}$')
PREFIX = '<!-- agent-thread-v1 '
SUFFIX = ' -->'
MARKER = '\n## Message\n\n'


def run(root, *args, binary=False):
    result = subprocess.run(['git', '-C', str(root), *args], stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    if result.returncode:
        raise HandoffError('git failed: ' + result.stderr.decode('utf-8', 'replace').strip())
    return result.stdout if binary else result.stdout.decode('utf-8').strip()


def commit_id(root, revision):
    if not COMMIT.fullmatch(revision):
        raise HandoffError('revision must be a full 40-character commit ID')
    resolved = run(root, 'rev-parse', '--verify', revision + '^{commit}')
    if resolved != revision:
        raise HandoffError('revision does not resolve to the specified commit')
    return revision


def body_file(root, file):
    path = inside(root, file, must_exist=True)
    data = path.read_bytes()
    if not data.strip() or len(data) > LIMIT:
        raise HandoffError('message must be nonempty UTF-8, at most 1 MiB')
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError as exc:
        raise HandoffError('message must be UTF-8') from exc


def base(root, thread, actor, recipient, kind):
    if not THREAD.fullmatch(thread):
        raise HandoffError('invalid thread ID')
    branch = run(root, 'branch', '--show-current')
    if not branch:
        raise HandoffError('detached HEAD is not supported')
    repository = run(root, 'remote', 'get-url', 'origin')
    if '@' in repository and not repository.startswith('git@'):
        raise HandoffError('remote URL may contain credentials')
    return {'version': 1, 'thread': thread, 'kind': kind,
            'actor': field(actor, 'actor'), 'recipient': field(recipient, 'recipient'),
            'repository': repository, 'branch': branch,
            'recorded_at_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'clock': 'local system clock, not independently verified',
            'recorded_on_commit': run(root, 'rev-parse', 'HEAD')}


def serialize(metadata, message):
    return (PREFIX + json.dumps(metadata, ensure_ascii=False, sort_keys=True) + SUFFIX +
            '\n# ' + metadata['kind'].title() + ': ' + metadata['thread'] +
            '\n\nStatus: recorded locally, delivery is not implied.\n' + MARKER + message.rstrip() + '\n')


def save(root, metadata, message, do_commit=False):
    root = Path(root).resolve()
    folder = inside(root, f"orchestrator/docs/communications/threads/{metadata['thread']}/events")
    if folder.is_symlink():
        raise HandoffError('events directory cannot be a symlink')
    folder.mkdir(parents=True, exist_ok=True)
    branch_slug = re.sub(r'[^A-Za-z0-9._-]+', '-', metadata['branch']).strip('-')[:50]
    filename = metadata['recorded_at_utc'].replace(':', '').replace('+', '-') + '-' + branch_slug + '-' + uuid4().hex[:12] + '.md'
    path = inside(root, folder / filename)
    try:
        with path.open('x', encoding='utf-8', newline='\n') as out:
            out.write(serialize(metadata, message))
    except FileExistsError as exc:
        raise HandoffError('event path already exists') from exc
    rel = relative(root, path)
    if do_commit:
        try:
            run(root, 'add', '--', rel)
            run(root, 'commit', '--only', '-m', f"Record {metadata['kind']} for {metadata['thread']}", '--', rel)
        except HandoffError as exc:
            raise HandoffError(f'event saved at {rel}, but commit failed: {exc}') from exc
    return rel


def request(root, thread, actor, recipient, input_commit, body, do_commit=False):
    commit_id(root, input_commit)
    text = body_file(root, body)
    meta = base(root, thread, actor, recipient, 'request')
    meta['input_commit'] = input_commit
    meta['message_sha256'] = hashlib.sha256(text.rstrip().encode('utf-8')).hexdigest()
    return save(root, meta, text, do_commit)


def read_request(root, request_commit, request_path):
    commit_id(root, request_commit)
    p = Path(request_path)
    parts = p.parts
    if (p.is_absolute() or '..' in parts or len(parts) != 7 or
            parts[:4] != ('orchestrator', 'docs', 'communications', 'threads') or
            parts[5] != 'events' or p.suffix != '.md'):
        raise HandoffError('request path must name a thread event markdown file')
    blob = run(root, 'show', request_commit + ':' + request_path, binary=True)
    if len(blob) > 2 * LIMIT:
        raise HandoffError('request event is too large')
    try:
        text = blob.decode('utf-8')
        first, rest = text.split('\n', 1)
        if not first.startswith(PREFIX) or not first.endswith(SUFFIX):
            raise ValueError('missing metadata')
        meta = json.loads(first[len(PREFIX):-len(SUFFIX)])
        message = rest.split(MARKER, 1)[1].rstrip()
        if meta['version'] != 1 or meta['kind'] != 'request' or meta['thread'] != parts[4]:
            raise ValueError('not a request for this thread')
        if hashlib.sha256(message.encode('utf-8')).hexdigest() != meta['message_sha256']:
            raise ValueError('request message hash mismatch')
        return meta, message, hashlib.sha256(blob).hexdigest()
    except (UnicodeDecodeError, ValueError, KeyError, IndexError, TypeError) as exc:
        raise HandoffError(f'invalid request event: {exc}') from exc


def reply(root, actor, request_commit, request_path, body, do_commit=False):
    request_meta, ask, blob_hash = read_request(root, request_commit, request_path)
    response = body_file(root, body)
    meta = base(root, request_meta['thread'], actor, request_meta['actor'], 'reply')
    meta.update(request_commit=request_commit, request_path=request_path,
                request_sha256=blob_hash, request_actor=request_meta['actor'],
                requested_recipient=request_meta['recipient'], input_commit=request_meta['input_commit'])
    quoted = '\n'.join('> ' + line for line in ask.splitlines())
    message = (f"Original requester: {request_meta['actor']}\n"
               f"Original intended recipient: {request_meta['recipient']}\n"
               f"Original input revision: {request_meta['input_commit']}\n\n"
               f"### Original ask\n\n{quoted}\n\n### Reply\n\n{response.rstrip()}\n")
    return save(root, meta, message, do_commit)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.')
    sub = parser.add_subparsers(dest='command', required=True)
    req = sub.add_parser('request')
    for name in ('thread', 'actor', 'recipient', 'input-commit', 'body'):
        req.add_argument('--' + name, required=True)
    req.add_argument('--commit', action='store_true')
    rep = sub.add_parser('reply')
    for name in ('actor', 'request-commit', 'request-path', 'body'):
        rep.add_argument('--' + name, required=True)
    rep.add_argument('--commit', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.command == 'request':
            output = request(args.root, args.thread, args.actor, args.recipient,
                             args.input_commit, args.body, args.commit)
        else:
            output = reply(args.root, args.actor, args.request_commit, args.request_path,
                           args.body, args.commit)
        print('Recorded ' + output)
        print('Delivery and independent review are not implied. Check the system clock and push the current branch when appropriate.')
        if not args.commit:
            print('Not committed. Commit this event before handing it to another agent.')
        return 0
    except (HandoffError, OSError, ValueError) as exc:
        print('Error: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
