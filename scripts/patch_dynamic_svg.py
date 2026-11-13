"""
Injects dynamic matte SVG generator for all SUB- subtopics into getVisualPreview().
Zero-dash compliance strictly enforced.
"""

import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
STUDIO_PATH = os.path.join(BASE_DIR, 'subjects', 'polity', 'blueprint-studio.html')

with open(STUDIO_PATH, 'r', encoding='utf-8') as f:
    html = f.read()

target = "function getVisualPreview(atomKey, optionId) {"
replacement = """function getVisualPreview(atomKey, optionId) {

  // Dynamic Matte SVG Generator for any SUB- atom
  if (atomKey.startsWith('SUB-') && atomData[atomKey]) {
    const d = atomData[atomKey];
    if (optionId === 'B') {
      const titleEsc = d.title.replace(/"/g, '&quot;');
      return `
        <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
          <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option B (Selected): ${titleEsc} (Matte Pedagogical SVG)</h4>
          <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Calm matte editorial rendering detailing the structural mechanism, institutional rules, and constitutional fallout.</p>
          <svg viewBox="0 0 950 360" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
            <rect x="5" y="5" width="940" height="350" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
            
            <!-- STAGE 1: TRIGGER & CATALYST (SOFT SLATE) -->
            <rect x="25" y="25" width="270" height="230" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
            <rect x="40" y="40" width="160" height="22" rx="4" fill="#e2e8f0"/>
            <text x="48" y="55" fill="#334155" font-size="11" font-weight="700">1. HISTORICAL TRIGGER</text>
            <text x="40" y="82" fill="#0f172a" font-size="13" font-weight="700">Why It Happened</text>
            <foreignObject x="40" y="95" width="240" height="145">
              <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 11px; color: #475569; line-height: 1.45;">${d.why || ''}</div>
            </foreignObject>

            <!-- ARROW 1 -> 2 -->
            <line x1="300" y1="140" x2="335" y2="140" stroke="#94a3b8" stroke-width="2"/>
            <polygon points="340,140 332,135 332,145" fill="#94a3b8"/>

            <!-- STAGE 2: MECHANISM & CODE (SOFT WARM AMBER) -->
            <rect x="345" y="25" width="280" height="230" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
            <rect x="360" y="40" width="180" height="22" rx="4" fill="#fef3c7"/>
            <text x="368" y="55" fill="#92400e" font-size="11" font-weight="700">2. ADMINISTRATIVE RULE</text>
            <text x="360" y="82" fill="#78350f" font-size="13" font-weight="700">How It Worked</text>
            <foreignObject x="360" y="95" width="250" height="145">
              <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 11px; color: #78350f; line-height: 1.45;">${d.how || ''}</div>
            </foreignObject>

            <!-- ARROW 2 -> 3 -->
            <line x1="630" y1="140" x2="665" y2="140" stroke="#94a3b8" stroke-width="2"/>
            <polygon points="670,140 662,135 662,145" fill="#94a3b8"/>

            <!-- STAGE 3: OUTCOME & IMPACT (SOFT SAGE) -->
            <rect x="675" y="25" width="250" height="230" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
            <rect x="690" y="40" width="160" height="22" rx="4" fill="#dcfce7"/>
            <text x="698" y="55" fill="#166534" font-size="11" font-weight="700">3. IMPERIAL OUTCOME</text>
            <text x="690" y="82" fill="#14532d" font-size="13" font-weight="700">Constitutional Output</text>
            <foreignObject x="690" y="95" width="220" height="145">
              <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 11px; color: #14532d; line-height: 1.45;">${d.outcome || ''}</div>
            </foreignObject>

            <!-- BOTTOM FOOTER: EXAM TRAP (SOFT ROSE) & MP CONNECTION (SOFT PURPLE) -->
            <rect x="25" y="270" width="480" height="70" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
            <text x="40" y="292" fill="#9f1239" font-size="11" font-weight="700">WARNING: MPPSC / UPSC EXAM TRAP:</text>
            <foreignObject x="40" y="298" width="450" height="38">
              <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #881337; line-height: 1.35;">${d.trap || ''}</div>
            </foreignObject>

            <rect x="520" y="270" width="405" height="70" rx="6" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
            <text x="535" y="292" fill="#6b21a8" font-size="11" font-weight="700">LOCATION: MADHYA PRADESH CONNECTION:</text>
            <foreignObject x="535" y="298" width="375" height="38">
              <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #581c87; line-height: 1.35;">${d.mp_link || ''}</div>
            </foreignObject>
          </svg>
        </div>
      `;
    } else if (optionId === 'A') {
      return `
        <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
          <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option A: Structured Analytical Matrix</h4>
          <table class="preview-table">
            <thead><tr><th>Dimension</th><th>Historical Detail &amp; Mechanics</th></tr></thead>
            <tbody>
              <tr><td><strong>Historical Catalyst (Why)</strong></td><td>${d.why}</td></tr>
              <tr><td><strong>Statutory Machinery (How)</strong></td><td>${d.how}</td></tr>
              <tr><td><strong>Constitutional Impact (Outcome)</strong></td><td>${d.outcome}</td></tr>
              <tr><td><strong>Exam Trap</strong></td><td><span class="preview-tag tag-crimson">Trap</span> ${d.trap}</td></tr>
              <tr><td><strong>Madhya Pradesh Link</strong></td><td><span class="preview-tag tag-emerald">M.P.</span> ${d.mp_link}</td></tr>
            </tbody>
          </table>
        </div>
      `;
    } else {
      return `
        <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
          <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option C: Territorial Ingress Network</h4>
          <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Geographic spatial mapping across Presidency settlements and regional Indian principalities.</p>
          <div style="background: #f8fafc; border: 1px dashed #cbd5e1; border-radius: 6px; padding: 1.5rem; text-align: center; color: #475569;">
            <div style="font-weight: 700; margin-bottom: 0.5rem; color: #1e293b;">Presidency Territorial Ingress Nodes</div>
            <div style="font-size: 0.85rem;">London (Court of Directors / Board of Control) to Fort William (Calcutta) to Fort St. George (Madras) to Bombay to Central India Frontiers (Malwa &amp; Bundelkhand)</div>
          </div>
        </div>
      `;
    }
  }
"""

if target in html:
    html = html.replace(target, replacement)
    with open(STUDIO_PATH, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Injected dynamic matte SVG generator for SUB- atoms!")
else:
    print("Target function not found!")
