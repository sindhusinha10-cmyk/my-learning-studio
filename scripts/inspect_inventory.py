import json

with open('polity/work/polity_master_blueprint_inventory.json', encoding='utf-8') as f:
    data = json.load(f)

for p in data:
    part_id = p.get('part_id')
    part_title = p.get('part_title')
    chapters = p.get('chapters', [])
    print(f"{part_id}: {part_title} ({len(chapters)} chapters)")
    for c in chapters:
        c_id = c.get('chapter_id')
        c_title = c.get('chapter_title')
        subs = c.get('subtopics', [])
        print(f"   - {c_id}: {c_title} ({len(subs)} subtopics)")

