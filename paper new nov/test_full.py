import subprocess, sys, time, urllib.request, json, os
from pathlib import Path

lock = Path('runtime/step0/server.lock')
if lock.exists():
    lock.unlink()

proc = subprocess.Popen([sys.executable, 'server.py', '--port', '8088', '--source-root', 'F:\\Code by Akshat\\mppsc', '--storage', 'F:\\Code by Akshat\\mppsc\\mppsc new nov\\runtime\\step0'], cwd='F:\\Code by Akshat\\mppsc\\mppsc new nov\\step0')

time.sleep(5)

try:
    r = urllib.request.urlopen('http://127.0.0.1:8088/', timeout=30)
    html = r.read().decode()
    print('Homepage loaded, length:', len(html))
    print('Has React root div:', 'id=\"root\"' in html)
    print('Has Vite asset:', '/assets/' in html)
    
    r = urllib.request.urlopen('http://127.0.0.1:8088/api/state', timeout=30)
    data = json.loads(r.read().decode())
    print('Total books:', data.get('total_books'))
    print('Books with MD:', data.get('books_with_md_count'))
except Exception as e:
    print('Error:', type(e).__name__, str(e)[:200])

proc.terminate()
try:
    proc.wait(timeout=5)
except:
    proc.kill()