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

H19_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520" role="img" aria-labelledby="svg-inc-title svg-inc-desc">
  <title id="svg-inc-title">Evolution of Early Indian Nationalism (1885-1907)</title>
  <desc id="svg-inc-desc">Comparative architecture of Moderate and Extremist ideological paradigms, Swadeshi methods, and the 1907 Surat Split.</desc>
  <style>
    .cat-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 15px; fill: #FFFFFF; }
    .box-hdr { font-family: Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #0F172A; }
    .box-body { font-family: Arial, sans-serif; font-size: 11px; fill: #334155; }
    .main-hdr { font-family: Arial, sans-serif; font-weight: bold; font-size: 19px; fill: #854D0E; text-anchor: middle; }
  </style>

  <rect width="1000" height="520" fill="#F8FAFC" rx="10" />
  <text x="500" y="34" class="main-hdr">EARLY NATIONALISM: MODERATE VS EXTREMIST PARADIGMS (1885-1907)</text>

  <!-- Moderate Paradigm -->
  <g transform="translate(30, 55)">
    <rect width="450" height="280" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" />
    <rect width="450" height="38" rx="8" fill="#2563EB" />
    <text x="225" y="24" class="cat-title" text-anchor="middle">MODERATE PARADIGM (1885-1905)</text>

    <rect x="15" y="50" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="25" y="68" class="box-hdr">Leadership &amp; Social Base</text>
    <text x="25" y="86" class="box-body">Dadabhai Naoroji, Gopal Krishna Gokhale, Pherozeshah Mehta, W.C. Bonnerjee</text>
    <text x="25" y="102" class="box-body">Urban educated elites: lawyers, journalists, professors, landlords</text>

    <rect x="15" y="125" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="25" y="143" class="box-hdr">Methodology: The 3Ps Strategy</text>
    <text x="25" y="161" class="box-body">Prayers, Petitions, Protests within strictly constitutional bounds</text>
    <text x="25" y="177" class="box-body">Faith in British sense of justice, fair play, and gradual reforms</text>

    <rect x="15" y="200" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="25" y="218" class="box-hdr">Enduring Achievement: Economic Critique</text>
    <text x="25" y="236" class="box-body">Drain of Wealth theory (Naoroji, R.C. Dutt, Dinshaw Wacha)</text>
    <text x="25" y="252" class="box-body">Demanded simultaneous ICS exams, council expansion (Indian Councils Act 1892)</text>
  </g>

  <!-- Extremist Paradigm -->
  <g transform="translate(520, 55)">
    <rect width="450" height="280" rx="8" fill="#FEF2F2" stroke="#EF4444" stroke-width="2" />
    <rect width="450" height="38" rx="8" fill="#DC2626" />
    <text x="225" y="24" class="cat-title" text-anchor="middle">EXTREMIST / MILITANT PARADIGM (1905-1907)</text>

    <rect x="15" y="50" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="25" y="68" class="box-hdr">Leadership &amp; Social Base</text>
    <text x="25" y="86" class="box-body">Lal-Bal-Pal (Lala Lajpat Rai, Bal Gangadhar Tilak, Bipin Chandra Pal), Aurobindo</text>
    <text x="25" y="102" class="box-body">Lower middle classes, students, regional peasantry, urban youth</text>

    <rect x="15" y="125" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="25" y="143" class="box-hdr">Methodology: Direct Passive Resistance</text>
    <text x="25" y="161" class="box-body">Swadeshi, Total Boycott of foreign goods, National Education, Passive Resistance</text>
    <text x="25" y="177" class="box-body">Tilak: 'Swaraj is my birthright and I shall have it'</text>

    <rect x="15" y="200" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="25" y="218" class="box-hdr">Enduring Achievement: Mass Mobilization</text>
    <text x="25" y="236" class="box-body">Use of cultural festivals (Ganesh &amp; Shivaji Utsavs) for political awakening</text>
    <text x="25" y="252" class="box-body">Transformed Congress from petitioning club to militant mass movement</text>
  </g>

  <!-- Watershed Timeline Banner -->
  <g transform="translate(30, 355)">
    <rect width="940" height="140" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
    <rect width="940" height="30" rx="8" fill="#475569" />
    <text x="470" y="20" class="cat-title" text-anchor="middle">THE CRITICAL WATERSHED: 1905-1907</text>

    <text x="25" y="55" class="box-hdr">October 1905: Partition of Bengal</text>
    <text x="25" y="70" class="box-body">- Lord Curzon partitioned Bengal along communal lines; sparked nationwide Swadeshi &amp; Boycott movement.</text>

    <text x="25" y="95" class="box-hdr">December 1906: Calcutta Session</text>
    <text x="25" y="110" class="box-body">- Dadabhai Naoroji presided; adopted historic four resolutions: Swaraj, Swadeshi, Boycott, National Education.</text>

    <text x="500" y="55" class="box-hdr">December 1907: Surat Split</text>
    <text x="500" y="70" class="box-body">- Open clash between Moderates and Extremists; Rash Behari Ghosh presided; Congress fractured for nine years.</text>

    <text x="500" y="95" class="box-hdr">1909: Morley-Minto Reforms (Indian Councils Act)</text>
    <text x="500" y="110" class="box-body">- British introduced Separate Electorates for Muslims, codifying institutional communalism in Indian politics.</text>
  </g>
</svg>"""

H19_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H19: Modern India - Early Nationalism and the Indian National Congress (1885-1907)</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H19</p>
<h1>Early Nationalism and the Indian National Congress (1885-1907)</h1>
<p>Between the inaugural session of the Indian National Congress at Bombay in December 1885 and the climactic Surat Split of December 1907, Indian political consciousness progressed from deferential constitutional petitioning into militant anti-colonial mass agitation.</p>
</header>

<section class="station" id="h19-s1">
<p class="station-id">Station H19-S1 · Pre-Congress Political Associations and Safety Valve Controversy</p>
<h2>1. Pre-Congress Political Associations and Safety Valve Controversy</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The reactionary policies of Viceroy Lord Lytton (1876-1880), notably the Vernacular Press Act (1878), the Arms Act (1878), lowering of the ICS examination age to 19, and the white backlash against the Ilbert Bill (1883) under Lord Ripon, convinced Indian leaders of the urgent need for a unified national political forum.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Pre-Congress bodies such as the Landholders' Society (1838), British Indian Association (1851), Poona Sarvajanik Sabha (1870, M.G. Ranade), Indian Association of Calcutta (1876, Surendranath Banerjea and Anand Mohan Bose), and Madras Mahajana Sabha (1884) created regional political consciousness. Surendranath Banerjea organized the Indian National Conference in Calcutta in 1883 and 1885. Concurrently, retired British civil servant <b>Allan Octavian Hume</b> organized the <b>Indian National Congress</b>, whose inaugural session convened at <b>Gokuldas Tejpal Sanskrit College, Bombay</b> from 28 to 31 December 1885, presided over by <b>Womesh Chandra Bonnerjee</b> and attended by 72 delegates. <b>Historiographical Debate on Origin:</b>
(1) <i>Safety Valve Theory</i>: Advanced by Lala Lajpat Rai (<i>Young India</i>, 1916) and later adopted by Marxist historian R.P. Dutt (<i>India Today</i>), arguing Hume was instructed by Viceroy Lord Dufferin to create an innocent release valve for mounting revolutionary peasant unrest.
(2) <i>Lightning Conductor Theory</i>: Advanced by Gopal Krishna Gokhale (1913) and corroborated by modern historian Bipan Chandra, showing early Indian nationalists utilized Hume's British official status as a lightning rod to prevent early colonial suppression of their nascent national political organization.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Creation of the first pan-Indian, secular political platform dedicated to democratic representation, national integration, and constitutional dialogue.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Surendranath Banerjea did not attend the first 1885 Bombay session because he was simultaneously presiding over the second session of his Indian National Conference in Calcutta; the two bodies merged in 1886.</p>
</div>
</section>

<section class="station" id="h19-s2">
<p class="station-id">Station H19-S2 · The Moderate Phase (1885-1905): Constitutionalism and 3Ps</p>
<h2>2. The Moderate Phase (1885-1905): Constitutionalism and 3Ps</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Early nationalist leaders recognized that India was a 'nation-in-the-making', lacking military strength and mass political education, requiring patient political tutelage.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Led by <b>Dadabhai Naoroji</b> ('Grand Old Man of India'), <b>Gopal Krishna Gokhale</b>, <b>Pherozeshah Mehta</b>, <b>Dinshaw Wacha</b>, and <b>Badruddin Tyabji</b>, the Moderates functioned strictly within constitutional legal parameters. Their operating method is described as the <b>3Ps: Prayer, Petition, and Protest</b>. They passed annual resolutions, dispatched memorandums, published articles, and sent lobbying delegations to the British Parliament. Key demands included:
(1) Expansion of Legislative Councils with elected Indian representation and control over public finance.
(2) Simultaneous civil service examinations in England and India, and raising the age limit.
(3) Separation of the judiciary from the executive.
(4) Reduction of crushing land revenue assessments and military expenditures.
(5) Repeal of the Arms Act and defense of civil liberties.
Their pressure resulted in the passage of the <b>Indian Councils Act 1892</b>, which introduced indirect elections and allowed members to discuss the budget and ask questions under stringent limitations.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The Moderates successfully politicized the urban middle class, nurtured democratic traditions, and subjected colonial exploitation to devastating intellectual scrutiny.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Do not dismiss the Moderates as mere British loyalists; their foundational work forged national unity, trained Indian society in parliamentary procedures, and generated the economic critique that destroyed the moral legitimacy of British rule.</p>
</div>
</section>

<div class="svg-wrap">
{H19_SVG}
</div>

<section class="station" id="h19-s3">
<p class="station-id">Station H19-S3 · Economic Critique of Colonialism: Drain of Wealth</p>
<h2>3. Economic Critique of Colonialism: Drain of Wealth</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Colonial assertions that British rule had brought peace, modern administration, and economic prosperity to India, contradicted by recurring catastrophic famines throughout the late nineteenth century.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Nationalist economists dismantled colonial claims by formulating the <b>Drain of Wealth</b> theory:
(1) <b>Dadabhai Naoroji</b> authored <i>Poverty and Un-British Rule in India</i> (1901), calculating that 30 to 40 million pounds were siphoned out of India annually without any economic or material return. The drain operated through:
- Home Charges (dividends to EIC shareholders, interest on Indian public debt, railway guaranteed interest).
- Pensions and furloughs paid to retired British military and civil officials in sterling.
- Remittances of private British profits, civil savings, and banking commissions.
(2) <b>Romesh Chunder (R.C.) Dutt</b> published the landmark two-volume <i>Economic History of India</i> (1901-1903), demonstrating how British tariff manipulation and land over-assessment ruined rural prosperity and deindustrialized Indian handloom weaving.
(3) <b>G.V. Joshi</b>, <b>Dinshaw Wacha</b>, and <b>Mahadev Govind Ranade</b> documented how India was forcibly reduced to an exporter of cheap agricultural raw materials (cotton, jute, indigo) and an importer of British manufactured factory goods.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The economic critique shattered the myth of the 'White Man's Burden' and paternalistic British benevolence, providing an unshakeable anti-colonial foundation for subsequent mass struggles.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Dadabhai Naoroji was the first Indian elected to the British House of Commons (Finsbury constituency in 1892 on a Liberal ticket), where he directly presented India's economic plight to the British Parliament.</p>
</div>
</section>

<section class="station" id="h19-s4">
<p class="station-id">Station H19-S4 · Rise of Militant Nationalism: Lal-Bal-Pal and Aurobindo</p>
<h2>4. Rise of Militant Nationalism: Lal-Bal-Pal and Aurobindo</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Frustration with the meager results of Moderate mendicancy, compounded by devastating famines (1896-1897, 1899-1900), the bubonic plague in Pune, and international inspirations such as Japan's defeat of imperial Russia in 1905 and Ethiopia's defeat of Italy at Adwa in 1896.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>A new militant nationalist leadership arose, famously termed the <b>Lal-Bal-Pal triumvirate</b> (Lala Lajpat Rai in Punjab, Bal Gangadhar Tilak in Maharashtra, Bipin Chandra Pal in Bengal) alongside <b>Aurobindo Ghosh</b>.
- <b>Bal Gangadhar Tilak</b> (hailed as 'Lokmanya' and dubbed the 'Father of Indian Unrest' by Valentine Chirol) launched the newspapers <i>Kesari</i> (Marathi) and <i>Mahratta</i> (English). He revitalized public festivals: <b>Ganapati Festival</b> (1893) and <b>Shivaji Festival</b> (1895) to mobilize common masses beyond elite salons. He raised the electrifying slogan: <i>'Swaraj is my birthright and I shall have it'</i>.
- <b>Aurobindo Ghosh</b> authored the series <i>New Lamps for Old</i> in the <i>Indu Prakash</i> (1893-1894), fiercely criticizing Moderate politics as 'blind lead by the blind'. In the <i>Bande Mataram</i>, he articulated the doctrine of <b>Passive Resistance</b>, calling for total non-cooperation with colonial administrative and judicial machinery.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The national movement was infused with bold spiritual fervor, radical self-reliance (<i>Atmashakti</i>), and readiness for direct personal sacrifice.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The title 'Father of Indian Unrest' was coined derogatorily by British journalist Valentine Chirol in his book <i>Indian Unrest</i>; Tilak filed a libel suit against Chirol in London.</p>
</div>
</section>

<section class="station" id="h19-s5">
<p class="station-id">Station H19-S5 · Partition of Bengal (1905) and the Swadeshi Movement</p>
<h2>5. Partition of Bengal (1905) and the Swadeshi Movement</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Viceroy Lord Curzon issued the formal proclamation on 20 July 1905 partitioning Bengal into Western Bengal and Eastern Bengal & Assam, effective 16 October 1905, ostensibly for administrative efficiency but covertly designed to shatter the nerve center of Indian nationalism along Hindu-Muslim lines.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>On 7 August 1905, at Calcutta Town Hall, the <b>Boycott and Swadeshi Resolution</b> was officially declared. On 16 October 1905 (the day of partition), observed as a day of national mourning, thousands bathed in the Ganga singing Rabindranath Tagore's <i>Amar Sonar Bangla</i> and tied <b>Rakhi</b> threads on each other's wrists as a symbol of unbreakable fraternity. The movement developed innovative techniques:
(1) <i>Boycott</i>: Public bonfires of Manchester cotton cloths, foreign sugar, and salt; social boycott of buyers and washermen handling foreign goods.
(2) <i>Swadeshi Industry</i>: Acharya P.C. Ray established the Bengal Chemical Swadeshi Stores; Indian handloom spinning revived; V.O. Chidambaram Pillai launched the Swadeshi Steam Navigation Company at Tuticorin.
(3) <i>National Education</i>: Rejection of British government schools; establishment of the National Council of Education (15 August 1906) and the Bengal National College with Aurobindo Ghosh as its first Principal.
(4) <i>Samitis (Corps of Volunteers)</i>: Swadesh Bandhab Samiti founded by Ashwini Kumar Dutt in Barisal mobilized thousands across villages.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The Swadeshi Movement marked the true genesis of modern mass politics in India, involving students, women, and urban workers for the first time, compelling the British to annul the partition of Bengal in 1911 under King George V.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The partition of Bengal was announced on 20 July 1905, the Swadeshi resolution passed on 7 August 1905, and the partition formally took effect on 16 October 1905. Keep this precise chronological sequence in mind.</p>
</div>
</section>

<section class="station" id="h19-s6">
<p class="station-id">Station H19-S6 · Surat Split (1907) and Colonial Repression</p>
<h2>6. Surat Split (1907) and Colonial Repression</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Sharp factional disagreement between Moderates and Extremists regarding the geographical scope and methods of the Swadeshi and Boycott movement.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Extremists demanded extending Boycott beyond Bengal to the entire country, including government schools, law courts, and legislative councils. Moderates insisted on confining Boycott strictly to Bengal and only to foreign goods. At the <b>1906 Calcutta Session</b>, open rupture was averted when the venerable Dadabhai Naoroji presided and passed resolutions on <b>Swaraj, Swadeshi, Boycott, and National Education</b>. However, tension exploded at the <b>Surat Session (December 1907)</b> on the banks of the Tapti River. Moderates shifted the venue from Nagpur (an Extremist stronghold) to Surat, excluding Tilak from the presidency and proposing <b>Dr. Rash Behari Ghosh</b>. Amidst pandemonium and physical violence, the session broke up. The Moderates dominated the executive, expelling the Extremists. The British colonial government launched savage repression: Tilak was sentenced to 6 years rigorous imprisonment at Mandalay Jail (Burma) in 1908; Lala Lajpat Rai and Ajit Singh were deported; Aurobindo Ghosh retreated to spiritual solitude at Pondicherry; and Bipin Chandra Pal temporarily retired from active politics.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The nationalist movement was paralyzed for nearly a decade until the Lucknow Pact of 1916. The British exploited the split by enacting the <b>Morley-Minto Reforms (1909)</b>, introducing Separate Electorates for Muslims to entrench communal divisions.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Dr. Rash Behari Ghosh presided over the 1907 Surat Session (and the adjourned 1908 Madras Session). Do NOT confuse him with the revolutionary leader Rash Behari Bose (who organized the 1912 Delhi conspiracy and later founded the Indian Independence League in Japan).</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Early Nationalism and INC (1885-1907)</h3>

<p><b>3-Marker: Drain of Wealth Theory</b></p>
<p>Formulated primarily by Dadabhai Naoroji in his book <i>Poverty and Un-British Rule in India</i> (1901). It demonstrated that a substantial portion of India's annual wealth and revenue was unilaterally siphoned off to Great Britain through Home Charges, official pensions, and commercial remittances without any economic return, systematically impoverishing India.</p>

<p><b>5-Marker: Examine the causes and consequences of the Surat Split of 1907.</b></p>
<ul>
<li><b>Underlying Ideological Conflict:</b> Moderates believed in gradual constitutional progress within the British Empire (Self-Government on the Dominion model); Extremists demanded immediate Swaraj through extra-constitutional mass direct action.</li>
<li><b>Dispute over Tactics:</b> Extremists wanted to extend Swadeshi and Boycott across all of British India and encompass all colonial institutions; Moderates insisted on restricting Boycott to foreign goods in Bengal.</li>
<li><b>Immediate Trigger:</b> Venue shift to Surat and election of Dr. Rash Behari Ghosh as President over Tilak or Lala Lajpat Rai, leading to chaos and formal expulsion of Extremists.</li>
<li><b>Consequences:</b> Paralyzed the Indian National Congress for nearly a decade; allowed the British government to unleash ruthless repression against Extremists (Tilak sent to Mandalay) and pass the communal Morley-Minto Reforms of 1909.</li>
</ul>

<p><b>11-Marker: Critically evaluate the contribution of the Moderate and Extremist phases to the Indian National Freedom Movement.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> The period from 1885 to 1907 witnessed the formative dual evolution of Indian nationalism, moving from the elite constitutional foundation laid by the Moderates to the fiery mass awakening ignited by the Extremists.</li>
<li><b>Evaluation of the Moderate Contribution (1885-1905):</b>
  - <i>Ideological Foundations:</i> Created an all-India political identity, asserting that India was a nation-in-the-making with shared economic and civic interests.
  - <i>Economic Exposure:</i> Pioneered the Drain of Wealth thesis (Naoroji, R.C. Dutt, Ranade), shattering the moral legitimacy of British rule and explaining widespread famines.
  - <i>Democratic Training:</i> Popularized representative institutions, council debate, and constitutional defense of civil liberties.
  - <i>Limitations:</i> Narrow social base (confined to English-educated professionals); lack of faith in the strength of rural masses; deferential 3Ps approach.</li>
<li><b>Evaluation of the Extremist Contribution (1905-1907):</b>
  - <i>Mass Awakening and Self-Respect:</i> Redefined political goals from administrative concessions to unqualified 'Swaraj'; Tilak instilled courage through public festivals and fearless journalism.
  - <i>Innovative Agitational Techniques:</i> Pioneered Boycott, Swadeshi industries, National Education, and Passive Resistance during the Anti-Partition campaign, laying the tactical blueprint later adopted by Mahatma Gandhi.
  - <i>Broadened Social Base:</i> Brought students, women, lower-middle classes, and urban workers into active street politics.
  - <i>Limitations:</i> Reliance on traditional Hindu religious symbols (Ganapati festivals, Kali worship, Shivaji Utsav) inadvertently alienated large sections of the Muslim community, facilitating colonial divide-and-rule maneuvers.</li>
<li><b>Synthesis & Conclusion:</b> The Moderates built the institutional spine and economic indictment of colonialism, while the Extremists infused the freedom movement with passion, popular sacrifice, and mass energy. Together, they formed the complementary prologue to the Gandhian mass era.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/19-early-nationalism-inc.html", "w", encoding="utf-8") as f:
    f.write(H19_HTML)

print("H19 written successfully!")

