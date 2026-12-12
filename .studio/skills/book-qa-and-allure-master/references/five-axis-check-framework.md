# Five-Axis Check Framework

Used to judge book artifacts and code. Each axis has a definition, evidence criteria, check method, 1-5 scoring rubric with explicit anchors, and an example finding.

Severity levels: BLOCKER / MAJOR / MINOR. Rule: no PASS while a BLOCKER is open.

---

## Axis 1: bugs_errors

**Definition**: Crashing/wrong output, broken render, invalid YAML/JSON, factual swap, dash violations (U+2013/U+2014 present).

**What counts as evidence**:
- Stack trace or error log from execution
- Render output showing broken layout/missing content
- YAML/JSON lint failure with line:col
- Source quote vs. artifact diff showing swapped fact (e.g., "42nd" vs "44th Amendment")
- Dash scan output showing count > 0

**How to check**:
- Run the artifact (code, render, build) and capture failures
- `yamllint` / `jsonlint` on all config files
- `grep -r $'–\|—' .` for dash violations
- Spot-check 10 factual claims against source evidence

**Scoring (1-5)**:
| Score | Anchor |
|-------|--------|
| 1 | Crashes on load; invalid config; >10 dash violations |
| 2 | Runtime error on key path; 1-10 dash violations; 1 factual swap |
| 3 | Minor render glitch; valid config but warning; 0 dash violations |
| 4 | Clean run; valid config; 0 dash violations; 0 factual swaps in sample |
| 5 | Clean run; valid config; 0 dash violations; 0 factual swaps in full audit |

**Example finding**:
```
SEVERITY: BLOCKER
AXIS: bugs_errors
LOCATION: chapter-3/figure-2.svg:45
EVIDENCE: SVG contains U+2014 em-dash in label text "Figure 2—Overview"
SCORE: 1/5
```

---

## Axis 2: coverage

**Definition**: Every TOC section has content; every claim has an artifact and a test; nothing stubbed.

**What counts as evidence**:
- TOC-to-content map showing 1:1 coverage
- Claim-to-evidence traceability matrix (claim ID -> source quote + artifact)
- Test inventory: each deliverable has at least one automated check
- Stub detection: "TODO", "FIXME", placeholder text, empty sections

**How to check**:
- Parse TOC, walk each section, verify non-empty rendered output
- For each factual claim in prose, demand a source citation and artifact
- Run test suite; verify each chapter/deliverable appears in test results
- `grep -r "TODO\|FIXME\|\[.*\]" --include="*.md" --include="*.svg"`

**Scoring (1-5)**:
| Score | Anchor |
|-------|--------|
| 1 | >30% TOC sections empty/stubbed; no tests; claims uncited |
| 2 | 10-30% gaps; <50% claims traced; <50% deliverables tested |
| 3 | <10% gaps; most claims traced; most deliverables tested |
| 4 | 0% gaps; all claims traced; all deliverables tested; 0 stubs |
| 5 | 0% gaps; bidirectional traceability (claim<->source<->test); mutation testing passes |

**Example finding**:
```
SEVERITY: MAJOR
AXIS: coverage
LOCATION: chapter-5/section-5.3.md
EVIDENCE: TOC lists "5.3 Trap: Off-by-One in Loop Bounds" but section contains only "TODO: add trap"
SCORE: 2/5
```

---

## Axis 3: completeness

**Definition**: Each deliverable is whole — intro, worked example, trap, summary, practice; no dangling references.

**What counts as evidence**:
- Deliverable checklist per type (chapter, figure, table, code sample)
- Cross-reference integrity: every `[[ref]]` or `fig. X` resolves
- Required components present per template (intro, example, trap, summary, practice)
- No "see above/below" without anchor

**How to check**:
- For each chapter: verify 5 required sections exist and are non-trivial (>50 words each)
- For each figure/table: verify caption, alt text, source data, and in-prose reference
- `grep -r "see (above|below|Chapter|Figure|Table)" --include="*.md" | grep -v "\[.*\]"`
- Validate all internal links resolve

**Scoring (1-5)**:
| Score | Anchor |
|-------|--------|
| 1 | >2 required components missing per deliverable; dangling refs >5 |
| 2 | 1-2 components missing; 1-5 dangling refs |
| 3 | All components present but thin (<50 words); 0 dangling refs |
| 4 | All components substantial; 0 dangling refs; all cross-refs anchored |
| 5 | All components exemplary; forward/back references bidirectionally linked; practice has solution |

**Example finding**:
```
SEVERITY: MINOR
AXIS: completeness
LOCATION: chapter-2/figure-4.md
EVIDENCE: Figure caption present but no alt text; prose says "as shown in Figure 4" but no [[fig-4]] anchor
SCORE: 3/5
```

---

## Axis 4: consistency

**Definition**: Same fact stated identically across chapters/subjects; terminology, date formats, table vs. prose agreement (zero text-vs-table contradictions); API-UI parity.

**What counts as evidence**:
- Term glossary: each term has one canonical form; scan for variants
- Date/number format audit: all dates YYYY-MM-DD; numbers same locale
- Table-vs-prose diff: extract every data cell, compare to prose claims
- API-UI parity: every backend route has matching UI test and vice versa

**How to check**:
- Build term index: `grep -oE '\b[A-Z][a-z]+ [A-Z][a-z]+\b' *.md | sort | uniq -c | sort -rn`
- Date format scan: `grep -oE '\d{1,2}[/-]\d{1,2}[/-]\d{2,4}' *.md`
- For each table, script-extract rows and grep prose for same values
- Route inventory: `ls api/routes/` vs `ls tests/ui/`

**Scoring (1-5)**:
| Score | Anchor |
|-------|--------|
| 1 | >5 term variants; date format chaos; >3 table-prose contradictions; API-UI gap >20% |
| 2 | 2-5 term variants; mixed date formats; 1-3 contradictions; API-UI gap 10-20% |
| 3 | 1 term variant; 1 date format slip; 0 contradictions; API-UI gap <10% |
| 4 | 0 term variants; uniform formats; 0 contradictions; 100% API-UI parity |
| 5 | 0 variants; uniform formats; 0 contradictions; 100% parity; contract tests enforce it |

**Example finding**:
```
SEVERITY: MAJOR
AXIS: consistency
LOCATION: chapter-1/table-2.md vs chapter-1/section-1.4.md
EVIDENCE: Table shows "Vidarbha transferred to Maharashtra in 1956"; prose says "stayed in MP until 1960"
SCORE: 2/5
```

---

## Axis 5: quality_improvement

**Definition**: Readability, pedagogy fit, visual clarity — what would a top editor change next.

**What counts as evidence**:
- Readability metrics: Flesch-Kincaid, sentence length, passive voice rate
- Pedagogical fit: example before concept, trap after example, practice matches difficulty
- Visual clarity: font >=12px, contrast ratio >=4.5:1, legend on every multi-series chart
- Editor delta: diff against a professional edit pass (if available) or heuristic checklist

**How to check**:
- Run `textstat` or similar on prose sections
- Verify each chapter follows: hook -> concept -> worked example -> trap -> summary -> practice
- Visual audit: Playwright screenshot + axe-core for contrast; SVG text size check
- Heuristic checklist: passive voice <15%, avg sentence <20 words, one concept per paragraph

**Scoring (1-5)**:
| Score | Anchor |
|-------|--------|
| 1 | FK grade >16; >30% passive; visual failures; structure violated |
| 2 | FK 14-16; 20-30% passive; 1-2 visual issues; structure mostly followed |
| 3 | FK 12-14; 10-20% passive; 0 visual issues; structure followed |
| 4 | FK 10-12; <10% passive; 0 visual issues; structure exemplary; traps are instructive |
| 5 | FK 8-10; <5% passive; visuals publication-ready; structure exemplary; practice has spaced-repetition design |

**Example finding**:
```
SEVERITY: MINOR
AXIS: quality_improvement
LOCATION: chapter-4/section-4.2.md
EVIDENCE: Passive voice 28% (e.g., "The error was caused by..."); avg sentence 24 words; concept introduced before example
SCORE: 2/5
```

---

## Severity Rules

| Severity | Definition | Blocks PASS |
|----------|------------|-------------|
| BLOCKER | Crash, data loss, factual swap, dash violation, missing required component | YES |
| MAJOR | Coverage gap >10%, consistency contradiction, pedagogical structure broken | NO (but must fix before signoff) |
| MINOR | Style slip, thin section, readability slightly off, missing alt text | NO |

**Gate rule**: No artifact marked PASS while any BLOCKER is open across any axis.