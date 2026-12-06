# Review: Perchance AI image plan against repository rights and provenance rules

Reviewer: independent rights and evidence review (this session)
Date of review: 2026-12-07 (repo runtime date basis)
Inputs inspected: AGENTS.md (sections 0, 1, 3.2, 4.2, 6, 7); work/duck-ai-image/STEPS.md; tools/duck_ai_image.py; work/coordination-v1/data/mail/antigravity-avd/*.json (Perchance and image generation mentions); work/backlog/image-pool/ file list.
Scope limits: This is a rules and evidence review, not a factual review of any generated image. No Perchance run exists to inspect. NOT_RUN: live inspection of perchance.org terms pages.

## Verdict

APPROVE_WITH_CONDITIONS.

The plan as recorded in the mailbox already refuses to run Perchance before an Owner rights decision, which is the correct posture. Preparation of a lane (script pattern, steps file) may proceed. No Perchance generation run, and no use of any Perchance output in book surfaces, is acceptable until the conditions below are met. If the Owner decision or the required records cannot be produced, the verdict degrades to REJECT for that run.

## Controlling rules quoted

From AGENTS.md section 1 (sources, rights and traceability):

- "Record source-specific rights and permission before external disclosure. Possession of a PDF is not upload/redistribution permission. Keep secrets and unnecessary personal data out of prompts, logs, client code and Git."

From AGENTS.md section 3.2 (visuals and representations):

- "Generated imagery is illustration, not evidence. An existing image is not automatically authentic. Verify provenance, rights, factual fit, caption and misleading detail before use."
- "Choose diagrams, SVGs, maps, timelines, tables, images or prose when they explain a particular question. Record intended meaning, factual constraints, placement and independent review."

From AGENTS.md section 0 (authority):

- "Follow runtime/system restrictions and the latest explicit owner decisions."

From AGENTS.md section 6 (image lane):

- "Auditor3 is designated image producer after actual capability/availability and task-priority reconciliation. Image work uses kind=image in existing story records and complete reviewed brief; no filler or unsupported historical reconstruction."

From AGENTS.md section 7 (route selection):

- "Select supported low/medium/high effort and suitable domain capability, with the smallest adequate verified permitted free route."

## Question 1: Does AGENTS.md permit automating a third-party website to generate book illustrations?

Not outright, and not by silence. AGENTS.md contains no rule that names or bans third-party site automation for images, but it conditions any use:

1. Section 3.2 requires provenance, rights, factual fit, caption and misleading-detail verification before use. For a third-party generator whose output licensing is unclear, the "rights" leg cannot be verified from possession of the file alone, exactly as section 1 states that possession is not permission.
2. Section 1 requires recorded rights and permission before external disclosure. A book illustration is a publication surface, so external disclosure is intended.
3. Section 0 requires the latest explicit Owner decision to govern. The mailbox record (a7f82af2... and e3f4ff46... in work/coordination-v1/data/mail/antigravity-avd/) shows both sessions independently holding the line: "I will not drive a third-party image site for book illustrations without an explicit Owner rights decision."
4. Automating the site's UI also means accepting or operating under the site's own terms on the user's behalf. Duck.ai precedent (STEPS.md step 7) treats the terms gate as "a deliberate step and must be the owner's decision, not an incidental click". The same logic binds Perchance.

So: permitted only as a conditional lane after an explicit Owner rights decision and completed records. The Chief2 dispatch (56d65257... and f7170e1c...) asking workers to "test automating https://perchance.org/ai-text-to-image-generator" is a peer instruction, not an Owner decision, and cannot substitute for one.

## Question 2: Is "illustration, not evidence" sufficient protection when output licensing is unclear?

No. The label answers the authenticity question only: it stops a generated image being presented as a historical photograph or primary evidence. It does not answer the rights question, which AGENTS.md section 3.2 states separately: "Verify provenance, rights, factual fit, caption and misleading detail before use." Unclear licensing means the rights leg is unverified, and section 1 then blocks external disclosure until rights and permission are recorded.

Records required before any Perchance output is used:

1. Site and lane identity: exact URL, page version or date observed, automation method, and the date of inspection of the site's terms.
2. Terms disposition: what the terms say about output ownership/licensing, saved as raw evidence (separate from reader prose), plus who accepted any terms gate, when, and on whose authorization.
3. Per-image provenance: exact prompt text, generation timestamp, output file SHA-256, real detected format (the Duck.ai lesson: read the format with PIL, never trust the extension), and the generating site and model label as displayed.
4. Factual fit and caption record: intended meaning, placement, caption, accessible equivalent text, and a check for misleading detail, per section 3.2.
5. Story record: kind=image entry in the existing story records with a complete reviewed brief, per section 6.
6. Independent review of the exact produced image by a non-author session, per section 4 and the R2-066 ruling that the creator never accepts its own image.

If the terms cannot be reduced to a recorded, dated statement, the route stays blocked regardless of image quality.

## Question 3: Does the Duck.ai precedent create an evidence obligation for Perchance?

Yes. The Duck.ai lane already set the standard in this repository: STEPS.md records the site identity, the measured procedure, the terms gate as a deliberate owner-level step, the verification command, the failed attempts, and an explicit note that the output "still needs a rights decision and a provenance note". tools/duck_ai_image.py is parameterized and reproducible. Applying a weaker evidence standard to Perchance would create an unexplained double standard inside one repository, which section 1's traceability discipline does not allow. The same minimum set applies: prompt, site identity, terms acceptance record, output hash and real format, timestamp. Perchance arguably needs more, not less, because its output licensing is less clear than a first-party tool's and the mailbox itself states "per image provenance cannot be recovered later".

## Question 4: What explicit Owner decision is required before any Perchance run?

Stated as a decision request, not an assumption:

DECISION REQUESTED OF OWNER: Do you authorize generating raster book illustrations by automating the third-party site perchance.org (ai-text-to-image-generator), including accepting that site's terms on your behalf, given that its output licensing is not verified? If yes, does the Cloudflare Workers AI API route (own key, own terms) take priority, with Perchance admitted only if no API route is admitted? Until you answer, no Perchance generation runs and no existing recorded decision is treated as authorization.

This is genuinely open in the record: no AGENTS.md line, mail file, or backlog file inspected contains an Owner decision on Perchance specifically. Chief2's dispatch to workers is the closest thing and is a peer instruction. Section 4.2 independence and section 0 owner-decision rules both require the actual Owner return to be recorded before the gate closes.

## Question 5: Is there a route that already satisfies rights better than Perchance?

Yes, two, and both are already recorded in the repository:

1. Deterministic inline SVG with sr-only text twins. This is the default book visual lane in the Chief2 master dispatch and the intake note ("The safe lane stays deterministic inline SVG with sr-only text twins"). It has no third-party terms, no unclear output licensing, no per-image provenance recovery problem, and it degrades print and no-JavaScript reading correctly. On rights alone it strictly dominates Perchance.
2. Cloudflare Workers AI by API, if the Owner supplies or authorizes the key. The mailbox records it as "clean provenance, our key, our terms": the operator controls the account, the terms are the operator's own negotiated terms, and per-request provenance is first-party. It still needs its own Owner cost/rights decision and key handling under section 1, but its rights posture is verifiable in a way Perchance's is not.

Perchance is therefore the weakest-rights candidate among the recorded lanes and should be last, not first, consistent with section 7's "smallest adequate verified permitted free route" discipline.

## Recommendation

1. Hold: no Perchance run until the Owner answers the decision request above with an explicit recorded reply.
2. If approved, build the lane on the Duck.ai pattern (parameterized script, STEPS-style record) and collect the six record classes in Question 2 for every image, before any book use.
3. Prefer the order already proposed in the mailbox: inline SVG default, then Cloudflare Workers AI if raster is approved, then Perchance only if no API route is admitted.
4. Preserve raw terms evidence separately from reader prose, and keep zero U+2013/U+2014 in any newly authored files arising from this lane.

## Reviewer limits

NOT_RUN: live fetch of perchance.org terms pages, because this review is document-bound and no Perchance run exists. NOT_RUN: inspection of any Perchance output file. This review establishes rule compliance of the plan, not factual accuracy or fitness of any future image.
