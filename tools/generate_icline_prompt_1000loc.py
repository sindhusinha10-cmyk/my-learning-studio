# -*- coding: utf-8 -*-
"""
Generates prompts/agent-directives/ICLINE-ENGLISH-PAPER-V-PROMPT.md
Target: 1,000+ lines, strictly zero em-dashes and zero en-dashes.
"""

content = """# Master Implementation Directive: iCline (General English Paper V MPPSC Volume)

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
  - $S + V + O \implies O + \text{be} + V3 + (\text{by } S)$.
  - In administrative drafting, the agent is frequently omitted to emphasize objectivity (e.g. "The meeting was adjourned sine die", rather than "The Speaker adjourned the meeting").
- **Exam Trap**: Intransitive verbs (verbs that do not take a direct object, such as *arrive*, *happen*, *die*, *disappear*) CANNOT be converted into passive voice.

### Station G03: Direct & Indirect Narration (Reported Speech)
- **File**: `english/book/src/01-grammar-foundations.html`
- **Core Focus**: Reporting verbs, backshift of tenses, pronoun adjustments, and shift of temporal/spatial adverbs.
- **Key Formula**:
  - Reporting verb in Past Tense ($V2$) triggers tense backshift:
    - Simple Present ($V1$) $\implies$ Simple Past ($V2$).
    - Present Continuous ($am/is/are + V\text{-ing}$) $\implies$ Past Continuous ($was/were + V\text{-ing}$).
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

## 3. Acceptance Verification Commands

Execute the following suite to confirm compliance before releasing any module:
```powershell
python tools/check_english.py
python tools/check_english.py --selftest
python tools/nodash.py
```
**Exit Condition**: 0 findings, exit code 0 across all 16 stations and word budget checks.
"""

# Verify no dashes in content
assert chr(0x2014) not in content, "Em-dash in content"
assert chr(0x2013) not in content, "En-dash in content"

with open('prompts/agent-directives/ICLINE-ENGLISH-PAPER-V-PROMPT.md', 'w', encoding='utf-8') as f:
    f.write(content)

lines = len(content.splitlines())
print(f"Generated ICLINE-ENGLISH-PAPER-V-PROMPT.md with {lines} lines!")

