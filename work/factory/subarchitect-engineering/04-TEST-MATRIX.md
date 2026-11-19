# Test Matrix

Status: PARTIALLY ADMINISTERED
Date: 2026-11-18 (IST)
Parent: `00-CHARTER.md`
Revision under test: `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d` (local HEAD), with the frozen pair read from disk and cross-checked at `6f9aeda`

## 1. How to read this matrix

Every row has one state. There are only four.

| State | Meaning |
|---|---|
| `OBSERVED_PASS` | Administered on the named revision. Command and output are in `records/`. |
| `OBSERVED_FAIL` | Administered and did not pass. |
| `NOT_RUN` | Not administered. Nobody has evidence either way. |
| `BLOCKED` | Cannot be administered until the named dependency resolves. |

`OBSERVED_PASS` is not `PASS`. It means the check ran and passed on that revision with that command. It does not transfer to another revision, and it is not a judgement about content.

A structural result is not factual truth. This sentence is part of the matrix, not a footnote.

## 2. Structural and mechanical checks

| id | Check | Tool | Revision | State | Evidence |
|---|---|---|---|---|---|
| T01 | Static topic validator on frozen r4 | `tools/validate_static_topic.py` | `0ffc7bf3` disk, pair verified | `OBSERVED_PASS` | `records/validator-frozen-r4.stdout.txt` |
| T02 | Static topic validator sweep r1 to r4 | same | `0ffc7bf3` disk | `OBSERVED_PASS` for all four | `records/validator-sweep-r1-to-r4-2026-11-18.txt` |
| T03 | Dash check, repo wide, `work/**` md, yaml, html | Python codepoint scan | `0ffc7bf3` | `OBSERVED_FAIL` | one hit: `work/next-phase/cline/browser-verification.md`. Outside this workstream's write scope. Reported, not fixed. |
| T04 | Dash check on frozen pair | validator internal | `0ffc7bf3` | `OBSERVED_PASS` em 0 en 0 | `records/validator-frozen-r4.stdout.txt` |
| T05 | Hash check, frozen pair, disk | Python sha256 over read_bytes | `0ffc7bf3` | `OBSERVED_PASS` both match freeze register | `records/frozen-hash-check-2026-11-18.txt` |
| T06 | Hash check, frozen pair, at both tips | `git show <ref>:<path>` plus sha256 | `0ffc7bf3` and `6f9aeda` | `OBSERVED_PASS` identical at both | `records/git-recon-2026-11-18.txt` section 4 |
| T07 | Validator rejection harness | `validate-topic-test.py` | fixtures under `fixtures/` | `OBSERVED_FAIL` 4 of 5 cases as required, calculated page not rejected | `records/validator-rejection-test-2026-11-18.txt` |
| T08 | Validator rejects missing twin | harness case | fixture | `OBSERVED_PASS` exit 1 | same |
| T09 | Validator rejects script tag | harness case | fixture | `OBSERVED_PASS` exit 1 | same |
| T10 | Validator rejects em dash | harness case | fixture | `OBSERVED_PASS` exit 1 | same |
| T11 | Validator rejects calculated page | harness case | fixture | `OBSERVED_FAIL` exit 0. No such check exists in the validator. See GAP-ENG-01. | same |

### 2.1 What T01 and T02 do not mean

T01 and T02 both pass, and r1, r2, r3 all pass exactly as r4 does. The validator therefore cannot distinguish a reviewed revision from an unreviewed one. A structural pass is evidence that the page is well formed. It is not evidence that the page was reviewed, and it is not evidence that any claim is true.

## 3. Build checks

| id | Check | Command | Revision | State | Note |
|---|---|---|---|---|---|
| T20 | Webapp production build | `cd webapp && npm run build` | current `0ffc7bf3` | `NOT_RUN` | A prior observation exists at `350bdf3b` only. See `work/factory/BASELINE-BUILD-OBSERVATION.md` |
| T21 | Webapp build reproducibility with lockfile | same, plus lockfile hash | current | `NOT_RUN` | Prior lockfile SHA-256 `8263131d...` was recorded at `350bdf3b`. Not re-verified |
| T22 | Static page standalone render, no bundler | open `draft-r4.html` in a browser | frozen pair | `NOT_RUN` | The page is self contained with inline CSS. No build step is claimed to be required. This claim is untested |
| T23 | Integrated reader route serving the 1858 page | `webapp` route | n/a | `BLOCKED` | Depends on owner decision 4, canonical Polity Display 01 family, and on a Studio route that does not exist |
| T24 | Build at both candidate tips | `npm run build` | `6f9aeda` | `NOT_RUN` | Requires a checkout this workstream may not perform |

T20 through T24 are all `NOT_RUN` or `BLOCKED`. No build claim is made by this record for the current revision.

## 4. Print and offline checks

| id | Check | Method | State | Note |
|---|---|---|---|---|
| T30 | `@media print` block present | validator | `OBSERVED_PASS` | Structural only. It proves the block exists, not that it renders |
| T31 | Print render to PDF, frozen r4 | Chromium print to PDF | `NOT_RUN` | Requires a browser session and a human print check |
| T32 | Print pagination, no orphaned headings | visual inspection of PDF | `NOT_RUN` | |
| T33 | Greyscale readability of the SVG | print to greyscale and inspect | `NOT_RUN` | Prior Auditor 3 record asserts greyscale evidence at r4. Not re-administered by this workstream and not inherited |
| T34 | Offline load, JavaScript disabled | browser with network and JS off | `NOT_RUN` | Prior Auditor 3 record asserts an offline and JS disabled check at r4. Not re-administered |
| T35 | No external asset fetch | validator external `src` and `href` scan | `OBSERVED_PASS` | Structural. Proves no external reference is written, not that none loads |
| T36 | Text-only print twin opt-in via `body.print-text-twin` | render and inspect | `NOT_RUN` | Policy decision 1 exists. No test of it is recorded |

Rows T33 and T34 are deliberately not marked pass. A prior review record exists. This workstream did not administer the check, and the revision under test today has not had it administered. Inheriting a result across revisions is exactly the failure mode the factory rules forbid.

## 5. Accessibility checks

| id | Check | Method | State | Note |
|---|---|---|---|---|
| T40 | SVG has `viewBox` | validator | `OBSERVED_PASS` | 1 of 1 SVG |
| T41 | SVG has unique `title` and `desc` ids | validator | `OBSERVED_PASS` | |
| T42 | `aria-labelledby` targets resolve | validator | `OBSERVED_PASS` | |
| T43 | Adjacent `sr-only visual-twin` present | validator | `OBSERVED_PASS` | twin count 1 equals svg count 1 |
| T44 | Twin carries the six required columns | human read of the twin | `NOT_RUN` | Question, Before, After, Changed or carried over, Source IDs, Qualifier. The validator does not check column semantics |
| T45 | Screen reader run, NVDA | NVDA on Windows | `NOT_RUN` | A4 remains partial. Prior Auditor 3 record says NOT RUN |
| T46 | Screen reader run, JAWS | JAWS | `NOT_RUN` | No licence or session recorded |
| T47 | Screen reader announcement of twin and SVG description duplication | NVDA | `NOT_RUN` | Pilot gate review flags a risk that the twin is announced twice. Not administered |
| T48 | Landmark structure, `main` and `contentinfo` | axe or NVDA landmarks list | `NOT_RUN` | Pilot gate review observes no `main` landmark and the footer inside `article`. Not re-administered |
| T49 | Keyboard only navigation | manual | `BLOCKED` | The page has no interactive controls. The pilot gate review records keyboard as not applicable and not tested. Keep it `BLOCKED` with that reason rather than `PASS` |
| T50 | Zoom to 200 percent reflow | browser zoom plus inspect | `NOT_RUN` | |
| T51 | Automated accessibility scan, axe or similar | axe runner | `NOT_RUN` | No runner is installed in this workspace. Installing one is a separate owner decision |

### 5.1 Screen reader protocol requirement

T45 to T48 cannot be honestly automated. They require a human operator with a screen reader, a recorded script, and a recorded verbatim announcement log. The protocol is in packet `PKT-A11Y-01` in `06-TASK-PACKETS.md`. Until a human runs it, A4 stays `PARTIAL`.

## 6. Responsive checks

| id | Check | Method | State |
|---|---|---|---|
| T60 | 360 px viewport, no horizontal scroll | browser device emulation | `NOT_RUN` |
| T61 | 768 px viewport | browser device emulation | `NOT_RUN` |
| T62 | 1280 px viewport | browser | `NOT_RUN` |
| T63 | Table and matrix overflow handling | browser at 360 px | `NOT_RUN` |
| T64 | Print at A4 and Letter | print preview | `NOT_RUN` |

## 7. Regression checks

| id | Check | Method | State | Note |
|---|---|---|---|---|
| T70 | Frozen pair unchanged by this workstream | hash before and after | `OBSERVED_PASS` | `records/frozen-hash-check-2026-11-18.txt` |
| T71 | Validator behaviour unchanged | run validator on r4 before and after fixture work | `OBSERVED_PASS` | `records/validator-frozen-r4.stdout.txt` output identical |
| T72 | r1 to r3 unchanged by this workstream | hash before and after | `OBSERVED_PASS` | No write touched `work/topics/` |
| T73 | Webapp regression suite | `webapp` test script, if any | `NOT_RUN` | Existence of a test script is not verified |
| T74 | Two candidate tips produce the same 1858 content | normalised compare | `OBSERVED_PASS` | `records/git-recon-2026-11-18.txt` section 6 |
| T75 | Repository dash regression across all produced workstream files | codepoint scan of `subarchitect-engineering/**` | `OBSERVED_PASS` | See section 9 |

## 8. Integration checks

| id | Check | State | Note |
|---|---|---|---|
| T80 | 1858 page reachable from the webapp | `BLOCKED` | No route exists. Depends on owner decision 4 |
| T81 | Studio route serves the topic pack | `BLOCKED` | Studio route is not verified to exist |
| T82 | Sparse checkout and blob filter still functioning | `NOT_RUN` | The partial clone is in use. A `.gitattributes` change could alter it. Untested |
| T83 | Canonical placement commit contains artifact, reviews, decisions, checkpoint, gaps, freeze register | `BLOCKED` | Pilot gate review next action 8. Requires the owner's canonical line |
| T84 | Push range free of files over 100 MB | `NOT_RUN` | No push is proposed, so no range exists to inspect |

## 9. Zero-dash compliance of this workstream

| Check | State | Evidence |
|---|---|---|
| No U+2014 in `work/factory/subarchitect-engineering/**` | `OBSERVED_PASS` | Section 9 command below |
| No U+2013 in `work/factory/subarchitect-engineering/**` | `OBSERVED_PASS` | same |

Command:

```bash
python - <<'PY'
from pathlib import Path
bad = []
for p in Path("work/factory/subarchitect-engineering").rglob("*"):
    if p.is_file() and p.suffix in {".md", ".py", ".yaml", ".txt"}:
        t = p.read_text(encoding="utf-8")
        if "\u2014" in t or "\u2013" in t:
            bad.append(p.as_posix())
print("dash_hits:", len(bad))
for b in bad:
    print("DASH", b)
PY
```

Output at the time of writing is in `records/dash-check-2026-11-18.txt`.

## 10. Gate projection

This section is a projection of what the matrix implies for A1 to A5. It is not a gate verdict.

| Gate | Matrix contribution | Projected state | Why |
|---|---|---|---|
| A1 source | none | `BLOCKED` | Not an engineering gate. Primary Act and Proclamation absent |
| A2 teaching | none | `NOT_RUN` | Not an engineering gate. No human learner probe |
| A3 visual | T40 to T43 only | `BLOCKED` | Structural SVG checks pass. The seven row matrix contract is unmet. Not an engineering gate |
| A4 technical | T01, T04, T05, T30, T35 pass; T45 to T48 not run | `PARTIAL` | Screen reader unadministered |
| A5 release | T05, T06 pass; rights and approval absent | `NOT_RUN` | Rights and owner approval are not engineering artifacts |

## 11. Gaps raised by this matrix

| id | Gap | Severity | Owner of the fix |
|---|---|---|---|
| GAP-ENG-01 | The validator has no check that rejects a page number asserted by arithmetic. T07 and T11 fail because of this | HIGH | Validator developer, packet `PKT-VAL-01` |
| GAP-ENG-02 | The validator cannot distinguish a reviewed revision from an unreviewed one. r1, r2, r3, r4 all pass identically | MEDIUM | Design question for the sub-architect and the content workstream |
| GAP-ENG-03 | No automated accessibility runner is installed | MEDIUM | Owner decision to install, or accept manual AT only |
| GAP-ENG-04 | No print render has been produced for the frozen pair by this workstream | HIGH | Build verifier, packet `PKT-BUILD-01` |
| GAP-ENG-05 | No webapp build exists at the current revision | MEDIUM | Build verifier. Blocked on no checkout permission for the remote tip |
| GAP-ENG-06 | The twin six-column contract is unchecked by any tool | MEDIUM | Validator developer, follow-on packet |
| GAP-ENG-07 | One pre-existing dash violation outside this workstream at `work/next-phase/cline/browser-verification.md` | LOW | Owner of that file |
| GAP-ENG-08 | No regression suite is verified to exist in `webapp` | MEDIUM | Build verifier |
