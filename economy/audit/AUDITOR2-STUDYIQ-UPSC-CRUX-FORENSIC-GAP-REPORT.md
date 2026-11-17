# Forensic Audit & Gap Report: StudyIQ UPSC Economics Crux vs MPPSC Economy Volume

**Audit Lead**: Chief Repository Architect & Antigravity Orchestrator  
**Auditee**: Volume 3 (Indian & Madhya Pradesh Economy, Displays 01 to 24)  
**External Benchmark**: StudyIQ UPSC Economics Crux (16 Core Reference Modules, 508 Pages)  
**Location in Repository**: `economy/studyiq upsc economics crux/`  
**Governing Standard**: Strict Zero-Dash Invariant (0 em-dashes and 0 en-dashes), Book-Only Static Scope (Semantic HTML5, Print CSS, pure inline SVGs, zero JavaScript).

---

## 1. EXECUTIVE SUMMARY & AUDIT MANDATE

A forensic comparative audit was conducted across all 16 modules (508 pages) of the **StudyIQ UPSC Economics Crux** series against the repository's 23 active Displays in `economy/book/src/`.

### 1.1 Core Diagnostic Findings
1. **Pedagogical Gap in Step-by-Step Mechanism**:
   - While our repository prose is causal and structurally sound, it frequently compresses multi-stage macroeconomic sequences into narrative prose without providing explicit step-by-step mathematical examples, worked numerical tables, or clear causal steppers.
   - *Example*: In National Income (Display 01), StudyIQ breaks down the exact numerical arithmetic of avoiding double counting across Farmer -> Mill -> Baker -> Consumer with intermediate consumption subtractions; in our text, this was summarized without the complete worked balance sheet.
2. **Visual & SVG Explanation Deficit**:
   - Current SVG infographics in `economy/assets/generated/infographics/narratives/` function primarily as summary review cards rather than step-by-step explanatory diagrams.
   - Key analytical curves and schemas are missing from inline display:
     - 2-Sector, 3-Sector, and 4-Sector Circular Flow of Income.
     - The Deficit Cascade Tree (Fiscal Deficit, Revenue Deficit, Effective Revenue Deficit, Primary Deficit).
     - Money Multiplier and Fractional Reserve Banking credit creation sequence.
     - The Monetary Transmission Pipeline (Repo Rate -> Call Money -> MCLR/EBLR -> Investment -> Aggregate Demand -> CPI).
     - Asset Quality Classification Stepper (SMA-0, SMA-1, SMA-2 -> Sub-Standard -> Doubtful 1, 2, 3 -> Loss Asset).
     - Balance of Payments (BoP) Double-Entry Balance Sheet Matrix (Current Account vs Capital Account).
     - Lorenz Curve and Gini Coefficient Area Geometry.
     - Demographic Transition Model 5-Stage Stepper.
     - Four New Labour Codes Comparison Matrix.
3. **Factual & Statutory Precision Gaps**:
   - The repository requires comprehensive explicit hardening of official committee names, base years, statistical weights, and statutory sections:
     - Poverty Committees: Y.K. Alagh (1979, calorie norms 2400/2100), D.T. Lakdawala (1993, state-specific CPI-AL/CPI-IW), Suresh Tendulkar (2009, MRP, basket delinking, 21.9% poverty headcount), C. Rangarajan (2014, 29.5% poverty headcount, MMRP).
     - Fiscal Responsibility: N.K. Singh FRBM Review Committee (2017) targets (60% debt-to-GDP: 40% Centre, 20% States; 3% fiscal deficit).
     - Banking & Finance: Narasimham Committee I (1991) and II (1998); Urjit Patel Committee (2014, Flexible Inflation Targeting); P.J. Nayak Committee (2014, Bank Investment Company).
     - Currency & Convertibility: S.S. Tarapore Committee on Full Capital Account Convertibility (1997 and 2006).
     - Official Base Years: CPI (2012=100, NSO), WPI (2011-12=100, Office of Economic Adviser), GDP (2011-12=100, NSO), IIP (2011-12=100, NSO).
4. **Madhya Pradesh Specific Synthesis Deficit**:
   - StudyIQ provides national UPSC coverage, which must be systematically cross-pollinated with Madhya Pradesh state-level economic realities:
     - MP GSDP sector shares: Primary sector dominates at ~44-47%, Secondary at ~19%, Tertiary at ~34-37%.
     - MP 7-time Krishi Karman Award record, Bhavantar Bhugtan Yojana mechanics, wheat procurement logistics.
     - NITI Aayog Multidimensional Poverty Index: over 2.3 crore citizens lifted out of poverty in MP; stark disparities across Alirajpur, Jhabua, and Barwani.
     - MP PESA Rules 2022 and tribal minor forest produce (Tendu patta collection and Van Dhan Vikas Kendras).
     - MP FRBM Act 2005 compliance, fiscal deficit trajectory, and Ladli Behna Yojana budgetary allocations.

---

## 2. THE 16-MODULE FORENSIC AUDIT & MAPPING MATRIX

The following table summarizes the alignment between the 16 StudyIQ reference modules and our 23 Economics Displays:

| Module File | Pages | Target Display | Key Concept Gaps | Recommended Visual SVG |
|---|---|---|---|---|
| `Basics-of-Economy-4-Final` | 19 | Display 01, 03 | Explicit micro vs macro boundary; production possibility frontier; circular flow | 4-Sector Circular Flow of Income SVG |
| `National-Income-Final` | 22 | Display 01 | Step-by-step GDP calculation methods; GVA vs GDP at basic prices; deflator | National Income Calculation Methods Tree SVG |
| `Money-Final` | 19 | Display 07 | Money aggregates M0-M3; high-powered money; money multiplier math; CBDC | Money Creation & Multiplier Stepper SVG |
| `Inflation-Final-Final` | 27 | Display 02, 07 | CPI vs WPI weights; base effect; Phillips curve; stagflation mechanics | Inflation Typology & Phillips Curve SVG |
| `Monetary-Policy-Final-Final` | 20 | Display 07 | Quantitative vs qualitative tools; MPC mandate (4% +/- 2%); transmission lags | Monetary Policy Transmission Pipeline SVG |
| `Copy-of-Banking-Final-Final` | 61 | Display 08 | SMA classification; NPA resolution (IBC, SARFAESI, Bad Bank); Basel III; PSL | Asset Quality & NPA Resolution Architecture SVG |
| `Financial-Market--FINAL-Final` | 35 | Display 08 | Money vs capital market; T-bills; IPO/FPO; bond yields; SEBI regulations | Financial Market Taxonomy & Debt Instruments SVG |
| `Taxation-FINAL` | 42 | Display 05 | Direct vs indirect taxes; GST input tax credit mechanism; tax buoyancy math | GST Architecture & ITC Flowchart SVG |
| `Budget-and-Fiscal-Policy` | 41 | Display 05, 06 | Revenue vs Capital accounts; Deficit typology; FRBM N.K. Singh targets | Deficit Cascade & Budget Account Tree SVG |
| `Growth-and-Development` | 32 | Display 03, 04 | HDI calculation formula; MPI dimensions & weights; Green GDP; SDGs | HDI & MPI Dimensions Decomposition SVG |
| `Poverty-Inequality--Hunger` | 26 | Display 04 | Poverty committees (Alagh, Lakdawala, Tendulkar, Rangarajan); Lorenz/Gini | Lorenz Curve & Poverty Line Stepper SVG |
| `Inclusive-Growth-FINAL` | 17 | Display 04, 22 | Financial inclusion; India Stack (Aadhaar, UPI, DigiLocker); social capex | Inclusive Growth Architecture SVG |
| `Population-and-Demographic` | 21 | Display 04, 21 | Demographic transition 5 stages; working age window; Census 2011 & TFR | Demographic Transition Model Stepper SVG |
| `Class-24-Unemployment` | 31 | Display 04, 15 | Types of unemployment; PLFS metrics (UPSS, CWS, CDS); 4 Labour Codes | 4 New Labour Codes Consolidated Matrix SVG |
| `Industrial-Policy-and-Mfg` | 55 | Display 13, 14 | IPR 1948 to 1991; MSME Udyam criteria; PLI schemes; PM Gati Shakti; NMP | Industrial Policy Evolution & Logistics Grid SVG |
| `External-Sector-Final` | 40 | Display 16 | BoP accounting (Current vs Capital); CAD; NEER vs REER; WTO & FTAs | Balance of Payments Double-Entry Matrix SVG |

---

## 3. PAGE-BY-PAGE FORENSIC DECOMPOSITION ACROSS ALL 508 PAGES

The following section presents the exhaustive page-by-page mapping and content extraction from all 16 reference modules:

## MODULE: Basics-of-Economy-4-Final_1694077216.pdf
- **Total Pages**: 19 pages
- **Target Repository Display**: Display 01 & Display 03 (Macro Foundations, Economic Systems & Market Equilibrium)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: BASICS OF ECONOMY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT BASIC OF ECONOMY 1. Introduction to Economics .............................................................................................................. 2 2. Introduction .................................................................
### Page 2: BASICS OF ECONOMY
- **Key Concepts & Entities**: Smith defines, An undue emphasis has been given to, Wealth has been treated as an end in, This view leads him to ignore human, In his book “Principles of Economics”,, It means that Economics does not treat, Alfered, Scarcity Definition
- **Core Sub-Topic Detail**: 2 Introduction to Economics INTRODUCTION The term 'Economics' is derived from the Greek term ‘Oikonomikos’- ‘Oikos’ means "households" and ‘nomos’ means "management”. This gives the meaning of Economics as  'management of the households’. It is the s
### Page 3: BASICS OF ECONOMY
- **Key Concepts & Entities**: Growth Definition, Paul. A. Samuelson has defined economics, Samuels definition covers the theory of, It also covers various aspects like production,
- **Core Sub-Topic Detail**: 3 between ends and scarce means which have alternative use.” merely to theory of
### Page 4: BASICS OF ECONOMY
- **Key Concepts & Entities**: who doesn’t. For example, A good consumed by a single person or Household. For Example, follows, a)      Durable goods, years. For example, Semi-durable goods, one year or slightly more. For example, Non-durable goods
- **Core Sub-Topic Detail**: 4 Types of Goods and Services S.no Types Explanations 1 Free Goods
### Page 5: BASICS OF ECONOMY
- **Key Concepts & Entities**: Price is the value of goods stated in terms of money. For example
- **Core Sub-Topic Detail**: 5 It is a subjective concept. It cannot be measured numerically A smoker’s utility from a cigarette cannot be measured numerically. It has no ethical or moral significance. A cook derives utility from a knife while cutting
### Page 6: BASICS OF ECONOMY
- **Key Concepts & Entities**: Economic Cost = Implicit Cost + Explicit Cost, ● For example, These costs vary with the level of output., ● Examples of variable costs are
- **Core Sub-Topic Detail**: 6 Explicit Cost ● It refers to the  actual expenditures of the firm to purchase or hire the inputs the firm needs. Explicit  cost includes, i)  wages, ii) payment for raw material, iii) rent for the building, iv) interest for capital invested, v) exp
### Page 7: BASICS OF ECONOMY
- **Key Concepts & Entities**: .  Capitalistic Economy (Capitalism), . Socialistic Economy (Socialism), . Mixed Economy (Mixedism)
- **Core Sub-Topic Detail**: 7 The above diagram shows the indifference curve showing bundles of goods A and B. To the consumer, bundle A and B are the same as both of them give him the equal satisfaction. In other words, point A gives as much utility as point B to the individua
### Page 8: BASICS OF ECONOMY
- **Key Concepts & Entities**: All resources are owned by the government., The consumers will have a limited choice
- **Core Sub-Topic Detail**: 8 Socialistic Economy In a socialistic economy, all the resources are owned and operated by the government. Public welfare is the main motive behind all economic activities. Features of Socialistic Economy Public Ownership of Property
### Page 9: BASICS OF ECONOMY
- **Key Concepts & Entities**: ● Example
- **Core Sub-Topic Detail**: 9 3 Solution of Central Problems Free Market System Central Planning
### Page 10: BASICS OF ECONOMY
- **Key Concepts & Entities**: Economics is classified into two categories, ● In microeconomics we study, ● In macroeconomics we study
- **Core Sub-Topic Detail**: 10 Classification of Economics Economics is classified into two categories: microeconomics and macroeconomics MICRO ECONOMICS ● Microeconomics may be defined as that branch of economic analysis which studies the economic behavior of the individual un
### Page 11: BASICS OF ECONOMY
- **Key Concepts & Entities**: Health Economics is an area of applied economics., of a commodity. A market has the following characteristic features, Buyers and sellers of a commodity or a service, A commodity to be bought and sold, Price agreeable to buyer and seller, Direct or indirect exchange.
- **Core Sub-Topic Detail**: 11 economy. variety of market areas. Concerned with Demand, supply, factor
### Page 12: BASICS OF ECONOMY
- **Key Concepts & Entities**: ● For example, For example, ●  For example, It is for bulk selling and buying of goods.
- **Core Sub-Topic Detail**: 12 On the basis of Area On the basis of Area Local market ● when products or services are sold and bought in the place of their production. ● In such markets, the products exchanged are mostly perishable and
### Page 13: BASICS OF ECONOMY
- **Key Concepts & Entities**: ● Large Number of Buyers and Sellers, Homogeneous Product and Uniform Price, Free Entry and Exit, Absence of Transport Cost, Perfect Mobility of Factors of Production, No Government Intervention, There is a single producer / seller of a product;, The monopolist is a price-maker;
- **Core Sub-Topic Detail**: 13 wholesaler receives large quantities of goods from a manufacturer and distributes them to stores, where they are sold to consumers. ● The price is likely to be low compared to retail market. Retail market ● It is for selling or buying of commoditi
### Page 14: BASICS OF ECONOMY
- **Key Concepts & Entities**: There is a free entry and exit of firms., A firm can follow an independent price policy., ● Examples, Few large firms, ● Example, ● Labour, ● Capital, ● Entrepreneurship
- **Core Sub-Topic Detail**: 14 ● Firms under monopolistic competition are price makers. They set their own prices. ● Firms produce differentiated products. It is the key element of monopolistic competition. ● There is a free entry and exit of firms. ● Firms compete with each ot
### Page 15: BASICS OF ECONOMY
- **Key Concepts & Entities**: ●   Price, ● Time, ● Market, ●  Amount, as Price decreases to p1, Quantity demanded increases to q1
- **Core Sub-Topic Detail**: 15 CONCEPT OF DEMAND AND SUPPLY IN AN ECONOMY DEMAND Meaning ● Demand in economics is the desire to possess something and the willingness and the ability to pay a certain price in order to possess it  or ● Demand is the quantity of things that custom
### Page 16: BASICS OF ECONOMY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 16 Shift in the demand curve A shift in the demand curve occurs with a change in the value of a variable other than its price in the general demand function. Here, the original demand curve is dd, the price is OP1 and the quantity demanded  is OQ1. D
### Page 17: BASICS OF ECONOMY
- **Key Concepts & Entities**: ● Giffen Goods, ○ For example, ● Veblen effect, ● Speculative effect, ● For Example
- **Core Sub-Topic Detail**: 17 Income Elasticity of Demand The degree of responsiveness of a change in demand for a product due to the change in the income is known as income elasticity of demand Income
### Page 18: BASICS OF ECONOMY
- **Key Concepts & Entities**: For example, form as follows
- **Core Sub-Topic Detail**: 18 and vice-versa. Production techniques Low output due to obsolete production techniques /processes reduces the supply of commodities and vice versa Factor prices and their availability
### Page 19: BASICS OF ECONOMY
- **Key Concepts & Entities**: ● Nature of the commodity, ● Cost of production, ● Technical condition, ● Time factor, It is when Quantity demanded = Quantity supplied.
- **Core Sub-Topic Detail**: 19 Perfectly inelastic supply One percent change in the price of a commodity causes no change in the quantity supplied of the commodity. Perfectly elastic supply One percent change in the price of a commodity causes an infinite change in the quantity

---

## MODULE: Budget-and-Fiscal-Policy_1694077426.pdf
- **Total Pages**: 41 pages
- **Target Repository Display**: Display 05 & Display 06 (Union Budget Accounts, Deficit Typology, FRBM Act, Debt Dynamics)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT BUDGET AND FISCAL POLICY 1. Budget and Fiscal Policy ............................................................................................................................... 3 2. Budget ...............................................
### Page 2: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Disadvantages of Early Budget ............................................................................................................ 21 Merger of railway Budget with the Main Budget ............................................................
### Page 3: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: elements. Overall, the budget contains the following, ○ Article 266, ○ Article 112, A government budget is said to be
- **Core Sub-Topic Detail**: 3 BUDGET AND FISCAL POLICY BUDGET Budget is a document which contains estimates of the revenue and expenditure for a year. Article 112 of Indian constitution refers to the budget as an Annual Financial Statement which is a statement of receipt and ex
### Page 4: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● For Example
- **Core Sub-Topic Detail**: 4 the government is equal to the anticipated receipts of the government in a particular financial year. ● Conventional Economists proclaim such a budget to be the ideal budget as it means that one is spending within their means. SURPLUS BUDGET ● A bu
### Page 5: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● Example, ● Citizens are involved throughout the entire budget cycle, in
- **Core Sub-Topic Detail**: 5 ● It is a budget which has outlays with performance targets that has been achieved for the amount of cost being input. ● It reflects the goals and objectives of the government and spells out performance targets. ● It measures the performance of a s
### Page 6: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● Gender Budgeting in India, ●   The Gender Budget in India has two parts, women. For example, ● Update form Budget 2023-24
- **Core Sub-Topic Detail**: 6 GENDER BUDGETING ● This involves gender-based assessment of Budget and involves gender perspective at all levels of the budgetary process in order to promote gender equality. ●  Through this budget, the government declares the amount to be spent on
### Page 7: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Budget constitutes two, accounts, The Capital Receipts can be further divided into, COMPONENT OF DEBT CAPITAL RECEIPT, Loans raised from the public, Borrowings from RBI, From Provident Funds (EPFO, PPF)
- **Core Sub-Topic Detail**: 7 COMPONENTS OF A BUDGET ● Budget constitutes two accounts: Revenue Account and
### Page 8: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Component of Debt Capital Receipt, ● Sources of Non-Tax Revenue
- **Core Sub-Topic Detail**: 8 Component of Debt Capital Receipt: External Borrowings ● Borrowings from the International Organisations like IMF, World Bank, BRICS bank etc NON-DEBT CAPITAL RECEIPTS ● These are the Capital Receipts which need not be paid back. ● It includes the 
### Page 9: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● Plan expenditures, ● Non-Plan expenditures, ● Reason for Switching to Capital and Revenue Spending Classification, These expenses are recurring in nature., ● It includes
- **Core Sub-Topic Detail**: 9 Budget Expenditure Budget Expenditure includes all the money spent by the Government of India in performing various functions. Earlier, the budget expenditure was divided into two subheads i.e. plan and non-plan expenditures. The classification of 
### Page 10: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● It includes, ● Significance of Capital Expenditure
- **Core Sub-Topic Detail**: 10 CAPITAL EXPENDITURE ● These are those expenditures that create some asset or reduce the liability for the government. ● It includes: ○ Construction of roads, bridges, buildings ○  Purchase of land and machinery ○ Investment in shares
### Page 11: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● Fifty-year interest free loan to States, ● Example, known as a government deficit. Budget Deficits can be classified into the following categories, ● Revenue deficit implies, ● Approaches to deal with a revenue shortfall
- **Core Sub-Topic Detail**: 11 CAPITAL EXPENDITURE AS A KEY FOCUS AREA IN UNION BUDGET 2023-24 ● The Union government has again chosen capital expenditure as a key focus area in the 2023-24 Union Budget. ● Fifty-year interest free loan to States:  The Centre has budgeted Rs 1.3
### Page 12: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● Implications, ○ Debt Trap, ○ Inflation, ○ Foreign Dependency, Approaches to deal with a revenue shortfall, Primary Deficit =Fiscal Deficit-Interest Payments
- **Core Sub-Topic Detail**: 12 EFFECTIVE REVENUE DEFICIT ● It is the difference between revenue deficit and grants for creation of capital assets. ● It was proposed by the Rangarajan Committee on Public Expenditure and later it was introduced in the Union Budget 2011-12. ● Gran
### Page 13: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: 1. Revised Estimates 2022-23, ● Total receipts, (excluding borrowings), ● Net tax receipt, ● Total expenditure, ● Capital expenditure, ● Fiscal deficit, . Budget Estimates 2023-24, Receipt
- **Core Sub-Topic Detail**: 13 Budget 2023-24 1. Revised Estimates 2022-23: ● Total receipts, (excluding borrowings): Rs 24.3 lakh crore ● Net tax receipt: Rs 20.9 lakh crore. ● Total expenditure: Rs 41.9 lakh crore ● Capital expenditure: Rs 7.3 lakh crore.
### Page 14: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: because, ● Deficit financing till 1997, ○ Outcome, ● 1997 onwards, External borrowing bring in foreign currency., ● Arguments in favor of Borrowing, ○ Frees up resources for domestic savings and production
- **Core Sub-Topic Detail**: 14 HISTORY OF DEFICIT FINANCING ● Until 1997, the budget deficit was financed by printing currency.  This practice was used because: ○ Government’s revenues from taxes, public borrowings, and small savings was very less. ○ External aid was too little
### Page 15: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ○ Force Financial Discipline on Governments, ● Arguments against  the Borrowing, ○ Exchange Rate Risk, ○ Exposed to the global vulnerabilities, ○ Might make the exports less competitive, ● Monetization of deficit can be done under 2 ways, ○ Direct Monetization, ○ Indirect monetization
- **Core Sub-Topic Detail**: 15 reliable interest rate benchmark for overseas credit sought by Indian firms, which should ease their access to foreign loans. ○ Force Financial Discipline on Governments: by not allowing fiscal slippage. Also, the overseas borrowing programme allo
### Page 16: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 16 ■ However, the inflation risk that both carry is different. ■ OMOs are a monetary policy tool with the RBI deciding on the amount of liquidity to be injected in and when to. ■ In contrast, in direct monetisation, the quantum and timing of money su
### Page 17: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: The graph illustrates that the actual tax, would decrease if the taxes are raised, At the same time, it also shows that if the tax
- **Core Sub-Topic Detail**: 17 ○ The World economies followed Keynes theory by increasing public expenditure, despite an increase in public debt, to come out of depression. SOURCES OF PUBLIC DEBT INTERNAL DEBT ● Internal debt indicates the amount of loan raised by the central a
### Page 18: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Negative Aspects, ● At Global level
- **Core Sub-Topic Detail**: 18 ●  Public debt from external sources acts as a foreign exchange reserve and helps import goods and services. ● The target of public debt normally is to cover the gap that developed due to mismatch between proposed expenditure and expected revenue.
### Page 19: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● At central level, ● Small Share of Taxes in National Income, ● Imperfect Tax System, ● Privatisation of Loss-making PSUs
- **Core Sub-Topic Detail**: 19 ● At central level: Total liabilities of the Union Government moderated from 59.2 per cent of GDP in FY21 to 56.7 per cent in FY22. ○ India’s public debt to gross domestic product (GDP) increased to a record high of 100.86 per cent in 2020 as agai
### Page 20: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: The debt to GDP ratio is defined as, It indicates the ability of a country
- **Core Sub-Topic Detail**: 20 ● As part of better fiscal deficit management, and maintaining enhanced transparency and accountability, the Public Financial Management System (PFMS) should be leveraged to the maximum. ● The government may think of the public-private partnership
### Page 21: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: RATIONALE BEHIND THE ELIMINATION OF OLD CLASSIFICATION
- **Core Sub-Topic Detail**: 21 DISADVANTAGES OF EARLY BUDGET ● Lack of comprehensive revenue and expenditure data is a major disadvantage in early presentation of budget ○ The work on calculation, estimation for the Budget begins in December. ○  It is finalised in mid-February 
### Page 22: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ●  The cost of these schemes is borne on a shared basis (Centre and State) in the ratio of 50, Examples of CSSs include MGNREGA, ● In most of the cases, the Union government and the states fund these schemes at a 60, ●   In some cases, the funding ratio could be 80, The three categories of CSS under the classification are as follows, ● Core schemes, ●  Core of the Core Schemes, should form the core of core. They are fully funded by the central government. Example
- **Core Sub-Topic Detail**: 22 the estimates of plan allocation. Hence, this distinction was no more relevant  after the dismantling of the  Planning Commission. ● There were issues related to accounting of expenditure classified as Plan and Non Plan. ○ This classification had 
### Page 23: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: ● Optional Schemes, CRITICISM OF CENTRALLY SPONSORED SCHEMES, Recommendations were, The total number of schemes should not exceed 30.
- **Core Sub-Topic Detail**: 23 ● Optional Schemes: The Schemes where States would be free to choose the ones they wish to implement. Funds for these schemes would be allocated to States by the Ministry of Finance as a lump sum. Example-Border Area Development Programme. SIGNIFI
### Page 24: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Samagra Shiksha, namely, ● The Union Ministry of Women and Child Development that had 19 CSSs is left with only three, schemes; three have been shut down. The two news schemes are, three schemes
- **Core Sub-Topic Detail**: 24 Other reasons for rationalisation ●  The release of funds under CSSs are not formula-based. The funds are released if states meet certain conditions. ●  CSS have grown to 131 schemes over the years, accompanied by a rise in the quantum of funds al
### Page 25: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: FEW CENTRAL SECTOR SCHEMES ARE
- **Core Sub-Topic Detail**: 25 FEW CENTRAL SECTOR SCHEMES ARE: • BharatNet - BharatNet Project is the world’s largest rural broadband connectivity programme using Optical fibre. It is implemented by Bharat Broadband Network Limited (BBNL) - a special purpose vehicle under the T
### Page 26: BUDGET AND FISCAL POLICY
- **Key Concepts & Entities**: Note
- **Core Sub-Topic Detail**: 26 PUBLIC FINANCIAL MANAGEMENT SYSTEM • The Public Financial Management System (PFMS) is a web-based online software application developed and implemented by the Controller General of Accounts (CGA), Department of Expenditure, Ministry of Finance, Go
### Page 27: FISCAL POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT FISCAL POLICY 1. Fiscal Policy .................................................................................................................................................... 2 Objectives of Fiscal Policy ..............................
### Page 28: FISCAL POLICY
- **Key Concepts & Entities**: ● Full Employment, ● Price Stability, ● Economic Growth, ● Equitable distribution, ● Exchange Stability, ● Capital formation
- **Core Sub-Topic Detail**: 2 FISCAL POLICY Fiscal policy is the tool by which the government alters its spending levels and taxation rates so as to secure rapid growth and development. Budget, taxation, public expenditure, public revenue, public debt and fiscal deficit are som
### Page 29: FISCAL POLICY
- **Key Concepts & Entities**: ● Tax policy during Depression, ● During Inflation, ● Public Expenditure in Inflation, ● Public Expenditure in Depression, ● Borrowing during depression
- **Core Sub-Topic Detail**: 3 TAXATION Taxes transfer income from  the people to the Government. ● Tax policy during Depression: During depression, taxes are to be reduced. ○ An anti- depression tax policy increases disposable income of the individual, promotes consumption and 
### Page 30: FISCAL POLICY
- **Key Concepts & Entities**: ● Keeps unemployment at optimal levels
- **Core Sub-Topic Detail**: 4 ■ Through this device, the government not only gets additional resources at minimum cost but can also create appropriate monetary effects like low interest rates and easy money supply and consequently economic system is likely to register a quick r
### Page 31: FISCAL POLICY
- **Key Concepts & Entities**: ● Reduces government debt, FISCAL POLICY, ● Counter-cyclical, ● For example
- **Core Sub-Topic Detail**: 5 ● Reduces government debt: When the economy is booming, governments may make use of contractionary fiscal policy in order to reduce the government’s budget deficit and the national debt, saving money for future times when expansionary policy may be
### Page 32: FISCAL POLICY
- **Key Concepts & Entities**: Most of the problem is largely structural.
- **Core Sub-Topic Detail**: 6 DISCRETIONARY FISCAL POLICY ● Discretionary fiscal policy refers to changes in tax rates and/or government spending levels made by the government. When the central government identifies an unemployment or inflation problem, it establishes a policy 
### Page 33: FISCAL POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 7 ● Fiscal policy during the 1970s consciously focused on achieving greater equity and social justice. Both taxation and expenditure policies were employed towards this end. ○ Accordingly, income tax rates were raised to very high levels, with the ma
### Page 34: FISCAL POLICY
- **Key Concepts & Entities**: each financial year namely, The FRBM Review Committee (Chairperson, Recommendation, ● Debt to GDP ratio, ● Fiscal Council
- **Core Sub-Topic Detail**: 8 FISCAL CONSOLIDATION IN INDIA RATIONALIZATION OF THE TAX STRUCTURE POST ECONOMIC CRISIS Personal income tax brackets were reclassified into three parts with 20, 30 and 40 percent in 1992- 93. This was further reduced to 10, 20 and 30 percent in 199
### Page 35: FISCAL POLICY
- **Key Concepts & Entities**: Council would include, ● Deviations, ● Debt trajectory for individual states, ● Borrowings from the RBI, Reserve Bank of India (RBI) except when, ● Improved tax revenue realization
- **Core Sub-Topic Detail**: 9 proposed a non-renewable four-year term for the Chairperson and members. The role of the Council would include: (i) preparing multi-year fiscal forecasts, (ii) recommending changes to the fiscal strategy, (iii) improving quality of fiscal data, (iv
### Page 36: FISCAL POLICY
- **Key Concepts & Entities**: o For example, The Act has also  been amended several times., Budget 2023-24 and FRBM Targets, ● High level of government debt, ● Subsidies and welfare programs
- **Core Sub-Topic Detail**: 10 o For example: The fiscal deficit rose to 6.2% of GDP in 2008-09 against the target of 3% set by the Act for 2008-09. o Again in the Budget speech of the year 2020, Finance Minister revised the target for fiscal deficit by invoking the escape clau
### Page 37: FISCAL POLICY
- **Key Concepts & Entities**: ● Poor public financial management, ● Structural issues in the economy, ● Infrastructure investment needs, ● Political challenges, ● Revenue enhancement, o Various steps taken by the government for rationalization are, Subsidy rationalization, Rationalization of centrally sponsored schemes (CSS)
- **Core Sub-Topic Detail**: 11 ● Poor public financial management: India's public financial management system is often criticized for its lack of transparency and accountability. This makes it difficult to monitor government spending and ensure that funds are being used effecti
### Page 38: FISCAL POLICY
- **Key Concepts & Entities**: Reducing non-plan expenditure, Improving public financial management, Disinvestment, ● Managing public finances better, o PFM framework, ● Structural reforms, ● Fiscal rules and targets, ● Well-paid jobs
- **Core Sub-Topic Detail**: 12 For example, the government has merged various ministries, such as the Ministry of Environment and Forests and the Ministry of Climate Change, to create the Ministry of Environment, Forests and Climate Change. ▪ Reducing non-plan expenditure: The 
### Page 39: FISCAL POLICY
- **Key Concepts & Entities**: o “Atmanirbhar Bharat” package, (Q). Consider the following statements (2018)
- **Core Sub-Topic Detail**: 13 ● There are concerns that the fiscal stimulus might widen the fiscal deficit of a country in the short term. ● India’s Major Fiscal Stimulus measures in response to COVID-19 o The first fiscal support package, intended to provide immediate relief 
### Page 40: FISCAL POLICY
- **Key Concepts & Entities**: Answer
- **Core Sub-Topic Detail**: 14 (d) 1, 2 and 3 Answer: (c) (Q). There has been a persistent deficit budget year after year. Which action/actions of the following can be taken by the Government to reduce the deficit? (2016) (1) Reducing revenue expenditure (2) Introducing new wel
### Page 41: FISCAL POLICY
- **Key Concepts & Entities**: Answer, (Q).In India, deficit financing is used for raising resources for
- **Core Sub-Topic Detail**: 15 (2) Introducing new welfare schemes (3) Rationalizing subsidies (4) Expanding industries Select the correct answer using the code given below. (a) 1 and 3 only (b) 2 and 3 only

---

## MODULE: Class-24-Unemployment-and-Labour-Reforms-final-File_1694077689.pdf
- **Total Pages**: 31 pages
- **Target Repository Display**: Display 04 & Display 15 (Unemployment Types, PLFS Metrics, Gig Economy, 4 Labour Codes)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: UNEMPLOYMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT UNEMPLOYMENT 1. UNEMPLOYMENT ...................................................................................................................................... 3 2. Concept of Unemployment ...............................................
### Page 2: UNEMPLOYMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Provident Fund ............................................................................................................................................ 28 Enabling Employment Opportunities For Women Employees ...................................
### Page 3: UNEMPLOYMENT
- **Key Concepts & Entities**: defines unemployment as, ●  There are three sources of data on unemployment, ● Note
- **Core Sub-Topic Detail**: 3 UNEMPLOYMENT CONCEPT OF UNEMPLOYMENT ● There are a variety of ways by which an unemployed person is identified. o Economists define an unemployed person as one who is not able to get employment for even one hour in half a day. ● The National Statis
### Page 4: UNEMPLOYMENT
- **Key Concepts & Entities**: Periodic Labour Force Survey (PLFS), The objective of PLFS is primarily two fold-, unemployment Indicators, Labour Force Participation Rate (LFPR), Worker Population Ratio (WPR), Unemployment Rate (UR), Current Weekly Status (CWS), MEASUREMENT OF UNEMPLOYMENT IN INDIA BY NSO
- **Core Sub-Topic Detail**: 4 ● Considering the importance of the availability of labor force data at more frequent time intervals, the NSO launched the Periodic Labour Force Survey (PLFS) in April 2017. ○ Earlier  the source of the  data was nationwide quinquennial (5-yearly) 
### Page 5: UNEMPLOYMENT
- **Key Concepts & Entities**: (2) WEEKLY STATUS APPROACH, (3) USUAL STATUS APPROACH, NSO AND CSO
- **Core Sub-Topic Detail**: 5 ○ Hence the need for the use of a daily status approach to measuring the magnitude of unemployment and underemployment in India is better. ● Labour Bureau of India has stopped computing data related to UR, LFPR and WPR based on the CWS and CDS appr
### Page 6: UNEMPLOYMENT
- **Key Concepts & Entities**: Note
- **Core Sub-Topic Detail**: 6 Note: Though the above discussed three sources  provide different estimates of unemployment, they do provide us with the attributes of the unemployed and the variety of unemployment prevailing in our country. Latest trends in Employment ● The estim
### Page 7: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Example, ● For example, ● Workers are classified under three categories of occupational status
- **Core Sub-Topic Detail**: 7 DISGUISED UNEMPLOYMENT ● Under this type of unemployment, more people are employed than actually needed.  Marginal productivity of labour is zero in this type of unemployment  and is mostly found in the agriculture sector. ● It exists when part of 
### Page 8: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Agriculture, ● Industries and Services, .4 million during 2019-20.
- **Core Sub-Topic Detail**: 8 their not being considered 'employees' at all. ● Using 2020 population figures (which generate an estimate of 473 million workers), around 118 million workers in India are casually employed, representing around 25 per cent of the total Indian workf
### Page 9: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Status
- **Core Sub-Topic Detail**: 9 CAUSES OF UNEMPLOYMENT ● Large population - Constant increase in population is a big concern in India. ● Social Factors - The prevalent caste system in India prevents some people from particular castes from taking up specific occupations. ● Stagnan
### Page 10: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Status, these are
- **Core Sub-Topic Detail**: 10 ● It also includes all nonfarm casual wage laborers who work for more than one employer such as construction workers and headload workers. ● Status: 27.69 crore informal sector workers are registered on the e-shram portal (2022 data). Formal-Infor
### Page 11: UNEMPLOYMENT
- **Key Concepts & Entities**: The term "gig" is a slang word for a job that, Gig workers are independent contractors,, Gig workers enter into formal agreements, Examples of Gig Workers include-Cab, Gig workers can be broadly classified into
- **Core Sub-Topic Detail**: 11 Trade Unions The workers in the formal sector have a right to form Trade Unions to protect their interests. Workers in this sector have no
### Page 12: UNEMPLOYMENT
- **Key Concepts & Entities**: Analysis from E-Shram Portal, Occupation, Social Category, Gender, Top-5 States, ● Economic Exploitation, workers are typically the least covered because, ● Absence of Taxation
- **Core Sub-Topic Detail**: 12 ● Indian Government has made several efforts to formalize the economy. Introduction of the Goods and Services Tax (GST), Digital Payment Systems and enrollment of informal sector workers on numerous government portals like e-Shram are all meant to
### Page 13: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Worst Hit at the Time of Disaster
- **Core Sub-Topic Detail**: 13 ● No Separate Statistics: There are no official statistics available representing the true state of the economy, which makes it difficult for the government to make policies regarding the informal sector in particular and the whole economy in gene
### Page 14: UNEMPLOYMENT
- **Key Concepts & Entities**: the country. Few policies to reduce unemployment are mentioned below, . MGNREGA, Salient features of MGNREGA, Employment and MGNREGA
- **Core Sub-Topic Detail**: 14 GOVERNMENT INITIATIVE TO CONTROL UNEMPLOYMENT ● Several policies have been initiated by the government to reduce the unemployment problem in the country. Few policies to reduce unemployment are mentioned below: 1. MGNREGA ● Mahatma Gandhi National
### Page 15: UNEMPLOYMENT
- **Key Concepts & Entities**: The participation of women so far is more than, example, .PMKVY - PRADHAN MANTRI KAUSHAL VIKAS YOJANA, PMKVY was launched in 2015.
- **Core Sub-Topic Detail**: 15 o Thus, it has proved to be an important programme of the Government of India in addressing the issues of the workers of rural India. ● The participation of women so far is more than 50%, far ahead of the minimum percentage of 33%
### Page 16: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Skill India Mission, o PMKVY - Pradhan Mantri Kaushal Vikas Yojana, o Recognition of Prior Learning (RPL), o Jan Shikshan Sansthan (JSS) Scheme, o National Apprenticeship Promotion Scheme (NAPS), o Craftsmen Training Scheme (CTS)
- **Core Sub-Topic Detail**: 16 Urban Livelihoods Mission (DAY-NULM) of the Ministry of Housing & Urban Affairs etc. for employment generation. ○ Besides these initiatives, various flagship programs of the Government such as Make in India, Start-up India, Digital India, Smart Ci
### Page 17: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Aatmanirbhar Skilled Employees Employer Mapping (ASEEM) portal, ● India International Skill Centre (IISC) Network, Pradhan Mantri Dakshta Aur Kushalta Sampann Hitgrahi Yojana (PM-DAKSH), 1.Incentives for job creation, ● Under the scheme, Garib Kalyan Rojgar Abhiyaan, 3.Boosting Self-employment
- **Core Sub-Topic Detail**: 17 through 14,604 Industrial Training Institutes (ITIs) across the country. For session 2020, 13.36 lakh trainees were enrolled. ● Aatmanirbhar Skilled Employees Employer Mapping (ASEEM) portal: It is a digital platform, created to match the supply o
### Page 18: UNEMPLOYMENT
- **Key Concepts & Entities**: 4.e-SHRAM Portal, The enhancement of human capital will help., “Labour” comes under the concurrent list.
- **Core Sub-Topic Detail**: 18 them to access formal sources of finance, entitlements and services from both public and private sectors. Till December, 2021, 8.07 crore households are mobilized into SHGs 4.e-SHRAM Portal: e-SHRAM portal has been launched to create a National Da
### Page 19: UNEMPLOYMENT
- **Key Concepts & Entities**: Article 24 prohibits child labour., ● Article 41, ● Article 42, ● Article 43, ● Article 43A, should be integrated into groups like, ● Complex and Overlapping Laws, ●  To strike a firm balance between rights of the workers and interests of the employers
- **Core Sub-Topic Detail**: 19 Fundamental Rights ● Article 16 provides for equality of matters in public employment. ● Article 19(1)(c) gives everyone a specific right "to form associations or unions". ● Article 23 prohibits trafficking in human beings and forced labour. ● Art
### Page 20: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Impacts ease of doing business, ● Promote Capital Intensive Industries, ● Simplification and updation, ● Poor Labour enforcement, ● Global Competitiveness, ● Contract Labour, Trade Unions
- **Core Sub-Topic Detail**: 20 ○ To provide sufficient rights to workers while creating an enabling environment that can facilitate firm output and growth, leading to job creation. ○ Employers believe that labour laws in India are excessively pro-worker in the organised sector.
### Page 21: UNEMPLOYMENT
- **Key Concepts & Entities**: Payment of Wages Act, 1936;, Minimum Wages Act, 1948;, Payment of Bonus Act, 1965; and, ·Equal Remuneration Act, 1976, Factories Act, 1948;, Mines Act, 1952;, Plantations Labour Act, 1951;, Motor Transport Workers Act, 1961;
- **Core Sub-Topic Detail**: 21 ● The central government has already pre-published the draft rules for all four codes. Now, states are required to frame regulations on their part as labour is a concurrent subject. Labour Codes Acts being subsumed Code
### Page 22: UNEMPLOYMENT
- **Key Concepts & Entities**: The Code will apply to all employees.
- **Core Sub-Topic Detail**: 22 Features of the Code on Wages Coverage ● The Code will apply to all employees. ● The central government will make wage-related decisions for employment such as railways, mines, and oil fields, among others. ● State governments will make decisions 
### Page 23: UNEMPLOYMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 23 benefit etc. Major Features Applicability The central government may, by notification, apply the Code to any establishment (subject to size-threshold as may be notified). Social Security Fund
### Page 24: UNEMPLOYMENT
- **Key Concepts & Entities**: Emergency standards may be set, General Duty, Specific Provision, Factories, mines, docks, plantation and construction, Inter-state migrant workers, Mines, ● Mines, Construction work
- **Core Sub-Topic Detail**: 24 2020. Major Features Definition of Factory ● Any premises which employs over 20 workers where manufacturing
### Page 25: UNEMPLOYMENT
- **Key Concepts & Entities**: of the employee like, Proper first aid facilities., Portable drinking water must be made available., Adequate lighting., Adequate measures to avoid overcrowding.
- **Core Sub-Topic Detail**: 25 activity and employment Inter-state Migrant workers ● Any person who moves on his own to another state and obtains employment there and is earning a maximum of Rs 18,000 per month, or such higher amount which the central government may notify.
### Page 26: UNEMPLOYMENT
- **Key Concepts & Entities**: ●   It also prohibits strikes and lock-outs, Employment, On the payroll of the, Employment directly, Engaged, Not on the payroll, Stipulated fixed term., Employment lapses on
- **Core Sub-Topic Detail**: 26 government for closure, lay-off and retrenchment ● Only central government is allowed to increase the threshold through
### Page 27: UNEMPLOYMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 27 certain cases, e.g., if similar work is carried out by regular workmen.
### Page 28: UNEMPLOYMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 28 PROVIDENT FUND ● As per the provisions of the labour codes, the employer and employees are required to make contributions towards the provident fund on ‘wages’. ●  It seems to indicate that there could be an increase in the PF contributions which 
### Page 29: UNEMPLOYMENT
- **Key Concepts & Entities**: Impacts  of labour codes in brief, ● Universalisation of social security
- **Core Sub-Topic Detail**: 29 Impacts  of labour codes in brief: ●  The codes will lead to consolidation and simplification of labour laws. ● The new codes have extended the coverage to more categories of workers and establishments. ● The codes guarantee timely minimum pay to 
### Page 30: UNEMPLOYMENT
- **Key Concepts & Entities**: ● Strikes and lock-outs may become difficult for all establishments, ● Mandatory linking with Aadhaar may violate Supreme Court judgment, Q. With reference to the casual workers employed in India, consider the following statements
- **Core Sub-Topic Detail**: 30 OTHER CONCERNS ● Strikes and lock-outs may become difficult for all establishments: Industrial Relations Code, 2020 prohibits strikes and lock-outs during and up to seven days after a conciliation proceeding. ○ It may impact the ability of workers
### Page 31: UNEMPLOYMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 31 3. The government can by notification specify that an establishment or industry shall pay wages only through its bank account. Which of the above statements are correct? a) 1 and 2 only b) 2 and 3 only c) 1 and 3 only

---

## MODULE: Copy-of-Banking-Final-Final_1694077251.pdf
- **Total Pages**: 61 pages
- **Target Repository Display**: Display 08 (Banking Architecture, NPAs, IBC, Basel III, PSL, Financial Inclusion)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT BANKING 1. BANK .............................................................................................................................................................. 4 FUNCTIONS OF BANKS ............................................
### Page 2: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Zero Rupee Note .......................................................................................................................................... 26 Legal Entity Identifier (LEI) ............................................................
### Page 3: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 3 15. Privatisation of Public Sector Banks .......................................................................................................... 49 Arguments in favour of privatisation of PSBs ....................................................
### Page 4: BANKING
- **Key Concepts & Entities**: Primary functions and Secondary functions, which are as follows, ● Accepting deposits, o Current Account Deposits, o Savings Account Deposits, o Fixed Deposits, ● Granting loans and advances, ● Cash Credit, ● Demand Loans
- **Core Sub-Topic Detail**: 4 BANKING BANK ● Banks are financial institutions that accept deposits and make loans. Banks are authorized by the government. o Banks accept surplus money from those who are not needing it immediately and lend it to those who need it.
### Page 5: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 5 ● General Utility Services: Banks provide many general utility services to its customers like issuing traveller’s cheques and gift cheques, lockers etc. HISTORY OF  BANKING STRUCTURE IN INDIA PRE-INDEPENDENCE PHASE (TILL 1947) ● The banking system 
### Page 6: BANKING
- **Key Concepts & Entities**: ● Monetary Authority, ● Issuer of currency, ● Lender of last resort, ● Banker to the Government, ● Bankers’ Bank, ● Regulator and supervisor of the financial system, ● Manager of Foreign Exchange, ● Regulator and Supervisor of Payment and Settlement Systems
- **Core Sub-Topic Detail**: 6 ● Specialised banks were set up Export-Import Bank (EXIM) in 1982 National Housing Bank (NHB) in 1988, and the Small Industries Development Bank of India (SIDBI) in 1990 etc. POST-INDEPENDENCE PHASE-II (SINCE 1991) ● To tackle the severe Balance of
### Page 7: BANKING
- **Key Concepts & Entities**: ● The Reserve Bank of India has offices at 31 locations. RBI 4 main zonal offices are, Delhi, Eastern, ● RBI has various departments like, RBI has four training establishments, ● Centre for Advanced Financial Research and Learning (CAFRAL), ● Indira Gandhi Institute of Development Research (IGIDR), ● Indian Institute of Bank Management (IIBM), ● National Institute of Bank Management (NIBM)
- **Core Sub-Topic Detail**: 7 RBI GOVERNOR & DY GOVERNOR ● RBI Act (Section 8) provides for “not more than 4” Dy. Governors. ● The Financial sector regulatory appointment search committee (FSRASC) headed by the Cabinet Secretary selects them and the  names are further sent to t
### Page 8: BANKING
- **Key Concepts & Entities**: Functions of Local Boards, classified under the following categories, n Based on, 1. Commercial Banks, Examples, 2. Development Banks, 3. Co-operative Banks, Example
- **Core Sub-Topic Detail**: 8 ● Consist of five members each. ● Members appointed by the Central Government. ● Members shall hold office for a term of four years.
### Page 9: BANKING
- **Key Concepts & Entities**: Examples, 2. Non-Scheduled Banks, Difference between Scheduled Banks and Non-Scheduled Banks, To qualify as a scheduled bank, the paid-up, Banks with a reserve capital of less than
- **Core Sub-Topic Detail**: 9 Act, 1934 is a scheduled bank. Examples: All Nationalised banks. 2. Non-Scheduled Banks: The banks, which are not covered by the second schedule of RBI Act, 1934, are called as non-scheduled banks. Examples: Bangalore City Co-operative Bank Ltd; Ba
### Page 10: BANKING
- **Key Concepts & Entities**: o Note, categories, ● Public Sector Banks, RBI/Government. As of April 2022, there are 12 public sector Banks in India. Examples, ● Private Sector Indian Banks, banks.  As of April 2022, there are 21 private sector banks in India.  Examples, ● Foreign Banks, ○ Examples
- **Core Sub-Topic Detail**: 10 COMMERCIAL BANKS ● Commercial Banks are the oldest and the largest banking institutions in India. They are regulated and managed by the RBI under the Banking Regulation Act, 1949. ● They accept deposits from the public and lend out part of these f
### Page 11: BANKING
- **Key Concepts & Entities**: Some Differentiated banks, Registered as a public limited, The payments bank will be given, Registered, The small finance banks will, entities such as, Individuals/professionals;, NBFCs;
- **Core Sub-Topic Detail**: 11 their customers. ● Differentiated banks can give only selected products like credit, payments, deposits, etc., with RBI regulations. Some Differentiated banks: Payment banks and small finance banks. ● India currently has 6 Payment Banks and 11 Sma
### Page 12: BANKING
- **Key Concepts & Entities**: Utility bill payments on behalf of, Can issue both credit and, Non-risk, SFBs can also transit to, No NRI deposits should be, No Time Deposits like FD and RD, No loans can be offered., It can give loans but 75% of
- **Core Sub-Topic Detail**: 12 services activities like distribution of mutual fund units, insurance
### Page 13: BANKING
- **Key Concepts & Entities**: Non-Scheduled Commercial Banks
- **Core Sub-Topic Detail**: 13 Wholesale and Long-Term Finance Bank ● It will be a combination of a long-term lending institution and an investment bank with a minimum proposed capitalization of Rs 1 crore. ● They cannot accept deposits of savings. They can raise capital throug
### Page 14: BANKING
- **Key Concepts & Entities**: Difference between Commercial banks and Cooperative banks, Types of Co-operative Banks, PACS are formed at the village/ town level with, The funds of the society are derived from the, CCBs operate at the district level, having some, It provides loans to its members (i.e., PACS) and, These are the apex (highest level) cooperative, They mobilise funds and help in its proper
- **Core Sub-Topic Detail**: 14 Difference between Commercial banks and Cooperative banks: Commercial banks Cooperative banks Governed under Banking
### Page 15: BANKING
- **Key Concepts & Entities**: Note, ● Under its federal structure, the LDB consists of two-tier institutions, ● Governance Issues, ● Administrative and Management Issues
- **Core Sub-Topic Detail**: 15 Note: ● PACS are outside the purview of the Banking Regulation Act, 1949 and hence not regulated by the Reserve Bank of India. ● StCBs/DCCBs are registered under the provisions of State Cooperative Societies Act of the State concerned and are regu
### Page 16: BANKING
- **Key Concepts & Entities**: ● Financial Issues, The Banking Regulation (Amendment) Act, 2020
- **Core Sub-Topic Detail**: 16 ● Lack of Modernisation-Cooperative banks have not adopted modern practices of banking viz. net banking, mobile banking, online banking, e-banking, ATM banking etc. ● Limited Coverage-Most of the cooperative banks are confined to few members, and 
### Page 17: BANKING
- **Key Concepts & Entities**: ● Aim, As of April 2022, there are 43 RRBs in India., major Development Banks are mentioned below, ● Vision, ● Mission, It is fully government-owned.
- **Core Sub-Topic Detail**: 17 Directors(BOD) supersede the BOD of only primary cooperative banks. primary and multi
### Page 18: BANKING
- **Key Concepts & Entities**: The Head Office of NHB is at New Delhi.
- **Core Sub-Topic Detail**: 18 ● It operates Credit Guarantee fund, Small Enterprises Development Fund (SEDF) EXIM BANK ● The Export-Import Bank (EXIM) of India Act was passed in September 1981 and the Bank commenced its operations in March 1982. ● It promotes cross border trad
### Page 19: BANKING
- **Key Concepts & Entities**: the business of, SIGNIFICANCE OF NBFC, DIFFERENCE BETWEEN NBFCS AND COMMERCIAL BANKS, banks; however, NBFCs differ from the commercial banks in certain activities, which are as follows, NBFCs cannot issue cheque books to its customers., REGULATION OF NBFCS, ● On 22 October 2021, the RBI issued a notification on ‘Scale Based Regulation (SBR)
- **Core Sub-Topic Detail**: 19 NON-BANKING FINANCIAL COMPANY (NBFC) ● As per the RBI, NBFC is a company registered under the Companies Act, 1956 and is engaged in the business of: o Loan and advances; o Acquisition of shares/stock/bonds/debentures/securities issued by Governmen
### Page 20: BANKING
- **Key Concepts & Entities**: CATEGORISATION  PRIOR TO SBR FRAMEWORK, ● Under the old framework, NBFCs registered with RBI were  categorised, ● Within this broad categorisation , the different types of NBFCs were as follows, REVISED CATEGORISATION UNDER THE SBR FRAMEWORK
- **Core Sub-Topic Detail**: 20 ● The SBR framework is aimed at protecting financial stability while ensuring that smaller NBFCs continue to enjoy light regulations and grow with ease. CATEGORISATION  PRIOR TO SBR FRAMEWORK: ● Under the old framework, NBFCs registered with RBI w
### Page 21: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 21 Scale Based Layers Composition and Related Conditions Base Layer (NBFC-BL) ● This layer includes Non-deposit accepting NBFCs with asset size of less than INR 1,000 crores. ● For NBFCs in this layer, least regulatory intervention is warranted.
### Page 22: BANKING
- **Key Concepts & Entities**: CATEGORISATION FOR NBFCS NOT REGISTERED UNDER RBI, regulation, they are not required to obtain an NBFC Licence from RBI. They are, o Insurance Companies, o Housing Finance Companies, Companies; Companies running Collective Investment Schemes; and Chit Fund Companies, o Nidhi Companies, Financial Fragility in the NBFC Sector, regulated at all. Example
- **Core Sub-Topic Detail**: 22 perceive any systemic risk with respect to NBFCs in the upper layer. Ideally this layer is supposed to be empty. CATEGORISATION FOR NBFCS NOT REGISTERED UNDER RBI: ● Certain businesses are involved in providing financial activities but do not need
### Page 23: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 23 ○ It would also advise the government regarding the extension or termination of tenure of services of the Board of directors of the above mentioned levels. ● Help banks to develop a robust leadership succession plan for critical positions that wou
### Page 24: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 24 ● The money on your debit card is your own. You can also use a debit card to access your cash at ATMs. ● In addition to cash registers and ATMs, debit cards work with mobile payment platforms like Apple Pay, Samsung Pay and Google Pay. CREDIT CARD
### Page 25: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 25 ● Customers can find a POS system at retail stores, restaurants, hospitals, gas stations, hotels, etc., to allow a space for customers to pay their bills. The payment page of an online transaction is also a POS. ● The POS system allows processing 
### Page 26: BANKING
- **Key Concepts & Entities**: process for individuals include the usual documents that individuals generally use, such as, ● Example of digital lenders
- **Core Sub-Topic Detail**: 26 ● KYC is a regulatory process of ascertaining the identity and other information of a financial services user. ● The process helps against money laundering and prevents the financing of terrorist activities. ● The KYC process is carried out for bo
### Page 27: BANKING
- **Key Concepts & Entities**: The RBI had constituted a High Level Task Force (Chair, Current Indian context, Presently, India has both public and private sector entities storing credit data, Entities within RBI are, Such liability may arise when an insured bank undergoes
- **Core Sub-Topic Detail**: 27 ● It has regulatory control over information utilities, insolvency professionals, insolvency professional agencies, and insolvency professional entities. ● The Companies (Registered Valuers and Valuation Regulations), 2017, has also designated it 
### Page 28: BANKING
- **Key Concepts & Entities**: Key features of the Act include, Introduced interim payments, Timeline for interim payments, Repayment by banks to DICGC
- **Core Sub-Topic Detail**: 28 (Amendment) Act, 2021 was enacted. Key features of the Act include: ● Introduced interim payments: Interim payment will now be made by DICGC to depositors of those banks for whom any restrictions/ moratorium has been imposed by RBI. ●
### Page 29: BANKING
- **Key Concepts & Entities**: CAR is the ratio of banks capital to risk., ■  Risk weighted asset, ● Capital adequacy ratio is calculated as, equity and retained earnings. Example, and subordinated term debt. Example, ● Example, ○ Assume that the bank has the following balance sheet, ■ Total assets
- **Core Sub-Topic Detail**: 29 ● Basic elements of CBS that help customers are-Internet Banking; Mobile Banking; ATM; POS & kiosk systems; Fund Transfers - NEFT, RTGS etc. NET DEMAND AND TIME LIABILITIES (NDTL) ● NDTL is the difference between the sum of demand and time liabili
### Page 30: BANKING
- **Key Concepts & Entities**: The BASEL standards have three objectives, o Capital Adequacy Requirements
- **Core Sub-Topic Detail**: 30 ● Higher CAR indicates that a  bank is better capitalised. CAR ensures that a layer of safety is present for the bank to manage its own risk weighted assets before it can manage its depositors’ assets. ○ Maintaining the CAR makes banks more resili
### Page 31: BANKING
- **Key Concepts & Entities**: o Supervisory Review, risks a bank faces, o Market Discipline, crucial banking parameters, . Minimum Capital Requirements, . Leverage Ratio, . Liquidity Requirements, ● Two liquidity ratios were introduced by Basel III
- **Core Sub-Topic Detail**: 31 o Supervisory Review: According to this, banks were required to develop and implement improved risk management techniques for monitoring and managing the three categories of risks a bank faces: credit, market, and operational risks. o Market Disci
### Page 32: BANKING
- **Key Concepts & Entities**: India and Basel Norms, Basel III regulatory capital guidelines, Challenges for India, Aim of CCCB regime is two-fold, ● For example
- **Core Sub-Topic Detail**: 32 Some of the Basel III guidelines have already gone into effect in certain countries. The rest are currently set to begin implementation on January 1, 2023, and to be phased in over five years. India and Basel Norms: ● The RBI introduced the Basel 
### Page 33: BANKING
- **Key Concepts & Entities**: TYPES OF LOANS, ● Benefits of Floating Interest Rate, ● Drawbacks of Floating Interest Rate, Benefits of Fixed Interest Rate, ● Drawbacks of Fixed Interest Rate
- **Core Sub-Topic Detail**: 33 declares bankruptcy, the bank may not be able to recover the full amount of the loan and may need to write off the remaining amount as a loss. TYPES OF LOANS: BASED ON INTEREST RATE Floating Interest Loan ● A floating interest rate varies with the
### Page 34: BANKING
- **Key Concepts & Entities**: TYPES OF LOANS, ● Prime Borrower, ● Subprime borrower, ● Overleveraged Borrower, ● According to RBI, NPA is a loan or an advance where
- **Core Sub-Topic Detail**: 34 ● Example: Short-term crop loans upto ₹3 lakh for  farmers at fixed Interest 7%.  This interest rate will not be changed throughout the loan tenure. TYPES OF LOANS: BASED ON BORROWERS ● Prime Borrower: He has the capacity to repay loans ● Subprime
### Page 35: BANKING
- **Key Concepts & Entities**: Categories of NPAs in India, categories, However, there may be some value remaining in it., ● Example, ● GNPA
- **Core Sub-Topic Detail**: 35 o The instalment of principal or interest thereon remains overdue for one crop season for long duration crops. Categories of NPAs in India: ● Based upon the period to which a loan has remained as NPA, it is classified into the following 3 categori
### Page 36: BANKING
- **Key Concepts & Entities**: ● NNPA
- **Core Sub-Topic Detail**: 36 ● NNPA: Net non-performing assets subtracts the provisions made by the bank from the gross NPA. Therefore net NPA gives you the exact value of non-performing assets after the bank has made specific provisions for it. ○ NNPA= GNPA - Provision Loan 
### Page 37: BANKING
- **Key Concepts & Entities**: Financing costs increased sharply increased.
- **Core Sub-Topic Detail**: 37 ● India was going to join the path in which double-digit growth would persist for several decades. ● Firms launched new projects worth lakhs of crores, particularly in infrastructure-related areas such as power generation,steel, and telecoms, sett
### Page 38: BANKING
- **Key Concepts & Entities**: ● According to 26th Financial Stability Report (FSR) (Dec 2022), A sharp rise in slippage has major impact on, Low slippage or no slippage in asset quality, Slippage in Banking has decreased., ● Increase in loan write-offs, Rectification, Asset Quality Review, Restructuring
- **Core Sub-Topic Detail**: 38 ● According to 26th Financial Stability Report (FSR) (Dec 2022): ● The gross non-performing asset (GNPA) ratio of scheduled commercial banks (SCBs) fell to a seven-year low of 5.0 percent and net non-performing assets (NNPA) have dropped to 10-yea
### Page 39: BANKING
- **Key Concepts & Entities**: SARFAESI Act 2002, Insolvency and Bankruptcy Code 2016, ● Debt Recovery Tribunals (DRTs), ● Credit Information Bureau (2000), ● Lok Adalats (2001), ● Sarfaesi Act, 2002, ○ lenders having SARFAESI powers, ● Asset Reconstruction Companies (ARC)
- **Core Sub-Topic Detail**: 39 ● SARFAESI Act 2002 ● Insolvency and Bankruptcy Code 2016 ● Debt Recovery Tribunals (DRTs): The DRTs and Debts Recovery Appellate Tribunals (DRATs) were established under the Recovery of Debts and Bankruptcy Act (RDB Act), 1993 with the specific o
### Page 40: BANKING
- **Key Concepts & Entities**: ● D (DE-stressing), ● E (Empowerment), ● F (Framework of Accountability), ● Governance reforms, whenever required.  For example, ● Strategic debt restructuring (SDR) (2015), ● Asset Quality Review (2015), ● Sustainable structuring of stressed assets (S4A)(2016)
- **Core Sub-Topic Detail**: 40 the liquidity in the stressed banks. The money invested by banks in recapitalization bonds is classified as an investment which earns them an interest ● D (DE-stressing): Debt Recovery Tribunals (DRT) will be set up to fasten the recovery of bad l
### Page 41: BANKING
- **Key Concepts & Entities**: ● The duties of the authorities will include, ● The Board will regulate, ● The Board will consist of, following order of precedence
- **Core Sub-Topic Detail**: 41 Insolvency Professional Agencies The agencies conduct examinations to certify the insolvency professionals and enforce a code of conduct for their performance. Information
### Page 42: BANKING
- **Key Concepts & Entities**: PIRP may be initiated only by debtors., ● Alternative resolution plans may be invited if the base plan
- **Core Sub-Topic Detail**: 42 resolution process (CIRP) ● Under CIRP, a committee of creditors is constituted to decide on the insolvency resolution. ● The committee may consider a resolution plan which typically provides for the payoff of debt by merger, acquisition, or restr
### Page 43: BANKING
- **Key Concepts & Entities**: ● Bad Bank, ● Prompt Corrective Action (PCA)  framework, ● The indicators which would be used for the assessment of D-SIBs are, Size, Interconnectedness, Substitutability, Complexity, ● Domestic Systemically Important Banks (D-SIBs)  in India
- **Core Sub-Topic Detail**: 43 voting shares) to terminate PIRP and instead initiate CIRP. ● Bad Bank: In the budget 2021, the government has proposed a bad bank-like structure to better manage non-performing loans. Accordingly, National Asset Reconstruction Company Limited (NA
### Page 44: BANKING
- **Key Concepts & Entities**: Arguments in favour of  Bad Bank, Concerns / Challenges, Public Sector Asset Rehabilitation Agency (PARA), entities to acquire stressed assets from banks and then sell them in the market
- **Core Sub-Topic Detail**: 44 Arguments in favour of  Bad Bank: ● It will help relieve the banks of their NPAs and help the corporate to settle their debts. o Once stressed assets are sold to a Bad bank, the RBI can press harder on banks to pass on its rate cuts. o A single go
### Page 45: BANKING
- **Key Concepts & Entities**: Need for NARCL-IDRCL Structure, Working of NARCL-IDRCL and Guarantee Offered, Benefits of NARCL, Challenges with NARCL, Conclusion
- **Core Sub-Topic Detail**: 45 Need for NARCL-IDRCL Structure: ● Various available resolution mechanisms, including Insolvency and Bankruptcy Code (IBC), have proved to be useful. ● However, considering the large number of NPAs, additional alternatives are needed and thus, the 
### Page 46: BANKING
- **Key Concepts & Entities**: ● In technical terms, Bad loans are also referred to as NPAs. A loan is treated as NPA when, Associated Terms, Major recommendations of the committee, ● Reduction in the SLR and CRR, ● Phasing out Directed Credit Programme, ● Interest Rate Determination, ● Structural Reorganisations of the Banking sector, ● Establishment of the ARF Tribunal
- **Core Sub-Topic Detail**: 46 Bad Loan ● All such loans which banks failed to recover are categorised as Bad debts/ Bad loans. ● In technical terms, Bad loans are also referred to as NPAs. A loan is treated as NPA when: ○ Interest and/ or instalment of principal remains overdu
### Page 47: BANKING
- **Key Concepts & Entities**: ● More Freedom to Banks, Major recommendations of the Committee, ● Stronger banking system, ● Narrow Banking, ● Reform in the role of RBI, ● Government ownership, ● NPAs, ● Capital Adequacy Ratio
- **Core Sub-Topic Detail**: 47 ● More Freedom to Banks: In order to improve the working of the banks, the committee recommended that each bank should be free and autonomous. NARASIMHAM COMMITTEE II (1998) ● This Committee is also known as the Banking Sector Committee. ● The tas
### Page 48: BANKING
- **Key Concepts & Entities**: ● Inflation, ● Inflation Target, ● Monetary Policy Committee (MPC), ● Open Market Operations (OMOs), ● Too many Public Sector Banks (PSBs), ● NPA Crisis, ● Global Banks, ● Cost Efficiency
- **Core Sub-Topic Detail**: 48 ● Commit capital against customer protection risk.  It proposed the setting up of a unified Financial Redress Agency (FRA) that will handle customer Grievances across all financial products in coordination with their respective regulators. URIJIT 
### Page 49: BANKING
- **Key Concepts & Entities**: ● Temporary Relief, ● Setback to financial inclusion, ● Employee Concerns, ● Harmonisation of Technology
- **Core Sub-Topic Detail**: 49 ● Adverse impact on stronger banks-Forced mergers of the stronger banks with the weaker banks tend to take a toll on the operations of the strong banks. ● Temporary Relief: Merger could only give a temporary relief but not real remedies to problem
### Page 50: BANKING
- **Key Concepts & Entities**: RBI’s Paper on “Privatisation  of Public Sector Banks, NEED FOR FINANCIAL INCLUSION IN INDIA
- **Core Sub-Topic Detail**: 50 • Macroeconomic Stabilty- Lending by state-owned banks is highly significant than that of  private banks, especially in emerging and developing economies and thus the public sector banks contribute to macroeconomic stability. • Financial Inclusion
### Page 51: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 51 ● Financial Exclusion- There are multiple factors causing financial exclusion like  lack of surplus income, high transaction cost, lack of required documents to avail the services as well remoteness of the unserved population. ● Low Access-The wid
### Page 52: BANKING
- **Key Concepts & Entities**: RBI identified 6 strategic objectives of financial inclusion which are as follows, . Universal access to financial services;, . Providing basic bouquet of financial services;, . Access to livelihood and skill development;, . Financial literacy and education;, To achieve the above  vision, RBI identified certain milestones such as
- **Core Sub-Topic Detail**: 52 ● Aadhaar-enabled Payment Systems (AEPS) -It empowers a bank customer to use Aadhaar as his/her identity to access the respective Aadhaar enabled bank account and perform basic banking transactions like balance enquiry, cash withdrawal and deposit
### Page 53: BANKING
- **Key Concepts & Entities**: Liability Products and services, Asset Products and services, Digital Services, customer education, Banking Units, Cyber Security, Reporting Requirements, Digital Business Facilitator / Business Correspondent
- **Core Sub-Topic Detail**: 53 ● Reserve Bank of India (RBI) released Guidelines on Establishment of Digital Banking Units (DBUs) in 2022. ● A digital banking unit is a specialised fixed point business unit or hub, housing a certain minimum digital infrastructure for delivering
### Page 54: BANKING
- **Key Concepts & Entities**: Customer Grievances, solutions aligned with any of the following tracks, o Creditization, o Digitization, o Any Market, New business opportunities
- **Core Sub-Topic Detail**: 54 ● Customer Grievances: There should be adequate digital mechanism to offer real time assistance and redress customer grievances arising from business and services offered by the DBUs directly or through Business Facilitators / Correspondents. Diff
### Page 55: BANKING
- **Key Concepts & Entities**: To Increase User Experience, Categories of DFI's, into
- **Core Sub-Topic Detail**: 55 o Fincluvation will allow the start-ups to work with IPPB and DoP experts to develop solutions and conduct pilots using the postal network and IPPB’s technology stack. ● To Increase User Experience: Conventional model of technology procurement led
### Page 56: BANKING
- **Key Concepts & Entities**: NBFID, rupees.  Shares of NBFID may be held by, Note, Functions of NBFID include, Management of NBFID, Board include
- **Core Sub-Topic Detail**: 56 The Act establishes the National Bank for Financing Infrastructure and Development to support the development of long term non-recourse infrastructure financing in India. Key features of the Act ● NBFID: It will be set up as a corporate body with 
### Page 57: BANKING
- **Key Concepts & Entities**: . Other banks retain their deposits with the RBI., Select the correct answer using the codes given below, Answer, Q.- The Reserve Bank of India regulates the commercial banks in matters of, . Liquidity of assets, . Branch expansion, . Merger of banks, . winding-up of banks
- **Core Sub-Topic Detail**: 57 Functions of FSIB ● Selection and Appointment of Board of Directors of PSBs, FIs and Public sector Insurance companies. o It would also advise the government regarding the extension or termination of tenure of services of Board of directors of the
### Page 58: BANKING
- **Key Concepts & Entities**: Answer, Q- With reference to Urban Cooperative Banks in India, consider the following statements
- **Core Sub-Topic Detail**: 58 (c) 1 and 3 only (d) 1, 2 and 3 Answer :( c) Q.- The establishment of ‘Payment Banks’ is being allowed in India to promote financial inclusion. Which of the following statements is/are correct in this context? (2016) 1. Mobile telephone companies 
### Page 59: BANKING
- **Key Concepts & Entities**: Answer, (Q).‘Basel III Accord’ or simply ‘Basel III’, often seen in the news, seeks to (2015), (Q). Consider the following statements, . CAR is decided by each individual bank., statements
- **Core Sub-Topic Detail**: 59 (Q).What is/are the facility/facilities the beneficiaries can get from the services of Business Correspondent (Bank Saathi) in branchless areas? (2014) 1. It enables the beneficiaries to draw their subsidies and social security benefits in their v
### Page 60: BANKING
- **Key Concepts & Entities**: Answer, . The Governor of RBI is the Chairman of BBB., Select the correct answer using the code given below, Q) The basic aim of Lead Bank Scheme is that, (Q) Consider the following statements
- **Core Sub-Topic Detail**: 60 (Q). The Chairman of public sector banks are selected by the (2019) (a) Banks Board Bureau (b) Reserve Bank of India (c) Union Ministry of Finance (d) Management of concerned bank Answer: (a)
### Page 61: BANKING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 61 Mains 1. Pradhan Mantri Jan Dhan Yojana (PMJDY) is necessary for bringing the unbanked to the institutional finance fold. Do you agree with this for financial inclusion of the poor section of Indian society? Give arguments to justify your opinion.

---

## MODULE: External-Sector-Final---Copy_1694077452.pdf
- **Total Pages**: 40 pages
- **Target Repository Display**: Display 16 (Balance of Payments, CAD, Convertibility, Exchange Rates, WTO & FTAs)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: Economy Handouts
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1. Introduction .................................................................................................................................................................................. 3 2. Balance of payments (BOP) ........................
### Page 2: Economy Handouts
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: Purpose of the Foreign Exchange Reserve ........................................................................................................................ 22 10. Exchange Rate Management System ..................................................
### Page 3: Economy Handouts
- **Key Concepts & Entities**: to promote exports, Foreign Investment, A country's balance of payments is a, It includes transactions in goods, services, It is a statistical record of the existence, When all the elements of BOP are, ● Example, ● Significance of BOP, ● There are two main elements in Balance of Payment
- **Core Sub-Topic Detail**: Page No. 3 EXTERNAL SECTOR INTRODUCTION External sector deals with a country’s interaction with other nations via exports, imports and capital flows. It also deals with the interactions with global financial and trade institutions. This twin channels
### Page 4: Economy Handouts
- **Key Concepts & Entities**: ● Components, ○ Visible Trade, ○ Invisible Trade, It is the inflow and outflow of, ● Example  includes, Medical tourism is one of the, Payments of interest on foreign
- **Core Sub-Topic Detail**: Page No. 4 ● Components: Current Account includes: ○ Visible Trade: Inflow and outflow of goods between countries. ○ Invisible Trade:  Inflow and outflow of services between countries. ○ Unilateral Transfers ○ Investment income (Income from factors s
### Page 5: Economy Handouts
- **Key Concepts & Entities**: ● Capital Account is used to, ● Several ways of making FDI like, ● For the remaining sectors, Foreign Investment is permitted either through, ○ A.Automatic Route, Medical devices, Banking & Public sector
- **Core Sub-Topic Detail**: Page No. 5 ● The capital account components include foreign investment such as FDI and FPI, immovable properties, intangible assets trade credits, borrowings from other countries, banking capital, changes  in the foreign exchange reserve etc. ● The N
### Page 6: Economy Handouts
- **Key Concepts & Entities**: Petroleum Refining (By PSUs), Broadcasting Content Services, Securities Market, Trading, Power exchange, Core Investment Company, Pension, operations)
- **Core Sub-Topic Detail**: Page No. 6 Petroleum Refining (By PSUs): 49% Broadcasting Content Services: 49% Gambling and Betting including casinos Infrastructure
### Page 7: Economy Handouts
- **Key Concepts & Entities**: example, Trade gap = Exports - Imports, ● There are two sources of income received by people in a country
- **Core Sub-Topic Detail**: Page No. 7 ● Central bank of the country uses official Reserve asset to settle the deficits and surpluses that arises in the other two categories (Current and Capital Account) ● A change in reserves serves as the financing item in India’s BOP. So, an
### Page 8: Economy Handouts
- **Key Concepts & Entities**: ISSUE1, countries like India. Some of the impacts are discussed below, ● Inflation
- **Core Sub-Topic Detail**: Page No. 8 INDIA’S CURRENT ACCOUNT DEFICIT ● From 2001-04: India had Current Account Surplus  because, it was a time before the USA’s subprime crisis when global economy boom had increased our exports). But then India  started  to have deficit. India
### Page 9: Economy Handouts
- **Key Concepts & Entities**: ● Encouraging Domestic Production, ISSUE 2, Hike in Custom duty on gold imports., There are various factors which could cause a current account deficit
- **Core Sub-Topic Detail**: Page No. 9 INDIA’S EFFORT TO REDUCE INDIA’S OIL IMPORT DEPENDENCE ● Encouraging Domestic Production: Before the 1991’s LPG reforms, only ONGC and other Public sector companies were allowed to explore the oil, gas and hydrocarbon reserves in India. Bu
### Page 10: Economy Handouts
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: Page No. 10 economies, this may be especially true as economic growth may coincide with changes in tastes towards luxury and higher-tech goods, which are often imported from developed nations. ● Extended periods of high inflation: Extended periods of
### Page 11: Economy Handouts
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: Page No. 11 MEASURES TO HANDLE CURRENT ACCOUNT DEFICIT ● The Current Account Deficit could be reduced by boosting exports and curbing non-essential imports such as gold, mobiles, and electronics. ○ Increasing exports is one of the most effective ways
### Page 12: Economy Handouts
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: Page No. 12 BALANCE OF TRADE VS BALANCE OF PAYMENT Balance of Trade Balance of Payment The balance of trade is a statement that summarizes a country's export and import of
### Page 13: Economy Handouts
- **Key Concepts & Entities**: understand this with an example, Error Omission by RBI = -100(USD), Overall Balance
- **Core Sub-Topic Detail**: Page No. 13 ● The country is said to be in a balance of payments equilibrium when the sum of its current account and its non-reserve capital account equals zero so that the current account balance is financed entirely by international lending. ○ A co
### Page 14: Economy Handouts
- **Key Concepts & Entities**: ● Income Adjustments, ● Trade Measure
- **Core Sub-Topic Detail**: Page No. 14 MEASURES TO CORRECT BOP DISEQUILIBRIUM AUTOMATIC MEASURES ● Price Adjusment: When there is an outflow of foreign exchange from a deficit country to a surplus country, there will be a fall in the money supply in the deficit country and an 
### Page 15: Economy Handouts
- **Key Concepts & Entities**: capital account deficit of $40 million. This implies that
- **Core Sub-Topic Detail**: Page No. 15 ● An overall BoP deficit, on the other hand leads to sale of foreign exchange reserves by the Central Bank which leads to depletion of its foreign exchange reserves, thereby lowering the money supply in the economy. ○ Let us consider an e
### Page 16: Economy Handouts
- **Key Concepts & Entities**: strategy can be identified as follows
- **Core Sub-Topic Detail**: Page No. 16 ● Gulf crisis: Due to invasion of Kuwait by Iraq, crude oil prices rose rapidly thereafter-from USD 15 per barrel in July 1990 to USD 35 per barrel in October 1990. As a result, India’s oil import bill increased by about 60 percent in 199
### Page 17: Economy Handouts
- **Key Concepts & Entities**: ■ Outcome
- **Core Sub-Topic Detail**: Page No. 17 ■ Outcome: IMF and World Bank pushed India  through reforms focused on five key areas of investment and trade regimes,the financial sector,taxation,and public enterprises. ■ They effectively ended four decades of central planning,signific
### Page 18: Economy Handouts
- **Key Concepts & Entities**: ● Example, exchange intervention, ○ Massive burden on the government
- **Core Sub-Topic Detail**: Page No. 18 EXCHANGE RATE SYSTEMS Fixed Exchange Rate Regime: Countries following the fixed exchange rate (also known as stable exchange rate and pegged exchange rate) system agree to keep their currencies at a fixed rate as determined by the Governm
### Page 19: Economy Handouts
- **Key Concepts & Entities**: Types of Managed Floating Exchange Rate Regime
- **Core Sub-Topic Detail**: Page No. 19 ○ If people know that the amount of reserves is inadequate, they would begin to doubt the ability of the government to maintain the fixed rate. ○ This may give rise to speculation of devaluation. ○ When this belief translates into aggress
### Page 20: Economy Handouts
- **Key Concepts & Entities**: ● Nominal Effective Exchange Rate (NEER), ○ Example
- **Core Sub-Topic Detail**: Page No. 20 TYPES OF EXCHANGE RATES ● Nominal Effective Exchange Rate (NEER): The nominal effective exchange rate (NEER) is the unadjusted weighted average rate at which one country's currency is exchanged for a basket of
### Page 21: Economy Handouts
- **Key Concepts & Entities**: ● Revaluation, buy products from the lowprice market and sell it in the high-price market. Let us simply, ● For example
- **Core Sub-Topic Detail**: Page No. 21 ● Depreciation of Currency: Depreciation of a currency occurs by forces of demand and supply in a country having a floating exchange rate system. ○ The loss in value of a country's currency in comparison to one or more international refer
### Page 22: Economy Handouts
- **Key Concepts & Entities**: ● The Foreign exchange reserves of India consists of below four categories, ○ Foreign Currency Assets, The gold standard broke down during World War 1.
- **Core Sub-Topic Detail**: Page No. 22 ● RBI is the custodian of the Foreign exchange reserves in India. ● The Foreign exchange reserves of India are India's holdings of cash, bank deposits, bonds, and other financial assets in currencies other than the Indian rupee. ● The For
### Page 23: Economy Handouts
- **Key Concepts & Entities**: included managed exchange rates, to run ever-growing deficits. He argued that
- **Core Sub-Topic Detail**: Page No. 23 ● It was replaced by the use of independent and uncoordinated trade policies of individual countries. These included managed exchange rates: devaluations of currencies and protectionism. ● The result was a trade war in which nations cheap
### Page 24: Economy Handouts
- **Key Concepts & Entities**: ● Paradox of US Dollar, ● Initially the price of SDR was fixed against the amount of gold but present mechanism, .00000
- **Core Sub-Topic Detail**: Page No. 24 Triffin proposed the creation of new reserve units. These units would not depend on gold or currencies, but would add to the world's total liquidity. Creating such a new reserve would allow the United States to reduce its balance of payme
### Page 25: Economy Handouts
- **Key Concepts & Entities**: For example, The statutory power for exchange control, This Act empowered the Reserve Bank, and
- **Core Sub-Topic Detail**: Page No. 25 Japanese Yen 7.59% -- Pound Sterling 7.44%
### Page 26: Economy Handouts
- **Key Concepts & Entities**: ● Pegged Regime (1971-1992), ● Liberalised Exchange Rate Management System (LERMS, 1992), The market determines the exchange rates.
- **Core Sub-Topic Detail**: Page No. 26 EVOLUTION OF EXCHANGE RATE IN INDIA ● Bretton Woods system (1947-1971): Also known as Par Value system. The rupee’s external par value with the par value system was fixed at 4.15 grains of fine gold. ● Pegged Regime (1971-1992): India had
### Page 27: Economy Handouts
- **Key Concepts & Entities**: India has full convertibility of rupee on current
- **Core Sub-Topic Detail**: Page No. 27 ● Public Debt: Government goes for large-scale deficit financing like market borrowing or borrowing from foreign countries in case of public debt. This can increase the money supply in the economy resulting in inflation. As a result, the 
### Page 28: Economy Handouts
- **Key Concepts & Entities**: has partial capital account convertibility. For example, ● Reason behind partial Capital Account Convertibility in India
- **Core Sub-Topic Detail**: Page No. 28 ○ Similarly, when an importer buys foreign currency from India’s foreign exchange market by exchanging rupee, it is current account convertibility ○ This is done majorly for executing trade in goods and invisibles. CAPITAL ACCOUNT CONVERT
### Page 29: Economy Handouts
- **Key Concepts & Entities**: goods in India. Measures taken by India since 2014 to boost the India’s export, ● It provides
- **Core Sub-Topic Detail**: Page No. 29 allocation of resources. Also increased openness to trade has been strongly associated with the reduction of poverty in most developing countries. INDIA’S FOREIGN TRADE POLICY It is a set of guidelines and instructions established by the 
### Page 30: Economy Handouts
- **Key Concepts & Entities**: ● Benifit, PRODUCTION-LINKED INCENTIVE (PLI) SCHEME
- **Core Sub-Topic Detail**: Page No. 30 ● They are regulated under SEZ policy (2000) and Special Economic Zone Act, 2005. ● Benifit: More exports, employment, economic growth. ● Draft Development of Enterprise and Service Hubs (DESH) Bill, 2022:  This bill will replace the curr
### Page 31: Economy Handouts
- **Key Concepts & Entities**: ●  Scope and objectives of TIES
- **Core Sub-Topic Detail**: Page No. 31 ● Important information related to more than 30 commodity groups exported to more than 200 countries of the world will be available. ● In the coming time, information related to district-wise exports will also be made available TRADE INFR
### Page 32: Economy Handouts
- **Key Concepts & Entities**: ● Multilateral- between more than two countries
- **Core Sub-Topic Detail**: Page No. 32 INDIA’S TRENDS IN IMPORT AND EXPORT TOP 10 EXPORT AND IMPORT COMMODITIES IN INDIA Rank Top 10 export commodities according to economic survey 2021-2022
### Page 33: Economy Handouts
- **Key Concepts & Entities**: ● Free trade agreement (FTA), ● Custom union (CU), ● Common market, India ratified the TFA in April 2016
- **Core Sub-Topic Detail**: Page No. 33 ● Free trade agreement (FTA): It is a trade bloc whose members have agreed to abolish tariffs, import quotas, and preferential treatment on the vast majority (if not all) of goods and services traded between them.
### Page 34: Economy Handouts
- **Key Concepts & Entities**: India has signed and ratified Sao Paulo protocol, Types of Non-Tariff Barriers, ○ Sanitary and Phytosanitary (SPS)
- **Core Sub-Topic Detail**: Page No. 34 ● It acts as a framework for the exchange of trade preferences among developing countries in order to promote intra-developing-country trade. ● In 2004, GSTP participants decided to launch the Third Round of negotiations, or "the São Paul
### Page 35: Economy Handouts
- **Key Concepts & Entities**: these, many foreign competitors can be restricted. For Example, ● Coverage
- **Core Sub-Topic Detail**: Page No. 35 these, many foreign competitors can be restricted. For Example: Domestic content Requirement under Jawaharlal Nehru National Solar Mission (JNNSM) was challenged in WTO. It was about utilizing the domestically manufactured solar modules a
### Page 36: Economy Handouts
- **Key Concepts & Entities**: ● Introduced, FOREIGN INVESTMENT IN INDIA, ● Function, Permanent members of the Board, To enhance the inflows of foreign investment, some policies further liberalised are
- **Core Sub-Topic Detail**: Page No. 36 ASIA-PACIFIC TRADE AGREEMENT (APTA) ● It is a preferential regional trade agreement formerly known as the Bangkok Agreement. ● APTA aims to promote economic development of its members through the adoption of mutually beneficial trade libe
### Page 37: Economy Handouts
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: Page No. 37 ● ‘Aviation’ sector allowed receiving 49% FDI under automatic route which also includes the public sector aviation company Air India. ● The ‘single-brand retail trading’ (SBRT) is now open for 100 per cent FDI under an automatic route. ● 
### Page 38: Economy Handouts
- **Key Concepts & Entities**: Individuals who are foreign equity holders.
- **Core Sub-Topic Detail**: Page No. 38 ○  Higher CAD puts the rupee under even more strain and raises the cost of borrowing abroad. QUANTITATIVE EASING ●  Quantitative easing means buying of assets by a nation's central bank in order to inject money into the financial system. 
### Page 39: Economy Handouts
- **Key Concepts & Entities**: Disadvantages of ECBs, (Q). Consider the following statements
- **Core Sub-Topic Detail**: Page No. 39 ● Another advantage is that ECB is, that it is a borrowing without giving control. The company's stakes shall not be diluted, despite the fact that they do not have to be of an equity nature. Because debtors will not have voting rights in
### Page 40: Economy Handouts
- **Key Concepts & Entities**: Answer, (Q). Consider the following, .Foreign currency convertible bonds, . Global depository receipts, . Non-resident external deposits
- **Core Sub-Topic Detail**: Page No. 40 (c) 1 and 3 only (d) 1, 2 and 3 Answer: (a) (Q). Consider the following: (2021) 1.Foreign currency convertible bonds

---

## MODULE: Financial-Market--FINAL-Final_1694077441.pdf
- **Total Pages**: 35 pages
- **Target Repository Display**: Display 08 (Money vs Capital Markets, T-Bills, Equity, Bonds, SEBI)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: FINANCIAL MARKET
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT FINANCIAL MARKET 1. Financial Market ............................................................................................................................................ 3 2. Functions of Financial Market............................
### Page 2: FINANCIAL MARKET
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Impact of bond yield ............................................................................................................................. 22 Major factors impacting bond yield ...............................................................
### Page 3: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Mobilization of Savings and Channeling them into the most Productive Uses, ●  Facilitating Price Discovery, ●  Providing Liquidity to Financial Assets, ●  Reducing the Cost of Transactions
- **Core Sub-Topic Detail**: 3 Financial Market ● Financial market can be defined as ‘a transmission mechanism between investors (or lenders) and the borrowers (or users) through which transfer of funds is facilitated.’ ● It consists of individual investors, financial institutio
### Page 4: FINANCIAL MARKET
- **Key Concepts & Entities**: ●        Examples, Money Market is a market for short-term funds.
- **Core Sub-Topic Detail**: 4 Difference Between Money Market and Capital Market Money Market Capital Market It deals with short-term funds (having maturity up to 364 days or less). ●        Examples: T- bills, commercial papers,
### Page 5: FINANCIAL MARKET
- **Key Concepts & Entities**: corporates. Some of the key functions of the money market in India are, ● Facilitating short-term borrowing and lending, ● Providing liquidity, ● Determining short-term interest rates, ● Offering investment opportunities, ● Helping the government to manage its finances, ● Enabling monetary policy transmission, ● Managing liquidity in the banking system
- **Core Sub-Topic Detail**: 5 ●  In India, the Money Market consists of the Reserve Bank of India, Commercial Banks, Cooperative Banks and other specialized financial institutions. ○ The RBI is the leader of the money market in India. ○ Some Non-Banking Financial Companies and 
### Page 6: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Example, ○ Interbank call money market, Call money market is highly risky and volatile., ● Note, ● Tenure
- **Core Sub-Topic Detail**: 6 ● The rate of interest paid on call money is called the call rate. ● It is mainly used by the banks to meet their temporary requirements of cash. It is the inter-bank funds market in India. ○ Banks borrow and lend money from each other normally on 
### Page 7: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Low risk, ● Liquidity, ● Discounted instrument, ● Taxation, ● Example of Commercial Paper in India
- **Core Sub-Topic Detail**: 7 ● Low risk: Since the T-bills are issued by the government of India, they are considered low-risk investments. ● Liquidity: T-bills are highly liquid and can be easily bought and sold in the secondary market. ● Discounted instrument: T-bills are is
### Page 8: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Maturity, ● Denomination, ● Ratings, ● Discount rate, ● Example
- **Core Sub-Topic Detail**: 8 ○ Let's say a company ABC Ltd. wants to raise funds for its working capital requirements. ABC Ltd. approaches a merchant banker, who helps the company issue CPs worth Rs. 10 crores with a maturity of 90 days. The CPs are issued at a discount rate o
### Page 9: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Acceptance, Interest Rate Benchmarks, LIBOR, Use of LIBOR, Controversy associated with it, unorganized money market in India can be further divided into three categories
- **Core Sub-Topic Detail**: 9 Features of Trade Bills in India ● Issuer: The seller of goods or services can issue a trade bill to the buyer, indicating the amount due for the transaction. ● Acceptance: The buyer can accept the trade bill, which means that they agree to pay the
### Page 10: FINANCIAL MARKET
- **Key Concepts & Entities**: 1. Unregulated Non-Bank Financial Intermediaries, Chit funds (fraternity fund), Nidhi Companies, ■  Amendments, ■ Minimum members, ■ Minimum net owned funds, ■ Restrictions on lending and borrowing, ■ Deposits
- **Core Sub-Topic Detail**: 10 1. Unregulated Non-Bank Financial Intermediaries: They work in the form of chit funds, Nidhi companies and loan companies. ● Chit funds (fraternity fund) ○ Chit funds are a popular type of savings institution in India. It is one of the main parts 
### Page 11: FINANCIAL MARKET
- **Key Concepts & Entities**: 3.  Money Lender, ● Example, ○ Zomato Limited, ○ SBI Cards and Payment Services Limited, ○ Indian Railway Finance Corporation Limited
- **Core Sub-Topic Detail**: 11 3.  Money Lender:  They constitute the most localized form of money market in India and operate in the most exploitative way with very high rates of interest. Capital Market ● The long-term financial market (both equity and debt) of an economy is 
### Page 12: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Few examples of preferential issues in India, ● Let us understand it with an example
- **Core Sub-Topic Detail**: 12 raised Rs 4,633 crore ($626 million) through the issuance of shares at a price of Rs 26 per share. Follow on public offer (FPO) ● If a company had already issued IPO shares previously and is again issuing more additional shares to obtain more capi
### Page 13: FINANCIAL MARKET
- **Key Concepts & Entities**: 1. Equity shares, Equity shares is also known as an ordinary share., Equity shareholders also have voting rights., ● Example, 2. Preference shares, They have no voting rights in a company., ● Here is an example of preference shares
- **Core Sub-Topic Detail**: 13 Types of Shares 1. Equity shares: Equity is an instrument for its owner for share in profits (and losses). ● Equity shares is also known as an ordinary share. ● Through these shares, the company raises capital for its business. ● Ownership to the 
### Page 14: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Example
- **Core Sub-Topic Detail**: 14 ● The price, riskiness and function of the derivative depend on the underlying assets since whatever affects the underlying asset must affect the derivative. ● Derivatives are mostly used in developed economies ● The most common types of derivativ
### Page 15: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Example
- **Core Sub-Topic Detail**: 15 near future, but does not want to sell the shares outright because of the potential risk and loss involved. Instead, the trader decides to purchase a put option on the stock. ○ In this case, the trader purchases a put option on 1,000 shares of the
### Page 16: FINANCIAL MARKET
- **Key Concepts & Entities**: Swaps are not used in equity markets in India, ● Example
- **Core Sub-Topic Detail**: 16 Swaps ● A swap is a type of derivative contract in which two parties agree to exchange cash flows or liabilities based on an underlying asset, interest rate, or currency. ● Swaps contracts are over-the-counter primarily between financial instituti
### Page 17: FINANCIAL MARKET
- **Key Concepts & Entities**: ○ For example, ● Example, ●  Face value, ● Coupon rate, ● Tenure, Coupons are the interest rate paid on the bonds., ● For example, These are the bonds that pay zero interest.
- **Core Sub-Topic Detail**: 17 ○ If they expect that currency to strengthen significantly in coming years, a swap will  help limit their cost in repaying that borrowed currency Bond ● It is a long term debt instrument in which an investor (public) loans money to an entity (corp
### Page 18: FINANCIAL MARKET
- **Key Concepts & Entities**: They are substitutes for holding physical gold., Features
- **Core Sub-Topic Detail**: 18 Sovereign bonds ●  It is a debt instrument issued by the government to meet its expenditures ● Like other bonds, sovereign bonds also promise to pay its buyer a certain amount of interest for a stipulated number of years and repay the face value o
### Page 19: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Example
- **Core Sub-Topic Detail**: 19 ● Blue bonds offer an opportunity for private sector capital to be mobilized to support the blue economy. ● India can deploy blue bonds in various aspects of blue economy like oceanic resource mining, sustainable fishing, national offshore wind en
### Page 20: FINANCIAL MARKET
- **Key Concepts & Entities**: Features of Masala Bond, ● RBI mandates the proceeds raised from these bonds cannot be used, It is a legally binding contract, These bonds are commonly, ● Example
- **Core Sub-Topic Detail**: 20 ● Features of Masala Bond According to RBI ● Any corporate and Indian bank is eligible to issue rupee denominated bonds overseas ● RBI mandates the proceeds raised from these bonds cannot be used: ○ In real estate activities, not including the dev
### Page 21: FINANCIAL MARKET
- **Key Concepts & Entities**: Benefits, ● New concept, ● Limited market, ● High costs, ● Lengthy process, ● Lack of awareness, an example
- **Core Sub-Topic Detail**: 21 ○ In the Budget 2022-23, the government has allowed the use of surety insurance bonds as a substitute for bank guarantees in case of government procurement and also for gold imports. ○ Insurance Regulatory and Development Authority of India (IRDAI
### Page 22: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Slowdown in the economy, ● Stock market, ● Exchange rate, ● Cost of borrowing
- **Core Sub-Topic Detail**: 22 ● Suppose a buyer ‘A’ buys bond of Rs 30 @10% yearly, from the government. It means the government will be liable to pay an interest of Rs 3 (yearly) to the borrower. Bond yield, in this case, is 10%. Now ‘A’ wants to sell the bond. The selling of
### Page 23: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Example, ● Convertible debentures, ● Non-convertible debentures
- **Core Sub-Topic Detail**: 23 ○ For example, if the bond yield on government bonds increases, it can lead to an increase in the interest rate on government loans, which can make it more expensive for the government to finance its operations. Major factors impacting bond yield 
### Page 24: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Redeemable debentures, ● For example
- **Core Sub-Topic Detail**: 24 ● Redeemable debentures: Redeemable debentures are issued for a specific period of time and are redeemed by the company on the maturity date. ○ For example, a company may issue 5-year redeemable debentures that are redeemed on the fifth year of th
### Page 25: FINANCIAL MARKET
- **Key Concepts & Entities**: There are two types of DRs, ● For example, ● Example
- **Core Sub-Topic Detail**: 25 Types of DRs There are two types of DRs: American Depositary Receipts (ADRs) and Global Depositary Receipts (GDR) American Depositary Receipts (ADRs) ● ADRs are issued in the United States and traded on US stock exchanges. ● These are issued by US
### Page 26: FINANCIAL MARKET
- **Key Concepts & Entities**: between A, B and C in the ratio of 1, ● Example
- **Core Sub-Topic Detail**: 26 ○ The FII then invests in the Indian stocks on behalf of the investor, and the investor receives returns based on the performance of the underlying securities. ○  The investor does not need to register with SEBI or comply with other regulatory req
### Page 27: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Bharat Bond, ○ Benifits
- **Core Sub-Topic Detail**: 27 ■ Bharat 22 is an Exchange Traded Fund (ETF) launched by the Government of India in November 2017. It is managed by ICICI Prudential Asset Management Company and tracks the performance of the Bharat 22 Index, which includes 22 blue-chip companies 
### Page 28: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Working, ■ Example, INVIT is similar to REIT and the mutual funds., ● Example
- **Core Sub-Topic Detail**: 28 ● It provides a regular income stream along with reduced portfolio volatility and dividends and wealth accumulation. ● As a result of it being a listed entity, it is bought and sold with ease providing great liquidity. It is a natural hedge agains
### Page 29: FINANCIAL MARKET
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 29 ● The term seed suggests that this is a very early investment, meant to support the business until it can generate cash of its own or until it is ready for further investments Types of Investors Qualified Institutional Investors(QII) ● Those Inves
### Page 30: FINANCIAL MARKET
- **Key Concepts & Entities**: India's Leading Stocking Exchanges, SENSEX is the popular index of BSE., ● Example, ● However, sometimes index can also be dictated by market sentiment. For Example, ● Working, ○ Listing, ○ Issuing bonds
- **Core Sub-Topic Detail**: 30 ○ For example, Suppose Price of Café Coffee Day share today is Rs 60. However, the investor speculates it to fall to Rs 50 in the future. So, he will sell more Café Coffee Day shares now. Stock Exchange and Indices ● Stock exchange is a platform w
### Page 31: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Additional requirements, Benefits of SSE, ○ Accessing funds, ○ Better utilization of funds, ○ Greater visibility, It is currently headquartered in Mumbai., ●  Composition, ●    Functions
- **Core Sub-Topic Detail**: 31 ● Eligibility: For being eligible to be listed on SSE, a social enterprise has to be engaged in a social activity out of several broad activities. ● Non-eligibility: A social enterprise does not include corporate foundations, political or religiou
### Page 32: FINANCIAL MARKET
- **Key Concepts & Entities**: This created a level playing field., . Investor Protection Fund (IPF), . Unified Bond Market, Bond Buying Institution announced in Budget-2021, RBI launched “Retail Direct Scheme” in 2021., In 2015, FMC  merged with SEBI., ● Example
- **Core Sub-Topic Detail**: 32 ● This created a level playing field. 5. Investor Protection Fund (IPF) ● SEBI requires Stock exchanges (BSE, NSE etc) and commodity exchanges (NSEL, MCX etc) to set up Investor Protection Fund. ● IPF is set up by Inter-connected Stock Exchange (I
### Page 33: FINANCIAL MARKET
- **Key Concepts & Entities**: ● Spot Market, ○ Example, ● Futures Market, Dabba Trading / Bucketing / Box Trading
- **Core Sub-Topic Detail**: 33 Spot Market and Futures Market Physical trading and derivatives trading in commodity markets can include spot prices, forwards, futures, and options on futures. ● Spot Market: The spot market is where commodities are traded for immediate delivery.
### Page 34: FINANCIAL MARKET
- **Key Concepts & Entities**: Insider Trading, Employee Stock Option Plan, Penny stocks, Answer, (Q). Convertible Bonds, consider the following statements
- **Core Sub-Topic Detail**: 34 unscrupulous broker. The broker may or may not execute those orders in the actual DEMAT account. Hence, an investor might be prone to scam. o In dabba trading, traders place bets on stocks, commodities, or currencies with unregulated brokers who o
### Page 35: FINANCIAL MARKET
- **Key Concepts & Entities**: Answer, (Q). With reference to India, consider the following statements, (Q). With reference to the Indian economy, consider the following statements, (Q). Consider the following statements
- **Core Sub-Topic Detail**: 35 1. As there is an option to exchange the bond for equity, Convertible Bonds pay a lower rate of interest. 2. The option to convert to equity affords the bondholder a degree of indexation to rising consumer prices.

---

## MODULE: Growth-and-Development--FINAL-Final_1694077628.pdf
- **Total Pages**: 32 pages
- **Target Repository Display**: Display 03 & Display 04 (Growth vs Development, HDI, MPI, Green GDP, SDGs)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT GROWTH AND DEVELOPMENT 1. Economic Growth .......................................................................................................................................... 3 2. Economic development .................................
### Page 2: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Difference between Planning Commission and NITI Aayog ............................................................. 24 Major Achievements of NITI Aayog ................................................................................................
### Page 3: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: ECONOMIC GROWTH AND ECONOMIC DEVELOPMENT, Product
- **Core Sub-Topic Detail**: 3 ECONOMIC GROWTH AND ECONOMIC DEVELOPMENT ECONOMIC GROWTH ● Economic growth measures the change in the output or GDP over a period of time. ○ It refers to an increase in the production of goods and services in an economy. ○ It includes an increase i
### Page 4: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 4 of life of the population. Measurement Economic Growth is measured
### Page 5: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Its values varies between 0 and 1, The ranking is based on following parameters
- **Core Sub-Topic Detail**: 5 ● IHDI indicates a percentage loss in HDI due to inequality. Gender Development Index (GDI) ● The index measures gender inequalities in achievement in three basic dimensions of human development. ○ Health- measured by female and male life expectanc
### Page 6: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: ● It has following components, ○ Planning is a process
- **Core Sub-Topic Detail**: 6 ● Huge Population Burden - Indian Population is continuously rising. This creates an additional burden on the resources of the country. ○ Currently, India is the world's second largest most populous country, and is expected to overtake China in 202
### Page 7: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: ● Generally, there are two approaches to planning, It was published in 1944-45.
- **Core Sub-Topic Detail**: 7 ● The planning process itself can be described as an exercise in which a government ○ first chooses social objectives, ○ then sets various targets (i.e., economic targets), and ○ finally organises a framework for implementing, coordinating and moni
### Page 8: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: It was formulated by MN Roy in 1945., The common minimum programmes of the United Front, ● Economic Growth, ● Poverty Alleviation, ● Employment Generation, ● Controlling Economic Inequality, ● Modernisation, ● Reducing Regional Disparities
- **Core Sub-Topic Detail**: 8 more on the development of heavy and large industries, centralised planning and the dominant role of the State in the economy. People’s Plan ● It was formulated by MN Roy in 1945. ● The plan was based on Marxist socialism and advocated the
### Page 9: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Planning within democracy, People are associated at every step in the, At the planning stage, the most extensive, Plans prepared by the Planning Commission, All economic activities are centrally, A country's entire planning process is, It is called ‘planning from above’., Without
- **Core Sub-Topic Detail**: 9 Democratic Vs. Totalitarian Democratic planning ● Planning within democracy ● People are associated at every step in the formulation and implementation of the plan. ● At the planning stage, the most extensive
### Page 10: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: The coordination of various economic units is, The government provides all types of services, The state does not compel the private sector, Communist China was the purest example of, maintained continuity in their implementation. These are, Performance of the plan
- **Core Sub-Topic Detail**: 10 policies of indicative nature is also
### Page 11: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Challenges faced during the plan, Performance of the plan, Reasons of failure of plan, Salient features of this plan
- **Core Sub-Topic Detail**: 11 o The plan achieved a 3.6% growth rate. SECOND PLAN (1956-61) ● Focus area- Rapid industrialisation with a focus on heavy industries and capital goods. ● Based on- Mahalanobis model (developed by PC Mahalanobis). ● Challenges faced during the plan
### Page 12: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Performance of the plan, Prepared by- D.D. Dhar, Highlights of this plan, Criticism of this plan, Focus areas
- **Core Sub-Topic Detail**: 12 o subsidy-induced higher non-plan expenditures o ‘nationalisation’ and greater control and regulation of the economy (nationalisation of 14 banks in 1969) o Beginning of Green Revolution ● Performance of the plan o The plan achieved a 3.33% growth
### Page 13: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Achievement, Major suggestions given under the plan were, Highlights of the plan
- **Core Sub-Topic Detail**: 13 o Generating employment through “social justice” ● The plan supported democratic decentralisation to promote development. ● By the end of the Plan, India had a highly unfavourable balance of payments situation as o The government took heavy foreig
### Page 14: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Performance, Focus area- Inclusive growth, Formulated by- C. Rangarajan, Challenges faced during the plan, Focus area- Inclusive and sustainable growth, Targets under the plan
- **Core Sub-Topic Detail**: 14 ● The issue of fiscal consolidation became a top priority of the governments for the first time, with its focus on following issues o Sharp reduction in revenue deficit of the government; o Cutting down subsidies, wages,pensions, PF etc. o Collect
### Page 15: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Implementation of the scheme, Recommendation of work, Against Separation of Powers, Issues related to implementation
- **Core Sub-Topic Detail**: 15 TWENTY-POINT PROGRAMME ● It is the second central plan which was launched in July,1975 and restructured in 1982, 1986 and again in 2006. ● The programme was conceived for coordinated and intensive monitoring of a number of schemes implemented by t
### Page 16: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Issues of corruption and favouritism, Against decentralisation, Lack of ‘Perspective’ in Planning, Highly centralised nature of Planning, Lop-sided employment strategy, Excessive emphasis on PSUs
- **Core Sub-Topic Detail**: 16 o No accountability of expenditure in terms of quantity and quality of the works executed. o Delay in issuing work orders in 57% of the works. (Work orders should be issued within 45 days of the receipt of recommendation of a MP) o Extension of ti
### Page 17: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Agriculture overshadowed by the industry, Faulty Industrial location policy, Wrong financial strategy, Politicisation of the Planning process, The principle of function sharing, The principle of financial decentralisation, The principle of administrative decentralisation, The principle of public participation
- **Core Sub-Topic Detail**: 17 o After the economic reforms, the government’s focus towards privatisation has only increased as it has opened almost every sector to the private industry to enhance competition. ● Agriculture overshadowed by the industry o Though the plans were h
### Page 18: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 18 ● By the mid-1960s, the states were given the power to plan by the Centre, advising them that they should promote planning at the lower levels of the administrative strata, too, i.e., at the district level planning. ● After 1992, the lower levels 
### Page 19: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: The relevance of block-level planning is based on, Financial constraints, Poor implementation of lower level plans, Lack of People’s participation
- **Core Sub-Topic Detail**: 19 BLOCK-LEVEL PLANNING ● Block is an important unit of micro-level planning. These development blocks were created to supervise the implementation of development plans under the Community Development Programme initiated during the First Five Year Pl
### Page 20: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Participatory Democracy, o Example, Social Inclusion, Diversification, Resource mobilisation
- **Core Sub-Topic Detail**: 20 acts which gave constitutional status to Panchayati Raj Institutions and Urban Local Bodies respectively. ● Though the planning at the central and the state levels are still extra constitutional activities, it has become constitutional at the leve
### Page 21: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Improves work culture, o Example, Better crisis management, Integration of Plans of different tiers, Managing information, The Commission was an advisory body., NDC comprises of  the following members, Prime Minister (Chairman);
- **Core Sub-Topic Detail**: 21 ▪ A nature-Based solution to prevent disasters in the coastal areas. ▪ One District One Product initiative for economic development with locally available resources. ● Improves work culture
### Page 22: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Representatives of the union territories and, Note, ● Planning Commission was an extra-constitutional body, ● Centralised Planning, ● Domination of bureaucracy, ● Delayed Policymaking, ● Political Pressures
- **Core Sub-Topic Detail**: 22 ● Representatives of the union territories and ● The members of the NITI Aayog (erstwhile planning commission). Note: ● The Government of India has decided to scrap the NDC and vest its powers with the Governing Council NITI Aayog. But till date n
### Page 23: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 23 ● It was established in the same manner as the Planning Commission was created, i.e., by executive resolution. Therefore, it is neither a statutory nor a constitutional body but an executive body. ● It provides policy-related and directional input
### Page 24: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: It drafted, Three Year Action Agenda (2017-20)., Seven Year Strategy Document., Fifteen Year Vision Document (2017-32)., Strategy for New India @ 75 covering the period, It decided on, The amount of money should union, The amount of money the union
- **Core Sub-Topic Detail**: 24 DIFFERENCE BETWEEN PLANNING COMMISSION AND NITI AAYOG Planning Commission NITI Aayog It was mandated to prepare Five Year Plans. It drafted:
### Page 25: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Examples, ● E-Amrit, ● Atal Tinkering Labs (ATLs), ● Atal Incubation Centres (AICs)
- **Core Sub-Topic Detail**: 25 ● So far, based on NITI Aayog's recommendations, more than 30 CPSEs have been approved by the Cabinet Committee on Economic Affairs for in-principle strategic disinvestment Partnership with National and International
### Page 26: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 26 across India, CRITICISMS OF NITI AAYOG ● If NITI Aayog is a think-tank, it should maintain a respectable intellectual distance from the government. Instead, we see uncritical praise of the Government-sponsored schemes and programs. ● There is deep
### Page 27: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 27 o These reforms constituted Liberalisation, Privatization and Globalization (LPG) oriented policies. ● Primary goal of these reforms was to reduce the government’s control over the economy and become a market-oriented economy. LIBERALISATION ● Pro
### Page 28: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Direct taxes, Simplification, Trade policy reforms aimed at
- **Core Sub-Topic Detail**: 28 trains in India) Some goods could only be produced in small scale industries. Many goods produced by small scale industries have now been dereserved controls on price fixation and distribution of
### Page 29: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Rationale behind privatisation, Public Sector reforms, Promotion of Private Sector
- **Core Sub-Topic Detail**: 29 o Removal of licensing procedures for imports ▪ Import licensing was abolished except in case of hazardous and environmentally sensitive industries. ● Export duties have been removed to increase the competitive position of Indian goods in the inte
### Page 30: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: External Sector reforms, Financial sector reforms, Tax reforms, Factor market reforms, Public sector reforms, Reforms in Government and Public Institutions
- **Core Sub-Topic Detail**: 30 o It included ‘de-reservation’ and ‘de-licensing’ of industries, abolition of MRTP limit, abolition of compulsion of phased production, simplifying environmental laws for establishing industries etc. ● External Sector reforms o These included abol
### Page 31: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Increase in the GDP growth rate, On Employment, Impact on Agriculture, Impact on Industry, Disinvestment, Impact on fiscal balances
- **Core Sub-Topic Detail**: 31 IMPACT OF ECONOMIC REFORMS ON INDIA ● Increase in the GDP growth rate o The growth of GDP increased from 5.6 percent during 1980-91 to 6.4 percent during 1992- 2991 and 8.2 percent during 2007-2012. o This growth is mainly driven by the services s
### Page 32: GROWTH AND DEVELOPMENT
- **Key Concepts & Entities**: Impact on foreign trade, Answer
- **Core Sub-Topic Detail**: 32 o Economic reforms have placed limits on the growth of public expenditure especially in social sectors. o The reform policies involving tariff reduction have curtailed the scope for raising revenue through customs duties. o In order to attract for

---

## MODULE: Inclusive-Growth-FINAL-Final_1704623568.pdf
- **Total Pages**: 17 pages
- **Target Repository Display**: Display 04 & Display 22 (Inclusive Growth Pillars, Digital Public Infrastructure, Social Capex)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT INCLUSIVE GROWTH 1. Introduction .................................................................................................................................................... 2 Salient features of Inclusive Growth - .................
### Page 2: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Reduction in regional disparities., Participation from all sections of society., Non discrimination/Absence of discrimination., Since, Agriculture employs a large
- **Core Sub-Topic Detail**: 2 INCLUSIVE GROWTH INTRODUCTION ● As per OECD (Organization for Economic Co-operation and Development), Inclusive Growth is economic growth that is distributed fairly across society and creates opportunities for all. ○ It reflects economic growth, th
### Page 3: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 3 poverty showing a steep decline from 55.1% to 16.4%. ● Number of poor people needs to be further reduced by various poverty alleviation measures to realise inclusive growth. REDUCTION IN REGIONAL DISPARITIES ● It refers to differences in economic d
### Page 4: INCLUSIVE GROWTH
- **Key Concepts & Entities**: ● Lack of accessibility to core public services, ● High prevalence of malnutrition and undernourishment, ● Economic and Social Inequalities, ● Uneven economic growth across sectors and locations, ● Demand for skilled labour
- **Core Sub-Topic Detail**: 4 ● Firstly, governments should increase public and private investment in their citizens’ capabilities, which will help to enhance their rate of productivity growth. ● Secondly, governments should modernise national labour regulations and institution
### Page 5: INCLUSIVE GROWTH
- **Key Concepts & Entities**: ● Poverty, ● Unemployment and underemployment, ● Agriculture backwardness, ● Issues with social development, ● Regional disparities, ● Poor skilling and professional competencies
- **Core Sub-Topic Detail**: 5 ● Inter-state inequalities- Growth has been different across sectors and regions. For examples, Green Revolution has disproportionately benefited Western and Southern India when compared to Eastern India ● Impact of LPG reforms of 1991- Globalisati
### Page 6: INCLUSIVE GROWTH
- **Key Concepts & Entities**: ● Taxation, ● Continuous increase in social investments, Published by- World Economic Forum, ● It gives a measure of inequality based on three parameters and 12 indicators
- **Core Sub-Topic Detail**: 6 ○ As per the World Economic Forum, of the 13 million people who join India’s workforce each year, only one in four management professionals, one in five engineers, and one in 10 graduates are employable. ○ Schools even today are training students f
### Page 7: INCLUSIVE GROWTH
- **Key Concepts & Entities**: ● It is a composite index that includes the following social and environmental indicators, Published by- Walk Free foundation of Australia., ● Factors responsible for modern slavery, ● GDP, ● Gross Happiness Index, ● Human Development Index, Access to essential services,, Employment Generation,
- **Core Sub-Topic Detail**: 7 ○ Growth and development (4 indicators) ○ Inclusion (4 indicators) ○ Intergenerational Equity and sustainability (4 indicators) ● India ranked 62nd out of 74 emerging countries and was least inclusive among G-20 countries. SOCIAL PROGRESS INDEX ● I
### Page 8: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Skill-building,, Equality of opportunity, and, Poverty Reduction., ● Inclusiveness as Reducing Inequality, ● Inclusiveness as Empowerment, New India @75 vision has the following objectives for the inclusive growth
- **Core Sub-Topic Detail**: 8 ● Skill-building, ● Equality of opportunity, and ● Poverty Reduction. 12TH FIVE YEAR PLAN DISCUSSES THE FOLLOWING ASPECTS OF INCLUSIVENESS ● Inclusiveness as Poverty Reduction-So that adequate flow of benefits to the poor and the most marginalised.
### Page 9: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 9 Drinking water Skill development POLICY APPROACHES FOR INCLUSIVE GROWTH Since independence, the government has practised various types of policy measures. Growth Oriented Policy ● After independence, India’s economic planning started with growth or
### Page 10: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Arguments in Favour and Against UBI, Choice, Moral hazard (reduction in labour supply)
- **Core Sub-Topic Detail**: 10 Kerala government’s Kudumbashree initiative helped in women empowerment and reducing poverty. REASONS WHY INDIA HAS NOT BEEN ABLE TO ACHIEVE INCLUSIVE GROWTH IN THE ECONOMY Growth not able to achieve human development ● Though India has become the
### Page 11: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Better targeting of poor, Gender disparity induced by cash, Insurance against shocks, Implementation, Improvement in financial inclusion, Fiscal cost given the political economy of exit, ● Common governing principles are
- **Core Sub-Topic Detail**: 11 Better targeting of poor: As all individuals are targeted, exclusion error (poor being left out) is zero though inclusion error (rich gaining access to the scheme) is 60 percent Gender disparity induced by cash: Gender norms may regulate the shari
### Page 12: INCLUSIVE GROWTH
- **Key Concepts & Entities**: 8 Millennium Development Goals are, ● Eradicate Extreme Hunger and Poverty, ● Achieve Universal Primary Education
- **Core Sub-Topic Detail**: 12 ○ Living within environmental limits; ○ Integrated decision making (policy and legislation that works in a complementary way); ○ ‘Good’ governance that is democratic, transparent, inclusive, participatory and accountable; and ○ Responsible use of 
### Page 13: INCLUSIVE GROWTH
- **Key Concepts & Entities**: ●  Promote Gender Equality and Empower Women, ● Reduce Child Mortality, ●  Improve Maternal Health, ● Combat HIV/AIDS, Malaria and Other Diseases, ● Ensure Environmental Sustainability, ● Develop a Global Partnership for Development
- **Core Sub-Topic Detail**: 13 Enrolment and completion rates of girls in primary school have improved and are catching up with those of boys, as are elementary completion rates. At the national level, male and female youth literacy rate is likely to be at 94.81% and 92.47%. ● 
### Page 14: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Energy Efficiency Programmes, ● Standards & Labelling Programme
- **Core Sub-Topic Detail**: 14 6 Clean Water and Sanitation 7 Affordable and Clean Energy 8 Decent Work and Economic Growth
### Page 15: INCLUSIVE GROWTH
- **Key Concepts & Entities**: ● Small & Medium Scale Industries, ● Buildings, ● Industries, Impact of Energy Efficiency Programmes, Financial Inclusion, .       Pradhan Mantri Jan Dhan Yojana, .       Pradhan Mantri Jeevan Jyoti Beema Yojana, .       Pradhan Mantri Suraksha Beema Yojana
- **Core Sub-Topic Detail**: 15 appliances. It entails laying down minimum
### Page 16: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Select the correct answer using the codes given below, . Promoting Self-Help Groups, . Promoting Micro, Small and Medium Enterprises, . Implementing the Right to Education Act
- **Core Sub-Topic Detail**: 16 Q.  Pradhan Mantri Jan Dhan Yojana has been launched for (2015) (a) providing housing loan to poor people at cheaper interest rates (b) Promoting women’s Self Help Groups in backward areas (c) promoting financial inclusion in the country (d) provi
### Page 17: INCLUSIVE GROWTH
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 17 Q. “Access to affordable, reliable, sustainable and modern energy is the sine qua non to achieve Sustainable Development Goals (SDGs).” Comment on the progress made in India in this regard. (2018) Q. What are salient features of ‘inclusive growth’

---

## MODULE: Industrial-Policy-and-Manufacturing-FINAL-Final_1694077701.pdf
- **Total Pages**: 55 pages
- **Target Repository Display**: Display 13 & Display 14 (IPR 1948-1991, MSME Udyam, PLI Schemes, PM Gati Shakti, Disinvestment)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT INDUSTRIAL POLICY AND MANUFACTURING 1. Industrial Policy Aad Manufacturing .......................................................................................................... 3 2. Introduction ........................................
### Page 2: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Steel ............................................................................................................................................................... 32 Challenges of Steel Sector ....................................................
### Page 3: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 3 INDUSTRIAL POLICY AND MANUFACTURING INTRODUCTION • Industrial policy refers to the government's strategic efforts to promote the development and growth of specific industries or sectors within a country's economy. •
### Page 4: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● The then industrial sector was characterised by the following features, ● To promote industrialization, ● To promote economic growth, ● To achieve self-sufficiency, ● To promote balanced regional development, ● To encourage foreign investment
- **Core Sub-Topic Detail**: 4 NATURE OF INDIAN INDUSTRIAL SECTOR AT THE TIME OF INDEPENDENCE ● The Industrial sector in India at the time of independence was extremely underdeveloped due to centuries of colonial exploitation by the British. ● The then industrial sector was char
### Page 5: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● To promote innovation and technological development, ● To promote sustainable development, ● The evolution Industrial Policy of the Government of India can be classified into two phases, (1) Pre-1991 Industrial Policy, (2) New Industrial Policy, 1991 and Thereafter, INDUSTRIES CONFERENCE, 1947, ● The Government of India called an Industries Conference in December 1947 to, INDUSTRIAL POLICY RESOLUTION, 1948
- **Core Sub-Topic Detail**: 5 ● To promote innovation and technological development: The policy aims to promote innovation and technological development by providing incentives for research and development, promoting the adoption of new technologies, and creating a conducive en
### Page 6: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: (3) Sectors of government control, (4) Field of private enterprise, Note, INDUSTRIAL POLICY RESOLUTION, 1956, Objectives of IPR, 1956, Expansion of the public sector., Major Features of the IPR, 1956, Three schedules under IPR, 1956
- **Core Sub-Topic Detail**: 6 (3) Sectors of government control: 18 industries of national importance were included in this category. Some of the industries included- automobiles, heavy chemicals, heavy machinery, machine tools, fertilisers, electrical engineering, sugar, paper
### Page 7: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: INDUSTRIAL POLICY STATEMENT, 1977, Major features Industrial policy statement, 1977, (3) High technology industries, INDUSTRIAL POLICY STATEMENT, 1980, ● Some of the specific measures suggested in the Policy Statement are as follows
- **Core Sub-Topic Detail**: 7 ● With a view to prevent excessive concentration of industrial activity in the large industrial houses, this Statement gave preference to small and medium entrepreneurs over the large houses and foreign companies in setting up of new capacity parti
### Page 8: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: MAJOR FEATURES OF PRE-1991 INDUSTRIAL POLICY, ● Increased role of the State, ● Focus on capital goods sector, ● Inward Orientation, ● Protection of Indian industries from foreign competition, ● System of Licensing, ● Restrictions on foreign investment, ● Encouragement to Small scale industries
- **Core Sub-Topic Detail**: 8 ○ Promotion of Alternative Energy like solar energy, wind power, bio-gas, tidal power, etc. was delicensed. ○ Export Promotion through exemption of export-oriented units from MRTP Act and allowing duty free import of capital goods and raw materials
### Page 9: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: sectors, schedules, Schedule B, classification, industries, sector
- **Core Sub-Topic Detail**: 9 o Indiscriminate and indefinite protection of domestic industries from foreign competition. o Administrative hurdles inherent in a system of physical controls and multiple licensing regimes. o Poor performance of public sector enterprises etc. ● Th
### Page 10: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Industrial Licensing in India, namely, Industries Development and Regulation Act, 1951, Monopolies and Restrictive Trade Practices Act, 1969, Foreign Exchange Regulation Act, 1973, Need for New Industrial Policy in 1991, OBJECTIVES OF NEW INDUSTRIAL POLICY 1991, seeks to achieve the following objectives
- **Core Sub-Topic Detail**: 10 Industrial Licensing in India: ● Industrial Licensing is a written permission from the government to an industrial unit to manufacture goods specified in the permission letter. ● It also specifies such particulars as the location of the plant, goo
### Page 11: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Promotion of Foreign Investment, ● Reforms in Public Sector, ● Amendment to MRTP Act, ● Promotion of Small Sector Industries (SSI), ASSESSMENT OF NEW INDUSTRIAL POLICY (NIP), 1991, Strengths of NIP, 1991, Weaknesses of NIP, 1991, ● Overlooking Employment
- **Core Sub-Topic Detail**: 11 o Only 5 industry groups like generation of atomic energy, substances notified by the Department of Atomic Energy and railway sector where security and strategic concerns predominate were reserved exclusively for the public sector. ● Promotion of 
### Page 12: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Neglect of linkages Between Industry and Agriculture, ● No Exit Policy, ● Little Incentives for R&D, ● Improperly-defined industrial location policy
- **Core Sub-Topic Detail**: 12 ● Neglect of linkages Between Industry and Agriculture: The agriculture-based industries, which take machines from industrial sector and raw materials and manpower from the rural sector, did not received any special mention in the NIP. ● No Exit P
### Page 13: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 13 CONTRIBUTION OF THE MANUFACTURING SECTOR ● According to Economic Survey 2021-22, manufacturing, with an average share of 16.3 percent in nominal GVA over the last decade, has a dominant presence within the industrial sector o In 2020-21, the share
### Page 14: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Growth of labour-intensive industries, ● Power
- **Core Sub-Topic Detail**: 14 ● Due to a deficit in supply chain management, transportation, production planning, and maintenance, India's labour productivity is lower when compared to other nations such as China. ● There is a skill mismatch and low productivity of labour in I
### Page 15: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Promote MSMEs, NATIONAL MANUFACTURING POLICY (NMP), 2011, Objectives of NMP, 2011, ● Interventions, Important instrument of NMP, technology with, NIMZs in India, (DMIC) project as National Investment and Manufacturing Zones (NIMZs). They are
- **Core Sub-Topic Detail**: 15 ● Promote MSMEs: MSMEs are vital for the country’s economic and social development. o One of the ways to improve the competitiveness among the MSMEs is the cluster approach, which addresses the general problems of taxation, interest rates or FDI p
### Page 16: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: There are fourteen NIMZs outside the DMIC region, ● New Process, Infrastructure, ● New Sectors, ● New Mindset, ● Skill India Mission, ● Startup India, ● Digital India
- **Core Sub-Topic Detail**: 16 ○ Jodhpur-Pali-Marwar Region in Rajasthan. ○ There are fourteen NIMZs outside the DMIC region: ■ Nagpur in Maharashtra, (ii) Prakasam in Andhra Pradesh, (iii) Chittoor in Andhra Pradesh, (iv) Medak in Telangana, (v) Hyderabad Pharma NIM in Rangare
### Page 17: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: RECENT FDI POLICY REFORMS
- **Core Sub-Topic Detail**: 17 FOREIGN DIRECT INVESTMENT POLICY ● The FDI policy of India is reviewed on an ongoing basis, with a view to making it more investor- friendly. ● To attract higher levels of FDI, the Government has put in place a liberal policy on FDI, under which F
### Page 18: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● The existing 11 Industrial Corridors are as follows, . Delhi Mumbai Industrial Corridor (DMIC), . Chennai Bengaluru Industrial Corridor (CBIC), . Extension of CBIC to Kochi via Coimbatore, . Amritsar Kolkata Industrial Corridor (AKIC), . Hyderabad Nagpur Industrial Corridor (HNIC), business regulation
- **Core Sub-Topic Detail**: 18 NATIONAL INDUSTRIAL CORRIDOR DEVELOPMENT PROGRAMME ● Government of India is developing various industrial corridor projects as part of the National Industrial Corridor Programme which is aimed at development of futuristic industrial cities in Indi
### Page 19: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Business Ready (B-READY, ● Jan Vishwas (Amendment of Provisions) Bill, 2022, For example
- **Core Sub-Topic Detail**: 19 ○ Paying Taxes ○ Trading across Borders ○ Enforcing Contracts
### Page 20: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Budget 2022-23, National Data Governance Policy, ● Central Government Initiatives, Starting a Business, Dealing with Construction Permits
- **Core Sub-Topic Detail**: 20 ■ Under the Information Technology Act, 2000, disclosing personal information in breach of a lawful contract is punishable with imprisonment of up to three years, or a fine of up to five lakh rupees, or both. ● The Bill replaces this with a penalt
### Page 21: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Economic Slowdown, ● Regulatory Procedure and Related Delays, ● Electricity, ● Poor implementation of law, ● Land acquisition issue
- **Core Sub-Topic Detail**: 21 ■ Central Registry of Securitization Asset Reconstruction and Security Interest (CERSAI) is a geographically unified electronic registry that provides for registration by asset type. Since 2017, CERSAI also provides search through debtor's name. ■
### Page 22: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Government should ease regulations., Focus should be on reducing paper work., Infrastructure investment should be increased., It is the second phase of the Make in India
- **Core Sub-Topic Detail**: 22 WAY FORWARD ● Government should ease regulations. ● Tariffs should be made predictable and transparent. ● Focus should be on reducing paper work. ● Digitisation of bureaucracy and ease of opening and closing business should be focus. ● Law reforms
### Page 23: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● PLI scheme, How Does PLI work?
- **Core Sub-Topic Detail**: 23 ● PLI scheme:  In pursuit of the objectives of the Make-in-India programme and with a vision to achieve Aatmanirbharta, the government launched the PLI scheme. Production Linked Incentives (PLI) scheme is an initiative under the flagship Atmanirbh
### Page 24: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Key Pillars of Support for Startups, Simplification and Handholding, Funding & Incentives, Incubation & Industry-Academia Partnerships, ● There are several inherent challenges faced by start-ups
- **Core Sub-Topic Detail**: 24 ● Launched on 16th January, 2016, the Startup India Initiative has rolled out several programs with the objective of supporting entrepreneurs, building a robust startup ecosystem and transforming India into a country of job creators instead of job
### Page 25: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Five CEFC (Common Engineering Facility Center) Projects are, ● Features of SAMARTH Udyog Bharat 4.0, INDUSTRIES, ● Private sector, ● Public sector, ● Joint sector, ● Cooperative sector
- **Core Sub-Topic Detail**: 25 ● The transformation integrates new technologies such as cloud computing, IoT, machine learning, and artificial intelligence (AI) into manufacturing processes, leading to efficiencies across the value chain. ● While the adoption of these technolog
### Page 26: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Maharatna eligibility, ■ Example, as following, Deen Dayal Upadhaya Gram Jyoti Yojana (DDUGJY), National Electricity Fund (NEF), Benefits of granting Maharatna Status, Navratna Eligibility, Miniratna eligibility
- **Core Sub-Topic Detail**: 26 MAHARATNA, NAVRATNA, AND MINIRATNA CATEGORY ● Maharatna eligibility ○ Having Navratna status. ○ Listed on Indian stock exchange with minimum prescribed public shareholding under SEBI
### Page 27: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Example, INDUSTRIES, ● Government companies are converted into private companies in two ways, DISINVESTMENT IN INDIA, objectives, including, ● Reducing the financial burden on the government, ● Opening up markets for private firms, ● Supporting liquidity measures
- **Core Sub-Topic Detail**: 27 ■ Miniratna CPSEs should have not defaulted in the repayment of loans/interest payment on any loans due to the Government. ■ Miniratna CPSEs shall not depend upon budgetary support or Government guarantees. ● Example: Artificial Limbs Manufacturin
### Page 28: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Channelizing resources to more productive avenues, ● Improving ROI of underperforming firms, MAIN OBJECTIVES OF DISINVESTMENT IN INDIA ARE, ● Reducing the fiscal burden on the exchequer, ● Improving public finances, ● Encouraging private ownership, ● Funding growth and development programs, ● Maintaining and promoting competition in the market
- **Core Sub-Topic Detail**: 28 ● Channelizing resources to more productive avenues: Disinvestment can help the government to reduce capital expenditures on existing non-performing assets or loss-making firms and channelize resources to more productive avenues and projects. ● Im
### Page 29: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Majority Disinvestment, ● Strategic Disinvestment, ● Complete Disinvestment/Privatization, METHODS OF DISINVESTMENT, ● Offer for sale (OFS) of shares by Promoters through Stock Exchange mechanism, ● Strategic sale, ● CPSE Exchange Traded Fund (ETF), ● Cross-holding
- **Core Sub-Topic Detail**: 29 or offered for sale to the public. This strategy enables the government to influence company policies to serve the public interest. ● Majority Disinvestment: The government gives up its majority stake in a company, leaving it with a minority stake
### Page 30: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 30
### Page 31: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Industries and weightage, It is a composite indicator that measures growth rate under 2 sectors
- **Core Sub-Topic Detail**: 31 CORE INDUSTRIES OF INDIA ● In India, there are eight sectors that are considered the core sectors. o These are electricity, steel, refinery products, crude oil, coal, cement, natural gas and fertilizers. ● The eight industries have a combined shar
### Page 32: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 32 Economic Survey 2022-23 Steady Growth in Components of Index of Core Industries SECTORS IN INDUSTRY STEEL ● Steel Sector plays a pivotal role in crucial sectors such as construction, infrastructure, automobile, engineering and defence.
### Page 33: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Price, ● Finance, ● Demand
- **Core Sub-Topic Detail**: 33 ● Availability: Availability of iron and steel in the country are largely determined by market forces and gaps are mostly met with imports. ● Price: Steel prices are determined by the interplay of market forces. Price regulation of iron & steel wa
### Page 34: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Low per capita consumption due to overall poverty, has a mere 75 kgs per capita consumption of steel for example, ● Low investment in technology, ● Logistics, ● Shortage of power, ● Tax, duties and cess, ● Raw materials, ● Environment and energy consumption
- **Core Sub-Topic Detail**: 34 ○ In a severely tight situation, such constant leaks can cripple units into closure, as was the case in 2018 when many steel units downed shutters with lengthy bankruptcy proceedings taking place later. ● Low per capita consumption due to overall 
### Page 35: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Chintan Shivir, ● Promotion of R&D in Iron & Steel Sector, ● Under RoDTEP scheme, ● Crude Oil production (weight, ● Natural Gas production (weight
- **Core Sub-Topic Detail**: 35 o Facilitating foreign investment; o Asset acquisitions of raw materials; & o Enhancing the domestic steel demand. ● Chintan Shivir: Towards a Vibrant, Efficient and Globally Competitive Indian Steel Sector: It focuses on domestic capacity expansi
### Page 36: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Dependence on imports, Inadequate domestic production, Technological obsolescence, Infrastructure constraints, Environmental concerns, Regulatory challenges
- **Core Sub-Topic Detail**: 36 ● In September 2021, India and the US agreed to expand their energy collaboration by focusing on emerging fuels. CHALLENGES TO THE SECTOR • Dependence on imports: India is heavily reliant on oil and gas imports to meet its energy demands, making i
### Page 37: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Uniform license, Open Acreage Licensing (OAL), Revenue Sharing Model, ● Marketing and pricing freedom
- **Core Sub-Topic Detail**: 37 HYDROCARBON EXPLORATION AND LICENSING POLICY (HELP) (2016) In the line with the vision of reducing hydrocarbon import dependency by 10% by 2022, Hydrocarbon Exploration and Licensing Policy (HELP) was launched with the clear objective of boosting 
### Page 38: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: The reform will deepen the economic activities in the following areas, ● Fertilizers production (weight
- **Core Sub-Topic Detail**: 38 NATURAL GAS MARKETING REFORMS 2020 It aims to provide standard procedure for sale of natural gas in a transparent and competitive manner. ● To discover market price by issuing guidelines for sale by contractor through e-bidding o
### Page 39: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Heavy Import dependence, ● High Subsidies, ● Black Market and corruption, ● Repercussions on soil health and the environment, Neem Coating of Urea, o The advantages of using NCU are, New Urea Policy 2015, Objectives of policy
- **Core Sub-Topic Detail**: 39 ● India is home to numerous private and public fertiliser enterprises of the highest calibre. From fertilisers to seeds to fungicides, the numerous fertiliser companies in India are the driving force behind the success of the Indian agricultural s
### Page 40: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Pradhan Mantri Krishi Sinchayee Yojana, Pradhan Mantri Kisan Samridhi Kendra (PMKSK), Nutrient Based Subsidy (NBS) Scheme, balance (N, ● Nano Urea, One Nation One Fertilizer (ONOF)
- **Core Sub-Topic Detail**: 40 ● Pradhan Mantri Krishi Sinchayee Yojana: To facilitate the efficient use of fertilisers via micro- irrigation techniques. ● Under the Paramparagat Krishi Vikas Yojana (PKVY), the government is encouraging a shift towards organic cultivation to co
### Page 41: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Cement production (weight, ● Overcapacity, ● Input costs, ● Transportation, ● Environmental regulations, ● Land acquisition, ● Labour laws, ● As per the Union Budget 2022-23
- **Core Sub-Topic Detail**: 41 ● Cement production (weight: 5.37 per cent) increased by 4.6 per cent in January, 2023 over January, 2022. Its cumulative index increased by 10.0 per cent during April to January, 2022-23 over the corresponding period of previous year. ● As per Cr
### Page 42: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: billion) for Urban Rejuvenation Mission, ● Production of textile has declined, ● Imports have surged, The steady rise in import is due to, ● Exports suffer due to limited market access
- **Core Sub-Topic Detail**: 42 ● The Union Budget allocated Rs. 13,750 crore (US$ 1.88 billion) and Rs. 12,294 crore (US$ 1.68 billion) for Urban Rejuvenation Mission: AMRUT and Smart Cities Mission and Swachh Bharat Mission. TEXTILE SECTOR ● The textile sector accounts for mor
### Page 43: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Inverted duty structure, ● Logistics, ● Labor regulations, ● 7 PM Mega Integrated Textiles Region and Apparel Park (MITRA), ● Harmonized System of Nomenclature (HSN) Codes for Technical Textile, ● Technotex India
- **Core Sub-Topic Detail**: 43 ○ For instance, the European Union (EU) introduced the Everything but Arms (EBA) scheme in 2001 which grants duty and quota-free access to EU markets for least developed countries for all products, except arms and armaments. Bangladesh witnessed a
### Page 44: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Objective
- **Core Sub-Topic Detail**: 44 NATIONAL TECHNICAL TEXTILES MISSION (NTTM) ● The Government has approved the proposal for creation of National Technical Textiles Mission for a period of 4 years (2020-21 to 2023-24) with an outlay of Rs.1480 crores. The Ministry of Textiles clear
### Page 45: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: CHALLENGES FACED BY ELECTRONICS INDUSTRY, ● Missing Profits, ● Upstream Industries with Limited Indigenous Capability, ● Considerations for National Security, ● Increasing Imports, INITIATIVES TAKEN BY THE GOVERNMENT, ● Increasing Investments
- **Core Sub-Topic Detail**: 45 CHALLENGES FACED BY ELECTRONICS INDUSTRY: ● Missing Profits: Despite India's rapid expansion in electronic manufacturing, the net value added by manufacturing units is still quite low. ● Upstream Industries with Limited Indigenous Capability: Beca
### Page 46: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● Profiting from Anti-Chinese Feelings, ● Pushing for Make in India, Other Initiatives, ● Production Linked Incentives Schemes, ● PARAKH - A Unified Laboratory Network, Following four schemes are introduced under the aforesaid programme, Semiconductor Assembly, Testing, Marking and Packaging (ATMP) / OSAT facilities in India
- **Core Sub-Topic Detail**: 46 ● Profiting from Anti-Chinese Feelings: As a result of the United States' accusations that China is aggravating Covid-19 and the India-China conflict, and subsequent developments as a result, several multinational corporations (MNCs) are transferr
### Page 47: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: 4. Design Linked Incentive (DLI) Scheme, CHALLENGES, ● Technology, ● Globalization (competition), ● Adulteration and piracy
- **Core Sub-Topic Detail**: 47 4. Design Linked Incentive (DLI) Scheme: The scheme’s objectives include the nurturing and facilitation of domestic companies of semiconductor design, achieving significant indigenisation of semiconductor products and IPs deployed across the count
### Page 48: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: INITIATIVES BY THE GOVERNMENT, ● Contract Research, ● Scheme for Promotion of Bulk Drug Parks, ● Production linked incentive (PLI) scheme for Bulk drug, ● Production linked incentive (PLI) scheme for Pharmaceuticals, Devices, ● Strengthening the Pharmaceutical Industry (SPI) Scheme
- **Core Sub-Topic Detail**: 48 INITIATIVES BY THE GOVERNMENT: ● Contract Research: A Contract Research Organization (CRO), sometimes known as a Clinical Research Organization (CRO) is being extensively pursued by Indian pharmaceutical corporations in partnership with overseas c
### Page 49: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Top States in Coal Production, Countries with highest coal reserves, NATIONALISATION OF COAL SECTOR-BACKGROUND AND REFORMS, ● Nationalization took place in two stages, . The first in 1971-72 with the coking coal mines
- **Core Sub-Topic Detail**: 49 ● India's energy consumption is predicted to rise as a result of its growing population, expanding economy, and desire for a better quality of life. ● The coal production for FY23 is estimated to increase to 911 million tonnes, about 17 per cent h
### Page 50: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: CHALLENGES FACED BY THE SECTOR, ● Delays in environmental and forest clearances, Problems in land acquisition., Insufficient technology., NITIATIVES BY THE GOVERNMENT
- **Core Sub-Topic Detail**: 50 CHALLENGES FACED BY THE SECTOR: ● Delays in environmental and forest clearances: In the past, the environment ministry designated environmentally sensitive areas as 'Go or No Go zones,' with no mining allowed in no go areas. Other clearances from 
### Page 51: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: ● National coal Index, ● Commercial coal mining, ● Removal of restriction on end-use of coal, ● Eligibility for auction of coal and lignite blocks, apply to mines considered for allotment to, ● Composite license for prospecting and mining, ● Advance action for auction, ● Prior approval from the central government
- **Core Sub-Topic Detail**: 51 ● The Ministry of Coal has developed the Online Coal Clearances System to give its investors a single point of contact for all licences, clearances, and approvals granted by the Ministry of Coal. ● The Coal Allocation Monitoring System (CAMS) was 
### Page 52: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Note, ● Rupee per Tonne model to revenue-sharing model, ● Benefits, ● Objective
- **Core Sub-Topic Detail**: 52 o The central government will appoint a designated custodian to manage these mines until they are reallocated. o Note: Prospecting includes exploring, locating, or finding mineral deposit. ▪
### Page 53: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: (Q).Consider the following statements
- **Core Sub-Topic Detail**: 53 ● The 2019 Policy also introduces the concept of Inter-Generational Equity that deals with the well-being not only of the present generation but also of the generations to come and also proposes to constitute an inter-ministerial body to instituti
### Page 54: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Answer, Select the correct answer using the code given below, Select the correct answer using the codes given below
- **Core Sub-Topic Detail**: 54 1. Coal sector was nationalized by the Government of India under Indira Gandhi. 2. Now, coal blocks are allocated on lottery basis. 3. Till recently, India imported coal to meet the shortages of domestic supply, but now India is self- sufficient i
### Page 55: INDUSTRIAL POLICY AND MANUFACTURING
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 55 MAINS 1. “Industrial growth rate has lagged behind in the overall growth of Gross-Domestic-Product (GDP) in the post-reform period” Give reasons. How far the recent changes are Industrial Policy are capable of increasing the industrial growth rate

---

## MODULE: Inflation-Final-Final_1694077267.pdf
- **Total Pages**: 27 pages
- **Target Repository Display**: Display 02 & Display 07 (Inflation Dynamics, CPI vs WPI, Phillips Curve, Stagflation)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: INFLATION
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT INFLATION 1. Definition ........................................................................................................................................................ 3 Causes of Inflation .........................................
### Page 2: INFLATION
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Consumer Price Index (CPI) ................................................................................................................ 21 Types of CPI compiled in India ..........................................................................
### Page 3: INFLATION
- **Key Concepts & Entities**: It is usually represented in percentage points., It is calculated using following formula, ● Money Supply, ○ Example
- **Core Sub-Topic Detail**: 3 INFLATION DEFINITION ● It refers to a persistent increase in the general level of prices of goods and services over a period of time. ● It leads to a decline in the purchasing power of money. MEASUREMENT OF INFLATION
### Page 4: INFLATION
- **Key Concepts & Entities**: ● Disposable Income, increases------> Leads to inflation.  Note, ○ Example, ○ Example 2, ● Public Expenditure, ● Cheap Money Policy, ● Deficit Financing
- **Core Sub-Topic Detail**: 4 ● Disposable Income: When disposable income increases demand of Goods and services increases------> Leads to inflation.  Note: Disposable income may increase with the rise in national income or reduction in taxes or reduction in the saving of the p
### Page 5: INFLATION
- **Key Concepts & Entities**: ● Increase in Exports, Here's an example, ● Supply declines, ● Increased Demand, ● Repayment of Public Debt
- **Core Sub-Topic Detail**: 5 ○ In order to meet its mounting expenses, the government  resorts to deficit financing by borrowing from the public and even by printing more notes. This raises  aggregate demand in relation to aggregate supply. ○ Suppose a government decides to in
### Page 6: INFLATION
- **Key Concepts & Entities**: ● Cause, ● Effect
- **Core Sub-Topic Detail**: 6 Galloping inflation ● This is a ‘very high inflation’ running in the range of double-digit or triple digit (i.e., 20 percent, 100 percent or 200 percent in a year). ● Money loses value so quickly that business and employee income can't keep up with
### Page 7: INFLATION
- **Key Concepts & Entities**: ● For example, For example, Deflation increases the real value of debt., It may be caused by various factors like
- **Core Sub-Topic Detail**: 7 Deflation ● Inflation can also go into reverse; this is a situation when prices are decreasing, this is known as deflation. ● Once deflation starts, it is harder to stop than inflation. ● Deflation discourages consumer spending as they expect furth
### Page 8: INFLATION
- **Key Concepts & Entities**: ● Example 1, ● Example 2, ● Increase in Money Supply, ● Increase in Government Expenditure, ● Tax Cuts
- **Core Sub-Topic Detail**: 8 It is the result of a decline in the overall price level in the economy. It is overall fall in inflation rate Inflation is negative Inflation is positive. However, the rate of inflation slows down (for example, from 3% to 2%)
### Page 9: INFLATION
- **Key Concepts & Entities**: ● For Example, Poor monsoon, Supply chain bottlenecks, Speculation and hoarding of commodities, Increase in Indirect taxes
- **Core Sub-Topic Detail**: 9 Cost-Push inflation ● Cost-push inflation occurs when it becomes more expensive to produce goods or provide services. This is also known as supply shock inflation. ● It is caused by Increase in the cost of end-product or service available to the co
### Page 10: INFLATION
- **Key Concepts & Entities**: ● Examples
- **Core Sub-Topic Detail**: 10 ○ It prevails in most developing economies due to weak economic structure. ○ Inflation in India is largely due to structural factors. ● This inflation takes place when the supply falls drastically and the demand remains at the same level due to su
### Page 11: INFLATION
- **Key Concepts & Entities**: For example,
- **Core Sub-Topic Detail**: 11 On Rate of Interest ● Real savings rates fall due to inflation, due to which people start looking for investing in assets with potential higher returns with positive real interest rates. ● As a result, availability of money in the banks declines. 
### Page 12: INFLATION
- **Key Concepts & Entities**: ● Another example, reduce the value of the Rupees because, are some potential impacts of inflation on exports
- **Core Sub-Topic Detail**: 12 On Wages ● Inflation increases the nominal (face) value of wages, while their real value falls. That is why there is a negative impact of inflation on the purchasing power and living standard of wage employees. On Self Employed persons ● As the co
### Page 13: INFLATION
- **Key Concepts & Entities**: ● Price competitiveness, ● Export become cheaper, ○ For example, ● Domestic Demand, For example,, country's economic health.Here are some ways in which inflation can impact the balance of trade
- **Core Sub-Topic Detail**: 13 ● Price competitiveness: Inflation can impact the relative price competitiveness of exports. If a country's inflation rate is lower than that of its trading partners, its exports will become relatively cheaper, making them more competitive in the 
### Page 14: INFLATION
- **Key Concepts & Entities**: ○ Bracket Creep, ■ Example of Bracket Creep, brackets in India are as follows, 0% tax on income up to Rs. 2.5 lakh, 30% tax on income above Rs. 15 lakh, ○ Example
- **Core Sub-Topic Detail**: 14 ○ If inflation is running rampant in a country, the price to produce a unit of a product may be higher than the price in a lower-inflation country. This would impact exports, thus affecting the trade balance. On Tax Payers ● Taxpayers suffer while
### Page 15: INFLATION
- **Key Concepts & Entities**: ■ The formula to calculate inflation-adjusted cost price is, growth, ○ Investment and savings, ■ For Example, ○ Consumer spending, ○ Wages
- **Core Sub-Topic Detail**: 15 ■ In 2021, the Central Board of Direct Taxes (CBDT) has notified the CII for FY 2021-22 as 317. If an individual has sold as asset in FY 2021-22 then to know much long-term capital gains or losses has been accrued, this CII number is used. ○ Thus 
### Page 16: INFLATION
- **Key Concepts & Entities**: ○ Interest rates
- **Core Sub-Topic Detail**: 16 ○ Interest rates: Inflation can also impact interest rates. If inflation is high, central banks may increase interest rates to curb inflation. This can increase borrowing costs for businesses and individuals, potentially slowing economic growth. I
### Page 17: INFLATION
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 17 ○ If the central bank chooses to lower the interest rates, it will lead to higher production, thereby decreasing unemployment. But at the same time, inflation would rise. ○ On the contrary, if the central bank goes for higher interest rates, it wo
### Page 18: INFLATION
- **Key Concepts & Entities**: ● Example, Factors that may cause inflationary gap are, Factors that may cause deflationary gap include
- **Core Sub-Topic Detail**: 18 ● It is more stable than headline inflation due to absence of volatile commodities i.e. food and fuel. Base Effect ● The base effect is the impact that selecting a different reference point for a comparison between two data points can have on the 
### Page 19: INFLATION
- **Key Concepts & Entities**: Such profits are the real profits of a firm., ● PPI can be measured in following two ways
- **Core Sub-Topic Detail**: 19 ● Inflation tax is like a penalty for holding too much cash during times of high inflation. It does not include payment of any taxes to the government. ● When the government implements an expansionary policy and increases money supply in the econo
### Page 20: INFLATION
- **Key Concepts & Entities**: Primary Articles, Power, Products
- **Core Sub-Topic Detail**: 20 Commodity basket of WPI ● The WPI takes into account 697 commodities of various types to measure inflation, but it does not take into account the services sector. (Previously, it included 676 commodities). ● It  takes into account the prices of co
### Page 21: INFLATION
- **Key Concepts & Entities**: Key recommendations of the Working Group are as follows, Base Year for CPI is 2012., CPI is calculated as follows
- **Core Sub-Topic Detail**: 21 ● The base year revision of WPI is a periodical exercise. The last revision has been done considering 2011-12 as a base year which was introduced in 2017 on which the current series of WPI is based. Key recommendations of the Working Group are as 
### Page 22: INFLATION
- **Key Concepts & Entities**: CPI and WPI
- **Core Sub-Topic Detail**: 22 consumers in India. CPI All India (Rural) 2012 National Statistics Office
### Page 23: INFLATION
- **Key Concepts & Entities**: For example,, GDP Deflator is calculated as follows
- **Core Sub-Topic Detail**: 23 ○ A favourable/high base shows a low increase in the present value of an indicator. ● CPI includes indirect taxes whereas WPI does not include taxes. ● For example, ○ Divergence between CPI and WPI increased to 179 bps in January 2023 from 3 bps i
### Page 24: INFLATION
- **Key Concepts & Entities**: Short term-, Long term-, Needs to be increased as it makes, If the inflation is cost-push then the government
- **Core Sub-Topic Detail**: 24 Measures to Control Inflation Supply side measures ● Short term- ○ Government may go for import of goods which are in short supply. ■ For example, the Indian government increases the imports of onion during its shortages in the domestic market.
### Page 25: INFLATION
- **Key Concepts & Entities**: Needs to be increased which makes, Subsidies should be rationalised., Reducing capital expenditure, Curtailing those government schemes which put, Needs, RBI should sell G-Sec in the market, RBI can direct banks to increase, Answer
- **Core Sub-Topic Detail**: 25 ● Needs to be increased which makes short term borrowing for the banks expensive and they increase loan interest rates. ● Subsidies should be rationalised. ● Reducing capital expenditure
### Page 26: INFLATION
- **Key Concepts & Entities**: 4. Consider the following statements, . Inflation benefits the debtors., . Inflation benefits the bond-holders., Answer, 8. Consider the following statements (2020)
- **Core Sub-Topic Detail**: 26 4. Consider the following statements:(2013) 1. Inflation benefits the debtors. 2. Inflation benefits the bond-holders. Which of the statements given above is/are correct? (a) 1 only (b) 2 only
### Page 27: INFLATION
- **Key Concepts & Entities**: . Expansionary policies, . Fiscal stimulus, . Inflation-indexing wages, . Higher purchasing power, . Rising interest rates, Answer
- **Core Sub-Topic Detail**: 27 9. With reference to the Indian economy, demand-pull inflation can be caused/increased by which of the following? (2021) 1. Expansionary policies 2. Fiscal stimulus 3. Inflation-indexing wages 4. Higher purchasing power

---

## MODULE: Monetary-Policy-Final-Final_1694077282.pdf
- **Total Pages**: 20 pages
- **Target Repository Display**: Display 07 (Monetary Policy Instruments, MPC Mandate, Transmission Channels)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: MONETRY POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT MONETRY POLICY 1. Definition ........................................................................................................................................................ 2 2. Types of Monetary Policy ............................
### Page 2: MONETRY POLICY
- **Key Concepts & Entities**: ● Lowering the interest rate, ● Purchasing government securities, ● Lowering reserve requirements
- **Core Sub-Topic Detail**: 2 MONETARY POLICY DEFINITION ● Monetary policy is a set of tools used by the central bank of a country to control the overall money supply and promote economic growth. ● It has an impact on various variables like inflation, demand/consumption, saving
### Page 3: MONETRY POLICY
- **Key Concepts & Entities**: ● Raising the interest rate, ● Selling government securities, ● Increasing reserve requirements, Controlling inflation, ○ For Example, Maintaining economic growth, ○ Here are some examples of how monetary policy can target economic growth, Dealing with Unemployment
- **Core Sub-Topic Detail**: 3 ● It is conducted to reduce the money supply or bring down liquidity in the economy during higher inflation levels or hyperinflation. ● Reduced money supply reduces demand and hence overall price level/inflation in the economy. ● Money supply can b
### Page 4: MONETRY POLICY
- **Key Concepts & Entities**: ○ Here are some ways in which monetary policy can impact exchange rates, As defined by former RBI governor C. Rangarajan
- **Core Sub-Topic Detail**: 4 ○ By altering the foreign exchange reserves, RBI tries to influence the demand for foreign exchange and tries to maintain exchange rate stability. RBI intervenes in the market by buying or selling foreign currencies. When RBI sells dollars------🡪in
### Page 5: MONETRY POLICY
- **Key Concepts & Entities**: Members from the RBI include-, Members nominated by the Central Government, ● Quorum
- **Core Sub-Topic Detail**: 5 ● The amendment in RBI Act in 2016, inserted a new Section- 45ZA under which the Central government, in consultation with RBI will determine the inflation target in terms of Consumer Price Index (CPI), once in every five years. ● August 5, 2016- Ce
### Page 6: MONETRY POLICY
- **Key Concepts & Entities**: ○ Cash Reserve Ratio (CRR), ○ Statutory Liquid Ratio (SLR), ● Corona-2020
- **Core Sub-Topic Detail**: 6 INSTRUMENTS OF MONETARY POLICY ● RBI uses both quantitative and qualitative tools to achieve the monetary policy objectives. QUANTITATIVE TOOLS ● As the name implies, these are used to regulate the total amount of money and volume of bank credit in
### Page 7: MONETRY POLICY
- **Key Concepts & Entities**: ● 2021, ● 2022
- **Core Sub-Topic Detail**: 7 Net Demand & Time Liabilities of a bank (NDTL) ● 2021: CRR be gradually
### Page 8: MONETRY POLICY
- **Key Concepts & Entities**: ● It is executed by the RBI through two mechanisms, ● By 2020-March, Benefit of reverse repo reduction, Comparision
- **Core Sub-Topic Detail**: 8 ● It helps in managing inflation in the economy by increasing and reducing the money supply. ● LAF helps banks in resolving any short-term cash shortages due to any external shocks or during times of economic instability. ● It is executed by the RB
### Page 9: MONETRY POLICY
- **Key Concepts & Entities**: .35%
- **Core Sub-Topic Detail**: 9 The interest rate at which RBI lends money to its clients for short-term, keeping their G-Sec or SDL as collaterals. Basically, it is the rate at which scheduled commercial banks borrow money from the RBI for short-term/overnight basis.
### Page 10: MONETRY POLICY
- **Key Concepts & Entities**: For example,, Bank A- Rs 10,000 crores at 5.5%;, Bank B- Rs 40,000 crores at 5.65%’, Bank C- Rs 15,000 crores at 5.8%;, Bank D- Rs 50,000 crores at 5.95%;
- **Core Sub-Topic Detail**: 10 reverse repo rates so that it becomes unattractive for banks to park their money in reverse repo and they prefer to lend money. ● For example, ○ During the period of CoVID induced lockdowns, loan demand was low due to which banks started parking t
### Page 11: MONETRY POLICY
- **Key Concepts & Entities**: Bank E- Rs 35,000 crores at 5.7%, Presently, it is placed 25 bps below repo rate., It was introduced in 2011., Presently, it is placed 25 bps above repo rate.
- **Core Sub-Topic Detail**: 11 ● Bank E- Rs 35,000 crores at 5.7% Step-3 RBI will accept the bids of Banks A, B, C and E and the cut off rate will be 5.8% as cumulative amount of these 4 banks is Rs 1 lakh crore and Bank D’s bid is beyond the cut off rate. LAF Corridor
### Page 12: MONETRY POLICY
- **Key Concepts & Entities**: Repo Rate and MSF, There is no application fee to open this account.
- **Core Sub-Topic Detail**: 12 Repo Rate and MSF: A comparison Repo Rate MSF Introduced in 2000 on the recommendation of Narasimham Committee on Banking Sector reforms
### Page 13: MONETRY POLICY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 13 ● RBI deployed this policy in 2019 and 2020 to twist the yield of government securities to bring liquidity into the markets. ● This is done by simultaneous buying and selling government securities-both short-term and long-term-through Open Market 
### Page 14: MONETRY POLICY
- **Key Concepts & Entities**: ● Benefit, For example,
- **Core Sub-Topic Detail**: 14 ○ Also, it brought bank interest rates lower because of deepening of the corporate bond market (an extra avenue for the companies to raise money but banks also make profits by giving loans so they had to reduce their loan interest rates to make bo
### Page 15: MONETRY POLICY
- **Key Concepts & Entities**: ● For Example, ● In 2019, salaries. For Example
- **Core Sub-Topic Detail**: 15 ○ Now, if the margin requirement is reduced to 10%, then he will be able to get a loan of Rs 9 lakh from the bank for the same collateral. REGULATION OF CONSUMER CREDIT ● RBI changes various terms associated with loan such as down payment, EMI amo
### Page 16: MONETRY POLICY
- **Key Concepts & Entities**: Note, Low utility of repo rate in India, Dependency on uncontrollable events
- **Core Sub-Topic Detail**: 16 ● The term “Priority Sector” was used by the RBI in 1968 for the first time. By 1985, Banks had to extend 40% of their loans to three sectors- Agriculture, small industries and exporters. Gradually, more sectors have been included under it. BANKS 
### Page 17: MONETRY POLICY
- **Key Concepts & Entities**: Structural issues in economy, Challenges faced by banks, Informal credit in rural areas, It was introduced by the RBI in 2010., The components of MCLR include, ● Eligible borrower
- **Core Sub-Topic Detail**: 17 ○ India meets over 80% of its oil requirements through imports. Crude oil and gas prices in the International market are also affected by various geo-political factors like the Ukraine- Russia war, Gulf war etc. ● Structural issues in economy ○ Po
### Page 18: MONETRY POLICY
- **Key Concepts & Entities**: Answer, Select the correct answer using the codes given below, (Q) An increase in the Bank Rate generally indicates that the, (Q). In the context of Indian economy, Open Market Operations' refers to, (Q) Priority Sector Lending by banks in India constitutes the lending to, appearing in news, are used in relation to
- **Core Sub-Topic Detail**: 18 PYQS (UPSC) (Q). Why is the offering of "teaser loans" by commercial banks a cause of economic concern? 1. The teaser loans are considered to be an aspect of subprime lending and banks may be exposed to the risk of defaulters in future. 2. In Indi
### Page 19: MONETRY POLICY
- **Key Concepts & Entities**: Answer, (Q) If the interest rate is decreased in an economy, it will, (Q) With reference to India economy, consider the following, . Bank rate, . Open market operations, . Public debt, . Public revenue
- **Core Sub-Topic Detail**: 19 (b) Communication networking (c) Military strategies (d) Supply and demand of agricultural products Answer: (a) (Q) In the context of Indian economy; which of the following is/are the purpose/purposes of 'Statutory Reserve Requirements'?  (2014)
### Page 20: MONETRY POLICY
- **Key Concepts & Entities**: Answer, . It decides the RBI’s benchmark interest rates., Select the correct answer using the code given below
- **Core Sub-Topic Detail**: 20 Select the correct answers using the code given below (a) 1 only (b) 2 only (c) Both 1 and 2 (d) Neither 1 nor 2 Answer: (c)

---

## MODULE: Money-Final_1694077237.pdf
- **Total Pages**: 19 pages
- **Target Repository Display**: Display 07 (Money Evolution, Aggregates (M0-M3), Money Multiplier, CBDC)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: MONEY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT MONEY 1. Money.............................................................................................................................................................. 2 2. Introduction .................................................
### Page 2: MONEY
- **Key Concepts & Entities**: It has intrinsic Value, ● Example, ● Nature of commodities, Can lead to Hyperinflation., Do not promote division of labor, It does not promote international trade, ● Barter among individuals, ● Barter among companies
- **Core Sub-Topic Detail**: 2 Money INTRODUCTION Money is anything that is generally accepted as payment for goods and  services and repayment of debts and that serves as a medium of exchange. A medium of exchange is anything that is widely accepted as a means of payments. In r
### Page 3: MONEY
- **Key Concepts & Entities**: ● Barter among countries, ● Search Cost, ● Lack of double coincidence of wants, ○ Example, ● Lack of division of goods, ● Lack of common unit of measurement, ●  Example, Full bodied coins are those coin whose
- **Core Sub-Topic Detail**: 3 ● Barter among countries:In order to manage debts, countries often exchange goods for the ones they need the most. For example, exchanging oil for food. DEMERITS OF BARTER SYSTEM ● Search Cost:  In the barter system, one has to spend a lot of time 
### Page 4: MONEY
- **Key Concepts & Entities**: ● Problem of debasement, notes on behalf of the central government. Fiat money fulfil two conditions, Paper Currency has no intrinsic value., Legal Tender must fulfil two conditions, ● There are two types of legal tender, Note, restriction into this. For Example, ● Example
- **Core Sub-Topic Detail**: 4 ● Problem of debasement: When intrinsic value is higher than the face value of Coin, decreasing the amount of metal in coins. Usually happens when treasury of any issuing authority gets poor. It will further lead to inflation. ● Demonetization is p
### Page 5: MONEY
- **Key Concepts & Entities**: ● Immediate Payment Service (IMPS), ● Real Time Gross Settlement (RTGS), ○ Before-2021, ○ In 2021, Delayed Settlement, ● National Electronic Funds Transfer system, ● Objectives of NPCI
- **Core Sub-Topic Detail**: 5 ■ Overdraft is mainly for short-term operating expenses. ■ Loans is mainly for longer term higher value expenses. ELECTRONIC ORDERS / DIGITAL PAYMENT ● Digital payments are payments done through digital or online modes, with no exchange of hard cas
### Page 6: MONEY
- **Key Concepts & Entities**: ● Unified Payments Interface (UPI), ○ It has following features, ○ Examples of UPI based app, ● UPI 2.0, ■ Linking of overdraft account, ■ One-time mandate, ■ Signed intent and QR, ● UPI123Pay
- **Core Sub-Topic Detail**: 6 PRODUCTS OF NPCI ● Unified Payments Interface (UPI): It was launched on 11th April 2016 as an instant inter-bank payment system. ○ It was developed to provide a mobile platform for instant transfer of funds between two bank accounts. ○ It has follo
### Page 7: MONEY
- **Key Concepts & Entities**: ● Bharat Interface for Money (BHIM), ● Rupay Card Payment Gateway
- **Core Sub-Topic Detail**: 7 ■ The users will not be required to enter their UPI PIN while confirming UPI Lite payments. ■ Phases- In phase 1, UPI lite will process transactions in partially offline mode (debit offline and credit online). ■ This means that if we are paying som
### Page 8: MONEY
- **Key Concepts & Entities**: Note, ● Retail (general purpose), ● Wholesale, ● Token-based, ● Account-based
- **Core Sub-Topic Detail**: 8 at merchant outlet to transfer payment. It was launched in 2016 NACH NACH provides electronic mandate platform to register mandates facilitating paper less collection process for the corporates and banks. It provides for both account based and Aadh
### Page 9: MONEY
- **Key Concepts & Entities**: ● Direct model (single tier), ● Indirect model (two-tier), ● Reduce operational costs, ● Over-haul of payments system, ● Reduce illicit money, ● Off-line capabilities, ● Financial inclusion, ● Some of its types
- **Core Sub-Topic Detail**: 9 MODEL OF ISSUANCE OF CBDC ● Direct model (single tier): In this model, the central bank will be responsible for managing all aspects of the digital rupee system such as issuance, account-keeping and transaction verification. ● Indirect model (two-t
### Page 10: MONEY
- **Key Concepts & Entities**: ● Compatibility with Device, ● Current Status, ● Potential, ● Safety and security of card transactions, ● Data Protection, ● Greater credibility, ● Speedy Transactions
- **Core Sub-Topic Detail**: 10 ● Compatibility with Device: Facility for card tokenisation will be available for mobile phones, tablets, laptops, desktops, wearables (wrist watches, bands, etc.) and Internet of Things (IoT) devices of interested card holders. ● As per the regul
### Page 11: MONEY
- **Key Concepts & Entities**: It includes cheaper and faster money transfers., It includes price volatility., ● Function
- **Core Sub-Topic Detail**: 11 ADVANTAGES OF CRYPTOCURRENCY ● It includes cheaper and faster money transfers. ●  It enables secure online payments without the use of third-party intermediaries. ● The blockchain technology that fuels cryptocurrencies ensures user anonymity. ●  I
### Page 12: MONEY
- **Key Concepts & Entities**: Developed by, Significance, Medium of Exchange, ○ Example, ● Measure of Value, ● Store of value, ○ Note, ● Standard of Deferred Payments
- **Core Sub-Topic Detail**: 12 listed on leading crypto exchanges. ● Developed by:  CryptoWire. It is a super app that provides users with real-time prices and insights relating to various blockchain and crypto tools. ● Significance:  IC15 can be replicated for creating index l
### Page 13: MONEY
- **Key Concepts & Entities**: ○ Example, It is M1+ Time deposits with the banking system
- **Core Sub-Topic Detail**: 13 ○ Example:  A Kg. of rice and a litre of cooking oil cannot be added together as these are given in different units. But they can be added together if expressed in monetary units. If a Kg. of rice is worth 25 rupees and a litre of cooking oil is w
### Page 14: MONEY
- **Key Concepts & Entities**: ● Note, ● new monetary aggregates, ● new liquidity aggregates, Monetary aggregates, liquidity aggregates
- **Core Sub-Topic Detail**: 14 ● These measures are in decreasing order of liquidity. M1 is most liquid and easiest for transactions whereas M4 is least liquid of all. ● M3 is the most commonly used measure of money supply. It is also known as aggregate monetary resource ● In p
### Page 15: MONEY
- **Key Concepts & Entities**: People desire to hold money (in cash) balance broadly from three motives, 1. Transaction Motive, The money in the liquid form i.e. cash is needed for day to day transactions. Note, 3. Precautionary Motive, ●  These influences on money supply can be summarised by the following key ratios, It reflects people’s preference of liquidity., ● For example, RDR =
- **Core Sub-Topic Detail**: 15 People desire to hold money (in cash) balance broadly from three motives: 1. Transaction Motive: Money is needed for conducting day-to-day transactions. One cannot spend their entire monthly income in buying property or in savings account, or in p
### Page 16: MONEY
- **Key Concepts & Entities**: ○ For example, or Money Multiplier is 1/ Reserve Ratio, Multiplier = Change in Income/Change in Spending, Reduces the cost of printing money by RBI. It, Digital transactions cause transparency and, Reduces the risk of carrying and transporting, Reduce tax avoidance and thus increase, The data transfers happening through cashless
- **Core Sub-Topic Detail**: 16 ○ When money supply with commercial bank decreases--------> lending power of Commercial Bank decreases---------> The money supply in an economy reduces--------> Thus, inflation can be controlled in the economy ○ For example: A bank has 1000 rupees
### Page 17: MONEY
- **Key Concepts & Entities**: Enables, ● Cost-effective to Banks, ● Saves Money and Time, ● Financial literacy, ● Urban-rural divide, ● Cyber Security Issues, ● Digital India programme, ●  Demonetization
- **Core Sub-Topic Detail**: 17 transactions can help the government plan for future expenses. ● Enables financial inclusion. A
### Page 18: MONEY
- **Key Concepts & Entities**: unchanged, Return of currency reduced the, Interest rates on deposits,, Implicit rate on cash increased., Q.1) Consider the following liquid assets (2013), . Demand deposits with the banks, . Time deposits with the banks, . Savings deposits with the banks
- **Core Sub-Topic Detail**: 18 Old currency notes of Rs 500, and Rs 1000 were no longer legal tender. New currency notes in the denomination of Rs 500 and Rs 2000 were launched. Impact of Demonetisation on Indian Economy Sector Short term Impact Long term
### Page 19: MONEY
- **Key Concepts & Entities**: Answer, immediate effect on aggregate money supply in the economy will be
- **Core Sub-Topic Detail**: 19 Q.2) Which one of the following statements correctly describes the meaning of legal tender money? (2018) (a)    The money which is tendered in courts of law to defray the fee of legal cases (b)   The money which a creditor is under compulsion to a

---

## MODULE: National-Income-Final_1694077226.pdf
- **Total Pages**: 22 pages
- **Target Repository Display**: Display 01 (National Income Aggregates, GDP/GNP/NDP/NNP, GVA, Deflator)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: National Income
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT National Income 1. National Income ............................................................................................................................................. 3 2. Introduction .............................................
### Page 2: National Income
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Significance Of Gnh .............................................................................................................................. 19 Limitations Of Gnh ...............................................................................
### Page 3: National Income
- **Key Concepts & Entities**: ■ For Example, ● Presence of Formal Sector
- **Core Sub-Topic Detail**: 3 National Income INTRODUCTION National Income provides a comprehensive measure of the economic activities of a nation. It denotes the  country’s purchasing power. The growth of an economy is measured by the rate at which its real national income gro
### Page 4: National Income
- **Key Concepts & Entities**: ● Payments with no economic activities, ● Unpaid Services, ● Subsistence farming, ● Goods given free of Cost, ● Income through illegal activities, ● Statistical Problem, It measures the value of final goods, For example, toys manufactured in
- **Core Sub-Topic Detail**: 4 unorganized workers in India. It poses a conceptual problem. Here the proper valuation of output becomes difficult. ● Payments with no economic activities: Government’s expenditure in form of scholarship, pension, unemployment allowances etc. are n
### Page 5: National Income
- **Key Concepts & Entities**: ● GDP at Factor Cost, 1. Final goods and services, 2. Domestic Territory, government within which persons, goods, services and capital freely flow. It includes, Indian Embassies and Consulates;, Military bases located abroad,, 3. Residents
- **Core Sub-Topic Detail**: 5 buyers paid and not the price which production units actually receive. ● GDP at Factor Cost: GDP is also calculated as factor cost. Concept of Factor Cost and Market Price Concept of Factor Cost and Market Price Factor Cost (FC) Market Price (MP)
### Page 6: National Income
- **Key Concepts & Entities**: 4. Transfer Payment, Example, Nominal values are the current monetary values.
- **Core Sub-Topic Detail**: 6 ● The resident does not include- Foreigners working in the Indian embassies abroad; foreigners working in the office of WHO, IMF etc. located in India;  foreign technical experts working in India for a period less than one year and foreign visitors
### Page 7: National Income
- **Key Concepts & Entities**: . Production or value added method, . Income method or factor earning method, . Expenditure method, Primary, Secondary, Manufacturing, Quaternary, Profits
- **Core Sub-Topic Detail**: 7 Example 2 ● If you receive an 8% increase in your wages from Rs 100 to Rs 108, this is the nominal increase. ● However, if inflation is 2%, then the real increase in wages is (8-2%) 6%. ● The real wage is a better guide to how your living standards
### Page 8: National Income
- **Key Concepts & Entities**: List of goods and services included and not included in value-added method
- **Core Sub-Topic Detail**: 8 Production or value added method In this method, national Income is estimated by calculating the value addition done by the firms at each stage of production in all the sectors of the economy i.e. agriculture, manufacturing, industries, Services, t
### Page 9: National Income
- **Key Concepts & Entities**: They are, Compensation to Employees, Operating Surplus, Mixed income of Self Employed, Thus we derive, Example, heads
- **Core Sub-Topic Detail**: 9 Income method or factor earning method This method approaches national income from the distribution side. Under this method, GDP is calculated by adding up all the incomes generated in the course of producing national product. The value that is der
### Page 10: National Income
- **Key Concepts & Entities**: Construction of new house is not counted here, it’s  counted in (I, Thus, GDP at MP = C+I+G+NX(X-M)., ● For example
- **Core Sub-Topic Detail**: 10 ●  Consumption Expenditure (C) - This includes expenditure on final goods and services by individuals, households, private firms. Example - TV, Car, Food, Transportation etc. ○ Ignore purchase of second hand goods ○ Construction of new house is no
### Page 11: National Income
- **Key Concepts & Entities**: ● Example, GNP = GDP +NFIA, NNP = GNP - Depreciation, Relationship between GDP, GNP, NDP and NNP
- **Core Sub-Topic Detail**: 11 ● The income of foreign nationals or companies in India is excluded while calculating GNP (As they are citizen of othe countries) ● Example: Google is a US-based firm. When it opens up a subsidiary in India, value of output from that subsidiary is
### Page 12: National Income
- **Key Concepts & Entities**: ● For example, ● Example, It is the income per head of the population., Per capita Income= National Income/ Population
- **Core Sub-Topic Detail**: 12 ● It adds the remunerations from abroad and subtracts payments to abroad (NFIA), which means the real total income. ● It also subtracts the depreciation as it is a loss in the income. ● It is the real income of the people as it does not add indire
### Page 13: National Income
- **Key Concepts & Entities**: ● Example, Per Capita Income, According to World Bank,, Since 1950, the per capita, It increased to Rs 1,28,829, GDP Deflator = Nominal GDP / Real GDP * 100
- **Core Sub-Topic Detail**: 13 ● Per capita Income= Net National Product (NNP)/Population (as NNP at factor cost ≡ National Income (NI )) ● Example: If there is an area where 100 people are making Rs 100 per year and other 1000 people are making
### Page 14: National Income
- **Key Concepts & Entities**: ● For example, eight broad sectors- covering goods and services in India. They are as follows
- **Core Sub-Topic Detail**: 14 BASE YEAR ● It is the year chosen to enable inter-year comparisons of national accounts. It is a reference year with respect to which GDP numbers for the following as well as preceding years are computed. ● For example: if the GDP of a country was
### Page 15: National Income
- **Key Concepts & Entities**: ● Conformity with International Standards, ● Better Indicator of Economic Growth, ● Comprehensive Database, ● Robust Statistics, ● Widened Dataset, ● Enterprise Approach
- **Core Sub-Topic Detail**: 15 New Changes in National Accounts In India Component Old NAS series Changes made in New NAS series (2015) Base Year 2004-2005
### Page 16: National Income
- **Key Concepts & Entities**: GDP data presents the state of economy from Consumers side (demand side)
- **Core Sub-Topic Detail**: 16 ● Due to greater subsidies and lower taxes as a result of lockdown, the GDP growth in FY21 lagged behind GVA growth by 180 basis points. ● Due to increased tax revenues and decreased subsidies from FY21, the GDP growth in FY22 was 60 basis points 
### Page 17: National Income
- **Key Concepts & Entities**: GDP Growth Estimates
- **Core Sub-Topic Detail**: 17 GDP Growth Estimates: Union Budget 2023-24 The government has estimated a nominal GDP growth rate of 10.5% in 2023-24 (i.e., real growth plus inflation). POTENTIAL GDP ● Potential GDP is an estimate of the value of the output that the economy woul
### Page 18: National Income
- **Key Concepts & Entities**: being of the people of that country.  But this may not be correct due to the following reasons, ● Distribution of GDP - how uniform is it, ● Non-monetary exchanges, ● Externalities, ● Unequal Contribution, ● Negative Contribution
- **Core Sub-Topic Detail**: 18 ● GDP is the sum total of the value of goods and services created within the geographical boundary of a country in a particular year. It gets distributed among the people as incomes (except for retained earnings). Hence, we may be tempted to treat
### Page 19: National Income
- **Key Concepts & Entities**: Components of GNHI
- **Core Sub-Topic Detail**: 19 ● In short it is environmentally adjusted domestic product or monetization of the loss of biodiversity caused by climate change. Gross National Happiness index  (GNHI) ● The GNHI is a measure of the economic and moral progress of a country. ● It b
### Page 20: National Income
- **Key Concepts & Entities**: 1. Health, 2. Education, 3. Standard of living
- **Core Sub-Topic Detail**: 20 ● GNH can encourage businesses to measure success by the bottom line and the environmental and social benefits they offer, with new initiatives such as GNH business certification. And it can help track how people really feel about the changes in t
### Page 21: National Income
- **Key Concepts & Entities**: Three headline elements, Created by Centre for Thriving Places, . Purchasing power parity at national level, Select the correct answer using the codes given below, Answer, Q.2) The national income of a country for a given period is equal to the
- **Core Sub-Topic Detail**: 21 nations. Track of the country The HDI acts as a measuring tool that helps in gauging the socio-economic conditions of the country every year and also keeps track of the same. Policy making
### Page 22: National Income
- **Key Concepts & Entities**: Answer, development, if, Mains
- **Core Sub-Topic Detail**: 22 (a) Total value of goods and services produced by the nationals (b) Sum of total consumption and investment expenditure (c) Sum of personal income of all individuals (d) Money value of final goods and services produced Answer: (a) Q.3) Increase in

---

## MODULE: Population-and-Demographic-dividend-Final_1694077676.pdf
- **Total Pages**: 21 pages
- **Target Repository Display**: Display 04 & Display 21 (Demographic Transition, Working Age Window, TFR, Census Analysis)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT POPULATION AND DEMOGRAPHY 1. Population and Demography ........................................................................................................................ 2 2. Introduction ..............................................
### Page 2: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Mortality, Migration
- **Core Sub-Topic Detail**: 2 POPULATION AND DEMOGRAPHY INTRODUCTION ● A population is the complete set group of individuals, whether that group comprises a nation or a group of people with a common characteristic. A population at any given time is composed of individuals of di
### Page 3: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 3 Death rate Mortality rate, or death rate, is a measure of the number of deaths in a particular population, scaled to the size of that population, per unit of time. In 2020, the death rate for India was 7.3 per 1,000 people. Between 1971 and 2020, I
### Page 4: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: ● Below are the  four theories about the population that inform sociological thought, .MALTHUSIAN THEORY, .THE OPTIMUM THEORY OF POPULATION, .ZERO POPULATION GROWTH
- **Core Sub-Topic Detail**: 4 ○ This number can be measured for societies, nations, world regions, or other groups. ● The population composition includes the sex ratio, the number of men for every hundred women, and the population pyramid, a picture of population distribution b
### Page 5: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: .DEMOGRAPHIC TRANSITION THEORY, STAGES OF DEMOGRAPHIC TRANSITION, STAGE 1, STAGE 2
- **Core Sub-Topic Detail**: 5 ● He advocated for a goal of zero population growth (ZPG), in which the number of people entering a population through birth or immigration is equal to the number of people leaving it via death or emigration. ○ While support for this concept is mix
### Page 6: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Stage 3, At this stage, birth rates decline., STAGE 4, STAGE 5, This stage is a bit more uncertain., ● This depends on the society, too
- **Core Sub-Topic Detail**: 6 ● The birth rate, however, does not fall at the same time (it does not increase, but rather remains high). ● Birth rates far outpace death rates with the result that the population grows rapidly. Stage 3: Population Growth Starts to Level Off: ● At
### Page 7: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: The age-sex pyramid in such, These, In this case, the age-sex, ● There are four distinct phases of growth identified within this period
- **Core Sub-Topic Detail**: 7 THE POPULATION PYRAMID ● A population pyramid is used to show the age-sex structure of the population. ○ The age-sex structure of a population refers to the number of females and males in different age groups. ● In the pyramid, the male and female 
### Page 8: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: PERIOD OF STAGNANT OR STATIONARY PHASE (1901-1921), characteristics of this phase were, PERIOD OF STEADY GROWTH (1921-1951)
- **Core Sub-Topic Detail**: 8 PERIOD OF STAGNANT OR STATIONARY PHASE (1901-1921): ● The population growth during the 19th century is termed more or less stagnant. The major characteristics of this phase were: ○ India witnessed sporadic, irregular, and slow population growth. Th
### Page 9: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 9 DEMOGRAPHIC TRANSITION IN INDIA ● The process of demographic transition in India is said to have set in sometime in the late 1920s and early 1930s when death rates started declining. ● Prior to that, India’s population was in the first stage with v
### Page 10: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: three stages of transition, 1.Group I comprises the states of Kerala and Tamil Nadu
- **Core Sub-Topic Detail**: 10 ● The decline in birth rates was experienced almost throughout India though there was significant regional variation in its pace. ○ In fact, at the aggregate all India levels, fertility declined at a faster pace than was actually expected. ○ The c
### Page 11: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: 2.Group II covers 9 out of 15 states, ● They are, 3.Group III is represented by four states
- **Core Sub-Topic Detail**: 11 ● Kerala, which remained marked with one of the most rapid growth up to 1971, has witnessed a substantial decline in the pace of growth since then. This rapid decline in the pace of growth became the subject of much discussion and debate at both n
### Page 12: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: ● India’s demographic profile should increase growth through five distinct forces
- **Core Sub-Topic Detail**: 12 ● India has reached the current TFR of 2.3 at a relatively low per capita income when compared to the experience of major developed economies but similar to that of other Asian countries INDIA’S DEMOGRAPHIC DIVIDEND ● India has long been touted as
### Page 13: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: ○ There are two further prerequisites, ● Labor Supply, ● Increased tax revenue
- **Core Sub-Topic Detail**: 13 ● But the mere existence of technology in the modern world is not sufficient to overcome the Malthusian trap. ○ There are two further prerequisites:  Ample availability of productive employment and the capability to use available technologies. ○ I
### Page 14: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: ● Increase in savings, ● Human Capital, ● Increase in Demand
- **Core Sub-Topic Detail**: 14 ● Increase in savings: The second mechanism is the increase in savings. As the number of dependents decreases, individuals can save more. This increase in national savings rates increases the stock of capital in developing countries already facing
### Page 15: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: ● Dependency ratio, 1.BETTER SKILL DEVELOPMENT, National Skill Development Corporation (NSDC), National Skill Development Agency, National Skills Qualifications Framework (NSQF)
- **Core Sub-Topic Detail**: 15 ○ In 2017, Lant Pritchett and other researchers at the Harvard Kennedy School assessed state capability from 1996 to 2012 for 102 countries. They found that the state capability in India had worsened over that period. ○ Their study implied that co
### Page 16: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: NSQF in India was notified on 27th December 2013., National Skill Certification and Money Reward Scheme, BETTER HEALTHCARE
- **Core Sub-Topic Detail**: 16 ● These levels, graded from one to ten, are defined in terms of learning outcomes which the learner must possess regardless of whether they were acquired through formal, non-formal or informal learning. ● It is, therefore, a nationally integrated 
### Page 17: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Economic Survey 2017-2018
- **Core Sub-Topic Detail**: 17 BETTER STARTUP ECOSYSTEM ● Startup India is a flagship initiative of the Government of India, intended to build a strong eco- system for nurturing innovation and Startups in the country that will drive sustainable economic growth and generate larg
### Page 18: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: ● Unmet need of Family Planning, ● Age at Marriage and first childbirth, ● Spacing between Births, Steps being taken by the government for population control, Scheme for ASHAs to Ensure spacing in births., ● Family Planning Logistic Management and Information System (FP-LMIS), Jansankhya sthirata kosh (jsk)
- **Core Sub-Topic Detail**: 18 FACTORS INFLUENCING POPULATION GROWTH ● Unmet need of Family Planning: This includes the currently married women, who wish to stop child bearing or wait for next two or more years for the next child birth, but not using any contraceptive method. ○
### Page 19: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Welfare, implemented the following schemes, Examples outside India, Alternative approaches
- **Core Sub-Topic Detail**: 19 ● Jansankhya Sthirata Kosh (JSK) an autonomous body under Ministry of Health and Family Welfare, implemented the following schemes: 1. Prerna Scheme (for delaying marriage, childbirth and spacing), 2. Santushti Scheme (Public Private Partnership f
### Page 20: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: The 2022 report was titled “Seeing the Unseen, UNITED NATIONS POPULATION FUND (UNFPA), In 1967, UNFPA was established.
- **Core Sub-Topic Detail**: 20 ● In particular, men in rural areas should be motivated and urged to use contraception to reduce the burden on women. ● In cities, areas should be identified with low-income families and trained health workers should be sent to spread awareness on
### Page 21: POPULATION AND DEMOGRAPHY
- **Key Concepts & Entities**: Report
- **Core Sub-Topic Detail**: 21 ● UNFPA is not supported by the UN budget, instead, it is entirely supported by voluntary contributions of donor governments, intergovernmental organizations, the private sector, foundations and individuals. Report: State of World Population Repor

---

## MODULE: Poverty-Inequality--Hunger-Final_1694077655.pdf
- **Total Pages**: 26 pages
- **Target Repository Display**: Display 04 (Poverty Lines (Alagh, Lakdawala, Tendulkar, Rangarajan), Gini, GHI)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: Poverty, inequality, Hunger
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 CONTENT Poverty, inequality Hunger 1. POVERTY ...................................................................................................................................................... 2 2. Introduction .................................
### Page 2: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Absolute Poverty, ● Relative Poverty, ● Multidimensional Poverty
- **Core Sub-Topic Detail**: 2 POVERTY INTRODUCTION ● Poverty is a state or condition in which a person or community lacks the financial resources and essentials for a minimum standard of living. Poverty means that the income level from employment is so low that basic human need
### Page 3: Poverty, inequality, Hunger
- **Key Concepts & Entities**: o For example, ● Situational Poverty, ● Generational Poverty, ● Rural poverty, ● Given by Erik Allard, it includes three dimensions as, developed multidimensional capabilities framework with five capabilities as, dimensions (with 10 indicators) as
- **Core Sub-Topic Detail**: 3 o The Global Multidimensional Poverty Index (MPI) was developed in 2010 by the Oxford Poverty & Human Development Initiative (OPHI) and the United Nations Development Programme. o For example: A person who is poor can suffer multiple disadvantages 
### Page 4: Poverty, inequality, Hunger
- **Key Concepts & Entities**: develop
- **Core Sub-Topic Detail**: 4 o Standard of Living (Electricity, Drinking Water, Sanitation, Flooring, Cooking Fuel and Assets). ● The MPI value is calculated by multiplying the poverty headcount or incidence of multidimensional poverty and the Intensity of multidimensional pov
### Page 5: Poverty, inequality, Hunger
- **Key Concepts & Entities**: DATA COLLECTION METHODS FOR POVERTY ESTIMATION, The following are the data collection methods used to identify the poor in India, ● Uniform Resource Period (URP), ● Mixed Reference Period (MRP), ● VM Dandekar and N Rath (1971), ● Alagh Committee (1979), ● Lakdawala Committee (1993)
- **Core Sub-Topic Detail**: 5 ● Poverty is measured based on consumer expenditure surveys of the National Sample Survey Organisation. A poor household is defined as one with an expenditure level below a specific poverty line. ● The incidence of poverty is measured by the povert
### Page 6: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Tendulkar Committee (2009), shortcomings of the previous methods, The committee recommended  major changes, ● C. Rangarajan(2012)
- **Core Sub-Topic Detail**: 6 ○ However, it disaggregated poverty lines into state-specific poverty lines in order to reflect the inter-state price differentials. ○ The committee based their findings on the assumption that the basket used to calculate Consumer Price Index-Indus
### Page 7: Poverty, inequality, Hunger
- **Key Concepts & Entities**: Poverty Threshold, ● Arvind Panagariya Task Force (2015)
- **Core Sub-Topic Detail**: 7 ■ To examine divergence between the consumption estimates based on the NSSO methodology and those emerging from the National Accounts aggregates. ■ To review international poverty estimation methods and indicate whether based on these, a particular
### Page 8: Poverty, inequality, Hunger
- **Key Concepts & Entities**: Europe, The US uses a much simpler method., Note
- **Core Sub-Topic Detail**: 8 WHY HAS THERE BEEN SO MUCH CRITICISM ABOUT THE POVERTY LINE IN INDIA? ● According to critics, the government has deliberately kept poverty line low. ● A low poverty line has enabled the government to show that millions have moved out of poverty. ● 
### Page 9: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Dimensions and Indicators, ■ Nutrition, ■ Child-Adolescent Mortality, ■ Maternal Health, ■ Years of Schooling, ■ School Attendance, ■ Cooking Fuel, ■ Sanitation
- **Core Sub-Topic Detail**: 9 Development Programme (UNDP)).; ranking States and Union Territories based on their performance ○ NITI Aayog has also constituted an inter-ministerial MPI Coordination Committee (MPICC) to consult twelve Line Ministries mapped to each National MPI 
### Page 10: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● The household is deprived if it does not own more than one of these assets, ■ Bank Account
- **Core Sub-Topic Detail**: 10 ● The household is deprived if it does not own more than one of these assets: radio, TV, telephone, computer, animal cart, bicycle, motorbike, or refrigerator; and does not own a car or truck. ■ Bank Account: weight (1/21) ● No household member ha
### Page 11: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Colonial Exploitation, ● Population Explosion, ● Low Agricultural Productivity, ● Inefficient Resource utilisation, ● Low Rate of Economic Development, ● Price Rise, ● Unemployment, ● Lack of Capital and Entrepreneurship
- **Core Sub-Topic Detail**: 11 CAUSES OF POVERTY IN INDIA ● Colonial Exploitation: The British colonisation and rule over India for about two centuries de- industrialised India by ruining its traditional handicrafts and textile industries. Colonial Policies transformed India to
### Page 12: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Effects of poverty on children, ● Effects of poverty on terrorism, ● Effect of poverty on Economy, FEMINIZATION OF POVERTY
- **Core Sub-Topic Detail**: 12 o The poor are more likely to be homeless and unable to buy their own homes. Many poor families spend more than half their income on rent, and they tend to live in poor neighbourhoods that lack job opportunities, good schools and other features of
### Page 13: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● factors behind informalization of female workforce in India, o Maternity benefit laws, o Feminisation of agriculture, and the World Bank Group’s twin goals for 2030, ● SDG 1, ● Targets
- **Core Sub-Topic Detail**: 13 ● United Nations Development Fund for Women (UNIFEM)  describes it as “the burden of poverty borne by women, especially in developing countries”. ● Women working in informal sectors are paid less than men, and mothers also bear the costs of caring
### Page 14: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Integrated Rural Development Programme (IRDP), ● Jawahar Rozgar Yojana/Jawahar Gram Samridhi Yojana, ● Rural Housing - Indira Awaas Yojana, ● Food for Work Programme, ● National Old Age Pension Scheme (NOAPS), ● Annapurna Scheme, ● Sampoorna Gramin Rozgar Yojana (SGRY), ● Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA) 2005
- **Core Sub-Topic Detail**: 14 POVERTY ALLEVIATION PROGRAMS IN INDIA ● Integrated Rural Development Programme (IRDP): It was introduced in 1978-79 and universalized from 2nd October, 1980, aimed at providing assistance to the rural poor in the form of subsidy and bank credit fo
### Page 15: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Pradhan Mantri Jan Dhan Yojana, ● Regional variance, poverty line is stark, ● Feminization of Poverty, ● Rapid Urbanization, ● Human Resources Development, EMPLOYMENT INTENSIVE SUSTAINED RAPID GROWTH, ● Sustained rapid growth works in two ways
- **Core Sub-Topic Detail**: 15 ● Pradhan Mantri Jan Dhan Yojana: It aimed at direct benefit transfer of subsidy, pension, insurance etc. and attained the target of opening 1.5 crore bank accounts. The scheme particularly targets the unbanked poor. CHALLENGES RELATED TO ERADICAT
### Page 16: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Inequality can be broadly classified in to, o Economic inequality, o Social inequality, Both these categories are deeply
- **Core Sub-Topic Detail**: 16 ● Each Gram Panchayat may be asked to identify five of the village's poorest families and work to lift them out of poverty. The Panchayat may make certain that these families receive all government benefits. ● With the Aadhar account allowing data
### Page 17: Poverty, inequality, Hunger
- **Key Concepts & Entities**: LORENZ CURVE, GINI COEFFICIENT, THEIL'S INDEX, The Atkinson Index, Hoover index
- **Core Sub-Topic Detail**: 17 women. In patriarchal societies large gender wage gap tends to exist. METHODS TO MEASURE INCOME INEQUALITY LORENZ CURVE: ●  It is a graphical representation of the distribution of wealth in a society. On the horizontal axis is the cumulative numbe
### Page 18: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ECONOMIC INEQUALITY, the Prime Minister (EAC-PM)
- **Core Sub-Topic Detail**: 18 INEQUALITY AND ECONOMIC GROWTH (KUZNETS CURVE) ● The relationship between the two is illustrated using the Kuznets curve in Economics. ● Kuznets curve used to demonstrate the hypothesis that economic growth initially leads to greater inequality, f
### Page 19: Poverty, inequality, Hunger
- **Key Concepts & Entities**: GENDER INEQUALITY, CASTE INEQUALITY, RELIGIOUS INEQUALITY, ETHNICITY, and complex. The major causes are, ● Large-scale informal employment, ● Inter-state inequalities
- **Core Sub-Topic Detail**: 19 GENDER INEQUALITY: ● The Global Gender Gap Report, 2022, ranks India at 135 among 146 countries. o Four parameters for measuring gender inequality are economic participation and opportunity, health and survival, educational attainment and politica
### Page 20: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Rising population, ● Low levels of education and skills, ● Social Conflicts, ● Ethnic Movements, ● Alienation of Minorities, ● Poor Development Indicators, ● Economic Risks, ● Constitutional Provisions
- **Core Sub-Topic Detail**: 20 ● Rising population: Increasing population pressure and scarce resources have been a major cause of increasing inequality. As the number of people is rising, there is an uneven distribution of scarce resources among people leading to inequality in
### Page 21: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Progressive Taxes, ● Economic Policies, ● Employment Generation, ● SDG-10, o Targets
- **Core Sub-Topic Detail**: 21 o Religious minority groups need special attention through representation in government jobs, provision of institutional credit, improvement of their education access, protection of their human rights by empowering National commission for Minority
### Page 22: Poverty, inequality, Hunger
- **Key Concepts & Entities**: o India has seen improvement in child stunting and child mortality between 2014 and 2022, ● It is calculated on the basis of four indicators, o Undernourishment, o Child Wasting, o Child Stunting, o Child Mortality, ISSUES WITH GLOBAL HUNGER INDEX 2022, the government’s contention
- **Core Sub-Topic Detail**: 22 o Wasting, usually the result of starvation or disease, is an indicator of acute malnutrition with substantial weight loss. HUNGER IN INDIA ● While the food security situation is progressively improving, access to nutritional and balanced food is 
### Page 23: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Poverty Backing Hunger, ● Faulty Public Distribution, ● Unidentified Hunger, ● Hidden Hunger, ● Gender Inequality, ● Lack of Immunisation, ● Lack of Audit for Nutritional Programmes, ● Targets under SDG-2
- **Core Sub-Topic Detail**: 23 o It is estimated that hidden hunger affects more than two billion people worldwide, particularly in low- and middle-income countries where there is a reliance on low-cost food staples and where the diversity of the diet is limited. o In India, ac
### Page 24: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Direct targeted interventions, ● POSHAN ABHIYAAN, ● Anaemia Mukt Bharat (AMB) strategy, ● Nutrition Smart Village, ● Mission Indradhanush (MI), ● Food Fortification, ● Integrated Child Development Services (ICDS) Scheme, ● Zero Hunger By World Food Programme
- **Core Sub-Topic Detail**: 24 INITIATIVES TAKEN BY THE INDIAN GOVERNMENT ● Direct targeted interventions: Government implements several schemes and programs like Anganwadi Services, Scheme for Adolescent Girls and Pradhan Mantri Matru Vandana Yojana under the Umbrella Integrat
### Page 25: Poverty, inequality, Hunger
- **Key Concepts & Entities**: ● Low budget, ● Underutilisation of budget, ● Lack of monitoring, ● Food wastage, ● Social factors, ● Governance related issues, ● Viewing nutrition through different lenses, ● Bringing Social Audit Mechanism
- **Core Sub-Topic Detail**: 25 WHY INDIA HAS NOT BEEN ABLE TO ERADICATE HUNGER AND MALNUTRITION? ● Low budget: The allocation towards child nutrition in Union budget 2021-22 has dropped by 18.5 per cent compared to 2020- 21. ● Underutilisation of budget: 2020 Comptroller and Au
### Page 26: Poverty, inequality, Hunger
- **Key Concepts & Entities**: .       Purchasing power parity at national level, Select the correct answer using the codes given below, .       Undernourishment, .       Child stunting, .       Child mortality, Select the correct answer using the code given below
- **Core Sub-Topic Detail**: 26 PYQS (UPSC) PRELIMS Q. The Multi-dimensional Poverty Index developed by Oxford Poverty and Human Development Initiative with UNDP support covers which of the following? (2012) 1.       Deprivation of education, health, assets and services at house

---

## MODULE: Taxation-FINAL_1694077297.pdf
- **Total Pages**: 42 pages
- **Target Repository Display**: Display 05 (Direct & Indirect Taxes, GST Architecture, Tax Buoyancy, Reforms)
- **Exhaustive Page-by-Page Pedagogical Breakdown**:

### Page 1: Taxation
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 1 1. Introduction ............................................................................................................................................................ 3 2. Classification of Taxes ..............................................
### Page 2: Taxation
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 2 Function of GST council .................................................................................................................................... 22 E-Way Bill  ……………………………………………………………………………………………………….22 Benefits of E-Way Bill ..........
### Page 3: Taxation
- **Key Concepts & Entities**: ● Example, financial year 2022-23, the income tax slabs and rates for individuals are as follows, ○ For individuals with income up to Rs. 2.5 lakh, ○ For individuals with income between Rs. 2.5 lakh and Rs. 5 lakh, ○ For individuals with income between Rs. 5 lakh and Rs. 7.5 lakh, ○ For individuals with income between Rs. 7.5 lakh and Rs. 10 lakh, ○ For individuals with income between Rs. 10 lakh and Rs. 12.5 lakh, ○ For individuals with income between Rs. 12.5 lakh and Rs. 15 lakh
- **Core Sub-Topic Detail**: 3 TAXATION INTRODUCTION Taxation is an instrument used by the Governments to garner resources. These resources are used by the governments to pay for the expenditure that the government incurs in order to provide services to the people. Though the ta
### Page 4: Taxation
- **Key Concepts & Entities**: ○ For individual B
- **Core Sub-Topic Detail**: 4 ○ For individual B: the tax paid by B with reference to his annual income is: 10,000/1, 00,000 * 100 = 10%. ● It is clear from the above example that the individual having a lesser income is paying more tax in comparison to the person having more i
### Page 5: Taxation
- **Key Concepts & Entities**: Schedule VII provides for the three lists
- **Core Sub-Topic Detail**: 5 Meaning Tax, levied on person’s income and wealth and is paid directly to the government. Tax levied on a person who consumes the goods and services and is paid
### Page 6: Taxation
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 6 On Income • Corporation Tax • Personal Income Tax •
### Page 7: Taxation
- **Key Concepts & Entities**: three categories of “individual “taxpayers such as, .5 lakh - 5 lakh, regime, .5-5 lakhs
- **Core Sub-Topic Detail**: 7 • It is governed by the Income Tax Act, 1961 and  is levied on individuals, Hindu Undivided Family (HUF), partnership firms etc. Related Information Income tax slab: Indian Income tax levies tax on individual taxpayers on the basis of a slab system
### Page 8: Taxation
- **Key Concepts & Entities**: Number of slabs decreased, Tax Rebate Limit Raised
- **Core Sub-Topic Detail**: 8 • The new income tax regime was made optional - an individual may continue to pay tax as per the old regime and avail of deductions and exemptions. Changes in Budget 2023 Changes in new Income Tax Regime Changes in new Income Tax Regime
### Page 9: Taxation
- **Key Concepts & Entities**: Foreign Companies
- **Core Sub-Topic Detail**: 9 Corporations not seeking any incentives/exemptions 22% (earlier 30%) + applicable cess and surcharge. Effective corporate tax rate of 25.17 companies don't have to pay
### Page 10: Taxation
- **Key Concepts & Entities**: in the hands of shareholder (i.e.  shareholder will pay income tax on it. The Benefits of this are
- **Core Sub-Topic Detail**: 10 DIVIDEND DISTRIBUTION TAX Dividend Distribution Tax (DDT) is a tax levied on dividends distributed by companies out of their profits among their shareholders. The Dividend Distribution Tax is taxable at source and is deducted at the time of the di
### Page 11: Taxation
- **Key Concepts & Entities**: Let’s calculate the STT on this transaction
- **Core Sub-Topic Detail**: 11 treated as long term capital gain and would be taxed accordingly Example • Suppose Mr X sells a capital Asset ---------> He has to pay Capital Gain Tax------> •
### Page 12: Taxation
- **Key Concepts & Entities**: Example, Under clause 47A of the Section 2 of Income Tax Act the virtual digital assets means
- **Core Sub-Topic Detail**: 12 • Digital Services tax is part of the OECD’s two-pillar plan. This plan has been agreed upon by 137 countries (including India) in 2021 to reform international taxation rules and address the tax challenges arising from the digitalization of the ec
### Page 13: Taxation
- **Key Concepts & Entities**: agricultural income generally means, Arguments against the Taxation of Agriculture Income
- **Core Sub-Topic Detail**: 13 • The Central Government may include or exclude any other digital asset from the definition of the virtual digital asset by notification in the Official Gazette. The taxation regime • Since 1st April 2022, under Section 115BBH of the Income Tax Ac
### Page 14: Taxation
- **Key Concepts & Entities**: ●        Agrarian distress, ●        Agriculture is an informal sector, Arguments in favour of the Taxation of Agriculture Income, following three reasons in support of taxing the agriculture income, Administrative reforms
- **Core Sub-Topic Detail**: 14 income to show. ●        Agrarian distress: With so many farmers committing suicide because of pending debts, low productivity and small income, imposing an agriculture tax will add to their burden. ●        Agriculture is an informal sector: Almo
### Page 15: Taxation
- **Key Concepts & Entities**: Technological reforms, Restructuring of the Income Tax Department, Taxpayers’ Charter, Tax grievance redressal system, BUDGET 2023-24
- **Core Sub-Topic Detail**: 15 o Computerisation involving allotment of a unique identification number to taxpayers which is emerging as a unique business identification number. o Creation of Tax Information Network (TIN) by National Securities Depository Limited (NSDL) to mode
### Page 16: Taxation
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 16 investment in residential house sections 54 and 54F to be capped at Rs. 10 crore for better targeting of tax concessions and exemptions. Online Gaming •
### Page 17: Taxation
- **Key Concepts & Entities**: Ad- Valorem tax, .Excise Duty, It was implemented in 1944., It has now been replaced by GST., Three kinds of excise duties existed in India are, .Central Sales Tax, It’s now replaced by GST.
- **Core Sub-Topic Detail**: 17 INDIRECT TAXES TYPES OF INDITRECT TAX Ad- Valorem tax: Ad Valorem tax is a tax imposed as percentage of the value of the product. For example, customs duty of 20% on solar panel cells costing Rs 10,000. The most common ad valorem taxes are propert
### Page 18: Taxation
- **Key Concepts & Entities**: .Customs Duty, It was implemented in 1962., Its goal is to safeguard the country's economy., .Basics, For example, For Example
- **Core Sub-Topic Detail**: 18 3.Customs Duty ●        It was implemented in 1962. ● When commodities are transferred across international boundaries, customs duty is applied as a tariff or tax. ●        Its goal is to safeguard the country's economy. 4.Basics
### Page 19: Taxation
- **Key Concepts & Entities**: It is now subsumed under GST., MODVAT (1986-2004), For Example, CENVAT (2004-2017), VAT (2005-2017)
- **Core Sub-Topic Detail**: 19 imports from the neighbouring country 9.Service Tax ●        In India, a service tax is levied on all services rendered. It also had a 'negative list' exclusion criterion, where some services are excluded from the tax net. ●         It is now subs
### Page 20: Taxation
- **Key Concepts & Entities**: GST (2017), cascading effect of taxes has been significantly reduced. Here's how, Input Tax Credit (ITC), Subsuming of Multiple Taxes, Uniform Tax Rates, Example
- **Core Sub-Topic Detail**: 20 • The tax paid at an earlier stage is called ‘Input tax credit (ITC)’, and this credit can be used against a tax at a later stage. GST (2017): It is Comprehensive, multi-stage, destination-based tax that is levied on every value addition. It is an
### Page 21: Taxation
- **Key Concepts & Entities**: Implementation, Amendment to the Constitution for GST, Constitutional provisions related to GST, Article 246A, Article 269A, Article 270, Article 279A, Components of GST
- **Core Sub-Topic Detail**: 21 Key Features of GST Implementation: The Goods and Service Tax Act was passed in the Parliament on 29th March 2017. The Act came into effect on 1st July 2017. Amendment to the Constitution for GST: GST was introduced in 2017 as a comprehensive indi
### Page 22: Taxation
- **Key Concepts & Entities**: simultaneous power to legislate on GST as
- **Core Sub-Topic Detail**: 22 • The GST Council has a quorum requirement of one-half of the total members for present at the meeting. • Its decisions are based on a majority of not less than three-fourths of the weighted votes of the members present and voting.
### Page 23: Taxation
- **Key Concepts & Entities**: faced some challenges, which are as follows, ● Delayed Payments
- **Core Sub-Topic Detail**: 23 Benefits of E-Way Bill ● It relaxes the need for constant inspection and frequent interruptions in the trip, which had earlier led to delays and an increase in the costs for the transporters. ● It also contains the vehicle number, which makes it e
### Page 24: Taxation
- **Key Concepts & Entities**: ● Revenue Collection Shortfall, ● Disputes over Compensation Calculation, ● Political Disputes
- **Core Sub-Topic Detail**: 24 o In 2020 (Corona Period), due to huge shortfalls in the tax collection under GST the Central government and State Government came at loggerheads as Centre has shown its incapability to compensate the States as promised under the GST Act 2017. ▪ T
### Page 25: Taxation
- **Key Concepts & Entities**: 9,000 (27,000 - 18,000). Total GST liability of the manufacturer, One should have received the products/services, Advance Ruling can be sought for the following questions, classification of any goods or services or both;, attract Foreign Direct Investment (FDI);, reduce litigation;
- **Core Sub-Topic Detail**: 25 ● For example, let's say a manufacturer buys raw materials worth Rs. 1 lakh, and the GST rate applicable is 18%. The GST paid on the purchase of raw materials is Rs. 18,000. If the manufacturer sells the finished product for Rs. 1.5 lakhs, and the
### Page 26: Taxation
- **Key Concepts & Entities**: ●  Economic Growth, ● Removal of Cascading Effect, ● Cooperative Federalism, ● Ease of Use, ●  Ecosystem of automated taxation, ●  Logistical efficiency and a reduction in production costs, ● Concerns of States, ● Compromising the Constitutional Authority of Parliament
- **Core Sub-Topic Detail**: 26 BENEFITS OF GST ●  Economic Growth: GST will lead to an improvement in tax compliance by combining different types of taxes and lowering the tax burden on the end use. It will aid in the creation of a unified national market for India.  Inflation 
### Page 27: Taxation
- **Key Concepts & Entities**: BUDGET 2023
- **Core Sub-Topic Detail**: 27 ● Governments typically levy a one-off tax retrospectively over and above the normal rates of tax on such profits, called windfall tax. ● One area where such taxes have routinely been discussed is oil markets, where price fluctuation leads to vola
### Page 28: Taxation
- **Key Concepts & Entities**: Primary introductory schema
- **Core Sub-Topic Detail**: 28 vehicles Electronics ● Relief in customs duty on import of certain parts and inputs like camera lens. ● To continue with the concessional duty on lithium-ion cells for batteries for another year.
### Page 29: Taxation
- **Key Concepts & Entities**: reasons making the tax bases narrow which are as follows, ● Constitutional assignment of taxes, ●  High contribution of the primary sector, ●  Large presence of informal sector, ●   Low per capita income, ● Large quantum of exemptions, ●  Black Money, ●  Disputes between tax administration and taxpayers
- **Core Sub-Topic Detail**: 29 India’s Tax-GDP Ratio ● India’s Tax/GDP ratio is low, at around 10-11% of GDP. It has stayed close to that level for the last 20 years. In 2019, it hit a decade low of 10% of GDP, the same as in 2014. Taxes as a per cent of GDP Factors contributin
### Page 30: Taxation
- **Key Concepts & Entities**: Improving tax administration, towards this direction are, ● Corporate Tax rate cut, ● Launch of GST, both goods and services. Some of the key benifits of GST are, ○ Reducing corruption and leakage, years. Important administrative measures are, Aadhaar - PAN linkage
- **Core Sub-Topic Detail**: 30 ● Improving tax administration Refining tax structure Simplified tax structure with optimum number of tax rates, optimum tax rates, low concessions and deductions etc., makes low scope for tax avoidance as well as tax evasion. Government efforts t
### Page 31: Taxation
- **Key Concepts & Entities**: Late filing of income tax return, Concealing income to evade tax, Not getting accounts audited, ● Less payment of tax, ● Increase in Corruption activities, ● Uncontrollable Inflation
- **Core Sub-Topic Detail**: 31 crore, and the total tax revenue collected is Rs. 1,00,000 crore. The tax-to-GDP ratio in this case is 10% (i.e. Rs. 1,00,000 crore divided by Rs. 10,00,000 crore). ○ Now, let's assume that the GDP of the country increases to Rs. 11,00,000 crore, 
### Page 32: Taxation
- **Key Concepts & Entities**: ● Funding in alternatives, ● Transfer of Indian Funds Abroad to Safe Heavens, ●  Widening of the Income Tax Base in India, ■ Use of Computer-aided technology, ■ Imposing penalties and filing prosecution, ● Boosting Economic Growth, ● Improving infrastructure, More funds for government initiatives
- **Core Sub-Topic Detail**: 32 ● Funding in alternatives: All the evaders of tax try to fund in their illegal gains into the alternatives, one of which is gold jewellery and by doing this they just secure their wealth and this money can be get back by just converting the jewell
### Page 33: Taxation
- **Key Concepts & Entities**: A person running a shop in the, On the other hand, black, ● Hawala system, ● Round Tripping, a foreign jurisdiction. It can be accomplished through, ○ P-Notes, ● Double Taxation Avoidance Agreements (DTAA), ○ Misuse of DTAA
- **Core Sub-Topic Detail**: 33 The income which is not reported to the tax  authorities is referred to as black money. The source of black money can be both legitimate and illegitimate. ●  A person running a shop in the
### Page 34: Taxation
- **Key Concepts & Entities**: ● Tax Havens, ●  Investment, ● Improper Documentation, Black money is a security issue for the country.
- **Core Sub-Topic Detail**: 34 ■ For example, If the company (Shell Company) is registered in a tax haven and carries out the operations through its subsidiary based in India. ■ Even for the earnings it makes in India, the company would only be required to pay taxes in the tax 
### Page 35: Taxation
- **Key Concepts & Entities**: Counterfeiting government stamps or currency., Cheque dishonour., Money laundering., Transactions defrauding creditors, Note, The Act defines a benami transaction as a transaction where, The transaction is made in a fictitious name
- **Core Sub-Topic Detail**: 35 Legislation to Prevent Black Money in India The Fugitive Economic Offenders Act , 2018 Purpose It seeks to confiscate properties of economic offenders who have left the country to avoid facing criminal prosecution or refuse to return to the countr
### Page 36: Taxation
- **Key Concepts & Entities**: investigations regarding benami transactions, 1. Benami Property, 2. Benamidar, 3. Beneficial Owner, Preventing money laundering., Note, ● Part A includes offences under acts namely
- **Core Sub-Topic Detail**: 36 investigations regarding benami transactions: o Initiating Officer o Approving Authority o Administrator o Adjudicating Authority ● If an Initiating Officer believes that a person is a benamidar, he may issue a
### Page 37: Taxation
- **Key Concepts & Entities**: Part C includes trans-border crimes, laundering, such as, ● Money laundering is punishable with, ● Money Laundering Redefined, Continuing Nature of Offence
- **Core Sub-Topic Detail**: 37 o Indian Penal Code, Prevention of Corruption Act, Narcotics Drugs and Psychotropic Substances Act, Antiquities and Art Treasures Act, Trademark Act, Wildlife Protection Act, Copyright Act and Information Technology Act. ● Part B includes offences
### Page 38: Taxation
- **Key Concepts & Entities**: ● Undisclosed foreign income/assets, ● Failure to furnish returns, ● Second time defaulter, ● Other defaults, ● Wilful attempt to evade tax, ● Wilful attempt to evade payment of tax, ● Punishment for abetment, ● Liability of company
- **Core Sub-Topic Detail**: 38 One - time compliance opportunity The Act gave a one-time opportunity to Indian residents to declare undisclosed foreign income and assets. Such persons would be permitted to file a declaration before a tax authority, and pay a penalty at the rate
### Page 39: Taxation
- **Key Concepts & Entities**: It is a tax on externalities., For example Carbon taxes.
- **Core Sub-Topic Detail**: 39 ● Multilateral/ bilateral treaties: Countries like India have signed multilateral/ bilateral treaties with tax havens to increase transparency and sharing of information with an aim to curb tax evasion. Similarly, the OECD Base erosion and profit 
### Page 40: Taxation
- **Key Concepts & Entities**: ● Bilateral APA, ● Multilateral APA, India and APA
- **Core Sub-Topic Detail**: 40 ADVANCE PRICING AGREEMENT (APA) Advance Pricing Agreement (APA) is an agreement between a taxpayer and the tax authority specifying the Transfer pricing methodology (TPM) for pricing the tax payer’s transactions for future years. It aims to provid
### Page 41: Taxation
- **Key Concepts & Entities**: avoidance arrangement” (IAA) for which following two conditions have to be satisfied, The main purpose is to obtain tax benefit, ● It has one of the following characteristics, Answer, Select the correct answer using the code given below
- **Core Sub-Topic Detail**: 41 Procedure ● The government has  specified a procedure in which GAAR notices can be issued. ● It was decided that before issuing a notice, a tax officer must escalate the matter to a tax commissioner. ●  If the commissioner is convinced, then it wi
### Page 42: Taxation
- **Key Concepts & Entities**: Answer, (Q). Consider the following statements
- **Core Sub-Topic Detail**: 42 (c) 1 and 3 only (d) 1, 2 and 3 Answer: (a) (Q). Consider the following statements : (2017) (1) Tax revenue as a percent of GDP of India has steadily increased in the last decade. (2) Fiscal deficit as a percent of GDP of India has steadily increa

---

## 4. DETAILED SPECIFICATION OF 16 MISSING EXPLANATORY SVGS

To resolve the visual explanation deficit identified by the user, the repository visual catalog must be expanded with 16 dedicated, standalone explanatory SVGs:

### SVG 01: 4-Sector Circular Flow of Income (Display 01)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E01-CIRCULAR-FLOW.svg`
- **Core Concept**: Shows real flows (goods, services, factor services) and money flows (wages, rent, interest, profit, consumption expenditure) across Households, Firms, Government, and External Sector, with leakages (Savings, Taxes, Imports) and injections (Investment, Government Spending, Exports).
- **Dimensions**: 1200 x 675, role="img", aria-labelledby, semantic colors, zero dashes.

### SVG 02: National Income Aggregates Calculation Tree (Display 01)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E01-NATIONAL-INCOME-TREE.svg`
- **Core Concept**: Stepper showing transitions:
  - GDP to GNP (+ NFIA)
  - Gross to Net (- Depreciation)
  - Factor Cost to Market Price (+ Net Indirect Taxes: Indirect Taxes - Subsidies)
  - GVA at basic prices to GDP at market prices.

### SVG 03: The Deficit Cascade & Budget Account Tree (Display 05 & 06)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E05-DEFICIT-CASCADE.svg`
- **Core Concept**: Hierarchical tree diagram breaking down:
  - Total Receipts: Revenue Receipts (Tax + Non-Tax) vs Capital Receipts (Non-Debt: Disinvestment/Recovery vs Debt: Borrowings).
  - Total Expenditure: Revenue Expenditure vs Capital Expenditure.
  - Deficit Cascade:
    - Revenue Deficit = Revenue Expenditure - Revenue Receipts.
    - Effective Revenue Deficit = Revenue Deficit - Grants for Creation of Capital Assets.
    - Fiscal Deficit = Total Expenditure - (Revenue Receipts + Non-Debt Capital Receipts).
    - Primary Deficit = Fiscal Deficit - Interest Payments.

### SVG 04: Money Creation & Fractional Reserve Banking Stepper (Display 07)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E07-MONEY-MULTIPLIER.svg`
- **Core Concept**: Step-by-step flow showing Initial Cash Deposit of Rs 1,000 in Bank A -> CRR 10% (Rs 100 retained) -> Rs 900 loaned out -> deposited in Bank B -> CRR 10% (Rs 90 retained) -> Rs 810 loaned out... demonstrating Money Multiplier Formula: $m = 1 / 	ext{CRR}$, generating total credit of Rs 10,000.

### SVG 05: Monetary Policy Transmission Pipeline (Display 07)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E07-TRANSMISSION-PIPELINE.svg`
- **Core Concept**: 5-stage horizontal pipeline:
  - Stage 1: RBI MPC hikes Repo Rate (+50 bps).
  - Stage 2: Money Market rates (Call Money, CBLO/TREPS) adjust instantly.
  - Stage 3: Commercial Banks hike deposit rates and Marginal Cost of Funds Based Lending Rate (MCLR) / External Benchmark Lending Rate (EBLR).
  - Stage 4: Borrowing costs for businesses and home loans rise; credit growth slows.
  - Stage 5: Aggregate consumer and investment demand cools; inflation drops towards 4% target.

### SVG 06: Inflation Measurement & Phillips Curve Dynamics (Display 02)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E02-INFLATION-PHILLIPS.svg`
- **Core Concept**: Side-by-side comparison:
  - Left: CPI (Combined, 2012=100, Food 45.86%, Housing 10.07%, Fuel 6.84%) vs WPI (2011-12=100, Manufactured 64.23%, Primary Articles 22.62%, Fuel & Power 13.15%).
  - Right: Short-Run Phillips Curve (inverse relation between inflation and unemployment) vs Long-Run Vertical Phillips Curve at Non-Accelerating Inflation Rate of Unemployment (NAIRU).

### SVG 07: Asset Quality Classification & NPA Resolution Stepper (Display 08)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E08-ASSET-QUALITY-IBC.svg`
- **Core Concept**: Two-tiered visual framework:
  - Tier 1: Early stress monitoring: SMA-0 (1-30 days overdue), SMA-1 (31-60 days), SMA-2 (61-90 days).
  - Tier 2: Non-Performing Assets: Sub-Standard (NPA <= 12 months), Doubtful (D1: 1-2 yrs, D2: 2-3 yrs, D3: >3 yrs), Loss Asset.
  - Resolution pathways: SARFAESI Act, IBC 2016 (CIRP 180+90 days, CoC 66% vote), NARCL-IDRCL Bad Bank.

### SVG 08: Financial Market Taxonomy & Money Market Instruments (Display 08)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E08-FINANCIAL-MARKETS.svg`
- **Core Concept**: Structural classification of Indian Financial System:
  - Money Market (Short-term <= 1 year, regulated by RBI): Call/Notice Money, Treasury Bills (91, 182, 364 days), Commercial Papers, Certificates of Deposit, Cash Management Bills.
  - Capital Market (Long-term > 1 year, regulated by SEBI): Primary Market (IPO, FPO, Private Placement) vs Secondary Market (BSE, NSE); Equity vs Debt instruments.

### SVG 09: GST Architecture & Input Tax Credit Flowchart (Display 05)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E05-GST-ITC-FLOW.svg`
- **Core Concept**: Value chain diagram with numerical worked example:
  - Raw material supplier sells at Rs 100 + 18% GST = Rs 118 (tax paid: Rs 18).
  - Manufacturer adds value of Rs 50, sells at Rs 150 + 18% GST = Rs 177. Gross tax: Rs 27. Net tax paid: Rs 27 - Rs 18 (ITC) = Rs 9.
  - Retailer adds value of Rs 50, sells at Rs 200 + 18% GST = Rs 236. Gross tax: Rs 36. Net tax paid: Rs 36 - Rs 27 (ITC) = Rs 9.
  - Shows CGST/SGST 50:50 apportionment and IGST cross-utilization rules.

### SVG 10: Lorenz Curve & Gini Coefficient Geometry (Display 04)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E04-LORENZ-GINI.svg`
- **Core Concept**: Geometric plot showing Cumulative Percentage of Population on X-axis and Cumulative Percentage of National Income on Y-axis. 45-degree Line of Perfect Equality. Shaded Area A between equality line and Lorenz Curve, Area B below Lorenz Curve. Formula: $	ext{Gini} = A / (A+B)$, explaining values from 0 (perfect equality) to 1 (perfect inequality).

### SVG 11: Poverty Line Committees Evolution Matrix (Display 04)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E04-POVERTY-COMMITTEES.svg`
- **Core Concept**: Chronological comparison stepper:
  - 1979: Y.K. Alagh Committee (Calorie norms: 2400 rural / 2100 urban).
  - 1993: D.T. Lakdawala Committee (State-specific poverty lines using CPI-AL and CPI-IW).
  - 2009: Suresh Tendulkar Committee (Mixed Reference Period, delinked from calories, per capita per day: Rs 27 rural / Rs 33 urban, 21.9% poverty headcount).
  - 2014: C. Rangarajan Committee (Modified Mixed Reference Period, nutritional norms, Rs 32 rural / Rs 47 urban, 29.5% poverty headcount).

### SVG 12: Demographic Transition Model 5-Stage Stepper (Display 04 & 21)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E04-DEMOGRAPHIC-TRANSITION.svg`
- **Core Concept**: Line chart showing Birth Rate, Death Rate, and Total Population over 5 stages:
  - Stage 1: High Stationary (High Birth, High Death).
  - Stage 2: Early Expanding (High Birth, Rapidly Falling Death - Population Explosion).
  - Stage 3: Late Expanding (Falling Birth, Low Death).
  - Stage 4: Low Stationary (Low Birth, Low Death - India's current position, TFR 2.0).
  - Stage 5: Declining (Birth below Death). Highlights India's Demographic Dividend window (2020-2055).

### SVG 13: Four New Labour Codes Consolidated Architecture (Display 04 & 15)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E15-LABOUR-CODES.svg`
- **Core Concept**: 4-column matrix amalgamating 29 legacy Central labor laws:
  - Code on Wages, 2019: Floor wage, universal coverage, timely wage payment.
  - Industrial Relations Code, 2020: Retrenchment threshold raised from 100 to 300 workers, 14-day notice for strikes.
  - Code on Social Security, 2020: Extends social security to gig workers and platform workers.
  - Occupational Safety, Health and Working Conditions Code, 2020: Standardized working hours, annual health checkups, female night shifts with safeguards.

### SVG 14: Industrial Policy Timeline & MSME Classification Grid (Display 13)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E13-INDUSTRIAL-POLICY-MSME.svg`
- **Core Concept**: Top: Historical timeline from IPR 1948 -> IPR 1956 (Schedule A, B, C) -> New Industrial Policy 1991 (LPG). Bottom: Composite MSME criteria table under Udyam (2020):
  - Micro: Investment <= Rs 1 Cr AND Turnover <= Rs 5 Cr.
  - Small: Investment <= Rs 10 Cr AND Turnover <= Rs 50 Cr.
  - Medium: Investment <= Rs 50 Cr AND Turnover <= Rs 250 Cr.

### SVG 15: Balance of Payments Double-Entry Architecture (Display 16)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E16-BOP-ARCHITECTURE.svg`
- **Core Concept**: Complete two-tier accounting matrix:
  - Current Account: Trade Balance (Merchandise Exports - Imports) + Invisibles (Services + Remittances/Transfers + Investment Income).
  - Capital Account: Foreign Investment (FDI + FPI) + External Commercial Borrowings (ECBs) + Banking Capital (NRI Deposits) + External Assistance.
  - Balance: Current Account Deficit (CAD) financed by Capital Account Surplus; residual reflects Change in Foreign Exchange Reserves.

### SVG 16: Madhya Pradesh Economic Geography & Infrastructure Grid (Display 17-23)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E17-MP-ECONOMIC-GRID.svg`
- **Core Concept**: Spatial map and structural breakdown:
  - Agro-climatic zones and Wheat/Soybean belts.
  - Industrial clusters: Pithampur (Auto & Pharma), Mandideep (Optics & Engineering), Malanpur (Defense & Electronics).
  - Irrigation and River Linking: Narmada Valley canal grid and Ken-Betwa River Interlinking Project.
  - Tribal economy blocks (89 PESA blocks) and minor forest produce marketing.

---

## 5. REPOSITORY ACTION PLAN & HANDOFF TO AUDITOR 2

1. **Directive to Auditor 2**:
   - Inspect the imported StudyIQ modules in `economy/studyiq upsc economics crux/`.
   - Audit the 23 Displays in `economy/book/src/` against the 4-phase pedagogical model (Trigger, Mechanism, Outcome, Exam Trap).
   - Ensure every Display carries clear worked numerical examples for mathematical concepts (GDP, Deficits, Money Multiplier, Tax ITC, BoP balance).
2. **Directive to Kilo (Visual Asset Specialist)**:
   - Render the 16 explanatory SVG specifications detailed in Section 4 into `economy/assets/generated/infographics/explanatory/`.
   - Ensure strict compliance: valid XML, viewBox="0 0 1200 675", role="img", aria-labelledby, semantic CSS, and zero em/en-dashes.
3. **Directive to Cline (Content Assembly)**:
   - Embed the new explanatory SVGs and step-by-step worked equations into the corresponding HTML chapter files in `economy/book/src/`.
   - Run `python -m unittest discover -s economy/work/tests` and `python tools/nodash.py` to maintain 100% green verification.
