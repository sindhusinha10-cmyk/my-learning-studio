import urllib.request
import json

BASE = "http://127.0.0.1:8000"

# Test capabilities
r = urllib.request.urlopen(BASE + "/api/v1/step0/capabilities", timeout=5)
caps = json.loads(r.read().decode())
print("Capabilities:")
print(f"  pypdf: {caps['pypdf']}")
print(f"  pdfium: {caps['pdfium']}")
print(f"  pillow: {caps['pillow']}")
print(f"  rapidocr: {caps['rapidocr']}")
print(f"  tesseract: {caps['tesseract']}")
print(f"  python: {caps['python']}")

# Test books
r = urllib.request.urlopen(BASE + "/api/v1/step0/books", timeout=5)
books = json.loads(r.read().decode())
print(f"\nBooks: {len(books)}")
for b in books:
    print(f"  {b['id']}: {b['title']} ({b['subject']})")

# Test job status
job_id = "c6c4af4f788059fbf315eeb447154135636013aeacdd78109680d860a9253402"
r = urllib.request.urlopen(BASE + f"/api/v1/step0/jobs/{job_id}", timeout=5)
job = json.loads(r.read().decode())
print(f"\nJob {job_id[:12]}:")
print(f"  state: {job['state']}")
print(f"  phase: {job['phase']}")

# Test backups
r = urllib.request.urlopen(BASE + "/api/v1/step0/books/MH-SYLLABUS-001/backups", timeout=5)
backups = json.loads(r.read().decode())
print(f"\nBackups: {len(backups)}")
for b in backups:
    print(f"  {b['id'][:12]}: {b['artifact_type']} - sha256: {b['sha256'][:16]}...")