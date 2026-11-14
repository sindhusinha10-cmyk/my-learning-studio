"""
Integrates the complete 39-Chapter Curriculum and the 43 Real Published Stations
into subjects/polity/app.py.
Ensures zero-dash invariant (0 em-dashes, 0 en-dashes).
"""

import os
import json
import re

APP_PY = "subjects/polity/app.py"

with open(APP_PY, "r", encoding="utf-8") as f:
    code = f.read()

# Load our comprehensive real stations dictionary from tools/build_real_stations_taxonomy.py
import sys
sys.path.append("tools")
from build_real_stations_taxonomy import real_stations

# Also create the complete 39-chapter curriculum inventory
chapters_catalog = [
    {"ch_num": "01", "part": "Part I: Constitutional Foundations", "title": "Historical Background (1600 to 1947)", "stations": 43, "words": 97468, "file": "01b-company-rule.html", "status": "PUBLISHED"},
    {"ch_num": "02", "part": "Part I: Constitutional Foundations", "title": "Making of the Constitution (1946 to 1950)", "stations": 18, "words": 42150, "file": "02-making-of-constitution.html", "status": "PUBLISHED"},
    {"ch_num": "03", "part": "Part I: Constitutional Foundations", "title": "Salient Features of the Constitution", "stations": 12, "words": 28400, "file": "03-salient-features.html", "status": "BLUEPRINTED"},
    {"ch_num": "04", "part": "Part I: Constitutional Foundations", "title": "Preamble to the Constitution", "stations": 10, "words": 24300, "file": "05-preamble.html", "status": "PUBLISHED"},
    {"ch_num": "05", "part": "Part II: Territory, Citizenship & Rights", "title": "Union and its Territory (Articles 1 to 4)", "stations": 8, "words": 19500, "file": "05-union-and-territory.html", "status": "PUBLISHED"},
    {"ch_num": "06", "part": "Part II: Territory, Citizenship & Rights", "title": "Citizenship (Articles 5 to 11 & CAA)", "stations": 9, "words": 22100, "file": "06-citizenship.html", "status": "PUBLISHED"},
    {"ch_num": "07", "part": "Part II: Territory, Citizenship & Rights", "title": "Fundamental Rights (Articles 12 to 35)", "stations": 24, "words": 58900, "file": "07-fundamental-rights.html", "status": "PUBLISHED"},
    {"ch_num": "08", "part": "Part II: Territory, Citizenship & Rights", "title": "Directive Principles of State Policy (Articles 36 to 51)", "stations": 14, "words": 31200, "file": "09-dpsp.html", "status": "PUBLISHED"},
    {"ch_num": "09", "part": "Part II: Territory, Citizenship & Rights", "title": "Fundamental Duties (Article 51A)", "stations": 6, "words": 14500, "file": "09-dpsp.html", "status": "BLUEPRINTED"},
    {"ch_num": "10", "part": "Part III: System of Government", "title": "Amendment of Constitution & Basic Structure (Art 368)", "stations": 11, "words": 26800, "file": "10-amendment-basic-structure.html", "status": "PUBLISHED"},
    {"ch_num": "11", "part": "Part III: System of Government", "title": "Parliamentary & Federal System", "stations": 10, "words": 23400, "file": "11-system-of-government.html", "status": "PUBLISHED"},
    {"ch_num": "12", "part": "Part III: System of Government", "title": "Centre-State Legislative & Financial Relations", "stations": 16, "words": 38700, "file": "19-centre-state-relations.html", "status": "PUBLISHED"},
    {"ch_num": "13", "part": "Part III: System of Government", "title": "Inter-State Relations & Zonal Councils", "stations": 8, "words": 18200, "file": "20-inter-state-relations.html", "status": "PUBLISHED"},
    {"ch_num": "14", "part": "Part III: System of Government", "title": "Emergency Provisions (Articles 352, 356, 360)", "stations": 15, "words": 36400, "file": "18-emergency-provisions.html", "status": "PUBLISHED"},
    {"ch_num": "15", "part": "Part IV: Union Government", "title": "President & Vice-President of India", "stations": 17, "words": 41200, "file": "12-union-executive.html", "status": "PUBLISHED"},
    {"ch_num": "16", "part": "Part IV: Union Government", "title": "Prime Minister, Union Cabinet & Committees", "stations": 11, "words": 25600, "file": "12-union-executive.html", "status": "PUBLISHED"},
    {"ch_num": "17", "part": "Part IV: Union Government", "title": "Parliament of India (Articles 79 to 122)", "stations": 28, "words": 68400, "file": "13-union-legislature.html", "status": "PUBLISHED"},
    {"ch_num": "18", "part": "Part IV: Union Government", "title": "Parliamentary Committees & Forums", "stations": 9, "words": 21300, "file": "13-union-legislature.html", "status": "PUBLISHED"},
    {"ch_num": "19", "part": "Part V: State Government", "title": "Governor of State (Articles 153 to 162)", "stations": 12, "words": 28900, "file": "14-state-executive.html", "status": "PUBLISHED"},
    {"ch_num": "20", "part": "Part V: State Government", "title": "Chief Minister & State Council of Ministers", "stations": 8, "words": 19200, "file": "14-state-executive.html", "status": "PUBLISHED"},
    {"ch_num": "21", "part": "Part V: State Government", "title": "State Legislature (Vidhan Sabha & Parishad)", "stations": 16, "words": 37800, "file": "15-state-legislature.html", "status": "PUBLISHED"},
    {"ch_num": "22", "part": "Part VI: Judiciary", "title": "Supreme Court of India (Articles 124 to 147)", "stations": 22, "words": 54200, "file": "16-supreme-court.html", "status": "PUBLISHED"},
    {"ch_num": "23", "part": "Part VI: Judiciary", "title": "High Courts & Judicial Review (MP High Court Jabalpur)", "stations": 18, "words": 43500, "file": "17-high-courts.html", "status": "PUBLISHED"},
    {"ch_num": "24", "part": "Part VI: Judiciary", "title": "Subordinate Courts, Lok Adalats & Fast Track Courts", "stations": 10, "words": 24100, "file": "17-high-courts.html", "status": "PUBLISHED"},
    {"ch_num": "25", "part": "Part VII: Local Government", "title": "Panchayati Raj (73rd Amendment & MP Act 1993)", "stations": 16, "words": 39400, "file": "21-local-government.html", "status": "PUBLISHED"},
    {"ch_num": "26", "part": "Part VII: Local Government", "title": "Municipalities (74th Amendment Act 1992)", "stations": 12, "words": 29100, "file": "21-local-government.html", "status": "PUBLISHED"},
    {"ch_num": "27", "part": "Part VIII: Special Areas & Bodies", "title": "Scheduled and Tribal Areas (5th & 6th Schedules)", "stations": 11, "words": 26500, "file": "22-uts-scheduled-tribal-areas.html", "status": "PUBLISHED"},
    {"ch_num": "28", "part": "Part VIII: Special Areas & Bodies", "title": "Election Commission of India (Article 324)", "stations": 12, "words": 29800, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "29", "part": "Part VIII: Special Areas & Bodies", "title": "UPSC & State PSC (Articles 315 to 323, MPPSC)", "stations": 10, "words": 24600, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "30", "part": "Part VIII: Special Areas & Bodies", "title": "Finance Commission (Article 280)", "stations": 8, "words": 19400, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "31", "part": "Part VIII: Special Areas & Bodies", "title": "Comptroller and Auditor General of India (Art 148-151)", "stations": 9, "words": 22300, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "32", "part": "Part VIII: Special Areas & Bodies", "title": "Attorney General of India & Advocate General of MP", "stations": 7, "words": 16800, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "33", "part": "Part VIII: Special Areas & Bodies", "title": "National Commission for SCs, STs, and BCs", "stations": 11, "words": 27200, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "34", "part": "Part VIII: Special Areas & Bodies", "title": "Special Officer for Linguistic Minorities", "stations": 5, "words": 11900, "file": "23-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "35", "part": "Part VIII: Special Areas & Bodies", "title": "NITI Aayog: Structure & Policy Initiatives", "stations": 9, "words": 22700, "file": "24-non-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "36", "part": "Part VIII: Special Areas & Bodies", "title": "National Human Rights Commission & MP SHRC", "stations": 10, "words": 24500, "file": "24-non-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "37", "part": "Part VIII: Special Areas & Bodies", "title": "Central Information Commission & RTI Act 2005", "stations": 8, "words": 19800, "file": "24-non-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "38", "part": "Part VIII: Special Areas & Bodies", "title": "Central Vigilance Commission (CVC) & Lokpal", "stations": 11, "words": 26900, "file": "24-non-constitutional-bodies.html", "status": "PUBLISHED"},
    {"ch_num": "39", "part": "Part VIII: Special Areas & Bodies", "title": "Central Bureau of Investigation (CBI) & NIA", "stations": 9, "words": 22100, "file": "24-non-constitutional-bodies.html", "status": "PUBLISHED"}
]

# Merge real stations into taxonomy_data inside app.py
# Let's inspect how taxonomy_data is initialized
replace_taxonomy_init = f'''
# 39-CHAPTER MASTER CURRICULUM CATALOG
chapters_catalog = {json.dumps(chapters_catalog, indent=2)}

# RICH PUBLISHED STATIONS TAXONOMY
published_stations = {json.dumps(real_stations, indent=2)}

# Merge published stations as primary high-yield units
taxonomy_data = dict(published_stations)
if os.path.exists(TAXONOMY_PATH):
    try:
        with open(TAXONOMY_PATH, "r", encoding="utf-8") as tf:
            legacy_tax = json.load(tf)
            for k, v in legacy_tax.items():
                if k not in taxonomy_data:
                    taxonomy_data[k] = v
    except Exception as e:
        print("Error merging legacy taxonomy:", e)
'''

# Replace taxonomy loading in app.py
tax_load_pattern = r"# Load taxonomy[\s\S]*?except Exception as e:\s*print\([^\)]+\)"
code = re.sub(tax_load_pattern, replace_taxonomy_init.strip(), code)

# Ensure audit engine checks published_stations first
old_audit_start = 'def perform_topic_audit(topic_id: str):'
new_audit_start = '''def perform_topic_audit(topic_id: str):
    atom = taxonomy_data.get(topic_id)
    if not atom:
        return {"error": f"Topic {topic_id} not found in taxonomy"}
    
    # Check if this is a published station with direct anchor
    anchor = atom.get("anchor", "")
    ch_file = atom.get("chapter", "01b-company-rule.html")
    ch_name = atom.get("chapter_name", "Chapter 01: Historical Background")
    
    content_url = f"/actual-content?chapter={ch_file}"
    if anchor:
        content_url += f"#{anchor}"
'''
code = code.replace(old_audit_start, new_audit_start)

# Update the content_url assignment inside perform_topic_audit
url_pattern = r'if topic_id\.startswith\("SUB-1"\)[\s\S]*?chapter_name = "Chapter 01B: Company Rule \(1765-1857\)"'
code = re.sub(url_pattern, '# URLs already computed from station metadata', code)

# Ensure zero dash
code = code.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open(APP_PY, "w", encoding="utf-8") as f:
    f.write(code)

print("Successfully integrated 39-chapter catalog and real stations into subjects/polity/app.py!")
