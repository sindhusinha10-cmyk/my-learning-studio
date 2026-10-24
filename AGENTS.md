# Repository Agent Operating Rules & Invariants

## 1. Strict Source & Attribution Invariant
- **Strictly Prohibited**: Never mention, cite, reference, or borrow phrasing from any third-party YouTube channels, unverified online tutoring channels, or informal coaching handles (such as "Bookstawa" or similar). 
- **Canonical Sources Only**: All legal, constitutional, and historical data must be derived exclusively from:
  1. The Constituent Assembly Debates (CAD) official reports.
  2. The Constitution of India (Official Ministry of Law and Justice publication).
  3. Canonical academic authorities: Dr. B.R. Ambedkar's writings, Granville Austin (*The Indian Constitution: Cornerstone of a Nation*), D.D. Basu (*Introduction to the Constitution of India*), Dr. J.N. Pandey (*Constitutional Law of India*), and M. Laxmikanth (*Indian Polity* 7th/8th Edition).
  4. Standard State PSC and UPSC archives (MPPSC past 15-year papers, Ghatna Chakra, standard reference compilations).
- **Proactive Sanitization**: If any legacy draft, prompt, or test file mentions third-party channels or YouTube handles, agents must immediately scrub them and replace them with standard canonical references.

## 2. Punctuation Invariant: Zero-Dash Rule
- **Zero Em-Dashes and En-Dashes**: Never use the em-dash character (`—`) or en-dash character (`–`) in any prose, markdown, or HTML copy. 
- Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet points instead.

## 3. Pedagogical Architecture & Presentation
- **No Monolithic Paragraph Walls**: Never present complex legal or historical phases as unbroken walls of text. Every phase must be subdivided into:
  - **Trigger** (The crisis or historical catalyst)
  - **Mechanism** (The institutional rule, seat formula, or legal machinery)
  - **Outcome** (The formal resolution or constitutional output)
  - **Exam Trap** (Nuances and pitfalls specifically tested by MPPSC / UPSC)
- **Visual-First Layouts**: Every stage (Stage A, Stage B, Stage C) must be accompanied by explicit visual scaffolding:
  - Interactive process steppers / timeline cards.
  - SmartArt style SVG diagrams (radial trees, flowcharts, seat matrices).
  - High-fidelity historical scene cards with callouts for key figures and institutional settings.
- **Hierarchical Headings**: Headings must be assertive, distinct, and cleanly tiered (H1 for chapter, H2 for major institutional modules, H3 for statutory mechanisms, H4 for specific exam clauses).

## 4. Git and Branch Hygiene
- Do not create superfluous batch files or run hanging background loops.
- Keep modifications cleanly compartmentalized: prompt and audit blueprints live in `polity/prompts/`, while rendered textbook modules live in `polity/`.
