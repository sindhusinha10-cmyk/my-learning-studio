# 03. Common PSC book factory

## 1. Factory idea

Every subject uses the same production spine.

Only the subject adapter changes.

The spine controls evidence, structure, visuals, current affairs and exams.

The adapter controls sources, maps, timelines, data and terminology.

## 2. Proposed repository shape

The planner must approve the final paths.

```text
system/
  schemas/
  templates/
  checkers/
  design/
  source-library/
  current-affairs/
  pyq-archive/
books/
  polity/
  history/
  geography/
  economy/
  environment/
  science-technology/
  ethics/
  Madhya Pradesh-gk/
  current-affairs/
```

The current Polity tree remains the migration source.

No folder move should occur during chapter production.

The planner ruling should freeze paths before a second book starts.

## 3. Nine stage lifecycle

| Stage | Name | Output | Gate |
|---|---|---|---|
| S0 | Shelf intake | Book manifest with title page proof and hashes | No file name is treated as identity. |
| S1 | Syllabus spine | UPSC and MPPSC topic map | Every syllabus phrase has a chapter home. |
| S2 | Architecture | Chapter and station plan | Every station has one learning job. |
| S3 | Research packs | Source blocks with opened locators | No block lacks a source or gap. |
| S4 | Visual design | Representation map and plate register | Every fact cluster has a chosen form. |
| S5 | Production | Served chapter files | Station and figure gates pass. |
| S6 | Exam layer | Prelims ledger, drills and handwritten models | Official status is proved. |
| S7 | Audit | Findings closed by checkpoint | No P0 or P1 row remains silent. |
| S8 | Release | Canonical index, reader and status report | Public claim matches evidence. |
| S9 | Update | Current review and correction cycle | Expired rows fail visibly. |

## 4. Shared platform services

### Source library desk

Owns title page identity and edition control.

Owns OCR routing and text quality labels.

Owns the lawful copy and provenance register.

### Current affairs desk

Creates one event row.

Routes the event to every affected subject.

Prevents five books from rewriting the same event differently.

### Visual desk

Owns SVG grammar, maps, timelines and room plates.

Owns rendered type and print checks.

Owns the reusable generator library.

### Exam desk

Owns official papers, keys and question ledgers.

Owns PYQ status across all subjects.

Owns handwritten model quality.

### Hindi desk

Owns terminology, translation and Devanagari rendering.

Reads every Hindi proof on screen.

Owns bilingual consistency checks.

### Madhya Pradesh desk

Owns State Gazette and MPPSC source intake.

Owns State data updates for every subject.

Prevents invented State angles.

### Release desk

Owns the index, reader and generated status.

Owns version notes and correction history.

Owns portfolio dashboard counts.

## 5. Common chapter unit

Every chapter in every book uses twelve steps.

1. Read the syllabus and chapter ledger rows.
2. Inventory facts by station.
3. Open primary or approved sources.
4. Choose the visual representation.
5. Split overloaded teaching units.
6. Build full information visuals.
7. Rewrite prose to solid facts and argument.
8. Place current affairs at the subject home.
9. Add older context and cross subject links.
10. Add drills and exam mapping.
11. Run source, station, figure and link checks.
12. Return screenshots and a representation map.

## 6. Common visual grammar

| Shape | Common form |
|---|---|
| Room or institution | Anatomy and proceeding plate |
| Sequence | Timeline or process flow |
| Comparison | Decision matrix |
| Quantity | Number plate with date and denominator |
| Place | Map with legal, physical or economic route |
| Person or event | Event sheet with cause and result |
| Argument | Mechanism or evidence chain |
| Case or policy change | Before, change, survival and later status chain |

Subject colour and symbols may vary.

Information fields and type floor may not vary.

## 7. Common exam grammar

Prelims items live in a ledger before pages.

Mains drills sit near their teaching stations.

Full handwritten models sit in the final answer lab.

A practice question never receives a PYQ label.

Every item links back to one station.

Every current item links to one current ledger row.

Hindi parity is planned at the ledger stage.

## 8. Cross book graph

Create one shared topic graph.

Use stable event and concept ids.

Examples:

1. Census links Polity, Geography, Economy and Madhya Pradesh GK.
2. A river dispute links Geography, Polity, Environment and Madhya Pradesh GK.
3. A fiscal transfer links Economy, Polity and Madhya Pradesh GK.
4. A court privacy case links Polity, Science and Technology and Ethics.

One event receives one canonical research record.

Each book writes only its own subject consequence.
