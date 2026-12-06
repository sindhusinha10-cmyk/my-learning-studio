"""Economy Step 1 build check: build the TOC skeleton for the economy subject
and print has_skeleton, node count, and blocker count.

Uses Step1Service with book_ids set to all economy catalog ids, against the
live runtime/step0 store (catalog + jobs) and runtime/step1 root.
Stdlib only. Writes testing/economy_step1_check.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent  # "mppsc new nov"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT / 'step0'))
sys.path.insert(0, str(PROJECT / 'step1'))

from subject_pipeline import SubjectRegistry, subject_for_book  # noqa: E402
from step1.service import Step1Service  # noqa: E402


class ReadOnlyStore:
    """Minimal store facade for Step1Service over the persisted runtime files."""

    def __init__(self, runtime):
        self.runtime = Path(runtime)
        self.catalog = json.loads((self.runtime / 'catalog.json').read_text(encoding='utf-8'))
        self.jobs = json.loads((self.runtime / 'jobs.json').read_text(encoding='utf-8'))

    def read(self, path, default=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except Exception:
            return default if default is not None else {}

    def secrets_snapshot(self):
        return {}


RUNTIME = PROJECT / 'runtime' / 'step0'
registry = SubjectRegistry(RUNTIME)
store = ReadOnlyStore(RUNTIME)
economy_ids = [bid for bid, b in store.catalog.items() if subject_for_book(b, registry) == 'economy']
print('economy book ids:', len(economy_ids))

svc = Step1Service(store, root=PROJECT / 'runtime' / 'step1')
state = svc.build(book_ids=economy_ids)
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
    'economy_book_ids': economy_ids,
}
(HERE / 'economy_step1_check.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
print('has_skeleton:', report['has_skeleton'])
print('nodes:', report['node_count'])
print('gaps:', report['gap_count'])
print('blockers:', report['blocker_count'])
for b in blockers[:40]:
    print('  BLOCKER', b.get('book_id'), str(b.get('detail') or b.get('message'))[:140])
print('wrote', HERE / 'economy_step1_check.json')