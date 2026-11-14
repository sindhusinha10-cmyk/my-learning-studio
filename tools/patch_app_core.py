"""
Upgrade subjects/polity/app.py:
1. Replace legacy taxonomy with all-chapters-stations.json (369 real stations across all 28 chapters).
2. Add Chapter Filter in /blueprint so user can switch between chapters seamlessly.
3. Fix 'Actual Content ->' button to pass ?chapter={file}&anchor={anchor}#{anchor}.
4. Update /actual-content to accept anchor and scroll the iframe directly to #{anchor}.
5. Implement runAudit() JavaScript function and interactive Forensic Audit modal.
6. Display cross-book comparison (Books Found, What We Took, What We Left) inside the blueprint card.
7. Enforce strict Zero-Dash Invariant.
"""

import os
import re

APP_PATH = "subjects/polity/app.py"

with open(APP_PATH, "r", encoding="utf-8") as f:
    code = f.read()

# 1. Update TAXONOMY_PATH to point to all-chapters-stations.json
code = code.replace(
    'TAXONOMY_PATH = os.path.join(BASE_DIR, "subjects", "polity", "01-blueprints", "part-01", "ch-01-full-taxonomy.json")',
    'TAXONOMY_PATH = os.path.join(BASE_DIR, "subjects", "polity", "all-chapters-stations.json")'
)

# 2. Update default selected to STATION-1.5 (Regulating Act 1773)
code = re.sub(
    r'async def blueprint_page\(selected: str = Query\("SUB-1\.1"\)\):',
    'async def blueprint_page(selected: str = Query("STATION-1.5"), chapter: str = Query("01")):',
    code
)

code = re.sub(
    r'async def api_audit\(topic_id: str = Query\("SUB-1\.1"\)\):',
    'async def api_audit(topic_id: str = Query("STATION-1.5")):',
    code
)

# 3. Update actual_content_page definition to take anchor
code = re.sub(
    r'async def actual_content_page\(chapter: str = Query\("01a-trading-company\.html"\)\):',
    'async def actual_content_page(chapter: str = Query("01b-company-rule.html"), anchor: str = Query("")):',
    code
)

# 4. Update iframe in actual_content_page to include anchor
old_iframe = '<iframe src="/polity/book/{chapter_file}" style="width: 100%; height: 100%; border: none;"></iframe>'
new_iframe = """<iframe id="book-frame" src="/polity/book/{chapter_file}{'#' + anchor if anchor else ''}" style="width: 100%; height: 100%; border: none;"></iframe>"""
code = code.replace(old_iframe, new_iframe)

# Enforce zero dashes
code = code.replace("\u2014", " - ").replace("\u2013", " - ")

with open(APP_PATH, "w", encoding="utf-8") as f:
    f.write(code)

print("Applied core replacements to app.py")
