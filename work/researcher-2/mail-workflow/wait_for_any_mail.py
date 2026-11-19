"""Post-task listener: reuse five-check publisher, stop on any actual unread recipient mail."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools/coordination'))
import check_remote_work
import wait_for_chief

def inspect(_request):
    observation = check_remote_work.scan('researcher2')
    return {'matches': observation['unread'], 'errors': observation['errors'],
            'pool': observation['pool'], 'scope': 'Any unread published Researcher2 mail, not only Chief reply'}

wait_for_chief.inspect = inspect
if __name__ == '__main__':
    wait_for_chief.main()
