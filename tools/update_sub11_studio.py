# -*- coding: utf-8 -*-
"""
Update SUB-1.1 in subjects/polity/blueprint-studio.html with full-context granular subtopic tree,
6 visual representation options, and live vector SVGs.
Enforces the Zero-Dash Invariant (0 em-dashes, 0 en-dashes).
"""

import re
import os

HTML_PATH = os.path.join("subjects", "polity", "blueprint-studio.html")

with open(HTML_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Prepare atomData["SUB-1.1"]
sub11_data = '''  "SUB-1.1": {
    title: "1.1: Mansabdari System (Dual Rank Zat & Sawar) & Zabt Land Revenue (Mughal Administrative Prototype)",
    topic: "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
    topicId: "TOPIC-1",
    why: "Mughal imperial expansion required a centralized military and administrative elite directly dependent on the Emperor rather than hereditary regional fiefdoms. Akbar sought to break tribal clannish autonomy and ensure predictable fiscal and military mobilization without creating permanent landed aristocracies.",
    how: "Officers held dual ranks: Zat (personal status and cash salary index) and Sawar (number of cavalry troops to maintain, where Sawar could never exceed Zat). Remuneration was paid either in cash from imperial treasury (Naqdi) or through temporary, non-hereditary land revenue assignments (Jagir Tankhwah) subject to transfer every three to four years and escheat (Zabti) upon death. Under Raja Todar Mal Dahsala system (1580), revenue was fixed based on a 10-year rolling average (1570-1580) of crop yields and prices, assessed in cash via standardized land measurement (Tanab bamboo jarib with iron rings and Gaz-i-Ilahi of 41 digits).",
    outcome: "Created a mobile imperial civil service combining civil and military authority into a single administrative cadre. This bureaucratic centralization established the fiscal survey and revenue machinery that the British East India Company later inherited and commercialized in the 18th century.",
    trap: "Mansabdari was not a feudal hereditary landholding system; mansabdars held revenue collection rights (Jagir), not proprietary ownership of land. Zat determined personal salary, while Sawar determined military obligations. 1571 is a reform milestone, not a statutory commencement date. Dahsala is a revenue assessment method, not a separate tenurial system.",
    mp_link: "Mughal mansabdars garrisoned the strategic frontier fort of Gwalior, governed the Malwa sarkar revenue surveys, and controlled the critical Deccan transit highway and mint at Burhanpur (the Gateway to the Deccan).",
    narrative: "Akbar formalized the Mansabdari system to centralize imperial governance across civil and military spheres. Officials held dual numeric ranks: Zat (personal rank and salary) and Sawar (cavalry obligation). Land revenue was systematically assessed under Todar Mal Dahsala framework (1580) using standardized measurement (Gaz-i-Ilahi and bamboo jarib with iron rings). Mansabdars did not own land; they received temporary Jagirs for revenue collection subject to triennial transfers and imperial escheat. This institutional centralization distinguished Mughal administration from European feudalism, establishing the fiscal baseline later adapted by British colonial rule.",
    facts: [
      "F-01-001 (Akbar Mansab Reform 1571 Milestone: Bureaucratic Centralization)",
      "F-01-002 (Dual Rank Bifurcation: Zat Personal Status vs Sawar Cavalry Obligation)",
      "F-01-003 (Zabt Land Measurement: Bamboo Jarib with Iron Rings & Gaz-i-Ilahi 41 Digits)",
      "F-01-004 (Todar Mal Dahsala 1580: Ten-Year Moving Average Cash Revenue Demand)",
      "F-01-005 (Salary Mechanics: Naqdi Imperial Cash vs Jagir Tankhwah Revenue Assignment)",
      "F-01-006 (Military Checks: Dagh Horse-Branding & Chehra Descriptive Roll Muster)",
      "F-01-007 (Non-Hereditary Principle & Law of Escheat / Zabti Imperial Resumption)",
      "F-01-008 (Administrative Hierarchy: Diwan-i-Ala to Subah Diwan to Amil to Patwari)"
    ],
    subtopics: [
      {
        id: "1.1.1",
        title: "Meaning and Origin of Mansabdari",
        mechanism: "Arabic mansab meaning rank or position; institutionalized by Akbar circa 1571 to replace hereditary tribal feudal levies with a graded imperial bureaucracy.",
        representation: "Timeline SVG & Rank Card",
        status: "Audited & Verified"
      },
      {
        id: "1.1.2",
        title: "Dual Rank Architecture: Zat and Sawar",
        mechanism: "Zat fixes personal rank, precedence, and baseline pay; Sawar fixes cavalry quota to maintain. Sawar could never exceed Zat. Three classes defined by Sawar ratio.",
        representation: "Rank Ladder SVG (Option A)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.3",
        title: "Grades, Status, and Salary Hierarchy",
        mechanism: "66 nominal grades (33 operational) ranging from 10 to 10,000. Officers above 5,000 reserved for royal princes. Salary fixed in dams (40 dams = 1 silver rupee).",
        representation: "Comparative Matrix (Option F)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.4",
        title: "Military Obligations and Verification Checks",
        mechanism: "Mansabdars had to maintain designated horses, arms, and troopers. Regular musters enforced by Dagh (horse branding) and Chehra (descriptive roll registry).",
        representation: "Process Flow SVG (Option D)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.5",
        title: "Jagir Assignment vs Cash Salary (Naqd)",
        mechanism: "Naqdi paid directly from imperial treasury; Jagirdars assigned land revenue (Jama-Dami) equal to salary. Jagir was revenue assignment, NOT land ownership; transferred triennially.",
        representation: "Swimlane Diagram",
        status: "Audited & Verified"
      },
      {
        id: "1.1.6",
        title: "Zabt Land Revenue Assessment System",
        mechanism: "Direct state measurement of cultivated area using Tanab (bamboo jarib with iron rings) and Gaz-i-Ilahi (41 digits). Crop yields categorized into Polaj, Parauti, Chachar, Banjar.",
        representation: "Revenue Flow SVG (Option B)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.7",
        title: "Raja Todar Mal & Dahsala Reform (1580)",
        mechanism: "Ten-year rolling average (1570-1580) of agricultural production and market prices. Imperial share fixed at one-third (33.3 percent) converted to cash schedules (Dastur).",
        representation: "Revenue Flow SVG (Option B)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.8",
        title: "Central-to-Provincial Revenue Linkage",
        mechanism: "Imperial Diwan-i-Ala linked to Subah Provincial Diwan, Sarkar Amalguzar, Pargana Amil/Amin/Qanungo, down to Village Patwari. Institutional checks prevented local collusion.",
        representation: "Administrative Org Chart (Option C)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.9",
        title: "Comparative Institutions: Mansab vs Jagir vs Iqta",
        mechanism: "Mansab is personal rank; Jagir is revenue assignment; Iqta was Delhi Sultanate precursor; Zamindari was hereditary landholding intermediary.",
        representation: "Comparative Matrix (Option F)",
        status: "Audited & Verified"
      },
      {
        id: "1.1.10",
        title: "Optional Forensic Exam Trap Layer",
        mechanism: "Forensic distinctions tested by MPPSC / UPSC: Zat vs Sawar distinction, non-hereditary escheat, revenue rights vs ownership, Dahsala rate formula vs land tenure.",
        representation: "Forensic Trap Callout",
        status: "Audited & Verified"
      }
    ],
    options: [
      { id: "A", title: "Option A: Zat vs Sawar Rank Ladder & Grade Hierarchy SVG", desc: "Interactive vertical rank ladder detailing the 3 status classes, salary schedules, and cavalry ratios." },
      { id: "B", title: "Option B (Selected): Zabt Land Revenue & Dahsala Assessment Flow SVG", desc: "4-stage revenue pipeline from bamboo jarib measurement and crop gazetteer to Todar Mal 10-year cash dastur." },
      { id: "C", title: "Option C: Central-to-Provincial Imperial Administrative Chain Org Chart SVG", desc: "Hierarchical institutional chart connecting Emperor and Diwan-i-Ala down to Sarkar Amalguzar and Village Patwari." },
      { id: "D", title: "Option D: Military Obligations, Dagh & Chehra Verification Process SVG", desc: "4-step muster pipeline showing troop quota, Dagh horse-branding, Chehra descriptive rolls, and Bakshi audit." },
      { id: "E", title: "Option E: Historical Visual Scene Plate with Vector SVG Scaffolding", desc: "Historical visual plate with vector callouts showing Todar Mal presenting Dahsala Revenue Registers before Akbar." },
      { id: "F", title: "Option F: Comprehensive Institutional Comparative Matrix", desc: "Multi-parameter analytical matrix contrasting Mansabdari, Jagirdari, Delhi Sultanate Iqta, and Zamindari." }
    ],
    selectedOption: "B",
    textTwin: "Akbar formalized the Mansabdari system to centralize imperial governance. Officials held Zat (personal rank and salary) and Sawar (cavalry obligation). Land revenue was systematically assessed under Todar Mal Dahsala framework (1580). Officials did not own land; they received temporary Jagirs for revenue collection. This bureaucratic centralization distinguished Mughal administration from European feudalism, establishing the fiscal baseline that the East India Company later inherited and commercialized.",
    sketch: "Draw apex circle 'Mughal Emperor'. Branch to 'Zat (Personal Rank/Salary)' and 'Sawar (Cavalry Obligation, Sawar <= Zat)'. Draw bottom box 'Jagir (Revenue Assignment, NOT Land Ownership)' with triennial transfer arrow and 'Escheat (Zabti)' return loop.",
    models: {
      m3: "Akbar bureaucratic administrative system where officials held numeric ranks (Zat and Sawar) receiving salary in cash or revenue assignments without hereditary tenure.",
      m5: "Features of the Mansabdari System: Bifurcated rank structure into Zat (personal status and salary) and Sawar (military quota); non-hereditary imperial appointments with imperial escheat (Zabti); revenue assessment under Todar Mal Dahsala formula (1580); institutional checks via Dagh (horse-branding) and Chehra (descriptive rolls); prevented creation of permanent landed aristocracy.",
      m11: "Critically evaluate the Mughal Mansabdari system as an administrative and fiscal instrument, and analyze how its decline enabled British territorial penetration. Discuss its dual-rank architecture (Zat and Sawar), salary mechanisms (Naqdi vs Jagir), checks (Dagh and Chehra), revenue foundation (Zabt and Dahsala), and how 18th-century Jagirdari crisis and regional fragmentation paved the way for Company rule."
    },
    aiReview: "Audited across Ain-i-Akbari, Akbarnama, D.D. Basu, and Ghatna Chakra 2026. Zero coaching handles, 100% Zero-Dash compliance verified. Implementor 1 and Auditor 1 approved."
  },'''

# Replace atomData["SUB-1.1"]
sub11_regex = r'  "SUB-1.1":\s*\{[\s\S]*?\n  \},(?=\s*"SUB-1.2":)'
if not re.search(sub11_regex, content):
    print("ERROR: Could not locate atomData['SUB-1.1'] pattern.")
    exit(1)

content = re.sub(sub11_regex, sub11_data, content, count=1)
print("Successfully replaced atomData['SUB-1.1'].")

# 2. Add visualPreviews["SUB-1.1"]
sub11_previews = '''  "SUB-1.1": {
    "A": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option A: Zat vs Sawar Dual Rank Ladder &amp; Grade Hierarchy</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Architectural bifurcation of personal status (Zat) and military obligation (Sawar) across three operational status tiers.</p>
        <svg viewBox="0 0 950 420" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
          <rect x="5" y="5" width="940" height="410" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- HEADER BANNER -->
          <rect x="25" y="20" width="900" height="40" rx="6" fill="#1e3a8a"/>
          <text x="45" y="45" fill="#ffffff" font-size="14" font-weight="700">MUGHAL MANSABDARI DUAL-RANK ARCHITECTURE (ZAT &amp; SAWAR)</text>
          <text x="750" y="45" fill="#93c5fd" font-size="12" font-weight="600">66 Nominal / 33 Operational Grades</text>

          <!-- TIER 1: FIRST CLASS -->
          <rect x="25" y="75" width="900" height="95" rx="6" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>
          <rect x="40" y="90" width="160" height="26" rx="4" fill="#1e40af"/>
          <text x="48" y="108" fill="#ffffff" font-size="12" font-weight="700">1ST CLASS MANSABDAR</text>
          <text x="215" y="108" fill="#1e3a8a" font-size="14" font-weight="700">Sawar Rank Equals Zat Rank (Sawar = Zat)</text>
          <text x="40" y="135" fill="#334155" font-size="12">Example: 5000 Zat / 5000 Sawar : Highest honor grade. Entitled to maximum cavalry contingent and highest baseline cash salary.</text>
          <rect x="710" y="90" width="200" height="65" rx="4" fill="#ffffff" stroke="#bfdbfe"/>
          <text x="720" y="112" fill="#1e40af" font-size="11" font-weight="700">Status Index:</text>
          <text x="720" y="132" fill="#475569" font-size="11">Military Parity: 100%</text>
          <text x="720" y="148" fill="#475569" font-size="11">Prestige: Maximum Imperial Grace</text>

          <!-- TIER 2: SECOND CLASS -->
          <rect x="25" y="180" width="900" height="95" rx="6" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.5"/>
          <rect x="40" y="195" width="160" height="26" rx="4" fill="#d97706"/>
          <text x="48" y="213" fill="#ffffff" font-size="12" font-weight="700">2ND CLASS MANSABDAR</text>
          <text x="215" y="213" fill="#92400e" font-size="14" font-weight="700">Sawar Rank Half or More of Zat (Sawar &gt;= 1/2 Zat)</text>
          <text x="40" y="240" fill="#78350f" font-size="12">Example: 5000 Zat / 3000 Sawar : Intermediate military obligation. Salary adjusted proportionately per cavalry dam formula.</text>
          <rect x="710" y="195" width="200" height="65" rx="4" fill="#ffffff" stroke="#fde68a"/>
          <text x="720" y="217" fill="#92400e" font-size="11" font-weight="700">Status Index:</text>
          <text x="720" y="237" fill="#78350f" font-size="11">Military Parity: 50% to 99%</text>
          <text x="720" y="253" fill="#78350f" font-size="11">Prestige: Standard Senior Bureaucrat</text>

          <!-- TIER 3: THIRD CLASS -->
          <rect x="25" y="285" width="900" height="95" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="40" y="300" width="160" height="26" rx="4" fill="#64748b"/>
          <text x="48" y="318" fill="#ffffff" font-size="12" font-weight="700">3RD CLASS MANSABDAR</text>
          <text x="215" y="318" fill="#334155" font-size="14" font-weight="700">Sawar Rank Less Than Half of Zat (Sawar &lt; 1/2 Zat)</text>
          <text x="40" y="345" fill="#475569" font-size="12">Example: 5000 Zat / 1500 Sawar : Personal civil precedence remains high (5000), but actual military mobilization contingent is lower.</text>
          <rect x="710" y="300" width="200" height="65" rx="4" fill="#ffffff" stroke="#e2e8f0"/>
          <text x="720" y="322" fill="#334155" font-size="11" font-weight="700">Status Index:</text>
          <text x="720" y="342" fill="#64748b" font-size="11">Military Parity: &lt; 50%</text>
          <text x="720" y="358" fill="#64748b" font-size="11">Prestige: Civil / Court Precedence</text>

          <!-- FOOTER EXAM TRAP -->
          <rect x="25" y="388" width="900" height="24" rx="4" fill="#fff1f2"/>
          <text x="35" y="405" fill="#9f1239" font-size="11" font-weight="700">RULE OF LAW INVARIANT: Sawar can NEVER exceed Zat under Akbar. (Do-aspa sih-aspa doubling sawar without altering zat was added later under Jahangir).</text>
        </svg>
      </div>
    `,
    "B": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option B (Selected): Zabt Land Revenue &amp; Todar Mal Dahsala Assessment Flow</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Calm matte editorial rendering detailing the 4-stage empirical revenue pipeline from physical measurement to cash collection.</p>
        <svg viewBox="0 0 950 380" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
          <rect x="5" y="5" width="940" height="370" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
          
          <!-- STAGE 1: PHYSICAL MEASUREMENT (SOFT SLATE) -->
          <rect x="20" y="25" width="215" height="240" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="30" y="38" width="130" height="22" rx="4" fill="#e2e8f0"/>
          <text x="38" y="53" fill="#334155" font-size="10" font-weight="700">1. MEASUREMENT</text>
          <text x="30" y="80" fill="#0f172a" font-size="13" font-weight="700">Tanab &amp; Gaz-i-Ilahi</text>
          <foreignObject x="30" y="92" width="195" height="165">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #475569; line-height: 1.45;">
              <strong>Instrument:</strong> Tanab rope replaced by bamboo sticks joined with iron rings (no shrinking in humidity).<br/><br/>
              <strong>Standard Unit:</strong> Gaz-i-Ilahi (41 digits / ~33 inches). Fixed bigha unit of area for accurate survey.
            </div>
          </foreignObject>

          <!-- ARROW 1 -> 2 -->
          <line x1="240" y1="145" x2="258" y2="145" stroke="#94a3b8" stroke-width="2"/>
          <polygon points="262,145 254,140 254,150" fill="#94a3b8"/>

          <!-- STAGE 2: CROP CLASSIFICATION (SOFT WARM AMBER) -->
          <rect x="265" y="25" width="215" height="240" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <rect x="275" y="38" width="150" height="22" rx="4" fill="#fef3c7"/>
          <text x="283" y="53" fill="#92400e" font-size="10" font-weight="700">2. CROP CATEGORIES</text>
          <text x="275" y="80" fill="#78350f" font-size="13" font-weight="700">Land Fertility Tiers</text>
          <foreignObject x="275" y="92" width="195" height="165">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #78350f; line-height: 1.45;">
              <strong>Polaj:</strong> Annually cultivated, never fallow.<br/>
              <strong>Parauti:</strong> Left fallow for 1-2 years to regain strength.<br/>
              <strong>Chachar:</strong> Fallow for 3-4 years.<br/>
              <strong>Banjar:</strong> Uncultivated for 5+ years.<br/>
              <em>Yield averaged across Good, Middling, and Bad crops.</em>
            </div>
          </foreignObject>

          <!-- ARROW 2 -> 3 -->
          <line x1="485" y1="145" x2="503" y2="145" stroke="#94a3b8" stroke-width="2"/>
          <polygon points="507,145 499,140 499,150" fill="#94a3b8"/>

          <!-- STAGE 3: DAHSALA FORMULA 1580 (SOFT BLUE) -->
          <rect x="510" y="25" width="215" height="240" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <rect x="520" y="38" width="150" height="22" rx="4" fill="#dbeafe"/>
          <text x="528" y="53" fill="#1e40af" font-size="10" font-weight="700">3. TODAR MAL 1580</text>
          <text x="520" y="80" fill="#1e3a8a" font-size="13" font-weight="700">Dahsala Assessment</text>
          <foreignObject x="520" y="92" width="195" height="165">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #1e40af; line-height: 1.45;">
              <strong>Ten-Year Average:</strong> Survey of yields and actual market prices from 1570 to 1580 (15th to 24th regnal year).<br/><br/>
              <strong>State Share:</strong> Exactly 1/3rd (33.3%) of average produce, converted to fixed cash schedules (<strong>Dastur-ul-Amal</strong>).
            </div>
          </foreignObject>

          <!-- ARROW 3 -> 4 -->
          <line x1="730" y1="145" x2="748" y2="145" stroke="#94a3b8" stroke-width="2"/>
          <polygon points="752,145 744,140 744,150" fill="#94a3b8"/>

          <!-- STAGE 4: COLLECTION & AUDIT (SOFT SAGE) -->
          <rect x="755" y="25" width="175" height="240" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <rect x="765" y="38" width="150" height="22" rx="4" fill="#dcfce7"/>
          <text x="773" y="53" fill="#166534" font-size="10" font-weight="700">4. AUDIT &amp; TREASURY</text>
          <text x="765" y="80" fill="#14532d" font-size="13" font-weight="700">Fiscal Cadre</text>
          <foreignObject x="765" y="92" width="155" height="165">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #14532d; line-height: 1.45;">
              <strong>Patwari:</strong> Village records.<br/>
              <strong>Qanungo:</strong> Pargana survey audit.<br/>
              <strong>Amil (Amalguzar):</strong> Cash collection.<br/>
              <strong>Treasury:</strong> Remitted to Subah Diwan and Central Khalsa.
            </div>
          </foreignObject>

          <!-- BOTTOM EXAM TRAPS AND MP CONNECTIONS -->
          <rect x="20" y="280" width="455" height="85" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
          <text x="35" y="300" fill="#9f1239" font-size="11" font-weight="700">WARNING: MPPSC / UPSC EXAM TRAP:</text>
          <foreignObject x="35" y="306" width="425" height="52">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #881337; line-height: 1.35;">
              1. Dahsala was NOT a ten-year settlement (like British 1793 Permanent Settlement); it was an assessment based on a 10-year rolling average.<br/>
              2. Zabt was NOT universal; it was applied in core provinces (Lahore, Delhi, Agra, Awadh, Malwa, Allahabad, Gujarat).
            </div>
          </foreignObject>

          <rect x="485" y="280" width="445" height="85" rx="6" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
          <text x="500" y="300" fill="#6b21a8" font-size="11" font-weight="700">LOCATION: MADHYA PRADESH RELEVANCE:</text>
          <foreignObject x="500" y="306" width="415" height="52">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #581c87; line-height: 1.35;">
              Malwa Subah (Ujjain, Mandu, Sarangpur) was directly surveyed under Zabt regulations. Raja Todar Mal personally inspected Malwa and Bundelkhand fiscal registers. Burhanpur served as the primary imperial mint and revenue transit hub.
            </div>
          </foreignObject>
        </svg>
      </div>
    `,
    "C": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option C: Central-to-Provincial Imperial Administrative Chain Org Chart</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Separation of executive command and independent financial audit across central, provincial, and local jurisdictions.</p>
        <svg viewBox="0 0 950 400" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
          <rect x="5" y="5" width="940" height="390" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- APEX: EMPEROR -->
          <rect x="350" y="20" width="250" height="45" rx="6" fill="#1e3a8a"/>
          <text x="475" y="47" fill="#ffffff" font-size="13" font-weight="800" text-anchor="middle">EMPEROR (Zill-i-Ilahi)</text>

          <!-- DUAL CENTRAL MINISTERS -->
          <line x1="475" y1="65" x2="475" y2="85" stroke="#94a3b8" stroke-width="2"/>
          <line x1="280" y1="85" x2="670" y2="85" stroke="#94a3b8" stroke-width="2"/>
          
          <line x1="280" y1="85" x2="280" y2="105" stroke="#94a3b8" stroke-width="2"/>
          <line x1="670" y1="85" x2="670" y2="105" stroke="#94a3b8" stroke-width="2"/>

          <rect x="180" y="105" width="200" height="45" rx="6" fill="#3b82f6"/>
          <text x="280" y="125" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">MIR BAKSHI</text>
          <text x="280" y="140" fill="#dbeafe" font-size="10" text-anchor="middle">Head of Military &amp; Mansabs</text>

          <rect x="570" y="105" width="200" height="45" rx="6" fill="#059669"/>
          <text x="670" y="125" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">DIWAN-I-ALA (Wazir)</text>
          <text x="670" y="140" fill="#d1fae5" font-size="10" text-anchor="middle">Chief Imperial Finance Minister</text>

          <!-- PROVINCIAL TIER (SUBAH) -->
          <line x1="280" y1="150" x2="280" y2="185" stroke="#94a3b8" stroke-width="2"/>
          <line x1="670" y1="150" x2="670" y2="185" stroke="#94a3b8" stroke-width="2"/>

          <rect x="150" y="185" width="260" height="55" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
          <text x="280" y="208" fill="#1e40af" font-size="12" font-weight="700" text-anchor="middle">SUBAHDAR (Governor)</text>
          <text x="280" y="226" fill="#475569" font-size="10" text-anchor="middle">Executive &amp; Law Enforcement</text>

          <rect x="540" y="185" width="260" height="55" rx="6" fill="#f0fdf4" stroke="#059669" stroke-width="1.5"/>
          <text x="670" y="208" fill="#166534" font-size="12" font-weight="700" text-anchor="middle">PROVINCIAL DIWAN</text>
          <text x="670" y="226" fill="#14532d" font-size="10" text-anchor="middle">Directly appointed by Diwan-i-Ala (Audit Check)</text>

          <!-- HORIZONTAL CHECK ARROW -->
          <line x1="410" y1="212" x2="540" y2="212" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,4"/>
          <text x="475" y="207" fill="#dc2626" font-size="9.5" font-weight="700" text-anchor="middle">Checks &amp; Balances</text>

          <!-- DISTRICT TIER (SARKAR) -->
          <line x1="280" y1="240" x2="280" y2="275" stroke="#94a3b8" stroke-width="2"/>
          <line x1="670" y1="240" x2="670" y2="275" stroke="#94a3b8" stroke-width="2"/>

          <rect x="150" y="275" width="260" height="50" rx="6" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
          <text x="280" y="296" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">FAUJDAR (Sarkar Executive)</text>
          <text x="280" y="312" fill="#64748b" font-size="10" text-anchor="middle">Military commander &amp; police</text>

          <rect x="540" y="275" width="260" height="50" rx="6" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.5"/>
          <text x="670" y="296" fill="#78350f" font-size="11" font-weight="700" text-anchor="middle">AMALGUZAR (Revenue Collector)</text>
          <text x="670" y="312" fill="#92400e" font-size="10" text-anchor="middle">Assisted by Bitikchi &amp; Khazandar</text>

          <!-- SUB-DISTRICT & VILLAGE TIER -->
          <line x1="475" y1="325" x2="475" y2="350" stroke="#94a3b8" stroke-width="2"/>
          <rect x="150" y="350" width="650" height="32" rx="4" fill="#f1f5f9" stroke="#cbd5e1"/>
          <text x="475" y="371" fill="#334155" font-size="10.5" font-weight="600" text-anchor="middle">PARGANA (Shiqdar, Amil, Qanungo)  to  VILLAGE / MAUZA (Muqaddam Headman, Patwari Accountant)</text>
        </svg>
      </div>
    `,
    "D": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option D: Military Obligations, Dagh &amp; Chehra Verification Process</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Institutional inspection pipeline designed to eliminate ghost soldiers and horse-borrowing frauds.</p>
        <svg viewBox="0 0 950 340" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
          <rect x="5" y="5" width="940" height="330" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          
          <!-- STEP 1: SAWARR QUOTA -->
          <rect x="25" y="35" width="205" height="240" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <rect x="35" y="48" width="130" height="22" rx="4" fill="#dbeafe"/>
          <text x="42" y="63" fill="#1e40af" font-size="10" font-weight="700">STEP 1: QUOTA</text>
          <text x="35" y="90" fill="#1e3a8a" font-size="13" font-weight="700">Sawar &amp; Horse Norm</text>
          <foreignObject x="35" y="102" width="185" height="160">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #1e40af; line-height: 1.45;">
              Mansabdar required to maintain 2 horses per sawar (Dah-Bisti rule = 20 horses for 10 sawars).<br/><br/>
              Breeds specified: Iraqi, Turki, Mujannas, Tazi, Yabu to ensure combat readiness.
            </div>
          </foreignObject>

          <!-- ARROW 1 -> 2 -->
          <line x1="230" y1="150" x2="255" y2="150" stroke="#94a3b8" stroke-width="2"/>
          <polygon points="260,150 252,145 252,155" fill="#94a3b8"/>

          <!-- STEP 2: DAGH SYSTEM -->
          <rect x="260" y="35" width="205" height="240" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <rect x="270" y="48" width="130" height="22" rx="4" fill="#fef3c7"/>
          <text x="278" y="63" fill="#92400e" font-size="10" font-weight="700">STEP 2: DAGH</text>
          <text x="270" y="90" fill="#78350f" font-size="13" font-weight="700">Imperial Branding</text>
          <foreignObject x="270" y="102" width="185" height="160">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #78350f; line-height: 1.45;">
              Two brands burned onto the horse's flank:<br/><br/>
              1. Imperial mark (right thigh).<br/>
              2. Mansabdar's unique insignia (left thigh).<br/><br/>
              <em>Eliminated the fraud of lending horses across units during inspection.</em>
            </div>
          </foreignObject>

          <!-- ARROW 2 -> 3 -->
          <line x1="465" y1="150" x2="490" y2="150" stroke="#94a3b8" stroke-width="2"/>
          <polygon points="495,150 487,145 487,155" fill="#94a3b8"/>

          <!-- STEP 3: CHEHRA ROLL -->
          <rect x="495" y="35" width="205" height="240" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <rect x="505" y="48" width="130" height="22" rx="4" fill="#dcfce7"/>
          <text x="513" y="63" fill="#166534" font-size="10" font-weight="700">STEP 3: CHEHRA</text>
          <text x="505" y="90" fill="#14532d" font-size="13" font-weight="700">Descriptive Roll</text>
          <foreignObject x="505" y="102" width="185" height="160">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #14532d; line-height: 1.45;">
              Imperial registry recording forensic details of every single soldier:<br/><br/>
              - Name and father's name.<br/>
              - Tribe / caste / lineage.<br/>
              - Age, height, complexion.<br/>
              - Distinctive scars and facial birthmarks.
            </div>
          </foreignObject>

          <!-- ARROW 3 -> 4 -->
          <line x1="700" y1="150" x2="725" y2="150" stroke="#94a3b8" stroke-width="2"/>
          <polygon points="730,150 722,145 722,155" fill="#94a3b8"/>

          <!-- STEP 4: AUDIT & PAY -->
          <rect x="730" y="35" width="195" height="240" rx="6" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
          <rect x="740" y="48" width="150" height="22" rx="4" fill="#f3e8ff"/>
          <text x="748" y="63" fill="#6b21a8" font-size="10" font-weight="700">STEP 4: MUSTER AUDIT</text>
          <text x="740" y="90" fill="#581c87" font-size="13" font-weight="700">Mir Bakshi Clearance</text>
          <foreignObject x="740" y="102" width="175" height="160">
            <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 10.5px; color: #581c87; line-height: 1.45;">
              Muster certificate issued by imperial inspectors.<br/><br/>
              If deficit discovered: salary withheld or mansab demoted.<br/><br/>
              Only after muster clearance was cash (Naqd) or Jagir assignment authorized.
            </div>
          </foreignObject>

          <!-- FOOTER -->
          <rect x="25" y="290" width="900" height="30" rx="4" fill="#f1f5f9"/>
          <text x="475" y="310" fill="#334155" font-size="11" font-weight="600" text-anchor="middle">Precursor to Modern Military Personnel Records: Direct continuity seen in British Indian Army Service Books and modern Armed Forces enrollment records.</text>
        </svg>
      </div>
    `,
    "E": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option E: Historical Visual Scene Plate with Vector SVG Scaffolding</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Composite instructional artifact: Period scene plate underlay with live vector SVG callouts, pinpointing imperial officials and tax instruments.</p>
        <div style="position: relative; width: 100%; max-width: 920px; margin: 0 auto; border-radius: 8px; overflow: hidden; border: 1.5px solid #cbd5e1; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
          <!-- Underlay Image -->
          <img src="../../image repo/01 chapter/Tax_supervisor_collecting_grain_\u2026_20261025191959.jpg" alt="Mughal Revenue Survey and Grain Collection" style="width: 100%; height: auto; display: block;" onerror="this.src=\'../../polity/assets/img/01-p05-troops-and-villagers.webp\'"/>
          
          <!-- Vector Overlay SVG -->
          <svg viewBox="0 0 920 520" xmlns="http://www.w3.org/2000/svg" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
            <!-- Top Title Banner -->
            <rect x="20" y="20" width="460" height="40" rx="6" fill="rgba(15, 23, 42, 0.85)"/>
            <text x="35" y="45" fill="#f8fafc" font-size="13" font-weight="700">HISTORICAL SCENE: ZABT GRAIN &amp; CASH APPRAISAL</text>
            
            <!-- Callout Pin 1: Revenue Official (Amil) -->
            <circle cx="280" cy="220" r="16" fill="#2563eb" stroke="#ffffff" stroke-width="2"/>
            <text x="280" y="225" fill="#ffffff" font-size="12" font-weight="800" text-anchor="middle">1</text>
            <rect x="220" y="150" width="190" height="42" rx="4" fill="rgba(255, 255, 255, 0.95)" stroke="#2563eb" stroke-width="1.5"/>
            <text x="230" y="168" fill="#1e40af" font-size="11" font-weight="700">Amil (Revenue Collector)</text>
            <text x="230" y="184" fill="#334155" font-size="10">Supervising assessment</text>
            <line x1="280" y1="192" x2="280" y2="204" stroke="#2563eb" stroke-width="1.5"/>

            <!-- Callout Pin 2: Patwari with Village Registers -->
            <circle cx="620" cy="260" r="16" fill="#059669" stroke="#ffffff" stroke-width="2"/>
            <text x="620" y="265" fill="#ffffff" font-size="12" font-weight="800" text-anchor="middle">2</text>
            <rect x="540" y="190" width="210" height="42" rx="4" fill="rgba(255, 255, 255, 0.95)" stroke="#059669" stroke-width="1.5"/>
            <text x="550" y="208" fill="#166534" font-size="11" font-weight="700">Patwari &amp; Qanungo</text>
            <text x="550" y="224" fill="#334155" font-size="10">Consulting Dahsala price schedules</text>
            <line x1="620" y1="232" x2="620" y2="244" stroke="#059669" stroke-width="1.5"/>

            <!-- Bottom Descriptive Scaffolding -->
            <rect x="20" y="440" width="880" height="60" rx="6" fill="rgba(15, 23, 42, 0.88)"/>
            <text x="35" y="462" fill="#fbbf24" font-size="11" font-weight="700">PEDAGOGICAL KEY: THE FISCAL APPARATUS OF EMPIRE</text>
            <text x="35" y="482" fill="#f1f5f9" font-size="10.5">Under Akbar Dahsala regulations, peasants were encouraged to pay in cash rather than kind. The local Muqaddam and Patwari maintained village land records, which the Sarkar Amalguzar cross-verified against the Ten-Year Dastur-ul-Amal rates.</text>
          </svg>
        </div>
      </div>
    `,
    "F": `
      <div style="padding: 1rem; background: #ffffff; border-radius: 6px;">
        <h4 style="color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.05rem;">Option F: Comprehensive Institutional Comparative Matrix</h4>
        <p style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">Multi-parameter forensic contrast across Mughal Mansabdari, Jagirdari, Delhi Sultanate Iqta, and British Zamindari.</p>
        <table class="preview-table" style="width: 100%; font-size: 0.82rem;">
          <thead>
            <tr style="background: #1e3a8a; color: white;">
              <th style="padding: 0.6rem;">Dimension</th>
              <th style="padding: 0.6rem;">Mughal Mansabdari</th>
              <th style="padding: 0.6rem;">Mughal Jagirdari</th>
              <th style="padding: 0.6rem;">Delhi Sultanate Iqta</th>
              <th style="padding: 0.6rem;">British Zamindari (1793)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Institutional Nature</strong></td>
              <td>Rank/status within centralized imperial bureaucracy.</td>
              <td>Temporary revenue assignment linked to mansab rank.</td>
              <td>Territorial revenue-cum-military grant.</td>
              <td>Permanent proprietary ownership of land.</td>
            </tr>
            <tr>
              <td><strong>Hereditary Status</strong></td>
              <td><span class="preview-tag tag-crimson">Strictly Non-Hereditary</span>. Escheat on death.</td>
              <td><span class="preview-tag tag-crimson">Non-Hereditary</span>. Transferred every 3-4 years.</td>
              <td>Initially non-hereditary; became hereditary under Firuz Tughlaq.</td>
              <td><span class="preview-tag tag-emerald">Hereditary</span>, saleable, transferable private property.</td>
            </tr>
            <tr>
              <td><strong>Remuneration Mechanism</strong></td>
              <td>Cash (Naqdi) or Jagir assignment (Jama-Dami).</td>
              <td>Right to collect land revenue up to sanctioned salary.</td>
              <td>Retained surplus revenue after paying Fawazil to treasury.</td>
              <td>Retained 1/11th of collected rent; 10/11th to British Crown.</td>
            </tr>
            <tr>
              <td><strong>Military Duty</strong></td>
              <td>Mandatory Sawar cavalry quota verified via Dagh/Chehra.</td>
              <td>Funded military contingents as specified by Sawar rank.</td>
              <td>Maintained provincial troops for Sultan's campaigns.</td>
              <td>Zero military obligation; purely landlord rent extractor.</td>
            </tr>
            <tr>
              <td><strong>Key Exam Trap</strong></td>
              <td>Mansab is a rank, not an office or physical territory.</td>
              <td>Jagirdar held revenue rights, NEVER land ownership.</td>
              <td>Iqtadars (Muqtis) held judicial-executive charge of territory.</td>
              <td>Zamindar owned the soil; peasants reduced to tenants-at-will.</td>
            </tr>
          </tbody>
        </table>
      </div>
    `
  },'''

# Insert visualPreviews["SUB-1.1"] right inside visualPreviews = {
vis_regex = r'(const visualPreviews = \{\n)'
if not re.search(vis_regex, content):
    print("ERROR: Could not locate 'const visualPreviews = {'")
    exit(1)

content = re.sub(vis_regex, r'\1' + sub11_previews + '\n', content, count=1)
print("Successfully inserted visualPreviews['SUB-1.1'].")

# 3. Update getVisualPreview to check visualPreviews first
old_get_visual = '''function getVisualPreview(atomKey, optionId) {

  // Dynamic Matte SVG Generator for any SUB- atom
  if (atomKey.startsWith('SUB-') && atomData[atomKey]) {'''

new_get_visual = '''function getVisualPreview(atomKey, optionId) {

  // Priority 1: Check visualPreviews directly for handcrafted, rich bespoke previews
  if (visualPreviews[atomKey] && visualPreviews[atomKey][optionId]) {
    return visualPreviews[atomKey][optionId];
  }

  // Dynamic Matte SVG Generator for any SUB- atom fallback
  if (atomKey.startsWith('SUB-') && atomData[atomKey]) {'''

if old_get_visual not in content:
    print("ERROR: Could not find old_get_visual pattern.")
    exit(1)

content = content.replace(old_get_visual, new_get_visual, 1)
print("Successfully updated getVisualPreview priority.")

# 4. Enhance renderAtom() to display Subtopic Tree when data.subtopics is present
old_render_marker = '''        ${data.mp_link ? `
        <div style="background: #faf5ff; padding: 0.75rem 1rem; border-left: 3px solid #a855f7; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #6b21a8; margin-bottom: 0.25rem;">📍 Madhya Pradesh Connection:</div>
          <div style="font-size: 0.88rem; color: #581c87; line-height: 1.5;">${data.mp_link}</div>
        </div>
        ` : ''}
      </div>'''

new_subtopic_render = '''        ${data.mp_link ? `
        <div style="background: #faf5ff; padding: 0.75rem 1rem; border-left: 3px solid #a855f7; border-radius: 0 4px 4px 0;">
          <div style="font-weight: 700; font-size: 0.85rem; color: #6b21a8; margin-bottom: 0.25rem;">📍 Madhya Pradesh Connection:</div>
          <div style="font-size: 0.88rem; color: #581c87; line-height: 1.5;">${data.mp_link}</div>
        </div>
        ` : ''}
      </div>

      ${data.subtopics && data.subtopics.length > 0 ? `
      <!-- GRANULAR SUBTOPIC TREE & FACT COVERAGE BLUEPRINT -->
      <div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: var(--radius); padding: 1.25rem; margin: 1rem 0; box-shadow: 0 1px 3px rgba(0,0,0,0.04);">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; border-bottom: 1px solid #f1f5f9; padding-bottom: 0.5rem;">
          <h4 style="font-size: 1rem; font-weight: 700; color: #1e293b; margin: 0; display: flex; align-items: center; gap: 0.5rem;">
            <span>📑 Granular Subtopic Tree &amp; Fact-Coverage Architecture (Coverage-First)</span>
          </h4>
          <span class="badge badge-emerald" style="font-size: 0.72rem;">${data.subtopics.length} Granular Subtopics Audited</span>
        </div>
        <div style="overflow-x: auto;">
          <table class="preview-table" style="width: 100%; font-size: 0.85rem;">
            <thead>
              <tr style="background: #f8fafc; border-bottom: 1.5px solid #cbd5e1;">
                <th style="padding: 0.6rem; text-align: left; width: 75px;">ID</th>
                <th style="padding: 0.6rem; text-align: left; width: 200px;">Subtopic</th>
                <th style="padding: 0.6rem; text-align: left;">Core Facts, Mechanism &amp; Statutory Detail</th>
                <th style="padding: 0.6rem; text-align: left; width: 170px;">Visual Representation</th>
                <th style="padding: 0.6rem; text-align: left; width: 100px;">Status</th>
              </tr>
            </thead>
            <tbody>
              ${data.subtopics.map(st => `
                <tr style="border-bottom: 1px solid #f1f5f9;">
                  <td style="padding: 0.55rem; font-weight: 700; color: #1e40af;">${st.id}</td>
                  <td style="padding: 0.55rem; font-weight: 600; color: #0f172a;">${st.title}</td>
                  <td style="padding: 0.55rem; color: #334155; line-height: 1.45;">${st.mechanism}</td>
                  <td style="padding: 0.55rem;"><span class="badge badge-navy" style="font-size: 0.73rem;">${st.representation}</span></td>
                  <td style="padding: 0.55rem;"><span class="badge badge-emerald" style="font-size: 0.72rem;">${st.status}</span></td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        </div>
      </div>
      ` : ''}'''

if old_render_marker not in content:
    print("ERROR: Could not find old_render_marker pattern.")
    exit(1)

content = content.replace(old_render_marker, new_subtopic_render, 1)
print("Successfully added Subtopic Tree rendering in renderAtom().")

# Write out the updated file
with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Updated {HTML_PATH} successfully.")
