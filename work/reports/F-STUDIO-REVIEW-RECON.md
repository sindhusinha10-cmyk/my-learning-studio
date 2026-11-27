# F-STUDIO-REVIEW Reconnaissance Report

## 1. Webapp Framework Facts

Path: webapp/package.json
Command: python -c "import hashlib; print(hashlib.sha256(open('webapp/package.json', 'rb').read()).hexdigest())"
File SHA256: 539cdff30add27c523528fdac9b1afefe6d9f03e1e97a501c06a682cac5c18f3

Framework versions:
- next: 14.2.0
- react: 18.3.0
- react-dom: 18.3.0

Scripts exactly:
- dev: next dev -p 3000
- build: next build
- start: next start
- lint: next lint

## 2. Route Inventory

Command: python -c "import os, hashlib; [print(os.path.join(r, f).replace('\\\\', '/'), hashlib.sha256(open(os.path.join(r, f), 'rb').read()).hexdigest()) for r, _, fs in os.walk('webapp/src/app') for f in fs] + [print(os.path.join(r, f).replace('\\\\', '/'), hashlib.sha256(open(os.path.join(r, f), 'rb').read()).hexdigest()) for r, _, fs in os.walk('webapp/src/components') for f in fs]"

Every file under webapp/src/app (app router) including api routes:
- webapp/src/app/globals.css | a0092996e8556d43c926ac2b1e0707066b1b2518e5dfbbf5032e312b12894401 | Renders Tailwind base directives, design tokens, parchment styling, custom scrollbars, and print layout rules.
- webapp/src/app/layout.tsx | b74d942cb7e114d371f664ccc9ccf043627bd4a9d695a200740fba30b3c7b3c1 | Renders root HTML structure, metadata, UnifiedNavbar, and wraps nested child route components without remote font dependencies.
- webapp/src/app/page.tsx | 50c3299546a45fe06ce6768e52b299ec2e7444dd333fe065783d3a63ec0e2ed6 | Renders ForgeDashboard client view with subject cards, model status metrics, active pipeline phases, and knowledge search UI.
- webapp/src/app/api/fleet/route.ts | 2c2f3d2428d69c72f94ca09b337e1b46814271ca00f1774d5b3c49cb079604a7 | Returns GET JSON response aggregating coordination stories, kilo mail items, and git branch provenance.
- webapp/src/app/api/health/route.ts | 7930f8a5a168c8868d43dd7eb5974ae1be4b16e855991ea602b5577eaa0f8851 | Returns GET JSON response reporting service name forge-webapp, version 1.0.0, and healthy status.
- webapp/src/app/api/messages/[id]/route.ts | c5f8e8b3c05b36e07d770111c034e9734f6188d3fc20589a1ba6618c2e780acc | Returns GET JSON response containing message file from work/coordination-v1/data/mail/kilo/[id].json or 404 when absent.
- webapp/src/app/owner/page.tsx | 7f960821f020f2f72ce2b3d37d15fa5aaa47b4c0044c38aeb1c9b1135c749ee8 | Renders OwnerDashboard client view consuming /api/fleet data to display active stories, recent mail, agent heartbeats, and git provenance.
- webapp/src/app/subject/[subject]/page.tsx | 9917e3a4c478c9134ec2f19db867224b150da321733367e9005509260cce33d9 | Renders SubjectPage server component validating the subject route parameter and mounting SubjectDetail.
- webapp/src/app/subject/[subject]/blueprints/page.tsx | fa3a197b1bbe80daa637568fcd20ab9494d8a338b9d6138aeac16ced874b6f0b | Renders BlueprintsIndexPage client view with subject blueprint directory, filtering, metrics, and navigation links.
- webapp/src/app/subject/[subject]/blueprints/[blueprintId]/page.tsx | cd28e7fc8bcb1ddcaf584d166ece27073a97d10f149bae91bfab055de3e61981 | Renders BlueprintDetailPage client view showing chapter blueprint breakdown, subtopics, target word counts, visual anchors, and layout cards.
- webapp/src/app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx | 1663b912f749e7abcb4b2e7379c2aa95293fe34ed78f2319cf96f6ffbd078cb3 | Renders SubtopicDetailPage client view with pedagogical objectives, station lanes, visual anchors, and content sections.
- webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx | ecb7a8d6c6f0967becb294b7a37f9c318b048e057836814987e8febd2e4b0bab | Renders ChapterPage server view loading chapter markdown via loadChapterMarkdown, showing metadata, word count, and station pipeline badges.
- webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx | 3f9ea44e3eb8f4c3f9d99c00f37f417551220ae0d24fdd178ca5c4b936164b78 | Renders PocDetail client view displaying topic content from subjectPocData with raw or rendered markdown tabs and diagram placeholders.

Every component under webapp/src/components:
- webapp/src/components/SubjectDetail.tsx | 5d3c88d98492e8199b419b5a5bca0df0275eb21b088bcc1c15ade2a694b9d20d | Renders SubjectDetail client component displaying subject overview metrics, chapter station grid, blueprint links, and mock team communications.
- webapp/src/components/UnifiedNavbar.tsx | 949fae2401df9a981e225492258e1344f1fda87ddfa26f11439da68408bcc203 | Renders UnifiedNavbar client component displaying navigation links to Dashboard, Subject routes, and Owner Fleet views.

## 3. Persistence Question

Command: python -c "import os; [print(os.path.join(r, f)) for r, _, fs in os.walk('webapp/src') for f in fs if any(k in open(os.path.join(r, f), errors='ignore').read().lower() for k in ['feedback', 'block', 'revision', 'outbox', 'phase', 'approval', 'story', 'export', 'localstorage', 'sqlite', 'prisma'])]"

Plain statement: No persistent store exists today. There is no SQLite database, Prisma client, localStorage usage, JSON store, feedback store, outbox store, approval store, or phase store anywhere in webapp/src or webapp/public.

Claim analysis versus work/design/modern-history-034/README.md and work/factory/STUDIO-INTEGRATION-PLAN.md:

Surfaces from work/factory/STUDIO-INTEGRATION-PLAN.md:
- POC dossier route (webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx): PRESENT (lines 1 to 382). Implemented as client prototype reading in-memory fixtures.
- POC data (webapp/src/lib/subjectPocData.ts): PRESENT (lines 1 to 135). In-memory topic dictionary with no persistence.
- Subject registry (webapp/src/lib/subjectData.ts): PRESENT (lines 1 to 240). Hardcoded subject metadata and station completion counters.
- Chapter detail route (webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx): PRESENT (lines 1 to 137). Reads static markdown via loadChapterMarkdown.
- Blueprint catalog (webapp/src/app/subject/[subject]/blueprints/page.tsx): PRESENT (lines 1 to 289). Client view populated with polity fixture data.
- Global print CSS (webapp/src/app/globals.css): PRESENT (lines 65 to 105). Contains print media query styling.
- Build configuration (webapp/package.json): PRESENT (lines 1 to 38). Standard Next.js scripts; no static verification step.
- Static reader artifact (webapp/public/book/history/17b-crown-rule-1858.html): ABSENT. Directory webapp/public/book does not exist.
- Factory record projection file (work/topics/history-1858/studio-record.json): PRESENT. Exists in repository, sha256 a58d372a4a627fb7643ce5b65b594975e9128e4bbf6e5441f780ea5911d5b6c7.
- Factory data loader (webapp/src/lib/factoryData.ts): ABSENT. Planned TypeScript projection loader does not exist.
- Studio route (webapp/src/app/studio/history-1858/page.tsx): ABSENT. Directory webapp/src/app/studio does not exist.
- File-based persistence choice (planned in STUDIO-INTEGRATION-PLAN.md lines 97 to 103): ABSENT in webapp. No read/write binding between studio-record.json and webapp.

Surfaces from work/design/modern-history-034/README.md:
- Next/React Studio (README.md line 48): PARTIAL. Existing webapp contains exploratory UI pages, but no Studio route (/studio/*) exists.
- HTML export pipeline (README.md line 48): ABSENT in webapp. No export route, export action, or HTML exporter exists in webapp/src.
- Durable feedback/outbox (README.md line 50): ABSENT in webapp. No block suggestion UI, no durable feedback store, and no outbox bridge exists in webapp/src.
- Transactional storage for runtime jobs and feedback (README.md line 58): ABSENT. Not implemented; design explicitly noted this as pending agreement before implementation.
- Mock mentions in webapp: webapp/src/components/SubjectDetail.tsx mentions feedback and sqlite store in static display arrays (lines 72, 688, 984, 993, 1003, 1020); webapp/src/app/page.tsx mentions FastAPI SQLite vector index in static marketing copy (line 557); webapp/src/app/subject/[subject]/blueprints/[blueprintId]/page.tsx mentions Chief Approval in a static mockup array (line 128). None of these represent functioning code or active stores.

## 4. Frozen Section Input

Path: history/book/17-great-revolt-1857.html
Command: python -c "import hashlib, re; raw=open('history/book/17-great-revolt-1857.html', 'rb').read(); print('SHA256:', hashlib.sha256(raw).hexdigest()); print('Size:', len(raw)); m=re.search(rb'<section[^>]*\\bid=[\"\']([^\"\']+)[\"\'][^>]*>', raw); start=m.start(); end=raw.find(b'</section>', start) + len(b'</section>'); print('ID:', m.group(1).decode('ascii')); print('Start:', start); print('End:', end); print('Heading:', re.search(rb'<h[1-6][^>]*>(.*?)</h[1-6]>', raw[start:end]).group(1).decode('ascii'))"

Computed section metrics:
- File SHA256: bfbe9f6f8e4015ee8547df88dce4b3700a309773468edca91280ede89e1c6190
- File byte size: 70167
- First section element carrying an id:
  - Element ID: H17-S1
  - Opening tag: <section class="station" id="H17-S1">
  - Heading text quoted exactly: "1. The Policy of Ring Fence: Buffer State Defence at Ally Expense"
  - Start byte offset: 5504
  - End byte offset: 8371
  - Section byte length: 2867

## 5. Story States via Coordination Tool

Command: python tools/coordination/coordination.py --actor deepai-avd status

Exact state and assignee for target stories:
- R2-034-BLOCK-FEEDBACK: State = PROPOSED | Assignee = None
- R2-034-ENHANCE-NOTE: State = PROPOSED | Assignee = None
- R2-034-FEEDBACK-OUTBOX: State = PROPOSED | Assignee = None
- R2-034-PHASE-VIEW: State = PROPOSED | Assignee = None
- R2-034-CONTENT-EXPORT: State = PROPOSED | Assignee = None
- R2-034-LIVE-PILOT: State = PROPOSED | Assignee = None

READY unassigned stories mentioning studio, feedback or outbox:
Command: python -c "import json, subprocess; data=json.loads(subprocess.check_output(['python', 'tools/coordination/coordination.py', '--actor', 'deepai-avd', 'status'], text=True)); [print(s['id']) for s in data['stories'] if s['state']=='READY' and not s.get('assignee') and any(k in (s['id']+' '+s.get('title','')+' '+s.get('description','')).lower() for k in ['studio','feedback','outbox'])]"
Result: None found (0 matching stories).

## 6. Worker Route

Authorized route and actor configuration:
- Path: work/coordination-v1/data/config.json
- File SHA256: 014a0fa88aeeb8b630b1ff9ec988a8d11c7d2427a9226f98ef97ee89b9d19a4e
- Subcommands of tools/coordination/coordination.py:
  init, features, status, check, inbox, overdue, send, ack, propose, ready, claim, state, comment, review-claim
- Registered actors (agents list in config.json):
  chief, researcher2, auditor3, coordinator, kilo, deepai-avd, deepai-legion, kilo-aniket, kilo-antigravity, kilo-aniket-service, deepai-aniket, deepai-rakesh

Exact command a worker runs to read unacknowledged inbox messages:
python tools/coordination/coordination.py --actor <actor> inbox

Exact command a worker runs to read all messages including acknowledged items:
python tools/coordination/coordination.py --actor <actor> inbox --all

Underlying storage path:
work/coordination-v1/data/mail/<actor>/<message-id>.json
A worker may view the raw message JSON directly on disk without mutating state.

## 7. STORY-STATE VERDICT

Implementation writes to webapp/ are strictly UNAUTHORIZED at this time.

Reasons:
1. Feature rule: Features (such as F-STUDIO-REVIEW) are scope containers, not claimable execution tasks. Implementation writes require a canonical READY unassigned story and an explicit, serialized claim.
2. Story states: All six related feature stories (R2-034-BLOCK-FEEDBACK, R2-034-ENHANCE-NOTE, R2-034-FEEDBACK-OUTBOX, R2-034-PHASE-VIEW, R2-034-CONTENT-EXPORT, and R2-034-LIVE-PILOT) are in PROPOSED state with empty assignees (None). None has been triaged to READY by triage authority.
3. No claimable tasks: There are zero READY unassigned stories in the coordination ledger mentioning studio, feedback, or outbox.
4. Serialized claim absence: No active serialized claim exists for any worker on these scopes under tools/coordination/coordination.py.
5. Binding constraint: Writing code to webapp/ before a story is triaged to READY and claimed via coordination tool violates the project coordination contract.

## 8. NOT RUN

The following items were intentionally not executed to maintain read-only reconnaissance constraints:
- Did not run webapp development server (npm run dev).
- Did not run Next.js production build (npm run build).
- Did not run Next.js linter (npm run lint).
- Did not install packages or modify package-lock.json or node_modules.
- Did not send coordination messages via coordination.py send.
- Did not acknowledge messages via coordination.py ack.
- Did not propose, ready, claim, comment, or transition state of any story.
- Did not create or modify files in webapp/, history/, work/design/, or work/coordination-v1/.
- Did not execute git add, git commit, git checkout, or git push commands.
- Did not test browser interaction, visual rendering, or print media styling.
