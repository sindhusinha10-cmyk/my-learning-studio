import os
import xml.etree.ElementTree as ET

STYLE_BLOCK = """
<style>
body { font-family: "DejaVu Sans", Arial, Helvetica, sans-serif; color: #1F2937; line-height: 1.6; margin: 0; padding: 0; background: #FFFFFF; }
.container { max-width: 739px; margin: 0 auto; padding: 24px 16px; }
header { border-bottom: 3px solid #854D0E; padding-bottom: 16px; margin-bottom: 24px; }
h1 { font-size: 1.6rem; color: #854D0E; margin: 0 0 6px; }
.kicker { font-family: Arial, Helvetica, sans-serif; font-size: 0.8rem; letter-spacing: 0.12em; text-transform: uppercase; color: #6B7280; margin: 0 0 10px; }
h2 { font-size: 1.25rem; color: #854D0E; margin: 24px 0 10px; border-left: 5px solid #854D0E; padding-left: 12px; }
h3 { font-size: 1.05rem; color: #374151; margin: 18px 0 8px; }
p { margin: 0 0 12px; text-align: justify; }
.station { background: #FEFCE8; border: 1px solid #FEF08A; border-radius: 10px; padding: 18px 20px; margin-bottom: 24px; page-break-inside: avoid; }
.station-id { font-family: Arial, Helvetica, sans-serif; font-size: 0.8rem; font-weight: 700; color: #854D0E; text-transform: uppercase; letter-spacing: 0.08em; margin: 0 0 8px; }
.phase { margin: 10px 0; padding: 8px 12px; border-radius: 6px; }
.phase-trigger { background: #FEE2E2; border-left: 4px solid #EF4444; }
.phase-mech { background: #FEF3C7; border-left: 4px solid #F59E0B; }
.phase-outcome { background: #DCFCE7; border-left: 4px solid #10B981; }
.phase-trap { background: #EFF6FF; border-left: 4px solid #3B82F6; }
.phase-label { font-family: Arial, Helvetica, sans-serif; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px; }
.trigger-label { color: #B91C1C; }
.mech-label { color: #B45309; }
.outcome-label { color: #047857; }
.trap-label { color: #1D4ED8; }
.svg-wrap { margin: 18px 0; border: 1px solid #E2E8F0; border-radius: 10px; background: #FFFFFF; padding: 8px; page-break-inside: avoid; }
svg { display: block; width: 100%; height: auto; }
table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 0.88rem; page-break-inside: avoid; }
th, td { border: 1px solid #CBD5E1; padding: 8px 10px; text-align: left; vertical-align: top; }
th { background: #854D0E; color: #FFFFFF; font-family: Arial, Helvetica, sans-serif; font-size: 0.82rem; }
.mains { background: #FFFBEB; border: 1px solid #FDE68A; border-radius: 10px; padding: 18px 20px; margin: 22px 0; page-break-inside: avoid; }
.mains h3 { color: #92400E; margin-top: 0; }
@media print {
  body { background: #FFFFFF; color: #000000; }
  .station { border: 1px solid #666666; background: #FFFFFF; }
  th { background: #000000; color: #FFFFFF; }
}
</style>
"""

H24_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520" role="img" aria-labelledby="svg-part-title svg-part-desc">
  <title id="svg-part-title">Partition, Independence and National Integration (1946-1956)</title>
  <desc id="svg-part-desc">Architectural schema detailing constitutional negotiations, boundary partition, Patel's princely integration, and Madhya Pradesh state reorganization.</desc>
  <style>
    .cat-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 15px; fill: #FFFFFF; }
    .box-hdr { font-family: Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #0F172A; }
    .box-body { font-family: Arial, sans-serif; font-size: 11px; fill: #334155; }
    .main-hdr { font-family: Arial, sans-serif; font-weight: bold; font-size: 19px; fill: #854D0E; text-anchor: middle; }
  </style>

  <rect width="1000" height="520" fill="#F8FAFC" rx="10" />
  <text x="500" y="34" class="main-hdr">CONSTITUTIONAL TRANSFER, PARTITION &amp; PRINCELY INTEGRATION (1946-1956)</text>

  <!-- Constitutional Path Column -->
  <g transform="translate(30, 55)">
    <rect width="295" height="280" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#2563EB" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">TRANSFER &amp; PARTITION</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="68" class="box-hdr">Cabinet Mission Plan (1946)</text>
    <text x="20" y="86" class="box-body">Pethick-Lawrence, Cripps, Alexander</text>
    <text x="20" y="102" class="box-body">Three-tier federation; Constituent Assembly</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="142" class="box-hdr">Mountbatten Plan (3 June 1947)</text>
    <text x="20" y="160" class="box-body">Partition of Bengal and Punjab; referendum</text>
    <text x="20" y="176" class="box-body">Advanced independence date to 15 August 1947</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="216" class="box-hdr">Radcliffe Boundary Line</text>
    <text x="20" y="234" class="box-body">Sir Cyril Radcliffe; announced 17 August 1947</text>
    <text x="20" y="250" class="box-body">Traumatic displacement of 15 million citizens</text>
  </g>

  <!-- National Integration Column -->
  <g transform="translate(352, 55)">
    <rect width="295" height="280" rx="8" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#D97706" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">PATEL'S INTEGRATION (565)</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="68" class="box-hdr">States Department</text>
    <text x="20" y="86" class="box-body">Sardar Patel &amp; V.P. Menon</text>
    <text x="20" y="102" class="box-body">Instrument of Accession: Defense, Foreign, Comm</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="142" class="box-hdr">Junagadh &amp; Hyderabad</text>
    <text x="20" y="160" class="box-body">Junagadh: Plebiscite (Feb 1948) 99% for India</text>
    <text x="20" y="176" class="box-body">Hyderabad: Operation Polo (Police Action, Sep 1948)</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="216" class="box-hdr">Jammu &amp; Kashmir</text>
    <text x="20" y="234" class="box-body">Maharaja Hari Singh signed Accession (26 Oct 1947)</text>
    <text x="20" y="250" class="box-body">Following Pakistani tribal invasion; Indian airlift</text>
  </g>

  <!-- Madhya Pradesh Reorganization Column -->
  <g transform="translate(675, 55)">
    <rect width="295" height="280" rx="8" fill="#DCFCE7" stroke="#10B981" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#059669" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">MADHYA PRADESH ROOTS</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="68" class="box-hdr">Pre-1956 Units</text>
    <text x="20" y="86" class="box-body">CP &amp; Berar (Nagpur); Madhya Bharat (Gwalior/Indore)</text>
    <text x="20" y="102" class="box-body">Vindhya Pradesh (Rewa); Bhopal State (merged 1949)</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="142" class="box-hdr">Fazal Ali Commission (1953)</text>
    <text x="20" y="160" class="box-body">States Reorganisation Commission (Fazal Ali, Panikkar)</text>
    <text x="20" y="176" class="box-body">Recommended merger of Hindi-speaking units</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="216" class="box-hdr">Formation of MP (1 Nov 1956)</text>
    <text x="20" y="234" class="box-body">Capital Bhopal; Pt. Ravishankar Shukla first CM</text>
    <text x="20" y="250" class="box-body">Dr. Pattabhi Sitaramayya first Governor</text>
  </g>

  <!-- Bottom Timeline Banner -->
  <g transform="translate(30, 355)">
    <rect width="940" height="140" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
    <rect width="940" height="30" rx="8" fill="#475569" />
    <text x="470" y="20" class="cat-title" text-anchor="middle">CHRONOLOGY OF STATUTORY &amp; INTEGRATION MILESTONES</text>

    <text x="25" y="55" class="box-hdr">18 July 1947: Indian Independence Act 1947</text>
    <text x="25" y="70" class="box-body">- Royal Assent granted; established two independent Dominions of India and Pakistan effective 15 August 1947.</text>

    <text x="25" y="95" class="box-hdr">1 June 1949: Merger of Bhopal State</text>
    <text x="25" y="110" class="box-body">- Nawab Hamidullah Khan finally signed merger agreement after intense Praja Mandal and public agitations.</text>

    <text x="500" y="55" class="box-hdr">26 January 1950: Republic of India</text>
    <text x="500" y="70" class="box-body">- Constitution came into effect; sovereign democratic republic established with Dr. Rajendra Prasad as President.</text>

    <text x="500" y="95" class="box-hdr">1 November 1956: States Reorganisation Act</text>
    <text x="500" y="110" class="box-body">- Creation of modern Madhya Pradesh combining CP &amp; Berar (Mahakoshal), Madhya Bharat, Vindhya Pradesh, and Bhopal.</text>
  </g>
</svg>"""

H24_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H24: Modern India - Partition, Independence and Integration of Princely States</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H24</p>
<h1>Partition, Independence and Integration of Princely States</h1>
<p>The dawn of Indian independence in August 1947 was accompanied by the immense tragedy of partition violence and the monumental challenge of integrating over 565 disparate princely states into a unified, democratic sovereign republic under Sardar Vallabhbhai Patel.</p>
</header>

<section class="station" id="h24-s1">
<p class="station-id">Station H24-S1 · Post-War Constitutional Missions (1945-1946)</p>
<h2>1. Post-War Constitutional Missions (1945-1946)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The total exhaustion of post-war Britain, economic devastation, and the realization that colonial armed forces in India were no longer loyal compelled British Prime Minister Clement Attlee to negotiate a formal transfer of power.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Wavell Plan and Simla Conference (June 1945)</b>: Viceroy Lord Wavell proposed an all-Indian Executive Council (except Viceroy and Commander-in-Chief). Talks broke down when M.A. Jinnah demanded that the Muslim League possess an absolute monopoly to nominate all Muslim members, which the Congress (led by Maulana Abul Kalam Azad) firmly rejected.
(2) <b>Cabinet Mission (March-June 1946)</b>: Comprising Lord Pethick-Lawrence (Secretary of State), Sir Stafford Cripps, and A.V. Alexander. It rejected the demand for a sovereign Pakistan and proposed a <b>Three-Tier Federation</b>: Union controlling Defense, Foreign Affairs, and Communications; three Groups of Provinces (Group A: Hindu-majority; Group B: Muslim-majority North-West; Group C: Bengal and Assam); and a <b>Constituent Assembly</b> elected by provincial assemblies.
(3) <b>Interim Government (2 September 1946)</b>: Jawaharlal Nehru was sworn in as Vice-President of the Executive Council. The Muslim League initially boycotted, then joined in October 1946 with Liaquat Ali Khan as Finance Member, intentionally sabotaging internal governance from within.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The failure to find common ground on grouping clauses made a united Indian federation impossible, leaving partition as the tragic imperial fallback.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Cabinet Mission Plan explicitly REJECTED the creation of Pakistan; it proposed an undivided three-tier union with group autonomy.</p>
</div>
</section>

<section class="station" id="h24-s2">
<p class="station-id">Station H24-S2 · Communal Holocaust: Direct Action Day (1946)</p>
<h2>2. Communal Holocaust: Direct Action Day (1946)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Frustrated by Congress's interpretation of grouping clauses and Nehru's press statement asserting Constituent Assembly sovereignty, Jinnah withdrew the League's acceptance of the Cabinet Mission Plan on 29 July 1946.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The Muslim League Council passed the <b>Direct Action Resolution</b>, fixing <b>16 August 1946</b> as 'Direct Action Day' to achieve Pakistan through mass intimidation: <i>'We shall have India divided or India destroyed'</i>. In Bengal, under Muslim League Premier H.S. Suhrawardy, Calcutta was plunged into the horrific <b>'Great Calcutta Killings'</b>: four days of pogroms, looting, and arson resulting in over 5,000 deaths and 15,000 injured while the British military refrained from intervening. The communal frenzy spread rapidly to <b>Noakhali and Tippera</b> in East Bengal, where brutal massacres and forced conversions of Hindu minorities occurred. Retaliatory violence exploded in <b>Bihar</b> and <b>Garhmukteshwar (UP)</b>, followed by bloody massacres in Rawalpindi and Multan (Punjab). <b>Mahatma Gandhi</b> displayed supreme moral courage, walking barefoot through the blood-soaked villages of Noakhali and later camping at Beliaghata (Calcutta), fasting to restore communal sanity. Lord Mountbatten famously described Gandhi as the <b>'One-Man Boundary Force'</b> who maintained peace where 50,000 armed troops had failed in Punjab.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Irreversible poisoning of communal relations across northern India, convincing Congress leadership (Patel and Nehru) that accepting partition was the only horrific alternative to endless civil war.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Direct Action Day was observed on 16 August 1946, beginning in Calcutta. Gandhi's heroic peace mission took place in Noakhali (East Bengal) in late 1946 and Calcutta in August 1947.</p>
</div>
</section>

<div class="svg-wrap">
{H24_SVG}
</div>

<section class="station" id="h24-s3">
<p class="station-id">Station H24-S3 · Mountbatten Plan and the Indian Independence Act 1947</p>
<h2>3. Mountbatten Plan and the Indian Independence Act 1947</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>British Prime Minister Clement Attlee's declaration on 20 February 1947 announcing Britain's definitive intention to transfer power to responsible Indian hands not later than June 1948, appointing Rear Admiral Lord Louis Mountbatten as the 34th and final Viceroy.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Mountbatten Plan (3rd June Plan, 1947)</b>: Mountbatten concluded that partition was inevitable. The plan proposed:
- Partition of British India into two sovereign Dominions: India and Pakistan.
- Legislative assemblies of Bengal and Punjab to meet in two sections (Muslim-majority and Hindu-majority districts) to vote on partition.
- Referendums in North-West Frontier Province (NWFP) and Sylhet district of Assam.
- The transfer of power was drastically advanced from June 1948 to <b>15 August 1947</b>.
(2) <b>Indian Independence Act 1947</b>: Passed by the British Parliament on 5 July 1947 and received Royal Assent on <b>18 July 1947</b>. It terminated British suzerainty and paramountcy over princely states, created two sovereign Dominions (India and Pakistan), and authorized the Constituent Assembly of each dominion to act as its legislative body until a constitution was framed.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Formal statutory termination of 200 years of British colonial dominion over India, accompanied by the rushed truncation of ancient civilizational borders.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Indian Independence Act received Royal Assent on 18 July 1947; the transfer of power took place on 15 August 1947.</p>
</div>
</section>

<section class="station" id="h24-s4">
<p class="station-id">Station H24-S4 · Partition Trauma and the Radcliffe Boundary Commission</p>
<h2>4. Partition Trauma and the Radcliffe Boundary Commission</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The urgent need to delineate the international boundary lines partitioning Bengal and Punjab between India and Pakistan within a hasty six-week deadline.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>British jurist <b>Sir Cyril Radcliffe</b> was appointed Chairman of two Boundary Commissions (one for Punjab, one for Bengal). Radcliffe had never set foot in India prior to his appointment. The <b>Radcliffe Award</b> was completed by 12 August 1947, but Mountbatten cynically delayed its public announcement until <b>17 August 1947</b> (two days after independence celebrations) to shield the British government from culpability for the ensuing carnage.
<b>The Partition Trauma:</b>
- The arbitrary line severed ancient economic canals, transport arteries, and communities.
- Over 15 million people were forcibly uprooted in history's largest peacetime refugee migration.
- Between 500,000 and 1,000,000 people were slaughtered in cataclysmic ethnic cleansing across Punjab, Bengal, and Delhi.
- Thousands of women were abducted, raped, and subjected to honor killings on both sides of the border.
- Massive refugee camps (such as Purana Qila and Kurukshetra) strained the nascent Indian state's administrative capacity.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Independence arrived amidst catastrophic human tragedy, leaving lasting psychological scars and institutionalized hostility between India and Pakistan.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Radcliffe Award was published on 17 August 1947, two days AFTER independence on 15 August 1947.</p>
</div>
</section>

<section class="station" id="h24-s5">
<p class="station-id">Station H24-S5 · Integration of Princely States: Patel and V.P. Menon</p>
<h2>5. Integration of Princely States: Patel and V.P. Menon</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The Indian Independence Act 1947 lapsed British paramountcy, leaving <b>565 princely states</b> technically sovereign with the legal option to join India, join Pakistan, or declare independent statehood, threatening the balkanization of the subcontinent.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The <b>States Department</b> was created in July 1947 under Home Minister <b>Sardar Vallabhbhai Patel</b> ('Iron Man of India') with <b>V.P. Menon</b> as Secretary. Patel appealed to the patriotism and self-interest of princes, utilizing a strategy of carrots (Privy Purses, personal property guarantees, titular honors) and sticks (mass Praja Mandal agitations, economic cutoffs, military encirclement). Princes were persuaded to sign the <b>Standstill Agreement</b> and the <b>Instrument of Accession</b>, surrendering three subjects to the Indian Union: <b>Defense, External Affairs, and Communications</b>. By 15 August 1947, all states contiguous to Indian territory had signed, except three:
(1) <b>Junagadh</b>: Muslim Nawab Mahabat Khan acceded to Pakistan despite an 80 percent Hindu population. A provisional government (<i>Arzi Hukumat</i>) was formed by Samaldas Gandhi. When the Nawab fled to Karachi with his family and dogs, Indian troops stepped in. A democratic plebiscite in February 1948 yielded a 99.95 percent vote in favor of India.
(2) <b>Hyderabad</b>: Nizam Mir Osman Ali Khan declared independence, aided by Kasim Razvi's militant communal militia, the <b>Razakars</b>, who unleashed terror against peasants and Communists in Telangana. On 13 September 1948, Patel launched <b>Operation Polo</b> (Police Action) under Major General J.N. Chaudhuri. Hyderabad forces surrendered on 17 September 1948, and the Nizam acceded to the Indian Union.
(3) <b>Jammu & Kashmir</b>: Maharaja Hari Singh signed a Standstill Agreement, vacillating on accession. On 22 October 1947, Pakistan launched Operation Gulmarg, sending armed Pashtun tribal raiders led by Pakistani Army regulars. Facing imminent capture of Srinagar, Hari Singh signed the <b>Instrument of Accession on 26 October 1947</b>. Indian troops were immediately airlifted to Srinagar, repelling the invaders and securing the Kashmir Valley.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Sardar Patel and V.P. Menon achieved the bloodless integration of 565 princely states within eighteen months, creating a geographically consolidated, democratic Indian Union.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Operation Polo was the code name for the police action against Hyderabad in September 1948, not against Junagadh or Kashmir.</p>
</div>
</section>

<section class="station" id="h24-s6">
<p class="station-id">Station H24-S6 · Integration and Evolution of Madhya Pradesh Princely States (1947-1956)</p>
<h2>6. Integration and Evolution of Madhya Pradesh Princely States (1947-1956)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The administrative necessity of consolidating dozens of central Indian princely states into viable democratic governance units following the departure of the British.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The formation of modern Madhya Pradesh proceeded through distinct transitional stages:
(1) <b>Central Provinces & Berar (Part A State)</b>: Capital at Nagpur; headed by Premier Pt. Ravishankar Shukla and Governor Mangaldas Pakvasa; comprised Mahakoshal, Chhattisgarh, and Marathi-speaking Vidarbha districts.
(2) <b>Madhya Bharat (Part B State, formed 28 May 1948)</b>: Comprising 25 princely states of Gwalior and Indore. <b>Jiwajirao Scindia</b> was sworn in as Rajpramukh; <b>Yashwantrao Holkar II</b> as Senior Up-Rajpramukh. Capital alternated: Gwalior (winter, 6.5 months) and Indore (summer, 5.5 months). Liladhar Joshi served as first Chief Minister.
(3) <b>Vindhya Pradesh (Part B, later Part C State, formed April 1948)</b>: Formed by merging 35 princely states of Bundelkhand and Baghelkhand under <b>Martand Singh</b> of Rewa as Rajpramukh; capital at Rewa; Pt. Shambhu Nath Shukla served as Chief Minister.
(4) <b>Bhopal State (Part C State)</b>: Nawab Hamidullah Khan initially opposed merger, aiming to retain independent sovereign status. Intense agitations by the Bhopal Praja Mandal led by <b>Shankar Dayal Sharma</b>, Bhai Ratan Kumar, and Chaturnarayan Malviya compelled the Nawab to sign the Merger Agreement on 30 April 1949, effective <b>1 June 1949</b>. Shankar Dayal Sharma became Chief Minister in 1952.
(5) <b>States Reorganisation Commission (Fazal Ali Commission, 1953-1955)</b>: Comprising Justice Fazal Ali (Chairman), K.M. Panikkar, and H.N. Kunzru. On their recommendation, the <b>States Reorganisation Act of 1956</b> was enacted. Eight Marathi-speaking districts of Vidarbha were transferred to Bombay State; Sunel Tappa (Mandsaur) was transferred to Rajasthan while Sironj tehsil (Kota) was merged into Vidisha. On <b>1 November 1956</b>, modern <b>Madhya Pradesh</b> was born, with <b>Bhopal</b> as capital, <b>Pt. Ravishankar Shukla</b> as first Chief Minister, and <b>Dr. B. Pattabhi Sitaramayya</b> as first Governor.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Creation of the largest state in India at that time, successfully unifying diverse cultural regions (Malwa, Nimar, Bundelkhand, Baghelkhand, Mahakoshal) into a stable constitutional entity.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Bhopal merged into the Indian Union on 1 June 1949. Note that Bhopal was chosen as capital of the reorganized Madhya Pradesh on 1 November 1956, even though it was not initially a district headquarters (it was a tehsil of Sehore district until 1972).</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Partition, Independence & State Integration</h3>

<p><b>3-Marker: Operation Polo (1948)</b></p>
<p>The code name for the Indian armed police action launched on 13 September 1948 against the princely state of Hyderabad under the direction of Home Minister Sardar Vallabhbhai Patel. Led by Major General J.N. Chaudhuri, it crushed Kasim Razvi's Razakars and forced the Nizam to surrender on 17 September 1948, integrating Hyderabad into the Indian Union.</p>

<p><b>5-Marker: Describe the merger of Bhopal State into the Indian Union (1948-1949).</b></p>
<ul>
<li><b>Initial Obstacle:</b> Nawab Hamidullah Khan of Bhopal was Chancellor of the Chamber of Princes and a close confidant of Jinnah; he resisted joining the Indian Union, aspiring to retain independent status or align with Pakistan.</li>
<li><b>Popular Agitation:</b> The Bhopal State Praja Mandal, led by prominent youth leaders including Dr. Shankar Dayal Sharma, Bhai Ratan Kumar, and Chaturnarayan Malviya, launched a massive civil disobedience campaign demanding immediate merger with India.</li>
<li><b>State Repression & Boras Massacre:</b> State police violently suppressed protestors; on 14 January 1949 at Boras village on the Narmada, four youths (Chhotelal, Dhan Singh, Mangal Singh, and Vishal Singh) were shot dead by the Nawab's police while attempting to hoist the Tricolor.</li>
<li><b>Final Merger:</b> Realizing popular fury and diplomatic isolation, Nawab Hamidullah Khan signed the Merger Agreement on 30 April 1949; Bhopal formally became a Part C State of the Indian Union on 1 June 1949.</li>
</ul>

<p><b>11-Marker: Critically evaluate the role of Sardar Vallabhbhai Patel in the integration of Indian princely states and discuss how Madhya Pradesh was formed in 1956.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> Following the lapse of British paramountcy in August 1947, the impending balkanization of India was averted through the visionary statecraft, administrative firmness, and pragmatic diplomacy of Deputy Prime Minister and Home Minister <b>Sardar Vallabhbhai Patel</b>, ably assisted by V.P. Menon.</li>
<li><b>Patel's Integration Strategy:</b>
  - <i>Pragmatic Appeal:</i> Appealed to the historical patriotism of princes while offering generous Privy Purses and constitutional safeguards for private property.
  - <i>Instrument of Accession:</i> Limited initial accession strictly to Defense, Foreign Affairs, and Communications, ensuring rapid accession without threatening internal autonomy.
  - <i>Decisive Coercion:</i> Handled recalcitrant states with unflinching resolve: Junagadh through democratic plebiscite (1948); Hyderabad through Operation Polo (1948); and Jammu & Kashmir through immediate military airlift following the accession of 26 October 1947.</li>
<li><b>Evolution and Reorganization of Madhya Pradesh:</b>
  - <i>Post-1947 Mosaic:</i> Four disparate administrative units emerged: CP & Berar (Nagpur capital); Madhya Bharat (Gwalior-Indore capitals); Vindhya Pradesh (Rewa capital); and Bhopal (Part C State merged on 1 June 1949).
  - <i>Fazal Ali Commission (1953-1955):</i> Recommended linguistic boundary realignment; transferred eight Marathi-speaking Vidarbha districts to Bombay State.
  - <i>Boundary Exchanges:</i> Sunel Tappa of Mandsaur given to Rajasthan; Sironj tehsil of Kota merged into Vidisha district.
  - <i>Birth of Madhya Pradesh (1 November 1956):</i> Unification of Mahakoshal, Madhya Bharat, Vindhya Pradesh, and Bhopal into a single state with Bhopal as capital; Pt. Ravishankar Shukla sworn in as first Chief Minister and Dr. B. Pattabhi Sitaramayya as first Governor.</li>
<li><b>Conclusion:</b> Sardar Patel's masterly integration eradicated the feudal patchwork of 565 fragmented states, laying the indispensable structural foundation for a sovereign, democratic, and united modern Republic of India.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/24-partition-independence-integration.html", "w", encoding="utf-8") as f:
    f.write(H24_HTML)

print("H24 written successfully!")

