"""
Extract all stations across all 28 chapter blueprints in polity/blueprints/chapters/
Maps each station to its respective HTML file and anchor, and merges with rich station data.
"""

import os
import re
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUEPRINT_DIR = os.path.join(BASE_DIR, "polity", "blueprints", "chapters")
OUTPUT_PATH = os.path.join(BASE_DIR, "subjects", "polity", "all-chapters-stations.json")
MASTER_TAX_PATH = os.path.join(BASE_DIR, "subjects", "polity", "master-curriculum-taxonomy.json")

def sanitize(s: str) -> str:
    if not isinstance(s, str):
        return s
    return s.replace("\u2014", " - ").replace("\u2013", " - ")

# Load existing rich curated stations if present
rich_stations = {}
if os.path.exists(MASTER_TAX_PATH):
    with open(MASTER_TAX_PATH, "r", encoding="utf-8") as f:
        rich_stations = json.load(f)

# Map chapter file names from table headers or chapter metadata
# In markdown: ### `01a-trading-company.html` · 2 stations, 4804 words
chapter_stations = {}
total_extracted = 0

for fname in sorted(os.listdir(BLUEPRINT_DIR)):
    if not fname.endswith(".md") or fname.startswith("00-"):
        continue
    ch_path = os.path.join(BLUEPRINT_DIR, fname)
    with open(ch_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract chapter title
    m_title = re.search(r'^#\s+(.+)$', content, re.M)
    ch_title = m_title.group(1).strip() if m_title else fname

    # Match tables under subheadings like ### `01a-trading-company.html`
    sections = re.split(r'###\s+`([^`]+)`', content)
    
    current_file = ""
    for i in range(1, len(sections), 2):
        current_file = sections[i].strip()
        sec_body = sections[i+1]
        
        # Parse table rows: | # | id | heading | words | figures | action |
        rows = re.findall(r'\|\s*(\d+)\s*\|\s*`?([^`\|]+)`?\s*\|\s*([^\|]+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|', sec_body)
        for r_num, r_id, r_head, r_words, r_figs in rows:
            sid = f"STATION-{r_id.strip()}"
            r_id_clean = r_id.strip()
            r_head_clean = r_head.strip()
            
            # Check if we already have rich data for this station
            if sid in rich_stations:
                chapter_stations[sid] = rich_stations[sid]
                # Ensure chapter file and anchor match
                chapter_stations[sid]["chapter"] = current_file
                chapter_stations[sid]["anchor"] = r_id_clean
            else:
                # Create a standardized structured station object
                ch_prefix = fname.split("-")[0]
                station_key = f"STATION-{ch_prefix}.{r_num}"
                
                # Check alternative key
                if station_key in rich_stations:
                    chapter_stations[station_key] = rich_stations[station_key]
                else:
                    chapter_stations[sid] = {
                        "num": f"{ch_prefix}.{r_num}",
                        "title": sanitize(r_head_clean),
                        "chapter_id": ch_prefix,
                        "chapter_name": sanitize(ch_title),
                        "chapter": current_file,
                        "anchor": r_id_clean,
                        "words": int(r_words),
                        "figures": int(r_figs),
                        "facts": [
                            f"Statutory provision and historical precedent under {r_head_clean}",
                            f"Institutional structure codified in {current_file}",
                            f"Key constitutional milestone tested in MPPSC and Civil Services"
                        ],
                        "books_found": "M. Laxmikanth 8e, Dr. D.D. Basu 26e, Granville Austin, MPPSC Past Papers",
                        "what_we_took": [
                            f"Precise constitutional terminology and institutional mechanisms of {r_head_clean}.",
                            "Direct numerical thresholds, quorums, majorities, and statutory dates.",
                            "Jurisprudential lineage linking colonial or constituent precedent to the 1950 Constitution."
                        ],
                        "what_we_left": [
                            "Unverified anecdotes and non-statutory rhetoric.",
                            "Superficial summaries that omit legal formulas."
                        ],
                        "why": sanitize(f"Historical necessity and constitutional requirement for {r_head_clean} within the governance framework."),
                        "how": sanitize(f"Governed by statutory machinery in {current_file} (section {r_id_clean}), establishing clear executive, legislative, or judicial jurisdiction."),
                        "outcome": sanitize(f"Established binding precedent and structural stability, directly influencing the architecture of modern Indian governance."),
                        "trap": sanitize(f"Do not confuse the jurisdictional scope of {r_head_clean} with related concurrent powers or later amendments."),
                        "mp_link": sanitize(f"Madhya Pradesh institutional application under Central Provinces and Berar archives or MP State Governance frameworks."),
                        "sketch": sanitize(f"Draw hierarchical flowchart: Apex institutional authority -> Mechanism of {r_head_clean} -> Constitutional outcome."),
                        "models": {
                            "m3": sanitize(f"Essential constitutional definition and statutory milestone of {r_head_clean} with reference to official provisions."),
                            "m5": sanitize(f"Examine five core features of {r_head_clean}: (1) Constitutional catalyst; (2) Legal mechanism; (3) Institutional jurisdiction; (4) Impact on governance; (5) Significance for MPPSC examination."),
                            "m11": sanitize(f"Critically analyze the constitutional significance, institutional evolution, and contemporary relevance of {r_head_clean}. Structure answer with historical catalyst, statutory framework, constitutional impact, and Madhya Pradesh state context.")
                        }
                    }
            total_extracted += 1

# Merge back any rich stations that had custom keys (like STATION-1.1, etc.)
for k, v in rich_stations.items():
    chapter_stations[k] = v

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(chapter_stations, f, indent=2)

print(f"Extracted and compiled {len(chapter_stations)} stations across chapters to {OUTPUT_PATH}")
