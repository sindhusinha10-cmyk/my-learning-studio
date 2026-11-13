"""
Script to build Production HTML modules for Chapter 05 (Union & Territory) and Chapter 06 (Citizenship).
Enforces zero-dash rule, calm matte styling, inline SVGs, text twins, sketches, and model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

# -----------------------------------------------------------------
# 1. CHAPTER 05 PRODUCTION HTML
# -----------------------------------------------------------------

ch05_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 05: Union and its Territory (Articles 1 to 4) - StudyForge Polity</title>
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
.station-number { font-size: 0.85rem; font-weight: 800; color: var(--primary-accent); text-transform: uppercase; }
.station-title { font-size: 1.5rem; font-weight: 800; color: #0f172a; margin-top: 0.25rem; }
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; margin-bottom: 1.5rem; }
@media (max-width: 768px) { .grid-2 { grid-template-columns: 1fr; } }
.scaffold-block {
  padding: 1.25rem;
  border-radius: 6px;
  background: #f8fafc;
  border-left: 4px solid #94a3b8;
}
.scaffold-block.trigger { border-left-color: #3b82f6; background: #eff6ff; }
.scaffold-block.mechanism { border-left-color: #10b981; background: #f0fdf4; }
.scaffold-block.outcome { border-left-color: #f59e0b; background: #fffbeb; }
.scaffold-block.trap { border-left-color: #ef4444; background: #fff1f2; }
.scaffold-title { font-size: 0.8rem; font-weight: 800; text-transform: uppercase; margin-bottom: 0.5rem; }
.scaffold-block.trigger .scaffold-title { color: #1e40af; }
.scaffold-block.mechanism .scaffold-title { color: #166534; }
.scaffold-block.outcome .scaffold-title { color: #b45309; }
.scaffold-block.trap .scaffold-title { color: #b91c1c; }
.scaffold-text { font-size: 0.95rem; color: #334155; }
.visual-container {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 1.5rem;
  margin: 1.5rem 0;
}
.visual-title { font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 1rem; }
.text-twin {
  background: #f8fafc;
  border-left: 3px solid #64748b;
  padding: 1rem 1.25rem;
  font-size: 0.9rem;
  color: #475569;
  margin: 1rem 0;
  border-radius: 0 6px 6px 0;
}
.sketch-card {
  background: #fafaf9;
  border: 1px dashed #d6d3d1;
  padding: 1.25rem;
  border-radius: 6px;
  margin: 1rem 0;
  font-size: 0.9rem;
  color: #44403c;
}
.sketch-title { font-weight: 700; color: #292524; margin-bottom: 0.5rem; }
.qa-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 1.25rem;
  margin-top: 1rem;
}
.qa-badge {
  display: inline-block;
  padding: 0.2rem 0.5rem;
  font-size: 0.7rem;
  font-weight: 800;
  border-radius: 4px;
  background: #f1f5f9;
  color: #475569;
  margin-bottom: 0.5rem;
}
.qa-q { font-weight: 700; color: #0f172a; margin-bottom: 0.5rem; font-size: 0.95rem; }
.qa-a { font-size: 0.9rem; color: #334155; line-height: 1.6; }
</style>
</head>
<body>

<header class="header-bar">
  <div class="brand">StudyForge Sovereign Polity</div>
  <nav class="nav-links">
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="02-making-of-constitution.html">Chapter 02</a>
    <a href="05-union-and-territory.html" style="color: #2563eb;">Chapter 05</a>
    <a href="06-citizenship.html">Chapter 06</a>
  </nav>
</header>

<main class="container">

  <section class="hero-card">
    <span class="hero-badge">Part I: Constitutional Framework</span>
    <h1 class="hero-title">Chapter 05: Union and its Territory</h1>
    <p class="hero-desc">Articles 1 to 4 of the Constitution establish India as an indestructible Union composed of destructible states. Discover the constitutional mechanics of state reorganization, the integration of 552 princely states, and the specific statutory creation of Madhya Pradesh on 1 November 1956.</p>
  </section>

  <!-- STATION 1 -->
  <article class="station-card">
    <div class="station-header">
      <div>
        <div class="station-number">Station 05.1 - Constitutional Machinery</div>
        <h2 class="station-title">Articles 1 to 4: The Sovereign Territorial Framework</h2>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">At independence, India inherited 552 princely states and diverse British provinces. The framers needed to ensure national unity while preventing balkanization, avoiding a contractual federation where states could secede.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Article 1 declares India a "Union of States". Article 2 permits admission of new foreign areas. Article 3 empowers Parliament to reorganize internal boundaries by simple majority after Presidential referral to state assemblies (views non-binding per Babulal Parate 1960). Article 4 exempts such laws from Article 368.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">India became an "indestructible Union of destructible states", granting Parliament plenary flexibility to redraw internal borders for administrative efficiency without compromising national sovereignty.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Under the 1960 Berubari precedent, ceding Indian territory to a foreign power cannot be done under Article 3; it requires a constitutional amendment under Article 368 (e.g. 9th Amendment 1960 and 100th Amendment 2015).</div>
      </div>
    </div>

    <!-- Visual Container -->
    <div class="visual-container">
      <div class="visual-title">Recommended Visual: Article 3 Reorganisation Flowchart vs Article 368 Cession Limit</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 320" width="100%">
        <rect width="1100" height="320" fill="#f8fafc" rx="10"/>
        <!-- Step 1 -->
        <rect x="30" y="50" width="220" height="150" rx="8" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
        <text x="140" y="85" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#1e40af">1. Prior Recommendation</text>
        <text x="140" y="115" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Presidential sanction</text>
        <text x="140" y="135" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">mandatory before bill</text>
        <text x="140" y="155" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">introduction in Parliament</text>

        <!-- Step 2 -->
        <rect x="290" y="50" width="230" height="150" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
        <text x="405" y="85" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#b45309">2. State Referral</text>
        <text x="405" y="115" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Referred to State Assembly</text>
        <text x="405" y="135" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="600" fill="#b91c1c">Views are NOT binding!</text>
        <text x="405" y="155" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Babulal Parate 1960 rule</text>

        <!-- Step 3 -->
        <rect x="560" y="50" width="240" height="150" rx="8" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
        <text x="680" y="85" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#166534">3. Simple Majority</text>
        <text x="680" y="115" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Parliament enacts bill by</text>
        <text x="680" y="135" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">simple 50% majority</text>
        <text x="680" y="155" text-anchor="middle" font-family="system-ui" font-size="12" fill="#15803d">Article 4(2) exempts 368</text>

        <!-- Step 4 -->
        <rect x="840" y="50" width="230" height="150" rx="8" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
        <text x="955" y="85" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#7e22ce">4. Altered Boundary</text>
        <text x="955" y="115" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">New state formed or named</text>
        <text x="955" y="135" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">First and Fourth Schedules</text>
        <text x="955" y="155" text-anchor="middle" font-family="system-ui" font-size="12" fill="#6b21a8">consequentially amended</text>

        <!-- Berubari Limit Bar -->
        <rect x="30" y="230" width="1040" height="65" rx="8" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
        <text x="50" y="258" font-family="system-ui" font-size="13" font-weight="700" fill="#be123c">Cession Exception (Berubari Precedent 1960):</text>
        <text x="50" y="278" font-family="system-ui" font-size="12" fill="#334155">Article 3 does NOT permit ceding Indian territory to a foreign power. Cession mandates an Article 368 Constitutional Amendment (e.g. 9th and 100th Amendments).</text>
      </svg>
    </div>

    <div class="text-twin">
      <strong>Accessible Text Twin:</strong> Article 3 governs internal state reorganization through a four-stage process. First, the President provides mandatory prior recommendation before the bill is introduced. Second, the President refers the bill to the concerned State Legislature to obtain views within a set period. These views are advisory and non-binding on Parliament, as affirmed in Babulal Parate 1960. Third, Parliament votes on the bill, which requires only a simple majority. Under Article 4(2), this bill is exempt from Article 368 procedures. Fourth, the political map is altered and the First and Fourth Schedules are amended. Crucially, under the 1960 Berubari precedent, Article 3 cannot cede Indian territory; foreign cession mandates an Article 368 constitutional amendment.
    </div>

    <div class="sketch-card">
      <div class="sketch-title">45-Second Exam Sketch (Mains Strategy)</div>
      <div>1. Draw 4 horizontal boxes: Pres. Consent -&gt; State Referral (Non-Binding) -&gt; Simple Majority -&gt; New State.</div>
      <div>2. Draw a bottom boundary box: "Berubari Exception: Cession to foreign nation = Article 368 Amendment."</div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">5-Marker Model Answer</span>
      <div class="qa-q">Explain the procedure for the formation of new states under Article 3. Is state legislature consent mandatory?</div>
      <div class="qa-a">
        Under Article 3, Parliament forms new states or alters boundaries via four steps: (1) Prior recommendation of the President is mandatory before bill introduction; (2) The President refers the bill to the affected State Legislature for views within a specified timeframe; (3) Consent is not mandatory: state views are advisory, and Parliament can accept or reject them (Babulal Parate 1960); (4) Enactment requires a simple majority in Parliament, exempted from Article 368 by Article 4(2).
      </div>
    </div>
  </article>

  <!-- STATION 2 -->
  <article class="station-card">
    <div class="station-header">
      <div>
        <div class="station-number">Station 05.2 - State Evolution &amp; Reorganisation</div>
        <h2 class="station-title">Linguistic Reorganisation &amp; Creation of Madhya Pradesh (1956)</h2>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">Post-1947 administrative units (Part A, B, C, D states) were artificial. Linguistic agitation peaked after the 56-day hunger strike and death of Potti Sreeramulu, compelling the Union Government to form Andhra State in 1953.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">The States Reorganisation Commission (Fazl Ali, Panikkar, Kunzru) accepted language as a primary criterion but rejected "one language, one state". The 7th Amendment Act and States Reorganisation Act 1956 abolished 4-fold classification, creating 14 states and 6 UTs.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">On 1 November 1956, Madhya Pradesh was created under Section 9 of the SRC Act by merging Mahakoshal, Madhya Bharat, Vindhya Pradesh, and Bhopal State, with capital at Bhopal and High Court at Jabalpur.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">In 1956, Bhopal was not a district; it was a tehsil of Sehore district (made a separate district in 1972). Also remember enclave swaps: Sironj came from Rajasthan to Vidisha (MP); Sunel Tappa went from Mandsaur (MP) to Rajasthan.</div>
      </div>
    </div>

    <!-- Stepper Visual -->
    <div class="visual-container">
      <div class="visual-title">Recommended Visual: Reorganisation Milestones Stepper (1948 to 1956)</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 240" width="100%">
        <rect width="1100" height="240" fill="#f8fafc" rx="10"/>
        <line x1="80" y1="110" x2="1020" y2="110" stroke="#cbd5e1" stroke-width="4"/>

        <!-- 1948 -->
        <circle cx="120" cy="110" r="24" fill="#eff6ff" stroke="#3b82f6" stroke-width="3"/>
        <text x="120" y="115" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#1d4ed8">1948</text>
        <text x="120" y="155" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">Dhar Commission</text>
        <text x="120" y="175" text-anchor="middle" font-family="system-ui" font-size="11" fill="#64748b">Rejected language basis</text>

        <!-- 1949 -->
        <circle cx="340" cy="110" r="24" fill="#fffbeb" stroke="#f59e0b" stroke-width="3"/>
        <text x="340" y="115" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#b45309">1949</text>
        <text x="340" y="155" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">JVP Committee</text>
        <text x="340" y="175" text-anchor="middle" font-family="system-ui" font-size="11" fill="#64748b">Nehru, Patel, Sitaramayya</text>

        <!-- 1953 -->
        <circle cx="560" cy="110" r="24" fill="#fff1f2" stroke="#f43f5e" stroke-width="3"/>
        <text x="560" y="115" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#be123c">1953</text>
        <text x="560" y="155" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">Andhra State</text>
        <text x="560" y="175" text-anchor="middle" font-family="system-ui" font-size="11" fill="#64748b">First linguistic state</text>

        <!-- 1955 -->
        <circle cx="780" cy="110" r="24" fill="#f0fdf4" stroke="#10b981" stroke-width="3"/>
        <text x="780" y="115" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#047857">1955</text>
        <text x="780" y="155" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">Fazl Ali SRC</text>
        <text x="780" y="175" text-anchor="middle" font-family="system-ui" font-size="11" fill="#64748b">Accepted language balance</text>

        <!-- 1956 -->
        <circle cx="980" cy="110" r="24" fill="#faf5ff" stroke="#a855f7" stroke-width="3"/>
        <text x="980" y="115" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#7e22ce">1956</text>
        <text x="980" y="155" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">MP Created</text>
        <text x="980" y="175" text-anchor="middle" font-family="system-ui" font-size="11" fill="#64748b">1 Nov 1956 (7th Amendment)</text>
      </svg>
    </div>

    <div class="text-twin">
      <strong>Accessible Text Twin:</strong> The evolution of Indian states progressed from the June 1948 Dhar Commission, which rejected language as a basis, to the April 1949 JVP Committee, which reiterated national security over linguistic states. The creation of Andhra State on 1 October 1953 following Potti Sreeramulu's martyrdom catalyzed the appointment of the Fazl Ali Commission. Their 1955 report led to the 7th Constitutional Amendment and States Reorganisation Act 1956, establishing 14 states and 6 UTs. On 1 November 1956, Madhya Pradesh was created under Section 9 of the Act, merging Mahakoshal, Madhya Bharat, Vindhya Pradesh, and Bhopal State.
    </div>

    <div class="qa-card">
      <span class="qa-badge">5-Marker Model Answer</span>
      <div class="qa-q">Describe the territorial composition of Madhya Pradesh as formed on 1 November 1956.</div>
      <div class="qa-a">
        Madhya Pradesh was formed on 1 November 1956 under Section 9 of the States Reorganisation Act 1956: (1) Merged Mahakoshal (14 Hindi-speaking districts of CP &amp; Berar), Madhya Bharat (excluding Sunel Tappa), Vindhya Pradesh, and Bhopal State; (2) Enclave swaps: Sironj enclave from Rajasthan merged into Vidisha district; Sunel Tappa from Mandsaur merged into Rajasthan; (3) Bhopal became the capital (then a tehsil of Sehore), and the High Court was seated at Jabalpur.
      </div>
    </div>
  </article>

</main>
</body>
</html>
"""

# -----------------------------------------------------------------
# 2. CHAPTER 06 PRODUCTION HTML
# -----------------------------------------------------------------

ch06_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 06: Citizenship (Articles 5 to 11 &amp; Act 1955) - StudyForge Polity</title>
<style>
:root {
  --primary: #1e293b;
  --primary-accent: #2563eb;
  --primary-light: #eff6ff;
  --accent: #b45309;
  --text-main: #1f2937;
  --bg-page: #f8fafc;
  --radius: 8px;
  --shadow: 0 1px 3px rgba(0,0,0,0.06);
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  line-height: 1.65;
  color: var(--text-main);
  background: var(--bg-page);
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
.hero-desc { font-size: 1.05rem; color: #475569; max-width: 800px; }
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
}
.station-number { font-size: 0.85rem; font-weight: 800; color: var(--primary-accent); text-transform: uppercase; }
.station-title { font-size: 1.5rem; font-weight: 800; color: #0f172a; margin-top: 0.25rem; }
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; margin-bottom: 1.5rem; }
@media (max-width: 768px) { .grid-2 { grid-template-columns: 1fr; } }
.scaffold-block {
  padding: 1.25rem;
  border-radius: 6px;
  background: #f8fafc;
}
.scaffold-block.trigger { border-left: 4px solid #3b82f6; background: #eff6ff; }
.scaffold-block.mechanism { border-left: 4px solid #10b981; background: #f0fdf4; }
.scaffold-block.outcome { border-left: 4px solid #f59e0b; background: #fffbeb; }
.scaffold-block.trap { border-left: 4px solid #ef4444; background: #fff1f2; }
.scaffold-title { font-size: 0.8rem; font-weight: 800; text-transform: uppercase; margin-bottom: 0.5rem; }
.scaffold-block.trigger .scaffold-title { color: #1e40af; }
.scaffold-block.mechanism .scaffold-title { color: #166534; }
.scaffold-block.outcome .scaffold-title { color: #b45309; }
.scaffold-block.trap .scaffold-title { color: #b91c1c; }
.scaffold-text { font-size: 0.95rem; color: #334155; }
.visual-container {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 1.5rem;
  margin: 1.5rem 0;
}
.visual-title { font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 1rem; }
.text-twin {
  background: #f8fafc;
  border-left: 3px solid #64748b;
  padding: 1rem 1.25rem;
  font-size: 0.9rem;
  color: #475569;
  margin: 1rem 0;
  border-radius: 0 6px 6px 0;
}
.sketch-card {
  background: #fafaf9;
  border: 1px dashed #d6d3d1;
  padding: 1.25rem;
  border-radius: 6px;
  margin: 1rem 0;
  font-size: 0.9rem;
  color: #44403c;
}
.sketch-title { font-weight: 700; color: #292524; margin-bottom: 0.5rem; }
.qa-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 1.25rem;
  margin-top: 1rem;
}
.qa-badge {
  display: inline-block;
  padding: 0.2rem 0.5rem;
  font-size: 0.7rem;
  font-weight: 800;
  border-radius: 4px;
  background: #f1f5f9;
  color: #475569;
  margin-bottom: 0.5rem;
}
.qa-q { font-weight: 700; color: #0f172a; margin-bottom: 0.5rem; font-size: 0.95rem; }
.qa-a { font-size: 0.9rem; color: #334155; line-height: 1.6; }
</style>
</head>
<body>

<header class="header-bar">
  <div class="brand">StudyForge Sovereign Polity</div>
  <nav class="nav-links">
    <a href="../blueprint-studio.html">Blueprint Studio</a>
    <a href="05-union-and-territory.html">Chapter 05</a>
    <a href="06-citizenship.html" style="color: #2563eb;">Chapter 06</a>
    <a href="07-fundamental-rights.html">Chapter 07</a>
  </nav>
</header>

<main class="container">

  <section class="hero-card">
    <span class="hero-badge">Part II: Constitutional Framework</span>
    <h1 class="hero-title">Chapter 06: Citizenship</h1>
    <p class="hero-desc">Articles 5 to 11 and the Citizenship Act 1955 establish a single, unified national citizenship. Explore the original 1950 commencement categories, the 5 acquisition and 3 loss modes, OCI cards, and the statutory contours of the CAA 2019.</p>
  </section>

  <!-- STATION 1 -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 06.1 - Constitutional Status</div>
      <h2 class="station-title">Articles 5 to 11: Citizenship at Commencement</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">The partition of 1947 displaced over 15 million people. The Constituent Assembly needed immediate rules to determine citizenship on 26 January 1950 without permanently binding future generations to rigid constitutional codes.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Articles 5 to 8 created four categories: domicile in India (Art 5), migrants from Pakistan (Art 6 with 19 July 1948 permit cut-off), returnees from Pakistan (Art 7), and persons of Indian origin abroad (Art 8). Article 9 barred dual citizenship, while Article 11 gave Parliament plenary law-making power.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Established single national citizenship, preventing states from creating discriminatory provincial citizenships (Pradeep Jain 1984), and empowering Parliament to enact the Citizenship Act 1955.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Articles 5 to 8 applied only on 26 January 1950. Anyone acquiring citizenship today is governed by the Citizenship Act 1955, not by Articles 5 to 8.</div>
      </div>
    </div>

    <div class="visual-container">
      <div class="visual-title">Recommended Visual: Four Inflow Streams into Indian Citizenship (26 January 1950)</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 280" width="100%">
        <rect width="1100" height="280" fill="#f8fafc" rx="10"/>
        <!-- Stream 1 -->
        <rect x="30" y="40" width="230" height="150" rx="8" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
        <text x="145" y="70" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#1e40af">Art 5: Domicile</text>
        <text x="145" y="100" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Permanent home in India</text>
        <text x="145" y="120" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">+ Born in India, OR</text>
        <text x="145" y="140" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">parent born, OR 5 yr stay</text>

        <!-- Stream 2 -->
        <rect x="290" y="40" width="240" height="150" rx="8" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
        <text x="410" y="70" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#166534">Art 6: Pakistan Migrant</text>
        <text x="410" y="100" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Pre-19 July 1948: Auto</text>
        <text x="410" y="120" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Post-19 July 1948:</text>
        <text x="410" y="140" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">6 mo stay + registration</text>

        <!-- Stream 3 -->
        <rect x="560" y="40" width="240" height="150" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
        <text x="680" y="70" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#b45309">Art 7: Returned Migrant</text>
        <text x="680" y="100" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Migrated after 1 Mar 1947,</text>
        <text x="680" y="120" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">but returned under permit</text>
        <text x="680" y="140" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">for permanent return</text>

        <!-- Stream 4 -->
        <rect x="830" y="40" width="240" height="150" rx="8" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
        <text x="950" y="70" text-anchor="middle" font-family="system-ui" font-size="14" font-weight="700" fill="#7e22ce">Art 8: PIO Abroad</text>
        <text x="950" y="100" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Roots in undivided India</text>
        <text x="950" y="120" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Living outside India</text>
        <text x="950" y="140" text-anchor="middle" font-family="system-ui" font-size="12" fill="#334155">Registered by Embassy</text>

        <!-- Foundation -->
        <rect x="30" y="210" width="1040" height="50" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>
        <text x="550" y="240" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">Article 9: No Dual Citizenship | Article 11: Parliament Holds Plenary Power</text>
      </svg>
    </div>

    <div class="text-twin">
      <strong>Accessible Text Twin:</strong> On 26 January 1950, citizenship was granted through four distinct channels. Article 5 granted citizenship based on domicile plus birth, parentage, or 5-year residence. Article 6 granted citizenship to Pakistan migrants, setting 19 July 1948 as the permit date for mandatory registration. Article 7 addressed individuals who moved to Pakistan after 1 March 1947 but returned under permanent resettlement permits. Article 8 granted citizenship to overseas Indians through diplomatic registration. Article 9 strictly forbade dual citizenship, and Article 11 gave Parliament sovereign authority to enact future citizenship laws.
    </div>

    <div class="qa-card">
      <span class="qa-badge">3-Marker Model Answer</span>
      <div class="qa-q">What is the constitutional mandate of Article 9?</div>
      <div class="qa-a">Article 9 declares that any person who voluntarily acquires foreign citizenship automatically loses Indian citizenship. It establishes single citizenship and forbids dual nationality.</div>
    </div>
  </article>

  <!-- STATION 2 -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 06.2 - Statutory Regime</div>
      <h2 class="station-title">Citizenship Act 1955, Loss Modes &amp; CAA 2019</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">To regulate nationality post-1950, Parliament needed a comprehensive code covering birth, descent, naturalization, and loss, with modern amendments addressing illegal migration and persecuted regional minorities.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">The Citizenship Act 1955 provides 5 modes of acquisition (Birth, Descent, Registration, Naturalisation, Incorporation) and 3 modes of loss (Renunciation, Termination, Deprivation). The CAA 2019 fast-tracks naturalization for 6 persecuted minority communities from Pakistan, Bangladesh, and Afghanistan who entered on or before 31 December 2014.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Created a structured legal system protecting national security while offering the OCI scheme for the diaspora and targeted naturalization for persecuted regional minorities.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">CAA 2019 does NOT apply uniformly across India: tribal areas in Assam, Meghalaya, Tripura, and Mizoram under the 6th Schedule and states requiring Inner Line Permits (Arunachal Pradesh, Nagaland, Mizoram, Manipur) are exempted.</div>
      </div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">5-Marker Model Answer</span>
      <div class="qa-q">Mention the three modes of losing Indian citizenship under the Citizenship Act 1955.</div>
      <div class="qa-a">
        Under the Citizenship Act 1955, citizenship can be lost in three ways: (1) Renunciation: voluntary declaration by an adult citizen, causing their minor children to also lose citizenship; (2) Termination: automatic termination by operation of law upon voluntarily acquiring the citizenship of another country; (3) Deprivation: compulsory revocation by the Central Government for fraud, disloyalty to the Constitution, or trading with an enemy during wartime.
      </div>
    </div>
  </article>

</main>
</body>
</html>
"""

# Write Chapter 05 production files
with open("subjects/polity/02-production/05-union-and-territory.html", "w", encoding="utf-8") as f:
    f.write(ch05_html)

shutil.copyfile("subjects/polity/02-production/05-union-and-territory.html", "polity/book/05-union-and-territory.html")
print("Chapter 05 Production HTML compiled!")

# Write Chapter 06 production files
with open("subjects/polity/02-production/06-citizenship.html", "w", encoding="utf-8") as f:
    f.write(ch06_html)

shutil.copyfile("subjects/polity/02-production/06-citizenship.html", "polity/book/06-citizenship.html")
print("Chapter 06 Production HTML compiled!")

