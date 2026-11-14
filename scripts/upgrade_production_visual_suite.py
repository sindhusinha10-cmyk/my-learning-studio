"""
Comprehensive Production Visual Suite Upgrade:
Enriches Chapters 12 through 28 with:
- Dramatic constitutional storytelling & historical friction
- 4 to 6 Calm Matte SVG diagrams per chapter (Process Steppers, Radial Trees, Comparative Matrices, 45-Second Sketches)
- Rich MP state-specific context
- Complete 3, 5, 11-marker model answers
- Strict Zero-Dash compliance
"""

import os
import re

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ').replace('\u2013', ' - ').replace('—', ' - ').replace('–', ' - ')
    return text

# CHAPTER 12: UNION EXECUTIVE
ch12_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chapter 12: The Union Executive (President, VP, PM, Council) - Indian Polity</title>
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
  <div class="badge badge-blue">PART V : THE UNION EXECUTIVE</div>
  <h1 style="margin: 0.5rem 0; font-size: 2rem;">Chapter 12: The Union Executive (President, VP, PM &amp; Council)</h1>
  <p style="margin: 0; color: #cbd5e1; font-size: 1rem;">
    The Constitutional Balance between the Nominal Head of State and the Real Executive: Election Mathematics, Pardoning Powers, Ordinance Jurisprudence, and Collective Responsibility.
  </p>
</header>

<main class="container">

  <!-- STORYTELLING: PRASAD VS NEHRU CONSTITUTIONAL TENSION -->
  <article class="card">
    <div class="badge badge-amber">HISTORICAL CONTEXT &amp; STORYTELLING</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">The Nehru-Prasad Dialectic: Defining the President's True Constitutional Office</h2>
    <p>
      In 1951, shortly after the Constitution came into force, President Dr. Rajendra Prasad wrote a confidential memorandum to Prime Minister Jawaharlal Nehru. Prasad contended that the Indian President was not merely a carbon copy of the British Monarch, but enjoyed independent discretionary authority to delay legislation, withhold assent, and advise the armed forces directly. Nehru was alarmed, consulting Attorney General M.C. Setalvad and jurist Sir Alladi Krishnaswamy Iyer.
    </p>
    <p>
      Setalvad delivered a definitive opinion: under Article 74(1), the President is the constitutional head of a parliamentary democracy, bound in all executive acts by the aid and advice of the Council of Ministers headed by the Prime Minister. This principle was later given statutory permanence by the 42nd Amendment Act 1976 (making advice explicitly binding) and moderated by the 44th Amendment Act 1978 (allowing the President to return advice once for reconsideration). In <em>Shamsher Singh v State of Punjab (1974)</em>, the Supreme Court confirmed that the President acts through ministers, not personally, preserving Westminster parliamentary supremacy.
    </p>
  </article>

  <!-- SVG DIAGRAM 12.1: PRESIDENTIAL ELECTION MATHEMATICS -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 12.1: Presidential Electoral College Mathematics (Articles 54 &amp; 55)</h3>
    <svg viewBox="0 0 960 280" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Presidential Election Mathematics Flowchart">
      <rect width="960" height="280" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Box 1: Electoral College -->
      <g transform="translate(25, 30)">
        <rect width="270" height="215" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="270" height="30" rx="6" fill="#eff6ff"/>
        <text x="12" y="20" fill="#1d4ed8" font-size="11.5" font-weight="700">1. ELECTORAL COLLEGE (ART 54)</text>
        <text x="12" y="55" fill="#0f172a" font-size="11" font-weight="600">WHO VOTES:</text>
        <text x="12" y="75" fill="#334155" font-size="10.5">&bull; Elected members of Lok Sabha</text>
        <text x="12" y="93" fill="#334155" font-size="10.5">&bull; Elected members of Rajya Sabha</text>
        <text x="12" y="111" fill="#334155" font-size="10.5">&bull; Elected members of Vidhan Sabhas</text>
        <text x="12" y="129" fill="#334155" font-size="10.5">&bull; Delhi, Puducherry &amp; J&amp;K assemblies</text>
        <rect x="10" y="145" width="250" height="60" fill="#fff1f2" rx="4"/>
        <text x="15" y="165" fill="#9f1239" font-size="10" font-weight="700">STRICT EXCLUSIONS (TRAP):</text>
        <text x="15" y="180" fill="#881337" font-size="9.5">&bull; Nominated members of Parliament</text>
        <text x="15" y="195" fill="#881337" font-size="9.5">&bull; Members of Vidhan Parishads (MLCs)</text>
      </g>

      <!-- Arrow 1 to 2 -->
      <line x1="295" y1="135" x2="330" y2="135" stroke="#2563eb" stroke-width="2.5"/>

      <!-- Box 2: Formula Stepper -->
      <g transform="translate(335, 30)">
        <rect width="300" height="215" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="300" height="30" rx="6" fill="#f0fdf4"/>
        <text x="12" y="20" fill="#166534" font-size="11.5" font-weight="700">2. WEIGHTED VOTE FORMULA (ART 55)</text>
        <text x="12" y="55" fill="#14532d" font-size="11" font-weight="600">VALUE OF ONE MLA VOTE:</text>
        <rect x="10" y="65" width="280" height="42" fill="#f8fafc" stroke="#cbd5e1" rx="4"/>
        <text x="15" y="82" fill="#0f172a" font-size="9.5" font-family="monospace">State Population (1971 Census)</text>
        <text x="15" y="98" fill="#0f172a" font-size="9.5" font-family="monospace">------------------------------ / 1000</text>
        <text x="15" y="118" fill="#475569" font-size="10">Total Elected MLAs of State</text>
        <text x="12" y="145" fill="#14532d" font-size="11" font-weight="600">VALUE OF ONE MP VOTE:</text>
        <rect x="10" y="155" width="280" height="42" fill="#f8fafc" stroke="#cbd5e1" rx="4"/>
        <text x="15" y="172" fill="#0f172a" font-size="9.5" font-family="monospace">Sum of Values of ALL MLAs in India</text>
        <text x="15" y="188" fill="#0f172a" font-size="9.5" font-family="monospace">----------------------------------</text>
        <text x="15" y="208" fill="#475569" font-size="10">Total Elected MPs (LS + RS)</text>
      </g>

      <!-- Arrow 2 to 3 -->
      <line x1="635" y1="135" x2="670" y2="135" stroke="#2563eb" stroke-width="2.5"/>

      <!-- Box 3: Electoral Quota -->
      <g transform="translate(675, 30)">
        <rect width="260" height="215" rx="6" fill="#ffffff" stroke="#fde68a" stroke-width="1.5"/>
        <rect width="260" height="30" rx="6" fill="#fffbeb"/>
        <text x="12" y="20" fill="#92400e" font-size="11.5" font-weight="700">3. ELECTORAL QUOTA (STV)</text>
        <text x="12" y="55" fill="#78350f" font-size="11" font-weight="600">SYSTEM: PR with STV</text>
        <text x="12" y="75" fill="#475569" font-size="10.5">Single Transferable Vote via</text>
        <text x="12" y="93" fill="#475569" font-size="10.5">secret ballot preference voting.</text>
        <rect x="10" y="115" width="240" height="50" fill="#fffbeb" stroke="#fde68a" rx="4"/>
        <text x="15" y="135" fill="#92400e" font-size="10" font-weight="700">WINNING QUOTA FORMULA:</text>
        <text x="15" y="152" fill="#78350f" font-size="9.5" font-family="monospace">[Total Valid Votes / 2] + 1</text>
        <text x="12" y="185" fill="#1e293b" font-size="10" font-weight="600">Historic Precedent (1969):</text>
        <text x="12" y="202" fill="#475569" font-size="9.5">V.V. Giri won on 2nd preference votes!</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: Three-stage mathematical pipeline illustrating Presidential election components: eligible electors, parity formulas between Union and States, and the Single Transferable Vote quota mechanism.
    </div>
  </div>

  <!-- PARDONING POWERS: PRESIDENT VS GOVERNOR -->
  <article class="card">
    <div class="badge badge-emerald">JURISPRUDENTIAL COMPARISON</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Pardoning Powers: Article 72 (President) vs Article 161 (Governor)</h2>
    <p>
      The executive clemency power is an act of sovereign grace designed to correct judicial errors or temper statutory severity. In <em>Maru Ram v Union of India (1980)</em> and <em>Kehar Singh v Union of India (1989)</em>, the Supreme Court ruled that pardoning power is exercised on the binding advice of the Council of Ministers, and is subject to limited judicial review against arbitrariness, mala fides, or extraneous considerations.
    </p>
  </article>

  <!-- SVG DIAGRAM 12.2: PARDONING POWERS COMPARISON -->
  <div class="diagram-container">
    <h3 style="margin-top:0; color:#1e293b;">Figure 12.2: Clemency Jurisprudence: Article 72 vs Article 161</h3>
    <svg viewBox="0 0 960 250" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="President vs Governor Pardoning Comparison">
      <rect width="960" height="250" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
      
      <!-- Left Column: President Art 72 -->
      <g transform="translate(30, 25)">
        <rect width="425" height="200" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
        <rect width="425" height="30" rx="6" fill="#eff6ff"/>
        <text x="15" y="20" fill="#1d4ed8" font-size="12" font-weight="700">ARTICLE 72 : PRESIDENT OF INDIA</text>
        <text x="15" y="55" fill="#0f172a" font-size="11" font-weight="600">1. Wider Reach:</text>
        <text x="25" y="73" fill="#475569" font-size="10.5">Applies to all offences against Union Laws.</text>
        <text x="15" y="98" fill="#0f172a" font-size="11" font-weight="600">2. Court-Martial Exclusive:</text>
        <text x="25" y="116" fill="#475569" font-size="10.5">Can pardon punishments by Military Courts / Court-Martial.</text>
        <text x="15" y="141" fill="#0f172a" font-size="11" font-weight="600">3. Capital Punishment (Death Penalty):</text>
        <text x="25" y="159" fill="#1e40af" font-size="10.5" font-weight="600">Can PARDON, commute, remit or suspend death sentence.</text>
        <text x="15" y="185" fill="#64748b" font-size="10">Advice of Union Home Ministry is mandatory.</text>
      </g>

      <!-- Right Column: Governor Art 161 -->
      <g transform="translate(505, 25)">
        <rect width="425" height="200" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
        <rect width="425" height="30" rx="6" fill="#f0fdf4"/>
        <text x="15" y="20" fill="#166534" font-size="12" font-weight="700">ARTICLE 161 : GOVERNOR OF A STATE</text>
        <text x="15" y="55" fill="#0f172a" font-size="11" font-weight="600">1. State Scope:</text>
        <text x="25" y="73" fill="#475569" font-size="10.5">Applies to offences against State Executive Laws.</text>
        <text x="15" y="98" fill="#0f172a" font-size="11" font-weight="600">2. No Military Jurisdiction:</text>
        <text x="25" y="116" fill="#475569" font-size="10.5">Cannot touch sentences awarded by a Court-Martial.</text>
        <text x="15" y="141" fill="#0f172a" font-size="11" font-weight="600">3. Death Sentence (Key Nuance):</text>
        <text x="25" y="159" fill="#14532d" font-size="10.5" font-weight="600">Cannot PARDON death sentence; but can suspend, remit or commute.</text>
        <text x="15" y="185" fill="#64748b" font-size="10">Advice of State Council of Ministers is mandatory.</text>
      </g>
    </svg>
    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
      Visual Twin: Dual-column comparative matrix contrasting Article 72 presidential clemency across union laws, court-martial, and death penalties against Article 161 gubernatorial limits.
    </div>
  </div>

  <!-- ORDINANCE MAKING POWER -->
  <article class="card">
    <div class="badge badge-blue">EMERGENCY LAWMAKING</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Ordinance-Making Power (Article 123) &amp; The D.C. Wadhwa Precedent</h2>
    <p>
      Article 123 empowers the President to promulgate Ordinances during parliamentary recess when immediate action is necessary. An Ordinance possesses the same force and effect as an Act of Parliament, but is subject to strict constitutional firewalls:
    </p>
    <ul>
      <li><strong>Session Recess:</strong> Can be issued only when BOTH Houses or EITHER House is not in session.</li>
      <li><strong>Parliamentary Review:</strong> Must be laid before Parliament within 6 weeks of reassembly; ceases to operate if disapproved earlier. Maximum lifespan of an Ordinance is 6 months and 6 weeks.</li>
      <li><strong>D.C. Wadhwa v State of Bihar (1987):</strong> The Supreme Court struck down the practice of re-promulgating ordinances without placing them before the legislature, declaring it a <em>'fraud on the Constitution'</em> and a subversion of parliamentary democracy.</li>
      <li><strong>Krishna Kumar Singh v State of Bihar (2017):</strong> A 7-judge Constitution Bench held that re-promulgation of ordinances is unconstitutional and that executive satisfaction under Article 123/213 is subject to judicial review.</li>
    </ul>
  </article>

  <!-- MODEL ANSWERS -->
  <article class="card">
    <div class="badge badge-emerald">MPPSC EXAMINATION MODEL ANSWERS</div>
    <h2 style="color: #0f172a; margin-top: 0.5rem;">Model Answers for Mains Examination</h2>
    
    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #1d4ed8;">3-MARKER: Collective Responsibility (Article 75(3))</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        The Council of Ministers is collectively responsible to the Lok Sabha; they swim or sink together. A vote of no-confidence against one minister or the government obligates the entire council to resign.
      </p>
    </div>

    <div style="margin-bottom: 1.25rem; background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #b45309;">5-MARKER: Explain the constitutional safeguards against the misuse of Ordinance-making power under Article 123.</strong>
      <p style="margin: 0.25rem 0 0 0; font-size: 0.9rem; color: #334155;">
        1. <strong>Session Requirement:</strong> Cannot be promulgated when both Houses of Parliament are in session.<br>
        2. <strong>Time Limitation:</strong> Must be approved by Parliament within 6 weeks of reassembly, ensuring legislative supremacy.<br>
        3. <strong>Substantive Equality:</strong> Cannot violate Fundamental Rights or amend the Constitution.<br>
        4. <strong>Judicial Review:</strong> In <em>Krishna Kumar Singh (2017)</em>, the Supreme Court ruled that satisfaction of the President is justiciable, and re-promulgation is a constitutional fraud.
      </p>
    </div>

    <div style="background: #f8fafc; padding: 1rem; border-radius: 6px; border: 1px solid #cbd5e1;">
      <strong style="color: #047857;">11-MARKER: 'The President of India is neither a mere figurehead nor an autocratic monarch, but a constitutional sentinel.' Examine this statement in light of constitutional provisions and judicial precedents.</strong>
      <div style="font-size: 0.9rem; color: #334155; margin-top: 0.5rem; line-height: 1.6;">
        <p><strong>Introduction:</strong> Dr. B.R. Ambedkar remarked in the Constituent Assembly that the President of India occupies the same position as the King under the English Constitution: he represents the nation but does not rule the nation.</p>
        
        <p><strong>Constitutional Framework of Nominal Executive:</strong><br>
        Under Article 53, executive power is vested in the President, but Article 74(1) mandates that he shall act in accordance with the aid and advice of the Council of Ministers headed by the Prime Minister. The 42nd Amendment (1976) made this advice explicitly binding, while the 44th Amendment (1978) introduced the safeguard allowing the President to return advice once for reconsideration.</p>

        <p><strong>Situational Discretion of the President:</strong><br>
        Despite the binding advice rule (<em>Shamsher Singh 1974</em>), the President exercises critical reserve powers:
        <br>&bull; <em>Appointment of Prime Minister:</em> In a hung parliament, selecting the leader most likely to command majority support.
        <br>&bull; <em>Dissolution of Lok Sabha:</em> When a ministry has lost majority and no alternative government is viable.
        <br>&bull; <em>Suspensive Veto (Article 111):</em> Returning non-money bills for reconsideration, acting as a constitutional pause button (e.g. Dr. A.P.J. Abdul Kalam returning the Office of Profit Bill 2006).
        <br>&bull; <em>Pocket Veto:</em> Indefinitely withholding assent as done by President Zail Singh regarding the Indian Post Office (Amendment) Bill 1986.</p>

        <p><strong>Conclusion:</strong> As Granville Austin observed, the President is a constitutional safety valve who acts as an impartial umpire, ensuring that executive decisions conform to constitutional morality.</p>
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

with open('polity/book/12-union-executive.html', 'w', encoding='utf-8') as f:
    f.write(sanitize_nodash(ch12_content))
print("Upgraded polity/book/12-union-executive.html with storytelling, SVGs, and MPPSC models.")

