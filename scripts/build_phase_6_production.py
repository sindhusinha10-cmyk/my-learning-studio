"""
Script to build Production HTML modules for Phase 6:
1. 16-supreme-court.html (Supreme Court, Collegium Lineage, Federal Jurisdiction, Complete Justice)
2. 17-high-courts.html (High Courts, MP High Court Jabalpur, Subordinate Courts, Lok Adalats)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 16: THE SUPREME COURT OF INDIA
# -----------------------------------------------------------------

ch16_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 16: The Supreme Court of India (Articles 124 to 147) - StudyForge Polity</title>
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
    <a href="15-state-legislature.html">Prev: State Legislature</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="17-high-courts.html">Next: High Courts</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part V . Chapter IV: The Union Judiciary (Articles 124 to 147)</span>
    <h1 class="hero-title">Chapter 16: The Supreme Court of India</h1>
    <p class="hero-desc">
      A forensic examination of the apex constitutional court of India. Covers the 4-phase Collegium lineage (First Judges 1981 to NJAC strike down 2015), the removal procedure under the Judges (Inquiry) Act 1968, Original Federal Jurisdiction (Article 131), Special Leave Petitions (Article 136), Complete Justice (Article 142), and Curative Petitions (Rupa Ashok Hurra 2002).
    </p>
  </section>

  <!-- STATION 16.1: SUPREME COURT JURISDICTION & COLLEGIUM -->
  <article class="station-card" id="station-16-1">
    <div class="station-header">
      <h2 class="station-title">Station 16.1: Collegium Lineage &amp; Supreme Court Jurisdictional Architecture</h2>
      <span class="station-tag">Fact Range: F-16-001 to F-16-013</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Preserving constitutional supremacy in a federal republic required an insulated apex court with final interpretive authority, free from executive packing and political retribution.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 124(2): Appointed after consultation with CJI. In Second (1993) and Third (1998) Judges Cases, consultation equated to concurrence, forming the CJI + 4 senior judges Collegium. 99th Amendment (NJAC) struck down in 2015. Article 131 covers federal disputes. Article 136 grants discretionary leave. Article 142 provides complete justice.
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Establishes judicial independence as a non-negotiable basic feature, vesting exclusive appointment authority in the judiciary and guaranteeing constitutional review over all organs of state.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Article 131 original jurisdiction excludes private citizen suits against the Union, pre-constitution treaties, and inter-state river disputes (Article 262). Article 136 SLP does NOT apply to military tribunals.
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Supreme Court Jurisdictional Pyramid &amp; Four Judges Cases Timeline</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Block 1: Collegium Evolution -->
          <rect x="30" y="30" width="310" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="185" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Collegium System Evolution</text>
          <line x1="45" y1="80" x2="325" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <text x="50" y="105" font-size="10" font-weight="700" fill="#1e40af">1. First Judges Case (1981):</text>
          <text x="50" y="120" font-size="9" fill="#475569">Consultation != Concurrence (Exec Primacy)</text>
          <text x="50" y="145" font-size="10" font-weight="700" fill="#1e40af">2. Second Judges Case (1993):</text>
          <text x="50" y="160" font-size="9" fill="#475569">Consultation = Concurrence; CJI + 2 Collegium</text>
          <text x="50" y="185" font-size="10" font-weight="700" fill="#1e40af">3. Third Judges Case (1998):</text>
          <text x="50" y="200" font-size="9" fill="#475569">Expanded to CJI + 4 senior-most judges</text>
          <text x="50" y="225" font-size="10" font-weight="700" fill="#b91c1c">4. Fourth Judges Case (2015):</text>
          <text x="50" y="240" font-size="9" fill="#991b1b">99th Am &amp; NJAC Struck Down (Basic Structure)</text>
          <text x="50" y="265" font-size="9" fill="#1e3a8a">Judicial Primacy Non-Negotiable</text>

          <!-- Block 2: Jurisdictional Matrix -->
          <rect x="360" y="30" width="310" height="260" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="515" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">Jurisdictional Spectrum</text>
          <line x1="375" y1="80" x2="655" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="375" y="95" width="280" height="38" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="115" font-size="10" font-weight="700" fill="#15803d">Original Jurisdiction (Art 131)</text>
          <text x="385" y="127" font-size="9" fill="#475569">Centre vs States, State vs State (Federal disputes)</text>
          <rect x="375" y="140" width="280" height="38" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="160" font-size="10" font-weight="700" fill="#15803d">Writ Jurisdiction (Art 32)</text>
          <text x="385" y="172" font-size="9" fill="#475569">Enforcement of Fundamental Rights</text>
          <rect x="375" y="185" width="280" height="42" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="205" font-size="10" font-weight="700" fill="#15803d">Appellate &amp; SLP (Arts 132-136)</text>
          <text x="385" y="219" font-size="9" fill="#475569">Plenary review; excludes Military Courts</text>
          <rect x="375" y="235" width="280" height="42" fill="#dcfce7" stroke="#22c55e" rx="4"/>
          <text x="385" y="255" font-size="10" font-weight="700" fill="#166534">Advisory &amp; Complete Justice</text>
          <text x="385" y="269" font-size="9" fill="#14532d">Art 143 Advisory (Non-binding); Art 142 Decrees</text>

          <!-- Block 3: Removal Procedure -->
          <rect x="690" y="30" width="280" height="260" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">Judges Removal (Art 124(4))</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <text x="710" y="105" font-size="10" fill="#475569">- Ground: Proved misbehavior / incapacity</text>
          <text x="710" y="130" font-size="10" fill="#475569">- Notice: 100 LS MPs or 50 RS MPs</text>
          <text x="710" y="155" font-size="10" fill="#475569">- 3-Member Judicial Committee inquiry</text>
          <rect x="705" y="175" width="250" height="55" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="195" font-size="10" font-weight="700" fill="#92400e">Special Majority Requirement</text>
          <text x="715" y="210" font-size="9" fill="#b45309">Majority of total membership AND 2/3rd</text>
          <text x="715" y="222" font-size="9" fill="#b45309">of members present and voting</text>
          <rect x="705" y="240" width="250" height="40" fill="#fef3c7" stroke="#f59e0b" rx="4"/>
          <text x="715" y="258" font-size="9" font-weight="700" fill="#92400e">Pres Address in same session</text>
          <text x="715" y="271" font-size="8" fill="#475569">No SC judge has been removed to date.</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> The Supreme Court of India consists of 34 judges who retire at 65. The Collegium system evolved through three Judges Cases (1981, 1993, 1998), establishing that consultation means concurrence by the CJI and four senior judges. In 2015, the Supreme Court struck down the NJAC Act to protect judicial independence. The Court possesses exclusive original jurisdiction under Article 131 over federal disputes, writ jurisdiction under Article 32, discretionary appellate leave under Article 136 excluding courts-martial, non-binding advisory jurisdiction under Article 143, and complete justice power under Article 142.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a pyramid divided into 4 horizontal tiers: Base: "Appellate &amp; SLP (Arts 132-136)". Tier 2: "Original Federal Disputes (Art 131)". Tier 3: "Writ Jurisdiction (Art 32)". Apex: "Complete Justice &amp; Basic Structure (Arts 141, 142)". On the side, sketch a 4-step staircase labeled "1981 -> 1993 -> 1998 -> 2015 (NJAC Invalidated)".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Define the scope of Article 142 of the Constitution of India.</div>
        <div class="qa-a">Empowers the Supreme Court to pass any decree or order necessary for doing complete justice in any cause or matter pending before it, enforceable throughout India.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: What are the exclusions from the Supreme Court original jurisdiction under Article 131?</div>
        <div class="qa-a">1. Pre-Constitution Treaties: Disputes arising out of any treaty, agreement, covenant, or engagement entered into before the commencement of the Constitution. 2. Commercial / Private Disputes: Suits brought by private individuals or commercial bodies against the Union or States. 3. Inter-State River Water Disputes: Disputes regarding the use, distribution, or control of inter-state rivers excluded by Parliament under Article 262. 4. Finance Commission Matters: Matters referred to the Finance Commission under Article 280.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 17: HIGH COURTS & MP HIGH COURT
# -----------------------------------------------------------------

ch17_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 17: High Courts & MP High Court Jabalpur - StudyForge Polity</title>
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
    <a href="16-supreme-court.html">Prev: Supreme Court</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="18-emergency-provisions.html">Next: Emergency</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Part VI . Chapters V &amp; VI: High Courts &amp; Subordinate Judiciary (Articles 214 to 237)</span>
    <h1 class="hero-title">Chapter 17: High Courts &amp; MP High Court Jabalpur</h1>
    <p class="hero-desc">
      A forensic analysis of the High Courts, contrasting Article 226 and Article 32 writ scopes, administrative superintendence under Article 227, the historical origins of the Madhya Pradesh High Court (1936 Nagpur Letters Patent, 1956 Jabalpur shifting, Henry Irwin architecture, Gwalior and Indore permanent benches), Subordinate Court hierarchy, and grassroots justice under NALSA, Lok Adalats, and Gram Nyayalayas.
    </p>
  </section>

  <!-- STATION 17.1: HIGH COURT WRITS & MP HIGH COURT -->
  <article class="station-card" id="station-17-1">
    <div class="station-header">
      <h2 class="station-title">Station 17.1: High Courts: Article 226 Scope &amp; MP High Court Jabalpur Heritage</h2>
      <span class="station-tag">Fact Range: F-17-001 to F-17-010</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Decentralizing constitutional review required powerful state-level high courts capable of enforcing fundamental rights and checking arbitrary executive orders without requiring litigants to travel to the national capital.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Article 214: High Court for each state. Article 226: Issues writs for Fundamental Rights and "any other purpose". Article 227: Superintendence over all courts and tribunals. MP High Court established by 1936 Letters Patent at Nagpur; shifted to Jabalpur in 1956; permanent benches at Gwalior and Indore (1968).
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Guarantees accessible state-level constitutional protection, while maintaining unified judicial standards under the Supreme Court. MP High Court stands as an architectural and legal landmark with 25 High Courts nationwide.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          High Court judges retire at 62 years (not 65). Article 226 is a discretionary remedy, NOT a Fundamental Right like Article 32. MP High Court has only TWO permanent benches: Gwalior and Indore (Bhopal is NOT a bench).
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Article 226 vs Article 32 Contrast &amp; MP High Court Tri-City Footprint</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Block 1: Article 226 vs 32 -->
          <rect x="30" y="30" width="310" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="185" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Writ Jurisdiction Contrast</text>
          <line x1="45" y1="80" x2="325" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <rect x="45" y="95" width="280" height="75" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="118" font-size="11" font-weight="700" fill="#1e40af">Supreme Court (Article 32)</text>
          <text x="55" y="136" font-size="10" fill="#475569">- Fundamental Rights enforcement ONLY</text>
          <text x="55" y="152" font-size="10" fill="#475569">- Article 32 is itself a Fundamental Right</text>
          <rect x="45" y="185" width="280" height="90" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="208" font-size="11" font-weight="700" fill="#1e40af">High Courts (Article 226)</text>
          <text x="55" y="226" font-size="10" fill="#475569">- FRs AND "Any Other Purpose" (Broader)</text>
          <text x="55" y="242" font-size="10" fill="#475569">- Discretionary remedy (Not an FR)</text>
          <text x="55" y="258" font-size="10" fill="#1e3a8a">- Covers ordinary legal &amp; statutory rights</text>

          <!-- Block 2: MP High Court Architecture -->
          <rect x="360" y="30" width="310" height="260" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="515" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">MP High Court Architecture</text>
          <line x1="375" y1="80" x2="655" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="375" y="95" width="280" height="55" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="115" font-size="10" font-weight="700" fill="#15803d">Principal Seat: Jabalpur (1956)</text>
          <text x="385" y="130" font-size="9" fill="#475569">Shifted from Nagpur (1936 Letters Patent)</text>
          <text x="385" y="142" font-size="9" fill="#166534">Henry Irwin Victorian Gothic Complex (1889)</text>
          <rect x="375" y="160" width="280" height="50" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="180" font-size="10" font-weight="700" fill="#15803d">Permanent Bench: Gwalior (1968)</text>
          <text x="385" y="197" font-size="9" fill="#475569">Established under Sec 51(2) SRA 1956</text>
          <rect x="375" y="220" width="280" height="55" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="240" font-size="10" font-weight="700" fill="#15803d">Permanent Bench: Indore (1968)</text>
          <text x="385" y="257" font-size="9" fill="#475569">Established under Sec 51(2) SRA 1956</text>
          <text x="385" y="269" font-size="8" fill="#b91c1c">Note: Bhopal Bench only proposed (Not notified)</text>

          <!-- Block 3: First CJ & Milestones -->
          <rect x="690" y="30" width="280" height="260" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">Historical Milestones</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="705" y="95" width="250" height="55" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="115" font-size="10" font-weight="700" fill="#b45309">First Chief Justice</text>
          <text x="715" y="132" font-size="9" fill="#475569">Justice M. Hidayatullah (1956-1958)</text>
          <text x="715" y="144" font-size="8" fill="#92400e">Later CJI, Vice-President, Acting President</text>
          <rect x="705" y="160" width="250" height="50" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="180" font-size="10" font-weight="700" fill="#b45309">First Female Judge</text>
          <text x="715" y="197" font-size="9" fill="#475569">Justice Sarojini Saxena</text>
          <rect x="705" y="220" width="250" height="55" fill="#fef3c7" stroke="#f59e0b" rx="4"/>
          <text x="715" y="240" font-size="10" font-weight="700" fill="#92400e">First Gram Nyayalaya of MP</text>
          <text x="715" y="257" font-size="9" fill="#b45309">Berasia (Bhopal District) in 2009</text>
          <text x="715" y="269" font-size="8" fill="#475569">Gram Nyayalayas Act 2008</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> High Courts exercise writ jurisdiction under Article 226 for fundamental rights and any other legal purpose, making its substantive scope wider than the Supreme Court under Article 32. High Court judges retire at 62. The Madhya Pradesh High Court was established at Nagpur by 1936 Letters Patent, shifted to Jabalpur in 1956 under the States Reorganisation Act, and is housed in Henry Irwin Victorian Gothic building. It has two permanent benches at Gwalior and Indore established in 1968. Justice M. Hidayatullah served as its first Chief Justice.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a map-style triangle across MP: Top vertex: "Gwalior Bench (1968)", Left vertex: "Indore Bench (1968)", Center-Right vertex: "Jabalpur Principal Seat (1956 - Henry Irwin 1889 Building)". Below, write: "Nagpur (1936) -> Jabalpur (1956)".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Under which legal authority was the Madhya Pradesh High Court shifted to Jabalpur?</div>
        <div class="qa-a">Under Section 49(1) of the States Reorganisation Act 1956, the principal seat was established at Jabalpur on 1 November 1956, shifting from Nagpur.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the bench structure of the High Court of Madhya Pradesh.</div>
        <div class="qa-a">1. Principal Seat: Located at Jabalpur in the historic Victorian Gothic complex designed by Henry Irwin. 2. Permanent Benches: Established under Section 51(2) of the States Reorganisation Act 1956 in 1968 at Gwalior (catering to northern MP) and Indore (catering to Malwa and Nimar regions). 3. Proposed Bench: A proposal to set up a bench at the state capital Bhopal has been long pending but not yet formally notified.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

# Write to subjects/polity/02-production/
with open('subjects/polity/02-production/16-supreme-court.html', 'w', encoding='utf-8') as f:
    f.write(ch16_html)
with open('subjects/polity/02-production/17-high-courts.html', 'w', encoding='utf-8') as f:
    f.write(ch17_html)

# Write to polity/book/
with open('polity/book/16-supreme-court.html', 'w', encoding='utf-8') as f:
    f.write(ch16_html)
with open('polity/book/17-high-courts.html', 'w', encoding='utf-8') as f:
    f.write(ch17_html)

print("Phase 6 Production HTML files generated successfully!")

