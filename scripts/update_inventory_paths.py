import json
import os

inv_path = 'polity/work/polity_master_blueprint_inventory.json'
with open(inv_path, 'r', encoding='utf-8') as f:
    inv = json.load(f)

base_dir = 'subjects/polity/01-blueprints/canonical'

for part in inv:
    pid = part['part_id']
    pnum = pid.split('-')[-1]
    pslug = f"part-{int(pnum):02d}"
    part_dir = f"{base_dir}/{pslug}"
    part['part_blueprint_path'] = f"{part_dir}/00-part-master-blueprint.md"

    for ch in part.get('chapters', []):
        cid = ch.get('chapter_id')
        cslug = f"ch-{cid.lower()}"
        ch_dir = f"{part_dir}/{cslug}"
        ch['chapter_blueprint_path'] = f"{ch_dir}/00-chapter-master-blueprint.md"
        ch['topic_blueprint_path'] = f"{ch_dir}/00-topic-overview.md"

        for sub in ch.get('subtopics', []):
            sid = sub.get('sub_id')
            sub['subtopic_blueprint_path'] = f"{ch_dir}/subtopics/subtopic-{sid}.md"

with open(inv_path, 'w', encoding='utf-8') as f:
    json.dump(inv, f, indent=2)

print("Updated polity_master_blueprint_inventory.json with compact blueprint paths.")
