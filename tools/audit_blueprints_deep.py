# tools/audit_blueprints_deep.py
# Deep audit of all blueprints in the repository against:
# 1. Zero-Dash invariant (U+2014, U+2013)
# 2. No question marks in SVG/content fields
# 3. Teacher voice check (absence of forbidden phrases: "deep dive", "step by step", "comprehensive overview", "it appears that", "allegedly", "let us explore", "delve into", "in this section we will")
# 4. Visual Blueprint check (SVG specified, layout, accessible twin)
# 5. Data Blueprint check (HTML tables or comparison matrix)
# 6. Current Affairs Blueprint check (concept-adaptive: present where relevant or explicit "Not needed")
# 7. Model Answers check (3m, 5m, 11m)

import os
import re
import json

FORBIDDEN_PHRASES = [
    "deep dive", "step by step", "comprehensive overview",
    "it appears that", "allegedly", "let us explore",
    "delve into", "in this section we will"
]

blueprint_dirs = [
    os.path.join("polity", "blueprints"),
    os.path.join("subjects", "polity", "01-blueprints"),
    os.path.join("economy", "blueprints"),
    os.path.join("english", "blueprints"),
]

all_files = []
for bdir in blueprint_dirs:
    if os.path.exists(bdir):
        for r, ds, fs in os.walk(bdir):
            for f in fs:
                if f.endswith(".md"):
                    all_files.append(os.path.join(r, f))

# Also include root blueprint example if any
if os.path.exists("blueprint example.txt"):
    all_files.append("blueprint example.txt")

results = []

for fpath in all_files:
    try:
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        continue

    file_res = {
        "file": fpath,
        "size": len(content),
        "dashes": {
            "em_dash": content.count("\u2014"),
            "en_dash": content.count("\u2013"),
        },
        "question_marks": content.count("?"),
        "forbidden_phrases": [],
        "has_svg": bool(re.search(r"svg|flowchart|vector", content, re.I)),
        "has_image": bool(re.search(r"image|scene plate|illustration|visual", content, re.I)),
        "has_table": bool(re.search(r"table|matrix|comparison", content, re.I)),
        "has_ca": bool(re.search(r"current affair|amendment|case law|recent", content, re.I)),
        "has_models": bool(re.search(r"3-marker|5-marker|11-marker|model answer", content, re.I)),
        "is_adaptive": bool(re.search(r"not needed|if-evidence-supports|concept-adaptive", content, re.I)),
    }

    for phrase in FORBIDDEN_PHRASES:
        if phrase in content.lower():
            file_res["forbidden_phrases"].append(phrase)

    results.append(file_res)

# Print Summary
total_audited = len(results)
clean_dashes = sum(1 for r in results if r["dashes"]["em_dash"] == 0 and r["dashes"]["en_dash"] == 0)
teacher_voice_clean = sum(1 for r in results if len(r["forbidden_phrases"]) == 0)
with_svg = sum(1 for r in results if r["has_svg"])
with_table = sum(1 for r in results if r["has_table"])
with_models = sum(1 for r in results if r["has_models"])

print(f"TOTAL BLUEPRINTS AUDITED: {total_audited}")
print(f"ZERO-DASH COMPLIANT: {clean_dashes}/{total_audited}")
print(f"TEACHER VOICE COMPLIANT: {teacher_voice_clean}/{total_audited}")
print(f"WITH SVG/VISUAL BLUEPRINT: {with_svg}/{total_audited}")
print(f"WITH DATA/TABLE BLUEPRINT: {with_table}/{total_audited}")
print(f"WITH EXAM MODEL ANSWERS: {with_models}/{total_audited}")

# List files with violations
dash_violations = [r for r in results if r["dashes"]["em_dash"] > 0 or r["dashes"]["en_dash"] > 0]
if dash_violations:
    print(f"\nDASH VIOLATIONS IN {len(dash_violations)} FILES:")
    for v in dash_violations[:10]:
        print(f"  {v['file']}: {v['dashes']['em_dash']} em-dashes, {v['dashes']['en_dash']} en-dashes")

voice_violations = [r for r in results if len(r["forbidden_phrases"]) > 0]
if voice_violations:
    print(f"\nTEACHER VOICE FORBIDDEN PHRASES IN {len(voice_violations)} FILES:")
    for v in voice_violations[:10]:
        print(f"  {v['file']}: {v['forbidden_phrases']}")

with open("tools/audit_blueprints_results.json", "w", encoding="utf-8") as out:
    json.dump(results, out, indent=2)

print("\nFull results saved to tools/audit_blueprints_results.json")
