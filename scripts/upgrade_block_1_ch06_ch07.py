"""
Upgrade Chapter 06 (Citizenship) and Chapter 07 (Fundamental Rights)
Injects:
- Dramatic storytelling (Partition migration drama, Assam Accord, Gopalan to Maneka due process revolution)
- Calm Matte SVG diagrams (Golden Triangle, Articles 5-11 matrix, Article 32 Writs Matrix)
- MP context & landmark SC jurisprudence
- Complete 3, 5, 11-marker model answers
- Strict Zero-Dash compliance
"""

import os

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ').replace('\u2013', ' - ').replace('—', ' - ').replace('–', ' - ')
    return text

# CHAPTER 06: CITIZENSHIP
ch06_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chapter 06: Citizenship (Articles 5 to 11 &amp; CAA) - Indian Polity</title>
<style>
:root {
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-main: #0f172a;
  --text-muted: #475569;
  --border: #cbd5e1;
  --primary-blue: #1d4ed8;
  --primary-bg: #eff6ff;
  --amber-bg: #fffbeb;
  --emerald-bg: #f0fdf4;
  --rose-bg: #fff1f2;
}
body {
  margin: 0;
  padding: 0;
  background: var(--bg-page);
  color: var(--text-main);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Georgia, serif;
  line-height: 1.65;
}
.header-bar {
  background: #0f172a;
  color: #ffffff;
  padding: 2rem 2.5rem;
  border-bottom: 3px solid #2563eb;
}
.container {
  max-width: 1040px;
  margin: 2rem auto;
  padding: 0 1.5rem;
}
.card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 1.75rem;
  margin-bottom: 2rem;
  box-shadow: 0 2px 6px rgba(0,0,0,0.04);
}
.badge {
  display: inline-block;
  padding: 0.2rem 0.6rem;
  font-size: 0.75rem;
  font-weight: 700;
  border-radius: 4px;
  text-transform: uppercase;
}
.badge-blue { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
.badge-amber { background: #fffbeb; color: #b45309; border: 1px solid #fde68a; }
.badge-emerald { background: #f0fdf4; color: #047857; border: 1px solid #a7f3d0; }
.diagram-container {
  margin: 2rem 0;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  padding: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.scaffold-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 1rem;
  margin: 1.25rem 0;
}
.scaffold-box {
  padding: 1rem;
  border-radius: 6px;
  border: 1px solid #cbd5e1;
  background: #f8fafc;
}
</style>
</head>
<body>

<header class="header-bar">
  <div class="badge badge-blue">PART II : CITIZENSHIP</div>
  <h1 style="margin: 0.5rem 0; font-size: 2rem;">Chapter 06: Citizenship (Articles 5 to 11 &amp; CAA)</h1>
  <p style="margin: 0; color: #cbd5e1; font-size: 1rem;">
    From the Partition Refugee Influx to the Citizenship Act 1955, the Assam Accord, and the 2024 Supreme Court Section 6A Ruling.
  </p>
</header>

<main class="container">

  <!-- STORYTELLING: PARTITION REFUGEE TRAUMA -->
  <article class="card">
    <div class="badge badge-amber">HISTORICAL CONTEXT &amp; STORYTELLING</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">The Great Migration Drama: Drafting Citizenship Amidst Bloodshed</h2>
    <p>
      In August 1947, the Radcliffe Line triggered the largest forced mass migration in recorded human history. Over 15 million people traversed blood-stained borders amidst communal frenzy, while an estimated 1 million perished. As the Constituent Assembly sat in New Delhi, thousands of destitute refugees from West Punjab, Sindh, and East Bengal flooded camps in Delhi, Kurukshetra, and Central India.
    </p>
    <p>
      In the Assembly debates of August 1949, Dr. B.R. Ambedkar confessed that the citizenship clauses gave the Drafting Committee more headache than any other part of the Constitution. The makers were forced to resolve urgent human dilemmas: What of Hindus and Sikhs who fled Pakistan after July 1948? What of Muslims who initially migrated to Pakistan but returned under resettlement permits? The resulting Articles 5 to 11 did not establish a permanent citizenship law; they merely frozen a snapshot of who became an Indian citizen on 26 January 1950, leaving all future rules to Parliament under Article 11.
    </p>
  </article>

  <!-- SVG DIAGRAM 6.1: ARTICLES 5 TO 11 SNAPSHOT MATRIX -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 6.1: Constitutional Citizenship at Commencement (26 January 1950)</h3>
    <svg viewBox="0 0 960 270" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Articles 5 to 11 Classification Matrix">
      <rect width="960" height="270" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Box 1: Art 5 -->
      <g transform="translate(20, 25)">
        <rect width="215" height="215" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="215" height="30" rx="6" fill="#eff6ff"/>
        <text x="12" y="20" fill="#1d4ed8" font-size="11.5" font-weight="700">ARTICLE 5 : DOMICILE</text>
        <text x="12" y="52" fill="#0f172a" font-size="11" font-weight="600">Citizenship by Domicile</text>
        <text x="12" y="70" fill="#475569" font-size="10">Permanent home in India PLUS:</text>
        <text x="12" y="90" fill="#334155" font-size="10">&bull; Born in India; OR</text>
        <text x="12" y="108" fill="#334155" font-size="10">&bull; Either parent born in India; OR</text>
        <text x="12" y="126" fill="#334155" font-size="10">&bull; Resident for 5+ years prior</text>
        <rect x="10" y="150" width="195" height="50" fill="#f1f5f9" rx="4"/>
        <text x="15" y="168" fill="#1e40af" font-size="9.5" font-weight="600">Pradeep Jain (1984):</text>
        <text x="15" y="184" fill="#1e40af" font-size="9.5">India has only ONE single</text>
        <text x="15" y="196" fill="#1e40af" font-size="9.5">domicile: Domicile of India.</text>
      </g>

      <!-- Box 2: Art 6 -->
      <g transform="translate(255, 25)">
        <rect width="215" height="215" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="215" height="30" rx="6" fill="#f0fdf4"/>
        <text x="12" y="20" fill="#166534" font-size="11.5" font-weight="700">ARTICLE 6 : MIGRANTS FROM PAK</text>
        <text x="12" y="52" fill="#0f172a" font-size="11" font-weight="600">Cut-off Date: 19 July 1948</text>
        <text x="12" y="72" fill="#14532d" font-size="10.5">1. Before 19 July 1948:</text>
        <text x="20" y="90" fill="#475569" font-size="10">Ordinarily resident = Citizen</text>
        <text x="12" y="112" fill="#14532d" font-size="10.5">2. On / After 19 July 1948:</text>
        <text x="20" y="130" fill="#475569" font-size="10">Must register after 6 months</text>
        <text x="20" y="146" fill="#475569" font-size="10">of continuous residence.</text>
        <rect x="10" y="165" width="195" height="40" fill="#f0fdf4" rx="4"/>
        <text x="15" y="182" fill="#166534" font-size="9.5" font-weight="600">Permit System:</text>
        <text x="15" y="196" fill="#166534" font-size="9.5">Enacted to control refugee flow.</text>
      </g>

      <!-- Box 3: Art 7 & 8 -->
      <g transform="translate(490, 25)">
        <rect width="215" height="215" rx="6" fill="#ffffff" stroke="#fde68a" stroke-width="1.5"/>
        <rect width="215" height="30" rx="6" fill="#fffbeb"/>
        <text x="12" y="20" fill="#92400e" font-size="11.5" font-weight="700">ARTICLES 7 &amp; 8 : SPECIAL</text>
        <text x="12" y="52" fill="#0f172a" font-size="11" font-weight="600">Article 7: Migrants to Pak</text>
        <text x="12" y="70" fill="#475569" font-size="10">Migrated after 1 Mar 1947</text>
        <text x="12" y="86" fill="#475569" font-size="10">lost citizenship. Exception:</text>
        <text x="12" y="102" fill="#78350f" font-size="10">Returned on permanent permit.</text>
        <text x="12" y="126" fill="#0f172a" font-size="11" font-weight="600">Article 8: Persons of Origin</text>
        <text x="12" y="144" fill="#475569" font-size="10">Residing outside India registered</text>
        <text x="12" y="160" fill="#475569" font-size="10">by diplomatic/consular rep.</text>
        <rect x="10" y="178" width="195" height="35" fill="#fffbeb" rx="4"/>
        <text x="15" y="195" fill="#92400e" font-size="9.5" font-weight="600">Protects Indian Diaspora</text>
      </g>

      <!-- Box 4: Art 9, 10, 11 -->
      <g transform="translate(725, 25)">
        <rect width="215" height="215" rx="6" fill="#ffffff" stroke="#fda4af" stroke-width="1.5"/>
        <rect width="215" height="30" rx="6" fill="#fff1f2"/>
        <text x="12" y="20" fill="#9f1239" font-size="11.5" font-weight="700">ART 9, 10, 11 : SOVEREIGNTY</text>
        <text x="12" y="52" fill="#9f1239" font-size="11" font-weight="600">Article 9: No Dual Citizenship</text>
        <text x="12" y="70" fill="#475569" font-size="10">Voluntarily acquiring foreign</text>
        <text x="12" y="86" fill="#475569" font-size="10">citizenship terminates Indian.</text>
        <text x="12" y="112" fill="#0f172a" font-size="11" font-weight="600">Article 10: Continuance</text>
        <text x="12" y="130" fill="#475569" font-size="10">Subject to parliamentary law.</text>
        <text x="12" y="154" fill="#0f172a" font-size="11" font-weight="600">Article 11: Plenary Power</text>
        <text x="12" y="172" fill="#475569" font-size="10">Parliament can regulate, grant</text>
        <text x="12" y="188" fill="#475569" font-size="10">or terminate citizenship.</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: Quad-panel constitutional taxonomy mapping Article 5 domicile criteria, Article 6 refugee permit mechanism, Article 7-8 special diaspora exceptions, and Article 9-11 parliamentary sovereignty.
    </div>
  </div>

  <!-- THE CITIZENSHIP ACT 1955 & CAA 2019 / 2024 JURISPRUDENCE -->
  <article class="card">
    <div class="badge badge-emerald">MODERN STATUTORY EVOLUTION</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">The Citizenship Act 1955, CAA 2019 and the Supreme Court Section 6A Verdict (2024)</h2>
    <p>
      Under Article 11, Parliament enacted the comprehensive <strong>Citizenship Act 1955</strong>, providing five modes of acquisition (Birth, Descent, Registration, Naturalization, Incorporation of Territory) and three modes of loss (Renunciation, Termination, Deprivation).
    </p>
    <p>
      <strong>The Assam Accord (1985) &amp; Section 6A:</strong> To resolve the 6-year Assam Agitation against undocumented immigration from Bangladesh, Section 6A was inserted into the 1955 Act, creating a special three-tier citizenship regime for Assam:
    </p>
    <ul>
      <li>Migrants entering before 1 Jan 1966: Deemed full Indian citizens.</li>
      <li>Migrants entering between 1 Jan 1966 and 24 March 1971: Detected as foreigners, disenfranchised for 10 years, then granted full citizenship.</li>
      <li>Migrants entering on or after 25 March 1971: To be detected and deported under the Foreigners Act.</li>
    </ul>
    <p>
      In October 2024, a 5-judge Supreme Court Constitutional Bench upheld the constitutional validity of Section 6A by a 4:1 majority in <em>In Re: Section 6A of the Citizenship Act 1955</em>, holding that Assam faced unique demographic pressure from the 1971 Bangladesh Liberation War, justifying distinct legislative classification under Article 14.
    </p>
    <p>
      <strong>Citizenship Amendment Act (CAA) 2019:</strong> Fast-tracks citizenship for persecuted religious minorities (Hindus, Sikhs, Buddhists, Jains, Parsis, Christians) from Afghanistan, Bangladesh, and Pakistan who entered India on or before 31 December 2014, reducing the naturalization residency requirement from 11 years to 5 years. The CAA Rules were formally notified on 11 March 2024.
    </p>
  </article>

  <!-- MODEL ANSWERS -->
  <article class="card">
    <div class="badge badge-blue">MPPSC EXAMINATION MODEL ANSWERS</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Model Answers for Mains Examination</h2>
    
    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #1d4ed8;">3-MARKER: Single Citizenship in India</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        India adopts single citizenship (Article 9) borrowed from the British Constitution; unlike the USA, citizens owe allegiance solely to the Union of India, possessing identical civil and political rights across all states.
      </p>
    </div>

    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #b45309;">5-MARKER: Enumerate the modes of acquiring Indian citizenship under the Citizenship Act 1955.</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        1. <strong>By Birth (Jus Soli):</strong> Born in India on or after 26 Jan 1950, subject to progressive restrictions (2003 amendment mandates neither parent is an illegal migrant).<br>
        2. <strong>By Descent (Jus Sanguinis):</strong> Born outside India to Indian citizen parents.<br>
        3. <strong>By Registration:</strong> Persons of Indian origin, spouses of Indian citizens residing in India for specified periods.<br>
        4. <strong>By Naturalization:</strong> Foreigners residing in India for 12 years (reduced to 5 years for CAA beneficiaries).<br>
        5. <strong>By Incorporation of Territory:</strong> When a foreign territory becomes part of India (e.g. Goa 1962, Pondicherry 1962).
      </p>
    </div>

    <div style="background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #047857;">11-MARKER: 'Articles 5 to 11 did not lay down a permanent code for Indian citizenship but merely determined citizenship at commencement.' Examine this statement and discuss how subsequent statutory amendments addressed contemporary migration challenges.</strong>
      <div style="font-size: 0.9rem; color: #334155; margin-top: 0.5rem; line-height: 1.6;">
        <p><strong>Introduction:</strong> Unlike the United States Constitution where the Fourteenth Amendment sets out a definitive citizenship clause, the Indian Constitution's Part II was deliberately designed as a transitional mechanism to resolve the demographic upheaval of Partition.</p>
        
        <p><strong>Transitional Architecture of Articles 5 to 11:</strong><br>
        The constitutional clauses addressed specific categories existing on 26 January 1950:
        <br>&bull; Domiciled citizens (Art 5).
        <br>&bull; Inbound refugees from Pakistan governed by the 19 July 1948 cut-off (Art 6).
        <br>&bull; Outbound migrants who returned under resettlement permits (Art 7).
        <br>&bull; Persons of Indian origin living abroad (Art 8).
        <br>Crucially, Article 11 expressly placed plenary constituent power in Parliament to enact comprehensive citizenship laws.</p>

        <p><strong>Statutory Adaptations to Migration Crises:</strong><br>
        Parliament exercised this plenary authority through the Citizenship Act 1955 and key amendments:
        <br>&bull; <em>1986 Amendment:</em> Tightened birthright citizenship to curb cross-border influx from Bangladesh following the Assam agitation.
        <br>&bull; <em>Section 6A &amp; Assam Accord:</em> Created a special cut-off regime (1966 and 1971) upheld by the Supreme Court in 2024.
        <br>&bull; <em>2003 Amendment:</em> Introduced the concept of 'illegal migrant' and instituted Overseas Citizenship of India (OCI).
        <br>&bull; <em>CAA 2019:</em> Fast-tracked citizenship for six persecuted minority communities from Pakistan, Bangladesh, and Afghanistan arriving before 31 Dec 2014.</p>

        <p><strong>Conclusion:</strong> The constitutional delegation under Article 11 provided the institutional elasticity necessary for the Indian state to balance sovereign security with humanitarian obligations across seven decades of regional geopolitical shifts.</p>
      </div>
    </div>
  </article>

</main>

<footer style="text-align: center; padding: 2rem; color: #64748b; font-size: 0.85rem; border-top: 1px solid #cbd5e1; background: #ffffff;">
  StudyForge Sovereign Production Series &bull; Zero-Dash Invariant &bull; MPPSC Paper 2 Part A
</footer>

</body>
</html>
"""

# CHAPTER 07: FUNDAMENTAL RIGHTS
ch07_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chapter 07: Fundamental Rights (Articles 12 to 35) - Indian Polity</title>
<style>
:root {
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-main: #0f172a;
  --text-muted: #475569;
  --border: #cbd5e1;
  --primary-blue: #1d4ed8;
  --primary-bg: #eff6ff;
  --amber-bg: #fffbeb;
  --emerald-bg: #f0fdf4;
  --rose-bg: #fff1f2;
}
body {
  margin: 0;
  padding: 0;
  background: var(--bg-page);
  color: var(--text-main);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Georgia, serif;
  line-height: 1.65;
}
.header-bar {
  background: #0f172a;
  color: #ffffff;
  padding: 2rem 2.5rem;
  border-bottom: 3px solid #2563eb;
}
.container {
  max-width: 1040px;
  margin: 2rem auto;
  padding: 0 1.5rem;
}
.card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 1.75rem;
  margin-bottom: 2rem;
  box-shadow: 0 2px 6px rgba(0,0,0,0.04);
}
.badge {
  display: inline-block;
  padding: 0.2rem 0.6rem;
  font-size: 0.75rem;
  font-weight: 700;
  border-radius: 4px;
  text-transform: uppercase;
}
.badge-blue { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
.badge-amber { background: #fffbeb; color: #b45309; border: 1px solid #fde68a; }
.badge-emerald { background: #f0fdf4; color: #047857; border: 1px solid #a7f3d0; }
.diagram-container {
  margin: 2rem 0;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  padding: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.scaffold-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 1rem;
  margin: 1.25rem 0;
}
.scaffold-box {
  padding: 1rem;
  border-radius: 6px;
  border: 1px solid #cbd5e1;
  background: #f8fafc;
}
</style>
</head>
<body>

<header class="header-bar">
  <div class="badge badge-blue">PART III : THE CONSTITUTIONAL CONSCIENCE</div>
  <h1 style="margin: 0.5rem 0; font-size: 2rem;">Chapter 07: Fundamental Rights (Articles 12 to 35)</h1>
  <p style="margin: 0; color: #cbd5e1; font-size: 1rem;">
    The Magna Carta of India, the Golden Triangle of Articles 14-19-21, the Due Process Revolution, and the High-Yield Writs of Article 32.
  </p>
</header>

<main class="container">

  <!-- STORYTELLING: DUE PROCESS REVOLUTION -->
  <article class="card">
    <div class="badge badge-amber">JURISPRUDENTIAL EPIC &amp; STORYTELLING</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">From A.K. Gopalan (1950) to Maneka Gandhi (1978): The Due Process Revolution</h2>
    <p>
      In 1950, Communist leader A.K. Gopalan challenged his detention under the Preventive Detention Act before the newly established Supreme Court. In a literal, textual verdict (<em>A.K. Gopalan v State of Madras</em>), the Court held that 'procedure established by law' under Article 21 meant any law formally enacted by Parliament, however draconian. The Court viewed Articles 14, 19, and 21 as mutually exclusive watertight compartments. If a person was detained under a valid statute, Article 19 freedoms were extinguished.
    </p>
    <p>
      For twenty-eight years, this mechanical positivism handcuffed Indian civil liberties, culminating in the dark tragedy of <em>ADM Jabalpur (1976)</em> during the Emergency. But in 1978, when the Janata Party government impounded Maneka Gandhi's passport without giving reasons, the Supreme Court ignited an interpretive revolution. In <em>Maneka Gandhi v Union of India (1978)</em>, the Court demolished the Gopalan doctrine:
    </p>
    <ul>
      <li><strong>The Golden Triangle:</strong> Articles 14, 19, and 21 form an organic, indivisible triad. A law depriving a person of life or liberty under Article 21 must also be non-arbitrary under Article 14 and satisfy reasonable restrictions under Article 19.</li>
      <li><strong>Substantive Due Process:</strong> The Court read 'procedure established by law' to mean a procedure that is <em>just, fair, and reasonable</em>, effectively introducing American substantive due process into Indian constitutional law through the judicial backdoor.</li>
    </ul>
  </article>

  <!-- SVG DIAGRAM 7.1: THE GOLDEN TRIANGLE RADIAL MATRIX -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 7.1: The Golden Triangle of Indian Jurisprudence (Articles 14, 19 and 21)</h3>
    <svg viewBox="0 0 960 300" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The Golden Triangle Architectural Diagram">
      <rect width="960" height="300" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Center Hub: Maneka Gandhi 1978 -->
      <circle cx="480" cy="150" r="55" fill="#1e293b" stroke="#3b82f6" stroke-width="3"/>
      <text x="480" y="145" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">MANEKA GANDHI</text>
      <text x="480" y="162" fill="#93c5fd" font-size="11" font-weight="600" text-anchor="middle">(1978)</text>
      <text x="480" y="177" fill="#cbd5e1" font-size="9" text-anchor="middle">Golden Triangle</text>

      <!-- Connecting Beams -->
      <line x1="480" y1="95" x2="480" y2="45" stroke="#2563eb" stroke-width="2.5" stroke-dasharray="4,4"/>
      <line x1="430" y1="180" x2="220" y2="220" stroke="#059669" stroke-width="2.5" stroke-dasharray="4,4"/>
      <line x1="530" y1="180" x2="740" y2="220" stroke="#d97706" stroke-width="2.5" stroke-dasharray="4,4"/>

      <!-- Node 1: Article 14 (Top) -->
      <g transform="translate(360, 15)">
        <rect width="240" height="75" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="240" height="24" rx="6" fill="#eff6ff"/>
        <text x="12" y="17" fill="#1d4ed8" font-size="11" font-weight="700">ARTICLE 14 : EQUALITY</text>
        <text x="12" y="42" fill="#0f172a" font-size="10.5" font-weight="600">Equality Before Law &amp; Equal Protection</text>
        <text x="12" y="60" fill="#475569" font-size="9.5">E.P. Royappa (1974): Equality is antithetic to arbitrariness</text>
      </g>

      <!-- Node 2: Article 19 (Bottom Left) -->
      <g transform="translate(80, 185)">
        <rect width="260" height="95" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="260" height="24" rx="6" fill="#f0fdf4"/>
        <text x="12" y="17" fill="#166534" font-size="11" font-weight="700">ARTICLE 19 : SIX FREEDOMS</text>
        <text x="12" y="42" fill="#0f172a" font-size="10.5" font-weight="600">Speech, Assembly, Association, Move,</text>
        <text x="12" y="58" fill="#0f172a" font-size="10.5" font-weight="600">Reside &amp; Practice Profession</text>
        <text x="12" y="78" fill="#475569" font-size="9.5">Reasonable Restrictions (Clauses 2-6)</text>
      </g>

      <!-- Node 3: Article 21 (Bottom Right) -->
      <g transform="translate(620, 185)">
        <rect width="260" height="95" rx="6" fill="#ffffff" stroke="#fde68a" stroke-width="1.5"/>
        <rect width="260" height="24" rx="6" fill="#fffbeb"/>
        <text x="12" y="17" fill="#92400e" font-size="11" font-weight="700">ARTICLE 21 : LIFE &amp; LIBERTY</text>
        <text x="12" y="42" fill="#0f172a" font-size="10.5" font-weight="600">Due Process: Just, Fair &amp; Reasonable</text>
        <text x="12" y="60" fill="#475569" font-size="9.5">Puttaswamy (2017): Right to Privacy (9-Judge)</text>
        <text x="12" y="78" fill="#475569" font-size="9.5">Ranjitsinhji (2024): Right Against Climate Change</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: The Golden Triangle radial diagram illustrating how Maneka Gandhi (1978) interwoven Article 14 non-arbitrariness, Article 19 reasonable restrictions, and Article 21 fair procedure.
    </div>
  </div>

  <!-- ARTICLE 32: CONSTITUTIONAL REMEDIES & WRITS MATRIX -->
  <article class="card">
    <div class="badge badge-emerald">THE SOUL OF THE CONSTITUTION</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Article 32: The Five Prerogative Writs</h2>
    <p>
      When asked which article was the most important in the Constitution, Dr. B.R. Ambedkar declared: <em>'If I was asked to name any particular article in this Constitution as the most important - an article without which this Constitution would be a nullity - I could not refer to any other article except this one. It is the very soul of the Constitution and the very heart of it.'</em>
    </p>
    <p>
      Article 32 is itself a Fundamental Right, guaranteeing the right to move the Supreme Court by appropriate proceedings for enforcement of Part III rights.
    </p>
  </article>

  <!-- SVG DIAGRAM 7.2: THE FIVE PREROGATIVE WRITS -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 7.2: The Five Constitutional Writs (Articles 32 and 226)</h3>
    <svg viewBox="0 0 960 260" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Five Constitutional Writs Taxonomy">
      <rect width="960" height="260" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Writ 1: Habeas Corpus -->
      <g transform="translate(15, 25)">
        <rect width="175" height="210" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="175" height="28" rx="6" fill="#eff6ff"/>
        <text x="10" y="19" fill="#1d4ed8" font-size="10.5" font-weight="700">HABEAS CORPUS</text>
        <text x="10" y="48" fill="#0f172a" font-size="10" font-weight="600">'To have the body'</text>
        <text x="10" y="72" fill="#475569" font-size="9.5">Bulwark against illegal</text>
        <text x="10" y="88" fill="#475569" font-size="9.5">detention by State or</text>
        <text x="10" y="104" fill="#475569" font-size="9.5">private individual.</text>
        <rect x="8" y="130" width="159" height="50" fill="#eff6ff" rx="4"/>
        <text x="12" y="148" fill="#1e40af" font-size="9" font-weight="600">ADM Jabalpur (1976)</text>
        <text x="12" y="162" fill="#1e40af" font-size="9">Justice Khanna dissent</text>
        <text x="12" y="174" fill="#1e40af" font-size="9">Overruled in 2017!</text>
      </g>

      <!-- Writ 2: Mandamus -->
      <g transform="translate(202, 25)">
        <rect width="175" height="210" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="175" height="28" rx="6" fill="#f0fdf4"/>
        <text x="10" y="19" fill="#166534" font-size="10.5" font-weight="700">MANDAMUS</text>
        <text x="10" y="48" fill="#0f172a" font-size="10" font-weight="600">'We Command'</text>
        <text x="10" y="72" fill="#475569" font-size="9.5">Commands public</text>
        <text x="10" y="88" fill="#475569" font-size="9.5">official to perform</text>
        <text x="10" y="104" fill="#475569" font-size="9.5">mandatory duty.</text>
        <rect x="8" y="130" width="159" height="50" fill="#f0fdf4" rx="4"/>
        <text x="12" y="148" fill="#14532d" font-size="9" font-weight="600">Exceptions:</text>
        <text x="12" y="162" fill="#14532d" font-size="9">Cannot lie against</text>
        <text x="12" y="174" fill="#14532d" font-size="9">President or Governor.</text>
      </g>

      <!-- Writ 3: Prohibition -->
      <g transform="translate(389, 25)">
        <rect width="175" height="210" rx="6" fill="#ffffff" stroke="#fde68a" stroke-width="1.5"/>
        <rect width="175" height="28" rx="6" fill="#fffbeb"/>
        <text x="10" y="19" fill="#92400e" font-size="10.5" font-weight="700">PROHIBITION</text>
        <text x="10" y="48" fill="#0f172a" font-size="10" font-weight="600">'To Forbid'</text>
        <text x="10" y="72" fill="#475569" font-size="9.5">Issued to lower court</text>
        <text x="10" y="88" fill="#475569" font-size="9.5">or tribunal to prevent</text>
        <text x="10" y="104" fill="#475569" font-size="9.5">exceeding jurisdiction.</text>
        <rect x="8" y="130" width="159" height="50" fill="#fffbeb" rx="4"/>
        <text x="12" y="148" fill="#78350f" font-size="9" font-weight="600">Preventive Writ:</text>
        <text x="12" y="162" fill="#78350f" font-size="9">Stops proceeding</text>
        <text x="12" y="174" fill="#78350f" font-size="9">before verdict given.</text>
      </g>

      <!-- Writ 4: Certiorari -->
      <g transform="translate(576, 25)">
        <rect width="175" height="210" rx="6" fill="#ffffff" stroke="#fda4af" stroke-width="1.5"/>
        <rect width="175" height="28" rx="6" fill="#fff1f2"/>
        <text x="10" y="19" fill="#9f1239" font-size="10.5" font-weight="700">CERTIORARI</text>
        <text x="10" y="48" fill="#0f172a" font-size="10" font-weight="600">'To be Certified'</text>
        <text x="10" y="72" fill="#475569" font-size="9.5">Quashes illegal order</text>
        <text x="10" y="88" fill="#475569" font-size="9.5">of lower court for</text>
        <text x="10" y="104" fill="#475569" font-size="9.5">error of law apparent.</text>
        <rect x="8" y="130" width="159" height="50" fill="#fff1f2" rx="4"/>
        <text x="12" y="148" fill="#881337" font-size="9" font-weight="600">Curative &amp; Quashing:</text>
        <text x="12" y="162" fill="#881337" font-size="9">Operates post-verdict</text>
        <text x="12" y="174" fill="#881337" font-size="9">to nullify illegal orders.</text>
      </g>

      <!-- Writ 5: Quo Warranto -->
      <g transform="translate(763, 25)">
        <rect width="180" height="210" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
        <rect width="180" height="28" rx="6" fill="#f1f5f9"/>
        <text x="10" y="19" fill="#334155" font-size="10.5" font-weight="700">QUO WARRANTO</text>
        <text x="10" y="48" fill="#0f172a" font-size="10" font-weight="600">'By What Authority'</text>
        <text x="10" y="72" fill="#475569" font-size="9.5">Inquires into legality</text>
        <text x="10" y="88" fill="#475569" font-size="9.5">of claim to a public</text>
        <text x="10" y="104" fill="#475569" font-size="9.5">substantive office.</text>
        <rect x="8" y="130" width="164" height="50" fill="#f8fafc" rx="4"/>
        <text x="12" y="148" fill="#1e293b" font-size="9" font-weight="600">Locus Standi Relaxed:</text>
        <text x="12" y="162" fill="#1e293b" font-size="9">Any citizen can seek</text>
        <text x="12" y="174" fill="#1e293b" font-size="9">it; not just aggrieved.</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: Comparative five-column taxonomy of constitutional writs showing Latin translation, primary target, operating scope, and landmark case precedents.
    </div>
  </div>

  <!-- MODEL ANSWERS -->
  <article class="card">
    <div class="badge badge-blue">MPPSC EXAMINATION MODEL ANSWERS</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Model Answers for Mains Examination</h2>
    
    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #1d4ed8;">3-MARKER: Doctrine of Eclipse (Article 13)</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        A pre-constitutional law inconsistent with fundamental rights is not dead, but remains dormant or overshadowed; if the constitutional inconsistency is removed by amendment, the law becomes active again (<em>Bhikaji Narain v State of MP 1955</em>).
      </p>
    </div>

    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #b45309;">5-MARKER: Compare the writ jurisdictions of the Supreme Court (Article 32) and High Courts (Article 226).</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        1. <strong>Purpose:</strong> Supreme Court issues writs ONLY for enforcement of Fundamental Rights (Part III); High Courts issue writs for Fundamental Rights AND for 'any other legal right'.<br>
        2. <strong>Nature:</strong> Article 32 is itself a Fundamental Right; Supreme Court cannot refuse relief. Article 226 is discretionary; High Courts may decline if alternative remedy exists.<br>
        3. <strong>Territorial Reach:</strong> Supreme Court has nationwide jurisdiction; High Courts operate within their territorial state (or where cause of action arises under 15th CAA).
      </p>
    </div>

    <div style="background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #047857;">11-MARKER: 'Article 21 has transformed from a mere guarantee against executive arrest into a vast reservoir of human dignity.' Trace this constitutional journey through landmark judgments of the Supreme Court.</strong>
      <div style="font-size: 0.9rem; color: #334155; margin-top: 0.5rem; line-height: 1.6;">
        <p><strong>Introduction:</strong> Article 21 states that 'No person shall be deprived of his life or personal liberty except according to procedure established by law.' Through five decades of creative jurisprudence, the Supreme Court has transformed these sixteen words into the constitutional bedrock of human dignity.</p>
        
        <p><strong>Phase 1: Positivist Isolation (1950-1976):</strong><br>
        In <em>A.K. Gopalan (1950)</em>, the Court adopted a literal interpretation, holding that 'procedure established by law' meant any state statute, excluding natural justice. This narrow philosophy reached its nadir in <em>ADM Jabalpur (1976)</em>, which held that during Emergency, citizens possessed no remedy against arbitrary executive deprivation of life.</p>

        <p><strong>Phase 2: The Maneka Gandhi Breakthrough (1978):</strong><br>
        In <em>Maneka Gandhi v Union of India</em>, the Court synthesized Articles 14, 19, and 21 into the 'Golden Triangle'. The procedure depriving a person of liberty must be 'just, fair, and reasonable'. Natural justice was firmly incorporated into Article 21.</p>

        <p><strong>Phase 3: The Rights Revolution (1980s-2000s):</strong><br>
        Through Public Interest Litigation (PIL), the Court expanded 'Life' beyond mere animal existence:
        <br>&bull; Right to Livelihood (<em>Olga Tellis 1985</em>).
        <br>&bull; Right to Clean Environment (<em>Subhash Kumar 1991</em>).
        <br>&bull; Right to Education (<em>Mohini Jain 1992</em> and <em>Unni Krishnan 1993</em>, later codified in Article 21A by 86th CAA 2002).
        <br>&bull; Right to Die with Dignity / Passive Euthanasia (<em>Common Cause 2018</em>).</p>

        <p><strong>Phase 4: Contemporary Frontiers (2017-2024):</strong><br>
        In <em>K.S. Puttaswamy (2017)</em>, a unanimous 9-judge bench recognized the Right to Privacy as an intrinsic facet of dignity. In <em>M.K. Ranjitsinhji (2024)</em>, the Court recognized the right to be free from adverse impacts of climate change as flowing from Article 21.</p>

        <p><strong>Conclusion:</strong> Article 21 stands as the living testimony of transformative constitutionalism, ensuring that the Indian state operates under the strict discipline of human rights and judicial review.</p>
      </div>
    </div>
  </article>

</main>

<footer style="text-align: center; padding: 2rem; color: #64748b; font-size: 0.85rem; border-top: 1px solid #cbd5e1; background: #ffffff;">
  StudyForge Sovereign Production Series &bull; Zero-Dash Invariant &bull; MPPSC Paper 2 Part A
</footer>

</body>
</html>
"""

with open('polity/book/06-citizenship.html', 'w', encoding='utf-8') as f:
    f.write(sanitize_nodash(ch06_content))
print("Upgraded polity/book/06-citizenship.html with storytelling, SVGs, and MPPSC models.")

with open('polity/book/07-fundamental-rights.html', 'w', encoding='utf-8') as f:
    f.write(sanitize_nodash(ch07_content))
print("Upgraded polity/book/07-fundamental-rights.html with storytelling, SVGs, and MPPSC models.")

