#!/usr/bin/env python3
"""Guarded mail cutover. Records policy; cannot stop unrelated legacy writers."""
import argparse
import hashlib
from pathlib import Path
import coordination as c

NOTICE = '''New coordination mail is activated in DUAL mode for receiver validation.
Read work/coordination-v1/MIGRATION-AND-CUTOVER.md. Check your new inbox and
ACK this specific message yourself using coordination.py ack with input evidence.
Do not initialize another pool. Chief will announce NEW_ONLY only after required
receiver ACKs and validation. Legacy history remains readable. Report blockers.
'''

def hashes(repo):
    return {str(p.relative_to(repo)).replace('\\', '/'): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted((repo / 'work/mailboxes').rglob('*.md'))}

def execute(a):
    root = Path(a.root).resolve()
    repo = Path(a.repo).resolve()
    path = root / 'migration.json'
    if a.command == 'status':
        if not path.exists(): return {'phase': 'NOT_PREPARED'}
        m = c.load(path)
        old = m.get('legacy_snapshot', {})
        current = hashes(repo)
        return dict(m, legacy_changed_since_cutover=[p for p in set(old) | set(current) if old.get(p) != current.get(p)] if 'legacy_snapshot' in m else [])
    if a.actor != 'chief': raise ValueError('Chief cutover authority required')
    with c.locked(root):
        config = c.load(root / 'config.json')
        if a.command == 'prepare':
            if path.exists(): raise ValueError('Migration exists; inspect current status')
            if not a.required or len(set(a.required)) != len(a.required) or any(x not in config['agents'] for x in a.required):
                raise ValueError('Explicit unique registered required recipients needed')
            m = dict(phase='PREPARED', required=a.required, notices={}, evidence=a.evidence)
        else:
            m = c.load(path)
            if a.command == 'activate':
                if m['phase'] != 'PREPARED': raise ValueError('Prepare first')
                # Chief explicitly records actual test report; string existence is not substantive validation.
                report = Path(a.validation_file)
                if not report.is_file() or not report.read_text().strip(): raise ValueError('Nonempty validation report required')
                m['validation_sha256'] = hashlib.sha256(report.read_bytes()).hexdigest()
                m['validation_file'] = str(report)
                for recipient in m['required']:
                    e = c.event(root, 'chief', 'MIGRATION_NOTICE_PUBLISHED', {'to': recipient})
                    msg = dict(id=e['id'], time=e['time'], sender='chief', to=recipient, subject='MIGRATION-DUAL-ACTIVATION', body=NOTICE, reply_to=None, ack=None)
                    c.save(root / 'mail' / recipient / (msg['id'] + '.json'), msg)
                    m['notices'][recipient] = msg['id']
                m['phase'] = 'DUAL'
            elif a.command == 'finalize':
                if m['phase'] != 'DUAL': raise ValueError('DUAL activation required')
                for recipient in m['required']:
                    msg = c.load(root / 'mail' / recipient / (m['notices'][recipient] + '.json'))
                    if not msg.get('ack') or msg['ack']['actor'] != recipient:
                        raise ValueError('Missing actual receiver ACK: ' + recipient)
                m['phase'] = 'NEW_ONLY'
                m['legacy_snapshot'] = hashes(repo)
                m['cutover_evidence'] = a.evidence
                for recipient in m['required']:
                    e = c.event(root, 'chief', 'NEW_ONLY_NOTICE_PUBLISHED', {'to': recipient})
                    c.save(root / 'mail' / recipient / (e['id'] + '.json'), dict(id=e['id'], time=e['time'], sender='chief', to=recipient, subject='MIGRATION-NEW-ONLY', body='Required activation ACKs recorded. Use new structured mail only; legacy mail is read-only history. Report any old writer to Chief. This notice is publication, not receipt.', reply_to=m['notices'][recipient], ack=None))
                # Do not touch/delete legacy records. Policy applies to integrated clients only.
            elif a.command == 'rollback':
                m['phase'] = 'ROLLED_BACK_REVIEW_REQUIRED'
                m['rollback_evidence'] = a.evidence
        config['mail_mode'] = m['phase']
        c.save(root / 'config.json', config)
        c.save(path, m)
        c.event(root, 'chief', 'MIGRATION_' + m['phase'], {'evidence': a.evidence})
        return m

def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='work/coordination-v1/data')
    p.add_argument('--repo', default='.')
    p.add_argument('--actor', required=True, choices=c.AGENTS)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('status')
    for cmd in ['prepare', 'activate', 'finalize', 'rollback']:
        q = sub.add_parser(cmd); q.add_argument('--evidence', required=True)
        if cmd == 'prepare': q.add_argument('--required', nargs='+', required=True, choices=c.AGENTS)
        if cmd == 'activate': q.add_argument('--validation-file', required=True)
    return p

if __name__ == '__main__':
    try:
        import json
        print(json.dumps(execute(parser().parse_args()), indent=2))
    except (ValueError, OSError, KeyError) as exc:
        raise SystemExit('ERROR: ' + str(exc))
