# QUARANTINED SCRIPT - DO NOT EXECUTE
# This script has been retired and permanently blocked from execution
# or writing to any canonical book files.
raise RuntimeError("QUARANTINED: Execution blocked. This script is retired.")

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

with open("prompts/agent-directives/AUDITOR-1-MODERN-HISTORY-EXECUTION-PROMPT.md", "r", encoding="utf-8") as f:
    prompt_text = f.read()

import re
H17_SVG = re.findall(r'<svg[\s\S]*?</svg>', prompt_text)[1]

H17_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H17: Modern India - The Great Revolt of 1857</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H17</p>
<h1>The Great Revolt of 1857</h1>
<p>The uprising of 1857 was the most formidable armed challenge to British colonial hegemony in the nineteenth century, uniting sepoy regiments, dispossessed feudal nobility, and rural peasantries in an explosive confrontation that dismantled Company rule and inaugurated direct British Crown governance.</p>
</header>

<section class="station" id="h17-s1">
<p class="station-id">Station H17-S1 · Multi-Dimensional Causation of 1857</p>
<h2>1. Multi-Dimensional Causation of 1857</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The immediate spark was the introduction of the Enfield P-53 rifled musket, requiring sepoys to bite grease-coated paper cartridges rumored to contain beef fat (sacrilegious to Hindus) and pig lard (taboo to Muslims), inflaming religious sensitivities.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Underlying economic, political, and socio-religious grievances had built up over a century:
(1) <b>Political</b>: Lord Dalhousie's Doctrine of Lapse dispossessed ruling families of Satara, Jhansi, and Nagpur; denial of Nana Saheb's pension; degrading treatment of Mughal titular Emperor Bahadur Shah Zafar; and the annexation of Awadh (1856) which deeply hurt the high-caste Awadhi sepoy base.
(2) <b>Economic</b>: Severe land revenue settlements (Ryotwari, Mahalwari, Permanent Settlement), commercialization of agriculture, ruination of indigenous weavers by Manchester mill imports, and confiscation of 20,000 tax-free Inam estates by the Inam Commission (1852).
(3) <b>Military</b>: Severe racial discrimination, denial of foreign service allowances (Bhatta), low pay, and the General Service Enlistment Act (1856) passed by Lord Canning, requiring high-caste recruits to serve overseas at the cost of caste loss.
(4) <b>Religious</b>: Lex Loci Act (1850) protecting inheritance rights of Christian converts, aggressive missionary preaching in cantonments, and state abolition of Sati (1829) and passage of the Hindu Widows' Remarriage Act (1856), viewed as colonial assaults on traditional social fabric.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>A broad cross-class consensus formed between aggrieved soldiers, dispossessed aristocrats, ruined artisans, and indebted cultivators, waiting only for an overt signal of rebellion.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Do not reduce the Great Revolt purely to the greased cartridge episode. The cartridge was merely the chemical spark that ignited a vast combustible mountain of accumulated economic and political grievances.</p>
</div>
</section>

<section class="station" id="h17-s2">
<p class="station-id">Station H17-S2 · Outbreak and Geographic Spread: Meerut to Delhi</p>
<h2>2. Outbreak and Geographic Spread: Meerut to Delhi</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>On 29 March 1857 at Barrackpore, Sepoy Mangal Pandey of the 34th Bengal Native Infantry fired at Lieutenant Baugh and Sergeant-Major Hewson, calling his comrades to mutiny. He was executed on 8 April 1857.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>On 24 April 1857, 85 sepoys of the 3rd Native Cavalry at Meerut refused to handle the new cartridges. On 9 May, they were publicly stripped of their uniforms, court-martialed, and sentenced to 10 years imprisonment. On 10 May 1857, their comrades rose in open rebellion, killed British officers, broke open the jail to liberate their comrades, and marched through the night to Delhi. Reaching Delhi on the morning of 11 May, they captured the Red Fort and proclaimed the reluctant octogenarian Mughal Emperor Bahadur Shah Zafar as <i>Shahenshah-e-Hindustan</i> (Emperor of India), transforming a military mutiny into a nationwide political insurrection.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The declaration of the Mughal Emperor as head of state provided supreme symbolic legitimacy, inspiring spontaneous civilian and sepoy rebellions across Awadh, Rohilkhand, Bihar, and Central India.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Mangal Pandey acted at Barrackpore in Bengal, but the coordinated national uprising began at Meerut on 10 May 1857, which marks the true outbreak date.</p>
</div>
</section>

<div class="svg-wrap">
{H17_SVG}
</div>

<section class="station" id="h17-s3">
<p class="station-id">Station H17-S3 · Epicenters of Revolt: Leadership Matrix</p>
<h2>3. Epicenters of Revolt: Leadership Matrix</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The fall of Delhi triggered simultaneous rebellions across northern administrative divisions, with local leaders stepping forward to establish revolutionary governments.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Key resistance epicenters and their leaders included:
(1) <b>Delhi</b>: Bahadur Shah Zafar; de facto military leadership under General Bakht Khan (artillery subedar from Bareilly); recaptured by John Nicholson (mortally wounded) in September 1857.
(2) <b>Kanpur</b>: Nana Saheb (adopted son of Peshwa Baji Rao II), aided by his brilliant military general Tatya Tope and political adviser Azimullah Khan; captured after fierce resistance; Nana Saheb escaped to Nepal.
(3) <b>Lucknow</b>: Begum Hazrat Mahal crowned her minor son Birjis Qadr, mobilizing taluqdars and sepoys; resistance led by Maulvi Ahmadullah Shah of Faizabad (Lighthouse of Rebellion); recaptured by Sir Colin Campbell in March 1858.
(4) <b>Jhansi</b>: Rani Lakshmibai led the defense of Jhansi against Sir Hugh Rose, subsequently capturing Gwalior Fort alongside Tatya Tope; died in battle at Kotah-ki-Serai on 18 June 1858.
(5) <b>Bihar (Jagdishpur)</b>: 80-year-old Rajput zamindar Kunwar Singh and his brother Amar Singh conducted brilliant guerrilla campaigns against William Taylor and Eyre, fighting across eastern UP and Bihar.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Each center fought heroically but suffered from lack of unified central command, inter-regional coordination, and advanced weaponry, allowing British forces under Campbell, Outram, and Rose to crush them piecemeal.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Remember that Maulvi Ahmadullah Shah of Faizabad was one of the most capable leaders, defeating British forces at Chinhat; British authorities placed a bounty of 50,000 rupees on his head.</p>
</div>
</section>

<section class="station" id="h17-s4">
<p class="station-id">Station H17-S4 · 1857 Revolt in Madhya Pradesh: Bundelkhand-Mahakoshal Fire</p>
<h2>4. 1857 Revolt in Madhya Pradesh: Bundelkhand-Mahakoshal Fire</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The news of the Meerut and Delhi uprisings swept across the military cantonments and princely territories of central India, setting ablaze Neemuch, Sagar, Jabalpur, Mhow, and Gwalior.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The struggle in Madhya Pradesh was distinguished by immense popular and tribal participation:
(1) <b>Neemuch</b>: Uprising erupted on 3 June 1857 under Mohammad Ali Beg.
(2) <b>Mhow and Indore</b>: Saadat Khan and Bakshi Waris Mohammad led rebel troops, storming the British Residency at Indore while Maharaja Tukoji Rao Holkar maintained an ambiguous posture.
(3) <b>Garha-Mandla (Gondwana)</b>: Gond King Shankar Shah and his brave son Raghunath Shah composed patriotic verses inciting rebellion; both were tied to mouths of British cannons and blown apart on 18 September 1857 by Deputy Commissioner Clarke.
(4) <b>Ramgarh</b>: Rani Avantibai Lodhi raised an army of 4,000 soldiers against British forces under Waddington; fought fiercely at Kheri and attained martyrdom on 20 March 1858.
(5) <b>Nimar and Malwa Tribals</b>: Bhil revolutionary Bhima Nayak (Hero of Nimar) waged ferocious guerrilla warfare against British supply trains; Tantia Bhil organized tribal resistance in Khandwa.
(6) <b>Gwalior and Jhansi Axis</b>: Rani Lakshmibai and Tatya Tope captured Gwalior in June 1858, forcing Scindia to flee to Agra. Rani Lakshmibai fell heroically at Kotah-ki-Serai on 18 June 1858, hailed by Hugh Rose as 'the bravest and best military leader of the rebels'. Tatya Tope continued brilliant guerrilla resistance across Bundelkhand and Malwa before being betrayed by Man Singh of Narwar and hanged at Shivpuri on 18 April 1859.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Madhya Pradesh served as a primary theater of prolonged warfare, where peasant communities, tribal clans, and dispossessed royalty fought shoulder to shoulder.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Distinguish between Rani Avantibai of Ramgarh (Mandla region) and Rani Lakshmibai of Jhansi. Note that Tatya Tope was executed at Shivpuri (Madhya Pradesh), not Kanpur.</p>
</div>
</section>

<section class="station" id="h17-s5">
<p class="station-id">Station H17-S5 · Nature, Causes of Failure, and Historiographical Debates</p>
<h2>5. Nature, Causes of Failure, and Historiographical Debates</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Within eighteen months of fierce combat, British forces systematically reclaimed all insurgent territories, executing tens of thousands of rebels in brutal retributive campaigns.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p><b>Causes of Failure:</b>
(1) <i>Limited Geographic and Social Base</i>: The revolt remained largely confined to northern and central India; southern India, Bengal, and Punjab remained calm or actively aided the British.
(2) <i>Feudal Betrayals</i>: Many big zamindars, taluqdars, and princely states (Scindia of Gwalior, Nizam of Hyderabad, Holkar of Indore, rulers of Patiala, Jind, and Nepal) actively supported the British, acting as 'breakwaters in the storm' (Canning).
(3) <i>Technological and Communications Inferiority</i>: The British controlled the electric telegraph network and modern Enfield rifles, enabling rapid redeployment of reinforcements.
(4) <i>Absence of Unified Vision</i>: Rebels lacked a coherent forward-looking national program; their vision looked backward to restored feudal privileges.
<b>Historiographical Debates:</b>
- British Imperial historians (John Kaye, John Lawrence): Mere 'Sepoy Mutiny' driven by fanaticism and caste superstition.
- V.D. Savarkar (1909): 'First War of Indian Independence'.
- Dr. R.C. Majumdar: 'Neither first, nor national, nor a war of independence'.
- Dr. S.N. Sen (*Eighteen Fifty-Seven*): 'What began as a fight for religion ended as a war for independence'.
- Modern Nationalists and Subaltern historians (Bipan Chandra, Ranajit Guha): A popular anti-colonial uprising fusing military mutiny with rural peasant rebellion.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Though militarily defeated, the 1857 uprising proved that Company rule was politically untenable, compelling the British Parliament to dissolve the English East India Company.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Avoid one-sided characterizations. In MPPSC answers, balance R.C. Majumdar's critique of fractured leadership with S.N. Sen's assessment of genuine anti-foreign patriotic sentiment.</p>
</div>
</section>

<section class="station" id="h17-s6">
<p class="station-id">Station H17-S6 · Imperial Transformation: Government of India Act 1858</p>
<h2>6. Imperial Transformation: Government of India Act 1858</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The total breakdown of Company authority compelled British Prime Minister Lord Palmerston and Lord Derby to replace corporate mercantile rule with direct parliamentary sovereignty.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The <b>Government of India Act 1858</b> ('An Act for the Better Government of India') liquidated the East India Company. It abolished the Court of Directors and Board of Control (ending Pitt's Dual Government of 1784). Executive power was vested in the <b>Secretary of State for India</b>, a member of the British Cabinet assisted by a 15-member Council of India. The Governor-General was given the additional title of <b>Viceroy</b> (Crown representative), with Lord Canning becoming the first Viceroy. On 1 November 1858, Lord Canning held a grand Durbar at Allahabad, reading out <b>Queen Victoria's Proclamation</b>:
(1) Disavowed further territorial annexations.
(2) Promised non-interference in Indian religious practices and social customs.
(3) Guaranteed equal protection under the law and admission to civil offices based on qualification.
(4) Recognized adoption rights of princely rulers.
(5) Military reorganization under the <b>Peel Commission (1859)</b>: Drastic increase in European soldier ratio (1:2 in Bengal, 1:3 in Madras and Bombay), placement of artillery and communication strictly in British hands, and strict communal-caste segregation into 'Martial' and 'Non-Martial' classes (Policy of Divide and Rule).</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Establishment of direct British Raj autocracy, characterized by racial estrangement, frozen conservative alliances with princely states, and institutionalized divide-and-rule military policies.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Queen's Proclamation was read at Allahabad on 1 November 1858, not at Calcutta or Delhi. Note that the Governor-General title remained; Viceroy was added for relations with Princely States.</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: The Great Revolt of 1857</h3>

<p><b>3-Marker: Shankar Shah and Raghunath Shah</b></p>
<p>Gond royal father and son of Garha-Mandla who organized the 1857 rebellion in the Mahakoshal region of Madhya Pradesh. Their patriotic revolutionary poems inspired local sepoys. Arrested by Deputy Commissioner Clarke, they were executed by being tied to cannon mouths on 18 September 1857 at Jabalpur.</p>

<p><b>5-Marker: Discuss the role of Madhya Pradesh in the Great Revolt of 1857.</b></p>
<ul>
<li><b>Outbreak Centers:</b> Revolts erupted at Neemuch (3 June 1857), Gwalior (14 June), and Mhow under Saadat Khan (1 July 1857), who attacked the Indore Residency.</li>
<li><b>Royal and Feudal Leadership:</b> Rani Lakshmibai of Jhansi and Tatya Tope captured Gwalior Fort; Rani Avantibai of Ramgarh led forces in Mandla; Shankar Shah and Raghunath Shah mobilized Garha-Mandla.</li>
<li><b>Tribal Participation:</b> Bhil leader Bhima Nayak led armed resistance across Nimar, disrupting British lines between Indore and Bombay; Tantia Bhil harassed colonial forces.</li>
<li><b>Guerrilla Climax:</b> Tatya Tope conducted an 18-month guerrilla campaign across the Narmada valley and Bundelkhand before his betrayal and execution at Shivpuri on 18 April 1859.</li>
</ul>

<p><b>11-Marker: Analyze the multi-causal nature of the Revolt of 1857, examine reasons for its failure, and evaluate its impact on British imperial governance in India.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> The Revolt of 1857 was not an isolated military mutiny, but the culmination of a century of economic dispossession, political subordination, and socio-religious anxiety under English East India Company rule.</li>
<li><b>Multi-Causal Architecture:</b>
  - <i>Political & Imperial:</i> Doctrine of Lapse (Jhansi, Satara, Nagpur), humiliation of the Mughal titular emperor, and the unjust annexation of Awadh (1856).
  - <i>Economic Ruin:</i> Destructive land revenue settlements, destruction of handicrafts, and confiscation of Inam estates.
  - <i>Military & Religious:</i> Greased cartridges, General Service Enlistment Act (1856), racial degradation of sepoys, and fear of conversion via Lex Loci Act (1850).</li>
<li><b>Reasons for Failure:</b>
  - Localized geographic spread (limited to North and Central India; South and Punjab neutral).
  - Class estrangement: Western-educated middle class and big princely rulers (Scindia, Holkar, Nizam) sided with the British.
  - Organizational asymmetry: Absence of unified command, inferior weaponry, and lack of telegraphic communications compared to British forces under Campbell, Rose, and Outram.</li>
<li><b>Administrative Transformation:</b>
  - Liquidation of the East India Company via the Government of India Act 1858; transfer of sovereignty to the British Crown.
  - Creation of the Secretary of State for India and Viceroyalty under Lord Canning.
  - Peel Commission recommendations: military reorganization along communal lines, divide-and-rule doctrine, and preservation of princely states as conservative loyalist bulwarks.</li>
<li><b>Conclusion:</b> While the rebellion failed militarily, it profoundly reshaped colonial administrative structures and served as an enduring emotional wellspring for the subsequent Indian national freedom movement.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/17-great-revolt-1857.html", "w", encoding="utf-8") as f:
    f.write(H17_HTML)

print("H17 written successfully!")

