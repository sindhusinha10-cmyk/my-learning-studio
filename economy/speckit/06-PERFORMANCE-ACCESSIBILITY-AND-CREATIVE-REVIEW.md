# Performance, Accessibility and Creative Review

## 1. Performance gates

| Measure | Starting gate |
|---|---|
| Generated chapter HTML | Report bytes by file. Investigate any chapter that grows through repeated inline assets rather than shared CSS. |
| Served raster image | Report dimensions, bytes and hash. Compress before serving. A full scene requires a reason when it exceeds the approved batch budget. |
| External requests | Zero for core reading |
| Script | Core reading works with script disabled |
| Build repeatability | Same inputs produce the same reader output and counts |
| Search | Station and ID search returns the correct anchor |

The first Display 02 gold return sets measured budgets. Architecture does not invent a universal byte ceiling before the production build exists.

## 2. Accessibility gates

- Headings follow reading order.
- Category trees use list markup.
- Tables use header cells and captions.
- Equations expose symbol names in text.
- Figures have captions and meaningful alternative text.
- Image pins are keyboard reachable and have a static key.
- Colour is never the only carrier of meaning.
- Focus order follows visual order.
- Phone views restack instead of shrinking text.
- Print views contain the full static content.
- Devanagari shaping is proofed in Hindi terminology and Hindi Mains pages.

## 3. Creative review

Creative review asks whether a clearer representation exists after factual and accessibility gates pass.

| Question | Failure sign |
|---|---|
| Could this visual move to another station by changing only its title? | Generic carrier |
| Does the scene show the actual actor, constraint and result? | Decorative scene |
| Does the table make the comparison faster than prose? | Table used as storage |
| Does the formula block change what the reader can calculate? | Formula as decoration |
| Does the chart reveal a break, contribution or distribution? | Chart repeats one headline |
| Does the category tree expose a boundary or exclusion? | Bullets merely list terms |
| Does the Mains diagram save words and earn its place? | End decoration |
| Does the current card update the station evidence? | Headline pasted into a chapter |

Creative review may send a component back for a richer scene, a better data form, a second panel or a native HTML replacement. It may not add unsupported detail.
