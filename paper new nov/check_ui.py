import urllib.request
try:
    r = urllib.request.urlopen('http://127.0.0.1:8089/', timeout=5)
    print(f'UI running: HTTP {r.status}')
except Exception as e:
    print(f'UI not reachable: {e}')