# Chapter 01A Source and Coverage Working Ledger

**Status:** In progress and blocked for source coverage and independent review. This is not an audit verdict.
**Input revision:** `ea2f3a1bf28e5083fe0b7891b5bcf79b8c9d7d4b`.
**Inventory:** `polity-New/01-blueprints/master-inventory.json`, SHA-256 `8e539d1f558e91de0ffb484035e733d7befead31e92ea15549fefd78cf3b5ea6`.
**Chapter:** 01A, `01a-trading-company.html`. Inventory IDs: 01A.1 and 01A.2.
**Method:** Opened the rendered chapter, inspected its structural headings and read the source body. Opened the identified local Laxmikanth PDF and extracted its Chapter 1 opening with `pypdf`. Dates and privileges in the older book and inherited research below are leads until independently verified. All locations refer to the input revision above.

## Source register

| ID | Source and locator | Access and use |
|---|---|---|
| OLD-01A | `polity/book/01a-trading-company.html`, sections `#p1-s1`, `#p1-s2`, `#byhand-s1`, `#byhand-s2`, `#drill-part-1`, `#model-01a-10`, `#model-01a-15` and retrieval check. SHA-256 `eb980e07879143d63d62e334654adde47f34d3c48f9373292786b79594b06131`. | Opened. Coverage target and lead only, not independent historical evidence. The rendered page also has generated figures and a revision panel that need separate content reconciliation. |
| SRC-01A | `polity/book/src/01a-trading-company.html`, sections `#p1-s1` and `#p1-s2`. SHA-256 `35a30eebc18d0001b456bf4d02c16f8c4c7d653410d2053e8ca8664401bc1b66`. `polity/src/01a-trading-company.html` is a one-line pointer to this body. | Opened. Source authoring surface, not independent evidence. |
| LAX-8-01 | `polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, Chapter 1, printed page 25, PDF page 25, one-based. SHA-256 `b399e02193b787c06125c66f81a9498bb3c32d9c3f787351b00b40efa948a510`. | Opened and extracted on 2026-10-22. Supports a 1600 charter granted by Elizabeth I, the Company's trading role, and a later 1765 diwani grant. Its opening alone does not establish full charter terms, the Surat details or the 1717 farman. This PDF was examined as one available reference, not silently selected as the user's sole uploaded book. |
| INHERITED-01 | `polity/research/PACK-01/parts/part-01.md`, fact entries F-001 to F-012. | Opened as a research lead. It names a charter, farmans and other records but does not provide accessible primary documents and precise locations sufficient to independently verify each claim. Some statements require scrutiny; do not adopt its confidence labels as verification. |
| BASU-LOCAL | `polity/resource/Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-library.sk, 1lib.sk, z-lib.sk).pdf`. | File opened, but extraction of the first 55 pages produced no matching historical text. Relevant scope, OCR quality and page locations remain unverified. |
| OTHER-SOURCES | Austin, Pandey, official charter and farman sources, official exam archives and the user-selected uploaded reference set. | Relevant edition, accessible location and examined ranges are not yet established. Blocked, not treated as empty. |

## Initial previous-book coverage matrix

The following is a working section-level map, not a completed unit-by-unit audit. `Lead` means the old book makes a claim; it is not an independently verified fact. Each row needs finer-grained factual pins and an independent disposition before closure.

| Coverage ID | Prior book locator and unit | Planned destination | State |
|---|---|---|---|
| C01A-01 | SRC-01A chapter introduction and `#p1-s1`, charter and Company trading start. | Chapter master and 01A.1, Stations 1 and 2. | Partial: only the limited LAX-8-01 claim is checked. |
| C01A-02 | `#p1-s1`, Surat, Roe, settlements, chronology table and later charter renewals. | 01A.1 for its stated scope; chapter master gap GAP-01A-01 for later settlements. | Lead only; instruments and precise dates need primary verification. |
| C01A-03 | `#p1-s1`, 1717 farman, Bengal trade and conflict. | 01A.2, Stations 1 and 2. | Lead only; text of farman and independent historical context not yet opened. |
| C01A-04 | `#p1-s1`, Black Hole, Carnatic conflict and Plassey. | GAP-01A-02; propose chapter-level unit or reviewed subtopic assignment. | Unmapped and unverified, including contested numbers and causation. |
| C01A-05 | `#p1-s2`, charter terms, organisation, London and three presidencies. | GAP-01A-03; chapter master and proposed additional unit. | Unmapped beyond basic charter claim; avoid assuming all details applied in 1600. |
| C01A-06 | `#byhand-s1`, `#byhand-s2`, `#drill-part-1`, `#model-01a-10`, `#model-01a-15` and retrieval check. | Chapter exam map, subtopic Stations 4 and 6. | Existing exercises inventoried by section only; questions, answers, claims and visuals need individual reconciliation. |
| C01A-07 | OLD-01A generated figures, captions and revision panel. | GAP-01A-04, figure-by-figure coverage and factual review. | Not fully inspected. Rendered page includes material about 1764 and 1770, outside the declared 01A period; verify placement instead of assuming it belongs in 01A. |
| C01A-08 | LAX-8-01 Chapter 1 opening, 1600 charter and later diwani reference. | 01A.1, Station 2, and chapter bridge to 01B. | Mapped to opened reference; broader Chapter 1 material belongs to later chapters and requires separate reconciliation. |

## Open findings and blockers

- **GAP-01A-01:** The inventory's two titles do not clearly assign all 1639 to 1717 settlement, governance and charter development material from the old page. Propose a chapter-level coverage unit, then seek disposition on any additional atomic subtopic. Do not silently expand the inventory.
- **GAP-01A-02:** Carnatic conflict, Black Hole and Plassey appear in the old page but lack a clear atomic scope in the inventory. Map or propose an extra unit after independent verification. The old text's simple causal explanations and figures need review.
- **GAP-01A-03:** London organisation, Company governance and presidency comparisons need their own fact-by-fact source checks and an explicit destination.
- **GAP-01A-04:** Rendered figures and revision panel require a separate inventory; some relate to later events. Do not move or discard a visual without a disposition.
- **FIND-01A-01:** SRC-01A at `#p1-s2` describes a charter as granted by Parliament, while its own chapter attributes the 1600 charter to Elizabeth I. LAX-8-01 supports the latter attribution. The intended date and statement in the old book need independent review; do not silently preserve or alter the book.
- **FIND-01A-02:** SRC-01A makes strong causal and period-bound claims about territorial intentions and governance. Their precise scope and wording require primary or permitted scholarly evidence. Do not present them as established by LAX-8-01.
- **BLOCK-01A-01:** Primary text and reliable pinpointed sources for the 1600 charter's precise terms, Surat, Roe, the 1717 farman, dastaks and conflicts are not yet independently opened.
- **BLOCK-01A-02:** The user has not identified the primary uploaded book or complete required reference set. The other applicable source ranges and full old-book content matrix are not complete.
- **BLOCK-01A-03:** No Auditor 1 disposition or independent blueprint review has been requested or received in this session. A request packet is not a review.
- **BLOCK-01A-04:** The existing master criteria's universal historical flag wording conflicts with period accuracy. Request a formal disposition; do not insert an anachronistic flag.

## Claim record

| ID | Narrow claim | Evidence | State |
|---|---|---|---|
| CL-01A-01 | Elizabeth I granted the East India Company a charter in 1600; Laxmikanth describes its trading role and exclusive right of trade. | LAX-8-01, printed page 25, PDF page 25. | Opened secondary source; primary charter still needed for detailed terms. |
| CL-01A-02 | The same source identifies a diwani grant in 1765 and treats it as a later stage in Company power. | LAX-8-01, printed page 25, PDF page 25. | Opened secondary source; primary evidence and precise mechanism needed for the later chapter. |

No other historical claim in this ledger is certified by the claim record. Prepare an Auditor 1 request for the findings and track a real return before any independent review status changes.
