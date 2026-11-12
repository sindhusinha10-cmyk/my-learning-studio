import os
import re

def main():
    path = "prompts/omni-flow/MASTER-OMNI-FLOW-ULTRA-DETAILED-IMAGE-PROMPTS-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # The 21 master scenes to deliver to Flow AI
    master_ids = [
        "POL-01", "POL-02", "POL-03", "POL-04",
        "HIS-01", "HIS-02", "HIS-03", "HIS-04", "HIS-05", "HIS-06", "HIS-07", "HIS-08",
        "ECO-01", "ECO-02",
        "ENG-01", "ENG-02",
        "HIS-09", "HIS-10", "HIS-11", "HIS-12", "HIS-13"
    ]

    scenes = re.split(r'\n(?=### SCENE )', content)
    found_scenes = {}
    for s in scenes:
        m = re.search(r'### SCENE ([A-Z0-9\-]+): (.+)', s)
        if m:
            sid = m.group(1)
            title = m.group(2).strip()
            found_scenes[sid] = (title, s)

    print(f"Total scenes found in file: {len(found_scenes)}")
    print(f"Target 21 scenes to format:")
    
    extracted = []
    for idx, sid in enumerate(master_ids, 1):
        if sid in found_scenes:
            title, full_text = found_scenes[sid]
            # extract code block
            code_m = re.search(r'```(?:\w+)?\n(.*?)\n```', full_text, re.DOTALL)
            prompt_body = code_m.group(1).strip() if code_m else full_text
            lines = prompt_body.split('\n')
            extracted.append({
                "index": idx,
                "id": sid,
                "title": title,
                "prompt": prompt_body,
                "loc": len(lines)
            })
            print(f"[{idx}/21] {sid}: {title} ({len(lines)} lines)")
        else:
            print(f"MISSING: {sid}")

    # Check dash rules
    for item in extracted:
        em = item['prompt'].count('\u2014')
        en = item['prompt'].count('\u2013')
        if em > 0 or en > 0:
            print(f"DASH WARNING in {item['id']}: em={em}, en={en}")

    # Write out a clean consolidated deliverable for Flow AI
    out_path = "scratch/flow_ai_21_master_prompts.md"
    os.makedirs("scratch", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as out:
        out.write("# Master Omni Flow Prompts: 21 Scenes Batch for Nano Banana 2.1\n\n")
        out.write("System: Flow AI / Nano Banana 2.1 (Aspect Ratio 16:9)\n")
        out.write("Constraints: Zero internal typography/text. Historical realism. Museum-grade chiaroscuro.\n\n")
        for item in extracted:
            out.write(f"## BATCH ITEM {item['index']:02d}: SCENE {item['id']} - {item['title']}\n")
            out.write(f"**Lines of Prompt**: {item['loc']} LOC\n\n")
            out.write("```text\n")
            out.write(item['prompt'] + "\n")
            out.write("```\n\n---\n\n")
            
    print(f"Saved {len(extracted)} prompts to {out_path}")

if __name__ == "__main__":
    main()

