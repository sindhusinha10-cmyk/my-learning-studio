"""
Script to build Production HTML modules for Phase 7:
1. 18-emergency-provisions.html (Emergency Provisions, 44th Amendment Protective Shield, SR Bommai Doctrine)
2. 19-centre-state-relations.html (Centre-State Relations, Inter-State Relations, NWDT Award, Central Zonal Council)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 18: EMERGENCY PROVISIONS
# -----------------------------------------------------------------

ch18_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 18: Emergency Provisions & The Bommai Doctrine - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Part XVIII: Emergency Provisions</div>
  <nav class="nav-links">
    <a href="17-high-courts.html">Prev: Judiciary</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="19-centre-state-relations.html">Next: Federal Dynamics</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part XVIII: Articles 352 to 360</span>
    <h1 class="hero-title">Chapter 18: Emergency Provisions</h1>
    <p class="hero-desc">
      A forensic analysis of the emergency framework of the Indian Constitution, contrasting National Emergency (Article 352), President Rule (Article 356), and Financial Emergency (Article 360). Examines the 44th Amendment protective architecture, the non-derogability of Articles 20 and 21, and the landmark SR Bommai (1994) judicial standards governing state government dismissals.
    </p>
  </section>

  <!-- STATION 18.1: EMERGENCY TYPOLOGY & BOMMAI BENCHMARK -->
  <article class="station-card" id="station-18-1">
    <div class="station-header">
      <h2 class="station-title">Station 18.1: The Three Emergencies &amp; The SR Bommai Safeguards (Articles 352, 356, 360)</h2>
      <span class="station-tag">Fact Range: F-20-001 to F-20-007</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Sovereign survival during foreign invasions, civil revolts, or systemic constitutional collapse required empowering the Union executive to act decisively, while the bitter memory of the 1975 Emergency necessitated rigid parliamentary and judicial checks against executive tyranny.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 352: War, External Aggression, Armed Rebellion; written cabinet advice; 1-month special majority approval; Articles 20 and 21 never suspended. Article 356: Proclaimed on Governor report; 2-month simple majority approval; max 3 years. Article 360: Financial emergency. SR Bommai: Proclamation subject to judicial review; no assembly dissolution before Parliament approval.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Converts the federal balance into a unitary system during national crises, preserving state survival without destroying fundamental civil liberties or basic federal structures.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          National Emergency requires SPECIAL MAJORITY approval (Article 352), but President Rule (Article 356) and Financial Emergency (Article 360) require only SIMPLE MAJORITY. Articles 20 and 21 can NEVER be suspended under Article 359 during any emergency.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Emergency Typology, Approval Quorum &amp; Bommai Protections</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Block 1: National Emergency -->
          <rect x="30" y="30" width="300" height="260" fill="#fef2f2" stroke="#fecaca" stroke-width="1.5" rx="6"/>
          <text x="180" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#991b1b" text-anchor="middle">National Emergency (Art 352)</text>
          <line x1="45" y1="80" x2="315" y2="80" stroke="#fecaca" stroke-width="1"/>
          <text x="50" y="105" font-size="10" font-weight="700" fill="#b91c1c">Grounds (44th Amendment):</text>
          <text x="50" y="120" font-size="9" fill="#475569">War, External Aggression, Armed Rebellion</text>
          <text x="50" y="145" font-size="10" font-weight="700" fill="#b91c1c">Approval &amp; Majority:</text>
          <text x="50" y="160" font-size="9" fill="#7f1d1d">Within 1 Month by SPECIAL MAJORITY</text>
          <text x="50" y="174" font-size="9" fill="#475569">Renewed every 6 months</text>
          <rect x="45" y="190" width="270" height="85" fill="#ffffff" stroke="#fca5a5" rx="4"/>
          <text x="55" y="210" font-size="10" font-weight="700" fill="#991b1b">Fundamental Rights Impact</text>
          <text x="55" y="226" font-size="9" fill="#475569">- Art 358: Art 19 suspended automatically</text>
          <text x="55" y="240" font-size="9" fill="#475569">- Art 359: Enforcement of other FRs suspended</text>
          <text x="55" y="258" font-size="9" font-weight="700" fill="#b91c1c">STRICTLY PROTECTED: Arts 20 &amp; 21</text>

          <!-- Block 2: President Rule -->
          <rect x="350" y="30" width="310" height="260" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="505" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">President Rule (Art 356)</text>
          <line x1="365" y1="80" x2="645" y2="80" stroke="#fde68a" stroke-width="1"/>
          <text x="370" y="105" font-size="10" font-weight="700" fill="#b45309">Grounds (Arts 356 &amp; 365):</text>
          <text x="370" y="120" font-size="9" fill="#475569">Constitutional breakdown; Art 365 non-compliance</text>
          <text x="370" y="145" font-size="10" font-weight="700" fill="#b45309">Approval &amp; Majority:</text>
          <text x="370" y="160" font-size="9" fill="#92400e">Within 2 Months by SIMPLE MAJORITY</text>
          <text x="370" y="174" font-size="9" fill="#475569">Max 3 years (Conditions after 1 yr)</text>
          <rect x="365" y="190" width="280" height="85" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="375" y="210" font-size="10" font-weight="700" fill="#92400e">SR Bommai (1994) Benchmark</text>
          <text x="375" y="226" font-size="9" fill="#475569">- Proclamation subject to Judicial Review</text>
          <text x="375" y="240" font-size="9" fill="#475569">- Assembly NOT dissolved before Parl approval</text>
          <text x="375" y="255" font-size="9" fill="#15803d">- Floor test mandatory to assess majority</text>

          <!-- Block 3: Financial Emergency -->
          <rect x="680" y="30" width="290" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="825" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Financial Emergency (Art 360)</text>
          <line x1="695" y1="80" x2="955" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <text x="700" y="105" font-size="10" font-weight="700" fill="#1e40af">Ground:</text>
          <text x="700" y="120" font-size="9" fill="#475569">Threat to financial stability or credit of India</text>
          <text x="700" y="145" font-size="10" font-weight="700" fill="#1e40af">Approval &amp; Duration:</text>
          <text x="700" y="160" font-size="9" fill="#1e40af">Approved in 2 Months by SIMPLE MAJORITY</text>
          <text x="700" y="174" font-size="9" fill="#475569">Continues indefinitely until revoked</text>
          <rect x="695" y="190" width="260" height="85" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="705" y="210" font-size="10" font-weight="700" fill="#1e3a8a">Consequences &amp; Status</text>
          <text x="705" y="226" font-size="9" fill="#475569">- Reduction of salaries of public servants</text>
          <text x="705" y="240" font-size="9" fill="#475569">- Reduction of SC &amp; HC judges salaries</text>
          <text x="705" y="258" font-size="9" font-weight="700" fill="#166534">NEVER PROCLAIMED IN INDIA TO DATE</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> The Constitution provides three emergency mechanisms: National Emergency under Article 352, President Rule under Article 356, and Financial Emergency under Article 360. National Emergency requires written cabinet advice, approval within one month by special majority, and renewal every six months. Articles 20 and 21 can never be suspended under Article 359. President Rule requires simple majority approval within two months. Under the landmark SR Bommai ruling, President Rule is subject to judicial review, state assemblies cannot be dissolved prior to parliamentary ratification, and floor tests are mandatory. Financial emergency has never been invoked in India.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw three side-by-side columns: "National (Art 352)", "State (Art 356)", "Financial (Art 360)". Compare: Ground (War/Rebellion vs Constitutional Breakdown vs Credit Threat), Time for Approval (1 Month vs 2 Months vs 2 Months), Majority (Special vs Simple vs Simple). At the bottom, write: "Bommai: Floor Test Mandatory; Arts 20 &amp; 21 Non-Derogable".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: What is the parliamentary approval requirement for a proclamation under Article 352?</div>
        <div class="qa-a">Must be approved by both Houses of Parliament within one month by a special majority (majority of total membership and not less than two-thirds of members present and voting).</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the difference between Article 358 and Article 359 regarding the suspension of Fundamental Rights.</div>
        <div class="qa-a">1. Automatic vs Presidential Order: Article 358 automatically suspends Article 19 freedoms upon emergency declaration; Article 359 does not automatically suspend rights but empowers the President to suspend the right to move court. 2. Grounds: Article 358 operates only when emergency is declared on grounds of war or external aggression (not armed rebellion); Article 359 operates for all emergencies. 3. Scope Limitation: Article 358 suspends only Article 19; Article 359 can suspend enforcement of other rights EXCEPT Articles 20 and 21 which can never be touched.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 19: CENTRE-STATE & INTER-STATE RELATIONS
# -----------------------------------------------------------------

ch19_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 19: Centre-State & Inter-State Relations - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Parts XI &amp; XII: Federal Relations</div>
  <nav class="nav-links">
    <a href="18-emergency-provisions.html">Prev: Emergency</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="21-local-government.html">Next: Local Govt</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Parts XI &amp; XII: Articles 245 to 300</span>
    <h1 class="hero-title">Chapter 19: Centre-State &amp; Inter-State Relations</h1>
    <p class="hero-desc">
      A forensic examination of Indian federalism across legislative, administrative, and financial dimensions. Covers the Seventh Schedule tripartite division, parliamentary overrides under Articles 249 to 253, residuary powers under Article 248, the GST Council (Article 279A), Inter-State Council (Article 263), Central Zonal Council, and the Narmada Water Disputes Tribunal (NWDT 1979 award allocating 18.25 MAF to MP).
    </p>
  </section>

  <!-- STATION 19.1: FEDERAL RELATIONS & WATER SHARING -->
  <article class="station-card" id="station-19-1">
    <div class="station-header">
      <h2 class="station-title">Station 19.1: Centre-State Devolution, GST Council &amp; Narmada Water Dispute (Articles 245 to 293)</h2>
      <span class="station-tag">Fact Range: F-18-001 to F-19-005</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Maintaining economic unity across diverse state economies while managing inter-state river basins required institutional mechanisms balancing Union legislative authority with cooperative state consultation.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Seventh Schedule divides powers (Union 100, State 61, Concurrent 52). Article 248 vests residuary powers in Parliament. Article 262 excludes court jurisdiction on river tribunals. NWDT Award 1979 allocated 18.25 MAF to MP. Article 263 Inter-State Council (1990) and States Reorganisation Act Central Zonal Council (Prayagraj).
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Operates as cooperative federalism with a strong central chassis, resolving resource conflicts through tribunals and fiscal harmonization through the GST Council.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Zonal Councils are STATUTORY bodies under the 1956 Act (NOT constitutional bodies under Article 263). Supreme Court has NO jurisdiction to adjudicate river water disputes once a tribunal is constituted under Article 262.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Federal Coordination Architecture &amp; Narmada Water Allocation</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
          <!-- Block 1: Legislative Overrides -->
          <rect x="30" y="30" width="310" height="240" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="185" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Parliamentary State Overrides</text>
          <line x1="45" y1="80" x2="325" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <text x="50" y="105" font-size="10" fill="#1e40af">- Art 249: Rajya Sabha 2/3rd resolution</text>
          <text x="50" y="128" font-size="10" fill="#1e40af">- Art 250: During National Emergency</text>
          <text x="50" y="151" font-size="10" fill="#1e40af">- Art 252: Two or more states consent</text>
          <text x="50" y="174" font-size="10" fill="#1e40af">- Art 253: International treaty enforcement</text>
          <text x="50" y="197" font-size="10" fill="#1e40af">- Art 356: Under President Rule</text>
          <text x="50" y="222" font-size="10" font-weight="700" fill="#1e3a8a">Art 248: Residuary Powers in Union</text>

          <!-- Block 2: Narmada Water Award -->
          <rect x="360" y="30" width="310" height="240" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="515" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">NWDT Award 1979 (28 MAF)</text>
          <line x1="375" y1="80" x2="655" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="375" y="95" width="280" height="42" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="115" font-size="11" font-weight="700" fill="#15803d">Madhya Pradesh: 18.25 MAF (65%)</text>
          <text x="385" y="129" font-size="9" fill="#475569">Largest riparian share (Indira Sagar Dam)</text>
          <rect x="375" y="145" width="280" height="38" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="165" font-size="11" font-weight="700" fill="#15803d">Gujarat: 9.00 MAF (Sardar Sarovar)</text>
          <rect x="375" y="190" width="280" height="32" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="210" font-size="10" fill="#475569">Rajasthan: 0.50 MAF | Maharashtra: 0.25 MAF</text>
          <text x="515" y="248" font-size="9" font-weight="700" fill="#166534" text-anchor="middle">Art 262: Supreme Court Barred from Review</text>

          <!-- Block 3: Zonal & GST Councils -->
          <rect x="690" y="30" width="280" height="240" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">Cooperative Councils</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="705" y="95" width="250" height="60" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="115" font-size="10" font-weight="700" fill="#b45309">Central Zonal Council (Statutory)</text>
          <text x="715" y="130" font-size="9" fill="#475569">MP, UP, Uttarakhand, Chhattisgarh</text>
          <text x="715" y="144" font-size="8" fill="#92400e">HQ: Prayagraj | Chair: Home Minister</text>
          <rect x="705" y="165" width="250" height="65" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="185" font-size="10" font-weight="700" fill="#b45309">GST Council (Article 279A)</text>
          <text x="715" y="200" font-size="9" fill="#475569">Weightage: Centre 1/3rd, States 2/3rd</text>
          <text x="715" y="215" font-size="9" fill="#92400e">Decision threshold: 3/4th majority</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> Centre-State relations distribute powers across the Seventh Schedule while granting Parliament legislative overrides in the state sphere under Articles 249 to 253. Residuary powers belong exclusively to the Union under Article 248. Inter-state water disputes under Article 262 are decided by tribunals outside Supreme Court jurisdiction; the 1979 Narmada Water Disputes Tribunal allocated 18.25 MAF out of 28 MAF to Madhya Pradesh. Inter-State dialogue is facilitated by the Inter-State Council under Article 263 and the statutory Central Zonal Council headquartered at Prayagraj.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a balance scale: Left pan labeled "Union Legislative &amp; Financial Power (Arts 248, 249, 275)", Right pan labeled "State Autonomy (List II, GST Council 2/3rd vote)". In the center, sketch an arrow pointing to "Inter-State Water Tribunal (Art 262 - NWDT Award MP 18.25 MAF)".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: How are decisions taken in the GST Council under Article 279A?</div>
        <div class="qa-a">Decisions require a three-fourths (75%) majority of weighted votes of members present and voting, where the Central Government has one-third weightage and all State Governments combined have two-thirds weightage.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the mandate and composition of the Inter-State Council under Article 263.</div>
        <div class="qa-a">1. Constitutional Authority: Established by Presidential Order in 1990 based on Sarkaria Commission recommendations to foster cooperative federalism. 2. Composition: Chaired by the Prime Minister; includes Chief Ministers of all States and UTs with assemblies, administrators of other UTs, and six Union Cabinet Ministers nominated by the Prime Minister. 3. Mandate: Inquires into and advises upon disputes between states, investigates subjects of common interest, and makes recommendations for better policy coordination.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# Write to subjects/polity/02-production/
with open('subjects/polity/02-production/18-emergency-provisions.html', 'w', encoding='utf-8') as f:
    f.write(ch18_html)
with open('subjects/polity/02-production/19-centre-state-relations.html', 'w', encoding='utf-8') as f:
    f.write(ch19_html)

# Write to polity/book/
with open('polity/book/18-emergency-provisions.html', 'w', encoding='utf-8') as f:
    f.write(ch18_html)
with open('polity/book/19-centre-state-relations.html', 'w', encoding='utf-8') as f:
    f.write(ch19_html)

print("Phase 7 Production HTML files generated successfully!")

