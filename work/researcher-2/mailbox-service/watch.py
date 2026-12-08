#!/usr/bin/env python3
"""Poll a trusted Git ref. Queue data, never execute inbox instructions."""
import argparse
import hashlib
import json
import logging
import os
from pathlib import Path
import subprocess
import threading
from datetime import datetime, timezone

BRANCH = 'arena/0bc8aeb1-mp'
REF = 'refs/remotes/origin/arena/deepai-master-factory'
INBOX = 'work/mailboxes/arena-researcher2/DISPATCH.md'

def now():
    return datetime.now(timezone.utc).isoformat()

def atomic(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')
    os.replace(tmp, path)

def run(repo, *args):
    return subprocess.run(args, cwd=repo, check=True, capture_output=True,
                          text=True, timeout=90).stdout.strip()

def cycle(repo, state_dir, handler=None):
    actual = run(repo, 'git', 'branch', '--show-current')
    if actual != BRANCH:
        raise RuntimeError('Wrong working branch: ' + actual)
    run(repo, 'git', 'fetch', 'origin',
        '+refs/heads/arena/deepai-master-factory:' + REF)
    commit = run(repo, 'git', 'rev-parse', REF)
    # Binary read retains exact content hash and avoids newline normalization.
    content = subprocess.run(['git', 'show', commit + ':' + INBOX], cwd=repo,
                             check=True, capture_output=True, timeout=90).stdout
    digest = hashlib.sha256(content).hexdigest()
    jobdir = state_dir / 'jobs' / digest
    record = jobdir / 'job.json'
    if not record.exists():
        jobdir.mkdir(parents=True, exist_ok=True)
        (jobdir / 'DISPATCH.md').write_bytes(content)
        atomic(record, {'id': digest, 'source_commit': commit, 'inbox': INBOX,
                        'received_at': now(), 'status': 'QUEUED',
                        'note': 'Inbox snapshot, not independently parsed task IDs.'})
        logging.info('Queued inbox snapshot %s at %s', digest[:12], commit[:12])
    # Process oldest queued item. Failures/uncertain interrupted work require
    # reconciliation, not blind repeat of potentially non-idempotent actions.
    for candidate in sorted((state_dir / 'jobs').glob('*/job.json')):
        job = json.loads(candidate.read_text())
        if job['status'] != 'QUEUED':
            continue
        if not handler:
            logging.info('WAITING_FOR_WORKER_ADAPTER: %s', job['id'][:12])
            break
        if not handler.is_file():
            raise RuntimeError('Configured handler executable is missing')
        job.update(status='RUNNING', started_at=now())
        atomic(candidate, job)
        try:
            result = subprocess.run([str(handler), str(candidate.parent.resolve())],
                                    cwd=repo, capture_output=True, timeout=600)
            (candidate.parent / 'worker.stdout').write_bytes(result.stdout)
            (candidate.parent / 'worker.stderr').write_bytes(result.stderr)
            # Exit zero is not independent acceptance or confirmed delivery.
            job.update(status='RESULT_REQUIRES_REVIEW' if result.returncode == 0
                       else 'WORKER_FAILED', exit_code=result.returncode)
        except subprocess.TimeoutExpired:
            job.update(status='INTERRUPTED_RECONCILE', error='Worker timeout')
        except OSError as exc:
            job.update(status='WORKER_FAILED', error=type(exc).__name__)
        job['finished_at'] = now()
        atomic(candidate, job)
        break
    atomic(state_dir / 'heartbeat.json', {'checked_at': now(),
           'source_commit': commit, 'latest_snapshot': digest,
           'worker_configured': handler is not None,
           'mode': 'POLL_AND_OPTIONAL_ADAPTER', 'automatic_git_push': False})

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', type=Path, default=Path.cwd())
    p.add_argument('--state-dir', type=Path, required=True)
    p.add_argument('--interval', type=int, default=900)
    p.add_argument('--once', action='store_true')
    p.add_argument('--handler', type=Path,
                   help='Explicit trusted executable accepting one job directory. Never read from inbox.')
    a = p.parse_args()
    if a.interval < 60:
        p.error('interval must be at least60 seconds')
    a.repo = a.repo.resolve()
    a.state_dir = a.state_dir.resolve()
    a.state_dir.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
    # OS-backed lock is released after crashes; no stale PID lock deletion.
    lock = open(a.state_dir / 'service.lock', 'a+')
    import fcntl
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit('Another watcher owns this state directory')
    handler = a.handler.resolve() if a.handler else None
    while True:
        try:
            cycle(a.repo, a.state_dir, handler)
        except Exception as exc:
            logging.error('Check failed: %s', type(exc).__name__)
            atomic(a.state_dir / 'last-error.json', {'at': now(),
                   'error_type': type(exc).__name__, 'status': 'CHECK_FAILED'})
            if a.once:
                raise
        if a.once:
            return
        threading.Event().wait(a.interval)

if __name__ == '__main__':
    main()
