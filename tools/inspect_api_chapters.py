import urllib.request
import json

res = urllib.request.urlopen("http://127.0.0.1:8095/api/blueprints")
data = json.loads(res.read().decode("utf-8"))
chs = data.get("chapters", [])
print(f"Total chapters in API: {len(chs)}")
for c in chs[:25]:
    cid = c.get("id")
    title = c.get("title", "")
    t_cnt = c.get("topicsCount", 0)
    s_cnt = c.get("subtopicsCount", 0)
    phase = c.get("phase", "")
    status = c.get("status", "")
    print(f"Ch {cid}: {title} | Topics: {t_cnt} | Subtopics: {s_cnt} | Phase: {phase} | Status: {status}")
