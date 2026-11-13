import json

with open('polity/work/polity_master_blueprint_inventory.json', encoding='utf-8') as f:
    data = json.load(f)

# Inspect subtopics in PART-5 (Chapters 11, 12, 13, 14, 15)
for p in data:
    if p.get('part_id') == 'PART-5':
        for c in p.get('chapters', []):
            print(f"Chapter {c.get('chapter_id')}: {c.get('chapter_title')}")
            for s in c.get('subtopics', []):
                print(f"   Subtopic: {s.get('id')} - {s.get('title')}")
                print(f"     Articles: {s.get('articles')}")
                print(f"     SVG Recommendation: {s.get('svg_recommendation')}")
                print(f"     Image Recommendation: {s.get('image_recommendation')}")
                print(f"     MPPSC Connection: {s.get('mp_connection')}")

