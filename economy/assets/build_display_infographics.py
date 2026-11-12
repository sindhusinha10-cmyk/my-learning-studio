from pathlib import Path
from xml.sax.saxutils import escape
import textwrap

OUT = Path(__file__).parent / "generated" / "infographics" / "display-13-23"
OUT.mkdir(parents=True, exist_ok=True)

# Each SVG is self-contained: vector scene, arrows, labels, explanatory cards and source note.
# Text is authored as static SVG for reliable print and browser display.
DATA = [
("13", "PUBLIC ENTERPRISES: FROM POLICY TO PUBLIC VALUE", "Industrial policy, disinvestment and asset monetisation", "policy",
 ["State role defined", "Choose transaction", "Competitive process", "Public value use"],
 [("POLICY LENSES", "1948 accepted a mixed economy. The 1956 Resolution grouped industries into Schedules A, B and C, assigning different roles to the State and private enterprise. The 1991 policy reduced industrial licensing and opened more sectors to competition and investment."),
 ("DO NOT CONFUSE", "Minority stake sale reduces government ownership without transferring management control. Strategic disinvestment sells substantial government shareholding with transfer of management control. Privatization is a strategic transfer to private ownership or control."),
 ("DIPAM PROCESS", "Identify enterprise and obtain in-principle approvals. Appoint transaction and legal advisers and asset valuers. Invite EoI, qualify bidders, issue RFP, receive competitive bids and complete the approved transaction. Steps and approval authorities are transaction-specific."),
 ("WHERE VALUE GOES", "DIPAM states that disinvestment proceeds are credited to the National Investment Fund, with use subject to parliamentary appropriation. National Monetisation Pipeline transactions generally unlock use or cash flows from brownfield assets while public ownership is retained. A target is not a realized receipt.")],
 "Case: Air India control transferred to Talace in 2022. Use as strategic disinvestment, not a minority share sale.", "Source: DIPAM disinvestment procedure and FAQ. Transaction status and proceeds require dated official verification."),
("14", "LOGISTICS: CONNECTIVITY IS A NETWORK", "PM Gati Shakti, National Logistics Policy and multimodal freight", "logistics",
 ["Road and rail", "Freight node", "Port or market", "Reliable delivery"],
 [("7 GATI SHAKTI ENGINES", "Roads, railways, airports, ports, mass transport, waterways and logistics infrastructure. GIS layers allow ministries and States to coordinate projects, identify gaps and sequence connectivity."),
 ("THREE COMPLEMENTARY TOOLS", "PM Gati Shakti coordinates planning. Bharatmala develops road and economic corridors. Sagarmala promotes port-led connectivity. Dedicated Freight Corridors add rail freight capacity. They are distinct programmes, not one scheme."),
 ("COST LEVERS", "Better first and last mile links, fewer transfers, reliable schedules, warehousing and digital documentation can reduce avoidable transit time and inventory costs. A map alone cannot solve land acquisition, financing, construction or service quality."),
 ("MEASURE, DO NOT ASSUME", "Logistics cost estimates vary by scope and method. The often-quoted 14 percent of GDP and single-digit ambition must be labelled as an estimate and policy objective, not a universally agreed baseline and guaranteed outcome. Track cost, time, reliability and tonne-kilometres.")],
 "MP node logic: connect Pithampur-Indore, Bhopal, Jabalpur and Ratlam to rail freight, highways and markets. Verify each corridor's operational status.", "Source: DPIIT PM Gati Shakti and National Logistics Policy; MoRTH, MoPSW and DFCCIL status dashboards."),
("15", "SERVICES AND PLATFORM WORK", "IT-BPM, finance, startups and social protection architecture", "services",
 ["Digital platform", "Worker accepts task", "Service delivered", "Protection follows"],
 [("SERVICES IN GVA", "Services contribute more than half of India's GVA. Share varies by year, price basis and denominator. Economic Survey 2024-25 reports about 55 percent for FY25; the 2025-26 Survey reports 53.6 percent in H1 FY26. These are different periods and measures."),
 ("DIVERSE ENGINE", "IT-BPM and professional services support exports; finance and fintech use regulated institutions and digital rails; transport, health, tourism and education support domestic markets. Startup recognition is not a guarantee of finance, survival or jobs."),
 ("SOCIAL SECURITY CODE", "The Code on Social Security, 2020 recognizes gig workers, platform workers and aggregators. Section 114 enables schemes. The Code provides a framework for aggregator contributions and possible benefits, subject to commencement, rules and scheme design."),
 ("TRIPARTITE DELIVERY", "Government, aggregators and worker representatives need to connect registration, contributions, benefit portability and grievance redress. Measure workers covered, contributions collected, claims settled and access. Enacted provisions should not be presented as universal operational coverage without checking notifications.")],
 "Story: a platform delivery worker links app, customer, merchant and payment. The same chain must also make safety, insurance and grievance access visible.", "Source: Economic Survey 2024-25 and 2025-26; Code on Social Security, 2020, India Code."),
("16", "BALANCE OF PAYMENTS: EVERY FLOW HAS A COUNTERPART", "Current account, financial flows and reserve assets", "bop",
 ["Goods and services", "Income and transfers", "Capital flows", "Reserve position"],
 [("CURRENT ACCOUNT", "Goods trade plus services, primary income and secondary income. Invisibles is a common shorthand for services, income and transfers. A current account deficit means current payments exceed receipts, not automatically that the country is insolvent."),
 ("FINANCIAL FLOWS", "FDI, portfolio investment, external commercial borrowing, banking flows and reserve assets finance or offset external imbalances. Older Indian exam usage may call these capital-account flows. Use BPM6 financial-account terminology where appropriate."),
 ("1991 LIQUIDITY CRISIS", "RBI reports reserves around US$5.8 billion and about 1.3 months of imports in March 1991. Separate gold operations included 20 tonnes via UBS and 47 tonnes shipped to the Bank of England in July. IMF financing and rupee adjustment accompanied reforms."),
 ("FOREX RESERVE STACK", "RBI reports foreign currency assets, gold, SDRs and Reserve Tranche Position. India accepted IMF Article VIII obligations in 1994 for current-account convertibility. Capital account convertibility remains managed, not full. Date every reserve composition and value.")],
 "Ledger cue: credit exports and income received; debit imports and payments. Financial inflows and reserve changes offset the total under the published sign convention.", "Source: RBI History 1981-1997, RBI forex tables and IMF Articles. Check BPM6 presentation and reserve date."),
("17", "MADHYA PRADESH: GROWTH AND STRUCTURAL CHANGE", "Read GSDP, per capita income and sector shares with their price basis", "mp",
 ["Farm productivity", "Manufacturing depth", "Service expansion", "Broad-based jobs"],
 [("GSDP IS A FLOW", "Gross State Domestic Product values final production within the State over a period. Current prices show nominal size. Constant prices remove price change for real growth. Per capita income is a separate estimate and not the same as per capita GSDP."),
 ("DATED SNAPSHOT", "PRS's 2026-27 MP budget analysis reports 2024-25 sector shares near 44 percent primary, 19 percent secondary and 37 percent tertiary at current prices. Confirm against the state Economic Survey and use the same series vintage throughout."),
 ("TRANSFORMATION TEST", "A large primary share reflects agriculture and allied activity, but agriculture employment can be larger than its output share. Tertiary value can grow while manufacturing jobs remain limited. Assess productivity, wages, sector jobs and regional inequality, not shares alone."),
 ("POLICY CONNECTION", "Irrigation, roads, skills, reliable power, agro-processing, industrial clusters and tourism can raise productivity and link rural producers to markets. Compare multi-year real growth and revisions. A single advance estimate is not a permanent trend.")],
 "Chart specification: real GSDP line plus sector share bars at current prices. Never combine them as if they used the same price basis.", "Source: MP Economic Survey and Budget; PRS MP Budget Analysis 2026-27. Provisional and revised estimates can differ."),
("18", "MP AGRICULTURE: WATER TO FIELD, NOT JUST DAM TO CANAL", "Narmada Valley projects, irrigation measures and crop output", "irrigation",
 ["Reservoir", "Main canal", "Distributary", "Farm and crop"],
 [("IRRIGATION CHAIN", "Reservoir and dam feed a main canal, branches, distributaries and field channels. Command area created is not the same as command area developed, utilized potential, net irrigated area or gross irrigated area."),
 ("NVDA ROLE", "Narmada Valley Development Authority projects deliver water to designated command areas. Outcomes depend on construction completion, field distribution, allocation, maintenance and farmer access. Do not attribute all MP irrigation growth to Narmada projects."),
 ("AWARDS ARE OUTCOMES, NOT CAUSAL PROOF", "MP is commonly credited with seven Krishi Karman Awards over the scheme's years. Confirm exact year and crop category in Agriculture Ministry records. Output also reflects rainfall, seed, extension, procurement, roads, mechanization and crop mix."),
 ("POWER FACT CHECK", "Jyotigram is associated with Gujarat feeder separation and rural supply reforms. Do not label it an MP 24x7 farm power programme. Cite MP-specific agricultural feeder and rural electricity data instead. Reliable power must be balanced with groundwater sustainability.")],
 "Data gate: do not print 7.5 lakh ha to 45 lakh ha until source defines dates and whether the measure is net area, gross area or irrigation potential.", "Source: Agriculture Ministry award list, MP Economic Survey, NVDA and MP utility records."),
("19", "BHAVANTAR: PRICE GAP PAYMENT VERSUS PROCUREMENT", "A market sale can trigger a transfer, but the benchmark matters", "mandi",
 ["Register eligible crop", "Verified mandi sale", "Compare reference", "DBT if eligible"],
 [("PRICE DEFICIENCY", "MP's 2017 Bhavantar experiment paid eligible farmers a price-gap benefit using notified market references and scheme rules. Farmers sold in mandis. It was not routine physical MSP procurement by Government."),
 ("PAYMENT FUNNEL", "Registration and crop eligibility feed into verified sale quantity and price. Scheme formula compares the notified benchmark and market reference, applies eligibility and caps, then processes payment. Exact formula varied by notification. Use the original order for each crop."),
 ("OPERATIONAL RISKS", "A modal market price may not equal an individual farmer's realized price. Research identified registration burdens, delayed payments, inclusion and exclusion errors, narrow sale windows and risks of trader or mandi influence. These are risks, not proof of universal manipulation."),
 ("INCOME TEST", "Net farmer effect depends on actual price, quality, transport cost, sale timing and compensation received. A transfer does not guarantee MSP to every farmer. Assess prompt payment, price integrity and net receipts against a credible comparison.")],
 "Compare pathways: physical procurement leads to purchase, storage and distribution; deficiency payment leads to market sale, benchmark calculation and DBT.", "Source: MP scheme orders and independent evaluations. Verify the crop-specific formula and period."),
("20", "MP INDUSTRY: CLUSTERS, LINKS AND DISTRICT PRODUCTS", "Pithampur, Mandideep, Malanpur, Dewas and ODOP", "industry",
 ["Industrial node", "Supplier network", "Road and rail", "Market access"],
 [("INDUSTRIAL NODES", "Pithampur near Indore has auto and engineering activity; Mandideep near Bhopal and Malanpur in the Gwalior region are industrial nodes; Dewas has manufacturing including pharmaceuticals and engineering. Confirm current unit data with MPIDC."),
 ("CORRIDOR LANGUAGE", "A cluster is not automatically a formally notified corridor. Do not label Indore-Dewas-Pithampur a pharma corridor without an official notification. Separate existing roads and rail from planned links and announced projects."),
 ("ODOP VALUE CHAIN", "One District One Product can focus on local processing, quality testing, skills, branding, credit and market access. District product lists change by programme and date. A label alone does not create demand, exports or jobs."),
 ("CLUSTER POLICY", "Shared infrastructure, reliable utilities, trained workers, testing facilities, supplier upgrading, environmental compliance and finance can deepen local value added. Track operating units, jobs, wages, exports and local procurement rather than memoranda of understanding alone.")],
 "Schematic, not to scale: connect nodes to national highways, rail terminals and freight corridors only after checking operational project maps.", "Source: MPIDC, district industry profiles and dated ODOP list."),
("21", "TRIBAL LIVELIHOODS: FOREST PRODUCE TO LOCAL VALUE", "MFP markets, MSP support, TRIFED and PESA institutions", "tribal",
 ["Collect sustainably", "Aggregate fairly", "Process locally", "Sell with value"],
 [("DIVERSE LIVELIHOODS", "Bhil, Gond, Baiga, Sahariya and Bharia communities have varied livelihoods shaped by local ecology and access. Agriculture, forest produce, livestock, wage work, migration and public employment differ by district and household."),
 ("MFP VALUE CHAIN", "Tendu, mahua, sal seed and other locally available produce move through collection, weighing, aggregation, processing, storage and sale. MSP applies to notified produce and procurement is not universal in every location or season."),
 ("PESA IN SCHEDULED AREAS", "PESA 1996 and MP PESA Rules 2022 provide Gram Sabha roles in specified subjects. Powers are subject to statutory text, rules and Scheduled Area boundaries. Do not say the Gram Sabha controls all natural resources without qualification."),
 ("FAIR VALUE CAPTURE", "Transparent weighing, prompt payment, working capital, producer groups, storage, local processing, market information and sustainable harvest can raise collector value. Measure net price to collectors and ecological conditions, not procurement tonnage alone.")],
 "Governance inset: Gram Sabha powers attach to defined legal subjects. Map each decision to the Act and MP Rules, not a generic all-resource claim.", "Source: Ministry of Tribal Affairs MFP MSP materials, TRIFED, PESA Act and MP Rules 2022."),
("22", "LADLI BEHNA: DBT FROM ELIGIBILITY TO HOUSEHOLD DEMAND", "Cash support, account control and a possible local multiplier", "dbt",
 ["Eligibility", "Verified payment", "Women control funds", "Household spending"],
 [("DBT PAYMENT CHAIN", "State appropriation, beneficiary registry, eligibility checks, payment authorization, bank credit, cash access and grievance redress are separate steps. Track failure and exclusion at every stage."),
 ("FINANCIAL INCLUSION", "Account-based transfer can improve direct receipt and account use. Empowerment depends on account control, safe cash-out, accessible banking correspondents, timely credit and ability to resolve failed transactions. An account alone does not ensure agency."),
 ("CONSUMPTION CHANNEL", "Liquidity-constrained households may spend on food, health, education, transport and nearby services. Local demand may support small businesses. This is a plausible multiplier channel, not a measured causal result unless supported by evaluation."),
 ("POLICY APPRAISAL", "Use current scheme order for benefit amount and eligibility. Track coverage, payment regularity, real purchasing power, exclusion, fiscal cost and complementarity with jobs and public services. Cash assistance cannot substitute for quality services or economic opportunity.")],
 "Impact path is conditional: transfer reaches a woman, she controls it, household spending responds, local supply meets demand.", "Source: current MP scheme order, budget and payment dashboard. Amount and eligibility are date-sensitive."),
("23", "MP BUDGET: WHERE THE RUPEE COMES FROM AND GOES", "Own revenue, Union transfers, borrowing and expenditure quality", "budget",
 ["Own taxes", "Union transfers", "Borrowing", "Public services"],
 [("REVENUE SOURCES", "Own tax and non-tax revenue, Union tax devolution, grants-in-aid and non-debt capital receipts are distinct. Borrowing finances a fiscal gap and is not revenue. Article 280 Finance Commission recommendations inform devolution."),
 ("FISCAL DEFICIT", "Fiscal deficit equals total expenditure minus revenue receipts and non-debt capital receipts. It indicates borrowing requirement. State FRBM law and Union borrowing permissions govern the applicable annual ceiling."),
 ("DO NOT FREEZE 3.5%", "A 3.5 percent GSDP figure can refer to a particular year's borrowing limit or conditional headroom. It is not an evergreen universal MP ceiling. Check current State FRBM provisions, Union conditions and Finance Commission period."),
 ("QUALITY OF SPENDING", "Compare budget estimates with revised estimates and audited actuals. Track interest burden, guarantees, subsidies, capital outlay and service outcomes. Borrowing for productive assets can support growth, but persistent debt service crowds out future choices.")],
 "Sankey width should use one consistent fiscal year and budget stage. Label every flow in rupees and as a share. Do not mix actual and budget estimates.", "Source: MP Budget, MP FRBM Act, Union Finance Commission documents and PRS budget analysis.")
]

COLORS = {"navy":"#17324d", "blue":"#2364aa", "teal":"#198f8a", "gold":"#e5a62b", "red":"#bb4d3c", "ink":"#203040", "muted":"#536575", "paper":"#f7f5ef", "white":"#ffffff", "line":"#d4dde4", "pale":"#eaf1f6"}


def wrap(s, width=48):
    return textwrap.wrap(s, width=width, break_long_words=False, break_on_hyphens=False)

def text(x,y,s,size=19,weight="400",color=None,anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color or COLORS["ink"]}" text-anchor="{anchor}">{escape(s)}</text>'

def card(x,y,w,h,head,body,index):
    out=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{COLORS["white"]}" stroke="{COLORS["line"]}" stroke-width="2"/>',
         f'<circle cx="{x+31}" cy="{y+34}" r="19" fill="{COLORS["teal"]}"/>',
         text(x+31,y+41,str(index),18,"700",COLORS["white"],"middle"),
         text(x+63,y+41,head,20,"700",COLORS["navy"])]
    lines=wrap(body,54)
    yy=y+77
    for line in lines[:8]:
        out.append(text(x+24,yy,line,17,"400",COLORS["ink"]))
        yy+=24
    return "\n".join(out)

def draw_icon(kind):
    # Large, purposeful vector illustration panel. No external raster assets.
    x,y=68,205
    out=[f'<rect x="{x}" y="{y}" width="330" height="430" rx="24" fill="{COLORS["pale"]}"/>']
    if kind in ("policy","industry"):
        out += [f'<rect x="120" y="375" width="220" height="150" rx="7" fill="#d7e3ec" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<path d="M105 375 L230 290 L355 375 Z" fill="{COLORS["gold"]}" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<rect x="155" y="415" width="42" height="110" fill="{COLORS["white"]}" stroke="{COLORS["navy"]}" stroke-width="3"/>',
                f'<rect x="220" y="415" width="42" height="45" fill="{COLORS["white"]}" stroke="{COLORS["navy"]}" stroke-width="3"/>',
                f'<rect x="285" y="415" width="35" height="45" fill="{COLORS["white"]}" stroke="{COLORS["navy"]}" stroke-width="3"/>',
                f'<path d="M130 553 H335" stroke="{COLORS["teal"]}" stroke-width="10"/>',
                text(230,585,"PUBLIC ASSET",19,"700",COLORS["navy"],"middle")]
        if kind=="industry":
            out += [f'<circle cx="165" cy="338" r="35" fill="{COLORS["teal"]}"/>',f'<circle cx="295" cy="338" r="35" fill="{COLORS["blue"]}"/>',f'<path d="M200 338 H260" stroke="{COLORS["navy"]}" stroke-width="5"/>']
    elif kind=="logistics":
        out += [f'<path d="M105 500 H355" stroke="{COLORS["navy"]}" stroke-width="7"/>',
                f'<path d="M115 515 H355" stroke="{COLORS["teal"]}" stroke-width="4" stroke-dasharray="15 10"/>',
                f'<rect x="130" y="405" width="135" height="75" rx="10" fill="{COLORS["blue"]}"/>',
                f'<path d="M265 430 H315 L345 465 V480 H265 Z" fill="{COLORS["gold"]}" stroke="{COLORS["navy"]}" stroke-width="4"/>',
                f'<circle cx="170" cy="490" r="19" fill="{COLORS["navy"]}"/><circle cx="302" cy="490" r="19" fill="{COLORS["navy"]}"/>',
                f'<path d="M145 385 V310 H325 V385" fill="none" stroke="{COLORS["teal"]}" stroke-width="6"/>',
                text(235,285,"MULTIMODAL NODE",18,"700",COLORS["navy"],"middle")]
    elif kind=="services":
        out += [f'<circle cx="230" cy="357" r="78" fill="{COLORS["white"]}" stroke="{COLORS["navy"]}" stroke-width="6"/>',
                f'<rect x="185" y="305" width="90" height="112" rx="12" fill="{COLORS["blue"]}"/>',
                f'<circle cx="230" cy="402" r="7" fill="{COLORS["white"]}"/>',
                f'<path d="M130 490 C145 440 315 440 330 490" fill="none" stroke="{COLORS["teal"]}" stroke-width="9"/>',
                f'<circle cx="145" cy="516" r="24" fill="{COLORS["gold"]}"/><circle cx="315" cy="516" r="24" fill="{COLORS["gold"]}"/>',
                text(230,565,"WORKER + PLATFORM",18,"700",COLORS["navy"],"middle")]
    elif kind=="bop":
        out += [f'<path d="M105 350 H350 M227 280 V510" stroke="{COLORS["navy"]}" stroke-width="7"/>',
                f'<path d="M135 350 L170 440 H100 Z M285 350 L320 440 H250 Z" fill="{COLORS["gold"]}" stroke="{COLORS["navy"]}" stroke-width="4"/>',
                f'<rect x="185" y="470" width="85" height="70" rx="8" fill="{COLORS["teal"]}"/>',
                f'<text x="227" y="515" text-anchor="middle" font-family="Arial" font-size="30" font-weight="700" fill="white">$</text>',
                text(140,470,"CREDITS",16,"700",COLORS["navy"],"middle"),text(285,470,"DEBITS",16,"700",COLORS["navy"],"middle"),
                text(230,570,"DOUBLE-ENTRY LEDGER",18,"700",COLORS["navy"],"middle")]
    elif kind=="mp":
        out += [f'<path d="M155 300 L280 300 L325 370 L300 475 L250 540 L175 500 L135 415 Z" fill="#dfe9cc" stroke="{COLORS["navy"]}" stroke-width="6"/>',
                f'<path d="M155 455 C190 400 230 480 290 380" fill="none" stroke="{COLORS["teal"]}" stroke-width="10"/>',
                f'<circle cx="190" cy="410" r="16" fill="{COLORS["gold"]}"/><circle cx="275" cy="392" r="16" fill="{COLORS["red"]}"/>',
                text(230,580,"MP: REGION + SECTORS",18,"700",COLORS["navy"],"middle")]
    elif kind=="irrigation":
        out += [f'<path d="M110 330 Q230 250 350 330 L350 385 H110 Z" fill="#b8d9ef" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<path d="M130 385 V510 H345" fill="none" stroke="{COLORS["blue"]}" stroke-width="15"/>',
                f'<path d="M190 430 V530 M255 430 V530 M320 430 V530" stroke="{COLORS["teal"]}" stroke-width="9"/>',
                f'<path d="M135 520 H345 M135 545 H345" stroke="#9b7a43" stroke-width="6"/>',
                text(230,300,"RESERVOIR",17,"700",COLORS["navy"],"middle"),text(230,585,"CANAL TO FIELD",18,"700",COLORS["navy"],"middle")]
    elif kind=="mandi":
        out += [f'<path d="M115 360 L230 290 L345 360 Z" fill="{COLORS["gold"]}" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<rect x="130" y="360" width="200" height="145" fill="{COLORS["white"]}" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<path d="M160 400 H300 M160 435 H300 M160 470 H260" stroke="{COLORS["teal"]}" stroke-width="8"/>',
                f'<path d="M145 530 H315" stroke="{COLORS["navy"]}" stroke-width="4"/>',
                text(230,570,"APMC PRICE SIGNAL",18,"700",COLORS["navy"],"middle")]
    elif kind=="tribal":
        out += [f'<path d="M130 485 Q145 350 165 485 M230 485 Q245 300 265 485 M300 485 Q315 375 335 485" stroke="#4c7752" stroke-width="16" fill="none"/>',
                f'<circle cx="155" cy="355" r="42" fill="#77a46a"/><circle cx="255" cy="305" r="48" fill="#56875a"/><circle cx="320" cy="378" r="40" fill="#7faa66"/>',
                f'<rect x="125" y="500" width="215" height="42" rx="10" fill="{COLORS["gold"]}"/>',
                text(230,575,"FOREST TO VALUE",18,"700",COLORS["navy"],"middle")]
    elif kind=="dbt":
        out += [f'<circle cx="230" cy="395" r="70" fill="{COLORS["gold"]}" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<circle cx="230" cy="355" r="23" fill="#f2c4a6" stroke="{COLORS["navy"]}" stroke-width="3"/>',
                f'<path d="M185 430 Q230 370 275 430 V455 H185 Z" fill={chr(34)+COLORS["teal"]+chr(34)}/>',
                f'<path d="M110 510 H350" stroke="{COLORS["blue"]}" stroke-width="8" marker-end="url(#arrow)"/>',
                text(230,565,"DIRECT TRANSFER",18,"700",COLORS["navy"],"middle")]
    elif kind=="budget":
        out += [f'<path d="M225 300 C150 300 135 370 155 415 C170 450 195 465 230 510 C265 465 290 450 305 415 C325 370 310 300 235 300 Z" fill="#e7b657" stroke="{COLORS["navy"]}" stroke-width="5"/>',
                f'<path d="M230 315 V480 M170 390 H290" stroke="{COLORS["white"]}" stroke-width="8"/>',
                f'<path d="M125 535 H335" stroke="{COLORS["teal"]}" stroke-width="8"/>',
                text(230,575,"PUBLIC RUPEE",18,"700",COLORS["navy"],"middle")]
    return "\n".join(out)

def make_svg(item):
    num,title,subtitle,kind,steps,cards,story,source=item
    w,h=1600,1120
    parts=[f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">Display {num}: {escape(title)}</title>
<desc id="desc">Infographic on {escape(subtitle)}. Includes a four-stage visual flow, four explanatory panels, an illustrative vector scene and source cautions.</desc>
<defs><marker id="arrow" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0 0 L12 6 L0 12 Z" fill="{COLORS['teal']}"/></marker></defs>
<rect width="1600" height="1120" fill="{COLORS['paper']}"/>
<rect x="0" y="0" width="1600" height="150" fill="{COLORS['navy']}"/>
<text x="62" y="45" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="700" fill="#9fd7d1">VOLUME 4  |  DISPLAY {num}</text>
<text x="62" y="91" font-family="Arial, Helvetica, sans-serif" font-size="34" font-weight="700" fill="white">{escape(title)}</text>
<text x="62" y="126" font-family="Arial, Helvetica, sans-serif" font-size="20" fill="#e4edf3">{escape(subtitle)}</text>
''']
    # four stage horizontal process ribbon
    x0=68; gap=26; boxw=350; yy=174; bh=82
    for i,lab in enumerate(steps):
        x=x0+i*(boxw+gap)
        parts.append(f'<rect x="{x}" y="{yy}" width="{boxw}" height="{bh}" rx="18" fill="{COLORS["white"]}" stroke="{COLORS["teal"]}" stroke-width="3"/>')
        parts.append(f'<circle cx="{x+34}" cy="{yy+41}" r="22" fill="{COLORS["teal"]}"/>')
        parts.append(text(x+34,yy+48,str(i+1),19,"700",COLORS["white"],"middle"))
        parts.append(text(x+72,yy+49,lab,19,"700",COLORS["navy"]))
        if i<3:
            parts.append(f'<path d="M{x+boxw+4} {yy+41} H{x+boxw+gap-5}" stroke="{COLORS["teal"]}" stroke-width="5" marker-end="url(#arrow)"/>')
    # visual scene + context
    parts.append(draw_icon(kind))
    parts.append(text(233,680,"VISUAL MODEL",18,"700",COLORS["teal"],"middle"))
    # four text cards, 2 columns right of illustration
    positions=[(430,285),(1005,285),(430,565),(1005,565)]
    for i,((head,body),(x,y)) in enumerate(zip(cards,positions),1):
        parts.append(card(x,y,530,250,head,body,i))
    # story strip across bottom
    parts.append(f'<rect x="68" y="855" width="1467" height="105" rx="18" fill="#fff2d6" stroke="{COLORS["gold"]}" stroke-width="2"/>')
    parts.append(text(94,888,"REAL-WORLD STORY",18,"700",COLORS["navy"]))
    for j,line in enumerate(wrap(story,135)[:2]):
        parts.append(text(94,920+j*25,line,17,"400",COLORS["ink"]))
    parts.append(f'<rect x="68" y="978" width="1467" height="85" rx="14" fill="#e9eef2"/>')
    parts.append(text(92,1010,"SOURCE AND CAUTION",16,"700",COLORS["navy"]))
    for j,line in enumerate(wrap(source,145)[:2]):
        parts.append(text(92,1037+j*23,line,15,"400",COLORS["muted"]))
    parts.append(text(1533,1092,"Static print-ready SVG | Verify the latest official series before quoting figures",13,"400",COLORS["muted"],"end"))
    parts.append('</svg>')
    return "\n".join(parts)

for item in DATA:
    num=item[0]
    name={"13":"industrial-disinvestment","14":"infrastructure-logistics","15":"services-gig-work","16":"external-sector-bop-forex","17":"mp-macroeconomic-profile","18":"mp-agriculture-irrigation","19":"mp-mandi-bhavantar","20":"mp-industrial-corridors-odop","21":"mp-tribal-rural-mfp-pesa","22":"mp-welfare-dbt-ladli-behna","23":"mp-state-finance-budget"}[num]
    (OUT/f"display-{num}-{name}.svg").write_text(make_svg(item), encoding="utf-8")
print(f"Wrote {len(DATA)} SVG infographics to {OUT}")
