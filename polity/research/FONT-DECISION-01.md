# Font decision 01: the handwriting face, settled with numbers

**Written 30 October 2026.** It answers question 1 of `polity/blueprints/rounds/R4-facsimile.md`, which until now read: "Which handwriting face, and under what licence?" and then offered a fallback stack because no face had been chosen.

**The decision, in four lines.**

1. **Kalam Regular, version 2.001, SIL Open Font License 1.1, self hosted from `polity/assets/fonts/`.**
2. **Two files, script split: 22,336 bytes for Latin and 109,320 bytes for Devanagari.**
3. **Devanagari is included, so the MPPSC models use the same face as the UPSC models and R6's fallback clause does not fire.**
4. **No bold, no light. Emphasis is underline, strike and margin note, never a second weight.**

---

## 1. The evidence, opened rather than remembered

Every row below was read from the repository that publishes the family, on 30 October 2026. The path is given so it can be re-read.

| What | Value | Where it was read |
|---|---|---|
| Family, licence, category | Kalam, OFL, HANDWRITING | `api.github.com/repos/google/fonts/contents/ofl/kalam/METADATA.pb` |
| Designer | Indian Type Foundry | same |
| Weights shipped | 300, 400, 700 | same, three `fonts {}` blocks |
| Script subsets | menu, devanagari, latin, latin-ext | same, four `subsets` lines |
| Copyright | Copyright (c) 2014 Indian Type Foundry (info@indiantypefoundry.com) | same, and `ofl/kalam/OFL.txt` line 1 |
| Full file size | `Kalam-Regular.ttf` 427,360 bytes, sha256 begins `57cecb63d4608019` | `api.github.com/repos/google/fonts/contents/ofl/kalam` |
| Licence text | SIL Open Font License 1.1, 4,373 bytes upstream, "Reserved Font Name" appears only as the definition clause at line 33, never declared in the copyright line | `ofl/kalam/OFL.txt` |
| Pre subset files | `@fontsource/kalam` 5.3.0, licence field OFL-1.1, shasum `bbb96db1d1dd8a505b1bde949bcfdfe842d44082` | `registry.npmjs.org/@fontsource%2Fkalam` |

**The Reserved Font Name point is the one that decides whether we may subset at all.** The OFL forbids modification under a reserved name. This family declares none, and the licence that the package ships names the two source files in its first line without adding one. So the pre subset files may be shipped as they are, under the family name, with `OFL.txt` beside them. That is what `polity/assets/fonts/` now holds.

## 2. What is actually inside the two files

Measured with `fontTools` 4.68.0 against the bytes now in the repository, not against a description of them.

| Measurement | Latin file | Devanagari file |
|---|---:|---:|
| Bytes | 22,336 | 109,320 |
| Base64 characters when inlined | 29,784 | 145,760 |
| Glyphs | 223 | 698 |
| ASCII printable present | 95 of 95 | 0 |
| Devanagari codepoints present | 0 | 94 of 128 |
| Rupee sign U+20B9 | no | **yes** |
| Curly quotes U+2018, U+2019, U+201C, U+201D | yes | no |
| Bullet U+2022 | yes | no |

**The 34 absent Devanagari codepoints, named so nobody meets them on a page:** U+0900, 0904, 090E, 0912, 0929, 0934, 093A, 093B, 0946, 094A, 094E, 094F, 0951 to 0957, 095F, 0971, 0973 to 097F. These are the obsolete short vowels, the Vedic accent marks, and the letters added for Sindhi and Kashmiri. **Every letter, matra, anusvara, visarga, nukta, virama, danda, double danda, OM and all ten Devanagari digits are present.** Hindi and Sanskrit answer text is fully covered.

**One absence that changes a drawing rule.** `U+2192 RIGHTWARDS ARROW` is not in the family. The Latin subset carries only U+2191 and U+2193, up and down. **So every arrow on a facsimile page must be drawn as SVG path, which is already what `28-handwritten-rule.md` requires**, and no arrow may be typed as a character. This is now a reason and not only a style.

## 3. Why the alternative faces are worse, and by how much

| Candidate | Bytes | Devanagari | Verdict |
|---|---:|---|---|
| **Kalam** | 22,336 Latin, 109,320 Devanagari | yes, 94 codepoints | **chosen** |
| Caveat, variable | 403,648 | no, subsets are cyrillic, cyrillic-ext, latin, latin-ext | rejected: no Devanagari means R6's clause fires and the MPPSC models break into a system serif mid page |
| Patrick Hand | 214,772, one static file | no, latin only | rejected: same reason, and it is five times the Latin cost |
| "Bradley Hand", "Segoe Print", the stack in R4 | 0 | per device | rejected as the primary choice: the face changes on every device and in every export, so the same page is a different page on a phone |

**The stack still has a job, as the second name and not the first.** `font-family:"Kalam","Segoe Print","Bradley Hand",cursive`. If the file fails to load, something handwriting shaped still appears and the page does not look broken while the report says it is fine. Section 5 exists because of that sentence.

## 4. The cost, page by page

**131,656 bytes for the whole family, both scripts, which is less than one of the photographs in `polity/assets/img/`.**

- A page that shows a UPSC model page in English loads **22,336 bytes**.
- A page that shows an MPPSC model page in Hindi loads **131,656 bytes**, because the browser fetches the second file only when a Devanagari character is on the page.
- A page with neither loads **nothing**, because the `@font-face` rules reach no character. This is why the two rules may sit in `notes.css` without a condition.

## 5. Where the rules go, and the trap that is waiting there

`polity/assets/notes.css` today contains **zero `url()` references**. This font is the first asset URL to enter that stylesheet, and the stylesheet is **inlined into the page** by both builds:

- `tools/build_book.py` line 384 writes `<style>{CSS}</style>` into pages that live in `polity/book/`, where assets are reached as `../assets/`.
- The site build puts pages in `polity/` beside `assets/`, where the same font is `assets/fonts/`.

**A hardcoded `url(assets/fonts/...)` therefore works on one build and silently falls back to the stack on the other, and the page still looks handwritten, so the bug ships.** Two rules follow.

1. **The CSS carries a token, not a path.** `url({{A}}fonts/kalam-latin-400-normal.woff2)`, and each build replaces `{{A}}` with its own prefix, exactly as the figure code takes a `prefix` argument today.
2. **A checker fails the build when the URL does not resolve.** `tools/check_fonts.py` walks every built page, reads each `@font-face` block, resolves each `url()` against that page's own directory, and exits 1 on the first missing file, printing the page and the resolved path. An `@font-face` whose file cannot be found is worse than no `@font-face`, because it lies quietly.

### 5.1 The two rules, verbatim, ready to paste

```css
@font-face{
  font-family:"Kalam";font-style:normal;font-weight:400;font-display:swap;
  src:url({{A}}fonts/kalam-latin-400-normal.woff2) format("woff2");
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,
    U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:"Kalam";font-style:normal;font-weight:400;font-display:swap;
  src:url({{A}}fonts/kalam-devanagari-400-normal.woff2) format("woff2");
  unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+20F0,U+25CC,
    U+A830-A839,U+A8E0-A8FF,U+11B00-11B09;
}
```

**Note the order.** The Devanagari rule is listed second and covers U+20B9, the rupee sign, so a rupee figure inside a Hindi sentence takes the Devanagari file and a rupee figure inside an English sentence takes the Latin file. Neither file draws it, the browser picks by range, and both are correct.

### 5.2 The single file export

`tools/onepage.py` writes one page with the stylesheet inlined and nothing beside it. **A `url()` pointing at `assets/fonts/` is dead in that export.** Two options, and the decision is the first:

1. **Inline as data URI when the page carries a facsimile.** The Latin file costs 29,784 base64 characters and the Devanagari 145,760. A chapter page is already 950 KB, so **+30 KB for an English model page and +176 KB for a Hindi one** is acceptable and the exported page keeps its handwriting on any machine.
2. Ship the export with the stack and a page note. Rejected: the export exists precisely for the reader who has no site around the page.

**Measured once, on a local server rooted at `polity/`:** `assets/fonts/kalam-latin-400-normal.woff2` returns **200, 22,336 bytes, `font/woff2`**; the Devanagari file returns **200, 109,320 bytes, `font/woff2`**; `OFL.txt` returns **200, 4,541 bytes, `text/plain`**. The server sends the right type without a configuration change, which is the part that usually goes wrong on a static host.

## 6. What this settles, and what it does not

**Settled.** R4 question 1, in full: the face, the licence, the file, the size, the two builds, the export. **R6's clause about a Devanagari face is closed**: a licensed face exists, so the MPPSC models are Kalam and the report says so.

**Not settled, and still R4's work.** Question 2, the phone at 360 px. Question 3, whether it is text. Question 4, whether the diagram sits where the argument turns. Question 5, the seven marks in under a minute. **None of those can be answered by a font decision, and the face being right does not make the page right.**

**One thing to expect.** Kalam at 16 to 19 px is narrower and lighter than a system hand, so the same words take fewer pixels and the ruled lines show through more. That is the look wanted, and it also means the line height of 26 px in `notes.css` must not be inherited from the body rule, which is 1.6 and would give a different pitch. **The facsimile block sets its own line height.**

## 7. Reproducing this from nothing

```bash
cd /tmp
curl -s https://registry.npmjs.org/@fontsource%2Fkalam \
  | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['versions'][d['dist-tags']['latest']]['dist']['tarball'])"
# fetch that tarball, then:
tar -xzf kalam-5.3.0.tgz
# the two files used here:
#   package/files/kalam-latin-400-normal.woff2        22,336 bytes
#   package/files/kalam-devanagari-400-normal.woff2  109,320 bytes
#   package/LICENSE                          copy to polity/assets/fonts/OFL.txt
sha256sum package/files/*-400-normal.woff2
#   b79d6614aac600d3bf950ae2...  kalam-devanagari-400-normal.woff2
#   954410601a823f37e219f793...  kalam-latin-400-normal.woff2
```

**If the bytes in the repository ever stop matching those two hashes, the decision must be re-read before the file is used**, because a different file may carry different coverage, and the coverage is what section 2 is about.

## 8. The four lines that go in the report

> **Face.** Kalam Regular 2.001, OFL 1.1, self hosted, two files, 131,656 bytes.
> **Devanagari.** Covered, 94 of 128 codepoints, so R6's fallback did not fire.
> **Prefix.** `{{A}}` replaced per build, `assets/` on the site and `../assets/` in the book.
> **Guard.** `check_fonts.py` resolves every face URL against its own page, exit 1 on a miss.
