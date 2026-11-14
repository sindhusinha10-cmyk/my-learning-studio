# -*- coding: utf-8 -*-
with open("subjects/polity/blueprint-studio.html", "r", encoding="utf-8") as f:
    html = f.read()

checks = [
    '"SUB-1.1": {',
    'title: "1.1: Mansabdari System (Dual Rank Zat & Sawar)',
    'subtopics: [',
    'id: "1.1.1",',
    'id: "1.1.10",',
    'Option A: Zat vs Sawar Dual Rank Ladder',
    'Option B (Selected): Zabt Land Revenue',
    'Option C: Central-to-Provincial Imperial Administrative Chain',
    'Option D: Military Obligations, Dagh & Chehra',
    'Option E: Historical Visual Scene Plate',
    'Option F: Comprehensive Institutional Comparative Matrix',
    'data.subtopics && data.subtopics.length > 0',
    'Granular Subtopic Tree &amp; Fact-Coverage Architecture'
]

for c in checks:
    assert c in html, f"Missing: {c}"
print("All structural assertions passed in blueprint-studio.html!")
