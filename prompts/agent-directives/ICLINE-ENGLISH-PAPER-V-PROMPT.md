# Master Implementation Directive: iCline (General English Paper V MPPSC Volume)

**Target AI**: iCline (General English Author & Syntactic Engine)
**Workspace Branch**: `main` / `arena/861081c9-mp`
**Target Artifacts**: General English Modules `00-primer-sentence-anatomy.html` through `10-composition-translation.html` in `english/book/src/`
**Target Quality Bar**: 100% passing `python tools/check_english.py`, `python tools/check_english.py --selftest`, and `python tools/nodash.py`. Strictly zero em-dashes and zero en-dashes.

---

## 0. Universal Invariants and Core Directives

1. **Book-Only Static Scope**:
   - The General English Volume is a static print publication governed by repository invariants.
   - Pure semantic HTML5 with `@media print` CSS. Strictly zero JavaScript, zero dynamic quiz scripts, zero WebGL.
   - All grammatical explanations, tables, and sentence transformation formulas must be static HTML.

2. **Zero-Dash Invariant**:
   - Under no circumstances may an em-dash (Unicode U+2014) or en-dash (Unicode U+2013) appear in any prose, code, or exercises.
   - Use standard ASCII hyphens (`-`), colons (`:`), parentheses, or structured bullet points.

3. **Syntactic and Word Budget Invariants**:
   - **Station Word Budget**: Every station must maintain a concise, high-density word budget strictly between **400 and 650 words** (verified by `tools/check_english.py`).
   - **Sentence Ceiling**: The longest sentence in any station must NEVER exceed **30 words** (verified by `tools/check_english.py`).
   - **No Monolithic Walls**: Every station must use structured tables, rule cards, and formula blocks.

4. **Pedagogical Station Architecture**:
   - Every substantive grammatical station must follow:
     - **Syntactic Rule / Structural Formula** (The underlying linguistic mechanism)
     - **Bilingual Coordinate Contrast** (How English syntax contrasts with Hindi syntax)
     - **Common Aspirant Error** (The specific error made by Hindi-medium students)
     - **MPPSC Exam Trap** (Tricky exceptions tested in Paper V)

---

## 1. Station-by-Station Syllabus Architecture (Stations G00 to G15)

### Station G00: Primer on Sentence Anatomy & Parts of Speech
- **File**: `english/book/src/00-primer-sentence-anatomy.html`
- **Core Focus**: Functional sentence components: Subject, Predicate, Direct Object, Indirect Object, Subject Complement, and Object Complement.
- **Syntactic Rule**: English follows strict **Subject-Verb-Object (SVO)** word order, contrasting fundamentally with Hindi **Subject-Object-Verb (SOV)** syntax.
  - *English*: The Governor (S) signed (V) the ordinance (O).
  - *Hindi*: राज्यपाल ने (S) अध्यादेश (O) पर हस्ताक्षर किए (V).
- **Exam Trap**: Misidentifying the true subject in inverted sentences or sentences beginning with 'There' and 'Here' (e.g. "There *are* three errors in this petition", NOT "There is").

### Station G01: Tense Mechanics & Time Vectors
- **File**: `english/book/src/01-grammar-foundations.html`
- **Core Focus**: Present, Past, and Future aspects (Simple, Continuous, Perfect, Perfect Continuous).
- **Key Formula**:
  - Present Perfect vs Simple Past: Present Perfect connects past action with present time (e.g. "The Commission has submitted its report today"); Simple Past denotes completed action at a specific past point (e.g. "The Commission submitted its report in 2022").
- **Exam Trap**: Using Present Perfect with definite past time markers (e.g. INCORRECT: "He has passed the MPPSC exam last year"; CORRECT: "He passed the MPPSC exam last year").

### Station G02: Passive Voice & Official Bureaucratic Syntax
- **File**: `english/book/src/01-grammar-foundations.html`
- **Core Focus**: Active to Passive transformations in official government notifications and legal statutes.
- **Key Formula**:
  - $S + V + O \implies O + 	ext{be} + V3 + (	ext{by } S)$.
  - In administrative drafting, the agent is frequently omitted to emphasize objectivity (e.g. "The meeting was adjourned sine die", rather than "The Speaker adjourned the meeting").
- **Exam Trap**: Intransitive verbs (verbs that do not take a direct object, such as *arrive*, *happen*, *die*, *disappear*) CANNOT be converted into passive voice.

### Station G03: Direct & Indirect Narration (Reported Speech)
- **File**: `english/book/src/01-grammar-foundations.html`
- **Core Focus**: Reporting verbs, backshift of tenses, pronoun adjustments, and shift of temporal/spatial adverbs.
- **Key Formula**:
  - Reporting verb in Past Tense ($V2$) triggers tense backshift:
    - Simple Present ($V1$) $\implies$ Simple Past ($V2$).
    - Present Continuous ($am/is/are + V	ext{-ing}$) $\implies$ Past Continuous ($was/were + V	ext{-ing}$).
    - Present Perfect ($has/have + V3$) $\implies$ Past Perfect ($had + V3$).
    - Simple Past ($V2$) $\implies$ Past Perfect ($had + V3$).
- **Exam Trap**: No backshift occurs if the reported speech expresses a universal truth, habitual fact, or historical reality (e.g. "The teacher said that the Earth revolves around the Sun").

### Station G04: Subject-Verb Agreement (Syntax Concord)
- **File**: `english/book/src/01-grammar-foundations.html`
- **Core Focus**: Singular and plural concord; compound subjects; collective nouns; correlative conjunctions.
- **Key Formulas**:
  1. *Rule of Proximity*: When subjects are joined by *either...or*, *neither...nor*, *not only...but also*, the verb agrees with the NEAREST subject (e.g. "Neither the Collector nor the Tehsildars were present").
  2. *Parenthetical Connectors*: When subjects are connected by *as well as*, *along with*, *together with*, *in addition to*, *accompanied by*, the verb agrees with the FIRST subject (e.g. "The Chief Minister, along with his cabinet colleagues, has arrived").
  3. *Distributive Pronouns*: *Each*, *Every*, *Either*, *Neither*, *Everyone*, *Somebody* take strictly SINGULAR verbs (e.g. "Each of the candidates was interviewed").

### Station G05: Prepositions & Phrasal Verbs
- **File**: `english/book/src/06-prepositions-phrasal-verbs.html`
- **Core Focus**: Spatial and temporal prepositions; prepositions of agency; high-frequency phrasal verbs.
- **Spatial Preposition Vectors**:
  - *In* (Enclosed static space) vs *Into* (Dynamic motion toward the interior).
  - *On* (Surface contact) vs *Onto* (Dynamic movement to a surface).
  - *Between* (Two distinct entities) vs *Among* (More than two entities).
- **Temporal Vectors**:
  - *Since* (Specific starting point in time: since Monday, since 1947).
  - *For* (Duration of time: for three hours, for five years).
- **Phrasal Verbs in Governance**:
  - *Call off*: To cancel an official meeting or strike.
  - *Bring about*: To cause a social or policy change.
  - *Look into*: To investigate an administrative grievance.
  - *Put up with*: To tolerate adverse conditions.
  - *Carry out*: To execute an administrative order.

### Station G06: Articles, Determiners & Modifiers
- **File**: `english/book/src/07-articles-determiners-modifiers.html`
- **Core Focus**: Indefinite articles (*a*, *an*) based on initial phonetic sound; Definite article (*the*); Quantifiers (*few*, *a few*, *little*, *a little*).
- **Phonemic Rule for Indefinite Articles**:
  - Use *an* before vowel SOUNDS, not merely vowel letters:
    - *an MLA* (/em-el-ay/ - initial vowel sound /e/).
    - *an honest officer* (silent 'h', initial vowel sound /o/).
    - *a university* (initial consonant glide /j/).
    - *a one-rupee note* (initial consonant sound /w/).
- **Quantifier Matrix**:
  - *Few* (Countable plural, negative meaning: almost none).
  - *A Few* (Countable plural, positive meaning: a small number).
  - *Little* (Uncountable singular, negative meaning: almost none).
  - *A Little* (Uncountable singular, positive meaning: a small quantity).

### Stations G07 to G09: Sentence Correction & Error Spotting
- **File**: `english/book/src/08-sentence-correction.html`
- **Core Focus**: Spotting errors across five recurring examination categories:
  1. *Dangling Modifiers*: A modifying participle phrase must modify the immediately following subject (e.g. INCORRECT: "Walking along the road, a truck hit him"; CORRECT: "While he was walking along the road, a truck hit him").
  2. *Parallel Structure*: Items in a series or comparison must share identical grammatical form (e.g. "The Collector prefers inspecting schools to attending meetings").
  3. *Conditional Clauses*:
     - Zero Conditional (Universal truth): If + Present Simple, Present Simple.
     - First Conditional (Probable future): If + Present Simple, will + V1.
     - Second Conditional (Hypothetical present): If + Past Simple, would + V1.
     - Third Conditional (Unfulfilled past): If + Past Perfect ($had + V3$), would have + V3.
  4. *Redundancy & Tautology*: Avoid duplicate phrases (e.g. "return back" $\implies$ "return"; "revert back" $\implies$ "revert"; "mutual agreement" $\implies$ "agreement").
  5. *Comparative Degree Traps*: Avoid double comparatives (e.g. INCORRECT: "more faster"; CORRECT: "faster"). Use *to* (not *than*) with Latin adjectives: *senior*, *junior*, *superior*, *inferior*, *prior*.

### Stations G10 to G12: Vocabulary, Idioms & Comprehension
- **File**: `english/book/src/09-vocabulary-comprehension.html`
- **Core Focus**: Administrative vocabulary, high-frequency antonyms/synonyms, Latin legal maxims, and reading comprehension paragraph analysis.
- **Latin Legal Maxims**:
  - *De Facto*: In practice, whether by right or not.
  - *De Jure*: According to rightful law.
  - *Ultra Vires*: Beyond legal power or statutory authority.
  - *Sine Qua Non*: An indispensable, essential condition.
  - *Modus Operandi*: Method of operation or procedure.
  - *Status Quo*: The existing state of affairs.
- **Reading Comprehension Strategy**:
  - Skimming for central thesis and author tone.
  - Scanning for factual coordinates (dates, numbers, names).
  - Contextual inference of vocabulary words.

### Stations G13 to G15: Composition & Translation (Bilingual Formulas)
- **File**: `english/book/src/10-composition-translation.html`
- **Core Focus**: Official translation between English and Hindi (10 marks English-to-Hindi, 10 marks Hindi-to-English).
- **Core Translation Rules**:
  1. Translate the MEANING and administrative idiom, not literal word-for-word translation.
  2. Maintain official register: Use canonical standard terminology (e.g. translate 'Quorum' as 'गणपूर्ति', NOT 'संख्या').
  3. Preserve passive voice conventions in official notifications.

---

## 2. Comprehensive 100-Question MPPSC Paper V Practice Test

### Section A: Tenses and Verb Concord (Questions 1 to 20)

1. **Question**: Correct the sentence: "The committee have decided to submit its report next week."
   - **Correction**: "The committee has decided to submit its report next week."
   - **Grammatical Rule**: The collective noun 'committee' functions as a single unified entity (indicated by the singular pronoun 'its'), requiring a singular verb 'has'.

2. **Question**: Correct the sentence: "Neither the Secretary nor the Joint Secretaries was present at the meeting."
   - **Correction**: "Neither the Secretary nor the Joint Secretaries were present at the meeting."
   - **Grammatical Rule**: In subjects joined by 'neither...nor', the verb agrees with the closer subject ('Joint Secretaries' is plural).

3. **Question**: Correct the sentence: "He is living in Bhopal since five years."
   - **Correction**: "He has been living in Bhopal for five years."
   - **Grammatical Rule**: Present continuous cannot be used with a time duration; use Present Perfect Continuous with 'for' (duration).

4. **Question**: Correct the sentence: "When the Chief Minister entered the hall, everyone stood up and greet him."
   - **Correction**: "When the Chief Minister entered the hall, everyone stood up and greeted him."
   - **Grammatical Rule**: Parallelism of past tense verbs in a completed narrative sequence ('entered', 'stood', 'greeted').

5. **Question**: Correct the sentence: "Bread and butter are the staple breakfast of millions."
   - **Correction**: "Bread and butter is the staple breakfast of millions."
   - **Grammatical Rule**: When two nouns joined by 'and' express a single idea or compound entity, the verb is singular.

6. **Question**: Fill in the blank: "If the government ______ (implement) the policy earlier, the crisis would have been averted."
   - **Answer**: "had implemented"
   - **Grammatical Rule**: Third conditional past unfulfilled action requires 'had + V3' in the If-clause corresponding to 'would have + V3' in the main clause.

7. **Question**: Correct the sentence: "Ten thousand rupees are a large sum for a daily wage laborer."
   - **Correction**: "Ten thousand rupees is a large sum for a daily wage laborer."
   - **Grammatical Rule**: Specific sums of money, distances, or periods of time considered as a single unit take a singular verb.

8. **Question**: Correct the sentence: "The number of applicants have increased sharply this year."
   - **Correction**: "The number of applicants has increased sharply this year."
   - **Grammatical Rule**: 'The number of' takes a singular verb; 'A number of' takes a plural verb.

9. **Question**: Correct the sentence: "The Tehsildar as well as his clerks was suspended for negligence."
   - **Correction**: Sentence is ALREADY CORRECT.
   - **Grammatical Rule**: When connected by 'as well as', the verb agrees with the primary subject ('The Tehsildar', singular).

10. **Question**: Fill in the blank: "She speaks as if she ______ (know) all the secret government files."
    - **Answer**: "knew" (or "were to know")
    - **Grammatical Rule**: Hypothetical unreal condition after 'as if' requires subjunctive past tense.

### Section B: Prepositions and Phrasal Verbs (Questions 21 to 40)

21. **Question**: Fill in the blank: "The candidate was disqualified ______ appearing in the examination."
    - **Answer**: "from"
    - **Grammatical Rule**: The verb 'disqualify' takes the preposition 'from' followed by a gerund (-ing).

22. **Question**: Correct the sentence: "The inquiry committee is consisting of five senior magistrates."
    - **Correction**: "The inquiry committee consists of five senior magistrates."
    - **Grammatical Rule**: 'Consist' is a stative verb not used in continuous aspect; 'consist' takes 'of' (unlike 'comprise', which takes NO preposition).

23. **Question**: Fill in the blank: "The High Court ordered the municipal corporation to dispose ______ the solid waste immediately."
    - **Answer**: "of"
    - **Grammatical Rule**: 'Dispose' takes the single preposition 'of' (NOT 'off').

24. **Question**: Correct the sentence: "He died from cholera while serving in the rural clinic."
    - **Correction**: "He died of cholera while serving in the rural clinic."
    - **Grammatical Rule**: Die 'of' a specific disease (cholera, cancer); die 'from' an external cause (thirst, wound, exhaustion).

25. **Question**: Fill in the blank: "The police inspector succeeded in breaking ______ the illicit liquor syndicate."
    - **Answer**: "up"
    - **Grammatical Rule**: Phrasal verb 'break up' means to dismantle or disperse an illegal organization.

26. **Question**: Fill in the blank: "The striking doctors agreed to call ______ the agitation after negotiations."
    - **Answer**: "off"
    - **Grammatical Rule**: Phrasal verb 'call off' means to cancel or terminate an event or strike.

27. **Question**: Correct the sentence: "The Deputy Collector entered into the conference hall quietly."
    - **Correction**: "The Deputy Collector entered the conference hall quietly."
    - **Grammatical Rule**: When entering a physical place, 'enter' takes NO preposition (use 'enter into' only for agreements, negotiations, or discussions).

28. **Question**: Fill in the blank: "The State Election Commission insisted ______ conducting the panchayat elections on time."
    - **Answer**: "on"
    - **Grammatical Rule**: The verb 'insist' takes the preposition 'on' followed by a gerund.

29. **Question**: Fill in the blank: "The accused was acquitted ______ all charges by the Sessions Court."
    - **Answer**: "of"
    - **Grammatical Rule**: 'Acquit' takes the preposition 'of'.

30. **Question**: Fill in the blank: "The village council presided ______ the dispute regarding water sharing."
    - **Answer**: "over"
    - **Grammatical Rule**: 'Preside' takes the preposition 'over'.

### Section C: Active to Passive Transformation (Questions 41 to 60)

41. **Question**: Convert to Passive: "The Governor has promulgated a new ordinance on land acquisition."
    - **Answer**: "A new ordinance on land acquisition has been promulgated by the Governor."
    - **Formula**: $O + has/have + been + V3 + by + S$.

42. **Question**: Convert to Passive: "The police were interrogating the suspects throughout the night."
    - **Answer**: "The suspects were being interrogated by the police throughout the night."
    - **Formula**: $O + was/were + being + V3 + by + S$.

43. **Question**: Convert to Passive: "You must submit the annual property return before 31 January."
    - **Answer**: "The annual property return must be submitted before 31 January."
    - **Formula**: $O + modal + be + V3$.

44. **Question**: Convert to Passive: "Who drafted this constitutional amendment bill?"
    - **Answer**: "By whom was this constitutional amendment bill drafted?"
    - **Formula**: By whom + was/were + O + V3?

45. **Question**: Convert to Passive: "The State Cabinet approved the industrial policy yesterday."
    - **Answer**: "The industrial policy was approved by the State Cabinet yesterday."
    - **Formula**: $O + was + V3 + by + S$.

46. **Question**: Convert to Active: "The building was inspected by the Sub-Divisional Magistrate."
    - **Answer**: "The Sub-Divisional Magistrate inspected the building."

47. **Question**: Convert to Passive: "Please maintain absolute silence inside the courtroom."
    - **Answer**: "You are requested to maintain absolute silence inside the courtroom."

48. **Question**: Convert to Passive: "The authorities are repairing the national highway."
    - **Answer**: "The national highway is being repaired by the authorities."

49. **Question**: Convert to Passive: "The Chief Minister will inaugurate the tribal museum next week."
    - **Answer**: "The tribal museum will be inaugurated by the Chief Minister next week."

50. **Question**: Convert to Passive: "No one can question the integrity of the judge."
    - **Answer**: "The integrity of the judge cannot be questioned."

### Section D: Direct and Indirect Speech (Questions 61 to 80)

61. **Question**: Convert to Indirect: "The Magistrate said to the witness, 'Do you recognize the accused?'"
    - **Answer**: "The Magistrate asked the witness whether he recognized the accused."

62. **Question**: Convert to Indirect: "The Collector said, 'We must complete the census enumeration by Friday.'"
    - **Answer**: "The Collector said that they had to complete the census enumeration by Friday."

63. **Question**: Convert to Indirect: "The officer said to his subordinate, 'Submit the revenue records immediately.'"
    - **Answer**: "The officer ordered his subordinate to submit the revenue records immediately."

64. **Question**: Convert to Indirect: "The candidate said, 'Alas! I have missed the deadline for online submission.'"
    - **Answer**: "The candidate exclaimed with sorrow that he had missed the deadline for online submission."

65. **Question**: Convert to Indirect: "The teacher said, 'Water boils at 100 degrees Celsius.'"
    - **Answer**: "The teacher said that water boils at 100 degrees Celsius."
    - **Rule**: Universal scientific truth; zero backshift of tense.

### Section E: Official Translation (Questions 81 to 100)

#### Translate from Hindi to English (Questions 81 to 90):
81. **Hindi**: "विधान सभा की बैठक कल प्रातः ग्यारह बजे तक के लिए स्थगित कर दी गई।"
    - **English**: "The sitting of the Legislative Assembly was adjourned until eleven o'clock tomorrow morning."
82. **Hindi**: "उच्च न्यायालय ने राज्य सरकार को चार सप्ताह के भीतर अपना उत्तर दाखिल करने का निर्देश दिया।"
    - **English**: "The High Court directed the State Government to file its reply within four weeks."
83. **Hindi**: "प्रत्येक नागरिक का यह कर्तव्य है कि वह संविधान के आदर्शों और संस्थाओं का आदर करे।"
    - **English**: "It is the duty of every citizen to abide by the Constitution and respect its ideals and institutions."
84. **Hindi**: "राज्यपाल ने मंत्रिपरिषद की अनुशंसा पर नए बजट सत्र को आहूत किया।"
    - **English**: "The Governor summoned the new budget session on the recommendation of the Council of Ministers."
85. **Hindi**: "पंचायतों में महिलाओं के लिए पचास प्रतिशत पद आरक्षित किए गए हैं।"
    - **English**: "Fifty percent of the seats have been reserved for women in the Panchayats."

#### Translate from English to Hindi (Questions 91 to 100):
91. **English**: "The Governor acts on the aid and advice of the Council of Ministers except in matters where he is required to exercise his discretion."
    - **Hindi**: "राज्यपाल उन मामलों को छोड़कर जहां उन्हें अपने विवेकाधिकार का प्रयोग करना आवश्यक है, मंत्रिपरिषद की सहायता और सलाह पर कार्य करते हैं।"
92. **English**: "No tax shall be levied or collected except by authority of law under Article 265."
    - **Hindi**: "अनुच्छेद 265 के तहत विधि के प्राधिकार के बिना कोई कर न तो अधिरोपित किया जाएगा और न ही संगृहीत किया जाएगा।"
93. **English**: "The Public Accounts Committee examines the audit reports of the Comptroller and Auditor General of India."
    - **Hindi**: "लोक लेखा समिति भारत के नियंत्रक एवं महालेखापरीक्षक के लेखापरीक्षा प्रतिवेदनों की जांच करती है।"
94. **English**: "The fundamental rights guaranteed under the Constitution are subject to reasonable restrictions."
    - **Hindi**: "संविधान के तहत प्रत्याभूत मौलिक अधिकार युक्तियुक्त प्रतिबंधों के अधीन हैं।"
95. **English**: "The District Magistrate is responsible for the maintenance of law and order in the district."
    - **Hindi**: "जिला दंडाधिकारी जिले में विधि एवं व्यवस्था बनाए रखने के लिए उत्तरदायी होते हैं।"

---

---

## 4. 100 High-Frequency One-Word Substitutions for MPPSC Paper V

| S.No. | One-Word Substitution | English Definition | Canonical Hindi Meaning |
|---|---|---|---|
| 1 | Abdication | Voluntary renunciation of royal throne or high office | सिंहासन त्याग / पद त्याग |
| 2 | Affiliation | Official connection or attachment to an organization | संबद्धता |
| 3 | Affidavit | Written statement confirmed by oath for use as evidence | शपथ पत्र / हलफनामा |
| 4 | Alimony | Financial support paid by a spouse after legal separation | निर्वाह व्यय / गुजारा भत्ता |
| 5 | Altruist | Person with unselfish concern for welfare of others | परोपकारी |
| 6 | Ambiguous | Having more than one possible meaning; unclear | अस्पष्ट / द्वयर्थी |
| 7 | Amnesty | Official general pardon granted to political offenders | आम माफी / राजक्षमा |
| 8 | Anarchist | Person who advocates the abolition of all government | अराजकतावादी |
| 9 | Anonymous | Bearing no name or identity of the author | गुमनाम / अज्ञात |
| 10 | Antecedent | Preceding circumstances, event, or ancestral record | पूर्ववृत्त / पूर्वगामी |
| 11 | Arbitrator | Impartial person chosen to settle an official dispute | मध्यस्थ / पंच |
| 12 | Armistice | Agreement made by opposing sides to suspend fighting | युद्धविराम |
| 13 | Autonomous | Having freedom of self-governance and internal control | स्वायत्त |
| 14 | Belligerent | Nation or person actively engaged in armed conflict | युद्धरत / लड़ाकू |
| 15 | Bureaucracy | Government administered through departmental officials | नौकरशाही / अधिकारीतंत्र |
| 16 | Calligraphy | The art of beautiful decorative handwriting | सुलेखन |
| 17 | Cannibal | Person or animal that eats the flesh of its own species | नरभक्षी |
| 18 | Chronological | Arranged in the order of occurrence in time | कालानुक्रमिक |
| 19 | Circumlocution | Use of unnecessarily many words to express an idea | शब्दबाहुल्य / घुमावदार बात |
| 20 | Coalition | Temporary alliance of political parties for governance | गठबंधन |
| 21 | Cognizable | Offense for which police may arrest without warrant | संज्ञेय अपराध |
| 22 | Collaborator | Person who works jointly on an activity or project | सहयोगी / सहकर्मी |
| 23 | Colleague | Person with whom one works in a profession or office | सहकर्मी |
| 24 | Contemporary | Belonging to or occurring in the same period of time | समकालीन |
| 25 | Convalescent | Person recovering health after an illness or operation | स्वास्थ्यलाभ करने वाला |
| 26 | Criterion | Standard by which something is judged or evaluated | मानदंड / कसौटी |
| 27 | Demagogue | Political leader seeking support by appealing to desires | जनोत्तेजक नेता |
| 28 | Democracy | Government of the people, by the people, for the people | लोकतंत्र / प्रजातंत्र |
| 29 | Deponent | Person who makes a formal sworn statement under oath | शपथकर्ता / गवाह |
| 30 | Deterrent | Thing that discourages someone from doing an offense | निवारक |
| 31 | Diligent | Showing persistent care and effort in duties | परिश्रमी / कर्तव्यनिष्ठ |
| 32 | Discretionary | Involving judgment and freedom of personal choice | विवेकाधीन |
| 33 | Emigrant | Person who leaves their own country to settle abroad | देशत्यागी / उत्प्रवासी |
| 34 | Epilogue | Concluding section at the end of a book or play | उपसंहार |
| 35 | Epitaph | Inscription on a tombstone commemorating the deceased | समाधि-लेख |
| 36 | Equestrian | Relating to horse riding and equestrian sports | घुड़सवार |
| 37 | Ex-officio | By virtue of holding another office or official status | पदेन |
| 38 | Exemplary | Serving as a desirable model or deterrent warning | अनुकरणीय / उदाहरणात्मक |
| 39 | Exonerate | Officially absolve someone from blame or criminal fault | दोषमुक्त करना |
| 40 | Extempore | Spoken or done without preparation or rehearsal | तात्कालिक / आशु |
| 41 | Fatalist | Person who believes that all events are predetermined | भाग्यवादी |
| 42 | Feasible | Capable of being done or achieved easily and smoothly | साध्य / व्यवहार्य |
| 43 | Fratricide | The act of killing one's own brother | भ्रातृघात |
| 44 | Genocide | Deliberate killing of a large national or ethnic group | जनसंहार |
| 45 | Gregarious | Fond of company; living in flocks or communities | झुंड में रहने वाला / मिलनसार |
| 46 | Honorary | Conferred as an honor without payment or salary | अवैतनिक / मानद |
| 47 | Hypocrite | Person who acts in contradiction to stated beliefs | ढोंगी / पाखंडी |
| 48 | Illegible | Not clear enough to be read; unreadable handwriting | अपठनीय |
| 49 | Illicit | Forbidden by law, rules, or societal custom | अवैध / गैरकानूनी |
| 50 | Impeachment | Formal accusation of treason or high crime against head | महाभियोग |
| 51 | Impunity | Exemption from punishment or loss resulting from action | दंडमुक्ति |
| 52 | Inalienable | Unable to be taken away or transferred from possessor | अहस्तांतरणीय / अविच्छेद्य |
| 53 | Incompatible | Incapable of existing together in harmony | असंगत |
| 54 | Incorrigible | Incapable of being corrected, reformed, or improved | असंशोधनीय / ढीठ |
| 55 | Indemnity | Security against financial loss, damage, or liability | क्षतिपूर्ति / हर्जाना |
| 56 | Indispensable | Absolutely necessary or essential to an operation | अनिवार्य / अपरिहार्य |
| 57 | Infallible | Incapable of making mistakes or being wrong | अचूक / दोषरहित |
| 58 | Insolvency | Inability to pay one's debts as they mature | दिवालियापन |
| 59 | Intermediary | Person who acts as a mediator between two parties | मध्यस्थ / बिचौलिया |
| 60 | Jurisdiction | Official power to make legal decisions and judgments | क्षेत्राधिकार |
| 61 | Judiciary | The system of courts that interprets and applies law | न्यायपालिका |
| 62 | Juvenile | Relating to young persons who have not reached majority | किशोर |
| 63 | Kleptomania | Irresistible recurrent urge to steal items | चोरी करने की उन्मादी बीमारी |
| 64 | Legislation | Laws considered collectively or the process of lawmaking | विधान / कानून |
| 65 | Legitimate | Conforming to the law or to acceptable rules | वैध / न्यायोचित |
| 66 | Linguistic | Relating to language or the systematic study of language | भाषाई |
| 67 | Maladministration | Inefficient, dishonest, or corrupt public management | कुप्रशासन |
| 68 | Mandatory | Required by law or statutory rules; compulsory | अनिवार्य |
| 69 | Manifesto | Public declaration of political intentions and policies | घोषणापत्र |
| 70 | Matricide | The act of killing one's own mother | मातृघात |
| 71 | Memorandum | Note or record made for future official use | ज्ञापन |
| 72 | Monopoly | Exclusive control of the supply or trade in a commodity | एकाधिकार |
| 73 | Municipality | City or town that has corporate status and local self-rule | नगर पालिका |
| 74 | Negligence | Failure to take reasonable proper care in doing duties | उपेक्षा / लापरवाही |
| 75 | Nepotism | Favoritism shown to relatives in appointments | भाई-भतीजावाद |
| 76 | Notary | Public official authorized to certify legal documents | नोटरी / दस्तावेज प्रमाणीक्षक |
| 77 | Novice | Person who is new to and inexperienced in a trade | नौसिखिया |
| 78 | Null and Void | Having no legal force or validity; completely invalid | अमान्य / प्रभावहीन |
| 79 | Obsolete | No longer produced or used; out of modern date | अप्रचलित |
| 80 | Oligarchy | Small group of people having control of a country | कुलीनतंत्र / अल्पतंत्र |
| 81 | Omniscient | Knowing everything; possessing infinite knowledge | सर्वज्ञ |
| 82 | Omnipotent | Having unlimited power; able to do anything | सर्वशक्तिमान |
| 83 | Ordinance | Authoritative decree or statutory temporary law | अध्यादेश |
| 84 | Panacea | Remedy for all diseases or universal solution | रामबाण औषधि |
| 85 | Patricide | The act of killing one's own father | पितृघात |
| 86 | Perjury | The offense of willfully telling an untruth under oath | झूठी गवाही / शपथभंग |
| 87 | Philanthropist | Person who seeks to promote the welfare of humanity | मानव-हितैषी |
| 88 | Plagiarism | The practice of taking someone else's work as one's own | साहित्यिक चोरी |
| 89 | Plebiscite | Direct democratic vote of all members on a policy | जनमत संग्रह |
| 90 | Posthumous | Awarded, occurring, or born after the death of origin | मरणोपरांत |
| 91 | Precedent | Earlier event or judicial decision serving as guide | न्यायिक दृष्टांत / नजीर |
| 92 | Prerogative | Right or privilege exclusive to a particular individual | परमाधिकार / विशेषाधिकार |
| 93 | Protocol | Official system of rules governing diplomatic affairs | शिष्टाचार / प्रोटोकॉल |
| 94 | Quorum | Minimum number of members required to transact business | गणपूर्ति |
| 95 | Reciprocal | Given, felt, or done in return; mutually binding | पारस्परिक |
| 96 | Redundancy | State of being no longer needed; superfluous repetition | निरर्थक पुनरावृत्ति |
| 97 | Referendum | General vote by electorate on a single political issue | जनमत |
| 98 | Sanction | Official permission or approval for an action | स्वीकृति / संस्वीकृति |
| 99 | Sovereign | Possessing supreme, independent authority and power | संप्रभु |
| 100 | Unanimous | Fully in agreement; holding identical opinions | सर्वसम्मत |

---

## 5. 50 Essential Administrative Idioms & Phrasal Verbs

| S.No. | Idiom / Phrasal Verb | Administrative Meaning | Official Context Sentence |
|---|---|---|---|
| 1 | Above board | Legitimate, honest, and transparent | The procurement tender was conducted in an entirely above board manner. |
| 2 | Across the board | Applying equally to all categories or ranks | The state government announced an across the board salary increment. |
| 3 | Acid test | A decisive trial that proves true value or validity | The forthcoming election is the acid test of the ruling party's policies. |
| 4 | At loggerheads | In violent dispute or persistent disagreement | The department heads are at loggerheads over budget allocations. |
| 5 | At stake | At risk of being won or lost; in jeopardy | The credibility of the civil administration is at stake in this inquiry. |
| 6 | Back down | To withdraw a formal demand or retreat from a stance | The department refused to back down in the face of political pressure. |
| 7 | Bail out | To rescue an enterprise from financial collapse | The state exchequer had to bail out the cooperative bank. |
| 8 | Bear out | To confirm or support the truth of a claim | The official audit figures bear out the allegations of financial leakage. |
| 9 | Behind closed doors | In complete secrecy, without public scrutiny | The crucial cabinet decision was negotiated behind closed doors. |
| 10 | Bite the bullet | To face a difficult or unpleasant situation with courage | The government must bite the bullet and rationalize farm power subsidies. |
| 11 | Bone of contention | A subject or issue over which there is continuing dispute | Sharing river waters remains a chronic bone of contention between states. |
| 12 | Bottom line | The decisive, final crucial outcome or cost factor | The bottom line is that the infrastructure project must finish on time. |
| 13 | Break the ice | To relieve tension and initiate formal negotiations | The mediation team managed to break the ice with the tribal elders. |
| 14 | Bring to light | To discover and disclose hidden facts publicly | The vigilance inquiry brought to light systemic financial irregularities. |
| 15 | By and large | On the whole; generally speaking | By and large, the panchayat elections were conducted peacefully. |
| 16 | By leaps and bounds | Progressing with extraordinary speed and success | Agricultural output in Madhya Pradesh has grown by leaps and bounds. |
| 17 | Call for | To require, demand, or make necessary an action | The prevailing flood situation calls for immediate disaster mobilization. |
| 18 | Call upon | To officially invite or summon someone to perform duty | The Governor called upon the single largest party to form the ministry. |
| 19 | Clear the decks | To remove obstructions and prepare for immediate action | The cabinet meeting cleared the decks for the new industrial policy. |
| 20 | Come to a standstill | To stop completely; total cessation of activity | Rail transport came to a standstill following the landslide in the ghat. |
| 21 | Cut red tape | To eliminate unnecessary bureaucratic paperwork | The Invest MP portal was designed to cut red tape for new entrepreneurs. |
| 22 | Fall flat | To fail completely to produce the intended result | The strike called by the employees union fell flat due to lack of support. |
| 23 | Go through the roof | To increase suddenly to an extreme, unmanageable level | Onion and tomato retail prices went through the roof during the monsoon. |
| 24 | Hand in glove | In close, collusive, and illicit cooperation | The corrupt revenue clerk was acting hand in glove with illegal encroachers. |
| 25 | In camera | In private, excluding members of the public and press | The judicial inquiry into the sensitive communal incident was held in camera. |
| 26 | In black and white | In written or printed form; documented officially | The Collector demanded an explanation from the Chief Medical Officer in black and white. |
| 27 | In lieu of | In place of; as a designated substitute for | Compensatory land was allotted to the displaced villagers in lieu of cash. |
| 28 | In toto | Entirely; considered as a unified whole | The State Cabinet accepted the Pay Commission recommendations in toto. |
| 29 | Iron out | To resolve minor remaining problems through discussion | The senior secretaries met to iron out differences over the draft bill. |
| 30 | Keep in the dark | To withhold vital information deliberately from someone | The public was kept in the dark regarding the impending water cutoff. |
| 31 | Leave no stone unturned | To make every conceivable effort to achieve an objective | The police left no stone unturned to apprehend the absconding criminal. |
| 32 | Null and void | Having zero legal force or constitutional validity | The high court declared the arbitrary land acquisition order null and void. |
| 33 | Off the record | Not intended for public quotation or official publication | The spokesperson clarified the policy background strictly off the record. |
| 34 | On the spur of the moment | Acted upon suddenly on impulse without prior thought | The magistrate refused to pass orders on the spur of the moment. |
| 35 | Pass the buck | To shift responsibility or blame to another department | Officials should resolve public grievances instead of passing the buck. |
| 36 | Pay lip service | To express approval verbally without taking practical action | Paying lip service to environmental conservation will not save forests. |
| 37 | Pro rata | Calculated proportionally according to an exact share | Compensation funds were distributed among the farmers on a pro rata basis. |
| 38 | Put on the back burner | To postpone or give lower priority to an issue | The urban expansion master plan was put on the back burner during drought. |
| 39 | Run into rough weather | To encounter sudden unforeseen difficulties or resistance | The controversial tenancy amendment bill ran into rough weather in the house. |
| 40 | Set the ball rolling | To start an official activity or policy process moving | The inauguration of the solar plant set the ball rolling for clean energy. |
| 41 | Stand in good stead | To prove extremely useful, beneficial, or advantageous | His administrative experience stood him in good stead during the crisis. |
| 42 | Steer clear of | To avoid deliberately someone or something hazardous | Public servants must steer clear of partisan political controversies. |
| 43 | Storm in a teacup | Great outrage or excitement over a trivial matter | The minor clerical discrepancy proved to be merely a storm in a teacup. |
| 44 | Take into account | To consider specific relevant circumstances in deciding | The selection board took into account the candidate's sports record. |
| 45 | Take the bull by the horns | To confront a dangerous challenge directly and boldly | The District Collector took the bull by the horns to dismantle the mafia. |
| 46 | Through thick and thin | Supporting faithfully under all circumstances, good or bad | The loyal officers stood by the administration through thick and thin. |
| 47 | Tip of the iceberg | Small evident part of a much larger concealed problem | The detected bank fraud was merely the tip of the iceberg. |
| 48 | Turn a deaf ear | To refuse deliberately to listen to complaints or advice | The department turned a deaf ear to repeated warnings about bridge safety. |
| 49 | Up to the mark | Meeting the required standard of quality or performance | The contractor's road construction work was not up to the mark. |
| 50 | With a pinch of salt | To accept a statement with skepticism or reservations | Unverified social media rumors should always be taken with a pinch of salt. |

---

## 6. Model Reading Comprehension Passage & Critical Analysis

### Reading Passage (Administrative Register):
Read the following passage carefully and answer the questions that follow:

> "The true test of a constitutional democracy does not lie merely in the periodic conduct of free and fair elections, indispensable though they are. It lies in the day-to-day accountability of the executive branch to the elected legislature, and the unyielding independence of the judiciary in preserving the fundamental rights of every individual citizen, however marginal. In recent decades, the expanding administrative state has witnessed a structural shift in the locus of decision-making. As complex technical domains, from environmental protection to financial market surveillance, outstrip the specialized competencies of traditional parliamentary committees, rule-making authority has been increasingly delegated to statutory regulatory commissions. 
> 
> This delegation, while technically inevitable, raises profound constitutional questions regarding the doctrine of separation of powers. When unelected regulatory tribunals are empowered to draft subordinate legislation, investigate compliance, and adjudicate violations under a single institutional roof, the classical Montesquieuan division of powers begins to blur. Therefore, the preservation of the rule of law requires two non-negotiable safeguards: first, strict adherence to the principles of natural justice within administrative tribunals, ensuring that no party is condemned unheard; and second, the unfettered availability of judicial review before the High Courts and the Supreme Court under Articles 226 and 32. To insulate administrative tribunals from judicial scrutiny would be to erect an executive imperium within the constitutional republic, transforming the citizen from a sovereign rights-holder into an administrative subject."

### Analytical Questions and Model Answers:

1. **Question**: According to the author, what constitutes the true test of a constitutional democracy beyond periodic elections?
   - **Model Answer**: The true test lies in the daily accountability of the executive to the elected legislature and the independent judiciary's role in defending every citizen's fundamental rights.

2. **Question**: Why has legislative rule-making authority been increasingly delegated to statutory regulatory commissions?
   - **Model Answer**: Because technical and specialized domains (such as environmental governance and financial surveillance) exceed the technical competencies of traditional parliamentary committees.

3. **Question**: What constitutional hazard arises when administrative bodies combine legislative, executive, and judicial functions?
   - **Model Answer**: It blurs the classical Montesquieuan separation of powers, creating an institutional concentration where the same body drafts rules, investigates breaches, and passes judgment.

4. **Question**: What are the two non-negotiable safeguards proposed by the author to preserve the rule of law?
   - **Model Answer**: The two safeguards are: (1) strict adherence to natural justice ensuring fair hearing (*audi alteram partem*), and (2) unhindered judicial review by High Courts and Supreme Court under Articles 226 and 32.

5. **Question**: What is the danger of insulating administrative tribunals from judicial review?
   - **Model Answer**: It risks creating an unchecked executive empire, demoting sovereign constitutional citizens into mere subjects of administrative whim.

---

## 7. Official Rules for Précis Writing & Gazette Translation

### 7.1 Five Inviolable Principles of Précis Writing:
1. **One-Third Length Rule**: The précis must strictly comprise approximately one-third of the total word count of the original passage.
2. **Third-Person Objective Perspective**: Always write the précis in the third person and past/objective tense; never use first-person pronouns (*I*, *we*, *you*).
3. **Own Words Requirement**: Express the central thesis and supporting arguments in your own vocabulary; copying verbatim sentences from the original text results in heavy negative marking.
4. **Appropriate Title**: Provide a concise, assertive title capturing the central theme of the passage (usually 2 to 5 words).
5. **No External Information**: Do not introduce outside facts, personal opinions, or extraneous commentary not found in the original passage.

---

---

## 9. 100 High-Yield Synonym & Antonym Pairs for MPPSC Paper V

### 9.1 Top 50 Administrative Synonyms

| S.No. | Headword | Primary Synonyms | Context Sentence in Governance |
|---|---|---|---|
| 1 | Abdicate | Renounce, resign, vacate | The king decided to abdicate the throne in favor of his son. |
| 2 | Abolish | Annul, eradicate, repeal | Parliament voted to abolish the obsolete colonial statute. |
| 3 | Abrogate | Repeal, revoke, annul | The presidential order served to abrogate the temporary provisions. |
| 4 | Acquitted | Exonerated, absolved, cleared | The official was acquitted of all charges by the high court. |
| 5 | Adhere | Comply, conform, follow | Public servants must adhere strictly to the civil service conduct rules. |
| 6 | Adjudicate | Judge, arbitrate, determine | A special tribunal was appointed to adjudicate the inter-state water dispute. |
| 7 | Adverse | Unfavorable, hostile, disadvantageous | Drought conditions had an adverse effect on rabi crop yields. |
| 8 | Allocate | Distribute, apportion, assign | The Finance Ministry agreed to allocate additional funds for rural roads. |
| 9 | Ambiguous | Equivocal, vague, obscure | The statutory drafting was ambiguous and required judicial interpretation. |
| 10 | Amend | Alter, modify, revise | The state assembly voted to amend the municipal governance legislation. |
| 11 | Apprehend | Arrest, detain, capture | The police moved swiftly to apprehend the absconding financial offender. |
| 12 | Arbitrary | Capricious, discretionary, despotic | Article 14 protects citizens against arbitrary state executive action. |
| 13 | Assess | Evaluate, estimate, appraise | The revenue department will assess crop damages following unseasonal rains. |
| 14 | Augment | Increase, expand, supplement | The municipal corporation sought to augment its own-tax revenue collection. |
| 15 | Authentic | Genuine, bona fide, valid | The applicant submitted authentic certificates verified by the gazetted officer. |
| 16 | Ban | Prohibit, bar, interdict | The district administration imposed a ban on open plastic burning. |
| 17 | Benchmark | Criterion, standard, gauge | The NITI Aayog index serves as a performance benchmark for aspirational blocks. |
| 18 | Bias | Partiality, prejudice, predilection | The inquiry officer must conduct proceedings without personal bias. |
| 19 | Coerce | Compel, force, constrain | Colonial landlords used physical intimidation to coerce tenant farmers. |
| 20 | Cognizance | Awareness, notice, jurisdiction | The Supreme Court took judicial cognizance of environmental degradation in Chambal. |
| 21 | Competent | Qualified, proficient, capable | Only a competent administrative authority may issue statutory orders. |
| 22 | Concur | Agree, accord, coincide | All members of the selection committee concurred with the chairperson's decision. |
| 23 | Condone | Overlook, excuse, forgive | The examination board refused to condone delays in document submission. |
| 24 | Confiscate | Seize, impound, expropriate | Forest officers were authorized to confiscate illegally transported timber. |
| 25 | Consent | Agreement, assent, permission | PESA mandates the prior consent of Gram Sabhas for local mineral leases. |
| 26 | Curtail | Restrict, diminish, reduce | Fiscal stress forced the department to curtail non-essential operational travel. |
| 27 | Custody | Detention, care, guardianship | The magistrate remanded the accused to judicial custody for two weeks. |
| 28 | Defer | Postpone, delay, adjourn | The cabinet decided to defer the decision pending financial committee review. |
| 29 | Deficit | Shortfall, deficiency, shortage | The state budget successfully reduced the fiscal deficit to sustainable limits. |
| 30 | Delegate | Entrust, assign, depute | The District Collector may delegate administrative powers to subordinate magistrates. |
| 31 | Deliberate | Intentional, calculated, conscious | The clerk made a deliberate error in the land registration ledger. |
| 32 | Demarcate | Delimit, mark, separate | Revenue inspectors were directed to demarcate village panchayat grazing commons. |
| 33 | Deter | Discourage, impede, inhibit | Stringent penalties under the new criminal codes deter corruption. |
| 34 | Discrepancy | Inconsistency, disparity, mismatch | The audit team uncovered a serious discrepancy between receipts and expenditures. |
| 35 | Disseminate | Distribute, circulate, broadcast | The extension department used mobile messaging to disseminate weather advisories. |
| 36 | Drastic | Severe, radical, extreme | Floods forced the administration to take drastic evacuation measures. |
| 37 | Elaborate | Detailed, comprehensive, intricate | The technical agency submitted an elaborate blueprint for the river canal link. |
| 38 | Eligible | Qualified, suitable, entitled | Only candidates meeting age criteria are eligible for the competitive examination. |
| 39 | Empower | Authorize, entitle, sanction | The 73rd Amendment serves to empower grassroots rural democratic bodies. |
| 40 | Enforce | Execute, implement, administer | Police must enforce traffic regulations without fear or political favor. |
| 41 | Equitable | Fair, impartial, unbiased | Devolution formulas aim at the equitable distribution of central tax resources. |
| 42 | Essential | Indispensable, vital, crucial | Piped drinking water supply is essential for public health security. |
| 43 | Expedite | Accelerate, hasten, speed up | The Chief Secretary directed departments to expedite file clearances. |
| 44 | Explicit | Clear, unambiguous, categorical | The tender document contains explicit guidelines regarding technical qualification. |
| 45 | Flaw | Defect, error, imperfection | A legal flaw in the notification rendered the administrative order invalid. |
| 46 | Foster | Promote, cultivate, encourage | NITI Aayog's competitive indices foster peer-to-peer learning between states. |
| 47 | Grievance | Complaint, objection, resentment | The CM Helpline was established to ensure swift grievance redressal for citizens. |
| 48 | Impasse | Deadlock, stalemate, standstill | Bilateral talks reached an impasse over sharing river water allocations. |
| 49 | Inception | Beginning, commencement, origin | The solar energy corporation has shown strong profitability since its inception. |
| 50 | Incur | Sustain, experience, contract | The state exchequer will incur substantial expenditure on the new canal works. |

### 9.2 Top 50 Administrative Antonyms

| S.No. | Headword | Primary Antonyms | Context Sentence in Governance |
|---|---|---|---|
| 51 | Transparent | Opaque, secretive, concealed | Public procurement procedures must be transparent, not opaque. |
| 52 | Statutory | Non-statutory, customary, informal | The Finance Commission is a statutory body, whereas NITI Aayog is non-statutory. |
| 53 | Genuine | Spurious, fake, counterfeit | The treasury officer detected spurious revenue stamps among genuine receipts. |
| 54 | Compulsory | Optional, voluntary, discretionary | Registration of births is compulsory, while voting remains voluntary. |
| 55 | Valid | Null, invalid, void | The court declared the unconstitutional ordinance null and void. |
| 56 | Lenient | Stringent, severe, rigorous | The magistrate took a stringent view rather than a lenient approach to illegal mining. |
| 57 | Affirmative | Negative, dissenting, contradictory | The speaker received an affirmative response from the treasury benches. |
| 58 | Permanent | Temporary, ad-hoc, provisional | The government replaced temporary contracts with permanent cadre appointments. |
| 59 | Explicit | Implicit, implied, covert | The legislative provision was explicit rather than merely implicit. |
| 60 | Sovereign | Dependent, subordinate, vassal | India emerged as a fully sovereign republic, shaking off subordinate colonial status. |
| 61 | Rigid | Flexible, adaptable, elastic | The Indian Constitution is characterized by a balance of rigid and flexible amendment rules. |
| 62 | Coherent | Incoherent, disjointed, chaotic | The urban master plan presented a coherent strategy for public transport. |
| 63 | Autonomous | Controlled, subservient, dependent | Universities should function as autonomous centers of learning, free from control. |
| 64 | Hostile | Friendly, amicable, cooperative | The border patrol de-escalated hostile confrontations through amicable talks. |
| 65 | Rational | Irrational, arbitrary, capricious | Administrative decisions must be supported by rational and objective justification. |
| 66 | Adequate | Inadequate, deficient, meager | Budgetary allocations for tribal education proved inadequate to meet infrastructure demands. |
| 67 | Capable | Incompetent, inept, incapable | The department replaced the incompetent agency with a capable contractor. |
| 68 | Deteriorate | Ameliorate, improve, enhance | Timely medical intervention prevented the patient's condition from deteriorating. |
| 69 | Equitable | Inequitable, unfair, skewed | Unequal land ownership created an inequitable agrarian social structure. |
| 70 | Prohibit | Permit, allow, authorize | The municipal bye-laws prohibit unauthorized street vending on pedestrian footpaths. |
| 71 | Reversible | Irreversible, permanent, irrevocable | Climate degradation causes irreversible loss of biological diversity. |
| 72 | Voluntary | Involuntary, forced, mandatory | Forest clearance cannot be granted on the basis of involuntary tribal consent. |
| 73 | Vulnerable | Secure, fortified, protected | Piped water connections make drought-prone villages less vulnerable to water distress. |
| 74 | Authentic | Fabricated, bogus, forged | The audit team uncovered fabricated invoices submitted for road maintenance. |
| 75 | Beneficial | Detrimental, harmful, injurious | Excessive pesticide application has detrimental long-term effects on soil fertility. |
| 76 | Diligent | Negligent, lax, careless | The officer was penalized for negligent handling of confidential election records. |
| 77 | Disclose | Conceal, suppress, withhold | Civil servants must not conceal conflicts of interest in procurement matters. |
| 78 | Prudent | Reckless, improvident, rash | The finance department followed a prudent debt management policy. |
| 79 | Rescind | Ratify, endorse, validate | The governor chose to ratify the executive decision rather than rescind it. |
| 80 | Static | Dynamic, evolving, fluid | Demographic policy must respond to dynamic population changes, not static data. |
| 81 | Tangible | Intangible, abstract, elusive | Better roads provide tangible evidence of state capital expenditure. |
| 82 | Uniform | Heterogeneous, diverse, varied | A uniform policy was introduced across heterogeneous agricultural agro-climatic zones. |
| 83 | Subordinate | Superior, paramount, sovereign | The state law remained subordinate to central parliamentary legislation. |
| 84 | Solvent | Insolvent, bankrupt, defaulting | Prompt asset resolution under IBC restored defaulting firms to solvent status. |
| 85 | Legitimate | Illegitimate, unlawful, spurious | The civil court protected the legitimate inheritance rights of the daughter. |
| 86 | Frugal | Extravagant, profligate, lavish | Public funds should be expended with frugal care, avoiding extravagant ceremonies. |
| 87 | Impartial | Biased, partisan, prejudiced | Judges must maintain strictly impartial conduct throughout judicial proceedings. |
| 88 | Lucrative | Unprofitable, unviable, losing | The public transport corporation closed down chronically unprofitable rural routes. |
| 89 | Restrictive | Permissive, liberal, broad | The high court adopted a broad interpretation instead of a restrictive reading. |
| 90 | Scarcity | Abundance, surplus, excess | Surplus agricultural output replaced chronic famine scarcity post-Green Revolution. |
| 91 | Coercive | Consensual, voluntary, persuasive | The state deployed persuasive public campaigns rather than coercive police actions. |
| 92 | Redundant | Indispensable, essential, necessary | Obsolete clerical ledgers became redundant after digital portal rollouts. |
| 93 | Sporadic | Continuous, constant, chronic | Intermittent sporadic power cuts were replaced by continuous 24-hour supply. |
| 94 | Vulnerable | Resilient, robust, hardy | Climate resilient seeds withstand drought and unseasonal hail storms. |
| 95 | Extravagant | Austere, modest, economical | The department adopted austere spending guidelines to conserve budgetary funds. |
| 96 | Clandestine | Overt, open, public | Overt border patrols successfully suppressed clandestine cross-border smuggling. |
| 97 | Ambiguous | Categorical, unambiguous, definite | The Supreme Court issued a categorical ruling leaving zero room for doubt. |
| 98 | Belligerent | Peaceful, pacifist, non-violent | The tribal council maintained peaceful negotiations with state authorities. |
| 99 | Capricious | Steadfast, predictable, constant | The regulatory commission followed predictable tariff principles, not capricious whims. |
| 100 | Detrimental | Conducive, favorable, helpful | A peaceful law and order environment is conducive to new industrial investment. |

---

## 10. Official Drafting: Formats of Administrative Documents

### 10.1 Demi-Official (D.O.) Letter Format
- Used for official correspondence between officers of equal or nearly equal rank to draw personal attention to urgent matters.
- Structure:
  - Government of Madhya Pradesh crest and department name (Top Center).
  - Name and designation of the sender (Top Left).
  - D.O. Letter Number and Date (Top Right).
  - Personal Salutation: "Dear Shri [Surname] / Dear [First Name]" (Left).
  - Subject matter drafted in first-person polite tone (*I shall be grateful if you could personally look into...*).
  - Complimentary Close: "With warm regards, Yours sincerely" (Right).
  - Name, designation, and official address of the recipient (Bottom Left).

### 10.2 Official Gazette Notification Format
- Formal statutory instruments promulgated under an Act or constitutional provision.
- Structure:
  - Header: "MADHYA PRADESH GAZETTE (EXTRAORDINARY) PUBLISHED BY AUTHORITY".
  - Issuing Department and Secretariat reference number.
  - Preamble clause citing statutory power: *"In exercise of the powers conferred by Section ... of the ... Act, the Governor of Madhya Pradesh hereby makes the following rules, namely:..."*
  - Numbered rules and sub-rules.
  - Signature block: *"By order and in the name of the Governor of Madhya Pradesh, [Name], Principal Secretary to Government."*

---

---

## 11. 50 Canonical Proverbs with Hindi Equivalents & Usage

| S.No. | English Proverb | Canonical Hindi Equivalent | Context Usage in Essay & Translation |
|---|---|---|---|
| 1 | A bird in hand is worth two in the bush. | नौ नकद न तेरह उधार। | The state government accepted the central grant immediately, knowing that a bird in hand is worth two in the bush. |
| 2 | Action speaks louder than words. | कथनी से करनी भली। | Mere election speeches will not convince voters; actions speak louder than words. |
| 3 | All that glitters is not gold. | हर चमकने वाली चीज सोना नहीं होती। | Unregulated financial schemes often deceive gullible citizens; all that glitters is not gold. |
| 4 | As you sow, so shall you reap. | जैसी करनी वैसी भरनी। | Corrupt officials eventually face criminal prosecution; as you sow, so shall you reap. |
| 5 | Barking dogs seldom bite. | जो गरजते हैं वे बरसते नहीं। | The opposition's hollow threats failed to deter the reform; barking dogs seldom bite. |
| 6 | Better late than never. | देर आए दुरुस्त आए। | Parliament finally passed the comprehensive women reservation bill; better late than never. |
| 7 | Birds of a feather flock together. | चोर-चोर मौसेरे भाई। | The corrupt contractors formed a collusive cartel; birds of a feather flock together. |
| 8 | Blood is thicker than water. | अपना सो अपना, पराया सो पराया। | Tribal communities display deep kinship solidarity during crises; blood is thicker than water. |
| 9 | Cleanliness is next to godliness. | स्वच्छता ईश्वर की भक्ति के समान है। | Indore's seven-year clean city record proves that cleanliness is next to godliness. |
| 10 | Cut your coat according to your cloth. | जितनी चादर हो उतने ही पैर पसारो। | Fiscal prudence demands that states cut their coat according to their cloth, avoiding unmanageable public debt. |
| 11 | Do not cry over spilled milk. | अब पछताए होत क्या जब चिड़िया चुग गई खेत। | Once the budget deadline has expired, there is no point crying over spilled milk. |
| 12 | Every cloud has a silver lining. | हर अंधेरी रात के बाद सवेरा होता है। | Economic downturns stimulate structural reforms; every cloud has a silver lining. |
| 13 | Fortune favors the bold. | हिम्मत-ए-मर्दां तो मदद-ए-खुदा। | Young rural entrepreneurs succeeding in food processing prove that fortune favors the bold. |
| 14 | Honesty is the best policy. | ईमानदारी सबसे अच्छी नीति है। | In public civil service, honesty is the best policy to earn public trust and respect. |
| 15 | Hope for the best, prepare for the worst. | अच्छे की आशा रखो, बुरे के लिए तैयार रहो। | Disaster management authorities must hope for the best and prepare for the worst during monsoon floods. |
| 16 | It takes two to make a quarrel. | एक हाथ से ताली नहीं बजती। | Inter-state river disputes persist because both riparian states refuse to yield; it takes two to make a quarrel. |
| 17 | Make hay while the sun shines. | बहती गंगा में हाथ धोना। | Progressive farmers installed solar irrigation pumps under subsidies; make hay while the sun shines. |
| 18 | Necessity is the mother of invention. | आवश्यकता आविष्कार की जननी है। | Water scarcity in Bundelkhand prompted indigenous drip innovations; necessity is the mother of invention. |
| 19 | No pain, no gain. | बिना सेवा मेवा नहीं मिलता। | Achieving fiscal consolidation requires difficult subsidy rationalization; no pain, no gain. |
| 20 | Out of the frying pan into the fire. | आसमान से गिरा खजूर में अटका। | Borrowing from private moneylenders to repay cooperative bank loans is jumping out of the frying pan into the fire. |
| 21 | Practice makes a man perfect. | करत-करत अभ्यास के जड़मति होत सुजान। | Regular answer writing practice for MPPSC Mains ensures success; practice makes a man perfect. |
| 22 | Prevention is better than cure. | इलाज से परहेज बेहतर है। | Immunization campaigns in tribal belts prove that prevention is better than cure. |
| 23 | Rome was not built in a day. | हथेली पर सरसों नहीं जमती। | Overhauling public school infrastructure takes persistent years; Rome was not built in a day. |
| 24 | Strike while the iron is hot. | अवसर का पूरा लाभ उठाना। | The state launched industrial promotion incentives during the global summit; strike while the iron is hot. |
| 25 | The pen is mightier than the sword. | कलम की ताकत तलवार से अधिक होती है। | Right to Information empowers common citizens against bureaucratic arbitrariness; the pen is mightier than the sword. |
| 26 | Too many cooks spoil the broth. | बहुत जोगी मठ उजाड़। | Overlapping regulatory agencies paralyzed project clearances; too many cooks spoil the broth. |
| 27 | Unity is strength. | एकता में ही बल है। | Small farmers forming Farmer Producer Organizations (FPOs) demonstrated that unity is strength. |
| 28 | Where there is a will, there is a way. | जहां चाह वहां राह। | Despite extreme poverty, she cleared the state civil services; where there is a will, there is a way. |
| 29 | You cannot judge a book by its cover. | सूरत देख कर सीरत का अंदाजा नहीं लगाया जा सकता। | A humble public petitioner may possess deep constitutional wisdom; you cannot judge a book by its cover. |
| 30 | A rolling stone gathers no moss. | धोबी का कुत्ता न घर का न घाट का। | Frequent transfers between departments prevent officers from specializing; a rolling stone gathers no moss. |
| 31 | A stitch in time saves nine. | समय पर किया गया छोटा उपाय बड़ी मुसीबत टाल देता है। | Repairing embankment breaches before the monsoon saved villages from flooding; a stitch in time saves nine. |
| 32 | All is well that ends well. | अंत भला तो सब भला। | The prolonged boundary dispute was resolved peacefully by mutual treaty; all is well that ends well. |
| 33 | An idle mind is the devil's workshop. | खाली दिमाग शैतान का घर। | Skilling rural youth prevents anti-social delinquency; an idle mind is the devil's workshop. |
| 34 | Beauty is in the eye of the beholder. | देखने वाले की नजर में खूबसूरती होती है। | Architectural appreciation of Khajuraho sculptures varies widely; beauty is in the eye of the beholder. |
| 35 | Beggars cannot be choosers. | दान की बछिया के दांत नहीं देखे जाते। | States dependent on central discretionary grants must accept statutory conditions; beggars cannot be choosers. |
| 36 | Better safe than sorry. | सावधानी में ही सुरक्षा है। | Mandatory audio-video recording of crime scenes under BNSS ensures that investigators are better safe than sorry. |
| 37 | Charity begins at home. | पहले अपना घर देखो फिर बाहर। | Local resource mobilization must precede central grant demands; charity begins at home. |
| 38 | Discretion is the better part of valor. | समझदारी ही सच्ची बहादुरी है। | The police officer avoided firing into the agitated crowd, knowing that discretion is the better part of valor. |
| 39 | Distance lends enchantment to the view. | दूर के ढोल सुहावने लगते हैं। | Urban life appears attractive to rural migrants until reality bites; distance lends enchantment to the view. |
| 40 | Early to bed and early to rise makes a man healthy, wealthy, and wise. | समय पर सोना और समय पर जागना इंसान को स्वस्थ और बुद्धिमान बनाता है। | Disciplined habits are indispensable for competitive examination aspirants. |
| 41 | Give someone an inch and they will take a mile. | उंगली पकड़ कर पहुंचा पकड़ना। | The administration cannot tolerate illegal encroachments, for give an inch and they will take a mile. |
| 42 | God helps those who help themselves. | भगवान भी उन्हीं की मदद करता है जो अपनी मदद खुद करते हैं। | Self-help groups succeed because rural women take collective charge; God helps those who help themselves. |
| 43 | Look before you leap. | बिना विचारे जो करे सो पाछे पछताए। | Financial departments must assess long-term revenue impacts before announcing new subsidies; look before you leap. |
| 44 | Many a slip between the cup and the lip. | दिल्ली अभी दूर है। | Passing a legislative bill is only half the battle; there is many a slip between the cup and the lip before rules are notified. |
| 45 | Misfortunes never come singly. | मुसीबत कभी अकेले नहीं आती। | The agricultural sector suffered drought followed immediately by unseasonal hailstorms; misfortunes never come singly. |
| 46 | Pride goes before a fall. | घमंड का सिर हमेशा नीचा होता है। | The autocratic ruler was overthrown in the mass election; pride goes before a fall. |
| 47 | Silence is golden. | मौन रहना सबसे उत्तम है। | In sensitive diplomatic negotiations, mature officials understand that speech is silver, silence is golden. |
| 48 | The squeaky wheel gets the grease. | जो रोता है वही पाता है। | Active civil society groups successfully secured budget allocations; the squeaky wheel gets the grease. |
| 49 | When in Rome, do as the Romans do. | जैसा देश वैसा भेष। | Civil servants posted in tribal areas must respect local customs and traditions; when in Rome, do as the Romans do. |
| 50 | Zeal without knowledge is a runaway horse. | बिना ज्ञान का उत्साह विनाशकारी होता है। | Administrative enthusiasm without statutory knowledge leads to procedural blunders; zeal without knowledge is a runaway horse. |

---

## 12. 50 Administrative Confusing Words & Homophones Matrix

| S.No. | Word Pair | Conceptual Distinction | Model Sentences in Administration |
|---|---|---|---|
| 1 | Council / Counsel | Council = Governing body; Counsel = Advice or legal attorney | The Legislative Council debated the bill, guided by the legal counsel of the Advocate General. |
| 2 | Statutory / Statuary | Statutory = Created by statute/law; Statuary = Relating to statues | The State Human Rights Commission is a statutory body, not a constitutional one. |
| 3 | Affect / Effect | Affect = Verb (to influence); Effect = Noun (outcome or result) | Inflation severely affects low-income families; the fiscal deficit had a detrimental effect on prices. |
| 4 | Elicit / Illicit | Elicit = To evoke or draw out; Illicit = Illegal or unauthorized | The police officer sought to elicit truthful testimony regarding the illicit timber trade. |
| 5 | Censor / Censure | Censor = To suppress content; Censure = Formal vote of reprimand | The opposition moved a motion of censure against the minister; the board voted to censor the film. |
| 6 | Eminent / Imminent | Eminent = Distinguished, famous; Imminent = About to happen immediately | The eminent jurist warned that a flood crisis in the low-lying villages was imminent. |
| 7 | Principal / Principle | Principal = Chief, head officer; Principle = Fundamental truth or rule | The Principal Secretary issued directives upholding the principle of natural justice. |
| 8 | Compliment / Complement | Compliment = Praise; Complement = Thing that completes another | The Governor complimented the police; digital portals complement physical administrative offices. |
| 9 | Prescribe / Proscribe | Prescribe = To mandate or recommend; Proscribe = To outlaw or ban | The medical council prescribes treatment protocols; statutory rules proscribe political strikes. |
| 10 | Judicious / Judicial | Judicious = Prudent, sensible; Judicial = Relating to courts of law | The Collector made a judicious allocation of drought funds pending judicial review. |

---

## 13. Full Length Official Translation Practice Passages (Paper V Exemplars)

### Passage 1: English to Hindi (Administrative Governance)
- **English Source**:
  > "The State Government has notified comprehensive guidelines under the Public Services Guarantee Act to ensure time-bound delivery of essential citizen services. In the event of an unjustified delay on the part of the designated public servant, a daily penalty shall be imposed on the defaulting officer, which shall be deducted from his salary and paid as compensation to the aggrieved applicant. This statutory mechanism eliminates administrative discretion and reinforces institutional accountability at the grassroots level."
- **Model Hindi Translation**:
  > "राज्य सरकार ने आवश्यक नागरिक सेवाओं की समयबद्ध प्रदायगी सुनिश्चित करने के लिए लोक सेवा गारंटी अधिनियम के तहत व्यापक दिशानिर्देश अधिसूचित किए हैं। नामनिर्दिष्ट लोक सेवक की ओर से अकारण विलंब की स्थिति में, दोषी अधिकारी पर दैनिक शास्ति (जुर्माना) अधिरोपित की जाएगी, जिसे उसके वेतन से काटकर पीड़ित आवेदक को क्षतिपूर्ति के रूप में प्रदान किया जाएगा। यह सांविधिक व्यवस्था प्रशासनिक विवेकाधिकार को समाप्त करती है और जमीनी स्तर पर संस्थागत जवाबदेही को सुदृढ़ करती है।"

### Passage 2: Hindi to English (Economic & Fiscal Policy)
- **Hindi Source**:
  > "मध्य प्रदेश सरकार ने वित्तीय वर्ष 2024-25 के लिए तीन लाख पैंसठ हजार करोड़ रुपये से अधिक का बजट प्रस्तुत किया है। इस बजट में बुनियादी ढांचे के विकास, कृषि उत्पादकता और महिला सशक्तिकरण को सर्वोच्च प्राथमिकता दी गई है। राज्य सरकार ने राजकोषीय उत्तरदायित्व और बजट प्रबंधन अधिनियम के तहत निर्धारित सीमाओं के भीतर राजकोषीय घाटे को नियंत्रित रखने का संकल्प दोहराया है। उल्लेखनीय है कि इस बजट में जनता पर कोई नया कर नहीं लगाया गया है।"
- **Model English Translation**:
  > "The Government of Madhya Pradesh has presented a budget exceeding three lakh sixty-five thousand crore rupees for the financial year 2024-25. In this budget, the highest priority has been accorded to infrastructure development, agricultural productivity, and women empowerment. The State Government has reiterated its resolve to keep the fiscal deficit contained within the limits stipulated under the Fiscal Responsibility and Budget Management Act. Notably, no new taxes have been levied on the public in this budget."

---

### 12.1 Additional 40 Confusing Word Pairs (Pairs 11 to 50)

| S.No. | Word Pair | Conceptual Distinction | Model Sentences in Administration |
|---|---|---|---|
| 11 | Adapt / Adopt / Adept | Adapt = adjust; Adopt = take up legally; Adept = skilled | The state had to adapt its policies; the municipality adopted new bye-laws; he is adept in drafting. |
| 12 | Advice / Advise | Advice = Noun (counsel); Advise = Verb (to recommend) | The legal department gave valuable advice; the Advocate General advised the cabinet on the bill. |
| 13 | Allusion / Illusion | Allusion = indirect reference; Illusion = false perception | The speech contained an allusion to the 1857 Revolt; absolute poverty elimination is not an illusion. |
| 14 | Appraise / Apprise | Appraise = assess value; Apprise = inform officially | The committee will appraise project costs; the secretary apprised the minister of the flood situation. |
| 15 | Assent / Ascent | Assent = official agreement; Ascent = upward climb | The President gave his assent to the statute; the team completed the steep ascent to Dhupgarh peak. |
| 16 | Canvas / Canvass | Canvas = coarse heavy cloth; Canvass = seek political votes | Tents were constructed of waterproof canvas; political candidates canvassed the rural constituency. |
| 17 | Cession / Session | Cession = surrender of territory; Session = official meeting | The treaty involved the cession of border territory; the winter session of Vidhan Sabha concluded. |
| 18 | Complacent / Complaisant | Complacent = smug, self-satisfied; Complaisant = overly polite | The administration must not become complacent about flood risks; the complaisant officer agreed readily. |
| 19 | Continuous / Continual | Continuous = unbroken without pause; Continual = repeated with pauses | Unbroken continuous electricity supply; the department faced continual interruptions during the storm. |
| 20 | Credible / Creditable | Credible = believable; Creditable = praiseworthy | The intelligence report was deemed credible; the disaster rescue team performed a creditable operation. |
| 21 | Defuse / Diffuse | Defuse = deactivate threat; Diffuse = spread widely | The magistrate acted quickly to defuse communal tensions; the gas cloud diffused across the city. |
| 22 | Discreet / Discrete | Discreet = prudent, tactful; Discrete = separate, distinct | Civil servants must be discreet with confidential data; the project was subdivided into discrete phases. |
| 23 | Dual / Duel | Dual = double; Duel = combat between two | The officer held dual charges as collector and commissioner; the two leaders engaged in a verbal duel. |
| 24 | Elicit / Illicit | Elicit = draw out; Illicit = illegal, prohibited | The interrogator failed to elicit information regarding illicit firearms smuggling. |
| 25 | Eligible / Illegible | Eligible = qualified; Illegible = unreadable | Only Indian citizens are eligible for the exam; the doctor wrote an illegible prescription. |
| 26 | Foreword / Forward | Foreword = preface to a book; Forward = onward, ahead | The Chief Justice penned the foreword to the legal text; the government moved forward with land reform. |
| 27 | Lose / Loose | Lose = be deprived of; Loose = not tight, unbound | Do not lose patience during competitive tests; loose cables on the construction site posed danger. |
| 28 | Stationary / Stationery | Stationary = not moving; Stationery = writing materials | The survey vehicle remained stationary; the office ordered official paper stationery. |
| 29 | Waiver / Waver | Waiver = voluntary relinquishment of right; Waver = hesitate | The bank announced a farm loan interest waiver; the determined officer did not waver in his duty. |
| 30 | Censure / Sensor | Censure = official reprimand; Sensor = electronic detector | The assembly passed a motion of censure; smoke sensors detected the fire in the secretariat. |
| 31 | Descent / Dissent | Descent = downward movement; Dissent = disagreement | The mountain road featured a steep descent; Justice Khanna authored a historic dissent. |
| 32 | Coarse / Course | Coarse = rough, unrefined; Course = path of action | The contractor used coarse sand; the administration took a lawful course of action. |
| 33 | Eminent / Immanent | Eminent = distinguished; Immanent = inherent, pervasive | An eminent constitutional scholar; human dignity is immanent in democratic values. |
| 34 | Formally / Formerly | Formally = officially, properly; Formerly = in the past | The rules were formally notified in the gazette; the district was formerly part of Rewa. |
| 35 | Ingenious / Ingenuous | Ingenious = clever, inventive; Ingenuous = innocent, naive | An ingenious low-cost irrigation device; the ingenuous villagers trusted the fraud agent. |
| 36 | Judicial / Judicious | Judicial = related to courts; Judicious = showing sound judgment | Judicial review is part of the basic structure; the magistrate made a judicious decision. |
| 37 | Official / Officious | Official = authorized; Officious = domineering, meddlesome | An official government gazette; citizens resented the officious conduct of the junior clerk. |
| 38 | Perspective / Prospective | Perspective = point of view; Prospective = expected future | A historical perspective on tribal rights; prospective bidders attended the pre-tender conference. |
| 39 | Precede / Proceed | Precede = come before; Proceed = move forward | Proper notice must precede eviction orders; the inquiry committee proceeded to the site. |
| 40 | Sole / Soul | Sole = single, exclusive; Soul = spiritual essence | The collector is the sole revenue authority; liberty is the soul of constitutional democracy. |

---

## 15. Additional Model Translation Passages (Passages 3 to 5)

### Passage 3: English to Hindi (Environmental & Wildlife Conservation)
- **English Source**:
  > "Project Tiger was launched in India in 1973 with the primary objective of ensuring a viable population of tigers for scientific, economic, aesthetic, and ecological values. Madhya Pradesh has successfully reclaimed its proud status as the 'Tiger State of India', recording 785 wild tigers in the latest national census. The preservation of apex predators requires the inviolate protection of core breeding habitats and the scientific management of buffer zones to minimize human-wildlife conflict."
- **Model Hindi Translation**:
  > "वैज्ञानिक, आर्थिक, सौंदर्यपरक और पारिस्थितिक मूल्यों के लिए बाघों की एक जीवनक्षम आबादी सुनिश्चित करने के प्राथमिक उद्देश्य के साथ भारत में वर्ष 1973 में 'प्रोजेक्ट टाइगर' शुरू किया गया था। मध्य प्रदेश ने नवीनतम राष्ट्रीय गणना में 785 जंगली बाघ दर्ज करते हुए 'टाइगर स्टेट ऑफ इंडिया' के रूप में अपनी गौरवपूर्ण स्थिति को सफलतापूर्वक पुनः प्राप्त कर लिया है। शीर्ष शिकारियों के संरक्षण के लिए मुख्य प्रजनन पर्यावासों के अक्षुण्ण संरक्षण और मानव-वन्यजीव संघर्ष को न्यूनतम करने के लिए बफर क्षेत्रों के वैज्ञानिक प्रबंधन की आवश्यकता होती है।"

### Passage 4: Hindi to English (Panchayati Raj & Rural Self-Governance)
- **Hindi Source**:
  > "संविधान के 73वें संशोधन अधिनियम ने भारत में त्रि-स्तरीय पंचायती राज व्यवस्था की स्थापना करके लोकतांत्रिक विकेंद्रीकरण को एक नया आयाम दिया। ग्राम सभा को इस व्यवस्था की आधारशिला बनाया गया है, जहां ग्रामीण नागरिक विकास योजनाओं के क्रियान्वयन की प्रत्यक्ष समीक्षा कर सकते हैं। मध्य प्रदेश में पंचायती राज संस्थाओं में महिलाओं के लिए पचास प्रतिशत आरक्षण लागू किया गया है, जिसने ग्रामीण नेतृत्व में ऐतिहासिक सामाजिक परिवर्तन को गति प्रदान की है।"
- **Model English Translation**:
  > "The 73rd Constitutional Amendment Act imparted a new dimension to democratic decentralization by establishing a three-tier Panchayati Raj system in India. The Gram Sabha has been made the cornerstone of this system, where rural citizens can directly review the implementation of development schemes. In Madhya Pradesh, fifty percent reservation has been implemented for women in Panchayati Raj institutions, which has catalyzed historic social transformation in rural leadership."

### Passage 5: English to Hindi (Judicial Independence & Basic Structure)
- **English Source**:
  > "The doctrine of separation of powers, though not explicitly mentioned in the text of the Constitution of India in an absolute sense, constitutes an unalterable part of its basic structure. An independent judiciary with the power of judicial review acts as a bulwark against executive excesses and legislative arbitrariness. The Supreme Court has repeatedly affirmed that neither Parliament nor the state legislatures can enact any law that abrogates the core constitutional guarantees of liberty, equality, and natural justice."
- **Model Hindi Translation**:
  > "शक्ति पृथक्करण का सिद्धांत, यद्यपि पूर्ण अर्थ में भारत के संविधान के पाठ में स्पष्ट रूप से उल्लिखित नहीं है, फिर भी इसकी मूल संरचना का एक अपरिवर्तनीय हिस्सा है। न्यायिक समीक्षा की शक्ति से संपन्न एक स्वतंत्र न्यायपालिका कार्यपालिका की ज्यादतियों और विधायी मनमानेपन के विरुद्ध एक सुरक्षा दीवार के रूप में कार्य करती है। सर्वोच्च न्यायालय ने बार-बार यह पुष्टि की है कि न तो संसद और न ही राज्य विधानमंडल ऐसा कोई कानून बना सकते हैं जो स्वतंत्रता, समानता और प्राकृतिक न्याय की मूल संवैधानिक गारंटियों को समाप्त करता हो।"

---

---

## 16. 50 Essential Phrasal Verbs with Hindi Meanings & Usage

| S.No. | Phrasal Verb | English Meaning | Hindi Meaning | Model Context Sentence in Administration |
|---|---|---|---|---|
| 1 | Back out | Withdraw from an agreement | पीछे हटना / मुकरना | The contractor tried to back out of the construction agreement. |
| 2 | Blow up | Explode or lose temper suddenly | विस्फोट होना / क्रोधित होना | Terrorists attempted to blow up the railway bridge near Chambal. |
| 3 | Break down | Stop functioning due to fault | खराब होना / ठप पड़ना | The water pump system broke down during peak summer demand. |
| 4 | Break out | Start suddenly (war, epidemic) | अचानक फैलना | Cholera broke out in the flooded relief camps. |
| 5 | Bring about | Cause something to happen | घटित कराना / लाना | Administrative reforms brought about transparency in public tenders. |
| 6 | Bring out | Publish or reveal clearly | प्रकाशित करना / स्पष्ट करना | The economic survey brings out the growth in state tax revenues. |
| 7 | Bring round | Convince or restore consciousness | मनाना / होश में लाना | The mediator succeeded in bringing round the dissenting tribal elders. |
| 8 | Call at | Visit a brief location | किसी स्थान पर जाना | The inspecting team called at the primary health center. |
| 9 | Call for | Require or demand officially | मांग करना / आवश्यकता होना | The emergency flood crisis calls for immediate helicopter evacuation. |
| 10 | Call on | Visit a person formally | किसी व्यक्ति से मिलना | The Chief Minister called on the Governor to discuss the assembly session. |
| 11 | Carry on | Continue doing an activity | जारी रखना | Field revenue officers were instructed to carry on survey operations. |
| 12 | Carry out | Execute orders or instructions | आदेशों का पालन करना | The police carried out the search warrant issued by the magistrate. |
| 13 | Catch up with | Reach the same level as another | बराबरी पर आना | Industrial skilling programs help rural youth catch up with urban peers. |
| 14 | Clear up | Resolve a misunderstanding | स्पष्ट करना / सुलझाना | The departmental inquiry cleared up the confusion regarding budget heads. |
| 15 | Come across | Find or meet by chance | अचानक मिलना | The archaeological team came across prehistoric microliths in Narmada valley. |
| 16 | Come by | Acquire or obtain something | प्राप्त करना | Clean drinking water is difficult to come by during severe summer droughts. |
| 17 | Deal in | Trade in a commercial commodity | व्यापार करना | The cooperative society deals in certified wheat and soyabean seeds. |
| 18 | Deal with | Handle a situation or person | निपटना / व्यवहार करना | Experienced administrators deal with communal riots with firmness. |
| 19 | Die out | Become extinct or disappear | लुप्त होना | Without state patronization, traditional tribal handlooms may die out. |
| 20 | Drop out | Withdraw from course or school | पढ़ाई बीच में छोड़ना | Scholarship schemes aim to prevent rural girl students from dropping out. |
| 21 | Fall out | Quarrel or disagree violently | झगड़ा करना | The partners fell out over the division of road contract profits. |
| 22 | Figure out | Understand or find solution | हल खोजना / समझना | Technical engineers figured out the fault in the canal sluice gates. |
| 23 | Get along with | Maintain harmonious relations | तालमेल बनाए रखना | District magistrates must get along with local elected representatives. |
| 24 | Get over | Overcome a crisis or illness | उबरना / पार पाना | The state economy quickly got over the initial pandemic revenue shock. |
| 25 | Give away | Distribute presents or prizes | वितरित करना | The minister will give away prizes at the state sports tournament. |
| 26 | Give in | Surrender or yield to pressure | झुकना / हार मानना | The administration refused to give in to unjustified union demands. |
| 27 | Give up | Abandon a habit or attempt | त्यागना / छोड़ देना | The team refused to give up the search for missing flood victims. |
| 28 | Go through | Examine or experience thoroughly | जांचना / भुगतना | The auditor went through the revenue registers with meticulous care. |
| 29 | Hold back | Restrain or conceal information | रोकना / छिपाना | Witnesses must not hold back vital evidence during judicial inquiry. |
| 30 | Keep up with | Maintain same pace as others | गति बनाए रखना | Digital governance systems must keep up with evolving cyber threats. |
| 31 | Lay off | Dismiss employees temporarily | कार्यमुक्त करना | Industrial modernization forced the textile mill to lay off contract labor. |
| 32 | Look after | Take care of someone or something | देखभाल करना | Social welfare boards look after destitute children and senior citizens. |
| 33 | Look down upon | Regard someone with contempt | हीन दृष्टि से देखना | Civilized public servants do not look down upon illiterate petitioners. |
| 34 | Look into | Investigate an official grievance | जांच करना | The anti-corruption ombudsman agreed to look into the tender complaint. |
| 35 | Look forward to | Await eagerly with anticipation | उत्सुकता से प्रतीक्षा करना | Farmers look forward to timely monsoon rainfall for kharif sowing. |
| 36 | Make out | Discern or understand clearly | समझ पाना / पहचानना | The judge could barely make out the faded signature on the ancient deed. |
| 37 | Pass away | Die peacefully | देहांत होना | The revered freedom fighter passed away peacefully at his ancestral home. |
| 38 | Put off | Postpone an event to later date | स्थगित करना | The administrative board decided to put off the examination by two weeks. |
| 39 | Put out | Extinguish fire or light | बुझाना | Firefighters took six hours to put out the warehouse chemical blaze. |
| 40 | Put up with | Tolerate an unpleasant condition | सहन करना | Citizens should not have to put up with corrupt public service delays. |
| 41 | Run down | Criticize harshly or collide with | आलोचना करना / कुचलना | The opposition leader ran down the state government's welfare schemes. |
| 42 | Run into | Encounter difficulties or debts | संकट में पड़ना | The canal tunneling work ran into unexpected hard granitic rock strata. |
| 43 | See through | Detect true deceptive nature | भांप लेना / सच जान लेना | The vigilance director saw through the fraudulent financial explanations. |
| 44 | Set in | Begin and establish firmly | शुरू होना | Extreme summer heat sets in across the Malwa plateau by early April. |
| 45 | Stand by | Support loyally in adversity | साथ देना | The senior officers stood by the honest inspector during political pressure. |
| 46 | Take after | Resemble an elder relative | सदृश होना | The young sub-divisional magistrate takes after his illustrious father. |
| 47 | Take over | Assume administrative control | कार्यभार संभालना | The senior IAS officer took over as the new Chief Secretary of the state. |
| 48 | Turn down | Reject an application or offer | अस्वीकार करना | The screening committee turned down the defective tender proposal. |
| 49 | Turn up | Arrive or appear unexpectedly | उपस्थित होना | Over five thousand applicants turned up for the rural recruitment camp. |
| 50 | Wind up | Conclude or close an operation | समाप्त करना / समेटना | The commission was directed to wind up its investigative proceedings by June. |

---

## 17. Rules of Sentence Synthesis and Structural Transformation

### 17.1 Transformation Principles for Paper V:
1. **Affirmative to Negative without Change of Meaning**:
   - *Rule*: Use the negative particle (*not*) combined with the antonym of the key word.
   - *Example*: "Every citizen must obey the law." $\implies$ "No citizen should disobey the law."
   - *Example*: "The Magistrate was present." $\implies$ "The Magistrate was not absent."
2. **Degree of Comparison Transformations**:
   - *Rule*: Positive $\iff$ Comparative $\iff$ Superlative without altering semantic assertion.
   - *Example (Superlative)*: "Jabalpur is the oldest judicial seat in Madhya Pradesh."
   - *Comparative*: "Jabalpur is older than any other judicial seat in Madhya Pradesh."
   - *Positive*: "No other judicial seat in Madhya Pradesh is as old as Jabalpur."
3. **Simple to Complex Sentence Synthesis**:
   - *Rule*: Expand a phrase into a subordinate clause (Noun, Adjective, or Adverb clause).
   - *Simple*: "Hearing the alarm, the guard closed the treasury gates."
   - *Complex*: "As soon as the guard heard the alarm, he closed the treasury gates."

---

## 8. Acceptance Verification Protocol

Run the General English verification suite:
```powershell
python tools/check_english.py
python tools/check_english.py --selftest
python tools/nodash.py
```
**Exit Condition**: 0 findings, exit code 0 across all 16 stations and word budget checks.

---

## 3. Acceptance Verification Commands

Execute the following suite to confirm compliance before releasing any module:
```powershell
python tools/check_english.py
python tools/check_english.py --selftest
python tools/nodash.py
```
**Exit Condition**: 0 findings, exit code 0 across all 16 stations and word budget checks.


---

## 18. RAPID 25-RULE DIAGNOSTIC REVISION MATRIX (HIGH-FREQUENCY MPPSC PITFALLS)

This rapid revision matrix must be memorized by aspirants for instant sentence correction:

1. **Rule 1 (Subject-Verb Inversion with Negative Adverbs)**:
   - When a sentence begins with *Hardly*, *Scarcely*, *Barely*, *Seldom*, or *No sooner*, the auxiliary verb must precede the subject.
   - *Incorrect*: Hardly he had reached the exam hall when the bell rang.
   - *Correct*: Hardly had he reached the exam hall when the bell rang.
   - *Rule*: Negative adverb + auxiliary verb + subject + main verb.

2. **Rule 2 (Correlative Conjunction Strict Pairing)**:
   - *Hardly / Scarcely* takes *when* or *before* (never *than*).
   - *No sooner* takes *than* (never *when* or *then*).
   - *Not only* must be balanced with *but also* in identical grammatical positions.

3. **Rule 3 (Hyphenated Compound Adjectives of Measure)**:
   - Nouns acting as adjectives before another noun never take a plural suffix.
   - *Incorrect*: A five-members committee was formed.
   - *Correct*: A five-member committee was formed.
   - *Incorrect*: A ten-rupees note was found.
   - *Correct*: A ten-rupee note was found.

4. **Rule 4 (Uncountable Nouns Without Indefinite Article or Plural Suffix)**:
   - Nouns such as *furniture*, *advice*, *information*, *machinery*, *scenery*, *luggage*, *poetry*, and *work* (meaning labor) are strictly uncountable in standard English.
   - *Incorrect*: He gave me an advice and many informations.
   - *Correct*: He gave me a piece of advice and much information.

5. **Rule 5 (Relative Pronouns with Antecedent Proximity)**:
   - A relative pronoun (*who*, *whom*, *which*, *that*) must be placed as close as possible to its antecedent to avoid misplaced modifier errors.
   - *Incorrect*: The police caught the thief with stolen jewels who was hiding in the alley.
   - *Correct*: The police caught the thief, who was hiding in the alley, with stolen jewels.

6. **Rule 6 (Gerund After Prepositions and Idiomatic Expressions)**:
   - Expressions such as *look forward to*, *with a view to*, *used to* (accustomed), *in addition to*, and *object to* take a gerund (V-ing), not a bare infinitive.
   - *Incorrect*: I am looking forward to meet you at the Secretariat.
   - *Correct*: I am looking forward to meeting you at the Secretariat.

7. **Rule 7 (Dangling Participles in Administrative Reporting)**:
   - A participial phrase at the start of a sentence must logically modify the grammatical subject that immediately follows the comma.
   - *Incorrect*: Walking along the river bank, the monument came into sight.
   - *Correct*: Walking along the river bank, we saw the monument come into sight.

8. **Rule 8 (Superlative Degree Accompanied by 'Any other')**:
   - In comparative degree, *any other* is used to exclude the subject from the class; in superlative degree, *all* or *the whole* is used without *other*.
   - *Comparative*: Indore is cleaner than any other city in Madhya Pradesh.
   - *Superlative*: Indore is the cleanest of all cities in Madhya Pradesh.

9. **Rule 9 (Prohibition of Double Comparatives and Superlatives)**:
   - Two comparative or superlative forms must never be combined.
   - *Incorrect*: This route is more shorter than that.
   - *Correct*: This route is shorter than that.

10. **Rule 10 (Strict Transitive Verbs Requiring Direct Object)**:
    - Verbs such as *reach*, *discuss*, *describe*, *order*, *request*, *accompany*, and *attack* take direct objects without intervening prepositions.
    - *Incorrect*: The Collector discussed about the water scarcity crisis.
    - *Correct*: The Collector discussed the water scarcity crisis.

---

## 19. REPOSITORY LOCATION AND FILE MANIFEST FOR ICLINE

All files for General English Paper V must reside strictly under:
- english/book/src/00-primer-sentence-anatomy.html
- english/book/src/01-grammar-foundations.html
- english/book/src/06-prepositions-phrasal-verbs.html
- english/book/src/07-articles-determiners-modifiers.html
- english/book/src/08-sentence-correction.html
- english/book/src/09-vocabulary-comprehension.html
- english/book/src/10-composition-translation.html
- english/book/src/11-administrative-glossary-idioms.html
- english/book/src/12-mock-papers-diagnostics.html

### Final Execution Handshake
When you start, read the current status from python tools/check_english.py, confirm zero dash violations via python tools/nodash.py, and complete G07-G15 to achieve 100% test passing across the entire General English curriculum.

11. **Rule 11 (Difference Between 'Lest' and 'Unless')**:
    - *Lest* means 'for fear that' and is always followed by *should* (or subjunctive bare infinitive), never *not* or *will/may*.
    - *Incorrect*: Walk carefully lest you do not fall.
    - *Correct*: Walk carefully lest you should fall.

12. **Rule 12 (Use of 'Since' and 'For' with Time References)**:
    - *Since* denotes a point of time in the past up to the present (e.g. *since 1956*, *since Monday*).
    - *For* denotes a duration or period of time (e.g. *for three hours*, *for five years*).
    - *Incorrect*: The commission is functioning since five years.
    - *Correct*: The commission has been functioning for five years.

13. **Rule 13 (Singular Verb with Units of Measurement and Sums)**:
    - When a plural noun denotes a specific quantity, unit of measurement, distance, or sum of money considered as a single whole, the verb is singular.
    - *Incorrect*: Fifty kilometres are a long distance to walk in summer.
    - *Correct*: Fifty kilometres is a long distance to walk in summer.

14. **Rule 14 (Difference Between 'Between' and 'Among')**:
    - *Between* is used for two distinct entities, or when referring to reciprocal relationships among multiple distinct named entities.
    - *Among* is used for three or more entities considered collectively.
    - *Correct*: The tripartite treaty was signed between Madhya Pradesh, Rajasthan, and Gujarat.

15. **Rule 15 (Prohibition of 'As' After Regard vs Elect/Appoint)**:
    - Verbs like *regard*, *describe*, *define*, *treat* take *as*.
    - Verbs like *name*, *elect*, *appoint*, *make*, *choose* do not take *as*.
    - *Incorrect*: The Governor appointed him as the Advocate General.
    - *Correct*: The Governor appointed him Advocate General.
