"""
Script to build Production HTML modules for Phase 4:
1. 12-union-executive.html (President, Vice-President, Prime Minister, Council of Ministers)
2. 13-union-legislature.html (Parliament, Lawmaking, Money Bills, Budget, Committees)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 12: THE UNION EXECUTIVE
# -----------------------------------------------------------------

ch12_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 12: The Union Executive (President, VP, PM and Council) - StudyForge Polity</title>
<style>
:root {
  --primary: #1e293b;
  --primary-accent: #2563eb;
  --primary-light: #eff6ff;
  --primary-border: #bfdbfe;
  --accent: #b45309;
  --text-main: #1f2937;
  --text-muted: #4b5563;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --radius: 8px;
  --shadow: 0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  line-height: 1.65;
  color: var(--text-main);
  background: var(--bg-page);
  padding: 0;
}
.header-bar {
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
  padding: 0.75rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  position: sticky;
  top: 0;
  z-index: 50;
}
.header-bar .brand { font-size: 1rem; font-weight: 800; color: #1e3a8a; }
.header-bar .nav-links a {
  color: #475569;
  text-decoration: none;
  font-size: 0.85rem;
  font-weight: 600;
  margin-left: 1.25rem;
}
.header-bar .nav-links a:hover { color: #1e3a8a; }
.container { max-width: 1040px; margin: 2rem auto; padding: 0 1.5rem; }
.hero-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2.5rem;
  margin-bottom: 2rem;
  box-shadow: var(--shadow);
}
.hero-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  border-radius: 9999px;
  background: var(--primary-light);
  color: var(--primary-accent);
  margin-bottom: 1rem;
}
.hero-title { font-size: 2.2rem; font-weight: 800; color: #0f172a; margin-bottom: 0.75rem; }
.hero-desc { font-size: 1.05rem; color: #475569; max-width: 800px; margin-bottom: 1.5rem; }
.station-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2rem;
  margin-bottom: 2.5rem;
  box-shadow: var(--shadow);
}
.station-header {
  border-bottom: 1px solid #f1f5f9;
  padding-bottom: 1rem;
  margin-bottom: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.station-title { font-size: 1.4rem; font-weight: 700; color: #1e293b; }
.station-tag { font-size: 0.8rem; font-weight: 600; color: #64748b; background: #f1f5f9; padding: 0.2rem 0.6rem; border-radius: 4px; }
.scaffold-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.25rem;
  margin-bottom: 1.75rem;
}
.scaffold-box {
  background: #f8fafc;
  border-left: 4px solid #cbd5e1;
  padding: 1rem 1.25rem;
  border-radius: 0 var(--radius) var(--radius) 0;
}
.scaffold-box.trigger { border-left-color: #3b82f6; background: #eff6ff; }
.scaffold-box.mechanism { border-left-color: #10b981; background: #f0fdf4; }
.scaffold-box.outcome { border-left-color: #8b5cf6; background: #f5f3ff; }
.scaffold-box.trap { border-left-color: #f59e0b; background: #fffbeb; }
.scaffold-label { font-size: 0.75rem; font-weight: 700; text-transform: uppercase; margin-bottom: 0.35rem; color: #475569; }
.scaffold-text { font-size: 0.92rem; color: #334155; }
.visual-section {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 1.5rem;
  margin: 1.75rem 0;
}
.visual-title { font-size: 1rem; font-weight: 700; color: #1e293b; margin-bottom: 0.5rem; display: flex; align-items: center; justify-content: space-between; }
.svg-wrap { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 1rem; margin-top: 1rem; overflow-x: auto; }
.svg-wrap svg { width: 100%; height: auto; display: block; }
.text-twin {
  background: #f1f5f9;
  border-left: 3px solid #64748b;
  padding: 0.85rem 1.2rem;
  font-size: 0.88rem;
  color: #334155;
  margin-top: 1rem;
  border-radius: 0 4px 4px 0;
}
.sketch-box {
  background: #fffdf5;
  border: 1px dashed #d97706;
  border-radius: 6px;
  padding: 1rem 1.25rem;
  margin-top: 1rem;
  font-size: 0.88rem;
  color: #78350f;
}
.image-plate-box {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 1rem;
  margin-top: 1.25rem;
  text-align: center;
}
.image-plate-box img {
  max-width: 100%;
  height: auto;
  border-radius: 4px;
  margin-bottom: 0.5rem;
}
.image-caption {
  font-size: 0.82rem;
  color: #64748b;
  font-style: italic;
}
.qa-box {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 1.25rem;
  margin-top: 1.5rem;
}
.qa-header { font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 0.75rem; }
.qa-item { margin-bottom: 1rem; padding-bottom: 0.75rem; border-bottom: 1px solid #f1f5f9; }
.qa-item:last-child { margin-bottom: 0; padding-bottom: 0; border-bottom: none; }
.qa-q { font-weight: 600; font-size: 0.88rem; color: #1e3a8a; margin-bottom: 0.25rem; }
.qa-a { font-size: 0.88rem; color: #334155; }
</style>
</head>
<body>

<header class="header-bar">
  <div class="brand">StudyForge Polity . Part V: The Union</div>
  <nav class="nav-links">
    <a href="07-fundamental-rights.html">Prev: Rights</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="13-union-legislature.html">Next: Legislature</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part V . Chapter I: The Executive (Articles 52 to 78)</span>
    <h1 class="hero-title">Chapter 12: The Union Executive</h1>
    <p class="hero-desc">
      A forensic, evidence-grounded study of the President, Vice-President, Prime Minister, and the Central Council of Ministers. Grounded in the Constitution of India, CAD Debates, landmark Supreme Court jurisprudence (Ram Jawaya Kapur, Shamsher Singh, DC Wadhwa, Kehar Singh), and M. Laxmikanth 8th Edition.
    </p>
  </section>

  <!-- STATION 1: PRESIDENT OF INDIA -->
  <article class="station-card" id="station-12-1">
    <div class="station-header">
      <h2 class="station-title">Station 12.1: The President of India (Articles 52 to 62, 72, 111, 123)</h2>
      <span class="station-tag">Fact Range: F-17-001 to F-17-065</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          The Constituent Assembly rejected direct universal election for the President to avoid creating a competing executive rival to the Prime Minister. Instead, it instituted an indirect federal electoral college maintaining exact parity between the Union and the States.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Electoral College (Art 54) includes elected MPs and elected MLAs. Formula: MLA Vote Value = [State Pop (1971) / (MLAs * 1000)]. MP Vote Value = [Total MLA Votes / Total elected MPs]. Impeachment (Art 61) requires 2/3rd total membership of each House. Article 123 limits ordinances to parliamentary recess.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Establishes a parliamentary constitutional head (de jure executive) bound by Council of Ministers advice (Art 74, Shamsher Singh 1974), retaining reserve situational discretion during hung parliaments, government dismissal, and bill reconsiderations.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Nominated MPs vote in Impeachment (Art 61) but NOT in Presidential Election (Art 54). State MLAs vote in Election but NOT in Impeachment. Indian President possesses Absolute, Suspensive, and Pocket Veto, but NO Qualified Veto (unlike the US President).
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Presidential Powers, Electoral College & Veto Decision Matrix</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 360" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="360" fill="#f8fafc" rx="8"/>
          <!-- Block 1: Electoral College -->
          <rect x="30" y="30" width="280" height="300" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="170" y="65" font-family="-apple-system, sans-serif" font-size="15" font-weight="700" fill="#1e3a8a" text-anchor="middle">Electoral College (Art 54)</text>
          <line x1="45" y1="80" x2="295" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <rect x="45" y="95" width="250" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="115" font-size="11" font-weight="700" fill="#1e40af">Elected MPs (LS + RS)</text>
          <text x="55" y="130" font-size="10" fill="#64748b">Nominated members excluded</text>
          <rect x="45" y="145" width="250" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="165" font-size="11" font-weight="700" fill="#1e40af">Elected State MLAs</text>
          <text x="55" y="180" font-size="10" fill="#64748b">Legislative Councils excluded</text>
          <rect x="45" y="195" width="250" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="215" font-size="11" font-weight="700" fill="#1e40af">Elected UT MLAs</text>
          <text x="55" y="230" font-size="10" fill="#64748b">Delhi, Puducherry, J&amp;K (70th Am)</text>
          <rect x="45" y="245" width="250" height="65" fill="#dbeafe" stroke="#3b82f6" rx="4"/>
          <text x="55" y="265" font-size="11" font-weight="700" fill="#1e3a8a">Electoral Quota Formula</text>
          <text x="55" y="282" font-size="10" fill="#1e40af">[Total Valid Votes / 2] + 1</text>
          <text x="55" y="298" font-size="9" fill="#475569">Single Transferable Vote (PR)</text>

          <!-- Block 2: Veto Pathways -->
          <rect x="340" y="30" width="310" height="300" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="495" y="65" font-family="-apple-system, sans-serif" font-size="15" font-weight="700" fill="#166534" text-anchor="middle">Veto Powers (Article 111)</text>
          <line x1="355" y1="80" x2="635" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="355" y="95" width="280" height="60" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="365" y="115" font-size="11" font-weight="700" fill="#15803d">1. Absolute Veto</text>
          <text x="365" y="132" font-size="10" fill="#475569">Withholding assent terminates bill.</text>
          <text x="365" y="147" font-size="9" fill="#166534">Used for Private Member bills or cabinet falls.</text>
          <rect x="355" y="165" width="280" height="60" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="365" y="185" font-size="11" font-weight="700" fill="#15803d">2. Suspensive Veto</text>
          <text x="365" y="202" font-size="10" fill="#475569">Returned for reconsideration.</text>
          <text x="365" y="217" font-size="9" fill="#166534">Overridden by simple majority; no veto on Money Bills.</text>
          <rect x="355" y="235" width="280" height="75" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="365" y="255" font-size="11" font-weight="700" fill="#15803d">3. Pocket Veto</text>
          <text x="365" y="272" font-size="10" fill="#475569">Bill kept pending indefinitely (no time limit).</text>
          <text x="365" y="287" font-size="9" fill="#166534">Used: Zail Singh (1986 Indian Post Office Bill).</text>
          <text x="365" y="301" font-size="9" fill="#b91c1c">Cannot veto Constitutional Amendments (Art 368).</text>

          <!-- Block 3: Extraordinary Powers -->
          <rect x="680" y="30" width="290" height="300" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="825" y="65" font-family="-apple-system, sans-serif" font-size="15" font-weight="700" fill="#92400e" text-anchor="middle">Emergency &amp; Clemency Powers</text>
          <line x1="695" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="695" y="95" width="260" height="65" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="705" y="115" font-size="11" font-weight="700" fill="#b45309">Article 123: Ordinances</text>
          <text x="705" y="132" font-size="10" fill="#475569">Only during recess of either House.</text>
          <text x="705" y="147" font-size="9" fill="#92400e">Max lifespan: 6 months and 6 weeks.</text>
          <rect x="695" y="170" width="260" height="75" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="705" y="190" font-size="11" font-weight="700" fill="#b45309">Article 72: Pardoning Power</text>
          <text x="705" y="207" font-size="10" fill="#475569">Pardon, Commute, Remit, Respite, Reprieve.</text>
          <text x="705" y="222" font-size="9" fill="#92400e">Bound by Cabinet advice (Maru Ram 1980).</text>
          <text x="705" y="236" font-size="9" fill="#475569">Subject to review for bias (Epuru Sudhakar).</text>
          <rect x="695" y="255" width="260" height="55" fill="#fef3c7" stroke="#f59e0b" rx="4"/>
          <text x="705" y="275" font-size="11" font-weight="700" fill="#92400e">Impeachment Quorum (Art 61)</text>
          <text x="705" y="292" font-size="10" fill="#b45309">2/3rd of TOTAL membership of each House.</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> The President of India is elected by a proportional representation electoral college consisting exclusively of elected members of Parliament, State Legislative Assemblies, and Union Territory assemblies (Delhi, Puducherry, J&amp;K). The vote value balances federal parity based on the 1971 census. The President possesses three veto powers over ordinary bills: absolute veto, suspensive veto (overridden by simple majority), and pocket veto. Under Article 123, ordinances have a maximum duration of six months and six weeks, while clemency under Article 72 is exercised strictly on cabinet advice subject to limited judicial review.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a three-column box layout: Box 1 (Left): "Electoral College (Art 54)" with ticks for Elected MPs + Elected MLAs, cross for Nominated/Councils. Box 2 (Center): "Assent Fork (Art 111)" branching into Assent, Suspensive Veto (Return), and Pocket Veto (Keep Pending). Box 3 (Right): "Ordinance Clock (Art 123)" showing recess trigger and 6 months + 6 weeks timeline.
      </div>

      <div class="image-plate-box">
        <img src="../assets/img/Ambedkar_addressing_assembly_20261026014432.jpg" alt="Dr B.R. Ambedkar addressing the Constituent Assembly on Presidential Executive Powers">
        <div class="image-caption">Dr. B.R. Ambedkar addressing the Constituent Assembly on the constitutional balance between the President and the Council of Ministers under the Westminster framework.</div>
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Define Electoral Quota in Indian Presidential Election.</div>
        <div class="qa-a">The minimum number of valid votes required for a presidential candidate to secure victory, calculated as [Total Valid Votes Polled / 2] + 1 under Article 55(2).</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Differentiate between the Pardoning Powers of the President (Article 72) and the Governor (Article 161).</div>
        <div class="qa-a">1. Death Sentence: The President can grant a pardon for death sentences under all laws, whereas the Governor cannot pardon death sentences (can only suspend, remit, or commute). 2. Court-Martial: The President can pardon sentences awarded by Military Courts (Courts-Martial); the Governor has no power over court-martial sentences. 3. Territorial Scope: Presidential power extends across Union laws nationwide; Governor power is restricted to offenses against state laws within state jurisdiction.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">11-Marker: Critically evaluate the constitutional position and discretionary powers of the President of India in light of judicial pronouncements.</div>
        <div class="qa-a">The President of India is the constitutional head of state under Article 52, representing the sovereign dignity of the Republic. Under Article 53, executive power is vested in the President, but Article 74 mandates that the President shall act in accordance with the aid and advice of the Council of Ministers headed by the Prime Minister. The 42nd Amendment made this advice binding, while the 44th Amendment added a proviso permitting the President to return advice once for reconsideration.<br><br>Judicial interpretation has consistently reaffirmed the nominal nature of the presidency. In Ram Jawaya Kapur (1955) and the 7-judge bench ruling in Shamsher Singh (1974), the Supreme Court ruled that the President is not an executive ruler but a constitutional head bound by ministerial advice. However, the President wields vital situational discretion: (a) appointing the Prime Minister during a hung parliament, (b) dismissing a ministry that has lost legislative confidence, (c) dissolving the Lok Sabha when no viable government exists, and (d) exercising pocket veto on contentious legislation (e.g. Zail Singh on the 1986 Postal Bill). In conclusion, the President serves not as an autocratic counterweight, but as the supreme constitutional brake and guardian of republican integrity.</div>
      </div>
    </div>
  </article>

  <!-- STATION 2: PRIME MINISTER & COUNCIL OF MINISTERS -->
  <article class="station-card" id="station-12-2">
    <div class="station-header">
      <h2 class="station-title">Station 12.2: Prime Minister &amp; Council of Ministers (Articles 74, 75, 78)</h2>
      <span class="station-tag">Fact Range: F-19-001 to F-19-030</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          India chose the British Westminster system over the American presidential model to ensure executive accountability to the legislature, avoiding executive-legislative deadlocks in a newly independent, highly diverse republic.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 74 creates the Council of Ministers to aid and advise the President. Article 75 mandates collective responsibility to the Lok Sabha. The 91st Constitutional Amendment Act (2003) capped the Council of Ministers size at 15 percent of the total Lok Sabha strength.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Concentrates de facto executive power in the Prime Minister as the keystone of the cabinet arch, presiding over cabinet decisions, advising dissolution of Lok Sabha, and serving as the primary channel of communication with the President under Article 78.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Ministers hold office during the pleasure of the President (individual responsibility), but the Council of Ministers is collectively responsible to the Lok Sabha ONLY (not Parliament as a whole or Rajya Sabha). Article 74(2) bars courts from inquiring into ministerial advice.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Westminster Cabinet Accountability &amp; Institutional Communication Flow</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
          <!-- President Box -->
          <rect x="50" y="40" width="220" height="220" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5" rx="6"/>
          <text x="160" y="75" font-family="-apple-system, sans-serif" font-size="15" font-weight="700" fill="#1e3a8a" text-anchor="middle">President of India</text>
          <text x="160" y="95" font-size="11" fill="#3b82f6" text-anchor="middle">De Jure Head of State</text>
          <line x1="65" y1="110" x2="255" y2="110" stroke="#bfdbfe" stroke-width="1"/>
          <text x="70" y="135" font-size="10" fill="#475569">- Bounded by Art 74 Advice</text>
          <text x="70" y="155" font-size="10" fill="#475569">- Can return advice once (44th Am)</text>
          <text x="70" y="175" font-size="10" fill="#475569">- Reconsideration advice binding</text>
          <text x="70" y="195" font-size="10" fill="#475569">- Receives info under Art 78</text>
          <text x="70" y="215" font-size="10" fill="#b91c1c">- Individual pleasure (Art 75(2))</text>

          <!-- Communication Arrows -->
          <path d="M 270 110 L 370 110" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow)"/>
          <text x="320" y="100" font-size="10" font-weight="700" fill="#2563eb" text-anchor="middle">Art 74 Advice</text>
          <path d="M 370 170 L 270 170" stroke="#059669" stroke-width="2"/>
          <text x="320" y="162" font-size="10" font-weight="700" fill="#059669" text-anchor="middle">Art 78 Info Link</text>

          <!-- Prime Minister & Cabinet Box -->
          <rect x="380" y="40" width="250" height="220" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" rx="6"/>
          <text x="505" y="75" font-family="-apple-system, sans-serif" font-size="15" font-weight="700" fill="#166534" text-anchor="middle">Prime Minister &amp; Cabinet</text>
          <text x="505" y="95" font-size="11" fill="#10b981" text-anchor="middle">De Facto Real Executive</text>
          <line x1="395" y1="110" x2="615" y2="110" stroke="#bbf7d0" stroke-width="1"/>
          <text x="400" y="135" font-size="10" fill="#475569">- Keystone of Cabinet Arch</text>
          <text x="400" y="155" font-size="10" fill="#475569">- 91st Amendment Cap: 15% LS</text>
          <text x="400" y="175" font-size="10" fill="#475569">- Collective Responsibility (Art 75)</text>
          <text x="400" y="195" font-size="10" fill="#475569">- Non-member minister: 6-month limit</text>
          <text x="400" y="215" font-size="10" fill="#166534">- Directs all Union Administration</text>

          <!-- Responsibility Arrows -->
          <path d="M 630 150 L 730 150" stroke="#7c3aed" stroke-width="2"/>
          <text x="680" y="140" font-size="10" font-weight="700" fill="#7c3aed" text-anchor="middle">Art 75(3)</text>
          <text x="680" y="165" font-size="9" fill="#6b21a8" text-anchor="middle">Collective Fall</text>

          <!-- Lok Sabha Box -->
          <rect x="740" y="40" width="210" height="220" fill="#faf5ff" stroke="#d8b4fe" stroke-width="1.5" rx="6"/>
          <text x="845" y="75" font-family="-apple-system, sans-serif" font-size="15" font-weight="700" fill="#6b21a8" text-anchor="middle">Lok Sabha (Popular House)</text>
          <text x="845" y="95" font-size="11" fill="#9333ea" text-anchor="middle">Sole Arbiter of Confidence</text>
          <line x1="755" y1="110" x2="935" y2="110" stroke="#e9d5ff" stroke-width="1"/>
          <text x="760" y="135" font-size="10" fill="#475569">- No-Confidence Motion</text>
          <text x="760" y="155" font-size="10" fill="#475569">- Money Bill control</text>
          <text x="760" y="175" font-size="10" fill="#475569">- Defeat collapses whole Council</text>
          <text x="760" y="195" font-size="10" fill="#475569">- Censure Motion sanctions</text>
          <text x="760" y="215" font-size="10" fill="#6b21a8">- RS cannot remove Cabinet</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> Under the Indian Westminster system, the Prime Minister is the real de facto executive. The Council of Ministers advises the President under Article 74, which is binding subject to one reconsideration under the 44th Amendment. Under Article 75(3), the Council of Ministers is collectively responsible solely to the Lok Sabha; if a no-confidence motion passes, all ministers must resign together. The 91st Amendment restricts the Council size to 15 percent of Lok Sabha membership.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Sketch three connected rectangles: "President (Nominal)" &lt;---(Art 74 Advice / Art 78 Info)---&gt; "Prime Minister &amp; Council (15% Cap)" ---&gt; "Lok Sabha (Collective Responsibility Art 75(3))". Label the right arrow "Swim or Sink Together".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: What is the 91st Constitutional Amendment Act (2003) limitation on the Council of Ministers?</div>
        <div class="qa-a">It inserted Article 75(1A), capping the total number of ministers, including the Prime Minister, to a maximum of 15 percent of the total strength of the Lok Sabha.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Explain the doctrine of Collective Responsibility under Article 75(3).</div>
        <div class="qa-a">1. Constitutional Rule: The Council of Ministers is collectively responsible to the Lok Sabha. 2. Swim or Sink Together: A defeat on a vote of confidence, money bill, or censure motion forces the entire ministry to resign collectively. 3. Cabinet Solidarity: Ministers must publicly support all cabinet decisions; if a minister disagrees, they must resign (e.g. Dr. B.R. Ambedkar over Hindu Code Bill 1951).</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 13: THE UNION LEGISLATURE (PARLIAMENT)
# -----------------------------------------------------------------

ch13_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 13: The Union Legislature (Parliament, Lawmaking & Committees) - StudyForge Polity</title>
<style>
:root {
  --primary: #1e293b;
  --primary-accent: #2563eb;
  --primary-light: #eff6ff;
  --primary-border: #bfdbfe;
  --accent: #b45309;
  --text-main: #1f2937;
  --text-muted: #4b5563;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --radius: 8px;
  --shadow: 0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  line-height: 1.65;
  color: var(--text-main);
  background: var(--bg-page);
  padding: 0;
}
.header-bar {
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
  padding: 0.75rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  position: sticky;
  top: 0;
  z-index: 50;
}
.header-bar .brand { font-size: 1rem; font-weight: 800; color: #1e3a8a; }
.header-bar .nav-links a {
  color: #475569;
  text-decoration: none;
  font-size: 0.85rem;
  font-weight: 600;
  margin-left: 1.25rem;
}
.header-bar .nav-links a:hover { color: #1e3a8a; }
.container { max-width: 1040px; margin: 2rem auto; padding: 0 1.5rem; }
.hero-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2.5rem;
  margin-bottom: 2rem;
  box-shadow: var(--shadow);
}
.hero-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  border-radius: 9999px;
  background: var(--primary-light);
  color: var(--primary-accent);
  margin-bottom: 1rem;
}
.hero-title { font-size: 2.2rem; font-weight: 800; color: #0f172a; margin-bottom: 0.75rem; }
.hero-desc { font-size: 1.05rem; color: #475569; max-width: 800px; margin-bottom: 1.5rem; }
.station-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2rem;
  margin-bottom: 2.5rem;
  box-shadow: var(--shadow);
}
.station-header {
  border-bottom: 1px solid #f1f5f9;
  padding-bottom: 1rem;
  margin-bottom: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.station-title { font-size: 1.4rem; font-weight: 700; color: #1e293b; }
.station-tag { font-size: 0.8rem; font-weight: 600; color: #64748b; background: #f1f5f9; padding: 0.2rem 0.6rem; border-radius: 4px; }
.scaffold-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.25rem;
  margin-bottom: 1.75rem;
}
.scaffold-box {
  background: #f8fafc;
  border-left: 4px solid #cbd5e1;
  padding: 1rem 1.25rem;
  border-radius: 0 var(--radius) var(--radius) 0;
}
.scaffold-box.trigger { border-left-color: #3b82f6; background: #eff6ff; }
.scaffold-box.mechanism { border-left-color: #10b981; background: #f0fdf4; }
.scaffold-box.outcome { border-left-color: #8b5cf6; background: #f5f3ff; }
.scaffold-box.trap { border-left-color: #f59e0b; background: #fffbeb; }
.scaffold-label { font-size: 0.75rem; font-weight: 700; text-transform: uppercase; margin-bottom: 0.35rem; color: #475569; }
.scaffold-text { font-size: 0.92rem; color: #334155; }
.visual-section {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 1.5rem;
  margin: 1.75rem 0;
}
.visual-title { font-size: 1rem; font-weight: 700; color: #1e293b; margin-bottom: 0.5rem; display: flex; align-items: center; justify-content: space-between; }
.svg-wrap { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 1rem; margin-top: 1rem; overflow-x: auto; }
.svg-wrap svg { width: 100%; height: auto; display: block; }
.text-twin {
  background: #f1f5f9;
  border-left: 3px solid #64748b;
  padding: 0.85rem 1.2rem;
  font-size: 0.88rem;
  color: #334155;
  margin-top: 1rem;
  border-radius: 0 4px 4px 0;
}
.sketch-box {
  background: #fffdf5;
  border: 1px dashed #d97706;
  border-radius: 6px;
  padding: 1rem 1.25rem;
  margin-top: 1rem;
  font-size: 0.88rem;
  color: #78350f;
}
.qa-box {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 1.25rem;
  margin-top: 1.5rem;
}
.qa-header { font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 0.75rem; }
.qa-item { margin-bottom: 1rem; padding-bottom: 0.75rem; border-bottom: 1px solid #f1f5f9; }
.qa-item:last-child { margin-bottom: 0; padding-bottom: 0; border-bottom: none; }
.qa-q { font-weight: 600; font-size: 0.88rem; color: #1e3a8a; margin-bottom: 0.25rem; }
.qa-a { font-size: 0.88rem; color: #334155; }
</style>
</head>
<body>

<header class="header-bar">
  <div class="brand">StudyForge Polity . Part V: The Union</div>
  <nav class="nav-links">
    <a href="12-union-executive.html">Prev: Executive</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="14-state-executive.html">Next: State Govt</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part V . Chapter II: Parliament (Articles 79 to 122)</span>
    <h1 class="hero-title">Chapter 13: The Union Legislature</h1>
    <p class="hero-desc">
      A forensic, comprehensive structural analysis of the Parliament of India, comprising the President, Council of States (Rajya Sabha), and House of the People (Lok Sabha). Covers parliamentary devices, legislative procedure, money bills, financial bills, the budgetary cycle, and parliamentary committees.
    </p>
  </section>

  <!-- STATION 13.1: LAWMAKING & MONEY BILLS -->
  <article class="station-card" id="station-13-1">
    <div class="station-header">
      <h2 class="station-title">Station 13.1: Lawmaking Machinery &amp; The Money Bill Asymmetry (Articles 107 to 111)</h2>
      <span class="station-tag">Fact Range: F-21-001 to F-21-040</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Democratic legitimacy demands that the taxation and expenditure of public funds rest solely with the directly elected representatives of the people, necessitating an asymmetric bicameral system where the popular house has legislative pre-eminence over public finances.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 109 governs Money Bills (defined in Art 110). A Money Bill can only be introduced in Lok Sabha on President recommendation. Rajya Sabha cannot reject or amend; must return within 14 days with recommendations. Speaker certificate is final (Art 110(3)). No joint sitting is permitted for Money Bills (Art 108).
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Guarantees executive stability by ensuring the cabinet can finance public administration without facing chronic legislative gridlock from an unelected or indirectly elected upper chamber.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Financial Bill (I) under Art 117(1) requires President recommendation and introduction only in Lok Sabha, but once introduced, follows the ordinary bill procedure (Rajya Sabha can reject or amend, joint sitting applies). Financial Bill (II) under Art 117(3) can originate in either house.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Comparative Bill Pathway &amp; Joint Sitting Decision Tree</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Column 1: Ordinary Bill -->
          <rect x="30" y="30" width="300" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="180" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Ordinary Bill (Art 107)</text>
          <line x1="45" y1="80" x2="315" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <text x="50" y="105" font-size="11" fill="#1e40af">- Origin: Either House (LS or RS)</text>
          <text x="50" y="130" font-size="11" fill="#1e40af">- Recommendation: Not required</text>
          <text x="50" y="155" font-size="11" fill="#1e40af">- RS Powers: Can reject or amend</text>
          <text x="50" y="180" font-size="11" fill="#1e40af">- RS Delay Max: 6 Months</text>
          <rect x="45" y="200" width="270" height="70" fill="#dbeafe" stroke="#3b82f6" rx="4"/>
          <text x="55" y="222" font-size="11" font-weight="700" fill="#1e3a8a">Joint Sitting (Art 108): YES</text>
          <text x="55" y="240" font-size="10" fill="#1e40af">Summoned by President;</text>
          <text x="55" y="256" font-size="10" fill="#475569">Presided by Lok Sabha Speaker.</text>

          <!-- Column 2: Money Bill -->
          <rect x="350" y="30" width="300" height="260" fill="#fef2f2" stroke="#fecaca" stroke-width="1.5" rx="6"/>
          <text x="500" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#991b1b" text-anchor="middle">Money Bill (Art 110)</text>
          <line x1="365" y1="80" x2="635" y2="80" stroke="#fecaca" stroke-width="1"/>
          <text x="370" y="105" font-size="11" fill="#b91c1c">- Origin: Lok Sabha ONLY</text>
          <text x="370" y="130" font-size="11" fill="#b91c1c">- Recommendation: President MANDATORY</text>
          <text x="370" y="155" font-size="11" fill="#b91c1c">- RS Powers: Cannot reject or amend</text>
          <text x="370" y="180" font-size="11" fill="#b91c1c">- RS Delay Max: Exactly 14 Days</text>
          <rect x="365" y="200" width="270" height="70" fill="#fee2e2" stroke="#ef4444" rx="4"/>
          <text x="375" y="222" font-size="11" font-weight="700" fill="#991b1b">Joint Sitting (Art 108): STRICTLY NO</text>
          <text x="375" y="240" font-size="10" fill="#b91c1c">Deemed passed after 14 days;</text>
          <text x="375" y="256" font-size="10" fill="#7f1d1d">President cannot return for review.</text>

          <!-- Column 3: Financial Bill I & II -->
          <rect x="670" y="30" width="300" height="260" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="820" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">Financial Bills (Art 117)</text>
          <line x1="685" y1="80" x2="955" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <text x="690" y="105" font-size="11" fill="#15803d">- Fin Bill I (117(1)): LS only + Pres Rec</text>
          <text x="690" y="130" font-size="11" fill="#15803d">- Fin Bill II (117(3)): Either House</text>
          <text x="690" y="155" font-size="11" fill="#15803d">- RS Powers: Full powers to amend/reject</text>
          <text x="690" y="180" font-size="11" fill="#15803d">- Treated as Ordinary Bill after introduction</text>
          <rect x="685" y="200" width="270" height="70" fill="#dcfce7" stroke="#22c55e" rx="4"/>
          <text x="695" y="222" font-size="11" font-weight="700" fill="#166534">Joint Sitting (Art 108): YES</text>
          <text x="695" y="240" font-size="10" fill="#15803d">Applies if deadlock exceeds 6 months;</text>
          <text x="695" y="256" font-size="10" fill="#14532d">Subject to Speaker precedence.</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> The legislative procedure establishes an asymmetry between Ordinary Bills and Money Bills. Ordinary bills can originate in either House, require no presidential recommendation, allow Rajya Sabha a six-month delay with full amending and rejection powers, and can be resolved through an Article 108 joint sitting presided over by the Speaker. Money bills under Article 110 can only originate in Lok Sabha on presidential recommendation, give Rajya Sabha only fourteen days to recommend changes, forbid joint sittings, and cannot be returned by the President.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a 3-way vertical comparison table: Headers: "Ordinary (107)", "Money (110)", "Constitution Am (368)". Rows: Origin (Either / LS Only / Either), RS Delay (6 Mo / 14 Days / None), Joint Sitting (Yes / No / No).
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: What is the significance of the Speaker's certificate under Article 110(3)?</div>
        <div class="qa-a">The decision of the Lok Sabha Speaker on whether a bill is a Money Bill is final and cannot be questioned in either House or by the President, though subject to limited judicial review for constitutional compliance (Aadhaar Case 2018).</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the composition and functions of the Public Accounts Committee (PAC).</div>
        <div class="qa-a">1. Composition: 22 members (15 Lok Sabha, 7 Rajya Sabha) elected annually by proportional representation with single transferable vote; no minister can be a member. 2. Leadership: Since 1967, by convention, the Chairman is selected from the Opposition. 3. Function: Forensically examines the audit reports of the CAG on appropriation accounts, finance accounts, and public expenditure to ensure money was spent lawfully for the approved purpose.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">11-Marker: Analyze the six stages of the Budget enactment in the Indian Parliament and evaluate the mechanisms of legislative control over public expenditure.</div>
        <div class="qa-a">Under Article 112, the President causes to be laid before both Houses of Parliament the Annual Financial Statement. The enactment of the Budget follows six distinct sequential stages:<br><br>1. Presentation of Budget: Finance Minister presents the budget speech in Lok Sabha without discussion.<br>2. General Discussion: Both Houses discuss general economic policies without voting on demands.<br>3. Scrutiny by Departmental Standing Committees: 24 Departmental Standing Committees examine demands for grants of concerned ministries over a 3 to 4-week recess.<br>4. Voting on Demands for Grants: Exclusive privilege of Lok Sabha; voting occurs demand by demand. MPs can move Cut Motions (Policy Cut to Re 1, Economy Cut, or Token Cut by Rs 100). On the last day, undiscussed demands are put to vote under the Guillotine.<br>5. Passing of Appropriation Bill (Article 114): Authorizes withdrawal from the Consolidated Fund of India; no money can be drawn without this law.<br>6. Passing of Finance Bill (Article 117): Enacts tax proposals and legalizes revenue collection.<br><br>Legislative control is reinforced post-expenditure through financial watchdog committees (Public Accounts Committee, Estimates Committee, and Committee on Public Undertakings) assisted by the CAG. However, executive control remains dominant because of the anti-defection law (Tenth Schedule) and the frequent use of the Guillotine due to tight parliamentary time limits.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# Write to subjects/polity/02-production/
with open('subjects/polity/02-production/12-union-executive.html', 'w', encoding='utf-8') as f:
    f.write(ch12_html)
with open('subjects/polity/02-production/13-union-legislature.html', 'w', encoding='utf-8') as f:
    f.write(ch13_html)

# Write to polity/book/
with open('polity/book/12-union-executive.html', 'w', encoding='utf-8') as f:
    f.write(ch12_html)
with open('polity/book/13-union-legislature.html', 'w', encoding='utf-8') as f:
    f.write(ch13_html)

print("Phase 4 Production HTML files generated successfully!")

