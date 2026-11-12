import os
import re
import sys
sys.path.insert(0, '.')
from tools.generate_expanded_flow_prompts import format_scene, scenes_data

def main():
    path = "prompts/omni-flow/MASTER-OMNI-FLOW-ULTRA-DETAILED-IMAGE-PROMPTS-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    for idx, s in enumerate(scenes_data, 1):
        sid = s["id"]
        wrapped_lines = []
        import textwrap
        for line in s["lines"]:
            if len(line) > 80:
                wrapped_lines.extend(textwrap.wrap(line, width=80))
            else:
                wrapped_lines.append(line)
        wrapped_body = "\n".join(wrapped_lines)
        loc = len(wrapped_lines)

        # Match from "### SCENE <sid>:" to the next "```\n"
        pattern = rf'### SCENE {sid}:[^\n]*\n.*?\n```(?:\w+)?\n.*?\n```'
        replacement = f"""### SCENE {sid}: {s['title']}
- **Lines of Specification**: {loc} lines (Standard: 30 to 100 LOC)
- **Subject**: {s['subject']}
- **Aspect Ratio**: 16:9 (Nano Banana 2.1)
- **Detailed Omni Flow Prompt**:
```text
{wrapped_body}
```"""
        if re.search(pattern, content, re.DOTALL):
            content = re.sub(pattern, replacement, content, count=1, flags=re.DOTALL)
            print(f"[{idx:02d}/21] Successfully replaced {sid} ({loc} lines)")
        else:
            print(f"Failed to match pattern for {sid}")

    # Verify zero dashes
    em = content.count('\u2014')
    en = content.count('\u2013')
    print(f"Final file dash check: em={em}, en={en}")
    assert em == 0 and en == 0, "Dash rule violated in output!"

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    total_lines = len(content.split('\n'))
    print(f"Successfully updated {path} with {total_lines} lines!")

if __name__ == "__main__":
    main()
