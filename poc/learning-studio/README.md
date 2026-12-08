# Learning Studio: Researcher / Auditor 2 POC

## Purpose and limits

A working provider-free demonstrator of book-making artifacts, not another production app or a replacement for Kilo's existing app. App code is isolated outside all book directories. No canonical content is modified. No APIs, keys, external fonts, uploads or generated images are used.

Five worked examples: Polity (Article 136), Ancient History (archaeological inference), Modern History (Chauri Chaura and withdrawal), Economics (value added), English (agreement). These are representative subject examples, not exhaustive subject coverage. Hindi, programming and comics can be added later; they are not demonstrated here.

Every example has navigable hierarchy, question answers, evidence records, proposed headings, teacher explanation, visual and image brief, validation and rendered lesson. Chapter/topic maps are proposals; only the selected subtopic has a worked teaching draft. The POC does not claim all chapter siblings have been written.

## What book creation means here

Preserve and inspect existing book/blueprint/evidence/task states first. Work from a versioned scope and a learner outcome. Ask conditional questions to establish context, definitions, mechanisms, evidence and limits. Let the answers determine the structure and media. Trace headings upward to subtopic, topic and chapter outcomes; avoid making the conclusion stronger than the evidence. Draft the lesson with useful interleaved visuals. Test structure, calculations, source support, explanation and real rendering separately. Independent review precedes acceptance. Record failures and handoffs rather than treating a polished page as finished research.

The six UI tabs are navigation for this demo, not six compulsory production phases. Four displayed beats are the authored length of these small examples, not a universal rule. SVGs vary: permission/process path, inference ladder, chronology, numerical composition and sentence structure. Images are optional briefs below the explanatory SVG, not fabricated successful assets.

## Research inspection and branch ambiguity

User named a Researcher 1 branch but did not identify its exact ref. No remote literally named researcher1 was found in the observed branch listing. Do not claim every Researcher 1 file was reviewed.

Inspected leads:
- `arena/457a4487-mp` remote at `728d9608b95b4e350495434f45f03533c216d857`: current checkout base, including the files below.
- `feature/01-historical-background-research` at `61422e9bb794f21980cac1217668465ee72e9b29`: inspected tree and `polity/research/README.md`. This describes typed research blocks, gaps and ingestion. It is an older candidate, not confirmed Researcher 1 identity.
- `arena/f3417d95-mp`: fetched for context; not switched to or edited. No claim of exhaustive review.

Local planning and question files read:
- `economy/blueprints/DATA-FIRST-EXPLANATION-BLUEPRINT-03.md`: data form determines representation; story is not universal.
- `economy/blueprints/REPRESENTATION-SYSTEM-01.md`: visual/object matching, accessible data twins and component anatomy.
- `economy/blueprints/ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md`: National Income is Display 01; old naming must not silently win.
- `book/audit/AUDITOR2-OPEN-QUESTIONS-LOG.md`: records a false-green empty-file problem and distinguishes narrow checks from acceptance.
- `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md`: durable doubts, but an older fixed visual quota conflicts with later adaptive user direction.
- `language/english/CONSOLIDATION-01.md`: canonical English path and draft versus not-started distinction.
- `AGENTS.md`: existing fixed teaching scaffolds conflict with this owner's requested adaptive POC. This isolated demo follows the current requested demonstration; it does not silently rewrite canonical rules or books.

Borrowed principles, not imported claims: keep gaps visible; evidence titles do not equal verification; preserve dated/versioned work; test negative fixtures; distinguish drafted, structurally checked and academically accepted.

## Run

From this directory:

```sh
python -m http.server 8012 --bind 0.0.0.0
```

Open the server root. Keep the server root here rather than exposing the full repository.

## Test

From repository root:

```sh
python poc/learning-studio/build_data.py
python poc/learning-studio/test_poc.py
node --check poc/learning-studio/app.js
npm install --prefix .cache/poc-test jsdom@24 --no-audit --no-fund
JSDOM_PATH="$PWD/.cache/poc-test/node_modules/jsdom" node poc/learning-studio/test_dom.cjs
```

Results are recorded in `test-results.json` and `dom-results.json`. Negative tests reject missing evidence, an empty topic and unsupported VERIFIED status. Arithmetic is independently recalculated. DOM checks cover all 30 subject/stage combinations and SVG XML/accessible naming. JSDOM is not a browser rendering engine; responsive appearance, print pagination, real clipboard/download and screen-reader use still need browser/human review. Exact book/reference pages were not opened, so academic acceptance remains blocked.

## Use with Kilo and other agents

Use this as a disposable UX and task-packet reference for the existing webapp, not a second canonical app. The JSON download exports the selected authored artifact and its criterion statuses. There is no import endpoint, persistence, concurrent editing, live generation, authenticated event stream or agent orchestration yet. Agent-generated packets would need schema validation, sanitisation, version links, review and secure writes before integration. The current rendering escapes authored text before inserting it in HTML; do not accept arbitrary raw HTML/SVG uploads without further safeguards.

Recommended next decision: review the teaching and navigation experience, then select one workflow to integrate into Kilo's app. Confirm the exact Researcher 1 ref for a full remaining-file crosswalk. Do not hold current book work for this POC.

### Read-only fleet evidence extension

Run `python tools/coordination/serve_owner_view.py --port 8782` from repository root and open `/fleet.html`. This extends the existing POC, not the production Factory Studio or canonical mail/story pool. It fetches published factory/Researcher2 Git records every120seconds, with display refresh every30seconds. It cannot observe live model activity, approve packages or wake workers. API: `/api/fleet`, `/api/health`, `/api/messages/{id}`. No write API. Owner preview is not authenticated production hosting; restrict access accordingly.

Validation: `python -m unittest discover -s tools/coordination/tests -p 'test_owner_view.py' -v` and `node --check poc/learning-studio/fleet.js`. HTTP smoke checked assets/API200, hidden path404, invalid message400 and POST405. At initial observed snapshot:16stories,116messages, no fetch errors. These are point-in-time counts, not acceptance. Browser, keyboard/AT, screenshot and print validation NOT_RUN. See coordination audit-leads plan for production integration and approval requirements.
