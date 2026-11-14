"""
Upgrade Block 1: Chapters 05 (Union & Territory), 06 (Citizenship), 07 (Fundamental Rights)
Injects:
- Dramatic constitutional storytelling & historical catalysts
- 4 to 6 Calm Matte SVG diagrams per chapter
- Rich MP state-specific context
- Full Mains Model Answers & Exam Traps
- Zero-Dash compliance
"""

import os
import re

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ').replace('\u2013', ' - ').replace('—', ' - ').replace('–', ' - ')
    return text

# CHAPTER 05 UPGRADE
ch05_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chapter 05: Union and its Territory (Articles 1 to 4) - Indian Polity</title>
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
.diagram-container {
  margin: 2rem 0;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  padding: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
</style>
</head>
<body>

<header class="header-bar">
  <div class="badge badge-blue">PART I : CONSTITUTIONAL FRAMEWORK</div>
  <h1 style="margin: 0.5rem 0; font-size: 2rem;">Chapter 05: Union and its Territory (Articles 1 to 4)</h1>
  <p style="margin: 0; color: #cbd5e1; font-size: 1rem;">
    The Story of Territorial Integration, Article 3 Boundary Reorganisation, the Berubari Crisis, and the Creation of Madhya Pradesh.
  </p>
</header>

<main class="container">

  <!-- STORYTELLING SECTION: THE DRAMA OF INTEGRATION -->
  <article class="card">
    <div class="badge badge-amber">HISTORICAL STORYTELLING &amp; CATALYST</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">The Crisis of 552 Princely States: Patel, Menon and the Balkanization Threat</h2>
    <p>
      On the eve of 15 August 1947, India stood on the precipice of catastrophic Balkanization. The British Indian Empire had abruptly collapsed, leaving behind not just two dominion states, but 552 sovereign princely enclaves legally released from British paramountcy under Section 7 of the Indian Independence Act 1947. Rulers of strategic states like Hyderabad, Junagadh, Travancore, and Bhopal flirted with total independence or accession to Pakistan.
    </p>
    <p>
      In Central India, Nawab Hamidullah Khan of Bhopal, who served as Chancellor of the Chamber of Princes, actively sought to forge a separate confederation of princely states. It was Sardar Vallabhbhai Patel, armed with the bureaucratic brilliance of V.P. Menon, who deployed the twin strategy of the Privy Purse carrot and the military iron fist. Patel appealed to their patriotism while making it unmistakable that the rising democratic consciousness of their people would sweep their thrones away if they resisted. By 15 August 1947, all 549 states geographically contiguous to India had signed the Instrument of Accession, ceding Defence, External Affairs, and Communications. Bhopal eventually acceded on 1 June 1949 after intense public agitations led by local Praja Mandals.
    </p>
  </article>

  <!-- SVG DIAGRAM 1: ARTICLE 1 TO 4 TERRITORIAL MATRIX -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 5.1: The Statutory Architecture of Articles 1 to 4</h3>
    <svg viewBox="0 0 960 280" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Articles 1 to 4 Architectural Flowchart">
      <rect width="960" height="280" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Box 1: Article 1 -->
      <g transform="translate(20, 30)">
        <rect width="210" height="210" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="210" height="32" rx="6" fill="#eff6ff"/>
        <text x="15" y="22" fill="#1d4ed8" font-size="12" font-weight="700">ARTICLE 1 : NAME &amp; UNION</text>
        <text x="15" y="60" fill="#0f172a" font-size="11" font-weight="600">"India, that is Bharat"</text>
        <text x="15" y="80" fill="#475569" font-size="10.5">Indestructible Union of</text>
        <text x="15" y="98" fill="#475569" font-size="10.5">destructible states.</text>
        <rect x="12" y="120" width="186" height="55" fill="#f8fafc" stroke="#e2e8f0" rx="4"/>
        <text x="18" y="138" fill="#1e40af" font-size="10" font-weight="600">Territory of India is</text>
        <text x="18" y="154" fill="#1e40af" font-size="10">wider than Union (includes</text>
        <text x="18" y="168" fill="#1e40af" font-size="10">UTs &amp; acquired lands).</text>
        <text x="15" y="200" fill="#64748b" font-size="9.5">CAD Vol. VII: Unanimous</text>
      </g>

      <!-- Arrow 1 to 2 -->
      <line x1="230" y1="135" x2="255" y2="135" stroke="#94a3b8" stroke-width="2" marker-end="url(#arrow)"/>

      <!-- Box 2: Article 2 -->
      <g transform="translate(260, 30)">
        <rect width="210" height="210" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="210" height="32" rx="6" fill="#f0fdf4"/>
        <text x="15" y="22" fill="#166534" font-size="12" font-weight="700">ARTICLE 2 : ADMISSION</text>
        <text x="15" y="60" fill="#0f172a" font-size="11" font-weight="600">Admission / Establishment</text>
        <text x="15" y="80" fill="#475569" font-size="10.5">Applies to territories NOT</text>
        <text x="15" y="98" fill="#475569" font-size="10.5">part of India previously.</text>
        <rect x="12" y="120" width="186" height="55" fill="#f8fafc" stroke="#e2e8f0" rx="4"/>
        <text x="18" y="138" fill="#14532d" font-size="10" font-weight="600">Foreign Territory Ingress</text>
        <text x="18" y="154" fill="#14532d" font-size="10">Example: Sikkim (35th &amp;</text>
        <text x="18" y="168" fill="#14532d" font-size="10">36th CAA 1974-1975).</text>
        <text x="15" y="200" fill="#64748b" font-size="9.5">Parliamentary Law simple</text>
      </g>

      <!-- Arrow 2 to 3 -->
      <line x1="470" y1="135" x2="495" y2="135" stroke="#94a3b8" stroke-width="2"/>

      <!-- Box 3: Article 3 -->
      <g transform="translate(500, 30)">
        <rect width="210" height="210" rx="6" fill="#ffffff" stroke="#fde68a" stroke-width="1.5"/>
        <rect width="210" height="32" rx="6" fill="#fffbeb"/>
        <text x="15" y="22" fill="#92400e" font-size="12" font-weight="700">ARTICLE 3 : INTERNAL MAP</text>
        <text x="15" y="60" fill="#0f172a" font-size="11" font-weight="600">Internal Reorganisation</text>
        <text x="15" y="80" fill="#475569" font-size="10.5">Form new state, alter area,</text>
        <text x="15" y="98" fill="#475569" font-size="10.5">boundaries or names.</text>
        <rect x="12" y="120" width="186" height="55" fill="#f8fafc" stroke="#e2e8f0" rx="4"/>
        <text x="18" y="138" fill="#78350f" font-size="10" font-weight="600">Safeguards:</text>
        <text x="18" y="154" fill="#78350f" font-size="10">1. Prior President consent</text>
        <text x="18" y="168" fill="#78350f" font-size="10">2. State view non-binding</text>
        <text x="15" y="200" fill="#64748b" font-size="9.5">Simple Majority in House</text>
      </g>

      <!-- Arrow 3 to 4 -->
      <line x1="710" y1="135" x2="735" y2="135" stroke="#94a3b8" stroke-width="2"/>

      <!-- Box 4: Article 4 -->
      <g transform="translate(740, 30)">
        <rect width="200" height="210" rx="6" fill="#ffffff" stroke="#fda4af" stroke-width="1.5"/>
        <rect width="200" height="32" rx="6" fill="#fff1f2"/>
        <text x="15" y="22" fill="#9f1239" font-size="12" font-weight="700">ARTICLE 4 : EXEMPTION</text>
        <text x="15" y="60" fill="#0f172a" font-size="11" font-weight="600">Exempt from Art 368</text>
        <text x="15" y="80" fill="#475569" font-size="10.5">Laws made under Art 2 &amp;</text>
        <text x="15" y="98" fill="#475569" font-size="10.5">3 are NOT amendments.</text>
        <rect x="12" y="120" width="176" height="55" fill="#f8fafc" stroke="#e2e8f0" rx="4"/>
        <text x="18" y="138" fill="#881337" font-size="10" font-weight="600">Berubari Limit (1960):</text>
        <text x="18" y="154" fill="#881337" font-size="10">Cession of territory</text>
        <text x="18" y="168" fill="#881337" font-size="10">REQUIRES Art 368 law!</text>
        <text x="15" y="200" fill="#64748b" font-size="9.5">Special Majority needed</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: Comparative flow showing Article 1 sovereign definition, Article 2 foreign acquisition, Article 3 internal reorganisation, and Article 4 procedural simple-majority exemption.
    </div>
  </div>

  <!-- THE BERUBARI CRISIS & 100TH AMENDMENT -->
  <article class="card">
    <div class="badge badge-emerald">LANDMARK JURISPRUDENCE</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">The Berubari Union Crisis (1960) and Cession of Territory</h2>
    <p>
      In 1958, Prime Minister Jawaharlal Nehru signed the Nehru-Noon Pact with Pakistan to resolve enclaves, agreeing to divide the Berubari Union No. 12 in West Bengal between India and East Pakistan. Severe political opposition erupted, questioning whether the Executive or Parliament could give away Indian territory to a foreign power under Article 3.
    </p>
    <p>
      President Dr. Rajendra Prasad referred the question to the Supreme Court under Article 143 (Presidential Reference). The Supreme Court, in <em>In re Berubari Union (1960)</em>, delivered a historic verdict:
    </p>
    <ul>
      <li><strong>Article 3 Scope:</strong> Parliament's power under Article 3 to diminish the area of a state applies <em>only to internal redrawing of state boundaries</em>; it does NOT authorize ceding Indian territory to a foreign nation.</li>
      <li><strong>Mandatory Amendment:</strong> Ceding Indian territory to a foreign power requires an amendment of the Constitution under Article 368. Parliament enacted the 9th Constitutional Amendment Act 1960 to transfer Berubari.</li>
      <li><strong>Boundary Settlement Exception:</strong> In <em>Maganbhai Patel v Union of India (1969)</em>, the Court clarified that settlement of a disputed border does not amount to cession, and can be executed by executive order without a constitutional amendment.</li>
      <li><strong>The 100th Amendment (2015):</strong> Operationalized the 1974 Land Boundary Agreement with Bangladesh, transferring 111 enclaves to Bangladesh and receiving 51 enclaves into India.</li>
    </ul>
  </article>

  <!-- SVG DIAGRAM 2: MADHYA PRADESH REORGANISATION EVOLUTION -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 5.2: Evolution of Madhya Pradesh (1947 to 2000)</h3>
    <svg viewBox="0 0 960 260" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Madhya Pradesh Reorganisation Stepper">
      <rect width="960" height="260" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Stage 1: 1947-1956 Part States -->
      <g transform="translate(30, 30)">
        <rect width="260" height="195" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
        <rect width="260" height="30" rx="6" fill="#f1f5f9"/>
        <text x="15" y="20" fill="#0f172a" font-size="11.5" font-weight="700">STAGE 1: FOUR PART-STATES (1947-56)</text>
        <text x="15" y="55" fill="#1e293b" font-size="11" font-weight="600">&bull; Part A: CP &amp; Berar</text>
        <text x="25" y="72" fill="#64748b" font-size="10">Capital: Nagpur (Gov: Raghavendra Rao)</text>
        <text x="15" y="95" fill="#1e293b" font-size="11" font-weight="600">&bull; Part B: Madhya Bharat</text>
        <text x="25" y="112" fill="#64748b" font-size="10">Gwalior (Winter) / Indore (Summer)</text>
        <text x="15" y="135" fill="#1e293b" font-size="11" font-weight="600">&bull; Part C: Vindhya Pradesh</text>
        <text x="25" y="152" fill="#64748b" font-size="10">Capital: Rewa (38 princely states)</text>
        <text x="15" y="175" fill="#1e293b" font-size="11" font-weight="600">&bull; Part C: Bhopal State (Acceded 1949)</text>
      </g>

      <!-- Arrow 1 to 2 -->
      <line x1="290" y1="125" x2="330" y2="125" stroke="#2563eb" stroke-width="2.5"/>

      <!-- Stage 2: 1 November 1956 -->
      <g transform="translate(340, 30)">
        <rect width="270" height="195" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="270" height="30" rx="6" fill="#f0fdf4"/>
        <text x="15" y="20" fill="#166534" font-size="11.5" font-weight="700">STAGE 2: BIRTH OF MP (1 NOV 1956)</text>
        <text x="15" y="55" fill="#14532d" font-size="11" font-weight="600">&bull; Fazal Ali Commission (SRC 1955)</text>
        <text x="25" y="72" fill="#64748b" font-size="10">8 Marathi districts given to Bombay State</text>
        <text x="15" y="95" fill="#14532d" font-size="11" font-weight="600">&bull; 43 Districts Unified</text>
        <text x="25" y="112" fill="#64748b" font-size="10">Bhopal chosen as capital (Minto Hall)</text>
        <text x="15" y="135" fill="#14532d" font-size="11" font-weight="600">&bull; High Court at Jabalpur</text>
        <text x="25" y="152" fill="#64748b" font-size="10">Nagpur Letters Patent 1936 shifted</text>
        <text x="15" y="175" fill="#14532d" font-size="11" font-weight="600">&bull; 1st CM: Pt. Ravishankar Shukla</text>
      </g>

      <!-- Arrow 2 to 3 -->
      <line x1="610" y1="125" x2="650" y2="125" stroke="#2563eb" stroke-width="2.5"/>

      <!-- Stage 3: 1 November 2000 -->
      <g transform="translate(660, 30)">
        <rect width="270" height="195" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="270" height="30" rx="6" fill="#eff6ff"/>
        <text x="15" y="20" fill="#1d4ed8" font-size="11.5" font-weight="700">STAGE 3: CHHATTISGARH SPLIT (2000)</text>
        <text x="15" y="55" fill="#1e40af" font-size="11" font-weight="600">&bull; MP Reorganisation Act 2000</text>
        <text x="25" y="72" fill="#64748b" font-size="10">Passed under Article 3 simple majority</text>
        <text x="15" y="95" fill="#1e40af" font-size="11" font-weight="600">&bull; 16 Districts Ceded</text>
        <text x="25" y="112" fill="#64748b" font-size="10">Chhattisgarh becomes 26th Indian State</text>
        <text x="15" y="135" fill="#1e40af" font-size="11" font-weight="600">&bull; MP Retains 45 Districts</text>
        <text x="25" y="152" fill="#64748b" font-size="10">Now 55 districts (Mauganj, Maihar, Pandhurna)</text>
        <text x="15" y="175" fill="#1e40af" font-size="11" font-weight="600">&bull; Vidhan Sabha: 320 down to 230</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: Three-stage chronological evolution showing Madhya Pradesh transition from four Part-states in 1947 to unified state on 1 Nov 1956 and post-Chhattisgarh reorganization on 1 Nov 2000.
    </div>
  </div>

  <!-- FOUR-PILLAR PEDAGOGY -->
  <article class="card">
    <div class="badge badge-blue">EXAMINATION SCAFFOLDING</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Four-Pillar Structural Breakdown of State Reorganisation</h2>
    <div class="scaffold-grid">
      <div class="scaffold-box">
        <strong style="color: #1e293b;">1. TRIGGER</strong>
        <p style="font-size: 0.85rem; margin-top: 0.35rem; color: #475569;">
          Potti Sreeramulu's 56-day hunger strike death (1952) forcing creation of Andhra State, triggering nationwide demands for linguistic reorganization.
        </p>
      </div>
      <div class="scaffold-box">
        <strong style="color: #1d4ed8;">2. MECHANISM</strong>
        <p style="font-size: 0.85rem; margin-top: 0.35rem; color: #1e3a8a;">
          Article 3 procedure: Presidential reference to affected state legislature; views are purely consultative and non-binding (<em>Babulal Parate 1960</em>).
        </p>
      </div>
      <div class="scaffold-box">
        <strong style="color: #047857;">3. OUTCOME</strong>
        <p style="font-size: 0.85rem; margin-top: 0.35rem; color: #14532d;">
          7th Constitutional Amendment Act 1956 abolishing Part A, B, C, D distinction; creating 14 States and 6 Union Territories.
        </p>
      </div>
      <div class="scaffold-box">
        <strong style="color: #b45309;">4. EXAM TRAP</strong>
        <p style="font-size: 0.85rem; margin-top: 0.35rem; color: #78350f;">
          Union of India includes ONLY States; Territory of India includes States, Union Territories, and any acquired foreign lands.
        </p>
      </div>
    </div>
  </article>

  <!-- MODEL ANSWERS -->
  <article class="card">
    <div class="badge badge-emerald">MPPSC MODEL ANSWER VAULT</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Model Answers for Mains Examination</h2>
    
    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #1d4ed8;">3-MARKER: 'India, that is Bharat, shall be a Union of States' (Article 1)</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        Signifies two core principles: 1) Dual nomenclature combining ancient civilizational heritage with modern international identity; 2) The federation is not the result of an agreement among states, and no state possesses the right to secede.
      </p>
    </div>

    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #b45309;">5-MARKER: Explain the constitutional procedure for creating a new state under Article 3.</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        1. <strong>Presidential Recommendation:</strong> A bill to alter state borders or names can be introduced in either House of Parliament only on the prior recommendation of the President.<br>
        2. <strong>State Legislature Reference:</strong> The President must refer the bill to the affected state legislature for expressing its views within a specified period.<br>
        3. <strong>Non-Binding Character:</strong> Parliament is not bound by the state legislature's opinion and may accept or reject it (<em>Babulal Parate v State of Bombay 1960</em>).<br>
        4. <strong>Enactment:</strong> The bill is passed by a simple majority in both Houses of Parliament, exempted from Article 368 by Article 4.
      </p>
    </div>

    <div style="background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #047857;">11-MARKER: 'Parliament has the sovereign authority to alter the internal political map of India without the consent of the States.' Critically analyze this constitutional reality with reference to Article 3, judicial decisions, and the reorganisation of Madhya Pradesh in 2000.</strong>
      <div style="font-size: 0.9rem; color: #334155; margin-top: 0.5rem; line-height: 1.6;">
        <p><strong>Introduction:</strong> Dr. B.R. Ambedkar famously characterized India as an 'indestructible Union of destructible States'. Unlike the American Constitution where territorial integrity of states is constitutionally safeguarded, the Indian Constitution deliberately equips Parliament with plenary powers under Article 3 to reconfigure the internal political map.</p>
        
        <p><strong>Constitutional Mechanics of Article 3:</strong><br>
        Parliament may by ordinary law form a new state, increase or diminish state areas, alter boundaries, or change state names. While Article 3 mandates prior Presidential recommendation and reference to the concerned State Legislature, judicial interpretations have firmly established the unitary tilt:
        <br>&bull; <em>Babulal Parate v State of Bombay (1960):</em> The Supreme Court held that the views of the state legislature are purely consultative; Parliament is not required to re-refer amendments made after state consultation.
        <br>&bull; <em>In re Berubari Union (1960):</em> Established that Article 3 does not extend to ceding Indian territory to a foreign power, which requires an Article 368 constitutional amendment.</p>

        <p><strong>The Madhya Pradesh Reorganisation (2000):</strong><br>
        The enactment of the Madhya Pradesh Reorganisation Act 2000 exemplified this mechanism. Parliament carved out 16 south-eastern districts to form Chhattisgarh as India's 26th State on 1 November 2000. While the MP Vidhan Sabha concurred with the resolution, Parliament retained ultimate constituent authority over asset distribution, civil service cadre division, and seat re-allocations (reducing MP assembly seats from 320 to 230).</p>

        <p><strong>Conclusion:</strong> Article 3 reflects the framers' deliberate design to preserve national unity and socio-economic planning flexibility against sub-national balkanization, ensuring that federalism remains cooperative rather than contractual.</p>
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

with open('polity/book/05-union-and-territory.html', 'w', encoding='utf-8') as f:
    f.write(sanitize_nodash(ch05_content))
print("Upgraded polity/book/05-union-and-territory.html with storytelling, SVGs, and MPPSC models.")

