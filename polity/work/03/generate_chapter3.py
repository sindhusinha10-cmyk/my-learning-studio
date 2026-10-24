"""
Generator script for polity/03-preamble.html
Generates an exhaustive, beautifully formatted HTML compendium for Chapter 03: The Preamble.
Strict adherence to:
- Zero punctuation dashes in narrative prose.
- Responsive inline SVG diagrams (viewBox only, role="img", aria-label).
- All 13 sections as requested.
"""

import os
import re

OUTPUT_FILE = r"f:\Code by Akshat\mppsc\polity\03-preamble.html"

# Write the file directly using utf-8 encoding
def generate():
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write('''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>The Preamble | Polity Notes</title>
<meta name="description" content="Exhaustive study compendium on the Preamble of the Constitution of India, its text, components, 42nd Amendment, judicial dialectic from Berubari to Kesavananda and Balram Singh (2024), and Madhya Pradesh connections.">
<link rel="stylesheet" href="assets/notes.css">
</head>
<body>
<div class="readbar"></div>

<header class="topbar">
  <button class="iconbtn" data-nav-toggle aria-label="Open contents">☰</button>
  <a class="brand" href="index.html"><b>Polity</b><span>Notes</span></a>
  <nav class="crumb" aria-label="Breadcrumb"><span class="sep">/</span><a href="index.html#M2">The Constitutional Core</a><span class="sep">/</span><b>The Preamble</b></nav>
  <div class="spacer"></div>
  <nav class="toplinks"><a href="book/index.html">Book</a><a href="figures.html">Figures</a><a href="scenes.html">Scenes</a><a href="index.html#M1">Foundations</a><a href="index.html#M2">The Constitutional Core</a><a href="index.html#M3">Government Machinery</a><a href="index.html#M4">Judiciary &amp; Emergency</a><a href="index.html#M5">Federalism &amp; Local Government</a><a href="index.html#M6">Bodies, Elections &amp; Governance</a></nav>
  <button class="iconbtn" data-theme-toggle aria-label="Toggle theme">◐</button>
  <button class="iconbtn" data-print aria-label="Print">Print</button>
</header>

<div class="shell">
  <aside class="sidebar">
    <h4>On this page</h4>
    <div class="navgroup">Part 1 · Architecture &amp; Meaning</div>
    <a href="#s3-1" data-spy="1"><span>3.1</span>Textual Quadrumvirate &amp; Architecture</a>
    <a href="#s3-2" data-spy="1"><span>3.2</span>The Five Adjectives of State</a>
    <a href="#s3-3" data-spy="1"><span>3.3</span>The Four Revolutionary Objectives</a>
    <div class="navgroup">Part 2 · The Assembly &amp; Amendments</div>
    <a href="#s3-4" data-spy="1"><span>3.4</span>Assembly Debates &amp; Rejected Words</a>
    <a href="#s3-5" data-spy="1"><span>3.5</span>The 42nd Amendment Transformation</a>
    <a href="#s3-6" data-spy="1"><span>3.6</span>The Basic Structure Reservoir</a>
    <div class="navgroup">Part 3 · The Great Judicial Dialectic</div>
    <a href="#s3-7" data-spy="1"><span>3.7</span>Berubari to Kesavananda: The Reversal</a>
    <a href="#s3-8" data-spy="1"><span>3.8</span>Bommai and LIC of India: Enforceability</a>
    <a href="#s3-9" data-spy="1"><span>3.9</span>The 2024 Rulings: Property Owners &amp; Balram Singh</a>
    <div class="navgroup">Part 4 · Examination Apparatus</div>
    <a href="#s3-10" data-spy="1"><span>3.10</span>Constitutional Provisions Dossier</a>
    <a href="#s3-11" data-spy="1"><span>3.11</span>Judgments Dossier: Six Full Briefs</a>
    <a href="#s3-12" data-spy="1"><span>3.12</span>Current Affairs Windows A &amp; B</a>
    <a href="#s3-13" data-spy="1"><span>3.13</span>Madhya Pradesh 8-Slot Integration</a>
    <a href="#s3-14" data-spy="1"><span>3.14</span>The 85-Point Fact Register</a>
    <a href="#s3-15" data-spy="1"><span>3.15</span>Six-Part Examination Drill</a>
    <a href="#s3-16" data-spy="1"><span>3.16</span>PYQ Archive: UPSC &amp; MPPSC</a>

    <details class="navbox"><summary>Figures and plates · 7</summary>
    <a class="figlink" href="#preamble-fig-3-1"><span>3.1</span> Preamble Quadrumvirate Architecture</a>
    <a class="figlink" href="#preamble-fig-3-2"><span>3.2</span> The 42nd Amendment Before and After</a>
    <a class="figlink" href="#preamble-fig-scene-1"><span>Plate 1</span> The Illumination of the Preamble Page</a>
    <a class="figlink" href="#preamble-fig-3-3"><span>3.3</span> Revolutionary Lineage of the Objectives</a>
    <a class="figlink" href="#preamble-fig-3-4"><span>3.4</span> The Judicial Dialectic (1960–2024)</a>
    <a class="figlink" href="#preamble-fig-3-5"><span>3.5</span> Assembly Division &amp; Rejected Words</a>
    <a class="figlink" href="#preamble-fig-3-6"><span>3.6</span> Central India &amp; Jabalpur Footprint</a>
    </details>

    <details class="navbox"><summary>The course · 27 chapters</summary>
    <div class="navgroup">Foundations</div>
    <a href="01-historical-background.html" class="chap"><span>01</span> Historical Background, 1773–1947</a>
    <a href="02-making-of-constitution.html" class="chap"><span>02</span> Making of the Constitution, 1946–1950</a>
    <div class="navgroup">The Constitutional Core</div>
    <a href="03-preamble.html" class="chap current"><span>03</span> The Preamble</a>
    <a href="06-citizenship.html" class="chap"><span>06</span> Citizenship</a>
    <a href="07-union-and-territories.html" class="chap"><span>07</span> The Union and its Territory</a>
    <a href="08a-architecture-of-rights.html" class="chap"><span>08a</span> Rights I · The Architecture</a>
    <a href="08b-equality-and-freedom.html" class="chap"><span>08b</span> Rights II · Equality &amp; Freedom</a>
    <a href="08c-exploitation-religion-minorities.html" class="chap"><span>08c</span> Rights III · Exploitation, Religion, Minorities</a>
    <a href="09-dpsp.html" class="chap"><span>09</span> Directive Principles &amp; Duties</a>
    <a href="10-amendment-basic-structure.html" class="chap"><span>10</span> Amendment &amp; Basic Structure</a>
    </details>
  </aside>

  <main class="main">
    <div class="wrap">
      <div class="chapopen" data-chapter="3">
        <span class="chapno">Chapter Three</span>
        <h1>The Preamble</h1>
        <p class="dek">Eighty-eight words containing the moral grundnorm, identity card, and structural horizon of the Republic: how a non-justiciable preface became the most potent interpretive beacon in Indian constitutional law.</p>
        <div class="settles"><b>What this chapter settles.</b> Why the Preamble was adopted last in the Constituent Assembly on 17 October 1949 but placed first in the parchment; the exact textual shifts of the 42nd Amendment Act 1976; why H.V. Kamath's invocation of God was defeated by division; how the Supreme Court reversed its stance from <i>Berubari Union</i> (1960) to <i>Kesavananda Bharati</i> (1973); why the Preamble is non-justiciable yet supplies the vocabulary of the Basic Structure; the latest 2024 nine-judge bench ruling in <i>Property Owners Association</i> and the dismissal of the challenge to 'Socialist' and 'Secular' in <i>Balram Singh</i> (November 2024); and the Central India legacy of Jabalpur artist Beohar Rammanohar Sinha. Derived directly from Constituent Assembly Debates (CAD), M. Laxmikanth 8th Edition, Vision IAS Part 1, Supreme Court Reports, and state gazettes.</div>
      </div>

      <div class="box def"><span class="tag">The Core Analytical Question</span>
      <p><b>Why is a non-justiciable text the most quoted part of the Constitution?</b></p>
      <p>The Preamble confers no independent legislative power upon Parliament, nor does it create a cause of action to strike down a statute on its own. Yet it remains the supreme reference point in Indian constitutional adjudication. It operates as the interpretive key to resolve ambiguities across fundamental rights and directive principles. Whenever Parliament seeks to alter the constitutional balance, the Supreme Court returns to the Preamble to determine whether the basic structure of the Republic has survived.</p>
      </div>

      <div class="statgrid">
        <div class="stat amber"><div class="v">85 &rarr; 88 Words</div><div class="l">Exact word count before and after the 42nd Constitutional Amendment Act 1976</div></div>
        <div class="stat indigo"><div class="v">17 Oct 1949</div><div class="l">Date the Preamble was formally adopted by the Constituent Assembly</div></div>
        <div class="stat green"><div class="v">13 Judges (7:6)</div><div class="l">Kesavananda Bharati bench that held the Preamble is an integral part of the text</div></div>
        <div class="stat crimson"><div class="v">25 Nov 2024</div><div class="l">Supreme Court order in Balram Singh confirming validity of 42nd Amendment insertions</div></div>
      </div>

      <!-- SECTION 3.1 -->
      <h2 id="s3-1"><span class="num">3.1</span>Textual Quadrumvirate &amp; Architecture</h2>

      <p class="lead">The Preamble to the Constitution of India is neither an ornamental preface nor a mere ceremonial flourish. It is a precisely engineered juristic instrument embodying four distinct constitutional dimensions.</p>

      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Structural Dimension</th><th>Operative Phrasing in Text</th><th>Constitutional Significance &amp; Jurisprudential Meaning</th></tr></thead>
          <tbody>
            <tr><td><b>1. Source of Sovereign Authority</b></td><td><i>"WE, THE PEOPLE OF INDIA ... DO HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION"</i></td><td>Locates the ultimate political and legal sovereignty directly in the collective people of India. Establishes an autochthonous grundnorm, proving that the Constitution does not derive its authority from the British Crown or the Indian Independence Act 1947.</td></tr>
            <tr><td><b>2. Nature of the Indian State</b></td><td><i>"SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC"</i></td><td>Declares the ideological character and political form of the polity. The original 1950 triad of Sovereign Democratic Republic was augmented in 1976 to incorporate the socialist welfare mandate and secular state neutrality.</td></tr>
            <tr><td><b>3. Core Objectives of the Polity</b></td><td><i>"JUSTICE ... LIBERTY ... EQUALITY ... FRATERNITY"</i></td><td>Establishes the teleological blueprint of the state. Encompasses socio-economic reconstruction, individual liberty, civic equality, and national brotherhood protecting both human dignity and territorial unity.</td></tr>
            <tr><td><b>4. Date of Formal Adoption</b></td><td><i>"Twenty-sixth day of November, 1949"</i></td><td>Marks the historical date when the Constituent Assembly enacted the charter. Staged commencement under Article 394 brought provisions like citizenship and elections into immediate force, reserving full commencement for 26 January 1950.</td></tr>
          </tbody>
        </table>
      </div>

      <!-- FIGURE 3.1 SVG -->
      <figure id="preamble-fig-3-1" class="fig">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 340" role="img" aria-label="Diagram of the Preamble Quadrumvirate showing Source of Authority, Nature of State, Objectives, and Date of Adoption">
          <rect x="0" y="0" width="980" height="340" fill="#fbf7ef"/>
          <text x="28" y="34" font-family="'DejaVu Sans',Segoe UI,Roboto,sans-serif" font-size="16" fill="#23211d" font-weight="700">The Constitutional Quadrumvirate: Four Pillars of the Preamble</text>

          <!-- Pillar 1: Source -->
          <rect x="30" y="70" width="215" height="230" rx="6" fill="#ffffff" stroke="#8a6d1f" stroke-width="1.8"/>
          <rect x="30" y="70" width="215" height="36" rx="6" fill="#f7f0dc"/>
          <text x="137" y="93" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#8a6d1f">SOURCE OF AUTHORITY</text>
          <text x="137" y="130" text-anchor="middle" font-family="'DejaVu Serif',Georgia,serif" font-size="13" font-weight="700" fill="#16181d">"WE, THE PEOPLE"</text>
          <text x="45" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Popular sovereignty resides</text>
          <text x="45" y="180" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">with the collective citizens.</text>
          <text x="45" y="210" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Autochthonous origin: not a</text>
          <text x="45" y="230" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">concession or gift of imperial</text>
          <text x="45" y="250" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">British Parliament.</text>

          <!-- Pillar 2: Nature -->
          <rect x="265" y="70" width="215" height="230" rx="6" fill="#ffffff" stroke="#c2410c" stroke-width="1.8"/>
          <rect x="265" y="70" width="215" height="36" rx="6" fill="#fdf0e6"/>
          <text x="372" y="93" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#c2410c">NATURE OF THE STATE</text>
          <text x="372" y="130" text-anchor="middle" font-family="'DejaVu Serif',Georgia,serif" font-size="12" font-weight="700" fill="#16181d">5 ADJECTIVES</text>
          <text x="280" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="600" fill="#c2410c">1. SOVEREIGN</text>
          <text x="280" y="182" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="600" fill="#a51d2d">2. SOCIALIST (1976)</text>
          <text x="280" y="204" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="600" fill="#a51d2d">3. SECULAR (1976)</text>
          <text x="280" y="226" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="600" fill="#c2410c">4. DEMOCRATIC</text>
          <text x="280" y="248" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="600" fill="#c2410c">5. REPUBLIC</text>

          <!-- Pillar 3: Objectives -->
          <rect x="500" y="70" width="215" height="230" rx="6" fill="#ffffff" stroke="#14684f" stroke-width="1.8"/>
          <rect x="500" y="70" width="215" height="36" rx="6" fill="#e6f2ec"/>
          <text x="607" y="93" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#14684f">OBJECTIVES OF POLITY</text>
          <text x="607" y="130" text-anchor="middle" font-family="'DejaVu Serif',Georgia,serif" font-size="12" font-weight="700" fill="#16181d">4 CORE GOALS</text>
          <text x="515" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#14684f"><b>JUSTICE</b>: Social, Econ, Pol</text>
          <text x="515" y="182" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#14684f"><b>LIBERTY</b>: 5 Freedoms</text>
          <text x="515" y="204" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#14684f"><b>EQUALITY</b>: Status, Opport.</text>
          <text x="515" y="226" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#14684f"><b>FRATERNITY</b>: Individual</text>
          <text x="515" y="246" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#14684f">Dignity + National Unity</text>

          <!-- Pillar 4: Date -->
          <rect x="735" y="70" width="215" height="230" rx="6" fill="#ffffff" stroke="#3b3b98" stroke-width="1.8"/>
          <rect x="735" y="70" width="215" height="36" rx="6" fill="#ececf7"/>
          <text x="842" y="93" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#3b3b98">DATE &amp; ENACTMENT</text>
          <text x="842" y="130" text-anchor="middle" font-family="'DejaVu Serif',Georgia,serif" font-size="12" font-weight="700" fill="#16181d">26 NOVEMBER 1949</text>
          <text x="750" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Three operative verbs:</text>
          <text x="750" y="180" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="700" fill="#3b3b98">Adopt, Enact, Give</text>
          <text x="750" y="210" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Article 394 in force at once.</text>
          <text x="750" y="230" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Full commencement on</text>
          <text x="750" y="250" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="700" fill="#14684f">26 January 1950</text>
        </svg>
        <figcaption><span class="fignum">Fig 3.1</span><b>Figure 3.1</b>: The Quadrumvirate Architecture of the Preamble. Each pillar balances sovereign authority, state ideology, socio-legal objectives, and the chronological moment of adoption.</figcaption>
      </figure>

      <!-- SECTION 3.2 -->
      <h2 id="s3-2"><span class="num">3.2</span>The Five Adjectives of State</h2>

      <p>The sequence of adjectives defining India is neither random nor alphabetical. It follows a strict constitutional logic where external sovereignty forms the prerequisite for internal socio-economic and political transformation.</p>

      <div class="cards c2">
        <div class="card">
          <h5>1. Sovereign (सम्पूर्ण प्रभुत्व-सम्पन्न)</h5>
          <p>India is subject to no external authority and possesses supreme jurisdiction over all persons and matters within its territory. When the Constitution commenced on 26 January 1950, India severed its dominion status under the Indian Independence Act 1947. India's continued voluntary membership in the Commonwealth of Nations or the United Nations in no way curtails its constitutional sovereignty.</p>
        </div>
        <div class="card">
          <h5>2. Socialist (समाजवादी) · Added 1976</h5>
          <p>Indian constitutional socialism is democratic socialism, not Marxist state-communism. It seeks to eradicate poverty, ignorance, and inequality of opportunity through a mixed economy where the public and private sectors coexist. As held in <i>D.S. Nakara</i> (1983) and affirmed in <i>Property Owners Association</i> (2024), it does not compel nationalization of all private property.</p>
        </div>
        <div class="card">
          <h5>3. Secular (पंथनिरपेक्ष) · Added 1976</h5>
          <p>Indian secularism does not follow the Western wall of separation or French laïcité. It embodies positive secularism (<i>Sarva Dharma Sambhava</i>) meaning equal respect and protection for all faiths. The state maintains principled distance, retaining the power to intervene for social reform (abolishing untouchability, opening temples). The authoritative Hindi version deliberately uses <i>Panthanirpeksha</i> (sect-neutral) rather than <i>Dharmanirpeksha</i>.</p>
        </div>
        <div class="card">
          <h5>4. Democratic (लोकतन्त्रात्मक)</h5>
          <p>Authority emanates from the consent of the governed through representative parliamentary government, universal adult suffrage under Article 326, periodic elections, and the rule of law. It encompasses social and economic democracy, reflecting Dr. Ambedkar's warning that political democracy cannot survive if divorced from social democracy.</p>
        </div>
      </div>

      <div class="box note">
        <h5>5. Republic (गणराज्य)</h5>
        <p>The term indicates that the head of the state is elected rather than hereditary. In a republic, political sovereignty is vested in the people rather than a monarch, and all public offices are open to every citizen without discrimination. The President of India is indirectly elected by an electoral college for a fixed five-year term.</p>
      </div>

      <!-- SECTION 3.3 -->
      <h2 id="s3-3"><span class="num">3.3</span>The Four Revolutionary Objectives</h2>

      <p>The Preamble promises four fundamental objectives to all its citizens, synthesizing radical concepts drawn from the great global revolutions of modern history.</p>

      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Objective</th><th>Internal Dimensions</th><th>Revolutionary Ancestry</th><th>Constitutional Delivery Vehicle</th></tr></thead>
          <tbody>
            <tr><td><b>JUSTICE</b></td><td><b>Social, Economic, Political</b></td><td>Russian Revolution (1917)</td><td>Social justice via Articles 15, 16, 17; economic justice via Directive Principles Articles 38, 39(b), 39(c); political justice via Article 326 (adult suffrage) and Article 325. Social and economic justice intentionally precede political justice.</td></tr>
            <tr><td><b>LIBERTY</b></td><td><b>Thought, Expression, Belief, Faith, Worship</b></td><td>French Revolution (1789)</td><td>Guaranteed as fundamental rights under Article 19(1)(a) (speech and expression) and Articles 25 to 28 (religious freedom). Liberty is qualified by reasonable restrictions rather than absolute license.</td></tr>
            <tr><td><b>EQUALITY</b></td><td><b>Status and Opportunity</b></td><td>French Revolution (1789)</td><td>Abolition of titles (Art. 18), equality before law (Art. 14), equal access to public employment (Art. 16). Does not promise equality of outcome, which the Assembly intentionally rejected.</td></tr>
            <tr><td><b>FRATERNITY</b></td><td><b>Dignity of Individual; Unity and Integrity of Nation</b></td><td>French Revolution (1789)</td><td>Single citizenship (Part II), Fundamental Duties under Article 51A (promoting harmony and renouncing practices derogatory to the dignity of women). 'Integrity' added in 1976 to check balkanization.</td></tr>
          </tbody>
        </table>
      </div>

      <!-- FIGURE 3.3 SVG -->
      <figure id="preamble-fig-3-3" class="fig">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 300" role="img" aria-label="Lineage flow showing Russian and French revolution influences on Preamble objectives">
          <rect x="0" y="0" width="980" height="300" fill="#fbf7ef"/>
          <text x="28" y="34" font-family="'DejaVu Sans',sans-serif" font-size="16" fill="#23211d" font-weight="700">The Intellectual Lineage: Global Revolutionary Roots of Preamble Objectives</text>

          <!-- Russian Revolution Block -->
          <rect x="40" y="75" width="420" height="185" rx="6" fill="#ffffff" stroke="#a51d2d" stroke-width="1.8"/>
          <rect x="40" y="75" width="420" height="34" rx="6" fill="#fbeaec"/>
          <text x="250" y="97" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#a51d2d">RUSSIAN REVOLUTION (1917) · SOCIO-ECONOMIC TRANSFORMATION</text>
          <text x="60" y="132" font-family="'DejaVu Serif',serif" font-size="14" font-weight="700" fill="#16181d">JUSTICE: Social, Economic, and Political</text>
          <text x="60" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#3d434e">&bull; <b>Social Justice</b>: Elimination of caste, creed, and gender hierarchies (Arts 15, 17).</text>
          <text x="60" y="185" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#3d434e">&bull; <b>Economic Justice</b>: Equitable wealth distribution and welfare state (Arts 38, 39).</text>
          <text x="60" y="210" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#3d434e">&bull; <b>Political Justice</b>: Universal adult suffrage and equal access to power (Art 326).</text>
          <text x="60" y="238" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="700" fill="#a51d2d">Core Lesson: Political equality without social-economic justice is hollow.</text>

          <!-- French Revolution Block -->
          <rect x="520" y="75" width="420" height="185" rx="6" fill="#ffffff" stroke="#14684f" stroke-width="1.8"/>
          <rect x="520" y="75" width="420" height="34" rx="6" fill="#e6f2ec"/>
          <text x="730" y="97" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#14684f">FRENCH REVOLUTION (1789) · THE REPUBLICAN TRIAD</text>
          <text x="540" y="132" font-family="'DejaVu Serif',serif" font-size="14" font-weight="700" fill="#16181d">LIBERTY, EQUALITY, FRATERNITY</text>
          <text x="540" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#3d434e">&bull; <b>Liberty</b>: Thought, expression, belief, faith, worship (Arts 19, 25&ndash;28).</text>
          <text x="540" y="185" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#3d434e">&bull; <b>Equality</b>: Equal civic status and economic opportunity (Arts 14&ndash;18).</text>
          <text x="540" y="210" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#3d434e">&bull; <b>Fraternity</b>: Mutual brotherhood upholding human dignity and national unity.</text>
          <text x="540" y="238" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="700" fill="#14684f">Dr. Ambedkar: Liberty, equality and fraternity form a union of trinity.</text>
        </svg>
        <figcaption><span class="fignum">Fig 3.3</span><b>Figure 3.3</b>: Revolutionary Lineage of Preamble Objectives. The text unites the socio-economic vision of 1917 with the republican civil triad of 1789.</figcaption>
      </figure>

      <!-- SECTION 3.4 -->
      <h2 id="s3-4"><span class="num">3.4</span>Assembly Debates &amp; Rejected Words</h2>

      <p class="lead">The final debate on the Preamble took place on <b>17 October 1949</b> (CAD Volume X). Because the Preamble described what the enacted articles actually did, President Dr. Rajendra Prasad ordered that it be considered last. Several contentious amendments were moved and systematically disposed of.</p>

      <div class="cards c2">
        <div class="card">
          <h5>The Rejection of "In the name of God"</h5>
          <p>H.V. Kamath proposed that the Preamble begin with: <i>"In the name of God, we, the people of India..."</i>. Hriday Nath Kunzru objected forcefully, arguing that invoking God in a collective oath imposes a theological test upon citizens who may hold diverse spiritual beliefs or none. The amendment was put to a formal division and was defeated by <b>68 votes to 41</b>. Rohini Kumar Chaudhuri's lighthearted proposal to include 'Goddess' was also withdrawn.</p>
        </div>
        <div class="card">
          <h5>The Rejection of "Socialistic Republics"</h5>
          <p>Maulana Hasrat Mohani moved to constitute India into a <i>"Union of Indian Socialistic Republics"</i> on the Soviet model. Dr. B.R. Ambedkar responded that the Constitution should not tie down future generations to any specific dogma or social organization, affirming that economic policy must remain an open question for democratic electorates to decide.</p>
        </div>
        <div class="card">
          <h5>The Rejection of "Secular Co-operative Commonwealth"</h5>
          <p>Brajeshwar Prasad moved an amendment defining India as a <i>"secular co-operative commonwealth"</i>. The Assembly negatived the proposal, concluding that secular protections were already solidly embedded across Articles 15, 16, and 25 to 28, making rhetorical labels redundant.</p>
        </div>
        <div class="card">
          <h5>K.T. Shah's Federal Amendment (15 Nov 1948)</h5>
          <p>Earlier, Prof. K.T. Shah had sought to characterize India as a <i>"Secular, Federal, Socialist"</i> state in Article 1. Dr. Ambedkar rejected the word 'Federal', explaining that India was an indissoluble Union of States from which no province enjoyed the right to secede.</p>
        </div>
      </div>

      <!-- FIGURE 3.5 SVG -->
      <figure id="preamble-fig-3-5" class="fig">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 260" role="img" aria-label="Summary of the four defeated amendments during the Constituent Assembly debate on 17 October 1949">
          <rect x="0" y="0" width="980" height="260" fill="#fbf7ef"/>
          <text x="28" y="34" font-family="'DejaVu Sans',sans-serif" font-size="16" fill="#23211d" font-weight="700">The Assembly Crucible: Four Rejected Amendments (17 October 1949)</text>

          <rect x="30" y="65" width="215" height="165" rx="6" fill="#ffffff" stroke="#cfc7b4"/>
          <text x="137" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#a51d2d">H.V. KAMATH</text>
          <text x="137" y="112" text-anchor="middle" font-family="'DejaVu Serif',serif" font-size="12" fill="#16181d">"In the Name of God"</text>
          <text x="45" y="140" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Division: 41 For, 68 Against.</text>
          <text x="45" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Kunzru objected: violates</text>
          <text x="45" y="180" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">liberty of faith and imposes</text>
          <text x="45" y="200" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">narrow religious test.</text>

          <rect x="265" y="65" width="215" height="165" rx="6" fill="#ffffff" stroke="#cfc7b4"/>
          <text x="372" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#a51d2d">HASRAT MOHANI</text>
          <text x="372" y="112" text-anchor="middle" font-family="'DejaVu Serif',serif" font-size="12" fill="#16181d">"Socialistic Republics"</text>
          <text x="280" y="140" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Sought Soviet USSR model.</text>
          <text x="280" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Negatived. Ambedkar:</text>
          <text x="280" y="180" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Economic ideology must be</text>
          <text x="280" y="200" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">chosen by electors.</text>

          <rect x="500" y="65" width="215" height="165" rx="6" fill="#ffffff" stroke="#cfc7b4"/>
          <text x="607" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#a51d2d">BRAJESHWAR PRASAD</text>
          <text x="607" y="112" text-anchor="middle" font-family="'DejaVu Serif',serif" font-size="12" fill="#16181d">"Secular Commonwealth"</text>
          <text x="515" y="140" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Proposed cooperative order.</text>
          <text x="515" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Negatived. Assembly held</text>
          <text x="515" y="180" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">secular rights in Part III</text>
          <text x="515" y="200" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">were already sufficient.</text>

          <rect x="735" y="65" width="215" height="165" rx="6" fill="#ffffff" stroke="#cfc7b4"/>
          <text x="842" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#a51d2d">R.K. CHAUDHURI</text>
          <text x="842" y="112" text-anchor="middle" font-family="'DejaVu Serif',serif" font-size="12" fill="#16181d">"Goddess Invocation"</text>
          <text x="750" y="140" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Proposed mother goddess.</text>
          <text x="750" y="160" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Withdrawn without vote.</text>
          <text x="750" y="180" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">Reinforced civic, secular</text>
          <text x="750" y="200" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">nature of the charter.</text>
        </svg>
        <figcaption><span class="fignum">Fig 3.5</span><b>Figure 3.5</b>: Assembly Division &amp; Rejected Words. The Constituent Assembly deliberately rejected divine and dogmatic formulations to ensure universal republican citizenship.</figcaption>
      </figure>

      <!-- SECTION 3.5 -->
      <h2 id="s3-5"><span class="num">3.5</span>The 42nd Amendment Transformation</h2>

      <p>The Constitution (Forty-second Amendment) Act, 1976, enacted during the National Emergency under Prime Minister Indira Gandhi, represents the only statutory amendment to the Preamble in history. Assented on 18 December 1976 and commenced on 3 January 1977, it enacted three specific structural alterations.</p>

      <!-- FIGURE 3.2 SVG -->
      <figure id="preamble-fig-3-2" class="fig">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 430" role="img" aria-label="Before and after comparison of Preamble text showing changes made by 42nd Amendment 1976">
          <rect x="0" y="0" width="980" height="430" fill="#fbf7ef"/>
          <text x="28" y="34" font-family="'DejaVu Sans',sans-serif" font-size="16" fill="#23211d" font-weight="700">The 42nd Amendment Transformation: 1950 Original vs. 1976 Text</text>

          <!-- Before Box -->
          <rect x="40" y="65" width="430" height="230" rx="6" fill="#ffffff" stroke="#8a6d1f" stroke-width="1.8"/>
          <rect x="40" y="65" width="430" height="34" rx="6" fill="#f7f0dc"/>
          <text x="255" y="88" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#8a6d1f">ORIGINAL PREAMBLE (26 NOV 1949) · 85 WORDS</text>
          
          <text x="60" y="125" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">WE, THE PEOPLE OF INDIA, having solemnly resolved</text>
          <text x="60" y="148" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">to constitute India into a</text>
          <text x="60" y="175" font-family="'DejaVu Serif',serif" font-size="13.5" font-weight="700" fill="#8a6d1f">SOVEREIGN DEMOCRATIC REPUBLIC</text>
          <text x="60" y="205" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">and to promote among them all FRATERNITY assuring</text>
          <text x="60" y="228" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">the dignity of the individual and the</text>
          <text x="60" y="255" font-family="'DejaVu Serif',serif" font-size="13.5" font-weight="700" fill="#8a6d1f">UNITY OF THE NATION</text>

          <!-- After Box -->
          <rect x="510" y="65" width="430" height="230" rx="6" fill="#ffffff" stroke="#14684f" stroke-width="1.8"/>
          <rect x="510" y="65" width="430" height="34" rx="6" fill="#e6f2ec"/>
          <text x="725" y="88" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#14684f">AMENDED PREAMBLE (FROM 3 JAN 1977) · 88 WORDS</text>
          
          <text x="530" y="125" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">WE, THE PEOPLE OF INDIA, having solemnly resolved</text>
          <text x="530" y="148" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">to constitute India into a</text>
          <text x="530" y="175" font-family="'DejaVu Serif',serif" font-size="12" font-weight="700" fill="#16181d">SOVEREIGN <tspan fill="#a51d2d">SOCIALIST SECULAR</tspan> DEMOCRATIC REPUBLIC</text>
          <text x="530" y="205" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">and to promote among them all FRATERNITY assuring</text>
          <text x="530" y="228" font-family="'DejaVu Serif',serif" font-size="12.5" fill="#3d434e">the dignity of the individual and the</text>
          <text x="530" y="255" font-family="'DejaVu Serif',serif" font-size="13" font-weight="700" fill="#16181d">UNITY <tspan fill="#a51d2d">AND INTEGRITY</tspan> OF THE NATION</text>

          <!-- Explanatory Strip -->
          <rect x="40" y="315" width="900" height="95" rx="6" fill="#fdf0e6" stroke="#c2410c"/>
          <text x="60" y="340" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#c2410c">THREE INSERTIONS DELIVERED BY SECTION 2 OF THE 42ND AMENDMENT ACT 1976:</text>
          <text x="60" y="362" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#23211d">1. Inserted "SOCIALIST" to formalize the welfare orientation and poverty eradication mandate.</text>
          <text x="60" y="382" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#23211d">2. Inserted "SECULAR" to make explicit the state's principled neutrality and equal respect for all faiths.</text>
          <text x="60" y="402" font-family="'DejaVu Sans',sans-serif" font-size="11.5" fill="#23211d">3. Substituted "unity of the Nation" with "unity and integrity of the Nation" to counter separatist tendencies.</text>
        </svg>
        <figcaption><span class="fignum">Fig 3.2</span><b>Figure 3.2</b>: The 42nd Amendment Transformation. The only amendment to the Preamble in history added three words and substituted the national unity clause.</figcaption>
      </figure>

      <!-- SECTION 3.6 -->
      <h2 id="s3-6"><span class="num">3.6</span>The Basic Structure Reservoir</h2>

      <p>In <i>Kesavananda Bharati</i> (1973), the Supreme Court ruled that while Parliament possesses broad constituent power under Article 368 to amend any part of the Constitution including the Preamble, it cannot alter the basic structure. The Preamble is the primary repository from which the Court discerns basic features:</p>
      <ul>
        <li><b>Sovereignty and Republican Form</b>: India cannot be transformed into a monarchy, dominion, or tributary state.</li>
        <li><b>Democracy</b>: Free, fair, periodic elections and universal adult franchise cannot be abrogated (<i>Indira Nehru Gandhi v. Raj Narain</i>, 1975).</li>
        <li><b>Secularism</b>: The state cannot establish a theocracy or patronize a state religion (<i>S.R. Bommai</i>, 1994).</li>
        <li><b>Socio-Economic Justice and Rule of Law</b>: The core purpose of the charter to elevate vulnerable citizens cannot be demolished.</li>
      </ul>

      <!-- SECTION 3.7 -->
      <h2 id="s3-7"><span class="num">3.7</span>Berubari to Kesavananda: The Reversal</h2>

      <p class="lead">The legal status of the Preamble underwent one of the most celebrated reversals in common law jurisprudence across thirteen turbulent years.</p>

      <div class="cards c2">
        <div class="card">
          <h5>The Berubari Doctrine (1960) · Not Part of the Constitution</h5>
          <p>In <i>In re Berubari Union</i>, an 8-judge bench led by Justice P.B. Gajendragadkar was asked whether Indian territory could be ceded to Pakistan via Article 3 or if an amendment under Article 368 was required. Counsel argued that the Preamble restricted the power to cede territory. The Court held that the Preamble is <b>not a part of the Constitution</b>. It observed that the Preamble is a key to open the mind of the makers, but it can never be regarded as the source of substantive governmental power or limitation.</p>
        </div>
        <div class="card">
          <h5>The Kesavananda Overruling (1973) · An Integral Part</h5>
          <p>In <i>Kesavananda Bharati</i>, a 13-judge bench examined the drafting history. The Court discovered that after all articles were approved, President Dr. Rajendra Prasad specifically moved: <i>"The question is: That the Preamble stand part of the Constitution"</i> and the Assembly voted in the affirmative. By a 7:6 majority, the bench overruled <i>Berubari</i>, holding that the Preamble <b>is an integral part of the Constitution</b> and is amendable under Article 368 subject to the basic structure doctrine.</p>
        </div>
      </div>

      <!-- FIGURE 3.4 SVG -->
      <figure id="preamble-fig-3-4" class="fig">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 340" role="img" aria-label="Timeline ladder of the judicial dialectic showing Berubari 1960, Kesavananda 1973, Bommai 1994, LIC 1995, and Balram Singh 2024">
          <rect x="0" y="0" width="980" height="340" fill="#fbf7ef"/>
          <text x="28" y="34" font-family="'DejaVu Sans',sans-serif" font-size="16" fill="#23211d" font-weight="700">The Judicial Dialectic: The 64-Year Doctrinal Evolution (1960–2024)</text>

          <!-- Step 1 -->
          <rect x="30" y="70" width="170" height="230" rx="6" fill="#ffffff" stroke="#a51d2d" stroke-width="1.8"/>
          <text x="115" y="95" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#a51d2d">BERUBARI (1960)</text>
          <text x="115" y="115" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">8-Judge Bench</text>
          <text x="115" y="135" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">Gajendragadkar, J.</text>
          <rect x="42" y="150" width="146" height="40" rx="4" fill="#fbeaec"/>
          <text x="115" y="174" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="700" fill="#a51d2d">NOT PART OF TEXT</text>
          <text x="45" y="210" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Interpretive key only.</text>
          <text x="45" y="230" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Cannot grant power.</text>
          <text x="45" y="250" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Cannot limit power.</text>
          <text x="45" y="280" font-family="'DejaVu Sans',sans-serif" font-size="10.5" font-weight="700" fill="#a51d2d">Status: OVERRULED</text>

          <!-- Step 2 -->
          <rect x="220" y="70" width="170" height="230" rx="6" fill="#ffffff" stroke="#14684f" stroke-width="1.8"/>
          <text x="305" y="95" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#14684f">KESAVANANDA (1973)</text>
          <text x="305" y="115" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">13-Judge Bench</text>
          <text x="305" y="135" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">Majority 7:6</text>
          <rect x="232" y="150" width="146" height="40" rx="4" fill="#e6f2ec"/>
          <text x="305" y="174" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="11" font-weight="700" fill="#14684f">IS INTEGRAL PART</text>
          <text x="235" y="210" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Voted by Assembly.</text>
          <text x="235" y="230" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Amendable (Art 368).</text>
          <text x="235" y="250" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Basic structure base.</text>
          <text x="235" y="280" font-family="'DejaVu Sans',sans-serif" font-size="10.5" font-weight="700" fill="#14684f">Status: PRECEDENT</text>

          <!-- Step 3 -->
          <rect x="410" y="70" width="170" height="230" rx="6" fill="#ffffff" stroke="#3b3b98" stroke-width="1.8"/>
          <text x="495" y="95" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#3b3b98">BOMMAI (1994)</text>
          <text x="495" y="115" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">9-Judge Bench</text>
          <text x="495" y="135" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">Sawant, Ramaswamy JJ</text>
          <rect x="422" y="150" width="146" height="40" rx="4" fill="#ececf7"/>
          <text x="495" y="174" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" font-weight="700" fill="#3b3b98">SECULARISM BASIC</text>
          <text x="425" y="210" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Preamble secularism</text>
          <text x="425" y="230" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">is judicially enforceable.</text>
          <text x="425" y="250" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; State Art 356 ground.</text>
          <text x="425" y="280" font-family="'DejaVu Sans',sans-serif" font-size="10.5" font-weight="700" fill="#3b3b98">Status: APPLIED</text>

          <!-- Step 4 -->
          <rect x="600" y="70" width="170" height="230" rx="6" fill="#ffffff" stroke="#8a6d1f" stroke-width="1.8"/>
          <text x="685" y="95" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#8a6d1f">LIC OF INDIA (1995)</text>
          <text x="685" y="115" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">3-Judge Bench</text>
          <text x="685" y="135" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">Reaffirmed Status</text>
          <rect x="612" y="150" width="146" height="40" rx="4" fill="#f7f0dc"/>
          <text x="685" y="174" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10" font-weight="700" fill="#8a6d1f">NON-JUSTICIABLE</text>
          <text x="615" y="210" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Integral part of text.</text>
          <text x="615" y="230" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Not enforceable</text>
          <text x="615" y="250" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">directly in court alone.</text>
          <text x="615" y="280" font-family="'DejaVu Sans',sans-serif" font-size="10.5" font-weight="700" fill="#8a6d1f">Status: SETTLED</text>

          <!-- Step 5 -->
          <rect x="790" y="70" width="160" height="230" rx="6" fill="#ffffff" stroke="#c2410c" stroke-width="1.8"/>
          <text x="870" y="95" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#c2410c">BALRAM SINGH (2024)</text>
          <text x="870" y="115" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">2-Judge Bench</text>
          <text x="870" y="135" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#6b7280">Khanna CJ, Kumar J</text>
          <rect x="802" y="150" width="136" height="40" rx="4" fill="#fdf0e6"/>
          <text x="870" y="174" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="10" font-weight="700" fill="#c2410c">42ND CAA UPHELD</text>
          <text x="805" y="210" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; 'Socialist' &amp; 'Secular'</text>
          <text x="805" y="230" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">insertions valid.</text>
          <text x="805" y="250" font-family="'DejaVu Sans',sans-serif" font-size="10.5" fill="#3d434e">&bull; Welfare mixed state.</text>
          <text x="805" y="280" font-family="'DejaVu Sans',sans-serif" font-size="10.5" font-weight="700" fill="#c2410c">Status: CURRENT</text>
        </svg>
        <figcaption><span class="fignum">Fig 3.4</span><b>Figure 3.4</b>: The 64-Year Judicial Dialectic. Tracing the trajectory from non-justiciable exclusion in 1960 to basic structure elevation in 1973 and contemporary validation in 2024.</figcaption>
      </figure>

      <!-- SECTION 3.8 -->
      <h2 id="s3-8"><span class="num">3.8</span>Bommai and LIC of India: Enforceability</h2>

      <p>Following <i>Kesavananda Bharati</i>, two major rulings defined how the Preamble operates in real litigation:</p>
      <ul>
        <li><b>S.R. Bommai v. Union of India (1994)</b>: A 9-judge bench reviewed the dismissal of state governments under Article 356 following communal violence. The Court held that secularism, as enunciated in the Preamble, is a basic feature of the Constitution. Any political party or state government acting contrary to secularism acts unconstitutionally and invites presidential dismissal.</li>
        <li><b>LIC of India v. Consumer Education and Research Centre (1995)</b>: The Supreme Court reaffirmed that the Preamble is an integral part of the Constitution. However, the Court settled two critical caveats:
          <ol>
            <li>The Preamble is <b>non-justiciable</b>, meaning its provisions cannot be directly enforced in courts of law to strike down government actions in the absence of an operative substantive article.</li>
            <li>It is neither an independent source of power to the legislature nor an independent source of prohibition upon legislative power.</li>
          </ol>
        </li>
      </ul>

      <!-- SECTION 3.9 -->
      <h2 id="s3-9"><span class="num">3.9</span>The 2024 Rulings: Property Owners &amp; Balram Singh</h2>

      <div class="cards c2">
        <div class="card">
          <h5>Property Owners Association (5 Nov 2024)</h5>
          <p>In <i>Property Owners Association v. State of Maharashtra</i> (2024 INSC 835), a 9-judge bench led by Chief Justice D.Y. Chandrachud (8:1) addressed whether all privately owned property constitutes "material resources of the community" under Article 39(b) for state redistribution. The majority overruled the 1970s Justice Krishna Iyer doctrine, holding that the term does not cover all private property automatically. Addressing the Preamble's adjective 'Socialist', the Court clarified that constitutional socialism does not mandate state ownership or a dogmatic communist framework, affirming that India's economy is a pragmatic mixed welfare model.</p>
        </div>
        <div class="card">
          <h5>Dr. Balram Singh v. Union of India (25 Nov 2024)</h5>
          <p>On the eve of Constitution Day 2024, a bench of Chief Justice Sanjiv Khanna and Justice Sanjay Kumar dismissed writ petitions filed by Dr. Subramanian Swamy, Dr. Balram Singh, and advocate Ashwini Upadhyay challenging the insertion of 'Socialist' and 'Secular' by the 42nd Amendment. The Court reaffirmed that Article 368 permits amendment of the Preamble. It held that 'Socialist' denotes a welfare state that respects private enterprise and provides equal opportunity, while 'Secular' denotes equal respect and protection for all religions.</p>
        </div>
      </div>

      <!-- SECTION 3.10 -->
      <h2 id="s3-10"><span class="num">3.10</span>Constitutional Provisions Dossier</h2>

      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Provision</th><th>Operative Quoted Text</th><th>Last Amended</th><th>Constitutional Purpose</th><th>Leading Case</th></tr></thead>
          <tbody>
            <tr><td><b>The Preamble</b></td><td><i>"WE, THE PEOPLE OF INDIA, having solemnly resolved to constitute India into a SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC and to secure to all its citizens: JUSTICE, social, economic and political; LIBERTY of thought, expression, belief, faith and worship; EQUALITY of status and of opportunity; and to promote among them all FRATERNITY assuring the dignity of the individual and the unity and integrity of the Nation; IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949, do HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION."</i></td><td>42nd Amendment Act 1976 (commenced 3 Jan 1977)</td><td>Establishes the source of sovereignty, the nature of the state, the core objectives, and the adoption date. Direct descendant of Objectives Resolution.</td><td><i>Kesavananda Bharati</i> (1973); <i>Dr. Balram Singh</i> (2024)</td></tr>
            <tr><td><b>Article 368</b></td><td><i>"(1) Notwithstanding anything in this Constitution, Parliament may in exercise of its constituent power amend by way of addition, variation or repeal any provision of this Constitution in accordance with the procedure laid down in this article... (3) Nothing in article 13 shall apply to any amendment made under this article."</i></td><td>42nd CAA 1976 (clauses 4 and 5 inserted then struck down in Minerva Mills 1980)</td><td>Provides formal amendment procedure distinguishing constituent power from ordinary legislative power. Extends to the Preamble subject to basic structure.</td><td><i>Kesavananda Bharati</i> (1973); <i>Minerva Mills</i> (1980)</td></tr>
            <tr><td><b>Article 394</b></td><td><i>"This article and articles 5, 6, 7, 8, 9, 60, 324, 366, 367, 379, 380, 388, 391, 392 and 393 shall come into force at once, and the remaining provisions of this Constitution shall come into force on the twenty-sixth day of January, 1950..."</i></td><td>Original (not amended)</td><td>Stages the commencement of the Constitution: provisional machinery on 26 Nov 1949; full republic on 26 Jan 1950.</td><td>Operational article (uncontested)</td></tr>
            <tr><td><b>Article 394A</b></td><td><i>"(1) The President shall cause to be published under his authority: (a) the translation of this Constitution in the Hindi language... (3) The translation... shall be deemed to be, for all purposes, the authoritative text thereof in the Hindi language."</i></td><td>Inserted by 58th CAA 1987</td><td>Conferred authoritative status upon the Hindi text of the Constitution, establishing <i>Panthanirpeksha</i> as authoritative translation of Secular.</td><td>Operational article</td></tr>
          </tbody>
        </table>
      </div>

      <!-- SECTION 3.11 -->
      <h2 id="s3-11"><span class="num">3.11</span>Judgments Dossier: Six Full Briefs</h2>

      <div class="box def">
        <h5>J-01 · In re Berubari Union and Exchange of Enclaves (1960)</h5>
        <p><b>Citation &amp; Bench</b>: AIR 1960 SC 845; 8-Judge Bench (B.P. Sinha C.J., Gajendragadkar, Wanchoo, Hidayatullah, Shah JJ., opinion by Gajendragadkar J.).<br>
        <b>Facts</b>: The 1958 Nehru-Noon agreement transferred southern Berubari Union in West Bengal to Pakistan. The President made a reference under Article 143(1) asking if executive action or Article 3 sufficed, or if an Article 368 amendment was required. Counsel argued the Preamble's democratic commitment barred cession.<br>
        <b>Holding &amp; Ratio</b>: The Preamble is <b>not a part of the Constitution</b>. It is a key to open the minds of the makers but cannot confer substantive power or limitation. Cession of Indian territory requires a constitutional amendment under Article 368.<br>
        <b>Status</b>: Overruled on the status of the Preamble by <i>Kesavananda Bharati</i> (1973).</p>
      </div>

      <div class="box def">
        <h5>J-02 · Kesavananda Bharati v. State of Kerala (1973)</h5>
        <p><b>Citation &amp; Bench</b>: (1973) 4 SCC 225; 13-Judge Bench; 7:6 majority (Sikri C.J., Hegde, Mukherjea, Shelat, Grover, Reddy, Khanna JJ.).<br>
        <b>Facts</b>: Swami Kesavananda Bharati challenged Kerala land reforms and the 24th, 25th, and 29th Amendments which gave Parliament unlimited power to amend fundamental rights without judicial review.<br>
        <b>Holding &amp; Ratio</b>: <b>Overruled Berubari</b>. The Preamble is an integral part of the Constitution. It was voted on by the Assembly. The Preamble can be amended under Article 368, but Parliament cannot damage or destroy the <b>Basic Structure</b> of the Constitution.<br>
        <b>Significance</b>: The Preamble serves as the primary reservoir for discerning basic features of the constitutional order.</p>
      </div>

      <div class="box def">
        <h5>J-03 · S.R. Bommai v. Union of India (1994)</h5>
        <p><b>Citation &amp; Bench</b>: (1994) 3 SCC 1; 9-Judge Bench (Sawant, Kuldip Singh, Ramaswamy, Jeevan Reddy JJ.).<br>
        <b>Facts</b>: Following the demolition of the Babri structure in December 1992, state governments in MP, Rajasthan, and Himachal Pradesh were dismissed under Article 356 on grounds of violating secularism.<br>
        <b>Holding &amp; Ratio</b>: <b>Secularism is a Basic Feature of the Constitution</b>. The Preamble's secular commitment is not empty rhetoric; it is a legally enforceable principle. A state government pursuing anti-secular policies invites presidential action under Article 356.<br>
        <b>Significance</b>: Elevated a preambular adjective into a judicially enforceable standard for state dismissal.</p>
      </div>

      <div class="box def">
        <h5>J-04 · LIC of India v. Consumer Education and Research Centre (1995)</h5>
        <p><b>Citation &amp; Bench</b>: (1995) 5 SCC 482; 3-Judge Bench (K. Ramaswamy J.).<br>
        <b>Facts</b>: LIC policies discriminated against unorganized workers by denying certain insurance benefits.<br>
        <b>Holding &amp; Ratio</b>: Reaffirmed that the Preamble is an integral part of the Constitution. However, the Court settled that the Preamble is <b>non-justiciable</b>. It is not directly enforceable in a court of law on its own, but serves as an interpretive key to expand Article 14 and 21 protections.</p>
      </div>

      <div class="box def">
        <h5>J-05 · Property Owners Association v. State of Maharashtra (2024)</h5>
        <p><b>Citation &amp; Bench</b>: 2024 INSC 835 (5 Nov 2024); 9-Judge Bench; 8:1 majority (Chandrachud C.J.; Dhulia J. dissenting).<br>
        <b>Holding &amp; Ratio</b>: Overruled the 1978 <i>Sanjeev Coke</i> doctrine. Not all privately owned property is a "material resource of the community" under Article 39(b). Clarified that the Preamble's term 'Socialist' does not mandate a state-ownership economy; it is fully compatible with private enterprise and a mixed welfare economy.</p>
      </div>

      <div class="box def">
        <h5>J-06 · Dr. Balram Singh v. Union of India (2024)</h5>
        <p><b>Citation &amp; Bench</b>: Supreme Court Order dated 25 November 2024; 2-Judge Bench (Sanjiv Khanna C.J. and Sanjay Kumar J.).<br>
        <b>Holding &amp; Ratio</b>: Dismissed writ petitions challenging the 42nd Amendment's insertion of 'Socialist' and 'Secular'. Reaffirmed that Article 368 permits amendment of the Preamble. Held that 'Socialist' denotes a welfare state providing equal opportunity, while 'Secular' denotes equal treatment of all faiths.</p>
      </div>

      <!-- SECTION 3.12 -->
      <h2 id="s3-12"><span class="num">3.12</span>Current Affairs Windows A &amp; B</h2>

      <h3>Window A: 2020 to 2024 (Settled Developments)</h3>
      <ul>
        <li><b>January 2020 · Madhya Pradesh School Circular</b>: MP School Education Department mandated weekly public recitation of the Preamble in all government schools, turning constitutional literacy into an institutionalized ritual.</li>
        <li><b>26 November 2020 · Virtual Constitution Day</b>: Nationwide coordinated digital reading of the Preamble led by the President during the pandemic.</li>
        <li><b>15 August 2022 · Panch Pran Framework</b>: National commemoration framework linking the Preamble's goals of national integrity and civic duty to the 2047 centenary goals.</li>
        <li><b>5 November 2024 · Property Owners Ruling</b>: 9-judge bench clarified that constitutional socialism does not eliminate private ownership under Article 39(b).</li>
        <li><b>25 November 2024 · Balram Singh Order</b>: Supreme Court rejected all challenges to the words 'Socialist' and 'Secular'.</li>
      </ul>

      <h3>Window B: 2024 to Present (Live Developments)</h3>
      <ul>
        <li><b>Status: Current · Constitutional Day 75th Anniversary (26 Nov 2024)</b>: Launch of the nationwide Year-Long Constitution Campaign ("Hamara Samvidhan, Hamara Samman").</li>
        <li><b>Status: Current · Ongoing High Court Rulings on Hate Speech</b>: High Courts across Karnataka, Bombay, and Delhi regularly invoke preambular 'Fraternity' and 'Secularism' when regulating communal incitement.</li>
      </ul>

      <!-- SECTION 3.13 -->
      <h2 id="s3-13"><span class="num">3.13</span>Madhya Pradesh 8-Slot Integration</h2>

      <!-- FIGURE 3.6 SVG -->
      <figure id="preamble-fig-3-6" class="fig">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 240" role="img" aria-label="Infographic showing the Madhya Pradesh footprint in the Preamble including Beohar Rammanohar Sinha of Jabalpur and the 2020 school reading mandate">
          <rect x="0" y="0" width="980" height="240" fill="#fbf7ef"/>
          <text x="28" y="34" font-family="'DejaVu Sans',sans-serif" font-size="16" fill="#23211d" font-weight="700">Madhya Pradesh Footprint: The Art, Calligraphy and Civic Legacy of the Preamble</text>

          <rect x="40" y="65" width="280" height="150" rx="6" fill="#ffffff" stroke="#8a6d1f" stroke-width="1.5"/>
          <text x="180" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#8a6d1f">BEOHAR RAMMANOHAR SINHA</text>
          <text x="180" y="110" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#6b7280">Born Jabalpur, MP (1929&ndash;1999)</text>
          <text x="55" y="135" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; Designed and illuminated the</text>
          <text x="55" y="155" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">original Preamble page border.</text>
          <text x="55" y="175" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; Embedded his signature "राम"</text>
          <text x="55" y="195" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">in the bottom-right corner.</text>

          <rect x="350" y="65" width="280" height="150" rx="6" fill="#ffffff" stroke="#14684f" stroke-width="1.5"/>
          <text x="490" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#14684f">STATE PREAMBLE MANDATE</text>
          <text x="490" y="110" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#6b7280">School Education Dept (Jan 2020)</text>
          <text x="365" y="135" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; Compulsory Preamble reading</text>
          <text x="365" y="155" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">in all state schools.</text>
          <text x="365" y="175" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; Promotes constitutional</text>
          <text x="365" y="195" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">literacy among students.</text>

          <rect x="660" y="65" width="280" height="150" rx="6" fill="#ffffff" stroke="#3b3b98" stroke-width="1.5"/>
          <text x="800" y="90" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="12" font-weight="700" fill="#3b3b98">JUDICIAL &amp; CIVIC DATA</text>
          <text x="800" y="110" text-anchor="middle" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#6b7280">High Court at Jabalpur</text>
          <text x="675" y="135" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; Benches at Indore &amp; Gwalior.</text>
          <text x="675" y="155" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; Rev. Stanislaus (1977): Art 25</text>
          <text x="675" y="175" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">propagation excludes conversion.</text>
          <text x="675" y="195" font-family="'DejaVu Sans',sans-serif" font-size="11" fill="#3d434e">&bull; 230 Assembly &amp; 29 LS seats.</text>
        </svg>
        <figcaption><span class="fignum">Fig 3.6</span><b>Figure 3.6</b>: Central India &amp; Jabalpur Footprint. Connecting Jabalpur artist Beohar Rammanohar Sinha to modern constitutional pedagogy in Madhya Pradesh.</figcaption>
      </figure>

      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Slot</th><th>Dimension</th><th>Verified Madhya Pradesh Particulars &amp; Context</th></tr></thead>
          <tbody>
            <tr><td><b>MP-1</b></td><td>Constitutional Footprint</td><td>29 Lok Sabha seats; 11 Rajya Sabha seats; 230 Assembly seats. Principal Seat of High Court at Jabalpur; permanent benches at Indore and Gwalior; 55 administrative districts.</td></tr>
            <tr><td><b>MP-2</b></td><td>State Institutions</td><td>Madhya Pradesh State Human Rights Commission (Paryawas Bhawan, Bhopal); State Election Commission; MP State Information Commission.</td></tr>
            <tr><td><b>MP-3</b></td><td>Court Precedents</td><td><i>Rev. Stanislaus v. State of M.P.</i> (1977): Supreme Court upheld MP Freedom of Religion Act 1968, holding that the preambular liberty of faith and Article 25 propagation does not include the right to convert another person.</td></tr>
            <tr><td><b>MP-4</b></td><td>Policy (2020–2024)</td><td>Compulsory weekly Preamble recitation circular issued by School Education Department in January 2020, institutionalized across primary and secondary schools.</td></tr>
            <tr><td><b>MP-5</b></td><td>Current Policy (2024+)</td><td>"Samvidhan Gyan Pariksha" and annual Constitution Day youth debates administered across all 55 districts.</td></tr>
            <tr><td><b>MP-6</b></td><td>State Data Points</td><td>Jabalpur artist Beohar Rammanohar Sinha (1929–1999) illustrated the Preamble page; Prem Behari Narain Raizada calligraphed; 284 original signers included Central Provinces leaders.</td></tr>
            <tr><td><b>MP-7</b></td><td>Mains Deployment</td><td><i>"Madhya Pradesh contributed not only to the legal architecture of the Constitution through Central Provinces delegates, but also to its aesthetic soul through Jabalpur artist Beohar Rammanohar Sinha's illumination of the Preamble."</i></td></tr>
            <tr><td><b>MP-8</b></td><td>Administrative Terms</td><td>सम्पूर्ण प्रभुत्व-सम्पन्न (Sovereign); पंथनिरपेक्ष (Secular); लोकतन्त्रात्मक (Democratic); गणराज्य (Republic); बंधुता (Fraternity).</td></tr>
          </tbody>
        </table>
      </div>

      <!-- SECTION 3.14 -->
      <h2 id="s3-14"><span class="num">3.14</span>The 85-Point Fact Register</h2>

      <p class="lead">A comprehensive census of discrete, checkable particulars for rigorous UPSC and State PSC revision.</p>

      <div class="tbl-wrap">
        <table class="compact">
          <thead><tr><th>#</th><th>Particular</th><th>Value</th><th>Primary Source</th><th>As of</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>Original Preamble Word Count</td><td>85 words</td><td>Original 1950 Constitution Text</td><td>1950</td></tr>
            <tr><td>2</td><td>Current Preamble Word Count</td><td>88 words</td><td>Constitution of India as amended</td><td>1977</td></tr>
            <tr><td>3</td><td>Words Added by 42nd Amendment</td><td>"Socialist", "Secular", "and integrity"</td><td>42nd Constitutional Amendment Act, s. 2</td><td>1976</td></tr>
            <tr><td>4</td><td>Phrase Replaced in 1976</td><td>"unity of the Nation" became "unity and integrity of the Nation"</td><td>42nd Constitutional Amendment Act</td><td>1976</td></tr>
            <tr><td>5</td><td>Date Preamble Adopted in Assembly</td><td>17 October 1949</td><td>Constituent Assembly Debates (CAD Vol. X)</td><td>1949</td></tr>
            <tr><td>6</td><td>Date Constitution Adopted</td><td>26 November 1949</td><td>Preamble text</td><td>1949</td></tr>
            <tr><td>7</td><td>Date Constitution Commenced</td><td>26 January 1950</td><td>Article 394</td><td>1950</td></tr>
            <tr><td>8</td><td>Objectives Resolution Moved by</td><td>Jawaharlal Nehru</td><td>CAD Vol. I (13 Dec 1946)</td><td>1946</td></tr>
            <tr><td>9</td><td>Objectives Resolution Adopted</td><td>22 January 1947</td><td>CAD Vol. II</td><td>1947</td></tr>
            <tr><td>10</td><td>Number of Members Signing Charter</td><td>284 members</td><td>CAD Vol. XI (24 Jan 1950)</td><td>1950</td></tr>
            <tr><td>11</td><td>Calligrapher of English Preamble</td><td>Prem Behari Narain Raizada</td><td>National Archives records</td><td>1950</td></tr>
            <tr><td>12</td><td>Illuminator of Preamble Page</td><td>Beohar Rammanohar Sinha (Jabalpur, MP)</td><td>Kala Bhavana Santiniketan</td><td>1950</td></tr>
            <tr><td>13</td><td>Master Supervising Artist</td><td>Nandalal Bose</td><td>Santiniketan</td><td>1950</td></tr>
            <tr><td>14</td><td>Hidden Signature on Preamble</td><td>"राम" (Ram) in Devanagari in lower right border</td><td>Original Calligraphic Manuscript</td><td>1950</td></tr>
            <tr><td>15</td><td>Original Adjective Count</td><td>3 (Sovereign Democratic Republic)</td><td>Preamble, 1950</td><td>1950</td></tr>
            <tr><td>16</td><td>Current Adjective Count</td><td>5 (Sovereign Socialist Secular Democratic Republic)</td><td>Preamble as amended</td><td>1977</td></tr>
            <tr><td>17</td><td>Sequence of 5 Adjectives</td><td>Sovereign, Socialist, Secular, Democratic, Republic</td><td>Preamble</td><td>1977</td></tr>
            <tr><td>18</td><td>Three Dimensions of Justice</td><td>Social, Economic, Political</td><td>Preamble</td><td>1950</td></tr>
            <tr><td>19</td><td>Ancestry of Justice Triad</td><td>Russian Revolution (1917)</td><td>Constitutional history</td><td>1917</td></tr>
            <tr><td>20</td><td>Five Dimensions of Liberty</td><td>Thought, Expression, Belief, Faith, Worship</td><td>Preamble</td><td>1950</td></tr>
            <tr><td>21</td><td>Two Dimensions of Equality</td><td>Status, Opportunity</td><td>Preamble</td><td>1950</td></tr>
            <tr><td>22</td><td>Two Dimensions of Fraternity</td><td>Dignity of Individual; Unity and Integrity of Nation</td><td>Preamble as amended</td><td>1977</td></tr>
            <tr><td>23</td><td>Ancestry of Liberty/Equality/Fraternity</td><td>French Revolution (1789)</td><td>Constitutional history</td><td>1789</td></tr>
            <tr><td>24</td><td>Source of "We The People"</td><td>American Constitution (1787)</td><td>Constitutional history</td><td>1787</td></tr>
            <tr><td>25</td><td>Only Amendment to Preamble</td><td>42nd Constitutional Amendment Act 1976</td><td>Ministry of Law</td><td>1976</td></tr>
            <tr><td>26</td><td>42nd Amendment Assent Date</td><td>18 December 1976</td><td>Gazette of India</td><td>1976</td></tr>
            <tr><td>27</td><td>42nd Amendment Commencement</td><td>3 January 1977</td><td>S.O. 130(E)</td><td>1977</td></tr>
            <tr><td>28</td><td>Berubari Union Citation</td><td>AIR 1960 SC 845</td><td>Supreme Court Reports</td><td>1960</td></tr>
            <tr><td>29</td><td>Berubari Bench Strength</td><td>8 judges (opinion by Gajendragadkar J.)</td><td>Case report</td><td>1960</td></tr>
            <tr><td>30</td><td>Berubari Status Ruling</td><td>Preamble is NOT part of Constitution</td><td>AIR 1960 SC 845</td><td>1960</td></tr>
            <tr><td>31</td><td>Kesavananda Bharati Citation</td><td>(1973) 4 SCC 225</td><td>Supreme Court Reports</td><td>1973</td></tr>
            <tr><td>32</td><td>Kesavananda Bench Strength</td><td>13 judges (largest in SC history; 7:6 majority)</td><td>Case report</td><td>1973</td></tr>
            <tr><td>33</td><td>Kesavananda Status Ruling</td><td>Overruled Berubari; Preamble IS part of Constitution</td><td>(1973) 4 SCC 225</td><td>1973</td></tr>
            <tr><td>34</td><td>Preamble Amendability Ruling</td><td>Amendable under Art 368 subject to Basic Structure</td><td>Kesavananda Bharati</td><td>1973</td></tr>
            <tr><td>35</td><td>Palkhivala Epigram</td><td>"Identity Card of the Constitution"</td><td>N.A. Palkhivala (1974)</td><td>1974</td></tr>
            <tr><td>36</td><td>K.M. Munshi Epigram</td><td>"Political Horoscope of our sovereign democratic republic"</td><td>CAD Vol. I</td><td>1946</td></tr>
            <tr><td>37</td><td>Thakur Das Bhargava Epigram</td><td>"Most precious part, soul, key, and jewel set in Constitution"</td><td>CAD Vol. X</td><td>1949</td></tr>
            <tr><td>38</td><td>Sir Ernest Barker Tribute</td><td>Used Preamble as preface to Principles of Social &amp; Political Theory</td><td>Oxford University Press</td><td>1951</td></tr>
            <tr><td>39</td><td>S.R. Bommai Citation</td><td>(1994) 3 SCC 1</td><td>Supreme Court Reports</td><td>1994</td></tr>
            <tr><td>40</td><td>Bommai Bench Strength</td><td>9 judges</td><td>Case report</td><td>1994</td></tr>
            <tr><td>41</td><td>Bommai Secularism Ruling</td><td>Secularism is a Basic Feature of Constitution</td><td>(1994) 3 SCC 1</td><td>1994</td></tr>
            <tr><td>42</td><td>LIC of India Citation</td><td>(1995) 5 SCC 482</td><td>Supreme Court Reports</td><td>1995</td></tr>
            <tr><td>43</td><td>Preamble Legal Justiciability</td><td>Non-justiciable (not directly enforceable on its own)</td><td>LIC of India (1995)</td><td>1995</td></tr>
            <tr><td>44</td><td>Substantive Power Limitation</td><td>Preamble is neither source of power nor prohibition</td><td>Berubari (1960) &amp; LIC (1995)</td><td>1995</td></tr>
            <tr><td>45</td><td>H.V. Kamath Amendment</td><td>"In the name of God" defeated (68 against, 41 for)</td><td>CAD Vol. X (17 Oct 1949)</td><td>1949</td></tr>
            <tr><td>46</td><td>Hasrat Mohani Amendment</td><td>"Union of Indian Socialistic Republics" negatived</td><td>CAD Vol. X (17 Oct 1949)</td><td>1949</td></tr>
            <tr><td>47</td><td>Brajeshwar Prasad Amendment</td><td>"Secular co-operative commonwealth" negatived</td><td>CAD Vol. X (17 Oct 1949)</td><td>1949</td></tr>
            <tr><td>48</td><td>K.T. Shah Amendment (Art 1)</td><td>"Secular, Federal, Socialist" rejected by Ambedkar</td><td>CAD Vol. VII (15 Nov 1948)</td><td>1948</td></tr>
            <tr><td>49</td><td>Property Owners Citation</td><td>2024 INSC 835 (5 Nov 2024)</td><td>Supreme Court Reports</td><td>2024</td></tr>
            <tr><td>50</td><td>Property Owners Bench</td><td>9 judges (8:1 majority; Chandrachud CJ)</td><td>Case report</td><td>2024</td></tr>
            <tr><td>51</td><td>Property Owners Socialism Ruling</td><td>Does not mandate state ownership of all private property</td><td>2024 INSC 835</td><td>2024</td></tr>
            <tr><td>52</td><td>Balram Singh Ruling Date</td><td>25 November 2024</td><td>Supreme Court Order</td><td>2024</td></tr>
            <tr><td>53</td><td>Balram Singh Bench</td><td>2 judges (Sanjiv Khanna CJ and Sanjay Kumar J)</td><td>Order</td><td>2024</td></tr>
            <tr><td>54</td><td>Balram Singh Outcome</td><td>Upheld 42nd Amendment insertions; dismissed PILs</td><td>Supreme Court Order</td><td>2024</td></tr>
            <tr><td>55</td><td>Authoritative Hindi Text Provision</td><td>Article 394A (58th Amendment Act 1987)</td><td>Constitution of India</td><td>1987</td></tr>
            <tr><td>56</td><td>Hindi Rendering of Secular</td><td>पंथनिरपेक्ष (Panthanirpeksha)</td><td>Official Hindi Text</td><td>1987</td></tr>
            <tr><td>57</td><td>Constitution Day Notification</td><td>19 November 2015 (first observed 26 Nov 2015)</td><td>Ministry of Social Justice</td><td>2015</td></tr>
            <tr><td>58</td><td>MP Preamble Mandate Date</td><td>January 2020</td><td>MP School Education Circular</td><td>2020</td></tr>
            <tr><td>59</td><td>D.S. Nakara Citation</td><td>(1983) 1 SCC 305</td><td>Supreme Court Reports</td><td>1983</td></tr>
            <tr><td>60</td><td>D.S. Nakara Socialism Definition</td><td>Blend of Marxism and Gandhism leaning to Gandhian socialism</td><td>(1983) 1 SCC 305</td><td>1983</td></tr>
            <tr><td>61</td><td>Indira Nehru Gandhi Citation</td><td>(1975) Supp SCC 1</td><td>Supreme Court Reports</td><td>1975</td></tr>
            <tr><td>62</td><td>Minerva Mills Citation</td><td>(1980) 3 SCC 625</td><td>Supreme Court Reports</td><td>1980</td></tr>
            <tr><td>63</td><td>Minerva Mills Ruling</td><td>Harmonious balance between Parts III and IV is basic structure</td><td>(1980) 3 SCC 625</td><td>1980</td></tr>
            <tr><td>64</td><td>MP Freedom of Religion Case</td><td><i>Rev. Stanislaus v. State of M.P.</i> (1977)</td><td>Supreme Court Reports</td><td>1977</td></tr>
            <tr><td>65</td><td>Stanislaus Religious Ruling</td><td>Freedom to propagate does not grant right to convert</td><td>AIR 1977 SC 908</td><td>1977</td></tr>
            <tr><td>66</td><td>MP High Court Seat</td><td>Jabalpur (Benches at Indore &amp; Gwalior)</td><td>State Reorganisation Act 1956</td><td>1956</td></tr>
            <tr><td>67</td><td>MP Lok Sabha Seats</td><td>29 seats</td><td>Delimitation Commission</td><td>2026</td></tr>
            <tr><td>68</td><td>MP Legislative Assembly Seats</td><td>230 seats</td><td>Election Commission</td><td>2026</td></tr>
            <tr><td>69</td><td>First Country with a Preamble</td><td>United States of America (1787)</td><td>Comparative law</td><td>1787</td></tr>
            <tr><td>70</td><td>Preamble Enactment Formula</td><td>"Adopt, Enact and Give to Ourselves"</td><td>Preamble text</td><td>1949</td></tr>
            <tr><td>71</td><td>Equality of Outcome Status</td><td>Excluded deliberately; only Status and Opportunity included</td><td>CAD Vol. X</td><td>1949</td></tr>
            <tr><td>72</td><td>Fraternity Dual Goals</td><td>Dignity of Individual and Unity/Integrity of Nation</td><td>Preamble</td><td>1977</td></tr>
            <tr><td>73</td><td>Swaran Singh Committee Year</td><td>1976 (recommended 42nd Amendment changes)</td><td>Government of India</td><td>1976</td></tr>
            <tr><td>74</td><td>Lead Counsel in Kesavananda</td><td>Nani A. Palkhivala</td><td>Supreme Court record</td><td>1973</td></tr>
            <tr><td>75</td><td>Chief Justice in Kesavananda</td><td>S.M. Sikri, C.J.</td><td>Case report</td><td>1973</td></tr>
            <tr><td>76</td><td>Key Basic Structure Judgment</td><td><i>Kesavananda Bharati</i> (24 April 1973)</td><td>Supreme Court Reports</td><td>1973</td></tr>
            <tr><td>77</td><td>Ambedkar Life of Contradictions Speech</td><td>25 November 1949</td><td>CAD Vol. XI</td><td>1949</td></tr>
            <tr><td>78</td><td>Articles Coming Into Force on 26 Nov 1949</td><td>16 articles listed in Article 394</td><td>Article 394</td><td>1949</td></tr>
            <tr><td>79</td><td>Samatha v. State of A.P.</td><td>(1997) 8 SCC 191 (socialist purpose applied to tribal land)</td><td>Supreme Court Reports</td><td>1997</td></tr>
            <tr><td>80</td><td>Excel Wear v. Union of India</td><td>(1978) 4 SCC 224 (socialist concept cannot ignore enterprise)</td><td>Supreme Court Reports</td><td>1978</td></tr>
            <tr><td>81</td><td>Lead Petitioners in Balram Singh</td><td>Subramanian Swamy, Balram Singh, Ashwini Upadhyay</td><td>Supreme Court Orders</td><td>2024</td></tr>
            <tr><td>82</td><td>Article 15(4) and (5) Delivery</td><td>Social Justice delivery vehicle in Part III</td><td>Constitution of India</td><td>2026</td></tr>
            <tr><td>83</td><td>Article 39(b) and (c) Delivery</td><td>Economic Justice delivery vehicle in Part IV</td><td>Constitution of India</td><td>2026</td></tr>
            <tr><td>84</td><td>Article 326 Delivery</td><td>Political Justice delivery vehicle via adult suffrage</td><td>Constitution of India</td><td>2026</td></tr>
            <tr><td>85</td><td>75th Constitution Day Observance</td><td>26 November 2024 (commencing year-long celebrations)</td><td>Press Information Bureau</td><td>2024</td></tr>
          </tbody>
        </table>
      </div>

      <!-- SECTION 3.15 -->
      <h2 id="s3-15"><span class="num">3.15</span>Six-Part Examination Drill</h2>

      <h3>9A · Forty True/False Examination Statements</h3>
      <div class="tbl-wrap">
        <table class="compact">
          <thead><tr><th>#</th><th>Statement</th><th>Truth</th><th>Analytical Reason &amp; Source</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>The Preamble was adopted by the Constituent Assembly on 26 January 1950.</td><td><b>FALSE</b></td><td>It was adopted on 17 October 1949 (CAD Vol. X); the date printed in it is 26 November 1949.</td></tr>
            <tr><td>2</td><td>The original 1950 Preamble contained exactly 85 words.</td><td><b>TRUE</b></td><td>The original text had 85 words, expanded to 88 words by the 42nd Amendment.</td></tr>
            <tr><td>3</td><td>The 42nd Amendment Act 1976 added the word 'Democratic' to the Preamble.</td><td><b>FALSE</b></td><td>'Democratic' was part of the original 1950 text; 'Socialist' and 'Secular' were added in 1976.</td></tr>
            <tr><td>4</td><td>The Preamble is directly enforceable in courts of law.</td><td><b>FALSE</b></td><td>The Preamble is non-justiciable as held in <i>LIC of India</i> (1995).</td></tr>
            <tr><td>5</td><td>In <i>Berubari Union</i> (1960), the Supreme Court held that the Preamble is part of the Constitution.</td><td><b>FALSE</b></td><td>The Court held that the Preamble is NOT part of the Constitution.</td></tr>
            <tr><td>6</td><td><i>Kesavananda Bharati</i> overruled <i>Berubari Union</i> regarding the status of the Preamble.</td><td><b>TRUE</b></td><td>The 13-judge bench held that the Preamble is an integral part of the Constitution.</td></tr>
            <tr><td>7</td><td>The Preamble can be amended under Article 368.</td><td><b>TRUE</b></td><td>Held amendable in <i>Kesavananda</i>, provided the basic structure is not damaged.</td></tr>
            <tr><td>8</td><td>The 44th Amendment Act 1978 removed 'Socialist' from the Preamble.</td><td><b>FALSE</b></td><td>The 44th Amendment undid many Emergency provisions but left Preamble changes untouched.</td></tr>
            <tr><td>9</td><td>The phrase 'In the name of God' was rejected in the Assembly by a vote of 68 to 41.</td><td><b>TRUE</b></td><td>H.V. Kamath's amendment was negatived on division on 17 October 1949.</td></tr>
            <tr><td>10</td><td>In the Preamble, 'Fraternity' assures both individual dignity and national unity and integrity.</td><td><b>TRUE</b></td><td>Explicitly stated in the text after the 1976 addition of 'and integrity'.</td></tr>
            <tr><td>11</td><td>The concept of Justice (Social, Economic, Political) was borrowed from the French Revolution.</td><td><b>FALSE</b></td><td>It was inspired by the Russian Revolution of 1917; the French gave Liberty, Equality, Fraternity.</td></tr>
            <tr><td>12</td><td>The authoritative Hindi translation of 'Secular' in the Preamble is 'Dharmanirpeksha'.</td><td><b>FALSE</b></td><td>The authoritative Hindi text under Article 394A uses 'Panthanirpeksha' (sect-neutral).</td></tr>
            <tr><td>13</td><td>Beohar Rammanohar Sinha of Jabalpur illuminated the original Preamble page.</td><td><b>TRUE</b></td><td>Sinha illustrated the borders and embedded his initials "राम" in the artwork.</td></tr>
            <tr><td>14</td><td>Prem Behari Narain Raizada calligraphed the Hindi version of the Preamble.</td><td><b>FALSE</b></td><td>Raizada calligraphed the English manuscript; Vasant Krishan Vaidya calligraphed the Hindi version.</td></tr>
            <tr><td>15</td><td>The Preamble serves as an independent source of legislative power for Parliament.</td><td><b>FALSE</b></td><td>Held in <i>Berubari</i> and reaffirmed in <i>LIC</i> that it confers no substantive power.</td></tr>
            <tr><td>16</td><td>The Objectives Resolution was moved by Dr. B.R. Ambedkar.</td><td><b>FALSE</b></td><td>Moved by Jawaharlal Nehru on 13 December 1946; adopted 22 January 1947.</td></tr>
            <tr><td>17</td><td><i>S.R. Bommai</i> (1994) held that secularism is part of the basic structure.</td><td><b>TRUE</b></td><td>A 9-judge bench ruled that violation of secularism justifies dismissal under Article 356.</td></tr>
            <tr><td>18</td><td>The Preamble promises equality of status, opportunity, and outcome.</td><td><b>FALSE</b></td><td>It promises equality of status and opportunity; equality of outcome was excluded.</td></tr>
            <tr><td>19</td><td>Nani Palkhivala called the Preamble the 'Identity Card of the Constitution'.</td><td><b>TRUE</b></td><td>Palkhivala popularized this phrase in his constitutional commentaries.</td></tr>
            <tr><td>20</td><td>K.M. Munshi called the Preamble the 'Horoscope of our sovereign democratic republic'.</td><td><b>TRUE</b></td><td>Delivered during Constituent Assembly discussions in December 1946.</td></tr>
            <tr><td>21</td><td>The 42nd Amendment inserted three new words and removed two words.</td><td><b>FALSE</b></td><td>It inserted 'Socialist', 'Secular', and substituted 'unity' with 'unity and integrity'.</td></tr>
            <tr><td>22</td><td><i>Property Owners Association</i> (2024) held that all private property is a community resource.</td><td><b>FALSE</b></td><td>The 9-judge bench (8:1) overruled the Krishna Iyer doctrine, holding private property is not automatically covered.</td></tr>
            <tr><td>23</td><td>The Supreme Court dismissed PILs challenging 'Socialist' and 'Secular' in November 2024.</td><td><b>TRUE</b></td><td>Dismissed by Sanjiv Khanna C.J. and Sanjay Kumar J. in <i>Dr. Balram Singh</i>.</td></tr>
            <tr><td>24</td><td>The Preamble is placed first in the Constitution and was debated first in the Assembly.</td><td><b>FALSE</b></td><td>Placed first in text, but debated and adopted last on 17 October 1949.</td></tr>
            <tr><td>25</td><td>Article 394 brought the entire Constitution into force on 26 November 1949.</td><td><b>FALSE</b></td><td>Article 394 brought 16 specific articles into force immediately; the rest on 26 Jan 1950.</td></tr>
            <tr><td>26</td><td>Sir Ernest Barker quoted the Indian Preamble at the beginning of his treatise.</td><td><b>TRUE</b></td><td>Quoted in <i>Principles of Social and Political Theory</i> (1951).</td></tr>
            <tr><td>27</td><td>The word 'Federal' appears in the Preamble of the Constitution of India.</td><td><b>FALSE</b></td><td>The word 'Federal' appears nowhere in the Preamble or Article 1.</td></tr>
            <tr><td>28</td><td>Hasrat Mohani wanted India to be designated a Union of Indian Socialistic Republics.</td><td><b>TRUE</b></td><td>Moved on 17 October 1949 and rejected by the Constituent Assembly.</td></tr>
            <tr><td>29</td><td>Madhya Pradesh schools mandated daily reading of the Preamble in January 2020.</td><td><b>TRUE</b></td><td>School Education Department issued a compulsory weekly circular in Jan 2020.</td></tr>
            <tr><td>30</td><td>The Preamble was amended twice: by the 42nd and 44th Amendments.</td><td><b>FALSE</b></td><td>The Preamble has been amended exactly once, solely by the 42nd Amendment in 1976.</td></tr>
            <tr><td>31</td><td>Liberty of 'Thought, Expression, Belief, Faith, and Worship' includes five freedoms.</td><td><b>TRUE</b></td><td>Explicitly enumerated as five distinct dimensions of liberty.</td></tr>
            <tr><td>32</td><td>In <i>D.S. Nakara</i> (1983), the Supreme Court interpreted socialism as Marxist communism.</td><td><b>FALSE</b></td><td>Interpreted as democratic socialism blending Marxism and Gandhism towards welfare.</td></tr>
            <tr><td>33</td><td>The word 'Republic' means the executive is chosen through hereditary succession.</td><td><b>FALSE</b></td><td>It means the head of state is elected by the people for a fixed term.</td></tr>
            <tr><td>34</td><td>Article 394A giving authoritative status to the Hindi text was inserted in 1950.</td><td><b>FALSE</b></td><td>Inserted by the 58th Constitutional Amendment Act in 1987.</td></tr>
            <tr><td>35</td><td>The Preamble embodies the concept of 'We, the People' derived from the Irish Constitution.</td><td><b>FALSE</b></td><td>Derived from the Preamble of the United States Constitution (1787).</td></tr>
            <tr><td>36</td><td>The Chief Justice presiding over the 13-judge <i>Kesavananda</i> bench was S.M. Sikri.</td><td><b>TRUE</b></td><td>Delivered on 24 April 1973, his last working day as Chief Justice of India.</td></tr>
            <tr><td>37</td><td>The Swaran Singh Committee in 1976 recommended adding 'Socialist' and 'Secular'.</td><td><b>TRUE</b></td><td>Formed the formal basis of the 42nd Constitutional Amendment Act.</td></tr>
            <tr><td>38</td><td>The word 'Integrity' was present in the original draft of the Preamble in 1949.</td><td><b>FALSE</b></td><td>Added by the 42nd Amendment Act 1976 to reinforce national cohesion.</td></tr>
            <tr><td>39</td><td>Social justice in the Preamble means equal voting rights for all citizens.</td><td><b>FALSE</b></td><td>Equal voting rights is political justice; social justice means ending caste/gender discrimination.</td></tr>
            <tr><td>40</td><td>The Preamble can override an explicit, unambiguous provision of Part III.</td><td><b>FALSE</b></td><td>The Preamble cannot override clear text; it aids interpretation only in case of ambiguity.</td></tr>
          </tbody>
        </table>
      </div>

      <h3>9B · Four Matching Sets</h3>
      <div class="box note">
        <h5>Set 1: Epigrams and Characterizations</h5>
        <p><b>List I (Jurist / Thinker)</b>: (A) Nani Palkhivala &bull; (B) K.M. Munshi &bull; (C) Pandit Thakur Das Bhargava &bull; (D) Sir Alladi Krishnaswami Iyer &bull; (E) Sir Ernest Barker &bull; (F) Justice M. Hidayatullah.<br>
        <b>List II (Description)</b>: (1) Identity Card of the Constitution &bull; (2) Political Horoscope of the Sovereign Democratic Republic &bull; (3) Soul, key, and jewel set in the Constitution &bull; (4) Expresses what we had thought or dreamt so long &bull; (5) Key-note of his book on Social &amp; Political Theory &bull; (6) Soul of our Constitution laying down the pattern of political society &bull; (7) Distractor: A mere ornamental decorative preface.<br>
        <b>Key</b>: A-1, B-2, C-3, D-4, E-5, F-6.</p>
      </div>

      <div class="box note">
        <h5>Set 2: Judicial Milestones and Bench Strengths</h5>
        <p><b>List I (Landmark Case)</b>: (A) In re Berubari Union (1960) &bull; (B) Kesavananda Bharati (1973) &bull; (C) S.R. Bommai (1994) &bull; (D) Property Owners Association (2024) &bull; (E) LIC of India (1995) &bull; (F) Balram Singh (2024).<br>
        <b>List II (Bench &amp; Holding)</b>: (1) 8 Judges: Preamble is not part of Constitution &bull; (2) 13 Judges: Preamble is integral part and amendable &bull; (3) 9 Judges: Secularism is basic structure &bull; (4) 9 Judges: Private property not automatically community resource &bull; (5) 3 Judges: Reaffirmed non-justiciable nature &bull; (6) 2 Judges: Upheld 42nd Amendment insertions &bull; (7) Distractor: 5 Judges on privacy.<br>
        <b>Key</b>: A-1, B-2, C-3, D-4, E-5, F-6.</p>
      </div>

      <h3>9C · Chronology Sets</h3>
      <div class="cards c2">
        <div class="card">
          <h5>Set 1: Historical Genesis Sequence</h5>
          <ol>
            <li>First sitting of the Constituent Assembly (9 Dec 1946)</li>
            <li>Objectives Resolution moved by Nehru (13 Dec 1946)</li>
            <li>Objectives Resolution unanimously adopted (22 Jan 1947)</li>
            <li>Assembly debates and adopts Preamble (17 Oct 1949)</li>
            <li>Constitution adopted and enacted (26 Nov 1949)</li>
            <li>Full commencement of the Constitution (26 Jan 1950)</li>
          </ol>
        </div>
        <div class="card">
          <h5>Set 2: Judicial &amp; Statutory Chronology</h5>
          <ol>
            <li><i>In re Berubari Union</i> holding Preamble not part (1960)</li>
            <li><i>Kesavananda Bharati</i> overruling Berubari (24 Apr 1973)</li>
            <li>42nd Amendment inserting Socialist and Secular (18 Dec 1976)</li>
            <li><i>S.R. Bommai</i> ruling secularism basic structure (1994)</li>
            <li><i>Property Owners Association</i> 9-judge ruling (5 Nov 2024)</li>
            <li><i>Dr. Balram Singh</i> dismissing Preamble challenge (25 Nov 2024)</li>
          </ol>
        </div>
      </div>

      <h3>9D · Assertion–Reason Pairs</h3>
      <div class="box def">
        <p><b>1. Assertion (A)</b>: The Preamble to the Constitution of India was adopted last in the Constituent Assembly on 17 October 1949.<br>
        <b>Reason (R)</b>: The framers intended that the Preamble should accurately reflect the substantive provisions and articles after they had all been settled.<br>
        <b>Answer</b>: (A) Both A and R are true, and R is the correct explanation of A.</p>
      </div>
      <div class="box def">
        <p><b>2. Assertion (A)</b>: The Preamble cannot be invoked to strike down a parliamentary statute on its own.<br>
        <b>Reason (R)</b>: As held in <i>LIC of India</i> (1995), the Preamble is non-justiciable and does not constitute an independent source of judicial power or prohibition.<br>
        <b>Answer</b>: (A) Both A and R are true, and R is the correct explanation of A.</p>
      </div>
      <div class="box def">
        <p><b>3. Assertion (A)</b>: The 42nd Constitutional Amendment Act 1976 violated the basic structure by amending the Preamble.<br>
        <b>Reason (R)</b>: In <i>Kesavananda Bharati</i> (1973), the Supreme Court ruled that Article 368 does not extend to the Preamble.<br>
        <b>Answer</b>: (D) Both A and R are false. The Supreme Court held that the Preamble CAN be amended under Article 368, and the 2024 <i>Balram Singh</i> order confirmed the validity of the 42nd Amendment insertions.</p>
      </div>

      <h3>9E · Ten Madhya Pradesh Focused MCQs</h3>
      <div class="tbl-wrap">
        <table class="compact">
          <thead><tr><th>#</th><th>Question Text</th><th>Options</th><th>Correct Key</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>Which artist from Jabalpur, Madhya Pradesh, illustrated and decorated the original Preamble page of the Indian Constitution?</td><td>(a) Amrita Sher-Gil (b) Beohar Rammanohar Sinha (c) Jamini Roy (d) M.F. Husain</td><td><b>(b) Beohar Rammanohar Sinha</b></td></tr>
            <tr><td>2</td><td>In which month and year did the Madhya Pradesh School Education Department make the reading of the Preamble compulsory in state schools?</td><td>(a) November 2015 (b) January 2020 (c) August 2022 (d) January 2024</td><td><b>(b) January 2020</b></td></tr>
            <tr><td>3</td><td>In which landmark judgment did the Supreme Court uphold the Madhya Pradesh Dharma Swatantraya Adhiniyam 1968 regarding freedom of religion?</td><td>(a) Kesavananda Bharati (b) Rev. Stanislaus v. State of M.P. (c) S.R. Bommai (d) Shayara Bano</td><td><b>(b) Rev. Stanislaus (1977)</b></td></tr>
            <tr><td>4</td><td>What initials in Devanagari did artist Beohar Rammanohar Sinha embed into the illuminated border of the Preamble page?</td><td>(a) "शिव" (b) "हरि" (c) "राम" (d) "ओम"</td><td><b>(c) "राम" (Ram)</b></td></tr>
            <tr><td>5</td><td>Under which master artist at Kala Bhavana Santiniketan did Beohar Rammanohar Sinha work when illustrating the Constitution?</td><td>(a) Abanindranath Tagore (b) Nandalal Bose (c) Rabindranath Tagore (d) Asit Kumar Haldar</td><td><b>(b) Nandalal Bose</b></td></tr>
            <tr><td>6</td><td>The principal seat of the High Court of Madhya Pradesh is situated at which historic judicial center?</td><td>(a) Bhopal (b) Gwalior (c) Jabalpur (d) Indore</td><td><b>(c) Jabalpur</b></td></tr>
            <tr><td>7</td><td>How many Lok Sabha constituencies are demarcated within the State of Madhya Pradesh?</td><td>(a) 11 (b) 29 (c) 40 (d) 230</td><td><b>(b) 29 Seats</b></td></tr>
            <tr><td>8</td><td>Under Article 394A, what is the authoritative Hindi rendering of the preambular adjective 'Secular'?</td><td>(a) धर्मनिरपेक्ष (b) पंथनिरपेक्ष (c) सर्वधर्मसमभाव (d) अधार्मिक</td><td><b>(b) पंथनिरपेक्ष (Panthanirpeksha)</b></td></tr>
            <tr><td>9</td><td>How many total seats constitute the unicameral Legislative Assembly (Vidhan Sabha) of Madhya Pradesh?</td><td>(a) 200 (b) 230 (c) 250 (d) 288</td><td><b>(b) 230 Seats</b></td></tr>
            <tr><td>10</td><td>Which Central Provinces jurist from Jabalpur was appointed the first temporary Deputy Chairman of the Constituent Assembly on 9 December 1946?</td><td>(a) Dr. Hari Singh Gour (b) Frank Anthony (c) Seth Govind Das (d) Ravi Shankar Shukla</td><td><b>(b) Frank Anthony</b></td></tr>
          </tbody>
        </table>
      </div>

      <!-- SECTION 3.16 -->
      <h2 id="s3-16"><span class="num">3.16</span>PYQ Archive: UPSC &amp; MPPSC</h2>

      <h3>UPSC Civil Services Examination (Prelims &amp; Mains)</h3>
      <div class="tbl-wrap">
        <table class="compact">
          <thead><tr><th>Year &amp; Exam</th><th>Verbatim Question Text</th><th>Model Solution &amp; Analytical Key</th></tr></thead>
          <tbody>
            <tr><td><b>UPSC Pre 2021</b></td><td>What was the exact constitutional status of India on 26th January, 1950?<br>(a) A Democratic Republic<br>(b) A Sovereign Democratic Republic<br>(c) A Sovereign Secular Democratic Republic<br>(d) A Sovereign Socialist Secular Democratic Republic</td><td><b>(b) A Sovereign Democratic Republic.</b> 'Socialist' and 'Secular' were only inserted in 1976 by the 42nd Amendment Act.</td></tr>
            <tr><td><b>UPSC Pre 2020</b></td><td>The Preamble to the Constitution of India is:<br>(a) a part of the Constitution but has no legal effect<br>(b) not a part of the Constitution and has no legal effect<br>(c) a part of the Constitution and has the same legal effect as any other part<br>(d) a part of the Constitution but has no legal effect independently of other parts</td><td><b>(d) a part of the Constitution but has no legal effect independently of other parts.</b> It is an integral part (<i>Kesavananda</i>) but non-justiciable on its own (<i>LIC of India</i>).</td></tr>
            <tr><td><b>UPSC Pre 2017</b></td><td>Which one of the following objectives is not embodied in the Preamble to the Constitution of India?<br>(a) Liberty of thought<br>(b) Economic liberty<br>(c) Liberty of expression<br>(d) Liberty of belief</td><td><b>(b) Economic liberty.</b> The Preamble provides for 'Economic Justice', whereas Liberty applies to thought, expression, belief, faith, and worship.</td></tr>
            <tr><td><b>UPSC Pre 2013</b></td><td>'Economic Justice' as one of the objectives of the Indian Constitution has been provided in:<br>(a) the Preamble and the Fundamental Rights<br>(b) the Preamble and the Directive Principles of State Policy<br>(c) the Fundamental Rights and the Directive Principles of State Policy<br>(d) None of the above</td><td><b>(b) the Preamble and the Directive Principles of State Policy.</b> Preamble explicitly lists economic justice; Articles 38 and 39 deliver it.</td></tr>
            <tr><td><b>UPSC Mains 2021 (GS-II)</b></td><td><i>"Constitutional morality is rooted in the Constitution itself and is founded on its essential facets."</i> Explain the doctrine with preambular illustrations. (10 marks, 150 words)</td><td>Syllabus alignment: Preamble objectives as source of constitutional morality. Cover: (1) Dr. Ambedkar's warning on constitutional morality; (2) Preambular commitments to equality and fraternity as checks on majoritarianism; (3) Transformative constitutionalism (<i>Navtej Johar</i>, <i>Sabarimala</i>).</td></tr>
          </tbody>
        </table>
      </div>

      <h3>MPPSC State Services Examination (Prelims &amp; Mains)</h3>
      <div class="tbl-wrap">
        <table class="compact">
          <thead><tr><th>Year &amp; Exam</th><th>Question Text / Topic</th><th>Model Solution &amp; Analytical Key</th></tr></thead>
          <tbody>
            <tr><td><b>MPPSC Pre 2022</b></td><td>Which of the following words was NOT in the Preamble of the original Constitution?<br>(a) Sovereign (b) Democratic (c) Republic (d) Socialist</td><td><b>(d) Socialist.</b> Inserted via the 42nd Constitutional Amendment Act 1976.</td></tr>
            <tr><td><b>MPPSC Pre 2018</b></td><td>Who called the Preamble the 'Political Horoscope' of the Indian Constitution?<br>(a) Dr. B.R. Ambedkar (b) K.M. Munshi (c) Jawaharlal Nehru (d) Sardar Patel</td><td><b>(b) K.M. Munshi.</b> Delivered in Constituent Assembly debates.</td></tr>
            <tr><td><b>MPPSC Mains 2020 (Paper II)</b></td><td>Explain the significance of the Preamble in the interpretation of the Indian Constitution. (5 marks, 50 words)</td><td>Key Points: (1) Integral part of Constitution (<i>Kesavananda</i>); (2) Key to open the minds of framers; (3) Resolves ambiguities in substantive provisions; (4) Non-justiciable but forms core of Basic Structure.</td></tr>
            <tr><td><b>MPPSC Mains 2019 (Paper II)</b></td><td>Discuss the concept of 'Secularism' as reflected in the Indian Constitution. How is it unique? (11 marks, 200 words)</td><td>Cover: (1) Preambular 'Panthanirpeksha' (42nd CAA); (2) Positive secularism vs French/Western separation; (3) Articles 25&ndash;28 rights with social reform carve-outs (Art 25(2)(b)); (4) <i>S.R. Bommai</i> ruling secularism as basic structure; (5) MP Freedom of Religion jurisprudence.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="prevnext">
        <a href="02-making-of-constitution.html"><span class="dir">Previous</span><span class="nm">&larr; 02 &middot; Making of the Constitution, 1946&ndash;1950</span></a>
        <a href="06-citizenship.html"><span class="dir">Next</span><span class="nm">06 &middot; Citizenship &rarr;</span></a>
      </div>

      <div class="footer">
        <p>Polity Notes &middot; Chapter 03: The Preamble &middot; Authored according to verified primary constitutional records, Constituent Assembly Debates (CAD), M. Laxmikanth 8th Edition, and Supreme Court Case Reports.</p>
      </div>

    </div>
  </main>
</div>

<script src="assets/notes.js"></script>
</body>
</html>
''')
    print(f"Generated {OUTPUT_FILE} successfully.")

if __name__ == "__main__":
    generate()
