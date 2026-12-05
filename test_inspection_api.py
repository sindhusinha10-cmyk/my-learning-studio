import urllib.request
import json

BASE = "http://127.0.0.1:8000"

# Start inspection job
data = json.dumps({}).encode()

req = urllib.request.Request(
    f"{BASE}/api/v1/step0/books/MH-SYLLABUS-001/inspections",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)
try:
    r = urllib.request.urlopen(req, timeout=10)
    print(f"Success: {r.read().decode()}")
except urllib.error.HTTPError as e:
    body = e.read().decode() if hasattr(e, 'read') else "No body"
    print(f"HTTP Error {e.code}: {body}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
