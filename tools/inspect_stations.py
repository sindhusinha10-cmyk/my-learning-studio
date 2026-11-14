import re

def list_stations(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    matches = re.findall(r'<h2[^>]*id="([^"]+)"[^>]*>([\s\S]*?)</h2>', text)
    print(f"=== {path} ({len(matches)} stations) ===")
    for sid, title in matches:
        clean = re.sub(r'<[^>]+>', '', title).strip()
        print(f"  {sid}: {clean}")

list_stations("polity/book/01a-trading-company.html")
list_stations("polity/book/01b-company-rule.html")
list_stations("polity/book/01c-crown-and-transfer.html")
