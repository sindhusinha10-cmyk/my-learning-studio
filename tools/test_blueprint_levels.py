# tools/test_blueprint_levels.py
import urllib.request
import sys

BASE_URL = "http://127.0.0.1:8095"

endpoints = [
    ("/blueprint?chapter=01&level=chapter", "TIER 1 CHAPTER BLUEPRINT"),
    ("/blueprint?chapter=01&level=topic&selected=01.1", "TIER 2 TOPIC BLUEPRINT"),
    ("/blueprint?chapter=01&level=subtopic&selected=01.1.1", "TIER 3 SUBTOPIC BLUEPRINT"),
    ("/blueprint?chapter=01&level=subtopic&selected=01.1.1", "3-Way Pedagogical Representation Options"),
    ("/blueprint?chapter=01&level=atom&selected=01.1.1&option=A", "Substantive Pedagogical Derivation"),
    ("/blueprint?chapter=01&level=atom&selected=01.1.1&option=A", "45-Second Exam Hall Ballpoint Sketch"),
    ("/blueprint?chapter=01&level=atom&selected=01.1.1&option=A", "MPPSC Examination Model Answers"),
    ("/blueprint?chapter=01&level=atom&selected=01.2.1", "Subtopic 2.1: The Regulating Act of 1773"),
    ("/blueprint?chapter=01&level=atom&selected=01.3.7", "Subtopic 3.7: Government of India Act 1935"),
]

all_passed = True
for ep, expected in endpoints:
    url = BASE_URL + ep
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "TestClient"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            status = resp.status
            body = resp.read().decode("utf-8")
            if status == 200 and expected in body:
                print(f"[PASS] {ep} -> Found '{expected}'")
            else:
                print(f"[FAIL] {ep} -> Status {status}, expected '{expected}' not found!")
                all_passed = False
    except Exception as e:
        print(f"[ERROR] {ep} -> {e}")
        all_passed = False

if all_passed:
    print("\nALL 4 BLUEPRINT LEVELS VERIFIED SUCCESSFULLY!")
    sys.exit(0)
else:
    print("\nSOME TESTS FAILED!")
    sys.exit(1)
