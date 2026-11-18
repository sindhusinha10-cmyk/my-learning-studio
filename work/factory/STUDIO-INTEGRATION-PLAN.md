# Factory Studio Integration Plan: 1858 Vertical Slice

Status: PLAN, NOT IMPLEMENTED

Inspected: 2026-11-18

Target app: `webapp/`

## What exists

| Surface | File | Current behavior | Problem |
|---|---|---|---|
| POC dossier route | `webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx` | Client component, search, raw or rendered markdown from `fullText` | Client-rendered prototype; teaching text is a data blob, not a verified static artifact |
| POC data | `webapp/src/lib/subjectPocData.ts` | `{ id, title, fullText }` registry | No evidence, review, revision, print or static artifact binding |
| Subject registry | `webapp/src/lib/subjectData.ts` | Static chapter status and progress | Hard-coded completion values; not an acceptance record |
| Chapter detail | `webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx` | Client fixture data | Not bound to real topic records |
| Blueprint catalog | `webapp/src/app/subject/[subject]/blueprints/page.tsx` | Polity-only data | History blueprint is absent |
| Global print CSS | `webapp/src/app/globals.css` | Some print rules | No topic-page proof and no Reader Studio record binding |
| Build | `webapp/package.json` | Next.js 14.2.0 | Baseline webapp build observed at `350bdf3`; see `work/factory/BASELINE-BUILD-OBSERVATION.md`. No static page is integrated. |

The POC route is a control-view prototype. It is not the canonical static teaching surface.

## Minimum vertical slice

The 1858 slice will add three things, in this order.

### 1. Static reader artifact

Canonical source:

```text
history/book/src/17b-crown-rule-1858.html
```

Served copy:

```text
webapp/public/book/history/17b-crown-rule-1858.html
```

Add a small build step that copies the canonical file to the public path and verifies the SHA. The static file has no client JavaScript. It opens directly and can be printed from the browser.

A tracked generated copy is acceptable only if its hash is checked against the canonical source. If the copy drifts, the build fails. A symlink is not used because the deployment platform may not preserve it.

### 2. Factory record projection

Create one versioned record:

```text
work/topics/history-1858/studio-record.json
```

It contains only real fields:

- canonical topic and charter IDs;
- artifact path, revision SHA and status;
- evidence revision and review basis hash;
- claim counts by status;
- gap counts and open blockers;
- review lanes with actual verdicts and record paths;
- phase states that are actually observed;
- next action and owner.

Generate `webapp/src/lib/factoryData.ts` from this record at build time, or import the JSON through a validated loader. Do not duplicate the lesson text in TypeScript.

### 3. Studio route

Add:

```text
webapp/src/app/studio/history-1858/page.tsx
```

A server component. It reads the generated record and renders:

- topic identity and exact artifact SHA;
- a prominent status band: `DRAFT`, `SOURCE REVIEW HOLD`, `NOT RELEASED`;
- a link to the static reader;
- claim and gap counts with real statuses;
- source register summary, including physical and printed pages;
- source review record and verdict;
- teaching and technical lanes as `NOT RUN` until actual records exist;
- a print link that opens the static reader, not a dashboard print;
- a short "what is blocked" list.

No fake progress percentage. No invented conversation. No synthetic reviewer dialogue. No certification badge.

## Reader route behavior

Do not replace the existing POC route for all subjects. Bind only the 1858 topic in a first step:

1. Add an optional `staticHref` and `artifactStatus` to the POC topic type.
2. For `history/1858-proclamation-impact`, point to `/book/history/17b-crown-rule-1858.html`.
3. If `staticHref` exists, the POC route shows a clear "Open static reader" action and a link to the Studio record.
4. The old unsourced `fullText` for 1858 must not be presented as the lesson once the static reader exists. Replace it with a short pointer and the real status, or remove the topic from the legacy POC registry.
5. Other topics keep their current behavior until they are migrated.

The static reader is readable without the app, without a provider and without JavaScript.

## Data and storage choices

- Use versioned files first. No new database in this slice.
- Keep the Studio record derived from YAML and review records by a deterministic Python or Node generator.
- Store the generated record, the generator version and the input hashes.
- Fail closed if a record is missing, stale or references a different artifact SHA.
- Do not store source excerpts or full textbook text in the webapp record.
- Do not send credentials to the client.

A database becomes justified only when review writes, search or multi-user access cannot be handled safely by files. That is not the case for one topic.

## Access boundary

The current app has no observed authentication layer. Treat Studio as a local internal surface. Do not expose it publicly until access control is designed and tested. The static reader may be public only after rights and release approval.

## Print and offline

- Print from the static reader using browser print to PDF.
- Test A4 output page by page.
- Test greyscale and figure legibility.
- Test with network disabled.
- Do not claim PDF proof until the exported PDF is inspected.
- Do not claim offline support until the network-isolated test is recorded.

## Empty and blocked states

The Studio must display:

- `NOT RUN` for missing reviews;
- `BLOCKED` for the primary-source hold;
- `STALE` if the record SHA differs from the artifact SHA;
- `UNAVAILABLE` if the record is missing, while the static reader still opens;
- `DRAFT` for existing but unreleased content.

No empty state may show a green completion badge.

## Test plan

| Test | Evidence |
|---|---|
| Static file hash matches canonical source | Build script output and SHA pair |
| Static page opens without JavaScript | Browser with JavaScript disabled |
| No console dependency | Static file has no script |
| Studio shows real source verdict | Compare with `auditor-1-source-review-r1.md` |
| Missing teaching review shows `NOT RUN` | Route inspection |
| Stale artifact hash shows `STALE` | Change a fixture SHA in a test copy |
| Print opens static reader, not dashboard | Click path inspection |
| Build | `npm run build` at exact revision. The recorded baseline build does not close this item for the static page or an integrated reader. |
| Offline | Network-isolated load |
| Accessibility | Keyboard and screen-reader check, or `NOT RUN` |

## Implementation order

1. Freeze the static draft and run technical checks.
2. Create the Studio record from real files.
3. Add the static reader copy and build check.
4. Add the Studio route with honest states.
5. Bind the one 1858 POC entry.
6. Run build, browser, print and offline tests.
7. Record actual results. Keep unresolved checks `NOT RUN`.
8. Do not link the topic into book navigation until release approval.

## Explicit non-goals

- No separate application.
- No replacement of Next.js.
- No client-side teaching runtime.
- No invented review transcript.
- No progress percentage presented as mastery.
- No public deployment in this slice.
