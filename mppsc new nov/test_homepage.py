import urllib.request
import json

try:
    r = urllib.request.urlopen('http://127.0.0.1:8088/', timeout=30)
    html = r.read().decode()
    print('Homepage loaded, length:', len(html))
    print('Has React root div:', 'id="root"' in html)
    print('Has Vite asset:', '/assets/' in html)
except Exception as e:
    print('Error:', type(e).__name__, str(e)[:200])