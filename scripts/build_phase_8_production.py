"""
Script to build Production HTML module for Phase 8:
21-local-government.html (Panchayati Raj, Municipalities, PESA Act 1996, MP PESA Rules 2022, 5th and 6th Schedules)

Enforces strict zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

ch21_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 21: Local Government & Tribal Administration - StudyForge Polity</title>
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
  <div class="brand">StudyForge Polity . Parts IX, IXA, X: Local Governance</div>
  <nav class="nav-links">
    <a href="19-centre-state-relations.html">Prev: Federal Relations</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="23-constitutional-bodies.html">Next: Constitutional Bodies</a>
  </nav>
</header>

<main class="container">
  <section class="hero-card">
    <span class="hero-badge">Parts IX, IXA &amp; X: Articles 243 to 244-A</span>
    <h1 class="hero-title">Chapter 21: Local Government &amp; Tribal Administration</h1>
    <p class="hero-desc">
      A forensic examination of grassroots democracy and tribal self-rule in India. Encompasses the 73rd and 74th Amendments, Eleventh Schedule (29 subjects), Twelfth Schedule (18 subjects), Madhya Pradesh pioneer status (first 1994 elections, 50% women reservation in 2007, first State Election Commission), PESA Act 1996, MP PESA Rules 2022 (89 tribal blocks), and the Fifth vs Sixth Schedule comparison.
    </p>
  </section>

  <!-- STATION 21.1: PANCHAYATI RAJ & MP 50% WOMEN RESERVATION -->
  <article class="station-card" id="station-21-1">
    <div class="station-header">
      <h2 class="station-title">Station 21.1: Panchayati Raj: 73rd Amendment &amp; MP Pioneer Milestones (Articles 243 to 243-O)</h2>
      <span class="station-tag">Fact Range: F-21-001 to F-21-011</span>
    </div>

    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-label">1. Catalyst / Trigger</div>
        <div class="scaffold-text">
          Article 40 remained an unenforceable directive principle for four decades. The 73rd Amendment (1992) gave constitutional sanctity to village panchayats to transform them into genuine institutions of local self-government.
        </div>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-label">2. Statutory Mechanism</div>
        <div class="scaffold-text">
          Three tiers (Gram, Janpad, Zila). Gram Sabha (Art 243A) direct democracy. SC/ST reservations proportional to population; 1/3rd constitutional floor for women. In 2007, MP raised women reservation to 50 percent across all tiers. State Election Commission (Art 243K) and State Finance Commission (Art 243-I).
        </div>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-label">3. Institutional Outcome</div>
        <div class="scaffold-text">
          Decentralized political representation across rural India, empowering millions of women and marginalized citizens. Madhya Pradesh served as the national laboratory, conducting the first elections in 1994.
        </div>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-label">4. Exam Trap & PSC Pitfall</div>
        <div class="scaffold-text">
          Minimum age to contest panchayat election is 21 years (Article 243F), NOT 25 or 18. MP reservation for women is 50 percent, not 33 percent. MP was the first state to hold elections under the 73rd Amendment (1994).
        </div>
      </div>
    </div>

    <!-- CALM MATTE SVG -->
    <div class="visual-section">
      <div class="visual-title">
        <span>Recommended Visual: Three-Tier Panchayati Raj Architecture &amp; PESA Gram Sabha Authority</span>
        <span style="font-size:0.75rem; color:#2563eb; font-weight:600;">SVG Architecture</span>
      </div>
      <div class="svg-wrap">
        <svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
          <rect width="1000" height="320" fill="#f8fafc" rx="8"/>
          <!-- Block 1: Three Tier Structure -->
          <rect x="30" y="30" width="310" height="260" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5" rx="6"/>
          <text x="185" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">Three-Tier Architecture (Part IX)</text>
          <line x1="45" y1="80" x2="325" y2="80" stroke="#bfdbfe" stroke-width="1"/>
          <rect x="45" y="95" width="280" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="115" font-size="10" font-weight="700" fill="#1e40af">1. Zila Panchayat (District Level)</text>
          <text x="55" y="128" font-size="9" fill="#475569">Apex coordination; DPC linkage (Art 243ZD)</text>
          <rect x="45" y="145" width="280" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="165" font-size="10" font-weight="700" fill="#1e40af">2. Janpad Panchayat (Block Level)</text>
          <text x="55" y="178" font-size="9" fill="#475569">Intermediate planning (Exempt if pop &lt; 20L)</text>
          <rect x="45" y="195" width="280" height="42" fill="#ffffff" stroke="#93c5fd" rx="4"/>
          <text x="55" y="215" font-size="10" font-weight="700" fill="#1e40af">3. Gram Panchayat (Village Level)</text>
          <text x="55" y="228" font-size="9" fill="#475569">Directly elected executive body</text>
          <text x="185" y="265" font-size="10" font-weight="700" fill="#1e3a8a" text-anchor="middle">Base: Gram Sabha (All Registered Voters)</text>

          <!-- Block 2: MP Firsts & Reservations -->
          <rect x="360" y="30" width="310" height="260" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5" rx="6"/>
          <text x="515" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">Madhya Pradesh Pioneer Status</text>
          <line x1="375" y1="80" x2="655" y2="80" stroke="#bbf7d0" stroke-width="1"/>
          <rect x="375" y="95" width="280" height="50" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="115" font-size="10" font-weight="700" fill="#15803d">50% Women Reservation (2007)</text>
          <text x="385" y="130" font-size="9" fill="#475569">First state in India to increase from 33% to 50%</text>
          <rect x="375" y="155" width="280" height="50" fill="#ffffff" stroke="#86efac" rx="4"/>
          <text x="385" y="175" font-size="10" font-weight="700" fill="#15803d">First Elections under 73rd Am (1994)</text>
          <text x="385" y="190" font-size="9" fill="#475569">Conducted in April-May 1994 (MP Act 1993)</text>
          <rect x="375" y="215" width="280" height="60" fill="#dcfce7" stroke="#22c55e" rx="4"/>
          <text x="385" y="235" font-size="10" font-weight="700" fill="#166534">State Election Commission (1994)</text>
          <text x="385" y="250" font-size="9" fill="#14532d">First in India (19 Jan 1994; N.B. Lohani)</text>
          <text x="385" y="264" font-size="8" fill="#475569">High Court Judge removal standard</text>

          <!-- Block 3: PESA & Schedule 5 vs 6 -->
          <rect x="690" y="30" width="280" height="260" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5" rx="6"/>
          <text x="830" y="65" font-family="-apple-system, sans-serif" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">PESA Act 1996 &amp; MP Rules 2022</text>
          <line x1="705" y1="80" x2="955" y2="80" stroke="#fde68a" stroke-width="1"/>
          <rect x="705" y="95" width="250" height="65" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="115" font-size="10" font-weight="700" fill="#b45309">Gram Sabha Sovereignty</text>
          <text x="715" y="130" font-size="9" fill="#475569">- Minor Forest Produce (MFP) ownership</text>
          <text x="715" y="143" font-size="9" fill="#475569">- Land protection &amp; anti-alienation</text>
          <text x="715" y="155" font-size="9" fill="#475569">- Minor mineral mining consultation</text>
          <rect x="705" y="170" width="250" height="55" fill="#ffffff" stroke="#fcd34d" rx="4"/>
          <text x="715" y="190" font-size="10" font-weight="700" fill="#b45309">MP PESA Rules (15 Nov 2022)</text>
          <text x="715" y="205" font-size="9" fill="#475569">89 Tribal Blocks in 20 Districts</text>
          <text x="715" y="217" font-size="8" fill="#92400e">Notified at Shahdol by President Murmu</text>
          <rect x="705" y="235" width="250" height="45" fill="#fef3c7" stroke="#f59e0b" rx="4"/>
          <text x="715" y="252" font-size="9" font-weight="700" fill="#92400e">5th vs 6th Sched Difference</text>
          <text x="715" y="265" font-size="8" fill="#475569">5th: 10 States (TAC) | 6th: 4 NE (ADC)</text>
        </svg>
      </div>

      <div class="text-twin">
        <strong>Accessible Text Twin:</strong> Local government is structured under the 73rd Amendment across three tiers: Gram Panchayat, Janpad Panchayat, and Zila Panchayat, backed by the Eleventh Schedule containing 29 functional items. Madhya Pradesh was the first state in India to conduct elections under the 73rd Amendment in 1994, the first to constitute a State Election Commission under Article 243K, and the first to raise women reservation to 50 percent in 2007. The PESA Act 1996 vests sovereign natural resource rights in tribal Gram Sabhas in Fifth Schedule areas, operationalized in MP through the MP PESA Rules 2022 across 89 tribal blocks.
      </div>

      <div class="sketch-box">
        <strong>45-Second Exam Sketch:</strong> Draw a 3-tier pyramid: "Zila Panchayat" (Top) -> "Janpad Panchayat" (Middle) -> "Gram Panchayat" (Base), standing upon a wide foundation labeled "Gram Sabha (Voters)". Next to it, draw a banner: "MP Milestones: First Elections 1994, First SEC (Lohani), 50% Women Reservation 2007, MP PESA Rules 2022".
      </div>
    </div>

    <!-- MODEL ANSWERS -->
    <div class="qa-box">
      <div class="qa-header">Model Exam Practice &amp; Evaluator Criteria</div>
      <div class="qa-item">
        <div class="qa-q">3-Marker: Under which article is the State Election Commission constituted and who was the first Commissioner in MP?</div>
        <div class="qa-a">Constituted under Article 243K of the Constitution of India; Madhya Pradesh established the first State Election Commission on 19 January 1994 headed by N.B. Lohani.</div>
      </div>
      <div class="qa-item">
        <div class="qa-q">5-Marker: Describe the major powers of Gram Sabhas under the PESA Act 1996.</div>
        <div class="qa-a">1. Minor Forest Produce: Full ownership and commercial disposal rights over minor forest produce (tendu leaves, mahua). 2. Anti-Alienation: Mandatory power to prevent the alienation of tribal land and restore illegally transferred lands. 3. Natural Resources: Mandatory prior consultation for land acquisition and grant of mining leases for minor minerals. 4. Social Regulation: Control over local institutions, village moneylenders, and sale of intoxicants.</div>
      </div>
    </div>
  </article>
</main>
</body>
</html>
"""

with open('subjects/polity/02-production/21-local-government.html', 'w', encoding='utf-8') as f:
    f.write(ch21_html)
with open('polity/book/21-local-government.html', 'w', encoding='utf-8') as f:
    f.write(ch21_html)

print("Phase 8 Production HTML file generated successfully!")

