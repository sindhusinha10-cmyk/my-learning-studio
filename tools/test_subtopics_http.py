import urllib.request

urls = [
    'http://localhost:3000/subject/polity/blueprints/01B/01B.1',
    'http://localhost:3000/subject/polity/blueprints/02/02.1',
    'http://localhost:3000/subject/polity/blueprints/07/07.1',
    'http://localhost:3000/subject/polity/blueprints/16/16.1',
    'http://localhost:3000/subject/polity/blueprints/21/21.1',
    'http://localhost:3000/subject/polity/blueprints/23/23.1',
]

print("Testing dynamic subtopic routes...")
for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read().decode('utf-8')
            has_trigger = 'Pillar 1: Trigger' in content or 'Trigger' in content
            has_mppsc = 'Madhya Pradesh' in content or 'MPPSC' in content
            print(f"  [PASS] {url} -> HTTP {resp.status} (Length: {len(content):,} bytes, Trigger: {has_trigger}, MPPSC: {has_mppsc})")
    except Exception as e:
        print(f"  [FAIL] {url} -> {e}")
