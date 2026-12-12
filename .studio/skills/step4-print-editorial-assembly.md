name: step4-print-editorial-assembly
description: Assemble final manuscript, editorial pass, and print-ready PDF with page layout

---

## Purpose
Take crafted chapters and assemble the full print-ready book: front matter, consistent typography, figures placed correctly, page numbers, and final PDF.

## When to Use
- All chapters passed Step 3
- Producing a print or pilot PDF
- Re-assembly after editorial fixes

## Checklist
- [ ] Order chapters per accepted TOC
- [ ] Build front matter: title page, copyright, preface, TOC with page numbers
- [ ] Normalize typography: headings, body, captions consistent across chapters
- [ ] Place figures at/near their reference; check no orphaned captions
- [ ] Resolve all cross-references and page-number targets
- [ ] Run editorial pass: spelling, repeated words, broken prose, dangling "see above"
- [ ] Verify dash policy: zero U+2013, zero U+2014 in final text
- [ ] Generate PDF and inspect page breaks, widows/orphans, image DPI
- [ ] Record build manifest (chapter hashes, fonts, tool version)

## Anti-Patterns
- Shipping a PDF without reading it page by page
- Figures floating far from their text
- Final editorial done only on markdown, not on rendered output
- Changing chapter text during assembly without re-verifying claims