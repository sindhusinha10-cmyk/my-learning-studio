#!/usr/bin/env python3
"""
Automated Visual Twin & Figcaption Anti-Nesting Transformer.
Scans HTML chapters across volumes:
1. Fixes nested <figcaption> tags inside <svg> by hoisting them outside </svg>.
2. Injects off-screen text twins (<div class="sr-only visual-twin">) for all SVGs.
3. Strictly respects the Zero-Dash Invariant (0 em-dashes, 0 en-dashes).
"""
import glob
import os
import re
import xml.etree.ElementTree as ET

def clean_dashes(text):
    return text.replace("\u2014", "-").replace("\u2013", "-")

def process_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    original_content = content
    modified = False

    # 1. Hoist nested <figcaption> out of <svg>
    # Pattern: <svg ...>(...)<figcaption>(.*?)</figcaption>(...)</svg>
    def fix_nested_figcaption(match):
        svg_code = match.group(0)
        fig_match = re.search(r"<figcaption>([\s\S]*?)</figcaption>", svg_code, re.I)
        if not fig_match:
            return svg_code
        caption_text = fig_match.group(1).strip()
        # Remove figcaption from inside svg
        cleaned_svg = re.sub(r"\s*<figcaption>[\s\S]*?</figcaption>\s*", "\n", svg_code, flags=re.I)
        # Note: we will return cleaned_svg followed by <figcaption>
        return f"{cleaned_svg}\n    <figcaption>{caption_text}</figcaption>"

    # Only apply if nested figcaption exists
    if re.search(r"<svg[\s\S]*?<figcaption[\s\S]*?</svg>", content, re.I):
        content = re.sub(r"<svg[\s\S]*?</svg>", fix_nested_figcaption, content, flags=re.I)
        modified = True

    # 2. Check if visual twins are missing
    twins = re.findall(r'class="[^"]*(?:sr-only|visual-twin)[^"]*"', content)
    svg_matches = list(re.finditer(r"(<svg[\s\S]*?</svg>)", content, re.IGNORECASE))

    if svg_matches and len(twins) == 0:
        # We need to add visual twins for SVGs
        # Process from back to front so indices don't shift
        for match in reversed(svg_matches):
            svg_text = match.group(1)
            end_pos = match.end()

            # Extract title and desc if present
            title_m = re.search(r"<title[^>]*>([\s\S]*?)</title>", svg_text, re.I)
            desc_m = re.search(r"<desc[^>]*>([\s\S]*?)</desc>", svg_text, re.I)
            
            title = title_m.group(1).strip() if title_m else ""
            desc = desc_m.group(1).strip() if desc_m else ""

            # Extract textual nodes
            text_nodes = re.findall(r"<text[^>]*>([\s\S]*?)</text>", svg_text, re.I)
            cleaned_texts = []
            for t in text_nodes:
                # strip nested tags
                ct = re.sub(r"<[^>]+>", "", t).strip()
                if ct and ct not in cleaned_texts and len(ct) > 1:
                    cleaned_texts.append(ct)

            # Determine title if empty
            if not title:
                # Try finding adjacent figcaption
                following_chunk = content[end_pos:end_pos+300]
                cap_m = re.search(r"<figcaption>([\s\S]*?)</figcaption>", following_chunk, re.I)
                if cap_m:
                    title = re.sub(r"<[^>]+>", "", cap_m.group(1)).strip()
                elif cleaned_texts:
                    title = cleaned_texts[0]
                else:
                    title = "Diagrammatic Representation"

            title = clean_dashes(title)
            desc = clean_dashes(desc)

            twin_elements = []
            twin_elements.append(f'  <p><strong>Visual Twin - {title}</strong></p>')
            if desc:
                twin_elements.append(f'  <p>{desc}</p>')
            if cleaned_texts:
                # Group text nodes into a structured summary
                summary_items = [clean_dashes(t) for t in cleaned_texts if t != title]
                if summary_items:
                    twin_elements.append('  <ul>')
                    for item in summary_items[:12]: # limit to top 12 key elements
                        twin_elements.append(f'    <li>{item}</li>')
                    twin_elements.append('  </ul>')

            twin_html = '\n<div class="sr-only visual-twin" aria-hidden="true">\n' + '\n'.join(twin_elements) + '\n</div>\n'

            # Look ahead to see if there is a closing </figure> or </div> right after
            following_code = content[end_pos:end_pos+150]
            if "</figure>" in following_code:
                fig_close = content.find("</figure>", end_pos)
                insert_pos = fig_close + len("</figure>")
            elif "</div>" in following_code:
                div_close = content.find("</div>", end_pos)
                insert_pos = div_close + len("</div>")
            else:
                insert_pos = end_pos

            content = content[:insert_pos] + twin_html + content[insert_pos:]
            modified = True

    if modified and content != original_content:
        # Guarantee zero-dash
        content = clean_dashes(content)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    return False

if __name__ == "__main__":
    import sys
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "history/book/src"
    files = sorted(glob.glob(os.path.join(target_dir, "*.html")))
    updated = 0
    for f in files:
        if process_file(f):
            print(f"Updated: {f}")
            updated += 1
    print(f"Done. Processed {len(files)} files, updated {updated}.")

