import urllib.request
import json

url = 'http://127.0.0.1:8089/api/step1/state?subject=modern-history'
r = urllib.request.urlopen(url, timeout=10)
d = json.loads(r.read().decode())
print('keys:', list(d.keys()))
print('ok:', d.get('ok'))
print('coverage_pct:', d.get('coverage_pct', 'NOT_FOUND'))
print('coverage_pct:', d.get('coverage_pct'))
print('full response:', d)