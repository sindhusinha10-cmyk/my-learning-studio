#!/usr/bin/env python3
"""Create truthful chapter handoffs and collect ordered multipart research returns.

This is a local file tool: it does not send messages, launch agents, verify facts,
change branches, merge work or certify a chapter.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$")
MAX_PART = 5 * 1024 * 1024


class HandoffError(Exception):
    pass


def git(root, *args):
    try:
        return subprocess.check_output(['git', '-C', str(root), *args], text=True,
                                       stderr=subprocess.PIPE).strip()
    except subprocess.CalledProcessError as exc:
        raise HandoffError(f'git failed: {exc.stderr.strip()}') from exc


def inside(root, path, *, must_exist=False):
    root = Path(root).resolve()
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = root / candidate
    candidate = candidate.resolve()
    if not candidate.is_relative_to(root) or candidate == root:
        raise HandoffError(f'path must be inside repository: {path}')
    if '.git' in candidate.relative_to(root).parts:
        raise HandoffError('Git metadata is not an allowed handoff path')
    if must_exist and not candidate.is_file():
        raise HandoffError(f'file not found: {path}')
    return candidate


def relative(root, path):
    return str(Path(path).resolve().relative_to(Path(root).resolve()))


def field(value, name):
    if not isinstance(value, str) or not value.strip() or '\n' in value or '\r' in value:
        raise HandoffError(f'{name} must be a nonempty single line')
    return value.strip()


def exclusive_write(path, content):
    try:
        with Path(path).open('x', encoding='utf-8', newline='\n') as stream:
            stream.write(content)
    except FileExistsError as exc:
        raise HandoffError(f'file already exists: {path}') from exc


def create_task(root, task_dir, *, task_id, subject, chapter, owner, recipient,
                mode, objective, inputs, recipient_branch=None):
    root = Path(root).resolve()
    if not TASK_ID.fullmatch(task_id):
        raise HandoffError('task ID must be 1-80 letters, numbers, dots, hyphens or underscores')
    subject = field(subject, 'subject')
    chapter = field(chapter, 'chapter')
    owner = field(owner, 'owner')
    recipient = field(recipient, 'recipient')
    objective = field(objective, 'objective')
    if mode not in {'manual', 'branch'}:
        raise HandoffError('mode must be manual or branch')
    if mode == 'branch':
        recipient_branch = field(recipient_branch, 'recipient branch')
    elif recipient_branch:
        raise HandoffError('manual returns must not specify a recipient branch')
    if not inputs:
        raise HandoffError('at least one existing input file is required')
    task_dir = inside(root, task_dir)
    rel_parts = task_dir.relative_to(root).parts
    subject_thread = len(rel_parts) >= 4 and rel_parts[0].endswith('-New') and rel_parts[1:3] == ('05-communication', 'threads')
    global_thread = len(rel_parts) >= 5 and rel_parts[:4] == ('orchestrator', 'docs', 'communications', 'threads')
    if not subject_thread and not global_thread:
        raise HandoffError('task directory must be inside a subject or orchestrator communication thread')
    if 'temp' in rel_parts:
        raise HandoffError('durable handoffs cannot be placed in temp')
    if task_dir.exists():
        raise HandoffError(f'task directory already exists: {task_dir}')
    records = []
    for item in inputs:
        path = inside(root, item, must_exist=True)
        rel = relative(root, path)
        tracked = subprocess.run(['git', '-C', str(root), 'ls-files', '--error-unmatch', '--', rel],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        match = False
        if tracked:
            blob = subprocess.run(['git', '-C', str(root), 'show', 'HEAD:' + rel],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            match = blob.returncode == 0 and hashlib.sha256(blob.stdout).hexdigest() == digest
        records.append({'path': rel, 'sha256': digest, 'tracked': tracked, 'matches_input_commit': match})
    if len({r['path'] for r in records}) != len(records):
        raise HandoffError('input paths must be unique')
    branch = git(root, 'branch', '--show-current')
    if not branch:
        raise HandoffError('detached HEAD is not supported')
    commit = git(root, 'rev-parse', 'HEAD')
    repo = field(git(root, 'remote', 'get-url', 'origin'), 'repository URL')
    if '@' in repo and not repo.startswith('git@'):
        raise HandoffError('repository URL appears to contain credentials')
    info = {'version': 1, 'id': task_id, 'subject': subject, 'chapter': chapter,
            'owner': owner, 'recipient': recipient, 'mode': mode, 'objective': objective,
            'repo': repo, 'requester_branch': branch, 'input_commit': commit,
            'recipient_branch': recipient_branch, 'inputs': records,
            'task_directory': relative(root, task_dir), 'state': 'prepared'}
    task_dir.mkdir(parents=True)
    exclusive_write(task_dir / 'task.json', json.dumps(info, indent=2, ensure_ascii=False) + '\n')
    lines = [f'# Handoff: {task_id}', '', 'Status: prepared, not sent.', '',
             '```text', f'Repository: {repo}', f'Requester branch: {branch}',
             f'Input commit: {commit}',
             f'Recipient branch: {recipient_branch}' if mode == 'branch' else
             'Recipient branch: none (manual response; no Git operation assumed)',
             f'Subject: {subject}; chapter: {chapter}', f'Owner: {owner}; recipient: {recipient}',
             f'Objective: {objective}', '', 'Inputs (repository-relative paths and SHA-256):']
    for record in records:
        access = ('matches input commit' if record['matches_input_commit'] else
                  'worktree only or changed since input commit; arrange permitted access separately')
        lines.append(f"- {record['path']} | {record['sha256']} | {access}")
    lines += ['', f"Return location in requester workspace: {info['task_directory']}/returns/",
              'Manual mode: the user pastes the prompt and brings responses back; no message is sent automatically.',
              'Branch mode: use your assigned branch and rules; never assume this tool created or verified the recipient branch.',
              'Read the actual sources; identify source, page or URL, date checked, claim and topic destination.',
              'Explain missing material and conflicts precisely; never invent sources or review results.',
              'If the return is long, label each segment Part N of M and include task ID and revision in every segment.',
              'Give focused useful content and actionable corrections; do not reproduce entire copyrighted books.',
              'Do not change auditor-owned or protected files, or move the repository.', '```', '']
    exclusive_write(task_dir / 'prompt.md', '\n'.join(lines))
    return info


def task_info(root, task_dir):
    task_dir = inside(root, task_dir)
    file = task_dir / 'task.json'
    try:
        info = json.loads(file.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise HandoffError(f'cannot read task record: {exc}') from exc
    if info.get('version') != 1 or info.get('task_directory') != relative(root, task_dir):
        raise HandoffError('invalid task record or task directory')
    return task_dir, info


def load_parts(directory):
    parts = []
    for meta in sorted(directory.glob('part-*.json')):
        try:
            item = json.loads(meta.read_text(encoding='utf-8'))
            number, total = item['part'], item['total']
            if not isinstance(number, int) or not isinstance(total, int) or not 1 <= number <= total <= 100:
                raise ValueError('invalid part number')
            text_path = directory / f'part-{number:03d}.md'
            data = text_path.read_bytes()
            if meta.name != f'part-{number:03d}.json' or hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValueError('part filename or hash mismatch')
            data.decode('utf-8')
            parts.append(item)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise HandoffError(f'invalid return metadata {meta}: {exc}') from exc
    if len({p['part'] for p in parts}) != len(parts) or len({p['total'] for p in parts}) > 1:
        raise HandoffError('inconsistent multipart metadata')
    return parts


def receive_part(root, task_dir, source, number, total):
    task_dir, info = task_info(root, task_dir)
    if not (1 <= number <= total <= 100):
        raise HandoffError('part and total must satisfy 1 <= part <= total <= 100')
    source = inside(root, source, must_exist=True)
    data = source.read_bytes()
    if not data.strip() or len(data) > MAX_PART:
        raise HandoffError('part must be nonempty and no larger than 5 MiB')
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError as exc:
        raise HandoffError('part must be UTF-8 text') from exc
    returns = task_dir / 'returns'
    if returns.is_symlink():
        raise HandoffError('return directory cannot be a symlink')
    returns.mkdir(exist_ok=True)
    inside(root, returns)
    lock = returns / '.handoff.lock'
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise HandoffError('return directory is locked; inspect a stale lock before retrying') from exc
    os.close(fd)
    try:
        parts = load_parts(returns)
        if any(p.get('task_id') != info['id'] for p in parts):
            raise HandoffError('existing return task ID mismatch')
        if parts and parts[0]['total'] != total:
            raise HandoffError('part total does not match existing return')
        text_path = returns / f'part-{number:03d}.md'
        meta_path = returns / f'part-{number:03d}.json'
        if text_path.exists() or meta_path.exists():
            raise HandoffError('part already exists; do not overwrite a return')
        exclusive_write(text_path, text)
        # Hash the actual saved bytes: newline translation differs on some platforms.
        digest = hashlib.sha256(text_path.read_bytes()).hexdigest()
        meta = {'task_id': info['id'], 'part': number, 'total': total, 'sha256': digest}
        exclusive_write(meta_path, json.dumps(meta, indent=2) + '\n')
        return meta
    finally:
        lock.unlink(missing_ok=True)


def assemble(root, task_dir):
    task_dir, info = task_info(root, task_dir)
    returns = task_dir / 'returns'
    if returns.is_symlink():
        raise HandoffError('return directory cannot be a symlink')
    if not returns.is_dir():
        raise HandoffError('no returns received')
    inside(root, returns)
    parts = load_parts(returns)
    if not parts or any(p.get('task_id') != info['id'] for p in parts):
        raise HandoffError('missing parts or task ID mismatch')
    total = parts[0]['total']
    if {p['part'] for p in parts} != set(range(1, total + 1)):
        raise HandoffError('cannot assemble: not all parts have been received')
    target = returns / 'assembled.md'
    content = [f'# Collected return: {info["id"]}', '',
               'Collected in order. This is not a fact check or independent approval.', '']
    for number in range(1, total + 1):
        content += [f'## Part {number} of {total}', '',
                    (returns / f'part-{number:03d}.md').read_text(encoding='utf-8').rstrip(), '']
    exclusive_write(target, '\n'.join(content))
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.', help='repository root')
    sub = parser.add_subparsers(dest='command', required=True)
    new = sub.add_parser('new')
    for name in ('task-dir', 'id', 'subject', 'chapter', 'owner', 'recipient', 'mode', 'objective'):
        new.add_argument('--' + name, required=True)
    new.add_argument('--recipient-branch')
    new.add_argument('--input', action='append', required=True)
    receive = sub.add_parser('receive')
    receive.add_argument('--task-dir', required=True)
    receive.add_argument('--file', required=True)
    receive.add_argument('--part', type=int, required=True)
    receive.add_argument('--total', type=int, required=True)
    join = sub.add_parser('assemble')
    join.add_argument('--task-dir', required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'new':
            result = create_task(args.root, args.task_dir, task_id=args.id, subject=args.subject,
                                 chapter=args.chapter, owner=args.owner, recipient=args.recipient,
                                 mode=args.mode, objective=args.objective, inputs=args.input,
                                 recipient_branch=args.recipient_branch)
            print(f"Prepared {result['id']}; prompt: {result['task_directory']}/prompt.md")
        elif args.command == 'receive':
            result = receive_part(args.root, args.task_dir, args.file, args.part, args.total)
            print(f"Recorded part {result['part']} of {result['total']} for {result['task_id']}")
        else:
            print(f'Assembled: {assemble(args.root, args.task_dir)}')
        return 0
    except (HandoffError, OSError, ValueError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
