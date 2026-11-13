# Script to generate rich visual representations for Option A, Option B, and Option C
# and embed them into subjects/polity/blueprint-studio.html.
# Strict Zero-Dash invariant enforced.

import os
import re

html_path = os.path.abspath("subjects/polity/blueprint-studio.html")

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Let us verify if content has dash before
for ch in ['\u2014', '\u2013']:
    if ch in content:
        print("Found dash before processing!")

# Visual previews dictionary to be injected into JavaScript in blueprint-studio.html
previews_js = '''
const visualPreviews = {
  "01B.1": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: Side-by-Side Asymmetry Table</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Comparative 4-column matrix illustrating structural asymmetry between revenue extraction and public duty under Clive's Dual Government (1765 to 1772).</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 22%;">Institutional Realm</th>
              <th style="width: 26%;">East India Company (Diwani)</th>
              <th style="width: 26%;">Nawab of Bengal (Nizamat)</th>
              <th style="width: 26%;">Constitutional Faultline &amp; Exam Trap</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Legal Anchor</strong></td>
              <td>Treaty of Allahabad (August 1765) granted by Mughal Emperor Shah Alam II.</td>
              <td>Treaty with Mir Jafar (1765) and minor Nawab Najm-ud-Daulah.</td>
              <td><span class="preview-tag tag-crimson">Asymmetry</span> Company held legal sanction from Delhi, ignoring provincial court.</td>
            </tr>
            <tr>
              <td><strong>Primary Functions</strong></td>
              <td>Collection of all land revenue, customs, and civil judicature (Diwani Adalat).</td>
              <td>Criminal justice (Faujdari Adalat), peace keeping, and public welfare.</td>
              <td><span class="preview-tag tag-amber">Structural Divorce</span> Complete divorce between power of purse and public duty.</td>
            </tr>
            <tr>
              <td><strong>Financial Resources</strong></td>
              <td>Net surplus extracted: Over 2.5 Crore rupees annually siphoned to Fort William.</td>
              <td>Fixed annual pension: 53 Lakh rupees (rapidly cut to 32 Lakhs and 16 Lakhs).</td>
              <td><span class="preview-tag tag-crimson">Fiscal Starvation</span> Nawab had zero funds to maintain police or famine relief depots.</td>
            </tr>
            <tr>
              <td><strong>Enforcement Power</strong></td>
              <td>Sole command over military garrison, European regiments, and sepoy battalions.</td>
              <td>Disarmed and reliant on Company resident for territorial defense.</td>
              <td><span class="preview-tag tag-navy">Coercion</span> Company collected maximum tax by force while refusing responsibility.</td>
            </tr>
            <tr>
              <td><strong>Catastrophic Outcome</strong></td>
              <td>Declared 12.5% dividend in London during severe drought (1769 to 1770).</td>
              <td>Paralyzed and unable to import grain or waive peasant revenue demands.</td>
              <td><span class="preview-tag tag-crimson">1770 Famine</span> 10 million peasants died (1/3rd of population), bankrupting EIC and forcing 1773 Act.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Dual-Authority Friction Swimlane SVG</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Horizontal authority tracks showing revenue extraction flowing upward to London while public welfare collapses downward into the 1770 famine.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <defs>
            <linearGradient id="gNavy1" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#0f172a"/>
              <stop offset="100%" stop-color="#1e3a8a"/>
            </linearGradient>
            <linearGradient id="gCrimson1" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#7f1d1d"/>
              <stop offset="100%" stop-color="#991b1b"/>
            </linearGradient>
            <linearGradient id="gFamine1" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#b91c1c"/>
              <stop offset="100%" stop-color="#450a0a"/>
            </linearGradient>
          </defs>
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- TOP TRACK: EIC DIWANI -->
          <rect x="30" y="30" width="600" height="130" rx="6" fill="url(#gNavy1)"/>
          <text x="50" y="60" fill="#93c5fd" font-size="12" font-weight="700" letter-spacing="1">UPPER TRACK: EAST INDIA COMPANY (DIWANI AUTHORITY)</text>
          <text x="50" y="85" fill="#ffffff" font-size="15" font-weight="700">Treaty of Allahabad (1765) : Clive Acquires Diwani</text>
          <text x="50" y="110" fill="#e2e8f0" font-size="12">Territories: Bengal, Bihar, Orissa | Revenue Control + Civil Judicature</text>
          <text x="50" y="135" fill="#fde047" font-size="12" font-weight="600">Extracted: 2.5+ Crore Rupees Net Surplus -&gt; Remitted to London Shareholders</text>
          
          <!-- ARROW DOWN WITH FRICTION -->
          <line x1="330" y1="165" x2="330" y2="235" stroke="#ef4444" stroke-width="3" stroke-dasharray="6,4"/>
          <polygon points="330,242 324,230 336,230" fill="#ef4444"/>
          <rect x="230" y="185" width="200" height="30" rx="4" fill="#ffffff" stroke="#ef4444" stroke-width="1.5"/>
          <text x="330" y="205" fill="#b91c1c" font-size="11" font-weight="700" text-anchor="middle">Power Without Responsibility</text>

          <!-- BOTTOM TRACK: NAWAB NIZAMAT -->
          <rect x="30" y="245" width="600" height="130" rx="6" fill="url(#gCrimson1)"/>
          <text x="50" y="275" fill="#fca5a5" font-size="12" font-weight="700" letter-spacing="1">LOWER TRACK: NAWAB OF BENGAL (NIZAMAT DUTY)</text>
          <text x="50" y="300" fill="#ffffff" font-size="15" font-weight="700">Administration, Police &amp; Criminal Justice (Faujdari)</text>
          <text x="50" y="325" fill="#fee2e2" font-size="12">Nominal Sovereignty: Held Sole Legal Duty for Welfare &amp; Public Protection</text>
          <text x="50" y="350" fill="#fef08a" font-size="12" font-weight="600">Starved Treasury: Fixed Stipend Slashed 53L to 32L -&gt; Zero Famine Relief</text>

          <!-- RIGHT BLOCK: 1770 CRISIS -->
          <rect x="660" y="30" width="260" height="345" rx="8" fill="url(#gFamine1)" stroke="#f87171" stroke-width="2"/>
          <text x="790" y="70" fill="#fef08a" font-size="14" font-weight="800" text-anchor="middle">STRUCTURAL CRISIS</text>
          <text x="790" y="95" fill="#ffffff" font-size="18" font-weight="800" text-anchor="middle">1770 Bengal Famine</text>
          
          <rect x="680" y="115" width="220" height="60" rx="4" fill="rgba(0,0,0,0.3)"/>
          <text x="790" y="138" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">10 Million Peasant Deaths</text>
          <text x="790" y="158" fill="#fca5a5" font-size="11" text-anchor="middle">(One Third of Bengal Population)</text>
          
          <rect x="680" y="190" width="220" height="75" rx="4" fill="rgba(0,0,0,0.3)"/>
          <text x="790" y="212" fill="#fde047" font-size="12" font-weight="700" text-anchor="middle">Company Bankruptcy</text>
          <text x="790" y="232" fill="#e2e8f0" font-size="11" text-anchor="middle">EIC Appeals to Crown for</text>
          <text x="790" y="250" fill="#e2e8f0" font-size="11" text-anchor="middle">1 Million Pound Bailout</text>

          <rect x="680" y="280" width="220" height="75" rx="4" fill="#1e3a8a" stroke="#60a5fa" stroke-width="1.5"/>
          <text x="790" y="305" fill="#93c5fd" font-size="11" font-weight="700" text-anchor="middle">CONSTITUTIONAL CATALYST</text>
          <text x="790" y="325" fill="#ffffff" font-size="13" font-weight="800" text-anchor="middle">Regulating Act of 1773</text>
          <text x="790" y="343" fill="#cbd5e1" font-size="10" text-anchor="middle">First Parliamentary Statute</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Geographic Territory Radial</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Territorial nodes mapping Calcutta, Murshidabad, Delhi, and London showing the financial extraction network.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- CENTER NODE -->
          <circle cx="475" cy="200" r="75" fill="#1e3a8a" stroke="#3b82f6" stroke-width="3"/>
          <text x="475" y="190" fill="#fde047" font-size="13" font-weight="800" text-anchor="middle">BENGAL SUBAH</text>
          <text x="475" y="210" fill="#ffffff" font-size="15" font-weight="700" text-anchor="middle">1765 DIWANI</text>
          <text x="475" y="230" fill="#93c5fd" font-size="10" text-anchor="middle">2.5 Crore Tax Hub</text>

          <!-- RADIAL 1: CALCUTTA -->
          <circle cx="200" cy="90" r="55" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
          <text x="200" y="80" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">CALCUTTA</text>
          <text x="200" y="98" fill="#93c5fd" font-size="10" text-anchor="middle">Fort William</text>
          <text x="200" y="114" fill="#fde047" font-size="10" font-weight="600" text-anchor="middle">EIC Army &amp; Cash</text>
          <line x1="250" y1="110" x2="410" y2="170" stroke="#0284c7" stroke-width="2"/>

          <!-- RADIAL 2: MURSHIDABAD -->
          <circle cx="200" cy="310" r="55" fill="#7f1d1d" stroke="#f87171" stroke-width="2"/>
          <text x="200" y="300" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">MURSHIDABAD</text>
          <text x="200" y="318" fill="#fca5a5" font-size="10" text-anchor="middle">Nawab Court</text>
          <text x="200" y="334" fill="#fef08a" font-size="10" font-weight="600" text-anchor="middle">Starved Nizamat</text>
          <line x1="250" y1="290" x2="410" y2="230" stroke="#dc2626" stroke-width="2"/>

          <!-- RADIAL 3: DELHI -->
          <circle cx="750" cy="90" r="55" fill="#713f12" stroke="#facc15" stroke-width="2"/>
          <text x="750" y="80" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">DELHI</text>
          <text x="750" y="98" fill="#fef08a" font-size="10" text-anchor="middle">Shah Alam II</text>
          <text x="750" y="114" fill="#fde047" font-size="10" font-weight="600" text-anchor="middle">26 Lakh Tribute</text>
          <line x1="700" y1="110" x2="540" y2="170" stroke="#eab308" stroke-width="2"/>

          <!-- RADIAL 4: LONDON -->
          <circle cx="750" cy="310" r="55" fill="#14532d" stroke="#4ade80" stroke-width="2"/>
          <text x="750" y="300" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">LONDON</text>
          <text x="750" y="318" fill="#bbf7d0" font-size="10" text-anchor="middle">Leadenhall St</text>
          <text x="750" y="334" fill="#86efac" font-size="10" font-weight="600" text-anchor="middle">Dividends &amp; Debt</text>
          <line x1="700" y1="290" x2="540" y2="230" stroke="#16a34a" stroke-width="2"/>
        </svg>
      </div>
    `
  },
  "01B.2": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: Tabular Provisions vs Defects Table</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Statutory matrix evaluating the Regulating Act 1773 mechanisms, operational failures, and rectifications under the Act of Settlement 1781.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 25%;">1773 Statutory Provision</th>
              <th style="width: 35%;">Institutional Friction &amp; Flaw</th>
              <th style="width: 40%;">1781 Settlement Act Correction</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Governor-General &amp; Council of 4</strong> (Hastings, Francis, Clavering, Monson, Barwell)</td>
              <td>Decisions by majority vote. Philip Francis faction formed hostile majority (3 vs 1), completely paralyzing Hastings.</td>
              <td>Governor-General retained casting vote; paved path for 1786 Cornwallis override veto in emergencies.</td>
            </tr>
            <tr>
              <td><strong>Supreme Court at Calcutta (1774)</strong> (Sir Elijah Impey + 3 Puisne Judges)</td>
              <td>Jurisdiction left undefined. Supreme Court issued writs against provincial revenue collectors and zamindars.</td>
              <td><span class="preview-tag tag-emerald">Revenue Immunity</span> Excluded revenue matters and official government acts from Supreme Court jurisdiction.</td>
            </tr>
            <tr>
              <td><strong>Application of English Law</strong></td>
              <td>Court applied English felony statutes to Indian subjects, culminating in execution of Raja Nand Kumar for forgery (1775).</td>
              <td><span class="preview-tag tag-navy">Personal Law</span> Mandated that Hindu law apply to Hindus and Mohammedan law to Muslims.</td>
            </tr>
            <tr>
              <td><strong>Subordination of Presidencies</strong> (Bombay and Madras)</td>
              <td>Subordinated only in war and peace, but ambiguous exceptions allowed Bombay and Madras to wage unilateral wars.</td>
              <td>Supervisory primacy tightened, culminating in absolute central control under 1784 Pitt's India Act.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Courtroom Clash Storyboard SVG</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Visual storyboard depicting executive council deadlocks, courtroom flashpoints, and the 1781 official immunity shield.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- LEFT BOX: EXECUTIVE COUNCIL -->
          <rect x="30" y="30" width="380" height="220" rx="6" fill="#1e293b" stroke="#334155" stroke-width="1.5"/>
          <text x="50" y="60" fill="#94a3b8" font-size="11" font-weight="700" letter-spacing="1">EXECUTIVE CHAMBER : FORT WILLIAM</text>
          <text x="50" y="85" fill="#ffffff" font-size="15" font-weight="700">Gov-Gen Warren Hastings in Council</text>
          <rect x="50" y="100" width="340" height="60" rx="4" fill="#0f172a"/>
          <text x="65" y="122" fill="#f87171" font-size="12" font-weight="600">Majority Rule Deadlock: 4 Councilors</text>
          <text x="65" y="142" fill="#cbd5e1" font-size="11">Francis, Clavering, Monson outvote Hastings</text>
          <text x="50" y="185" fill="#fde047" font-size="12" font-weight="600">Provincial Revenue Collectors Arrested by SC</text>
          <text x="50" y="210" fill="#93c5fd" font-size="11">Kasijora Case (1779) : Army stops Court Bailiffs</text>

          <!-- RIGHT BOX: SUPREME COURT -->
          <rect x="540" y="30" width="380" height="220" rx="6" fill="#1e3a8a" stroke="#2563eb" stroke-width="1.5"/>
          <text x="560" y="60" fill="#93c5fd" font-size="11" font-weight="700" letter-spacing="1">JUDICIAL BENCH : ROYAL CHARTER 1774</text>
          <text x="560" y="85" fill="#ffffff" font-size="15" font-weight="700">Supreme Court of Judicature (Calcutta)</text>
          <rect x="560" y="100" width="340" height="60" rx="4" fill="#0f172a"/>
          <text x="575" y="122" fill="#fde047" font-size="12" font-weight="600">Chief Justice Sir Elijah Impey + 3 Judges</text>
          <text x="575" y="142" fill="#cbd5e1" font-size="11">English King Bench Jurisdiction Asserted</text>
          <text x="560" y="185" fill="#fca5a5" font-size="12" font-weight="600">Trial of Raja Nand Kumar (1775)</text>
          <text x="560" y="210" fill="#e2e8f0" font-size="11">Executed for Forgery under English Common Law</text>

          <!-- CENTER CLASH LIGHTNING -->
          <line x1="410" y1="130" x2="540" y2="130" stroke="#ef4444" stroke-width="3" stroke-dasharray="6,4"/>
          <circle cx="475" cy="130" r="28" fill="#dc2626"/>
          <text x="475" y="135" fill="#ffffff" font-size="11" font-weight="800" text-anchor="middle">CLASH</text>

          <!-- BOTTOM IMMUNITY SHIELD -->
          <rect x="30" y="270" width="890" height="100" rx="6" fill="#065f46" stroke="#10b981" stroke-width="2"/>
          <text x="475" y="300" fill="#a7f3d0" font-size="12" font-weight="700" text-anchor="middle" letter-spacing="1">STATUTORY SETTLEMENT</text>
          <text x="475" y="325" fill="#ffffff" font-size="16" font-weight="800" text-anchor="middle">Act of Settlement 1781 (Declaratory Act)</text>
          <text x="475" y="350" fill="#ecfdf5" font-size="12" text-anchor="middle">Official Immunity Shield: Gov-Gen &amp; Council exempt from SC | Revenue matters barred | Personal laws preserved</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Organogram of Central Administration</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Hierarchical organogram from British Parliament down to the subordinate Presidencies.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- LEVEL 1: PARLIAMENT -->
          <rect x="350" y="25" width="250" height="50" rx="5" fill="#1e3a8a"/>
          <text x="475" y="55" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">British Parliament (Lord North)</text>

          <!-- CONNECTOR -->
          <line x1="475" y1="75" x2="475" y2="105" stroke="#64748b" stroke-width="2"/>

          <!-- LEVEL 2: COURT OF DIRECTORS -->
          <rect x="350" y="105" width="250" height="50" rx="5" fill="#0f172a"/>
          <text x="475" y="135" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">Court of Directors (Leadenhall St)</text>

          <!-- CONNECTOR -->
          <line x1="475" y1="155" x2="475" y2="185" stroke="#64748b" stroke-width="2"/>

          <!-- LEVEL 3: GOV GEN IN COUNCIL -->
          <rect x="275" y="185" width="400" height="60" rx="6" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
          <text x="475" y="210" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">CENTRAL EXECUTIVE</text>
          <text x="475" y="232" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">Governor-General of Bengal (Hastings) + 4 Councilors</text>

          <!-- SUBORDINATE ARROWS -->
          <line x1="375" y1="245" x2="250" y2="295" stroke="#64748b" stroke-width="2"/>
          <line x1="575" y1="245" x2="700" y2="295" stroke="#64748b" stroke-width="2"/>

          <!-- LEVEL 4: PRESIDENCIES -->
          <rect x="150" y="295" width="200" height="60" rx="5" fill="#334155"/>
          <text x="250" y="322" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">Madras Presidency</text>
          <text x="250" y="342" fill="#94a3b8" font-size="11" text-anchor="middle">Subordinated in War/Peace</text>

          <rect x="600" y="295" width="200" height="60" rx="5" fill="#334155"/>
          <text x="700" y="322" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">Bombay Presidency</text>
          <text x="700" y="342" fill="#94a3b8" font-size="11" text-anchor="middle">Subordinated in War/Peace</text>
        </svg>
      </div>
    `
  },
  "01B.3": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: 3-Act Tabular Matrix</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Systematic structural comparison between the 1773 Regulating Act, 1784 Pitt's India Act, and 1786 Amendment Act.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 20%;">Constitutional Dimension</th>
              <th style="width: 26%;">Regulating Act 1773</th>
              <th style="width: 27%;">Pitt's India Act 1784</th>
              <th style="width: 27%;">Amendment Act of 1786</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>London Executive Control</strong></td>
              <td>Court of Directors only, reporting financial records to British Treasury.</td>
              <td><span class="preview-tag tag-navy">Double Government</span> 6-member Board of Control (Privy Councilors) instituted over political affairs.</td>
              <td>Retained Board of Control superintendence over all civil and military decisions.</td>
            </tr>
            <tr>
              <td><strong>Territorial Terminology</strong></td>
              <td>"Company Possessions" in the East Indies.</td>
              <td>First official statutory declaration: <span class="preview-tag tag-amber">"British Possessions in India"</span>.</td>
              <td>Reaffirmed Crown sovereign claim over Company territories.</td>
            </tr>
            <tr>
              <td><strong>Calcutta Council Architecture</strong></td>
              <td>Governor-General + 4 Councilors. Strict majority voting paralyzed Hastings.</td>
              <td>Council reduced to 3 members. Governor-General needed only one supporter to break ties.</td>
              <td>Council of 3 maintained, but overriding power introduced.</td>
            </tr>
            <tr>
              <td><strong>Governor-General Powers</strong></td>
              <td>First among equals; no individual veto power over Council.</td>
              <td>No veto power; still bound by Council majority decisions.</td>
              <td><span class="preview-tag tag-crimson">Lord Cornwallis Veto</span> Absolute override power in extraordinary cases affecting peace/safety.</td>
            </tr>
            <tr>
              <td><strong>Military Command</strong></td>
              <td>Separate Commander-in-Chief with independent seat in Council.</td>
              <td>Commander-in-Chief retained separate executive appointment.</td>
              <td><span class="preview-tag tag-emerald">Civil-Military Fusion</span> Governor-General appointed Commander-in-Chief of all forces.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Dual-Channel Power Architecture Swimlane</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Parallel London tracks showing Crown ministerial control vs commercial company management converging in Calcutta.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

          <!-- TOP TRACK: BOARD OF CONTROL -->
          <rect x="30" y="30" width="480" height="130" rx="6" fill="#1e3a8a"/>
          <text x="50" y="60" fill="#93c5fd" font-size="12" font-weight="700" letter-spacing="1">CROWN CHANNEL : SYSTEM OF DOUBLE GOVERNMENT</text>
          <text x="50" y="85" fill="#ffffff" font-size="15" font-weight="700">Board of Control (6 Privy Councilors)</text>
          <text x="50" y="110" fill="#cbd5e1" font-size="12">Headed by Chancellor of Exchequer &amp; Secretary of State</text>
          <text x="50" y="135" fill="#fde047" font-size="12" font-weight="600">Superintends: Civil, Military &amp; Revenue Revenues of "British Possessions"</text>

          <!-- BOTTOM TRACK: COURT OF DIRECTORS -->
          <rect x="30" y="220" width="480" height="130" rx="6" fill="#0f172a"/>
          <text x="50" y="250" fill="#94a3b8" font-size="12" font-weight="700" letter-spacing="1">COMMERCIAL CHANNEL : EAST INDIA COMPANY</text>
          <text x="50" y="275" fill="#ffffff" font-size="15" font-weight="700">Court of Directors (24 Directors)</text>
          <text x="50" y="300" fill="#cbd5e1" font-size="12">Elected by Proprietors at Leadenhall Street, London</text>
          <text x="50" y="325" fill="#86efac" font-size="12" font-weight="600">Retains: Commercial Trade Operations &amp; Coveted Patronage Appointments</text>

          <!-- CONVERGENCE ARROWS -->
          <line x1="510" y1="95" x2="620" y2="160" stroke="#1e3a8a" stroke-width="3"/>
          <line x1="510" y1="285" x2="620" y2="220" stroke="#0f172a" stroke-width="3"/>

          <!-- CONVERGENCE BOX: GOV GEN IN COUNCIL -->
          <rect x="620" y="110" width="300" height="160" rx="8" fill="#1e293b" stroke="#3b82f6" stroke-width="2"/>
          <text x="770" y="140" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">CONVERGENCE IN CALCUTTA</text>
          <text x="770" y="165" fill="#ffffff" font-size="15" font-weight="800" text-anchor="middle">Governor-General in Council</text>
          <text x="770" y="190" fill="#e2e8f0" font-size="12" text-anchor="middle">Executive Council Reduced: 4 to 3 Members</text>
          
          <rect x="640" y="205" width="260" height="50" rx="4" fill="#713f12" stroke="#facc15" stroke-width="1.5"/>
          <text x="770" y="225" fill="#fef08a" font-size="11" font-weight="800" text-anchor="middle">1786 CORNWALLIS REFORM</text>
          <text x="770" y="243" fill="#ffffff" font-size="11" text-anchor="middle">Veto Power + Commander-in-Chief</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Imperial Hierarchy Circles</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Concentric circular representation of British imperial control over Indian territories.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

          <circle cx="475" cy="200" r="170" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>
          <text x="475" y="55" fill="#1e3a8a" font-size="13" font-weight="800" text-anchor="middle">TIER 1: BRITISH CROWN &amp; PARLIAMENT</text>

          <circle cx="475" cy="200" r="125" fill="#e0e7ff" stroke="#6366f1" stroke-width="2"/>
          <text x="475" y="105" fill="#4338ca" font-size="12" font-weight="700" text-anchor="middle">TIER 2: BOARD OF CONTROL (MINISTERS)</text>

          <circle cx="475" cy="200" r="80" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>
          <text x="475" y="155" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">TIER 3: COURT OF DIRECTORS</text>

          <circle cx="475" cy="200" r="40" fill="#1e293b"/>
          <text x="475" y="195" fill="#38bdf8" font-size="10" font-weight="700" text-anchor="middle">GOV-GEN</text>
          <text x="475" y="210" fill="#ffffff" font-size="10" font-weight="700" text-anchor="middle">CALCUTTA</text>
        </svg>
      </div>
    `
  },
  "01B.4": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: 4-Column Statutory Evolution Grid</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Detailed comparison across the four successive 20-year Charter Acts (1793, 1813, 1833, 1853).</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th style="width: 15%;">Charter Act</th>
              <th style="width: 25%;">Trade Monopoly Status</th>
              <th style="width: 30%;">Executive &amp; Legislative Architecture</th>
              <th style="width: 30%;">Civil Service &amp; Social Provisions</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1793</strong> (33 Geo. III, c. 52)</td>
              <td>Monopoly renewed for 20 years.</td>
              <td>Governor-General overriding power confirmed for all future Governors. Subordination of Bombay/Madras strengthened.</td>
              <td>Salaries of Board of Control staff charged to Indian revenues (institutionalized financial drain).</td>
            </tr>
            <tr>
              <td><strong>1813</strong> (53 Geo. III, c. 155)</td>
              <td><span class="preview-tag tag-crimson">Monopoly Broken</span> Ended in India; preserved only in Tea and China trade.</td>
              <td>Crown asserted explicit constitutional sovereignty over Company possessions.</td>
              <td>Allocated Rs 1 Lakh for education; permitted Christian missionaries to propagate religion.</td>
            </tr>
            <tr>
              <td><strong>1833</strong> (3 &amp; 4 Will. IV, c. 85)</td>
              <td><span class="preview-tag tag-crimson">Commercial Death</span> Company completely ceased trading; converted to administrative trustee.</td>
              <td><span class="preview-tag tag-navy">Governor-General of India</span> (Bentinck). Exclusive all-India legislative power. Law Member (Macaulay) added.</td>
              <td>Section 87 non-discrimination principle. First Law Commission (1834) appointed to draft penal code.</td>
            </tr>
            <tr>
              <td><strong>1853</strong> (16 &amp; 17 Vict., c. 95)</td>
              <td>No fixed 20-year term renewal, signaling impending direct Crown takeover.</td>
              <td><span class="preview-tag tag-emerald">Mini-Parliament</span> Separated executive and legislative functions. 12-member Legislative Council with 4 local reps.</td>
              <td>Introduced open competitive examination for civil services (Macaulay Committee 1854).</td>
            </tr>
          </tbody>
        </table>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): 4-Stage Centralization Ladder &amp; Parliamentary Embryo Stepper</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Ascending staircase from fiscal exploitation to legislative specialization and competitive meritocracy.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

          <!-- STAIR 1: 1793 -->
          <rect x="40" y="280" width="200" height="90" rx="6" fill="#334155"/>
          <text x="140" y="305" fill="#fde047" font-size="12" font-weight="800" text-anchor="middle">STAGE 1 : 1793</text>
          <text x="140" y="325" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">Fiscal Drain Institutionalized</text>
          <text x="140" y="345" fill="#cbd5e1" font-size="10" text-anchor="middle">Monopoly +20 Yrs | Board Paid by India</text>
          <text x="140" y="360" fill="#94a3b8" font-size="10" text-anchor="middle">Bengal Regulation I: Zamindari</text>

          <!-- STAIR 2: 1813 -->
          <rect x="260" y="200" width="200" height="170" rx="6" fill="#1e3a8a"/>
          <text x="360" y="225" fill="#fde047" font-size="12" font-weight="800" text-anchor="middle">STAGE 2 : 1813</text>
          <text x="360" y="245" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">Free Trade Breach</text>
          <text x="360" y="265" fill="#93c5fd" font-size="10" text-anchor="middle">Monopoly Ends (Tea/China Kept)</text>
          <text x="360" y="285" fill="#cbd5e1" font-size="10" text-anchor="middle">Rs 1 Lakh Education Grant</text>
          <text x="360" y="305" fill="#cbd5e1" font-size="10" text-anchor="middle">Missionaries Permitted</text>

          <!-- STAIR 3: 1833 -->
          <rect x="480" y="120" width="200" height="250" rx="6" fill="#0f172a"/>
          <text x="580" y="145" fill="#fde047" font-size="12" font-weight="800" text-anchor="middle">STAGE 3 : 1833</text>
          <text x="580" y="165" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">Centralization Zenith</text>
          <text x="580" y="185" fill="#38bdf8" font-size="10" text-anchor="middle">Governor-General of India (Bentinck)</text>
          <text x="580" y="205" fill="#e2e8f0" font-size="10" text-anchor="middle">Commercial Operations Abolished</text>
          <text x="580" y="225" fill="#e2e8f0" font-size="10" text-anchor="middle">4th Member: Macaulay Law Member</text>
          <text x="580" y="245" fill="#e2e8f0" font-size="10" text-anchor="middle">Section 87 Non-Discrimination</text>

          <!-- STAIR 4: 1853 -->
          <rect x="700" y="40" width="210" height="330" rx="6" fill="#065f46" stroke="#10b981" stroke-width="2"/>
          <text x="805" y="65" fill="#fde047" font-size="12" font-weight="800" text-anchor="middle">STAGE 4 : 1853</text>
          <text x="805" y="85" fill="#ffffff" font-size="13" font-weight="800" text-anchor="middle">Parliamentary Embryo</text>
          <text x="805" y="110" fill="#a7f3d0" font-size="10" text-anchor="middle">Executive &amp; Legislative Separated</text>
          <text x="805" y="130" fill="#ffffff" font-size="10" font-weight="700" text-anchor="middle">12-Member Legislative Council</text>
          <text x="805" y="150" fill="#a7f3d0" font-size="10" text-anchor="middle">Local Rep: Madras, Bombay, Bengal, Agra</text>
          <text x="805" y="175" fill="#fef08a" font-size="10" font-weight="700" text-anchor="middle">Open Competition Civil Service</text>
          <text x="805" y="195" fill="#ffffff" font-size="10" text-anchor="middle">Macaulay Committee (1854)</text>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option C: Council Geometry Network</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Evolutionary diagrams tracking the expansion of Council seats from 1773 to 1853.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

          <!-- 1773 -->
          <rect x="40" y="100" width="180" height="200" rx="6" fill="#1e293b"/>
          <text x="130" y="130" fill="#93c5fd" font-size="12" font-weight="700" text-anchor="middle">1773 ACT</text>
          <text x="130" y="155" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">1 GG + 4 Councilors</text>
          <circle cx="130" cy="200" r="16" fill="#38bdf8"/>
          <circle cx="90" cy="240" r="12" fill="#94a3b8"/><circle cx="115" cy="240" r="12" fill="#94a3b8"/>
          <circle cx="145" cy="240" r="12" fill="#94a3b8"/><circle cx="170" cy="240" r="12" fill="#94a3b8"/>
          <text x="130" y="280" fill="#f87171" font-size="10" text-anchor="middle">Majority Vote Friction</text>

          <!-- 1784 -->
          <rect x="260" y="100" width="180" height="200" rx="6" fill="#1e293b"/>
          <text x="350" y="130" fill="#93c5fd" font-size="12" font-weight="700" text-anchor="middle">1784 PITT'S</text>
          <text x="350" y="155" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">1 GG + 3 Councilors</text>
          <circle cx="350" cy="200" r="16" fill="#38bdf8"/>
          <circle cx="310" cy="240" r="12" fill="#94a3b8"/><circle cx="350" cy="240" r="12" fill="#94a3b8"/>
          <circle cx="390" cy="240" r="12" fill="#94a3b8"/>
          <text x="350" y="280" fill="#fde047" font-size="10" text-anchor="middle">Casting Vote Working</text>

          <!-- 1833 -->
          <rect x="480" y="100" width="180" height="200" rx="6" fill="#1e293b"/>
          <text x="570" y="130" fill="#93c5fd" font-size="12" font-weight="700" text-anchor="middle">1833 CHARTER</text>
          <text x="570" y="155" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">1 GGI + 3 + 1 Law</text>
          <circle cx="570" cy="200" r="16" fill="#38bdf8"/>
          <circle cx="530" cy="240" r="12" fill="#94a3b8"/><circle cx="555" cy="240" r="12" fill="#94a3b8"/><circle cx="580" cy="240" r="12" fill="#94a3b8"/>
          <circle cx="610" cy="240" r="12" fill="#eab308"/>
          <text x="570" y="280" fill="#fde047" font-size="10" text-anchor="middle">4th Ordinary Law Member</text>

          <!-- 1853 -->
          <rect x="700" y="80" width="210" height="240" rx="6" fill="#065f46" stroke="#10b981" stroke-width="2"/>
          <text x="805" y="110" fill="#a7f3d0" font-size="12" font-weight="700" text-anchor="middle">1853 CHARTER</text>
          <text x="805" y="135" fill="#ffffff" font-size="14" font-weight="800" text-anchor="middle">12-Member Council</text>
          <text x="805" y="160" fill="#fef08a" font-size="11" text-anchor="middle">Executive: 6 Members</text>
          <text x="805" y="180" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">+ 6 Legislative Councilors</text>
          <text x="805" y="200" fill="#a7f3d0" font-size="10" text-anchor="middle">(CJ, Puisne Judge, 4 Local Reps)</text>
          <rect x="720" y="220" width="170" height="40" rx="4" fill="#0f172a"/>
          <text x="805" y="245" fill="#fde047" font-size="10" font-weight="700" text-anchor="middle">Separation of Powers</text>
        </svg>
      </div>
    `
  },
  "01B-master": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option A: Master Timeline Stepper</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Chronological overview of the legal transformation from mercantile trade to imperial bureaucracy.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; max-height: 440px;">
          <rect x="10" y="10" width="930" height="380" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <line x1="50" y1="200" x2="900" y2="200" stroke="#cbd5e1" stroke-width="4"/>

          <!-- NODES -->
          <circle cx="100" cy="200" r="16" fill="#1e3a8a"/>
          <text x="100" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1765</text>
          <text x="100" y="240" fill="#475569" font-size="10" text-anchor="middle">Diwani Grant</text>

          <circle cx="230" cy="200" r="16" fill="#1e3a8a"/>
          <text x="230" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1773</text>
          <text x="230" y="240" fill="#475569" font-size="10" text-anchor="middle">Regulating Act</text>

          <circle cx="360" cy="200" r="16" fill="#1e3a8a"/>
          <text x="360" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1784</text>
          <text x="360" y="240" fill="#475569" font-size="10" text-anchor="middle">Pitt's India Act</text>

          <circle cx="490" cy="200" r="16" fill="#1e3a8a"/>
          <text x="490" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1793</text>
          <text x="490" y="240" fill="#475569" font-size="10" text-anchor="middle">Charter Act</text>

          <circle cx="620" cy="200" r="16" fill="#1e3a8a"/>
          <text x="620" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1813</text>
          <text x="620" y="240" fill="#475569" font-size="10" text-anchor="middle">Free Trade</text>

          <circle cx="750" cy="200" r="16" fill="#1e3a8a"/>
          <text x="750" y="170" fill="#1e3a8a" font-size="12" font-weight="800" text-anchor="middle">1833</text>
          <text x="750" y="240" fill="#475569" font-size="10" text-anchor="middle">GG of India</text>

          <circle cx="880" cy="200" r="16" fill="#065f46"/>
          <text x="880" y="170" fill="#065f46" font-size="12" font-weight="800" text-anchor="middle">1853</text>
          <text x="880" y="240" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle">Legislative Council</text>
        </svg>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.75rem; font-size: 1.05rem;">Option B (Selected): Mega Comparison Matrix</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Master comparative matrix synthesizing all Company Rule statutes across six core constitutional vectors.</p>
        <table class="preview-table">
          <thead>
            <tr>
              <th>Vector</th>
              <th>1773 Regulating</th>
              <th>1784 Pitt's India</th>
              <th>1813 Charter</th>
              <th>1833 Charter</th>
              <th>1853 Charter</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Head of Govt</strong></td>
              <td>Gov-Gen of Bengal</td>
              <td>Gov-Gen of Bengal</td>
              <td>Gov-Gen of Bengal</td>
              <td><span class="preview-tag tag-crimson">Gov-Gen of India</span></td>
              <td>Gov-Gen of India</td>
            </tr>
            <tr>
              <td><strong>Executive Council</strong></td>
              <td>4 Members (Majority)</td>
              <td>3 Members</td>
              <td>3 Members</td>
              <td>3 Members + 1 Law</td>
              <td>Executive (4) + Legislative (6)</td>
            </tr>
            <tr>
              <td><strong>Trade Status</strong></td>
              <td>Private trade banned</td>
              <td>Commercial regulated</td>
              <td>Monopoly ended (tea/China kept)</td>
              <td><span class="preview-tag tag-crimson">Trade Completely Ended</span></td>
              <td>Subject to Crown pleasure</td>
            </tr>
            <tr>
              <td><strong>Law-Making</strong></td>
              <td>Regulations (limited)</td>
              <td>Supervised by Board</td>
              <td>Crown Sovereignty declared</td>
              <td>Centralized all-India Acts</td>
              <td><span class="preview-tag tag-emerald">Mini-Parliament Council</span></td>
            </tr>
            <tr>
              <td><strong>Civil Service</strong></td>
              <td>Patronage by Directors</td>
              <td>Patronage by Directors</td>
              <td>Haileybury College base</td>
              <td>Sec 87 non-discrimination</td>
              <td><span class="preview-tag tag-emerald">Open Competitive Exam</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    `
  }
};

function getVisualPreview(atomKey, optionId) {
  if (visualPreviews[atomKey] && visualPreviews[atomKey][optionId]) {
    return visualPreviews[atomKey][optionId];
  }
  return `
    <div style="padding: 2rem; text-align: center; color: #64748b; background: #f8fafc; border-radius: 6px;">
      <h4 style="color: #1e3a8a; margin-bottom: 0.5rem;">Visual Representation: Option \${optionId}</h4>
      <p style="font-size: 0.9rem;">Interactive visual rendering prepared for this atom configuration.</p>
    </div>
  `;
}
'''

# Find place to inject visualPreviews in JavaScript
if "const visualPreviews =" not in content:
    # Inject before `let currentAtomKey`
    target = 'let currentAtomKey = "01B.1";'
    content = content.replace(target, previews_js + "\n" + target)

# Now update `renderAtom()` to render the visual preview right below .options-grid
old_render_grid = '''      <div class="options-grid">
        ${data.options.map(opt => `
          <div class="option-card ${opt.id === data.selectedOption ? 'selected' : ''}" onclick="selectVisualOption('${opt.id}')">
            <span class="option-badge">Option ${opt.id} ${opt.id === data.selectedOption ? '(Selected)' : ''}</span>
            <div class="option-title">${opt.title}</div>
            <div class="option-desc">${opt.desc}</div>
          </div>
        `).join('')}
      </div>'''

new_render_grid = '''      <div class="options-grid">
        ${data.options.map(opt => `
          <div class="option-card ${opt.id === data.selectedOption ? 'selected' : ''}" onclick="selectVisualOption('${opt.id}')">
            <span class="option-badge">Option ${opt.id} ${opt.id === data.selectedOption ? '(Selected)' : ''}</span>
            <div class="option-title">${opt.title}</div>
            <div class="option-desc">${opt.desc}</div>
          </div>
        `).join('')}
      </div>

      <!-- DYNAMIC RENDERED VISUAL PREVIEW OF SELECTED OPTION -->
      <div style="margin: 1.5rem 0;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
          <h4 style="font-size: 0.95rem; color: var(--navy); font-weight: 700;">
            Interactive Visual Representation (Option ${data.selectedOption} Live Render):
          </h4>
          <span class="badge badge-emerald">Live Interactive Preview</span>
        </div>
        <div class="svg-preview" id="active-visual-canvas" style="background: white; border: 1px solid var(--border); border-radius: var(--radius); padding: 1rem;">
          ${getVisualPreview(currentAtomKey, data.selectedOption)}
        </div>
      </div>'''

if old_render_grid in content:
    content = content.replace(old_render_grid, new_render_grid)
    print("Replaced options-grid successfully with dynamic visual preview!")
else:
    print("Could not find old options-grid target!")

# Add table CSS into styles if not present
table_css = '''
/* PREVIEW TABLE STYLES */
.preview-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.85rem;
  margin: 0.5rem 0;
}
.preview-table th {
  background: #1e3a8a;
  color: white;
  padding: 0.6rem 0.75rem;
  text-align: left;
  font-weight: 700;
  border: 1px solid #1e3a8a;
}
.preview-table td {
  padding: 0.6rem 0.75rem;
  border: 1px solid #e2e8f0;
  vertical-align: top;
  color: #1e293b;
}
.preview-table tr:nth-child(even) {
  background: #f8fafc;
}
.preview-tag {
  display: inline-block;
  padding: 0.15rem 0.4rem;
  font-size: 0.7rem;
  font-weight: 700;
  border-radius: 4px;
}
.tag-navy { background: #e0e7ff; color: #1e3a8a; }
.tag-crimson { background: #fee2e2; color: #991b1b; }
.tag-amber { background: #fef3c7; color: #92400e; }
.tag-emerald { background: #dcfce7; color: #166534; }
'''

if ".preview-table {" not in content:
    content = content.replace("</style>", table_css + "\n</style>")
    print("Added preview table CSS!")

# Verify no dashes before saving
for ch, name in [('\u2014', 'em dash'), ('\u2013', 'en dash')]:
    if ch in content:
        print(f"Warning: Found {name} in content, sanitizing...")
        content = content.replace(ch, " - ")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated blueprint-studio.html successfully!")

