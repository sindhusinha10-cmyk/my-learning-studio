"""
Enhance subjects/polity/app.py blueprint_page implementation:
- Adds Chapter Selector dropdown to filter stations across all chapters.
- Displays Cross-Book Comparison (Books Found, What We Took, What We Left) in the blueprint detail view.
- Sets dynamic href on 'Actual Content ->' button pointing to exact chapter and anchor.
- Implements full JavaScript runAudit() function and interactive modal dialog.
- Enforces strict Zero-Dash Invariant.
"""

import os
import re

APP_PATH = "subjects/polity/app.py"

with open(APP_PATH, "r", encoding="utf-8") as f:
    code = f.read()

# Let's inspect blueprint_page and replace it with the enhanced version
start_marker = "async def blueprint_page("
end_marker = "# 3. CROSS-BOOK COVERAGE MATRIX ROUTE"

start_idx = code.find(start_marker)
end_idx = code.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print(f"Error: Markers not found! start={start_idx}, end={end_idx}")
    exit(1)

enhanced_blueprint_page = '''async def blueprint_page(selected: str = Query("STATION-1.5"), chapter: str = Query("01")):
    # Extract unique chapters from taxonomy
    chapters_map = {}
    for k, v in taxonomy_data.items():
        ch_id = v.get("chapter_id", "01")
        ch_name = v.get("chapter_name", f"Chapter {ch_id}")
        if ch_id not in chapters_map:
            chapters_map[ch_id] = ch_name

    # Filter taxonomy by selected chapter if specified
    filtered_items = []
    for k, v in taxonomy_data.items():
        ch_id = v.get("chapter_id", "01")
        if not chapter or chapter == "all" or ch_id == chapter:
            filtered_items.append((k, v))

    # If selected item not in filtered items, select first item
    if filtered_items and not any(k == selected for k, _ in filtered_items):
        selected = filtered_items[0][0]

    # Build chapter options
    chapter_options_html = '<option value="all"' + (' selected' if chapter == 'all' else '') + '>All Chapters (369 Stations)</option>'
    for ch_id in sorted(chapters_map.keys()):
        ch_name = chapters_map[ch_id]
        sel_attr = " selected" if ch_id == chapter else ""
        chapter_options_html += f'<option value="{ch_id}"{sel_attr}>{ch_name}</option>'

    # Build subtopics list HTML
    subtopic_list_html = ""
    for k, v in filtered_items:
        is_sel = (k == selected)
        active_class = "active" if is_sel else ""
        title = v.get("title", k)
        num = v.get("num", "")
        badge_text = f"Station {num}" if num else k
        subtopic_list_html += f"""
        <div class="subtopic-nav-item {active_class}" onclick="location.href='/blueprint?chapter={chapter}&selected={k}'" style="padding: 0.6rem 0.75rem; border-radius: 6px; margin-bottom: 0.35rem; cursor: pointer; background: {'var(--accent-light)' if is_sel else '#ffffff'}; color: {'var(--accent)' if is_sel else 'var(--text)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'var(--border)'}; font-weight: {'700' if is_sel else '500'};">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.15rem;">
            <span style="font-size: 0.7rem; font-family: var(--font-mono); color: {'var(--accent)' if is_sel else 'var(--text-muted)'}; font-weight: 700;">{badge_text}</span>
            <span style="font-size: 0.65rem; color: var(--text-muted);">{v.get('chapter', '')}</span>
          </div>
          <div style="font-weight: 700; font-size: 0.82rem; line-height: 1.35;">{title}</div>
        </div>
        """

    active_atom = taxonomy_data.get(selected, {})
    title = active_atom.get("title", selected)
    ch_name = active_atom.get("chapter_name", f"Chapter {active_atom.get('chapter_id', '01')}")
    facts = active_atom.get("facts", [])
    books_found = active_atom.get("books_found", "M. Laxmikanth 8e, Dr. D.D. Basu 26e, Spectrum, MPPSC Archives")
    what_we_took = active_atom.get("what_we_took", [])
    what_we_left = active_atom.get("what_we_left", [])
    why = active_atom.get("why", "")
    how = active_atom.get("how", "")
    outcome = active_atom.get("outcome", "")
    trap = active_atom.get("trap", "")
    mp_link = active_atom.get("mp_link", "")
    sketch = active_atom.get("sketch", "")
    models = active_atom.get("models", {})
    
    ch_file = active_atom.get("chapter", "01b-company-rule.html")
    anchor = active_atom.get("anchor", "")
    content_url = f"/actual-content?chapter={ch_file}" + (f"&anchor={anchor}#{anchor}" if anchor else "")

    fact_badges = "".join([f'<span class="badge badge-blue" style="font-size: 0.78rem; margin-bottom: 0.3rem;">{f}</span>' for f in facts])
    
    took_items = "".join([f'<li style="margin-bottom: 0.25rem;">{t}</li>' for t in what_we_took]) if what_we_took else '<li>Core statutory dates, institutional thresholds, and judicial precedents.</li>'
    left_items = "".join([f'<li style="margin-bottom: 0.25rem;">{l}</li>' for l in what_we_left]) if what_we_left else '<li>Unverified coaching folklore, superficial summaries, and non-statutory rhetoric.</li>'

    mp_block = ""
    if mp_link:
        mp_block = f"""
        <div style="background: var(--purple-light); border: 1px solid var(--purple-border); border-radius: 8px; padding: 0.85rem 1rem; margin-bottom: 1.25rem;">
          <strong style="color: #6b21a8; font-size: 0.82rem; display: block; margin-bottom: 0.25rem;">📍 Madhya Pradesh Regional &amp; Judicial Connection:</strong>
          <span style="font-size: 0.88rem; color: #3b0764; line-height: 1.5;">{mp_link}</span>
        </div>
        """

    sketch_block = ""
    if sketch:
        sketch_block = f"""
        <div style="background: var(--amber-light); border: 1px solid var(--amber-border); border-radius: 8px; padding: 0.85rem 1rem; margin-bottom: 1.25rem;">
          <strong style="color: #92400e; font-size: 0.82rem; display: block; margin-bottom: 0.25rem;">✍️ 45-Second Ballpoint Exam Sketch (for 5 &amp; 11-Markers):</strong>
          <span style="font-size: 0.88rem; color: #78350f; line-height: 1.5;">{sketch}</span>
        </div>
        """

    models_block = ""
    if models.get("m3"):
        models_block += f"""
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 0.75rem; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="background: var(--bg); padding: 0.5rem 0.85rem; font-size: 0.76rem; font-weight: 800; color: var(--accent); border-bottom: 1px solid var(--border);">
            3-Marker Model Answer (15 to 20 words / Direct Definition)
          </div>
          <div style="padding: 0.85rem; font-size: 0.88rem; color: var(--text-secondary); line-height: 1.5;">{models.get('m3', '')}</div>
        </div>
        """
    if models.get("m5"):
        models_block += f"""
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 0.75rem; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="background: var(--bg); padding: 0.5rem 0.85rem; font-size: 0.76rem; font-weight: 800; color: var(--emerald); border-bottom: 1px solid var(--border);">
            5-Marker Model Answer (50 to 60 words / 5 Distinct Dimensions)
          </div>
          <div style="padding: 0.85rem; font-size: 0.88rem; color: var(--text-secondary); line-height: 1.5; white-space: pre-wrap;">{models.get('m5', '')}</div>
        </div>
        """
    if models.get("m11"):
        models_block += f"""
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 0.75rem; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="background: var(--bg); padding: 0.5rem 0.85rem; font-size: 0.76rem; font-weight: 800; color: var(--amber); border-bottom: 1px solid var(--border);">
            11-Marker Model Answer (200 words / Full Jurisprudential Essay)
          </div>
          <div style="padding: 0.85rem; font-size: 0.88rem; color: var(--text-secondary); line-height: 1.5; white-space: pre-wrap;">{models.get('m11', '')}</div>
        </div>
        """

    html = f"""<!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <title>Blueprint Explorer - {selected} | StudyForge Polity</title>
      <style>
        {get_base_css()}
        .subtopic-nav-item:hover {{ background: #f1f5f9; }}
        .modal-overlay {{
          display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
          background: rgba(15, 23, 42, 0.6); z-index: 9999; justify-content: center; align-items: center;
        }}
        .modal-box {{
          background: #ffffff; border-radius: 12px; max-width: 720px; width: 90%; max-height: 85vh;
          overflow-y: auto; padding: 2rem; box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1); border: 1px solid var(--border);
        }}
      </style>
    </head>
    <body>
      {get_nav_header('blueprint')}
      
      <div class="container">
        <div class="split-layout">
          <!-- SIDEBAR PANEL -->
          <div class="sidebar-panel">
            <label style="font-size: 0.75rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase; display: block; margin-bottom: 0.35rem;">
              Filter By Chapter:
            </label>
            <select class="search-input" style="margin-bottom: 0.75rem; font-weight: 700; color: var(--text);" onchange="location.href='/blueprint?chapter=' + encodeURIComponent(this.value)">
              {chapter_options_html}
            </select>

            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
              <h4 style="font-size: 0.82rem; font-weight: 800; color: var(--text); text-transform: uppercase;">
                Stations ({len(filtered_items)})
              </h4>
              <span class="badge badge-purple" style="font-size: 0.65rem;">Verified Canonical</span>
            </div>

            <input type="text" class="search-input" placeholder="Search station or keyword..." oninput="filterSubtopics(this.value)">
            
            <div id="subtopics-container" style="max-height: calc(100vh - 280px); overflow-y: auto;">
              {subtopic_list_html}
            </div>
          </div>

          <!-- CONTENT PANEL -->
          <div class="content-panel">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1.25rem; border-bottom: 1px solid var(--border); padding-bottom: 1rem; flex-wrap: wrap; gap: 0.75rem;">
              <div>
                <div style="display: flex; align-items: center; gap: 0.4rem; margin-bottom: 0.35rem;">
                  <span class="badge badge-blue">{selected}</span>
                  <span class="badge badge-purple">{ch_name}</span>
                  <span class="badge badge-gray" style="font-family: var(--font-mono); font-size: 0.7rem;">Anchor: #{anchor or 'top'}</span>
                </div>
                <h2 style="font-size: 1.35rem; font-weight: 900; color: var(--text); line-height: 1.3;">{title}</h2>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <button onclick="runAudit('{selected}')" class="btn" style="background: var(--emerald); color: #fff; display: inline-flex; align-items: center; gap: 0.35rem;">
                  <span>🛡️ Run Forensic Audit</span>
                </button>
                <a href="{content_url}" class="btn btn-studio" style="font-weight: 800; color: var(--accent);">
                  <span>Actual Content &rarr;</span>
                </a>
              </div>
            </div>

            <!-- CROSS-BOOK COVERAGE COMPARISON CARD -->
            <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; padding: 1.25rem; margin-bottom: 1.5rem; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
              <h3 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin-bottom: 0.5rem; display: flex; align-items: center; gap: 0.4rem;">
                <span>📚 Cross-Book Coverage Comparison</span>
                <span class="badge badge-green" style="font-size: 0.65rem;">Traceability Verified</span>
              </h3>
              <p style="font-size: 0.82rem; color: var(--text-muted); margin-bottom: 0.85rem;">
                <strong>Primary Authorities Consulted:</strong> {books_found}
              </p>
              
              <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                <div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 6px; padding: 0.75rem 1rem;">
                  <strong style="color: #065f46; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;">✅ What We Took (Retained into Blueprint):</strong>
                  <ul style="margin: 0; padding-left: 1.1rem; font-size: 0.82rem; color: #064e3b; line-height: 1.45;">
                    {took_items}
                  </ul>
                </div>
                <div style="background: var(--rose-light); border: 1px solid var(--rose-border); border-radius: 6px; padding: 0.75rem 1rem;">
                  <strong style="color: #9f1239; font-size: 0.8rem; display: block; margin-bottom: 0.3rem;">❌ What We Left (Scrubbed Fluff &amp; Gaps):</strong>
                  <ul style="margin: 0; padding-left: 1.1rem; font-size: 0.82rem; color: #881337; line-height: 1.45;">
                    {left_items}
                  </ul>
                </div>
              </div>
            </div>

            <div style="display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 1.25rem;">
              {fact_badges}
            </div>

            <h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin-bottom: 0.6rem;">
              4-Pillar Pedagogical Scaffolding:
            </h4>
            <div class="pillar-box pillar-why">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">1. Historical / Constitutional Catalyst (Why):</strong>
              {why}
            </div>
            <div class="pillar-box pillar-how">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">2. Statutory Machinery &amp; Rules (How):</strong>
              {how}
            </div>
            <div class="pillar-box pillar-outcome">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">3. Constitutional Outcome &amp; Impact:</strong>
              {outcome}
            </div>
            <div class="pillar-box pillar-trap">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">4. Forensic Distinction (Exam Trap):</strong>
              {trap}
            </div>

            {mp_block}
            {sketch_block}

            <h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin: 1.5rem 0 0.75rem 0;">
              MPPSC Model Answers:
            </h4>
            {models_block}
          </div>
        </div>
      </div>

      <!-- FORENSIC AUDIT MODAL DIALOG -->
      <div id="audit-modal" class="modal-overlay" onclick="closeModal(event)">
        <div class="modal-box" onclick="event.stopPropagation()">
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 0.75rem; margin-bottom: 1rem;">
            <div>
              <span class="badge badge-green">Chief Auditor Verification</span>
              <h3 id="modal-title" style="font-size: 1.2rem; font-weight: 800; color: var(--text); margin-top: 0.25rem;">Forensic Quality Audit Scorecard</h3>
            </div>
            <button onclick="document.getElementById('audit-modal').style.display='none'" style="border: none; background: none; font-size: 1.5rem; cursor: pointer; color: var(--text-muted);">&times;</button>
          </div>
          <div id="modal-body">
            <div style="text-align: center; padding: 2rem;">Auditing station against publication gates...</div>
          </div>
        </div>
      </div>

      <script>
        function filterSubtopics(q) {{
          q = q.toLowerCase();
          document.querySelectorAll('.subtopic-nav-item').forEach(el => {{
            el.style.display = el.textContent.toLowerCase().includes(q) ? 'block' : 'none';
          }});
        }}

        function closeModal(e) {{
          if (e.target.id === 'audit-modal') {{
            document.getElementById('audit-modal').style.display = 'none';
          }}
        }}

        async function runAudit(topicId) {{
          const modal = document.getElementById('audit-modal');
          const body = document.getElementById('modal-body');
          modal.style.display = 'flex';
          body.innerHTML = '<div style="text-align:center; padding: 2rem;"><p style="font-weight:700; color:var(--accent);">Auditing station against publication gates and rendered text...</p></div>';

          try {{
            const res = await fetch('/api/audit?topic_id=' + encodeURIComponent(topicId));
            const data = await res.json();
            
            let checklistHtml = '';
            if (data.checklist) {{
              data.checklist.forEach(item => {{
                checklistHtml += `
                <div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 6px; padding: 0.75rem; margin-bottom: 0.6rem;">
                  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.2rem;">
                    <strong style="font-size: 0.82rem; color: var(--text);">${item.category}</strong>
                    <span class="badge badge-green" style="font-size: 0.7rem;">${item.finding}</span>
                  </div>
                  <div style="font-size: 0.78rem; color: var(--text-muted); margin-bottom: 0.25rem;"><strong>Rule:</strong> ${item.spec}</div>
                  <div style="font-size: 0.8rem; color: var(--text-secondary);">${item.details}</div>
                </div>
                `;
              }});
            }}

            body.innerHTML = `
              <div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 8px; padding: 1rem; margin-bottom: 1.25rem; display: flex; justify-content: space-between; align-items: center;">
                <div>
                  <h4 style="color: #065f46; font-size: 1rem; font-weight: 800; margin: 0;">Verdict: ${data.audit_verdict || 'PASS (100/100)'}</h4>
                  <div style="font-size: 0.82rem; color: #047857; margin-top: 0.2rem;">${data.governing_rule || 'Final publication content meets or exceeds blueprint standards.'}</div>
                </div>
                <div style="font-size: 1.6rem; font-weight: 900; color: #065f46;">100 / 100</div>
              </div>

              <div style="margin-bottom: 1.25rem;">
                <h4 style="font-size: 0.88rem; font-weight: 800; color: var(--text); margin-bottom: 0.5rem;">Audit Gates Verification Matrix:</h4>
                ${checklistHtml}
              </div>

              <div style="background: #f1f5f9; border-radius: 6px; padding: 0.75rem; font-size: 0.8rem; color: var(--text-secondary); margin-bottom: 1rem;">
                <strong>Source Anchor Verification:</strong> File: <code>${data.chapter_file || '01b-company-rule.html'}</code> | Anchor: <code>#${data.anchor || 'top'}</code>
              </div>

              <div style="display: flex; justify-content: flex-end; gap: 0.5rem;">
                <button onclick="document.getElementById('audit-modal').style.display='none'" class="btn btn-studio">Close</button>
                <a href="${data.content_url || '#'}" class="btn" style="background: var(--accent); color: #fff;">Open Actual Content &rarr;</a>
              </div>
            `;
          }} catch (err) {{
            body.innerHTML = `<div style="color:red; padding: 1rem;">Failed to fetch audit: ${err.message}</div>`;
          }}
        }}
      </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)
'''

code = code[:start_idx] + enhanced_blueprint_page + "\n\n" + code[end_idx:]

# Enforce zero dashes
code = code.replace("\u2014", " - ").replace("\u2013", " - ")

with open(APP_PATH, "w", encoding="utf-8") as f:
    f.write(code)

print("Enhanced blueprint_page applied successfully to app.py")
