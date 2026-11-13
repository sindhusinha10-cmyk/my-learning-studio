import json
import os

os.makedirs('subjects/polity/01-blueprints/part-01/ch-02', exist_ok=True)

taxonomy = {}

topics_data = [
  # TOPIC 1
  ("SUB-2.1.1", "2.1.1: Genesis of the Idea: M.N. Roy (1934) and Official INC Demand (1935)", "Topic 1: Demand & Imperial Concession (1934-1946)",
   "Colonial rule imposed British parliamentary acts without Indian consent, creating demands for authentic democratic self-determination.",
   "M.N. Roy first articulated the demand in 1934. The Indian National Congress officially adopted it as formal policy in 1935.",
   "Elevated the Constituent Assembly from an intellectual concept into the central constitutional demand of the Indian national movement.",
   "M.N. Roy put forward the idea in 1934, but INC officially adopted it in 1935. Do not confuse Roy's initiative with Nehru's 1938 statement.",
   "Leaders from Central Provinces and Berar championed the 1935 INC resolution at the provincial legislative conference in Nagpur.",
   ["F-02-001 (M.N. Roy 1934)", "F-02-002 (INC Official Demand 1935)"]),

  ("SUB-2.1.2", "2.1.2: Nehru's 1938 Declaration: Adult Franchise without Outside Interference", "Topic 1: Demand & Imperial Concession (1934-1946)",
   "British authorities asserted that communal diversity made an elected constituent body impracticable in India.",
   "Jawaharlal Nehru declared in 1938 that the Constitution of free India must be framed by an assembly elected on adult franchise without outside interference.",
   "Established the democratic benchmark for Indian constitution-making, rejecting both British dictation and communal vetoes.",
   "Nehru demanded adult franchise in 1938, but the 1946 Assembly was ultimately elected on limited franchise under the 1935 Act.",
   "Nehru's declaration was reaffirmed across public rallies in Jabalpur, Sagar, and Raipur during the 1938 provincial campaigns.",
   ["F-02-003 (Nehru Declaration 1938)"]),

  ("SUB-2.1.3", "2.1.3: The August Offer (1940): First Imperial Recognition of Indian-Framed Constitution", "Topic 1: Demand & Imperial Concession (1934-1946)",
   "The outbreak of World War II in 1939 forced the British to seek Indian political and military cooperation.",
   "Viceroy Lord Linlithgow issued the August Offer (1940), conceding for the first time that framing a new constitution was primarily the responsibility of Indians.",
   "First formal British acceptance of the demand, though crippled by a minority veto clause granting communal groups power to block progress.",
   "The August Offer said 'mainly Indians' would frame the constitution, not 'exclusively Indians'.",
   "Mahatma Gandhi launched Individual Satyagraha in late 1940 in response to the August Offer; Vinoba Bhave was first, with massive participation from CP.",
   ["F-02-004 (August Offer 1940)"]),

  ("SUB-2.1.4", "2.1.4: The Cripps Mission (1942): Post-War Dominion Plan & Rejection", "Topic 1: Demand & Imperial Concession (1934-1946)",
   "Japanese military advance to the borders of Burma and India prompted American pressure on Churchill to secure Indian support.",
   "Sir Stafford Cripps brought a draft declaration offering Dominion Status after the war, an elected constituent assembly, and a non-accession clause allowing provinces to secede.",
   "Rejected by Congress (due to secession clause and dominion status) and Muslim League (due to single assembly). Led to the Quit India Movement.",
   "Cripps offered an elected constituent assembly, but also permitted any province to stay out and frame its own separate constitution.",
   "Rejection of the Cripps proposals triggered the Quit India Movement in August 1942, with massive uprisings across Betul, Mandla, and Jabalpur.",
   ["F-02-005 (Cripps Mission 1942)", "F-02-006 (Muslim League Rejection)"]),

  ("SUB-2.1.5", "2.1.5: The Shimla Conference and Wavell Plan (1945): Parity Breakdown", "Topic 1: Demand & Imperial Concession (1934-1946)",
   "With the conclusion of the war in Europe, the British sought to break the constitutional deadlock and reconstruct the Executive Council.",
   "Lord Wavell convened 21 Indian political leaders at Shimla, proposing equal Hindu-Muslim representation in the Viceroy Executive Council.",
   "Collapsed when Jinnah insisted that only the Muslim League had the right to nominate Muslim members, which Congress refused.",
   "The Wavell Plan dealt with interim executive reconstitution, but its failure demonstrated that constitutional consensus was impossible without British arbitration.",
   "CP & Berar Premier Pt. Ravishankar Shukla monitored the Shimla talks closely to assess the impact on provincial ministry restorations.",
   ["F-02-007 (Shimla Conference 1945)"]),

  # TOPIC 2
  ("SUB-2.2.1", "2.2.1: Cabinet Mission Delegations & Rejection of Two Assemblies", "Topic 2: Cabinet Mission Scheme & Allocation",
   "Post-war naval mutinies, INA trials, and election results in early 1946 forced the new British Labour Government under Attlee to seek a negotiated transfer of power.",
   "Three British Cabinet ministers (Pethick-Lawrence, Stafford Cripps, A.V. Alexander) arrived in March 1946 and rejected the League demand for two sovereign states.",
   "Formulated the Cabinet Mission Plan of 16 May 1946, establishing a single Constituent Assembly with a 3-tier grouping of provinces.",
   "The Cabinet Mission rejected Pakistan as administratively and militarily unviable, proposing a weak federal centre and strong grouped provinces.",
   "The Cabinet Mission Plan was published in leading newspapers across Nagpur, Bhopal, and Gwalior, sparking intense provincial debates.",
   ["F-02-008 (Cabinet Mission Members)", "F-02-009 (Rejection of Two Assemblies)"]),

  ("SUB-2.2.2", "2.2.2: Total Seat Formula: 389 Seats (1 Seat per Million Ratio)", "Topic 2: Cabinet Mission Scheme & Allocation",
   "The size of the Constituent Assembly needed to balance broad population representation with manageable deliberative efficiency.",
   "The Mission established a total strength of 389 seats, fixing a mathematical ratio of approximately one seat per one million population.",
   "Produced the foundational demographic formula for the Assembly, dividing seats between British Indian provinces (296) and Princely States (93).",
   "The total proposed strength was 389, but after partition in 1947, actual membership shrank to 299.",
   "Central Provinces and Berar was allotted 17 seats in the original 389-seat scheme based on its 16.8 million census population.",
   ["F-02-010 (Total 389 Seats)", "F-02-013 (One Seat per Million)"]),

  ("SUB-2.2.3", "2.2.3: British India Allocation: 292 Provincial + 4 Chief Commissioners", "Topic 2: Cabinet Mission Scheme & Allocation",
   "British India comprised 11 Governors' Provinces and 4 Chief Commissioners' Provinces with different administrative statuses.",
   "292 seats were distributed among the 11 Governors' Provinces, while 4 seats were assigned to the 4 Chief Commissioners' Provinces (Delhi, Ajmer-Merwara, Coorg, British Baluchistan).",
   "Guaranteed that every major administrative territory had direct voice in framing the national constitution.",
   "Chief Commissioners' Provinces had exactly one representative each, whereas Governors' Provinces ranged from 55 (UP) to 3 (Orissa).",
   "Ajmer-Merwara and Delhi sent delegates who actively collaborated with representatives from Central India on federal taxation clauses.",
   ["F-02-011 (296 British India)", "F-02-012 (292 Provincial + 4 Chief Comm)"]),

  ("SUB-2.2.4", "2.2.4: Three Communal Quotas: General, Muslim, and Sikh", "Topic 2: Cabinet Mission Scheme & Allocation",
   "To accommodate communal sensitivities without adopting full separate electorates, the Mission grouped provincial populations into three categories.",
   "Seats in each province were divided among Muslims, Sikhs (only in Punjab), and General (all non-Muslims and non-Sikhs, including Hindus, Christians, SCs).",
   "Avoided fracturing the electorate into dozens of tiny sectarian electorates while preserving vital communal parity.",
   "The 'General' category was not synonymous with 'Hindu'; it included Parsis, Indian Christians, Scheduled Castes, and tribal communities.",
   "CP & Berar was assigned 16 General seats and 1 Muslim seat, reflecting its demographic composition.",
   ["F-02-014 (Three Communal Quotas)", "F-02-015 (Community Election)"]),

  ("SUB-2.2.5", "2.2.5: Princely States Formula: 93 Seats & Ruler Nomination", "Topic 2: Cabinet Mission Scheme & Allocation",
   "Over 565 Indian princely states held treaty relations with the Crown, outside direct British parliamentary statute.",
   "93 seats were allotted to Princely States; the method of selection was left to negotiation between a States Committee of the Assembly and the Chamber of Princes.",
   "Representatives of princely states were nominated by the rulers rather than elected by the state peoples, creating a hybrid elected-nominated body.",
   "Princely representatives were nominated by rulers, not elected by Praja Mandals or popular state assemblies.",
   "Gwalior, Indore, Rewa, and Bhopal states were allocated seats that were subsequently filled as princes gradually acceded in 1947.",
   ["F-02-017 (Princely States Nomination)", "F-02-018 (Partly Elected Partly Nominated)"]),

  # TOPIC 3
  ("SUB-2.3.1", "2.3.1: Indirect STV Voting Mechanism via Provincial Assemblies", "Topic 3: July-August 1946 Elections & Boycott",
   "Conducting direct national elections based on universal adult franchise in 1946 would have delayed constitution-making by several years amidst communal violence.",
   "Provincial Legislative Assemblies (elected in early 1946) served as electoral colleges; voting occurred by proportional representation with single transferable vote.",
   "Enabled rapid formation of the Assembly by July 1946, while drawing upon legislators elected under the Government of India Act 1935.",
   "The franchise under the 1935 Act was limited by property, tax, and education qualifications to roughly 28.5 percent of adults.",
   "Members of the CP & Berar Legislative Assembly in Nagpur voted in July 1946 to elect the provincial delegation to New Delhi.",
   ["F-02-015 (Indirect Election)", "F-02-016 (Single Transferable Vote)"]),

  ("SUB-2.3.2", "2.3.2: Election Results: INC Landslide (208) & Muslim League (73)", "Topic 3: July-August 1946 Elections & Boycott",
   "The elections for 296 British Indian seats were held in July and August 1946 across all provincial assemblies.",
   "The Indian National Congress won 208 seats (dominating General seats), the Muslim League won 73 seats (dominating Muslim seats), and Others secured 15 seats.",
   "Created a decisive nationalist majority in the Assembly while simultaneously confirming the Muslim League's communal dominance among Muslims.",
   "Congress won 208 seats out of 296, but after partition in 1947, Congress held over 82 percent of seats in the reconstituted Assembly.",
   "In CP & Berar, Congress swept all 16 General seats, sending a unified delegation under Pt. Ravishankar Shukla.",
   ["F-02-019 (July-August 1946 Elections)", "F-02-020 (INC 208)", "F-02-021 (ML 73)"]),

  ("SUB-2.3.3", "2.3.3: Direct Action Day & Muslim League Boycott", "Topic 3: July-August 1946 Elections & Boycott",
   "Nehru's press conference statement in July 1946 (that Congress would enter the Assembly unfettered by grouping) gave Jinnah the pretext to withdraw acceptance.",
   "Muslim League passed resolutions rejecting the Mission Plan on 29 July 1946 and launched 'Direct Action Day' on 16 August 1946, boycotting the Assembly.",
   "Triggered widespread communal massacres (Great Calcutta Killings, Noakhali, Bihar) and paralyzed the opening proceedings of the Assembly.",
   "The League did not immediately resign; they joined the Interim Government in October 1946 but stubbornly boycotted the Constituent Assembly.",
   "Communal tensions spread into the border areas of Central India, requiring heavy police deployment in Jabalpur and Burhanpur.",
   ["F-02-021 (League Boycott)", "F-02-026 (First Meeting Boycott)"]),

  ("SUB-2.3.4", "2.3.4: Cross-Community & Non-Party Eminent Representation", "Topic 3: July-August 1946 Elections & Boycott",
   "Congress leadership recognized that framing a lasting national constitution required the finest legal minds, regardless of party affiliation.",
   "Congress utilized its general quota to sponsor non-Congress experts: Dr. B.R. Ambedkar, Alladi Krishnaswamy Iyer, N. Gopalaswamy Ayyangar, K.M. Munshi, Dr. S. Radhakrishnan.",
   "Transformed what could have been a partisan body into a genuine national convention of jurists, statesmen, and scholars.",
   "Dr. Ambedkar was originally elected from Bengal with Scheduled Castes Federation support; after partition transferred his seat to East Pakistan, Congress re-elected him from Bombay.",
   "Dr. Hari Singh Gour, an independent legal luminary from Sagar (CP), was elected to provide scholarly penal and constitutional guidance.",
   ["F-02-024 (Broad Representation)", "F-02-056 (Drafting Committee Members)"]),

  ("SUB-2.3.5", "2.3.5: Notable Absences: Gandhi and Jinnah", "Topic 3: July-August 1946 Elections & Boycott",
   "The two most prominent political leaders of the era chose not to become members of the Constituent Assembly.",
   "Mahatma Gandhi dedicated himself to communal peace and moral guidance, refusing formal constitutional office. M.A. Jinnah rejected the single Assembly, seeking partition.",
   "The Assembly operated without the direct presence of the Father of the Nation, though Gandhi's moral ideals deeply influenced the Directive Principles.",
   "Neither Gandhi nor Jinnah ever took a seat in the Constituent Assembly of India.",
   "Gandhi visited Madhya Pradesh frequently (including Sevagram in nearby Wardha and Jabalpur), communicating his views to Assembly members by correspondence.",
   ["F-02-025 (Absence of Gandhi and Jinnah)"]),

  # TOPIC 4
  ("SUB-2.4.1", "2.4.1: First Sitting (9 Dec 1946): 211 Members in Constitution Hall", "Topic 4: Inauguration, Officers & Objectives Resolution",
   "Despite the Muslim League boycott and gathering communal storm, the British convened the inaugural session as scheduled.",
   "The Constituent Assembly met for the first time on Monday, 9 December 1946, at 11:00 AM in the Constitution Hall (now Central Hall of Parliament House, New Delhi).",
   "211 members attended and presented credentials. The empty benches of the 73 League members and princely delegates cast a solemn shadow.",
   "Only 211 members attended the first meeting on 9 December 1946, out of 389 total seats, due to the League boycott and princely absence.",
   "CP & Berar delegates, including Seth Govind Das and Hari Singh Gour, were among the first to sign the register on 9 December.",
   ["F-02-026 (First Meeting 9 Dec 1946)"]),

  ("SUB-2.4.2", "2.4.2: Temporary Chairman: Dr. Sachchidananda Sinha (French Rule)", "Topic 4: Inauguration, Officers & Objectives Resolution",
   "The Assembly needed an impartial presiding officer to oversee member credentials and election of the permanent President.",
   "J.B. Kripalani invited Dr. Sachchidananda Sinha, the oldest member present, to assume the Chair as temporary Chairman, following French parliamentary precedent.",
   "Conducted the solemn initial proceedings, reading messages of goodwill from the United States, China, and Australia.",
   "Dr. Sinha was temporary Chairman for only two days (9 and 10 December 1946); he did not serve as permanent President.",
   "Dr. Sinha was felicitated by representatives of all provinces, including Central Provinces, for his four decades of constitutional service.",
   ["F-02-027 (Temporary Chairman Sinha)"]),

  ("SUB-2.4.3", "2.4.3: Permanent Officers: Dr. Rajendra Prasad, H.C. Mukherjee, V.T. Krishnamachari", "Topic 4: Inauguration, Officers & Objectives Resolution",
   "The Assembly required permanent executive leadership and procedural stability for multi-year deliberations.",
   "On 11 December 1946, Dr. Rajendra Prasad was elected permanent President. Later, H.C. Mukherjee (Christian educator) and V.T. Krishnamachari (princely representative) were elected Vice-Presidents.",
   "Provided balanced, patient, and consensus-driven presiding leadership throughout the three-year drafting process.",
   "The Assembly had two Vice-Presidents (H.C. Mukherjee and V.T. Krishnamachari), not one.",
   "Dr. Rajendra Prasad enjoyed deep personal and political respect across Central India, maintaining close contact with Mahakoshal leaders.",
   ["F-02-028 (Rajendra Prasad President)", "F-02-029 (Two Vice Presidents)"]),

  ("SUB-2.4.4", "2.4.4: Constitutional Advisor: Sir B.N. Rau & Comparative Research", "Topic 4: Inauguration, Officers & Objectives Resolution",
   "Drafting a comprehensive modern constitution required exhaustive comparative analysis of international constitutional jurisprudence.",
   "Sir Benegal Narsing Rau (B.N. Rau), an eminent jurist and ICS officer, was appointed Constitutional Advisor. He traveled to the USA, Canada, Ireland, and the UK to consult leading constitutional authorities.",
   "Prepared the first foundational draft of the Constitution in October 1947, consisting of 243 Articles and 13 Schedules, which formed the bedrock of Drafting Committee work.",
   "B.N. Rau was the Constitutional Advisor, not a member of the Drafting Committee. His draft preceded Ambedkar's published draft.",
   "B.N. Rau studied high court and provincial revenue legislation across Indian provinces, including the Central Provinces Land Revenue Act.",
   ["F-02-030 (Constitutional Advisor B.N. Rau)"]),

  ("SUB-2.4.5", "2.4.5: Objectives Resolution (13 Dec 1946): Nehru's Draft & Preamble Root", "Topic 4: Inauguration, Officers & Objectives Resolution",
   "Before entering statutory details, the Assembly needed a clear declaration of its philosophical principles, ideals, and political trajectory.",
   "On 13 December 1946, Jawaharlal Nehru moved the historic 'Objectives Resolution', defining India as an Independent Sovereign Republic committed to justice, liberty, and equality.",
   "Adopted unanimously on 22 January 1947 after waiting for the League. In slightly modified form, it became the Preamble of the 1950 Constitution.",
   "Moved on 13 December 1946, but adopted on 22 January 1947 to allow absent members time to join. It did not contain the words 'Socialist' or 'Secular' originally.",
   "Seth Govind Das of Jabalpur made an impassioned speech in the Assembly supporting the Objectives Resolution in chaste Hindi.",
   ["F-02-031 (Objectives Resolution Moved)", "F-02-033 (Adopted 22 Jan 1947)", "F-02-034 (Preamble Root)"]),

  # TOPIC 5
  ("SUB-2.5.1", "2.5.1: Partition Shockwave & Secession of Pakistan Areas", "Topic 5: Mountbatten Plan & Reconstitution",
   "The impossibility of Congress-League cooperation and escalating civil war led Lord Mountbatten to conclude partition was inevitable.",
   "The Mountbatten Plan of 3 June 1947 was accepted; Bengal and Punjab assemblies voted to divide the provinces, and referendum areas joined Pakistan.",
   "Members representing territories assigned to Pakistan withdrew from the Indian Constituent Assembly, ending the Cabinet Mission's weak federation scheme.",
   "Partition eliminated the Cabinet Mission's restrictive grouping and weak centre, freeing the Indian Assembly to create a strong, centralized Union.",
   "Central Provinces absorbed thousands of Hindu and Sikh refugees from West Punjab and Sindh, prompting special rehabilitation debates in the Assembly.",
   ["F-02-036 (Mountbatten Plan)", "F-02-038 (Pakistan Withdrawal)"]),

  ("SUB-2.5.2", "2.5.2: Reconstitution to 299 Seats (229 Provincial, 70 Princely)", "Topic 5: Mountbatten Plan & Reconstitution",
   "The withdrawal of Pakistan territories required a comprehensive recalculation of Assembly seats and provincial quotas.",
   "Total strength was reduced from 389 to 299. British Indian provinces were allotted 229 seats (down from 296), and Princely States were allotted 70 seats (down from 93).",
   "Created a cohesive, unified Assembly that could proceed decisively toward a sovereign constitution without communal gridlock.",
   "The final working strength of the Assembly was 299, but only 284 members were present on 26 November 1949 to sign the document.",
   "Central Provinces and Berar retained 17 seats in the reconstituted Assembly, maintaining full provincial representation.",
   ["F-02-038 (Reduced to 299)", "F-02-039 (229 Provincial + 70 Princely)"]),

  ("SUB-2.5.3", "2.5.3: Dual Role: Constitution-Maker (Prasad) vs Legislature (Mavalankar)", "Topic 5: Mountbatten Plan & Reconstitution",
   "Independence on 15 August 1947 left India without a separate national parliament until regular general elections could be conducted.",
   "The Indian Independence Act 1947 designated the Constituent Assembly to act as the Dominion Legislature of India, performing two separate functions on different days.",
   "When meeting as a constitution-making body, it was chaired by Dr. Rajendra Prasad; when meeting as the Dominion Legislature, it was chaired by G.V. Mavalankar.",
   "Dr. Rajendra Prasad never presided over ordinary legislative sessions; G.V. Mavalankar was Speaker of the Dominion Legislature.",
   "CP & Berar delegates actively participated in both sittings, debating nationalization bills in the morning and fundamental rights in the afternoon.",
   ["F-02-040 (Dual Role of Assembly)"]),

  ("SUB-2.5.4", "2.5.4: Liquidating British Paramountcy (Section 6 Sovereignty)", "Topic 5: Mountbatten Plan & Reconstitution",
   "Under colonial law, Indian legislative bodies were subordinate to the British Parliament and subject to the Colonial Laws Validity Act 1865.",
   "Section 6 of the Indian Independence Act 1947 conferred plenary sovereign powers on the Constituent Assembly, authorizing it to amend or abrogate any British enactment.",
   "Vested the Assembly with absolute constituent sovereignty, terminating Crown paramountcy and Governor-General vetoes over constitutional laws.",
   "The Assembly derived its initial mandate from the Cabinet Mission, but its full legal sovereignty was statutory under Section 6 of the 1947 Act.",
   "Princely states neighboring Central India (Gwalior, Indore, Bhopal) acceded to the Indian Union under the sovereign umbrella of the Assembly.",
   ["F-02-037 (Indian Independence Act 1947 Sovereignty)"]),

  ("SUB-2.5.5", "2.5.5: Non-Constitutional Milestones: Flag, Anthem, Song, Commonwealth", "Topic 5: Mountbatten Plan & Reconstitution",
   "As the sovereign representative of the emerging Indian state, the Assembly performed critical national symbolic and diplomatic actions.",
   "Adopted the National Flag on 22 July 1947; ratified India's continued Commonwealth membership in May 1949; adopted National Anthem and Song on 24 Jan 1950; elected Dr. Rajendra Prasad first President.",
   "Established the symbolic and institutional identity of the sovereign Republic of India ahead of the Constitution's commencement.",
   "The National Flag was adopted before independence on 22 July 1947; the National Anthem and Song were adopted on 24 January 1950.",
   "The Tricolor design was presented to the Assembly with khadi fabric sourced from central Indian weaving centers.",
   ["F-02-072 (Commonwealth)", "F-02-073 (Flag 22 July 1947)", "F-02-074 (Anthem & Song)", "F-02-075 (President Election)"]),

  # TOPIC 6
  ("SUB-2.6.1", "2.6.1: The 8 Major Committees & Institutional Jurisdiction", "Topic 6: Committee Network & Drafting Committee",
   "The vast complexity of constitutional subject matter required specialized division of labor among small expert committees.",
   "The Assembly appointed 8 major committees to formulate principles on union powers, state constitutions, fundamental rights, and procedures.",
   "Nehru chaired Union Powers and Union Constitution; Patel chaired Provincial Constitution and Advisory; Prasad chaired Rules and Steering.",
   "Ambedkar chaired only the Drafting Committee; he was not chairman of the Union Powers or Fundamental Rights Committees.",
   "Pt. Ravishankar Shukla served on the Provincial Constitution Committee, ensuring CP & Berar interests were represented.",
   ["F-02-041 (8 Major Committees)", "F-02-042 (Union Powers)", "F-02-043 (Union Const)", "F-02-044 (Provincial Const)"]),

  ("SUB-2.6.2", "2.6.2: Sardar Patel's Advisory Committee & 5 Specialized Sub-Committees", "Topic 6: Committee Network & Drafting Committee",
   "Reconciling fundamental rights, minority safeguards, and tribal protection was the most sensitive task facing the Assembly.",
   "Sardar Patel chaired the 54-member Advisory Committee, which formed 5 specialized sub-committees: Fundamental Rights (Kripalani), Minorities (H.C. Mukherjee), Tribal Areas (Bardoloi & Thakkar Bapa).",
   "Produced the foundational drafts for Part III (Fundamental Rights), Part IV (DPSP), and the Fifth and Sixth Schedules.",
   "J.B. Kripalani chaired the Fundamental Rights Sub-Committee, not Dr. Ambedkar.",
   "A.V. Thakkar (Thakkar Bapa) conducted extensive tours of the tribal tracts of Mandla, Balaghat, and Bastar to draft the Fifth Schedule safeguards.",
   ["F-02-046 (Advisory Committee)", "F-02-047 (FR Sub-Comm)", "F-02-048 (Minorities Sub-Comm)", "F-02-050 (Thakkar Bapa)"]),

  ("SUB-2.6.3", "2.6.3: Minor Committees & Procedural Machinery", "Topic 6: Committee Network & Drafting Committee",
   "Managing the administrative, budgetary, linguistic, and credentials machinery required specialized auxiliary committees.",
   "Minor committees included Finance & Staff (Rajendra Prasad), Credentials (Alladi), House Committee (Pattabhi Sitaramayya), Order of Business (Munshi), and Linguistic Provinces (S.K. Dar).",
   "Maintained smooth legislative administration and resolved thorny pre-constitutional disputes over state boundaries and finances.",
   "The Linguistic Provinces Commission (Dar Commission) was appointed by the President of the Assembly in 1948 and recommended against language-based reorganization at that stage.",
   "Dr. Pattabhi Sitaramayya, who later became Governor of Madhya Pradesh (1952-1957), chaired the House Committee.",
   ["F-02-051 (Rules Comm)", "F-02-052 (States Comm)", "F-02-053 (Steering Comm)"]),

  ("SUB-2.6.4", "2.6.4: Drafting Committee Appointed (29 August 1947) under Dr. B.R. Ambedkar", "Topic 6: Committee Network & Drafting Committee",
   "With individual committee reports and B.N. Rau's draft submitted, the Assembly needed a specialized body to synthesize and frame the final statutory text.",
   "On 29 August 1947, the Assembly passed a resolution appointing a 7-member Drafting Committee; Dr. B.R. Ambedkar was elected Chairman at its first meeting on 30 August.",
   "Entrusted the legal craftsmanship of the Constitution to India's foremost jurist and dalit statesman, guaranteeing social justice at the constitutional core.",
   "The Drafting Committee was appointed on 29 August 1947 (after independence), not at the start of the Assembly in December 1946.",
   "Dr. Ambedkar's legal prowess was recognized across all political factions, receiving enthusiastic support from central Indian leaders.",
   ["F-02-045 (Drafting Committee 29 Aug 1947)", "F-02-054 (Appointment & Rule 41)", "F-02-055 (Ambedkar Chairman)"]),

  ("SUB-2.6.5", "2.6.5: The Seven Drafting Members: Ambedkar, Ayyangar, Iyer, Munshi, Saadulla, Madhava Rau, Krishnamachari", "Topic 6: Committee Network & Drafting Committee",
   "Drafting a comprehensive constitution required sustained legal scrutiny, drafting precision, and balance between executive power and citizen rights.",
   "The seven members were Dr. Ambedkar, N. Gopalaswamy Ayyangar, Alladi Krishnaswamy Iyer, Dr. K.M. Munshi, Syed Mohammad Saadulla, N. Madhava Rau (replacing B.L. Mitter), and T.T. Krishnamachari (replacing D.P. Khaitan).",
   "Due to deaths, illness, and state duties of others, the overwhelming burden of drafting and defending the clauses fell squarely upon Dr. Ambedkar.",
   "Two replacements occurred: N. Madhava Rau replaced B.L. Mitter (ill-health), and T.T. Krishnamachari replaced D.P. Khaitan (died in 1948).",
   "T.T. Krishnamachari publicly acknowledged in the Assembly that out of seven members, one resigned, one died, one was in America, and Ambedkar carried the entire burden.",
   ["F-02-056 (Seven Members List)", "F-02-057 (141 Sittings)"]),

  ("SUB-2.6.6", "2.6.6: Rau's Initial Draft (243 Arts) vs Ambedkar's Published Draft (315 Arts)", "Topic 6: Committee Network & Drafting Committee",
   "The raw material of the Constitution underwent substantial legal expansion and refinement between advisor formulation and committee publication.",
   "B.N. Rau prepared an initial draft in October 1947 with 243 Articles and 13 Schedules. The Drafting Committee scrutinized it over 141 days, publishing the First Draft in February 1948 with 315 Articles and 8 Schedules.",
   "The draft was published and circulated across the country for eight months of public, judicial, and legislative scrutiny before formal introduction.",
   "Rau's draft had 243 Articles; Ambedkar's first published draft had 315 Articles; the final enacted Constitution had 395 Articles.",
   "Copies of the February 1948 Draft Constitution were distributed to bar associations and municipal libraries across Jabalpur, Gwalior, and Indore for feedback.",
   ["F-02-030 (Rau Draft 243 Arts)", "F-02-058 (First Draft Feb 1948 315 Arts)", "F-02-059 (Second Draft Oct 1948)"]),

  # TOPIC 7
  ("SUB-2.7.1", "2.7.1: The Three Readings: Scrutiny of 7,635 Amendments (2,473 Debated)", "Topic 7: Three Readings, Debates & Enactment",
   "Ensuring democratic legitimacy required that every clause be openly debated, challenged, and modified on the floor of the Assembly.",
   "The legislative process followed three formal readings: First Reading (4-9 Nov 1948), Second Reading clause-by-clause (15 Nov 1948 to 17 Oct 1949: 7,635 amendments tabled, 2,473 debated), Third Reading (14-26 Nov 1949).",
   "Demonstrated extraordinary parliamentary thoroughness, forging consensus on federalism, official language, fundamental rights, and emergency powers.",
   "Out of 7,635 amendments tabled, exactly 2,473 were actually debated on the floor of the Assembly.",
   "Seth Govind Das and Hari Singh Gour moved over 50 specific amendments regarding the Hindi language text and federal court appellate jurisdiction.",
   ["F-02-060 (First Reading)", "F-02-061 (Second Reading 7635 Amendments)", "F-02-062 (Third Reading)"]),

  ("SUB-2.7.2", "2.7.2: Ambedkar's Final Speech (25 Nov 1949): Social Democracy & Anarchy Warning", "Topic 7: Three Readings, Debates & Enactment",
   "On the eve of adoption, the chief architect sought to warn the nation of the structural contradictions between political democracy and socio-economic inequality.",
   "On 25 November 1949, Dr. Ambedkar delivered his greatest parliamentary oration, warning against three perils: unconstitutional agitation ('Grammar of Anarchy'), hero-worship ('Bhakti in politics'), and political democracy without social democracy.",
   "Provided the intellectual conscience of the Republic, declaring that on 26 January 1950, India was entering a life of contradictions: equality in politics, but inequality in social and economic life.",
   "Ambedkar's famous phrase 'Grammar of Anarchy' referred to civil disobedience, satyagraha, and non-cooperation once constitutional methods of redress were established.",
   "Ambedkar's speech was widely reported in newspapers across Madhya Bharat and CP & Berar, hailed as a masterpiece of constitutional philosophy.",
   ["F-02-063 (Ambedkar Final Speech 25 Nov 1949)"]),

  ("SUB-2.7.3", "2.7.3: Adoption Date (26 Nov 1949): 284 Signatures on Master Parchment", "Topic 7: Three Readings, Debates & Enactment",
   "Following the completion of the Third Reading, the motion to pass the Constitution was put to vote.",
   "On 26 November 1949, the Assembly adopted, enacted, and gave to themselves the Constitution of India. 284 members out of 299 were physically present and signed the official parchment.",
   "Marked the formal birth of the longest written constitution in human history, containing a Preamble, 395 Articles, and 8 Schedules across 22 Parts.",
   "The Constitution was adopted on 26 November 1949 (celebrated as Constitution Day / Samvidhan Divas), but fully commenced on 26 January 1950.",
   "All delegates from CP & Berar and Central India signed the parchment; their signatures are preserved in the original illuminated manuscript.",
   ["F-02-064 (Adoption 26 Nov 1949)", "F-02-065 (284 Signatures)", "F-02-066 (395 Articles 8 Schedules)"]),

  ("SUB-2.7.4", "2.7.4: Immediate Enforcement: 16 Priority Articles under Article 394", "Topic 7: Three Readings, Debates & Enactment",
   "Certain urgent governance functions (citizenship verification, provisional parliament, and elections) could not wait two months until Republic Day.",
   "Under Article 394, sixteen articles came into force immediately on 26 November 1949: Articles 5, 6, 7, 8, 9 (Citizenship), 60 (Presidential Oath), 324 (Election Commission), 366, 367, 379-380, 388, 391-394.",
   "Enabled immediate screening of partition refugees for citizenship and allowed the Election Commission to commence electoral roll preparation.",
   "The major body of the Constitution (Fundamental Rights, DPSP, Judiciary, Executive) did not come into force on 26 November 1949; only the specified 16 articles did.",
   "The immediate enforcement of citizenship articles was vital for thousands of displaced families arriving in Madhya Pradesh from Sindh and Punjab.",
   ["F-02-068 (16 Articles Enforced 26 Nov 1949)"]),

  ("SUB-2.7.5", "2.7.5: Full Republic Commencement (26 Jan 1950) & Article 395 Repeals", "Topic 7: Three Readings, Debates & Enactment",
   "The nation awaited a historically sacred anniversary to inaugurate the fully sovereign democratic Republic.",
   "On 26 January 1950, the remaining provisions of the Constitution came into effect, commemorating the 1930 Lahore Purna Swaraj declaration. Under Article 395, colonial statutes (GOI Act 1935 and Independence Act 1947) were repealed.",
   "India severed all formal constitutional ties with the British Crown, transforming from a British Dominion into an Independent Sovereign Republic.",
   "Article 395 repealed the 1935 Act and 1947 Independence Act, but explicitly preserved the Abolition of Privy Council Jurisdiction Act 1949.",
   "Grand celebrations were held across Bhopal, Gwalior, Indore, and Jabalpur as the new Republic Constitution came into full effect.",
   ["F-02-069 (Commencement 26 Jan 1950)", "F-02-070 (Purna Swaraj Link)", "F-02-071 (Article 395 Repeals)"]),

  # TOPIC 8
  ("SUB-2.8.1", "2.8.1: Assembly Seal (Elephant) & Executive Staff (Iengar, Mukerjee)", "Topic 8: Symbols, Calligraphy, Criticisms & MP Links",
   "A sovereign constituent institution required its own formal heraldic seal and expert administrative bureaucracy.",
   "The Assembly adopted the Elephant as its official seal. H.V.R. Iengar (ICS) served as Secretary, and S.N. Mukerjee served as Chief Draftsman.",
   "Mukerjee's exceptional drafting skill was personally praised by Dr. Ambedkar for finding legal phrasing that reconciled bitter political differences.",
   "S.N. Mukerjee was Chief Draftsman; B.N. Rau was Constitutional Advisor; Dr. Ambedkar was Drafting Committee Chairman.",
   "H.V.R. Iengar liaised with the provincial governments of Central India to coordinate the integration of princely states.",
   ["F-02-078 (Elephant Seal)", "F-02-079 (Iengar & Mukerjee)"]),

  ("SUB-2.8.2", "2.8.2: Calligraphy & Art: Raizada (Italics), Nandalal Bose, Vaidya (Hindi)", "Topic 8: Symbols, Calligraphy, Criticisms & MP Links",
   "Rather than printing by mechanical press, the founders chose to have the original Constitution calligraphed and illuminated by hand.",
   "Prem Behari Narain Raizada calligraphed the English manuscript in flowing italics. Nandalal Bose and Kala Bhavana artists illuminated each page. Vasant Krishan Vaidya calligraphed the Hindi version.",
   "Created a magnificent national heirloom blending legal precision with 5,000 years of Indian cultural iconography.",
   "Raizada took no money for his work, requesting only to write his name on every page and his grandfather's name on the last page.",
   "Beohar Rammanohar Sinha of Jabalpur, Madhya Pradesh, illuminated and decorated the historic Preamble page and several chapters.",
   ["F-02-080 (Raizada Calligraphy)", "F-02-081 (Shantiniketan Art)", "F-02-082 (Beohar Sinha Jabalpur)", "F-02-083 (Hindi Vaidya)"]),

  ("SUB-2.8.3", "2.8.3: Forensic Examination of 5 Criticisms (Non-Representative, Time, Congress, Lawyers, Hindu Dominance)", "Topic 8: Symbols, Calligraphy, Criticisms & MP Links",
   "Colonial commentators and partisan critics raised five major criticisms against the Constituent Assembly.",
   "Criticisms: Not a Representative Body (limited franchise), Not a Sovereign Body (created by British), Time Consuming (Naziruddin Ahmad 'Drifting Committee'), Congress-Dominated (Granville Austin 'one-party body'), Lawyer-Dominated and Hindu-Dominated (Churchill, Simon).",
   "Refutation: The Assembly rose above limited origins through moral consensus, rigorous clause-by-clause scrutiny (faster than USA 4 months vs 395 articles), and universal adult suffrage enactment.",
   "Naziruddin Ahmad coined the derogatory term 'Drifting Committee' to mock the time taken, which Ambedkar refuted by showing Indian conditions were far more complex than the US.",
   "Leaders from CP & Berar actively defended the Assembly against charges of central over-reach during the federal taxation debates.",
   ["F-02-076 (Time & Cost 2y 11m 18d)"]),

  ("SUB-2.8.4", "2.8.4: Madhya Pradesh Representation: Pt. Ravishankar Shukla, Hari Singh Gour, Frank Anthony & Beohar Rammanohar Sinha (Jabalpur)", "Topic 8: Symbols, Calligraphy, Criticisms & MP Links",
   "The territories comprising modern Madhya Pradesh (Central Provinces & Berar, Madhya Bharat, Vindhya Pradesh, Bhopal) played a distinguished role in constitution-making.",
   "Key figures included Pt. Ravishankar Shukla (provincial autonomy), Dr. Hari Singh Gour (legal reforms), Seth Govind Das (Hindi text), Frank Anthony (Anglo-Indian rights), and artist Beohar Rammanohar Sinha of Jabalpur.",
   "Ensured that central Indian federal, linguistic, educational, and artistic perspectives were permanently woven into the national constitutional fabric.",
   "Beohar Rammanohar Sinha of Jabalpur was the exclusive designer and decorator of the original Preamble page of the Constitution of India.",
   "MPPSC frequently tests Dr. Hari Singh Gour's legal contributions, Seth Govind Das's advocacy for the Devanagari Hindi text, and Frank Anthony's representation from Jabalpur.",
   ["F-02-082 (Beohar Sinha Jabalpur)", "F-02-084 (Article 394A Hindi)", "F-02-085 (MP Representatives)"])
]

for item in topics_data:
  key, title, topic, why, how, outcome, trap, mp_link, facts = item
  
  taxonomy[key] = {
    "title": title,
    "topic": topic,
    "why": why,
    "how": how,
    "outcome": outcome,
    "trap": trap,
    "mp_link": mp_link,
    "facts": facts,
    "narrative": f"Subtopic {title} analyzes the institutional mechanisms and historical catalysts that shaped the Constituent Assembly of India. Guided by canonical records from the Constituent Assembly Debates (CAD), M. Laxmikanth, and Granville Austin, this atom examines how {why.lower()} Through {how.lower()}, the Assembly achieved {outcome.lower()}",
    "options": [
      {"id": "A", "title": "Option A: Structured Analytical Matrix", "desc": "Tabular matrix comparing institutional rules, statutory sources, and exam nuances."},
      {"id": "B", "title": "Option B (Recommended): Matte Pedagogical SVG", "desc": "Calm editorial 3-stage visual stepper (Trigger -> Mechanism -> Outcome) with soft slate, warm amber, and soft sage palette."},
      {"id": "C", "title": "Option C: Spatial / Geographic Radial SVG", "desc": "Spatial network or concentric sphere mapping jurisdictional flows across provincial and national levels."}
    ],
    "selectedOption": "B",
    "textTwin": f"Under {title}, the Constituent Assembly addressed key constitutional challenges: {why} Through the mechanism where {how}, the final constitutional outcome was established: {outcome}",
    "sketch": f"Draw a horizontal 3-box process stepper: Box 1 (Trigger: {why[:35]}...) -> Box 2 (Mechanism: {how[:35]}...) -> Box 3 (Outcome: {outcome[:35]}...). Beneath, add an alert box for Exam Trap.",
    "models": {
      "m3": f"{title.split(':')[1].strip() if ':' in title else title}: {outcome[:90]}",
      "m5": f"Explain the constitutional significance of {title.split(':')[1].strip() if ':' in title else title}. Historical Context: {why[:70]}. Statutory Mechanism: {how[:80]}. Constitutional Impact: {outcome[:80]}.",
      "m11": f"Critically examine {title.split(':')[1].strip() if ':' in title else title} in the context of the making of the Constitution of India. Discuss the historical catalyst ({why[:60]}), analyze the statutory mechanism ({how[:80]}), and evaluate its lasting impact on the democratic architecture of the Indian Republic ({outcome[:80]})."
    }
  }

with open('subjects/polity/01-blueprints/part-01/ch-02/ch-02-full-taxonomy.json', 'w', encoding='utf-8') as f:
    json.dump(taxonomy, f, indent=2)

print(f"Successfully generated ch-02-full-taxonomy.json with {len(taxonomy)} subtopics!")
