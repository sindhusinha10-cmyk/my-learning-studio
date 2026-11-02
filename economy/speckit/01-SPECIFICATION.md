# Volume 4 Economy Specification

## 1. Product

A generated Economy book for UPSC and MPPSC candidates covering Indian economy, Madhya Pradesh economy, statistics, schemes, current developments, Prelims questions and handwritten Mains answers.

## 2. Primary users

| User | Need |
|---|---|
| UPSC candidate | Concept clarity, data interpretation, current linkage, PYQs and Mains answer production |
| MPPSC candidate | State economy, district application, Hindi terminology, State questions and State answer practice |
| Hindi medium candidate | Searchable Hindi terms, Hindi Mains models and readable Devanagari |
| Auditor | Source, calculation, question, current, image and build traceability by ID |
| Future finance learner | Banking, market infrastructure and investor protection foundations without trading advice |

## 3. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The book contains 26 teaching displays, 156 stations and 624 mapped subtopics |
| FR-02 | Every subtopic has D1 evidence or an approved downgrade |
| FR-03 | Every station has a representation packet matched to its evidence form |
| FR-04 | Every formula station follows the mathematics system or records a no-formula reason |
| FR-05 | Every load bearing claim can receive a fact verdict |
| FR-06 | Every station has a current duty and a review route |
| FR-07 | Every actual question carries provenance, service, stage and subtopic mapping |
| FR-08 | Display 27 separates UPSC and MPPSC Prelims tracks |
| FR-09 | Display 28 provides Tier B blueprints and genuine ink Tier A answers |
| FR-10 | Every visual request resolves to a built reader component or a retired reason |
| FR-11 | Every scheme row resolves to official evidence and a teaching station |
| FR-12 | The reader works for core reading with script disabled |
| FR-13 | Search resolves terms, formulae, stations, schemes, current IDs and question IDs |
| FR-14 | Every generated output can be regenerated from canonical files |

## 4. User story and SpecKit unit system

`USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv` contains 182 product stories: 26 chapter stories and 156 station stories.

`SPECKIT-UNIT-LEDGER-01.tsv` contains 44 implementation units. `SPECKIT-UNIT-STORY-LEDGER-01.tsv` contains 199 Kilo unit stories. Every unit has one file under `economy/speckit/units/` and one scoped strict checker command.

A SpecKit unit is the unit of implementation and reporting. A chapter return may close six station stories and its chapter story only when its chapter unit implementation check and every acceptance criterion pass. Product story counts and unit story counts are separate controls and are never added together as evidence.

## 5. Acceptance language

An acceptance criterion is a command and threshold, a count, a source opening, a recalculation or a named human proof. Adjectives such as good, rich or modern are not acceptance criteria.

Every story needs at least one negative test that would fail on an empty or generic output.

## 6. Out of scope

- Trading advice, stock tips and personal investment recommendations.
- Invented previous year questions.
- Decorative stock imagery.
- A fact carried only by an image.
- A generated face for a named person.
- Hand editing generated reader files.
