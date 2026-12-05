import urllib.request
import json
import time

BASE = "http://127.0.0.1:8000"

# Start conversion job
data = json.dumps({
    "book_id": "MH-SYLLABUS-001",
    "engine": "auto",
    "language": "eng",
    "workers": 2
}).encode()

req = urllib.request.Request(
    f"{BASE}/api/v1/step0/books/MH-SYLLABUS-001/conversions",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)
r = urllib.request.urlopen(req, timeout=10)
result = json.loads(r.read().decode())
print(f"Conversion started: job_id={result['job_id']}")

job_id = result["job_id"]

# Poll for completion
for i in range(60):
    r = urllib.request.urlopen(f"{BASE}/api/v1/step0/jobs/{job_id}", timeout=5)
    job = json.loads(r.read().decode())
    status = job.get("state", "unknown")
    phase = job.get("phase", "unknown")
    print(f"  [{i}s] status={status}, phase={phase}")
    
    if status in ("COMPLETED", "ERROR", "INTERRUPTED"):
        break
    time.sleep(2)

# Get artifacts
r = urllib.request.urlopen(f"{BASE}/api/v1/step0/books/MH-SYLLABUS-001/backups", timeout=5)
backups = json.loads(r.read().decode())
print(f"\nBackups: {len(backups)}")
for b in backups:
    print(f"  {b['id']}: {backup['artifact_type']} - {backup['sha256'][:16]}...")
