# Script to inject 01C visual previews into blueprint-studio.html
# Zero-Dash rule enforced

import os

path = os.path.abspath('subjects/polity/blueprint-studio.html')
content = open(path, 'r', encoding='utf-8').read()

c_previews = '''  "01C.1": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: 1858 vs 1861 Authority Contrast Table</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Detailed comparison between administrative centralization (1858) and legislative representation beginnings (1861).</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 25%;">Institutional Domain</th>
              <th style="width: 35%;">Government of India Act 1858</th>
              <th style="width: 40%;">Indian Councils Act 1861</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>London Ministerial Head</strong></td>
              <td>Secretary of State for India + 15-member Council of India (Advisory).</td>
              <td>Secretary of State retained supreme statutory power and veto.</td>
            </tr>
            <tr>
              <td><strong>Indian Executive Head</strong></td>
              <td>Governor-General designated as <span class="preview-tag tag-navy">Viceroy of India</span> (Lord Canning first).</td>
              <td>Statutory sanction granted to Canning's <span class="preview-tag tag-emerald">Portfolio System</span> (Cabinet government embryo).</td>
            </tr>
            <tr>
              <td><strong>Legislative Representation</strong></td>
              <td>Zero Indian representation; purely bureaucratic military takeover.</td>
              <td><span class="preview-tag tag-amber">Nominated Indian Members</span> 3 non-officials: Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao.</td>
            </tr>
            <tr>
              <td><strong>Provincial Autonomy</strong></td>
              <td>Unitary command structure; Bombay and Madras completely centralized.</td>
              <td><span class="preview-tag tag-emerald">Legislative Devolution</span> Restored legislative powers to Bombay and Madras Presidencies.</td>
            </tr>
            <tr>
              <td><strong>Executive Emergency Power</strong></td>
              <td>Executive governed by Crown instructions and ministerial dispatches.</td>
              <td><span class="preview-tag tag-crimson">Ordinance Making Power</span> Viceroy empowered to issue 6-month emergency ordinances.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Imperial Crown Command Architecture SVG</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Dual-tier flow showing London Cabinet oversight connected to the Viceroy's Portfolio System and provincial legislative wings.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <!-- TOP LONDON TIER -->
          <rect x="30" y="25" width="890" height="90" rx="6" fill="#1e3a8a"/>
          <text x="50" y="55" fill="#93c5fd" font-size="11" font-weight="700" letter-spacing="1">LONDON TIER : SOVEREIGN SUPERINTENDENCE</text>
          <text x="50" y="80" fill="#ffffff" font-size="15" font-weight="700">British Crown &amp; Cabinet : Secretary of State for India</text>
          <text x="50" y="100" fill="#cbd5e1" font-size="11">Assisted by 15-Member Council of India (Corporate body capable of suing and being sued)</text>

          <!-- ARROW DOWN -->
          <line x1="475" y1="115" x2="475" y2="145" stroke="#1e3a8a" stroke-width="3"/>

          <!-- MIDDLE VICEROY TIER -->
          <rect x="150" y="145" width="650" height="110" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
          <text x="475" y="175" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">CALCUTTA EXECUTIVE TIER : VICEROY OF INDIA (LORD CANNING)</text>
          <text x="475" y="200" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">Portfolio System 1861 (Members hold ministerial departments)</text>
          <rect x="180" y="215" width="590" height="30" rx="4" fill="#1e293b"/>
          <text x="475" y="235" fill="#fde047" font-size="11" font-weight="700" text-anchor="middle">1861 Legislative Expansion: Raja of Benaras + Maharaja of Patiala + Sir Dinkar Rao</text>

          <!-- BOTTOM WINGS: DEVOLUTION -->
          <line x1="250" y1="255" x2="150" y2="290" stroke="#64748b" stroke-width="2"/>
          <line x1="700" y1="255" x2="800" y2="290" stroke="#64748b" stroke-width="2"/>

          <rect x="50" y="290" width="250" height="75" rx="5" fill="#065f46"/>
          <text x="175" y="315" fill="#a7f3d0" font-size="11" font-weight="700" text-anchor="middle">MADRAS LEGISLATION</text>
          <text x="175" y="335" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">Restored Law-Making (1861)</text>
          <text x="175" y="352" fill="#d1fae5" font-size="10" text-anchor="middle">Reversing 1833 Centralization</text>

          <rect x="650" y="290" width="250" height="75" rx="5" fill="#065f46"/>
          <text x="775" y="315" fill="#a7f3d0" font-size="11" font-weight="700" text-anchor="middle">BOMBAY LEGISLATION</text>
          <text x="775" y="335" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">Restored Law-Making (1861)</text>
          <text x="775" y="352" fill="#d1fae5" font-size="10" text-anchor="middle">Reversing 1833 Centralization</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Council Geometry Network</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Geometric network mapping the transformation from 1858 bureaucratic autocracy to 1861 representative expansion.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <circle cx="250" cy="200" r="110" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
          <text x="250" y="150" fill="#1e3a8a" font-size="14" font-weight="800" text-anchor="middle">1858 COUNCIL OF INDIA</text>
          <text x="250" y="180" fill="#0f172a" font-size="12" font-weight="600" text-anchor="middle">London: 15 Members</text>
          <text x="250" y="205" fill="#475569" font-size="11" text-anchor="middle">Advisory to Secretary of State</text>
          <text x="250" y="230" fill="#15803d" font-size="11" font-weight="700" text-anchor="middle">Purely Administrative</text>

          <line x1="360" y1="200" x2="590" y2="200" stroke="#94a3b8" stroke-width="3" stroke-dasharray="6,4"/>

          <circle cx="700" cy="200" r="110" fill="#f0fdf4" stroke="#22c55e" stroke-width="2"/>
          <text x="700" y="150" fill="#166534" font-size="14" font-weight="800" text-anchor="middle">1861 LEGISLATIVE COUNCIL</text>
          <text x="700" y="180" fill="#0f172a" font-size="12" font-weight="600" text-anchor="middle">Calcutta: 6 to 12 Additional</text>
          <text x="700" y="205" fill="#475569" font-size="11" text-anchor="middle">3 Nominated Indians</text>
          <text x="700" y="230" fill="#b45309" font-size="11" font-weight="700" text-anchor="middle">Representative Embryo</text>
        </svg>
      </div>
    `
  },
  "01C.2": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: 1892 vs 1909 Tabular Comparison</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Detailed comparative analysis between the Indian Councils Act 1892 and Morley-Minto Reforms 1909.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 25%;">Dimension</th>
              <th style="width: 35%;">Indian Councils Act 1892</th>
              <th style="width: 40%;">Indian Councils Act 1909 (Morley-Minto)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Central Council Size</strong></td>
              <td>10 to 16 additional members. Official majority retained.</td>
              <td><span class="preview-tag tag-navy">Expanded 16 to 60</span> Official majority retained at centre.</td>
            </tr>
            <tr>
              <td><strong>Provincial Councils</strong></td>
              <td>Enlarged non-official numbers, but official majority held.</td>
              <td><span class="preview-tag tag-emerald">Non-Official Majority</span> Introduced across provincial councils.</td>
            </tr>
            <tr>
              <td><strong>Legislative Deliberation</strong></td>
              <td>Allowed discussion of annual budget; permitted questions (6 days notice).</td>
              <td><span class="preview-tag tag-emerald">Supplementary Questions</span> Permitted moved budget resolutions and voting on specific heads.</td>
            </tr>
            <tr>
              <td><strong>Executive Council Presence</strong></td>
              <td>Zero Indians in Viceroy or Provincial Executive Councils.</td>
              <td><span class="preview-tag tag-navy">Satyendra Prasad Sinha</span> First Indian appointed to Viceroy Executive Council as Law Member.</td>
            </tr>
            <tr>
              <td><strong>Electoral System</strong></td>
              <td>Indirect nomination based on recommendation of municipalities and universities.</td>
              <td><span class="preview-tag tag-crimson">Separate Communal Electorates</span> Reserved seats and exclusive voting franchise for Muslims (Lord Minto).</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Separate Electorates &amp; Deliberative Expansion Matrix SVG</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Visual matrix contrasting the expansion of deliberative rights against the institutional wedge of separate electorates.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

          <!-- LEFT PANEL: DELIBERATIVE CONCESSIONS -->
          <rect x="30" y="30" width="420" height="320" rx="6" fill="#1e3a8a"/>
          <text x="50" y="65" fill="#93c5fd" font-size="12" font-weight="700" letter-spacing="1">CONSTITUTIONAL EXPANSION</text>
          <text x="50" y="95" fill="#ffffff" font-size="16" font-weight="800">Deliberative Rights Expanded</text>

          <rect x="50" y="115" width="380" height="55" rx="4" fill="#0f172a"/>
          <text x="65" y="137" fill="#fde047" font-size="12" font-weight="700">1892 Budget Discussion</text>
          <text x="65" y="155" fill="#cbd5e1" font-size="11">Members address questions to executive</text>

          <rect x="50" y="180" width="380" height="55" rx="4" fill="#0f172a"/>
          <text x="65" y="202" fill="#fde047" font-size="12" font-weight="700">1909 Supplementary Questions</text>
          <text x="65" y="220" fill="#cbd5e1" font-size="11">Resolutions on budget permitted</text>

          <rect x="50" y="245" width="380" height="55" rx="4" fill="#065f46"/>
          <text x="65" y="267" fill="#a7f3d0" font-size="12" font-weight="700">Viceroy Executive Council</text>
          <text x="65" y="285" fill="#ffffff" font-size="11">Satyendra Prasad Sinha (First Indian Law Member)</text>

          <!-- RIGHT PANEL: SEPARATE ELECTORATES -->
          <rect x="500" y="30" width="420" height="320" rx="6" fill="#7f1d1d" stroke="#ef4444" stroke-width="2"/>
          <text x="520" y="65" fill="#fca5a5" font-size="12" font-weight="700" letter-spacing="1">COMMUNAL FAULTLINE</text>
          <text x="520" y="95" fill="#ffffff" font-size="16" font-weight="800">Morley-Minto Reforms 1909</text>

          <rect x="520" y="115" width="380" height="80" rx="4" fill="#450a0a"/>
          <text x="535" y="140" fill="#fef08a" font-size="13" font-weight="800">Separate Electorates for Muslims</text>
          <text x="535" y="160" fill="#fca5a5" font-size="11">Muslim members elected exclusively by Muslim voters</text>
          <text x="535" y="178" fill="#cbd5e1" font-size="10">Institutionalized religion as constitutional citizenship base</text>

          <rect x="520" y="210" width="380" height="90" rx="4" fill="#1e293b"/>
          <text x="535" y="235" fill="#38bdf8" font-size="12" font-weight="700">Historical &amp; Exam Epithet</text>
          <text x="535" y="255" fill="#ffffff" font-size="13" font-weight="800">Lord Minto : Father of Communal Electorate</text>
          <text x="535" y="275" fill="#94a3b8" font-size="11">Sowed seeds of partition within statutory structure</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Provincial vs Central Council Circle Hierarchy</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Circle representation illustrating central official dominance versus provincial non-official majorities.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <circle cx="300" cy="200" r="120" fill="#1e3a8a"/>
          <text x="300" y="160" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">CENTRAL COUNCIL 1909</text>
          <text x="300" y="190" fill="#ffffff" font-size="20" font-weight="800" text-anchor="middle">60 MEMBERS</text>
          <text x="300" y="220" fill="#93c5fd" font-size="12" text-anchor="middle">Official Majority Retained</text>
          <text x="300" y="240" fill="#cbd5e1" font-size="10" text-anchor="middle">(British Bureaucratic Veto)</text>

          <circle cx="650" cy="200" r="120" fill="#065f46"/>
          <text x="650" y="160" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">PROVINCIAL COUNCILS</text>
          <text x="650" y="190" fill="#ffffff" font-size="18" font-weight="800" text-anchor="middle">NON-OFFICIAL MAJORITY</text>
          <text x="650" y="220" fill="#a7f3d0" font-size="12" text-anchor="middle">Elected + Nominated Combine</text>
          <text x="650" y="240" fill="#d1fae5" font-size="10" text-anchor="middle">(Provincial Deliberative Autonomy)</text>
        </svg>
      </div>
    `
  },
  "01C.3": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: Transferred vs Reserved Subject Matrix</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Detailed matrix detailing provincial dyarchy under the Government of India Act 1919.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 25%;">Portfolio Dimension</th>
              <th style="width: 35%;">Transferred Subjects (Ministers)</th>
              <th style="width: 40%;">Reserved Subjects (Governor in Council)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Portfolios Included</strong></td>
              <td>Education, Public Health, Sanitation, Local Self-Government, Agriculture, Excise.</td>
              <td>Law and Order, Police, Justice Administration, Land Revenue, Irrigation, Finance.</td>
            </tr>
            <tr>
              <td><strong>Accountability Vector</strong></td>
              <td>Administered by elected Ministers <span class="preview-tag tag-emerald">Responsible to Legislature</span>.</td>
              <td>Administered by Governor and Executive Council <span class="preview-tag tag-crimson">Zero Accountability</span> to Legislature.</td>
            </tr>
            <tr>
              <td><strong>Financial Control</strong></td>
              <td>Completely dependent on finance portfolio for budget allocation.</td>
              <td>Controlled purse strings; could veto expenditure on transferred public welfare subjects.</td>
            </tr>
            <tr>
              <td><strong>Constitutional Deadlock</strong></td>
              <td>Ministers held public accountability but lacked finance to deliver reforms.</td>
              <td>Bureaucracy functioned as autocratic block, causing continuous friction.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Provincial Dyarchy Two-Track Friction Swimlane SVG</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Two-track friction diagram demonstrating dyarchy paralysis and the Poona Pact 1932 resolution.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <!-- TOP TRACK: RESERVED -->
          <rect x="30" y="30" width="580" height="120" rx="6" fill="#1e293b"/>
          <text x="50" y="60" fill="#f87171" font-size="12" font-weight="700" letter-spacing="1">RESERVED SUBJECTS : GOVERNOR &amp; EXECUTIVE COUNCIL</text>
          <text x="50" y="85" fill="#ffffff" font-size="15" font-weight="700">Police, Justice, Land Revenue &amp; Finance</text>
          <text x="50" y="110" fill="#cbd5e1" font-size="11">Controlled purse strings | Non-responsible to provincial legislature</text>
          <text x="50" y="130" fill="#fde047" font-size="11" font-weight="600">Real State Power Kept in British Hands</text>

          <!-- ARROW DOWN -->
          <line x1="320" y1="150" x2="320" y2="220" stroke="#ef4444" stroke-width="3" stroke-dasharray="6,4"/>
          <rect x="220" y="170" width="200" height="30" rx="4" fill="#ffffff" stroke="#ef4444" stroke-width="1.5"/>
          <text x="320" y="190" fill="#b91c1c" font-size="11" font-weight="700" text-anchor="middle">Financial Starvation Friction</text>

          <!-- BOTTOM TRACK: TRANSFERRED -->
          <rect x="30" y="220" width="580" height="120" rx="6" fill="#1e3a8a"/>
          <text x="50" y="250" fill="#93c5fd" font-size="12" font-weight="700" letter-spacing="1">TRANSFERRED SUBJECTS : MINISTERS &amp; LEGISLATURE</text>
          <text x="50" y="275" fill="#ffffff" font-size="15" font-weight="700">Education, Health, Agriculture &amp; Local Govt</text>
          <text x="50" y="300" fill="#e2e8f0" font-size="11">Accountable to elected legislature | Deprived of independent taxing power</text>
          <text x="50" y="320" fill="#86efac" font-size="11" font-weight="600">Public Blame Borne by Indian Ministers</text>

          <!-- RIGHT INSET: POONA PACT 1932 -->
          <rect x="640" y="30" width="280" height="310" rx="6" fill="#713f12" stroke="#facc15" stroke-width="2"/>
          <text x="780" y="65" fill="#fef08a" font-size="12" font-weight="800" text-anchor="middle">COMMUNAL COMPROMISE</text>
          <text x="780" y="90" fill="#ffffff" font-size="16" font-weight="800" text-anchor="middle">Poona Pact (Sept 1932)</text>
          <rect x="660" y="110" width="240" height="65" rx="4" fill="#451a03"/>
          <text x="780" y="132" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">Ambedkar &amp; Gandhi Pact</text>
          <text x="780" y="150" fill="#fde047" font-size="11" text-anchor="middle">Yerwada Central Jail, Poona</text>
          <text x="780" y="166" fill="#cbd5e1" font-size="10" text-anchor="middle">Followed Fast Unto Death</text>

          <rect x="660" y="190" width="240" height="130" rx="4" fill="#0f172a"/>
          <text x="780" y="215" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">KEY CONSTITUTIONAL SHIFT</text>
          <text x="780" y="238" fill="#f87171" font-size="11" text-anchor="middle">Discarded Separate Electorates</text>
          <text x="780" y="258" fill="#4ade80" font-size="12" font-weight="700" text-anchor="middle">Adopted Joint Electorates</text>
          <text x="780" y="278" fill="#fde047" font-size="11" text-anchor="middle">Seats increased: 71 to 147</text>
          <text x="780" y="298" fill="#cbd5e1" font-size="10" text-anchor="middle">(Base for Art 330 &amp; 332)</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Central Bicameral Stepper</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Bicameral central legislature structure introduced by the Government of India Act 1919.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="100" y="80" width="320" height="240" rx="6" fill="#1e3a8a"/>
          <text x="260" y="120" fill="#fde047" font-size="14" font-weight="800" text-anchor="middle">COUNCIL OF STATE</text>
          <text x="260" y="145" fill="#ffffff" font-size="16" font-weight="800" text-anchor="middle">Upper House (60 Members)</text>
          <text x="260" y="180" fill="#93c5fd" font-size="12" text-anchor="middle">34 Elected | 26 Nominated</text>
          <text x="260" y="210" fill="#cbd5e1" font-size="11" text-anchor="middle">5-Year Tenure | Wealthy Franchise</text>

          <rect x="530" y="80" width="320" height="240" rx="6" fill="#065f46"/>
          <text x="690" y="120" fill="#fde047" font-size="14" font-weight="800" text-anchor="middle">LEGISLATIVE ASSEMBLY</text>
          <text x="690" y="145" fill="#ffffff" font-size="16" font-weight="800" text-anchor="middle">Lower House (144 Members)</text>
          <text x="690" y="180" fill="#a7f3d0" font-size="12" text-anchor="middle">104 Elected | 40 Nominated</text>
          <text x="690" y="210" fill="#d1fae5" font-size="11" text-anchor="middle">3-Year Tenure | Direct Elections</text>
        </svg>
      </div>
    `
  },
  "01C.4": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: 1935 vs 1947 Statutory Comparison Grid</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Systematic comparison between the Government of India Act 1935 and Indian Independence Act 1947.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 25%;">Constitutional Pillar</th>
              <th style="width: 38%;">Government of India Act 1935</th>
              <th style="width: 37%;">Indian Independence Act 1947</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Sovereign Foundation</strong></td>
              <td>British Crown and Westminster sovereignty. Passed by UK Parliament (321 sections, 10 schedules).</td>
              <td><span class="preview-tag tag-emerald">Full Sovereignty</span> Terminated British rule; partitioned into two independent Dominions (India and Pakistan).</td>
            </tr>
            <tr>
              <td><strong>Federal Architecture</strong></td>
              <td>Proposed All-India Federation (Provinces + Princely States) with 3 Lists (Federal 59, Provincial 54, Concurrent 36).</td>
              <td>Dominions free to frame own constitutions; British paramountcy over princely states lapsed.</td>
            </tr>
            <tr>
              <td><strong>Provincial Status</strong></td>
              <td><span class="preview-tag tag-emerald">Provincial Autonomy</span> Abolished provincial dyarchy. Responsible ministries formed in 1937.</td>
              <td>Provinces governed temporarily under 1935 Act framework with Governor discretionary vetoes lapsed.</td>
            </tr>
            <tr>
              <td><strong>Key Institutions Created</strong></td>
              <td>Federal Court (1937), Reserve Bank of India (1935), Federal Public Service Commission, Provincial PSCs.</td>
              <td>Constituent Assembly vested with dual powers: drafting Constitution and functioning as Dominion Parliament.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): The 1935 Federal Chassis to 1950 Republic Blueprint Stepper SVG</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Evolutionary progression from the 1935 administrative chassis through partition to the 1950 Sovereign Republic.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

          <!-- STEP 1: 1935 BASE -->
          <rect x="30" y="60" width="200" height="270" rx="6" fill="#1e3a8a"/>
          <text x="130" y="95" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">1935 GOI ACT</text>
          <text x="130" y="120" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">Structural Chassis</text>
          <rect x="45" y="135" width="170" height="175" rx="4" fill="#0f172a"/>
          <text x="130" y="160" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Three-Fold Lists</text>
          <text x="130" y="178" fill="#cbd5e1" font-size="10" text-anchor="middle">(Federal, Prov, Conc)</text>
          <text x="130" y="205" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Provincial Autonomy</text>
          <text x="130" y="223" fill="#cbd5e1" font-size="10" text-anchor="middle">(1937-1939 Ministries)</text>
          <text x="130" y="250" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Core Institutions</text>
          <text x="130" y="268" fill="#fde047" font-size="10" text-anchor="middle">RBI 1935 | Fed Court 1937</text>

          <!-- STEP 2: 1947 PARTITION & INDEPENDENCE -->
          <rect x="260" y="60" width="200" height="270" rx="6" fill="#7f1d1d"/>
          <text x="360" y="95" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">1947 INDEPENDENCE</text>
          <text x="360" y="120" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">Transfer of Power</text>
          <rect x="275" y="135" width="170" height="175" rx="4" fill="#450a0a"/>
          <text x="360" y="160" fill="#fca5a5" font-size="11" font-weight="700" text-anchor="middle">Partition &amp; Dominions</text>
          <text x="360" y="178" fill="#cbd5e1" font-size="10" text-anchor="middle">(India &amp; Pakistan)</text>
          <text x="360" y="205" fill="#fca5a5" font-size="11" font-weight="700" text-anchor="middle">Paramountcy Lapsed</text>
          <text x="360" y="223" fill="#cbd5e1" font-size="10" text-anchor="middle">(565 Princely States)</text>
          <text x="360" y="250" fill="#fca5a5" font-size="11" font-weight="700" text-anchor="middle">Crown Offices Abolished</text>
          <text x="360" y="268" fill="#fde047" font-size="10" text-anchor="middle">Sec of State &amp; Viceroy End</text>

          <!-- STEP 3: CONSTITUENT ASSEMBLY -->
          <rect x="490" y="60" width="200" height="270" rx="6" fill="#065f46"/>
          <text x="590" y="95" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">1946-1949 DRAFTING</text>
          <text x="590" y="120" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">Sovereign Assembly</text>
          <rect x="505" y="135" width="170" height="175" rx="4" fill="#064e3b"/>
          <text x="590" y="160" fill="#a7f3d0" font-size="11" font-weight="700" text-anchor="middle">Dual Role</text>
          <text x="590" y="178" fill="#cbd5e1" font-size="10" text-anchor="middle">(Constitution + Parliament)</text>
          <text x="590" y="205" fill="#a7f3d0" font-size="11" font-weight="700" text-anchor="middle">Drafting Committee</text>
          <text x="590" y="223" fill="#cbd5e1" font-size="10" text-anchor="middle">(Dr. B.R. Ambedkar)</text>
          <text x="590" y="250" fill="#a7f3d0" font-size="11" font-weight="700" text-anchor="middle">Synthesis of 1935</text>
          <text x="590" y="268" fill="#fde047" font-size="10" text-anchor="middle">60% Textual Continuity</text>

          <!-- STEP 4: 1950 REPUBLIC -->
          <rect x="720" y="60" width="200" height="270" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
          <text x="820" y="95" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">26 JAN 1950</text>
          <text x="820" y="120" fill="#ffffff" font-size="14" font-weight="800" text-anchor="middle">Sovereign Republic</text>
          <rect x="735" y="135" width="170" height="175" rx="4" fill="#1e293b"/>
          <text x="820" y="160" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Constitutional Supremacy</text>
          <text x="820" y="178" fill="#cbd5e1" font-size="10" text-anchor="middle">Fundamental Rights (Part III)</text>
          <text x="820" y="205" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Universal Franchise</text>
          <text x="820" y="223" fill="#cbd5e1" font-size="10" text-anchor="middle">Article 326 (All Adults)</text>
          <text x="820" y="250" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Basic Structure</text>
          <text x="820" y="268" fill="#fde047" font-size="10" text-anchor="middle">Democratic Republic</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Partition Boundary &amp; Dominion Flowchart</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Territorial redistribution and dominion mechanics following the Indian Independence Act 1947.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="300" y="40" width="350" height="60" rx="6" fill="#1e3a8a"/>
          <text x="475" y="68" fill="#fde047" font-size="12" font-weight="800" text-anchor="middle">INDIAN INDEPENDENCE ACT 1947</text>
          <text x="475" y="88" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">Termination of British Suzerainty</text>

          <line x1="400" y1="100" x2="250" y2="160" stroke="#64748b" stroke-width="3"/>
          <line x1="550" y1="100" x2="700" y2="160" stroke="#64748b" stroke-width="3"/>

          <rect x="120" y="160" width="260" height="160" rx="6" fill="#065f46"/>
          <text x="250" y="195" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">DOMINION OF INDIA</text>
          <text x="250" y="225" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">Governor-General: Lord Mountbatten</text>
          <text x="250" y="250" fill="#a7f3d0" font-size="11" text-anchor="middle">Sovereign Constituent Assembly</text>
          <text x="250" y="275" fill="#cbd5e1" font-size="10" text-anchor="middle">Integration of 550+ States (Patel)</text>

          <rect x="570" y="160" width="260" height="160" rx="6" fill="#0f172a"/>
          <text x="700" y="195" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">DOMINION OF PAKISTAN</text>
          <text x="700" y="225" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">Governor-General: M.A. Jinnah</text>
          <text x="700" y="250" fill="#38bdf8" font-size="11" text-anchor="middle">Separate Constituent Assembly</text>
          <text x="700" y="275" fill="#cbd5e1" font-size="10" text-anchor="middle">West &amp; East Wings</text>
        </svg>
      </div>
    `
  },
  "01C-master": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: Master Crown Rule Timeline Stepper</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Ninety-year evolutionary timeline of direct Crown rule from the 1858 takeover to 1947 independence.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <line x1="50" y1="200" x2="900" y2="200" stroke="#cbd5e1" stroke-width="4"/>

          <circle cx="100" cy="200" r="16" fill="#1e3a8a"/>
          <text x="100" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1858</text>
          <text x="100" y="240" fill="#475569" font-size="10" text-anchor="middle">Crown Takeover</text>

          <circle cx="240" cy="200" r="16" fill="#1e3a8a"/>
          <text x="240" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1861</text>
          <text x="240" y="240" fill="#475569" font-size="10" text-anchor="middle">Portfolio &amp; Reps</text>

          <circle cx="380" cy="200" r="16" fill="#1e3a8a"/>
          <text x="380" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1892</text>
          <text x="380" y="240" fill="#475569" font-size="10" text-anchor="middle">Budget Debate</text>

          <circle cx="520" cy="200" r="16" fill="#7f1d1d"/>
          <text x="520" y="170" fill="#7f1d1d" font-size="12" font-weight="800" text-anchor="middle">1909</text>
          <text x="520" y="240" fill="#475569" font-size="10" text-anchor="middle">Communal Vote</text>

          <circle cx="660" cy="200" r="16" fill="#1e3a8a"/>
          <text x="660" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1919</text>
          <text x="660" y="240" fill="#475569" font-size="10" text-anchor="middle">Dyarchy &amp; Lists</text>

          <circle cx="790" cy="200" r="16" fill="#065f46"/>
          <text x="790" y="170" fill="#065f46" font-size="12" font-weight="800" text-anchor="middle">1935</text>
          <text x="790" y="240" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle">Federal Chassis</text>

          <circle cx="890" cy="200" r="16" fill="#0f172a"/>
          <text x="890" y="170" fill="#0f172a" font-size="12" font-weight="800" text-anchor="middle">1947</text>
          <text x="890" y="240" fill="#0f172a" font-size="10" font-weight="700" text-anchor="middle">Independence</text>
        </svg>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Master Crown Comparison Matrix</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Comprehensive comparison across six foundational Crown Rule statutes.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th>Vector</th>
              <th>1858 Act</th>
              <th>1861 Councils</th>
              <th>1909 Morley-Minto</th>
              <th>1919 Dyarchy</th>
              <th>1935 GOI Act</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>London Office</strong></td>
              <td>Sec of State (15 Council)</td>
              <td>Sec of State</td>
              <td>Sec of State</td>
              <td>High Commissioner created</td>
              <td>Council of India abolished</td>
            </tr>
            <tr>
              <td><strong>Indian Executive</strong></td>
              <td>Viceroy of India</td>
              <td>Portfolio System</td>
              <td>SP Sinha Law Member</td>
              <td>3 of 6 Indian members</td>
              <td>Federal Executive (Dyarchy)</td>
            </tr>
            <tr>
              <td><strong>Indian Representation</strong></td>
              <td>None</td>
              <td>3 Nominated Non-officials</td>
              <td>Separate Muslim Electorates</td>
              <td>Communal Extended + Direct vote</td>
              <td>Communal Award retained</td>
            </tr>
            <tr>
              <td><strong>Provincial Status</strong></td>
              <td>Centralized</td>
              <td>Devolution began</td>
              <td>Non-official majority</td>
              <td><span class="preview-tag tag-crimson">Dyarchy</span></td>
              <td><span class="preview-tag tag-emerald">Provincial Autonomy</span></td>
            </tr>
            <tr>
              <td><strong>Constitutional Legacy</strong></td>
              <td>Crown Sovereignty</td>
              <td>Cabinet &amp; Ordinances</td>
              <td>Communal Politics</td>
              <td>Bicameralism &amp; PSC</td>
              <td><span class="preview-tag tag-navy">1950 Chassis (60%)</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    `
  }'''

# Insert c_previews right after 01B-master block in visualPreviews
target = '      </div>\\n    `\\n  }\\n};'
replacement = '      </div>\\n    `\\n  },\\n' + c_previews + '\\n};'

if target in content:
    content = content.replace(target, replacement)
    print("Injected 01C visual previews successfully!")
else:
    print("Trying alternative target...")
    # Find visualPreviews end
    pos = content.find("function getVisualPreview(atomKey, optionId)")
    if pos != -1:
        # Find closing brace of visualPreviews
        brace_pos = content.rfind("};", 0, pos)
        content = content[:brace_pos] + ",\n" + c_previews + "\n" + content[brace_pos:]
        print("Injected via alternative target!")

# Clean dashes
for ch in ['\\u2014', '\\u2013']:
    if ch in content:
        content = content.replace(ch, ' - ')

open(path, 'w', encoding='utf-8').write(content)
print('Done enriching blueprint-studio.html!')

