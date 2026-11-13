"""
Script to build Production HTML modules for Phase 9:
1. 23-constitutional-bodies.html (CAG, ECI, Finance Commission, UPSC, MPPSC Indore)
2. 24-non-constitutional-bodies.html (NITI Aayog, NHRC, MP SHRC, CVC, Lokpal, MP Lokayukta)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 23: CONSTITUTIONAL BODIES & MPPSC
# -----------------------------------------------------------------

ch23_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 23: Constitutional Bodies & MPPSC - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Constitutional Watchdogs</div>
  <nav class="nav-links">
    <a href="21-local-government.html">Prev: Local Govt</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="24-non-constitutional-bodies.html">Next: Statutory Bodies</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Parts V, XII, XIV &amp; XVI: Constitutional Watchdogs</span>
    <h1 class="hero-title">Chapter 23: Constitutional Bodies &amp; MPPSC</h1>
    <p class="hero-desc">
      A forensic analysis of the independent constitutional watchdogs established by the framers to guarantee democratic probity. Covers the Comptroller and Auditor General (CAG Article 148), Election Commission (Article 324), Finance Commission (Article 280), Union and State Public Service Commissions, and the specific historical architecture of the Madhya Pradesh Public Service Commission (MPPSC Indore, Section 118(3), first Chairman D.V. Rege).
    </p>
  </section>

  <!-- STATION 23.1: CONSTITUTIONAL WATCHDOGS & MPPSC INDORE -->
  <article class="station-card" id="station-23-1">
    <div class="station-header">
      <h2 class="station-title">Station 23.1: Constitutional Watchdogs: CAG, ECI &amp; MPPSC Indore Architecture</h2>
      <span class="station-tag">Fact Range: F-23-001 to F-23-008</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Dr. B.R. Ambedkar identified the Supreme Court, ECI, CAG, and PSCs as the four vital bulwarks of democratic integrity, demanding total independence from ministerial interference and executive patronage.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          CAG (Art 148): 6 yrs / 65 yrs; removed like SC judge; post-retirement ban. MPPSC: Constituted 27 Oct 1956 under Sec 118(3) of SRA 1956; HQ Indore; first Chairman D.V. Rege (1956). Appointed by Governor; removed ONLY by President on SC inquiry (Art 317). FC (Art 280) tax devolution.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Guarantees transparent public financial auditing, free electoral democracy, impartial civil service selection, and fiscal federal equilibrium across the Union and the States.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          MPPSC members are APPOINTED by the Governor (Article 316), but can ONLY BE REMOVED by the President on a Supreme Court inquiry report (Article 317). The Governor CANNOT remove an MPPSC member. CAG is ineligible for any future government office.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Constitutional Watchdogs Independence &amp; MPPSC Indore Architecture</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Block 1: CAG -->
          <rect x="30" y="30" width="300" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="180" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">CAG of India (Article 148)</text>
          <line x1="45" y1="80" x2="315" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <text x="50" y="105" font-size="10" fill="#1e40af">- Tenure: 6 Years or 65 Years of Age</text>
          <text x="50" y="128" font-size="10" fill="#1e40af">- Removal: Same as Supreme Court Judge</text>
          <text x="50" y="151" font-size="10" fill="#1e40af">- Salary charged on Consolidated Fund</text>
          <rect x="45" y="170" width="270" height="50" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="190" font-size="10" font-weight="700" fill="#b91c1c">Absolute Disqualification</text>
          <text x="55" y="205" font-size="9" fill="#475569">Ineligible for future office in Union/States</text>
          <text x="50" y="245" font-size="9" fill="#1e3a8a">PAC Relationship: "Friend, Philosopher, Guide"</text>
          <text x="50" y="262" font-size="9" fill="#475569">First CAG: V. Narahari Rao (1948-1954)</text>

          <!-- Block 2: MPPSC Architecture -->
          <rect x="350" y="30" width="320" height="260" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="510" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">MPPSC Indore (Article 315)</text>
          <line x1="365" y1="80" x2="655" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="365" y="95" width="290" height="55" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="115" font-size="10" font-weight="700" fill="#15803d">Constituted: 27 October 1956</text>
          <text x="375" y="130" font-size="9" fill="#475569">Under Section 118(3) States Reorganisation Act</text>
          <text x="375" y="142" font-size="9" fill="#166534">Headquarters: Residency Area, Indore</text>
          <rect x="365" y="160" width="290" height="55" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="180" font-size="10" font-weight="700" fill="#15803d">First Chairman &amp; Exam</text>
          <text x="375" y="195" font-size="9" fill="#475569">First Chairman: D.V. Rege (1956-1957)</text>
          <text x="375" y="207" font-size="9" fill="#475569">First State Service Exam conducted in 1958</text>
          <rect x="365" y="225" width="290" height="50" fill="#dcfce7" stroke="#22c55e" rx="4"/>
          <text x="375" y="243" font-size="10" font-weight="700" fill="#166534">Removal Asymmetry (Art 317)</text>
          <text x="375" y="258" font-size="9" fill="#b91c1c">Governor Appoints -> PRESIDENT REMOVES (SC inquiry)</text>

          <!-- Block 3: Finance Commission & ECI -->
          <rect x="690" y="30" width="280" height="260" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">FC &amp; Law Officers</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="705" y="95" width="250" height="55" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="115" font-size="10" font-weight="700" fill="#b45309">Finance Commission (Art 280)</text>
          <text x="715" y="130" font-size="9" fill="#475569">1 Chair + 4 Members every 5 years</text>
          <text x="715" y="142" font-size="8" fill="#92400e">15th FC: 41% share to states</text>
          <rect x="705" y="160" width="250" height="55" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="180" font-size="10" font-weight="700" fill="#b45309">Advocate General (Art 165)</text>
          <text x="715" y="195" font-size="9" fill="#475569">First AG of MP: M. Adhikari (1956)</text>
          <text x="715" y="207" font-size="8" fill="#475569">Right to speak; NO right to vote (Art 177)</text>
          <rect x="705" y="225" width="250" height="50" fill="#fef3c7" stroke="#f59e0b" rx="4"/>
          <text x="715" y="245" font-size="10" font-weight="700" fill="#92400e">ECI Protection (Art 324)</text>
          <text x="715" y="258" font-size="9" fill="#b45309">CEC removed like Supreme Court judge</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> Constitutional watchdogs ensure institutional equilibrium. The CAG under Article 148 is the supreme auditor holding office for 6 years or until 65, removed only like an SC judge and barred from post-retirement office. The MPPSC was established on 27 October 1956 under Section 118(3) of the States Reorganisation Act with headquarters at Indore; D.V. Rege served as first Chairman. A critical constitutional asymmetry exists: MPPSC members are appointed by the Governor but can only be removed by the President upon an adverse Supreme Court inquiry under Article 317.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a square split into 4 quadrants: Top-Left: "CAG (Art 148 - 6y/65y, Removed like SC Judge, Post-Office Ban)". Top-Right: "MPPSC (Indore - Appointed by Gov, REMOVED ONLY BY PRESIDENT Art 317)". Bottom-Left: "Finance Comm (Art 280 - 1+4 every 5y)". Bottom-Right: "Advocate General (Art 165 - M. Adhikari first MP AG, No Vote Art 177)".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Under which provision was the Madhya Pradesh Public Service Commission established and where is its headquarters?</div>
        <div class="qa-a">Established on 27 October 1956 under Section 118(3) of the States Reorganisation Act 1956, with permanent headquarters located at Indore.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Explain the constitutional safeguards that protect the independence of the CAG under Article 148.</div>
        <div class="qa-a">1. Security of Tenure: Appointed for a fixed tenure of 6 years or up to 65 years of age; can be removed only by the President on the same grounds and manner as a Supreme Court judge. 2. Post-Retirement Ban: Completely barred from holding any further office under the Government of India or any state government. 3. Charged Expenditure: Salaries, administrative expenses, and pensions are charged upon the Consolidated Fund of India (non-votable). 4. Service Conditions: Terms of service cannot be altered to his disadvantage after appointment.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 24: NON-CONSTITUTIONAL & STATUTORY BODIES
# -----------------------------------------------------------------

ch24_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 24: Non-Constitutional & Statutory Bodies - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Integrity &amp; Regulatory Institutions</div>
  <nav class="nav-links">
    <a href="23-constitutional-bodies.html">Prev: Constitutional Bodies</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="01a-trading-company.html">Curriculum Home</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Statutory &amp; Extra-Constitutional Bodies</span>
    <h1 class="hero-title">Chapter 24: Statutory &amp; Regulatory Bodies</h1>
    <p class="hero-desc">
      A forensic examination of statutory regulators, human rights commissions, anti-corruption watchdogs, and policy think tanks. Covers NITI Aayog (bottom-up cooperative federalism), National Human Rights Commission (NHRC, 6-member selection panel), MP State Human Rights Commission (Bhopal 1995), Central Vigilance Commission (CVC), and the Lokpal &amp; MP Lokayukta (1981 Act, first Lokayukta Justice P.V. Dixit).
    </p>
  </section>

  <!-- STATION 24.1: STATUTORY WATCHDOGS & MP LOKAYUKTA -->
  <article class="station-card" id="station-24-1">
    <div class="station-header">
      <h2 class="station-title">Station 24.1: Statutory Regulators: NITI Aayog, NHRC, CVC, Lokpal &amp; MP Lokayukta</h2>
      <span class="station-tag">Fact Range: F-24-001 to F-24-006</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Modern governance required specialized ombudsmen to investigate corruption, safeguard human rights, and drive bottom-up economic strategies outside rigid ministerial controls.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          NITI Aayog created 1 Jan 2015 by cabinet resolution. NHRC created under 1993 Act; 6-member selection panel. CVC (2003 Act) 3-member panel. Lokpal Act 2013 central ombudsman. Madhya Pradesh enacted MP Lokayukta Act 1981 (first Lokayukta Justice P.V. Dixit). MP SHRC established 1995 at Paryavas Bhavan, Bhopal.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Establishes dedicated citizen grievance redressal, enforces administrative vigilance, and fosters competitive cooperative federalism across the Indian Republic.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          NITI Aayog is NEITHER constitutional NOR statutory (created by executive resolution). NHRC selection committee includes Deputy Chairman of Rajya Sabha (NOT Chairman of RS). MP enacted its Lokayukta Act in 1981, decades before the central Lokpal Act 2013.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Statutory Bodies Selection Panels &amp; MP Lokayukta Milestone</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
          <!-- Block 1: NITI Aayog -->
          <rect x="30" y="30" width="300" height="240" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="180" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">NITI Aayog (1 Jan 2015)</text>
          <line x1="45" y1="80" x2="315" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <text x="50" y="105" font-size="10" fill="#1e40af">- Legal Status: Executive Cabinet Resolution</text>
          <text x="50" y="125" font-size="10" fill="#1e40af">- Chairperson: Prime Minister</text>
          <text x="50" y="145" font-size="10" fill="#1e40af">- Governing Council: All CMs &amp; Lt Governors</text>
          <text x="50" y="165" font-size="10" fill="#1e40af">- Bottom-Up Cooperative Federalism</text>
          <rect x="45" y="185" width="270" height="65" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="205" font-size="10" font-weight="700" fill="#1e3a8a">Key Contrast with Planning Comm</text>
          <text x="55" y="222" font-size="9" fill="#475569">NO fund-allocating authority; think tank</text>
          <text x="55" y="238" font-size="9" fill="#1e40af">Equal voice for States in Governing Council</text>

          <!-- Block 2: NHRC & CVC Committees -->
          <rect x="350" y="30" width="320" height="240" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="510" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">Statutory Selection Panels</text>
          <line x1="365" y1="80" x2="655" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="365" y="95" width="290" height="75" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="115" font-size="10" font-weight="700" fill="#15803d">NHRC 6-Member Panel (1993 Act)</text>
          <text x="375" y="130" font-size="9" fill="#475569">1. PM (Chair) | 2. Speaker LS</text>
          <text x="375" y="145" font-size="9" fill="#475569">3. Deputy Chair RS | 4. Home Minister</text>
          <text x="375" y="158" font-size="9" fill="#15803d">5 &amp; 6. Leaders of Opposition (LS &amp; RS)</text>
          <rect x="365" y="180" width="290" height="70" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="200" font-size="10" font-weight="700" fill="#15803d">CVC 3-Member Panel (2003 Act)</text>
          <text x="375" y="215" font-size="9" fill="#475569">1. PM (Chair) | 2. Home Minister</text>
          <text x="375" y="230" font-size="9" fill="#15803d">3. Leader of Opposition in Lok Sabha</text>

          <!-- Block 3: MP Lokayukta & SHRC -->
          <rect x="690" y="30" width="280" height="240" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">MP State Regulators</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="705" y="95" width="250" height="65" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="115" font-size="10" font-weight="700" fill="#b45309">MP Lokayukta Act (1981)</text>
          <text x="715" y="130" font-size="9" fill="#475569">Pioneer anti-corruption body in MP</text>
          <text x="715" y="145" font-size="9" fill="#92400e">First Lokayukta: Justice P.V. Dixit</text>
          <rect x="705" y="170" width="250" height="75" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="190" font-size="10" font-weight="700" fill="#b45309">MP SHRC (Sept 1995)</text>
          <text x="715" y="205" font-size="9" fill="#475569">Constituted under Sec 21 of 1993 Act</text>
          <text x="715" y="220" font-size="9" fill="#92400e">HQ: Paryavas Bhavan, Bhopal</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> Non-constitutional and statutory bodies perform critical regulatory functions. NITI Aayog was formed on 1 January 2015 by cabinet resolution to replace the top-down Planning Commission with cooperative federalism. The NHRC is selected by a 6-member committee comprising the Prime Minister, Speaker of Lok Sabha, Deputy Chairman of Rajya Sabha, Union Home Minister, and Leaders of Opposition in both Houses. The CVC is recommended by a 3-member panel. Madhya Pradesh was an early pioneer, enacting the MP Lokayukta Act in 1981 headed by first Lokayukta Justice P.V. Dixit, and establishing the MP State Human Rights Commission in 1995 at Bhopal.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a 3-column table: Headers: "Body", "Legal Basis", "Appointment Committee". Row 1: "NITI Aayog" / "Cabinet Res 2015" / "PM-led Governing Council". Row 2: "NHRC" / "1993 Statute" / "6-Member Panel (PM, Spk, DepCh, HM, 2 LoPs)". Row 3: "MP Lokayukta" / "1981 MP Act" / "First: Justice P.V. Dixit".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Who was the first Lokayukta of Madhya Pradesh?</div>
        <div class="qa-a">Justice P.V. Dixit, appointed following the enactment of the Madhya Pradesh Lokayukta Evam Up-Lokayukta Adhiniyam, 1981.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the composition of the selection committee for the National Human Rights Commission (NHRC).</div>
        <div class="qa-a">Under Section 4 of the Protection of Human Rights Act 1993, the Chairperson and members are appointed by the President upon the recommendation of a 6-member committee: 1. Prime Minister (Chairperson); 2. Speaker of the Lok Sabha; 3. Deputy Chairman of the Rajya Sabha; 4. Leader of the Opposition in the Lok Sabha; 5. Leader of the Opposition in the Rajya Sabha; 6. Union Minister of Home Affairs.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# Write to subjects/polity/02-production/
with open('subjects/polity/02-production/23-constitutional-bodies.html', 'w', encoding='utf-8') as f:
    f.write(ch23_html)
with open('subjects/polity/02-production/24-non-constitutional-bodies.html', 'w', encoding='utf-8') as f:
    f.write(ch24_html)

# Write to polity/book/
with open('polity/book/23-constitutional-bodies.html', 'w', encoding='utf-8') as f:
    f.write(ch23_html)
with open('polity/book/24-non-constitutional-bodies.html', 'w', encoding='utf-8') as f:
    f.write(ch24_html)

print("Phase 9 Production HTML files generated successfully!")

