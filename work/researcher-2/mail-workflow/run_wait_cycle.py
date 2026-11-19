"""One finite, guarded reply/reminder cycle. No inference, branch changes or credential access."""
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
BRANCH = 'arena/0bc8aeb1-mp'
REF = 'refs/remotes/origin/arena/deepai-master-factory'
MESSAGE = 'R2-WAIT-COORD-A3-001'
RECORD = 'work/researcher-2/mail-workflow/wait-cycles/R2-WAIT-COORD-A3-001-EVENTS.md'
PATHS = ('work/mailboxes/arena-researcher2/DISPATCH.md',
         'work/mailboxes/deepai-avd-coordinator/REPLY.md',
         'work/mailboxes/auditor3/REPLY.md', 'work/mailboxes/auditor-3/REPLY.md')

def run(*args):
    try:
        r = subprocess.run(['git', '-C', str(ROOT), *args], text=True, capture_output=True, timeout=30)
        return r.returncode, r.stdout
    except subprocess.TimeoutExpired:
        return 124, ''

def inspect():
    code, _ = run('fetch', 'origin', '+refs/heads/arena/deepai-master-factory:' + REF)
    if code: return {'fetch': f'FAILED_{code}', 'matches': []}
    _, rev = run('rev-parse', REF); rev = rev.strip(); found = []
    for path in PATHS:
        code, text = run('show', f'{rev}:{path}')
        if code: continue
        for block in re.split(r'\n(?=#{1,3} |---\s*$)', text, flags=re.M):
            if re.search(r'REPLY_TO[^\n]*' + re.escape(MESSAGE), block) and re.search(r'^\s*(?:[-*]\s*)?(?:\*\*)?STATUS(?:\*\*)?:?\s*(?:\*\*)?\s*:?\s*(?:ACK|ACKNOWLEDGED)\s*$', block, re.M):
                found.append({'path': path, 'commit': rev, 'state': 'MATCHING_REPORTED_ACK_NOT_AUTHENTICATED'})
    return {'fetch': 'OK', 'commit': rev, 'matches': found}

def publish(text):
    code, branch = run('branch', '--show-current')
    if code or branch.strip() != BRANCH: return 'BLOCKED_WRONG_BRANCH'
    code, dirty = run('status', '--porcelain', '--untracked-files=no')
    if code or dirty.strip(): return 'BLOCKED_TRACKED_CHANGES'
    path = ROOT / RECORD
    with path.open('a') as f: f.write(text)
    for args in [('add', '--', RECORD), ('commit', '-m', 'Record bounded mailbox wait event for ' + MESSAGE), ('push', 'origin', BRANCH)]:
        code, _ = run(*args)
        if code: return 'PUBLICATION_FAILED_' + args[0] + '_' + str(code)
    return 'PUBLISHED'

def main():
    state = globals().get('STATE_DIR', ROOT / '.cache/r2-wait-coord-a3-001'); state.mkdir(parents=True, exist_ok=True)
    result = {'message_id': MESSAGE, 'baseline': inspect(), 'checks': []}
    def save():
        p = state / 'result.tmp'; p.write_text(json.dumps(result, indent=2)+'\n'); p.replace(state/'result.json')
    save()
    print('STARTED: bounded checks at120,240,360,480seconds', flush=True)
    if result['baseline']['matches']:
        result['state'] = 'BASELINE_ACK_OBSERVED_STOPPED'; save(); print(result['state'], flush=True); return
    for n in range(1,5):
        time.sleep(120)
        check = inspect(); check['check_number'] = n; check['observed_at'] = datetime.now(timezone.utc).isoformat()
        if check['matches']:
            status = 'MATCHING_ACK_OBSERVED_STOP_REMINDERS'
        elif n < 4:
            status = f'REMINDER_{n}_NO_MATCHING_REPLY_OBSERVED'
        else:
            status = 'MANUAL_RELAY_OR_RESUME_REQUIRED_CYCLE_STOPPED'
        event = f'\n## Check {n}: {status}\n\nFROM: Researcher2 bounded observer.\nTO: Chief and DeepAI AVD Coordinator; relay to Auditor3.\nREPLY_TO: {MESSAGE}.\nObserved at: {check["observed_at"]}.\nFetch: {check["fetch"]}.\nExact observations: {json.dumps(check.get("matches", []))}.\n'
        if n == 4 and not check['matches']:
            event += '\nOwner action: manually ask the coordinator to retrieve R2-WAIT-COORD-A3-001 and relay its Auditor3 instruction. No further automatic reminders in this cycle. No response is not proof of inactivity.\n'
        check['status'] = status; check['publication'] = publish(event)
        result['checks'].append(check); result['state'] = status; save()
        print(f'CHECK {n}: {status}; {check["publication"]}', flush=True)
        if check['matches'] or check['publication'] != 'PUBLISHED':
            if check['publication'] != 'PUBLISHED': result['state'] = 'STOPPED_PUBLICATION_ERROR_MANUAL_RECONCILIATION'; save()
            return

if __name__ == '__main__': main()
