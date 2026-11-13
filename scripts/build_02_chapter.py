import os

os.makedirs('subjects/polity/02-production', exist_ok=True)
out_file = 'subjects/polity/02-production/02-making-of-constitution.html'

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 02: Making of the Constitution (1946 to 1950) - StudyForge Polity</title>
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
.header-bar .brand {
  font-size: 1rem;
  font-weight: 800;
  color: #1e3a8a;
  letter-spacing: -0.02em;
}
.header-bar .nav-links a {
  color: #475569;
  text-decoration: none;
  font-size: 0.85rem;
  font-weight: 600;
  margin-left: 1.25rem;
  transition: color 0.15s;
}
.header-bar .nav-links a:hover { color: #1e3a8a; }
.container {
  max-width: 960px;
  margin: 2rem auto;
  padding: 0 1.5rem;
}
.chapter-hero {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2.5rem;
  margin-bottom: 2rem;
  box-shadow: var(--shadow);
}
.chapter-tag {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 700;
  color: #1e40af;
  background: #dbeafe;
  padding: 0.25rem 0.65rem;
  border-radius: 9999px;
  text-transform: uppercase;
  margin-bottom: 0.75rem;
}
.chapter-hero h1 {
  font-size: 2.15rem;
  font-weight: 800;
  color: #0f172a;
  line-height: 1.2;
  margin-bottom: 0.75rem;
}
.chapter-hero .subtitle {
  font-size: 1.05rem;
  color: #475569;
  line-height: 1.5;
  margin-bottom: 1.25rem;
}
.meta-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}
.pill {
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.25rem 0.6rem;
  border-radius: 4px;
  background: #f1f5f9;
  color: #334155;
  border: 1px solid #e2e8f0;
}
.station-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2rem;
  margin-bottom: 2.5rem;
  box-shadow: var(--shadow);
}
.station-header {
  border-bottom: 2px solid #f1f5f9;
  padding-bottom: 1rem;
  margin-bottom: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.station-header h2 {
  font-size: 1.45rem;
  font-weight: 700;
  color: #0f172a;
}
.station-id {
  font-size: 0.8rem;
  font-weight: 700;
  color: #2563eb;
  background: #eff6ff;
  border: 1px solid #bfdbfe;
  padding: 0.2rem 0.5rem;
  border-radius: 4px;
}
.scaffold-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.25rem;
  margin: 1.5rem 0;
}
@media (max-width: 768px) {
  .scaffold-grid { grid-template-columns: 1fr; }
}
.scaffold-box {
  padding: 1.15rem;
  border-radius: 6px;
  border: 1px solid #e2e8f0;
}
.scaffold-box.trigger { background: #f8fafc; border-left: 4px solid #64748b; }
.scaffold-box.mechanism { background: #eff6ff; border-left: 4px solid #3b82f6; }
.scaffold-box.outcome { background: #f0fdf4; border-left: 4px solid #22c55e; }
.scaffold-box.trap { background: #fff1f2; border-left: 4px solid #f43f5e; }
.scaffold-title {
  font-size: 0.8rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 0.5rem;
}
.scaffold-box.trigger .scaffold-title { color: #334155; }
.scaffold-box.mechanism .scaffold-title { color: #1e40af; }
.scaffold-box.outcome .scaffold-title { color: #166534; }
.scaffold-box.trap .scaffold-title { color: #9f1239; }
.scaffold-box ul {
  padding-left: 1.2rem;
  font-size: 0.9rem;
  color: #334155;
}
.scaffold-box li { margin-bottom: 0.4rem; }
.visual-container {
  margin: 1.75rem 0;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  padding: 1.25rem;
}
.visual-title {
  font-size: 0.9rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 0.25rem;
}
.visual-desc {
  font-size: 0.8rem;
  color: #64748b;
  margin-bottom: 1rem;
}
.text-twin {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 1rem;
  margin-top: 1rem;
  font-size: 0.86rem;
  color: #334155;
}
.text-twin-title {
  font-size: 0.76rem;
  font-weight: 700;
  text-transform: uppercase;
  color: #475569;
  margin-bottom: 0.5rem;
}
.sketch-box {
  background: #fffbeb;
  border: 1px solid #fde68a;
  border-radius: 6px;
  padding: 1rem;
  margin-top: 1rem;
  font-size: 0.86rem;
  color: #78350f;
}
.sketch-title {
  font-size: 0.76rem;
  font-weight: 700;
  text-transform: uppercase;
  color: #92400e;
  margin-bottom: 0.4rem;
}
.fact-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  margin: 1rem 0;
}
.fact-tag {
  font-family: monospace;
  font-size: 0.72rem;
  font-weight: 600;
  background: #f1f5f9;
  color: #475569;
  border: 1px solid #cbd5e1;
  padding: 0.15rem 0.4rem;
  border-radius: 3px;
}
.practice-section {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  padding: 2.5rem;
  margin-bottom: 2rem;
  box-shadow: var(--shadow);
}
.practice-section h2 {
  font-size: 1.65rem;
  font-weight: 800;
  color: #0f172a;
  margin-bottom: 0.5rem;
}
.practice-desc {
  font-size: 0.95rem;
  color: #475569;
  margin-bottom: 1.5rem;
}
.question-card {
  border-top: 1px solid #e2e8f0;
  padding: 1.25rem 0;
}
.question-badge {
  display: inline-block;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 0.2rem 0.5rem;
  border-radius: 4px;
  text-transform: uppercase;
  margin-bottom: 0.5rem;
}
.badge-3m { background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe; }
.badge-5m { background: #f0fdf4; color: #166534; border: 1px solid #bbf7d0; }
.badge-11m { background: #fff1f2; color: #9f1239; border: 1px solid #fecdd3; }
.question-text {
  font-size: 1rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 0.6rem;
}
.model-answer {
  background: #f8fafc;
  border-left: 3px solid #3b82f6;
  padding: 1rem 1.25rem;
  border-radius: 0 6px 6px 0;
  font-size: 0.92rem;
  color: #334155;
  line-height: 1.6;
}
.footer-nav {
  text-align: center;
  padding: 2.5rem 0 4rem;
  color: #64748b;
  font-size: 0.85rem;
}
</style>
</head>
<body>

<div class="header-bar">
  <div class="brand">StudyForge Sovereign Indian Polity</div>
  <div class="nav-links">
    <a href="01a-trading-company.html">Chapter 01A</a>
    <a href="01b-company-rule.html">Chapter 01B</a>
    <a href="01c-crown-and-transfer.html">Chapter 01C</a>
    <a href="02-making-of-constitution.html" style="color: #1e3a8a; font-weight: 700;">Chapter 02</a>
    <a href="../blueprint-studio.html">Blueprint Studio</a>
  </div>
</div>

<div class="container">

  <!-- CHAPTER HERO -->
  <div class="chapter-hero">
    <span class="chapter-tag">Part I: Constitutional Framework</span>
    <h1>Chapter 02: Making of the Constitution (1946 to 1950)</h1>
    <p class="subtitle">
      A forensic examination of India's constituent assembly: from M.N. Roy's pioneer demand and the Cabinet Mission Plan to sovereign reconstitution, committee architecture, clause-by-clause debates, and two-tier enforcement.
    </p>
    <div class="meta-pills">
      <span class="pill">Authority: CAD Official Reports Vols. 1 to 12</span>
      <span class="pill">Laxmikanth 8th Ed. Ch. 2</span>
      <span class="pill">D.D. Basu Ch. 2 to 3</span>
      <span class="pill">Granville Austin Ch. 1 to 3</span>
      <span class="pill">85 Verified Facts (F-02-001 to F-02-085)</span>
      <span class="pill">Zero-Dash Verified</span>
    </div>
  </div>

  <!-- STATION 1 -->
  <div class="station-card" id="station-1">
    <div class="station-header">
      <h2>Station 1: Demand Timeline &amp; Imperial Concession (1934 to 1946)</h2>
      <span class="station-id">POL-P01-C02-001</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-001: M.N. Roy 1934</span>
      <span class="fact-tag">F-02-002: INC Demand 1935</span>
      <span class="fact-tag">F-02-003: Nehru Adult Franchise 1938</span>
      <span class="fact-tag">F-02-004: August Offer 1940</span>
      <span class="fact-tag">F-02-005: Cripps Mission 1942</span>
      <span class="fact-tag">F-02-008: Cabinet Mission 1946</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>Colonial refusal to grant sovereign constitutional authority under the Government of India Act 1935.</li>
          <li>Realization by national leaders that an imperial constitution preserved Viceroy vetoes and executive overrides.</li>
          <li>In 1934, M.N. Roy first put forward the explicit concept of a sovereign Constituent Assembly.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. Statutory &amp; Political Mechanism</div>
        <ul>
          <li>1935: INC officially adopted the demand for an Indian Constituent Assembly.</li>
          <li>1938: Nehru declared the constitution must be framed without outside interference by an assembly elected on adult franchise.</li>
          <li>1940 (August Offer): Britain accepted the demand in principle under wartime pressure, but granted minority vetoes.</li>
          <li>1942 (Cripps Draft): Post-war body proposed with provincial opt-out clauses; rejected by both INC and Muslim League.</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>Failure of Cripps Mission and 1945 Shimla Conference forced Britain to dispatch the Cabinet Mission in March 1946.</li>
          <li>On 16 May 1946, Cabinet Mission rejected two separate constituent assemblies and enacted a single 389-seat framework.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>Do not confuse INC official resolution year (1935) with Nehru's declaration (1938) or Roy's initiative (1934).</li>
          <li>August Offer 1940 did not grant immediate power; it gave minorities a veto over constitutional change.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: Constitutional Milestones (1934 to 1946)</div>
      <div class="visual-desc">Five-stage evolutionary stepper tracing the formal progression of the constituent assembly demand.</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 180" width="100%" height="100%">
        <rect width="920" height="180" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(30, 30)">
          <rect width="150" height="120" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">1934: Inception</text>
          <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">M.N. Roy Proposal</text>
          <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#475569">First mooted sovereign</text>
          <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#475569">assembly idea.</text>
          <text x="12" y="106" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-02-001</text>
        </g>
        <path d="M 190 90 L 210 90" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
        <g transform="translate(210, 30)">
          <rect width="150" height="120" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">1935 to 1938</text>
          <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">INC &amp; Nehru</text>
          <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#475569">Demanded assembly on</text>
          <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#475569">adult franchise.</text>
          <text x="12" y="106" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-02-002, 003</text>
        </g>
        <path d="M 370 90 L 390 90" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
        <g transform="translate(390, 30)">
          <rect width="150" height="120" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">1940: August Offer</text>
          <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Imperial Concession</text>
          <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#475569">Accepted in principle;</text>
          <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#475569">retained minority veto.</text>
          <text x="12" y="106" font-family="sans-serif" font-size="9" font-weight="700" fill="#d97706">F-02-004</text>
        </g>
        <path d="M 550 90 L 570 90" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
        <g transform="translate(570, 30)">
          <rect width="150" height="120" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#9f1239">1942: Cripps</text>
          <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">War Cabinet Draft</text>
          <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#475569">Post-war body offer;</text>
          <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#475569">provincial opt-out.</text>
          <text x="12" y="106" font-family="sans-serif" font-size="9" font-weight="700" fill="#e11d48">F-02-005, 006</text>
        </g>
        <path d="M 730 90 L 750 90" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
        <g transform="translate(750, 30)">
          <rect width="140" height="120" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#334155">1946: Cabinet</text>
          <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Mission Scheme</text>
          <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#475569">389-seat framework;</text>
          <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#475569">rejected partition.</text>
          <text x="12" y="106" font-family="sans-serif" font-size="9" font-weight="700" fill="#475569">F-02-008, 009</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        The progression moved through five distinct phases: M.N. Roy proposed the initial concept in 1934; the INC officially adopted it in 1935 followed by Nehru's 1938 adult franchise declaration; Lord Linlithgow conceded the principle in the 1940 August Offer; Cripps offered a post-war dominion body with provincial secession clauses in 1942; and the Cabinet Mission established the 389-seat single assembly framework in May 1946.
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw five connected rectangular nodes in a horizontal sequence labeled: [1934 Roy] -> [1935/38 INC] -> [1940 August Offer] -> [1942 Cripps] -> [1946 Cabinet Mission]. Annotate the key statutory development below each box.
      </div>
    </div>
  </div>

  <!-- STATION 2 -->
  <div class="station-card" id="station-2">
    <div class="station-header">
      <h2>Station 2: Cabinet Mission Scheme &amp; Structural Composition (1946)</h2>
      <span class="station-id">POL-P01-C02-002</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-010: Total 389 Seats</span>
      <span class="fact-tag">F-02-011: 296 British + 93 Princely</span>
      <span class="fact-tag">F-02-012: 292 Provinces + 4 Chief Comm.</span>
      <span class="fact-tag">F-02-013: 1 Seat Per Million Ratio</span>
      <span class="fact-tag">F-02-014: 3 Communal Quotas</span>
      <span class="fact-tag">F-02-018: Partly Elected, Partly Nominated</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>Imperative to construct a representative assembly without conducting nationwide direct adult elections during post-war administrative strain.</li>
          <li>Rejection of direct adult elections necessitated an indirect formula based on 1935 provincial assemblies.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. Statutory &amp; Seat Allocation Formula</div>
        <ul>
          <li>Total Strength: 389 seats (296 British India, 93 Princely States).</li>
          <li>British India: 292 from 11 Governors' Provinces, 4 from Chief Commissioners' Provinces (Delhi, Ajmer-Merwara, Coorg, British Baluchistan).</li>
          <li>Demographic Ratio: Roughly 1 seat per 1 million population.</li>
          <li>Communal Quotas: Seats divided among Muslims, Sikhs, and General (all others).</li>
          <li>Voting Method: Proportional representation by single transferable vote (STV).</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>Created a body partly elected (by provincial legislators elected under 1935 limited franchise) and partly nominated (by Princely State rulers).</li>
          <li>Composed without direct adult franchise, yet encompassing broad ideological and regional diversity.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>The Constituent Assembly was neither purely elected nor directly elected by the people of India.</li>
          <li>Princely State seats were nominated by rulers, not elected by state subjects.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: 389-Seat Allocation Architecture</div>
      <div class="visual-desc">Structural breakdown of seats under the Cabinet Mission Plan (Command Paper 6821).</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 220" width="100%" height="100%">
        <rect width="920" height="220" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(360, 20)">
          <rect width="200" height="40" rx="6" fill="#1e293b"/>
          <text x="100" y="25" font-family="sans-serif" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">Total Assembly: 389 Seats</text>
        </g>
        <path d="M 410 60 L 250 90" stroke="#64748b" stroke-width="1.5"/>
        <path d="M 510 60 L 670 90" stroke="#64748b" stroke-width="1.5"/>
        <g transform="translate(130, 90)">
          <rect width="240" height="105" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">British India: 296 Seats</text>
          <text x="15" y="48" font-family="sans-serif" font-size="11" fill="#334155">292 Governors' Provinces</text>
          <text x="15" y="68" font-family="sans-serif" font-size="11" fill="#334155">4 Chief Commissioners' Provinces</text>
          <text x="15" y="90" font-family="sans-serif" font-size="10" font-weight="600" fill="#2563eb">Indirect STV Election (F-02-011)</text>
        </g>
        <g transform="translate(550, 90)">
          <rect width="240" height="105" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">Princely States: 93 Seats</text>
          <text x="15" y="48" font-family="sans-serif" font-size="11" fill="#334155">Allocated to Princely Rulers</text>
          <text x="15" y="68" font-family="sans-serif" font-size="11" fill="#334155">Nominated by Heads of States</text>
          <text x="15" y="90" font-family="sans-serif" font-size="10" font-weight="600" fill="#d97706">Zero Popular Election (F-02-017)</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        Under the Cabinet Mission Plan of 16 May 1946, the 389 seats were divided into two primary categories: 296 seats for British India (292 from Governors' Provinces elected via STV plus 4 from Chief Commissioners' Provinces) and 93 seats for Princely States (nominated directly by the ruling princes).
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw a top node [389 Total] branching down to two child nodes: [296 British India (Indirect STV)] and [93 Princely States (Nominated)]. Under the British India node, branch to [292 Provincial] and [4 Chief Comm.].
      </div>
    </div>
  </div>

  <!-- STATION 3 -->
  <div class="station-card" id="station-3">
    <div class="station-header">
      <h2>Station 3: July-August 1946 Elections &amp; Boycott Dynamics</h2>
      <span class="station-id">POL-P01-C02-003</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-019: July-Aug 1946 Elections</span>
      <span class="fact-tag">F-02-020: INC 208 Seats</span>
      <span class="fact-tag">F-02-021: Muslim League 73 Seats</span>
      <span class="fact-tag">F-02-022: Others 15 Seats</span>
      <span class="fact-tag">F-02-024: Direct Action Day 16 Aug 1946</span>
      <span class="fact-tag">F-02-026: Gandhi &amp; Jinnah Absence</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>Conduct of elections for 296 British Indian seats in July-August 1946 under the Cabinet Mission framework.</li>
          <li>Massive polarization between the Indian National Congress and the All-India Muslim League.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. Electoral Mechanism &amp; Results</div>
        <ul>
          <li>INC won 208 seats, sweeping General seats and winning non-Muslim quotas.</li>
          <li>Muslim League won 73 seats, capturing 73 out of 78 Muslim reserved seats.</li>
          <li>Small parties and independents secured 15 seats.</li>
          <li>Princely States initially boycotted and refused to send their 93 representatives.</li>
          <li>Following election defeat and grouping disagreements, Muslim League passed Direct Action Day resolution on 16 August 1946 and boycotted the Assembly.</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>Congress achieved an overwhelming working majority within the Assembly.</li>
          <li>Crucially, neither Mahatma Gandhi nor M.A. Jinnah accepted membership in the Constituent Assembly.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>While Congress held 208 seats, it deliberately accommodated premier legal and minority luminaries from other parties (Dr. Ambedkar, Alladi, Sapru, K.M. Munshi).</li>
          <li>Neither Gandhi nor Jinnah was ever a member of the Constituent Assembly.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: July 1946 Election Seat Distribution</div>
      <div class="visual-desc">Distribution of 296 British Indian seats following July-August 1946 elections.</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 160" width="100%" height="100%">
        <rect width="920" height="160" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(40, 30)">
          <rect width="450" height="50" rx="6" fill="#15803d"/>
          <text x="20" y="32" font-family="sans-serif" font-size="14" font-weight="700" fill="#ffffff">Indian National Congress: 208 Seats (70.3%)</text>
        </g>
        <g transform="translate(500, 30)">
          <rect width="230" height="50" rx="6" fill="#0369a1"/>
          <text x="15" y="32" font-family="sans-serif" font-size="13" font-weight="700" fill="#ffffff">Muslim League: 73 (24.7%)</text>
        </g>
        <g transform="translate(740, 30)">
          <rect width="140" height="50" rx="6" fill="#64748b"/>
          <text x="15" y="32" font-family="sans-serif" font-size="13" font-weight="700" fill="#ffffff">Others: 15 (5.0%)</text>
        </g>
        <text x="40" y="115" font-family="sans-serif" font-size="12" font-weight="600" fill="#0f172a">Total British India Seats: 296 | Boycott Status: Muslim League boycotted sessions; 93 Princely seats remained vacant initially.</text>
        <text x="40" y="135" font-family="sans-serif" font-size="11" fill="#475569">Key Absence: Neither Mahatma Gandhi nor Muhammad Ali Jinnah joined the Constituent Assembly.</text>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        In the July-August 1946 elections for the 296 British Indian seats, the Indian National Congress won 208 seats, the Muslim League captured 73 seats, and independent/other groups secured 15 seats. The League subsequently boycotted the assembly, while Princely States stayed away during the initial phase.
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw a divided horizontal bar showing 70% INC (208 seats), 25% Muslim League (73 seats), and 5% Others (15 seats). Note the boycott status and Gandhi/Jinnah non-membership in bullet points below.
      </div>
    </div>
  </div>

  <!-- STATION 4 -->
  <div class="station-card" id="station-4">
    <div class="station-header">
      <h2>Station 4: Inauguration, Officers &amp; Objectives Resolution (Dec 1946)</h2>
      <span class="station-id">POL-P01-C02-004</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-027: 9 Dec 1946 Sitting</span>
      <span class="fact-tag">F-02-028: 211 Members Present</span>
      <span class="fact-tag">F-02-029: Dr. Sachchidananda Sinha</span>
      <span class="fact-tag">F-02-031: Dr. Rajendra Prasad Elected</span>
      <span class="fact-tag">F-02-032: 2 Vice-Presidents</span>
      <span class="fact-tag">F-02-033: Sir B.N. Rau Advisor</span>
      <span class="fact-tag">F-02-034: Objectives Resolution 13 Dec 1946</span>
      <span class="fact-tag">F-02-037: Adopted 22 Jan 1947</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>The inaugural convening of the Constituent Assembly on 9 December 1946 in the Constitution Hall (now Central Hall of Parliament, New Delhi).</li>
          <li>Attended by 211 members including 9 women members; boycotted entirely by Muslim League.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. Institutional Officers &amp; Resolution</div>
        <ul>
          <li>Temporary President: Dr. Sachchidananda Sinha elected as oldest member following French practice.</li>
          <li>Permanent President: Dr. Rajendra Prasad elected unanimously on 11 December 1946.</li>
          <li>Vice-Presidents: Two elected vice-presidents: H.C. Mookherjee and V.T. Krishnamachari.</li>
          <li>Constitutional Advisor: Sir B.N. Rau appointed as legal advisor.</li>
          <li>Objectives Resolution: Moved by Jawaharlal Nehru on 13 December 1946, defining constitutional fundamentals (Sovereign Republic, democratic rights, social justice, safeguards for minorities/tribals).</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>Adopted unanimously on 22 January 1947.</li>
          <li>Formed the structural foundation that was eventually modified into the Preamble of the Constitution.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>Assembly had two Vice-Presidents, not one: H.C. Mookherjee (Bengal) and V.T. Krishnamachari (Princely States).</li>
          <li>The Objectives Resolution was moved on 13 Dec 1946 but adopted on 22 Jan 1947.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: Objectives Resolution 8-Pillar Architecture</div>
      <div class="visual-desc">Core constitutional principles declared by Jawaharlal Nehru on 13 December 1946.</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 200" width="100%" height="100%">
        <rect width="920" height="200" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(30, 20)">
          <rect width="200" height="65" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">1. Independent Sovereign</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">Free Indian Republic</text>
        </g>
        <g transform="translate(250, 20)">
          <rect width="200" height="65" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">2. Democratic Union</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">Autonomous provincial units</text>
        </g>
        <g transform="translate(470, 20)">
          <rect width="200" height="65" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">3. People as Source</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">All sovereign power derived</text>
        </g>
        <g transform="translate(690, 20)">
          <rect width="200" height="65" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#9f1239">4. Justice Guaranteed</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">Social, economic, political</text>
        </g>
        <g transform="translate(30, 105)">
          <rect width="200" height="65" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#334155">5. Fundamental Freedoms</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#475569">Thought, belief, vocation</text>
        </g>
        <g transform="translate(250, 105)">
          <rect width="200" height="65" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">6. Minority Safeguards</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">Tribals &amp; backward classes</text>
        </g>
        <g transform="translate(470, 105)">
          <rect width="200" height="65" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">7. Territorial Integrity</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">Sovereignty of land, sea, air</text>
        </g>
        <g transform="translate(690, 105)">
          <rect width="200" height="65" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">8. World Peace</text>
          <text x="12" y="44" font-family="sans-serif" font-size="10" fill="#334155">Welfare of mankind</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        The Objectives Resolution declared eight foundational pillars: an independent sovereign republic, a union of autonomous provincial units, the people as the sole source of sovereign power, guaranteed justice (social, economic, political), fundamental civil liberties, statutory safeguards for minorities and tribal tracts, defense of territorial integrity, and commitment to international peace.
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw a central pillar labeled [Objectives Resolution (Nehru, 13 Dec 1946)] with four outward arrows: [Sovereign Republic], [People Sovereign], [Social Justice &amp; Minorities], [International Peace]. Note that it became the Preamble.
      </div>
    </div>
  </div>

  <!-- STATION 5 -->
  <div class="station-card" id="station-5">
    <div class="station-header">
      <h2>Station 5: Mountbatten Plan, Partition &amp; Sovereign Reconstitution (1947)</h2>
      <span class="station-id">POL-P01-C02-005</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-039: Mountbatten Plan 3 June 1947</span>
      <span class="fact-tag">F-02-040: Membership Drops 389 to 299</span>
      <span class="fact-tag">F-02-041: 229 Provinces + 70 Princely</span>
      <span class="fact-tag">F-02-042: Fully Sovereign Body (Sec 6)</span>
      <span class="fact-tag">F-02-043: Dual Functions of Assembly</span>
      <span class="fact-tag">F-02-044: G.V. Mavalankar Speaker</span>
      <span class="fact-tag">F-02-046: National Flag 22 July 1947</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>The acceptance of the 3 June 1947 Mountbatten Partition Plan and passage of the Indian Independence Act 1947.</li>
          <li>Creation of two separate dominions (India and Pakistan) with separate constituent assemblies.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. Statutory Reconstitution &amp; Dual Roles</div>
        <ul>
          <li>Membership Strength: Total seats dropped from 389 to 299.</li>
          <li>Provincial seats dropped from 296 to 229; Princely States dropped from 93 to 70.</li>
          <li>Complete Sovereignty: Section 6 of Indian Independence Act 1947 made the Assembly fully sovereign, empowering it to abrogate any British Act.</li>
          <li>Dual Role Architecture: The Assembly functioned as two separate bodies meeting on separate days:
            <br>&bull; As Constituent Assembly: Chaired by Dr. Rajendra Prasad (drafting the constitution).
            <br>&bull; As Dominion Legislature / Parliament: Chaired by G.V. Mavalankar (ordinary lawmaking).
          </li>
          <li>Adoption of National Emblems: National Flag adopted on 22 July 1947; Commonwealth membership ratified in May 1949; National Anthem and National Song adopted on 24 January 1950.</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>The Assembly served simultaneously as India's constituent drafting organ and provisional national parliament until the first general elections of 1951-52.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>Whenever the Assembly met as a legislative body, it was chaired by G.V. Mavalankar, NOT Dr. Rajendra Prasad.</li>
          <li>The National Flag was adopted before independence (22 July 1947), whereas the National Anthem was adopted on 24 January 1950.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: Assembly Reconstitution &amp; Dual Function Split</div>
      <div class="visual-desc">Structural transformation post-partition and the separation of constituent vs legislative powers.</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 180" width="100%" height="100%">
        <rect width="920" height="180" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(40, 25)">
          <rect width="240" height="130" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">Seat Reconstitution</text>
          <text x="15" y="50" font-family="sans-serif" font-size="11" fill="#334155">Pre-Partition: 389 Seats</text>
          <text x="15" y="72" font-family="sans-serif" font-size="11" font-weight="700" fill="#0f172a">Post-Partition: 299 Seats</text>
          <text x="15" y="94" font-family="sans-serif" font-size="10" fill="#475569">Provinces: 229 | Princely: 70</text>
          <text x="15" y="114" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-02-040, 041</text>
        </g>
        <path d="M 285 90 L 335 90" stroke="#94a3b8" stroke-width="2"/>
        <g transform="translate(340, 25)">
          <rect width="260" height="130" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">Role A: Constituent Body</text>
          <text x="15" y="50" font-family="sans-serif" font-size="11" fill="#334155">Task: Draft the Constitution</text>
          <text x="15" y="72" font-family="sans-serif" font-size="11" font-weight="700" fill="#0f172a">President: Dr. Rajendra Prasad</text>
          <text x="15" y="94" font-family="sans-serif" font-size="10" fill="#475569">Sovereign organic authority</text>
          <text x="15" y="114" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-02-043</text>
        </g>
        <g transform="translate(620, 25)">
          <rect width="260" height="130" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">Role B: Provisional Parliament</text>
          <text x="15" y="50" font-family="sans-serif" font-size="11" fill="#334155">Task: Ordinary Lawmaking</text>
          <text x="15" y="72" font-family="sans-serif" font-size="11" font-weight="700" fill="#0f172a">Speaker: G.V. Mavalankar</text>
          <text x="15" y="94" font-family="sans-serif" font-size="10" fill="#475569">Dominion legislative power</text>
          <text x="15" y="114" font-family="sans-serif" font-size="9" font-weight="700" fill="#d97706">F-02-044</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        Following the Mountbatten Plan, the Assembly's total strength fell from 389 to 299 members (229 British Indian provinces and 70 Princely States). The Assembly acquired sovereign status and split into two separate roles: a constituent drafting body chaired by Dr. Rajendra Prasad and a provisional legislature chaired by Speaker G.V. Mavalankar.
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw a box labeled [Assembly: 299 Seats] splitting into two dual branches: Left branch [Constituent Role: Dr. Rajendra Prasad] and Right branch [Legislative Role: G.V. Mavalankar]. Note the total duration (1947 to 1952).
      </div>
    </div>
  </div>

  <!-- STATION 6 -->
  <div class="station-card" id="station-6">
    <div class="station-header">
      <h2>Station 6: Committee Architecture &amp; The Drafting Committee (1947 to 1948)</h2>
      <span class="station-id">POL-P01-C02-006</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-050: 8 Major Committees</span>
      <span class="fact-tag">F-02-051: Nehru Heads 3 Committees</span>
      <span class="fact-tag">F-02-052: Patel Heads Advisory &amp; Provincial</span>
      <span class="fact-tag">F-02-053: Prasad Heads Rules &amp; Steering</span>
      <span class="fact-tag">F-02-054: Drafting Committee 29 Aug 1947</span>
      <span class="fact-tag">F-02-055: Dr. B.R. Ambedkar Chairman</span>
      <span class="fact-tag">F-02-056: 7 Members Composition</span>
      <span class="fact-tag">F-02-060: Sir B.N. Rau Draft</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>The sheer complexity of drafting organic constitutional law necessitated a functional division of labor among specialized expert committees.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. 8 Major Committees &amp; Drafting Composition</div>
        <ul>
          <li>Jawaharlal Nehru chaired 3 major committees: Union Powers, Union Constitution, and States Committee.</li>
          <li>Sardar Vallabhbhai Patel chaired 2 major committees: Provincial Constitution Committee and Advisory Committee on Fundamental Rights, Minorities, and Tribal Areas.</li>
          <li>Dr. Rajendra Prasad chaired 2 major committees: Rules of Procedure and Steering Committee.</li>
          <li>Drafting Committee constituted on 29 August 1947 under Dr. B.R. Ambedkar with 7 members:
            <br>1. Dr. B.R. Ambedkar (Chairman)
            <br>2. N. Gopalaswami Ayyangar
            <br>3. Alladi Krishnaswamy Ayyar
            <br>4. Dr. K.M. Munshi
            <br>5. Syed Mohammad Saadulla
            <br>6. N. Madhava Rau (replaced B.L. Mitter who resigned due to ill health)
            <br>7. T.T. Krishnamachari (replaced D.P. Khaitan who died in 1948)
          </li>
          <li>Sir B.N. Rau prepared initial draft (243 articles, 13 schedules). Ambedkar Committee published first official draft in February 1948 (315 articles, 8 schedules).</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>The Drafting Committee worked for 141 days, scrutinizing international precedents and domestic compromises, presenting the final Draft Constitution to the Assembly in November 1948.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>Sir B.N. Rau was the Constitutional Advisor, NOT a member of the Drafting Committee.</li>
          <li>Remember the two member replacements: Madhava Rau replaced B.L. Mitter; T.T. Krishnamachari replaced D.P. Khaitan.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: 7-Member Drafting Committee Matrix</div>
      <div class="visual-desc">Composition, leadership, and replacements in the Drafting Committee (29 August 1947).</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 190" width="100%" height="100%">
        <rect width="920" height="190" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(330, 15)">
          <rect width="260" height="40" rx="6" fill="#1e3a8a"/>
          <text x="130" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">Chairman: Dr. B.R. Ambedkar</text>
        </g>
        <g transform="translate(30, 70)">
          <rect width="270" height="45" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="27" font-family="sans-serif" font-size="11" font-weight="600" fill="#1e40af">1. N. Gopalaswami Ayyangar</text>
        </g>
        <g transform="translate(325, 70)">
          <rect width="270" height="45" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="27" font-family="sans-serif" font-size="11" font-weight="600" fill="#1e40af">2. Alladi Krishnaswamy Ayyar</text>
        </g>
        <g transform="translate(620, 70)">
          <rect width="270" height="45" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="27" font-family="sans-serif" font-size="11" font-weight="600" fill="#1e40af">3. Dr. K.M. Munshi</text>
        </g>
        <g transform="translate(30, 125)">
          <rect width="270" height="45" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="27" font-family="sans-serif" font-size="11" font-weight="600" fill="#1e40af">4. Syed Mohammad Saadulla</text>
        </g>
        <g transform="translate(325, 125)">
          <rect width="270" height="45" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="600" fill="#92400e">5. N. Madhava Rau</text>
          <text x="12" y="36" font-family="sans-serif" font-size="9" fill="#78350f">Replaced B.L. Mitter (ill health)</text>
        </g>
        <g transform="translate(620, 125)">
          <rect width="270" height="45" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="600" fill="#92400e">6. T.T. Krishnamachari</text>
          <text x="12" y="36" font-family="sans-serif" font-size="9" fill="#78350f">Replaced D.P. Khaitan (died 1948)</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        The Drafting Committee set up on 29 August 1947 had seven members: Dr. B.R. Ambedkar (Chairman), N. Gopalaswami Ayyangar, Alladi Krishnaswamy Ayyar, Dr. K.M. Munshi, Syed Mohammad Saadulla, N. Madhava Rau (who replaced B.L. Mitter), and T.T. Krishnamachari (who replaced D.P. Khaitan).
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw an umbrella box [Dr. B.R. Ambedkar: Chairman] with six spokes below. Mark two spokes with an asterisk noting the replacements: [Madhwa Rau (ex-Mitter)] and [Krishnamachari (ex-Khaitan)].
      </div>
    </div>
  </div>

  <!-- STATION 7 -->
  <div class="station-card" id="station-7">
    <div class="station-header">
      <h2>Station 7: Three Readings, Enactment &amp; Two-Tier Enforcement (1948 to 1950)</h2>
      <span class="station-id">POL-P01-C02-007</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-065: 3 Readings Process</span>
      <span class="fact-tag">F-02-066: 7,635 Amendments Proposed</span>
      <span class="fact-tag">F-02-067: 2,473 Debated in Assembly</span>
      <span class="fact-tag">F-02-068: Ambedkar 25 Nov 1949 Speech</span>
      <span class="fact-tag">F-02-069: Adoption 26 Nov 1949</span>
      <span class="fact-tag">F-02-070: 284 Members Signed</span>
      <span class="fact-tag">F-02-071: 16 Immediate Priority Articles</span>
      <span class="fact-tag">F-02-073: Commencement 26 Jan 1950</span>
      <span class="fact-tag">F-02-075: Article 395 Repeals</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>The necessity for thorough democratic scrutiny of every single draft clause before formal constitutional adoption.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. The 3 Readings &amp; Two-Tier Enforcement</div>
        <ul>
          <li>First Reading (4 to 9 Nov 1948): General debate on the draft constitution.</li>
          <li>Second Reading (15 Nov 1948 to 17 Oct 1949): Clause-by-clause scrutiny. Out of 7,635 amendments proposed, 2,473 were actually discussed and voted on.</li>
          <li>Third Reading (14 to 26 Nov 1949): Motion declared settled by Dr. Ambedkar and passed on 26 November 1949.</li>
          <li>Final Document: Contained Preamble, 395 Articles, and 8 Schedules. 284 members out of 299 signed the official document.</li>
          <li>Two-Tier Enforcement Formula:
            <br>&bull; Tier 1 (26 Nov 1949): Article 394 brought 16 priority articles into force immediately (Articles 5, 6, 7, 8, 9 [Citizenship], 60 [Presidential Oath], 324 [Election Commission], 366, 367, 379, 380, 388, 391, 392, 393, 394).
            <br>&bull; Tier 2 (26 Jan 1950): The remaining provisions came into force on Republic Day (celebrating Purna Swaraj Day 26 Jan 1930).
          </li>
          <li>Statutory Repeal: Article 395 repealed the Indian Independence Act 1947 and the Government of India Act 1935.</li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>India transitioned from a British Dominion into a sovereign democratic republic with its own supreme indigenous organic law.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>Do not claim the entire Constitution came into force on 26 January 1950. 16 critical articles took effect on 26 November 1949 itself via Article 394.</li>
          <li>The Preamble was enacted AFTER the entire Constitution was already passed.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: Two-Tier Enforcement Architecture (Article 394 Split)</div>
      <div class="visual-desc">Immediate enforcement on 26 November 1949 versus full commencement on 26 January 1950.</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 180" width="100%" height="100%">
        <rect width="920" height="180" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(40, 25)">
          <rect width="390" height="130" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="13" font-weight="700" fill="#1e40af">Tier 1: Adoption Date (26 Nov 1949)</text>
          <text x="15" y="50" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">16 Priority Articles Effective Immediately:</text>
          <text x="15" y="70" font-family="sans-serif" font-size="10" fill="#334155">Citizenship: Arts. 5, 6, 7, 8, 9</text>
          <text x="15" y="88" font-family="sans-serif" font-size="10" fill="#334155">Elections &amp; Oath: Arts. 60, 324</text>
          <text x="15" y="106" font-family="sans-serif" font-size="10" fill="#334155">Provisional Parliament &amp; Title: Arts. 366, 367, 379-394</text>
          <text x="15" y="122" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">Article 394 Mandate (F-02-071)</text>
        </g>
        <g transform="translate(490, 25)">
          <rect width="390" height="130" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="15" y="25" font-family="sans-serif" font-size="13" font-weight="700" fill="#166534">Tier 2: Commencement Date (26 Jan 1950)</text>
          <text x="15" y="50" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Full Constitution In Force:</text>
          <text x="15" y="70" font-family="sans-serif" font-size="10" fill="#334155">Preamble, Fundamental Rights, DPSPs, Judiciary</text>
          <text x="15" y="88" font-family="sans-serif" font-size="10" fill="#334155">Historical Link: Commemorates Purna Swaraj Day 1930</text>
          <text x="15" y="106" font-family="sans-serif" font-size="10" fill="#334155">Article 395: Repealed 1947 Indep. Act &amp; 1935 GOI Act</text>
          <text x="15" y="122" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">Republic Day (F-02-073)</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        The Constitution followed a two-tier enforcement schedule: on 26 November 1949, Article 394 brought 16 priority articles into force immediately covering citizenship (Articles 5 to 9), the presidential oath (Article 60), the Election Commission (Article 324), and provisional provisions. The remaining bulk of the Constitution commenced on 26 January 1950, when Article 395 repealed the Government of India Act 1935 and Indian Independence Act 1947.
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw two side-by-side columns labeled [26 Nov 1949: 16 Articles (Art. 394)] and [26 Jan 1950: Full Constitution + Art. 395 Repeals]. List the 3 key subject areas under each date.
      </div>
    </div>
  </div>

  <!-- STATION 8 -->
  <div class="station-card" id="station-8">
    <div class="station-header">
      <h2>Station 8: Symbols, Criticisms &amp; Madhya Pradesh Contributions</h2>
      <span class="station-id">POL-P01-C02-008</span>
    </div>
    <div class="fact-tags">
      <span class="fact-tag">F-02-076: Elephant Seal</span>
      <span class="fact-tag">F-02-077: Raizada Calligraphy</span>
      <span class="fact-tag">F-02-078: Beohar Rammanohar Sinha (Jabalpur)</span>
      <span class="fact-tag">F-02-079: CP &amp; Berar Delegates</span>
      <span class="fact-tag">F-02-081: 5 Major Criticisms</span>
      <span class="fact-tag">F-02-083: Granville Austin Assessment</span>
      <span class="fact-tag">F-02-085: MP Assembly Leaders</span>
    </div>
    <div class="scaffold-grid">
      <div class="scaffold-box trigger">
        <div class="scaffold-title">1. Catalyst / Trigger</div>
        <ul>
          <li>The artistic beautification of the primary manuscript, institutional symbols, and colonial criticisms leveled against the Assembly's representative mandate.</li>
        </ul>
      </div>
      <div class="scaffold-box mechanism">
        <div class="scaffold-title">2. Artistic Masterwork &amp; MP Delegations</div>
        <ul>
          <li>Symbols: Elephant was adopted as the official seal of the Constituent Assembly.</li>
          <li>Calligraphy: Original English text calligraphed by Prem Behari Narain Raizada in flowing italic style without any monetary fee.</li>
          <li>Madhya Pradesh Art Milestone: Beohar Rammanohar Sinha of Jabalpur illuminated and decorated the original Preamble page alongside Nandalal Bose of Shantiniketan. Vasant Krishan Vaidya calligraphed the Hindi version.</li>
          <li>Madhya Pradesh Leadership: Premier Pt. Ravishankar Shukla (CP &amp; Berar), Dr. Hari Singh Gour (pioneering legal luminary from Sagar), Seth Govind Das (champion of Hindi language from Jabalpur), and Frank Anthony (nominated Anglo-Indian representative from Jabalpur).</li>
          <li>Refutation of 5 Criticisms:
            <br>1. Not Representative: Refuted by Granville Austin, who showed Congress functioned as an umbrella body representing all ideologies.
            <br>2. Not Sovereign: Refuted by Section 6 of Indian Independence Act 1947, giving unfettered constituent power.
            <br>3. Time-Consuming: Refuted by Dr. Ambedkar; the US Constitution had only 7 articles taking 4 months, whereas India had 395 articles covering a diverse subcontinent.
            <br>4. Congress Dominance: Refuted; non-Congress luminaries were given leadership of prime drafting tasks.
            <br>5. Lawyer-Dominated: Ensured precision, durability, and robust institutional checks.
          </li>
        </ul>
      </div>
      <div class="scaffold-box outcome">
        <div class="scaffold-title">3. Institutional Outcome</div>
        <ul>
          <li>The Constitution stands as the world's most enduring and meticulously debated post-colonial democratic document.</li>
        </ul>
      </div>
      <div class="scaffold-box trap">
        <div class="scaffold-title">4. Exam Trap</div>
        <ul>
          <li>Always mention Beohar Rammanohar Sinha of Jabalpur for MPPSC; he was the sole artist who illuminated the iconic Preamble page.</li>
          <li>Naziruddin Ahmad coined the derisive term "Drifting Committee", which Dr. Ambedkar refuted on the floor of the Assembly.</li>
        </ul>
      </div>
    </div>
    <div class="visual-container">
      <div class="visual-title">Visual Blueprint: Madhya Pradesh Constituent Assembly Matrix</div>
      <div class="visual-desc">Prominent regional leaders from Central Provinces, Berar, and Central India who shaped the organic law.</div>
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 180" width="100%" height="100%">
        <rect width="920" height="180" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
        <g transform="translate(30, 25)">
          <rect width="200" height="130" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">Beohar Rammanohar Sinha</text>
          <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Jabalpur Artist</text>
          <text x="12" y="66" font-family="sans-serif" font-size="10" fill="#334155">Decorated &amp; illuminated</text>
          <text x="12" y="82" font-family="sans-serif" font-size="10" fill="#334155">the original Preamble page</text>
          <text x="12" y="98" font-family="sans-serif" font-size="10" fill="#334155">under Nandalal Bose.</text>
          <text x="12" y="118" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-02-078 (MP Anchor)</text>
        </g>
        <g transform="translate(250, 25)">
          <rect width="200" height="130" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">Pt. Ravishankar Shukla</text>
          <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Premier CP &amp; Berar</text>
          <text x="12" y="66" font-family="sans-serif" font-size="10" fill="#334155">Advocated provincial</text>
          <text x="12" y="82" font-family="sans-serif" font-size="10" fill="#334155">autonomy and Hindi</text>
          <text x="12" y="98" font-family="sans-serif" font-size="10" fill="#334155">as official language.</text>
          <text x="12" y="118" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-02-079 (MP Anchor)</text>
        </g>
        <g transform="translate(470, 25)">
          <rect width="200" height="130" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">Dr. Hari Singh Gour</text>
          <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Sagar Legal Jurist</text>
          <text x="12" y="66" font-family="sans-serif" font-size="10" fill="#334155">Pioneered legal reforms,</text>
          <text x="12" y="82" font-family="sans-serif" font-size="10" fill="#334155">judiciary independence,</text>
          <text x="12" y="98" font-family="sans-serif" font-size="10" fill="#334155">and university education.</text>
          <text x="12" y="118" font-family="sans-serif" font-size="9" font-weight="700" fill="#d97706">F-02-085 (MP Anchor)</text>
        </g>
        <g transform="translate(690, 25)">
          <rect width="200" height="130" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
          <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#9f1239">Frank Anthony</text>
          <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Jabalpur Representative</text>
          <text x="12" y="66" font-family="sans-serif" font-size="10" fill="#334155">Anglo-Indian floor leader,</text>
          <text x="12" y="82" font-family="sans-serif" font-size="10" fill="#334155">secured constitutional</text>
          <text x="12" y="98" font-family="sans-serif" font-size="10" fill="#334155">safeguards in Arts 331/333.</text>
          <text x="12" y="118" font-family="sans-serif" font-size="9" font-weight="700" fill="#e11d48">F-02-085 (MP Anchor)</text>
        </g>
      </svg>
      <div class="text-twin">
        <div class="text-twin-title">Accessible Text Twin</div>
        Madhya Pradesh made foundational contributions to the Constituent Assembly: artist Beohar Rammanohar Sinha of Jabalpur illuminated the original Preamble page; Premier Pt. Ravishankar Shukla shaped provincial governance; Dr. Hari Singh Gour of Sagar advocated judicial independence; and Frank Anthony of Jabalpur secured Anglo-Indian representation.
      </div>
      <div class="sketch-box">
        <div class="sketch-title">45-Second Answer Sketch</div>
        Draw a quadrant matrix with four boxes representing MP leaders: [Beohar Sinha: Preamble Art], [Pt. R.S. Shukla: Premier CP &amp; Berar], [Dr. H.S. Gour: Sagar Legal Scholar], [Frank Anthony: Anglo-Indian Safeguards].
      </div>
    </div>
  </div>

  <!-- PRACTICE SECTION: 12-QUESTION BANK -->
  <div class="practice-section" id="practice">
    <h2>MPPSC Examination Practice &amp; Complete Model Answers</h2>
    <p class="practice-desc">Forensic model answers formulated under exact MPPSC word limits and scoring rubrics.</p>

    <!-- 3-MARKERS -->
    <div class="question-card">
      <span class="question-badge badge-3m">3-Marker (15 to 20 Words)</span>
      <div class="question-text">1. State the significance of the Objectives Resolution in the making of the Indian Constitution.</div>
      <div class="model-answer">
        Moved by Jawaharlal Nehru on 13 December 1946 and adopted on 22 January 1947, it laid down constitutional fundamentals and formed the basis of the Preamble.
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-3m">3-Marker (15 to 20 Words)</span>
      <div class="question-text">2. Name the two member replacements in the Drafting Committee of the Constituent Assembly.</div>
      <div class="model-answer">
        N. Madhava Rau replaced B.L. Mitter (who resigned due to ill health), and T.T. Krishnamachari replaced D.P. Khaitan (who passed away in 1948).
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-3m">3-Marker (15 to 20 Words)</span>
      <div class="question-text">3. Which provisions of the Indian Constitution came into immediate effect on 26 November 1949?</div>
      <div class="model-answer">
        Under Article 394, 16 articles came into immediate force, including Articles 5 to 9 (Citizenship), 60 (Oath), 324 (Elections), 366, 367, 379 to 394.
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-3m">3-Marker (15 to 20 Words)</span>
      <div class="question-text">4. Mention the contribution of Beohar Rammanohar Sinha to the Constitution of India.</div>
      <div class="model-answer">
        A renowned artist from Jabalpur (MP), he designed, illuminated, and decorated the iconic original manuscript page of the Preamble under Nandalal Bose.
      </div>
    </div>

    <!-- 5-MARKERS -->
    <div class="question-card">
      <span class="question-badge badge-5m">5-Marker (50 Words)</span>
      <div class="question-text">5. Explain the dual-role architecture of the Constituent Assembly following the Indian Independence Act 1947.</div>
      <div class="model-answer">
        Under Section 6 of the Indian Independence Act 1947, the Constituent Assembly became fully sovereign with dual responsibilities meeting on separate days:
        <br>1. <strong>Constituent Role:</strong> Drafting the national organic law, presided over by Dr. Rajendra Prasad.
        <br>2. <strong>Legislative Role:</strong> Functioning as India's provisional parliament for ordinary statute-making, presided over by Speaker G.V. Mavalankar.
        <br>This dual architecture continued until the first general elections in 1951-52.
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-5m">5-Marker (50 Words)</span>
      <div class="question-text">6. Discuss the composition and election method of the Constituent Assembly under the Cabinet Mission Plan.</div>
      <div class="model-answer">
        The Cabinet Mission Plan fixed total strength at 389 seats: 296 for British India (292 provincial plus 4 Chief Commissioners') and 93 for Princely States. Seats were allocated at roughly 1 seat per million population divided among Muslims, Sikhs, and General. It was partly elected (indirectly by provincial assemblies via single transferable vote) and partly nominated (by Princely State rulers).
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-5m">5-Marker (50 Words)</span>
      <div class="question-text">7. Analyze the major committees of the Constituent Assembly and their leadership distribution.</div>
      <div class="model-answer">
        The Assembly established 8 major committees reflecting institutional consensus:
        <br>&bull; <strong>Jawaharlal Nehru:</strong> Chaired Union Powers, Union Constitution, and States Committees.
        <br>&bull; <strong>Sardar Patel:</strong> Chaired Provincial Constitution and Advisory Committee on Minorities and Fundamental Rights.
        <br>&bull; <strong>Dr. Rajendra Prasad:</strong> Chaired Rules of Procedure and Steering Committees.
        <br>&bull; <strong>Dr. B.R. Ambedkar:</strong> Chaired the Drafting Committee set up on 29 August 1947.
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-5m">5-Marker (50 Words)</span>
      <div class="question-text">8. Outline the prominent contributions of Madhya Pradesh leaders in the Constituent Assembly.</div>
      <div class="model-answer">
        Leaders from Central Provinces and Berar made decisive contributions:
        <br>1. <strong>Artistic:</strong> Beohar Rammanohar Sinha (Jabalpur) illuminated the original Preamble page.
        <br>2. <strong>Administrative:</strong> Premier Pt. Ravishankar Shukla shaped provincial autonomy provisions.
        <br>3. <strong>Legal &amp; Institutional:</strong> Dr. Hari Singh Gour (Sagar) led judicial reform arguments.
        <br>4. <strong>Minority Rights:</strong> Frank Anthony (Jabalpur) represented Anglo-Indians and secured Articles 331 and 333.
      </div>
    </div>

    <!-- 11-MARKERS -->
    <div class="question-card">
      <span class="question-badge badge-11m">11-Marker (200 Words)</span>
      <div class="question-text">9. Critically evaluate the Constituent Assembly of India regarding its representative character, sovereignty, and democratic legitimacy. How did the Assembly refute contemporary criticisms?</div>
      <div class="model-answer">
        <strong>1. Introduction:</strong> The Constituent Assembly convened in December 1946 to draft India's sovereign charter. Critics categorized it as a non-sovereign, indirectly elected body dominated by a single party and caste.
        <br><br>
        <strong>2. Examination of Major Criticisms:</strong>
        <br>&bull; <em>Not a Representative Body:</em> Critics argued members were elected on a restricted 1935 franchise (representing only 28.5% of adults). However, Granville Austin observed that Congress accommodated eminent non-party jurists (Dr. Ambedkar, Alladi, Sapru, Munshi), making it a microcosm of Indian society.
        <br>&bull; <em>Not a Sovereign Body:</em> Winston Churchill termed it a creation of British Cabinet proposals. However, Section 6 of the Indian Independence Act 1947 conferred unfettered sovereignty, authorizing the Assembly to abrogate any British legislation.
        <br>&bull; <em>Time Consuming:</em> Naziruddin Ahmad dubbed it a "Drifting Committee". Dr. Ambedkar refuted this by demonstrating that unlike the 7-article US Constitution framed in 4 months, India's diverse social realities required 2 years, 11 months, and 18 days to formulate 395 articles.
        <br>&bull; <em>Congress and Caste Monopoly:</em> Lord Simon called it "a body of Hindus". In truth, diverse representation was maintained, with minorities holding key committee posts (H.C. Mookherjee, Frank Anthony, Sardar Patel).
        <br><br>
        <strong>3. Conclusion:</strong> Through consensus and accommodation, the Assembly transcended formal procedural limitations, producing a durable democratic framework that has survived over seven decades.
      </div>
    </div>

    <div class="question-card">
      <span class="question-badge badge-11m">11-Marker (200 Words)</span>
      <div class="question-text">10. Detail the chronological journey of the Draft Constitution through its Three Readings. Explain the legal significance of the two-tier enforcement mechanism under Articles 394 and 395.</div>
      <div class="model-answer">
        <strong>1. Introduction:</strong> Following the preparation of the initial draft by Sir B.N. Rau and refinement by Dr. Ambedkar's Drafting Committee, the Draft Constitution underwent extensive legislative scrutiny through three formal readings between November 1948 and November 1949.
        <br><br>
        <strong>2. The Three Readings:</strong>
        <br>&bull; <em>First Reading (4-9 Nov 1948):</em> General principles introduced by Dr. Ambedkar along with his legendary speech on the draft structure and emergency powers.
        <br>&bull; <em>Second Reading (15 Nov 1948 to 17 Oct 1949):</em> Clause-by-clause scrutiny. An unprecedented 7,635 amendments were tabled, of which 2,473 were actively debated and voted on floor debates.
        <br>&bull; <em>Third Reading (14-26 Nov 1949):</em> Final review of consolidated clauses. On 26 November 1949, the Assembly adopted the Constitution with 284 signatures.
        <br><br>
        <strong>3. The Two-Tier Enforcement Mechanism:</strong>
        <br>&bull; <em>Tier 1 (26 November 1949):</em> Under Article 394, sixteen critical operational articles took effect immediately: Citizenship (Arts. 5-9) to handle post-partition refugee status, Presidential Oath (Art. 60), Election Commission (Art. 324) to prepare electoral rolls, and provisional parliament machinery.
        <br>&bull; <em>Tier 2 (26 January 1950):</em> Full commencement of the remaining Constitution on Republic Day, chosen to commemorate the Purna Swaraj declaration of 26 January 1930.
        <br>&bull; <em>Statutory Cleansing:</em> Article 395 repealed the Government of India Act 1935 and Indian Independence Act 1947, severing imperial continuity.
        <br><br>
        <strong>4. Conclusion:</strong> This two-tier schedule provided immediate administrative legality while aligning full republican sovereignty with national historical memory.
      </div>
    </div>

  </div>

  <div class="footer-nav">
    StudyForge Sovereign Indian Polity &bull; Part I: Constitutional Framework &bull; Chapter 02 Complete
    <br>Next: Chapter 03: Salient Features of the Constitution
  </div>

</div>

</body>
</html>
"""

# Enforce zero-dash rule
clean_html = html_content.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open(out_file, 'w', encoding='utf-8') as f:
    f.write(clean_html)

print("Assembled Chapter 02 production textbook HTML successfully!")

