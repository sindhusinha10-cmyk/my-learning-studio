# Coverage Mapping Specification — Topic-to-Story Mapping for Step 1 TOC

## Purpose

Every topic in the Step 1 TOC must have TWO layers:

1. **Actual TOC** — Syllabus topics (Level 1), chapters (Level 2), sections (Level 3). Books are SOURCES, not topics.
2. **Coverage Mapping** — For each topic: storytelling hook, narrative arc, current affairs mapping, exam trends, source books with page ranges.

This ensures:
- Future current affairs can be mapped to the correct topic
- Storytelling is built into the content (hooks, narrative, not just "this is what it is")
- All topics and subtopics are described and mapped
- Current affairs data knows which story/topic it belongs to

---

## Two-Layer Structure

### Layer 1: Actual TOC (Production-Ready)

```
Level 1: Syllabus Topics (e.g., "Constitutional Framework")
  Level 2: Chapters (e.g., "Historical Background of Indian Constitution")
    Level 3: Sections (e.g., "Constituent Assembly Debates on Fundamental Rights")
      Books as SOURCES only: book_id, sheet_start/end, printed_label
      Page numbers in printed_label field — NEVER glued into titles
      Front-matter noise filtered out ("Editor", "Publisher", copyright)
```

### Layer 2: Coverage Mapping (Per Topic)

Each topic gets:
- **Story arc / Hook** — How this topic is taught as narrative ("From colonial oppression to constitutional guarantee...")
- **Current affairs mapping** — Which recent events map to this topic
- **Exam trends** — MPPSC/UPSC/State PSC frequency and marks
- **Source books** — Which book.md files cover this topic with page ranges
- **Subtopics** — Each with their own story arc, books, current affairs mapping

---

## Coverage Mapping Template (Per Topic)

```json
{
  "topic_id": "const_fundamental_rights_001",
  "level": 1,
  "title": "Fundamental Rights",
  "story_arc": "From colonial oppression to constitutional guarantee — how Indians fought for and won basic rights",
  "teaching_hook": "Imagine a British officer can arrest you without trial — that was India before 1950. Here's how we changed it.",
  "books_covering": [
    {"book_id": "laxmikanth_polity", "sheet_start": 145, "sheet_end": 210, "printed_label": "145-210"},
    {"book_id": "basu_constitution", "sheet_start": 89, "sheet_end": 156, "printed_label": "89-156"}
  ],
  "current_affairs_mapping": [
    {"topic": "Article 370 abrogation", "story_connection": "Article 352 emergency provisions — same power, different context"},
    {"topic": "CAA-NRC protests", "relevance": "Article 14 equality, Article 21 life liberty — same rights, new context"}
  ],
  "exam_trends": {
    "mppsc": "3-5 questions/year",
    "upsc": "2-3 questions/year",
    "mark_weightage": "10-15 marks",
    "previous_years": ["2019: Article 32", "2020: Article 21", "2021: Article 356"]
  },
  "subtopics": [
    {
      "topic_id": "const_fr_article12_001",
      "level": 2,
      "title": "Article 12 — Definition of State",
      "story_arc": "Who counts as 'State' — from government bodies to private entities performing public functions",
      "teaching_hook": "Is a private hospital run by government grant a 'State'? Can you sue it for violating your rights?",
      "books_covering": [...],
      "current_affairs_mapping": [...],
      "exam_trends": {...}
    }
  ]
}
```

---

## Subjects Status

| Subject | Books Converted | TOC Status | Coverage Mapping | Owner Accept TOC |
|---------|----------------|------------|------------------|------------------|
| Modern History | 26/27 | Rebuild needed | Not started | PENDING |
| Polity | 19/40 (BELOW 90%) | Rebuild needed + fix book coverage | Not started | PENDING |
| Economy | 136/136 | Not started | Not started | PENDING |

---

## Rules for All Agents

1. **Books are sources, not topics** — never list book titles as Level 1 topics
2. **Page numbers in `printed_label`** — never in topic titles
3. **Every topic needs a story arc** — narrative teaching with hooks, not just "this is what it is"
4. **Every topic needs current affairs mapping** — so future current affairs can be placed correctly
5. **Every topic needs exam trend data** — MPPSC/UPSC/State PSC frequency and marks
6. **ZERO U+2013/U+2014 dashes** anywhere
7. **Never auto-accept Owner gates**
8. **No subagents deployed by Kilo** — only Owner-authorized agents work

---

## Immediate Actions

### Qoder (Modern History)
- Rebuild TOC with syllabus topics as Level 1, books as sources
- Page numbers in `printed_label`, not titles
- Add storytelling hook to each topic
- Add current affairs mapping to each topic
- Commit with `[qoder-step1-toc]` prefix

### Zai (Polity)
- **First**: Fix Step 0 — only 19/40 books converted (47.5%), need 40/40
- **Then**: Fix TOC — books as sources, page numbers in `printed_label`, storytelling hooks
- Commit with `[zai-step1-toc]` prefix

### Freebuff (Economy)
- Wait for Owner Accept TOC
- Then Steps 2-5 with coverage mapping integrated

---

## Owner Action Required

**UI:** http://127.0.0.1:8089/#/step1

1. Review Modern History TOC — **do NOT accept until Qoder fixes it** (books as topics, page numbers in titles)
2. Review Polity TOC — **do NOT accept until Zai fixes Step 0 coverage (19→40 books) AND TOC**
3. Click "Accept TOC" only when satisfied

**C1-04 is BLOCKED** — Printed page labels not observed for 15/15 books. This is an upstream Step 0 issue.

---

## Mail Sent To

- Researcher2 (architect) — coverage mapping specification for review
- Chief1 — for awareness
- Chief2 — for awareness
- antigravity-avd — for awareness
