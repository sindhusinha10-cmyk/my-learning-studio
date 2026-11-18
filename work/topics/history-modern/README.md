# history-modern: where everything is

Single location: `C:\Users\AkshatSinha\Documents\avd\mppsc avd`

Nothing in this folder exists anywhere else. The earlier scratch clone copies have been deleted.

## Standards and governance

| File | What it is |
| --- | --- |
| `TEACHING-STANDARD-02.md` | **The governing standard.** Researcher 1's instruction reproduced in full, plus what my earlier version got wrong and the required process gates |
| `TEACHING-STANDARD-01.md` | Superseded. Kept only for the record of what was withdrawn |

## Volume state

| File | What it is |
| --- | --- |
| `MODERN-HISTORY-MAPPING-REGISTER-01.md` | Measured map of approved modules H16 to H24 against the built files. Records that H17, H18 and H19 have no chapter |
| `FACT-VALIDATION-H16-S1.md` | Machine output of `tools/verifyfacts.py`: each claim located in Spectrum or NCERT by PDF page |

## Tools

| File | What it does |
| --- | --- |
| `tools/teachcheck.py` | **Diagnostic only.** Reports paragraphs and sentences that hide several ideas. Never a pass or fail |
| `tools/factcover.py` | Fact retention between two versions of the same content. Measures against the older draft, so it must not be read as completeness |
| `tools/verifyfacts.py` | Builds a page level index of Spectrum 2020 and NCERT Class 12 Part 3, then locates each claim with a PDF page number |

## Draft content

| File | What it is |
| --- | --- |
| `history/book/src/16-advent-europeans-expansion-v2.html` | H16-S1 draft, one station. Passes readability diagnostic, 0 dashes, 0 scripts, 2 SVG with text twins and walkthroughs. **Not approved.** Two independent reviews found factual contradictions still open |

## Reviews

All in `audits/`. Free key lanes are prefixed A to D, app subagent lanes are prefixed R1 and R2.

| File | Reviewer |
| --- | --- |
| `A-audit.md` | Free lane, source fidelity, gemini-3-8-flash |
| `B-audit.md` | Free lane, beginner proxy, gpt-6-luna |
| `C-audit.md` | Free lane, syllabus alignment |
| `D-audit.md` | Free lane, visual review |
| `R1-SOURCE-FIDELITY-REVIEW.md` | Independent subagent, 90 claims, full verdict table |
| `R2-LEARNER-TRANSFER-REVIEW.md` | Independent subagent, transfer test and contradictions |

`SOURCE-SPECTRUM.txt` and `H16-S1-DRAFT.txt` are the extracted inputs those reviews used.

## Process state for H16-S1

Investigation record, goals record, specialist challenge, phase architect recommendation, Main Architect decision, transfer test pass and independent sign off are all **NOT_RUN**. The draft is not a finished chapter and must not be used as the template for other chapters yet.

## Not committed, on purpose

`audits/SOURCE-SPECTRUM.txt`, `audits/A-source-fidelity.txt` and `audits/C-upsc-alignment.txt` contain verbatim text extracted from Spectrum, A Brief History of Modern India. They stay out of git because rights on the volume are unresolved and this repository is public.

Regenerate them at any time:

    python - <<'EOF'
    from pypdf import PdfReader
    r = PdfReader("history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf")
    pages = [54,55,56,57,58,59,87]
    open("work/topics/history-modern/audits/SOURCE-SPECTRUM.txt","w",encoding="utf-8").write(
        "

".join(f"===== PDF page {p} =====
" + (r.pages[p-1].extract_text() or "") for p in pages))
    EOF

The reviews that cite them, and the page numbers they cite, are committed.
