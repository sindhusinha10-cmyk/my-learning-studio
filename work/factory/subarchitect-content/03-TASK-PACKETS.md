# Task Packets: Content and Research

Status: `PROPOSED`
Owner of this file: Sub-Architect for Content and Research
Date: 2026-11-18 (IST)

A packet is executable only when it has a task ID from a real dispatch. Packets without a task ID are marked `UNSENT` and have produced nothing.

Active child leads are capped at 3. Each lead may spawn at most 3 specialists. Nested delegation availability could not be tested because the dispatch slot was full.

## Packet index

| Packet | Lane | Owner | Reviewer | State |
|---|---|---|---|---|
| `CR-01` H17 source pack plan | History | Sub-Architect | History Reviewer (not dispatched) | Drafted, `UNSENT` review |
| `CR-02` Polity Display 01 duplicate identity memo | Polity | Sub-Architect | Polity Lead (dispatch failed) | Drafted, `SINGLE_MEASUREMENT` |
| `CR-03` 1858 primary source acquisition dossier | History and Polity | Sub-Architect | Owner, then Source Opener (not dispatched) | Drafted, `UNSENT` opening |
| `CR-04` H16 page selection plan | History | Sub-Architect | History Reviewer (not dispatched) | Drafted, `UNSENT` review |
| `CR-05` H17 page opening passes | History | History Lead | Fact checker | `UNSENT` |
| `CR-06` H16 page opening passes | History | History Lead | Fact checker | `UNSENT` |
| `CR-07` 1858 Act and Proclamation opening | History | Source Opener specialist | Reviewer at the same revision | `UNSENT` |
| `CR-08` Polity statute provenance layer | Polity | Polity Lead | Fact checker | `UNSENT` |
| `CR-09` Claim ledger build for H17 | History | History Lead | Reviewer | `UNSENT` |
| `CR-10` Authoring handoff for 1858 r5 | History | Authoring handoff writer | Owner | `UNSENT`, waiting on owner decision |

## CR-01: H17 source pack plan

| Field | Value |
|---|---|
| Inputs | `work/topics/history-1858/evidence/source-register.yaml`; the four registered local files; `work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md` |
| Outputs | `05-H17-SOURCE-PACK-PLAN.md` |
| Owner | Sub-Architect |
| Reviewer | History Reviewer, independent, not dispatched |
| May touch | This directory only |
| Acceptance test | Every page row names a physical page and either an observed printed label or an explicit `UNCONFIRMED_VISUAL`. Every claim row is `CLAIM_CANDIDATE_UNTESTED`. No prose is written. Every source row resolves to a hash in the register. Zero lines of learner copy. |
| Result | Output exists. Acceptance test met on inspection except the independent review, which is `NOT_RUN`. |

## CR-02: Polity Display 01 duplicate identity memo

| Field | Value |
|---|---|
| Inputs | Five files in `polity/book/src/`; `book/CHAPTER-INVENTORY-01.tsv` rows `INV-POL-01` |
| Outputs | `06-POLITY-DISPLAY-01-IDENTITY-MEMO.md` |
| Owner | Sub-Architect, first measurement |
| Reviewer | Polity Lead, second measurement. Dispatch failed, so no independent measurement exists |
| Acceptance test | Byte size, SHA-256, heading inventory, word count, pairwise similarity, numbering collision test, and a structural test for title, style, print CSS, SVG, twin. Recommendation marked `PROPOSED`. An explicit statement of what the measurement cannot establish. |
| Result | Output exists. All measurements are one agent's. Independence is `NOT_RUN`. The memo records `SINGLE_MEASUREMENT`. |

## CR-03: 1858 primary source acquisition dossier

| Field | Value |
|---|---|
| Inputs | `work/topics/history-1858/evidence/gaps.yaml` rows `H1858-G01` and `H1858-G02`; charter out of scope list |
| Outputs | `07-H1858-PRIMARY-SOURCE-ACQUISITION-DOSSIER.md` |
| Owner | Sub-Architect |
| Reviewer | Owner for the route decision, then a Source Opener for the opening |
| Acceptance test | Every route names an issuer, a URL or an access description, a catalogue reference status, a rights status, and what remains to be opened. Every route is `NOT_OPENED`. No route claims to close `H1858-G01` or `H1858-G02`. |
| Result | Output exists. Every route is `NOT_OPENED`. Both gaps remain `OPEN`. |

## CR-04: H16 page selection plan

| Field | Value |
|---|---|
| Inputs | The four registered files; the observed page heads in `02-RESEARCH-LEDGER.md` |
| Outputs | `08-H16-PAGE-SELECTION-PLAN.md` |
| Owner | Sub-Architect |
| Reviewer | History Reviewer, independent, not dispatched |
| Acceptance test | Every section title marked `PROPOSED`. Every page row marked `PROPOSED_WINDOW` or `TEXT_LAYER_RUNNING_HEAD`. No claim asserted. No page number computed. |
| Result | Output exists. Acceptance test met except independent review, which is `NOT_RUN`. |

## CR-05: H17 page opening passes

| Field | Value |
|---|---|
| Inputs | `05-H17-SOURCE-PACK-PLAN.md` |
| Outputs | `work/factory/subarchitect-content/leads/history/H17-PAGE-OBSERVATIONS.tsv` |
| Owner | History Lead |
| Reviewer | Fact checker, different agent |
| May touch | Its own lead directory. No source file, no learner copy |
| Acceptance test | One row per opened page with source key, file hash, physical page, printed label observed by eye, method `OPENED_VISUAL`, and the claim IDs the page was opened for. Any page whose printed label cannot be read is recorded as `LABEL_UNREADABLE` rather than guessed. |
| State | `UNSENT` |

## CR-06: H16 page opening passes

Same shape as CR-05 with the H16 plan as input and `H16-PAGE-OBSERVATIONS.tsv` as output. State `UNSENT`.

## CR-07: 1858 Act and Proclamation opening

| Field | Value |
|---|---|
| Inputs | `07-H1858-PRIMARY-SOURCE-ACQUISITION-DOSSIER.md` and an owner approved route |
| Outputs | A source register entry for the official Act and one for the Proclamation, plus opening records |
| Owner | Source Opener specialist |
| Reviewer | Independent reviewer at the same evidence revision |
| Acceptance test | Provenance recorded as issuer, holding body, catalogue reference, and access date. Physical page count measured. Each cited page has a physical index and an observed printed label. Repeal or amendment history recorded only if an opened page states it. |
| Blocking precondition | Owner approval of a route. Without it this packet must not run. |
| State | `UNSENT` and `BLOCKED` on owner approval |

## CR-08: Polity statute provenance layer

| Field | Value |
|---|---|
| Inputs | The Acts named in Display 01: 1773, 1781, 1784, 1793, 1813, 1833, 1853, 1858, 1861, 1892, 1909, 1919, 1935, 1947 |
| Outputs | A source identity table with issuer, official route, hash, page count, rights state |
| Owner | Polity Lead |
| Reviewer | Fact checker |
| Acceptance test | Every Act row names an official issuer route or is marked `ROUTE_NOT_IDENTIFIED`. No row cites the draft HTML. No row cites the quarantine store. |
| State | `UNSENT` |

## CR-09: Claim ledger build for H17

| Field | Value |
|---|---|
| Inputs | `H17-PAGE-OBSERVATIONS.tsv`, `gaps.yaml` format, `source-register.yaml` |
| Outputs | `work/factory/subarchitect-content/leads/history/H17-CLAIM-LEDGER.yaml` |
| Owner | History Lead |
| Reviewer | Independent reviewer, different model family where possible |
| Acceptance test | Every claim has the twelve fields in `00-CHARTER.md` section 5.1 or is rejected. No claim is `SOURCE_VERIFIED` before review. Every gap that a claim depends on stays listed. |
| State | `UNSENT`, blocked on CR-05 |

## CR-10: Authoring handoff for a possible 1858 r5

| Field | Value |
|---|---|
| Inputs | Verified claim IDs at the chosen revision, the seven-row visual contract, the disposition of F1, F4, F5, F7, and F8 |
| Outputs | A handoff note listing permitted statements, their claim IDs, and the forbidden zone |
| Owner | Authoring handoff writer |
| Reviewer | Owner |
| Acceptance test | Every permitted statement maps to a claim ID. Every forbidden item is named. The handoff does not contain a drafted sentence of learner copy. |
| State | `UNSENT` and `BLOCKED` on the owner decision about an r5 revision |

## UNSENT dispatch prompts

These are the prompts that were written for the two leads and could not be dispatched because the orchestrator reported two active DeepAI subagents. They are preserved so a later turn can send them unchanged.

### UNSENT-A: Polity Lead, duplicate identity measurement

Task: independently measure the identity relationship among `01a-trading-company.html`, `01b-company-rule.html`, `01c-crown-and-transfer.html`, `01a-historical-background.html`, and `01b-crown-rule.html`.

Method: byte size and SHA-256; heading inventory at h1 to h4 with exact numeric prefixes; visible word count; pairwise 8 word shingle Jaccard and both containment ratios; numbering collision and gap detection; a structural test for `<title>`, `<style>`, `@media print`, `<svg>`, class `visual-twin`, U+2014 and U+2013.

Output: one file at `work/factory/subarchitect-content/leads/polity/DUPLICATE-IDENTITY-MEASUREMENT.md`.

Rules: read only apart from that file; no git write; no PDF; no page numbers; zero dashes; `NOT_RUN` for anything unmeasured; `PROPOSED` for anything recommended; no approval language.

### UNSENT-B: History Lead, registered source identity check

Task: verify the local identity of the four registered History sources and confirm their page counts.

Method: SHA-256 and byte size with `hashlib`; page count with `pypdf`; a text-layer class from the agent's own extraction test on four pages per source; a check of whether `history/resource/modern/14.TheRevoltof1857.pdf` appears in `source-register.yaml`.

Output: one file at `work/factory/subarchitect-content/leads/history/SOURCE-HASH-VERIFICATION.md`.

Rules: read only apart from that file; no git write; no quoting of book text; no page citation; physical page count only; zero dashes; `NOT_RUN` for anything unmeasured; no gap closed.

## Dispatch limitation record

| Attempt | Order | Request id | Result |
|---|---|---|---|
| Polity Lead `CR-02` review pass | 1 | `subarch-content-polity-identity-20261118-r1` | Orchestrator error, no task ID |
| History Lead source check | 2 | `subarch-content-history-sourcecheck-20261118-r1` | Orchestrator error, no task ID |
| Polity Lead retry after drafting | 3 | `subarch-content-polity-identity-20261118-r2` | Orchestrator error, no task ID |
| Same retry repeated | 4 | `subarch-content-polity-identity-20261118-r2` | Orchestrator error, no task ID |

Exact error text, identical for all four attempts:

```text
Unable to create delegated task: Two DeepAI subagents or launched threads are already active. Wait for one to finish before starting another.
```

Nested delegation was therefore not exercised and its availability is `NOT_RUN`.
