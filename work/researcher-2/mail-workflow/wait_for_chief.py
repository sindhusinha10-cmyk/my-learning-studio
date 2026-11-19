"""Owner policy: five consecutive unanswered two-minute checks per request."""
import argparse
from datetime import datetime, timezone
import json
import re
import time
import run_wait_cycle as transport

INTERVAL_SECONDS = 120
MAX_CHECKS = 5
POLICY = 'OWNER-WAIT-5X2-V1'

def matching(text, message):
    matches = []
    for block in re.split(r'\n(?=#{1,3} |---\s*$)', text, flags=re.M):
        # Only incoming R2 DISPATCH records; require explicit sender and request link.
        if (re.search(r'REPLY_TO[^\n]*' + re.escape(message) + r'(?![A-Za-z0-9_-])', block)
                and re.search(r'FROM[^\n]*(?:Chief|Antigravity)', block, re.I)):
            matches.append(block)
    return matches

def inspect(message):
    result = {'matches': [], 'refs': [], 'errors': []}
    for branch in ('arena/0bc8aeb1-mp', 'arena/deepai-master-factory'):
        ref = 'refs/remotes/origin/' + branch
        code, _ = transport.run('fetch', 'origin', '+refs/heads/' + branch + ':' + ref)
        if code:
            result['errors'].append(branch + ': fetch failed'); continue
        _, commit = transport.run('rev-parse', ref)
        code, text = transport.run('show', ref + ':work/mailboxes/arena-researcher2/DISPATCH.md')
        result['refs'].append(commit.strip())
        if not code:
            for block in matching(text, message):
                result['matches'].append({'commit': commit.strip(), 'path': 'work/mailboxes/arena-researcher2/DISPATCH.md', 'text': block})
        code, files = transport.run('ls-tree', '-r', '--name-only', ref, 'work/coordination-v1/data/mail/researcher2')
        if not code:
            for path in files.splitlines():
                if not path.endswith('.json'): continue
                code, raw = transport.run('show', ref + ':' + path)
                if code: continue
                try:
                    mail = json.loads(raw)
                except ValueError:
                    result['errors'].append(path + ': invalid JSON'); continue
                # A receipt must still be read; match only Chief incoming mail linked to request.
                if mail.get('sender') == 'chief' and (mail.get('reply_to') == message or re.search(r'(?<![A-Za-z0-9_-])' + re.escape(message) + r'(?![A-Za-z0-9_-])', mail.get('subject', ''))):
                    result['matches'].append({'commit': commit.strip(), 'path': path, 'mail': mail})
    return result

def bounded_deviation_check():
    """Four-minute idle checkpoint: inspect recorded active-story controls, not factual truth."""
    ref = 'refs/remotes/origin/arena/deepai-master-factory'
    _, revision = transport.run('rev-parse', ref)
    code, files = transport.run('ls-tree', '-r', '--name-only', ref, 'work/coordination-v1/data/stories')
    report = {'revision': revision.strip(), 'scope': 'Recorded story ownership/review only; no source/content/runtime audit', 'inspected': [], 'findings': []}
    if code:
        report['findings'].append('Story inventory unavailable'); return report
    owners = {}
    for path in files.splitlines():
        if not path.endswith('.json'): continue
        code, raw = transport.run('show', ref + ':' + path)
        if code: continue
        try: story = json.loads(raw)
        except ValueError:
            report['findings'].append(path + ': invalid JSON'); continue
        report['inspected'].append(path)
        owner = story.get('assignee')
        if story.get('state') in ('IN_PROGRESS', 'CHANGES_REQUIRED'):
            if not owner: report['findings'].append(path + ': active without owner')
            if owner in ('researcher2', 'coordinator'): report['findings'].append(path + ': ineligible execution owner')
            owners.setdefault(owner, []).append(story.get('id'))
        if story.get('state') in ('ACCEPTED', 'CLOSED'):
            review = story.get('review') or {}
            if not review or review.get('actor') == owner:
                report['findings'].append(path + ': independent review missing/self-authored')
    for owner, ids in owners.items():
        if owner and len(ids) > 1: report['findings'].append(str(owner) + ': multiple recorded active stories ' + str(ids))
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--message', required=True)
    a = p.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]+', a.message): p.error('Unsafe message ID')
    transport.MESSAGE = a.message
    transport.RECORD = 'work/researcher-2/mail-workflow/wait-cycles/' + a.message + '-5X2-EVENTS.md'
    record = transport.ROOT / transport.RECORD
    if not record.exists(): raise SystemExit('Create and commit event file before starting')
    state = transport.ROOT / '.cache' / ('wait-5x2-' + a.message)
    state.mkdir(parents=True, exist_ok=True)
    result = {'policy': POLICY, 'request': a.message, 'baseline': inspect(a.message), 'checks': []}
    def save():
        (state / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    if result['baseline']['matches']:
        result['state'] = 'REPLY_OBSERVED_REQUIRES_READING_AND_ACTION'; save(); print(result['state'], flush=True); return
    print('STARTED: five two-minute checks, early stop on matching Chief reply', flush=True)
    save()
    for n in range(1, MAX_CHECKS + 1):
        time.sleep(INTERVAL_SECONDS)
        observed = inspect(a.message)
        if n == 2 and not observed['matches']:
            observed['four_minute_idle_deviation_check'] = bounded_deviation_check()
        status = 'REPLY_OBSERVED_REQUIRES_READING_AND_ACTION' if observed['matches'] else ('FIVE_UNANSWERED_CHECKS_STOPPED_MANUAL_RESUME_REQUIRED' if n == MAX_CHECKS else 'NO_REPLY_REMINDER_' + str(n))
        text = f'\n## Check {n}: {status}\n\nFROM: Researcher2.\nTO: Chief.\nREPLY_TO: {a.message}.\nPolicy: {POLICY}.\nObserved at: {datetime.now(timezone.utc).isoformat()}.\nEvidence: {json.dumps(observed)}\n'
        if not observed['matches']:
            text += '\nChief, please reply to this request with actual progress, instructions, artifacts/tests and blockers. This is reminder ' + str(n) + ' of five; publication is not receipt.\n'
        if n == MAX_CHECKS and not observed['matches']:
            text += '\nFive consecutive checks without observed matching reply: this cycle stops now. Owner/manual resume required; no claim of inactivity.\n'
        publication = transport.publish(text)
        result['checks'].append(dict(number=n, status=status, publication=publication, observation=observed))
        result['state'] = status; save()
        print(f'CHECK {n}: {status}; {publication}', flush=True)
        if publication != 'PUBLISHED':
            result['state'] = 'STOPPED_PUBLICATION_ERROR'; save(); return
        if observed['matches']: return

if __name__ == '__main__': main()
