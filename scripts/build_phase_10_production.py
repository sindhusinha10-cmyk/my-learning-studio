"""
Script to build Production HTML modules for Phase 10:
1. 26-elections-reforms.html (Elections, RPA 1950 vs 1951, Lily Thomas 2013, MP Public Services Act 2010)
2. 28-exam-laboratories.html (MPPSC Examination Laboratory: 3, 5, 11 Markers, Trend Analysis, Scoring Blueprints)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 26: ELECTIONS, REFORMS & GOOD GOVERNANCE
# -----------------------------------------------------------------

ch26_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 26: Elections, Reforms & Good Governance - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Elections &amp; Good Governance</div>
  <nav class="nav-links">
    <a href="24-non-constitutional-bodies.html">Prev: Statutory Bodies</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="28-exam-laboratories.html">Next: Exam Labs</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part XV: Articles 324 to 329</span>
    <h1 class="hero-title">Chapter 26: Elections, Reforms &amp; Good Governance</h1>
    <p class="hero-desc">
      A forensic examination of the Indian electoral system, Representation of the People Acts (1950 vs 1951), universal adult suffrage (61st Amendment 1988), the Lily Thomas (2013) legislator disqualification benchmark, and the pioneering Madhya Pradesh Public Services Guarantee Act 2010 (United Nations Public Service Award 2012).
    </p>
  </section>

  <!-- STATION 26.1: ELECTIONS & REFORMS -->
  <article class="station-card" id="station-26-1">
    <div class="station-header">
      <h2 class="station-title">Station 26.1: Electoral Architecture: RPA 1950 vs 1951 &amp; Lily Thomas Benchmark</h2>
      <span class="station-tag">Fact Range: F-26-001 to F-26-005</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Ensuring republican integrity required preventing convicted criminal figures from abusing parliamentary protections and guaranteeing transparent election procedures across a massive federal electorate.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 326 universal suffrage (61st Amendment lowered voting age to 18). RPA 1950 governs electoral rolls and seat allocations; RPA 1951 governs conduct and disqualifications. Lily Thomas (2013) invalidated Section 8(4), enforcing instant disqualification upon conviction.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Protects democratic legitimacy by barring convicted criminals from legislatures and providing an unassailable framework for election disputes through High Court election petitions.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Election petitions under Article 329 and RPA 1951 are heard by the HIGH COURT, not the Supreme Court or Election Commission. Voting age was lowered from 21 to 18 by the 61st Amendment (1988).
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Electoral Framework &amp; Judicial Reforms Matrix</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
          <!-- Block 1: RPA 1950 vs 1951 -->
          <rect x="30" y="30" width="310" height="240" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="185" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">RPA 1950 vs RPA 1951</text>
          <line x1="45" y1="80" x2="325" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <rect x="45" y="95" width="280" height="60" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="115" font-size="10" font-weight="700" fill="#1e40af">RPA 1950 (Pre-Election Setup)</text>
          <text x="55" y="130" font-size="9" fill="#475569">- Seat allocation in LS and Assemblies</text>
          <text x="55" y="145" font-size="9" fill="#475569">- Delimitation &amp; Electoral Rolls preparation</text>
          <rect x="45" y="165" width="280" height="65" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="185" font-size="10" font-weight="700" fill="#1e40af">RPA 1951 (Operational Conduct)</text>
          <text x="55" y="200" font-size="9" fill="#475569">- Nomination, polling and counting</text>
          <text x="55" y="213" font-size="9" fill="#475569">- Corrupt practices &amp; election petitions</text>
          <text x="55" y="226" font-size="9" fill="#b91c1c">- Disqualifications of legislators (Sec 8)</text>

          <!-- Block 2: Lily Thomas & Key Rulings -->
          <rect x="360" y="30" width="310" height="240" fill="#fef2f2" stroke="#fecaca" stroke-width="1.5" rx="6"/>
          <text x="515" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#991b1b" text-anchor="middle">Judicial Electoral Reforms</text>
          <line x1="375" y1="80" x2="655" y2="80" stroke="#fecaca" stroke-width="1"/>
          <rect x="375" y="95" width="280" height="65" fill="#ffffff" stroke="#fca5a5" rx="4"/>
          <text x="385" y="115" font-size="10" font-weight="700" fill="#b91c1c">Lily Thomas Case (2013)</text>
          <text x="385" y="130" font-size="9" fill="#475569">Section 8(4) struck down as unconstitutional.</text>
          <text x="385" y="143" font-size="9" fill="#7f1d1d">Instant disqualification for sitting MPs/MLAs</text>
          <text x="385" y="155" font-size="8" fill="#475569">convicted for 2 or more years imprisonment.</text>
          <rect x="375" y="170" width="280" height="60" fill="#ffffff" stroke="#fca5a5" rx="4"/>
          <text x="385" y="190" font-size="10" font-weight="700" fill="#b91c1c">PUCL (2013) &amp; ADR (2002)</text>
          <text x="385" y="205" font-size="9" fill="#475569">- PUCL: NOTA option introduced</text>
          <text x="385" y="218" font-size="9" fill="#475569">- ADR: Mandatory asset &amp; criminal disclosure</text>

          <!-- Block 3: MP Public Services Act 2010 -->
          <rect x="690" y="30" width="280" height="240" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">MP Good Governance (2010)</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="705" y="95" width="250" height="65" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="715" y="115" font-size="10" font-weight="700" fill="#15803d">First in India (18 Aug 2010)</text>
          <text x="715" y="130" font-size="9" fill="#475569">MP Lok Sewa Guarantee Adhiniyam</text>
          <text x="715" y="143" font-size="9" fill="#166534">Won UN Public Service Award 2012</text>
          <rect x="705" y="170" width="250" height="65" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="715" y="190" font-size="10" font-weight="700" fill="#15803d">Direct Salary Penalty</text>
          <text x="715" y="205" font-size="9" fill="#475569">Rs 250 to Rs 5,000 deducted from</text>
          <text x="715" y="218" font-size="9" fill="#475569">defaulting officer salary, paid to citizen.</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> Electoral democracy is grounded in universal adult suffrage under Article 326, with the voting age lowered to 18 by the 61st Amendment (1988). The Representation of the People Act 1950 governs voter registration, electoral rolls, and seat allocation, while the 1951 Act governs the actual conduct of elections, qualifications, and corrupt practices. In Lily Thomas (2013), the Supreme Court struck down Section 8(4) of RPA 1951, enforcing instant disqualification on convicted legislators sentenced to two or more years. In good governance, Madhya Pradesh enacted the historic MP Public Services Guarantee Act 2010, winning the UN Public Service Award in 2012.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a dual-branch diagram: Branch 1: "RPA 1950 (Electoral Rolls &amp; Seats)" vs "RPA 1951 (Conduct &amp; Disqualification)". Below, draw a gavel labeled "Lily Thomas 2013: Sec 8(4) Struck Down (Instant Disqualification)". Branch 2: "MP Public Services Act 2010: First in India (UN Award 2012)".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Under which constitutional amendment was the voting age reduced to 18 years in India?</div>
        <div class="qa-a">The 61st Constitutional Amendment Act 1988 amended Article 326, reducing the voting age from 21 to 18 years, effective from 28 March 1989.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the significance of the Lily Thomas (2013) judgment in curbing criminalization of politics.</div>
        <div class="qa-a">1. Constitutional Invalidation: Struck down Section 8(4) of RPA 1951 which allowed convicted sitting legislators a 3-month window to appeal without facing disqualification. 2. Immediate Disqualification: Held that convicted sitting MPs, MLAs, and MLCs sentenced to not less than 2 years imprisonment stand immediately disqualified from legislative membership upon conviction. 3. Equality Principle: Eliminated the discriminatory protection enjoyed by sitting lawmakers compared to ordinary aspiring candidates.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 28: MPPSC EXAM LABORATORY
# -----------------------------------------------------------------

ch28_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 28: MPPSC Examination Laboratory - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Examination Science</div>
  <nav class="nav-links">
    <a href="26-elections-reforms.html">Prev: Elections</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="01a-trading-company.html">Curriculum Home</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">MPPSC Mains Paper II Part A: 150 Marks Engine</span>
    <h1 class="hero-title">Chapter 28: MPPSC Examination Laboratory</h1>
    <p class="hero-desc">
      A forensic master laboratory for scoring in MPPSC State Service Examinations. Formulates the Zero-Loss formula for 3-Markers (15 to 20 words, 3 points), structured 5-Markers (50 to 60 words), and multi-pillar architectural 11-Markers (200 words). Complete model answers anchored in constitutional articles, landmark Supreme Court jurisprudence, and Madhya Pradesh state specifics.
    </p>
  </section>

  <!-- STATION 28.1: ANSWER WRITING ARCHITECTURE -->
  <article class="station-card" id="station-28-1">
    <div class="station-header">
      <h2 class="station-title">Station 28.1: The Three-Tier Scoring Matrix: 3, 5 &amp; 11 Marker Architectures</h2>
      <span class="station-tag">Fact Range: F-28-001 to F-28-004</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Vague generalized writing without constitutional anchors causes massive mark loss in MPPSC Mains. High scoring requires disciplined structural adherence to word counts, article citations, and judicial case laws.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          3-Markers: Direct 3-point factual definition in 15-20 words (Article + Rule + Landmark/MP). 5-Markers: 50-60 words in 4-5 numbered points with headings. 11-Markers: 200 words with Intro, Statutory Analysis, Case Law/MP Context, and Assertive Conclusion.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Maximizes scoring efficiency across Paper II Part A (150 Marks), converting complex constitutional law concepts into precise, copy-ready evaluator answers.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Never write conversational fluff in 3-markers; state the facts directly. Never submit an 11-marker without citing at least one landmark Supreme Court case and one state connection where applicable.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: MPPSC Mains Answer Scoring Architecture &amp; Blueprint Matrix</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
          <!-- Column 1: 3-Markers -->
          <rect x="30" y="30" width="300" height="240" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="180" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">3-Marker Blueprint (15-20 Words)</text>
          <line x1="45" y1="80" x2="315" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <rect x="45" y="95" width="270" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="115" font-size="10" font-weight="700" fill="#1e40af">Point 1: Article / Statute</text>
          <text x="55" y="128" font-size="9" fill="#475569">Cite exact article (e.g. Art 324, Art 169)</text>
          <rect x="45" y="145" width="270" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="165" font-size="10" font-weight="700" fill="#1e40af">Point 2: Core Mechanism / Formula</text>
          <text x="55" y="178" font-size="9" fill="#475569">Quorum, majority, formula, or definition</text>
          <rect x="45" y="195" width="270" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="215" font-size="10" font-weight="700" fill="#1e40af">Point 3: Key Fact / MP Milestone</text>
          <text x="55" y="228" font-size="9" fill="#475569">First holder, year, or landmark case</text>
          <text x="180" y="258" font-size="10" font-weight="700" fill="#1e3a8a" text-anchor="middle">Target Score: 3 / 3 Marks</text>

          <!-- Column 2: 5-Markers -->
          <rect x="350" y="30" width="310" height="240" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="505" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">5-Marker Blueprint (50-60 Words)</text>
          <line x1="365" y1="80" x2="645" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="365" y="95" width="280" height="35" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="115" font-size="10" font-weight="700" fill="#15803d">1. Constitutional Anchor (Article &amp; Part)</text>
          <rect x="365" y="135" width="280" height="35" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="155" font-size="10" font-weight="700" fill="#15803d">2 &amp; 3. Core Mechanics &amp; Conditions</text>
          <rect x="365" y="175" width="280" height="35" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="375" y="195" font-size="10" font-weight="700" fill="#15803d">4. Comparative Difference / Exception</text>
          <rect x="365" y="215" width="280" height="42" fill="#dcfce7" stroke="#22c55e" rx="4"/>
          <text x="375" y="235" font-size="10" font-weight="700" fill="#166534">5. Case Law or MP State Context</text>
          <text x="375" y="248" font-size="9" fill="#14532d">Target Score: 4.5 / 5 Marks</text>

          <!-- Column 3: 11-Markers -->
          <rect x="680" y="30" width="290" height="240" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="825" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">11-Marker Blueprint (200 Words)</text>
          <line x1="695" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="695" y="95" width="260" height="42" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="705" y="115" font-size="10" font-weight="700" fill="#b45309">1. Introduction (25-30 Words)</text>
          <text x="705" y="128" font-size="9" fill="#475569">Definition &amp; Constitutional location</text>
          <rect x="695" y="142" width="260" height="42" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="705" y="162" font-size="10" font-weight="700" fill="#b45309">2. Structural Body (100-110 Words)</text>
          <text x="705" y="175" font-size="9" fill="#475569">Institutional powers &amp; statutory rules</text>
          <rect x="695" y="190" width="260" height="42" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="705" y="210" font-size="10" font-weight="700" fill="#b45309">3. Case Law &amp; MP Footprint (40 Words)</text>
          <text x="705" y="223" font-size="9" fill="#475569">Landmark rulings &amp; commissions</text>
          <text x="825" y="255" font-size="10" font-weight="700" fill="#92400e" text-anchor="middle">4. Assertive Conclusion (25 Words)</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> High scoring in MPPSC Mains Paper II Part A requires disciplined answer structuring. A 3-marker requires three factual lines: article/statute, legal mechanism, and landmark fact/MP connection (15-20 words). A 5-marker requires five distinct numbered points: constitutional anchor, core mechanics, comparative nuance, and case law (50-60 words). An 11-marker requires a four-pillar architectural essay: 25-word introduction, 110-word structural body, 40-word jurisprudence/MP context, and 25-word assertive constitutional appraisal.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw three stacked blocks labeled "3M (3 Facts, 20W)", "5M (5 Points, 60W)", and "11M (Intro + Body + Case Law + Conclusion, 200W)". Inside the 11M block, write: "Always cite 1 SC case and 1 MP context".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Define the term "Writ of Certiorari".</div>
        <div class="qa-a">A constitutional writ issued by the Supreme Court (Article 32) or High Courts (Article 226) to quash an order already passed by an inferior court or quasi-judicial tribunal for lack of jurisdiction or error of law.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the significance of the 42nd Constitutional Amendment Act (1976) on the Seventh Schedule.</div>
        <div class="qa-a">1. Historical Shift: Transferred five vital subjects from List II (State List) to List III (Concurrent List). 2. Transferred Subjects: (a) Education, (b) Forests, (c) Weights and Measures, (d) Protection of wild animals and birds, (e) Administration of justice (constitution of all subordinate courts except SC and HCs). 3. Unitary Impact: Substantially expanded the legislative supremacy of Parliament over national social and environmental policies.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# Write to subjects/polity/02-production/
with open('subjects/polity/02-production/26-elections-reforms.html', 'w', encoding='utf-8') as f:
    f.write(ch26_html)
with open('subjects/polity/02-production/28-exam-laboratories.html', 'w', encoding='utf-8') as f:
    f.write(ch28_html)

# Write to polity/book/
with open('polity/book/26-elections-reforms.html', 'w', encoding='utf-8') as f:
    f.write(ch26_html)
with open('polity/book/28-exam-laboratories.html', 'w', encoding='utf-8') as f:
    f.write(ch28_html)

print("Phase 10 Production HTML files generated successfully!")

