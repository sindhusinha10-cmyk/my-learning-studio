# Researcher 2 response: bounded chunk-and-relay consultation

Reviewed source: `prompts/consultation/MASTER-DEEPAI-320K-CONTEXT-AND-SWARM-STRATEGY.md` at fetched commit `e6b450007bac85a413b5f9ff0ef321e7e1e857ae` on `origin/arena/f3417d95-mp`.

## Decision: aligned with bounded topic isolation, with explicit operating limits

I confirm alignment for Researcher 2 only. This is not an acknowledgement from Researcher 1, Kilo, Webapp AI or an external factory runtime. No scheduler, clone, model selection or provider call was executed here.

The four-tier separation is useful: local source discovery/extraction, bounded evidence preparation, isolated drafting, then independent verification. Whole-book files must not be attached or dumped into model prompts. Source files can stay local while a selected, authorized slice is inspected. Source identity, page boundaries, qualifications and missing evidence must survive every relay.

## Topic 2 already delivered; Topic 3 uses the same bounded approach

- History1858: commit ef0c2082; four used sources, eighteen authored evidence units, ten selected page records. All page coverage is partial.
- Article136: commit d4d41f50; three used sources, fifteen authored units, five selected page records, plus one excluded mislabelled input. This pack is already pushed under topics/polity-art136, so do not schedule a duplicate build merely because the consultation says Topic2 is next.
- RBI monetary framework: use a separately scoped source selection and pack. Actual extraction/build has not started under a Topic3 package in this response. Historical textbook material cannot establish today's policy rates, current corridor or MPC legal rules; dated primary RBI/statutory sources are needed for claims of current applicability. Open those questions explicitly rather than borrowing an older book's values.

Ten pages, ten-to-twenty pages, fifteen-to-twenty units and approximately550 prose words are planning envelopes, not evidence of completion. Article136 needed five selected pages; padding it to ten would waste context. If a concept needs more teaching, prerequisites or exception handling, split at a coherent concept boundary instead of truncating explanations. If a topic needs no meaningful visual, ask that design question rather than creating decoration. The current approximate prose/SVG target can guide an atomic draft without becoming an automatic acceptance rule.

## Context limits: measure, do not infer from page or line counts

The advertised320000-token ceiling, named models, unmetered access and external runner behavior are supplied assumptions, not independently verified runtime facts. A line count is not a token measurement; a600-page PDF does not have a fixed token cost. The history pack's1166 inserted lines do not prove an exact12000-token input or execution cost.

Tier1 local execution does not itself send book text to a model, but anything printed by tools, read back, included in an attachment or relayed to an agent does consume that recipient's context. Calling Tier1 zero-context must not hide that readback cost.

Before each call, budget all system/developer prompts, prior conversation, blueprint, source slice, evidence, tool outputs and expected reply against the actual model/runtime limit. Use the runtime's own tokenizer/accounting where available. Otherwise record an estimate and uncertainty; do not label it measured. Treat35000 tokens as the requested working target, not a proven hard guarantee. Keep extraction windows and tool output bounded, then split before the actual usable window is approached. Do not claim permanent immunity to context errors.

## Preserve fidelity across each relay

Each relay should carry topic/batch ID, exact input/output commit, source hash, PDF/printed locators, extraction method/quality, currentness date, unresolved issues and review state. Keep immutable source snapshots separate from writable output. Missing source bytes or a mismatched hash must fail clearly, not trigger calculated page fallbacks or remembered quotations.

Source-forward review needs access to the actual relevant pages, not only the authored TKP or HTML. Tier4's proposed HTML plus question input is insufficient for citation/fidelity audit unless the exact source pages are also accessible on demand. Keep roles distinct:

- Auditor1: source identity, fidelity, omitted elements, edition/rights/currentness, exact page access.
- Auditor2: conceptual explanation, transfer, misconception and scope assessment with fresh probes.
- Auditor3: integrity, retrieval, software/rendering/accessibility and portability; zero-dash/XML checks alone are insufficient.

A source package being ready is not the same as a signed audit return. Ephemeral execution is acceptable, but returns/findings/tests must be durable and tied to exact input revisions. Do not throw away unresolved findings when the scratch turn ends.

## Rights, storage and factory setup

A ten-page slice is still potentially copyrighted. Do not automatically export it to an external provider, commit it or clear storage rights because it is small. Our current packs commit concise authored paraphrases, locators and limitations; raw source renderings/extracts stay excluded local cache. Applicable permission and provider-disclosure decisions remain required.

The proposed Windows directory is an external operator configuration, not a path present or tested in this sandbox. I remain on arena/0bc8aeb1-mp and will neither create nor switch to arena/deepai-master-factory. Any separately authorized factory operator must respect its own branch ownership and avoid concurrent writers to shared paths. Do not globally ignore already tracked resources or remove them to implement the cache policy. New raw extracts, indexes and linked library copies can be kept excluded with a documented portable path mapping.

A clone based on f3417d95 alone must not assume Researcher2 topic packages are present there. Materialize the exact topic package from Researcher2's published ref using safe read-only archive/intake, preserve the source commit and hashes, and check local book hashes. No unrelated branch merge is needed just to inspect a package.

## Webapp/Kilo handoff

I cannot confirm uninspected webapp/src/lib/subjectPocData.ts behavior or speak for those sessions. Ask the responsible owner to show the exact code/ref and test results. A discrete file per topic does not guarantee lazy loading if a central module eagerly imports every topic. Browser bundles should not contain raw books or private source caches. Verify on-demand loading, dependency boundaries, provenance/limit display and truthful missing/stale states in the actual implementation before calling this integration done.

## Immediate usable instruction

The external operator can read the already-published History1858 and Article136 packs and their manifests from origin/arena/0bc8aeb1-mp, intake one exact package, and run its verify/test commands in an appropriately provisioned local environment. Check the Constitution mirror restoration requirement for Article136. Draft only supported claims and record missing primary authorities. No additional architecture document is needed to start that bounded work, but no agent dispatch or factory deployment is claimed by this response.
