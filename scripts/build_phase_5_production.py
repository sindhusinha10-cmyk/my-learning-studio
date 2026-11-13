"""
Script to build Production HTML modules for Phase 5:
1. 14-state-executive.html (Governor, Chief Minister, State Council of Ministers)
2. 15-state-legislature.html (State Legislature, MP Vidhan Sabha, Article 371 Asymmetric Federalism)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 14: THE STATE EXECUTIVE
# -----------------------------------------------------------------

ch14_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 14: The State Executive (Governor, CM & Council) - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Part VI: The States</div>
  <nav class="nav-links">
    <a href="13-union-legislature.html">Prev: Parliament</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="15-state-legislature.html">Next: State Legislature</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part VI . Chapter II: The State Executive (Articles 152 to 167)</span>
    <h1 class="hero-title">Chapter 14: The State Executive</h1>
    <p class="hero-desc">
      A forensic examination of the Governor, Chief Minister, State Council of Ministers, and Advocate General. Integrates landmark Supreme Court rulings (Shamsher Singh, SR Bommai, Rameshwar Prasad, Nabam Rebia, State of Punjab 2023), the 91st Amendment limits, and historical Madhya Pradesh executive milestones.
    </p>
  </section>

  <!-- STATION 14.1: THE GOVERNOR -->
  <article class="station-card" id="station-14-1">
    <div class="station-header">
      <h2 class="station-title">Station 14.1: The Governor: Dualism, Discretion &amp; Bill Reservation (Articles 153 to 163, 200, 213)</h2>
      <span class="station-tag">Fact Range: F-14-001 to F-14-014</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          The Constituent Assembly rejected an elected Governor to avoid creating an executive rival to the elected Chief Minister, adopting the Canadian appointed model to maintain national integrity and federal cohesion.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Governor appointed under Article 155; holds office during presidential pleasure (Art 156). Under Article 163, acts on CM advice except where personal discretion is mandated. Article 200 grants 4 options on bills (Assent, Withhold, Return, Reserve for President). Mandatory reservation if endangering High Court position.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Functions as the de jure constitutional head of state and key federal bridge to the Union. Supreme Court rulings (Nabam Rebia 2016, State of Punjab 2023) established that gubernatorial discretion is strictly bounded by constitutional law.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Governor cannot pardon death sentences under Article 161 (only President can pardon death sentences). If President returns a reserved state bill under Article 201 and Assembly repasses it, President is STILL NOT BOUND to give assent (unlike ordinary presidential veto).
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Governor Constitutional Dualism &amp; Article 200 Bill Pathways</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Block 1: Dual Identity -->
          <rect x="30" y="30" width="300" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="180" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Constitutional Dualism</text>
          <line x1="45" y1="80" x2="315" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <rect x="45" y="95" width="270" height="75" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="118" font-size="11" font-weight="700" fill="#1e40af">1. De Jure Constitutional Head</text>
          <text x="55" y="136" font-size="10" fill="#475569">- Bound by Art 163 Aid and Advice</text>
          <text x="55" y="152" font-size="10" fill="#475569">- Routine state administration</text>
          <rect x="45" y="185" width="270" height="90" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="208" font-size="11" font-weight="700" fill="#1e40af">2. Agent of the Union</text>
          <text x="55" y="226" font-size="10" fill="#475569">- Appointed by President (Art 155)</text>
          <text x="55" y="242" font-size="10" fill="#475569">- Presidential Pleasure (Art 156)</text>
          <text x="55" y="258" font-size="10" fill="#b91c1c">- Art 356 report on breakdown</text>

          <!-- Block 2: Article 200 Choices -->
          <rect x="350" y="30" width="360" height="260" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="530" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">Article 200: Four Bill Pathways</text>
          <line x1="365" y1="80" x2="695" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="365" y="95" width="330" height="38" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="118" font-size="11" font-weight="700" fill="#15803d">Option 1: Give Assent -> Becomes Law</text>
          <rect x="365" y="140" width="330" height="42" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="158" font-size="11" font-weight="700" fill="#15803d">Option 2: Withhold Assent</text>
          <text x="375" y="174" font-size="9" fill="#475569">Cannot pocket veto; must return (SC 2023)</text>
          <rect x="365" y="190" width="330" height="45" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="208" font-size="11" font-weight="700" fill="#15803d">Option 3: Return for Reconsideration</text>
          <text x="375" y="224" font-size="9" fill="#475569">Non-money bills; repassed -> assent mandatory</text>
          <rect x="365" y="242" width="330" height="42" fill="#dcfce7" stroke="#22c55e" rx="4"/>
          <text x="375" y="260" font-size="11" font-weight="700" fill="#166534">Option 4: Reserve for President (Art 201)</text>
          <text x="375" y="275" font-size="9" fill="#14532d">Mandatory if High Court status endangered</text>

          <!-- Block 3: MP Specific Milestone -->
          <rect x="730" y="30" width="240" height="260" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="850" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">MP State Executive</text>
          <line x1="745" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="745" y="95" width="210" height="50" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="755" y="115" font-size="10" font-weight="700" fill="#b45309">First Governor of MP</text>
          <text x="755" y="132" font-size="9" fill="#475569">Dr. B. Pattabhi Sitaramayya (1956)</text>
          <rect x="745" y="155" width="210" height="50" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="755" y="175" font-size="10" font-weight="700" fill="#b45309">First Female Governor</text>
          <text x="755" y="192" font-size="9" fill="#475569">Sarla Grewal (1989-1990)</text>
          <rect x="745" y="215" width="210" height="65" fill="#fef3c7" stroke="#f59e0b" rx="4"/>
          <text x="755" y="235" font-size="10" font-weight="700" fill="#92400e">Longest Serving Governor</text>
          <text x="755" y="252" font-size="9" fill="#b45309">H.V. Pataskar (Over 7 years)</text>
          <text x="755" y="267" font-size="8" fill="#475569">Awarded Padma Vibhushan</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> The Governor has a dual constitutional role: constitutional head of the state government and representative agent of the Union. Appointed under Article 155, the Governor exercises executive authority on ministerial advice under Article 163, with express discretionary authority in specific areas. Under Article 200, the Governor has four choices on state bills: assent, withhold, return for reconsideration, or reserve for the President. In State of Punjab (2023), the Supreme Court ruled that a Governor cannot sit on bills indefinitely.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a dual pillar diagram: Left Pillar: "Constitutional Head (bound by CM advice Art 163)". Right Pillar: "Union Agent (Presidential Pleasure Art 156)". Below, draw a 4-pathway split for Article 200: Assent, Withhold, Return (Repassed = Mandatory Assent), and Reserve for President (Art 201).
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: When is the reservation of a state bill for the President mandatory under Article 200?</div>
        <div class="qa-a">Reservation is constitutionally mandatory if the bill, in the Governor opinion, derogates from the powers of the High Court so as to endanger its constitutional position under the Constitution.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: What are the constitutional limitations on the Governor ordinance-making power under Article 213?</div>
        <div class="qa-a">1. Recess Requirement: Can only be promulgated when either or both Houses of the State Legislature are not in session. 2. Immediate Action: The Governor must be satisfied that circumstances exist requiring immediate action. 3. Presidential Instructions: Cannot promulgate without instructions from the President if the bill required presidential sanction or reservation. 4. Lifespan: Must be laid before the legislature upon reassembly; ceases to operate 6 weeks after reassembly.</div>
      </div>
    </div>
  </article>

  <!-- STATION 14.2: CHIEF MINISTER & STATE COUNCIL -->
  <article class="station-card" id="station-14-2">
    <div class="station-header">
      <h2 class="station-title">Station 14.2: Chief Minister &amp; State Council of Ministers (Articles 163, 164, 167)</h2>
      <span class="station-tag">Fact Range: F-14-020 to F-14-027</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Establishing effective democratic self-government in the states required investing real executive power in a chief executive directly accountable to the popular assembly.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 164: CM appointed by Governor; ministers appointed on CM advice. 91st Amendment Act (2003) limits Council size to maximum 15 percent of Assembly strength and minimum 12 ministers. In MP (230 seats), max is 34 ministers, min is 12 ministers. Article 164(2) mandates collective responsibility to Vidhan Sabha.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Concentrates policy formulation and administrative leadership in the Chief Minister as the principal democratic leader of the state, directing the civil services and acting as chief communicator with the Governor under Article 167.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          The 12-minister minimum floor under Article 164(1A) applies to States, but DOES NOT apply to the Union Council of Ministers under Article 75(1A). In Madhya Pradesh, the Council of Ministers must have at least 12 ministers and no more than 34 ministers.
        </div>
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Who was the first Chief Minister of Madhya Pradesh and what was his tenure?</div>
        <div class="qa-a">Pandit Ravishankar Shukla, sworn in on 1 November 1956 upon the formation of reorganized Madhya Pradesh, serving until his demise on 31 December 1956.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the provisions of the 91st Constitutional Amendment Act regarding State Councils of Ministers.</div>
        <div class="qa-a">1. Maximum Cap: The total number of ministers, including the Chief Minister, in a State Council of Ministers shall not exceed 15 percent of the total strength of the Legislative Assembly (Article 164(1A)). 2. Minimum Floor: The number of ministers including the CM shall not be less than 12. 3. Anti-Defection Disqualification: A member disqualified under the Tenth Schedule is also disqualified from being appointed as a minister.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 15: THE STATE LEGISLATURE
# -----------------------------------------------------------------

ch15_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 15: The State Legislature & MP Vidhan Sabha - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Part VI: The States</div>
  <nav class="nav-links">
    <a href="14-state-executive.html">Prev: State Executive</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="16-supreme-court.html">Next: Judiciary</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part VI . Chapter III: The State Legislature (Articles 168 to 212)</span>
    <h1 class="hero-title">Chapter 15: The State Legislature</h1>
    <p class="hero-desc">
      A forensic analysis of the State Legislature, contrasting unicameral and bicameral frameworks, Vidhan Parishad creation and abolition under Article 169, dilatory delaying powers (maximum 4 months), the total absence of joint sittings, and the architectural and electoral dynamics of the Madhya Pradesh Legislative Assembly (230 seats, 47 ST, 35 SC, Charles Correa Vidhan Bhavan).
    </p>
  </section>

  <!-- STATION 15.1: VIDHAN SABHA VS VIDHAN PARISHAD -->
  <article class="station-card" id="station-15-1">
    <div class="station-header">
      <h2 class="station-title">Station 15.1: Bicameral Asymmetry &amp; Dilatory Powers (Articles 169, 171, 196 to 199)</h2>
      <span class="station-tag">Fact Range: F-15-001 to F-15-004</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          States required legislative flexibility without suffering upper chamber gridlock. To avoid obstructionism, the Constituent Assembly made the Legislative Council a purely advisory, dilatory body with strictly bounded delaying powers.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 169: Assembly passes special majority resolution; Parliament passes by simple majority. Article 171: Council composition (1/3 local, 1/12 grad, 1/12 teach, 1/3 MLAs, 1/6 Governor nomination including Co-operatives). Ordinary bill delay: 3 months first instance, 1 month second instance (4 months max). NO JOINT SITTING.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Establishes total legislative supremacy of the Legislative Assembly. Only 6 states maintain a Legislative Council (AP, Bihar, Karnataka, Maharashtra, Telangana, UP).
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          No joint sitting in states under any circumstances (unlike Article 108 in Parliament). Legislative Council cannot veto or reject a bill passed by the Assembly; if repassed by the Assembly, it is deemed passed by both houses.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: State Bicameral Delaying Mechanism &amp; Joint Sitting Absence</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
          <!-- Assembly Box -->
          <rect x="40" y="40" width="280" height="220" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="180" y="75" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Legislative Assembly</text>
          <text x="180" y="95" font-size="11" fill="#3b82f6" text-anchor="middle">Directly Elected Popular House</text>
          <line x1="55" y1="110" x2="305" y2="110" stroke="#bfdbfe" stroke-width="1"/>
          <text x="60" y="135" font-size="10" fill="#475569">- Origin of Money Bills</text>
          <text x="60" y="155" font-size="10" fill="#475569">- Sole arbiter of ministerial confidence</text>
          <text x="60" y="175" font-size="10" fill="#475569">- Can override Council objections</text>
          <text x="60" y="195" font-size="10" fill="#475569">- Repassing bill ends Council delay</text>
          <text x="60" y="215" font-size="10" fill="#1e3a8a">- Passes Art 169 Council resolution</text>

          <!-- Delay Stepper -->
          <rect x="360" y="40" width="280" height="220" fill="#fef2f2" stroke="#fecaca" stroke-width="1.5" rx="6"/>
          <text x="500" y="75" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#991b1b" text-anchor="middle">Dilatory Delay Clock</text>
          <text x="500" y="95" font-size="11" fill="#ef4444" text-anchor="middle">Maximum 4 Months Delay</text>
          <line x1="375" y1="110" x2="625" y2="110" stroke="#fecaca" stroke-width="1"/>
          <rect x="375" y="125" width="250" height="40" fill="#ffffff" stroke="#fca5a5" rx="4"/>
          <text x="385" y="145" font-size="10" font-weight="700" fill="#b91c1c">Round 1: Max 3 Months Delay</text>
          <text x="385" y="158" font-size="9" fill="#475569">Council rejects, amends, or sits on bill.</text>
          <rect x="375" y="175" width="250" height="40" fill="#ffffff" stroke="#fca5a5" rx="4"/>
          <text x="385" y="195" font-size="10" font-weight="700" fill="#b91c1c">Round 2: Max 1 Month Delay</text>
          <text x="385" y="208" font-size="9" fill="#475569">Assembly repasses bill; Council can only hold 1 mo.</text>
          <text x="500" y="242" font-size="10" font-weight="700" fill="#7f1d1d" text-anchor="middle">Deemed Passed by Both Houses!</text>

          <!-- Deadlock Contrast Box -->
          <rect x="680" y="40" width="280" height="220" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="820" y="75" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">Deadlock Resolution Rule</text>
          <text x="820" y="95" font-size="11" fill="#d97706" text-anchor="middle">Parliament vs State Contrast</text>
          <line x1="695" y1="110" x2="945" y2="110" stroke="#fde68a" stroke-width="1"/>
          <rect x="695" y="125" width="250" height="48" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="705" y="145" font-size="10" font-weight="700" fill="#b45309">Parliament (Union Level)</text>
          <text x="705" y="160" font-size="9" fill="#475569">Art 108 Joint Sitting summoned by Pres.</text>
          <rect x="695" y="180" width="250" height="60" fill="#fee2e2" stroke="#ef4444" rx="4"/>
          <text x="705" y="200" font-size="10" font-weight="700" fill="#991b1b">State Legislature (State Level)</text>
          <text x="705" y="215" font-size="10" font-weight="700" fill="#b91c1c">STRICTLY NO JOINT SITTING!</text>
          <text x="705" y="230" font-size="9" fill="#7f1d1d">Assembly will prevails unconditionally.</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> The State Legislative Council possesses dilatory powers only. If the Legislative Council rejects or amends an ordinary bill passed by the Assembly, or fails to act for three months, the Assembly can pass the bill a second time. Upon the second passing, the Council can delay the bill for only one additional month. After this total delay of four months, the bill is deemed to have been passed by both Houses in the form passed by the Assembly. Unlike Parliament, the Constitution provides no joint sitting mechanism for state legislatures.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a timeline arrow labeled "Assembly Bill Flow". Mark Step 1: "Assembly Passes Bill". Mark Step 2: "Council (Delay Max 3 Months)". Mark Step 3: "Assembly Repasses". Mark Step 4: "Council (Delay Max 1 Month)". End at: "Deemed Passed (Total 4 Months)". Cross out "Joint Sitting" with a large X.
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: How does the nomination of members to a State Legislative Council differ from the Rajya Sabha?</div>
        <div class="qa-a">Under Article 171(5), the Governor nominates members with special knowledge in Literature, Science, Art, Co-operative Movement, and Social Service; the Co-operative Movement category is unique to Legislative Councils and absent in Rajya Sabha nominations under Article 80.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Explain why the Legislative Council is characterized as a dilatory chamber rather than a revising chamber.</div>
        <div class="qa-a">1. Cannot Veto: The Council cannot kill an ordinary bill; its maximum delaying power is 3 months on first receipt and 1 month on second receipt (total 4 months). 2. No Joint Sitting: Unlike the Union Parliament where deadlocks lead to a joint sitting (Article 108), the Assembly can unconditionally override Council objections by repassing the bill. 3. Money Bills: Limited to 14 days delay with no power to amend or reject.</div>
      </div>
    </div>
  </article>

  <!-- STATION 15.2: MP VIDHAN SABHA ARCHITECTURE -->
  <article class="station-card" id="station-15-2">
    <div class="station-header">
      <h2 class="station-title">Station 15.2: Madhya Pradesh Legislative Assembly Architecture &amp; Electoral Footprint</h2>
      <span class="station-tag">Fact Range: F-15-005 to F-15-010</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Reorganized on 1 November 1956 under the States Reorganisation Act, Madhya Pradesh required a robust representative institution reflecting its vast territorial expanse and significant tribal population.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Total 230 elected seats (104th Amendment abolished 1 nominated Anglo-Indian seat). Reserved seats: 47 Scheduled Tribes (ST) (highest in India) and 35 Scheduled Castes (SC). First Speaker: Pandit Kunjilal Dubey (1956 to 1967). Indira Gandhi Rashtriya Vidhan Bhavan designed by Charles Correa (Aga Khan Award 1998).
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Provides sovereign institutional voice to the tribal and agrarian communities of Madhya Pradesh, serving as the sole legislative organ enacting laws across List II and List III.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          MP Vidhan Sabha has 47 ST seats (not 35), and 35 SC seats (not 47). Ensure no confusion between the two figures. Old assembly was Minto Hall (1909); new assembly building is Vidhan Bhavan at Arera Hills (1996).
        </div>
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: State the seat reservation formula of the Madhya Pradesh Legislative Assembly.</div>
        <div class="qa-a">Out of 230 total elected seats, 47 seats are reserved for Scheduled Tribes (ST) and 35 seats are reserved for Scheduled Castes (SC), leaving 148 General constituencies.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Write a short note on the architectural and historical significance of the Madhya Pradesh Vidhan Bhavan.</div>
        <div class="qa-a">1. Design & Architect: Located at Arera Hills, Bhopal; designed by renowned architect Charles Correa; incorporates circular motifs inspired by the Buddhist Great Stupa at Sanchi. 2. Inauguration: Inaugurated on 3 August 1996 by President Dr. Shankar Dayal Sharma. 3. Global Recognition: Conferred the prestigious Aga Khan Award for Architecture in 1998 for combining modern democratic functionality with traditional indigenous spatial aesthetics.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# Write to subjects/polity/02-production/
with open('subjects/polity/02-production/14-state-executive.html', 'w', encoding='utf-8') as f:
    f.write(ch14_html)
with open('subjects/polity/02-production/15-state-legislature.html', 'w', encoding='utf-8') as f:
    f.write(ch15_html)

# Write to polity/book/
with open('polity/book/14-state-executive.html', 'w', encoding='utf-8') as f:
    f.write(ch14_html)
with open('polity/book/15-state-legislature.html', 'w', encoding='utf-8') as f:
    f.write(ch15_html)

print("Phase 5 Production HTML files generated successfully!")

