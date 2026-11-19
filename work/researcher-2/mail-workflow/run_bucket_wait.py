"""Run the existing guarded eight-minute observer for the bucket notice."""
import run_wait_cycle as cycle
cycle.MESSAGE = 'R2-BUCKET-PULL-001'
cycle.STATE_DIR = cycle.ROOT / '.cache/r2-bucket-pull-001'
cycle.RECORD = 'work/backlog/notices/R2-BUCKET-PULL-001-EVENTS.md'
cycle.PATHS = cycle.PATHS + ('work/mailboxes/deepai-avd/coordinator/COORDINATOR-STATUS.md',)
# Also inspect Auditor3's own known branch; a factory import may lag its real outbox.
original = cycle.inspect
def inspect():
    result = original()
    ref = 'refs/remotes/origin/arena/74dbb66f-mp'
    code, _ = cycle.run('fetch', 'origin', '+refs/heads/arena/74dbb66f-mp:' + ref)
    if not code:
        old = cycle.REF
        try:
            # Reuse exact record matcher without another network fetch by a local run shim.
            saved_run = cycle.run
            def local(*args):
                if args and args[0] == 'fetch': return 0, ''
                return saved_run(*args)
            cycle.REF = ref; cycle.run = local
            other = original(); result['matches'].extend(other['matches'])
            result['auditor_ref'] = other.get('commit')
        finally:
            cycle.REF = old; cycle.run = saved_run
    else: result['auditor_fetch'] = f'FAILED_{code}'
    return result
cycle.inspect = inspect
if __name__ == '__main__': cycle.main()
