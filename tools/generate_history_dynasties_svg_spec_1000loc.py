import os
import re

OUTPUT_FILE = r"history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md"

def build_spec():
    lines = []
    
    # Title & Header
    lines.append("# MASTER BLUEPRINT: ANCIENT & MEDIEVAL KINGDOMS SVG SUITE (ADMINISTRATION, REVENUE, LIVING OF PEOPLE, RIVALRIES)")
    lines.append("")
    lines.append("**Target Volume**: Volume 2: History & Culture of Madhya Pradesh and India")
    lines.append("**Governing Authority**: MPPSC Examination Syllabus (Paper I, Part A) & Master's Academic Benchmark")
    lines.append("**Universal Punctuation Invariant**: Strictly 0 em-dashes (U+2014) and 0 en-dashes (U+2013). Only hyphens, colons, or parentheses.")
    lines.append("**Publication Standard**: Static Semantic HTML5 with Scalable Vector Graphics (SVG), Accessible ARIA Tags, System Fonts, Print-Safe Palette.")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Section 1: Pedagogical Framework
    lines.append("## 1. PEDAGOGICAL & TECHNICAL ARCHITECTURAL CHARTER")
    lines.append("")
    lines.append("### 1.1 The Mains & Master's Degree Examination Mandate")
    lines.append("For MPPSC Mains (Paper I, Part A), questions on ancient and medieval dynasties do not merely demand biographical dates of monarchs.")
    lines.append("The commission systematically tests candidates across five distinct institutional pillars:")
    lines.append("1. **Pillar 1: Chronological Dynamics & Lineage**: The geopolitical catalysts of dynastic rise, zenith reigns, administrative reforms, and external or internal collapse mechanisms.")
    lines.append("2. **Pillar 2: Central, Provincial & Local Administration**: The tiered machinery of governance, including imperial ministerial councils (Mantriparishad, Navratnas, Ashtapradhan), administrative hierarchies (Bhukti, Vishaya, Vithi, Grama; or Subah, Sarkar, Pargana, Mauza), and official designations.")
    lines.append("3. **Pillar 3: Fiscal, Land Revenue & Agrarian Structure**: Assessment systems (Batai, Zabti, Dahsala, Kankut, Ghalla-Bakshi), measurement standards (Bigha, Danda, Gaz-i-Ilahi), tax shares (Bhaga, Bali, Kara, Hiranya, Chauth, Sardeshmukhi), coinage and currency standards.")
    lines.append("4. **Pillar 4: Society, Living of People, Guilds & Culture**: Social stratification, varna-jati dynamics, role and autonomy of merchant and craft guilds (Shrenis, Nigamas, Sarthas), women's administrative and religious rights, standard of living of agrarian and artisan classes, state irrigation works, and architectural/literary patronage.")
    lines.append("5. **Pillar 5: Inter-Dynastic Rivalries & Structural Comparisons**: Forensic comparative analysis between rival or successor dynasties (e.g., Paramaras vs Chandelas vs Kalachuris; Mauryas vs Guptas; Mughals vs Marathas; Holkars vs Scindias), highlighting military strategy, institutional borrowings, and ideological divergence.")
    lines.append("")
    lines.append("### 1.2 Mandatory 5-SVG Suite per Kingdom")
    lines.append("Every canonical dynasty covered in the curriculum must possess a dedicated suite of five modular, high-resolution SVG diagrams:")
    lines.append("- **SVG-01: Chronological Dynasty Timeline & Lineage Stepper**")
    lines.append("- **SVG-02: Hierarchical Administrative Pyramid & Institutional Portfolios**")
    lines.append("- **SVG-03: Land Revenue, Fiscal Assessment & Agrarian Flowchart**")
    lines.append("- **SVG-04: Living of the People, Guilds & Socio-Cultural Ecosystem**")
    lines.append("- **SVG-05: Strategic Comparative Matrix & Dynastic Rivalry Diagram**")
    lines.append("")
    lines.append("### 1.3 Technical SVG Invariants")
    lines.append("All vector assets generated under this specification must strictly comply with the following production invariants:")
    lines.append("- **Accessible ARIA Metadata**: Each `<svg>` tag must include `role=\"img\"`, `aria-labelledby=\"[id]-title [id]-desc\"`, followed immediately by `<title id=\"[id]-title\">` and `<desc id=\"[id]-desc\">`.")
    lines.append("- **Responsive ViewBox**: Standard desktop and textbook dimensions: `viewBox=\"0 0 1000 650\"` or `viewBox=\"0 0 1200 800\"` with `preserveAspectRatio=\"xMidYMid meet\"`.")
    lines.append("- **Safe Typography**: Strict reliance on system-safe fonts: `font-family=\"Georgia, Cambria, serif\"` for classical titles and headings; `font-family=\"'Segoe UI', -apple-system, Arial, sans-serif\"` for administrative labels, tables, and statistics.")
    lines.append("- **High-Contrast Academic Color Palette**:")
    lines.append("  * Imperial Indigo / Deep Sapphire: `#0c2340` (Primary headers, borders, key nodes)")
    lines.append("  * Imperial Crimson / Burgundy: `#6a1a24` (Military, crown, royal portfolios)")
    lines.append("  * Antique Gold / Ochre: `#b8860b` and `#d4af37` (Revenue, treasury, gold coinage)")
    lines.append("  * Forest Emerald / Deep Sage: `#1b4332` and `#2d6a4f` (Agrarian, peasantry, village institutions)")
    lines.append("  * Slate Charcoal: `#2c3e50` (Text labels, connecting lines, structural outlines)")
    lines.append("  * Parchment Canvas: `#fcfaf5` and `#f8f6f0` (Background fills, container cards)")
    lines.append("- **Zero-Dash Enforcement**: Zero em-dashes (U+2014) and zero en-dashes (U+2013) in all labels, text elements, title strings, descriptions, and comments.")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Dynasties Data Structure
    dynasties = [
        {
            "id": "MAURYA",
            "name": "Mauryan Empire & Avanti Rashtra",
            "period": "c. 322 BCE to 185 BCE",
            "capital": "Pataliputra (Imperial) and Ujjayini (Viceroyalty of Avanti)",
            "key_rulers": "Chandragupta Maurya, Bindusara, Ashoka Maurya (served as Viceroy of Ujjayini for 11 years), Dasharatha, Brihadratha",
            "mp_connection": "Ashoka's 11-year governorship at Ujjayini; marriage to Devi of Vidisha; construction of the Great Stupa at Sanchi; Major Rock Edict at Gujarra (Datia, explicitly naming 'Devanampiya Piyadasi Ashoka'); Minor Rock Edict at Rupnath (Jabalpur/Katni); Sanchi Pillar Inscription.",
            "admin_details": {
                "central": "Emperor (Samrat / Rajan) assisted by Mantriparishad. Key high ministers (Tirthas, 18 in total): Mantrin (Prime Minister), Purohita (Chief Priest), Senapati (Commander-in-Chief), Yuvaraja (Crown Prince), Samahartra (Chief Collector General of Revenue), Sannidhatra (Chief Treasury Officer and Storekeeper General), Akshapataladhyaksha (Accountant General). Central bureaucracy organized into 27 Adhyakshas (Departmental Superintendents) described by Kautilya.",
                "provincial": "Empire divided into 5 major provinces (Chakras): Uttarapatha (Taxila), Avantiratha / Avanti Rashtra (Ujjayini), Dakshinapatha (Suvarnagiri), Prachya (Pataliputra), Kalinga (Tosali). Provinces governed by Kumara or Aryaputra (princes of royal blood).",
                "district_local": "Provinces divided into Aharas or Vishayas headed by Vishayapatis or Mahamatras. Sub-district units headed by Sthanikas (administering 800 villages) and Gopas (administering 5 to 10 villages, keeping household, caste, and land records). Village level administered by Gramika assisted by Grama Vriddhas (village council of elders).",
                "municipal": "Megasthenes describes Pataliputra municipal board consisting of 6 committees of 5 members each (30 members total): Industrial arts, Foreigners, Vital statistics (births and deaths), Trade and commerce (weights and measures), Manufactured goods, Tax collection (1/10th sales tax)."
            },
            "revenue_details": {
                "system": "Comprehensive centralized agrarian extraction as codified in Kautilya's Arthashastra. Land classified into Krushta (cultivated), Akrushta (uncultivated), and Sitabhumi (crown lands). State maintained direct agricultural farms managed by Sitadhyaksha.",
                "taxes": "Bhaga (king's customary share, typically 1/6th of produce, reduced to 1/8th at Lumbini as recorded in Rummindei Pillar), Bali (tribute or religious levy), Kara (periodical tax on property or orchards), Hiranya (tax paid in cash on cash crops or gold), Visti (forced or unpaid state labor for roads and irrigation), Shulka (customs toll of 1/5th to 1/20th on merchandise), Udakabhaga (water cess ranging from 1/5th to 1/3rd depending on whether irrigation was lift, manual, or riverine).",
                "currency": "Pana (silver coin weighing 3/4th tola, punch-marked with sun, six-arm symbol, crescent on hill), Ardha-pana (half pana), Pada (quarter pana), Ashtabhaga (one-eighth pana), Mashaka and Kakani (copper tokens). Supervised by Lakshadhyaksha (Mint Master) and Rupadarshaka (Coin Examiner)."
            },
            "society_living": {
                "social_structure": "Varna system firmly established with four primary varnas plus outcastes (Antyajas, Chandalas). Megasthenes observed 7 professional classes (philosophers, farmers, soldiers, herdsmen, artisans, magistrates, councilors). Shrenis (guilds) maintained their own customary laws (Shrenidharma) and judicial courts.",
                "living_conditions": "Agrarian population lived in nucleated villages surrounded by pasture (Vivita). Peasantry bore heavy fiscal burden but was exempt from military duty during wartime according to Megasthenes. State provided extensive famine relief (granaries built at Mahasthangarh and Sohgaura with Brahmi inscriptions recording emergency grain distribution). Artisans enjoyed high guild protections.",
                "women_status": "Stridhana recognized under civil law; women acted as royal palace guards and intelligence couriers (Samsthas and Sancharas); remarriage and divorce (Moksha) permitted under Kautilyan law under specific abandonment or cruelty conditions.",
                "patronage": "State patronized Ajivikas (Barabar caves excavated by Ashoka and Dasharatha), Buddhism (Third Buddhist Council at Pataliputra, Sanchi stupas), and Vedic rituals under early rulers."
            },
            "rivalries_comparisons": {
                "rivals": "Nandas of Magadha (overthrown by Chandragupta Maurya and Chanakya); Seleucid Empire (Seleucus I Nicator defeated in 305 BCE, ceding Arachosia, Gedrosia, Paropamisadae, Aria in exchange for 500 war elephants); Kalinga (devastating war in 261 BCE causing Ashoka's spiritual transformation to Dhamma-vijaya).",
                "comparisons": "Compared to the subsequent Gupta Empire, the Mauryan state was intensely centralized, militarized, and maintained a massive spy network (Gudhapurushas), whereas the Gupta state was decentralized, feudal (Samanta system), relied on land grants (Brahmadeya, Agrahara), and featured lighter taxation."
            }
        },
        {
            "id": "GUPTA",
            "name": "Gupta Empire & Malwa Golden Age",
            "period": "c. 319 CE to 550 CE",
            "capital": "Pataliputra (Primary) and Ujjayini (Second Imperial Capital under Chandragupta II)",
            "key_rulers": "Chandragupta I, Samudragupta (Napoleon of India, Allahabad Inscription), Chandragupta II Vikramaditya (conqueror of Western Kshatrapas), Kumaragupta I (founder of Nalanda), Skandagupta (repelled Hunas), Bhanugupta (Eran Inscription 510 CE).",
            "mp_connection": "Ujjayini served as the glittering second capital; Udayagiri Caves (Vidisha) excavated under Chandragupta II and Kumaragupta (Varaha panel and Sanakanika cave); Eran (Sagar district) contains Samudragupta's inscription and the celebrated 510 CE Bhanugupta Eran pillar inscription (earliest epigraphic record of Sati: Goparaja's wife); Bagh Caves (Dhar) Buddhist mural paintings.",
            "admin_details": {
                "central": "Emperor claimed divine status (titles: Maharajadhiraja, Parama-bhattaraka, Chakravartin, Vikramaditya). Succession hereditary but governed by fitness. Central administration less rigid than Mauryas, with offices often becoming hereditary. Key ministers: Mahapratihara (Lord Chamberlain), Mahadandanayaka (Chief Justice / General), Sandhivigrahika (Minister of Peace and War, held by Harishena), Mahabaladhikrita (Commander-in-Chief), Dandapashika (Chief of Police).",
                "provincial": "Empire divided into administrative provinces termed Bhuktis (e.g., Tira-bhukti, Pundravardhana-bhukti, Malava-bhukti). Governed by Uparikas appointed directly by the emperor.",
                "district_local": "Bhuktis subdivided into Vishayas (districts) governed by Vishayapatis. A landmark feature was the municipal Adhisthana council at the district headquarters, comprising four non-official representatives: Nagara-shreshthin (President of the Guild of Merchants), Sarthavaha (Chief of the Guild of Caravan Traders), Prathama-kulika (Chief of the Guild of Artisans), and Prathama-kayastha (Chief Scribe / Head of Administrative Bureaucracy).",
                "village": "Village (Grama) governed by Gramika, Gramadhyaksha, or Bhojaka, assisted by the village elders council known as Grama-janapada or Panchamandali."
            },
            "revenue_details": {
                "system": "Feudalized and decentralized agrarian economy. Widespread transfer of sovereign rights through land grants (Brahmadeya to Brahmanas and Agrahara to temples and monasteries). Lands classified as Kshetra (cultivated), Khila (fallow/uncultivated), Aprahata (forest/wild land), Gopata-sarah (pasture land), and Vastu (habitable land).",
                "taxes": "Bhaga (regular royal share of agricultural produce, fixed at 1/6th), Bhoga (customary periodic offering of fruits, firewood, and flowers), Kara (periodic tax levied on villagers), Bali (compulsory land tax), Udranga (tax on permanent tenants), Uparikara (extra levy or tax on temporary tenants), Hiranya (tax paid in cash), Halikakara (plough tax), Klipta and Upaklipta (sales taxes and minor imposts).",
                "currency": "Dinaras (exquisite gold coins with Greek-influenced weight standard of c. 120-144 grains, depicting archer, horseman, lion-slayer, and lyrist types), Rupyakas (silver coins introduced after Chandragupta II's conquest of the Western Kshatrapas of Malwa and Gujarat), and Mashakas/copper coins for daily transactions."
            },
            "society_living": {
                "social_structure": "Proliferation of castes (Jatis) due to the incorporation of tribal groups and foreign invaders into the Hindu social framework. Kayasthas emerged as a distinct professional scribe caste. Untouchability deepened: Chinese pilgrim Faxian (Fa-Hien) records that Chandalas lived outside city gates and were required to strike pieces of wood when entering towns so others could avoid pollution.",
                "living_conditions": "Faxian noted that the people were prosperous and happy, did not register their households or attend magistrates, crimes were rare, capital punishment was abolished (mutilation for treason), and roads were exceptionally safe.",
                "guild_power": "Shrenis reached their peak institutional autonomy. The celebrated Mandasor (Dashapura, MP) silk weavers stone inscription (473 CE) reveals that a guild of silk weavers migrated from Lata (Gujarat) to Dashapura, built a magnificent Sun Temple, repaired it, and its members engaged in diverse pursuits including archery, astrology, and soldiering.",
                "women_status": "Decline in status of women: child marriage gained prevalence, widow remarriage strictly discouraged, and earliest epigraphically verified instance of Sati occurs at Eran (510 CE). However, royal women like Prabhavatigupta (daughter of Chandragupta II and Vakataka Queen Regent) exercised immense sovereign power and issued land grants."
            },
            "rivalries_comparisons": {
                "rivals": "Western Kshatrapas of Malwa and Saurashtra (Rudrasimha III defeated and killed by Chandragupta II, ending three centuries of Shaka rule in Central India); Vakatakas of the Deccan (diplomatic marital alliance between Prabhavatigupta and Rudrasena II); Hunas (Toramana and Mihirakula, who breached northwestern frontiers until repelled by Skandagupta and later routed at Sondani near Mandasor by Yashodharman in 528 CE).",
                "comparisons": "Compared to the Mauryas, the Guptas presided over a golden age of Sanskrit classical literature (Kalidasa, Harishena, Vishakhadatta) and sciences (Aryabhata, Varahamihira), but marked the onset of feudalism (Samanta system), sub-infeudation, and local economic self-sufficiency with a decline in Roman maritime trade."
            }
        },
        {
            "id": "PARAMARA",
            "name": "Paramaras of Malwa (Dhar & Ujjain)",
            "period": "c. 9th Century CE to 1305 CE",
            "capital": "Ujjayini (Early Capital) and Dharanagari / Dhar (Zenith Capital under Raja Bhoj)",
            "key_rulers": "Upendra / Krishnaraja (Founder), Siyaka II / Harsha (achieved complete sovereignty by sacking Manyakheta in 972 CE), Vakpati Munja (poet-warrior, defeated Tailapa II six times before capture), Sindhuraja (hero of Navasahasankacharita), Raja Bhoj (1010 to 1055 CE, the Polymath Monarch), Jayasimha, Lakshmadeva, Mahlakadeva (slain by Ain-ul-Mulk Multani in 1305 CE).",
            "mp_connection": "Epicentre of Malwa culture. Dhar was converted into a premier intellectual sanctuary (Bhojshala / Saraswati Temple); Bhojpur (Bhopal) hosts the unfinished colossal Shiva Temple (Bhojeshwar, world's largest monolithic Lingam of 7.5 ft) and the vast Bhojtal reservoir (Upper Lake Bhopal, engineered with earthen cyclopean dams); Mandu served as a Paramara military outpost; Ujjain Mahakaleshwar patronized.",
            "admin_details": {
                "central": "Ruler styled as Paramabhattaraka Maharajadhiraja Parameshvara. Council of ministers headed by Mahapradhana or Mahamatya (Prime Minister). Sandhivigrahika handled foreign affairs and warfare. Mahakshapatalika directed imperial record offices and copper-plate grants. Dharmadhyaksha / Purohita administered judicial and religious endowments. Royal army comprised elephants, swift cavalry (crucial for Malwa plateau), and fortified garrisons (Durga-adhikrita).",
                "provincial": "Territory organized into Mandalas (provinces, e.g., Malava Mandala, Upendra Mandala) governed by Mandaleshvaras or Mahasamantadhipatis. Mandalas subdivided into Bhogas or Vishayas (districts).",
                "local": "Districts divided into groups of villages termed Patthakas or Ashtadashaka (groups of 18 villages) and Chaturashiti (groups of 84 villages, ancestral to the Chaurasi administrative unit). Village administered by Pattakila (origin of Patel) assisted by Panchakula (council of five village elders) and Grama-mahattaras."
            },
            "revenue_details": {
                "system": "Agrarian economy anchored on the extraordinarily fertile black cotton soil (Regur) of the Malwa plateau. State heavily invested in artificial water storage, stepwells (Baolis), and canal irrigation works as documented in Raja Bhoj's engineering treatises.",
                "taxes": "Bhaga-bhoga-kara (consolidated agricultural produce tax, usually 1/6th of harvest), Hiranya (tax paid in gold or cash), Udranga (tax on permanent tenants), Danda (judicial fines and penalties), Shulka (transit duties on caravans entering Dhar and Ujjain), Chauroddharana (police tax for protection against robbery), and Pattakiladaya (cess payable to the village headman).",
                "currency": "Gold, silver, and base metal coins bearing the seated goddess Lakshmi motif or Gadhaiya Paisa (derivative of Indo-Sasanian coinage circulating widely in Malwa)."
            },
            "society_living": {
                "social_structure": "Strict Rajput clan chivalric ethos combined with deep literary patronage. Kayasthas exercised tremendous bureaucratic authority as compositors of copper plates and land registers. Bhojshala served as a residential university attracting scholars from across Aryavarta.",
                "living_conditions": "Prosperous agrarian base supporting vibrant urban centers. Trade routes linking the Gangetic plains to Gujarat ports (Broach/Bharuch, Cambay) traversed Malwa, enriching towns like Ujjain, Dhar, Vidisha, and Maheshwar. Crafts included weapons forging, textile weaving, and stone sculpting.",
                "literature_arts": "Raja Bhoj was an unmatched polymath who authored over 84 treatises: *Samarangana-Sutradhara* (treatise on architecture, city planning, town fortification, and mechanical automata/Yantras), *Yukti-Kalpataru* (statecraft, ship-building, gemology, weapons), *Sarasvatikanthabharana* (poetics and grammar), *Champuramayana*, *Ayurvedasarvasva*.",
                "religion": "Predominantly Shaivite (Raja Bhoj built 104 temples according to Udaipur Prashasti), but displayed catholic tolerance toward Jainism (Jain scholars like Prabhachandra and Dhanapala patronized at Dhar court)."
            },
            "rivalries_comparisons": {
                "rivals": "Western Chalukyas of Kalyani (eternal blood rivalry: Vakpati Munja executed by Tailapa II; Someshvara I sacked Dhar during Bhoj's reign); Chandelas of Jejakabhukti (frequent clashes over border territories like Vidisha and Gwalior); Kalachuris of Chedi / Tripuri (Gangeyadeva and Karna allied with Bhima I of Chaulukya Gujarat to attack Dhar simultaneously at the end of Bhoj's life, leading to Bhoj's death in 1055 CE); Chaulukyas of Gujarat.",
                "comparisons": "Unlike the temple-building Chandelas who focused their architectural energy at Khajuraho or the military-heavy Kalachuris, the Paramaras under Bhoj combined monumental hydraulic engineering (Bhojtal), structural treatises (*Samarangana-Sutradhara*), and institutional university architecture (Bhojshala)."
            }
        },
        {
            "id": "CHANDELA",
            "name": "Chandelas of Jejakabhukti (Khajuraho & Mahoba)",
            "period": "c. 9th Century CE to 1309 CE",
            "capital": "Khajuraho (Religious and Cultural Capital), Mahoba (Administrative and Civil Capital), Kalinjar (Impregnable Military Fortress), Ajaigarh (Secondary Fort)",
            "key_rulers": "Nannuka (Founder c. 831 CE), Vakpati, Jayashakti (Jeja) and Vijayashakti (Vija, after whom Jejakabhukti was named), Yashovarman / Lakshavarman (built Lakshmana Temple, seized Kalinjar from Pratiharas), Dhanga (built Vishvanatha Temple, joined Rajput confederacies), Ganda, Vidyadhara (zenith monarch, killed Pratihara Rajyapala for cowardly surrender, successfully resisted Mahmud of Ghazni twice at Kalinjar in 1019 and 1022 CE, built Kandariya Mahadeva Temple), Parmardideva (last great independent ruler, defeated by Prithviraj Chauhan in 1182 CE involving legendary warriors Alha and Udal; Kalinjar taken by Qutb-ud-din Aibak in 1203 CE).",
            "mp_connection": "Bundelkhand epicentre. Khajuraho (Chhatarpur district) declared UNESCO World Heritage Site with 25 surviving Nagara-style temples featuring shikhara superstructures and mithuna carvings; Kalinjar Fort (Banda/MP border) and Ajaigarh Fort (Panna district); Mahoba lakes and civil waterworks.",
            "admin_details": {
                "central": "Sovereign styled Paramabhattaraka Maharajadhiraja Parameshvara Kalinjara-adhipati (Lord of Kalinjar). Hereditary prime ministers of towering intellect (e.g., Prabhasa under Dhanga; Shivanaga and Gadadhara). Chief departments: Sandhivigraha (Foreign Affairs), Akshapataladhyaksha (State Archives), Senapati (Commander of Infantry and Elephant forces), Mahapurahita, and Koshadhyaksha (Royal Treasury).",
                "provincial": "Territory organized into Vishayas or Mandalas (e.g., Jejakabhukti Mandala, Varni Vishaya). Strong feudal hierarchy of Ranakas, Thakkuras, and Samantas who maintained contingents for the Kalinjar imperial host.",
                "local": "Towns governed by Purapatis or Nagara-adhikshas. Villages headed by Gramanis or Mahattaras, supported by local village councils managing water tanks and temple lands."
            },
            "revenue_details": {
                "system": "Bundelkhand's granite terrain required an agrarian strategy based on creating vast artificial reservoirs (Talabs / Sagars: Kirat Sagar, Madan Sagar, Rahila Sagar, Vijay Sagar) constructed by bunding hill streams. State revenue depended on irrigated agriculture, stone quarrying, diamond mining from Panna fields, and forest resources.",
                "taxes": "Bhagabhogakara (regular produce tax), Hiranya (cash tax), Danda (judicial penalties), Shulka (tolls on commercial trade across Bundelkhand routes), Charai (pasture tax), and specialized mining royalties from Panna diamond deposits.",
                "currency": "Seated goddess Lakshmi gold coins minted by Gangeyadeva of Kalachuris were copied and refined by Chandela kings Kirtivarman, Sallakshanavarman, and Madanavarman; copper and base bullion coins for regional bazaar circulation."
            },
            "society_living": {
                "social_structure": "Orthodox Brahmanical social hierarchy synthesized with local tribal and Tantric elements. Tantric sects (Kaula-Kapalika) flourished at Khajuraho, reflected in temple sculptural programs celebrating Dharma, Artha, Kama, and Moksha. Chivalric warrior culture (Banaphar clan of Alha and Udal celebrated in the folk epic *Alha-Khand*).",
                "living_conditions": "Bundelkhand communities developed exceptional hydraulic resilience through interconnected stepwells, bawadis, and tank networks that prevented drought. Peasantry engaged in mixed pastoral-agrarian economy.",
                "architecture_art": "Nagara style reached its zenith in the Khajuraho school: panchayatana ground plans, ardhamandapa, mandapa, mahamandapa, antarala, and garbhagriha on elevated jagati platforms. Urushringas (miniature replica spires) clustering around the main Shikhara mimicking Mount Meru.",
                "religious_harmony": "Coexistence of Shaivism (Kandariya Mahadeva, Vishvanatha), Vaishnavism (Lakshmana, Chaturbhuj), and Jainism (Parshvanatha, Adinatha, Ghantai) under state patronage."
            },
            "rivalries_comparisons": {
                "rivals": "Gurjara-Pratiharas (original overlords, thrown off by Yashovarman and Dhanga); Ghaznavid Invaders (Mahmud of Ghazni faced Vidyadhara at Kalinjar in 1019 and 1022 CE without decisive victory, concluding treaty exchange of gifts); Chahamanas / Chauhans of Shakambhari and Delhi (bitter warfare: Prithviraj Chauhan sacked Mahoba in 1182 CE); Paramaras of Malwa; Kalachuris of Chedi.",
                "comparisons": "Compared to the Paramaras who were famous for secular and scientific literature (*Samarangana-Sutradhara*), the Chandelas expressed their civilizational zenith through monumental granite and sandstone temple architecture (Khajuraho) and nearly impregnable hilltop fortifications (Kalinjar, Ajaigarh)."
            }
        },
        {
            "id": "KALACHURI",
            "name": "Kalachuris of Tripuri (Chedi / Jabalpur)",
            "period": "c. 7th Century CE to 13th Century CE",
            "capital": "Tripuri (modern Tewar near Jabalpur, MP)",
            "key_rulers": "Kokalla I (Founder c. 845 CE, gave daughters in marriage to Rashtrakutas and Pratiharas), Yuvarajadeva I (patron of dramatist Rajashekhara, built Chausath Yogini Temple at Bhedaghat), Gangeyadeva (assumed title Vikramaditya, established imperial supremacy across Central and Northern India, struck celebrated Lakshmi gold coinage), Lakshmikarna / Karna (the 'Napoleon of Central India', defeated Paramara Bhoj, Chandela, and Pala kings; built Karna Temple at Amarkantak), Yashahkarna, Vijayasimha.",
            "mp_connection": "Mahakoshal / Jabalpur heartland. Tewar (Tripuri) archaeological site; Chausath Yogini Temple at Bhedaghat (Jabalpur) overlooking the Marble Rocks and Dhuandhar falls on Narmada; Amarkantak temples (source of Narmada and Son rivers); Bilhari stone inscriptions; Gurgi Shiva temple (Rewa district).",
            "admin_details": {
                "central": "Rulers adopted grand titles: Trikalingadhipati (Lord of Three Kalingas) and Paramabhattaraka Maharajadhiraja. High ministerial positions: Mahamatya, Sandhivigrahika, Mahasenapati, Dharmapradhana. Elite advisory bodies managed imperial relations with the Rashtrakutas and Chandela neighbors.",
                "provincial": "Kingdom partitioned into Mandalas (e.g., Chedi Mandala), divided into Vishayas. Subordinate rulers styled as Mandaleshvaras or Samantas.",
                "local": "Vishayas divided into Pattalas or Grama-samuhas. Village administration conducted by the Gramika and local assemblies (Panchakulas)."
            },
            "revenue_details": {
                "system": "Centered on the rich alluvial basin of the Upper Narmada and Son valleys. Extensive control over forest products, iron ores of Jabalpur, and riverine trade routes linking Malwa to the Bay of Bengal.",
                "taxes": "Bhaga (agricultural tax), Bhoga, Kara, Hiranya, Pravani (tax on commercial transactions), Ghatashulka (river ferry and river crossing tolls on the Narmada).",
                "currency": "Gangeyadeva's gold coins are a monumental benchmark in Indian numismatics: obverse depicts four-armed seated Lakshmi and reverse carries Nagari legend *Shrimad-Gangeyadeva*. This coin type was widely copied by Paramaras, Chandelas, Tomaras, and Gahadavalas."
            },
            "society_living": {
                "social_structure": "Vibrant synthesis of Shaiva Siddhanta philosophy and Tantrism. Mattamayura Shaiva monastic lineage exercised enormous spiritual and political authority, receiving extensive land endowments (Golaki Matha established at Bhedaghat).",
                "living_conditions": "Thriving riverine trade along the Narmada. Crafts flourished in bronze casting, marble carving, and iron weapon manufacturing.",
                "art_literature": "Eminent poet and dramatist Rajashekhara lived at the Tripuri court of Yuvarajadeva I, composing *Kavyamimamsa*, *Karpuramanjari*, and *Viddhashalabhanjika* (performed at Tripuri to celebrate the king's victory).",
                "religion": "Shaivism was the state religion. Chausath Yogini Temple at Bhedaghat is unique in India: a circular hypaethral cloister containing 81 inscribed schist yogini images showing exquisite post-Gupta craft."
            },
            "rivalries_comparisons": {
                "rivals": "Paramaras of Malwa (ceaseless frontier war: Gangeyadeva and Karna besieged Dhar); Chandelas of Jejakabhukti (Tripuri and Mahoba constantly vied for supremacy over the Baghelkhand-Bundelkhand divide); Rashtrakutas of Manyakheta; Palas of Bengal.",
                "comparisons": "The Kalachuris were distinguished by their maritime-style riverine economic control along the Narmada, their trend-setting gold coinage system that revived north Indian monetary economy after the post-Gupta currency contraction, and their unique institutionalization of the Mattamayura Shaiva monastic order."
            }
        },
        {
            "id": "GOND",
            "name": "Gond Kingdom of Garha-Mandla",
            "period": "c. 14th Century CE to 1781 CE",
            "capital": "Garha (Jabalpur), Singorgarh (Damoh), Chauragarh (Narsinghpur), and Mandla / Ramnagar",
            "key_rulers": "Yadava Rao (Founder c. 14th Century), Sangram Shah (Aman Das, 1480-1530 CE, zenith state-builder who conquered 52 Garhs/fortified districts, authored Sanskrit treatise *Rasratnamala*, struck gold and silver coins), Dalpat Shah (married Chandela princess Rani Durgavati), Rani Durgavati (Regent 1550-1564 CE, heroically resisted Mughal general Asaf Khan, died in battle at Narrai Nala near Jabalpur), Bir Narayan, Hirde Shah (built Moti Mahal at Ramnagar / Mandla).",
            "mp_connection": "Mahakoshal and Central tribal belt. Madan Mahal (Jabalpur); Singorgarh Fort; Chauragarh Fort; Ramnagar Fort palace complex (Mandla) with the celebrated Sanskrit genealogical inscription of 54 Gond rulers; massive tank infrastructure (over 52 large water bodies in Jabalpur like Ranital, Cherital, Adhartal constructed by Rani Durgavati and her ministers).",
            "admin_details": {
                "central": "Ruler assisted by a Diwan / Prime Minister (e.g., Adhar Kayastha under Rani Durgavati) and Senapati. Central government operated on a clan-based feudal structure.",
                "provincial": "The sovereign territory was divided into 52 Garhs (fortified territorial divisions, e.g., Garha, Mandla, Damoh, Chauragarh, Singorgarh). Each Garh was held by a Gond chieftain or designated feudal vassal.",
                "local": "Each Garh was subdivided into Taluqas or Barhots, each comprising 84 villages (Chaurasi). The Chaurasi was further subdivided into units of 12 villages termed Barhot or Behrot. The village was headed by the Mukaddam or Gaontia, supported by Kotwar (village watchman) and Patwari."
            },
            "revenue_details": {
                "system": "Tribal-agrarian synthesis. Economy powered by settled rice cultivation, forest produce (timber, tendu, lac, wild honey), and breeding of elite war elephants. Abul Fazl records in *Akbarnama* that Garha was so extraordinarily wealthy that when Asaf Khan looted Chauragarh, the spoils included 100 cooking pots of gold coins and untold pearls, gems, and elephants.",
                "taxes": "Land revenue collected partly in kind (paddy, grains) and partly in cash. Taxes on forest extraction, mining, cattle grazing (Charai), and tribute from subordinate Gond clan leaders.",
                "currency": "Sangram Shah minted gold and silver coins bearing Devanagari legends and Telugu/Kannada script devices, testifying to Deccan cultural and economic exchanges."
            },
            "society_living": {
                "social_structure": "Raj-Gonds held political supremacy and intermarried with Rajput royal houses (Sangram Shah secured Chandela princess Durgavati for his son Dalpat Shah). Dhur-Gonds formed the agrarian and military backbone. Tribal customs regarding community forest rights coexisted with Brahmanical court rituals.",
                "living_conditions": "Peasantry enjoyed remarkable economic stability under Rani Durgavati's just administration. Abul Fazl notes that farmers paid revenue cheerfully and agriculture flourished due to extensive water harvesting networks.",
                "women_status": "Exemplified by Rani Durgavati, who exercised absolute sovereign, military, and administrative command. She personally rode her battle elephant Sarman into combat against Afghan and Mughal armies, leading cavalry charges.",
                "patronage": "Sanskrit learning patronized (Sangram Shah's *Rasratnamala*), alongside tribal oral epic traditions (*Pardhan* bards singing Gond genealogies)."
            },
            "rivalries_comparisons": {
                "rivals": "Malwa Sultanate (Baz Bahadur defeated by Rani Durgavati); Mughal Empire (Akbar dispatched Asaf Khan in 1564 CE; heroic battle of Narrai Nala where Durgavati stabbed herself rather than face captivity); Bundelas; Maratha Peshwas and Bhonsles of Nagpur (who eventually annexed Garha-Mandla in 1781 CE).",
                "comparisons": "Unlike the classical Brahmanical kingdoms, Garha-Mandla represents an extraordinarily successful model of an indigenous tribal state incorporating Sanskrit bureaucratic statecraft while maintaining clan autonomy through the 52 Garhs and Chaurasi territorial hierarchy."
            }
        },
        {
            "id": "BUNDELA",
            "name": "Bundela Dynasty of Orchha & Panna",
            "period": "c. 1501 CE to 1948 CE",
            "capital": "Garhkundar (Early Capital), Orchha on Betwa (Capital from 1531 CE), Panna (Capital of Maharaja Chhatrasal)",
            "key_rulers": "Rudra Pratap Singh (Founder of Orchha, 1501-1531 CE), Bharti Chand, Madhukar Shah (defied Akbar), Ram Shah, Bir Singh Deo (1605-1627 CE, golden age architect, ally of Jahangir, assassin of Abul Fazl), Jujhar Singh (rebelled against Shah Jahan), Champat Rai Bundela (rebelled against Aurangzeb), Maharaja Chhatrasal (the 'Chhatrapati of Bundelkhand', allied with Shivaji Maharaj, founded Panna kingdom, repelled Mughal forces, patron of Swami Prannath, divided kingdom between his sons and Peshwa Baji Rao I).",
            "mp_connection": "Bundelkhand heartland. Orchha (Niwari district) architectural ensemble: Jahangir Mahal, Raj Mahal, Ram Raja Temple (only temple in India where Lord Rama is worshipped as a reigning King with police guard of honor), Chaturbhuj Temple, Chhatris on the Betwa river; Panna diamond mines; Datia Palace (Govind Palace built by Bir Singh Deo).",
            "admin_details": {
                "central": "Sovereign ruled as Diwan of Lord Rama (in Orchha, Rama was the real king, monarch was his chief earthly steward). Council of nobles included Diwan, Bakshi (military paymaster), Faujdar, and Kiledar. Under Bir Singh Deo, administration synthesized Bundela clan traditions with Mughal Mansabdari efficiency.",
                "provincial": "Territory organized into Jagirs and Thikanas distributed among Bundela clan chieftains. Strong network of hill forts (Datia, Orchha, Dhamoni, Jhansi fort originally built by Bir Singh Deo).",
                "local": "Parganas headed by Amils. Villages governed by Mukhiyas / Patels, village Panchayats resolved customary disputes."
            },
            "revenue_details": {
                "system": "Mixed revenue system based on irrigated farming, river tolls along the Betwa, forest timber, and stone quarrying. Under Chhatrasal, Panna diamond mines yielded enormous wealth that funded his military campaigns against the Mughals.",
                "taxes": "Mal-o-Jihat (regular land revenue), Sair-Jihat (taxes on trade and markets), Diamond royalty (Panna mine leases), and Chauth / transit cess on caravans.",
                "currency": "Minted regional copper and silver coins; Mughal silver rupees circulated widely due to imperial Mansabdari ties."
            },
            "society_living": {
                "social_structure": "Proud Bundela Rajput martial aristocracy. Strong bonds of clan brotherhood. Keshavdas, the pioneer poet of Riti-Kavya (author of *Rasikpriya*, *Ramchandrika*, *Kavipriya*), was the court poet of Orchha under Indrajit Singh and Bir Singh Deo.",
                "living_conditions": "Remarkable urban architecture with sophisticated natural air-cooling, water pavilions, and jali screens. Communities relied on stepwells and river barrages.",
                "religious_synthesis": "Ram Raja cult at Orchha established a unique civil-religious culture. In Panna, Swami Prannath established the Pranami Sampradaya advocating universal monotheism and harmony between Hindu and Islamic scriptures, deeply influencing Maharaja Chhatrasal.",
                "arts": "Bundela mural painting school flourished at Orchha and Datia palaces, depicting scenes from the Ramayana, Bhagavata Purana, and court pageantry."
            },
            "rivalries_comparisons": {
                "rivals": "Mughal Empire (frequent rebellions: Madhukar Shah fought Akbar; Jujhar Singh fought Shah Jahan; Chhatrasal waged prolonged guerrilla warfare against Aurangzeb for 50 years); Maratha Peshwas (initially rivals, transformed into blood brothers when Chhatrasal adopted Peshwa Baji Rao I as his third son after Baji Rao rescued him from Muhammad Khan Bangash in 1729 CE).",
                "comparisons": "Compared to the Rajput states of Rajasthan, the Bundelas were geographically closer to the imperial Mughal capital of Agra, making their political maneuvering (Bir Singh Deo's alliance with Jahangir; Chhatrasal's guerrilla resistance and subsequent Maratha alliance) exceptionally dynamic and critical to Central Indian autonomy."
            }
        },
        {
            "id": "HOLKAR",
            "name": "Holkar Dynasty of Indore & Maheshwar",
            "period": "1731 CE to 1948 CE",
            "capital": "Indore (Early & Later Capital) and Maheshwar on Narmada (Administrative & Spiritual Capital under Ahilyabai Holkar 1767-1795 CE)",
            "key_rulers": "Malhar Rao Holkar I (Founder, architect of Maratha supremacy in North India, received Malwa Sanad 1732, veteran of Panipat 1761), Khande Rao (husband of Ahilyabai, killed at Kumbher 1754), Male Rao, Punyashloka Rajmata Ahilyabai Holkar (1767-1795 CE, celebrated administrator, justice-giver, and builder), Tukoji Rao Holkar I (military commander under Ahilyabai), Yashwant Rao Holkar I (the 'Napoleon of India', defeated Scindia and British forces, signed Treaty of Rajghat 1805), Malhar Rao Holkar III (Treaty of Mandsaur 1818 after Battle of Mahidpur), Shivaji Rao Holkar, Tukoji Rao Holkar III, Yashwant Rao Holkar II.",
            "mp_connection": "Indore-Malwa heartland. Maheshwar Fort and palace complex overlooking Ahilya Ghat on Narmada; Rajwada (7-storey royal palace in Indore); establishment of the world-famous Maheshwari handloom sari industry by Ahilyabai (inviting master weavers from Surat, Varanasi, and Hyderabad); nation-wide reconstruction of Hindu temples destroyed in previous eras (Kashi Vishwanath in Varanasi, Somnath in Gujarat, Grishneshwar, Gaya Vishnupad, Kedarnath, Ujjain Mahakaleshwar, Trimbakeshwar).",
            "admin_details": {
                "central": "Ahilyabai instituted a revolutionary separation of powers: she retained civil, judicial, legislative, and revenue administration under her personal charge at Maheshwar, while appointing Tukoji Rao Holkar I as the supreme commander of military affairs (Subahdar). Daily public Durbar where every citizen, regardless of caste or wealth, could present petitions directly to the queen. Prime Minister / Diwan and Fadnavis kept meticulous civil rolls.",
                "provincial": "Malwa territories divided into Parganas and Subahs, administered by Kamavisdars. Strict audit of revenue collection prevented extortion.",
                "local": "Village Panchayats had full judicial authority over civil disputes. Village led by Patel, aided by Patwari and Chaugula."
            },
            "revenue_details": {
                "system": "Deeply compassionate yet rigorous fiscal governance. Ahilyabai separated the State Treasury (Khasgi / Crown Estate) from the Holkar State Public Treasury (Daulat). She used the immense wealth of her personal Khasgi estate exclusively for public charities, temple restorations, roads, wells, and ghats across India, refusing to spend public tax revenue on personal or religious projects.",
                "taxes": "Land revenue fixed moderately based on soil quality. Remissions granted during crop failure or drought. Peasant property rights were inviolable: state could not confiscate land for state debts. Forest tribes (Bhils and Gonds) were integrated into the fiscal system by granting them collection rights over transit fees (Bhildi / tax on mountain passes) in exchange for protecting trade caravans from robbery.",
                "currency": "Ahilyabai minted silver and copper coins bearing the iconic emblems of a Bilva leaf (Bel Patra), Shivalinga, and seated Nandi bull, with the royal signature of *Shri Shankara*."
            },
            "society_living": {
                "social_structure": "Remarkable social harmony. Tribal communities (Bhils, Gonds, Korkus) were transformed from bandits into respected highway guardians through land grants and honorable state service. Women enjoyed unparalleled legal protection: Ahilyabai abolished the customary confiscation of property belonging to childless widows, allowing them to adopt heirs and retain their deceased husbands' wealth.",
                "living_conditions": "Era of extraordinary peace and commercial prosperity (described by Sir John Malcolm as 'the purest and most peaceful reign recorded in Indian history'). Merchants, bankers, and artisans flocked to Indore and Maheshwar.",
                "textile_industry": "Ahilyabai personally designed the first geometric borders of Maheshwari saris, transforming Maheshwar into an enduring national textile hub.",
                "judiciary": "Renowned for legendary impartiality: Ahilyabai did not spare even her own family members from punishment when found guilty of legal infractions."
            },
            "rivalries_comparisons": {
                "rivals": "Scindias of Gwalior (intense commercial and military rivalry between Holkars and Scindias for dominance over Poona Peshwa court and North India; culminated in Battle of Ujjain 1801 and Battle of Hadapsar 1802 where Yashwant Rao Holkar defeated combined Scindia-Peshwa armies); British East India Company (Treaty of Mandsaur 1818 after Battle of Mahidpur stripped territories).",
                "comparisons": "Compared to Mahadji Scindia who focused heavily on European military modernization and imperial Delhi politics, Ahilyabai Holkar focused on ethical governance, domestic industrialization (Maheshwari handloom), tribal integration, and pan-Indian cultural reconstruction."
            }
        },
        {
            "id": "SCINDIA",
            "name": "Scindia Dynasty of Gwalior & Ujjain",
            "period": "1731 CE to 1948 CE",
            "capital": "Ujjain (Initial Capital until 1810 CE) and Gwalior / Lashkar (Imperial Capital from 1810 CE under Daulat Rao Scindia)",
            "key_rulers": "Ranoji Scindia (Founder, commander under Peshwa Baji Rao I, established headquarters at Ujjain, restored Mahakaleshwar temple), Jayappa Scindia, Dattaji Scindia ('Bachenge toh aur ladenge' at Shukratal / Barari Ghat 1760), Jankoji Scindia, Mahadji Scindia (1761-1794 CE, the Great Regent, resurrected Maratha power after Panipat, created Europeanized infantry battalions under Benoît de Boigne, escorted Mughal Emperor Shah Alam II back to Delhi in 1771, became Regent of the Mughal Empire / Vakil-i-Mutlaq, defeated British at Wadgaon 1779, signed Treaty of Salbai 1782), Daulat Rao Scindia (shifted capital to Lashkar / Gwalior 1810, fought Second Anglo-Maratha War 1803), Jankoji Rao II, Jayaji Rao Scindia (reign during 1857 Revolt, built Jai Vilas Palace), Madhav Rao Scindia I (modernized Gwalior infrastructure, railways, and Tigra Dam), Jiwaji Rao Scindia (last ruling Maharaja, Rajpramukh of Madhya Bharat 1948).",
            "mp_connection": "Gwalior and Malwa. Gwalior Fort (the 'Pearl among Fortresses in India'); Jai Vilas Palace (400-room Italianate palace featuring the world's largest crystal chandeliers and silver electric dining train); Moti Mahal (administrative headquarters); Tigra Dam on Sank river (engineered by Sir M. Visvesvaraya for Madhav Rao Scindia); Scindia Gwalior Light Railway; Ujjain Mahakaleshwar temple reconstruction.",
            "admin_details": {
                "central": "Mahadji Scindia operated as the de facto master of Northern India holding the supreme Mughal title of *Vakil-i-Mutlaq* (Plenipotentiary Regent) on behalf of the Peshwa. Administration organized into modern military bureaus (Jinsi / artillery, Fauj / regular infantry) and traditional Maratha civil offices: Diwan (Chief Minister), Bakshi (Army Paymaster), Chitnis (Chief Secretary), and Munshi (Foreign Secretary).",
                "provincial": "Territories divided into Subahs (Gwalior, Malwa, Sheopur, Isagarh). Governed by Subahdars.",
                "military_bureaucracy": "The Camp (Lashkar) was itself a mobile capital city of 100,000 people. French general Benoît de Boigne raised the 'Campoo' (Brigades of Regular Infantry trained on French lines, equipped with flintlock muskets, uniform uniforms, and mobile field artillery cast at Gwalior and Agra foundries)."
            },
            "revenue_details": {
                "system": "Robust fiscal machinery designed to fund a massive standing army. Revenue assessed on the basis of detailed village land registers (Chittha).",
                "taxes": "Regular land revenue (Ain), Chauth (1/4th) and Sardeshmukhi (1/10th) from tributary states in Rajasthan and the Doab, transit duties (Sayar), excise, and salt taxes.",
                "currency": "Minted the famous Gwalior silver Rupee (often bearing the sun symbol or cobra symbol) and copper Gwalior Paisa."
            },
            "society_living": {
                "social_structure": "Cosmopolitan military-court aristocracy blending Maratha customs, Mughal etiquette, and European military science. Gwalior became a leading sanctuary for classical Hindustani music: Gwalior Gharana (oldest Khayal gharana, patronized by the Scindias, home of Tansen's lineage and Ustad Nathu Khan, Ustad Hafiz Ali Khan).",
                "living_conditions": "Lashkar grew into a prosperous industrial and trading metropolis. Madhav Rao Scindia I introduced the Gwalior Light Railway, established banks, cotton textile mills (J.C. Mills), and irrigation networks.",
                "infrastructure": "Under Madhav Rao I, Gwalior state allocated 30% of state revenue to public works, building irrigation reservoirs (Tigra, Pagara, Kaketo) and pioneering free primary education.",
                "religious_patronage": "Patronized both Hindu temples (rebuilt Mahakaleshwar at Ujjain) and Sufi shrines (Urs of Sheikh Ghaus at Gwalior)."
            },
            "rivalries_comparisons": {
                "rivals": "British East India Company (First Anglo-Maratha War: Mahadji dictated Treaty of Salbai 1782; Second Anglo-Maratha War: Daulat Rao defeated at Assaye and Laswari 1803, signing Treaty of Surji-Arjungaon); Holkars of Indore (perpetual struggle for hegemony); Afghans (Rohillas: Ghulam Qadir captured and executed by Mahadji for blinding Shah Alam II).",
                "comparisons": "Unlike the traditional cavalry forces of the Peshwa or Holkars, Mahadji Scindia was the first Indian prince to understand the supremacy of disciplined Europeanized infantry and mobile artillery, making Gwalior the military superpower of 18th-century North India."
            }
        }
    ]
    
    # Detailed Specifications for each Dynasty
    for idx, d in enumerate(dynasties, 1):
        lines.append(f"## {idx+1}. {d['name'].upper()} FORENSIC SPECIFICATION")
        lines.append("")
        lines.append(f"**Period**: {d['period']}")
        lines.append(f"**Imperial & Regional Capitals**: {d['capital']}")
        lines.append(f"**Key Sovereign Rulers**: {d['key_rulers']}")
        lines.append(f"**Madhya Pradesh Direct Physical & Epigraphic Footprint**: {d['mp_connection']}")
        lines.append("")
        
        # Detailed 5-SVG Specifications
        lines.append(f"### {idx+1}.1 SVG-01: Chronological Dynasty Timeline & Lineage Stepper")
        lines.append(f"- **Filename**: `history/assets/svg/dynasties/{d['id'].lower()}-01-timeline-lineage.svg`")
        lines.append(f"- **Visual Architecture**: Horizontal multi-phase timeline stepper (`viewBox=\"0 0 1000 650\"`).")
        lines.append(f"- **Nodes & Stages**:")
        lines.append(f"  1. Foundation & Rise: Catalysts, founder, early conquests.")
        lines.append(f"  2. Expansion & Central Consolidation: Major administrative milestones.")
        lines.append(f"  3. Zenith Epoch: Climax of territorial extent, architecture, and cultural output.")
        lines.append(f"  4. Geopolitical Challenges: Foreign invasions, internal rebellions, succession crises.")
        lines.append(f"  5. Transformation / Decline: Structural causes of collapse, successor dynasties.")
        lines.append(f"- **Exam Trap Callout**: Highlighting dates, titles, and epigraphic records frequently tested by MPPSC.")
        lines.append("")
        
        lines.append(f"### {idx+1}.2 SVG-02: Hierarchical Administrative Pyramid & Institutional Portfolios")
        lines.append(f"- **Filename**: `history/assets/svg/dynasties/{d['id'].lower()}-02-administration-pyramid.svg`")
        lines.append(f"- **Visual Architecture**: 4-tier vertical pyramid / flow matrix (`viewBox=\"0 0 1000 650\"`).")
        lines.append(f"- **Tier 1 (Apex - Central Government)**: {d['admin_details']['central']}")
        lines.append(f"- **Tier 2 (Intermediate - Provincial Subdivisions)**: {d['admin_details']['provincial']}")
        lines.append(f"- **Tier 3 (District & Municipal Machinery)**: {d['admin_details'].get('district_local', d['admin_details'].get('local', ''))}")
        lines.append(f"- **Tier 4 (Grassroots - Village & Local Councils)**: Sub-district and village officers, council of elders, dispute resolution.")
        lines.append("")
        
        lines.append(f"### {idx+1}.3 SVG-03: Land Revenue, Fiscal Assessment & Agrarian Machinery")
        lines.append(f"- **Filename**: `history/assets/svg/dynasties/{d['id'].lower()}-03-revenue-taxation.svg`")
        lines.append(f"- **Visual Architecture**: Circular / Sankey-style input-output agrarian revenue flowchart (`viewBox=\"0 0 1000 650\"`).")
        lines.append(f"- **Assessment & Measurement**: {d['revenue_details']['system']}")
        lines.append(f"- **Fiscal Taxonomy**: {d['revenue_details']['taxes']}")
        lines.append(f"- **Monetary & Currency Standard**: {d['revenue_details']['currency']}")
        lines.append("")
        
        lines.append(f"### {idx+1}.4 SVG-04: Living of the People, Guilds & Socio-Cultural Ecosystem")
        lines.append(f"- **Filename**: `history/assets/svg/dynasties/{d['id'].lower()}-04-society-living-people.svg`")
        lines.append(f"- **Visual Architecture**: 4-quadrant balance scorecard / radial mindmap (`viewBox=\"0 0 1000 650\"`).")
        lines.append(f"- **Quadrant 1 (Social Stratification & Jatis)**: {d['society_living']['social_structure']}")
        lines.append(f"- **Quadrant 2 (Economic Life & Living Standards)**: {d['society_living']['living_conditions']}")
        lines.append(f"- **Quadrant 3 (Gender Status & Property Rights)**: {d['society_living'].get('women_status', '')}")
        lines.append(f"- **Quadrant 4 (Intellectual, Art & Religious Patronage)**: {d['society_living'].get('patronage', d['society_living'].get('literature_arts', d['society_living'].get('architecture_art', '')))}")
        lines.append("")
        
        lines.append(f"### {idx+1}.5 SVG-05: Strategic Comparative Matrix & Dynastic Rivalry Flowchart")
        lines.append(f"- **Filename**: `history/assets/svg/dynasties/{d['id'].lower()}-05-rivalries-comparison.svg`")
        lines.append(f"- **Visual Architecture**: Side-by-side comparative table & confrontation flow (`viewBox=\"0 0 1000 650\"`).")
        lines.append(f"- **Key Historical Rivalries**: {d['rivalries_comparisons']['rivals']}")
        lines.append(f"- **Structural Comparison & Institutional Legacy**: {d['rivalries_comparisons']['comparisons']}")
        lines.append("")
        lines.append("---")
        lines.append("")
        
    # Section 9: Master Implementation Ledger & Verification Matrix
    lines.append("## 9. MASTER IMPLEMENTATION LEDGER & VERIFICATION MATRIX")
    lines.append("")
    lines.append("| Dynasty ID | Dynasty Name | Historical Era | SVG-01 Timeline | SVG-02 Admin | SVG-03 Revenue | SVG-04 Society | SVG-05 Rivalry | MP Context Anchor |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for d in dynasties:
        did = d['id'].lower()
        lines.append(f"| `{d['id']}` | {d['name']} | {d['period']} | `{did}-01` | `{did}-02` | `{did}-03` | `{did}-04` | `{did}-05` | {d['capital']} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Section 10: Dispatch Directives for Multi-Agent Execution
    lines.append("## 10. MULTI-AGENT TASK ASSIGNMENT DIRECTIVES")
    lines.append("")
    lines.append("### 10.1 Chief History Architect & SVG Implementor (Arena 74dbb66f / Antigravity)")
    lines.append("- **Task**: Render all 35 standalone SVG files according to this specification into `history/assets/svg/dynasties/`.")
    lines.append("- **Verification**: Run `test_history_acceptance.py` and `nodash.py` across all output files.")
    lines.append("- **Quality Standard**: Zero em-dashes, zero en-dashes, full ARIA metadata, print-safe colors, responsive viewBox.")
    lines.append("")
    lines.append("### 10.2 Researcher (Chief Fact & Story Validator)")
    lines.append("- **Task**: Cross-verify every Sanskrit/Persian administrative title, revenue term, and epigraphic citation against primary authorities.")
    lines.append("- **Verification Scope**: Upinder Singh, R.S. Sharma, Satish Chandra, and MP Hindi Granth Academy texts.")
    lines.append("")
    lines.append("### 10.3 Auditor 2 (Visual & Forensic Auditor)")
    lines.append("- **Task**: Audit SVG accessibility, typography scaling at 600px width, and factual consistency in comparative matrices.")
    lines.append("")
    
    return "\n".join(lines)

def main():
    content = build_spec()
    
    # Check dashes
    if "\u2014" in content or "\u2013" in content:
        raise ValueError("Em-dash or en-dash detected!")
        
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(content)
        
    line_count = len(content.splitlines())
    print(f"Generated {OUTPUT_FILE} with {line_count} lines. Strictly 0 em/en dashes.")

if __name__ == "__main__":
    main()
