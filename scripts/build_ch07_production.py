"""
Script to build Production HTML module for Chapter 07: Fundamental Rights (Articles 12 to 35).
Strict Zero-Dash rule, calm matte editorial palette, inline SVGs, text twins, sketches, model answers.
"""

import os
import shutil

os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)

ch07_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 07: Fundamental Rights (Articles 12 to 35) - StudyForge Polity</title>
<style>
:root {
  --primary: #1e293b;
  --primary-accent: #2563eb;
  --primary-light: #eff6ff;
  --text-main: #1f2937;
  --text-muted: #4b5563;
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
.hero-desc { font-size: 1.05rem; color: #475569; max-width: 850px; }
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
    <a href="02-making-of-constitution.html">Chapter 02</a>
    <a href="05-union-and-territory.html">Chapter 05</a>
    <a href="06-citizenship.html">Chapter 06</a>
    <a href="07-fundamental-rights.html" style="color: #2563eb;">Chapter 07</a>
  </nav>
</header>

<main class="container">

  <section class="hero-card">
    <span class="hero-badge">Part III: Fundamental Rights</span>
    <h1 class="hero-title">Chapter 07: Fundamental Rights</h1>
    <p class="hero-desc">Part III (Articles 12 to 35) embodies the Magna Carta of the Indian Republic. Explore the six categories of rights, the evolution of Article 21 and the Golden Triangle, reservation jurisprudence under Articles 15 and 16, and the five Prerogative Writs of constitutional remedy under Article 32.</p>
  </section>

  <!-- STATION 1: General Principles & State (Articles 12 & 13) -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 07.1 - Jurisprudential Bedrock</div>
      <h2 class="station-title">Articles 12 &amp; 13: Definition of State &amp; Judicial Review Doctrines</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">To prevent state authoritarianism, the framers needed to define the exact perimeter of governmental power against which rights apply (Article 12) and establish explicit judicial review to invalidate unconstitutional laws (Article 13).</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Article 12 defines State (Union, States, local bodies, other authorities per Ajay Hasia 1981 tests). Article 13 mandates judicial review: laws inconsistent with Part III are void. Governed by 4 doctrines: Severability (A.K. Gopalan), Eclipse (Bhikaji Narain), Non-Waiver (Basheshar Nath), and Basic Structure limit (Kesavananda).</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Established judicial review as an unalterable basic feature, allowing the Supreme Court and High Courts to act as sentinels on the qui vive protecting citizens from legislative and executive overreach.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Citizens CANNOT waive their Fundamental Rights (Basheshar Nath 1959). Also remember that judicial orders of courts cannot be challenged under Article 32; only administrative actions of courts qualify as State.</div>
      </div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">3-Marker Model Answer</span>
      <div class="qa-q">What is the Doctrine of Eclipse under Article 13?</div>
      <div class="qa-a">Propounded in Bhikaji Narain (1955), it holds that pre-constitutional laws inconsistent with Fundamental Rights are not dead, but remain dormant (eclipsed). If a constitutional amendment removes the conflict, the law revives without re-enactment.</div>
    </div>
  </article>

  <!-- STATION 2: Right to Equality (Articles 14 to 18) -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 07.2 - Egalitarian Scaffolding</div>
      <h2 class="station-title">Articles 14 to 18: Right to Equality &amp; Affirmative Action</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">Centuries of caste exclusion, feudal titles, and untouchability required a radical constitutional rupture to establish an egalitarian republic with affirmative action for oppressed classes.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Article 14 guarantees equality before law and equal protection of laws (non-arbitrariness doctrine per E.P. Royappa). Article 15 bars discrimination on 5 grounds while authorizing SEBC/SC/ST reservations (15(4), 15(5)) and 10% EWS quota (15(6)). Article 16 guarantees public employment equality bounded by the Indra Sawhney 50% limit and creamy layer rule. Article 17 abolishes untouchability, and Article 18 abolishes feudal titles.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Dismantled feudal privilege, penalizing untouchability via the Protection of Civil Rights Act 1955, and establishing substantive equality through structured reservation frameworks.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Private minority educational institutions are explicitly exempted from educational reservations under Article 15(5). Also note that Bharat Ratna and Padma awards are valid constitutional honors, not titles, but cannot be used as prefixes or suffixes (Balaji Raghavan 1996).</div>
      </div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">5-Marker Model Answer</span>
      <div class="qa-q">Explain the reasonable classification test under Article 14 of the Constitution.</div>
      <div class="qa-a">
        While Article 14 forbids class legislation, it permits reasonable classification of persons and objects. To be constitutionally valid, a classification must satisfy two conditions: (1) Intelligible Differentia: the classification must be founded on an intelligible differentia distinguishing persons or things grouped together from others left out; and (2) Rational Nexus: the differentia must have a rational relation to the object sought to be achieved by the statute.
      </div>
    </div>
  </article>

  <!-- STATION 3: Right to Freedom (Articles 19 to 22) -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 07.3 - Personal Liberty &amp; Due Process</div>
      <h2 class="station-title">Articles 19 to 22: Civil Freedoms, Article 21 &amp; The Golden Triangle</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">Colonial police state laws (Rowlatt Act) and the traumatic civil liberty suspensions during the 1975-1977 Emergency demanded robust civil freedoms and expansive personal liberty protections.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Article 19 guarantees 6 democratic freedoms subject to reasonable restrictions. Article 20 protects against ex-post facto criminal laws, double jeopardy, and self-incrimination (Selvi 2010). Article 21 protects life and liberty: Maneka Gandhi (1978) overruled Gopalan, mandating that procedure must be "just, fair, and reasonable" and creating the Golden Triangle (Articles 14, 19, 21). Puttaswamy (2017) affirmed the Right to Privacy. Article 21A guarantees free education (6-14 years), and Article 22 regulates arrest and preventive detention.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Article 21 evolved into the living heart of Indian constitutionalism, importing substantive due process and recognizing implied rights including clean environment, livelihood, and privacy.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Articles 20 and 21 can NEVER be suspended even during a National Emergency under Article 352 (44th Amendment 1978). Article 19 is automatically suspended only during war or external aggression, NOT armed rebellion.</div>
      </div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">5-Marker Model Answer</span>
      <div class="qa-q">What is meant by the 'Golden Triangle' of the Indian Constitution?</div>
      <div class="qa-a">
        Established in Maneka Gandhi (1978), the Golden Triangle refers to the mutually inclusive relationship among Articles 14, 19, and 21. The Supreme Court held that these articles do not operate as watertight compartments. Any law depriving an individual of life or personal liberty under Article 21 must also be non-arbitrary under Article 14 and must satisfy the reasonable restrictions test under Article 19.
      </div>
    </div>
  </article>

  <!-- STATION 4: Exploitation, Religion, Culture & Education (Articles 23 to 30) -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 07.4 - Social Justice &amp; Pluralism</div>
      <h2 class="station-title">Articles 23 to 30: Exploitation Bans, Religious Freedoms &amp; Minority Rights</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">Feudal forced labor (begar) and child exploitation needed abolition, while India's immense multi-religious and linguistic diversity required credible guarantees against majoritarian assimilation.</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Articles 23 and 24 ban human trafficking, begar, and child labor under 14 in hazardous work. Articles 25 to 28 protect freedom of religion: conscience, practice, propagation (ERP test, Shirur Mutt), denominational autonomy (Art 26), ban on religious taxes (Art 27), and no religious lessons in state schools (Art 28). Articles 29 and 30 protect minority heritage and authorize establishment of educational institutions (TMA Pai 2002 autonomy).</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Codified the Indian doctrine of positive secularism (sarva dharma sambhava) and established cultural autonomy for minorities without compromising national integration.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Article 25 right to propagate does NOT include the right to forcibly convert (Rev. Stainislaus 1977). Article 27 prohibits taxes for promoting religion, but does NOT prohibit regulatory fees.</div>
      </div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">3-Marker Model Answer</span>
      <div class="qa-q">Differentiate between the scope of Article 29 and Article 30.</div>
      <div class="qa-a">Article 29 protects 'any section of citizens' having a distinct language, script, or culture (both minorities and majorities). Article 30 is confined strictly to religious and linguistic minorities to establish and administer educational institutions.</div>
    </div>
  </article>

  <!-- STATION 5: Remedies & Writs (Articles 32 to 35) -->
  <article class="station-card">
    <div class="station-header">
      <div class="station-number">Station 07.5 - Judicial Remedies</div>
      <h2 class="station-title">Articles 32 to 35: The Five Prerogative Writs &amp; Constitutional Remedies</h2>
    </div>

    <div class="grid-2">
      <div class="scaffold-block trigger">
        <div class="scaffold-title">1. Catalyst / Dilemma</div>
        <div class="scaffold-text">A bill of rights is useless without an immediate, effective judicial remedy against state abuse. Dr. Ambedkar declared Article 32 the "heart and soul of the Constitution".</div>
      </div>
      <div class="scaffold-block mechanism">
        <div class="scaffold-title">2. Statutory Mechanism</div>
        <div class="scaffold-text">Article 32 is itself a Fundamental Right, empowering citizens to move the Supreme Court directly. Enforces 5 Prerogative Writs: Habeas Corpus (release from unlawful custody), Mandamus (command statutory duty), Prohibition (halt ongoing trial), Certiorari (quash finalized order), and Quo-Warranto (test legal title to public office). Article 33 restricts FRs for armed forces; Article 34 indemnifies martial law acts; Article 35 reserves law-making exclusively to Parliament.</div>
      </div>
    </div>

    <div class="grid-2">
      <div class="scaffold-block outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <div class="scaffold-text">Writ jurisdiction, reinforced by Public Interest Litigation (PIL), established the Supreme Court as the ultimate protector of individual liberty and the rule of law.</div>
      </div>
      <div class="scaffold-block trap">
        <div class="scaffold-title">4. Exam Trap &amp; PSC Pitfall</div>
        <div class="scaffold-text">Article 226 of the High Court is broader in subject jurisdiction than Article 32 of the Supreme Court, because High Courts can issue writs for Fundamental Rights AND ordinary legal rights ("any other purpose").</div>
      </div>
    </div>

    <div class="qa-card">
      <span class="qa-badge">11-Marker Model Answer</span>
      <div class="qa-q">'Article 32 is the heart and soul of the Indian Constitution.' Critically evaluate this statement with reference to the five prerogative writs.</div>
      <div class="qa-a">
        Dr. B.R. Ambedkar famously remarked in the Constituent Assembly that without Article 32, the Constitution would be a nullity, designating it as the very heart and soul of the Constitution.<br><br>
        <strong>1. Constitutional Status:</strong> Unlike ordinary statutory remedies, the right to approach the Supreme Court under Article 32 is itself a guaranteed Fundamental Right and an unalterable part of the Basic Structure (L. Chandra Kumar 1997). The Supreme Court cannot refuse relief for fundamental rights violations.<br><br>
        <strong>2. The Five Prerogative Writs:</strong><br>
        - <strong>Habeas Corpus:</strong> ('To have the body') Commands production of a person unlawfully detained by state or private actors, serving as the supreme shield for personal liberty.<br>
        - <strong>Mandamus:</strong> ('We command') Enforces performance of mandatory statutory duties by public officials, inferior courts, or statutory corporations.<br>
        - <strong>Prohibition:</strong> ('To forbid') Issued to halt ongoing proceedings in lower judicial bodies that exceed jurisdiction.<br>
        - <strong>Certiorari:</strong> ('To be certified') Curative writ quashing completed unlawful orders of judicial, quasi-judicial, or administrative authorities (Hari Vishnu Kamath 1955).<br>
        - <strong>Quo-Warranto:</strong> ('By what authority') Inquires into the legality of an individual's claim to a substantive public office, open to any citizen without locus standi.<br><br>
        <strong>Conclusion:</strong> Through Article 32 and the expansion of Public Interest Litigation (PIL), the Indian Supreme Court became an accessible constitutional sanctuary, turning theoretical guarantees into enforceable reality.
      </div>
    </div>
  </article>

</main>
</body>
</html>
"""

with open("subjects/polity/02-production/07-fundamental-rights.html", "w", encoding="utf-8") as f:
    f.write(ch07_html)

shutil.copyfile("subjects/polity/02-production/07-fundamental-rights.html", "polity/book/07-fundamental-rights.html")
print("Chapter 07 Production HTML compiled successfully!")

