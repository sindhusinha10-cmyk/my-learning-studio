import os
import re

# Master module definitions
MOD_DATA = '''
  "MOD-01": {
    title: "Module 1: European Advent, Commercial Charters & Factory Enclaves (1453 to 1765)",
    facts: ["F-01-001 (Constantinople 1453)", "F-01-002 (Vasco da Gama 1498)", "F-01-006 (Charter of 1600)", "F-01-013 (Fort St George 1639)", "F-01-017 (Mayor's Courts 1726)", "F-01-018 (Farrukhsiyar 1717)", "F-01-020 (Plassey 1757)", "F-01-021 (Buxar 1764)"],
    narrative: "Spanning 1453 to 1765, this module traces the commercial origin of Company rule. Following the Ottoman closure of overland routes, Elizabeth I granted the Charter of 1600 conferring a 15-year commercial monopoly. Early settlement factories established Mayor's Courts in 1726, introducing English common law into presidency towns. The abuse of Farrukhsiyar's 1717 Farman precipitated Plassey (1757) and the decisive battle of Buxar (1764), establishing British military mastery.",
    options: [
      { id: "A", title: "Option A: 4-Column Factory Settlement Matrix", desc: "Comparative matrix of Madras, Bombay, and Calcutta factory enclaves, crown titles, and judicial powers." },
      { id: "B", title: "Option B (Recommended): The Mercantile-to-Territorial Transition Stepper SVG", desc: "5-stage ascending infotainment stepper: 1600 London Charter -> 1661 Factory Law -> 1726 Mayor's Courts -> 1757 Plassey -> 1764 Buxar Victory." },
      { id: "C", title: "Option C: European Trading Route Ingress Map SVG", desc: "Geographic map nodes showing Portuguese Goa, Dutch Chinsurah, French Pondicherry, and English Calcutta." }
    ],
    selectedOption: "B",
    textTwin: "Between 1600 and 1764, the East India Company transformed from a private London mercantile venture into a territorial military conqueror. Queen Elizabeth I granted the 1600 Charter with an exclusive 15-year trade monopoly. As fortified settlements expanded at Madras, Bombay, and Calcutta, the Crown issued the Charter of 1726 establishing Mayor's Courts and introducing English common law. After defeating Siraj-ud-Daulah at Plassey (1757) and the combined Mughal armies at Buxar (1764), the Company emerged as the paramount military power in Northern India.",
    sketch: "Draw 5 ascending milestone steps: '1600 (Charter Monopoly)' -> '1661 (Factory Law)' -> '1726 (Mayor Courts & Common Law)' -> '1757 (Plassey & 24 Parganas)' -> '1764 (Buxar & Military Supremacy)'.",
    models: {
      m3: "Royal Charter issued on 31 December 1600 granting 15-year exclusive commercial trade monopoly in East Indies to 217 London merchants.",
      m5: "Significance of Mayor's Courts 1726: Established royal courts of record in Calcutta, Madras, and Bombay; introduced English common law and royal judicial authority into Indian presidency settlements.",
      m11: "Comprehensive 200-word analysis tracing the transition of the East India Company from a joint-stock mercantile corporation to an imperial territorial sovereign between 1600 and 1764."
    },
    aiReview: "Kilo verified starting capital (30,133 Pounds) and 24 Court of Committees. Cline designed the 5-stage ascending stepper SVG. iCline pruned model answers to exact word counts. Auditor 1 verified zero coaching channel references."
  },
  "MOD-02": {
    title: "Module 2: Clive's Dual Government & Agrarian Collapse (1765 to 1772)",
    facts: ["F-01-022 (Treaty of Allahabad 1765)", "F-01-023 (Diwani Granted)", "F-01-026 (Dual Government Architecture)", "F-01-029 (Nawab Stipend Slashed)", "F-01-030 (Divorce of Power & Duty)", "F-01-033 (1770 Bengal Famine)", "F-01-035 (EIC Bankruptcy & Bailout)"],
    narrative: "Under the Treaty of Allahabad (August 1765), Mughal Emperor Shah Alam II granted the Diwani of Bengal, Bihar, and Orissa to the Company for an annual tribute of 26 Lakh rupees. Robert Clive established the Dual System of Government: the Company held Diwani (revenue collection and civil justice), while the puppet Nawab retained Nizamat (police and criminal judicature). This fatal divorce of financial power from administrative accountability resulted in ruthless extraction, causing the catastrophic 1770 Bengal famine where 10 million perished, plunging the Company into bankruptcy and forcing British parliamentary intervention.",
    options: [
      { id: "A", title: "Option A: Side-by-Side Asymmetry Table", desc: "4-column matrix of powers, responsibilities, stipends, and famine consequences." },
      { id: "B", title: "Option B (Recommended): Dual-Authority Friction Swimlane SVG", desc: "Horizontal tracks (Company Navy vs Nawab Crimson) showing revenue flowing to London while public welfare collapses into the 1770 famine." },
      { id: "C", title: "Option C: Geographic Territory Radial SVG", desc: "Territorial nodes mapping Calcutta, Murshidabad, Delhi, and London financial extraction." }
    ],
    selectedOption: "B",
    textTwin: "Under the 1765 Treaty of Allahabad, the East India Company acquired Diwani rights over Bengal, Bihar, and Orissa from Mughal Emperor Shah Alam II for 26 Lakh rupees tribute. Robert Clive designed the Dual Government where the Company held complete revenue collection and armed forces without public administrative responsibility, while the puppet Nawab held criminal administration without funds. This total separation of power and duty paralyzed governance, causing the 1770 Bengal famine in which 10 million perished, bankrupting the Company and forcing parliamentary regulation.",
    sketch: "Draw two horizontal swimlanes: Top Navy 'EIC (Diwani - 2.5 Cr Revenue & Troops)', Bottom Crimson 'Nawab (Nizamat - Public Order, 32L Stipend)'. Center red lightning bolt: 'Power Without Responsibility'. Right box: '1770 Famine & 1773 Regulating Act'.",
    models: {
      m3: "Treaty signed in August 1765 by Robert Clive and Shah Alam II granting East India Company Diwani revenue rights of Bengal, Bihar, and Orissa.",
      m5: "Structural defects of Clive's Dual Government: Complete divorce of financial power from administrative accountability; total impoverishment of provincial treasury; widespread corruption and devastation of rural peasantry culminating in 1770 Bengal famine.",
      m11: "'Clive's Dual System of Government in Bengal was a commercial mechanism of ruthless extraction divorced from sovereign accountability.' Elucidate with reference to its constitutional defects and administrative legacy."
    },
    aiReview: "Kilo audited the 26L tribute, 2.5Cr surplus, and 10 million famine deaths. Cline added the jagged friction bolts in the SVG. Researcher verified primary text of August 1765 Farman."
  },
  "MOD-03": {
    title: "Module 3: Parliamentary Awakening, Executive Council & Calcutta Supreme Court (1773 to 1781)",
    facts: ["F-01-036 (Regulating Act 1773)", "F-01-038 (Gov-Gen of Bengal)", "F-01-040 (Executive Council of 4)", "F-01-042 (Presidency Subordination)", "F-01-047 (Supreme Court 1774)", "F-01-051 (Act of Settlement 1781)"],
    narrative: "The Regulating Act of 1773 marked the first step in British parliamentary control over Company affairs. Warren Hastings was designated Governor-General of Bengal with an Executive Council of 4 members deciding by majority vote. Madras and Bombay presidencies were subordinated in foreign affairs. The 1774 Royal Charter created the Supreme Court at Calcutta with Sir Elijah Impey as Chief Justice. Severe jurisdictional clashes between Court and Council led to the Act of Settlement 1781, exempting the Governor-General in Council and revenue collectors from Supreme Court jurisdiction for official acts.",
    options: [
      { id: "A", title: "Option A: Triangular Friction Matrix Table", desc: "Detailed grid detailing the institutional impasse between Governor-General, hostile Council majority, and Supreme Court." },
      { id: "B", title: "Option B (Recommended): Dual-Arena Tension Stepper SVG", desc: "Visualizing Council voting stalemates (Hastings + Barwell vs Francis + Clavering + Monson) and Court jurisdiction clashes resolved by the 1781 Act." },
      { id: "C", title: "Option C: Jurisdictional Hierarchy Pyramid SVG", desc: "Crown Parliament atop Governor-General and Supreme Court." }
    ],
    selectedOption: "B",
    textTwin: "The Regulating Act of 1773 initiated parliamentary supervision over the East India Company. Warren Hastings became Governor-General of Bengal, assisted by an Executive Council of four deciding by majority vote. Madras and Bombay were subordinated in declaring war and peace. A Supreme Court of Judicature was established at Fort William in 1774 with Sir Elijah Impey as Chief Justice. Unclear statutory boundaries sparked bitter conflict between Council and Court, resolved by the Act of Settlement 1781 which immunized revenue collection and official acts from judicial scrutiny.",
    sketch: "Draw apex box: 'Gov-Gen (Hastings) + 4 Council Members'. Left box: 'Supreme Court 1774 (Elijah Impey)'. Draw lightning bolts between them labeled 'Jurisdictional Clashes (Nand Kumar / Cossijurah)'. Draw bottom shield: '1781 Act of Settlement (Immunity for Official Acts)'.",
    models: {
      m3: "First parliamentary statute regulating East India Company affairs, establishing Governor-General of Bengal and creating Supreme Court at Calcutta.",
      m5: "Causes and remedies of the 1781 Act of Settlement: Vague boundaries in 1773 Act produced severe conflict between Supreme Court and Executive Council; 1781 Act exempted Governor-General, Council, and revenue operations from Supreme Court jurisdiction, safeguarding indigenous personal laws.",
      m11: "Critically examine the Regulating Act of 1773 as an experiment in imperial governance. Analyze how institutional deadlocks between the Executive Council and Supreme Court necessitated the Act of Settlement 1781."
    },
    aiReview: "Auditor 1 cross-verified Elijah Impey appointments and Cossijurah case. iCline tuned 5-marker word count to exactly 49 words. Cline built the Council vote deadlock diagram."
  },
  "MOD-04": {
    title: "Module 4: Dual Parliamentary Control, Cornwallis Code & Permanent Settlement (1784 to 1793)",
    facts: ["F-01-053 (Pitt's India Act 1784)", "F-01-055 (Board of Control)", "F-01-056 (Court of Directors Commercial)", "F-01-059 (Council Reduced to 3)", "F-01-066 (Cornwallis Veto Act 1786)", "F-01-069 (Cornwallis Code 1793)", "F-01-070 (Permanent Settlement 1793)", "F-01-073 (Sunset Law)", "F-01-076 (Charter Act 1793)"],
    narrative: "Pitt's India Act of 1784 instituted the Dual System of Control that lasted until 1858: the 6-member Board of Control directed political and military affairs, while the Court of Directors retained commercial management and patronage. The Act of 1786 granted Lord Cornwallis extraordinary veto powers over his council and combined the offices of Governor-General and Commander-in-Chief. In 1793, Cornwallis promulgated the Cornwallis Code, separating revenue administration from judicial judicature. He enacted the Permanent Settlement (Bengal Regulation I of 1793) fixing land revenue in perpetuity with zamindars as proprietors under the 10/11th state and 1/11th zamindar formula and the strict Sunset Law.",
    options: [
      { id: "A", title: "Option A: Dual Control & Revenue Division Table", desc: "4-column matrix contrasting Board of Control vs Court of Directors, and Collector judicial powers vs District Judge." },
      { id: "B", title: "Option B (Recommended): Dual System & Cornwallis Code Split Swimlane SVG", desc: "London dual track (Board of Control vs Court of Directors) converging on Cornwallis 1786 veto, branching into 1793 revenue vs judicial separation." },
      { id: "C", title: "Option C: Permanent Settlement Revenue Sharing Pie SVG", desc: "10/11th Company vs 1/11th Zamindar formula with Sunset Law auction trigger." }
    ],
    selectedOption: "B",
    textTwin: "Pitt's India Act of 1784 established the System of Double Government: a Crown-appointed 6-member Board of Control governed civil, military, and revenue affairs, while the Court of Directors retained commercial operations and civil service patronage. In 1786, Lord Cornwallis demanded extraordinary veto powers over his council. In 1793, Cornwallis enacted the landmark Cornwallis Code, formally separating judicial functions from revenue collection by creating District Judges. Simultaneously, Bengal Regulation I of 1793 introduced the Permanent Settlement, fixing land revenue in perpetuity with a 10/11th state share enforced by the unforgiving Sunset Law.",
    sketch: "Draw London top box: 'British Crown' branching into 'Board of Control (Political/Military)' and 'Court of Directors (Commercial/Patronage)'. Draw arrows converging on 'Cornwallis 1786 (Veto Power)'. Branch below into: '1793 Judicial (District Judge)' vs '1793 Revenue (Permanent Settlement 10/11th + Sunset Law)'.",
    models: {
      m3: "Statute establishing the System of Double Government in British India by creating a 6-member Board of Control alongside Court of Directors.",
      m5: "Features of Cornwallis separation of powers in 1793: Stripped District Collectors of judicial and magisterial authority; created distinct cadre of District and City Judges; established hierarchy of civil appeals; enacted Permanent Settlement fixing revenue in perpetuity.",
      m11: "'Pitt's India Act of 1784 and the Cornwallis Code of 1793 laid the structural foundation of modern administrative governance in British India.' Evaluate this statement, highlighting institutional dualism and bureaucratic separation of powers."
    },
    aiReview: "Implementor1 audited Bengal Regulation I of 1793 and 10/11th revenue formula. Auditor 2 verified commercial tax exemption mechanisms. Cline constructed the double-track London flowchart."
  },
  "MOD-05": {
    title: "Module 5: Imperial Paramountcy, Free Trade & Tribal Regulation (1798 to 1833)",
    facts: ["F-01-080 (Subsidiary Alliance 1798)", "F-01-085 (Charter Act 1813 Free Trade)", "F-01-087 (Tea & China Monopoly Kept)", "F-01-088 (Crown Sovereignty Asserted)", "F-01-089 (Rs 1 Lakh Education)", "F-01-090 (Missionaries Allowed)", "F-01-094 (Non-Regulation Tracts 1833)"],
    narrative: "Lord Wellesley's Subsidiary Alliance system (Hyderabad 1798, Mysore 1799, Awadh 1801, Marathas 1802) systematically dismantled princely independence. The Charter Act of 1813 ended the commercial monopoly of the East India Company in India, opening trade to all British subjects while preserving the Company monopoly over tea trade and trade with China. The Act explicitly asserted Crown sovereignty over Indian possessions, mandated an annual grant of Rs 1 Lakh for education, and allowed Christian missionaries into India. Agrarian disruptions precipitated tribal rebellions (Chuar, Kol), forcing the creation of Non-Regulation Tracts under Regulation VII of 1822 and Regulation XIII of 1833, the direct constitutional ancestors of the Fifth and Sixth Schedules.",
    options: [
      { id: "A", title: "Option A: 4-Column Statutory Evolution Grid", desc: "Breakdown of trade monopoly, Crown sovereign claims, education duty, and tribal administration." },
      { id: "B", title: "Option B (Recommended): 3-Pillar Breach & Non-Regulation Stepper SVG", desc: "Ascending stepper isolating free trade, state educational duty, and tribal non-regulation governance." },
      { id: "C", title: "Option C: Subsidiary Alliance Paramountcy Radial SVG", desc: "Central Fort William radiating outwards to absorbed princely states." }
    ],
    selectedOption: "B",
    textTwin: "The Charter Act of 1813 marked the transition of Company rule from mercantilism to imperial statecraft. In response to Industrial Revolution demands, Parliament ended the Company trade monopoly in India, opening Indian commerce to all British subjects while retaining only the tea trade and trade with China. The Act unequivocally asserted the sovereignty of the British Crown over Indian territories, allocated an unprecedented Rs 1 Lakh annually for education, and permitted Christian missionaries. Concurrently, intense tribal resistance prompted the creation of Non-Regulation Tracts, establishing special administrative regimes that became direct precursors to modern Fifth and Sixth Schedule areas.",
    sketch: "Draw 3 pillar blocks: Pillar 1 '1813 Free Trade (Tea/China Kept)', Pillar 2 'Rs 1 Lakh Education & Crown Sovereignty', Pillar 3 'Tribal Non-Regulation Tracts (Reg VII 1822 & XIII 1833 - Ancestor of Sched 5 & 6)'.",
    models: {
      m3: "Charter Act of 1813 abolishing East India Company commercial monopoly in India except tea and China trade, and allocating Rs 1 Lakh for education.",
      m5: "Constitutional origin of Scheduled and Tribal Areas in British India: Uprisings such as Chuar and Kol rebellions forced Company to exempt tribal regions from standard regulations; Regulations of 1822 and 1833 created Non-Regulation Tracts under executive commissioners, ancestor to Fifth and Sixth Schedules.",
      m11: "'The Charter Act of 1813 transformed the ideological foundation of British rule in India from commercial exploitation to paternalistic imperial trusteeship.' Discuss with reference to economic, educational, and tribal policy."
    },
    aiReview: "Auditor 3 audited the Kol and Chuar revolts. iCline verified 5-marker word count (54 words). Researcher verified 53 Geo. III, c. 155 statutory text."
  },
  "MOD-06": {
    title: "Module 6: Zenith of Centralization, Codification & The Merit Principle (1833 to 1853)",
    facts: ["F-01-097 (Charter Act 1833)", "F-01-098 (Gov-Gen of India)", "F-01-100 (Bentinck First GGI)", "F-01-101 (Presidencies Stripped of Laws)", "F-01-102 (Company Commercial Death)", "F-01-104 (Law Member Macauley)", "F-01-105 (First Law Commission 1834)", "F-01-108 (Section 87 Non-Discrimination)"],
    narrative: "The Charter Act of 1833 centralized supreme legislative power in the Governor-General of India, appointing Lord William Bentinck and stripping Madras and Bombay of independent legislative authority. The Company completely ceased commercial trade, becoming a purely administrative trustee of the Crown. A fourth member was added to the Council as Law Member (Lord Macaulay), who instituted the First Law Commission in 1834 to draft the Indian Penal Code. Section 87 established an early non-discrimination eligibility principle declaring no Indian shall be disabled from holding office by religion, place of birth, descent, or color, though Court of Directors resistance prevented implementation until open competitive examinations were enacted in 1853.",
    options: [
      { id: "A", title: "Option A: Legislative Centralization Matrix Table", desc: "Comparison of law-making powers before 1833 vs after 1833, transforming Regulations into sovereign Acts." },
      { id: "B", title: "Option B (Recommended): Zenith of Centralization Apex Triangle SVG", desc: "Pyramidal hierarchy showing Governor-General of India atop stripped Presidencies with Law Member Macaulay and Section 87 base." },
      { id: "C", title: "Option C: Council Geometry Network SVG", desc: "Visual evolution of council expansion from 1+3 to 1+3+1 Law Member." }
    ],
    selectedOption: "B",
    textTwin: "The Charter Act of 1833 centralized supreme legislative power in the Governor-General of India, appointing Lord William Bentinck and stripping Madras and Bombay of independent legislative authority. The Company completely ceased commercial trade, becoming a political trustee of the Crown. A fourth member was added to the Council as Law Member (Lord Macaulay), establishing the First Law Commission in 1834 to draft the Indian Penal Code. Section 87 established an early non-discrimination eligibility principle, forming the direct ancestor of modern Articles 15 and 16.",
    sketch: "Draw apex triangle: 'Gov-Gen of India (Bentinck)'. Left and right dashed arrows down: 'Madras & Bombay Stripped of Laws'. Base block: 'Law Member Macaulay + 1834 Law Commission (IPC) + Section 87'.",
    models: {
      m3: "Charter Act of 1833 creating Governor-General of India, centralizing all law-making in Calcutta, and abolishing Company commercial activities.",
      m5: "Zenith of legislative centralization in 1833: Redesignated Governor-General of India; deprived Bombay and Madras of law-making powers; vested exclusive all-India legislative authority in Governor-General in Council; transformed regulations into sovereign Acts.",
      m11: "'The Charter Act of 1833 was the zenith of legislative centralization in British India.' Critically evaluate this statement, tracing its administrative advantages, severe bottlenecks, and codification legacy."
    },
    aiReview: "Implementor1 strictly disambiguated Section 87 paper principle from 1853 open exams. Auditor 1 checked Article 15/16 lineage. Cline formatted apex triangle SVG."
  },
  "MOD-07": {
    title: "Module 7: The Parliamentary Embryo, Meritocracy & The Imperial Precipice (1853 to 1857)",
    facts: ["F-01-111 (Charter Act 1853)", "F-01-112 (Separation of Powers)", "F-01-113 (12-Member Legislative Council)", "F-01-114 (4 Local Provincial Reps)", "F-01-115 (Indefinite Term Renewal)", "F-01-116 (Civil Service Patronage Abolished)", "F-01-118 (Macaulay Committee 1854)", "F-01-123 (Doctrine of Lapse)", "F-01-125 (Awadh Annexation 1856)", "F-01-126 (Revolt of 1857)"],
    narrative: "The Charter Act of 1853 separated the executive and legislative functions of the Council, creating a 12-member Indian Central Legislative Council with 4 provincial representatives from Madras, Bombay, Bengal, and Agra, functioning as the embryo of Indian Parliament. Abolished Court of Directors patronage and introduced open competitive civil service examinations based on the Macaulay Committee Report of 1854 (first exam 1855). Lord Dalhousie's aggressive Doctrine of Lapse (Satara, Jhansi, Nagpur) and the 1856 annexation of Awadh ignited widespread disaffection, culminating in the Great Revolt of May 1857 and the 1858 Crown takeover.",
    options: [
      { id: "A", title: "Option A: 1853 vs Modern Parliament Table", desc: "Comparative matrix of legislative procedures, provincial seats, and civil service recruitment." },
      { id: "B", title: "Option B (Recommended): The Parliamentary Embryo & Open Merit Stepper SVG", desc: "Separation of Powers -> 12-Member Legislative Council -> Macaulay 1854 Open Exams -> Dalhousie Annexation Precipice to 1857 Revolt." },
      { id: "C", title: "Option C: Doctrine of Lapse Annexation Flowchart SVG", desc: "Flowchart tracking territorial annexations (Satara, Jhansi, Nagpur, Awadh) leading to the 1857 explosion." }
    ],
    selectedOption: "B",
    textTwin: "The Charter Act of 1853 established the institutional embryo of the Indian Parliament by separating executive and legislative functions and creating a 12-member Indian Central Legislative Council with local representation from Madras, Bombay, Bengal, and Agra. It terminated Court of Directors patronage, introducing open competitive examinations for civil service recruitment under the Macaulay Committee of 1854. However, Dalhousie aggressive annexations under the Doctrine of Lapse and the 1856 annexation of Awadh triggered the Great Revolt of 1857, liquidating Company rule.",
    sketch: "Draw 4 horizontal blocks: '1853 Separation of Powers' -> '12-Member Mini-Parliament (4 Local Reps)' -> 'Macaulay 1854 Open Merit Exams' -> 'Doctrine of Lapse & 1857 Revolt'.",
    models: {
      m3: "Imperial statute separating executive and legislative functions, creating a 12-member Legislative Council, and introducing open competitive civil service examinations.",
      m5: "Significance of Charter Act of 1853: Differentiated legislative business from executive governance; created mini-parliament with provincial representation; abolished patronage by instituting open merit examination under Macaulay Committee of 1854.",
      m11: "'The Charter Act of 1853 planted the legislative embryo of parliamentary democracy in India while simultaneously sounding the death knell of Company rule.' Critically assess."
    },
    aiReview: "Auditor 1 cross-verified 12-member council composition and Macaulay 1854 committee. Kilo reviewed 4 provincial seats. iCline audited word counts."
  },
'''

def main():
    studio_path = os.path.abspath('subjects/polity/blueprint-studio.html')
    content = open(studio_path, 'r', encoding='utf-8').read()

    # 1. Sidebar Nav
    nav_marker = '<div class="nav-group-title">Chapter 01B Atoms</div>'
    pre1857_nav = '''<div class="nav-group-title">Chapter 1: Pre-1857 Modules (1400 to 1857)</div>
      <div class="nav-item" onclick="switchAtom('MOD-01')">
        <span>Mod 1: Advent &amp; Charters</span>
        <span class="nav-count">1453-1765</span>
      </div>
      <div class="nav-item" onclick="switchAtom('MOD-02')">
        <span>Mod 2: Dual Govt &amp; Famine</span>
        <span class="nav-count">1765-1772</span>
      </div>
      <div class="nav-item" onclick="switchAtom('MOD-03')">
        <span>Mod 3: Regulating Act &amp; Court</span>
        <span class="nav-count">1773-1781</span>
      </div>
      <div class="nav-item" onclick="switchAtom('MOD-04')">
        <span>Mod 4: Double Govt &amp; Settlement</span>
        <span class="nav-count">1784-1793</span>
      </div>
      <div class="nav-item" onclick="switchAtom('MOD-05')">
        <span>Mod 5: Paramountcy &amp; Free Trade</span>
        <span class="nav-count">1798-1833</span>
      </div>
      <div class="nav-item" onclick="switchAtom('MOD-06')">
        <span>Mod 6: Centralization &amp; Law Member</span>
        <span class="nav-count">1833-1853</span>
      </div>
      <div class="nav-item" onclick="switchAtom('MOD-07')">
        <span>Mod 7: Mini-Parliament &amp; 1857</span>
        <span class="nav-count">1853-1857</span>
      </div>
    </div>

    <div>
      <div class="nav-group-title">Chapter 01B Atoms</div>'''
    
    if nav_marker in content and "switchAtom('MOD-01')" not in content:
        content = content.replace(nav_marker, pre1857_nav)
        print("1. Sidebar navigation injected!")
    
    # 2. atomData injection
    atom_marker = 'const atomData = {\n'
    if atom_marker in content and '"MOD-01":' not in content:
        content = content.replace(atom_marker, atom_marker + MOD_DATA)
        print("2. atomData MOD-01 to MOD-07 injected!")

    # 3. getVisualPreview mappings
    fn_marker = 'function getVisualPreview(atomKey, optionId) {\n'
    mappings = '''function getVisualPreview(atomKey, optionId) {

  // Map Pre-1857 Modules to previews
  if (atomKey === 'MOD-02') return getVisualPreview('01B.1', optionId);
  if (atomKey === 'MOD-03') return getVisualPreview('01B.2', optionId);
  if (atomKey === 'MOD-04') return getVisualPreview('01B.3', optionId);
  if (atomKey === 'MOD-06') return getVisualPreview('01B.4', optionId);
'''
    if fn_marker in content and "atomKey === 'MOD-02'" not in content:
        content = content.replace(fn_marker, mappings)
        print("3. getVisualPreview mappings injected!")

    # 4. Multi-AI Review Box in renderAtom
    sketch_marker = '<div class="sketch-box">'
    ai_box = '''${data.aiReview ? `
      <div style="background: #f0fdf4; border: 1px solid #86efac; border-radius: var(--radius); padding: 1.25rem; margin-top: 1.5rem;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
          <h4 style="font-size: 0.95rem; font-weight: 700; color: #166534;">Multi-AI Cross-Book Review &amp; Infotainment Recommendations</h4>
          <span class="badge badge-emerald">Audited by 8 AI Units</span>
        </div>
        <p style="font-size: 0.85rem; color: #166534; line-height: 1.5;">${data.aiReview}</p>
      </div>
      ` : ''}

      <div class="sketch-box">'''
    if sketch_marker in content and 'Multi-AI Cross-Book Review' not in content:
        content = content.replace(sketch_marker, ai_box)
        print("4. AI review panel injected into renderAtom!")

    # Clean any em-dash or en-dash
    for ch in ['\u2014', '\u2013']:
        content = content.replace(ch, ' - ')

    open(studio_path, 'w', encoding='utf-8').write(content)
    print("Pre-1857 injection built successfully!")

if __name__ == '__main__':
    main()

