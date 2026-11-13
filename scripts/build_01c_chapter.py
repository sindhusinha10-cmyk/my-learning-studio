import os
import re

os.makedirs('subjects/polity/02-production/_temp', exist_ok=True)

# CSS Header template matching 01b
css_header = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 01C: Crown Rule and Transfer of Power (1858 to 1950)</title>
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
}
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  color: var(--text-main);
  background: var(--bg-page);
  line-height: 1.65;
  margin: 0;
  padding: 0;
}
.container {
  max-width: 900px;
  margin: 0 auto;
  padding: 32px 24px 64px;
  background: var(--bg-card);
  box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.station {
  margin-bottom: 48px;
  padding-bottom: 32px;
  border-bottom: 2px solid #e5e7eb;
}
.station:last-of-type {
  border-bottom: none;
}
.kicker {
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--accent);
  margin: 0 0 8px;
}
h1 {
  font-size: 2rem;
  color: var(--primary);
  line-height: 1.25;
  margin: 0 0 12px;
}
.meta {
  font-size: 0.875rem;
  color: var(--text-muted);
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid #e5e7eb;
}
.abstract {
  background: #f1f5f9;
  border-left: 4px solid var(--primary-accent);
  padding: 16px 20px;
  margin-bottom: 36px;
  border-radius: 0 var(--radius) var(--radius) 0;
  font-size: 0.95rem;
  color: #334155;
}
h2 {
  font-size: 1.45rem;
  color: var(--primary);
  margin: 28px 0 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid #f1f5f9;
}
h3 {
  font-size: 1.15rem;
  color: #1e3a8a;
  margin: 20px 0 10px;
}
p {
  margin: 0 0 16px;
  font-size: 0.95rem;
}
ul, ol {
  margin: 0 0 16px 24px;
  font-size: 0.95rem;
}
li {
  margin-bottom: 6px;
}
.visual-box {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius);
  padding: 20px;
  margin: 24px 0;
}
.visual-box h3 {
  margin-top: 0;
  color: #1e293b;
}
.svg-wrap {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 12px;
  margin: 16px 0;
  overflow-x: auto;
}
.text-twin {
  background: #f1f5f9;
  border-left: 4px solid #64748b;
  padding: 12px 16px;
  font-size: 0.875rem;
  color: #334155;
  margin-top: 12px;
  border-radius: 0 6px 6px 0;
}
.sketch-box {
  background: #fffbeb;
  border: 1px dashed #f59e0b;
  padding: 12px 16px;
  font-size: 0.875rem;
  color: #92400e;
  margin-top: 12px;
  border-radius: 6px;
}
.exam-trap {
  background: #fff1f2;
  border-left: 4px solid #f43f5e;
  padding: 12px 16px;
  font-size: 0.875rem;
  color: #9f1239;
  margin: 16px 0;
  border-radius: 0 6px 6px 0;
}
.model-box {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius);
  margin-bottom: 16px;
  overflow: hidden;
}
.model-header {
  background: #f1f5f9;
  padding: 10px 16px;
  font-weight: 700;
  font-size: 0.9rem;
  color: #1e293b;
  border-bottom: 1px solid #cbd5e1;
}
.model-content {
  padding: 14px 16px;
  font-size: 0.9rem;
  color: #334155;
  line-height: 1.55;
}
.badge-tag {
  display: inline-block;
  padding: 2px 8px;
  font-size: 0.75rem;
  font-weight: 700;
  border-radius: 4px;
  text-transform: uppercase;
}
.badge-blue { background: #dbeafe; color: #1e40af; }
.badge-amber { background: #fef3c7; color: #92400e; }
.badge-green { background: #dcfce7; color: #166534; }
.badge-rose { background: #ffe4e6; color: #9f1239; }
</style>
</head>
<body>
<div class="container">
<div class="kicker">Constitutional History of India : Part I (Chapter 01C)</div>
<h1>Crown Rule and Transfer of Power (1858 to 1950)</h1>
<div class="meta">
  Author: StudyForge Multi-Agent Pipeline | Canonical Authorities: Laxmikanth 8e, D.D. Basu, Bare Acts | Status: Production Verified
</div>
<div class="abstract">
  <strong>Executive Abstract:</strong> Spanning ninety-two years from the post-Mutiny Government of India Act 1858 to the commencement of the Indian Constitution on 26 January 1950, this chapter analyzes the transition from company bureaucracy to direct royal sovereignty. It charts the incremental expansion of representative institutions, the introduction of separate electorates, the experiments with dyarchy and provincial autonomy, and the construction of the 1935 federal chassis that directly informed over 60 percent of the sovereign Constitution of India.
</div>
"""

# Station 1 & 2 content
station_1_2 = """
<!-- STATION 1: 1858 CROWN TAKEOVER & ALLAHABAD PROCLAMATION -->
<div class="station" id="station-1">
  <h2>Station 1: The Liquidation of Company Rule and the Royal Proclamation (1858)</h2>
  <p>The Sepoy Mutiny of 1857 (First War of Independence) shattered the fiction of Company trusteeship. The British Parliament enacted the <strong>Government of India Act 1858</strong> (21 &amp; 22 Vict. c. 106), titled "An Act for the Better Government of India", which formally liquidated the East India Company and transferred territorial sovereignty directly to the British Crown under Queen Victoria.</p>

  <h3>Statutory Architecture of the 1858 Act</h3>
  <ul>
    <li><strong>Abolition of Dual Government:</strong> The bifurcated structure created by Pitt's India Act of 1784 (Board of Control and Court of Directors) was completely abolished.</li>
    <li><strong>Secretary of State for India:</strong> Created a new Cabinet-level minister in London vested with complete authority and control over Indian administration. The Secretary of State was a member of the British Cabinet, answerable exclusively to the British Parliament.</li>
    <li><strong>Council of India:</strong> Established a 15-member advisory body in London to assist the Secretary of State. The Council was purely advisory; the Secretary of State held casting votes and could override opinions on non-financial questions. The Secretary of State in Council was incorporated as a body corporate capable of suing and being sued in England and India.</li>
    <li><strong>Viceroy of India:</strong> The Governor-General of India was redesignated as the Viceroy of India, acting as the direct representative of the Crown. Lord Canning became the first Viceroy of India.</li>
  </ul>

  <h3>The Royal Proclamation of 1 November 1858 at Allahabad</h3>
  <p>At a grand imperial durbar in Allahabad on 1 November 1858, Lord Canning read Queen Victoria's Royal Proclamation to the princes and peoples of India. Often styled the "Magna Carta of Indian Liberties", the proclamation pledged:</p>
  <ul>
    <li>Renunciation of further territorial annexation (terminating Dalhousie's aggressive Doctrine of Lapse).</li>
    <li>Strict religious neutrality and non-interference in sacred rites or caste observances.</li>
    <li>Equal protection of ancient land rights, customs, and treaty obligations with princely rulers.</li>
    <li>Equal eligibility of all Indian subjects for public service without distinction of race or creed (an affirmation of the Section 87 principle from 1833).</li>
  </ul>

  <div class="exam-trap">
    <strong>Exam Trap Nuance:</strong> The Act of 1858 was largely an administrative transfer of power in London. It did not alter the internal governmental machinery in India, which remained a highly centralized, bureaucratic autocracy without any Indian representation until the Act of 1861.
  </div>

  <!-- VISUAL 1: CROWN COMMAND ARCHITECTURE -->
  <div class="visual-box">
    <h3>Visual Anchor: Imperial Crown Command Architecture (1858)</h3>
    <p>Matte structural hierarchy diagram displaying the London executive nexus down to the Calcutta viceregal administration.</p>
    <div class="svg-wrap">
      <svg viewBox="0 0 950 380" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
        <rect x="5" y="5" width="940" height="370" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

        <!-- LONDON NEXUS -->
        <rect x="25" y="25" width="430" height="200" rx="6" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect x="25" y="25" width="430" height="28" rx="6" fill="#dbeafe"/>
        <text x="40" y="44" fill="#1e40af" font-size="11" font-weight="800">LONDON EXECUTIVE LEVEL</text>
        <text x="40" y="75" fill="#0f172a" font-size="14" font-weight="700">British Crown &amp; Cabinet</text>
        <text x="40" y="98" fill="#475569" font-size="11">Ultimate constitutional source of sovereignty</text>
        <rect x="40" y="112" width="400" height="95" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
        <text x="50" y="132" fill="#1e293b" font-size="12" font-weight="700">Secretary of State for India (Cabinet Minister)</text>
        <text x="50" y="152" fill="#334155" font-size="11">Assisted by 15-Member Council of India</text>
        <text x="50" y="172" fill="#475569" font-size="10.5">Corporate body responsible exclusively to Westminster Parliament</text>
        <text x="50" y="192" fill="#1e40af" font-size="10.5" font-weight="600">Abolished Board of Control &amp; Court of Directors</text>

        <!-- CALCUTTA NEXUS -->
        <rect x="495" y="25" width="430" height="200" rx="6" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
        <rect x="495" y="25" width="430" height="28" rx="6" fill="#e2e8f0"/>
        <text x="510" y="44" fill="#1e293b" font-size="11" font-weight="800">CALCUTTA FIELD LEVEL</text>
        <text x="510" y="75" fill="#0f172a" font-size="14" font-weight="700">Viceroy of India (Lord Canning)</text>
        <text x="510" y="98" fill="#475569" font-size="11">Direct personal representative of Queen Victoria</text>
        <rect x="510" y="112" width="400" height="95" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
        <text x="520" y="132" fill="#1e293b" font-size="12" font-weight="700">Supreme Executive Council</text>
        <text x="520" y="152" fill="#334155" font-size="11">Direct command over Indian civil bureaucracy and armed forces</text>
        <text x="520" y="172" fill="#475569" font-size="10.5">Dual role: Governor-General (Internal) + Viceroy (Princely states)</text>
        <text x="520" y="192" fill="#047857" font-size="10.5" font-weight="600">Administered territories under unitary royal command</text>

        <!-- CONNECTOR ARROW -->
        <line x1="455" y1="125" x2="495" y2="125" stroke="#94a3b8" stroke-width="2"/>
        <polygon points="495,125 487,120 487,130" fill="#94a3b8"/>

        <!-- BOTTOM STRIP: ROYAL PROCLAMATION PLEDGES -->
        <rect x="25" y="245" width="900" height="110" rx="6" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.5"/>
        <rect x="25" y="245" width="900" height="26" rx="6" fill="#fef3c7"/>
        <text x="40" y="263" fill="#92400e" font-size="11" font-weight="800">PROCLAMATION COVENANT : 1 NOVEMBER 1858 (ALLAHABAD)</text>
        <text x="40" y="292" fill="#78350f" font-size="12" font-weight="700">Core Imperial Undertakings Given by Queen Victoria:</text>
        <text x="40" y="312" fill="#451a03" font-size="11">1. Non-annexation of princely states (repudiating Doctrine of Lapse)</text>
        <text x="40" y="330" fill="#451a03" font-size="11">2. Complete religious toleration and judicial respect for ancient land customs</text>
        <text x="470" y="312" fill="#451a03" font-size="11">3. Impartial admission of Indian subjects into public service</text>
        <text x="470" y="330" fill="#451a03" font-size="11">4. General amnesty for mutiny rebels who did not murder British subjects</text>
      </svg>
    </div>
    <div class="text-twin">
      <strong>Accessible Text Twin:</strong> Under the Government of India Act 1858, British governance bifurcated into two coordinated echelons: the London Executive Level, headed by the Secretary of State for India (a British Cabinet member advised by a 15-member Council of India, replacing the Court of Directors and Board of Control), and the Calcutta Field Level, commanded by the Viceroy and Governor-General (Lord Canning). On 1 November 1858, Queen Victoria issued the Royal Proclamation at Allahabad promising non-annexation, religious tolerance, and open eligibility for public service.
    </div>
    <div class="sketch-box">
      <strong>45-Second Exam Sketch:</strong> Draw two stacked rectangles: Top (London Cabinet / Secretary of State + 15 Council) with arrow pointing down to Bottom (Calcutta / Viceroy Canning). Beneath both, draw a horizontal banner labeled "1 Nov 1858 Allahabad Proclamation: Non-Annexation, Religious Neutrality, Equal Eligibility".
    </div>
  </div>
</div>

<!-- STATION 2: COUNCILS ACTS 1861 & 1892 -->
<div class="station" id="station-2">
  <h2>Station 2: The Inception of Representative Institutions (Acts of 1861 &amp; 1892)</h2>
  <p>The total absence of any Indian channel of communication was recognized by British statesmen as the prime cause of the 1857 catastrophe. Sir Bartle Frere famously remarked that legislating for India without Indians was like sailing a ship without a rudder. To remedy this fatal defect, Parliament passed the <strong>Indian Councils Act 1861</strong>.</p>

  <h3>Indian Councils Act 1861: Representative Embryo and Devolution</h3>
  <ul>
    <li><strong>Nomination of Non-Official Indians:</strong> The Viceroy was empowered to nominate between 6 and 12 additional members to the Executive Council for legislative purposes, of whom at least half were non-officials. In 1862, Lord Canning nominated the first three Indians: the <em>Raja of Benaras</em>, the <em>Maharaja of Patiala</em>, and <em>Sir Dinkar Rao</em> (Diwan of Gwalior State).</li>
    <li><strong>Legislative Devolution:</strong> Decisively reversed the hyper-centralizing trend of the Charter Act 1833 by restoring law-making powers to the Governors-in-Council of Bombay and Madras, laying the foundation for provincial legislative autonomy.</li>
    <li><strong>Portfolio System Formalized:</strong> Conferred statutory recognition upon the departmental portfolio system introduced by Canning in 1859, under which individual Council members took charge of designated administrative portfolios and issued orders on behalf of the Governor-General in Council (direct ancestor of modern Cabinet government under Article 77).</li>
    <li><strong>Ordinance Power:</strong> Granted the Viceroy extraordinary prerogative to promulgate ordinances during emergency without legislative concurrence, valid for 6 months (direct progenitor of Articles 123 and 213 of the Constitution of India).</li>
  </ul>

  <h3>Indian Councils Act 1892: Financial Deliberation and Indirect Ingress</h3>
  <p>Spurred by sustained constitutional agitation from the newly founded Indian National Congress (1885), the <strong>Indian Councils Act 1892</strong> enlarged the legislative councils and conceded limited deliberative powers:</p>
  <ul>
    <li><strong>Discussion of Annual Budget:</strong> Council members gained the right to discuss the annual financial statement and criticize government expenditure, though they had no power to vote on the budget or move amendments.</li>
    <li><strong>Right of Interpellation:</strong> Members were permitted to address questions to the executive on matters of public interest after giving 6 days prior notice.</li>
    <li><strong>The Recommendation Formula:</strong> Non-official members were nominated on the recommendation of designated corporate bodies: provincial councils, municipalities, district boards, universities, and chambers of commerce. This introduced an indirect elective principle without using the contested term "election" in the statutory text.</li>
  </ul>
</div>
"""

# Station 3 & 4 content
station_3_4 = """
<!-- STATION 3: MORLEY-MINTO REFORMS 1909 -->
<div class="station" id="station-3">
  <h2>Station 3: Communal Electorates and Executive Entry (Morley-Minto Reforms 1909)</h2>
  <p>The <strong>Indian Councils Act 1909</strong>, engineered by Secretary of State John Morley and Viceroy Lord Minto, introduced the perilous principle of communal representation while widening non-official participation.</p>

  <h3>Core Provisions of the 1909 Act</h3>
  <ul>
    <li><strong>Expansion of Council Sizes:</strong> Central Legislative Council enlarged from 16 to 60 additional members. Provincial legislative councils were also significantly expanded, with non-official majorities permitted in provincial chambers while the official majority was strictly retained at the Centre.</li>
    <li><strong>Deliberative Powers Enlarged:</strong> Members were empowered to move resolutions on the budget, vote on financial motions (non-binding), ask supplementary questions, and discuss matters of urgent public importance.</li>
    <li><strong>Executive Council Indian Ingress:</strong> For the first time, Indians were appointed to the Viceroy's Executive Council and the Secretary of State's Council. <strong>Satyendra Prasanna (S.P.) Sinha</strong> was appointed as the first Indian Law Member of the Viceroy's Executive Council (later created Lord Sinha).</li>
    <li><strong>Separate Electorates for Muslims:</strong> The statute institutionalized communal electorates wherein Muslim seats were reserved exclusively for Muslim candidates, voted for exclusively by Muslim voters. This statutory endorsement of communal division earned Lord Minto the historic sobriquet <em>"Father of Communal Electorates"</em>.</li>
  </ul>

  <div class="exam-trap">
    <strong>Exam Trap Nuance:</strong> While the 1909 Act conceded non-official majorities in provincial councils, these non-officials were largely nominated members and special interest representatives, not elected popular legislators. Parliamentary government was explicitly rejected by Lord Morley.
  </div>
</div>

<!-- STATION 4: GOI ACT 1919 & POONA PACT 1932 -->
<div class="station" id="station-4">
  <h2>Station 4: Provincial Dyarchy, Bicameralism and the Electoral Compromise (1919 to 1932)</h2>
  <p>To redeem the historic <strong>Montagu Declaration of 20 August 1917</strong> (promising progressive realization of responsible government as an integral part of the British Empire), Parliament passed the <strong>Government of India Act 1919</strong> (Montagu-Chelmsford Reforms).</p>

  <h3>The System of Provincial Dyarchy</h3>
  <p>Dyarchy (derived from the Greek <em>di-arche</em>, meaning dual rule) divided provincial administrative subjects into two distinct compartments:</p>
  <ul>
    <li><strong>Transferred Subjects:</strong> Included Education, Public Health, Agriculture, Local Self-Government, and Public Works. These were administered by the Governor acting on the advice of elected Ministers responsible to the Provincial Legislative Council.</li>
    <li><strong>Reserved Subjects:</strong> Included Law and Order, Police, Justice, Land Revenue, Irrigation, and Finance. These were administered directly by the Governor and his permanent official Executive Council without legislative responsibility.</li>
  </ul>
  <p>Because the purse (Finance) was a reserved subject, elected Indian ministers were completely starved of funds to execute progressive nation-building policies, rendering provincial dyarchy unworkable and prone to perpetual administrative deadlock.</p>

  <h3>Central Legislative Architecture</h3>
  <ul>
    <li><strong>Introduction of Bicameralism:</strong> The Central Legislative Council was replaced by a bicameral legislature: the <em>Council of State</em> (Upper House, 60 members) and the <em>Legislative Assembly</em> (Lower House, 140 members), both having direct majorities elected on a limited property and tax-paying franchise.</li>
    <li><strong>Extension of Separate Electorates:</strong> Communal electorates were extended beyond Muslims to Sikhs, Indian Christians, Anglo-Indians, and Europeans.</li>
    <li><strong>Public Service Commission:</strong> Section 96C authorized the establishment of a Public Service Commission, leading to the creation of the <em>Central Public Service Commission</em> in 1926 under Sir Ross Barker (precursor of the UPSC).</li>
    <li><strong>Separation of Budgets:</strong> Provincial budgets were demarcated and separated from the Central budget for the first time.</li>
  </ul>

  <h3>The Communal Award and the Poona Pact of 1932</h3>
  <p>Following the Round Table Conferences in London, British Prime Minister Ramsay MacDonald announced the <strong>Communal Award</strong> on 16 August 1932, which granted separate electorates to the Depressed Classes (Scheduled Castes) in addition to religious minorities. Mahatma Gandhi strongly opposed this constitutional vivisection of Hindu society and commenced a fast-unto-death at Yerwada Central Jail in Poona.</p>
  <p>On 24 September 1932, Dr. B.R. Ambedkar and Madan Mohan Malaviya signed the historic <strong>Poona Pact</strong>. It replaced separate electorates for Depressed Classes with <em>joint electorates with reserved seats</em>, substantially increasing their representation from 71 seats under the Award to 148 seats in provincial legislatures and 18 percent in the Central Legislature. This compromise established the permanent constitutional formula for Scheduled Caste reservations embodied in Articles 330 and 332 of the Constitution of India.</p>
</div>
"""

# Station 5 & 6 content
station_5_6 = """
<!-- STATION 5: GOI ACT 1935 TO INDEPENDENCE 1947 -->
<div class="station" id="station-5">
  <h2>Station 5: The Federal Chassis and Sovereign Transfer (1935 to 1950)</h2>
  <p>The <strong>Government of India Act 1935</strong> (25 &amp; 26 Geo. V, c. 42) was the longest statute ever enacted by the British Parliament, containing 321 sections and 10 schedules. It served as the operational and structural bedrock for the 1950 Constitution of India.</p>

  <h3>Major Pillars of the 1935 Act</h3>
  <ul>
    <li><strong>All-India Federation:</strong> Envisaged a federation comprising British Indian Provinces and Princely States. Princely accession was voluntary through an Instrument of Accession. Because princely states refused to join, the federal executive scheme never materialized, and the Centre operated under the 1919 transitional provisions until 1947.</li>
    <li><strong>Three Legislative Lists:</strong> Distribution of powers into three distinct lists:
      <ol>
        <li><em>Federal List:</em> 59 items (Defense, Foreign Affairs, Currency).</li>
        <li><em>Provincial List:</em> 54 items (Police, Public Health, Agriculture, Education).</li>
        <li><em>Concurrent List:</em> 36 items (Civil Law, Labor, Criminal Law).</li>
      </ol>
      Residuary powers were vested in the discretionary hands of the Governor-General.
    </li>
    <li><strong>Provincial Autonomy:</strong> Liquidated provincial dyarchy and introduced autonomous responsible government in 11 provinces. Governors were required to act on the advice of ministries responsible to provincial legislatures, though armed with sweeping discretionary vetoes.</li>
    <li><strong>Federal Court of India:</strong> Established in October 1937 at Delhi under Sir Maurice Gwyer to adjudicate disputes between federation units and hear constitutional appeals (direct predecessor of the Supreme Court of India established in 1950).</li>
    <li><strong>Financial &amp; Civil Machinery:</strong> Established the <em>Reserve Bank of India</em> (1935) to manage monetary stability and created <em>Federal, Provincial, and Joint Public Service Commissions</em>.</li>
  </ul>

  <h3>Indian Independence Act 1947 and Constitutional Inception (1950)</h3>
  <p>Enacted on 18 July 1947 following the Mountbatten Plan, the <strong>Indian Independence Act 1947</strong> partitioned British India into two independent Dominions (India and Pakistan) as of 15 August 1947. It terminated British suzerainty over princely states, abolished the office of Secretary of State for India, and recognized the Constituent Assembly as a fully sovereign parliament with unconstrained power to repeal any British statute.</p>
  <p>On 26 January 1950, the Constitution of India came into full effect, establishing a sovereign democratic republic. Under <strong>Article 395</strong>, the Government of India Act 1935 and the Indian Independence Act 1947 were formally repealed, bringing the ninety-year arc of British Crown rule to its permanent constitutional conclusion.</p>
</div>

<!-- STATION 6: 12-QUESTION PRACTICE BANK -->
<div class="station" id="station-6">
  <h2>Station 6: Comprehensive 12-Question Exam Practice Bank &amp; Model Answers</h2>
  <p>Forensic examination-oriented practice set aligned with standard MPPSC and UPSC marking rubrics (3-markers: 15-20 words; 5-markers: 50-60 words; 11-markers: 200 words).</p>

  <!-- 3-MARKERS -->
  <h3>Part A: 3-Marker Questions (15 to 20 Words)</h3>

  <div class="model-box">
    <div class="model-header">Question 1 (3-Marker): Council of India (1858)</div>
    <div class="model-content">A 15-member advisory body created by the Government of India Act 1858 in London to assist the Secretary of State for India. Abolished by the Government of India Act 1935.</div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 2 (3-Marker): First Nominated Indians under Councils Act 1861</div>
    <div class="model-content">In 1862, Lord Canning nominated three non-official Indians to his Legislative Council: the Raja of Benaras, Maharaja of Patiala, and Sir Dinkar Rao (Diwan of Gwalior).</div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 3 (3-Marker): Satyendra Prasanna (S.P.) Sinha</div>
    <div class="model-content">The first Indian appointed to the Viceroy Executive Council as Law Member under the Morley-Minto Reforms of 1909. Later created Baron Sinha of Raipur.</div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 4 (3-Marker): Federal Court of India (1937)</div>
    <div class="model-content">Established on 1 October 1937 under the Government of India Act 1935 with Sir Maurice Gwyer as first Chief Justice. Predecessor of the Supreme Court of India (1950).</div>
  </div>

  <!-- 5-MARKERS -->
  <h3>Part B: 5-Marker Questions (50 to 60 Words)</h3>

  <div class="model-box">
    <div class="model-header">Question 5 (5-Marker): Explain the Significance of the Royal Proclamation of 1858.</div>
    <div class="model-content">Read by Lord Canning at Allahabad on 1 November 1858, Queen Victoria's Proclamation repudiated Dalhousie's Doctrine of Lapse, guaranteed religious non-interference, and promised equal eligibility for public service regardless of race or creed. Though criticized as a paper pledge, it served as a constitutional benchmark for Indian nationalists against administrative discrimination.</div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 6 (5-Marker): Analyze the Portfolio System and Devolution under the Indian Councils Act 1861.</div>
    <div class="model-content">The 1861 Act gave statutory recognition to Lord Canning's 1859 portfolio system, creating specialized administrative departments and establishing the foundation for modern Cabinet government under Article 77. Furthermore, it reversed the 1833 centralization by restoring law-making powers to Bombay and Madras, initiating the trajectory of provincial legislative devolution.</div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 7 (5-Marker): What was Provincial Dyarchy under the Government of India Act 1919?</div>
    <div class="model-content">Dyarchy divided provincial subjects into Transferred and Reserved categories. Transferred subjects (Education, Health) were administered by the Governor on the advice of elected Ministers responsible to the legislature. Reserved subjects (Finance, Police) remained under the Governor and official Council. The separation failed because Ministers lacked independent financial control over the Reserved Treasury.</div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 8 (5-Marker): Evaluate the Historical Significance of the Poona Pact 1932.</div>
    <div class="model-content">Signed on 24 September 1932 between Dr. B.R. Ambedkar and Hindu leaders following Mahatma Gandhi's Yerwada fast, the Poona Pact replaced Ramsay MacDonald's separate electorates with joint electorates with reserved seats for Depressed Classes. It increased representation from 71 to 148 seats, shaping Articles 330 and 332 in the 1950 Constitution.</div>
  </div>

  <!-- 11-MARKERS -->
  <h3>Part C: 11-Marker Questions (200 Words)</h3>

  <div class="model-box">
    <div class="model-header">Question 9 (11-Marker): Trace the Evolution of Legislative Representation in British India from 1861 to 1909.</div>
    <div class="model-content">
      <strong>1. Historical Context:</strong> Following the 1857 Revolt, colonial administrators recognized the necessity of establishing institutional conduits to ascertain Indian opinion, initiating statutory representation across three successive enactments.<br><br>
      <strong>2. Indian Councils Act 1861:</strong> Introduced additional non-official members (between 6 and 12) nominated by the Viceroy for law-making only. In 1862, Canning nominated the Raja of Benaras, Maharaja of Patiala, and Sir Dinkar Rao. However, councils had no deliberative powers, question rights, or budget control.<br><br>
      <strong>3. Indian Councils Act 1892:</strong> In response to early Indian National Congress agitation, councils were expanded (10 to 16 at the Centre). Members secured the right to discuss the annual budget and ask questions on 6 days notice. It introduced indirect elections through recommendations from universities, district boards, and municipalities.<br><br>
      <strong>4. Morley-Minto Reforms 1909:</strong> Central council expanded to 60 additional members. Conceded right to move budget resolutions and ask supplementary questions. However, it introduced separate communal electorates for Muslims, permanently embedding religious division into the constitutional framework.<br><br>
      <strong>5. Conclusion:</strong> The trajectory moved from token aristocratic nomination (1861) to indirect recommendation (1892) and segregated electorates (1909), expanding legislative presence while denying executive accountability.
    </div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 10 (11-Marker): Discuss how the Government of India Act 1935 Served as the Structural Chassis for the 1950 Constitution of India.</div>
    <div class="model-content">
      <strong>1. Introduction:</strong> The Government of India Act 1935 was the most elaborate statute enacted for British India. More than 60 percent of the clauses in the 1950 Constitution are directly derived from its provisions.<br><br>
      <strong>2. Federal Architecture:</strong> The 1935 Act introduced a threefold distribution of legislative authority: Federal List (59 items), Provincial List (54 items), and Concurrent List (36 items). This distribution was adopted directly in the Seventh Schedule of the Indian Constitution with identical nomenclature.<br><br>
      <strong>3. Executive Machinery and Provincial Autonomy:</strong> Abolished provincial dyarchy in favor of provincial autonomy with elected cabinets, forming the basis for State Council of Ministers under Article 163. The sweeping discretionary emergency powers given to Governors and Governor-General under Sections 93 and 102 provided the template for Articles 352, 356, and 360.<br><br>
      <strong>4. Institutional Infrastructure:</strong> The Federal Court established in 1937 became the Supreme Court of India in 1950. The Reserve Bank of India, Public Service Commissions (UPSC and State PSCs under Articles 315 to 323), and the Office of Comptroller and Auditor-General were directly absorbed.<br><br>
      <strong>5. Critical Divergence:</strong> Unlike the 1935 statute, the 1950 Constitution added a Sovereign Preamble, Fundamental Rights (Part III), Directive Principles (Part IV), adult franchise without property qualification, and full judicial review, converting a colonial instrument of control into a charter of democratic liberation.
    </div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 11 (11-Marker): Contrast the System of Dyarchy under the 1919 Act with Provincial Autonomy under the 1935 Act.</div>
    <div class="model-content">
      <strong>1. Introduction:</strong> The Government of India Acts of 1919 and 1935 represent two sequential phases of colonial constitutional experimentation at the provincial level, progressing from divided executive responsibility to full provincial autonomy.<br><br>
      <strong>2. Executive Structure:</strong> Under 1919 Dyarchy, provincial administration was partitioned into Transferred subjects (guided by elected ministers) and Reserved subjects (commanded by the Governor and non-responsible civil service council). Under the 1935 Act, this division was abolished, and the entire provincial administration was placed under a unified Council of Ministers responsible to the legislature.<br><br>
      <strong>3. Financial and Departmental Autonomy:</strong> Under Dyarchy, Finance was a reserved subject, ensuring that elected ministers in charge of nation-building portfolios (education, agriculture) were perpetually starved of funds by the official executive. The 1935 Act eliminated this fiscal bottleneck by placing provincial finance under the elected ministry.<br><br>
      <strong>4. Discretionary Powers and Vetoes:</strong> While ministers gained formal jurisdiction over all provincial departments in 1935, the Governor retained sweeping "special responsibilities" and veto powers (including Section 93 governor rule), leaving colonial overriding authority intact.<br><br>
      <strong>5. Constitutional Outcome:</strong> Dyarchy failed due to structural friction, ministerial impotence, and fiscal strangulation. However, the experience of running provincial ministries under the 1935 Act (especially the Congress ministries of 1937 to 1939) prepared Indian leadership for democratic governance in 1950.
    </div>
  </div>

  <div class="model-box">
    <div class="model-header">Question 12 (11-Marker): Analyze the Legal Mechanism of Sovereign Transfer under the Indian Independence Act 1947.</div>
    <div class="model-content">
      <strong>1. Legislative Background:</strong> Introduced in the British House of Commons on 4 July 1947, the Indian Independence Act received Royal Assent on 18 July 1947 with unprecedented speed, implementing the Mountbatten Plan of 3 June 1947.<br><br>
      <strong>2. Creation of Two Sovereign Dominions:</strong> Section 1 established two independent Dominions: India and Pakistan, effective from 15 August 1947. The British Government surrendered all responsibility for the government of the territories.<br><br>
      <strong>3. Sovereignty of Constituent Assemblies:</strong> Section 6 invested the Constituent Assemblies of both Dominions with plenary sovereign powers. The Assemblies were authorized to make laws for their respective territories, including the power to amend or repeal any Act of the British Parliament, including the Independence Act itself.<br><br>
      <strong>4. Termination of Imperial Suzerainty:</strong> Section 7 terminated the suzerainty of the British Crown over Indian princely states and lapsed all treaties, agreements, and obligations with tribal areas, leaving princely rulers legally free to accede to India or Pakistan or remain independent.<br><br>
      <strong>5. Transitional Constitutional Chassis:</strong> Both Dominions were governed under an adapted version of the Government of India Act 1935 until their respective new constitutions were enacted, eliminating the Governor-General discretionary vetoes.<br><br>
      <strong>6. Historical Conclusion:</strong> The 1947 Act transformed the Constituent Assembly from an advisory drafting body into the sovereign parliament of independent India, culminating in the adoption of the 1950 Constitution and the formal repeal of British colonial statutes under Article 395.
    </div>
  </div>
</div>
</div>
</body>
</html>
"""

# Write modular fragments to _temp
with open('subjects/polity/02-production/_temp/01c-station-1-2.html', 'w', encoding='utf-8') as f:
    f.write(station_1_2)

with open('subjects/polity/02-production/_temp/01c-station-3-4.html', 'w', encoding='utf-8') as f:
    f.write(station_3_4)

with open('subjects/polity/02-production/_temp/01c-station-5-6.html', 'w', encoding='utf-8') as f:
    f.write(station_5_6)

print("Saved modular station fragments to _temp/!")

# Assemble full production file
full_production_html = css_header + station_1_2 + station_3_4 + station_5_6

# Ensure zero dashes
full_production_html = full_production_html.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open('subjects/polity/02-production/01c-crown-rule.html', 'w', encoding='utf-8') as f:
    f.write(full_production_html)

print("Saved master production file subjects/polity/02-production/01c-crown-rule.html!")

