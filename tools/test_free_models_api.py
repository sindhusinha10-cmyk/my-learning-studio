import urllib.request
import json

r = urllib.request.urlopen('http://127.0.0.1:8095/api/free-models')
d = json.loads(r.read())
print("Total Free Models found:", d["total_free_models"])
for m in d["models"][:10]:
    print(f"- {m['id']} [{m['provider']}] ({m['context_length']} ctx) -> {m['role']}")
