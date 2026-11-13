with open("subjects/polity/blueprint-studio.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
matches = re.findall(r'data-key=["\'](.*?)["\']', text)
print("subjects/polity/blueprint-studio.html data-key count:", len(matches))
print("Sample data-keys:", matches[:10])

matches_atom = re.findall(r'atomData\s*=\s*\{(.*?)\};', text, re.DOTALL)
print("Has atomData?", len(matches_atom))

