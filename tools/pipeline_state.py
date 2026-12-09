"""Durable, git-tracked pipeline state for the book factory.

Why this exists: the service layer keeps live state under runtime/, which is
gitignored and therefore local to one checkout. A new session, a second host or
a machine restart then sees no report files and reports Step 0 as NOT_RUN even
when every source and artifact is committed. That is how real work appeared to
reset itself. This module writes the same facts to a tracked file under
work/subjects/<subject>/pipeline-state.json and makes reset an explicit act:
the state can only move backwards with --confirm USER_APPROVED_RESET, and every
reset keeps a history entry instead of deleting evidence.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = 'factory.pipeline-state.v1'
VERDICTS = ('PASS', 'PASSED', 'FAIL', 'FAILED', 'BLOCKED', 'NOT_RUN', 'PENDING')
RESET_PHRASE = 'USER_APPROVED_RESET'
ROOT = Path(__file__).resolve().parent.parent
SUBJECTS = ROOT / 'work' / 'subjects'


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def state_path(subject):
    return SUBJECTS / subject / 'pipeline-state.json'


def _sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def load(subject):
    path = state_path(subject)
    if not path.is_file():
        return {'schema_version': SCHEMA, 'subject': subject, 'updated_at': None,
                'policy': {'reset': 'explicit_user_only',
                           'note': 'State may only be reset with --confirm ' + RESET_PHRASE,
                           'history': []},
                'steps': {}}
    return json.loads(path.read_text(encoding='utf-8'))


def save(subject, payload):
    path = state_path(subject)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload['updated_at'] = utc_now()
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
                    encoding='utf-8')
    temp.replace(path)
    return path


def _is_empty_stub(resolved):
    raw = resolved.read_text(encoding='utf-8', errors='replace').strip()
    if not raw or raw in ('{}', '[]'):
        return True
    try:
        parsed = json.loads(raw)
        if parsed == {} or parsed == []:
            return True
    except Exception:
        pass
    return False


def record(subject, step, verdict, evidence, note=None, confirm=None):
    verdict = str(verdict or '').upper()
    if verdict not in VERDICTS:
        raise SystemExit('verdict must be one of: ' + ', '.join(VERDICTS))
    payload = load(subject)
    entries = []
    for item in evidence or []:
        path = Path(item)
        resolved = path if path.is_absolute() else (ROOT / path)
        if not resolved.is_file():
            raise SystemExit('evidence file does not exist: ' + str(item))
        if _is_empty_stub(resolved):
            raise SystemExit('refusing empty/stub evidence file (use --confirm ' + RESET_PHRASE + ' only if resetting): ' + str(item))
        entries.append({'path': str(item).replace('\\', '/'), 'sha256': _sha256_file(resolved)})
    record = {'verdict': verdict, 'checked_at': utc_now(), 'evidence': entries,
              'acceptance': 'PENDING_M4_REVIEW'}
    if note:
        record['note'] = str(note)
    previous = (payload.get('steps') or {}).get(step)
    if previous and previous.get('verdict') != verdict:
        if previous.get('verdict') in ('PASS', 'PASSED') and verdict in ('FAIL', 'FAILED', 'NOT_RUN') and confirm != RESET_PHRASE:
            raise SystemExit('refusing to downgrade ' + step + ' from ' + str(previous.get('verdict')) + ' to ' + verdict + ' without --confirm ' + RESET_PHRASE)
        payload.setdefault('policy', {}).setdefault('history', []).append(
            {'step': step, 'from': previous.get('verdict'), 'to': verdict, 'at': utc_now(),
             'reason': 'recorded a new measurement; not a reset'})
    payload.setdefault('steps', {})[step] = record
    payload['revision'] = {'commit': _head(), 'branch': _branch()}
    return save(subject, payload)


def _head():
    try:
        import subprocess
        return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=str(ROOT),
                              capture_output=True, text=True, timeout=20).stdout.strip() or None
    except Exception:
        return None


def _branch():
    try:
        import subprocess
        return subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], cwd=str(ROOT),
                              capture_output=True, text=True, timeout=20).stdout.strip() or None
    except Exception:
        return None


def reset(subject, step, confirm, reason):
    if confirm != RESET_PHRASE:
        raise SystemExit('refusing to reset: pass --confirm ' + RESET_PHRASE
                         + ' and a reason, because only the user authorizes a reset')
    if not reason:
        raise SystemExit('refusing to reset without --reason')
    payload = load(subject)
    steps = payload.get('steps') or {}
    targets = [step] if step else sorted(steps)
    history = payload.setdefault('policy', {}).setdefault('history', [])
    for target in targets:
        previous = steps.pop(target, None)
        history.append({'step': target, 'from': (previous or {}).get('verdict'), 'to': 'NOT_RUN',
                        'at': utc_now(), 'reason': reason})
    return save(subject, payload)


def show(subject):
    payload = load(subject)
    lines = ['subject: ' + str(payload.get('subject')),
             'updated_at: ' + str(payload.get('updated_at')),
             'reset_policy: explicit_user_only']
    for step in sorted(payload.get('steps') or {}):
        entry = payload['steps'][step]
        lines.append(step + ': ' + str(entry.get('verdict')) + ' at ' + str(entry.get('checked_at'))
                     + ' acceptance=' + str(entry.get('acceptance')))
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description='Durable pipeline state that survives agent handoff.')
    sub = parser.add_subparsers(dest='command', required=True)
    p_show = sub.add_parser('show')
    p_show.add_argument('--subject', required=True)
    p_rec = sub.add_parser('record')
    p_rec.add_argument('--subject', required=True)
    p_rec.add_argument('--step', required=True)
    p_rec.add_argument('--verdict', required=True)
    p_rec.add_argument('--evidence', action='append', default=[])
    p_rec.add_argument('--note')
    p_rec.add_argument('--confirm', help='required when downgrading a PASS verdict, same phrase as reset')
    p_reset = sub.add_parser('reset')
    p_reset.add_argument('--subject', required=True)
    p_reset.add_argument('--step')
    p_reset.add_argument('--confirm', required=True)
    p_reset.add_argument('--reason')
    args = parser.parse_args(argv)
    if args.command == 'show':
        print(show(args.subject))
        return 0
    if args.command == 'record':
        path = record(args.subject, args.step, args.verdict, args.evidence, args.note, args.confirm)
        print('recorded ' + args.subject + ' ' + args.step + ' ' + args.verdict.upper())
        print('state: ' + str(path.relative_to(ROOT)).replace('\\', '/'))
        return 0
    path = reset(args.subject, args.step, args.confirm, args.reason)
    print('reset ' + args.subject + ' step ' + str(args.step or 'all'))
    print('state: ' + str(path.relative_to(ROOT)).replace('\\', '/'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
