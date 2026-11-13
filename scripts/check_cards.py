import json
import re

with open("polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html", "r", encoding="utf-8") as f:
    text = f.read()

sub_cards = re.findall(r'id=["\']sub-(.*?)["\']', text)
print("Number of subtopic cards in work studio:", len(sub_cards))
print("Sample sub cards:", sub_cards[:10])
print("Last 5 sub cards:", sub_cards[-5:])

