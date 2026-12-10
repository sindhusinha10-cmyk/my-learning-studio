import urllib.request
import json

urls = {
    'modern-history': 'http://127.0.0.1:8089/api/step1/state?subject=modern-history',
    'polity': 'http://127.0.0.1:8089/api/step1/state?subject=polity',
    'economy': 'http://127.0.0.1:8089/api/step1/state?subject=economy'
}

for name, url in urls.items():
    try:
        r = urllib.request.urlopen(url, timeout=10)
        d = json.loads(r.read().decode())
        print(f"{name}: ok={d.get('ok')}, coverage_pct={d.get('coverage_pct', d.get('coverage_pct'))}%")
    except Exception as e:
        print(f"{name}: ERROR - {e}")