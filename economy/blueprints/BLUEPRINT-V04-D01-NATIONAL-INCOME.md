# Blueprint V04 D01: National Income Aggregates

**Volume:** Volume 4, Indian and Madhya Pradesh Economy
**Display:** D01, National Income Aggregates
**Issued by:** Auditor 2 under the Chief Architect blueprint directive
**Audited Kilo base:** `c03b93e20dc969a8e979b72320db93b320ca93e9`
**Build file ordered by the Chief sprint:** `economy/book/src/01-national-income-aggregates.html`
**Status of the Kilo draft at `c03b93e`:** returned draft, not accepted

## 1. Controlling alignment note

This blueprint gives Kilo Code the complete teaching design for the Chief sprint Display 01. It does not erase the older Architecture 06 ledger by silence. The live SpecKit ledger still names `SKU-CH01` as Economic Reasoning and expects `economy/book/src/01-economic-reasoning.html`, while `SKU-CH02` expects `economy/book/src/02-national-income.html`. A formal registry and checker amendment is therefore required before Kilo may claim `SKU-CH01` or `SKU-CH02` closure for the Chief sprint filenames.

Until that control amendment is issued, use these labels exactly:

| Layer | Required label |
| --- | --- |
| Chief sprint output | D01 National Income Aggregates |
| Present Kilo file | `economy/book/src/01-national-income-aggregates.html` |
| Architecture 06 overlap | Most stations correspond to the former Display 02 national income sequence |
| Audit status | `IN_DRAFT`, `RETURNED_NOT_READY`, not `ACCEPTED`, not `FINAL` |
| Displaced Economic Reasoning | Scarcity, demand and supply, elasticity and market failure are not deleted from the book. They require a formal home in the architecture amendment. The circular flow is taught here as the accounting entry point. |

## 2. Non-negotiable build rules

1. The book surface is static HTML with `@media print` CSS and a PDF proof. No JavaScript runtime logic or dynamic DOM interaction may carry teaching content.
2. The current National Accounts teaching base is **2022-23**. The 2011-12 series is a legacy benchmark and an examination trap, not the current base.
3. Every official value must come from a deposited official release with title, publisher, release date, period, geography, unit, price basis, release status, file hash and exact table or page locator.
4. Until the official pack is deposited, every missing current figure must read `[DATA: FY24-25 PENDING]` or name the exact missing series and period. A placeholder cannot support a conclusion, ranking, trend or answer key.
5. Teaching examples in this blueprint use invented teaching units. Kilo must label them as worked teaching examples and must never present them as NSO or Madhya Pradesh data.
6. Raster images must contain no letters, numbers, logos, watermarks or baked labels. Every label listed in an image prompt is an SVG or HTML overlay added after generation.
7. Each finished station must stay within 650 words, use sentences of 45 words or fewer, use the formal register, and carry a table or structured list, a worked mechanism, a fact or trap panel, Prelims precision, Mains use, Hindi support and a source register.
8. SVG text must remain legible at the 739 px reading measure. In a 1200 unit viewBox, ordinary labels should normally be 20 units or larger.

## 3. Syllabus lock and candidate outcomes

The exact MPPSC paper, unit and line must be copied from the deposited governing syllabus before the chapter can be accepted. Do not invent the line in the HTML. The blueprint maps the subject as follows:

| Examination use | Mapping to lock before press |
| --- | --- |
| MPPSC Prelims | Indian Economy and Madhya Pradesh Economy: national income concepts, State income, current official data |
| MPPSC Mains | Indian Economy and Madhya Pradesh Economy: measurement, growth quality, State comparison and data limits |
| UPSC Prelims | Indian Economy: national income aggregates, base year, deflator, GVA and GDP |
| UPSC Mains GS III | Indian Economy: growth measurement, informal economy, statistical revisions and inclusive growth limits |

After studying the finished display, the candidate must be able to:

1. Build GDP by production, income and expenditure without double counting.
2. Convert between GDP, GVA, NDP, GNP, NNP and per capita income.
3. Move between market price, basic price and factor cost without mixing product taxes with production taxes.
4. Convert nominal GDP to real GDP and interpret the GDP deflator.
5. Explain why informal activity, base revision and estimate vintage change the meaning of a growth number.
6. Compare Madhya Pradesh GSDP with national GDP only on the same period, price basis and release vintage.

## 4. Six station architecture

| Station | Teaching question | Data form | Core carrier | Worked product |
| --- | --- | --- | --- | --- |
| E01-S1 | What has the economy produced, earned and spent? | Circular flow and three accounting approaches | SVG D01-A and SVG D01-B | Wheat to flour to bread value added account |
| E01-S2 | How do depreciation, residence, taxes and population change the headline? | Identity bridge | SVG D01-C | GDP at market price to GVA at factor cost |
| E01-S3 | How much growth is volume and how much is price? | Nominal value, constant price value and implicit deflator | SVG D01-D | Nominal GDP, real GDP and deflator calculation |
| E01-S4 | What part of production is hard to observe? | Formal records, household and enterprise surveys, indicators | Measurement matrix | Formal and informal estimation audit |
| E01-S5 | Why does the same year receive several official numbers? | Advance, provisional, first revised and later revised vintages | SVG D01-E | Vintage comparison table |
| E01-S6 | How should a district officer read Madhya Pradesh income? | State and district accounts | SVG D01-E and MP comparison table | Same basis GSDP comparison |

## 5. Raw executable SVG suite

Kilo may embed these blocks directly, but must preserve their facts, reading order, accessible title and print contrast. A decorative redraw that changes an accounting sign is a content defect.

### SVG D01-A: Circular flow and the three doors into GDP

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d01a-title d01a-desc">
  <title id="d01a-title">Circular flow and the three approaches to GDP</title>
  <desc id="d01a-desc">Households, firms, government, financial institutions and the rest of the world exchange goods, services, income and expenditure. Production, income and expenditure approaches measure the same aggregate.</desc>
  <defs>
    <marker id="d01a-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d01a-title { font: 700 34px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d01a-node { font: 700 24px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d01a-small { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d01a-box { fill: #FFFFFF; stroke: #12355B; stroke-width: 3; }
      .d01a-flow { stroke: #12355B; stroke-width: 4; fill: none; marker-end: url(#d01a-arrow); }
      .d01a-money { stroke: #0E7C7B; stroke-width: 4; fill: none; marker-end: url(#d01a-arrow); }
      .d01a-door { font: 700 22px Arial, Helvetica, sans-serif; fill: #12355B; text-anchor: middle; }
    </style>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="52" text-anchor="middle" class="d01a-title">One Economy, Three Measurement Doors</text>
  <rect x="80" y="120" width="250" height="105" rx="18" fill="#12355B"/>
  <text x="205" y="164" class="d01a-node">HOUSEHOLDS</text>
  <text x="205" y="198" class="d01a-small" style="fill:#FFFFFF">labour and spending</text>
  <rect x="475" y="90" width="250" height="105" rx="18" fill="#0E7C7B"/>
  <text x="600" y="134" class="d01a-node">FIRMS</text>
  <text x="600" y="168" class="d01a-small" style="fill:#FFFFFF">output and value added</text>
  <rect x="870" y="120" width="250" height="105" rx="18" fill="#B45309"/>
  <text x="995" y="164" class="d01a-node">GOVERNMENT</text>
  <text x="995" y="198" class="d01a-small" style="fill:#FFFFFF">tax, spend, transfer</text>
  <rect x="250" y="300" width="280" height="95" rx="18" fill="#334155"/>
  <text x="390" y="340" class="d01a-node">FINANCIAL SYSTEM</text>
  <text x="390" y="371" class="d01a-small" style="fill:#FFFFFF">savings to investment</text>
  <rect x="670" y="300" width="280" height="95" rx="18" fill="#7C2D12"/>
  <text x="810" y="340" class="d01a-node">REST OF WORLD</text>
  <text x="810" y="371" class="d01a-small" style="fill:#FFFFFF">exports and imports</text>
  <path d="M 330 150 C 385 120, 420 120, 468 132" class="d01a-flow"/>
  <path d="M 468 175 C 420 205, 385 205, 337 190" class="d01a-money"/>
  <path d="M 730 140 C 790 135, 820 140, 863 155" class="d01a-flow"/>
  <path d="M 863 190 C 815 205, 780 198, 732 178" class="d01a-money"/>
  <path d="M 480 395 C 520 335, 545 270, 565 202" class="d01a-money"/>
  <path d="M 700 300 C 660 255, 645 225, 638 200" class="d01a-flow"/>
  <text x="398" y="112" class="d01a-small">factor services</text>
  <text x="398" y="225" class="d01a-small">goods and services</text>
  <text x="798" y="118" class="d01a-small">public purchases</text>
  <text x="798" y="228" class="d01a-small">taxes and fees</text>
  <rect x="70" y="475" width="320" height="120" rx="16" class="d01a-box"/>
  <text x="230" y="520" class="d01a-door">PRODUCTION</text>
  <text x="230" y="553" class="d01a-small">sum of value added</text>
  <rect x="440" y="475" width="320" height="120" rx="16" class="d01a-box"/>
  <text x="600" y="520" class="d01a-door">INCOME</text>
  <text x="600" y="553" class="d01a-small">wages, rent, interest, profit</text>
  <rect x="810" y="475" width="320" height="120" rx="16" class="d01a-box"/>
  <text x="970" y="520" class="d01a-door">EXPENDITURE</text>
  <text x="970" y="553" class="d01a-small">C + I + G + (X - M)</text>
  <path d="M 230 475 L 410 405" class="d01a-flow"/>
  <path d="M 600 475 L 600 405" class="d01a-flow"/>
  <path d="M 970 475 L 835 402" class="d01a-flow"/>
  <text x="600" y="638" class="d01a-small">The three approaches should agree in concept. Published estimates may show a statistical discrepancy.</text>
</svg>
```

### SVG D01-B: Value added prevents double counting

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d01b-title d01b-desc">
  <title id="d01b-title">Value added in a wheat flour bread chain</title>
  <desc id="d01b-desc">A farmer, miller, baker and retailer each add value. GDP counts the final value once, or the sum of value added at each stage.</desc>
  <defs>
    <marker id="d01b-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d01b-title { font: 700 34px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d01b-head { font: 700 23px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d01b-cell { font: 400 22px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d01b-stage { font: 700 24px Arial, Helvetica, sans-serif; fill: #12355B; text-anchor: middle; }
      .d01b-note { font: 700 24px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
      .d01b-arrow { stroke: #12355B; stroke-width: 4; marker-end: url(#d01b-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="52" text-anchor="middle" class="d01b-title">Count Value Added, Not Every Sale Again</text>
  <rect x="60" y="100" width="240" height="120" rx="16" fill="#E0F2FE" stroke="#12355B" stroke-width="3"/>
  <rect x="350" y="100" width="240" height="120" rx="16" fill="#CCFBF1" stroke="#0E7C7B" stroke-width="3"/>
  <rect x="640" y="100" width="240" height="120" rx="16" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <rect x="930" y="100" width="210" height="120" rx="16" fill="#FCE7F3" stroke="#9D174D" stroke-width="3"/>
  <text x="180" y="143" class="d01b-stage">FARMER</text>
  <text x="180" y="179" class="d01b-cell">wheat sold for 100</text>
  <text x="470" y="143" class="d01b-stage">MILLER</text>
  <text x="470" y="179" class="d01b-cell">flour sold for 160</text>
  <text x="760" y="143" class="d01b-stage">BAKER</text>
  <text x="760" y="179" class="d01b-cell">bread sold for 240</text>
  <text x="1035" y="143" class="d01b-stage">RETAILER</text>
  <text x="1035" y="179" class="d01b-cell">final sale 280</text>
  <line x1="305" y1="160" x2="342" y2="160" class="d01b-arrow"/>
  <line x1="595" y1="160" x2="632" y2="160" class="d01b-arrow"/>
  <line x1="885" y1="160" x2="922" y2="160" class="d01b-arrow"/>
  <rect x="60" y="275" width="1080" height="58" fill="#12355B"/>
  <text x="180" y="313" class="d01b-head">STAGE</text>
  <text x="420" y="313" class="d01b-head">OUTPUT VALUE</text>
  <text x="660" y="313" class="d01b-head">INTERMEDIATE INPUT</text>
  <text x="930" y="313" class="d01b-head">VALUE ADDED</text>
  <rect x="60" y="333" width="1080" height="48" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="180" y="366" class="d01b-cell">Farmer</text><text x="420" y="366" class="d01b-cell">100</text><text x="660" y="366" class="d01b-cell">0 in this example</text><text x="930" y="366" class="d01b-cell">100</text>
  <rect x="60" y="381" width="1080" height="48" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="180" y="414" class="d01b-cell">Miller</text><text x="420" y="414" class="d01b-cell">160</text><text x="660" y="414" class="d01b-cell">100</text><text x="930" y="414" class="d01b-cell">60</text>
  <rect x="60" y="429" width="1080" height="48" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="180" y="462" class="d01b-cell">Baker</text><text x="420" y="462" class="d01b-cell">240</text><text x="660" y="462" class="d01b-cell">160</text><text x="930" y="462" class="d01b-cell">80</text>
  <rect x="60" y="477" width="1080" height="48" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="180" y="510" class="d01b-cell">Retailer</text><text x="420" y="510" class="d01b-cell">280</text><text x="660" y="510" class="d01b-cell">240</text><text x="930" y="510" class="d01b-cell">40</text>
  <text x="600" y="575" class="d01b-note">100 + 60 + 80 + 40 = 280, the final expenditure value</text>
  <text x="600" y="620" class="d01b-cell">Adding 100 + 160 + 240 + 280 would count the same wheat several times.</text>
</svg>
```

### SVG D01-C: Aggregate bridge from GDP to per capita income

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d01c-title d01c-desc">
  <title id="d01c-title">Bridge between GDP, GVA, national income and per capita income</title>
  <desc id="d01c-desc">GDP at market prices converts to GVA at basic prices and factor cost, then through depreciation and net factor income from abroad to national and per capita measures.</desc>
  <defs>
    <marker id="d01c-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d01c-title { font: 700 33px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d01c-main { font: 700 24px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d01c-op { font: 700 20px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
      .d01c-small { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d01c-line { stroke: #12355B; stroke-width: 4; marker-end: url(#d01c-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="50" text-anchor="middle" class="d01c-title">The Aggregate Bridge: Price, Capital, Residence, People</text>
  <rect x="55" y="115" width="235" height="110" rx="16" fill="#12355B"/>
  <text x="172" y="158" class="d01c-main">GDP</text>
  <text x="172" y="191" class="d01c-small" style="fill:#FFFFFF">market prices</text>
  <rect x="355" y="115" width="235" height="110" rx="16" fill="#0E7C7B"/>
  <text x="472" y="158" class="d01c-main">GVA</text>
  <text x="472" y="191" class="d01c-small" style="fill:#FFFFFF">basic prices</text>
  <rect x="655" y="115" width="235" height="110" rx="16" fill="#B45309"/>
  <text x="772" y="158" class="d01c-main">GVA</text>
  <text x="772" y="191" class="d01c-small" style="fill:#FFFFFF">factor cost, legacy</text>
  <rect x="940" y="115" width="205" height="110" rx="16" fill="#334155"/>
  <text x="1042" y="158" class="d01c-main">CHECK</text>
  <text x="1042" y="191" class="d01c-small" style="fill:#FFFFFF">same valuation</text>
  <line x1="292" y1="170" x2="348" y2="170" class="d01c-line"/>
  <line x1="592" y1="170" x2="648" y2="170" class="d01c-line"/>
  <text x="320" y="105" class="d01c-op">subtract product taxes</text>
  <text x="320" y="252" class="d01c-op">add product subsidies</text>
  <text x="620" y="105" class="d01c-op">subtract other production taxes</text>
  <text x="620" y="252" class="d01c-op">add other production subsidies</text>
  <rect x="55" y="330" width="235" height="110" rx="16" fill="#12355B"/>
  <text x="172" y="373" class="d01c-main">GDP</text>
  <text x="172" y="406" class="d01c-small" style="fill:#FFFFFF">chosen price basis</text>
  <rect x="355" y="330" width="235" height="110" rx="16" fill="#0E7C7B"/>
  <text x="472" y="373" class="d01c-main">NDP</text>
  <text x="472" y="406" class="d01c-small" style="fill:#FFFFFF">after depreciation</text>
  <rect x="655" y="330" width="235" height="110" rx="16" fill="#B45309"/>
  <text x="772" y="373" class="d01c-main">NNP</text>
  <text x="772" y="406" class="d01c-small" style="fill:#FFFFFF">resident concept</text>
  <rect x="940" y="330" width="205" height="110" rx="16" fill="#7C2D12"/>
  <text x="1042" y="366" class="d01c-main">PER CAPITA</text>
  <text x="1042" y="399" class="d01c-small" style="fill:#FFFFFF">divide by population</text>
  <line x1="292" y1="385" x2="348" y2="385" class="d01c-line"/>
  <line x1="592" y1="385" x2="648" y2="385" class="d01c-line"/>
  <line x1="892" y1="385" x2="933" y2="385" class="d01c-line"/>
  <text x="320" y="318" class="d01c-op">minus depreciation</text>
  <text x="620" y="318" class="d01c-op">plus net factor income from abroad</text>
  <text x="920" y="318" class="d01c-op">average only</text>
  <rect x="105" y="510" width="990" height="92" rx="16" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <text x="600" y="548" class="d01c-op">Trap: never change price basis, territory and population in one silent step.</text>
  <text x="600" y="580" class="d01c-small">Name each bridge item before comparing two published aggregates.</text>
</svg>
```

### SVG D01-D: Nominal growth split into volume and prices

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d01d-title d01d-desc">
  <title id="d01d-title">Nominal GDP, real GDP and the GDP deflator</title>
  <desc id="d01d-desc">Nominal GDP combines quantities and current prices. Real GDP values quantities at base prices. Their ratio gives the GDP deflator.</desc>
  <defs>
    <marker id="d01d-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d01d-title { font: 700 34px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d01d-big { font: 700 27px Arial, Helvetica, sans-serif; fill: #12355B; text-anchor: middle; }
      .d01d-small { font: 400 21px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d01d-formula { font: 700 25px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
      .d01d-line { stroke: #12355B; stroke-width: 4; marker-end: url(#d01d-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="52" text-anchor="middle" class="d01d-title">Separate More Output from Higher Prices</text>
  <rect x="60" y="105" width="315" height="155" rx="18" fill="#E0F2FE" stroke="#12355B" stroke-width="3"/>
  <text x="217" y="150" class="d01d-big">NOMINAL GDP</text>
  <text x="217" y="190" class="d01d-small">current quantities</text>
  <text x="217" y="222" class="d01d-small">at current prices</text>
  <rect x="443" y="105" width="315" height="155" rx="18" fill="#CCFBF1" stroke="#0E7C7B" stroke-width="3"/>
  <text x="600" y="150" class="d01d-big">REAL GDP</text>
  <text x="600" y="190" class="d01d-small">current quantities</text>
  <text x="600" y="222" class="d01d-small">at base year prices</text>
  <rect x="826" y="105" width="315" height="155" rx="18" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <text x="983" y="150" class="d01d-big">GDP DEFLATOR</text>
  <text x="983" y="190" class="d01d-small">implicit price level</text>
  <text x="983" y="222" class="d01d-small">for domestic output</text>
  <line x1="380" y1="182" x2="435" y2="182" class="d01d-line"/>
  <line x1="763" y1="182" x2="818" y2="182" class="d01d-line"/>
  <rect x="150" y="320" width="900" height="105" rx="18" fill="#FFFFFF" stroke="#7C2D12" stroke-width="3"/>
  <text x="600" y="363" class="d01d-formula">Deflator = Nominal GDP / Real GDP x 100</text>
  <text x="600" y="398" class="d01d-small">Teaching example only: 1320 / 1100 x 100 = 120</text>
  <rect x="85" y="475" width="300" height="105" rx="16" fill="#F8FAFC" stroke="#64748B" stroke-width="3"/>
  <text x="235" y="516" class="d01d-big">2004-05</text>
  <text x="235" y="549" class="d01d-small">older teaching base</text>
  <rect x="450" y="475" width="300" height="105" rx="16" fill="#F8FAFC" stroke="#64748B" stroke-width="3"/>
  <text x="600" y="516" class="d01d-big">2011-12</text>
  <text x="600" y="549" class="d01d-small">legacy benchmark</text>
  <rect x="815" y="475" width="300" height="105" rx="16" fill="#DCFCE7" stroke="#15803D" stroke-width="4"/>
  <text x="965" y="516" class="d01d-big">2022-23</text>
  <text x="965" y="549" class="d01d-small">current teaching base</text>
  <line x1="390" y1="528" x2="442" y2="528" class="d01d-line"/>
  <line x1="755" y1="528" x2="807" y2="528" class="d01d-line"/>
  <text x="600" y="632" class="d01d-small">A base revision changes valuation and coverage. It does not create factories or harvests by itself.</text>
</svg>
```

### SVG D01-E: Estimate vintages and the Madhya Pradesh reading rule

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d01e-title d01e-desc">
  <title id="d01e-title">National accounts estimate vintages and State comparison rule</title>
  <desc id="d01e-desc">Advance, provisional and revised estimates use increasing information. Madhya Pradesh GSDP must be compared with national GDP on the same period, price basis and release vintage.</desc>
  <defs>
    <marker id="d01e-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d01e-title { font: 700 33px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d01e-stage { font: 700 23px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d01e-small { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d01e-rule { font: 700 22px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
      .d01e-line { stroke: #12355B; stroke-width: 4; marker-end: url(#d01e-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="50" text-anchor="middle" class="d01e-title">Every Growth Number Has a Vintage</text>
  <rect x="55" y="115" width="245" height="150" rx="18" fill="#64748B"/>
  <text x="177" y="158" class="d01e-stage">ADVANCE</text>
  <text x="177" y="195" class="d01e-small" style="fill:#FFFFFF">part year indicators</text>
  <text x="177" y="227" class="d01e-small" style="fill:#FFFFFF">budget preparation</text>
  <rect x="345" y="115" width="245" height="150" rx="18" fill="#0E7C7B"/>
  <text x="467" y="158" class="d01e-stage">PROVISIONAL</text>
  <text x="467" y="195" class="d01e-small" style="fill:#FFFFFF">more annual data</text>
  <text x="467" y="227" class="d01e-small" style="fill:#FFFFFF">still incomplete</text>
  <rect x="635" y="115" width="245" height="150" rx="18" fill="#B45309"/>
  <text x="757" y="158" class="d01e-stage">FIRST REVISED</text>
  <text x="757" y="195" class="d01e-small" style="fill:#FFFFFF">audited and survey data</text>
  <text x="757" y="227" class="d01e-small" style="fill:#FFFFFF">benchmark correction</text>
  <rect x="925" y="115" width="220" height="150" rx="18" fill="#12355B"/>
  <text x="1035" y="158" class="d01e-stage">LATER REVISED</text>
  <text x="1035" y="195" class="d01e-small" style="fill:#FFFFFF">fuller source set</text>
  <text x="1035" y="227" class="d01e-small" style="fill:#FFFFFF">new base possible</text>
  <line x1="303" y1="190" x2="338" y2="190" class="d01e-line"/>
  <line x1="593" y1="190" x2="628" y2="190" class="d01e-line"/>
  <line x1="883" y1="190" x2="918" y2="190" class="d01e-line"/>
  <text x="600" y="310" class="d01e-small">Information rises and uncertainty normally falls from left to right.</text>
  <rect x="80" y="355" width="470" height="150" rx="18" fill="#E0F2FE" stroke="#12355B" stroke-width="3"/>
  <text x="315" y="400" class="d01e-stage" style="fill:#12355B">INDIA GDP</text>
  <text x="315" y="438" class="d01e-small">period, prices, base, vintage</text>
  <text x="315" y="469" class="d01e-small">official table locator required</text>
  <rect x="650" y="355" width="470" height="150" rx="18" fill="#DCFCE7" stroke="#15803D" stroke-width="3"/>
  <text x="885" y="400" class="d01e-stage" style="fill:#14532D">MADHYA PRADESH GSDP</text>
  <text x="885" y="438" class="d01e-small">same period, prices, base, vintage</text>
  <text x="885" y="469" class="d01e-small">State table locator required</text>
  <text x="600" y="438" class="d01e-rule">COMPARE</text>
  <line x1="555" y1="430" x2="642" y2="430" class="d01e-line"/>
  <rect x="150" y="540" width="900" height="86" rx="16" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <text x="600" y="575" class="d01e-rule">Do not compare an advance State figure with a revised national figure</text>
  <text x="600" y="605" class="d01e-rule">and call the gap performance.</text>
</svg>
```

## 6. Comprehensive image generation prompts

The generated raster is a scene plate only. The words below are overlay labels to typeset in SVG or HTML after generation. This preserves the zero typography rule for raster art.

**Production prompt register note, 3 November 2026:** The aspect partitioned packs under `economy/assets/prompts/` are the current Sprint 1 prompt specification registers. The four D01 prompt blocks in this section remain design history and source scenes for those registers. Where wording, container, aspect ratio or release status differs, the controlled asset ledger and the aspect partitioned pack govern. A generated candidate remains unserved until D1 evidence, D2 route confirmation, SVG overlay completion and Auditor 2 proof close.

**Auditor 2 SVG prototype note, 3 November 2026:** Kilo Code should start from the reviewed standalone files indexed in `economy/assets/generated/prototypes/README.md`, not by copying the fenced design blocks in this blueprint without review. The D01 blocks required geometry corrections after labelled rendering. The formal review is `economy/assets/SVG-PROTOTYPE-REVIEW-D01-D02-01.md`.

### Image D01-I1: District value added investigation, 16:9

**Exact visual composition and focal points:** A wide editorial scene moves left to right from a Madhya Pradesh wheat field and a farmer loading sacks, to a small flour mill with visible machinery, to a bakery worktable, to a neighbourhood shop counter. A district statistics team in the foreground carries blank clipboards and follows the same sacks through each stage. The visual path is one continuous production chain. No person looks at the camera.

**Overlay labels to typeset after generation, verbatim:** `FARM OUTPUT`, `INTERMEDIATE INPUT`, `VALUE ADDED AT THE MILL`, `VALUE ADDED AT THE BAKERY`, `FINAL EXPENDITURE`, `COUNT EACH RUPEE OF NEW VALUE ONCE`.

**Colour palette and typography:** Deep navy, teal, warm amber and clean white overlays. Use Arial or Helvetica Bold for overlay labels, minimum 20 px at final reading size, with dark text on white chips.

**Copy ready image prompt:**

```text
Editorial textbook plate, high contrast semi flat vector illustration, a continuous left to right production journey in Madhya Pradesh: wheat field and farmer with grain sacks, small flour mill with rollers and sacks, bakery workers shaping loaves, small retail counter serving a customer, district statistics team walking in the foreground with completely blank clipboards, clear visual separation between four production stages, realistic Indian work clothing and tools, bright daylight, deep navy teal and warm amber palette, clean white negative space at the top for later overlay labels, no text, no letters, no numbers, no logos, no watermark, no readable signs, no baked typography, print safe, 300 DPI --ar 16:9
```

### Image D01-I2: National accounts control room, 16:9

**Exact visual composition and focal points:** Three large blank panels meet at a central circular chart table. The left panel shows factory, farm and service icons without words. The centre panel shows people receiving payment tokens. The right panel shows household, investment, government and trade objects. Statisticians reconcile the panels at one table.

**Overlay labels to typeset after generation, verbatim:** `PRODUCTION`, `INCOME`, `EXPENDITURE`, `STATISTICAL DISCREPANCY IS REPORTED, NOT HIDDEN`.

**Colour palette and typography:** Navy panels, teal highlights, amber warning chip. Overlay typography in Arial Bold, white on navy.

**Copy ready image prompt:**

```text
High contrast editorial infographic scene inside a national statistics control room, three large blank display panels converging on one circular reconciliation table, left panel with wordless farm factory and service pictograms, centre panel with workers and payment tokens, right panel with household basket, construction crane, public building and cargo ship pictograms, Indian statisticians comparing blank charts at the table, deep navy teal and amber palette, strong silhouettes, uncluttered upper margin, no text, no letters, no numbers, no logos, no watermark, no readable screens, print safe, 300 DPI --ar 16:9
```

### Image D01-I3: Madhya Pradesh district income field audit, 4:3

**Exact visual composition and focal points:** A district map table occupies the foreground, surrounded by crop sacks, a small workshop tool bench, a transport vehicle and a services desk. Field investigators point to blank district blocks while one officer checks production registers. The scene must show estimation from several imperfect sources.

**Overlay labels to typeset after generation, verbatim:** `DISTRICT OUTPUT`, `SURVEY EVIDENCE`, `ADMINISTRATIVE RECORDS`, `SAME BASE AND SAME VINTAGE BEFORE COMPARISON`.

**Colour palette and typography:** White background, navy line work, green fields, amber evidence markers. Overlay in Arial Bold with white chips.

**Copy ready image prompt:**

```text
Editorial textbook illustration of a Madhya Pradesh district income field audit, large blank district map on a table, crop sacks, small workshop tools, a delivery vehicle and a services counter arranged around the map, Indian field investigators and a district statistics officer comparing blank registers and survey forms, clear evidence trail composition, white background, deep navy green and amber palette, high contrast, no text, no letters, no numbers, no logos, no watermark, no readable map labels, print safe, 300 DPI --ar 4:3
```

### Image D01-I4: Estimate vintage ladder scene, 4:3

**Exact visual composition and focal points:** Four ascending desks receive progressively thicker blank evidence folders. The first desk has a small indicator board, the second has annual ledgers, the third has audited registers, and the fourth has a complete archive shelf. A single calendar shape remains blank.

**Overlay labels to typeset after generation, verbatim:** `ADVANCE`, `PROVISIONAL`, `FIRST REVISED`, `LATER REVISED`, `MORE SOURCE DATA, NOT A DIFFERENT ECONOMY`.

**Colour palette and typography:** Slate, teal, amber and navy progression. Overlay labels in Arial Bold on white chips.

**Copy ready image prompt:**

```text
Clean editorial vector scene of four ascending statistician desks, each desk receiving a thicker stack of completely blank evidence folders, first desk sparse, second with annual ledgers, third with audited registers, fourth beside a full archive shelf, one blank calendar shape in the background, slate teal amber and navy progression, high contrast, generous white space, no text, no letters, no numbers, no logos, no watermark, no readable documents, print safe, 300 DPI --ar 4:3
```

## 7. Empirical data and official series pack

| Series or document | Governing treatment in the book | Deposit required before acceptance | Present state |
| --- | --- | --- | --- |
| National Accounts Statistics | Base 2022-23 is the current teaching base. Show 2011-12 only as the legacy bridge. | NSO release and methodology, annual and quarterly tables, back series note | `[DATA: FY24-25 PENDING]` |
| First Advance, Second Advance, Provisional and Revised Estimates | Never merge vintages in one growth claim. | Release for the exact year and quarter used | `[DATA: NATIONAL ACCOUNTS VINTAGE PENDING]` |
| GDP and GVA by economic activity | State current price and constant price separately. | Official table with sector and subsector rows | `[DATA: FY24-25 PENDING]` |
| Expenditure components | Show PFCE, GFCE, GFCF, change in stocks, valuables, exports, imports and discrepancies. | Official expenditure table | `[DATA: FY24-25 PENDING]` |
| Madhya Pradesh GSDP and district income | Use State Directorate release on the same base and vintage rule. | State release, district table and method note | `[DATA: MP GSDP PENDING]` |
| Economic Survey and Budgets | Use for interpretation and fiscal context, not as a substitute for the statistical release. | Union and Madhya Pradesh documents for the cited year | Deposit before citation |

**Base year correction box for the finished chapter:** “Many older books use the 2011-12 National Accounts series. That series remains essential for reading older questions and spliced history. It is not the current teaching base. The current base recorded for this book is 2022-23, subject to the deposited NSO release placed in the source register.”

## 8. Mathematical formulations and worked examples

### 8.1 Production and value added

For producer `i`:

```text
Value added = Value of output - Intermediate consumption
GDP by production = Sum of gross value added + Taxes on products - Subsidies on products
```

Work through SVG D01-B in the prose. The candidate must say why the sum of every sale is wrong and why imports used as intermediate inputs require care in a full supply and use framework.

### 8.2 GDP at market price to GVA at factor cost

Use these identities in order. Keep product taxes separate from other taxes on production.

```text
GDP at market prices
= GVA at basic prices + Taxes on products - Subsidies on products

GVA at basic prices
= GVA at factor cost + Other taxes on production - Other subsidies on production

Therefore:
GVA at factor cost
= GDP at market prices
  - Taxes on products
  + Subsidies on products
  - Other taxes on production
  + Other subsidies on production
```

**Teaching example, not official data:** GDP at market prices is 1000 teaching units. Taxes on products are 110, subsidies on products are 20, other taxes on production are 15 and other subsidies on production are 5.

```text
GVA at basic prices = 1000 - 110 + 20 = 910
GVA at factor cost = 910 - 15 + 5 = 900
```

State the modern usage rule beside the result: current Indian headline presentation uses GVA at basic prices. Factor cost is retained because older books, older questions and long historical comparisons still use it.

### 8.3 Depreciation, residence and people

```text
NDP = GDP - Depreciation (consumption of fixed capital)
GNP = GDP + Net factor income from abroad
NNP = GNP - Depreciation
Per capita income = Chosen national income aggregate / Mid year population
```

**Teaching example, not official data:** GDP is 1000, depreciation is 90, net factor income from abroad is minus 25 and population is 50 teaching units.

```text
NDP = 1000 - 90 = 910
GNP = 1000 - 25 = 975
NNP = 975 - 90 = 885
Per capita NNP = 885 / 50 = 17.7 teaching units per person
```

The interpretation sentence is compulsory: a per capita average says nothing by itself about median income, distribution, unpaid care, environmental loss or public service quality.

### 8.4 Nominal GDP, real GDP and the deflator

```text
GDP deflator = Nominal GDP / Real GDP x 100
Real GDP = Nominal GDP / GDP deflator x 100
1 + nominal growth = (1 + real growth) x (1 + deflator inflation)
```

**Teaching example, not official data:** Nominal GDP is 1320 and real GDP is 1100.

```text
GDP deflator = 1320 / 1100 x 100 = 120
```

If nominal GDP grows by 10 percent and real GDP grows by 6 percent, exact deflator inflation is `1.10 / 1.06 - 1 = 3.77 percent`. The common subtraction shortcut gives about 4 percent and must be labelled an approximation.

### 8.5 Expenditure identity

```text
GDP at market prices = C + I + G + (X - M) + Statistical discrepancy where published
```

For India teaching, expand `C` into private final consumption expenditure, `G` into government final consumption expenditure, and investment into gross fixed capital formation, change in stocks and valuables. A candidate who omits stocks, valuables or discrepancy has reproduced a school identity, not the published table.

## 9. Historical timeline for the chapter sidebar

| Period | Milestone | Teaching point |
| --- | --- | --- |
| Late nineteenth and early twentieth century | Early Indian national income estimates were scholarly and politically contested. | Measurement began before a modern statistical state existed. |
| 1949 | National Income Committee under P. C. Mahalanobis recommended a systematic framework. | Concepts, coverage and data systems had to be built together. |
| 1951 onward | Central Statistical Organisation developed regular national accounts. | Administrative records and surveys became a permanent statistical pipeline. |
| 2015 | India moved to the 2011-12 series and foregrounded GVA at basic prices and GDP at market prices. | Older factor cost comparisons require a bridge. |
| 2019 | CSO and NSSO were merged into the National Statistical Office. | Institutional names in old books may be dated even when concepts remain valid. |
| 27 February 2026 | New National Accounts series on base 2022-23 was recorded in the project source position. | Deposit the release before the chapter uses its values. |
| December 2026 | Linked back series recorded as pending in the project source position. | Do not splice long runs without the official linking note. |

## 10. Station teaching sequence

### E01-S1: GDP and GVA by three approaches

Open with the district wheat chain. Define final output, intermediate consumption, resident unit and domestic territory. Build the production account, then show the same value as factor incomes and final expenditure. End with the discrepancy warning: conceptual equality does not mean three independently estimated tables will match to the last crore.

### E01-S2: The aggregate bridge

Teach one bridge item at a time. Depreciation answers capital wear. Net factor income from abroad answers residence. Product taxes and subsidies answer valuation. Population answers averaging. The most common examination error is to perform two conversions while naming only one.

### E01-S3: Nominal, real and deflator

Start with two baskets of quantities and prices. Show that nominal GDP can rise during falling output if prices rise enough. Then introduce base revision, chain linking in principle, and why growth rates from different bases are not placed side by side without a linked series.

### E01-S4: Formal, informal and unorganised measurement

Use a measurement matrix: company filings and tax records; government accounts; crop and livestock statistics; enterprise surveys; labour force surveys; indicators such as electricity, transport and credit. State the limit beside every source. A cash wage, own account enterprise and household production boundary problem must each receive one concrete example.

### E01-S5: Estimate vintages

Present one year through four release doors. The advance estimate is a forecast informed by part year indicators. The provisional estimate uses more complete annual information. Revised estimates absorb audited accounts, survey results and benchmark corrections. The candidate must cite the vintage in every current affairs note.

### E01-S6: Madhya Pradesh GSDP and district income

Move from the State total to sector and district evidence. Show why district income is an allocation and estimation exercise, not a direct count of every transaction. Close with a district officer checklist: period, base, current or constant price, release vintage, sector coverage, per capita denominator and data revision.

## 11. Fact check and examiner trap panel

| Claim heard in revision | Verdict | Correct treatment |
| --- | --- | --- |
| GDP is the sum of all sales. | False | GDP counts final output or the sum of value added. |
| GVA at factor cost is the modern headline aggregate. | Misleading | Current presentation foregrounds GVA at basic prices and GDP at market prices. |
| A higher nominal GDP growth rate always means faster real growth. | False | Price change must be removed through constant price measurement. |
| Per capita income is the income of the typical household. | False | It is a mean and is silent on distribution. |
| An advance estimate is the final official truth for the year. | False | It is an early vintage and may be revised. |
| State GSDP growth can be compared with any national GDP release. | False | Period, base, price basis and vintage must match. |

## 12. Mains answer suite

### 3 marker model: Distinguish GDP at market prices from GVA at basic prices

**Model answer:** GDP at market prices measures final domestic production valued at purchasers prices. GVA at basic prices measures value added receivable by producers before product taxes payable by purchasers are added. The bridge is: GDP at market prices equals total GVA at basic prices plus taxes on products minus subsidies on products. The two aggregates therefore describe the same production boundary at different valuation points. A comparison is valid only after the product tax and subsidy bridge is named.

**Diagram instruction:** Draw two boxes with one bridge bar labelled product taxes minus product subsidies.

### 5 marker model: Why do national income estimates get revised?

**Answer architecture:** Meaning of vintage; new source data; survey and audited account arrival; benchmark and base correction; effect on policy reading; conclusion.

**Model answer core:** National accounts are built from incomplete information that arrives at different speeds. Advance estimates use part year indicators because budgets and policy cannot wait for audited data. Provisional estimates add fuller production, trade, tax and government information. Later revisions absorb company accounts, enterprise and household surveys, crop finalisation and improved State data. Revisions can also follow a base year change, when weights, prices and coverage are updated. A revision is therefore not automatically evidence of manipulation. The responsible reading names the release vintage, compares growth on one linked basis and asks whether the revision changes level, growth, sector story or only classification.

**Diagram instruction:** Use SVG D01-E as a four step hand ladder.

### 11 marker model: Does GDP growth adequately measure economic progress in Madhya Pradesh? Discuss with measurement limits and better district evidence

**Introduction:** GDP and GSDP measure market and near market production inside a territory. They are indispensable for output, tax capacity and macroeconomic management, but they are not a welfare census.

**Body frame:**

1. What GSDP does well: production scale, sector shift, fiscal capacity and comparison through time on a linked base.
2. Price and base limits: nominal growth, deflator choice, district price differences and base revision.
3. Coverage limits: informal work, own account production, unpaid care boundary, environmental depletion and defensive expenditure.
4. Distribution limits: per capita mean against median household income, wage share, regional concentration and social group outcomes.
5. District evidence to add: employment quality, real wages, crop income, enterprise births, credit, electricity, learning, health, nutrition, water stress and migration.
6. Administrative use: triangulate GSDP with household surveys, tax and registration data, satellite and utility indicators, and field verification.

**Conclusion:** Treat GSDP as the production spine, not the final verdict. A district is progressing when rising output is matched by broader earnings, capabilities, ecological sustainability and public service access.

**Diagram instruction:** Draw a balance with GSDP on one side and jobs, distribution, capabilities and ecology on the other. The point is complementarity, not rejection of GSDP.

## 13. Prelims precision trap sheet: 10 model MCQs

These are original model questions, not previous year questions.

1. GDP at market prices is obtained from total GVA at basic prices by:
   - A. Adding depreciation
   - B. Adding taxes on products and subtracting subsidies on products
   - C. Adding net factor income from abroad
   - D. Dividing by population

2. Intermediate goods are excluded from final GDP mainly to:
   - A. Avoid taxation
   - B. Avoid double counting
   - C. Convert GDP to GNP
   - D. Remove price change

3. If nominal GDP is 1500 teaching units and the deflator is 125, real GDP is:
   - A. 1000
   - B. 1125
   - C. 1200
   - D. 1875

4. Negative net factor income from abroad implies:
   - A. GNP is greater than GDP
   - B. GNP is less than GDP
   - C. NDP must be negative
   - D. Per capita income must fall

5. Which bridge converts a gross aggregate into a net aggregate?
   - A. Population
   - B. Product subsidy
   - C. Depreciation
   - D. Exports

6. The factor cost bridge from GVA at basic prices requires attention to:
   - A. Other taxes and subsidies on production
   - B. Imports only
   - C. Household population
   - D. Foreign exchange reserves

7. Real GDP can fall while nominal GDP rises when:
   - A. Population falls
   - B. Prices rise faster than nominal output value
   - C. Depreciation is zero
   - D. Exports equal imports

8. Informal sector output estimation relies comparatively more on:
   - A. Stock exchange turnover alone
   - B. Enterprise and household surveys with indicators
   - C. Customs data alone
   - D. Currency printing data

9. An advance estimate is best described as:
   - A. A final audited account
   - B. An early estimate based on incomplete indicators
   - C. A population estimate
   - D. A price index

10. A valid Madhya Pradesh and India growth comparison requires:
    - A. Any two latest headlines
    - B. Same period, price basis, base and comparable vintage
    - C. Nominal State data and real national data
    - D. Per capita State data and total national data

| Question | Key | Trap exposed |
| ---: | --- | --- |
| 1 | B | Product taxes belong to the market price bridge. |
| 2 | B | Every sale is not new production. |
| 3 | C | Divide by 1.25, not by 125 as a whole number shortcut. |
| 4 | B | Residence adjustment can reduce national relative to domestic product. |
| 5 | C | Gross to net means consumption of fixed capital. |
| 6 | A | Product taxes and production taxes are different bridge items. |
| 7 | B | Nominal growth mixes price and volume. |
| 8 | B | Informal activity is not fully visible in formal filings. |
| 9 | B | Advance means early, not superior. |
| 10 | B | A growth gap is meaningless across unlike bases. |

## 14. Hindi term strip for verified glossary transfer

| English | Hindi teaching form to verify in the term ledger |
| --- | --- |
| Gross Domestic Product | Sakal Gharelu Utpad |
| Gross Value Added | Sakal Mulya Vardhan |
| Depreciation | Mulya Hras or Poonji Kshay, with one book form locked by the glossary |
| Net factor income from abroad | Videsh se Shuddh Sadhan Aay |
| Real GDP | Vastavik GDP |
| GDP deflator | GDP Apasphitak |
| Per capita income | Prati Vyakti Aay |

Kilo must not improvise transliteration in the HTML. Use the verified term ledger form and record any change as a glossary amendment.

## 15. Kilo build order and Auditor 2 acceptance gates

1. Deposit the official National Accounts and Madhya Pradesh GSDP packs.
2. Expand the present three station draft to all six stations in this blueprint.
3. Correct the base year passage. Remove every statement that treats 2011-12 as current.
4. Embed or faithfully refine SVG D01-A to D01-E. The present draft contains no SVG element.
5. Add the value added table, aggregate bridge table, vintage table and MP comparison table. The present draft contains no table.
6. Add worked calculations, fact panel, Prelims precision, Mains architecture, verified Hindi strip and source register with locators.
7. Produce desktop, phone and print PDF proofs. Check that no station loses content in print.
8. Run the number census and the scoped checker only after the architecture registry amendment names the correct file and stations.
9. Negative tests: remove one station anchor; place two official values under one number ID; replace a current base value with a 2011-12 value; omit the source locator. The checker or audit must fail each seeded defect.
10. Mark the unit no higher than `DEV_DONE`. Auditor 2 alone may accept after source opening, calculation sampling and print inspection.

**Auditor 2 disposition for `c03b93e`:** The draft is a useful three station start, but it is not a complete Display 01. It omits formal and informal measurement, estimate vintages and Madhya Pradesh income; carries no SVG or table; and retains a stale base year story. Build from this blueprint before any readiness claim.
