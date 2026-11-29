import json, os, subprocess, time, urllib.request
REPO = r'C:/Users/AkshatSinha/Documents/avd/mppsc avd'
LOG = os.path.join(REPO, '.cache', 'step0-watch.log')
TARGETS = {'c63c45aca3b55c99ff90cba9', '0c55f1f6cfb2c4bb40a6bfb9'}
PY = os.path.join(REPO, 'mppsc new nov', 'step0', '.venv', 'Scripts', 'python.exe')
SERVER = os.path.join(REPO, 'mppsc new nov', 'step0', 'server.py')
STORE = os.path.join(REPO, 'mppsc new nov', 'runtime', 'step0')

def log(msg):
    with open(LOG, 'a', encoding='utf-8') as fh:
        fh.write(time.strftime('%Y-%m-%d %H:%M:%S ') + msg + '\n')

def state():
    with urllib.request.urlopen('http://127.0.0.1:8089/api/state', timeout=120) as r:
        return json.loads(r.read().decode())

def ps(command):
    return subprocess.run(['powershell', '-NoProfile', '-Command', command], capture_output=True, text=True).stdout.strip()

def listener_pid():
    out = ps("(Get-NetTCPConnection -State Listen -LocalPort 8089 -ErrorAction SilentlyContinue | Select-Object -First 1).OwningProcess")
    return int(out) if out.isdigit() else None

def children(pid):
    out = ps("(Get-CimInstance Win32_Process -Filter 'ParentProcessId=" + str(pid) + "' -ErrorAction SilentlyContinue).ProcessId").split()
    return [int(x) for x in out if x.isdigit()]

log('watcher started, waiting for target books')
while True:
    time.sleep(30)
    try:
        current = state()
    except Exception as err:
        log('state error: ' + type(err).__name__)
        continue
    pid = listener_pid()
    if pid:
        cmd = ps("(Get-CimInstance Win32_Process -Filter 'ProcessId=" + str(pid) + "').CommandLine")
        if '--source-root' in cmd:
            log('server already has source roots, watcher exiting')
            break
    running = [j for j in current.get('jobs', []) if j.get('status') == 'RUNNING' and j.get('book_id') in TARGETS]
    if running:
        log('waiting, ' + str(len(running)) + ' target book(s) still running')
        continue
    log('targets finished, restarting port 8089 with source roots')
    if pid:
        kids = children(pid)
        ps('Stop-Process -Id ' + str(pid) + ' -Force -ErrorAction SilentlyContinue')
        for kid in kids:
            ps('Stop-Process -Id ' + str(kid) + ' -Force -ErrorAction SilentlyContinue')
        time.sleep(3)
    lock = os.path.join(STORE, 'server.lock')
    if os.path.exists(lock):
        alive = False
        try:
            owner = int(open(lock, encoding='utf-8').read().strip())
            os.kill(owner, 0)
            alive = True
        except Exception:
            alive = False
        if not alive:
            os.remove(lock)
            log('removed stale lock')
    args = [PY, SERVER, '--port', '8089', '--storage', STORE]
    for name in ('history', 'polity', 'economy', 'language'):
        args += ['--source-root', os.path.join(REPO, name)]
    args += ['--book-workers', '4']
    with open(os.path.join(REPO, 'mppsc new nov', 'runtime', '8089.out.log'), 'ab') as out_handle, open(os.path.join(REPO, 'mppsc new nov', 'runtime', '8089.err.log'), 'ab') as err_handle:
        subprocess.Popen(args, cwd=REPO, stdout=out_handle, stderr=err_handle, creationflags=0x00000008)
    log('restarted with source roots and 4 book workers')
    break