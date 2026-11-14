# Full End-to-End HTTP Service Verification Script
# Tests both FastAPI (8095) and Next.js (3000) services
# Invariant: Zero em-dashes and zero en-dashes

import urllib.request
import json
import time
import sys

sys.stdout.reconfigure(encoding='utf-8')

print("=================================================================")
print("STARTING FULL END-TO-END HTTP SERVICE VERIFICATION")
print("=================================================================")

def test_endpoint(url, expected_code=200, check_str=None, is_json=False):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'E2E-Verifier/1.0'})
        with urllib.request.urlopen(req, timeout=30) as res:
            code = res.getcode()
            body = res.read().decode('utf-8', errors='ignore')
            
            if code != expected_code:
                print(f"  [FAIL] {url} -> Returned HTTP {code}, expected {expected_code}")
                return False, f"HTTP {code}"
            
            if check_str and check_str.lower() not in body.lower():
                print(f"  [FAIL] {url} -> Did not find expected string '{check_str}'")
                return False, f"Missing '{check_str}'"
                
            if is_json:
                data = json.loads(body)
                keys = list(data.keys()) if isinstance(data, dict) else len(data)
                print(f"  [PASS] {url} -> HTTP {code} OK (Data: {keys})")
                return True, data
            else:
                print(f"  [PASS] {url} -> HTTP {code} OK ({len(body):,} bytes)")
                return True, body
    except Exception as e:
        print(f"  [FAIL] {url} -> Exception: {e}")
        return False, str(e)

# Phase 1: Test Backend FastAPI (Port 8095)
print("\n--- PHASE 1: BACKEND FASTAPI ENDPOINTS (PORT 8095) ---")
backend_tests = [
    ("http://127.0.0.1:8095/api/pipeline", "phases", True),
    ("http://127.0.0.1:8095/api/free-models", "models", True),
    ("http://127.0.0.1:8095/api/free-models/recommend?operation=search", "recommended_primary", True),
    ("http://127.0.0.1:8095/api/free-models/recommend?operation=reasoning", "recommended_primary", True),
    ("http://127.0.0.1:8095/api/free-models/recommend?operation=math", "recommended_primary", True),
    ("http://127.0.0.1:8095/api/free-models/recommend?operation=code", "recommended_primary", True),
    ("http://127.0.0.1:8095/api/free-models/recommend?operation=verification", "recommended_primary", True),
    ("http://127.0.0.1:8095/api/free-models/matrix", "operations", True),
    ("http://127.0.0.1:8095/api/stats", "chapters", True),
    ("http://127.0.0.1:8095/api/books", "laxmikanth", True),
    ("http://127.0.0.1:8095/api/audit", "100 / 100", True)
]

backend_passed = 0
for url, check, is_j in backend_tests:
    ok, _ = test_endpoint(url, check_str=check, is_json=is_j)
    if ok:
        backend_passed += 1

# Phase 2: Test Frontend Next.js (Port 3000)
print("\n--- PHASE 2: FRONTEND NEXT.JS ROUTES (PORT 3000) ---")
frontend_tests = [
    ("http://localhost:3000/", "THE FORGE"),
    ("http://localhost:3000/subject/polity", "Polity"),
    ("http://localhost:3000/subject/polity/blueprints", "Blueprint"),
    ("http://localhost:3000/subject/polity/blueprints/01b", "01B"),
    ("http://localhost:3000/subject/polity/blueprints/01b/01b.1.1", "Bengal Famine"),
    ("http://localhost:3000/subject/polity/chapters/01b", "Chapter")
]

frontend_passed = 0
for url, check in frontend_tests:
    ok, _ = test_endpoint(url, check_str=check, is_json=False)
    if ok:
        frontend_passed += 1

print("\n=================================================================")
print(f"HTTP ENDPOINT VERIFICATION SUMMARY:")
print(f"  Backend Endpoints (Port 8095):  {backend_passed}/{len(backend_tests)} PASSED")
print(f"  Frontend Routes (Port 3000):     {frontend_passed}/{len(frontend_tests)} PASSED")
total_tests = len(backend_tests) + len(frontend_tests)
total_passed = backend_passed + frontend_passed
print(f"  TOTAL SUCCESS RATE:             {total_passed}/{total_tests} ({round(total_passed/total_tests*100, 1)}%)")
print("=================================================================")

if total_passed == total_tests:
    sys.exit(0)
else:
    sys.exit(1)
