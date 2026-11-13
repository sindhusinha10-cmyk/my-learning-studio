#!/usr/bin/env python3
"""Build the static Polity pedagogy showcase and 42 source-file blueprints.

The showcase is intentionally static HTML with inline SVG and no JavaScript.
The blueprints are planning artifacts, not a claim that their proposed answers
or current-affairs items have been independently source verified.
"""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "polity" / "book" / "src"
OUT = ROOT / "polity" / "work"
BLUEPRINT_DIR = OUT / "IMPLEMENTOR-1-42-CHAPTER-BLUEPRINTS"
SHOWCASE = OUT / "IMPLEMENTOR-1-DYNAMIC-PEDAGOGY-SHOWCASE.html"

PEDAGOGY = {
"01a-trading-company.html": ("charter to commercial foothold", "Charter grant, monopoly, factory network and the Company's gradual change from trader to territorial actor.", "A dated charter-to-factory SVG with an actor and authority lane.", "1600 charter and early Company trade; no later constitutional claim without a linked source."),
"01b-company-rule.html": ("statute answers statute", "Read each Company era measure as a response to the previous allocation of power. Distinguish the 1781 Act of Settlement from Pitt's 1784 dual control.", "A two-lane timeline: court and revenue jurisdiction in 1781; political and commercial control in 1784.", "No forced 2022-2024 item. Carry a dated institutional legacy only where it directly illuminates the statutory line."),
"01c-crown-and-transfer.html": ("Crown rule, representation and transfer", "Follow council representation, provincial autonomy, dyarchy, the 1935 federal scheme and the 1947 transfer as successive constitutional arrangements.", "An evolutionary stepper with one lane for the level of government and one for the accountable authority.", "New criminal codes may be discussed only as a comparison of statutory replacement, not as a constitutional continuation of colonial law."),
"02-making-of-constitution.html": ("a Constituent Assembly at work", "Follow demand, composition, committee work, debate, amendment and adoption. Attribute every member's words to the official CAD record.", "A dated Assembly timeline with committee and floor-debate layers.", "Use dated official Parliament or Constitution commemoration material only if it adds a sourced constitutional point."),
"03a-the-assembly.html": ("membership and drafting", "Explain who sat, how committees divided work and how a draft moved through the Assembly.", "A room plan and committee-to-clause flow, with accessible text twin.", "Do not force a current-affairs item unrelated to Assembly procedure."),
"03b-the-charges.html": ("criticism tested against the record", "State each criticism at full strength, then test it against membership, procedure, amendments and recorded decisions.", "An evidence matrix: charge, record, counter-evidence, unresolved limit.", "Use no current claim unless a recent judgment directly revises the constitutional assessment."),
"03c-the-legacy.html": ("what the document became", "Connect Assembly choices to institutional practice and the present constitutional text.", "A continuity and change timeline with adoption, amendment and present text columns.", "Cross-link 2022-2024 developments to the clause they affect, rather than adding a general news list."),
"05-preamble.html": ("text, values and legal status", "Decode each phrase, then follow the judicial development from Berubari to Kesavananda and later interpretation.", "Preamble phrase map and case ladder, separating interpretive value from source of power.", "The 25 November 2024 Preamble judgment requires a primary judgment locator and precise holding before a claim is treated as settled."),
"06-citizenship.html": ("status through time", "Separate commencement citizenship, statutory acquisition, loss and overseas status.", "A person-status decision tree from birth or descent through registration, naturalisation, renunciation and termination.", "Citizenship Amendment Rules 2024 and Section 6A litigation: verify official Rules and judgment before describing operation."),
"07-union-and-territories.html": ("territory and reorganisation", "Teach Articles 1 to 4 as a legal route for admission, establishment and alteration, distinct from cession.", "Article 3 route map: proposal, President's reference, State Legislature views, Parliament's law, schedules.", "Jammu and Kashmir Reorganisation and Article 370 developments: distinguish statute, reorganisation and judgment."),
"08a-architecture-of-rights.html": ("who is bound and what remedy follows", "Decode Articles 12 and 13, then distinguish Article 32 from Article 226 and the constitutional limits on rights.", "State test and remedy map with Article 32 and 226 comparison.", "BNS 2023 Section 152: do not call it a direct renumbering of IPC 124A. Compare text, elements and constitutional challenge only from primary sources."),
"08b-equality-and-freedom.html": ("equality, liberty and restrictions", "Teach Articles 14 to 22 through tests and case development, separating text, exceptions and judicial limits.", "Rights-family matrix with restriction tests and a dated Article 21 case ladder.", "Davinder Singh, 2024 INSC 562; M.K. Ranjitsinh, 2024; BNS Section 152. Record each holding and pinpoint from the judgments or statute."),
"08c-exploitation-religion-minorities.html": ("freedom, protection and institutions", "Connect Articles 23 to 30 with the protected interest, permitted limitation and the institution affected.", "Rights and limits matrix for exploitation, religion, culture and education.", "Only add a 2022-2024 case if its holding directly changes the interpretation of these rights."),
"09-dpsp.html": ("constitutional promise to policy", "Show the legal status of directives, their interaction with rights and the way a directive can guide legislation.", "Justiciability spectrum and rights-directives case ladder.", "M.K. Ranjitsinh: trace Articles 14, 21, 48A and 51A(g) to the judgment's exact reasoning."),
"10-amendment-basic-structure.html": ("amendment power and its limit", "Separate amendment routes from the basic structure doctrine and follow the case sequence that produced the limit.", "Three amendment routes plus case ladder from Shankari Prasad through Kesavananda and later applications.", "106th Amendment: Articles 330A, 332A and 334A, with commencement machinery distinguished from operative reservation. Davinder Singh is a separate equality and reservation doctrine, not a basic-structure case."),
"11-system-of-government.html": ("parliamentary and federal design", "Compare institutional responsibility, tenure and accountability without reducing the systems to slogans.", "Parliamentary and presidential responsibility matrix with federal and unitary dimensions.", "Use the 18th Lok Sabha coalition context only with official membership and government records; date the observation."),
"12-union-executive.html": ("Union executive powers and limits", "Trace appointment, advice, tenure, responsibility and powers across President, Vice-President, Prime Minister and Council.", "Advice loop, office map and separate clocks for ordinance, vacancy and term.", "No forced 2022-2024 case. Add only a primary-source development relevant to an executive power."),
"13-union-legislature.html": ("Parliament as institution and procedure", "Move from membership and officers to sessions, bills, finance, committees, privileges and devices.", "Bill corridor and budget route with separate Money Bill and ordinary bill paths.", "106th Amendment and criminal-code legislation: show the parliamentary route and exact enactment, not unsupported impact claims."),
"14-state-executive.html": ("Governor, Chief Minister and State Council", "Separate formal powers, aid and advice, discretion, assent and constitutional accountability.", "Article 200 decision flow with each constitutional option and exact proviso.", "Punjab Governor judgment (2023) and Tamil Nadu Governor judgment (2025 decision, not 2024): verify case date and holding before the dossier. Do not repeat a wrong year."),
"15-state-legislature.html": ("State legislative machinery", "Teach composition, bicameral variation, procedure, financial bills and the Governor's role.", "Assembly and Council procedure clock, with a separate assent route.", "Governor assent judgments affect the final assent section; source each proposition to the Supreme Court judgment."),
"16-supreme-court.html": ("jurisdiction and judicial doctrine", "Classify jurisdiction, review and procedure, then explain cases as changes in doctrine.", "Jurisdiction map and case ladder with bench, holding and later treatment fields.", "Electoral bonds, climate rights and Article 370 may be cross-linked where relevant, without duplicating unsupported summaries."),
"17-high-courts.html": ("High Courts and subordinate justice", "Follow litigant route, Article 226, supervision and the place of tribunals and alternative forums.", "Court hierarchy and litigant journey, distinguishing Article 32 and Article 226.", "BNS, BNSS and BSA implementation dates and transition provisions require statutory source locators."),
"18-emergency.html": ("emergency powers and federal safeguards", "Separate national, State and financial emergency; show triggers, approvals, effects, rights and judicial checks.", "Three switchboards with timelines and Article 356 floor-test review path.", "Use the 1975 Emergency and later legal safeguards as constitutional history. Add current proclamation status only from official Gazette and parliamentary records."),
"19-centre-state-relations.html": ("distribution and fiscal federalism", "Teach legislative, administrative and financial relations as interacting systems with defined constitutional actors.", "Three-lane federal operating model: lists, directions and fiscal transfers.", "16th Finance Commission: S.O. 5533(E), ToR, report and award period must be supported by official documents. Keep recommendation distinct from binding law."),
"20-inter-state-relations.html": ("cooperation and disputes between States", "Separate water disputes, councils, public acts and interstate trade by forum and legal effect.", "River basin and council map with each forum's source and jurisdiction.", "No forced item. Use a current notified tribunal or council development only where source and date are open."),
"21-local-government.html": ("local institutions and devolution", "Explain constitutional status, tiers, functions, funds, elections and local accountability.", "Village-to-district and ward-to-municipality process maps.", "MP PESA Rules 2022: distinguish statutory Gram Sabha powers from implementation outcomes. Ladli Behna belongs only where local governance or public delivery is the lesson."),
"22-uts-scheduled-tribal-areas.html": ("territorial asymmetry and protections", "Compare UT administration, Fifth Schedule, Sixth Schedule and special State provisions without merging legal regimes.", "Status atlas and Fifth versus Sixth Schedule comparison.", "MP PESA Rules 2022 and J&K Reorganisation: identify legal source, scope and date; do not infer implementation from notification alone."),
"23-constitutional-bodies.html": ("independent constitutional offices", "Compare appointment, tenure, removal, functions and reporting duties from the constitutional text.", "Common independence anatomy and body-specific constitutional source map.", "CEC and EC Act 2023, Anoop Baranwal litigation and 16th Finance Commission: separate legal status and dates."),
"24-non-constitutional-bodies.html": ("body status and accountability", "Classify constitutional, statutory and executive bodies, then teach powers and limits by source of authority.", "Three-branch legal-basis classifier and body dossier.", "Only update a body from its enabling Act, rules or official annual report. Avoid a generic current affairs panel."),
"25-regulatory-quasi-judicial.html": ("regulators, tribunals and review", "Distinguish regulator, tribunal and quasi-judicial function by source, power, appeal and judicial review.", "Regulatory lifecycle and appeal ladder.", "Apply recent tribunal judgments only to the exact statutory provisions they decided."),
"26-elections-rpa.html": ("elections, parties and electoral integrity", "Trace registration, poll, counting, disqualification and dispute routes under the Constitution and election statutes.", "Roll-to-result flow and a separate election petition path.", "Electoral bonds judgment (2024 INSC 113) and CEC/EC Act 2023; distinguish judgment, statute and later litigation."),
"27-administration-governance.html": ("services, delivery and accountability", "Connect civil services, government liability, official language, pressure groups and governance mechanisms.", "Citizen-to-department accountability map with service delivery and appeal routes.", "MP governance numbers and Ladli Behna revisions require dated State Government records; no unsourced multiplier or causal claim."),
"28a-prelims-how-and-method.html": ("Prelims method", "Teach elimination, time allocation and negative-marking decisions using the examination's own instructions.", "Decision tree for attempt, eliminate, defer and review.", "Station 5 should review the current official examination notification and syllabus, not insert unrelated legal news."),
"28b-prelims-upsc.html": ("UPSC Prelims practice", "Tie each item to the source chapter and explain why each distractor fails.", "Question-to-chapter-to-source map.", "Review official UPSC papers and answer keys where issued; record year and question number."),
"28c-prelims-mppsc.html": ("MPPSC Prelims practice", "Preserve State-specific wording and distinguish MP facts from national constitutional rules.", "MPPSC question provenance and topic coverage grid.", "Use official MPPSC papers, notifications and MP Government records for current State items."),
"28d-prelims-mocks.html": ("Timed mock practice", "Use time and answer conditions to rehearse application. The withheld key is protected and must not be opened or changed.", "Static mock layout and post-attempt review route, without exposing the protected key.", "No forced legal-news insert. Update only exam instructions from official notice."),
"28e-prelims-ledger.html": ("Prelims coverage and disputed keys", "Track question, year, source, topic and dispute state separately.", "Question coverage ledger with status and source fields.", "Update from official papers and dated authority decisions; preserve disputed keys for Auditor review."),
"29a-mains-method.html": ("Mains method", "Teach command words, answer planning, paragraph economy and diagram choice.", "Question-to-outline sequence with a printable 45-second sketch plan.", "Use the current official syllabus and paper instructions, not news as a substitute for method."),
"29b-mains-upsc-bank.html": ("UPSC Mains question bank", "Map questions to syllabus phrase, chapter station, legal source and answer outline.", "Question-to-evidence crosswalk.", "Use official UPSC questions with year and paper locators."),
"29c-mains-models.html": ("Mains model answers", "Show how a claim, provision, case, counterargument and conclusion fit a bounded response.", "Annotated answer facsimile with a hand-drawn diagram and source margin.", "Use a current development only when the model answer has an opened primary source and an as-of date."),
"29d-mains-mppsc.html": ("MPPSC Mains practice", "Connect State questions to constitutional principle and a verified Madhya Pradesh example.", "State fact to constitutional principle answer map.", "PESA and State scheme examples require Gazette or official departmental records."),
"29e-mains-ledger.html": ("Mains answer quality ledger", "Track prompt, answer band, chapter support, evidence and review status.", "Answer audit grid with source and correction status.", "Keep current-affairs evidence dates and reviewer status visible."),
}

CASES = {
"13-union-legislature.html": "106th Amendment Act 2023 and Articles 330A, 332A, 334A.",
"14-state-executive.html": "Punjab Governor decision 2023; Tamil Nadu Governor judgment decided in 2025. Confirm dates from the primary judgments.",
"15-state-legislature.html": "State assent litigation under Article 200, with the exact holding and date from the judgment.",
"19-centre-state-relations.html": "16th Finance Commission ToR and official report. State the report and award dates from the primary documents.",
"21-local-government.html": "Madhya Pradesh PESA Rules 2022 and official state implementation material.",
"22-uts-scheduled-tribal-areas.html": "MP PESA Rules and J&K reorganisation, kept in distinct statutory tracks.",
"23-constitutional-bodies.html": "CEC and EC Act 2023; Anoop Baranwal judgment; 16th Finance Commission.",
"26-elections-rpa.html": "Electoral bonds judgment, 2024 INSC 113, and CEC and EC Act 2023.",
"08a-architecture-of-rights.html": "BNS 2023 Section 152: compare the enacted text with IPC Section 124A. Do not describe this as a direct one-for-one replacement without legal analysis.",
"08b-equality-and-freedom.html": "Davinder Singh, 2024 INSC 562; M.K. Ranjitsinh, 2024; BNS Section 152. Use exact holdings and paragraph locators.",
"09-dpsp.html": "M.K. Ranjitsinh, 2024, read with Articles 14, 21, 48A and 51A(g), with the case's exact scope and limits.",
"18-emergency.html": "Emergency powers and federalism. Any contemporary proclamation or revocation must be checked against official Gazette and parliamentary records.",
"10-amendment-basic-structure.html": "106th Amendment Act 2023 and Article 334A. Davinder Singh is a separate equality and reservation issue, not a basic-structure holding.",
"12-union-executive.html": "No forced insert. Use only a dated official development that directly concerns an executive power.",
"16-supreme-court.html": "M.K. Ranjitsinh, electoral bonds and Article 370 are possible case-study links; use exact case identifiers and separate holdings.",
"27-administration-governance.html": "MP scheme figures such as Ladli Behna must be dated and sourced to official State records. Do not reuse a stale benefit figure.",
}

CHAPTER_NAMES = {
"01a-trading-company.html":"01A. The Trading Company",
"01b-company-rule.html":"01B. Company Rule",
"01c-crown-and-transfer.html":"01C. Crown Rule and Transfer",
"02-making-of-constitution.html":"02. Making of the Constitution",
"03a-the-assembly.html":"03A. The Constituent Assembly",
"03b-the-charges.html":"03B. The Assembly's Six Charges",
"03c-the-legacy.html":"03C. Constitutional Legacy",
"05-preamble.html":"05. The Preamble",
"06-citizenship.html":"06. Citizenship",
"07-union-and-territories.html":"07. The Union and Its Territory",
"08a-architecture-of-rights.html":"08A. Fundamental Rights: Architecture",
"08b-equality-and-freedom.html":"08B. Equality and Freedom",
"08c-exploitation-religion-minorities.html":"08C. Exploitation, Religion and Minorities",
"09-dpsp.html":"09. Directive Principles and Duties",
"10-amendment-basic-structure.html":"10. Amendment and Basic Structure",
"11-system-of-government.html":"11. System of Government",
"12-union-executive.html":"12. Union Executive",
"13-union-legislature.html":"13. Parliament",
"14-state-executive.html":"14. State Executive",
"15-state-legislature.html":"15. State Legislature",
"16-supreme-court.html":"16. Supreme Court",
"17-high-courts.html":"17. High Courts and State Judiciary",
"18-emergency.html":"18. Emergency Provisions",
"19-centre-state-relations.html":"19. Centre-State Relations",
"20-inter-state-relations.html":"20. Inter-State Relations",
"21-local-government.html":"21. Local Government",
"22-uts-scheduled-tribal-areas.html":"22. Union Territories and Scheduled Areas",
"23-constitutional-bodies.html":"23. Constitutional Bodies",
"24-non-constitutional-bodies.html":"24. Non-Constitutional Bodies",
"25-regulatory-quasi-judicial.html":"25. Regulatory and Quasi-Judicial Bodies",
"26-elections-rpa.html":"26. Elections and Representation",
"27-administration-governance.html":"27. Administration and Governance",
"28a-prelims-how-and-method.html":"28A. Prelims Method",
"28b-prelims-upsc.html":"28B. UPSC Prelims Bank",
"28c-prelims-mppsc.html":"28C. MPPSC Prelims Bank",
"28d-prelims-mocks.html":"28D. Prelims Mocks",
"28e-prelims-ledger.html":"28E. Prelims Ledger",
"29a-mains-method.html":"29A. Mains Method",
"29b-mains-upsc-bank.html":"29B. UPSC Mains Bank",
"29c-mains-models.html":"29C. Mains Model Answers",
"29d-mains-mppsc.html":"29D. MPPSC Mains Lab",
"29e-mains-ledger.html":"29E. Mains Ledger",
}


def dash_clean(text):
    return text.replace("\u2014", "-").replace("\u2013", "-")


def page_info(path):
    if path.name == "28d-prelims-mocks.html":
        return "", [], 0, 0, 0
    text = path.read_text(encoding="utf-8")
    headings = []
    for m in re.finditer(r'<h([23])\b([^>]*)>(.*?)</h\1>', text, re.S | re.I):
        attrs, body = m.group(2), m.group(3)
        ident = re.search(r'\bid=["\']([^"\']+)', attrs)
        clean = re.sub(r'<[^>]+>', ' ', body)
        clean = re.sub(r'\s+', ' ', clean).strip()
        if clean and not clean.lower().startswith("how this chapter's rule came to exist"):
            headings.append((ident.group(1) if ident else "", clean))
    figs = len(re.findall(r'<!--FIG:', text))
    scenes = len(re.findall(r'<!--SCENE:', text))
    inline = len(re.findall(r'<svg\b', text, re.I))
    return text, headings, figs, scenes, inline


def source_index():
    files = sorted(SRC.glob("*.html"))
    if len(files) != 42:
        raise SystemExit(f"Expected 42 chapter source files, found {len(files)}")
    return [(p, *page_info(p)) for p in files]


def answer_scaffold(name, headings):
    first = next((h for _, h in headings if re.search(r'Article|Act|case|process|procedure|composition|rule|map|Madhya Pradesh|current affairs', h, re.I)), None)
    if not first:
        first = headings[0][1] if headings else CHAPTER_NAMES[name]
    short = first.split(":")[0].rstrip(".")
    return [
        ("3-marker", f"State the governing rule or identify the key distinction in {short}.", "Name the constitutional or statutory source; state the operative rule; add one boundary or consequence. Verify exact wording before using as a final model answer."),
        ("5-marker", f"Explain the mechanism or compare the two routes raised by {short}.", "Opening proposition; legal source; ordered steps or two-column distinction; one relevant case or example; short conclusion."),
        ("11-marker", f"Critically examine how {short} works in constitutional practice.", "Introduction; constitutional text; institutional or statutory mechanism; leading authority with holding; current development if directly relevant; limitation or counterargument; conclusion. Every factual example requires a primary locator."),
    ]


def blueprint(name, path, headings, figs, scenes, inline):
    if name == "28d-prelims-mocks.html":
        return """# Blueprint: 28D. Prelims Mocks\n\n**Source file:** `polity/book/src/28d-prelims-mocks.html`  \n**Status:** protected. This blueprint deliberately does not inspect, quote, count, summarize or reproduce any content from the mock page or its withheld answer key.\n\n## Teaching plan\n\nKeep the timed mock experience and its existing protected key. Teach students to follow the official paper instructions, manage time, record uncertainty and review explanations only through the authorized process.\n\n## Visual plan\n\nUse a generic, separately authored time-management route: read, answer, mark for review, return, submit. It must not reproduce any mock question, option or answer key.\n\n## Station 5 plan\n\nUse current official examination notifications and instructions only. Do not add constitutional current affairs that do not serve the examination-method topic.\n\n## Answer lab\n\n- 3 marker: state one time-management rule from the official examination instructions.\n- 5 marker: explain an elimination and review strategy without using or exposing mock key content.\n- 11 marker: describe a timed mock-review method, including error classification and next study action.\n\n**Constraint:** do not open, inspect, infer, alter or disclose the withheld answer key.\n"""
    title = CHAPTER_NAMES[name]
    pedagogy, concept, visual, current = PEDAGOGY[name]
    ca = CASES.get(name, "Select one chapter-specific development from 2022-2024 only if an opened primary source directly changes or illuminates this topic. If none qualifies, state that no forced item is inserted and retain a dated source review note.")
    if name == "28d-prelims-mocks.html":
        guard = "Do not inspect, disclose or alter the withheld answer key. Keep its existing protection intact."
    else:
        guard = "Preserve existing chapter anchors and verify links after any future implementation."
    outline = "\n".join(f"- `{i}`: {h}" if i else f"- {h}" for i, h in headings[:35]) or "- No h2 or h3 headings were parsed. Inspect the source manually."
    answers = "\n".join(f"### {level}: {question}\n\n**Answer plan:** {plan}" for level, question, plan in answer_scaffold(name, headings))
    return dash_clean(f'''# Blueprint: {title}

**Source file:** `polity/book/src/{name}`

**Built page:** `polity/book/{name}`

**Status:** planning specification generated from current headings and source markers. It is not a completed fact audit and is not publication certification.

## Teaching thesis

**Pedagogical engine:** {pedagogy}.

**Core learning question:** {concept}

## Current structure observed

The source contains {figs} figure markers, {scenes} scene markers and {inline} inline SVG element(s). Marker counts are not a visual quality judgment. The current section headings are:

{outline}

## Proposed visual blueprint

{visual}

**Visual acceptance:** one principal relationship per SVG; readable labels at print width; exact source labels; semantic `figure`, descriptive accessible name and adjacent caption; a screen-reader text twin; static SVG only. Do not create an image without recording its source and locator. Render and inspect the final build.

## Station 5: deep contemporary evolution and current affairs

**Proposed chapter-specific coverage:** {ca}

**Current-affairs direction:** {current}

**Required fields for each item:** event date; instrument or case title; official source; exact section, Article or judgment paragraph; legal status; what changed; what did not change; relation to the chapter; review date. Separate enacted law, commencement, implementation and litigation status. Do not place an unrelated case in this chapter simply to fill a slot.

## MPPSC answer lab blueprints

{answers}

These are question and answer plans, not final model answers. A complete model response must be written from the primary source and fact-checked. The requested 3, 5 and 11 marker bands should be adapted to the current official MPPSC paper instructions rather than treated as a permanent word-count rule.

## Evidence plan and constraints

- First authority: Constitution of India, exact Article and clause.
- For statutory claims: Gazette or India Code, exact Act, section and commencement status.
- For cases: Supreme Court judgment, neutral citation or SCR/SCC report, date, bench and pinpoint paragraph.
- For Assembly history: official Constituent Assembly Debates, volume, date and page or column.
- Use secondary works named in the source policy for topic discovery and interpretive context, not to override primary law.
- {guard}
- Do not add unsourced numbers, invented quotations or fictional courtroom dialogue.
- Preserve zero em dash and zero en dash in source and generated artifacts.
''')

SVG_HISTORY = '''<figure class="visual"><svg viewBox="0 0 1000 300" role="img" aria-labelledby="hist-title hist-desc" xmlns="http://www.w3.org/2000/svg"><title id="hist-title">Company rule, distinct statutory turns from 1773 to 1853</title><desc id="hist-desc">A horizontal timeline distinguishes the 1781 Act of Settlement, Pitt's India Act 1784, Charter Act 1833, and Charter Act 1853 by the legal change each represents. The later timeline continues to provincial dyarchy in 1919, federal provisions in 1935, and transfer in 1947.</desc><rect width="1000" height="300" fill="#fcfaf5"/><line x1="80" y1="145" x2="920" y2="145" stroke="#334155" stroke-width="4"/><g fill="#0f766e" stroke="#fff" stroke-width="4"><circle cx="100" cy="145" r="13"/><circle cx="230" cy="145" r="13"/><circle cx="360" cy="145" r="13"/><circle cx="500" cy="145" r="13"/><circle cx="650" cy="145" r="13"/><circle cx="790" cy="145" r="13"/><circle cx="910" cy="145" r="13"/></g><g font-family="system-ui,sans-serif" fill="#172033"><text x="78" y="80" font-size="18" font-weight="700">1773</text><text x="78" y="105" font-size="14">Regulating Act</text><text x="186" y="190" font-size="18" font-weight="700">1781</text><text x="176" y="215" font-size="14">Court / revenue</text><text x="322" y="80" font-size="18" font-weight="700">1784</text><text x="304" y="105" font-size="14">Dual control</text><text x="462" y="190" font-size="18" font-weight="700">1833</text><text x="437" y="215" font-size="14">Section 87</text><text x="612" y="80" font-size="18" font-weight="700">1853</text><text x="585" y="105" font-size="14">Competition route</text><text x="752" y="190" font-size="18" font-weight="700">1919 / 1935</text><text x="753" y="215" font-size="14">Provincial / Centre</text><text x="876" y="80" font-size="18" font-weight="700">1947</text><text x="860" y="105" font-size="14">Transfer</text><text x="80" y="270" font-size="13" fill="#475569">Read vertically: date, instrument, power moved, level of government, constitutional consequence.</text></g></svg><figcaption>Evolutionary stepper: each Act answers a different institutional problem. The labels are a learning map, not substitutes for the statutory text.</figcaption></figure>'''
SVG_RIGHTS = '''<figure class="visual"><svg viewBox="0 0 900 330" role="img" aria-labelledby="rights-title rights-desc" xmlns="http://www.w3.org/2000/svg"><title id="rights-title">Fundamental rights as text, test, limit and remedy</title><desc id="rights-desc">Four linked stages: identify the protected right, identify State action, apply the text and judicial test, then state remedy and limits. A side branch distinguishes Article 14, Article 21 and environmental duties.</desc><rect width="900" height="330" fill="#fcfaf5"/><g font-family="system-ui,sans-serif" text-anchor="middle"><g fill="#e8f1ef" stroke="#0f766e" stroke-width="2"><rect x="35" y="105" width="170" height="80" rx="12"/><rect x="255" y="105" width="170" height="80" rx="12"/><rect x="475" y="105" width="170" height="80" rx="12"/><rect x="695" y="105" width="170" height="80" rx="12"/></g><g fill="#172033" font-size="16" font-weight="700"><text x="120" y="139">Protected right</text><text x="340" y="139">State action</text><text x="560" y="139">Text and test</text><text x="780" y="139">Remedy and limit</text></g><g stroke="#334155" stroke-width="3" fill="none"><path d="M205 145h48m-10-9 10 9-10 9"/><path d="M425 145h48m-10-9 10 9-10 9"/><path d="M645 145h48m-10-9 10 9-10 9"/></g><text x="450" y="55" fill="#172033" font-size="19" font-weight="700">Article 14 / Article 21 / Articles 48A and 51A(g)</text><text x="450" y="240" fill="#334155" font-size="14">Case study: M.K. Ranjitsinh v Union of India (2024)</text><text x="450" y="266" fill="#475569" font-size="13">Open the judgment and locate the holding before stating its scope.</text><text x="450" y="305" fill="#475569" font-size="12">A teaching route, not a claim that every environmental question has the same test.</text></g></svg><figcaption>Rights reasoning: identify the right and State action, apply the exact legal test, then state remedy and limit. The climate judgment needs precise judgment paragraph references.</figcaption></figure>'''
SVG_BASIC = '''<figure class="visual"><svg viewBox="0 0 960 340" role="img" aria-labelledby="basic-title basic-desc" xmlns="http://www.w3.org/2000/svg"><title id="basic-title">Two distinct constitutional doctrine timelines</title><desc id="basic-desc">The upper lane traces amendment power and basic structure from Shankari Prasad through Kesavananda Bharati and later cases. The lower lane separates equality and reservation doctrine, including Davinder Singh in 2024. The lanes are not merged because Davinder Singh is not a basic structure judgment.</desc><rect width="960" height="340" fill="#fcfaf5"/><g font-family="system-ui,sans-serif" fill="#172033"><text x="35" y="50" font-size="19" font-weight="700">Lane A: Article 368 and basic structure</text><text x="35" y="190" font-size="19" font-weight="700">Lane B: equality and reservation</text><line x1="80" y1="100" x2="890" y2="100" stroke="#0f766e" stroke-width="4"/><line x1="80" y1="240" x2="890" y2="240" stroke="#8b5e34" stroke-width="4"/><g fill="#fff" stroke="#0f766e" stroke-width="4"><circle cx="140" cy="100" r="12"/><circle cx="370" cy="100" r="12"/><circle cx="620" cy="100" r="12"/><circle cx="840" cy="100" r="12"/></g><g fill="#fff" stroke="#8b5e34" stroke-width="4"><circle cx="160" cy="240" r="12"/><circle cx="470" cy="240" r="12"/><circle cx="820" cy="240" r="12"/></g><text x="105" y="132" font-size="14">1951</text><text x="326" y="132" font-size="14">1967</text><text x="567" y="132" font-size="14">1973</text><text x="771" y="132" font-size="14">Later review</text><text x="110" y="272" font-size="14">Articles 15 and 16</text><text x="419" y="272" font-size="14">Indra Sawhney</text><text x="763" y="272" font-size="14">Davinder Singh, 2024</text><text x="480" y="320" text-anchor="middle" font-size="13" fill="#475569">Teach the connection between doctrines only where the judgment itself makes it.</text></g></svg><figcaption>Two lanes prevent a category error: *Davinder Singh* concerns reservation sub-classification, not the basic structure doctrine.</figcaption></figure>'''
SVG_EMERGENCY = '''<figure class="visual"><svg viewBox="0 0 920 360" role="img" aria-labelledby="em-title em-desc" xmlns="http://www.w3.org/2000/svg"><title id="em-title">Three emergency provisions and their safeguards</title><desc id="em-desc">Three separate tracks for National Emergency under Article 352, State failure under Article 356, and Financial Emergency under Article 360. Each track has its own trigger and approval route. Article 356 includes parliamentary approval and judicial review with a floor test principle.</desc><rect width="920" height="360" fill="#fcfaf5"/><g font-family="system-ui,sans-serif"><text x="30" y="46" fill="#172033" font-size="20" font-weight="700">Do not collapse the three powers into one emergency</text><g fill="#e8f1ef" stroke="#0f766e" stroke-width="2"><rect x="35" y="85" width="250" height="70" rx="10"/><rect x="335" y="85" width="250" height="70" rx="10"/><rect x="635" y="85" width="250" height="70" rx="10"/></g><g fill="#172033" text-anchor="middle" font-size="17" font-weight="700"><text x="160" y="115">Article 352</text><text x="460" y="115">Article 356</text><text x="760" y="115">Article 360</text></g><g fill="#334155" text-anchor="middle" font-size="13"><text x="160" y="139">National emergency</text><text x="460" y="139">State constitutional failure</text><text x="760" y="139">Financial emergency</text></g><g fill="#fff" stroke="#64748b" stroke-width="2"><rect x="35" y="205" width="250" height="70" rx="10"/><rect x="335" y="205" width="250" height="70" rx="10"/><rect x="635" y="205" width="250" height="70" rx="10"/></g><g fill="#172033" text-anchor="middle" font-size="13"><text x="160" y="232">Cabinet decision</text><text x="160" y="253">Parliament approval</text><text x="460" y="232">Parliament approval</text><text x="460" y="253">Floor test and judicial review</text><text x="760" y="232">Parliament approval</text><text x="760" y="253">Distinct consequences</text></g><g stroke="#334155" stroke-width="3"><path d="M160 155v45"/><path d="M460 155v45"/><path d="M760 155v45"/></g><text x="460" y="320" text-anchor="middle" fill="#475569" font-size="13">Verify every threshold and timeline from the current Constitution of India.</text></g></svg><figcaption>Emergency powers are separate constitutional algorithms. The diagram is an orientation aid; exact thresholds and effects must be read from each Article.</figcaption></figure>'''

CSS = '''
:root{color-scheme:light;--ink:#182437;--muted:#536176;--paper:#f5f4ef;--card:#fff;--accent:#11665f;--line:#cbd3dc;--warm:#8c5632}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 Georgia,"Times New Roman",serif}.shell{max-width:1180px;margin:auto;padding:0 22px}.mast{background:#10243d;color:#fff;padding:48px 0 34px;border-bottom:6px solid #168077}.mast h1{font:700 clamp(2rem,5vw,3.5rem)/1.1 system-ui,sans-serif;margin:.2em 0}.mast p{max-width:850px;color:#e1e8ee}.badge{font:700 .78rem system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#bfe8dd}.notice{border-left:5px solid #b26d33;background:#fff7e8;padding:14px 18px;margin:24px 0}.nav{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);z-index:2}.nav .shell{display:flex;gap:14px;overflow:auto;padding-top:12px;padding-bottom:12px}.nav a{white-space:nowrap;color:#164b55;font:600 .9rem system-ui,sans-serif}.chapter{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:30px 0;padding:clamp(20px,4vw,42px);box-shadow:0 5px 18px #15243a0c}.chapter h2{font:700 clamp(1.6rem,3vw,2.4rem)/1.2 system-ui,sans-serif;margin:.1em 0 .6em}.chapter h3{font:700 1.25rem/1.3 system-ui,sans-serif;color:#124e55;margin:1.7em 0 .5em}.lead{font-size:1.15rem;color:#38495e}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}.card{border:1px solid var(--line);border-radius:10px;padding:16px;background:#fbfcfd}.card h4{font:700 1rem system-ui,sans-serif;margin:0 0 8px}.visual{margin:25px 0;border:1px solid var(--line);border-radius:12px;padding:12px;background:#fff}.visual svg{width:100%;height:auto;display:block}.visual figcaption{font-size:.92rem;color:var(--muted);padding:10px 4px 2px}.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;margin:16px 0;font-size:.96rem}th,td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}th{background:#eaf1f1;font:700 .88rem system-ui,sans-serif}.cite{font:600 .84rem system-ui,sans-serif;color:#435268}.steps{counter-reset:step;list-style:none;padding:0}.steps li{counter-increment:step;border-left:3px solid var(--accent);padding:4px 0 14px 18px;margin:0 0 0 9px;position:relative}.steps li:before{content:counter(step);position:absolute;left:-16px;top:2px;background:var(--accent);color:white;border-radius:50%;width:26px;height:26px;text-align:center;font:700 14px/26px system-ui,sans-serif}.answer{border-top:1px solid var(--line);padding:14px 0}.answer b{color:var(--accent)}details{border:1px solid var(--line);border-radius:8px;padding:12px 15px;background:#fff;margin:14px 0}summary{font:700 .95rem system-ui,sans-serif;cursor:pointer}.footer{padding:32px 0;color:var(--muted);font-size:.9rem}@media print{.nav{position:static}.chapter{break-before:page;box-shadow:none}.mast{background:#fff;color:#000;border-bottom:2px solid #000}.badge,.mast p{color:#222}body{background:#fff;font-size:11pt}a{color:#000;text-decoration:none}}
'''


def html_page():
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Polity Dynamic Pedagogy Showcase</title><style>{CSS}</style></head>
<body><header class="mast"><div class="shell"><div class="badge">Implementor 1 | Indian Polity and Governance</div><h1>From constitutional text to a decision a student can follow</h1><p>A static teaching showcase for four demanding Polity arcs: the evolution of colonial institutions, rights and climate, amendment and basic structure, and emergency powers in a federal system. The visuals are inline SVG. No JavaScript, canvas or dynamic DOM is used.</p></div></header>
<div class="nav"><nav class="shell" aria-label="Showcase chapters"><a href="#history">01 Historical evolution</a><a href="#rights">Fundamental Rights</a><a href="#amendment">Basic structure</a><a href="#emergency">Emergency and federalism</a><a href="#blueprints">42 file blueprints</a></nav></div>
<main class="shell"><div class="notice"><strong>Evidence note:</strong> This is an instructional prototype and a blueprint companion, not a source certification. Exact legal quotations and all current claims require primary-source locators before publication. The user-requested year labels are reconciled to the repository's actual file map: Fundamental Rights are in 08a to 08c; `10-amendment-basic-structure.html` is amendment and basic structure; `18-emergency.html` is the Emergency chapter.</div>
<section class="chapter" id="history"><div class="badge">Feature 1 | Historical background</div><h2>1773 to 1947: one institution changes its legal form</h2><p class="lead">Teach the line as an evolution of authority. Each statute answers a different institutional problem. The dates are not interchangeable labels.</p>{SVG_HISTORY}
<div class="table-wrap"><table><thead><tr><th>Turning point</th><th>Mechanism to teach</th><th>Boundary that prevents a common conflation</th></tr></thead><tbody>
<tr><td>1773 Regulating Act</td><td>Parliament begins statutory regulation of Company government; Governor of Bengal becomes Governor-General of Bengal and a Supreme Court is provided at Calcutta.</td><td>It creates a central authority and court, but the conflict over the court's reach requires later correction.</td></tr>
<tr><td>1781 Act of Settlement</td><td>Clarifies the relationship between the Supreme Court and the Company's administration, including limits around revenue collection and official acts.</td><td>Do not attribute Pitt's later dual control of Company political and commercial affairs to 1781.</td></tr>
<tr><td>1784 Pitt's India Act</td><td>Creates a Board of Control and a dual structure of political oversight alongside the Court of Directors' commercial management.</td><td>It is a control and governance reorganisation, not the 1781 settlement of Supreme Court jurisdiction.</td></tr>
<tr><td>1833 Charter Act, section 87</td><td>States that no person in India shall, by reason of religion, place of birth, descent, colour or any of them, be disabled from office under the Company.</td><td>Equality of eligibility in text is not the same event as open competitive recruitment introduced through the 1853 arrangements.</td></tr>
<tr><td>1853 Charter Act</td><td>Ends the Company's commercial activity and separates legislative work further; the competitive civil service route develops through the 1854 arrangements.</td><td>Do not backdate open competition to section 87 of 1833.</td></tr>
<tr><td>1859 practice and 1861 Act</td><td>Canning introduces portfolio allocation as an administrative practice; the 1861 Councils Act gives statutory recognition to the portfolio system.</td><td>Separate practice date from statutory recognition date.</td></tr>
<tr><td>1919 and 1935 Acts</td><td>Dyarchy operates in provincial government under the 1919 reforms. The 1935 Act proposes dyarchy at the Centre in its federal scheme, which did not come into operation.</td><td>Do not teach the 1935 central dyarchy as an implemented system.</td></tr>
</tbody></table></div>
<h3>Three answer plans</h3><div class="grid"><article class="card"><h4>3 marker</h4><p>Distinguish the 1781 Act of Settlement from Pitt's India Act 1784.</p><p><strong>Plan:</strong> court and revenue jurisdiction; Board of Control and dual oversight; one sentence on the distinct legal problem each addressed.</p></article><article class="card"><h4>5 marker</h4><p>Explain the distinction between section 87 of the 1833 Charter Act and the 1853 civil service change.</p><p><strong>Plan:</strong> quote the eligibility principle accurately; explain competitive recruitment arrangements; distinguish formal equality from recruitment procedure.</p></article><article class="card"><h4>11 marker</h4><p>Assess the constitutional evolution from Company rule to the Government of India Act 1935.</p><p><strong>Plan:</strong> statutory sequence; centre and province; representation; dyarchy; provincial autonomy; unimplemented central federation; constitutional legacy, with primary citations.</p></article></div>
<p class="cite">Primary source route: Constitution of India for later constitutional text; the relevant Acts and official Gazette copies for each statutory claim; Granville Austin, D.D. Basu and M. Laxmikanth as contextual secondary works. Use exact Act section and page locators.</p></section>
<section class="chapter" id="rights"><div class="badge">Feature 2 | Fundamental Rights</div><h2>Rights as legal tests, not a list to recite</h2><p class="lead">Start with the right claimed, identify State action, apply the Article and the judicial test, then state the remedy and limit. The 2024 climate judgment is a case study in interpretation, not a licence to overstate the scope of every environmental claim.</p>{SVG_RIGHTS}
<div class="grid"><article class="card"><h4>Article 14</h4><p>Identify the classification or alleged arbitrariness. State the governing test from the constitutional text and controlling judgments. Do not collapse distinct lines of doctrine.</p></article><article class="card"><h4>Article 21</h4><p>Start with the words of the Article. Explain the relevant doctrinal development and identify which judgment supports the proposition being used.</p></article><article class="card"><h4>Environmental principles</h4><p>Read Articles 48A and 51A(g) with the rights provisions only to the extent the Supreme Court judgment does so. State the case's exact reasoning and limits.</p></article></div>
<h3>Case file: M.K. Ranjitsinh v Union of India (2024)</h3><ol class="steps"><li><strong>Question:</strong> what constitutional interests are implicated by climate change and the measures adopted to address it?</li><li><strong>Text:</strong> identify Articles 14 and 21 and the environmental provisions relevant to the judgment.</li><li><strong>Holding:</strong> open the Supreme Court judgment, record the exact paragraph and distinguish holding from broader paraphrase.</li><li><strong>Application:</strong> use the judgment as a legal framework, not a universal answer that displaces statutory or factual analysis.</li></ol>
<div class="notice"><strong>Source discipline:</strong> the current book text names M.K. Ranjitsinh and the rights proposition. This showcase does not supply a paragraph number because the judgment locator has not been opened in this turn. A publication version must add it.</div>
<div class="grid"><article class="card"><h4>3 marker</h4><p>Identify the constitutional provisions discussed in the climate rights case.</p><p><strong>Plan:</strong> name the case; name Articles 14 and 21 and relevant environmental provisions; state the narrow proposition supported by the pinpoint judgment paragraph.</p></article><article class="card"><h4>5 marker</h4><p>Explain how a fundamental rights claim is tested.</p><p><strong>Plan:</strong> right; State action; text; applicable test; remedy and limit.</p></article><article class="card"><h4>11 marker</h4><p>Discuss the relationship between fundamental rights and environmental protection in the light of the 2024 judgment.</p><p><strong>Plan:</strong> constitutional text; judgment's issue and holding; Articles 48A and 51A(g); rights analysis; legal limits; implementation questions; conclusion.</p></article></div>
<p class="cite">Authority: Constitution of India, Articles 14, 21, 48A and 51A(g); Supreme Court judgment in M.K. Ranjitsinh v Union of India (2024), with exact paragraph locator to be supplied before publication.</p></section>
<section class="chapter" id="amendment"><div class="badge">Feature 3 | Amendment and basic structure</div><h2>Amendment power: route, case, limit</h2><p class="lead">The learner first distinguishes the Article 368 procedure, then follows the cases that define its limits. A separate reservation case belongs in a separate doctrinal lane.</p>{SVG_BASIC}
<div class="table-wrap"><table><thead><tr><th>Question</th><th>Basic structure line</th><th>Reservation sub-classification line</th></tr></thead><tbody><tr><td>Constitutional home</td><td>Article 368 and the limits on the amending power.</td><td>Articles 14, 15 and 16, and the applicable reservation provisions.</td></tr><tr><td>2024 case</td><td>Use cases that decide amendment power and basic structure.</td><td><i>State of Punjab v Davinder Singh</i>, 2024 INSC 562, is a seven judge decision concerning sub-classification of Scheduled Castes for reservation.</td></tr><tr><td>Teaching rule</td><td>Explain the doctrinal sequence and the legal proposition each case establishes.</td><td>State the evidentiary and constitutional constraints in the judgment. Do not present the State's power as unreviewable.</td></tr></tbody></table></div>
<div class="notice"><strong>Forensic correction:</strong> *Davinder Singh* is not a basic structure judgment. It may be used as a cross-link on reservation and equality, but placing it in the basic structure ladder would teach a false doctrinal relationship.</div>
<h3>Three answer plans</h3><div class="grid"><article class="card"><h4>3 marker</h4><p>State the limit established by the basic structure doctrine.</p><p><strong>Plan:</strong> Article 368; Parliament may amend; amendment cannot damage or destroy basic structure, with case citation and exact holding.</p></article><article class="card"><h4>5 marker</h4><p>Distinguish a constitutional amendment route from the doctrine limiting amendment power.</p><p><strong>Plan:</strong> route and majority; State ratification where required; judicial review; basic structure as substantive limit.</p></article><article class="card"><h4>11 marker</h4><p>Trace the evolution of the basic structure doctrine and assess its role in constitutional government.</p><p><strong>Plan:</strong> amendment text; case ladder; holding and dissents where relevant; application; democratic and judicial accountability arguments; conclusion.</p></article></div>
<p class="cite">Authorities: Constitution of India, Article 368; Supreme Court judgments in the basic structure line; *State of Punjab v Davinder Singh*, 2024 INSC 562, for the separate equality topic. Exact report and paragraph locators are required in a final lesson.</p></section>
<section class="chapter" id="emergency"><div class="badge">Feature 4 | Emergency and federalism</div><h2>Emergency powers: three provisions, three safeguards</h2><p class="lead">A chronology can create urgency, but the teaching core is the constitutional algorithm: trigger, decision maker, approval, effect, review and exit.</p>{SVG_EMERGENCY}
<div class="table-wrap"><table><thead><tr><th>Provision</th><th>Constitutional question</th><th>Teaching distinction</th></tr></thead><tbody><tr><td>Article 352</td><td>When may a National Emergency be proclaimed, and what approval and consequences follow?</td><td>Separate proclamation grounds, Cabinet advice, parliamentary approval, duration and effects on rights and federal powers.</td></tr><tr><td>Article 356</td><td>When can the Union act on failure of constitutional machinery in a State?</td><td>Teach parliamentary control, judicial review and the floor test principle in *S.R. Bommai*.</td></tr><tr><td>Article 360</td><td>What follows a Financial Emergency proclamation?</td><td>Do not borrow the approval or effect rules from Articles 352 or 356.</td></tr></tbody></table></div>
<h3>Decision sequence</h3><ol class="steps"><li>Identify the constitutional trigger and the evidence said to establish it.</li><li>Name the constitutional actor and the advice or report required by the text.</li><li>Apply the approval clock and the required majority from the current Constitution.</li><li>State what powers or rights are affected, and what is not suspended or transferred.</li><li>Test the decision through legislative control, judicial review and the applicable exit route.</li></ol>
<div class="grid"><article class="card"><h4>3 marker</h4><p>Name the three emergency provisions and their subject.</p><p><strong>Plan:</strong> Article 352 national; Article 356 State; Article 360 financial.</p></article><article class="card"><h4>5 marker</h4><p>Explain the safeguards against misuse of Article 356.</p><p><strong>Plan:</strong> text and parliamentary approval; floor test; judicial review; *S.R. Bommai* holding; limits.</p></article><article class="card"><h4>11 marker</h4><p>Critically examine emergency powers and their effect on Indian federalism.</p><p><strong>Plan:</strong> compare all three provisions; trigger and procedure; distribution of power; rights; historical experience; judicial safeguards; conclusion.</p></article></div>
<p class="cite">Authority: Constitution of India, Articles 352 to 360; Supreme Court judgment in *S.R. Bommai v Union of India* (1994), with exact paragraph and holding locators in a final lesson.</p></section>
<section class="chapter" id="blueprints"><div class="badge">Blueprint companion</div><h2>42 source-file blueprints</h2><p>The linked markdown blueprints inventory the source headings, current figure markers, chapter-specific teaching thesis, a proposed visual, a Station 5 research plan and 3, 5 and 11 marker answer plans. They are planning documents, not replacements for chapter prose or factual verification.</p><p><a href="IMPLEMENTOR-1-42-CHAPTER-BLUEPRINTS/README.md">Open the blueprint index</a></p><p>Repository path: <code>polity/work/IMPLEMENTOR-1-42-CHAPTER-BLUEPRINTS/</code></p></section>
</main><footer class="footer"><div class="shell">Static HTML5 and inline SVG. Source facts remain subject to primary source verification. Zero em dash and zero en dash characters.</div></footer></body></html>'''


def build():
    entries = source_index()
    BLUEPRINT_DIR.mkdir(parents=True, exist_ok=True)
    index = ["# Implementor 1: 42 source-file teaching blueprints", "", "These files describe a proposed teaching plan for each current source HTML file. They are not final chapter rewrites and do not certify factual coverage.", "", "| # | Source file | Blueprint | Headings | SVG markers | Current affairs heading |", "|---:|---|---|---:|---:|---|"]
    for n, (path, text, headings, figs, scenes, inline) in enumerate(entries, 1):
        bp_name = path.stem + "-blueprint.md"
        bp_text = blueprint(path.name, path, headings, figs, scenes, inline)
        bp_text = "\n".join(line.rstrip() for line in bp_text.splitlines()) + "\n"
        (BLUEPRINT_DIR / bp_name).write_text(bp_text, encoding="utf-8")
        ca_found = any("current affairs" in h.lower() for _, h in headings)
        if path.name == "28d-prelims-mocks.html":
            index.append(f"| {n} | `{path.name}` | [`{bp_name}`]({bp_name}) | protected | protected | protected |")
        else:
            index.append(f"| {n} | `{path.name}` | [`{bp_name}`]({bp_name}) | {len(headings)} | {figs} | {'yes' if ca_found else 'plan required'} |")
    index.extend(["", "## Use and acceptance", "", "1. Open the source HTML and the linked blueprint together.", "2. Keep current station IDs and page order stable unless the chapter owner authorizes a change.", "3. Verify proposed items against the Constitution of India, official statutes and Gazette notices, official Supreme Court judgments, official CAD and official MP Government documents.", "4. Add exact article, section, paragraph, page and date locators before turning any plan into factual prose.", "5. Build static inline SVG only, with a caption and accessible text twin. No JavaScript, canvas or dynamic DOM.", "6. Preserve the protected mock answer key and Auditor-owned directories.", "7. These blueprints use source-file count: 42 HTML files. This includes the Prelims and Mains method and ledger files, not 42 separate constitutional topics.", "8. A text scan of the current source HTML found no Exam Trap Radar widgets. Preserve useful wrong-versus-right teaching pairs. Do not touch the protected answer key in 28d.", ""])
    (BLUEPRINT_DIR / "README.md").write_text(dash_clean("\n".join(index)), encoding="utf-8")
    SHOWCASE.parent.mkdir(parents=True, exist_ok=True)
    SHOWCASE.write_text(dash_clean(html_page()), encoding="utf-8")
    report = [
        f"Built {len(entries)} per-source blueprints at {BLUEPRINT_DIR.relative_to(ROOT)}",
        f"Built static showcase at {SHOWCASE.relative_to(ROOT)}",
        f"Observed in 41 inspectable source files: {sum(x[5] for x in entries)} inline SVG elements; {sum(x[3] for x in entries)} figure markers; {sum(x[4] for x in entries)} scene markers. The protected 28d source was not read.",
        "The generated deliverables are planning and demonstration artifacts, not chapter rewrites or fact-check certification.",
    ]
    print("\n".join(report))


if __name__ == "__main__":
    build()
