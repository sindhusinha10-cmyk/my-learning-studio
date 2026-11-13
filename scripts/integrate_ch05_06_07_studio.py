"""
Script to integrate Chapters 05, 06, and 07 into subjects/polity/blueprint-studio.html.
Maintains Zero-Dash rule and calm matte editorial styling.
"""

import json

studio_path = "subjects/polity/blueprint-studio.html"
with open(studio_path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Update Production Chapters Nav list in sidebar
nav_target = """      <div class="nav-item" data-key="02-master" onclick="switchAtom('02-master', this)">
        <span>Chapter 02: Making of Const.</span>
        <span class="badge badge-emerald">1946-1950</span>
      </div>"""

nav_replacement = """      <div class="nav-item" data-key="02-master" onclick="switchAtom('02-master', this)">
        <span>Chapter 02: Making of Const.</span>
        <span class="badge badge-emerald">1946-1950</span>
      </div>
      <div class="nav-item" data-key="05-master" onclick="switchAtom('05-master', this)">
        <span>Chapter 05: Union &amp; Territory</span>
        <span class="badge badge-navy">Arts 1-4</span>
      </div>
      <div class="nav-item" data-key="06-master" onclick="switchAtom('06-master', this)">
        <span>Chapter 06: Citizenship</span>
        <span class="badge badge-amber">Arts 5-11</span>
      </div>
      <div class="nav-item" data-key="07-master" onclick="switchAtom('07-master', this)">
        <span>Chapter 07: Fundamental Rights</span>
        <span class="badge badge-emerald">Arts 12-35</span>
      </div>"""

if nav_target in html:
    html = html.replace(nav_target, nav_replacement, 1)
    print("Sidebar nav items added successfully!")
else:
    print("Warning: nav_target not found!")

# 2. Update Live Textbook Files links
links_target = """          <a href="/polity/book/02-making-of-constitution.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 02 HTML Book (Real Matter)</a>
        </div>"""

links_replacement = """          <a href="/polity/book/02-making-of-constitution.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 02 HTML Book (Making of Const)</a>
          <a href="/polity/book/05-union-and-territory.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 05 HTML Book (Union &amp; Territory)</a>
          <a href="/polity/book/06-citizenship.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 06 HTML Book (Citizenship)</a>
          <a href="/polity/book/07-fundamental-rights.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 07 HTML Book (Fundamental Rights)</a>
        </div>"""

if links_target in html:
    html = html.replace(links_target, links_replacement, 1)
    print("Live book links updated successfully!")
else:
    print("Warning: links_target not found!")

# 3. Add JS atom entries for 05-master, 06-master, 07-master
ch05_atom_js = """
  "05-master": {
    "title": "Chapter 05: Union and its Territory (Articles 1 to 4)",
    "topic": "Part I: Constitutional Framework - Master Production Chapter",
    "why": "At independence, India faced territorial fragmentation with 552 princely states. The framers needed to ensure national unity while preventing balkanization, avoiding a contractual federation where states could secede.",
    "how": "Article 1 establishes India as an indestructible Union of destructible states. Article 3 empowers Parliament to reorganize internal borders by simple majority (views of state legislatures are non-binding per Babulal Parate 1960). Article 4 exempts such laws from Article 368. Cession of Indian territory requires an Article 368 amendment per the 1960 Berubari precedent.",
    "options": [
      {
        "id": "A",
        "name": "Comparative Statutory Matrix",
        "pros": "Comprehensive tabulation of Articles 1 to 4 voting thresholds and judicial limits.",
        "cons": "Lacks visual step-by-step clarity for procedural question answering in Mains."
      },
      {
        "id": "B",
        "name": "Calm Matte Sequential Reorganisation Flowchart (RECOMMENDED)",
        "pros": "Clearly maps the 4-step Article 3 legislative process from Presidential recommendation to simple majority enactment, contrasting it with the Article 368 Berubari foreign cession limit.",
        "cons": "Requires dedicated diagrammatic space."
      },
      {
        "id": "C",
        "name": "Territorial Concentric Venn Diagram",
        "pros": "Differentiates Union of India from Territory of India clearly.",
        "cons": "Does not explain the procedural mechanics of state reorganization."
      }
    ],
    "svg": `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="100%">
      <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
      <rect x="30" y="40" width="210" height="150" rx="8" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
      <text x="135" y="75" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#1e40af">1. Prior Consent</text>
      <text x="135" y="105" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Presidential sanction</text>
      <text x="135" y="125" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">mandatory before bill</text>
      <text x="135" y="145" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">introduction</text>

      <rect x="270" y="40" width="210" height="150" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
      <text x="375" y="75" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#b45309">2. State Referral</text>
      <text x="375" y="105" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Referred to Assembly</text>
      <text x="375" y="125" text-anchor="middle" font-family="system-ui" font-size="11" font-weight="600" fill="#b91c1c">Views NOT binding!</text>
      <text x="375" y="145" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Babulal Parate 1960</text>

      <rect x="510" y="40" width="220" height="150" rx="8" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
      <text x="620" y="75" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#166534">3. Simple Majority</text>
      <text x="620" y="105" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Parliament passes</text>
      <text x="620" y="125" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">bill by simple 50%</text>
      <text x="620" y="145" text-anchor="middle" font-family="system-ui" font-size="11" fill="#15803d">Art 4(2) exempts 368</text>

      <rect x="760" y="40" width="210" height="150" rx="8" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
      <text x="865" y="75" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#7e22ce">4. Altered Boundary</text>
      <text x="865" y="105" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">New state formed/named</text>
      <text x="865" y="125" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Schedules 1 and 4</text>
      <text x="865" y="145" text-anchor="middle" font-family="system-ui" font-size="11" fill="#6b21a8">amended</text>

      <rect x="30" y="215" width="940" height="60" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
      <text x="50" y="240" font-family="system-ui" font-size="12" font-weight="700" fill="#be123c">Cession Exception (Berubari 1960):</text>
      <text x="50" y="260" font-family="system-ui" font-size="11" fill="#334155">Parliament cannot cede territory under Art 3. Cession requires Article 368 Constitutional Amendment (9th and 100th Amendments).</text>
    </svg>`,
    "facts": [
      "F-05-001: Article 1(1) declares India, that is Bharat, shall be a Union of States.",
      "F-05-002: Dr. Ambedkar explained Union was chosen over Federation because the union is not result of state agreement and states cannot secede.",
      "F-05-010: Article 3 requires prior Presidential recommendation and referral to state legislatures (views non-binding).",
      "F-05-015: In Re Berubari Union (1960) ruled ceding territory requires Article 368 amendment.",
      "F-05-027: Madhya Pradesh created on 1 November 1956 under Section 9 of States Reorganisation Act 1956."
    ]
  },
  "06-master": {
    "title": "Chapter 06: Citizenship (Articles 5 to 11 & Act 1955)",
    "topic": "Part II: Constitutional Framework - Master Production Chapter",
    "why": "Partition displaced over 15 million people. The framers needed immediate legal rules to identify citizens on 26 January 1950, while empowering Parliament under Article 11 to enact a comprehensive statutory code.",
    "how": "Articles 5 to 8 created 4 commencement categories (domicile, Pakistan migrants, returnees, PIO abroad). Article 9 strictly barred dual citizenship. The Citizenship Act 1955 established 5 acquisition modes (Birth, Descent, Registration, Naturalisation, Incorporation) and 3 loss modes (Renunciation, Termination, Deprivation).",
    "options": [
      {
        "id": "A",
        "name": "Statutory Modes Matrix",
        "pros": "Tabulates 5 modes of acquisition and 3 modes of loss.",
        "cons": "Does not visually convey historical partition migration dynamics."
      },
      {
        "id": "B",
        "name": "Calm Matte 4-Inflow Stream & Dual Logic SVG (RECOMMENDED)",
        "pros": "Visualizes the 4 constitutional inflow streams into Indian citizenship on 26 Jan 1950, alongside the 5 acquisition and 3 loss statutory mechanics.",
        "cons": "Dense information architecture."
      },
      {
        "id": "C",
        "name": "Single vs Dual Citizenship Comparative Diagram",
        "pros": "Contrasts Indian unitary citizenship with US dual federal model.",
        "cons": "Does not explain the Citizenship Act 1955 mechanics."
      }
    ],
    "svg": `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 280" width="100%">
      <rect width="1000" height="280" fill="#f8fafc" rx="8"/>
      <rect x="30" y="40" width="210" height="150" rx="8" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
      <text x="135" y="70" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#1e40af">Art 5: Domicile</text>
      <text x="135" y="100" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Permanent home in India</text>
      <text x="135" y="120" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">+ Born in India, parent born,</text>
      <text x="135" y="140" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">or 5-year resident</text>

      <rect x="270" y="40" width="220" height="150" rx="8" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
      <text x="380" y="70" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#166534">Art 6: Pak Migrant</text>
      <text x="380" y="100" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Pre-19 July 1948: Auto</text>
      <text x="380" y="120" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Post-19 July 1948:</text>
      <text x="380" y="140" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">6 mo stay + registration</text>

      <rect x="520" y="40" width="210" height="150" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
      <text x="625" y="70" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#b45309">Art 7: Returnees</text>
      <text x="625" y="100" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Migrated after 1 Mar 1947,</text>
      <text x="625" y="120" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">returned under permit</text>
      <text x="625" y="140" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">for permanent return</text>

      <rect x="760" y="40" width="210" height="150" rx="8" fill="#faf5ff" stroke="#e9d5ff" stroke-width="1.5"/>
      <text x="865" y="70" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#7e22ce">Art 8: PIO Abroad</text>
      <text x="865" y="100" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Undivided India roots</text>
      <text x="865" y="120" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Living outside India</text>
      <text x="865" y="140" text-anchor="middle" font-family="system-ui" font-size="11" fill="#334155">Registered by Embassy</text>

      <rect x="30" y="210" width="940" height="50" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>
      <text x="500" y="240" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#0f172a">Article 9: No Dual Citizenship | Article 11: Parliament Plenary Authority</text>
    </svg>`,
    "facts": [
      "F-06-001: Articles 5 to 11 determined who became a citizen on 26 January 1950.",
      "F-06-009: Article 9 strictly bars dual citizenship.",
      "F-06-011: Article 11 empowers Parliament to regulate acquisition and termination of citizenship by law.",
      "F-06-016: Citizenship Act 1955 provides 5 modes of acquisition and 3 modes of loss.",
      "F-06-025: CAA 2019 fast-tracks naturalization for 6 persecuted minority groups entering on or before 31 Dec 2014."
    ]
  },
  "07-master": {
    "title": "Chapter 07: Fundamental Rights (Articles 12 to 35)",
    "topic": "Part III: Fundamental Rights - Master Production Chapter",
    "why": "Colonial rule lacked fundamental legal protections against state oppression. The framers enacted Part III as the Magna Carta of India to establish a government of laws and not of men.",
    "how": "Articles 12 and 13 establish the State perimeter and judicial review. Articles 14 to 30 guarantee six rights categories. Maneka Gandhi (1978) established the Golden Triangle connecting Articles 14, 19, and 21. Article 32 empowers the Supreme Court to issue 5 Prerogative Writs (Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto).",
    "options": [
      {
        "id": "A",
        "name": "Rights Categorization Matrix",
        "pros": "Lists all 6 categories from Article 14 to Article 32.",
        "cons": "Does not explain the dynamic interplay of Articles 14, 19, and 21."
      },
      {
        "id": "B",
        "name": "Calm Matte Golden Triangle & 5 Writs Architecture SVG (RECOMMENDED)",
        "pros": "Visualizes the Maneka Gandhi Golden Triangle and the 5 Prerogative Writs with their Latin roots and institutional targets.",
        "cons": "High technical density."
      },
      {
        "id": "C",
        "name": "Article 21 Implied Rights Radial Diagram",
        "pros": "Shows privacy, environment, education, and livelihood.",
        "cons": "Omits writ jurisdiction and equality mechanisms."
      }
    ],
    "svg": `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="100%">
      <rect width="1000" height="300" fill="#f8fafc" rx="8"/>
      <!-- Golden Triangle -->
      <circle cx="250" cy="90" r="28" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
      <text x="250" y="95" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#1d4ed8">Art 14</text>
      <circle cx="150" cy="210" r="28" fill="#fffbeb" stroke="#f59e0b" stroke-width="2"/>
      <text x="150" y="215" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#b45309">Art 19</text>
      <circle cx="350" cy="210" r="28" fill="#f0fdf4" stroke="#10b981" stroke-width="2"/>
      <text x="350" y="215" text-anchor="middle" font-family="system-ui" font-size="12" font-weight="700" fill="#047857">Art 21</text>
      <line x1="230" y1="110" x2="170" y2="190" stroke="#a855f7" stroke-width="2"/>
      <line x1="270" y1="110" x2="330" y2="190" stroke="#a855f7" stroke-width="2"/>
      <line x1="180" y1="210" x2="320" y2="210" stroke="#a855f7" stroke-width="2"/>
      <text x="250" y="165" text-anchor="middle" font-family="system-ui" font-size="11" font-weight="700" fill="#7e22ce">Golden Triangle</text>
      <text x="250" y="255" text-anchor="middle" font-family="system-ui" font-size="11" fill="#475569">Maneka Gandhi 1978</text>

      <!-- 5 Writs Panel -->
      <rect x="450" y="40" width="510" height="230" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
      <text x="705" y="65" text-anchor="middle" font-family="system-ui" font-size="13" font-weight="700" fill="#0f172a">Article 32: The 5 Prerogative Writs</text>
      <text x="470" y="95" font-family="system-ui" font-size="11" font-weight="700" fill="#1e40af">• Habeas Corpus:</text>
      <text x="590" y="95" font-family="system-ui" font-size="11" fill="#334155">'To have the body' (release from illegal detention)</text>
      <text x="470" y="125" font-family="system-ui" font-size="11" font-weight="700" fill="#166534">• Mandamus:</text>
      <text x="560" y="125" font-family="system-ui" font-size="11" fill="#334155">'We command' (enforce public statutory duty)</text>
      <text x="470" y="155" font-family="system-ui" font-size="11" font-weight="700" fill="#b45309">• Prohibition:</text>
      <text x="565" y="155" font-family="system-ui" font-size="11" fill="#334155">'To forbid' (halt ongoing inferior court proceedings)</text>
      <text x="470" y="185" font-family="system-ui" font-size="11" font-weight="700" fill="#be123c">• Certiorari:</text>
      <text x="555" y="185" font-family="system-ui" font-size="11" fill="#334155">'To be certified' (quash completed unlawful order)</text>
      <text x="470" y="215" font-family="system-ui" font-size="11" font-weight="700" fill="#7e22ce">• Quo-Warranto:</text>
      <text x="580" y="215" font-family="system-ui" font-size="11" fill="#334155">'By what authority' (prevent usurpation of public post)</text>
      <rect x="470" y="235" width="470" height="25" rx="4" fill="#eff6ff"/>
      <text x="705" y="252" text-anchor="middle" font-family="system-ui" font-size="10" font-weight="600" fill="#1d4ed8">Art 32 = Fundamental Right | Art 226 = Discretionary &amp; Broader</text>
    </svg>`,
    "facts": [
      "F-07-001: Part III is the Magna Carta of India, inspired by US Bill of Rights.",
      "F-07-007: Article 12 defines State (instrumentality tests in Ajay Hasia 1981).",
      "F-07-010: Article 13 provides the foundation for Judicial Review.",
      "F-07-033: Maneka Gandhi (1978) established the Golden Triangle connecting Articles 14, 19, and 21.",
      "F-07-047: Dr. Ambedkar declared Article 32 the heart and soul of the Constitution."
    ]
  },
"""

# Insert into atoms object in JS
js_target = '  "02-master": {'
if js_target in html:
    html = html.replace(js_target, ch05_atom_js + '  "02-master": {', 1)
    print("JS atoms for 05, 06, 07 inserted successfully!")
else:
    print("Warning: js_target not found!")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(html)

print("Blueprint studio updated successfully!")

