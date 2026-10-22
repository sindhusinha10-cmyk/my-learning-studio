# Example return — what a good answer looks like

This is a short, deliberately imperfect sample so you can see the contract working and see how validation reports failures. Ingest it with:

```
python3 tools/ingest_research.py polity/prompts/_example-return.md --chapter 08b --dry-run
```

Note the last two blocks: one has a missing `SOURCE`, one uses "recently". Both are rejected or flagged, which is the point.

---

### [V-01] VERBATIM · Article 14
CLAIM: The State shall not deny to any person equality before the law or the equal protection of the laws within the territory of India.
SOURCE: Constitution of India, Article 14 (unamended since 1950)
DATE: 1950-01-26
CONFIDENCE: high
NOTE: "any person" — includes foreigners and, in some respects, corporations. Wider than Article 15, which says "citizens".

### [J-01] JUDGMENT · Maneka Gandhi v. Union of India
CLAIM: The procedure contemplated by Article 21 must be right, just and fair, not arbitrary, fanciful or oppressive; Articles 14, 19 and 21 are not watertight compartments.
BENCH: 7 judges
SOURCE: (1978) 1 SCC 248
DATE: 1978-01-25
CONFIDENCE: high

### [J-02] JUDGMENT · Davinder Singh v. State of Punjab
CLAIM: States may sub-classify Scheduled Castes and Scheduled Tribes to give preferential treatment to the more backward among them; E.V. Chinnaiah is overruled in effect.
BENCH: 7 judges
SOURCE: 2024 SCC OnLine SC 1682
DATE: 2024-08-01
CONFIDENCE: high
NOTE: Four separate opinions; the lead opinion is by the Chief Justice. Telangana notified implementation first.

### [F-01] FACT · Women in the 18th Lok Sabha
CLAIM: 74 women were elected to the 18th Lok Sabha, against 78 in the 17th.
VALUE: 74 (2024) / 78 (2019)
SOURCE: Lok Sabha Secretariat; PRS Legislative Research
DATE: 2024-06-24
CONFIDENCE: high
NOTE: The 17th Lok Sabha's 78 was 14.4%, the highest share so far.

### [C-01] CURRENT · Electoral bonds struck down
CLAIM: The Supreme Court held the electoral-bond scheme unconstitutional because anonymous funding defeats the voter's right to information under Article 19(1)(a).
WINDOW: A
DATE: 2024-02-15
SOURCE: Association for Democratic Reforms v. Union of India, 2024 SCC OnLine SC 187
CONFIDENCE: high
STATUS: current

### [M-01] MP · Ladli Behna allocation in the 2025-26 budget
CLAIM: The Madhya Pradesh budget for 2025-26 allocated Rs 18,669 crore to the Ladli Behna Yojana.
SLOT: MP-5
SOURCE: MP Finance Department, Budget 2025-26 at a glance
DATE: 2025-03-12
CONFIDENCE: high

### [P-01] PYQ · 2024 Mains GS-II
CLAIM: "Discuss the role of the Election Commission of India in strengthening democracy." (15 marks)
SOURCE: UPSC Civil Services (Main) Examination 2024, GS Paper II
DATE: 2024
CONFIDENCE: medium

### [J-03] JUDGMENT · Sabarimala review
CLAIM: The Supreme Court recently referred the essential religious practices doctrine to a larger bench.
BENCH: 9 judges
DATE: 2019-11-14
CONFIDENCE: medium

### [F-02] FACT · Number of fundamental rights
CLAIM: There are six fundamental rights.
VALUE: 6
DATE: 2026-10-23
CONFIDENCE: high

## GAPS

- Could not verify the exact number of States that have notified SC sub-classification since August 2024; state gazettes are needed.
- The 2025 domicile-reservation judgment (*Tanvi Behl v. Shrey Goel*) needs a neutral citation.
