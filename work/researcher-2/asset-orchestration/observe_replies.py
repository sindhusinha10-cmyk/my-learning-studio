"""Bounded Git-reply observer; no agent execution or canonical writes."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REFS = ('refs/remotes/origin/arena/deepai-master-factory',
        'refs/remotes/origin/arena/74dbb66f-mp',
        'refs/remotes/origin/arena/861081c9-mp',
        'refs/remotes/origin/arena/f3417d95-mp')

def git(*args):
    try:
        r = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True, timeout=30)
        return r.returncode, r.stdout
    except subprocess.TimeoutExpired:
        return 124, ''

def matches(text, item):
    # Require all fields in the same bounded paragraph/record, not across old unrelated messages.
    import re
    for block in re.split(r'\n(?=#{1,3} |---\s*$)', text, flags=re.M):
        if (item['request_id'] in block and item['challenge'] in block
                and re.search(r'^\s*(?:[-*]\s*)?STATUS:\s*ACK\s*$', block, re.M)):
            return True
    return False

def scan(requests):
    found = {}
    refs = {}
    for ref in REFS:
        code, commit = git('rev-parse', '--verify', ref)
        if code:
            refs[ref] = 'REF_UNAVAILABLE'; continue
        commit = commit.strip(); refs[ref] = commit
        for item in requests:
            for path in item['reply_paths']:
                code, text = git('show', f'{commit}:{path}')
                if not code and matches(text, item):
                    found.setdefault(item['recipient'], []).append({'ref': ref, 'commit': commit, 'path': path})
    return {'refs': refs, 'matches': found}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--interval', type=int, default=120)
    p.add_argument('--rounds', type=int, default=3)
    p.add_argument('--state-dir', type=Path, default=ROOT / '.cache/r2-asset-observer')
    a = p.parse_args()
    if not (1 <= a.rounds <= 3 and 1 <= a.interval <= 120):
        p.error('Use1-3rounds with1-120second intervals')
    state = a.state_dir.resolve()
    if ROOT / '.cache' not in state.parents:
        p.error('Runtime state must be inside repository .cache')
    state.mkdir(parents=True, exist_ok=True)
    requests = json.loads((HERE / 'requests.json').read_text())
    def fetch():
        code, _ = git('fetch', 'origin', *[f'+{r.replace("refs/remotes/origin/", "refs/heads/")}:{r}' for r in REFS])
        return 'FETCH_OK' if not code else f'FETCH_FAILED_{code}'
    first_fetch = fetch()
    baseline = scan(requests)
    report = {'status': 'OBSERVING', 'started': datetime.now(timezone.utc).isoformat(),
              'initial_fetch': first_fetch, 'baseline': baseline, 'checks': []}
    def save():
        temp = state / 'result.tmp'
        temp.write_text(json.dumps(report, indent=2) + '\n')
        temp.replace(state / 'result.json')
    save()
    print(f'BASELINE_RECORDED; {a.rounds} waits of {a.interval}s; no automatic dispatch', flush=True)
    for number in range(1, a.rounds + 1):
        time.sleep(a.interval)
        fetched = fetch()
        check = scan(requests)
        check.update({'round': number, 'fetch_status': fetched, 'observed_at': datetime.now(timezone.utc).isoformat()})
        report['checks'].append(check); save()
        print(f'CHECK {number}/{a.rounds}: {fetched}; matching recipients={list(check["matches"])}', flush=True)
    observed = set().union(*(set(c['matches']) for c in report['checks']))
    report['status'] = 'BOUNDED_OBSERVATION_COMPLETE'
    report['recipients'] = {r['recipient']: ('BASELINE_MATCH_REQUIRES_RECONCILIATION' if r['recipient'] in baseline['matches'] else 'MATCHING_ACK_RECORD_OBSERVED_NOT_IDENTITY_AUTHENTICATED' if r['recipient'] in observed else 'NO_MATCHING_REPLY_OBSERVED_MANUAL_RELAY_OR_RESUME_REQUIRED') for r in requests}
    save()
    print(json.dumps(report['recipients'], indent=2), flush=True)

if __name__ == '__main__':
    main()
