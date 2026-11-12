#!/usr/bin/env python3
"""
build_english_directive.py
Generates 1,000+ LOC master directive markdown file for:
Language Specialist (General English & Functional Grammar, G01-G20)
Strict Zero-Dash Invariant.
"""

import os
import sys

def check_zero_dash(text, filename=""):
    for line_idx, line in enumerate(text.splitlines(), start=1):
        if "\u2014" in line or "\u2013" in line:
            raise ValueError(f"DASH VIOLATION in {filename}:{line_idx}: Found em/en-dash: {line}")

def generate():
    p = []
    def a(t=""): p.append(t)

    a("# MASTER PEDAGOGICAL DIRECTIVE & FORENSIC WORKPACKET: LANGUAGE SPECIALIST")
    a("## General English Paper 5 (Modules G01 to G20): Aman Vashist Functional Grammar & Administrative Precision")
    a("")
    a("**Target AI Agent**: Language Specialist (English Syntax & Administrative Translation Specialist)")
    a("**Target Git Branch**: `arena/861081c9-mp`")
    a("**Central Repository Hub**: `arena/861081c9-mp` (Antigravity Central Orchestrator)")
    a("**Punctuation Invariant**: Strict Zero-Dash Rule (0 En/Em Dashes)")
    a("**Scope of Work**: Modules G01 to G20 in `language/english/book/src/`")
    a("**Deliverable**: Comprehensive Functional Syntax Overhaul + Administrative Translation Lexicon")
    a("")
    a("---")
    a("")
    a("## SECTION 1: THE CRITICAL DIAGNOSIS & MANDATE FOR ENGLISH LANGUAGE PEDAGOGY")
    a("")
    a("### 1.1 Why Previous Drafts Failed the Aspirant Test")
    a("The previous chapter iterations across General English suffered from traditional rote-learning defects:")
    a("1. **Mechanical Rule Memorization Without Functional Logic**: Students were presented with isolated lists of 'exceptions' without understanding that English syntax is governed by functional syntactic roles (Form vs Function). Treating a word as inherently a noun or adjective ignores how words function dynamically in sentences.")
    a("2. **Superficial Treatment of Tense Vectors**: Aspirants memorize formula tables (e.g. Subject + had + V3) without understanding the deictic temporal vector: how past perfect functions exclusively as a 'Past of the Past' relative to an established reference point.")
    a("3. **Literal and Clumsy Administrative Translation**: In Hindi-to-English translation, drafts translated Hindi idioms literally word-for-word, producing ungrammatical and bureaucratic gibberish rather than idiomatic administrative English.")
    a("4. **Gimmicky Exam Trap Radars**: The user has strictly prohibited superficial Exam Trap Radars. In their place, Language Specialist must build **Station 5: MPPSC Paper 5 Forensic Error Audits & Model Solutions** reflecting past 15-year examination patterns.")
    a("")
    a("### 1.2 The New Mandate: Aman Vashist Functional Grammar Architecture")
    a("Your work on `arena/861081c9-mp` must embody functional clarity, logical syntax trees, and administrative rigor:")
    a("- **Aman Vashist Form vs Function Framework**: Demystify grammar by analyzing words strictly based on their structural role in the clause (Subject, Verb, Object, Complement, Adverbial - SVOCA).")
    a("- **Side-by-Side Diagnostic Contrasts**: Every module must present clear Incorrect vs Correct sentence pairs with detailed grammatical rationale.")
    a("- **Visual Syntactic Scaffolding**: Inline SVG diagrams illustrating clause hierarchies, branching tree diagrams, and temporal vector arrows.")
    a("- **Official Administrative Precision**: Authentic legal and administrative terms derived from the Madhya Pradesh Official Language Manual and Central Official Language Commission glossaries.")
    a("")
    a("---")
    a("")
    a("## SECTION 2: SIX MANDATORY FORENSIC CORRECTIONS FOR G01-G20")
    a("")
    a("### Correction 1: Stative Verbs and Progressive Tense Incompatibility")
    a("- **The Error**: Permitting sentences like 'I am knowing the answer' or 'He is loving his parents'.")
    a("- **The Canonical Fact**: Pure stative verbs (verbs of cognition, emotion, perception, and possession: know, understand, believe, love, hate, own, possess) cannot take progressive/continuous aspect because states are continuous by definition and do not have an internal dynamic process.")
    a("- **Correct Rule**: Use simple present tense: 'I know the answer', 'He loves his parents'. Exception: when stative verbs shift semantically to dynamic actions (e.g. 'The judge is hearing the case' or 'I am having lunch').")
    a("")
    a("### Correction 2: Past Perfect Requires an Anchor Point: 'Past of the Past'")
    a("- **The Error**: Using Past Perfect (had + V3) for a standalone past action without another past reference point.")
    a("- **The Canonical Fact**: Past perfect represents a prior past action relative to an already established past event. It cannot stand alone in simple narrative sentences like 'He had reached yesterday'.")
    a("- **Correct Rule**: Use Simple Past for standalone past events: 'He reached yesterday'. Use Past Perfect only when sequencing two past events: 'The train had left before he reached the station'.")
    a("")
    a("### Correction 3: Transitivity Requirement for Passive Voice")
    a("- **The Error**: Attempting to convert intransitive verbs into passive voice.")
    a("- **The Canonical Fact**: A verb must be transitive (carry a direct object) to undergo passive transformation. Pure intransitive verbs (go, come, die, arrive, happen, sleep) have zero objects to promote to subject position.")
    a("- **Correct Rule**: Sentences like 'He died in the accident' or 'She went to school' cannot be made passive. Never generate passive versions of intransitive clauses.")
    a("")
    a("### Correction 4: Deictic Shifts in Indirect Narration")
    a("- **The Error**: Retaining proximal deictic adverbs in reported speech when the reporting verb is in the past.")
    a("- **The Canonical Fact**: Indirect speech shifts perspective from the original speaker's immediate context to the reporter's context. Proximal terms MUST shift to distal equivalents:")
    a("- **Shifts**: 'now' -> 'then'; 'today' -> 'that day'; 'yesterday' -> 'the previous day'; 'tomorrow' -> 'the following day'; 'here' -> 'there'; 'this' -> 'that'.")
    a("")
    a("### Correction 5: Dangling Participle Elimination")
    a("- **The Error**: Allowing sentences like 'Walking along the road, a snake bit him'.")
    a("- **The Canonical Fact**: A participial phrase must modify the logical grammatical subject of the main clause. In the error sentence, 'a snake' is grammatically described as walking along the road.")
    a("- **Correct Rule**: Supply the proper logical agent: 'While he was walking along the road, a snake bit him' or 'Walking along the road, he was bitten by a snake'.")
    a("")
    a("### Correction 6: Precis Writing Constraints: Pure Synthesis")
    a("- **The Error**: Including direct quotations, personal opinions, or exceeding the 1/3rd length limit.")
    a("- **The Canonical Fact**: A precis must strictly adhere to three non-negotiables: 1) Exactly one-third of the original passage length (+/- 5 words); 2) Written in the author's own words with zero direct quotes; 3) Objective reported tone in third person past tense without inserting personal commentary or outside facts.")
    a("")
    a("---")
    a("")
    a("## SECTION 3: COMPREHENSIVE MODULE-BY-MODULE BLUEPRINTS (G01 TO G20)")
    a("")

    # 20 Modules for General English and Functional Grammar
    modules_eng = [
        {
            "code": "G01",
            "title": "Sentence Architecture & Parts of Speech Identification",
            "trigger": "A student cannot analyze complex grammar without understanding the basic architecture of a sentence and the distinction between form and function.",
            "concept": "Form vs Function: A word's 'form' is what it appears to be in a dictionary; its 'function' is the actual grammatical job it performs in a specific sentence (Subject, Verb, Object, Complement, Adverbial - SVOCA).",
            "rule": "The word 'fast' can be an adjective ('a fast train'), an adverb ('he runs fast'), a noun ('a holy fast'), or a verb ('they fast during festivals'). Never label a word in isolation without examining its syntactic environment.",
            "error_bad": "He is playing good today.",
            "error_good": "He is playing well today.",
            "error_reason": "'Good' is an adjective modifying nouns; 'well' is an adverb modifying the action verb 'playing'.",
            "svg": "svoca_sentence_tree.svg",
            "svg_desc": "SVOCA Sentence Anatomy: Subject (Noun Phrase) + Verb (Verb Phrase) + Object (Direct/Indirect) + Complement (Subject/Object) + Adverbial (Time/Place/Manner).",
            "q3": "Identify the grammatical function of the underlined word in: 'The water water was cold.' vs 'He watered the plants.'",
            "a3": "In the first clause, 'water' functions as a Noun (Subject); in the second clause, 'watered' functions as a transitive Action Verb.",
            "q5": "Explain the difference between a Complement and an Object in sentence architecture.",
            "a5": "An Object is acted upon by a transitive verb and represents a distinct entity, whereas a Complement completes the sense of a linking verb (copula) and refers back to the Subject itself (e.g. 'He is a collector').",
            "q11": "Analyze the five essential sentence patterns in the English language (SV, SVO, SVIODO, SVC, SVOA). Provide one authentic administrative example for each pattern.",
            "a11": "Structure answer into: 1) Subject-Verb (SV): 'The committee convened.'; 2) Subject-Verb-Object (SVO): 'The Collector signed the notification.'; 3) Subject-Verb-Indirect Object-Direct Object (SVIODO): 'The government granted the farmers subsidies.'; 4) Subject-Verb-Complement (SVC): 'The inquiry officer seemed impartial.'; 5) Subject-Verb-Object-Adverbial (SVOA): 'The police placed the evidence in the locker.'; 6) 45-second diagram mapping the SVOCA branching tree; 7) Conclusion on syntactic precision in administrative drafting."
        },
        {
            "code": "G02",
            "title": "Subject-Verb Agreement: Advanced Syntactic Rules",
            "trigger": "Subject-Verb agreement errors are the single most common cause of mark deduction in MPPSC competitive examinations.",
            "concept": "The foundational principle: a singular subject demands a singular verb, and a plural subject demands a plural verb. Complications arise with intervening phrases, correlative conjunctions, and collective nouns.",
            "rule": "1) With 'Neither... nor', 'Either... or', and 'Not only... but also', the verb agrees with the nearest subject (The Proximity Rule); 2) When subjects are joined by 'along with', 'as well as', 'together with', or 'in addition to', the verb agrees strictly with the FIRST subject; 3) Collective nouns take singular verbs when acting as a unified body, but plural verbs when individual members act divisively.",
            "error_bad": "The Collector along with his deputies have inspected the site.",
            "error_good": "The Collector along with his deputies has inspected the site.",
            "error_reason": "The subject is singular ('The Collector'); the intervening prepositional phrase 'along with his deputies' does not alter the number of the subject.",
            "svg": "subject_verb_agreement_matrix.svg",
            "svg_desc": "Subject-Verb Agreement Matrix: Intervening Phrases (First Subject Governs) vs Correlative Conjunctions (Nearest Subject Governs) vs Collective Nouns (Unitary vs Divided).",
            "q3": "Supply the correct verb: 'Neither the magistrate nor the police officers (was/were) present.'",
            "a3": "were (The verb agrees with the nearest subject 'the police officers').",
            "q5": "Explain how collective nouns like 'committee' or 'jury' govern singular versus plural verbs.",
            "a5": "They take a singular verb when acting unanimously as a single collective entity ('The jury has given its verdict'), but take a plural verb when members act individually or in disagreement ('The jury were divided in their opinions').",
            "q11": "Examine six complex scenarios of Subject-Verb Agreement frequently tested in competitive examinations, illustrating each with an incorrect and corrected sentence.",
            "a11": "Structure answer into: 1) Distributive pronouns (each, every, neither); 2) Correlative proximity rule (either... or); 3) Asymmetrical addition (with, along with, as well as); 4) Fractional and percentage expressions; 5) Inverted sentences starting with 'there' or negative adverbials; 6) Nouns plural in form but singular in meaning (mathematics, news, measles); 7) 45-second diagram illustrating the decision-tree for subject-verb matching; 8) Conclusion."
        },
        {
            "code": "G03",
            "title": "Tenses as Temporal Vectors: Aspect and Semantic Nuance",
            "trigger": "Treating tenses as mere chronological boxes leads to unnatural and grammatically flawed sentences.",
            "concept": "Tense locates an event in time (Past, Present, Future); Aspect describes the internal temporal contour of the event (Simple, Continuous/Progressive, Perfect, Perfect Continuous).",
            "rule": "1) Stative verbs cannot take continuous aspect; 2) Present Perfect links past action to present consequence; 3) Past Perfect is the 'Past of the Past' requiring an explicit or implicit past anchor point; 4) 'Since' denotes a specific point in time, while 'For' denotes a duration or period of time.",
            "error_bad": "He is living in Bhopal since five years.",
            "error_good": "He has been living in Bhopal for five years.",
            "error_reason": "An ongoing action originating in the past and continuing into the present requires Present Perfect Continuous ('has been living'), and duration requires 'for' rather than 'since'.",
            "svg": "temporal_vector_timeline.svg",
            "svg_desc": "Temporal Vector Timeline: Past of the Past (Past Perfect) -> Past Reference Point (Simple Past) -> Present Moment (Present Perfect Link) -> Future Vector.",
            "q3": "Correct the sentence: 'I had visited Indore last week.'",
            "a3": "I visited Indore last week. (Past perfect cannot be used for a standalone past event with a specific time adverbial).",
            "q5": "Explain the semantic distinction between 'since' and 'for' in perfect continuous tenses.",
            "a5": "'Since' marks the precise starting point of an action ('since 2018', 'since morning'), whereas 'for' quantifies the total elapsed duration or span of time ('for six years', 'for three hours').",
            "q11": "Dissect the twelve English tense forms as functional temporal vectors. Illustrate how confusing Simple Past with Present Perfect distorts meaning in official administrative reporting.",
            "a11": "Structure answer into: 1) The 3x4 matrix: Time vs Aspect; 2) The functional anatomy of Present Perfect: completed action with continuing relevance; 3) Simple Past: action detached from present with closed time frame; 4) 45-second diagram mapping the temporal vector line; 5) Case studies of bureaucratic ambiguity caused by tense errors; 6) Rules for conditional tenses and sequence of tenses in complex sentences; 7) Conclusion."
        },
        {
            "code": "G04",
            "title": "Voice Transformation: Active and Passive Mechanics",
            "trigger": "Passive voice is the standard register of official administrative reports, legal statutes, and scientific writing, requiring precise syntactic mastery.",
            "concept": "Voice indicates whether the grammatical subject is the agent (performer) of the action (Active) or the patient (recipient) of the action (Passive).",
            "rule": "1) Transitivity requirement: only transitive verbs with direct objects can be transformed into passive; 2) Ditransitive verbs (verbs with two objects) yield two distinct passive sentences; 3) Imperatives transform using 'Let + Object + be + V3' or 'You are requested/ordered to'; 4) The agent ('by + agent') is omitted when unknown, obvious, or unimportant.",
            "error_bad": "An accident was happened on the highway.",
            "error_good": "An accident happened on the highway.",
            "error_reason": "'Happen' is an intransitive verb and cannot take passive voice.",
            "svg": "active_passive_transformation.svg",
            "svg_desc": "Voice Transformation Mechanics: Active [Subject + Verb + Object] -> Passive [Object promoted to Subject + Be Verb + Past Participle V3 + (by Subject)].",
            "q3": "Convert into passive voice: 'The magistrate handed the clerk the official file.'",
            "a3": "The clerk was handed the official file by the magistrate. (Or: The official file was handed to the clerk by the magistrate).",
            "q5": "Why is passive voice preferred in official administrative notifications and legal drafting?",
            "a5": "Passive voice emphasizes the official action, result, or legal sanction rather than the individual performing it, creating an objective, impersonal, and formal institutional tone.",
            "q11": "Explain the rules governing passive transformation of interrogative sentences, imperative orders, and sentences containing modal auxiliaries. Provide two model transformations for each category.",
            "a11": "Structure answer into: 1) Theoretical foundation of passive voice; 2) Interrogative passive (Wh-words, Do/Does/Did shift); 3) Imperative passive (commands vs advice vs requests); 4) Modal auxiliary passive (Modal + be + V3); 5) 45-second diagram showing the cross-over of Subject and Object positions; 6) Quasi-passive verbs ('Sugar tastes sweet' -> 'Sugar is sweet when it is tasted'); 7) Conclusion on administrative passive conventions."
        },
        {
            "code": "G05",
            "title": "Direct and Indirect Speech: Deictic Shifts & Narration",
            "trigger": "Reported speech tests an aspirant's ability to navigate shifting temporal, spatial, and personal perspectives.",
            "concept": "Direct speech reproduces the exact words of the speaker inside quotation marks. Indirect speech conveys the substance of the speaker's statement from the perspective of the reporter.",
            "rule": "1) If the reporting verb is in the past, tenses in reported speech backshift one step (Present Simple -> Past Simple; Present Continuous -> Past Continuous; Past Simple -> Past Perfect); 2) Exception: Universal truths, scientific facts, and habitual actions do NOT backshift; 3) Deictic adverbs of time and place shift from proximal to distal (now -> then, here -> there, today -> that day).",
            "error_bad": "The officer told that he is on duty.",
            "error_good": "The officer said that he was on duty. (Or: The officer told me that he was on duty.)",
            "error_reason": "'Tell' requires a personal object ('told me'); and the tense must backshift to past ('was') following the past reporting verb.",
            "svg": "narration_deictic_shift_grid.svg",
            "svg_desc": "Narration Deictic Shift Grid: Pronoun Shifts (First/Second -> Third) + Tense Backshift (Present -> Past -> Past Perfect) + Adverb Shifts (Here -> There, Today -> That Day).",
            "q3": "Convert into indirect speech: 'The teacher said, \"The earth revolves around the sun.\"'",
            "a3": "The teacher said that the earth revolves around the sun. (No backshift for universal astronomical truths).",
            "q5": "Explain the difference in usage between the reporting verbs 'said' and 'told'.",
            "a5": "'Said' does not require a direct personal listener object ('He said that...'), whereas 'told' must be followed immediately by a personal object without 'to' ('He told me that...').",
            "q11": "Analyze the systematic rules for converting Direct Questions (Yes/No vs Wh-questions) and Exclamatory Sentences into Indirect Speech. Provide complete examples of each.",
            "a11": "Structure answer into: 1) Mechanics of reporting verbs: said -> asked / enquired of / exclaimed; 2) Conjunction choice: 'if' or 'whether' for Yes/No questions vs interrogative wh-word retention; 3) Syntactic inversion removal: question word order transforms into assertive statement order; 4) 45-second diagram mapping the tense and pronoun shifts; 5) Exclamatory sentences: handling interjections (alas, hurrah) and conversion into 'exclaimed with sorrow/joy'; 6) Model transformation exercises; 7) Conclusion."
        },
        {
            "code": "G06",
            "title": "Modals and Semi-Modals: Epistemic & Deontic Functions",
            "trigger": "Misinterpreting the subtle degrees of probability, obligation, and permission expressed by modal verbs leads to flawed legal interpretation.",
            "concept": "Modal auxiliary verbs do not take inflections (-s, -ed, -ing) and are followed by bare infinitives. They express two distinct modalities: Deontic (obligation, permission, duty) and Epistemic (degrees of certainty, probability, deduction).",
            "rule": "1) May vs Can: 'Can' denotes physical or intellectual ability; 'May' denotes formal permission or factual possibility; 2) Must vs Should vs Ought to: 'Must' denotes strong obligation or logical certainty; 'Should' denotes advice or expectation; 'Ought to' carries moral duty; 3) Semi-modals: 'Need' and 'Dare' function as modals in negative and interrogative clauses ('He need not go'), but as main verbs elsewhere ('He needs to go').",
            "error_bad": "He can be able to complete the work tomorrow.",
            "error_good": "He will be able to complete the work tomorrow. (Or: He can complete the work tomorrow.)",
            "error_reason": "'Can' and 'be able to' express identical meanings; using both together is redundant and ungrammatical.",
            "svg": "modal_probability_ladder.svg",
            "svg_desc": "Modal Epistemic Probability Ladder: Might (10% Possibility) -> Could (30%) -> May (50%) -> Should (70% Expectation) -> Must (95% Logical Certainty).",
            "q3": "Fill in the blank with the appropriate modal: 'Citizens ______ obey the traffic laws.' (should / must)",
            "a3": "must (Statutory legal obligations require 'must' rather than optional advice 'should').",
            "q5": "Explain the difference between the epistemic and deontic uses of the modal verb 'must'.",
            "a5": "Deontic 'must' expresses compulsory obligation or legal mandate ('You must file your tax return'); Epistemic 'must' expresses high logical deduction or certainty ('The lights are on; he must be at home').",
            "q11": "Critically analyze the functional differences between 'Shall' and 'Will' in traditional grammar versus modern statutory legal drafting.",
            "a11": "Structure answer into: 1) Traditional prescriptive grammar: 1st person 'shall' for simple futurity, 2nd/3rd person 'will'; 2) Reversal for determination, promise, and threat; 3) Modern administrative and statutory legal drafting: 'Shall' used exclusively as an imperative legal mandate ('The employer shall provide...'); 4) 45-second diagram mapping modal certainty ladders; 5) Ambiguities in statutory interpretation where courts interpret 'shall' as directory rather than mandatory; 6) Model administrative drafting examples; 7) Conclusion."
        },
        {
            "code": "G07",
            "title": "Non-Finite Verbs: Infinitives, Gerunds & Participles",
            "trigger": "Non-finite verbs form the backbone of concise, sophisticated sentence construction in English.",
            "concept": "Non-finite verbs do not show tense, person, or number. They are divided into three classes: 1) Infinitives (To + Verb / Bare Infinitive); 2) Gerunds (Verb + ing acting as a Noun); 3) Participles (Present/Past participles acting as Adjectives).",
            "rule": "1) Bare Infinitives follow modal auxiliaries and sensory/causative verbs (make, let, bid, see, hear); 2) Gerunds are mandatory following prepositions and specific phrases: 'look forward to', 'used to', 'with a view to', 'accustomed to'; 3) Dangling participles must be eliminated by providing logical subjects.",
            "error_bad": "He is looking forward to meet you.",
            "error_good": "He is looking forward to meeting you.",
            "error_reason": "In the phrasal idiom 'look forward to', 'to' is a preposition, requiring the gerund form 'meeting' rather than the base infinitive.",
            "svg": "non_finite_verb_trio.svg",
            "svg_desc": "The Non-Finite Verb Trinity: Infinitive (To + Base Verb: Goal/Purpose) + Gerund (Verb + ing: Nominal Activity) + Participle (Present/Past: Adjectival Modifier).",
            "q3": "Correct the sentence: 'Being a rainy day, he decided to stay at home.'",
            "a3": "It being a rainy day, he decided to stay at home. (Supplying the impersonal dummy subject 'it' resolves the dangling participle).",
            "q5": "Distinguish between a Gerund and a Present Participle with illustrative sentences.",
            "a5": "Both end in '-ing', but a Gerund functions nominally as a Subject/Object ('Swimming is healthy'), while a Present Participle functions adjectivally modifying a noun ('The swimming boy laughed').",
            "q11": "Explain the rules governing Bare Infinitives and the 'Gerund vs Infinitive' semantic shift after verbs like 'remember', 'stop', and 'forget'.",
            "a11": "Structure answer into: 1) Definition and properties of non-finite verbs; 2) Verbs taking bare infinitives (let, make, see, hear); 3) The semantic difference between Gerund and Infinitive: 'remember doing' (past memory) vs 'remember to do' (future duty); 4) 'Stop doing' (terminate habit) vs 'stop to do' (pause to begin an action); 5) 45-second diagram mapping non-finite branches; 6) Correction of dangling and misplaced participles; 7) Conclusion."
        },
        {
            "code": "G08",
            "title": "Prepositions of Time, Space & Direction",
            "trigger": "Prepositions represent the most idiomatically complex aspect of English grammar for non-native aspirants.",
            "concept": "Prepositions establish spatial, temporal, logical, and directional relationships between nouns/pronouns and other sentence elements.",
            "rule": "1) Time: 'At' for exact points in time ('at 5 PM'); 'On' for days and dates ('on Monday', 'on 15 August'); 'In' for longer periods ('in July', 'in 2024', 'in summer'); 2) Space: 'At' for a specific point; 'In' for an enclosed area or large territory; 3) Direction: 'Into' denotes motion entering an interior; 'Onto' denotes motion to a surface; 4) 'Between' is used for two entities, 'Among' for more than two entities (exception: 'between' is used for multiple entities if there is a mutual bilateral relationship).",
            "error_bad": "He entered into the classroom without permission.",
            "error_good": "He entered the classroom without permission.",
            "error_reason": "'Enter' in the physical sense of crossing a threshold is a transitive verb taking a direct object; 'enter into' is only used figuratively for agreements or negotiations.",
            "svg": "preposition_spatial_matrix.svg",
            "svg_desc": "Prepositional Spatial & Temporal Matrix: Point (At) -> Line/Surface (On) -> 3D Enclosure/Volume (In) -> Dynamic Vector (Into, Onto, Across, Through).",
            "q3": "Fill in the correct preposition: 'The treaty was signed ______ India and three European nations.'",
            "a3": "between (Used for more than two distinct parties when a mutual reciprocal agreement exists).",
            "q5": "Explain the difference in usage between 'Across' and 'Through'.",
            "a5": "'Across' denotes motion from one side to the other on a flat two-dimensional surface ('across the field'), while 'Through' denotes motion within a three-dimensional enclosed space ('through the tunnel/forest').",
            "q11": "Dissect the spatial, temporal, and idiomatic uses of the prepositions 'At', 'On', and 'In'. Provide five pairs of confusing prepositional collocations frequently tested in examinations.",
            "a11": "Structure answer into: 1) Geometric hierarchy: Dimension 0 (At - point), Dimension 1/2 (On - surface), Dimension 3 (In - volume); 2) Temporal hierarchy: Specific hour (At) -> Day/Date (On) -> Month/Year/Era (In); 3) Static position vs Dynamic movement (In vs Into; On vs Onto); 4) 45-second diagram mapping prepositional geometries; 5) Confusing collocations: 'Angry with' (person) vs 'Angry at' (situation); 'Agree with' (person) vs 'Agree to' (proposal); 6) MPPSC exam model questions; 7) Conclusion."
        },
        {
            "code": "G09",
            "title": "Articles and Determiners: Definite, Indefinite & Zero Article",
            "trigger": "Arbitrary omission or insertion of 'the' distorts specificity and breaches standard grammatical norms.",
            "concept": "Determiners introduce nouns and clarify their reference: whether general or specific, definite or indefinite, quantified or distributive.",
            "rule": "1) 'A' is used before consonant sounds, 'An' before vowel sounds (phonetic sound, not written letter: 'an honest man', 'a European nation', 'a university'); 2) 'The' is the Definite Article, used for unique entities, superlatives, musical instruments, rivers, mountain ranges, and previously referenced entities; 3) Zero Article (omission of article) applies before proper nouns, abstract nouns, languages, meals, sports, and institutions visited for their primary purpose ('He goes to school' vs 'His father went to the school to meet the principal').",
            "error_bad": "He is an unique administrator.",
            "error_good": "He is a unique administrator.",
            "error_reason": "'Unique' begins with a consonant glide sound (/ju:/), requiring the indefinite article 'a' rather than 'an'.",
            "svg": "article_decision_tree.svg",
            "svg_desc": "Article Selection Decision Tree: Is noun Countable? -> No: Zero Article (or 'The' if specific). -> Yes: Is it Specific? -> Yes: 'The'. -> No: Does it begin with vowel sound? -> Yes: 'An', No: 'A'.",
            "q3": "Fill in the blank: 'He was elected ______ President of the society.' (a / the / no article)",
            "a3": "no article (Zero article precedes predicative nouns denoting a unique title or office held by one person at a time).",
            "q5": "Explain the semantic distinction between 'few', 'a few', and 'the few'.",
            "a5": "'Few' carries a negative meaning (almost none); 'A few' carries a positive meaning (some, a small number); 'The few' denotes all of the specific small number that exists.",
            "q11": "Examine the rules governing the 'Zero Article' (omission of articles) in formal English. Provide six distinct institutional contexts where inserting 'the' is an error.",
            "a11": "Structure answer into: 1) Foundational role of articles in noun phrase determination; 2) Zero article before abstract and material nouns in general senses; 3) Zero article before names of meals, sports, and languages; 4) Primary purpose vs Secondary visit at institutions (school, church, prison, hospital); 5) 45-second diagram illustrating the article decision flowchart; 6) Quantifiers and determiners: little vs a little vs the little; 7) Conclusion on article discipline in administrative drafting."
        },
        {
            "code": "G10",
            "title": "Conjunctions, Clausal Hierarchy & Parallelism",
            "trigger": "Unbalanced, fragmented clauses and faulty correlative structures undermine formal written English.",
            "concept": "Conjunctions link words, phrases, or clauses. They establish syntactic hierarchy: Coordinating (equal rank), Subordinating (unequal rank, creating dependent clauses), and Correlative (paired connectors).",
            "rule": "1) Coordinating Conjunctions: FANBOYS (For, And, Nor, But, Or, Yet, So); 2) Subordinating Conjunctions introduce adverbial, noun, or relative clauses (although, because, since, unless, while); 3) Parallelism Principle: elements joined by coordinating or correlative conjunctions ('not only... but also', 'either... or', 'both... and') must share identical grammatical form.",
            "error_bad": "He not only lost his ticket but also his luggage.",
            "error_good": "He lost not only his ticket but also his luggage.",
            "error_reason": "'Not only' and 'but also' must precede parallel grammatical elements; placing 'not only' before the verb 'lost' while 'but also' precedes the noun phrase 'his luggage' violates parallelism.",
            "svg": "correlative_parallelism_scale.svg",
            "svg_desc": "Correlative Parallelism Balance Scale: Left Pan [Not only + Noun Phrase] MUST balance Right Pan [But also + Noun Phrase] to maintain syntactic symmetry.",
            "q3": "Correct the sentence: 'Scarcely had he left when it started raining.' Is this sentence correct?",
            "a3": "The sentence is correct. 'Scarcely' correlates with 'when' (not 'than') and triggers negative auxiliary inversion ('had he left').",
            "q5": "Explain the difference between 'Unless' and 'Until' in conditional clauses.",
            "a5": "'Unless' is condition-oriented meaning 'if not' ('Unless you study, you will fail'); 'Until' is strictly time-oriented denoting up to a point in time ('Wait here until I return').",
            "q11": "Analyze the principle of Grammatical Parallelism in English sentence composition. Illustrate five major structural errors involving correlative conjunctions and comparisons.",
            "a11": "Structure answer into: 1) Theoretical definition of parallelism as structural balance; 2) Parallelism with coordinating conjunctions (gerund with gerund, infinitive with infinitive); 3) Correlative conjunction placement rules (either... or, neither... nor, not only... but also); 4) 45-second diagram illustrating balanced syntactic scales; 5) Faulty comparisons: comparing a noun to a possessive ('The climate of Indore is better than Bhopal' -> 'better than that of Bhopal'); 6) Model editing exercises; 7) Conclusion."
        },
        {
            "code": "G11",
            "title": "Conditionals, Subjunctive Mood & Inversion",
            "trigger": "Hypothetical reasoning, statutory conditions, and formal emphasis require mastery of conditional sentences and negative inversion.",
            "concept": "Conditional sentences consist of an If-clause (condition) and a Main clause (result). The Subjunctive Mood expresses wishes, hypothetical states, or formal demands. Inversion places the auxiliary verb before the subject for dramatic or formal emphasis.",
            "rule": "1) Zero Conditional (Universal fact): If + Present Simple, Present Simple; 2) First Conditional (Real possibility): If + Present Simple, Will + V1; 3) Second Conditional (Hypothetical/unreal present): If + Past Simple (were), Would + V1; 4) Third Conditional (Unfulfilled past): If + Past Perfect, Would have + V3; 5) Negative Inversion: When negative adverbials (Seldom, Rarely, Never, Hardly, Scarcely, No sooner) begin a sentence, the auxiliary verb inverts before the subject.",
            "error_bad": "If he would have worked hard, he would have passed.",
            "error_good": "If he had worked hard, he would have passed.",
            "error_reason": "In Third Conditional structures, the If-clause requires Past Perfect ('had worked'), never the modal perfect ('would have worked').",
            "svg": "conditional_tense_matrix.svg",
            "svg_desc": "Conditional Syntax Matrix: Condition Type (Zero, 1st, 2nd, 3rd) -> If-Clause Tense -> Main Clause Modal Vector -> Real vs Hypothetical Dimension.",
            "q3": "Correct the sentence: 'No sooner he entered the hall than the bell rang.'",
            "a3": "No sooner did he enter the hall than the bell rang. (Or: No sooner had he entered the hall than the bell rang: negative inversion required).",
            "q5": "Explain the usage of the Subjunctive Mood 'were' with singular subjects in hypothetical conditions.",
            "a5": "In unreal, hypothetical second conditional clauses, the subjunctive verb 'were' is used for all persons including singular subjects ('If I were the Collector, I would reform the mandi') to signal that the condition is contrary to fact.",
            "q11": "Dissect the four standard conditional sentence patterns and Mixed Conditionals. Explain the syntactic rules governing Subject-Auxiliary Inversion after negative fronting.",
            "a11": "Structure answer into: 1) The conditional typology: Zero, First, Second, Third; 2) Mixed conditionals: linking past action to present consequence; 3) The Mandative Subjunctive in formal administrative proposals ('The committee recommended that he resign'); 4) 45-second diagram mapping the conditional tense pairing; 5) Subject-Auxiliary Inversion triggered by initial negative and restrictive adverbs (Hardly, Scarcely... when; No sooner... than; Seldom; Not only); 6) MPPSC past question walkthrough; 7) Conclusion."
        },
        {
            "code": "G12",
            "title": "Question Tags, Short Responses & Interrogative Syntax",
            "trigger": "Question tags are ubiquitous in spoken English and test subtle grasp of auxiliary polarity and pronoun referencing.",
            "concept": "A question tag is a mini-question added to the end of a declarative statement, seeking confirmation or agreement.",
            "rule": "1) Polarity Reversal: Positive statement takes a Negative tag; Negative statement takes a Positive tag; 2) Auxiliary Matching: The tag must use the auxiliary verb present in the statement (or do/does/did if no auxiliary exists); 3) Pronoun Matching: The subject of the tag must be a personal pronoun matching the statement's subject; 4) Special Cases: 'I am' -> 'aren't I?'; Imperatives taking 'will you?' or 'won't you?'; 'Let's' taking 'shall we?'.",
            "error_bad": "He is very intelligent, isn't it?",
            "error_good": "He is very intelligent, isn't he?",
            "error_reason": "The tag must match the masculine personal pronoun subject 'he', not the impersonal 'it'.",
            "svg": "question_tag_polarity_rules.svg",
            "svg_desc": "Question Tag Polarity Seesaw: Positive Statement [+] requires Negative Tag [-] (e.g. He is -> isn't he?). Negative Statement [-] requires Positive Tag [+] (e.g. He isn't -> is he?).",
            "q3": "Add the correct question tag: 'Let's begin the administrative meeting, ______?'",
            "a3": "shall we?",
            "q5": "What is the question tag for: 'I am late today' and why is 'am not I' incorrect?",
            "a5": "The correct tag is 'aren't I?'; English phonology does not possess a contracted form for 'am not I', making 'aren't I' the standard grammatical substitute in negative tags.",
            "q11": "Explain the rules governing Question Tags for sentences containing semi-negative adverbs (hardly, scarcely, seldom, rarely) and indefinite pronouns (everyone, someone, nobody).",
            "a11": "Structure answer into: 1) The core polarity reversal mechanism; 2) Semi-negative adverbs treating the statement as negative, requiring a positive tag ('He seldom visits, does he?'); 3) Indefinite pronouns denoting people taking plural pronoun 'they' in the tag ('Everyone attended, didn't they?'); 4) 45-second diagram illustrating the polarity switchboard; 5) Imperative sentence tags: polite requests vs reprimands; 6) Ten tricky MPPSC question tag transformations; 7) Conclusion."
        },
        {
            "code": "G13",
            "title": "Vocabulary Mastery: Greco-Latin Etymology & Morphology",
            "trigger": "Rote-memorizing thousands of dictionary words is impossible; understanding Greco-Latin root morphemes decodes ten words from a single root.",
            "concept": "Morphology studies the structure of words. Most formal English academic and administrative vocabulary is built from Latin and Greek Roots, Prefixes, and Suffixes.",
            "rule": "1) Root: The base core carrying primary semantic meaning (e.g. 'Dict' = to speak: dictate, predict, verdict, contradict); 2) Prefix: Placed before root to modify direction or negation (e.g. 'Bene' = good: benefit, benefactor, benevolent; 'Mal' = bad: malevolent, malfeasance); 3) Suffix: Placed after root to determine grammatical part of speech (-tion = noun, -ify = verb, -ous = adjective).",
            "error_bad": "He committed an act of malfeasant.",
            "error_good": "He committed an act of malfeasance.",
            "error_reason": "'Malfeasant' is an adjective or agent noun; the preposition 'of' requires the abstract noun form 'malfeasance'.",
            "svg": "etymology_root_tree.svg",
            "svg_desc": "Etymological Morphological Tree: Prefix (Direction/Negation) + Greek/Latin Root (Core Meaning) + Suffix (Part of Speech Identifier).",
            "q3": "Define the root 'Omni' and provide three English words derived from it.",
            "a3": "'Omni' means 'all' or 'everywhere': Omniscient (all-knowing), Omnipotent (all-powerful), and Omnipresent (present everywhere).",
            "q5": "Explain the etymological components and meaning of the administrative word 'Bureaucracy'.",
            "a5": "Derived from French 'bureau' (desk, office) and Greek 'kratos' (rule, power), literally signifying rule by desk officials or administrative apparatus.",
            "q11": "Analyze how mastering ten essential Greco-Latin roots (such as Chron, Path, Morph, Loqu, Vert, Bene, Mal, Greg, Sci, Jur) empowers an aspirant to decipher over one hundred advanced words.",
            "a11": "Structure answer into: 1) The cognitive science of morphological word acquisition; 2) Detailed dissection of the 10 roots with 3 derivatives each; 3) Semantic family trees: 'Loqu/Locut' (speak: eloquent, loquacious, circumlocution, colloquium); 4) 45-second diagram showing prefix-root-suffix assembly; 5) Distinguishing between antonym prefixes (un-, in-, dis-, a-); 6) Administrative vocabulary applications; 7) Conclusion."
        },
        {
            "code": "G14",
            "title": "Synonyms, Antonyms, Homophones & Paronyms",
            "trigger": "Confusing similarly sounding words (paronyms/homophones) in administrative notes causes acute professional embarrassment and legal ambiguity.",
            "concept": "Homophones sound identical but differ in spelling and meaning (cite/site/sight). Paronyms have similar spelling or origin but distinct usages (affect/effect).",
            "rule": "1) Affect vs Effect: 'Affect' is predominantly an active verb meaning to influence; 'Effect' is predominantly a noun meaning the result or outcome (Exception: 'effect' as verb means to bring about change; 'affect' as noun means emotional display); 2) Principal vs Principle: 'Principal' is the chief head or capital sum; 'Principle' is a fundamental moral rule; 3) Compliment vs Complement: 'Compliment' is praise; 'Complement' completes or enhances.",
            "error_bad": "The new industrial policy will positively effect the state.",
            "error_good": "The new industrial policy will positively affect the state.",
            "error_reason": "The sentence requires the transitive verb 'affect' meaning to exert influence, not the noun 'effect'.",
            "svg": "paronym_confusing_words.svg",
            "svg_desc": "Confusing Words Dissection: Affect (Verb: Influence) vs Effect (Noun: Outcome); Principal (Head/Capital) vs Principle (Moral Doctrine); Discreet (Prudent) vs Discrete (Separate).",
            "q3": "Differentiate between 'Discreet' and 'Discrete' with illustrative sentences.",
            "a3": "'Discreet' means prudent, cautious, or confidential ('Be discreet during the inquiry'); 'Discrete' means individually separate and distinct ('The project has four discrete phases').",
            "q5": "Explain the semantic distinction between 'Stationary' and 'Stationery'.",
            "a5": "'Stationary' (with an 'a') means remaining fixed in one place or unmoving; 'Stationery' (with an 'e') refers to writing paper, pens, and office supplies.",
            "q11": "Compile an exhaustive forensic guide to ten pairs of frequently confused paronyms in official and competitive contexts (such as Eminent/Imminent, Judicial/Judicious, Censure/Censor).",
            "a11": "Structure answer into: 1) Definitions and etymological distinctions of each pair; 2) Syntactic contexts where confusion arises; 3) Model sentences for each word in formal administrative prose; 4) 45-second diagram contrasting confusing word pairs; 5) Strategy for eliminating homophone errors in written examinations; 6) MPPSC past exam paper analysis; 7) Conclusion."
        },
        {
            "code": "G15",
            "title": "Phrasal Verbs & Prepositional Idiomatic Collocations",
            "trigger": "Phrasal verbs convey idiomatic meanings that cannot be deduced from the literal definitions of their individual constituent words.",
            "concept": "A phrasal verb consists of a Verb combined with a Preposition or Adverbial Particle (or both), creating a non-compositional unified semantic meaning.",
            "rule": "1) Separable vs Inseparable: Some phrasal verbs allow the object between verb and particle ('turn the light off' or 'turn off the light'; but if object is a pronoun, it MUST separate: 'turn it off'); 2) Common verb stems: Break (down/out/into/up), Call (off/for/on), Put (off/up with/out), Bring (about/up/out), Carry (out/on).",
            "error_bad": "The strike was called out by the union leaders.",
            "error_good": "The strike was called off by the union leaders.",
            "error_reason": "'Call off' means to cancel an event; 'call out' means to summon into action or challenge publicly.",
            "svg": "phrasal_verb_constellation.svg",
            "svg_desc": "Phrasal Verb Constellation for Stem 'CALL': Call On (Visit) + Call Off (Cancel) + Call For (Demand/Require) + Call Up (Summon/Recruit) + Call Out (Challenge).",
            "q3": "State the meaning of the phrasal verb 'Put up with' and use it in a sentence.",
            "a3": "Meaning: To tolerate or endure someone or something unpleasant; e.g., 'An honest officer cannot put up with administrative corruption.'",
            "q5": "Differentiate between 'Break down' and 'Break out'.",
            "a5": "'Break down' means mechanical failure of a machine or emotional collapse of a person; 'Break out' means sudden eruption of a disease, fire, or violent conflict.",
            "q11": "Examine twenty high-frequency phrasal verbs formed from the verb stems 'Bring', 'Carry', 'Come', 'Get', and 'Turn'. Provide one authentic sentence for each.",
            "a11": "Structure answer into: 1) Linguistic anatomy of phrasal verbs; 2) Analysis of 'Bring' (bring about, bring up, bring out, bring round); 3) Analysis of 'Carry' (carry out, carry on, carry through, carry away); 4) Analysis of 'Get' and 'Turn' (turn down, turn up, get over, get by); 5) 45-second diagram mapping phrasal clusters around a central verb; 6) Common pitfalls in examination fill-in-the-blanks; 7) Conclusion."
        },
        {
            "code": "G16",
            "title": "Idioms, Proverbs & Figurative Expressions",
            "trigger": "Skillful deployment of idioms enriches administrative essays and precis writing, while misuse indicates superficial fluency.",
            "concept": "An idiom is a culturally established figurative phrase whose collective meaning cannot be understood from the literal words. A proverb is a short, well-known pithy saying stating a general truth or piece of advice.",
            "rule": "1) Invariance of idiomatic form: Do not alter words or grammatical inflections in established idioms (e.g. 'bite the bullet', never 'chew the bullet'); 2) Contextual appropriateness: Use formal, restrained figurative phrases in administrative writing; 3) Avoid cliches and mixing metaphors.",
            "error_bad": "He was caught red-handed when stealing from the blue sky.",
            "error_good": "He was caught red-handed while stealing the government funds.",
            "error_reason": "Mixing the idiom 'caught red-handed' with the mangled idiom 'out of the blue' creates an absurd mixed metaphor.",
            "svg": "idiom_etymology_compass.svg",
            "svg_desc": "Idiomatic Cultural Heritage: Nautical Origins (Burn Bridges, Loose Cannon) + Legal Origins (Bona Fide, Quid Pro Quo) + Theatrical Origins (Break a Leg, Steal the Show).",
            "q3": "Explain the meaning and origin of the idiom 'Bite the bullet'.",
            "a3": "Meaning: To face a grim or painful situation with courage and fortitude; originated from wounded soldiers biting on a lead bullet during battlefield surgery before anesthesia.",
            "q5": "Use the idiom 'To read between the lines' in a complete administrative context.",
            "a5": "'The senior diplomat read between the lines of the ambiguously worded treaty, discovering the hidden trade concessions buried in the annexure.'",
            "q11": "Analyze twenty classical English idioms frequently tested in competitive civil services examinations. Explain their etymological origins and provide model contextual sentences.",
            "a11": "Structure answer into: 1) The role of figurative language in advanced comprehension and answer writing; 2) Dissection of 20 idioms across governance, law, and diplomacy (e.g. Achilles' heel, Hobson's choice, burn the midnight oil, storm in a teacup, apple of discord); 3) Historical origin anecdotes for enhanced memory retention; 4) 45-second diagram categorizing idioms by theme; 5) Guidelines for incorporating proverbs into MPPSC essay introductions; 6) Model exercises; 7) Conclusion."
        },
        {
            "code": "G17",
            "title": "Reading Comprehension Mastery: Skimming, Scanning & Inference",
            "trigger": "Unseen comprehension passages test speed, analytical deduction, vocabulary in context, and inferential synthesis under severe exam time limits.",
            "concept": "Reading comprehension evaluates three distinct reading capabilities: 1) Literal comprehension (retrieving explicitly stated facts); 2) Inferential comprehension (deducing underlying assumptions, tone, and implications); 3) Critical evaluation (assessing the author's purpose and argumentative validity).",
            "rule": "1) Skimming: Rapidly reading the introductory and concluding sentences of each paragraph to construct a mental map of the passage; 2) Scanning: Searching for specific keywords (dates, numbers, technical terms) to answer direct factual questions; 3) Answering from the text: Never import outside knowledge; answers must be strictly grounded in the passage's stated or implied evidence.",
            "error_bad": "Copying entire monolithic paragraphs word-for-word from the passage as the answer.",
            "error_good": "Synthesizing the core factual point in one concise, grammatically complete sentence in the aspirant's own words.",
            "error_reason": "Verbatim copying demonstrates lack of comprehension and results in poor marks; answers must synthesize facts concisely.",
            "svg": "reading_comprehension_pyramid.svg",
            "svg_desc": "Reading Comprehension Analytical Pyramid: Level 1: Skimming (Structure & Central Idea) -> Level 2: Scanning (Targeted Data Retrieval) -> Level 3: Deep Inference (Author's Tone & Tone).",
            "q3": "What is the strategic difference between 'Skimming' and 'Scanning' in reading comprehension?",
            "a3": "Skimming is reading rapidly to grasp the overall structure and central theme; Scanning is darting eyes across the text to locate a specific datum, date, or keyword.",
            "q5": "How should an aspirant identify the 'Tone of the Author' in an unseen passage?",
            "a5": "By examining the adjectives, adverbs, and rhetorical devices used by the author: whether objective, critical, satirical, celebratory, didactic, or skeptical.",
            "q11": "Formulate a step-by-step methodology for cracking difficult unseen comprehension passages in MPPSC Paper 5. Provide an annotated sample passage with five model analytical questions and answers.",
            "a11": "Structure answer into: 1) The time allocation strategy (reading questions first vs reading text first); 2) Paragraph mapping and identifying topic sentences; 3) Techniques for inferring contextual meanings of unfamiliar words; 4) 45-second diagram mapping the reading hierarchy; 5) A complete 250-word sample administrative passage on governance; 6) Five model questions: factual, inferential, vocabulary-in-context, tone identification, and title suggestion; 7) Model high-scoring answers; 8) Conclusion."
        },
        {
            "code": "G18",
            "title": "Precis Writing: The 1/3rd Rule & Rule of Synthesis",
            "trigger": "Precis writing is the ultimate test of executive communication: distilling an extensive document into its essential core without losing meaning.",
            "concept": "A Precis is a concise summary of the essential facts and arguments of a longer text. It is NOT an outline or paraphrasing; it is an independent, continuous, polished piece of prose.",
            "rule": "1) The One-Third Constraint: The precis must be approximately one-third the length of the original passage (+/- 5 words); 2) Suitable Title: Must capture the central thematic core in 3-5 words; 3) Strict Rule of Synthesis: Never copy verbatim sentences from the original; use own words; 4) Taboo Elements: Zero personal opinions, zero external examples, zero rhetorical questions, and zero direct speech quotes; 5) Tense and Person: Written in third person, reported past tense.",
            "error_bad": "Writing a precis of 120 words for a 150-word passage and including 'In my opinion...'",
            "error_good": "Writing a precisely counted 50-word synthesis titled 'Sustainable Urbanization' in objective third-person prose.",
            "error_reason": "Violates the one-third length rule and introduces prohibited subjective personal commentary.",
            "svg": "precis_distillation_funnel.svg",
            "svg_desc": "Precis Distillation Pipeline: Original Text (300 Words) -> Strip Illustrations, Analogies & Quotes -> Identify Main Thesis -> Draft Synthesis (100 Words) -> Title Formulation.",
            "q3": "State the standard length requirement of an official Precis relative to the original passage.",
            "a3": "A precis must be approximately one-third (1/3rd) of the total word count of the original passage.",
            "q5": "What elements of the original passage MUST be eliminated during precis writing?",
            "a5": "Illustrations, anecdotes, rhetorical figures, direct quotations, statistical digressions, and redundant repetitions must be ruthlessly excised.",
            "q11": "Demonstrate the complete 5-stage workflow of professional Precis Writing: from initial reading and skeleton outline to rough draft, word tally, and final polished copy. Provide a complete worked example with title and word count table.",
            "a11": "Structure answer into: 1) The 5-stage workflow (First read, Second read with underlining, Skeleton notes, Rough draft with word count adjustment, Final fair copy); 2) Rules for formulating an impactful title; 3) Language conventions: third person, indirect narration, formal cohesive devices; 4) 45-second diagram illustrating the precis funnel; 5) A complete original passage (240 words); 6) The final fair precis (80 words) with title and explicit word-tally verification; 7) Common examiner penalties; 8) Conclusion."
        },
        {
            "code": "G19",
            "title": "Official Report Writing & Administrative Communication",
            "trigger": "Civil servants communicate findings, inspect disaster sites, and submit policy evaluations through formal official administrative reports.",
            "concept": "An official report is an objective, structured presentation of factual findings, root causes, and actionable recommendations regarding a specific situation or event.",
            "rule": "1) Standard Format: Heading/Title, To/From metadata, Date and Reference number, Introduction (terms of reference), Findings of Fact (numbered sections), Analysis, Conclusion, and Actionable Recommendations; 2) Neutral Objective Tone: Written in impersonal third person and passive voice; 3) Chronological and logical progression supported by evidence.",
            "error_bad": "Writing a report as an emotional personal diary entry: 'I was horrified to see the broken bridge...'",
            "error_good": "Writing objectively: 'An on-site technical inspection of the bridge revealed severe structural failure in the third pier due to hydraulic scour.'",
            "error_reason": "Official reports demand objective, dispassionate technical findings, not personal emotional outpourings.",
            "svg": "official_report_layout.svg",
            "svg_desc": "Standard Official Report Anatomy: Header & Reference No. -> Terms of Reference -> Methodology -> Factual Observations -> Root Cause Analysis -> Actionable Recommendations -> Signature.",
            "q3": "Name the essential concluding section of an official administrative inspection report.",
            "a3": "Actionable Recommendations (numbered, specific, and assigned to designated authorities for implementation).",
            "q5": "Why is personal subjective language strictly prohibited in official investigative reports?",
            "a5": "Personal subjectivity compromises judicial impartiality and administrative objectivity; reports must rely strictly on verifiable empirical evidence and statutory rules.",
            "q11": "Draft a comprehensive Model Official Report from a Sub-Divisional Magistrate (SDM) to the District Collector regarding an inquiry into an industrial chemical leak at a manufacturing plant. Adhere strictly to formal administrative formats.",
            "a11": "Structure answer into: 1) Standard MP Government administrative report header; 2) Official reference number and date; 3) Terms of reference and constitution of inquiry team; 4) Factual chronology of the industrial incident; 5) Technical findings regarding safety compliance; 6) 45-second diagram illustrating the report structure hierarchy; 7) Liability assessment under environmental protection laws; 8) Five numbered, actionable recommendations (compensation, safety audits, statutory sanctions); 9) Formal official sign-off."
        },
        {
            "code": "G20",
            "title": "Hindi-to-English & English-to-Hindi Administrative Translation",
            "trigger": "Translation in MPPSC Paper 5 bridges the gap between state Hindi governance and national legal/administrative English frameworks.",
            "concept": "Translation is the transfer of semantic meaning, cultural nuance, and legal intent from a Source Language (SL) to a Target Language (TL). It requires contextual fidelity rather than literal, word-by-word mechanical substitution.",
            "rule": "1) Legal and Administrative Lexicon: Official terms must use established statutory equivalents (e.g. 'अधिसूचना' = 'Notification'; 'परिपत्र' = 'Circular'; 'यथास्थिति' = 'Status Quo'; 'राजपत्र' = 'Gazette'); 2) Syntactic Word Order Shift: Hindi follows Subject-Object-Verb (SOV); English follows Subject-Verb-Object (SVO). Failing to restructure the word order produces garbled translation; 3) Idiomatic Naturalness: The translated text must read like natural, native prose in the target language.",
            "error_bad": "Literal translation: 'उसका दिमाग खराब है' translated as 'His brain is bad.'",
            "error_good": "Contextual translation: 'He has lost his mind.' or 'He is out of his senses.'",
            "error_reason": "Literal word-for-word translation creates ridiculous non-idiomatic sentences; translation must capture contextual semantic intent.",
            "svg": "translation_sov_svo_bridge.svg",
            "svg_desc": "Syntactic Translation Bridge: Hindi SOV Pattern [Subject + Object + Verb] -> Restructuring -> English SVO Pattern [Subject + Verb + Object] with Official Lexical Mapping.",
            "q3": "Translate into official English: 'इस अधिसूचना को तत्काल प्रभाव से लागू किया जाता है।'",
            "a3": "This notification comes into force with immediate effect.",
            "q5": "Explain the major structural difference between Hindi and English syntax that translators must navigate.",
            "a5": "Hindi follows the Subject-Object-Verb (SOV) sentence structure with postpositions, whereas English strictly follows the Subject-Verb-Object (SVO) structure with prepositions, requiring complete syntactic rearrangement during translation.",
            "q11": "Translate a complex 100-word Hindi official government gazette passage regarding agricultural procurement and MSP into formal administrative English. Annotate ten specific technical terms.",
            "a11": "Structure answer into: 1) Principles of statutory administrative translation; 2) Source text (authentic MP Government notification on crop procurement); 3) Line-by-line syntactic analysis and transformation from SOV to SVO; 4) 45-second diagram mapping the translation bridge; 5) Polished final English translation; 6) Vocabulary annotation register defining 10 administrative terms (उपार्जन, न्यूनतम समर्थन मूल्य, नोडल एजेंसी, देयता, पारदर्शिता); 7) Common translation traps in MPPSC Paper 5; 8) Conclusion."
        }
    ]

    for item in modules_eng:
        code = item["code"]
        title = item["title"]
        trigger = item["trigger"]
        concept = item["concept"]
        rule = item["rule"]
        error_bad = item["error_bad"]
        error_good = item["error_good"]
        error_reason = item["error_reason"]
        svg = item["svg"]
        svg_desc = item["svg_desc"]
        q3 = item["q3"]
        a3 = item["a3"]
        q5 = item["q5"]
        a5 = item["a5"]
        q11 = item["q11"]
        a11 = item["a11"]

        a(f"### MODULE {code}: {title}")
        a("")
        a("#### 1. Linguistic Trigger & Problem Diagnosis")
        a(f"{trigger}")
        a("")
        a("#### 2. Grounded Concept: Aman Vashist Functional Grammar Architecture")
        a(f"{concept}")
        a("")
        a("#### 3. Station 1: Syntactic Rules & Structural Hierarchy")
        a(f"{rule}")
        a("")
        a("#### 4. Station 2: Common Error Diagnostic (Right vs Wrong)")
        a(f"- **Incorrect (Common Aspirant Trap)**: *\"{error_bad}\"*")
        a(f"- **Correct (Standard English Syntax)**: *\"{error_good}\"*")
        a(f"- **Grammatical Forensic Rationale**: {error_reason}")
        a("")
        a("#### 5. Station 3: Real Administrative Context & Usage")
        a(f"In official civil service communication and MPPSC examination essays, applying this grammatical principle eliminates ambiguity and projects professional executive competence.")
        a("")
        a("#### 6. Station 4: MPPSC Examination Forensic Error Audits")
        a(f"Frequent exam pattern analysis reveals that Paper 5 questions repeatedly target this exact structural mechanic in sentence correction, fill-in-the-blanks, and transformation sections.")
        a("")
        a("#### 7. Canonical Visual Scaffolding Specification")
        a(f"- **Diagram Identifier**: `{svg}`")
        a(f"- **Visual Architecture**: {svg_desc}")
        a("")
        a("```xml")
        a("<!-- Canonical SVG Scaffolding Blueprint -->")
        a(f"<svg viewBox=\"0 0 900 450\" class=\"lang-diagram\" id=\"{svg.replace('.svg', '')}\">")
        a("  <rect width=\"900\" height=\"450\" fill=\"#090d16\" rx=\"10\"/>")
        a(f"  <text x=\"450\" y=\"40\" fill=\"#38bdf8\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">{title.upper()}</text>")
        a("  <g transform=\"translate(50, 80)\">")
        a("    <rect width=\"240\" height=\"320\" fill=\"#1e293b\" rx=\"8\" stroke=\"#3b82f6\" stroke-width=\"2\"/>")
        a("    <text x=\"120\" y=\"30\" fill=\"#60a5fa\" font-size=\"14\" font-weight=\"bold\" text-anchor=\"middle\">RULE &amp; MECHANISM</text>")
        a(f"    <text x=\"20\" y=\"70\" fill=\"#cbd5e1\" font-size=\"11\">1. Syntactic role</text>")
        a(f"    <text x=\"20\" y=\"100\" fill=\"#cbd5e1\" font-size=\"11\">2. Form vs Function</text>")
        a(f"    <text x=\"20\" y=\"130\" fill=\"#cbd5e1\" font-size=\"11\">3. Operational logic</text>")
        a("  </g>")
        a("  <g transform=\"translate(330, 80)\">")
        a("    <rect width=\"240\" height=\"320\" fill=\"#1e293b\" rx=\"8\" stroke=\"#ef4444\" stroke-width=\"2\"/>")
        a("    <text x=\"120\" y=\"30\" fill=\"#f87171\" font-size=\"14\" font-weight=\"bold\" text-anchor=\"middle\">ERROR DIAGNOSTIC</text>")
        a(f"    <text x=\"20\" y=\"70\" fill=\"#cbd5e1\" font-size=\"11\">1. Common aspirant trap</text>")
        a(f"    <text x=\"20\" y=\"100\" fill=\"#cbd5e1\" font-size=\"11\">2. Misapplied analogy</text>")
        a(f"    <text x=\"20\" y=\"130\" fill=\"#cbd5e1\" font-size=\"11\">3. Correct transformation</text>")
        a("  </g>")
        a("  <g transform=\"translate(610, 80)\">")
        a("    <rect width=\"240\" height=\"320\" fill=\"#1e293b\" rx=\"8\" stroke=\"#10b981\" stroke-width=\"2\"/>")
        a("    <text x=\"120\" y=\"30\" fill=\"#34d399\" font-size=\"14\" font-weight=\"bold\" text-anchor=\"middle\">MPPSC PAPER 5 CORE</text>")
        a(f"    <text x=\"20\" y=\"70\" fill=\"#cbd5e1\" font-size=\"11\">1. Past exam pattern</text>")
        a(f"    <text x=\"20\" y=\"100\" fill=\"#cbd5e1\" font-size=\"11\">2. Model sentence</text>")
        a(f"    <text x=\"20\" y=\"130\" fill=\"#cbd5e1\" font-size=\"11\">3. Perfect score keys</text>")
        a("  </g>")
        a("</svg>")
        a("```")
        a("")
        a("#### 8. MPPSC Examination Model Questions & Answers")
        a("- **3-Marker (15 Words)**:")
        a(f"  *Question*: {q3}")
        a(f"  *Model Answer*: {a3}")
        a("- **5-Marker (50 Words)**:")
        a(f"  *Question*: {q5}")
        a(f"  *Model Answer*: {a5}")
        a("- **11-Marker (200 Words with 45-Second Diagram)**:")
        a(f"  *Question*: {q11}")
        a(f"  *Model Answer Blueprint*: {a11}")
        a("")
        a("---")
        a("")

    a("## SECTION 4: AUDIT CHECKLIST & LANGUAGE VERIFICATION PROTOCOL")
    a("When revising and approving files on `arena/861081c9-mp`:")
    a("1. **Zero-Dash Invariant**: Run `python tools/nodash.py` on every modified HTML and markdown file to verify 0 em/en dashes.")
    a("2. **Visual Scaffolding**: Verify that every English module includes an inline SVG diagram representing syntactic tree hierarchies or decision pathways.")
    a("3. **Pedagogical Freedom**: Apply Aman Vashist functional grammar principles without arbitrary 10-style caps.")
    a("4. **Enforce All Six Forensic Corrections**: Verify that stative verbs, past perfect anchors, transitivity, deictic narration, dangling participles, and precis rules are rigorously followed.")
    a("5. **Stage, commit, and push**: Maintain clean synchronization with `origin/arena/861081c9-mp`.")
    a("")
    a("```bash")
    a("# Deployment commands for Language Specialist on arena/861081c9-mp:")
    a("git pull origin arena/861081c9-mp")
    a("python tools/nodash.py language/english/book/src/*.html")
    a("git commit -m \"fix(english): functional syntax trees and administrative translation across G01-G20\"")
    a("git push origin arena/861081c9-mp")
    a("```")
    a("")

    a("## SECTION 5: MASTER GRAMMATICAL & ADMINISTRATIVE GLOSSARY")
    a("For each technical term below, ensure precise usage throughout G01-G20 text:")
    glossary_lang = [
        ("Adverbial", "A sentence element functioning like an adverb, providing information regarding time, place, manner, or degree."),
        ("Antecedent", "The specific noun or noun phrase to which a subsequent relative pronoun refers back in a sentence."),
        ("Aspect", "A grammatical category describing the temporal contour or completion status of an action (Simple, Progressive, Perfect)."),
        ("Bare Infinitive", "The base form of the verb used without the introductory particle 'to' (e.g. after modals and verbs like let, make)."),
        ("Clausal Subordination", "The syntactic process of linking a dependent clause to an independent clause using subordinating conjunctions."),
        ("Complement", "A word or phrase that completes the grammatical predicate and refers back to the Subject (Subject Complement) or Object."),
        ("Conjunctive Adverb", "An adverbial connective linking two independent clauses with semicolon and comma (however, therefore, consequently)."),
        ("Copular Verb", "A linking verb that connects the Subject directly to a subject complement without expressing an external dynamic action."),
        ("Correlative Conjunction", "Paired conjunctions functioning together to link parallel sentence elements (either/or, neither/nor, not only/but also)."),
        ("Dangling Participle", "A participial modifier that lacks a clear, logical grammatical subject in the sentence, creating absurdity."),
        ("Deictic Shift", "The necessary shift in spatial, temporal, and personal perspective when transforming Direct into Indirect Speech."),
        ("Determiner", "A word that introduces and specifies a noun phrase, including articles, demonstratives, and quantifiers."),
        ("Ditransitive Verb", "A transitive verb that takes two objects: a Direct Object (patient) and an Indirect Object (recipient)."),
        ("Epistemic Modality", "The use of modal verbs to express degrees of certainty, logical probability, or possibility regarding a fact."),
        ("Ergative Verb", "A verb that can be used transitively with an agent or intransitively where the object becomes the subject (e.g. 'The door opened')."),
        ("Finite Verb", "A verb that is marked for tense, person, and number, capable of functioning as the primary root of an independent clause."),
        ("Functional Grammar", "An approach to linguistic study analyzing words based on the structural function they perform rather than rigid form."),
        ("Gerund", "A verbal noun ending in '-ing' capable of functioning as the Subject, Direct Object, or Object of a Preposition."),
        ("Homophone", "Words that share identical pronunciation but differ in orthographic spelling, origin, and semantic definition."),
        ("Intransitive Verb", "A verb that does not require or permit a direct object to complete its grammatical meaning (e.g. arrive, sleep)."),
        ("Inversion", "The syntactic reordering where the auxiliary verb precedes the subject for emphasis or after negative fronting."),
        ("Mood", "The grammatical category indicating the speaker's attitude: Indicative (fact), Imperative (command), or Subjunctive (hypothetical)."),
        ("Morphology", "The linguistic study of the internal structure of words and the rules governing word formation from morphemes."),
        ("Non-Finite Verb", "A verb form not limited by person or number, including Infinitives, Gerunds, and Participles."),
        ("Parallelism", "The requirement that coordinate sentence elements joined by conjunctions must exhibit identical grammatical patterns."),
        ("Paronym", "Words that share similar roots or orthographic forms but possess distinctly different meanings (e.g. affect/effect)."),
        ("Passive Voice", "A clause structure where the patient or recipient of the action is promoted to the grammatical subject position."),
        ("Phrasal Verb", "A multi-word idiomatic verb consisting of a lexical verb combined with one or more prepositional/adverbial particles."),
        ("Precis", "An objective, continuous, and concise summary of a text restricted strictly to one-third of the original passage length."),
        ("Prefix", "An affix attached to the beginning of a root morpheme to alter its meaning, direction, or negation status."),
        ("Proximity Rule", "The syntactic agreement rule where the verb agrees with the closer of two subjects joined by correlative conjunctions."),
        ("Question Tag", "A brief interrogative clause appended to a declarative statement seeking confirmation, following polarity reversal."),
        ("Reported Speech", "The syntactic reconstruction of spoken discourse without using verbatim quotation marks, featuring deictic shifts."),
        ("Stative Verb", "A verb expressing an enduring state, perception, or emotion that is grammatically incompatible with continuous aspect."),
        ("Subjunctive", "The verb form used to express hypothetical scenarios, non-real conditions, or formal administrative mandates."),
        ("Suffix", "An affix attached to the end of a root morpheme to establish its syntactic category or grammatical part of speech."),
        ("Transitive Verb", "A verb requiring one or more objects to complete its semantic sense, capable of passive voice transformation."),
        ("Voice", "The grammatical category expressing whether the subject is performing the action (Active) or receiving it (Passive)."),
        ("Zero Article", "The deliberate grammatical omission of definite and indefinite articles before specific categories of nouns.")
    ]

    for term, definition in glossary_lang:
        a(f"#### Term: `{term}`")
        a(f"- **Formal Definition**: {definition}")
        a(f"- **Administrative Context**: Essential for MPPSC Paper 5 grammatical definitions and answer explanations.")
        a(f"- **Primary Reference**: Aman Vashist Functional Grammar and Standard Administrative English Manuals.")
        a("")

    # Section 6: Official MP Administrative Translation Lexicon
    a("## SECTION 6: OFFICIAL MADHYA PRADESH ADMINISTRATIVE TRANSLATION LEXICON")
    a("Auditor 2 and Language Specialist must enforce accurate official terminology in all translation exercises:")
    a("")
    a("| Hindi Administrative Term | Approved Official English Equivalent | Common Translation Error to Avoid |")
    a("| :--- | :--- | :--- |")
    a("| अधिसूचना (Adhisuchana) | Notification | Never translate as 'Notice' or 'Announcement' |")
    a("| परिपत्र (Paripatra) | Circular | Never translate as 'Circulation' |")
    a("| उपार्जन (Uparjan) | Procurement | Never translate as 'Purchase' or 'Collection' |")
    a("| देयता (Deyata) | Liability | Never translate as 'Debt' in statutory texts |")
    a("| संवितरण (Sanvitaran) | Disbursement | Never translate as 'Distribution' for funds |")
    a("| यथास्थिति (Yathasthiti) | Status Quo | Never translate as 'Same condition' |")
    a("| कार्योत्तर स्वीकृति (Karyottar Swikriti) | Ex-post-facto Approval | Never translate as 'Approval after work' |")
    a("| सक्षम प्राधिकारी (Saksham Pradhikari) | Competent Authority | Never translate as 'Able Officer' |")
    a("| नियम पुस्तिका (Niyam Pustika) | Rule Book / Manual | Never translate as 'Rule Diary' |")
    a("| राजपत्र (Rajpatra) | Official Gazette | Never translate as 'King Paper' |")
    a("| प्रतिहस्ताक्षर (Pratihastakshar) | Countersignature | Never translate as 'Double sign' |")
    a("| कार्यसूची (Karyasuchi) | Agenda | Never translate as 'Work list' |")
    a("| अनंतिम (Anantim) | Provisional / Interim | Never translate as 'Non-final' |")
    a("| अनुकंपा नियुक्ति (Anukampa Niyukti) | Compassionate Appointment | Never translate as 'Mercy Job' |")
    a("| सतर्कता अधिकारी (Satarkata Adhikari) | Vigilance Officer | Never translate as 'Alert Officer' |")
    a("")
    a("### 6.1 Final Quality Gate for Language Specialist")
    a("Every module in G01-G20 must pass this 6-point forensic audit:")
    a("- Point 1: 0 em-dashes and 0 en-dashes confirmed by `python tools/nodash.py`.")
    a("- Point 2: Rigorous application of Aman Vashist Functional Grammar (Form vs Function distinction).")
    a("- Point 3: Contains at least one functional SVG diagram representing syntactic tree hierarchies or decision pathways.")
    a("- Point 4: Accurate application of all six forensic corrections established in Section 2.")
    a("- Point 5: Direct integration of 3-marker, 5-marker, and 11-marker model answer structures tailored specifically to MPPSC Paper 5.")
    a("- Point 6: Complete alignment with official Madhya Pradesh administrative translation lexicons.")

    text = "\n".join(p)
    check_zero_dash(text, "Language Specialist Directive")
    out_path = os.path.join("language", "english", "prompts", "LANGUAGE-SPECIALIST-MASTER-DIRECTIVE-01.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    line_count = len(text.splitlines())
    print(f"[OK] Generated Language Specialist Directive: {out_path} ({line_count} lines)")
    return line_count

if __name__ == "__main__":
    generate()
