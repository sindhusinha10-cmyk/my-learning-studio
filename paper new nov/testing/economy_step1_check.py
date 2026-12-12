"""Economy Step 1 build check: build the TOC skeleton for the economy subject
and print has_skeleton, node count, and blocker count.

Uses Step1Service scoped to the economy subject root
(runtime/step1/economy) against the live runtime/step0 store (catalog +
jobs). The subject root is what scopes the service: it selects only
economy books from the shared Step 0 evidence instead of every subject's.
Stdlib only. Writes testing/economy_step1_check.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent  # "paper new nov"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT / 'step0'))
sys.path.insert(0, str(PROJECT / 'step1'))

from step1.service import Step1Service  # noqa: E402


class ReadOnlyStore:
    """Minimal store facade for Step1Service over the persisted runtime files."""

    def __init__(self, runtime):
        self.storage = Path(runtime)
        self.catalog = json.loads((self.storage / 'catalog.json').read_text(encoding='utf-8'))
        self.jobs = json.loads((self.storage / 'jobs.json').read_text(encoding='utf-8'))

    def read(self, path, default=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except Exception:
            return default if default is not None else {}

    def secrets_snapshot(self):
        return {}


RUNTIME = PROJECT / 'runtime' / 'step0'
store = ReadOnlyStore(RUNTIME)
SUBJECT_ROOT = PROJECT / 'runtime' / 'step1' / 'economy'

svc = Step1Service(store, root=SUBJECT_ROOT)
state = svc.build()
nodes = state.get('nodes') or []
gaps = state.get('gaps') or []
blockers = state.get('blockers') or []
inv = state.get('inventory') if isinstance(state.get('inventory'), list) else state.get('books') or []

report = {
    'has_skeleton': state.get('has_skeleton'),
    'node_count': len(nodes),
    'gap_count': len(gaps),
    'blocker_count': len(blockers),
    'books_in_inventory': len(inv),
    'blockers': blockers,
}
(HERE / 'economy_step1_check.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
print('has_skeleton:', report['has_skeleton'])
print('nodes:', report['node_count'])
print('gaps:', report['gap_count'])
print('blockers:', report['blocker_count'])
for b in blockers[:40]:
    print('  BLOCKER', b.get('book_id'), str(b.get('detail') or b.get('message'))[:140])
print('wrote', HERE / 'economy_step1_check.json')
