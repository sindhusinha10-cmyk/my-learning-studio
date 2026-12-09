# Story TOC and Topic Coverage: build plan

Status: PLAN AGREED. No code change yet. Owner gate stays PENDING_M4_REVIEW.

## 0. What exists today (checked on this host)

- `runtime/step1/polity/skeleton.json`: 623 nodes, 622 marked covered, 1 gap, 0 topic
  nodes. The topic spine never ran for Polity, so there is no topic layer at all.
- `runtime/step1/modern-history/skeleton.json`: 20 topic nodes, taken from
  `step1/canonical_topics.json`.
- `canonical_topics.json`: 20 flat polity topics, status
  DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION, no subtopics.
- No `coverage.json` exists anywhere in the project. Topic coverage is not prepared.
  It is not designed in the webapp either: `Step1View.jsx` shows only
  `skeleton.coverage` node counts.
- The 622 of 623 number is not syllabus coverage. It only says that book headings were
  found in the books. That is why the Owner does not accept it.

So the answer to the Owner's question is: topic coverage JSON is not prepared and it is
not designed in the webapp. It must be built.

## 1. Agreed design

1. Fiction is allowed only in the TOC frame: a story segment title and one bridge line.
   Chapter bodies stay 100 percent from books.
2. Story language: English only.
3. A model proposes the arc. Code verifies order, evidence and provenance.
4. Story segments sit above the flat TOC. Segment is level 1, real chapter is level 2.
5. A segment is a frame that gathers every planned topic it covers, not one topic. One
   segment can also link a topic from another subject.

Worked example, the shape the Owner asked for:

```
segment seg-12
  title:    "The Emergency: 21 months that changed the Republic"
  beat:     "A national election is cancelled and the Constitution is tested"
  provenance: REAL
  source_map: [{book_id: pol-03, sheet_start: 512, sheet_end: 549}]
  covers:   polity  Emergency Provisions, Fundamental Rights, Centre-State Relations
            economy  Fiscal federalism, Price control and shortages
  children: real chapter nodes under this segment
```

A frame that no book can support carries `provenance: FICTIONAL` and a note. Its rows
carry `counts_as_coverage: false`. In your example the opening frame is fiction and the
1970 part is real, so the segment reads MIXED and the note says which half is invented.

## 2. Three artifacts, written in one run

### story.json

```
{
  "schema": "step1.story.v1",
  "subject": "polity",
  "segments": [
    {
      "id": "seg-12",
      "order": 12,
      "part": "Part IV The Republic under strain",
      "title": "The Emergency: 21 months that changed the Republic",
      "beat": "A national election is cancelled and the Constitution is tested",
      "provenance": "REAL",
      "fiction_note": "",
      "subjects": ["polity", "economy"],
      "source_map": [{"book_id": "pol-03", "sheet_start": 512, "sheet_end": 549}],
      "children": ["toc-node-id-1", "toc-node-id-2"]
    }
  ]
}
```

`provenance` is REAL, MIXED or FICTIONAL. `fiction_note` is required and non-empty when
provenance is not REAL. A MIXED note names which part is invented.

### coverage.json

The map from syllabus unit to story segment. This file is the single source of the
coverage number.

```
{
  "schema": "step1.coverage.v1",
  "subject": "polity",
  "syllabus": {"file": "step1/syllabus/polity.json", "units": 0},
  "rows": [
    {
      "topic_id": "t-15",
      "topic": "Emergency Provisions",
      "subtopic": "National Emergency",
      "story_segment": "seg-12",
      "story_title": "The Emergency: 21 months that changed the Republic",
      "evidence": [{"book_id": "pol-03", "sheet_start": 512, "sheet_end": 549}],
      "status": "COVERED",
      "provenance": "REAL",
      "counts_as_coverage": true
    }
  ],
  "totals": {
    "units": 0,
    "covered_real": 0,
    "partial": 0,
    "gap": 0,
    "topic_coverage_pct": 0.0,
    "fiction_segments": 0,
    "segments": 0
  }
}
```

Hard rule: `counts_as_coverage` is true only when status is COVERED, provenance is REAL
and `evidence` is not empty. Fiction can hold a place in the story. Fiction can never
hold a point in coverage.

### coverage.md

Human readable table of the same rows, plus a separate list of every fictional segment
and its note. This is the file the Owner reads at the gate.

## 3. Pipeline stages

New modules under `step1/`:

1. `syllabus.py` loads the real syllabus tree for the subject into topic and subtopic
   units. This is the denominator. Polity has 20 flat topics today and needs its full
   MPPSC tree written as data first.
2. `story_builder.py` groups real chapters into segments and orders them into the arc.
   Order comes from era or logic, not from book order. Each segment gets one beat and
   takes the real source ranges of its child chapters.
3. `fiction.py` proposes a frame only where a segment needs a bridge and no source
   exists. Each proposal carries the gap it bridges, the declared marker and a ledger
   check. No invented dialogue, motive or quote.
4. `coverage_map.py` maps each syllabus unit to a segment. It uses the token scorer in
   `topic_spine.py` for the first pass and an explicit override table for the rows that a
   token match cannot place. It writes coverage.json and coverage.md.
5. Gates in `validator_guard.py`:
   - G-STORY-1: every segment has provenance, and a fiction note when it is not REAL.
   - G-STORY-2: every fictional segment appears in the coverage.md fiction list.
   - G-COV-1: topic coverage percent comes from coverage.json rows. Minimum stays 90.
   - G-COV-2: no fiction row counts as coverage.
   - G-COV-3: every syllabus unit appears exactly once in coverage.json.
   - G-COV-4: a segment with no real source range must be FICTIONAL or GAP, never REAL.

## 4. UI

One Step 1 screen, two panes:

- Left: Story TOC. Segment order, title, beat line, provenance badge, covered topic count.
- Right: Topic coverage table. Topic, subtopic, segment, status, evidence, provenance.

Header shows three numbers: covered with real source, partial, gap. One filter: show only
GAP rows. The node percentage stops being the headline number.

## 5. Work order

- P0: polity syllabus data plus `coverage_map.py`, `syllabus.py` and their tests. Gives an
  honest polity topic coverage number from the current TOC, before any story work.
- P1: `story_builder.py` over the real chapters. story.json with REAL segments only.
- P2: `fiction.py` and the declared fiction list, with gates G-STORY-1 and G-STORY-2.
- P3: the two-pane UI and the three numbers.
- P4: run Modern History, Polity and Economy. Report the honest numbers at the gate.

P0 answers your immediate question: is there a topic coverage JSON, and what is the real
polity number. Today the answer is no file and no number.
