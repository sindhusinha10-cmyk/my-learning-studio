import urllib.request
try:
    r = urllib.request.urlopen('http://127.0.0.1:8089/', timeout=5)
    print('UI running: HTTP', r.status)
except Exception as e:
    print('UI not reachable:', e)