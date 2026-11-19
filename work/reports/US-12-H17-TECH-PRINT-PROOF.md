# US-12 H17 Technical Print Proof Report

**Date:** 2026-11-19  
**Frozen Hash:** `4354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a` (prefix: `4354f213`)  
**Chapter:** H17 - The Great Revolt of 1857 and the Central India Resistance  
**Test Environment:** Next.js 14.2.0 dev server at http://localhost:3000/subject/history/chapters/17

---

## 1. Render / Print / AT Test Results

| Criterion | Status | Evidence |
|-----------|--------|----------|
| **Browser Render** | ✅ PASS | Page loads at `/subject/history/chapters/17` with correct H17 metadata (Chapter 17, Part 1, Modern Indian History, P7.5/P14, 100% progress) and full chapter content rendered via `dangerouslySetInnerHTML`. No console errors observed in server-side render. |
| **Print CSS** | ⚠️ PARTIAL | `@media print` block present with rules for `body`, `.station`, `th`, `.station/.mains/.svg-wrap`, `h2/h3/h4`, `table`, `figure`. **Issue:** `.station { page-break-inside: auto; }` (line 44) overrides earlier `page-break-inside: avoid` for `.station`, causing stations to break across pages. |
| **Accessibility (AT)** | ✅ PASS | • 4 SVG figures with `role="img"`<br>• 4 SVGs with `aria-labelledby` referencing `<title id>` and `<desc id>`<br>• 5 `sr-only` accessible twin tables with `class="accessible-twin"`<br>• 4 `<title id>` and 4 `<desc id>` elements properly linked |
| **Zero-Dash** | ✅ PASS | **Em-dashes (U+2014):** 0<br>**En-dashes (U+2013):** 0<br>Verified on both staged manuscript and book HTML |
| **Print-Safe Figures** | ⚠️ PARTIAL | • 4 figures with `.svg-wrap` class having `page-break-inside: avoid`<br>• **Issue:** 9 structural connector lines in timeline diagram use `stroke-width="1"` (should be ≥1.5px for print visibility)<br>• Other structural lines use `stroke-width="2"` or `"3"` ✓ |

### Detailed Findings

#### Print CSS Issue (Line 44 in chapter CSS)
```css
@media print {
  .station, .mains, .svg-wrap { page-break-inside: avoid; }
  .station { page-break-inside: auto; }  /* OVERRIDES avoid - BUG */
}
```
**Impact:** Stations may break across printed pages.  
**Fix:** Remove or change `.station { page-break-inside: auto; }` to `avoid`.

#### Stroke-Width Issue (9 lines in S4 timeline diagram)
Lines 739, 745, 751, 757, 763, 768, 774, 779, 785 use `stroke-width="1"` for vertical connector lines. These are structural (not decorative) and will render too thin in print.  
**Fix:** Change to `stroke-width="1.5"` or `"2"`.

---

## 2. ModeB Persistent Runner Pilot Results

**Overall Status:** ✅ **RUNNER_AVAILABLE**

| Test | Status | Details |
|------|--------|---------|
| **Claim Race Protection** | ✅ PASS | Atomic file-claim (`O_WRONLY|O_CREAT|O_EXCL` via `flag: 'wx'`) ensures only one worker claims a task. Second worker receives `EEXIST` and detects existing claimant. |
| **Idempotency** | ✅ PASS | Idempotency key = SHA256(taskId + inputFileHash). Second run with same input detects existing result file and skips execution. Verified across worker restarts. |
| **Restart Recovery** | ✅ PASS | New process (new `WORKER_ID`) loads persisted state/results, detects existing idempotency key, returns cached result without re-execution. |
| **Route Failure Handling** | ✅ PASS | Priority-ordered free route fallback: `openrouter-nemotron` → `openrouter-gemma` → `coarena-claude` → `coarena-gemini` → `opencode-deepseek` → `opencode-nemotron`. Simulated unavailability of first 2 routes; third route succeeded. No paid fallback, no credentials in Git, no self-approval. |

### Free Routes Tested (Simulated)
| Provider | Models | Priority |
|----------|--------|----------|
| OpenRouter | Nemotron 3 Ultra, Gemma 2 | 1, 2 |
| Coarena | Claude, Gemini | 3, 4 |
| Opencode | DeepSeek, Nemotron | 5, 6 |

### Idempotency Key Verification
- **Task:** `verify-zero-dash-h17`
- **Input File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- **Input Hash:** `4354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a`
- **Idempotency Key:** `7c725322dee65788` (SHA256 prefix)
- **Result:** Cached and reused across 4 test runs

---

## 3. Zero-Dash Verification on Frozen Hash 4354f213

**File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`  
**SHA-256:** `4354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a`

| Check | Count | Status |
|-------|-------|--------|
| Em-dash (U+2014, `—`) | 0 | ✅ PASS |
| En-dash (U+2013, `–`) | 0 | ✅ PASS |

**Method:** Direct Unicode character scan of staged manuscript file.  
**Note:** The book HTML at `history/book/src/17-great-revolt-1857.html` (copied to webapp) also passes zero-dash.

---

## 4. Summary & Recommendations

### Overall Assessment
- **Render/Print/AT:** 3/5 PASS, 2 PARTIAL (fixable CSS issues)
- **ModeB Pilot:** 4/4 PASS → **RUNNER_AVAILABLE**
- **Zero-Dash on 4354f213:** ✅ VERIFIED

### Required Fixes Before Publication
1. **CSS Line 44:** Remove `.station { page-break-inside: auto; }` from `@media print` block
2. **SVG Stroke-Width:** Update 9 connector lines in S4 timeline diagram from `stroke-width="1"` to `stroke-width="1.5"`

### ModeB Runner Deployment Notes
- Pilot demonstrates viable persistent runner with idempotency, claim safety, restart recovery, and free-route fallback
- No paid APIs used; no credentials stored; no self-approval mechanisms
- Ready for integration with Chief/Researcher2 coordination layer

---

**Report Generated:** 2026-11-19T13:35:00Z  
**Test Artifacts:** `work/modeb-pilot/pilot-results.json`, `work/reports/US-12-H17-TECH-PRINT-PROOF.md`