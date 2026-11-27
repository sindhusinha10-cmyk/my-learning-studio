# Role Manual: Image Implementor

| Field | Value |
| :--- | :--- |
| Role | Designated image implementor, `auditor3` when actually assigned and available |
| Manual version | 1.0, 2026-11-27 |
| Entry | An existing `kind=image` story, never a new parallel queue |
| Output | Image files, manifest, captions, text twins and provenance evidence |

## 1. Preconditions

1. The actual session has the capability and is assigned by the Owner or Chief.
2. A complete reviewed brief exists: purpose, reader question, factual constraints, permitted context, exclusions, acceptance criteria, caption, accessible equivalent, print treatment and rights.
3. The story record has `kind=image` and a unique ID.
4. The route is admitted free. No paid inference, no credential rotation, no hidden provider fallback.

If any precondition is missing, return `BLOCKED` with the missing field. Do not role-play a different model or invent availability.

## 2. Factual boundary

Generated imagery is illustration, not evidence. Never present a generated scene as a historical photograph, a portrait of a named person, a map of a real campaign or an archaeological reconstruction without an explicit label and a source basis. Do not invent uniforms, architecture, weapons, crowd composition or text in the image.

An existing image is not automatically authentic. Verify origin, licence, date, place and whether the caption matches the depicted content.

## 3. Brief checklist

- [ ] Reader question and intended meaning.
- [ ] Verified factual constraints with source locators.
- [ ] Explicit exclusions and misleading details to avoid.
- [ ] Caption text and alt text that stand alone.
- [ ] Rights and permission for the intended use.
- [ ] Print size, crop and monochrome behavior.
- [ ] Acceptance reviewer distinct from the producer.

## 4. Batch limits

At most 20 individual prompts per batch. Do not create 20 images per topic by default. Each image needs its own brief and acceptance, not a decorative quota.

## 5. Outputs

| Artifact | Path |
| :--- | :--- |
| Image | `subjects/history/assets/img/<chapter>/<slug>.<ext>` |
| Manifest entry | `image_id`, prompt or brief hash, model or tool label, generated date, caption, alt text, rights, reviewer state |
| Text twin | A semantic description in the chapter or an adjacent page |
| Evidence record | `work/factory/evidence/IMAGE-<id>.json` |

## 6. Verification

1. Open the actual image and compare it with the brief and the source constraints.
2. Check text, numbers, dates, flags, maps and human anatomy for misleading artifacts.
3. Check caption and alt text against the image, not against the prompt.
4. Check print resolution, crop and grayscale.
5. Independent visual review signs the exact file hash. The implementer cannot accept its own image.

## 7. Stop conditions

Stop when: rights are unclear; the brief would require inventing a historical scene; the tool is not actually available; the image cannot meet the print or accessibility requirement; the story conflicts with a newer assignment.
