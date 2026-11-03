# Blueprint V04 D02: Price Indices and Macro Stability

**Volume:** Volume 4, Indian and Madhya Pradesh Economy
**Display:** D02, Price Indices and Macro Stability
**Issued by:** Auditor 2 under the Chief Architect blueprint directive
**Audited Kilo base:** `c03b93e20dc969a8e979b72320db93b320ca93e9`
**Build file ordered by the Chief sprint:** `economy/book/src/02-price-indices-and-macro-stability.html`
**Status of the Kilo draft at `c03b93e`:** returned draft, not accepted

## 1. Controlling alignment note

This blueprint supplies the complete teaching design for the Chief sprint Display 02. The live SpecKit ledger still names `SKU-CH02` as National Income and the Statistical State and expects `economy/book/src/02-national-income.html`. A formal registry and checker amendment is required before Kilo may claim `SKU-CH02` closure for the Chief sprint filename.

Use these labels until the amendment is issued:

| Layer | Required label |
| --- | --- |
| Chief sprint output | D02 Price Indices and Macro Stability |
| Present Kilo file | `economy/book/src/02-price-indices-and-macro-stability.html` |
| Architecture 06 overlap | Price measurement overlaps the former statistical state sequence and the later money and inflation sequence |
| Audit status | `IN_DRAFT`, `RETURNED_NOT_READY`, not `ACCEPTED`, not `FINAL` |

## 2. Non-negotiable build rules

1. The finished page is static HTML with `@media print` CSS and a PDF proof. Teaching content must not depend on JavaScript or dynamic DOM behaviour.
2. Current project source position: CPI base **2024 = 100**, IIP base **2022-23**, WPI and PPI base **2022-23**. The CPI 2012 series, the IIP 2011-12 series and the WPI 2011-12 series are legacy bridges, not current teaching bases.
3. Every index value, weight, inflation rate, repo rate and industrial growth rate requires a deposited official release with publisher, release date, reference period, geography, base, revision status, file hash and exact table locator.
4. Until deposit, use `[DATA: FY24-25 PENDING]` or an exact series and period marker. A pending marker cannot support a conclusion about disinflation, industrial momentum, real income or policy stance.
5. Do not use a textbook basket weight after a base revision without checking the new official basket and linking note.
6. Raster art must contain no letters, numbers, logos, watermarks or baked labels. All labels listed with an image prompt are SVG or HTML overlays added after generation.
7. Every station must contain a mechanism, one formula or measurement table, one Madhya Pradesh reading rule, one fact or trap item, Prelims precision, Mains use, verified Hindi terms and a source register.
8. SVG labels must remain legible at the 739 px measure. In a 1200 unit viewBox, ordinary labels should normally be 20 units or larger.

## 3. Syllabus lock and candidate outcomes

Copy the exact MPPSC paper, unit and syllabus line from the deposited governing syllabus before acceptance. The mapping to prepare is:

| Examination use | Mapping to lock before press |
| --- | --- |
| MPPSC Prelims | Inflation, price indices, industrial production, monetary policy and Madhya Pradesh price or industry evidence |
| MPPSC Mains | Inflation control, monetary and fiscal coordination, cost of living, industrial performance and State policy limits |
| UPSC Prelims | CPI, WPI, PPI, IIP, GDP deflator, inflation targeting and MPC |
| UPSC Mains GS III | Inflation management, monetary transmission, supply shocks, growth and price stability trade offs |

After the finished display, the candidate must be able to:

1. Explain how a price index is built from items, price collection, weights and a base period.
2. Distinguish CPI, WPI, PPI and the GDP deflator by population, basket, valuation and use.
3. Compute an index, inflation rate, group contribution and a rebased series.
4. Read IIP as a volume measure rather than a value or profit measure.
5. Explain flexible inflation targeting, the 4 percent target with a 2 to 6 percent tolerance band, and MPC accountability.
6. Trace monetary and fiscal transmission to demand, output and prices, including lags and supply shock limits.

## 4. Six station architecture

| Station | Teaching question | Data form | Core carrier | Worked product |
| --- | --- | --- | --- | --- |
| E02-S1 | Whose cost of living does CPI measure? | Household basket, item prices and group weights | SVG D02-A and SVG D02-B | Three item CPI calculation |
| E02-S2 | What do wholesale and producer prices reveal earlier or differently? | Bulk goods, producer output prices and input cost pressure | SVG D02-A comparison table | CPI, WPI, PPI and deflator distinction |
| E02-S3 | Is industry producing more volume? | Production relatives and sector weights | SVG D02-C | Simplified IIP contribution |
| E02-S4 | Which inflation should policy watch? | Headline, food, fuel, core and trimmed measures | SVG D02-D | Contribution and breadth reading |
| E02-S5 | What does the 4 percent target require? | CPI path against a tolerance band | SVG D02-D | Target band and failure test |
| E02-S6 | How do repo rates and budgets reach prices? | Interest, credit, exchange, asset, tax and spending channels | SVG D02-E | Transmission lag map and policy conflict case |

## 5. Raw executable SVG suite

Kilo may embed these blocks directly. Preserve signs, bases, basket populations and the distinction between a teaching example and an official observation.

### SVG D02-A: Four price lenses, four different questions

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d02a-title d02a-desc">
  <title id="d02a-title">Comparison of CPI, WPI, PPI and GDP deflator</title>
  <desc id="d02a-desc">CPI measures consumer prices, WPI measures wholesale goods prices, PPI measures producer output prices, and the GDP deflator measures prices of domestically produced final output.</desc>
  <defs>
    <style>
      .d02a-title { font: 700 34px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d02a-head { font: 700 25px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d02a-cell { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d02a-small { font: 700 20px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="52" text-anchor="middle" class="d02a-title">Four Price Lenses, Four Different Questions</text>
  <rect x="55" y="95" width="260" height="115" rx="18" fill="#12355B"/>
  <rect x="340" y="95" width="260" height="115" rx="18" fill="#0E7C7B"/>
  <rect x="625" y="95" width="260" height="115" rx="18" fill="#B45309"/>
  <rect x="910" y="95" width="235" height="115" rx="18" fill="#7C2D12"/>
  <text x="185" y="140" class="d02a-head">CPI</text>
  <text x="185" y="177" class="d02a-cell" style="fill:#FFFFFF">household cost</text>
  <text x="470" y="140" class="d02a-head">WPI</text>
  <text x="470" y="177" class="d02a-cell" style="fill:#FFFFFF">wholesale goods</text>
  <text x="755" y="140" class="d02a-head">PPI</text>
  <text x="755" y="177" class="d02a-cell" style="fill:#FFFFFF">producer output</text>
  <text x="1027" y="140" class="d02a-head">DEFLATOR</text>
  <text x="1027" y="177" class="d02a-cell" style="fill:#FFFFFF">domestic output</text>
  <rect x="55" y="235" width="260" height="125" fill="#EFF6FF" stroke="#BFDBFE"/>
  <rect x="340" y="235" width="260" height="125" fill="#F0FDF9" stroke="#99F6E4"/>
  <rect x="625" y="235" width="260" height="125" fill="#FFFBEB" stroke="#FDE68A"/>
  <rect x="910" y="235" width="235" height="125" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="185" y="275" class="d02a-cell">retail basket</text>
  <text x="185" y="305" class="d02a-cell">goods and services</text>
  <text x="185" y="335" class="d02a-cell">policy target lens</text>
  <text x="470" y="275" class="d02a-cell">bulk transaction</text>
  <text x="470" y="305" class="d02a-cell">goods pipeline</text>
  <text x="470" y="335" class="d02a-cell">input cost signal</text>
  <text x="755" y="275" class="d02a-cell">price received</text>
  <text x="755" y="305" class="d02a-cell">by producers</text>
  <text x="755" y="335" class="d02a-cell">margin pressure lens</text>
  <text x="1027" y="275" class="d02a-cell">implicit price</text>
  <text x="1027" y="305" class="d02a-cell">all final domestic</text>
  <text x="1027" y="335" class="d02a-cell">production scope</text>
  <rect x="55" y="390" width="260" height="105" fill="#FFFFFF" stroke="#CBD5E1"/>
  <rect x="340" y="390" width="260" height="105" fill="#FFFFFF" stroke="#CBD5E1"/>
  <rect x="625" y="390" width="260" height="105" fill="#FFFFFF" stroke="#CBD5E1"/>
  <rect x="910" y="390" width="235" height="105" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="185" y="430" class="d02a-cell">base 2024 = 100</text>
  <text x="185" y="462" class="d02a-cell">deposit new basket</text>
  <text x="470" y="430" class="d02a-cell">base 2022-23</text>
  <text x="470" y="462" class="d02a-cell">deposit linking note</text>
  <text x="755" y="430" class="d02a-cell">base 2022-23</text>
  <text x="755" y="462" class="d02a-cell">check scope each release</text>
  <text x="1027" y="430" class="d02a-cell">National Accounts</text>
  <text x="1027" y="462" class="d02a-cell">base 2022-23</text>
  <rect x="120" y="530" width="960" height="92" rx="16" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <text x="600" y="566" class="d02a-small">Never ask which index is true in the abstract.</text>
  <text x="600" y="597" class="d02a-small">Ask whose basket and which transaction it prices.</text>
</svg>
```

### SVG D02-B: Index machine with a three item basket

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d02b-title d02b-desc">
  <title id="d02b-title">Laspeyres price index calculation</title>
  <desc id="d02b-desc">A base basket is priced in the base period and again in the current period. The current cost divided by base cost, multiplied by 100, gives the index.</desc>
  <defs>
    <marker id="d02b-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d02b-title { font: 700 34px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d02b-head { font: 700 21px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d02b-cell { font: 400 21px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d02b-formula { font: 700 25px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
      .d02b-line { stroke: #12355B; stroke-width: 4; marker-end: url(#d02b-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="52" text-anchor="middle" class="d02b-title">The Index Machine: Same Basket, New Prices</text>
  <rect x="55" y="95" width="1090" height="56" fill="#12355B"/>
  <text x="180" y="132" class="d02b-head">ITEM</text>
  <text x="390" y="132" class="d02b-head">BASE QUANTITY</text>
  <text x="610" y="132" class="d02b-head">BASE PRICE</text>
  <text x="825" y="132" class="d02b-head">CURRENT PRICE</text>
  <text x="1025" y="132" class="d02b-head">CURRENT COST</text>
  <rect x="55" y="151" width="1090" height="52" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="180" y="186" class="d02b-cell">Rice</text><text x="390" y="186" class="d02b-cell">10</text><text x="610" y="186" class="d02b-cell">40</text><text x="825" y="186" class="d02b-cell">46</text><text x="1025" y="186" class="d02b-cell">460</text>
  <rect x="55" y="203" width="1090" height="52" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="180" y="238" class="d02b-cell">Milk</text><text x="390" y="238" class="d02b-cell">20</text><text x="610" y="238" class="d02b-cell">25</text><text x="825" y="238" class="d02b-cell">28</text><text x="1025" y="238" class="d02b-cell">560</text>
  <rect x="55" y="255" width="1090" height="52" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="180" y="290" class="d02b-cell">Bus travel</text><text x="390" y="290" class="d02b-cell">30</text><text x="610" y="290" class="d02b-cell">10</text><text x="825" y="290" class="d02b-cell">11</text><text x="1025" y="290" class="d02b-cell">330</text>
  <rect x="95" y="350" width="430" height="110" rx="18" fill="#E0F2FE" stroke="#12355B" stroke-width="3"/>
  <text x="310" y="392" class="d02b-formula">Base cost = 1200</text>
  <text x="310" y="427" class="d02b-cell">400 + 500 + 300</text>
  <rect x="675" y="350" width="430" height="110" rx="18" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <text x="890" y="392" class="d02b-formula">Current cost = 1350</text>
  <text x="890" y="427" class="d02b-cell">460 + 560 + 330</text>
  <line x1="530" y1="405" x2="668" y2="405" class="d02b-line"/>
  <rect x="190" y="505" width="820" height="95" rx="18" fill="#FFFFFF" stroke="#7C2D12" stroke-width="3"/>
  <text x="600" y="545" class="d02b-formula">Index = 1350 / 1200 x 100 = 112.5</text>
  <text x="600" y="578" class="d02b-cell">Price rise for this fixed basket = 12.5 percent. Teaching example only.</text>
</svg>
```

### SVG D02-C: IIP as a production volume pipeline

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d02c-title d02c-desc">
  <title id="d02c-title">Index of Industrial Production as a volume measure</title>
  <desc id="d02c-desc">Mining, manufacturing and electricity quantities are converted into production relatives, weighted and combined into IIP. Use based groups show where output enters demand.</desc>
  <defs>
    <marker id="d02c-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d02c-title { font: 700 34px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d02c-node { font: 700 23px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d02c-small { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d02c-chip { font: 700 19px Arial, Helvetica, sans-serif; fill: #12355B; text-anchor: middle; }
      .d02c-line { stroke: #12355B; stroke-width: 4; fill: none; marker-end: url(#d02c-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="52" text-anchor="middle" class="d02c-title">IIP Counts Volume, Not Price or Profit</text>
  <rect x="70" y="110" width="300" height="105" rx="18" fill="#334155"/>
  <text x="220" y="150" class="d02c-node">MINING</text>
  <text x="220" y="184" class="d02c-small" style="fill:#FFFFFF">quantity extracted</text>
  <rect x="450" y="110" width="300" height="105" rx="18" fill="#0E7C7B"/>
  <text x="600" y="150" class="d02c-node">MANUFACTURING</text>
  <text x="600" y="184" class="d02c-small" style="fill:#FFFFFF">factory output volume</text>
  <rect x="830" y="110" width="300" height="105" rx="18" fill="#B45309"/>
  <text x="980" y="150" class="d02c-node">ELECTRICITY</text>
  <text x="980" y="184" class="d02c-small" style="fill:#FFFFFF">generation volume</text>
  <path d="M 220 220 C 260 285, 390 315, 525 335" class="d02c-line"/>
  <path d="M 600 220 L 600 325" class="d02c-line"/>
  <path d="M 980 220 C 940 285, 810 315, 675 335" class="d02c-line"/>
  <rect x="390" y="335" width="420" height="105" rx="20" fill="#12355B"/>
  <text x="600" y="378" class="d02c-node">WEIGHTED PRODUCTION INDEX</text>
  <text x="600" y="411" class="d02c-small" style="fill:#FFFFFF">base 2022-23 after deposit</text>
  <rect x="55" y="500" width="190" height="72" rx="14" fill="#E0F2FE" stroke="#0284C7" stroke-width="3"/>
  <text x="150" y="545" class="d02c-chip">PRIMARY</text>
  <rect x="270" y="500" width="190" height="72" rx="14" fill="#CCFBF1" stroke="#0F766E" stroke-width="3"/>
  <text x="365" y="545" class="d02c-chip">CAPITAL</text>
  <rect x="485" y="500" width="230" height="72" rx="14" fill="#FEF3C7" stroke="#D97706" stroke-width="3"/>
  <text x="600" y="545" class="d02c-chip">INTERMEDIATE</text>
  <rect x="740" y="500" width="190" height="72" rx="14" fill="#FCE7F3" stroke="#BE185D" stroke-width="3"/>
  <text x="835" y="545" class="d02c-chip">INFRASTRUCTURE</text>
  <rect x="955" y="500" width="190" height="72" rx="14" fill="#DCFCE7" stroke="#15803D" stroke-width="3"/>
  <text x="1050" y="545" class="d02c-chip">CONSUMER</text>
  <path d="M 600 445 L 600 490" class="d02c-line"/>
  <text x="600" y="625" class="d02c-small">Use based groups help ask whether output supports investment, construction or household demand.</text>
</svg>
```

### SVG D02-D: Inflation target band and breadth dashboard

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d02d-title d02d-desc">
  <title id="d02d-title">Flexible inflation targeting band and inflation breadth</title>
  <desc id="d02d-desc">The target is 4 percent CPI inflation with a tolerance band from 2 to 6 percent. Headline, food, fuel and core components should be read together.</desc>
  <defs>
    <style>
      .d02d-title { font: 700 33px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d02d-label { font: 700 20px Arial, Helvetica, sans-serif; fill: #1F2937; }
      .d02d-small { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d02d-band { font: 700 22px Arial, Helvetica, sans-serif; fill: #14532D; text-anchor: middle; }
      .d02d-warn { font: 700 20px Arial, Helvetica, sans-serif; fill: #7C2D12; text-anchor: middle; }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="50" text-anchor="middle" class="d02d-title">Target the Path, Diagnose the Breadth</text>
  <rect x="110" y="120" width="700" height="330" fill="#F8FAFC" stroke="#94A3B8" stroke-width="3"/>
  <rect x="110" y="205" width="700" height="160" fill="#DCFCE7"/>
  <line x1="110" y1="285" x2="810" y2="285" stroke="#15803D" stroke-width="5" stroke-dasharray="14 8"/>
  <line x1="110" y1="205" x2="810" y2="205" stroke="#B91C1C" stroke-width="3"/>
  <line x1="110" y1="365" x2="810" y2="365" stroke="#B91C1C" stroke-width="3"/>
  <text x="70" y="212" class="d02d-label">6%</text>
  <text x="70" y="292" class="d02d-label">4%</text>
  <text x="70" y="372" class="d02d-label">2%</text>
  <text x="460" y="155" class="d02d-warn">above tolerance</text>
  <text x="460" y="330" class="d02d-band">tolerance band</text>
  <text x="460" y="415" class="d02d-warn">below tolerance</text>
  <path d="M 130 335 C 250 250, 340 350, 470 250 S 700 185, 790 265" fill="none" stroke="#12355B" stroke-width="6"/>
  <text x="460" y="480" class="d02d-small">Schematic path only. Insert official CPI observations only after deposit.</text>
  <rect x="860" y="120" width="285" height="330" rx="18" fill="#FFFFFF" stroke="#12355B" stroke-width="3"/>
  <text x="1002" y="162" class="d02d-small">READ TOGETHER</text>
  <rect x="885" y="190" width="235" height="48" fill="#E0F2FE"/>
  <text x="1002" y="222" class="d02d-small">HEADLINE CPI</text>
  <rect x="885" y="252" width="235" height="48" fill="#FEF3C7"/>
  <text x="1002" y="284" class="d02d-small">FOOD</text>
  <rect x="885" y="314" width="235" height="48" fill="#FCE7F3"/>
  <text x="1002" y="346" class="d02d-small">FUEL</text>
  <rect x="885" y="376" width="235" height="48" fill="#DCFCE7"/>
  <text x="1002" y="408" class="d02d-small">CORE</text>
  <rect x="110" y="515" width="1035" height="112" rx="16" fill="#FEF3C7" stroke="#B45309" stroke-width="3"/>
  <text x="627" y="550" class="d02d-warn">Failure assessment uses average inflation outside the band</text>
  <text x="627" y="579" class="d02d-warn">for three consecutive quarters.</text>
  <text x="627" y="608" class="d02d-small">One monthly print outside the band is a warning, not by itself the statutory failure test.</text>
</svg>
```

### SVG D02-E: Monetary and fiscal transmission map

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" role="img" aria-labelledby="d02e-title d02e-desc">
  <title id="d02e-title">Monetary and fiscal transmission to demand, output and inflation</title>
  <desc id="d02e-desc">Repo rate changes travel through market rates, credit, exchange rates and asset prices. Fiscal changes travel through spending, taxes, transfers and public investment. Both affect demand and inflation with different lags.</desc>
  <defs>
    <marker id="d02e-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <style>
      .d02e-title { font: 700 33px Arial, Helvetica, sans-serif; fill: #12355B; }
      .d02e-main { font: 700 23px Arial, Helvetica, sans-serif; fill: #FFFFFF; text-anchor: middle; }
      .d02e-small { font: 400 20px Arial, Helvetica, sans-serif; fill: #1F2937; text-anchor: middle; }
      .d02e-chip { font: 700 19px Arial, Helvetica, sans-serif; fill: #12355B; text-anchor: middle; }
      .d02e-line { stroke: #12355B; stroke-width: 4; fill: none; marker-end: url(#d02e-arrow); }
      .d02e-fiscal { stroke: #B45309; stroke-width: 4; fill: none; marker-end: url(#d02e-arrow); }
    </style>
  </defs>
  <rect width="1200" height="675" fill="#FFFFFF"/>
  <text x="600" y="50" text-anchor="middle" class="d02e-title">Two Policy Engines, Different Roads and Lags</text>
  <rect x="65" y="105" width="300" height="105" rx="18" fill="#12355B"/>
  <text x="215" y="146" class="d02e-main">MPC REPO RATE</text>
  <text x="215" y="180" class="d02e-small" style="fill:#FFFFFF">monetary stance</text>
  <rect x="65" y="405" width="300" height="105" rx="18" fill="#B45309"/>
  <text x="215" y="446" class="d02e-main">BUDGET STANCE</text>
  <text x="215" y="480" class="d02e-small" style="fill:#FFFFFF">tax, spend, borrow</text>
  <rect x="440" y="85" width="300" height="62" rx="14" fill="#E0F2FE" stroke="#0284C7" stroke-width="3"/>
  <text x="590" y="124" class="d02e-chip">MARKET RATES</text>
  <rect x="440" y="162" width="300" height="62" rx="14" fill="#CCFBF1" stroke="#0F766E" stroke-width="3"/>
  <text x="590" y="201" class="d02e-chip">CREDIT AND ASSET PRICES</text>
  <rect x="440" y="239" width="300" height="62" rx="14" fill="#FCE7F3" stroke="#BE185D" stroke-width="3"/>
  <text x="590" y="278" class="d02e-chip">EXCHANGE RATE</text>
  <rect x="440" y="350" width="300" height="62" rx="14" fill="#FEF3C7" stroke="#D97706" stroke-width="3"/>
  <text x="590" y="389" class="d02e-chip">HOUSEHOLD INCOME</text>
  <rect x="440" y="427" width="300" height="62" rx="14" fill="#DCFCE7" stroke="#15803D" stroke-width="3"/>
  <text x="590" y="466" class="d02e-chip">PUBLIC INVESTMENT</text>
  <rect x="455" y="504" width="270" height="62" rx="14" fill="#FCE7F3" stroke="#BE185D" stroke-width="3"/>
  <text x="590" y="543" class="d02e-chip">SUPPLY CAPACITY</text>
  <path d="M 368 135 C 395 122, 412 119, 433 117" class="d02e-line"/>
  <path d="M 368 160 C 395 178, 412 187, 433 192" class="d02e-line"/>
  <path d="M 368 190 C 398 225, 415 250, 433 267" class="d02e-line"/>
  <path d="M 368 442 C 395 415, 412 398, 433 387" class="d02e-fiscal"/>
  <path d="M 368 460 C 395 458, 412 458, 433 458" class="d02e-fiscal"/>
  <path d="M 368 485 C 400 510, 425 525, 448 533" class="d02e-fiscal"/>
  <rect x="820" y="190" width="315" height="150" rx="20" fill="#12355B"/>
  <text x="977" y="238" class="d02e-main">AGGREGATE DEMAND</text>
  <text x="977" y="275" class="d02e-small" style="fill:#FFFFFF">consumption and investment</text>
  <text x="977" y="306" class="d02e-small" style="fill:#FFFFFF">expectations and imports</text>
  <rect x="820" y="405" width="315" height="135" rx="20" fill="#7C2D12"/>
  <text x="977" y="450" class="d02e-main">OUTPUT AND INFLATION</text>
  <text x="977" y="486" class="d02e-small" style="fill:#FFFFFF">with variable lags</text>
  <path d="M 745 190 C 790 210, 800 235, 813 255" class="d02e-line"/>
  <path d="M 745 385 C 790 350, 800 320, 813 295" class="d02e-fiscal"/>
  <path d="M 977 345 L 977 398" class="d02e-line"/>
  <text x="600" y="630" class="d02e-small">Supply shocks can raise prices while weakening output. Demand tools then face a trade off, not a simple dial.</text>
</svg>
```

## 6. Comprehensive image generation prompts

The raster is only a scene plate. Labels are SVG or HTML overlays after generation, never baked into the image.

**Production prompt register note, 3 November 2026:** The aspect partitioned packs under `economy/assets/prompts/` are the current Sprint 1 prompt specification registers. The four D02 prompt blocks in this section remain design history and source scenes for those registers. Where wording, container, aspect ratio or release status differs, the controlled asset ledger and the aspect partitioned pack govern. A generated candidate remains unserved until D1 evidence, D2 route confirmation, SVG overlay completion and Auditor 2 proof close.

**Auditor 2 SVG prototype note, 3 November 2026:** Kilo Code should start from the reviewed standalone files indexed in `economy/assets/generated/prototypes/README.md`, including the new E02-S2 and E02-S4 master prototypes. The formal review is `economy/assets/SVG-PROTOTYPE-REVIEW-D01-D02-01.md`.

### Image D02-I1: Price collection in an Indian market, 16:9

**Exact visual composition and focal points:** A price investigator follows a fixed household basket through a vegetable stall, grain shop, milk booth, fuel outlet, clothing counter and bus stop. Each outlet has blank price boards. The same basket remains visually identical across the scene to teach fixed basket comparison.

**Overlay labels to typeset after generation, verbatim:** `FIXED BASE BASKET`, `PRICE COLLECTION`, `ITEM WEIGHT`, `CURRENT COST OF THE SAME BASKET`, `CPI IS A HOUSEHOLD PRICE LENS`.

**Colour palette and typography:** Navy, teal, saffron and clean white. Overlay in Arial Bold, navy text on white chips, minimum 20 px at reading size.

**Copy ready image prompt:**

```text
Editorial textbook plate, high contrast semi flat vector illustration, Indian price investigator carrying one identical household shopping basket through a vegetable stall, grain shop, milk booth, fuel outlet, clothing counter and bus stop, all price boards completely blank, varied Indian shoppers and shopkeepers, clear left to right route, deep navy teal and saffron palette, bright daylight, clean top margin for later labels, no text, no letters, no numbers, no logos, no watermark, no readable signs, no baked typography, print safe, 300 DPI --ar 16:9
```

### Image D02-I2: Factory volume counters for IIP, 16:9

**Exact visual composition and focal points:** Three production lanes show a mine conveyor, factory assembly line and power station. Workers count physical crates, machine parts and power units with blank tally boards. Coins and price symbols are absent so the volume concept remains clear.

**Overlay labels to typeset after generation, verbatim:** `MINING VOLUME`, `MANUFACTURING VOLUME`, `ELECTRICITY VOLUME`, `IIP IS NOT SALES VALUE AND NOT PROFIT`.

**Colour palette and typography:** Slate machinery, teal factory lane, amber electricity lane. Overlay in Arial Bold on white chips.

**Copy ready image prompt:**

```text
High contrast editorial vector illustration in three horizontal production lanes, top lane a mine conveyor moving ore, middle lane an Indian factory assembly line producing machine parts and packaged goods, bottom lane a power station and transmission towers, workers physically counting crates and units beside completely blank tally boards, slate teal and amber palette, strong silhouettes, no coins, no currency symbols, no text, no letters, no numbers, no logos, no watermark, no readable machinery labels, print safe, 300 DPI --ar 16:9
```

### Image D02-I3: MPC target room as a Mains sketch plate, 4:3

**Exact visual composition and focal points:** Six committee chairs face one blank dashboard divided into a green central band and red outer zones. Food, fuel and household service pictograms sit in three side trays. One large blank dial represents the policy rate.

**Overlay labels to typeset after generation, verbatim:** `TARGET 4 PERCENT`, `TOLERANCE 2 TO 6 PERCENT`, `FOOD`, `FUEL`, `CORE`, `POLICY RATE WORKS WITH LAGS`.

**Colour palette and typography:** Navy room, green target band, red outer zones, amber food and fuel trays. Overlay in Arial Bold.

**Copy ready image prompt:**

```text
Editorial textbook illustration of an abstract monetary policy committee room, six chairs around a table facing one large blank dashboard with a wide green central band and narrow red zones above and below, three side trays containing wordless food, fuel and household service pictograms, one large blank policy dial, deep navy green red and amber palette, balanced symmetrical composition, no text, no letters, no numbers, no logos, no watermark, no readable dashboard, print safe, 300 DPI --ar 4:3
```

### Image D02-I4: Household budget under an inflation shock, 4:3

**Exact visual composition and focal points:** A household table holds food, medicine, school materials, transport tokens and a savings jar. One side shows rising blank price tags attached to food and fuel, while the savings jar becomes smaller. The family is rearranging the same objects, teaching substitution and welfare pressure.

**Overlay labels to typeset after generation, verbatim:** `FOOD SHARE DECIDES PAIN`, `SUBSTITUTION`, `SAVINGS UNDER PRESSURE`, `ONE CPI AVERAGE HIDES MANY HOUSEHOLD INFLATIONS`.

**Colour palette and typography:** Warm domestic scene with navy and teal structure and amber pressure points. Overlay in Arial Bold on white chips.

**Copy ready image prompt:**

```text
Warm editorial vector illustration of an Indian household budgeting at a table with food items, medicine, school materials, transport tokens and a glass savings jar, blank price tags rising beside food and fuel objects, family members rearranging items and looking concerned, savings jar visibly smaller, navy teal and amber palette, high contrast, clear objects, no text, no letters, no numbers, no logos, no watermark, no readable labels, print safe, 300 DPI --ar 4:3
```

## 7. Empirical data and official series pack

| Series | Governing base or framework | Official publisher to deposit | Required fields | Present state |
| --- | --- | --- | --- | --- |
| CPI Combined, Rural and Urban | Base 2024 = 100 | NSO, MoSPI | Index, year on year inflation, group weights, food index, core method if used | `[DATA: FY24-25 PENDING]` |
| WPI | Base 2022-23 | Office of the Economic Adviser, DPIIT | Index, inflation, major groups, weights, linking factors | `[DATA: WPI 2022-23 SERIES PENDING]` |
| PPI | Base 2022-23 | Government release named in deposit | Output or input scope, industry coverage, weights, linking note | `[DATA: PPI 2022-23 SERIES PENDING]` |
| IIP | Base 2022-23 | NSO, MoSPI | General index, sector indices, use based groups, revision status | `[DATA: IIP 2022-23 SERIES PENDING]` |
| GDP deflator | National Accounts base 2022-23 | NSO, MoSPI | Nominal and real GDP or published implicit deflator | `[DATA: FY24-25 PENDING]` |
| MPC and repo rate | CPI target 4 percent with 2 to 6 percent tolerance band | Reserve Bank of India | Resolution date, repo rate, stance, vote, forecast and minutes | `[DATA: MPC RELEASE PENDING]` |
| Madhya Pradesh prices and industry | State release and national State tables where applicable | State Directorate and relevant national publisher | State CPI where published, industrial evidence, period and base | `[DATA: MP PRICE AND INDUSTRY PENDING]` |

**Legacy base correction box for the finished chapter:** “Older books and older questions often use CPI base 2012, IIP base 2011-12 and WPI base 2011-12. Learn those series to read history. Do not call them current after the deposited rebasing releases. Use official linking factors or linked back series for long comparisons.”

## 8. Mathematical formulations and worked examples

### 8.1 Laspeyres index

For items `i`, base quantities `q0`, base prices `p0` and current prices `pt`:

```text
Price index at t = Sum(pt x q0) / Sum(p0 x q0) x 100
Inflation over the base basket = Index - 100, when comparing with the base period
Year on year inflation = (Index this month / Index same month last year - 1) x 100
```

SVG D02-B gives `1350 / 1200 x 100 = 112.5`. State clearly that an index level of 112.5 is not “112.5 percent inflation”. It is 12.5 percent above the base basket cost.

### 8.2 Contribution to headline inflation

For a group with effective weight `w` in percent and group inflation `g` in percent:

```text
Approximate contribution in percentage points = w x g / 100
```

**Teaching example, not official data:** A group has weight 40 and inflation 9 percent. Its contribution is about `40 x 9 / 100 = 3.6 percentage points`. Contributions in a fixed base index change in effective importance as relative prices move, so the finished chapter must call this a teaching approximation unless it reproduces the official contribution method.

### 8.3 Rebasing and splicing

To express an old series on a new base in a simple rescaling exercise:

```text
Rescaled index = Old index / Old index in new base reference period x 100
```

This arithmetic rescales levels. It does not recreate a new basket, new weights, new item coverage or new compilation method. Long run comparison after a genuine base revision requires the official linked series or linking factor and a visible break note.

### 8.4 IIP growth and contribution

```text
Production relative for an item = Current quantity / Base quantity x 100
IIP = Weighted average of production relatives
IIP growth = (IIP current period / IIP comparison period - 1) x 100
```

**Teaching example, not official data:** Manufacturing has a teaching weight of 75 and rises 4 percent. Mining has weight 15 and rises 2 percent. Electricity has weight 10 and rises 6 percent.

```text
Approximate IIP growth = (75 x 4 + 15 x 2 + 10 x 6) / 100
                       = (300 + 30 + 60) / 100
                       = 3.9 percent
```

Kilo must replace teaching weights with deposited 2022-23 weights before using the form with official data.

### 8.5 Real interest rate

```text
Exact real rate = (1 + nominal rate) / (1 + expected inflation) - 1
Approximate real rate = Nominal rate - Expected inflation
```

For a nominal rate of 8 percent and expected inflation of 5 percent, the exact real rate is `1.08 / 1.05 - 1 = 2.86 percent`. The approximation gives 3 percent. The distinction matters in calculation questions.

### 8.6 Deflator against CPI

The GDP deflator covers prices of domestically produced final goods and services. CPI covers a household consumption basket and can include imported consumer goods. A rise in imported fuel can move CPI directly while affecting the deflator through domestic production prices and terms of trade effects. They are complementary lenses, not rival truth machines.

## 9. Historical timeline for the chapter sidebar

| Period | Milestone | Teaching point |
| --- | --- | --- |
| Long twentieth century practice | Wholesale prices were the early high frequency price lens because consumer price coverage was fragmented. | Availability can decide which index policy watches first. |
| 2011 to 2015 CPI development | A combined rural, urban and all India CPI became the principal household inflation measure, followed by the 2012 base teaching series. | A single household lens replaced fragmented group specific readings. |
| 2014 | Urjit Patel Committee recommended CPI based flexible inflation targeting. | The nominal anchor moved toward household inflation. |
| 2015 | Monetary Policy Framework Agreement preceded the statutory framework. | Government and RBI roles were separated between target setting and operation. |
| 2016 | RBI Act amendment and MPC process gave flexible inflation targeting statutory form at 4 percent with plus or minus 2 percentage points. | The tolerance band recognises shocks and measurement noise. |
| Legacy 2011-12 and 2012 series | Older IIP, WPI and CPI teaching used bases that remain common in books and past questions. | Learn the bridge and do not call the bridge current. |
| 12 February 2026 | CPI base 2024 release is recorded in the project source position. | Deposit basket, weights and linking note before use. |
| 1 June 2026 | IIP base 2022-23 release is recorded in the project source position. | Deposit weights and item basket before use. |
| 15 June 2026 | WPI and PPI base 2022-23 release is recorded in the project source position. | Record discontinuation and linking treatment for the old WPI. |

## 10. Station teaching sequence

### E02-S1: CPI basket and measurement

Follow one investigator through price collection. Teach item specification, outlet sample, rural and urban indices, group weights, base period, month on month change and year on year inflation. End with household heterogeneity: a food heavy poor household can face higher personal inflation than the national average.

### E02-S2: WPI, PPI and pipeline pressure

Distinguish the price at bulk sale, the price received by a producer, the retail price and the implicit deflator. Use a cotton to yarn to cloth to garment chain to show where each index observes the pipeline. State the services limitation carefully from the deposited scope note.

### E02-S3: IIP and industrial volume

Teach production relatives before the headline growth rate. Separate sector classification from use based classification. A capital goods rise, a consumer non durables rise and an electricity rise have different demand meanings. Flag revision, base effect and one month volatility.

### E02-S4: Headline, food, fuel and core

Decompose the headline by contribution and breadth. Food inflation may be a supply shock, fuel may be imported or tax driven, and core persistence may indicate demand and expectation pressure. Define the book core convention in the source register because analysts use more than one exclusion rule.

### E02-S5: Flexible inflation targeting

Place the target, tolerance band, MPC vote, forecast and accountability test in one frame. The word flexible means the horizon and growth cost matter. It does not mean the target is optional. Use official MPC resolutions for every current stance claim.

### E02-S6: Monetary and fiscal transmission

Trace the repo rate through money markets, bank lending and deposit rates, bond yields, credit, asset prices, exchange rate, expectations, demand, output and inflation. Then trace a tax cut, transfer, subsidy and public capital project. Close with a supply shock case in Madhya Pradesh: a poor pulse or vegetable season raises food prices while farm incomes and transport demand send mixed signals.

## 11. Fact check and examiner trap panel

| Claim heard in revision | Verdict | Correct treatment |
| --- | --- | --- |
| CPI and WPI should always move together. | False | Baskets, weights, services and transaction stages differ. |
| IIP growth is industrial profit growth. | False | IIP is a volume index. |
| An index at 112.5 means inflation is 112.5 percent. | False | It is 12.5 percent above the base value of 100. |
| One month above 6 percent automatically proves target failure. | False | The accountability test uses average inflation outside the band for three consecutive quarters. |
| Core inflation has one universal formula. | Misleading | State the exclusion convention used by the cited source. |
| A base revision creates new production. | False | It changes basket, weights, valuation and coverage. |
| Higher repo rate reduces vegetable supply inflation immediately. | Misleading | Monetary policy works mainly through demand and expectations with lags. Supply repair needs logistics, stocks, trade and production measures. |

## 12. Mains answer suite

### 3 marker model: Distinguish CPI from WPI

**Model answer:** CPI measures retail prices paid by households for a consumption basket of goods and services. WPI measures price change at the wholesale or bulk transaction stage for goods. CPI is the inflation targeting lens because it is closer to cost of living. WPI is useful for pipeline and producer cost pressure. Their inflation rates can diverge because baskets, weights, services coverage and valuation stages differ.

**Diagram instruction:** Draw a production chain with WPI near bulk sale and CPI at the household counter.

### 5 marker model: Why can food inflation remain high while core inflation falls?

**Answer architecture:** Define headline and core; identify weather, perishability, minimum support and supply chain causes; explain demand driven core cooling; state expectations and second round risk; close with policy mix.

**Model answer core:** Food prices respond quickly to rainfall, crop damage, perishability, transport bottlenecks and administered or support price decisions. Core inflation, after removing the more volatile food and fuel components under the stated convention, better reflects demand, wages, rents and service pricing. Tight monetary policy and softer demand can therefore cool core while a vegetable or pulse shock raises food inflation. The policy problem is persistence. If households expect food inflation to spread into wages and services, a supply shock becomes generalised inflation. The correct response pairs supply repair, buffer stock and logistics action by government with a monetary stance that prevents second round effects without pretending that interest rates can grow vegetables.

**Diagram instruction:** Use two lanes: supply shock to food; demand and expectations to core. Join them at headline CPI.

### 11 marker model: Inflation control in India needs monetary discipline, fiscal support and supply reform. Discuss with reference to Madhya Pradesh

**Introduction:** Price stability is a public good because inflation taxes cash savings, distorts contracts and hits food heavy households hardest. Yet the source of inflation decides the instrument.

**Body frame:**

1. Measurement discipline: read CPI by food, fuel and core contribution; compare WPI or PPI pipeline pressure; use IIP and demand indicators before diagnosing overheating.
2. Monetary role: repo rate, liquidity, expectations, exchange rate and credit channels; benefits and lag costs.
3. Fiscal role: deficit pressure, fuel and food taxes, subsidies, public investment and targeted transfers.
4. Supply role: irrigation, seed, storage, cold chains, market yards, transport, competition and import timing for pulses and edible oils.
5. Madhya Pradesh application: soybean, wheat, pulses, vegetables, milk and fuel logistics; district price monitoring; warehouse and processing capacity; protection of poor households through targeted food support.
6. Coordination failure: loose fiscal policy with tight money raises rates and debt cost; populist price suppression can damage production incentives.

**Conclusion:** The Reserve Bank should anchor expectations, the Union and State governments should remove supply bottlenecks and protect vulnerable households, and statistics should tell all three actors which inflation they are actually facing.

**Diagram instruction:** Use SVG D02-E in hand form. Add a separate supply repair box so the answer does not present demand tools as omnipotent.

## 13. Prelims precision trap sheet: 10 model MCQs

These are original model questions, not previous year questions.

1. A Laspeyres price index values the current period using:
   - A. Current quantities
   - B. Base period quantities
   - C. Average quantities only
   - D. Future quantities

2. An index rises from 100 to 112.5. The price rise from the base period is:
   - A. 112.5 percent
   - B. 12.5 percent
   - C. 1.25 percent
   - D. 0.125 percent

3. A group has a teaching weight of 30 and inflation of 8 percent. Its approximate contribution is:
   - A. 0.24 percentage points
   - B. 2.4 percentage points
   - C. 24 percentage points
   - D. 38 percentage points

4. IIP primarily measures:
   - A. Industrial profit
   - B. Industrial production volume
   - C. Industrial exports value
   - D. Industrial employment wages

5. The GDP deflator differs from CPI because the deflator:
   - A. Covers domestically produced final output more broadly
   - B. Covers only food
   - C. Excludes all services by definition
   - D. Is fixed by the MPC

6. Under flexible inflation targeting in India, the tolerance band around 4 percent is:
   - A. 3 to 5 percent
   - B. 2 to 6 percent
   - C. 0 to 4 percent
   - D. 4 to 8 percent

7. Target failure assessment is linked to average inflation outside the band for:
   - A. One week
   - B. One month
   - C. Three consecutive quarters
   - D. Ten years

8. If the nominal rate is 8 percent and expected inflation is 5 percent, the exact real rate is about:
   - A. 2.86 percent
   - B. 3.40 percent
   - C. 13.00 percent
   - D. 40.00 percent

9. A base revision can change an index path because it may change:
   - A. Basket, weights and coverage
   - B. The physical past
   - C. Population by definition
   - D. The legal inflation target

10. A repo rate rise normally reaches inflation first through:
    - A. Immediate crop production
    - B. Market rates, credit, demand and expectations over time
    - C. A change in the CPI base year
    - D. Automatic reduction in food weights

| Question | Key | Trap exposed |
| ---: | --- | --- |
| 1 | B | Laspeyres holds the base basket fixed. |
| 2 | B | Index level and percentage change are not the same number. |
| 3 | B | Weight percent must be divided by 100 in the contribution shortcut. |
| 4 | B | Volume is not value, profit or employment. |
| 5 | A | Basket population decides the lens. |
| 6 | B | Plus or minus 2 percentage points gives 2 to 6. |
| 7 | C | One monthly breach is not the full accountability test. |
| 8 | A | Fisher exact division differs from simple subtraction. |
| 9 | A | Rebasing is measurement redesign, not time travel. |
| 10 | B | Monetary transmission has channels and lags. |

## 14. Hindi term strip for verified glossary transfer

| English | Hindi teaching form to verify in the term ledger |
| --- | --- |
| Consumer Price Index | Upbhokta Mulya Suchakank |
| Wholesale Price Index | Thok Mulya Suchakank |
| Producer Price Index | Utpadak Mulya Suchakank |
| Index of Industrial Production | Audyogik Utpadan Suchakank |
| Inflation | Mudrasphiti |
| Core inflation | Mool Mudrasphiti, with the exclusion rule stated |
| Monetary Policy Committee | Maudrik Neeti Samiti |
| Repo rate | Repo Dar |

Do not copy the unverified transliterations from the returned draft. Lock one spelling and one Devanagari form in the term ledger before HTML production.

## 15. Kilo build order and Auditor 2 acceptance gates

1. Deposit CPI, WPI, PPI, IIP, deflator and MPC releases on the current bases and framework.
2. Expand the present five station draft to six stations by separating headline and core diagnosis from the target framework station as designed here.
3. Correct the IIP source line. It must not call 2011-12 the current base.
4. Add basket weights and linking notes only from deposited 2024 CPI and 2022-23 WPI, PPI and IIP material.
5. Embed or faithfully refine SVG D02-A to D02-E. The present draft contains no SVG element.
6. Add the four lens comparison table, index calculation, contribution calculation, IIP calculation and transmission table. The present draft contains no table.
7. Add worked mathematics, fact panel, Prelims precision, Mains architecture, verified Hindi strip and source register with table locators.
8. Produce desktop, phone and print PDF proofs and inspect the target band colours in greyscale.
9. Negative tests: call 2011-12 the current IIP base; read index 112.5 as 112.5 percent inflation; omit a source locator; claim one monthly breach is statutory failure. The build review must reject each seeded defect.
10. Mark the return no higher than `DEV_DONE`. Auditor 2 alone may accept after opening official releases, recalculating samples and inspecting print proof.

**Auditor 2 disposition for `c03b93e`:** The draft introduces the right price territory but remains a short concept note. It has five stations, no SVG, no table, no worked index calculation, no deposited basket evidence and a stale IIP base statement. Build from this blueprint before any readiness claim.
