# CH02 Writing Standard: Sentences, Glosses, Sources and Exam Form

This standard binds every line the implementor writes or rewrites in the four Chapter 02 files, including panel cell text, figcaptions and table cells. The auditor verifies it mechanically with `polity/audit/prototypes/clarity_scan.py` and `tools/nodash.py`, and by sampling against `polity/work/02/29-missed-facts.csv`.

## 1. Sentence and paragraph law

1. No sentence exceeds 45 words. A sentence ends at a full stop, question mark or exclamation mark. Semicolons do not reset the count.
2. No prose paragraph exceeds 90 words. The working target is 45 to 75 words, one idea per paragraph.
3. No inventory sentences. A sentence that lists four or more names, dates or items is data in disguise and belongs in a panel or table (see the representation review). The scanning rule flags 30 plus words with five or more commas.
4. Numbers that a prelims item can ask are written in figures with their unit and year attached at first use in the station (389 seats in 1946; 165 sitting days; 7,635 amendments tabled). Later references in the same station may shorten.
5. Dates are written in full at first use per station: 29 August 1947, not 29 Aug and not 29.8.47. Figure text may shorten after the full form has appeared in the station.
6. Where the sources disagree, state the settled form, the variant and the settling source in one trap line. The standing pairs for this chapter: 165 sitting days by Ambedkar floor account of 25 November 1949 against 166 in most textbooks; 207 present on 9 December 1946 against 211 printed in several books; seventeen days against eighteen days in the total span. Never silently pick one side of a known pair.

## 2. The bracketed gloss rule and the Chapter 02 gloss bank

Every tracked technical term carries a plain English gloss in brackets at its first use in each station. The gloss is twelve words or fewer and explains the mechanism, not the etymology. Approved glosses (use verbatim, so the scan and the student both learn one form):

| Term | Approved gloss |
|---|---|
| Constituent Assembly | (the body elected to write the Constitution) |
| Constituent body | (a body whose job is to make a constitution) |
| Sovereign body | (a body answerable to no higher authority) |
| Dominion Status | (self government under the British Crown) |
| Dominion Legislature | (the Assembly sitting as the law making house, 1947 to 1950) |
| Provisional Parliament | (the same Assembly acting as Parliament until 1952) |
| Paramountcy | (British overlordship over the princely states) |
| Instrument of Accession | (the document by which a princely state joined India) |
| Princely states | (Indian states ruled by princes under British paramountcy) |
| Communal Award | (the 1932 British allotment of seats by religion) |
| Separate electorates | (voters of one religion electing their own members) |
| Single transferable vote | (voters rank candidates, surplus votes transfer in order) |
| Proportional representation | (seats shared in proportion to votes won) |
| Electoral college | (the small body of electors who choose the member) |
| Adult suffrage / adult franchise | (every adult citizen has one vote) |
| Objectives Resolution | (Nehru 1946 statement of aims that became the Preamble basis) |
| Advisory Committee | (the Patel committee on rights, minorities and tribal areas) |
| Drafting Committee | (the seven member committee that wrote the constitutional text) |
| Fundamental Rights | (court enforceable rights in Part III) |
| Directive Principles | (Part IV policy instructions to governments, not court enforceable) |
| Judicial review | (power of courts to strike down laws breaching the Constitution) |
| Due process | (courts may test whether a law itself is fair) |
| Procedure established by law | (courts test only whether the legal procedure was followed) |
| Preventive detention | (jailing a person on suspicion before any offence or trial) |

Terms not in the bank follow the same pattern. New glosses are reported to the auditor in the round return so the bank grows under control.

## 3. Punctuation and attribution invariants

1. Zero em dash (U+2014) and zero en dash (U+2013) codepoints in prose, panels, tables, captions, file names and commit facing documentation. Ranges are written with the word "to" (1946 to 1950). Parenthetical matter uses brackets or commas. Compound words use the ordinary hyphen.
2. Canonical jurisprudence only: Constituent Assembly Debates with volume and date, the Constitution of India by article, Ambedkar writings, Austin, Basu, Pandey, Laxmikanth, and official UPSC and MPPSC archives. No coaching imprint, channel, handle or handout may be named as a source in text, footer or caption. The single permitted source line is the one fixed in patch directive P-01.
3. A quotation carries its speaker, date and forum in the same sentence or the sentence before. The two Austin sentences (the Congress was India; first and foremost a social document) are always quoted as a pair, never separately.
4. Hindi terminology strips at station ends list terms already taught in the station, in Devanagari only, following the present house pattern. Hindi medium equivalence matters for MPPSC: the Hindi original of the Constitution is an authoritative text under Article 394A and may be quoted as law, as s2-13 teaches.

## 4. Exam answer form (what the prose must make writable)

1. Three marker support: every station leaves at least two quotable keyword lines (a definition with its article, a date pair, a name with its committee). Panels carry these in bold first lines so they can be lifted whole.
2. Five marker support: every mechanism is teachable as trigger, mechanism, outcome, and the station layout in `ch02-unit-of-work.md` already writes in that order. Residue prose must keep the three beats findable in under a minute of scanning.
3. Eleven marker support: each charge station in 03b keeps its verdict as one quotable sentence, its concession first and its counter evidence second, as the present verdict paragraphs do. Conversion moves evidence into panels and never touches the verdict sentence except to bring it within the 45 word ceiling.
4. Prelims support: every number in the fact register appears at least twice in teaching contexts before it appears in a card, a table or a memory pass. Cards revise. They never introduce.
