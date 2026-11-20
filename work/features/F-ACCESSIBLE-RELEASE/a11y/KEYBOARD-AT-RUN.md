# KEYBOARD-AT-RUN: executed static checks and explicit NOT_RUN record

Feature: F-ACCESSIBLE-RELEASE. Candidates: H20 and H21 staging HTML.
Everything in this file was executed in one session on branch
`arena/deepai-master-factory`, repo `F:/Code by Akshat/mppsc deepai`.
No AT runtime, no browser runtime and no audit tool runtime was executed.
No pass grade is issued anywhere in this document.

## 1. Exact commands run

Environment: Windows, Git Bash, Python 3.13.5 (`python --version` in session).

```
cd "F:/Code by Akshat/mppsc deepai"

# 1. Hash and size verification
sha256sum work/topics/history-modern/legion/staging-h20/h20-staging.html
sha256sum work/topics/history-modern/legion/staging-h21/h21-staging.html
wc -c work/topics/history-modern/legion/staging-h20/h20-staging.html \
      work/topics/history-modern/legion/staging-h21/h21-staging.html

# 2. Structure probes (grep counts): html tag, section/h1..h6/table/svg/figure/
#    th/td/script/nav/main/header/footer/aside open tags, role= values,
#    @media print, tabindex, class forms containing "twin" and "sr-only",
#    caption, scope, img, on* handlers, a href, button, input, aria-label(ledby),
#    svg inner title/desc, break-* and page-break-* declarations.

# 3. Precise th vs thead disambiguation (Python, same logic kept in the script):
grep -o '<th[ >]'  -> 33 (h20), 36 (h21)
grep -o '<thead'   -> 10 (h20),  9 (h21)

# 4. Static checker (this feature's script, stdlib only)
cd work/features/F-ACCESSIBLE-RELEASE/a11y
python static_a11y_check.py \
  "F:/Code by Akshat/mppsc deepai/work/topics/history-modern/legion/staging-h20/h20-staging.html" \
  > static_a11y_h20.txt 2>&1                      # exit 0
python static_a11y_check.py \
  "F:/Code by Akshat/mppsc deepai/work/topics/history-modern/legion/staging-h21/h21-staging.html" \
  > static_a11y_h21.txt 2>&1                      # exit 0

# 5. Screen reader binary availability checks
ls "/c/Program Files/NVDA"                       # No such file or directory
ls "/c/Program Files (x86)/NVDA"                 # No such file or directory
ls "/c/Program Files/freedomscientific"          # No such file or directory
ls "/c/Program Files (x86)/freedomscientific"    # No such file or directory
ls "/c/Windows/System32/Narrator.exe"            # exists (OS component)
where narrator                                   # C:\Windows\System32\Narrator.exe

# 6. Browser binary availability checks
ls "/c/Program Files/Google/Chrome/Application/chrome.exe"        # exists
ls "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" # exists
```

## 2. Per-candidate result table (real measured numbers)

| Check | H20 | H21 |
|---|---|---|
| sha256 vs brief expectation | **MISMATCH** (measured `a5845432fb7a5e088fd7bbb734527e74...`, brief said `...34528e74...`, one hex digit apart at position 25) | MATCH (`28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49`) |
| Size, encoding | 170160 bytes, utf-8 | 113668 bytes, utf-8 |
| `html lang` | `en` | `en` |
| Headings (total / h1,h2,h3) | 100 / 1,12,87 | 65 / 1,12,52 |
| Heading level jumps | 0 (starts at h1) | 0 (starts at h1) |
| Landmarks | header 1, footer 1, main 0, nav 0, aside 0, landmark `role=` 0 | identical pattern |
| Positive tabindex | 0 | 0 |
| Focusable elements total | 0 | 0 |
| `img` without alt | 0 images total, 0 missing alt | 0 images total, 0 missing alt |
| SVG total / missing name signals | 3 / 0 (all: `role="img"` + `aria-labelledby` to existing `-title` and `-desc` ids) | 2 / 0 (same pattern) |
| Tables / without caption | 10 / **4** (indexes 6,7,8,9, all in `#h20-companion`) | 9 / 0 |
| `th` total / without scope | 33 / 0 | 36 / 0 |
| `thead` / `scope=` attrs | 10 / 33 | 9 / 36 |
| Twin blocks: class contains "twin" | 6 elements (3x `twin`, 3x `twin-label`) | 2 elements (2x `svg-twin`) |
| Twin blocks: class contains "sr-only" | **0 elements** (`.sr-only` defined in CSS line 40 but never applied) | **0 elements** (same) |
| script tags / inline on* handlers | 0 / 0 | 0 / 0 |
| `@media print` blocks | 1 | 1 |
| Pagination props (modern+legacy, all CSS) | break-after 8, break-inside 6, break-before 2, page-break-after 4, page-break-inside 3, page-break-before 1 | break-after 8, break-inside 14, break-before 2, page-break-after 4, page-break-inside 7, page-break-before 1 |

## 3. Findings (static evidence only)

1. **H20 hash mismatch against the brief.** The file on disk is not the byte string the
   brief pinned. Release work must not proceed on an unidentified candidate; the
   controller needs to confirm which hash is authoritative. This is the single most
   important finding of this run.
2. **No `main` landmark in either file.** Content sits in a plain `<div class="container">`.
   Screen reader users get header/footer but no way to jump to chapter content.
3. **4 uncaptioned tables in H20** (the last four, inside `#h20-companion`: leads/no-support,
   numbers, people/bodies, non-claims registers). H21 has full caption coverage.
4. **Header semantics are actually clean**: every `<th>` carries `scope` (33/33 and 36/36),
   every table has `<thead>`. The brief's "43 th elements" figure is a miscount caused by
   matching `<thead` with a `<th` prefix grep; measured truth: 33 `th` + 10 `thead`.
5. **SVG naming is structurally complete** in both files (role=img, aria-labelledby to
   existing title+desc ids, figcaption, plus a visible text twin for each figure).
6. **Twin class naming is inconsistent across chapters**: `twin`/`twin-label` (H20) versus
   `svg-twin` (H21). Any tooling, styling or audit step keyed on one name misses the other.
7. **`.sr-only` is dead CSS in both files**: the rule is defined, zero elements use it.
8. **No interactive content at all** (0 links, buttons, inputs, scripts, handlers, tabindex).
   Keyboard focus order is therefore trivially DOM order today; the real keyboard risk is
   regression when any control is added, and the absence of a skip link in a 100-heading
   document for caret-browsing users.
9. **Contrast was NOT computed.** CSS color pairs were only listed as candidates for audit
   (gray small text `#6B7280` at 0.74-0.78rem is the flagged zone). No ratio was measured.

## 4. NOT_RUN (explicit, with reasons)

| Item | Status | Reason |
|---|---|---|
| Real screen reader runs (NVDA, JAWS) | NOT_RUN | NVDA and JAWS are not installed (all four standard install roots checked, section 1 step 5). Installing is prohibited by task rules. |
| Real screen reader runs (Narrator) | NOT_RUN | `Narrator.exe` exists as an OS component but launching an interactive GUI screen reader with speech output was not performed in this headless sub-agent session. Binary presence is not an AT result. |
| Keyboard-only human traversal | NOT_RUN | No human operator in this session; requires a person tabbing through a live browser and recording order. |
| Browser accessibility-tree / computed-name inspection | NOT_RUN | Chrome and Edge binaries exist but were never launched in this session; no runtime evidence was collected. |
| Automated audit tool runs (axe-core, Lighthouse, Accessibility Insights) | NOT_RUN | Not installed; no network and no installs permitted per task rules. |
| Contrast ratio measurement | NOT_RUN | No tooling executed for it in this session; only raw CSS values were read. |
| Mobile viewport rendering | NOT_RUN | Requires launching a browser at emulated widths; not done. |
| Print-to-PDF pagination proof from these two files | NOT_RUN | No browser runtime; and for H20 the candidate identity itself is unresolved (hash mismatch). |

No AT result, no audit score, and no compliance grade is claimed by this document or by
`static_a11y_check.py`. The script is a static prober over file bytes; its output is
evidence for review, not a verdict.
