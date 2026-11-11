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
H20_SVG = re.findall(r'<svg[\s\S]*?</svg>', prompt_text)[2]

H20_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H20: Modern India - The Gandhian Era and Mass Movements (1915-1942)</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H20</p>
<h1>The Gandhian Era and Mass Movements (1915-1942)</h1>
<p>Following Mohandas Karamchand Gandhi's return from South Africa in 1915, the Indian freedom struggle transformed from an elite constitutional discourse into an unprecedented pan-Indian mass movement operating on the foundational principles of Satyagraha, Ahimsa, and moral non-cooperation.</p>
</header>

<section class="station" id="h20-s1">
<p class="station-id">Station H20-S1 · Gandhi's Arrival and Early Local Satyagrahas</p>
<h2>1. Gandhi's Arrival and Early Local Satyagrahas</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>M.K. Gandhi returned to India on 9 January 1915 (commemorated as Pravasi Bharatiya Divas) after twenty-one years in South Africa, where he had refined the techniques of Satyagraha (Truth-force) and Passive Resistance. On the advice of his political mentor Gopal Krishna Gokhale, he spent two years touring the Indian countryside.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Gandhi launched three localized experimental struggles between 1917 and 1918:
(1) <b>Champaran Satyagraha (Bihar, 1917)</b>: Persuaded by local peasant Raj Kumar Shukla, Gandhi investigated the exploitative <i>Tinkathia</i> system, where European planters forced ryots to cultivate indigo on 3/20th of their holdings. Facing government orders to leave, Gandhi offered peaceful civil disobedience. The government yielded, appointed an inquiry committee with Gandhi as a member, abolished Tinkathia, and refunded 25 percent of illegally extorted money. This was Gandhi's <i>First Civil Disobedience</i> in India.
(2) <b>Ahmedabad Mill Strike (Gujarat, March 1918)</b>: Industrial dispute between mill owners and workers over the withdrawal of the Plague Bonus. Mill owners offered 20 percent; workers demanded 50 percent. Guided by Anasuya Sarabhai, Gandhi advised a 35 percent increase and undertook his <i>First Hunger Strike</i>. On the fourth day, mill owners conceded to 35 percent arbitration.
(3) <b>Kheda Satyagraha (Gujarat, June 1918)</b>: Peasantry suffered complete crop failure due to drought; revenue code mandated total remission if yield was below 25 percent, but authorities insisted on full collection. Gandhi, supported by Vallabhbhai Patel and Indulal Yagnik, organized his <i>First Non-Cooperation</i>. The administration eventually issued confidential orders directing recovery only from peasants capable of paying.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>These three local successes demonstrated the practical efficacy of non-violent Satyagraha, establishing Gandhi's grassroots credibility among peasants, workers, and regional leadership across India.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Remember the chronological sequence: Champaran (1917, First Civil Disobedience) -> Ahmedabad Mill Strike (March 1918, First Hunger Strike) -> Kheda Satyagraha (June 1918, First Non-Cooperation).</p>
</div>
</section>

<section class="station" id="h20-s2">
<p class="station-id">Station H20-S2 · Rowlatt Satyagraha, Jallianwala Bagh, and Hunter Committee</p>
<h2>2. Rowlatt Satyagraha, Jallianwala Bagh, and Hunter Committee</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The Imperial Legislative Council passed the Anarchical and Revolutionary Crimes Act of 1919 (popularly known as the <b>Rowlatt Act</b>, after Sir Sidney Rowlatt), authorizing detention without trial for up to two years, in camera proceedings, and suppression of habeas corpus ('No Dalil, No Vakil, No Appeal').</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Gandhi organized the <b>Rowlatt Satyagraha Sabha</b>, calling for a nationwide general strike (Hartal) on 6 April 1919. In Punjab, tension escalated when popular leaders Dr. Saifuddin Kitchlew and Dr. Satyapal were arrested at Amritsar. On <b>13 April 1919 (Baisakhi Day)</b>, a peaceful gathering of thousands assembled at <b>Jallianwala Bagh</b> in Amritsar to protest the arrests. Brigadier-General Reginald Dyer sealed the narrow exit gate with troops and ordered continuous fire without warning into the unarmed crowd for ten minutes, expending 1,650 rounds of ammunition. Official British figures claimed 379 dead; Indian National Congress inquiry under Madan Mohan Malaviya estimated over 1,000 martyrs. In revulsion, Rabindranath Tagore renounced his British Knighthood, and Gandhi surrendered his Kaiser-i-Hind gold medal. The colonial government appointed the <b>Hunter Committee</b> (Disorders Inquiry Committee), which whitewashed Dyer's actions as a mere 'error of judgment'.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The butchery of Jallianwala Bagh destroyed any residual Indian faith in British imperial morality, converting moderate nationalists into uncompromising freedom fighters.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Distinguish between Brigadier-General Reginald Dyer (who ordered the firing at Jallianwala Bagh) and Sir Michael O'Dwyer (the Lieutenant Governor of Punjab who approved it, later assassinated by Sardar Udham Singh in London in 1940).</p>
</div>
</section>

<div class="svg-wrap">
{H20_SVG}
</div>

<section class="station" id="h20-s3">
<p class="station-id">Station H20-S3 · Non-Cooperation Movement and Khilafat Agitation (1920-1922)</p>
<h2>3. Non-Cooperation Movement and Khilafat Agitation (1920-1922)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The post-World War I dismemberment of the Ottoman Empire under the Treaty of Sevres (1920) and humiliation of the Caliph (Khalifa), coinciding with widespread outrage over Jallianwala Bagh and economic distress.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The <b>Khilafat Committee</b> (founded by the Ali Brothers - Shaukat Ali and Mohammad Ali, alongside Maulana Abul Kalam Azad) allied with Mahatma Gandhi. At the <b>Special Calcutta Session (September 1920)</b> and confirmed at the historic <b>Nagpur Session (December 1920)</b> under C. Vijayaraghavachariar, Congress adopted the Non-Cooperation program. The Congress constitution was reorganized: a 15-member Congress Working Committee (CWC) was created, Provincial Congress Committees were organized on linguistic lines, and membership fee was reduced to 4 annas to ensure mass representation.
<b>Program Pillars:</b>
(1) Surrender of official titles and honorary honors.
(2) Boycott of government schools, colleges, and law courts; establishment of national institutions (Kashi Vidyapeeth, Gujarat Vidyapith, Jamia Millia Islamia).
(3) Boycott of foreign cloth and goods; promotion of Khadi and Charkha.
(4) Boycott of legislative councils (under the Government of India Act 1919).
(5) Tilak Swaraj Fund established, raising over one crore rupees within months.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The movement achieved unprecedented Hindu-Muslim unity and widespread national mobilization across urban and rural classes, paralyzing foreign cloth imports by more than half.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Remember that the Nagpur Session of December 1920 formally altered the Congress creed from 'self-government within the British Empire through constitutional means' to 'attainment of Swaraj through peaceful and legitimate means'.</p>
</div>
</section>

<section class="station" id="h20-s4">
<p class="station-id">Station H20-S4 · Chauri Chaura Incident and the Swarajist Interlude</p>
<h2>4. Chauri Chaura Incident and the Swarajist Interlude</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>On 4 February 1922, at <b>Chauri Chaura</b> in Gorakhpur district, United Provinces, police opened fire on a peaceful procession. Enraged villagers surrounded the police station and set it ablaze, killing 22 policemen.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Convinced that the country had not yet internalized the discipline of absolute non-violence, Gandhi unilaterally suspended the Non-Cooperation Movement on 12 February 1922 through the <b>Bardoli Resolution</b> of the CWC. Gandhi was arrested on 10 March 1922 and sentenced to 6 years imprisonment by Judge C.N. Broomfield. In the resulting political vacuum, internal disagreement erupted within Congress at the 1922 Gaya Session:
(1) <b>Pro-Changers (Swaraj Party)</b>: Led by <b>Chitta Ranjan (C.R.) Das</b> and <b>Motilal Nehru</b>, who argued for ending council boycott to enter the legislative councils, 'wreck the reforms from within', and expose colonial autocracy.
(2) <b>No-Changers</b>: Led by <b>C. Rajagopalachari</b>, <b>Vallabhbhai Patel</b>, <b>Dr. Rajendra Prasad</b>, and <b>M.A. Ansari</b>, who advocated concentrating on Gandhi's constructive program (Khadi, anti-untouchability, national education, Hindu-Muslim harmony).
In 1923, the Swaraj Party won 42 of 101 elected seats in the Central Legislative Assembly, forming effective majorities with Jinnah's Independents, defeating official budget bills and electing <b>Vithalbhai Patel</b> as Speaker of the Central Legislative Assembly in 1925.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Swarajists kept political anti-colonial enthusiasm alive during an era of mass lull, while No-Changers built the rural organizational infrastructure that powered the next wave of struggle.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Vithalbhai Patel was elected the first Indian President (Speaker) of the Central Legislative Assembly in August 1925, representing the crowning institutional achievement of the Swarajists.</p>
</div>
</section>

<section class="station" id="h20-s5">
<p class="station-id">Station H20-S5 · Civil Disobedience Movement, Dandi March, and RTCs</p>
<h2>5. Civil Disobedience Movement, Dandi March, and RTCs</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The appointment of the all-white <b>Simon Commission (1927)</b> sparking nationwide boycott ('Simon Go Back'); the rejection of the <b>Nehru Report (1928)</b>; and the historic <b>1929 Lahore Congress Session</b> presided by Jawaharlal Nehru, adopting the resolution for <b>Purna Swaraj</b> (Complete Independence) and unfurling the tricolor on the banks of the Ravi on 31 December 1929.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>After Viceroy Lord Irwin ignored Gandhi's Eleven Demands, Gandhi initiated the <b>Salt Satyagraha</b>. On 12 March 1930, Gandhi with 78 chosen ashram members marched 240 miles from Sabarmati Ashram to Dandi. On <b>6 April 1930</b>, Gandhi broke the colonial salt monopoly by picking up a lump of natural salt, formally launching the <b>Civil Disobedience Movement</b>.
<b>Regional Manifestations:</b>
- Tamil Nadu: C. Rajagopalachari marched from Tiruchirappalli to Vedaranyam.
- Malabar: K. Kelappan marched from Calicut to Payyanur.
- North-West Frontier Province: <b>Khan Abdul Ghaffar Khan</b> ('Frontier Gandhi') organized the <i>Khudai Khidmatgars</i> (Red Shirts). The Garhwal Rifles under Chandra Singh Garhwali refused to fire on unarmed Pathan protestors at Peshawar.
- Dharasana Salt Works (Gujarat): Sarojini Naidu, Imam Saheb, and Manilal Gandhi led non-violent raiders facing brutal police lathi charges, documented globally by Webb Miller.
The British convened the First Round Table Conference (1930, boycotted by Congress). The impasse was broken by the <b>Gandhi-Irwin Pact (5 March 1931)</b>: Irwin agreed to release political prisoners not guilty of violence; Gandhi agreed to suspend Civil Disobedience and participate in the <b>Second Round Table Conference (London, 1931)</b>. The London talks broke down over communal representation. Gandhi returned and resumed Civil Disobedience (1932-1934), while Lord Willingdon unleashed severe martial repression.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Demonstrated the immense political power of non-violent resistance, compelled British authorities to negotiate with Congress on equal footing, and paved the way for the Government of India Act 1935.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Gandhi attended ONLY the Second Round Table Conference (1931) as the sole representative of the Indian National Congress. Congress did not attend the First (1930) or Third (1932) conferences.</p>
</div>
</section>

<section class="station" id="h20-s6">
<p class="station-id">Station H20-S6 · Quit India Movement (1942) and 'Do or Die' Mandate</p>
<h2>6. Quit India Movement (1942) and 'Do or Die' Mandate</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The failure of the Cripps Mission (March 1942) offering vague post-war dominion status, combined with the imminent threat of Japanese invasion of eastern India and soaring wartime inflation.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>On <b>8 August 1942</b>, at the Gowalia Tank Maidan (August Kranti Maidan) in Bombay, the All India Congress Committee passed the historic <b>Quit India Resolution</b>. Mahatma Gandhi delivered his stirring mantra: <b>'Do or Die'</b> (<i>Karo ya Maro</i>): <i>'We shall either free India or die in the attempt; we shall not live to see the perpetuation of our slavery'</i>. In the early hours of 9 August 1942, the British colonial state launched <b>Operation Zero Hour</b>, arresting Gandhi, Nehru, Patel, Azad, and every frontline Congress leader, declaring Congress an unlawful association.
<b>Spontaneous Grassroots Leadership:</b>
With top leadership jailed, young socialist and revolutionary leaders took command: <b>Aruna Asaf Ali</b> unfurled the tricolor at Gowalia Tank; <b>Jayaprakash Narayan</b> escaped Hazaribagh Central Jail to organize guerrilla underground networks (Azad Dasta); <b>Dr. Ram Manohar Lohia</b> and <b>Usha Mehta</b> operated the secret underground Congress Radio; <b>Sucheta Kripalani</b> mobilized women.
<b>Parallel Governments (Prati Sarkar):</b>
(1) Ballia (UP): Under <b>Chittu Pandey</b> (August 1942).
(2) Tamluk (Midnapore, Bengal): <b>Jatiya Sarkar</b> (Dec 1942 - Sep 1944), organized cyclone relief and volunteer force <i>Vidyut Vahini</i>; 73-year-old Matangini Hazra was shot dead while holding the tricolor.
(3) Satara (Maharashtra): <b>Prati Sarkar</b> under Nana Patil and Y.B. Chavan, running people's courts (<i>Nyayadan Mandals</i>) until 1946.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The Quit India Movement shattered the administrative hold of the British Raj, proving that British rule could no longer be sustained in India against an aroused population determined to attain total independence.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Neither the Muslim League, Hindu Mahasabha, nor the Communist Party of India (following Hitler's invasion of the Soviet Union) supported the Quit India Movement. The movement was entirely driven by Congress ranks and spontaneous mass fury.</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Gandhian Era and Mass Movements</h3>

<p><b>3-Marker: Bardoli Resolution (1922)</b></p>
<p>Adopted by the Congress Working Committee at Bardoli on 12 February 1922 under Mahatma Gandhi. It formally revoked and suspended the Non-Cooperation Movement following the violent Chauri Chaura incident (4 February 1922), directing Congress workers to focus on constructive social work.</p>

<p><b>5-Marker: Trace the evolution of the Civil Disobedience Movement from the Salt March to the Gandhi-Irwin Pact.</b></p>
<ul>
<li><b>Initiation:</b> Gandhi launched the historic Dandi March on 12 March 1930 from Sabarmati, breaking the Salt Law at Dandi on 6 April 1930, symbolizing non-violent defiance against state monopoly on an essential commodity.</li>
<li><b>All-India Expansion:</b> Movement spread across regions: Vedaranyam March in Tamil Nadu under Rajagopalachari; Payyanur March in Kerala under Kelappan; Peshwar Satyagraha under Khan Abdul Ghaffar Khan (Khudai Khidmatgars); Dharasana Salt Satyagraha under Sarojini Naidu.</li>
<li><b>Boycott and Tax Defiance:</b> Boycott of foreign cloth and liquor; non-payment of Chaukidari tax in Bihar and Eastern UP; defiance of forest laws in Central Provinces and Maharashtra.</li>
<li><b>Imperial Reconciliation:</b> Viceroy Irwin recognized the futility of repression alone; signed the <b>Gandhi-Irwin Pact (5 March 1931)</b>, releasing non-violent prisoners and inviting Congress to the Second Round Table Conference.</li>
</ul>

<p><b>11-Marker: Analyze the strategy of Struggle-Truce-Struggle (S-T-S) in the Gandhian mass movements, evaluating Non-Cooperation, Civil Disobedience, and Quit India.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> Nationalist mass struggles under Mahatma Gandhi were governed by the dialectical strategy of <b>Struggle-Truce-Struggle (S-T-S)</b>, which recognized that human capacity for heroic mass sacrifice is inherently episodic and cannot be sustained at fever pitch indefinitely.</li>
<li><b>Theoretical Mechanics of S-T-S:</b>
  - <i>Struggle Phase:</i> High-intensity mass mobilization challenging state legitimacy through boycott, picketing, and civil defiance.
  - <i>Truce Phase:</i> Deliberate political pause utilized not for surrender, but for recuperation, constructive social work (Khadi, literacy, anti-untouchability), consolidating organizational reach, and preparing for the next escalation.
  - <i>Ascending Spiral:</i> Each subsequent struggle phase commenced at a significantly higher political altitude than the preceding one (Self-rule within Empire -> Purna Swaraj -> Immediate British departure).</li>
<li><b>Evaluation Across the Three Pillars:</b>
  - <i>Non-Cooperation (1920-1922):</i> United Khilafat and nationalist streams; shattered fear of colonial power; paused at Chauri Chaura to uphold moral discipline of non-violence.
  - <i>Civil Disobedience (1930-1934):</i> Advanced to direct illegality (breaking salt and forest laws); broad social base with massive female and youth participation; truce via Gandhi-Irwin Pact forced the Crown to treat Congress as an equal diplomatic negotiating entity.
  - <i>Quit India (1942):</i> The culminating struggle phase marked by the uncompromising 'Do or Die' call; shifted from passive non-cooperation to active paralysis of colonial state machinery through parallel governments; broke the back of British imperial control.</li>
<li><b>Significance and Conclusion:</b> The S-T-S strategy prevented the exhaustion and demoralization of nationalist cadres, expanded the movement across diverse social classes, and successfully eroded the coercive authority of the British Raj until complete independence was achieved.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/20-gandhian-era-mass-movements.html", "w", encoding="utf-8") as f:
    f.write(H20_HTML)

print("H20 written successfully!")

