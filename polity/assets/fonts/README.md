# The handwriting face, and its papers

**Two files, one family, one licence. 131,656 bytes in total.**

| File | Bytes | sha256 (first 24) | Serves |
|---|---:|---|---|
| `kalam-latin-400-normal.woff2` | 22,336 | `954410601a823f37e219f793` | Latin, digits, punctuation, rupee sign absent here, arrows up and down |
| `kalam-devanagari-400-normal.woff2` | 109,320 | `b79d6614aac600d3bf950ae2` | Devanagari U+0900 to U+097F, rupee U+20B9, zero width joiner and non joiner |
| `OFL.txt` | 4,541 | | SIL Open Font License 1.1, as shipped with the family |

**Family.** Kalam Regular, version 2.001. Designer Indian Type Foundry. Category HANDWRITING. Copyright (c) 2014 Indian Type Foundry (info@indiantypefoundry.com).

**Licence.** SIL Open Font License 1.1. The copyright line declares **no Reserved Font Name**, so the files may be shipped whole as they are, and the only obligation is that `OFL.txt` travels with them. It travels, in this folder.

**Where these bytes came from.** The npm package `@fontsource/kalam` version 5.3.0, tarball `https://registry.npmjs.org/@fontsource/kalam/-/kalam-5.3.0.tgz`, shasum `bbb96db1d1dd8a505b1bde949bcfdfe842d44082`. The same family is in the Google Fonts repository at `ofl/kalam`, where the full, unsubset file `Kalam-Regular.ttf` is 427,360 bytes.

**Why these two and not the full file.** 427 KB on every page for a face used on exam pages is waste. The Latin subset is 22 KB, which is what the twenty six served history and polity pages would pay. Only a page that shows a Hindi answer needs the Devanagari file, and only those pages will be sent it, through `unicode-range`.

**Do not edit these files.** Replacing one is a decision, and it is recorded in `polity/research/FONT-DECISION-01.md`.
