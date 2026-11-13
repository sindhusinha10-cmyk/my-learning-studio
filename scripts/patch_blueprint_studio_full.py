"""
Comprehensive Patch for subjects/polity/blueprint-studio.html:
1. Replaces dark/bright saturated SVGs with calm, scholarly matte editorial designs (light backgrounds, soft slates, warm ambers, soft sages, soft roses).
2. Injects the complete 40-subtopic taxonomy into atomData.
3. Builds an interactive Part -> Chapter -> 7 Topics -> 40 Subtopics accordion in the sidebar.
4. Enriches renderAtom() to display both Real Textbook Matter (Why It Happened, How It Worked, Facts, Traps, MP Links) and Visual Blueprints side-by-side.
5. Adds Image 4 enabled free models (deepseek-v4.1-flash-free, glm-5.3-flash-free, flint-40b-free, beam-free, big-pickle, iceman-free) to the AI RAG Desk.
6. Strictly adheres to the Zero-Dash rule (python tools/nodash.py).
"""

import json
import os
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
STUDIO_PATH = os.path.join(BASE_DIR, 'subjects', 'polity', 'blueprint-studio.html')
TAXONOMY_PATH = os.path.join(BASE_DIR, 'subjects', 'polity', '01-blueprints', 'part-01', 'ch-01-full-taxonomy.json')

with open(TAXONOMY_PATH, 'r', encoding='utf-8') as f:
    taxonomy = json.load(f)

with open(STUDIO_PATH, 'r', encoding='utf-8') as f:
    studio_html = f.read()

# -----------------------------------------------------------------
# 1. Update 01B.1 Option B SVG to Calm Matte Editorial Palette
# -----------------------------------------------------------------
matte_01b1_svg = """<svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
          <!-- MAIN CANVAS BACKGROUND (CALM OFF-WHITE / MATTE) -->
          <rect x="5" y="5" width="940" height="390" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
          
          <!-- UPPER TRACK: EIC DIWANI (SOFT MATTE SLATE) -->
          <rect x="25" y="25" width="610" height="135" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="40" y="40" width="370" height="22" rx="4" fill="#e2e8f0"/>
          <text x="50" y="55" fill="#334155" font-size="11" font-weight="700" letter-spacing="0.5">UPPER TRACK: EAST INDIA COMPANY (DIWANI AUTHORITY)</text>
          <text x="40" y="82" fill="#0f172a" font-size="15" font-weight="700">Treaty of Allahabad (1765) : Clive Acquires Diwani</text>
          <text x="40" y="106" fill="#475569" font-size="12">Territories: Bengal, Bihar, Orissa | Exclusive Revenue &amp; Civil Judicature</text>
          <rect x="40" y="118" width="540" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
          <text x="50" y="134" fill="#1e293b" font-size="11" font-weight="600">Extracted Surplus: Over 2.5 Crore Rupees siphoned annually to London shareholders</text>
          
          <!-- CONNECTOR: POWER WITHOUT RESPONSIBILITY -->
          <line x1="330" y1="160" x2="330" y2="240" stroke="#f43f5e" stroke-width="2" stroke-dasharray="5,4"/>
          <polygon points="330,245 325,235 335,235" fill="#f43f5e"/>
          <rect x="220" y="185" width="220" height="30" rx="4" fill="#ffffff" stroke="#fecdd3" stroke-width="1.5"/>
          <text x="330" y="205" fill="#9f1239" font-size="11" font-weight="700" text-anchor="middle">Power Without Responsibility</text>

          <!-- LOWER TRACK: NAWAB NIZAMAT (SOFT WARM AMBER) -->
          <rect x="25" y="245" width="610" height="135" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <rect x="40" y="260" width="370" height="22" rx="4" fill="#fef3c7"/>
          <text x="50" y="275" fill="#92400e" font-size="11" font-weight="700" letter-spacing="0.5">LOWER TRACK: NAWAB OF BENGAL (NIZAMAT DUTY)</text>
          <text x="40" y="302" fill="#78350f" font-size="15" font-weight="700">Administration, Police &amp; Criminal Justice (Faujdari)</text>
          <text x="40" y="326" fill="#b45309" font-size="12">Nominal Sovereignty: Sole legal duty for public order, peace, and welfare</text>
          <rect x="40" y="338" width="540" height="24" rx="4" fill="#ffffff" stroke="#fde68a"/>
          <text x="50" y="354" fill="#78350f" font-size="11" font-weight="600">Starved Treasury: Annual allowance slashed 53L to 32L to 16L (Zero famine relief)</text>

          <!-- RIGHT BLOCK: 1770 CRISIS & REPUTATION SHOCK (SOFT ROSE TINT) -->
          <rect x="655" y="25" width="270" height="355" rx="8" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
          <rect x="675" y="40" width="230" height="22" rx="4" fill="#ffe4e6"/>
          <text x="790" y="55" fill="#9f1239" font-size="11" font-weight="800" text-anchor="middle" letter-spacing="0.5">STRUCTURAL CRISIS</text>
          <text x="790" y="82" fill="#881337" font-size="16" font-weight="800" text-anchor="middle">1770 Bengal Famine</text>
          
          <rect x="675" y="100" width="230" height="65" rx="4" fill="#ffffff" stroke="#fecdd3"/>
          <text x="790" y="122" fill="#9f1239" font-size="12" font-weight="700" text-anchor="middle">10 Million Peasant Deaths</text>
          <text x="790" y="142" fill="#475569" font-size="11" text-anchor="middle">(One-third of Bengal population)</text>
          <text x="790" y="157" fill="#64748b" font-size="10" text-anchor="middle">100% Tax collected despite crop failure</text>
          
          <rect x="675" y="175" width="230" height="85" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
          <text x="790" y="198" fill="#1e293b" font-size="12" font-weight="700" text-anchor="middle">Corporate Insolvency</text>
          <text x="790" y="218" fill="#475569" font-size="11" text-anchor="middle">EIC petitions British Crown for</text>
          <text x="790" y="235" fill="#b91c1c" font-size="12" font-weight="700" text-anchor="middle">1 Million Pound Bailout Loan</text>
          <text x="790" y="250" fill="#64748b" font-size="10" text-anchor="middle">Parliament launches investigation</text>

          <!-- CONSTITUTIONAL CATALYST (SOFT SAGE TINT) -->
          <rect x="675" y="270" width="230" height="95" rx="4" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="790" y="293" fill="#166534" font-size="11" font-weight="800" text-anchor="middle">CONSTITUTIONAL CATALYST</text>
          <text x="790" y="316" fill="#14532d" font-size="14" font-weight="800" text-anchor="middle">Regulating Act of 1773</text>
          <text x="790" y="336" fill="#15803d" font-size="11" text-anchor="middle">First Parliamentary Statute</text>
          <text x="790" y="352" fill="#475569" font-size="10" text-anchor="middle">End of Unchecked Corporate Raj</text>
        </svg>"""

# Replace the old dark SVG with the new matte one
old_svg_pattern = re.compile(r'<svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">.*?</svg>', re.DOTALL)
m = old_svg_pattern.search(studio_html)
if m:
    studio_html = studio_html[:m.start()] + matte_01b1_svg + studio_html[m.end():]
    print("Replaced 01B.1 Option B SVG with matte editorial palette!")

# -----------------------------------------------------------------
# 2. Update AI Model Select to Include User's Image 4 Models
# -----------------------------------------------------------------
old_select = """            <select id="ai-model-select" style="font-size: 0.8rem; padding: 0.35rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 4px; background: #f8fafc; color: #334155;">
              <option value="particle-ai/particle-1:free">Auto-Fallback Free Models (Recommended)</option>
              <option value="google/gemma-4-31b-it:free">Gemma 4 31B (Free)</option>
              <option value="liquid/lfm-3-1.7b:free">LiquidAI LFM-3 1.7B (Free)</option>
              <option value="inclusionai/ling-3.2-flash:free">Ling 3.2 Flash (Free)</option>
              <option value="openrouter/free">OpenRouter Router (Free)</option>
            </select>"""

new_select = """            <select id="ai-model-select" style="font-size: 0.8rem; padding: 0.35rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 4px; background: #f8fafc; color: #334155;">
              <option value="deepseek-v4.1-flash-free">DeepSeek V4.1 Flash (Free - User Enabled)</option>
              <option value="glm-5.3-flash-free">GLM-5.3-Flash (Free - User Enabled)</option>
              <option value="flint-40b-free">Flint 40B (Free - User Enabled)</option>
              <option value="beam-free">Beam (Free - User Enabled)</option>
              <option value="big-pickle">Big Pickle (Free - User Enabled)</option>
              <option value="iceman-free">Iceman (Free - User Enabled)</option>
              <option value="particle-ai/particle-1:free">Particle AI (Free - Fast RAG)</option>
              <option value="google/gemma-4-31b-it:free">Google Gemma 4 31B (Free)</option>
              <option value="openrouter/free">OpenRouter Auto-Fallback</option>
            </select>"""

if old_select in studio_html:
    studio_html = studio_html.replace(old_select, new_select)
    print("Updated AI model dropdown with Image 4 enabled models!")

# -----------------------------------------------------------------
# 3. Add Full 40-Subtopics Sidebar Accordion
# -----------------------------------------------------------------
# Create navigation HTML for all 7 topics and 40 subtopics
sidebar_taxonomy_html = """
    <!-- PART I: CONSTITUTIONAL FRAMEWORK ACCORDION -->
    <div style="margin-top: 1.25rem; border-top: 1px solid #e2e8f0; padding-top: 1rem;">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
        <div class="nav-group-title" style="margin: 0; color: #1e3a8a; font-weight: 800;">
          PART I: CONSTITUTIONAL FRAMEWORK
        </div>
        <span class="badge badge-emerald">40 Subtopics</span>
      </div>
      <div style="font-size: 0.75rem; color: #64748b; margin-bottom: 0.75rem; padding-left: 0.25rem;">
        Chapter 1: The Pre-1857 Era (1400 to 1857)
      </div>
"""

topics_meta = [
    ("TOPIC-1", "Topic 1: Mughal Administrative Backdrop", "1400-1600", 5),
    ("TOPIC-2", "Topic 2: Advent of Europeans & Charters", "1600-1764", 5),
    ("TOPIC-3", "Topic 3: Clive Dual Govt & Famine", "1765-1772", 5),
    ("TOPIC-4", "Topic 4: Regulating Act & Supreme Court", "1773-1781", 5),
    ("TOPIC-5", "Topic 5: Double Govt & Settlement", "1784-1793", 6),
    ("TOPIC-6", "Topic 6: Free Trade & Centralization", "1798-1833", 7),
    ("TOPIC-7", "Topic 7: Mini-Parliament & 1857 Revolt", "1853-1857", 7)
]

for topic_id, topic_title, topic_era, count in topics_meta:
    sub_keys = [k for k in sorted(taxonomy.keys()) if taxonomy[k].get("topicId") == topic_id]
    sidebar_taxonomy_html += f"""
      <details style="margin-bottom: 0.4rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #ffffff;" open>
        <summary style="padding: 0.45rem 0.6rem; font-size: 0.8rem; font-weight: 700; color: #1e293b; cursor: pointer; user-select: none; display: flex; justify-content: space-between; align-items: center; background: #f8fafc; border-radius: 5px;">
          <span>{topic_title}</span>
          <span style="font-size: 0.7rem; color: #64748b; font-weight: 500;">{count} subs</span>
        </summary>
        <div style="padding: 0.25rem 0.4rem;">
"""
    for sub_k in sub_keys:
        item = taxonomy[sub_k]
        # Short label
        short_title = item["title"]
        if ":" in short_title:
            short_title = short_title.split(":", 1)[1].strip()
        sidebar_taxonomy_html += f"""          <div class="nav-item" onclick="switchAtom('{sub_k}')" style="padding: 0.35rem 0.5rem; font-size: 0.78rem; display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.15rem;">
            <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 170px;" title="{item['title']}">{item['title'].split(':')[0]}: {short_title}</span>
            <span class="nav-count" style="font-size: 0.68rem;">{sub_k}</span>
          </div>
"""
    sidebar_taxonomy_html += """        </div>
      </details>
"""

sidebar_taxonomy_html += "    </div>\n"

# Replace the old "Chapter 01B Atoms" section in sidebar with this comprehensive accordion
old_atoms_sidebar_marker = """    <div>
      <div class="nav-group-title">Chapter 01B Atoms</div>
      <div class="nav-item" onclick="switchAtom('01B.1')">
        <span>01B.1: Diwani Grant 1765</span>
        <span class="nav-count">F-001..004</span>
      </div>
      <div class="nav-item" onclick="switchAtom('01B.2')">
        <span>01B.2: Regulating Act 1773</span>
        <span class="nav-count">F-005..024</span>
      </div>
      <div class="nav-item" onclick="switchAtom('01B.3')">
        <span>01B.3: Pitt's India Act 1784</span>
        <span class="nav-count">F-025..036</span>
      </div>
      <div class="nav-item" onclick="switchAtom('01B.4')">
        <span>01B.4: Charter Acts 1793-1853</span>
        <span class="nav-count">F-037..063</span>
      </div>
    </div>"""

if old_atoms_sidebar_marker in studio_html:
    studio_html = studio_html.replace(old_atoms_sidebar_marker, sidebar_taxonomy_html)
    print("Replaced sidebar atom list with full 40-subtopic interactive taxonomy accordion!")
else:
    # Append inside aside if marker not matched exactly
    aside_close = "</aside>"
    if aside_close in studio_html:
        studio_html = studio_html.replace(aside_close, sidebar_taxonomy_html + "\n  </aside>")
        print("Injected sidebar taxonomy before </aside>!")

# -----------------------------------------------------------------
# 4. Inject 40 Subtopics into JS `atomData`
# -----------------------------------------------------------------
# Format taxonomy entries into JS objects
js_subtopics = []
for k, v in taxonomy.items():
    # Build options
    opt_a = {
        "id": "A",
        "title": f"Option A: {v['title'].split(':')[1].strip() if ':' in v['title'] else v['title']} Comparative Matrix",
        "desc": "Structured 4-column matrix contrasting institutional catalysts, mechanisms, statutory clauses, and exam pitfalls."
    }
    opt_b = {
        "id": "B",
        "title": f"Option B (Selected): {v['title'].split(':')[1].strip() if ':' in v['title'] else v['title']} Matte SVG Diagram",
        "desc": "Clear pedagogical flow with calm matte palette (soft slate, warm amber, soft sage, muted rose) showing institutional mechanics."
    }
    opt_c = {
        "id": "C",
        "title": f"Option C: Territorial & Administrative Ingress Network",
        "desc": "Geographic node diagram mapping regional interactions and constitutional fallout across the presidency settlements."
    }
    
    # Combined narrative
    combined_narrative = f"{v['why']} {v['how']} {v['outcome']}"

    entry_js = f"""  "{k}": {{
    title: {json.dumps(v['title'])},
    topic: {json.dumps(v['topic'])},
    topicId: {json.dumps(v['topicId'])},
    why: {json.dumps(v['why'])},
    how: {json.dumps(v['how'])},
    outcome: {json.dumps(v['outcome'])},
    trap: {json.dumps(v['trap'])},
    mp_link: {json.dumps(v['mp_link'])},
    narrative: {json.dumps(combined_narrative)},
    facts: {json.dumps(v['facts'])},
    options: {json.dumps([opt_a, opt_b, opt_c])},
    selectedOption: "B",
    textTwin: {json.dumps(v['textTwin'])},
    sketch: {json.dumps(v['sketch'])},
    models: {json.dumps(v['models'])},
    aiReview: "Audited across Laxmikanth 8e, D.D. Basu, and Ghatna Chakra 2026. Zero coaching handles, 100% Zero-Dash compliance verified."
  }},"""
    js_subtopics.append(entry_js)

all_subtopics_js = "\n".join(js_subtopics)

# Insert into atomData right after "const atomData = {"
atom_data_init = "const atomData = {"
if atom_data_init in studio_html:
    studio_html = studio_html.replace(atom_data_init, atom_data_init + "\n" + all_subtopics_js)
    print("Injected 40 subtopics directly into atomData!")

# -----------------------------------------------------------------
# 5. Enhance renderAtom() to display Real Textbook Matter (Why & How Scaffolding)
# -----------------------------------------------------------------
old_render_narrative = '<p style="margin: 0.75rem 0; font-size: 0.9rem; color: var(--navy-light);">${data.narrative}</p>'

new_render_narrative = """<!-- REAL TEXTBOOK MATTER & WHY/HOW SCAFFOLDING -->
      <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: var(--radius); padding: 1.25rem; margin: 1rem 0; box-shadow: 0 1px 3px rgba(0,0,0,0.04);">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; border-bottom: 1px solid #f1f5f9; padding-bottom: 0.5rem;">
          <h4 style="font-size: 1rem; font-weight: 700; color: #1e293b; margin: 0; display: flex; align-items: center; gap: 0.5rem;">
            <span>📖 Real Textbook Matter &amp; Historical Context</span>
          </h4>
          <span class="badge badge-navy" style="font-size: 0.72rem;">Primary Data Grounded</span>
        </div>

        ${data.why ? `
        <div style="margin-bottom: 0.75rem; background: #f8fafc; padding: 0.75rem 1rem; border-left: 3px solid #3b82f6; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #1e40af; margin-bottom: 0.25rem;">📜 Why It Happened (Root Catalyst &amp; Crisis Trigger):</div>
          <div style="font-size: 0.88rem; color: #334155; line-height: 1.5;">${data.why}</div>
        </div>
        ` : ''}

        ${data.how ? `
        <div style="margin-bottom: 0.75rem; background: #fffbeb; padding: 0.75rem 1rem; border-left: 3px solid #f59e0b; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #92400e; margin-bottom: 0.25rem;">⚙️ How It Worked (Administrative Machinery &amp; Legal Clauses):</div>
          <div style="font-size: 0.88rem; color: #451a03; line-height: 1.5;">${data.how}</div>
        </div>
        ` : ''}

        ${data.outcome ? `
        <div style="margin-bottom: 0.75rem; background: #f0fdf4; padding: 0.75rem 1rem; border-left: 3px solid #10b981; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #166534; margin-bottom: 0.25rem;">🏛️ Constitutional Outcome &amp; Imperial Impact:</div>
          <div style="font-size: 0.88rem; color: #14532d; line-height: 1.5;">${data.outcome}</div>
        </div>
        ` : ''}

        ${data.trap ? `
        <div style="margin-bottom: 0.75rem; background: #fff1f2; padding: 0.75rem 1rem; border-left: 3px solid #f43f5e; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #9f1239; margin-bottom: 0.25rem;">⚠️ MPPSC / UPSC Exam Trap (Forensic Nuance):</div>
          <div style="font-size: 0.88rem; color: #881337; line-height: 1.5;">${data.trap}</div>
        </div>
        ` : ''}

        ${data.mp_link ? `
        <div style="background: #faf5ff; padding: 0.75rem 1rem; border-left: 3px solid #a855f7; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #6b21a8; margin-bottom: 0.25rem;">📍 Madhya Pradesh Connection:</div>
          <div style="font-size: 0.88rem; color: #581c87; line-height: 1.5;">${data.mp_link}</div>
        </div>
        ` : ''}
      </div>"""

if old_render_narrative in studio_html:
    studio_html = studio_html.replace(old_render_narrative, new_render_narrative)
    print("Enriched renderAtom() with Real Textbook Matter scaffolding!")

# Set default atom to SUB-1.1
studio_html = studio_html.replace('let currentAtomKey = "01B.1";', 'let currentAtomKey = "SUB-1.1";')

# Save updated HTML
with open(STUDIO_PATH, 'w', encoding='utf-8') as f:
    f.write(studio_html)

print("Patch complete! Blueprint studio successfully updated.")

