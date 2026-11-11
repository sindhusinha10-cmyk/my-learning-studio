import glob
import re
import os

svg_files = sorted(glob.glob("economy/assets/generated/infographics/narratives/*.svg"))

for filepath in svg_files:
    filename = os.path.basename(filepath)
    base_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract human readable title from filename
    title_text = base_id.replace("INFOG-", "").replace("-", " ").title()
    desc_text = f"Educational infographic flowchart depicting {title_text} for MPPSC Economics."

    # Ensure role="img" in <svg> tag
    if 'role="img"' not in content:
        content = re.sub(r'<svg([^>]*)>', r'<svg\1 role="img" aria-labelledby="' + base_id + '-title ' + base_id + '-desc">', content, count=1)
    else:
        if 'aria-labelledby' not in content:
            content = re.sub(r'<svg([^>]*)role="img"([^>]*)>', r'<svg\1role="img" aria-labelledby="' + base_id + '-title ' + base_id + '-desc"\2>', content, count=1)

    # Insert <title> and <desc> right after <svg ...> if not present
    if "<title" not in content.lower():
        title_block = f'\n  <title id="{base_id}-title">{title_text}</title>\n  <desc id="{base_id}-desc">{desc_text}</desc>'
        content = re.sub(r'(<svg[^>]*>)', r'\1' + title_block, content, count=1)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Patched accessibility for: {filename}")

print("All 16 SVGs patched successfully.")

