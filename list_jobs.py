import urllib.request
import json

r = urllib.request.urlopen('http://127.0.0.1:8000/api/v1/step0/jobs', timeout=5)
jobs = json.loads(r.read().decode())
for j in jobs:
    jid = j['id']
    short = jid[:12] + '...'
    print(f'Job: {short} kind={j["kind"]} state={j["state"]} phase={j["phase"]}')