import urllib.request
import json
import sys

routes = [
    '/api/polity/stats',
    '/api/polity/pipeline',
    '/api/polity/free-models',
    '/api/polity/search?q=Assam',
    '/polity-book/read.html'
]

print("TESTING NEXT.JS REVERSE PROXY TO FASTAPI (PORT 3000 -> 8095)...")
success = True
for r in routes:
    url = f"http://localhost:3000{r}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as res:
            status = res.getcode()
            content_type = res.headers.get('Content-Type', '')
            data_preview = res.read(100).decode('utf-8', errors='ignore')
            print(f"  [PASS] {url} -> HTTP {status} ({content_type})")
    except Exception as e:
        print(f"  [FAIL] {url} -> {e}")
        success = False

if success:
    print("ALL REVERSE PROXY ROUTES TO FASTAPI CONFIRMED WORKING!")
    sys.exit(0)
else:
    sys.exit(1)
