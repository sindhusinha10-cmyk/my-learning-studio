import os
import textwrap

from tools.expand_flow_prompts_to_40loc import scenes_data

def format_scene(s, idx):
    sid = s["id"]
    title = s["title"]
    subject = s["subject"]
    
    wrapped_lines = []
    for line in s["lines"]:
        if len(line) > 80:
            sub = textwrap.wrap(line, width=80)
            wrapped_lines.extend(sub)
        else:
            wrapped_lines.append(line)
            
    body = "\n".join(wrapped_lines)
    loc = len(wrapped_lines)
    
    em = body.count('\u2014')
    en = body.count('\u2013')
    assert em == 0 and en == 0, f"Dash violation in {sid}"
    assert 30 <= loc <= 100, f"LOC out of range in {sid}: {loc}"
    
    md = f"""### SCENE {sid}: {title}
- **Lines of Specification**: {loc} lines (Standard: 30 to 100 LOC)
- **Subject**: {subject}
- **Aspect Ratio**: 16:9 (Nano Banana 2.1)
- **Detailed Omni Flow Prompt**:
```text
{body}
```
"""
    return md, wrapped_lines

def main():
    print("Formatting and verifying all 21 master scenes...")
    out_sections = []
    
    for idx, s in enumerate(scenes_data, 1):
        md, lines = format_scene(s, idx)
        out_sections.append((s, md, lines))
        print(f"[{idx:02d}/21] {s['id']}: {s['title']} -> {len(lines)} lines [PASS]")
        
    # Write to scratch/flow_ai_21_master_prompts_expanded.md
    scratch_file = "scratch/flow_ai_21_master_prompts_expanded.md"
    with open(scratch_file, "w", encoding="utf-8") as f:
        f.write("# Master Omni Flow Prompts: 21 Scenes Batch for Nano Banana 2.1 (30-100 LOC)\n\n")
        f.write("**System**: Flow AI / Nano Banana 2.1  \n")
        f.write("**Aspect Ratio**: 16:9 Landscape  \n")
        f.write("**Universal Constraints**: Zero typography, zero words, zero letters, zero signatures inside the image canvas. Historical realism. Museum-grade chiaroscuro. Strictly zero em-dashes and zero en-dashes.\n\n")
        f.write("---\n\n")
        for s, md, lines in out_sections:
            f.write(md + "\n---\n\n")
            
    print(f"Written verified deliverable to {scratch_file}")

if __name__ == "__main__":
    main()

