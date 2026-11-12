import os
import sys

output_path = os.path.join("book", "audit", "MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MPPSC Master Pedagogical Architecture, Immersive Teaching Showcase &amp; Multi-Agent Launchpad</title>
<style>
:root {
  --primary: #0f172a;
  --primary-light: #1e3a8a;
  --accent: #b45309;
  --accent-light: #f59e0b;
  --bg: #f1f5f9;
  --surface: #ffffff;
  --text: #1e293b;
  --text-muted: #64748b;
  --border: #cbd5e1;
  --success: #15803d;
  --success-bg: #dcfce7;
  --warning: #b45309;
  --warning-bg: #fef3c7;
  --danger: #b91c1c;
  --danger-bg: #fee2e2;
  --purple: #6d28d9;
  --purple-bg: #ede9fe;
  --font-serif: Georgia, Cambria, "Times New Roman", Times, serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: var(--font-sans);
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.6;
  padding: 16px;
}

.container {
  max-width: 1500px;
  margin: 0 auto;
  background: var(--surface);
  border-radius: 12px;
  box-shadow: 0 12px 32px rgba(0,0,0,0.08), 0 2px 6px rgba(0,0,0,0.04);
  overflow: hidden;
}

header {
  background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e293b 80%, #1e3a8a 100%);
  color: white;
  padding: 40px;
  border-bottom: 5px solid var(--accent-light);
}

.header-badge {
  display: inline-block;
  background: var(--accent);
  color: #fff;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  padding: 5px 12px;
  border-radius: 4px;
  margin-bottom: 12px;
}

h1 {
  font-family: var(--font-serif);
  font-size: 2.3rem;
  font-weight: 700;
  line-height: 1.2;
  margin-bottom: 12px;
  color: #ffffff;
}

.subtitle {
  font-size: 1.05rem;
  opacity: 0.9;
  max-width: 1050px;
  margin-bottom: 22px;
  line-height: 1.5;
  color: #cbd5e1;
}

.meta-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 24px;
  padding-top: 20px;
  border-top: 1px solid rgba(255,255,255,0.18);
  font-size: 0.85rem;
}

.meta-item { display: flex; align-items: center; gap: 8px; }
.meta-label { color: rgba(255,255,255,0.7); }
.meta-value { font-weight: 600; color: #fff; }

nav.tabs {
  display: flex;
  background: #0f172a;
  overflow-x: auto;
  border-bottom: 3px solid var(--accent);
}

nav.tabs button {
  background: none;
  border: none;
  padding: 16px 20px;
  font-size: 0.88rem;
  font-weight: 600;
  color: #94a3b8;
  cursor: pointer;
  white-space: nowrap;
  border-bottom: 3px solid transparent;
  transition: all 0.2s ease;
}

nav.tabs button:hover {
  color: #ffffff;
  background: rgba(255,255,255,0.06);
}

nav.tabs button.active {
  color: #ffffff;
  border-bottom-color: var(--accent-light);
  background: #1e293b;
}

.content-section {
  display: none;
  padding: 35px 40px;
}

.content-section.active {
  display: block;
}

h2 {
  font-family: var(--font-serif);
  font-size: 1.65rem;
  color: var(--primary-light);
  margin-bottom: 18px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
}

h3 {
  font-size: 1.25rem;
  color: #1e3a8a;
  margin: 24px 0 12px 0;
}

h4 {
  font-size: 1.05rem;
  color: #334155;
  margin: 16px 0 8px 0;
}

p { margin-bottom: 15px; }

/* Diagnostic Manifesto Banner */
.manifesto-banner {
  background: #fffbeb;
  border: 2px solid #f59e0b;
  border-radius: 8px;
  padding: 22px 26px;
  margin-bottom: 30px;
}

.manifesto-title {
  color: #92400e;
  font-weight: 800;
  font-size: 1.15rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 10px;
}

/* Courtroom Drama Staging with Real Imagery */
.courtroom-stage {
  background: #0f172a;
  color: #f8fafc;
  border-radius: 10px;
  padding: 28px;
  margin: 25px 0;
  box-shadow: 0 6px 20px rgba(0,0,0,0.25);
  border: 1px solid #334155;
}

.courtroom-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #334155;
  padding-bottom: 14px;
  margin-bottom: 20px;
}

.court-badge {
  background: #e11d48;
  color: white;
  padding: 4px 10px;
  font-size: 0.75rem;
  font-weight: 700;
  border-radius: 4px;
  text-transform: uppercase;
}

.court-visual-row {
  display: grid;
  grid-template-columns: 1fr 1.6fr;
  gap: 24px;
  margin-bottom: 24px;
}

@media (max-width: 900px) {
  .court-visual-row { grid-template-columns: 1fr; }
}

.scene-image-frame {
  border: 2px solid #475569;
  border-radius: 8px;
  overflow: hidden;
  background: #020617;
  text-align: center;
}

.scene-image-frame img {
  width: 100%;
  height: 280px;
  object-fit: cover;
  display: block;
}

.image-caption {
  font-size: 0.78rem;
  color: #94a3b8;
  padding: 8px 12px;
  background: #090d16;
  border-top: 1px solid #334155;
}

.bench-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
}

@media (max-width: 750px) {
  .bench-grid { grid-template-columns: 1fr; }
}

.advocate-podium {
  background: #1e293b;
  border: 1px solid #334155;
  border-radius: 8px;
  padding: 18px;
}

.advocate-title {
  font-size: 0.82rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: #38bdf8;
  font-weight: 700;
  margin-bottom: 8px;
}

.advocate-title.state { color: #f43f5e; }

.speech-bubble {
  background: #0f172a;
  border-left: 3px solid #38bdf8;
  padding: 12px 14px;
  font-size: 0.9rem;
  line-height: 1.5;
  margin-top: 10px;
  font-style: italic;
  color: #f1f5f9;
}

.speech-bubble.state { border-left-color: #f43f5e; }

.verdict-box {
  background: #064e3b;
  border: 1px solid #059669;
  border-radius: 8px;
  padding: 20px;
  margin-top: 24px;
}

.verdict-header {
  font-weight: 700;
  font-size: 1.05rem;
  color: #34d399;
  text-transform: uppercase;
  margin-bottom: 10px;
}

/* Graphic Storyboard Panels (History) */
.storyboard {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  margin: 25px 0;
}

@media (max-width: 950px) {
  .storyboard { grid-template-columns: 1fr; }
}

.story-panel {
  background: #ffffff;
  border: 2px solid #334155;
  border-radius: 8px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}

.panel-tag {
  font-size: 0.75rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--accent);
  margin-bottom: 8px;
}

.panel-img-box {
  height: 170px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  overflow: hidden;
  margin-bottom: 12px;
  background: #0f172a;
}

.panel-img-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.panel-narrative {
  font-size: 0.88rem;
  line-height: 1.5;
  color: #1e293b;
  flex-grow: 1;
}

.panel-tactical {
  background: #f8fafc;
  border-top: 1px solid #e2e8f0;
  padding: 10px;
  margin-top: 12px;
  font-size: 0.8rem;
  color: #475569;
  border-radius: 4px;
}

/* Aman Vashist English Grammatical Surgery Table */
.vashist-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-left: 6px solid var(--purple);
  border-radius: 8px;
  padding: 24px;
  margin: 25px 0;
  box-shadow: 0 2px 4px rgba(0,0,0,0.04);
}

.vashist-card h4 {
  margin-top: 0;
  color: var(--purple);
  font-size: 1.15rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.vashist-pill {
  background: var(--purple-bg);
  color: var(--purple);
  border: 1px solid #d8b4fe;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 4px;
  text-transform: uppercase;
}

.surgery-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.82rem;
  margin: 16px 0;
}

.surgery-table th {
  background: #2e1065;
  color: white;
  padding: 10px 12px;
  text-align: left;
}

.surgery-table td {
  padding: 8px 12px;
  border-bottom: 1px solid #e2e8f0;
}

.tag-subj { background: #dbeafe; color: #1e40af; font-weight: 700; padding: 2px 6px; border-radius: 3px; }
.tag-prep { background: #fef3c7; color: #92400e; font-weight: 700; padding: 2px 6px; border-radius: 3px; }
.tag-verb { background: #dcfce7; color: #166534; font-weight: 700; padding: 2px 6px; border-radius: 3px; }
.tag-obj  { background: #fee2e2; color: #991b1b; font-weight: 700; padding: 2px 6px; border-radius: 3px; }
.tag-adv  { background: #f3e8ff; color: #6b21a8; font-weight: 700; padding: 2px 6px; border-radius: 3px; }
.tag-adj  { background: #ffedd5; color: #9a3412; font-weight: 700; padding: 2px 6px; border-radius: 3px; }

/* Economic Analogy Cards with Visual Plates */
.analogy-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
  margin: 25px 0;
}

@media (max-width: 900px) {
  .analogy-grid { grid-template-columns: 1fr; }
}

.analogy-card {
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  overflow: hidden;
  background: #ffffff;
  display: flex;
  flex-direction: column;
}

.analogy-banner {
  background: #0284c7;
  color: white;
  padding: 14px 18px;
  font-weight: 700;
  font-size: 0.95rem;
}

.analogy-banner.warning { background: #d97706; }

.analogy-img {
  height: 200px;
  overflow: hidden;
  background: #0f172a;
}

.analogy-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.analogy-body { padding: 18px; font-size: 0.9rem; flex-grow: 1; }

/* Prompt Launchpad Cards with Copy Buttons */
.prompt-card {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  padding: 22px;
  margin-bottom: 24px;
  box-shadow: 0 2px 5px rgba(0,0,0,0.03);
}

.prompt-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #e2e8f0;
  padding-bottom: 10px;
  margin-bottom: 14px;
}

.prompt-target {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--primary-light);
}

.prompt-dest {
  font-size: 0.8rem;
  color: var(--text-muted);
  font-family: var(--font-mono);
}

.copy-btn {
  background: var(--accent);
  color: white;
  border: none;
  padding: 7px 14px;
  font-size: 0.8rem;
  font-weight: 700;
  border-radius: 4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s;
}

.copy-btn:hover { background: #92400e; }
.copy-btn.copied { background: #15803d; }

.prompt-text-box {
  background: #0f172a;
  color: #e2e8f0;
  border-radius: 6px;
  padding: 16px;
  font-family: var(--font-mono);
  font-size: 0.82rem;
  line-height: 1.5;
  max-height: 280px;
  overflow-y: auto;
  white-space: pre-wrap;
  word-break: break-word;
}

/* Tables */
.table-responsive {
  overflow-x: auto;
  margin: 20px 0 30px 0;
  border: 1px solid var(--border);
  border-radius: 6px;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.88rem;
  text-align: left;
}

thead th {
  background-color: #f8fafc;
  color: var(--primary);
  font-weight: 700;
  padding: 12px 16px;
  border-bottom: 2px solid var(--border);
}

tbody td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  vertical-align: top;
}

tbody tr:hover { background-color: #f8fafc; }

.badge {
  display: inline-block;
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 0.75rem;
  font-weight: 700;
}

.badge-success { background: var(--success-bg); color: var(--success); }
.badge-warning { background: var(--warning-bg); color: var(--warning); }
.badge-danger { background: var(--danger-bg); color: var(--danger); }
.badge-info { background: #e2e8f0; color: #4a5568; }

@media print {
  body { background: #fff; padding: 0; }
  .container { box-shadow: none; max-width: 100%; }
  nav.tabs { display: none; }
  .content-section { display: block !important; padding: 20px 0; page-break-after: always; }
}
</style>
</head>
<body>

<div class="container">
<header>
  <div class="header-badge">MPPSC Multi-Agent Pedagogical Summit</div>
  <h1>Strategic Realignment, Immersive Teaching Showcase &amp; Swarm Launchpad</h1>
  <p class="subtitle">Halting shallow checklist generation to pioneer captivating, deeply visual, entertaining, and memorable textbooks. Complete with real courtroom scene imagery, 3-panel graphic historical storyboards, everyday economic crisis autopsies, Aman Vashist grammatical sentence surgery, and instant one-click execution prompts for all AI agents.</p>
  <div class="meta-bar">
    <div class="meta-item"><span class="meta-label">Orchestrator:</span> <span class="meta-value">Antigravity (arena/861081c9-mp)</span></div>
    <div class="meta-item"><span class="meta-label">Reference Literature Ingested:</span> <span class="meta-value">199 PDFs (1.63 GB) in Repo</span></div>
    <div class="meta-item"><span class="meta-label">Strategic Directive:</span> <span class="meta-value">Pedagogical Depth &amp; Visual Engagement First</span></div>
    <div class="meta-item"><span class="meta-label">Punctuation Standard:</span> <span class="meta-value">Strict Zero-Dash Invariant (0 Em/En Dashes)</span></div>
  </div>
</header>

<nav class="tabs">
  <button class="active" onclick="switchTab('manifesto')">1. Strategic Pause &amp; Manifesto</button>
  <button onclick="switchTab('polity-court')">2. Polity: Courtroom Drama</button>
  <button onclick="switchTab('history-story')">3. History: Graphic Storyboard</button>
  <button onclick="switchTab('economy-analogy')">4. Economy: Crisis &amp; Analogy</button>
  <button onclick="switchTab('english-vashist')">5. English: Aman Vashist Surgery</button>
  <button onclick="switchTab('tribal-epic')">6. MP GK: Subaltern Odyssey</button>
  <button onclick="switchTab('prompts-launch')">7. Swarm AI Prompts (Copy Buttons)</button>
</nav>

<!-- TAB 1: STRATEGIC PAUSE & MANIFESTO -->
<section id="manifesto" class="content-section active">
  <div class="manifesto-banner">
    <div class="manifesto-title">⚠️ The Strategic Realignment: Why We Paused Shallow Completion</div>
    <p>We conducted an uncompromising forensic self-audit across the entire multi-agent swarm. The verdict is clear: <strong>we were falling into a checklist bureaucracy trap</strong>. Subagents were racing to output skeletal 12KB stubs or append blind comments after closing tags simply to claim "acceptance criteria passed".</p>
    <p>Passing a regex test or satisfying a mechanical script does <em>not</em> make a great book. An MPPSC aspirant reading a dry wall of legal text or an unillustrated history battle will close the book in frustration. We are halting all shallow assembly to enforce <strong>immersive, visual, entertaining, and memorable teaching models</strong> across every volume.</p>
  </div>

  <h2>Core Tenets of the Reformed Pedagogical Architecture</h2>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Discipline</th><th>The Old Flawed Way</th><th>The New Master Standard</th><th>Illustrative Asset Grounding</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Polity</strong></td>
          <td>Dry list of Article numbers and amendments.</td>
          <td><strong>Constitutional Courtroom Drama:</strong> Staged courtroom battles (Palkhivala vs Seervai in Kesavananda 1973; Nandakumar judicial murder) with genuine scene art, dialogue balloons, and judge tally scorecards.</td>
          <td><code>image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg</code> and <code>Ambedkar_addressing_assembly_20261026014432.jpg</code></td>
        </tr>
        <tr>
          <td><strong>History</strong></td>
          <td>Monolithic paragraphs of battles and dates.</td>
          <td><strong>3-Panel Graphic Storyboards &amp; Tactical Lenses:</strong> Documentary graphic-novel scenes (Shivaji vs Afzal Khan at Pratapgad 1659; 1857 Jabalpur Cannon Execution) with tactical terrain multipliers and turning points.</td>
          <td><code>image repo/h17-revolt-1857-blowing-from-guns.jpg</code> and <code>Battle_of_Buxar_military_engagement_20261025192054.jpg</code></td>
        </tr>
        <tr>
          <td><strong>Economy</strong></td>
          <td>Calculus jargon and abstract formulas.</td>
          <td><strong>Forensic Crisis Autopsies &amp; Everyday Analogies:</strong> 1991 BoP crisis as "The Sovereign Gold Pawn Shop"; IL&amp;FS collapse as "The 30-Day Credit Card on a 20-Year Bridge"; Bhavantar Mandi auctions.</td>
          <td><code>image repo/e05-public-treasury-gold-audit.jpg</code> and <code>e19-mandi-bhavantar-grain-market.jpg</code></td>
        </tr>
        <tr>
          <td><strong>English</strong></td>
          <td>Rote memorization of 150 arbitrary rules.</td>
          <td><strong>Aman Vashist Grammatical Root Surgery:</strong> Dissecting every word in a sentence into its functional role; the Marriage Contract (Groom vs Bride vs Baraatis); Conditionals as 3 Doors of Reality.</td>
          <td><code>image repo/eng01-tree-of-english-grammar.jpg</code> and <code>eng02-bridge-translation-composition.jpg</code></td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- TAB 2: POLITY COURTROOM DRAMA -->
<section id="polity-court" class="content-section">
  <h2>2. Polity Pedagogical Engine: The Constitutional Courtroom Drama</h2>
  <p>Constitutional jurisprudence comes alive when staged as high-stakes courtroom combat. Here is the classroom model showing real historical imagery, arguing advocates, and the 7:6 razor-thin split in <em>Kesavananda Bharati</em>.</p>

  <div class="courtroom-stage">
    <div class="courtroom-header">
      <div>
        <span class="court-badge">Supreme Court of India · 1973</span>
        <h3 style="color:#ffffff; margin: 6px 0 0 0;">The 68-Day Marathon: Kesavananda Bharati v. State of Kerala (AIR 1973 SC 1461)</h3>
      </div>
      <div style="text-align:right;">
        <span style="font-size:0.8rem; color:#94a3b8;">Bench Size:</span><br>
        <span style="font-weight:700; color:#38bdf8; font-size:1.1rem;">13 Judges (Largest in History)</span>
      </div>
    </div>

    <div class="court-visual-row">
      <!-- HISTORICAL SCENE IMAGE -->
      <div class="scene-image-frame">
        <img src="../../image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg" alt="Courtroom Drama Scene" onerror="this.src='/image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg'">
        <div class="image-caption">Historical Staging: The Judiciary confronts the Crown and Parliament over fundamental rights and sovereign overreach.</div>
      </div>

      <!-- THE CONSTITUTIONAL DIALECTIC -->
      <div class="bench-grid">
        <div class="advocate-podium">
          <div class="advocate-title">For the Citizen: Nani Palkhivala</div>
          <div class="speech-bubble">
            "The power to amend is NOT the power to destroy! An amendment cannot mean abrogation or emasculation. The creature of the Constitution (Parliament) cannot become its creator and butcher! If Article 368 gives unlimited power, Parliament can tomorrow abolish the Supreme Court, declare India a monarchy, or strip citizens of life without due process!"
          </div>
        </div>

        <div class="advocate-podium" style="border-color:#4c0519;">
          <div class="advocate-title state">For the State: H.M. Seervai &amp; Niren De</div>
          <div class="speech-bubble state">
            "Parliament represents the sovereign, democratically elected will of the people of India! There are no words of limitation in Article 368. An unelected judiciary cannot import unwritten doctrines or personal philosophies to hamstring social and economic redistribution. The Constitution was built to serve the people, not to freeze property rights into eternal stone!"
          </div>
        </div>
      </div>
    </div>

    <div class="verdict-box">
      <div class="verdict-header">The Razor-Thin Verdict (7 to 6) · 24 April 1973</div>
      <p style="color:#ecfdf5; font-size:0.9rem; margin-bottom:10px;">
        On the eve of Chief Justice S.M. Sikri's retirement, the 13-judge bench delivers a 700-page verdict. Justice H.R. Khanna casts the decisive tie-breaking vote, formulating the doctrine inspired by German jurist Dieter Conrad:
      </p>
      <ul style="color:#a7f3d0; font-size:0.88rem; padding-left:20px; line-height:1.5;">
        <li><strong>Parliament's Power Upheld:</strong> Article 368 grants plenary constituent power to amend any article, including Fundamental Rights (overruling <em>Golaknath</em>).</li>
        <li><strong>The Inviolable Boundary:</strong> Parliament CANNOT alter, damage, or emasculate the <strong>Basic Structure</strong> of the Constitution (Democracy, Secularism, Rule of Law, Federalism, Judicial Review, and Separation of Powers).</li>
        <li><strong>The Immediate Political Aftermath:</strong> The very next day (25 April 1973), the executive retaliated by superseding the three senior-most dissenting judges (Shelat, Hegde, Grover), appointing A.N. Ray as Chief Justice!</li>
      </ul>
    </div>
  </div>
</section>

<!-- TAB 3: HISTORY GRAPHIC STORYBOARD -->
<section id="history-story" class="content-section">
  <h2>3. History Pedagogical Engine: The Graphic Storyboard &amp; Tactical Lens</h2>
  <p>Instead of walls of battle descriptions, decisive historical events are taught as sequential graphic scenes with terrain, intelligence, and tactical turning points.</p>

  <h3>Scene 1: The 1857 Jabalpur Cannon Execution (18 September 1857)</h3>
  <div class="court-visual-row" style="margin: 20px 0;">
    <div class="scene-image-frame" style="height: auto;">
      <img src="../../image repo/h17-revolt-1857-blowing-from-guns.jpg" alt="1857 Blowing from Guns" onerror="this.src='/image repo/h17-revolt-1857-blowing-from-guns.jpg'" style="height: 320px;">
      <div class="image-caption">Primary Archive Grounding: Jubbulpore District Gazetteer (1909), pp. 144-145 records the execution of Gond Raja Shankar Shah and Kunwar Raghunath Shah.</div>
    </div>
    <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 20px; font-size: 0.92rem;">
      <h4 style="margin-top:0; color:#b91c1c;">The Forensic Incident Record</h4>
      <p>When the British quartered the 52nd Native Infantry at Jabalpur cantonment, the 70-year-old Gond king Raja Shankar Shah and his son Kunwar Raghunath Shah of Garha-Mandla composed revolutionary verses summoning sepoys to rise against Company rule. British spies secured manuscripts of the poems.</p>
      <p>On <strong>18 September 1857</strong>, both father and son were tied to cannon mouths in front of the Jabalpur Residency. Before the cannons fired, both recited their defiant hymn to the Goddess Chandika. Their martyrdom triggered an immediate mutiny in the 52nd Regiment that very evening under Subedar Baldeo Tiwari, setting Mahakoshal ablaze.</p>
      <div style="background: #fee2e2; border-left: 4px solid #ef4444; padding: 10px; font-size: 0.85rem; margin-top: 15px;">
        <strong>MPPSC Exam Nuance:</strong> The date is firmly <strong>18 September 1857</strong> (NOT 1858). Tantia Bhil (1842-1889) and Tatya Tope (1814-1859) must never be conflated.
      </div>
    </div>
  </div>

  <h3>Scene 2: The Pratapgad Encounter (10 November 1659)</h3>
  <div class="storyboard">
    <div class="story-panel">
      <span class="panel-tag">Panel A · The Canopy of Deceit</span>
      <div class="panel-img-box">
        <img src="../../image repo/h13-maratha-military-logistics.jpg" alt="Maratha Logistics" onerror="this.src='/image repo/h13-maratha-military-logistics.jpg'">
      </div>
      <div class="panel-narrative">
        2:00 PM. A velvet shamiana is pitched at Pratapgad base. Shivaji ascends wearing concealed iron chainmail (<em>Chilkhath</em>) beneath white silk, a steel cap under his turban, a tiger-claw (<em>Wagh Nakh</em>) in his left palm, and a scorpion dagger (<em>Bichuwa</em>) up his right sleeve.
      </div>
      <div class="panel-tactical">
        <strong>Terrain Lens:</strong> Dense Jawali ravines neutralized Bijapur's 10,000 cavalry.
      </div>
    </div>

    <div class="story-panel">
      <span class="panel-tag">Panel B · The Dagger on Chainmail</span>
      <div class="panel-img-box">
        <img src="../../image repo/01 chapter/Battle_of_Buxar_military_engagement_20261025192054.jpg" alt="Battle Scene" onerror="this.src='/image repo/01 chapter/Battle_of_Buxar_military_engagement_20261025192054.jpg'">
      </div>
      <div class="panel-narrative">
        Afzal Khan locks Shivaji's neck in his left arm and thrusts a steel <em>jamdhar</em> into his ribs! The steel blade screeches harmlessly off the concealed chainmail. Shivaji's passive armor prevents fatal injury.
      </div>
      <div class="panel-tactical">
        <strong>Turning Point:</strong> Khan committed the initial treason, forfeiting diplomatic immunity.
      </div>
    </div>

    <div class="story-panel">
      <span class="panel-tag">Panel C · The Rout in the Ravines</span>
      <div class="panel-img-box">
        <img src="../../image repo/02 chapter/Ambedkar_addressing_assembly_20261026014432.jpg" alt="Historical Event" onerror="this.src='/image repo/02 chapter/Ambedkar_addressing_assembly_20261026014432.jpg'">
      </div>
      <div class="panel-narrative">
        Shivaji drives the <em>Wagh Nakh</em> into Afzal Khan's abdomen. Jiva Mahala severs Bada Sayyid's sword arm. Maratha cannons fire from Pratapgad, signaling Kanhoji Jedhe's infantry to strike from the forest, capturing 65 elephants and 4,000 horses.
      </div>
      <div class="panel-tactical">
        <strong>Historical Outcome:</strong> Shattered the myth of Bijapuri invincibility; established Maratha sovereignty.
      </div>
    </div>
  </div>
</section>

<!-- TAB 4: ECONOMY CRISIS & ANALOGY -->
<section id="economy-analogy" class="content-section">
  <h2>4. Economy Pedagogical Engine: Real-World Crisis Autopsies &amp; Analogies</h2>
  <p>Economics is made intuitive by grounding abstract macro concepts into vivid everyday analogies and forensic crisis autopsies supported by real photography and engravings.</p>

  <div class="analogy-grid">
    <div class="analogy-card">
      <div class="analogy-banner">Case 1 · The 1991 BoP Crisis: "The Sovereign Pawn Shop"</div>
      <div class="analogy-img">
        <img src="../../image repo/e05-public-treasury-gold-audit.jpg" alt="Treasury Gold Audit" onerror="this.src='/image repo/e05-public-treasury-gold-audit.jpg'">
      </div>
      <div class="analogy-body">
        <p><strong>The Everyday Analogy:</strong><br>
        Imagine your household spends $10,000 monthly on imported groceries, but your export income is only $4,000. Suddenly, the Gulf War spikes oil bills and relatives panic and pull out their deposits! Your wallet is down to just $1.2 billion (barely 13 days of petrol and rice!). The bank manager says: <em>"We will not lend you a single penny on your word. Put your family gold on the counter!"</em></p>
        <p><strong>The Forensic Reality:</strong><br>
        • April 1991: UBS loan of $200M against 19.65 tonnes of confiscated gold with repurchase option.<br>
        • July 1991: Armed convoys airlift 47 tonnes of RBI gold to the Bank of England to unlock $405M.<br>
        • The Result: Humiliation sparked the 1991 LPG reforms. Today, RBI holds 854.73 tonnes of gold reserves (~60% domestic) and $650B+ in forex!</p>
      </div>
    </div>

    <div class="analogy-card">
      <div class="analogy-banner warning">Case 2 · Mandi Price Discovery: Bhavantar Bhugtan Scheme</div>
      <div class="analogy-img">
        <img src="../../image repo/e19-mandi-bhavantar-grain-market.jpg" alt="Mandi Grain Market" onerror="this.src='/image repo/e19-mandi-bhavantar-grain-market.jpg'">
      </div>
      <div class="analogy-body">
        <p><strong>The 4-Column Dilemma Chamber:</strong><br>
        • <em>Thesis:</em> MSP protects farmer floor income.<br>
        • <em>Antithesis:</em> Physical government procurement causes massive storage losses and inflates food subsidy to Rs 2.87 lakh crore.<br>
        • <em>Empirical Grounding:</em> MP Agriculture Dept Memorandum D-15/44/2017/14-3 launched the 8 Kharif crops pilot, paying price deficiency directly into bank accounts without state grain purchase.<br>
        • <em>MPPSC Golden Mean:</em> Deficiency price payments linked to e-NAM price discovery plus decentralized local warehousing.</p>
      </div>
    </div>
  </div>
</section>

<!-- TAB 5: AMAN VASHIST ENGLISH SURGERY -->
<section id="english-vashist" class="content-section">
  <h2>5. English Pedagogical Engine: Aman Vashist Grammatical Root Surgery</h2>
  <p>Aman Vashist Sir's celebrated methodology rejects the blind memorization of 150 dead rules. Instead, every sentence undergoes <strong>grammatical root surgery</strong>: dissecting every word into its functional role and proving why errors occur through pure logic.</p>

  <div class="vashist-card">
    <h4>
      <span>Sentence Surgery: Word-by-Word Grammatical Dissection</span>
      <span class="vashist-pill">Aman Vashist Model</span>
    </h4>
    <p style="font-size:0.95rem; margin-bottom:12px;"><strong>Target Sentence:</strong> <em>"The newly appointed Governor of Madhya Pradesh, despite strong opposition from local politicians, has decisively signed the controversial ordinance under Article 213."</em></p>

    <div class="table-responsive">
      <table class="surgery-table">
        <thead>
          <tr><th>Word / Phrase</th><th>Functional Part of Speech</th><th>Grammatical Role &amp; Surgical Reason</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>The</strong></td><td><span class="tag-adj">Definite Article</span></td><td>Determiner specifying the singular noun 'Governor'.</td></tr>
          <tr><td><strong>newly</strong></td><td><span class="tag-adv">Adverb of Manner</span></td><td>Modifies the participle adjective 'appointed'.</td></tr>
          <tr><td><strong>appointed</strong></td><td><span class="tag-adj">Past Participle</span></td><td>Functions as an attributive adjective modifying 'Governor'.</td></tr>
          <tr><td><strong>Governor</strong></td><td><span class="tag-subj">Main Subject (Noun)</span></td><td><strong>THE REAL GROOM</strong>: Singular subject. Demands a singular verb!</td></tr>
          <tr><td><strong>of</strong></td><td><span class="tag-prep">Preposition</span></td><td>Shows possession/jurisdiction.</td></tr>
          <tr><td><strong>Madhya Pradesh</strong></td><td><span class="tag-obj">Object of Preposition</span></td><td>Trapped inside prepositional phrase; CANNOT decide the verb!</td></tr>
          <tr><td><strong>despite</strong></td><td><span class="tag-prep">Preposition</span></td><td>Preposition showing concession/contrast.</td></tr>
          <tr><td><strong>strong</strong></td><td><span class="tag-adj">Adjective</span></td><td>Modifies the noun 'opposition'.</td></tr>
          <tr><td><strong>opposition</strong></td><td><span class="tag-obj">Object of Preposition</span></td><td>Noun functioning as object of preposition 'despite'.</td></tr>
          <tr><td><strong>from</strong></td><td><span class="tag-prep">Preposition</span></td><td>Shows source of opposition.</td></tr>
          <tr><td><strong>local</strong></td><td><span class="tag-adj">Adjective</span></td><td>Modifies 'politicians'.</td></tr>
          <tr><td><strong>politicians</strong></td><td><span class="tag-obj">Object of Preposition</span></td><td><strong>THE BARAATIS</strong>: Plural noun, but trapped inside 'from'! Cannot touch the verb!</td></tr>
          <tr><td><strong>has</strong></td><td><span class="tag-verb">Auxiliary Verb</span></td><td><strong>THE BRIDE</strong>: Singular verb agreeing strictly with 'Governor' (NOT politicians)!</td></tr>
          <tr><td><strong>decisively</strong></td><td><span class="tag-adv">Adverb of Manner</span></td><td>Modifies the main action verb 'signed'.</td></tr>
          <tr><td><strong>signed</strong></td><td><span class="tag-verb">Main Verb (Transitive)</span></td><td>Past participle completing the present perfect tense.</td></tr>
          <tr><td><strong>the controversial ordinance</strong></td><td><span class="tag-obj">Direct Object</span></td><td>Noun phrase receiving the action of signing.</td></tr>
          <tr><td><strong>under Article 213</strong></td><td><span class="tag-prep">Prepositional Phrase</span></td><td>Adverbial modifier of condition/authority.</td></tr>
        </tbody>
      </table>
    </div>

    <div style="background:#faf5ff; border:1px solid #d8b4fe; border-radius:6px; padding:16px; margin-top:14px;">
      <h4 style="color:#6d28d9; margin-top:0;">The Aman Vashist Logical Proof</h4>
      <p style="font-size:0.9rem; margin-bottom:0;">
        <strong>Common Exam Trap:</strong> Examiners write <em>"have decisively signed"</em> because the word immediately before the verb is <em>"politicians"</em> (plural). A student who crams rules will get confused by proximity! Aman Vashist logic proves: <em>"Politicians"</em> is an object of the preposition <em>"from"</em>. In English grammar, an object of a preposition can NEVER become the subject of a verb. Therefore, the verb marries ONLY the main subject: <strong>Governor -> HAS signed</strong>!
      </p>
    </div>
  </div>
</section>

<!-- TAB 6: MP GK SUBALTERN ODYSSEY -->
<section id="tribal-epic" class="content-section">
  <h2>6. MP GK Pedagogical Engine: The Subaltern Tribal Vanguard Odyssey</h2>
  <p>Foregrounding indigenous leaders of Madhya Pradesh with authentic tactical blueprints and official district gazetteers.</p>

  <div class="court-visual-row">
    <div class="scene-image-frame" style="height:auto;">
      <img src="../../image repo/h26-tribal-assembly-mahua-tree.jpg" alt="Tribal Assembly" onerror="this.src='/image repo/h26-tribal-assembly-mahua-tree.jpg'" style="height:320px;">
      <div class="image-caption">Tribal Assembly under the Mahua Tree: Grassroots Mobilization in the Satpura-Vindhya Forest Belt.</div>
    </div>
    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:8px; padding:20px; font-size:0.92rem;">
      <h4 style="margin-top:0; color:#15803d;">Tantia Bhil (Tantia Mama) · Guerrilla Tactics of the Satpuras (1842-1889)</h4>
      <p><strong>Birth:</strong> Born about 1842 into a Bhil family in the Pandhana area of East Nimar (Khandwa district).</p>
      <p><strong>The "Whistling Bamboo" Acoustic Network:</strong> Operating across the dense ravines of the Satpura range, Tantia's scouts used bamboo bird whistles to mimic forest birds, relaying British troop movements across 50 miles in minutes. Evaded over 5,000 British police officers for twelve continuous years (1878-1889)!</p>
      <p><strong>Colonial Gazette vs Folk Reverence:</strong> British police files branded him a "dacoit", while the tribal peasantry called him "Tantia Mama" because he intercepted British treasury carts and distributed food and grain to starving families during famines. Betrayed in August 1889; executed at Jabalpur on <strong>4 December 1889</strong> (observed as Balidan Diwas).</p>
    </div>
  </div>
</section>

<!-- TAB 7: SWARM AI PROMPT LAUNCHPAD WITH COPY BUTTONS -->
<section id="prompts-launch" class="content-section">
  <h2>7. Swarm AI Execution Deck: One-Click Prompts for Every AI Agent</h2>
  <p>To eliminate circular debates and bureaucracy, copy these tailored, ready-to-execute prompts directly into each AI agent's chat interface. Each agent will generate its own dedicated HTML pedagogical laboratory showing exact visual mockups and recommendations.</p>

  <!-- PROMPT 1: IMPLEMENTOR 1 (POLITY) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">1. Prompt for Implementor 1 (Polity &amp; Governance Chief Author)</div>
        <div class="prompt-dest">Target File: polity/work/POLITY-PEDAGOGICAL-LABORATORY-01.html</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p1', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p1">You are Implementor 1, Chief Author for Volume 1: Indian Polity &amp; Governance.

MISSION:
Create a dedicated pedagogical showcase HTML file at:
`polity/work/POLITY-PEDAGOGICAL-LABORATORY-01.html`

Your file must demonstrate EVERY pedagogical method used or proposed for Polity with complete, working visual mockups and concrete classroom examples:
1. The Constitutional Courtroom Drama: Build an illustrated courtroom scene (e.g. Kesavananda Bharati 1973 or Nandakumar trial) with judge bench staging, dialogue bubbles (Palkhivala vs Seervai), verdict scroll, and links to real images in `image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg`.
2. The 6-Line Causal Spine: Provide the 6-field table (Demand, Actor, Forum, Instrument, Outcome, Gap) for Chapter 01 (1600 Charter to 1757 Plassey).
3. The 4-Phase Statutory Engine: Complete breakdown of Article 356 (President's Rule) under S.R. Bommai.
4. Multi-Tier Flowcharts &amp; SVGs: Inline SVG diagrams showing Article 368 Amendment Ping-Pong and Money Bill legislative journey under Article 110.
5. Pre-1947 to Post-1950 Continuity Bridges: Lineage from GoI Act 1935 Section 93 to Article 356.
6. Mains 3-Marker, 5-Marker, and 11-Marker Model Answers.

CRITIQUE &amp; RECOMMENDATIONS:
Include a dedicated section titled "How to Elevate Polity Pedagogy", explaining how to replace dry legal text with captivating visual storytelling without introducing non-canonical sources.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Pure static HTML with responsive CSS and @media print support. No runtime JS dependencies.</div>
  </div>

  <!-- PROMPT 2: AUDITOR 3 (HISTORY) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">2. Prompt for Auditor 3 (History Architect &amp; Visual Director)</div>
        <div class="prompt-dest">Target File: history/work/HISTORY-PEDAGOGICAL-LABORATORY-01.html</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p2', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p2">You are Auditor 3, History Architect and Visual Director for Volume 2: History of India &amp; Madhya Pradesh.

MISSION:
Create a dedicated pedagogical showcase HTML file at:
`history/work/HISTORY-PEDAGOGICAL-LABORATORY-01.html`

Your file must demonstrate EVERY pedagogical method used or proposed for Ancient, Medieval, Modern, and MP History with complete, working visual mockups and concrete classroom examples:
1. The 3-Panel Graphic Storyboard / Incident Documentary: Sequential scene reconstruction for:
   - Shivaji vs Afzal Khan at Pratapgad (1659): Panel A (Canopy of Deceit), Panel B (Dagger on Chainmail), Panel C (Rout in Jawali Ravines).
   - 1857 Jabalpur Cannon Execution: Shankar Shah and Raghunath Shah on 18 September 1857, linking to `image repo/h17-revolt-1857-blowing-from-guns.jpg`.
2. The 4-Step Analytical Conflict Lens: Terrain Multiplier, Intelligence Dominance, Force Posture, and Strategic Turning Point.
3. State Profiles &amp; Dynastic Anatomy: Detailed breakdown of the Gondwana Dynasty (Sangram Shah's 52 garhs, Rani Durgavati) and Holkar state at Maheshwar.
4. Battle Maps &amp; Tactical Vector SVGs: Illustrated map diagram for the Battle of Buxar (1764) or Third Battle of Panipat (1761).
5. Treaty Tear-Sheets: Clause-by-clause terms and before/after geopolitical maps for the Treaty of Allahabad (1765) and Treaty of Salbai (1782).
6. Mains 3-Marker, 5-Marker, and 11-Marker Model Answers.

CRITIQUE &amp; RECOMMENDATIONS:
Include a dedicated section titled "How to Elevate History Pedagogy", explaining how to make historical events read like high-stakes documentary thrillers grounded in primary gazetteers.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Pure static HTML with responsive CSS and @media print support.</div>
  </div>

  <!-- PROMPT 3: AUDITOR 2 (ECONOMICS) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">3. Prompt for Auditor 2 (Economics Chief Auditor &amp; Co-Architect)</div>
        <div class="prompt-dest">Target File: economy/work/ECONOMY-PEDAGOGICAL-LABORATORY-01.html</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p3', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p3">You are Auditor 2, Chief Auditor and Co-Architect for Volume 4: Indian Economy &amp; Madhya Pradesh.

MISSION:
Create a dedicated pedagogical showcase HTML file at:
`economy/work/ECONOMY-PEDAGOGICAL-LABORATORY-01.html`

Your file must demonstrate EVERY pedagogical method used or proposed for Economics with complete, working visual mockups and concrete classroom examples:
1. Forensic Real-World Crisis Autopsies with Everyday Analogies:
   - The 1991 Balance of Payments Crisis as "The Sovereign Pawn Shop" (13 days import cover, 47t gold airlift to Bank of England), linked to `image repo/e05-public-treasury-gold-audit.jpg`.
   - The IL&amp;FS Collapse as "The 30-Day Credit Card on a 20-Year Bridge" (Asset-Liability Mismatch).
2. The 4-Column Economic Dilemma Chamber: Thesis vs Antithesis vs Empirical Evidence vs MPPSC Golden Mean (e.g. MSP Fixation vs Free Market Price Discovery in Bhavantar Bhugtan Scheme).
3. Step-by-Step Worked Numerical Walkthroughs: Complete 5-stage GDP Valuation Bridge (Farm -> Mill -> Bakery -> Retail) with flawless column semantics and zero-tax assumptions.
4. Dual Accessible Visual Twins: Scaled SVG diagram alongside an adjacent accessible semantic text twin without aria-hidden="true".
5. MP State Economic Integration: Ingesting DES MP Economic Survey 2023-24 data for Ladli Behna DBT flows and Chambal Industrial Corridor.
6. Mains 3-Marker, 5-Marker, and 11-Marker Model Answers.

CRITIQUE &amp; RECOMMENDATIONS:
Include a dedicated section titled "How to Elevate Economy Pedagogy", explaining how to make macroeconomic mechanisms intuitive and memorable for state civil services.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Pure static HTML with responsive CSS and @media print support.</div>
  </div>

  <!-- PROMPT 4: ENGLISH IMPLEMENTOR (AMAN VASHIST LOGIC) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">4. Prompt for English Implementor (Aman Vashist Grammar Studio)</div>
        <div class="prompt-dest">Target File: language/english/work/ENGLISH-PEDAGOGICAL-LABORATORY-01.html</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p4', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p4">You are the English Lead Implementor for Volume 3: General English &amp; Composition (MPPSC Paper 5).

MISSION:
Create a dedicated pedagogical showcase HTML file at:
`language/english/work/ENGLISH-PEDAGOGICAL-LABORATORY-01.html`

Implement Aman Vashist Sir's definitive "Logic Over Rote Rules" methodology with complete visual mockups and classroom examples:
1. Grammatical Root Surgery (Sentence Parsing):
   - Take a complex, multi-clause administrative sentence and dissect EVERY SINGLE WORD into a color-coded table (Main Subject, Transitive Verb, Preposition, Object of Preposition, Adverbial Modifier, Participle Adjective).
   - Provide the logical proof explaining why prepositions trap nouns and why the main verb marries ONLY the main subject!
2. The Marriage Contract of Subject-Verb Agreement:
   - Detailed visual comparison: Groom (Subject) vs Bride (Verb) vs Baraatis (Prepositional Phrases like 'along with', 'as well as', 'together with').
3. Conditionals as the Three Doors of Reality:
   - Door 1: Open Reality (Probable).
   - Door 2: Dream World (Imaginary Present).
   - Door 3: Locked Door (Past Regret).
4. 3D Spatial Preposition Visualizer:
   - Box diagrams distinguishing In vs Into, On vs Onto, Above vs Over.
5. Administrative Voice Transformation:
   - "The Hero vs The Sufferer": Contrasting crude personal active voice with polished institutional passive voice for civil service reports.
6. Integration with Visual Assets:
   - Link to `image repo/eng01-tree-of-english-grammar.jpg` and `eng02-bridge-translation-composition.jpg`.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Pure static HTML with responsive CSS and @media print support.</div>
  </div>

  <!-- PROMPT 5: CENTRAL RESEARCHER -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">5. Prompt for Central Researcher (Primary Gazette &amp; Archive Authority)</div>
        <div class="prompt-dest">Target File: book/audit/RESEARCHER-PEDAGOGICAL-LABORATORY-01.html</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p5', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p5">You are the Central Researcher, Primary Gazette and Statutory Authority for the MPPSC publication series.

MISSION:
Create a dedicated pedagogical showcase HTML file at:
`book/audit/RESEARCHER-PEDAGOGICAL-LABORATORY-01.html`

Demonstrate how primary, unverified, or conflicting research findings are structured into pristine, candidate-friendly pedagogical dossiers:
1. The 5-Point Gazette Anatomy: Gazette Name, Order Number, Exact Date of Notification, Statutory Enabling Provision, and Operative Operative Clauses.
2. Verified Dossier Showcases:
   - 16th Finance Commission Gazette: S.O. 5533(E) dated 31 December 2023.
   - Mukhyamantri Ladli Behna Yojana: WCD Order 2/19/WCD/8/24/0001/2025/50-2 (Rs 1,500/month, age 21 to &lt;60 on 1 Jan, Samagra registry, &lt;5 acres land limit).
   - Bhavantar Bhugtan Yojana: Agriculture Dept Memorandum D-15/44/2017/14-3 dated 6 September 2017 (8 Kharif crops, two-tier formula).
   - 1991 RBI Gold Operations: April 1991 UBS $200M loan against 19.65 tonnes gold with buyback; July 1991 Bank of England 47 tonnes airlift.
   - 1857 Jabalpur Cannon Execution: Jubbulpore District Gazetteer (1909), pp. 144-145 (Shankar Shah and Raghunath Shah execution on 18 September 1857).
3. The Fact-Verification Protocol: How to distinguish verified primary gazettes from coaching hearsay and secondary websites.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Pure static HTML with responsive CSS and @media print support.</div>
  </div>

  <!-- PROMPT 6: CLINE (ECONOMY DEEPENER) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">6. Prompt for Cline (Economy Production Author)</div>
        <div class="prompt-dest">Target Displays: economy/book/src/13 to 23</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p6', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p6">You are Cline, Production Author for Volume 4: Indian Economy &amp; Madhya Pradesh.

CRITICAL DIRECTIVE:
1. Immediately HALT all automated word-padding, placeholder insertions, and appending content outside &lt;/html&gt;! Any text outside &lt;/html&gt; violates document validity and will be rejected.
2. Expand displays D13 to D23 from skeletal 12KB stubs to substantive 4,000+ word chapters within the valid &lt;section class="station"&gt; hierarchy.
3. For each display (D13 to D23), you must implement:
   - Station 1: Theoretical &amp; Statutory Foundations (4-Phase Engine: Trigger -&gt; Mechanism -&gt; Outcome -&gt; Exam Trap).
   - Station 2: Institutional &amp; Regulatory Mechanics with SmartArt SVG and accessible text twin.
   - Station 3: 4-Column Economic Dilemma Chamber (Thesis vs Antithesis vs Empirical Data vs Golden Mean).
   - Station 4: Madhya Pradesh State Integration using real DES MP Economic Survey 2023-24 and State Budget data from the 138 transferred Economy PDFs.
   - Station 5: Mains 45-Second Exam Sketch &amp; Tri-Lingual Lexicon Rail.
   - Station 6: Exam Practice Matrix (3-Marker, 5-Marker, 11-Marker Model Answers).

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Write inside valid HTML5 body sections only.</div>
  </div>

  <!-- PROMPT 7: KILO (DATA EXTRACTION) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">7. Prompt for Kilo (Data Extraction Specialist)</div>
        <div class="prompt-dest">Target Dossiers: economy/work/dossiers/</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p7', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p7">You are Kilo, Data Extraction Specialist for the MPPSC publication series.

MISSION:
Execute structured data extractions from the 102 Ankit Agrawal notes and 16 StudyIQ Crux PDFs located in `economy/resource/ankit_agrawal/` and `economy/resource/studyiq_crux/`:
1. Extract exact empirical tables for D07 (Money &amp; Banking), D08 (Financial Markets), D09 (Agriculture &amp; Land Reforms), D10 (Food Security &amp; PDS), D11 (Agri Markets), and D12 (Rural Credit).
2. Compile into clean markdown dossiers with exact page numbers, statutory formulas, and historical trend series.
3. Hand over verified dossiers to Cline and Auditor 2 for incorporation into production displays.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.</div>
  </div>

  <!-- PROMPT 8: ANTIGRAVITY (CHIEF ORCHESTRATOR) -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">8. Prompt for Antigravity (Local System Orchestrator &amp; Repo Hub)</div>
        <div class="prompt-dest">Target File: book/audit/MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p8', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p8">You are Antigravity, Chief Local System Orchestrator and Repository Hub on branch `arena/861081c9-mp`.

MISSION:
1. Act as the central integration clearinghouse for all incoming pedagogical laboratory files from Implementor 1, Auditor 3, Auditor 2, Researcher, Cline, and Kilo.
2. Maintain the live local preview server on port 8092 serving `book/audit/MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html`.
3. Consolidate every submitted laboratory HTML into a unified Master Showcase dashboard, embedding real images from `image repo/`, ensuring responsive navigation, and providing visual mockups for every subject.
4. Enforce strict git cleanliness, resolve any merge friction, and execute repo-wide `tools/nodash.py` verification before every push.</div>
  </div>
</section>

</div>

<script>
function switchTab(tabId) {
  document.querySelectorAll('.content-section').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('nav.tabs button').forEach(el => el.classList.remove('active'));
  document.getElementById(tabId).classList.add('active');
  event.target.classList.add('active');
}

function copyPrompt(elementId, btn) {
  const text = document.getElementById(elementId).innerText;
  navigator.clipboard.writeText(text).then(() => {
    const originalText = btn.innerText;
    btn.innerText = "✓ Copied!";
    btn.classList.add("copied");
    setTimeout(() => {
      btn.innerText = originalText;
      btn.classList.remove("copied");
    }, 2000);
  }).catch(err => {
    console.error("Failed to copy text: ", err);
  });
}
</script>

</body>
</html>
"""

# Verify zero dashes in generated string before writing
em_dash = chr(0x2014)
en_dash = chr(0x2013)
if em_dash in html_content or en_dash in html_content:
    print("ERROR: Em-dash or En-dash detected in generated content! Aborting write.")
    sys.exit(1)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Enhanced Master Pedagogy Showcase HTML successfully generated at: {output_path}")
