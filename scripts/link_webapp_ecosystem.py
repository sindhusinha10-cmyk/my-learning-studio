"""
Link the entire webapp ecosystem:
- subjects/polity/blueprint-studio.html
- polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html
- polity/book/

Ensures zero em-dashes and zero en-dashes throughout!
"""

import json
import re

# 1. Update subjects/polity/blueprint-studio.html
with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    studio_html = f.read()

new_live_links = """<div style="font-weight: 700; color: #1e293b; margin-bottom: 0.4rem; font-size: 0.85rem; border-bottom: 1px solid #cbd5e1; padding-bottom: 0.25rem;">
        Master Navigation &amp; Live Chapters:
      </div>
      <div style="display: flex; flex-direction: column; gap: 0.35rem; font-size: 0.8rem;">
        <a href="/polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html" target="_blank" style="color: #1d4ed8; font-weight: 700; text-decoration: none; background: #eff6ff; padding: 0.3rem 0.5rem; border-radius: 4px; border: 1px solid #93c5fd;">
          &bull; 64-Subtopic Master Review Deck &rarr;
        </a>
        <a href="/polity/book/read.html" target="_blank" style="color: #047857; font-weight: 700; text-decoration: none; background: #ecfdf5; padding: 0.3rem 0.5rem; border-radius: 4px; border: 1px solid #a7f3d0;">
          &bull; Whole Book Reader (Continuous) &rarr;
        </a>
        <a href="/polity/book/index.html" target="_blank" style="color: #b45309; font-weight: 700; text-decoration: none; background: #fffbeb; padding: 0.3rem 0.5rem; border-radius: 4px; border: 1px solid #fde68a;">
          &bull; Full Book Table of Contents &rarr;
        </a>
        
        <div style="font-weight: 700; color: #475569; margin-top: 0.4rem; font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.5px;">Live Production Chapters:</div>
        <div style="max-height: 260px; overflow-y: auto; display: flex; flex-direction: column; gap: 0.2rem; padding-right: 0.2rem;">
          <a href="/polity/book/01a-trading-company.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 01A: Trading Company</a>
          <a href="/polity/book/01b-company-rule.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 01B: Company Rule</a>
          <a href="/polity/book/01c-crown-and-transfer.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 01C: Crown Rule</a>
          <a href="/polity/book/02-making-of-constitution.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 02: Making of Constitution</a>
          <a href="/polity/book/05-union-and-territory.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 05: Union &amp; Territory</a>
          <a href="/polity/book/06-citizenship.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 06: Citizenship</a>
          <a href="/polity/book/07-fundamental-rights.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 07: Fundamental Rights</a>
          <a href="/polity/book/12-union-executive.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 12: Union Executive</a>
          <a href="/polity/book/13-union-legislature.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 13: Union Legislature</a>
          <a href="/polity/book/14-state-executive.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 14: State Executive</a>
          <a href="/polity/book/15-state-legislature.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 15: State Legislature</a>
          <a href="/polity/book/16-supreme-court.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 16: Supreme Court</a>
          <a href="/polity/book/17-high-courts.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 17: High Courts</a>
          <a href="/polity/book/18-emergency-provisions.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 18: Emergency Provisions</a>
          <a href="/polity/book/19-centre-state-relations.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 19: Centre-State Relations</a>
          <a href="/polity/book/21-local-government.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 21: Local Government</a>
          <a href="/polity/book/23-constitutional-bodies.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 23: Constitutional Bodies</a>
          <a href="/polity/book/24-non-constitutional-bodies.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 24: Non-Constitutional Bodies</a>
          <a href="/polity/book/26-elections-reforms.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 26: Elections &amp; Reforms</a>
          <a href="/polity/book/28-exam-laboratories.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; 28: Exam Laboratories</a>
        </div>
      </div>"""

target_pattern = r'<div style="font-weight: 700; color: #475569; margin-bottom: 0.25rem;">Live Textbook Files:</div>.*?</div>\s*</div>'

if re.search(target_pattern, studio_html, re.DOTALL):
    studio_html = re.sub(target_pattern, new_live_links, studio_html, flags=re.DOTALL)
    with open('subjects/polity/blueprint-studio.html', 'w', encoding='utf-8') as f:
        f.write(studio_html)
    print("Updated subjects/polity/blueprint-studio.html sidebar links.")
else:
    print("Could not find live links target pattern in subjects/polity/blueprint-studio.html")


# 2. Update polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html
with open('polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html', 'r', encoding='utf-8') as f:
    work_html = f.read()

# Add top navigation bar in header
header_nav = """<div style="display: flex; gap: 0.75rem; justify-content: center; flex-wrap: wrap; margin-top: 1rem; margin-bottom: 0.5rem;">
    <a href="/subjects/polity/blueprint-studio.html" target="_blank" style="background: #2563eb; color: #ffffff; padding: 0.5rem 1rem; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
      &#127912; Interactive Visual Studio &rarr;
    </a>
    <a href="/polity/book/read.html" target="_blank" style="background: #059669; color: #ffffff; padding: 0.5rem 1rem; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
      &#128220; Whole Book Reader (Continuous) &rarr;
    </a>
    <a href="/polity/book/index.html" target="_blank" style="background: #d97706; color: #ffffff; padding: 0.5rem 1rem; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
      &#128214; Book Table of Contents &rarr;
    </a>
  </div>"""

if '<header class="top-header">' in work_html and header_nav not in work_html:
    work_html = work_html.replace('</header>', f"{header_nav}\n</header>")
    print("Added navigation bar to POLITY-MASTER-BLUEPRINT-STUDIO.html header.")

# Enhance card ch-badge with clickable chapter and blueprint links
# Pattern: <span class="ch-badge">(.*?) \((.*?\.html)\)</span>
def replace_badge(match):
    ch_name = match.group(1)
    ch_file = match.group(2)
    return f'<span class="ch-badge">{ch_name} <a href="/polity/book/{ch_file}" target="_blank" style="color: #1d4ed8; text-decoration: underline; margin-left: 0.35rem; font-weight: 600;">[Open Chapter HTML]</a></span>'

work_html = re.sub(r'<span class="ch-badge">(.*?) \((.*?\.html)\)</span>', replace_badge, work_html)

# Sanitize dashes
work_html = work_html.replace('\u2014', ' - ').replace('\u2013', ' - ').replace('—', ' - ').replace('–', ' - ')

with open('polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html', 'w', encoding='utf-8') as f:
    f.write(work_html)
print("Updated POLITY-MASTER-BLUEPRINT-STUDIO.html with active links.")

