# tools/update_catalog_ch01.py
# Cleanly updates subjects/polity/hierarchical_catalog.py with canonical Chapter 01
# Zero-Dash rule enforced: 0 em-dashes, 0 en-dashes.

import os
import sys
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
CATALOG_PATH = os.path.join(BASE_DIR, "subjects", "polity", "hierarchical_catalog.py")

with open(CATALOG_PATH, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Find start of 01A and start of 02
start_01 = -1
start_02 = -1
for i, l in enumerate(lines):
    s = l.strip()
    if (s.startswith('"01":') or s.startswith('"01A":')) and start_01 == -1:
        start_01 = i
    elif s.startswith('"02":'):
        start_02 = i
        break

print(f"Replacing lines {start_01+1} to {start_02} in hierarchical_catalog.py...")

# Load our canonical ch01_data
from tools.ch01_data_def import ch01_data

# Also enrich each subtopic with subatomic_atoms
for topic in ch01_data["topics"]:
    for sub in topic["subtopics"]:
        sub_id = sub["subtopic_id"]
        atom_id = f"ATOM-{sub_id}"
        atom_entry = {
            "atom_id": atom_id,
            "title": sub["title"],
            "why": sub["trigger"],
            "how": sub["mechanism"],
            "outcome": sub["outcome"],
            "trap": sub["exam_trap"],
            "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
            "headings": {
                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                "h2": f"Module : {topic['title']}",
                "h3": "Section : Statutory Framework",
                "h4": f"{sub['title']}"
            },
            "options": sub["options"],
            "model_answers": sub["models"],
            "visual_render": {
                "svg_code": f'<svg viewBox="0 0 1000 600" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg"><rect width="1000" height="600" fill="#f8fafc" rx="8"/><rect x="40" y="40" width="920" height="80" fill="#0f172a" rx="6"/><text x="500" y="88" fill="#ffffff" font-size="20" font-weight="bold" text-anchor="middle">{sub["title"]}</text><rect x="60" y="160" width="260" height="380" fill="#eff6ff" stroke="#bfdbfe" rx="6"/><text x="190" y="200" fill="#1e40af" font-size="16" font-weight="bold" text-anchor="middle">Trigger / Catalyst</text><foreignObject x="80" y="220" width="220" height="300"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:13px;color:#1e3a8a;line-height:1.5;">{sub["trigger"]}</div></foreignObject><rect x="370" y="160" width="260" height="380" fill="#f0fdf4" stroke="#bbf7d0" rx="6"/><text x="500" y="200" fill="#166534" font-size="16" font-weight="bold" text-anchor="middle">Institutional Mechanism</text><foreignObject x="390" y="220" width="220" height="300"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:13px;color:#14532d;line-height:1.5;">{sub["mechanism"]}</div></foreignObject><rect x="680" y="160" width="260" height="380" fill="#fffbeb" stroke="#fde68a" rx="6"/><text x="810" y="200" fill="#92400e" font-size="16" font-weight="bold" text-anchor="middle">Outcome &amp; 1950 Continuity</text><foreignObject x="700" y="220" width="220" height="300"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:13px;color:#78350f;line-height:1.5;">{sub["outcome"]}</div></foreignObject></svg>',
                "accessible_twin": f"Three-panel statutory mechanism flowchart for {sub['title']} displaying Trigger, Institutional Mechanism, and Outcome.",
                "sketch_45s": {
                    "title": "45-Second Exam Hall Ballpoint Sketch",
                    "steps": [
                        f"Step 1: Draw box on left: {sub['trigger'][:60]}...",
                        f"Step 2: Draw middle legal block: {sub['mechanism'][:60]}...",
                        f"Step 3: Draw outcome box on right: {sub['outcome'][:60]}..."
                    ]
                },
                "scene_plate_card": {
                    "title": f"Historical Setting: {sub['title']}",
                    "prompt": sub.get("image_prompt", "Period accurate historical editorial engraving, vintage copperplate style, strictly zero text."),
                    "guide": [
                        "Observe the institutional authority and legal documents.",
                        "Note the period attire and architectural setting.",
                        "Examine the balance of imperial and colonial power."
                    ]
                }
            }
        }
        sub["subatomic_atoms"] = [atom_entry]

# Format canonical dictionary block
dict_entries = []
dict_entries.append('    "01": ' + json.dumps(ch01_data, indent=8) + ',')

replacement_text = "\n".join(dict_entries) + "\n"

# Reconstruct file
new_lines = lines[:start_01] + [replacement_text] + lines[start_02:]

# Also update the bottom enrichment loop in hierarchical_catalog.py so it indexes both atom_id and subtopic_id and legacy STATION IDs
bottom_code = '''
# Legacy aliases
CHAPTERS_CATALOG["01A"] = CHAPTERS_CATALOG.get("01", {})
CHAPTERS_CATALOG["01B"] = CHAPTERS_CATALOG.get("01", {})
CHAPTERS_CATALOG["01C"] = CHAPTERS_CATALOG.get("01", {})

# Indexed dictionaries derived from CHAPTERS_CATALOG
TOPICS_CATALOG = {}
SUBTOPICS_CATALOG = {}
SUBATOMIC_ATOMS_ENRICHED = {}

# Map legacy station IDs to subtopics
STATION_MAP = {
    "STATION-p1-s1": "01.1.1",
    "STATION-p1-s2": "01.1.1",
    "STATION-p1-s3": "01.1.2",
    "STATION-p1-s4": "01.1.3",
    "STATION-p1-s5": "01.2.1",
    "STATION-p1-s6": "01.2.1",
    "STATION-p1-s7": "01.2.2",
    "STATION-p1-s8": "01.2.3",
    "STATION-p1-s9": "01.2.4",
    "STATION-p1-s10": "01.2.5",
    "STATION-p1-s11": "01.2.6",
    "STATION-p1-s12": "01.2.7",
    "STATION-p1-s13": "01.3.1",
    "STATION-p1-s14": "01.3.2",
    "STATION-p1-s15": "01.3.3",
    "STATION-p1-s16": "01.3.4",
    "STATION-p1-s17": "01.3.5",
    "STATION-p1-s18": "01.3.7"
}

for ch_id, ch_data in list(CHAPTERS_CATALOG.items()):
    if ch_id in ["01A", "01B", "01C"]:
        continue
    for topic in ch_data.get('topics', []):
        t_id = topic.get('topic_id', '')
        topic_copy = dict(topic)
        topic_copy['id'] = t_id
        topic_copy['chapter_id'] = ch_id
        topic_copy['chapter_title'] = ch_data.get('title', '')
        TOPICS_CATALOG[t_id] = topic_copy
        for sub in topic.get('subtopics', []):
            s_id = sub.get('subtopic_id', '')
            sub_copy = dict(sub)
            sub_copy['id'] = s_id
            sub_copy['chapter_id'] = ch_id
            sub_copy['topic_id'] = t_id
            SUBTOPICS_CATALOG[s_id] = sub_copy
            for atom in sub.get('subatomic_atoms', []):
                a_id = atom.get('atom_id', '')
                if a_id:
                    atom_copy = dict(atom)
                    atom_copy['id'] = a_id
                    atom_copy['chapter_id'] = ch_id
                    atom_copy['topic_id'] = t_id
                    atom_copy['subtopic_id'] = s_id
                    SUBATOMIC_ATOMS_ENRICHED[a_id] = atom_copy
                    SUBATOMIC_ATOMS_ENRICHED[s_id] = atom_copy
                    # Also map legacy station keys
                    for st_k, st_target in STATION_MAP.items():
                        if st_target == s_id:
                            SUBATOMIC_ATOMS_ENRICHED[st_k] = atom_copy
'''

full_content = "".join(new_lines)
# Replace bottom loop if present
if '# Indexed dictionaries derived from CHAPTERS_CATALOG' in full_content:
    full_content = full_content.split('# Indexed dictionaries derived from CHAPTERS_CATALOG')[0] + bottom_code

with open(CATALOG_PATH, "w", encoding="utf-8") as f:
    f.write(full_content)

print(f"hierarchical_catalog.py successfully written! ({len(full_content)} bytes)")
